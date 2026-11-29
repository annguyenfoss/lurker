#!/usr/bin/env python3
"""Native CLI conformance on newly allocated, private disposable fixtures.

No storage operation runs until --binary and --backend are explicitly supplied.
The runner never force-unmounts, detaches devices itself, or repairs storage.
"""
import argparse
from contextlib import closing
from decimal import Decimal, InvalidOperation
import errno
import faulthandler
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import platform
import pty
import pwd
import re
import select
import shutil
import signal
import sqlite3
import subprocess
import sys
import tempfile
import termios
import threading
import time

SCHEMA = 1
DIRECTORIES = {"gocryptfs", "cryfs", "cryptomator", "pefs"}
BACKENDS = {"luks", "luks1", "veracrypt", "apple", "geli", "cgd", "softraid", *DIRECTORIES}
PRIVILEGED_FIREFOX_BACKENDS = {
    "Linux": {"luks", "luks1", "veracrypt"},
    "FreeBSD": {"geli", "pefs", "veracrypt"},
    "NetBSD": {"cgd"},
    "OpenBSD": {"softraid", "veracrypt"},
    "DragonFly": {"luks1"},
}
PROMPT = re.compile(
    rb"(?im)(?:^|(?<=\r))[ \t]*(?:(?P<authorization>\[sudo\] |sudo )password"
    rb"|(?:(?:enter|re-enter|confirm|verify|existing|new|confirm new) )?(?:passphrase|password))"
    rb"(?: for [^\r\n]{1,400})?:[ \t]*(?=$|\r)"
)
MAX_TRANSCRIPT = 2 * 1024 * 1024
ECHO_WAIT_TIMEOUT = 5.0
ECHO_STABLE_SECONDS = 0.02
MIB = 1024 * 1024
MAX_FULL_STORAGE_BYTES = 512 * MIB
SQLITE_CAPACITY_WRITE = """\
from contextlib import closing
import json
import sqlite3
import sys

with closing(sqlite3.connect(sys.argv[1])) as db:
    db.execute("PRAGMA synchronous=FULL")
    db.execute("PRAGMA wal_autocheckpoint=0")
    try:
        db.execute("INSERT INTO profile VALUES (?, randomblob(?))", ("aborted", 16 * 1024 * 1024))
        db.commit()
    except sqlite3.Error as error:
        print(json.dumps({"sqlite_error": error.sqlite_errorname}))
        sys.exit(0 if error.sqlite_errorcode == sqlite3.SQLITE_FULL else 1)
"""


def stop_owned_child(pid):
    """Reap or stop our unreaped child; its PID cannot be reused meanwhile."""
    child, status = os.waitpid(pid, os.WNOHANG)
    if child:
        return status
    os.kill(pid, signal.SIGTERM)
    for _ in range(50):
        child, status = os.waitpid(pid, os.WNOHANG)
        if child:
            return status
        time.sleep(0.1)
    os.kill(pid, signal.SIGKILL)
    return os.waitpid(pid, 0)[1]


def private_text(path, text):
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(descriptor, "w") as stream:
        stream.write(text)
        stream.flush()
        os.fsync(stream.fileno())


def atomic_json(path, value):
    temp = path.with_name(path.name + ".tmp")
    private_text(temp, json.dumps(value, indent=2, ensure_ascii=False) + "\n")
    os.replace(temp, path)


def file_hash(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def administrator_executable(path):
    path = Path(path).resolve(strict=True)
    if not path.is_file() or not os.access(path, os.X_OK):
        raise ValueError("Native authorization requires an executable: " + str(path))
    for entry in [path, *path.parents]:
        metadata = entry.stat()
        if metadata.st_uid != 0 or metadata.st_mode & 0o022:
            raise ValueError("Native authorization requires administrator-owned paths: " + str(entry))
    return path


def validate_full_storage(parser, options):
    if not options.full_storage:
        return
    if platform.system() == "Darwin" or options.backend in DIRECTORIES:
        parser.error("--full-storage requires a file container on Linux or BSD")
    if getattr(options, "owner_user", None) or options.firefox or getattr(options, "payload", None):
        parser.error("--full-storage runs a separate workload without Firefox, --payload, or --owner-user")
    try:
        size = Decimal(options.size_gb)
    except InvalidOperation:
        size = Decimal(0)
    if not size.is_finite() or not Decimal(0) < size <= Decimal("0.5"):
        parser.error("--full-storage requires --size-gb greater than zero and at most 0.5")


def space_bytes(path):
    stats = os.statvfs(path)
    return {"total": stats.f_blocks * stats.f_frsize,
            "free": stats.f_bfree * stats.f_frsize,
            "available": stats.f_bavail * stats.f_frsize}


def fill_to_enospc(stream, limit, attempts):
    for chunk_size in (MIB, 16 * 1024, 4096):
        stage = "write"
        try:
            while stream.tell() < limit:
                stage = "write"
                chunk = min(chunk_size, limit - stream.tell())
                # A repeated block can be deduplicated by HAMMER2.
                if not stream.write(os.urandom(chunk)):
                    raise RuntimeError("Zero-byte write before ENOSPC")
                stage = "fsync"
                os.fsync(stream.fileno())
        except OSError as error:
            attempts.append({"bytes": stream.tell(), "chunk_size": chunk_size,
                             "stage": stage, "errno": error.errno})
            if error.errno != errno.ENOSPC:
                raise
        else:
            raise AssertionError("Bounded writes did not reach ENOSPC")


class BrowserProfile:
    """Exercise a new Firefox profile against a local-only test origin."""

    def __init__(self, suite):
        self.suite = suite
        self.credentials = {}
        self.uid = os.geteuid()
        if account := getattr(suite.options, "firefox_account", None):
            self.uid = account.pw_uid
            self.credentials = dict(user=account.pw_uid, group=account.pw_gid, extra_groups=[])
            # Allow traversal to the mount while enclosing all CLI fixture logs.
            suite.root.chmod(0o711)
        self.scratch = suite.root / "firefox-process"
        self.scratch.mkdir(mode=0o700)
        if self.credentials:
            os.chown(self.scratch, self.uid, self.credentials["group"])
        self.environment = {"PATH": os.environ.get("PATH", os.defpath),
                            "LANG": os.environ.get("LANG", "C"), "HOME": str(self.scratch),
                            "XDG_CONFIG_HOME": str(self.scratch / "config"),
                            "XDG_CACHE_HOME": str(self.scratch / "cache"),
                            "XDG_DATA_HOME": str(self.scratch / "data"),
                            "XDG_RUNTIME_DIR": str(self.scratch)}
        self.token = os.urandom(16).hex()
        received = self.received = []
        token = self.token

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                if self.path in {"/write", "/read"}:
                    initialize = f"localStorage.setItem('lurker-fixture', '{token}');" if self.path == "/write" else ""
                    body = f"""<!doctype html><title>Lurker profile test</title><script>
{initialize}
const request = new XMLHttpRequest();
request.open('GET', '/observed/' + localStorage.getItem('lurker-fixture'), false);
request.send();
</script>""".encode()
                else:
                    if self.path.startswith("/observed/"):
                        received.append(self.path.removeprefix("/observed/"))
                    body = b""
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Cache-Control", "no-store")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def exercise(self, phase):
        suite = self.suite
        profile = suite.mountpoint / "firefox-profile"
        if not os.path.ismount(suite.mountpoint):
            raise AssertionError("Firefox profile requires the owned encrypted mount")
        if phase == "write":
            profile.mkdir(mode=0o700)
            if self.credentials:
                if suite.mountpoint.stat().st_uid != self.uid:
                    raise AssertionError("Encrypted filesystem belongs to a different user")
                os.chown(profile, self.uid, self.credentials["group"], follow_symlinks=False)
        if profile.stat().st_uid != self.uid:
            raise AssertionError("Firefox profile belongs to a different user")
        before = len(self.received)
        url = f"http://127.0.0.1:{self.server.server_port}/{phase}"
        log = suite.logs / f"firefox-{phase}.log"
        with log.open("wb") as stream:
            subprocess.run(
                [str(suite.options.firefox), "--headless", "--no-remote", "--profile", str(profile),
                 "--screenshot", str(self.scratch / f"firefox-{phase}.png"), url],
                stdin=subprocess.DEVNULL, stdout=stream, stderr=subprocess.STDOUT,
                cwd=self.scratch, env=self.environment, **self.credentials,
                timeout=suite.options.timeout, check=True,
            )
        if self.received[before:] != [self.token]:
            raise AssertionError(f"Firefox did not return the expected profile data during {phase}; {log}")

    def close(self):
        self.server.shutdown()
        self.thread.join()
        self.server.server_close()


def firefox_login_account():
    sudo_uid = os.environ.get("SUDO_UID")
    doas_user = os.environ.get("DOAS_USER")
    try:
        if sudo_uid is not None:
            if not re.fullmatch(r"[0-9]+", sudo_uid):
                return None
            uid = int(sudo_uid)
            account = pwd.getpwuid(uid) if uid > 0 else None
        elif doas_user:
            account = pwd.getpwnam(doas_user)
        else:
            return None
    except (ValueError, OverflowError, KeyError):
        return None
    return account if account and account.pw_uid > 0 else None


def snapshot(path):
    """Include inode identity as well as bytes; no traversal through symlinks."""
    entries = [path]
    if path.is_dir():
        entries.extend(sorted(path.rglob("*")))
    result = []
    for entry in entries:
        info = entry.lstat()
        if entry.is_symlink():
            data = ("symlink", os.readlink(entry))
        elif entry.is_file():
            data = ("file", info.st_size, file_hash(entry))
        else:
            data = ("directory",)
        result.append((str(entry.relative_to(path.parent)), info.st_dev, info.st_ino, data))
    # CGD parameters are essential separate recovery metadata.
    params = path.with_name(path.name + ".cgdparams")
    if params.exists():
        result.append((params.name, file_hash(params)))
    return result


def redact(data, secrets):
    for secret in secrets:
        if secret:
            data = data.replace(secret.encode(), b"[REDACTED]")
    return data.decode("utf-8", "replace")


def terminal(args, password, timeout, log):
    """Drive real CLI/native password prompts over its own controlling TTY.

    Only the process we forked is signalled on timeout. Its storage is retained
    for investigation; killing a CLI is never treated as successful cleanup.
    """
    pid, master = pty.fork()
    if pid == 0:
        try:
            os.execv(args[0], args)
        except OSError as error:
            try:
                os.write(2, f"Cannot execute CLI: {error.strerror}\n".encode())
            finally:
                os._exit(127)
    transcript = bytearray()
    consumed = 0
    prompts = 0
    deadline = time.monotonic() + timeout
    finished = False
    timed_out = False
    eof = False
    status = None
    pending_prompt = None
    echo_off_since = None
    try:
        while time.monotonic() < deadline:
            ready = [] if eof else select.select([master], [], [], 0.01 if pending_prompt else 0.1)[0]
            if ready:
                try:
                    chunk = os.read(master, 65536)
                except OSError as error:
                    if error.errno != errno.EIO:
                        raise
                    chunk = b""
                if not chunk:
                    eof = True
                else:
                    transcript.extend(chunk)
                    if len(transcript) > MAX_TRANSCRIPT:
                        raise RuntimeError("CLI exceeded bounded transcript limit")
                    match = None if pending_prompt else PROMPT.search(transcript[consumed:])
                    if match:
                        # This suite never supplies administrator credentials.
                        if match.group("authorization"):
                            raise RuntimeError("Unexpected authorization prompt; run with the explicit required privilege route")
                        if password is None:
                            raise RuntimeError("Unexpected credential prompt")
                        consumed += match.end()
                        pending_prompt = time.monotonic()
                        echo_off_since = None
            child, status = os.waitpid(pid, os.WNOHANG)
            if child:
                finished = True
                break
            if pending_prompt is not None:
                # cryptsetup may print before tcsetattr(TCSAFLUSH) disables
                # echo and flushes queued input. Prompt text is not readiness.
                now = time.monotonic()
                echo_off = not (termios.tcgetattr(master)[3] & termios.ECHO)
                if echo_off:
                    if echo_off_since is None:
                        echo_off_since = now
                    if now - echo_off_since >= ECHO_STABLE_SECONDS:
                        prompts += 1
                        if prompts > 8:
                            raise RuntimeError("CLI exceeded password prompt limit")
                        os.write(master, password.encode() + b"\n")
                        pending_prompt = None
                        echo_off_since = None
                else:
                    echo_off_since = None
                if pending_prompt is not None and now - pending_prompt >= ECHO_WAIT_TIMEOUT:
                    raise RuntimeError("Credential prompt never disabled terminal echo; no credential sent")
            if eof:
                time.sleep(0.02)
        if not finished:
            timed_out = True
            status = stop_owned_child(pid)
            finished = True
        # Drain already available output after the child has exited.
        while not eof and select.select([master], [], [], 0)[0]:
            try:
                chunk = os.read(master, 65536)
            except OSError as error:
                if error.errno != errno.EIO:
                    raise
                break
            if not chunk:
                break
            transcript.extend(chunk)
            if len(transcript) > MAX_TRANSCRIPT:
                raise RuntimeError("CLI exceeded bounded transcript limit")
        if password and password.encode() in transcript:
            raise RuntimeError("CLI exposed a credential in its terminal output")
        return {"exit_code": os.waitstatus_to_exitcode(status), "prompts": prompts,
                "timed_out": timed_out}
    finally:
        if not finished:
            # Direct owned child only, never an inferred PID/session or VM.
            try:
                stop_owned_child(pid)
            except (ProcessLookupError, ChildProcessError):
                pass
        os.close(master)
        private_text(log, redact(bytes(transcript), [password]))


class Suite:
    def __init__(self, options):
        self.options = options
        parent = Path(options.root).resolve()
        if not parent.is_dir():
            raise ValueError("--root must name an existing parent directory")
        self.root = Path(tempfile.mkdtemp(prefix="lurker-conformance-", dir=parent))
        self.report_root = self.root
        if getattr(options, "report_root", None):
            self.report_root = Path(tempfile.mkdtemp(prefix="lurker-reports-", dir=options.report_root))
        self.logs = self.report_root / "logs"
        self.logs.mkdir(mode=0o700)
        self.source = self.root / ("vault 密碼 with spaces" if options.backend in DIRECTORIES else "vault 密碼 with spaces.img")
        self.mount_root = self.root
        if options.mount_root:
            self.mount_root = Path(tempfile.mkdtemp(prefix="lurker-mounts-", dir=options.mount_root))
        self.mountpoint = self.mount_root / "mount with spaces"
        self.mountpoint.mkdir(mode=0o700)
        self.other_mount = self.mount_root / "duplicate mount"
        self.other_mount.mkdir(mode=0o700)
        self.password = "  Lurker 密碼 " + os.urandom(18).hex() + "  "
        self.wrong = "  Incorrect " + os.urandom(18).hex() + "  "
        self.payload = os.urandom(65536)
        self.mounted = False
        self.result = {"schema": SCHEMA, "suite": "native-cli-conformance", "status": "running",
                       "backend": options.backend, "cipher": options.cipher,
                       "create_filesystem": getattr(options, "filesystem", None),
                       "detection_mode": "auto" if options.auto_detect else "explicit",
                       "host": platform.node(), "os": platform.system(), "release": platform.release(),
                       "architecture": platform.machine(), "binary": str(options.binary),
                       "binary_sha256": file_hash(options.binary), "source_commit": options.commit,
                       "root": str(self.root), "privilege_route": "unprivileged" if options.unprivileged else "native",
                       "mount_root": str(self.mount_root), "report_root": str(self.report_root),
                       "native_folder_authorization": options.native_folder_authorization,
                       "started": time.time(), "cases": [],
                       "limitations": ["No VM shutdown/fault injection, dependency audit, keyfile, full-home or desktop qualification in this suite"]}
        atomic_json(self.report_root / "owner.json", {"schema": SCHEMA, "pid": os.getpid(), "uid": os.geteuid(), "created": time.time()})
        self.save()

    def save(self):
        atomic_json(self.report_root / "result.json", self.result)

    def args(self, action, *operands):
        kind = "auto" if self.options.auto_detect and action in {"mount", "unmount"} else self.options.backend
        args = [str(self.options.binary), "--color=never", action, "--type", kind]
        if self.options.unprivileged:
            args.append("--unprivileged")
        if self.options.native_folder_authorization and (action != "create" or self.options.backend == "cryfs"):
            args = [str(self.options.native_folder_sudo), "-n", "--", *args]
        return args + list(map(str, operands))

    def cli(self, args, expected=True, password=None):
        name = self.result["cases"][-1]["name"]
        sequence = len(list(self.logs.glob(name + "-*.log")))
        log = self.logs / f"{name}-{sequence}.log"
        outcome = terminal(args, password, self.options.timeout, log)
        self.result["cases"][-1].setdefault("commands", []).append({"argv": args, "log": str(log), **outcome})
        if outcome["timed_out"]:
            raise AssertionError("CLI timed out; owned fixture retained")
        if (outcome["exit_code"] == 0) != expected:
            raise AssertionError(f"Expected {'success' if expected else 'failure'}, got exit {outcome['exit_code']}; {log}")
        return outcome

    def case(self, name, function=None, skip=None):
        started = time.monotonic()
        record = {"name": name, "status": "running", "started": time.time()}
        self.result["cases"].append(record)
        self.save()
        try:
            if skip:
                record.update(status="skipped", reason=skip)
            else:
                function()
                record["status"] = "passed"
        except Exception as error:
            record.update(status="failed", diagnostic=str(error))
            raise
        finally:
            record["duration_seconds"] = round(time.monotonic() - started, 3)
            self.save()

    def create_args(self):
        args = self.args("create", self.source)
        if self.options.backend not in DIRECTORIES:
            args.append(self.options.size_gb)
            if self.options.cipher:
                args.extend(["--cipher", self.options.cipher])
            if filesystem := getattr(self.options, "filesystem", None):
                args.extend(["--filesystem", filesystem])
        return args

    def mount(self, password=None, target=None, expected=True):
        target = target or self.mountpoint
        args = self.args("mount", self.source, target)
        self.cli(args, expected=expected, password=password or self.password)
        if expected:
            if not os.path.ismount(target):
                raise AssertionError("CLI succeeded without a mount at the owned mountpoint")
            self.mounted = target == self.mountpoint

    def close(self, *, by_source=False):
        self.cli(self.args("unmount", self.source) if by_source else self.close_args())
        if os.path.ismount(self.mountpoint):
            raise AssertionError("CLI reported success but owned mount remains attached")
        self.mounted = False

    def native_inventory(self):
        commands = [["/sbin/mount", "-p"], ["/usr/sbin/vnconfig", "-l"],
                    ["/sbin/dmsetup", "ls"], [self.options.binary, "--color=never", "list"]]
        return [sorted(subprocess.run(command, check=True, capture_output=True, text=True,
                                      timeout=self.options.timeout).stdout.splitlines())
                for command in commands]

    def native_dismount(self):
        if not os.path.ismount(self.mountpoint):
            raise AssertionError("Native dismount requires the owned encrypted mount")
        self.write_lifecycle_file("dismount.bin")
        subprocess.run(["/sbin/umount", self.mountpoint], check=True, timeout=self.options.timeout)
        if os.path.ismount(self.mountpoint):
            raise AssertionError("Native dismount left the owned filesystem attached")

    def verify_native_dismount(self):
        self.verify()
        if (self.mountpoint / "dismount.bin").read_bytes() != self.payload:
            raise AssertionError("The last synced file changed after native dismount")

    def payload_phase(self, phase):
        record = self.result["cases"][-1]
        log = self.logs / (record["name"] + ".log")
        harness = Path(__file__).with_name("test-mounted-payload.py")
        command = [sys.executable, str(harness), phase, str(self.mountpoint), str(self.options.payload)]
        result = subprocess.run(command, stdin=subprocess.DEVNULL, capture_output=True, text=True,
                                timeout=self.options.timeout)
        log.write_text(result.stdout + result.stderr)
        record["log"] = str(log)
        if result.returncode:
            raise AssertionError(f"Mounted payload phase {phase} failed; {log}")
        record["sha256"] = json.loads(result.stdout)["sha256"]

    def close_args(self):
        if getattr(self.options, "session_close", False):
            return self.args("session-close", self.source)
        return self.args("unmount", self.mountpoint)

    def reject_mountpoint_as_source(self):
        outcome = self.cli(self.args("session-close", self.mountpoint), expected=False)
        assert outcome["exit_code"] != 124, "Mountpoint rejection did not complete"
        assert os.path.ismount(self.mountpoint), "Hook detached a vault addressed by mountpoint"
        self.verify()

    def replaced_source(self):
        original = self.source.with_suffix(".retained")
        self.source.rename(original)
        try:
            self.source.write_bytes(b"Different backing file")
            outcome = self.cli(self.close_args(), expected=False)
            assert outcome["exit_code"] != 124, "Replacement check did not complete"
            assert os.path.ismount(self.mountpoint), "Hook detached a vault after source replacement"
            self.verify()
        finally:
            original.rename(self.source)

    def create(self):
        self.cli(self.create_args(), password=self.password)
        if not self.source.exists():
            raise AssertionError("Create succeeded without publishing the owned source")

    def no_overwrite(self):
        before = snapshot(self.source)
        self.cli(self.create_args(), expected=False, password=self.password)
        if snapshot(self.source) != before:
            raise AssertionError("Rejected create modified the existing source")

    def write_workload(self):
        checks = [
            ("utf8-file-fsync", self.write_profile_file),
            ("atomic-rename-and-truncate", self.atomic_workload),
            ("rename-directory-fsync", lambda: self.sync_dir(self.mountpoint)),
            ("sqlite-full-wal", self.write_sqlite_workload),
            ("application-directory-fsync", lambda: self.sync_dir(self.mountpoint)),
        ]
        results = self.result["cases"][-1]["io_checks"] = []
        failures = []
        for name, check in checks:
            record = {"name": name, "status": "passed"}
            try:
                check()
            except (AssertionError, OSError, sqlite3.Error) as error:
                record.update(status="failed", diagnostic=str(error))
                if isinstance(error, OSError):
                    record["errno"] = error.errno
                if isinstance(error, sqlite3.Error):
                    record["sqlite_error"] = getattr(error, "sqlite_errorname", None)
                failures.append(name)
            results.append(record)
        if failures:
            raise AssertionError("Application I/O checks failed for " + ", ".join(failures))

    def write_lifecycle_file(self, filename="lifecycle.bin"):
        with (self.mountpoint / filename).open("xb") as stream:
            stream.write(self.payload)
            stream.flush()
            os.fsync(stream.fileno())

    def write_profile_file(self):
        payload = self.mountpoint / "profile 密碼.bin"
        with payload.open("xb") as stream:
            stream.write(self.payload)
            stream.flush()
            os.fsync(stream.fileno())

    def write_sqlite_workload(self):
        db = sqlite3.connect(self.mountpoint / "browser-profile.sqlite")
        try:
            mode = db.execute("PRAGMA journal_mode=WAL").fetchone()[0]
            if mode.lower() != "wal":
                raise AssertionError("SQLite did not enable WAL mode")
            db.execute("PRAGMA synchronous=FULL")
            if db.execute("PRAGMA synchronous").fetchone() != (2,):
                raise AssertionError("SQLite did not enable FULL sync")
            db.execute("CREATE TABLE profile (key TEXT PRIMARY KEY, value BLOB)")
            db.execute("INSERT INTO profile VALUES (?, ?)", ("密碼", self.payload))
            db.commit()
            # Independent connection must see committed WAL data.
            reader = sqlite3.connect(self.mountpoint / "browser-profile.sqlite")
            try:
                assert reader.execute("SELECT value FROM profile WHERE key=?", ("密碼",)).fetchone()[0] == self.payload
            finally:
                reader.close()
            db.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        finally:
            db.close()

    def atomic_workload(self):
        temporary = self.mountpoint / "atomic.tmp"
        published = self.mountpoint / "atomic.data"
        with temporary.open("xb") as stream:
            stream.write(b"initial-long-value")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, published)
        with published.open("r+b") as stream:
            stream.truncate(7)
            stream.flush()
            os.fsync(stream.fileno())
        if published.read_bytes() != b"initial":
            raise AssertionError("Atomic rename/truncation workload did not persist bytes")

    @staticmethod
    def sync_dir(directory):
        descriptor = os.open(directory, os.O_RDONLY)
        try:
            os.fsync(descriptor)
        finally:
            os.close(descriptor)

    def duplicate(self):
        self.mount(target=self.other_mount, expected=False)
        if os.path.ismount(self.other_mount):
            raise AssertionError("Rejected duplicate unexpectedly attached a second mount; retained")
        self.verify()

    def aliased_duplicate(self):
        # Directory backing filesystems such as exFAT need not support symlinks.
        # The alias control belongs on the ordinary plaintext fixture filesystem.
        alias = (self.mount_root if self.source.is_dir() else self.root) / "source alias"
        if self.source.is_dir():
            alias.symlink_to(self.source, target_is_directory=True)
        else:
            os.link(self.source, alias)
            params = self.source.with_name(self.source.name + ".cgdparams")
            if params.exists():
                # Missing recovery params must not be the reason an alias fails.
                os.link(params, alias.with_name(alias.name + ".cgdparams"))
        self.cli(self.args("mount", alias, self.other_mount), expected=False, password=self.password)
        if os.path.ismount(self.other_mount):
            raise AssertionError("Aliased source bypassed duplicate attachment protection; retained")
        self.verify()

    def busy(self):
        # The cwd belongs to this child; terminate/wait before any retry.
        child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(600)"], cwd=self.mountpoint,
                                 stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            outcome = self.cli(self.close_args(), expected=False)
            assert outcome["exit_code"] != 124, "Busy close did not complete"
            if not os.path.ismount(self.mountpoint):
                raise AssertionError("Busy unmount detached live application storage")
            self.verify()
        finally:
            child.terminate()
            child.wait(timeout=10)

    def verify(self):
        if getattr(self.options, "filesystem", None) == "fat32":
            if (self.mountpoint / "lifecycle.bin").read_bytes() != self.payload:
                raise AssertionError("Synced FAT32 lifecycle file did not survive")
            return
        if (self.mountpoint / "profile 密碼.bin").read_bytes() != self.payload:
            raise AssertionError("Durably written profile bytes did not survive")
        db = sqlite3.connect(self.mountpoint / "browser-profile.sqlite")
        try:
            if db.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
                raise AssertionError("SQLite integrity check failed")
            if db.execute("SELECT value FROM profile WHERE key=?", ("密碼",)).fetchone()[0] != self.payload:
                raise AssertionError("SQLite committed profile record differs")
        finally:
            # Connection context managers commit/rollback; they do not close.
            # Close explicitly before testing filesystem drain/unmount.
            db.close()
        if (self.mountpoint / "atomic.data").read_bytes() != b"initial":
            raise AssertionError("Renamed/truncated file did not survive")

    def incorrect(self):
        original_mode = self.mountpoint.stat().st_mode & 0o7777
        self.mount(password=self.wrong, expected=False)
        if os.path.ismount(self.mountpoint):
            raise AssertionError("Incorrect credential left an attached mount")
        if platform.system() == "Darwin" and self.options.backend == "cryptomator":
            if self.mountpoint.stat().st_mode & 0o7777:
                raise AssertionError("Failed Cryptomator startup exposed a writable underlay")
            try:
                (self.mountpoint / "forbidden plaintext").write_bytes(b"owned test")
            except PermissionError:
                pass
            else:
                raise AssertionError("Failed Cryptomator startup allowed plaintext fallthrough")
            # Recovery restores the held inode, but still reports the original
            # failed backend exit. A following authenticated mount must work.
            self.cli(self.args("unmount", self.source), expected=False)
            if self.mountpoint.stat().st_mode & 0o7777 != original_mode:
                raise AssertionError("Explicit failed-startup recovery did not restore mountpoint mode")

    def exhaust_storage(self):
        capacity = space_bytes(self.mountpoint)
        if (not os.path.ismount(self.mountpoint)
                or self.mountpoint.stat().st_dev == self.root.stat().st_dev
                or not 0 < capacity["total"] <= MAX_FULL_STORAGE_BYTES):
            raise AssertionError("Full-storage writes require a separate, bounded owned mount")
        evidence = self.result["full_storage"] = {"before": capacity, "attempts": []}
        filler = self.mountpoint / "owned-enospc-filler"
        database = self.mountpoint / "browser-profile.sqlite"
        with closing(sqlite3.connect(database)) as db:
            assert db.execute("PRAGMA journal_mode").fetchone() == ("wal",)
            db.execute("PRAGMA synchronous=FULL")
            db.execute("PRAGMA wal_autocheckpoint=0")
            # Establish the active WAL reader before the filesystem is full.
            self.check_storage_rows(db, recovered=False)
            with filler.open("xb", buffering=0) as stream:
                try:
                    fill_to_enospc(stream, capacity["total"] + 16 * MIB, evidence["attempts"])
                    evidence["at_enospc"] = space_bytes(self.mountpoint)
                    self.save()
                    self.check_storage_rows(db, recovered=False)
                    if (self.mountpoint / "profile 密碼.bin").read_bytes() != self.payload:
                        raise AssertionError("Previously synced file changed at ENOSPC")
                    evidence["committed_data_read_at_enospc"] = True
                    self.save()
                    # Run the normal writer in its own process so a failure
                    # cannot prevent the harness from freeing the filler.
                    writer = subprocess.run(
                        [sys.executable, "-c", SQLITE_CAPACITY_WRITE, str(database)],
                        stdin=subprocess.DEVNULL, capture_output=True, text=True,
                        timeout=self.options.timeout,
                    )
                    evidence["sqlite_writer_exit"] = writer.returncode
                    if writer.stdout:
                        evidence.update(json.loads(writer.stdout))
                    if writer.stderr:
                        evidence["sqlite_diagnostic"] = writer.stderr[-4096:]
                    self.save()
                finally:
                    filler.unlink()
            self.sync_dir(self.mountpoint)
            if (platform.system() == "DragonFly" and self.options.backend == "veracrypt"
                    and self.options.filesystem in (None, "hammer2")):
                evidence["after_unlink"] = space_bytes(self.mountpoint)
                evidence["hammer2_bulkfree"] = []
                # HAMMER2 makes deleted blocks reusable after two bulkfree passes.
                for _ in range(2):
                    reclaimed = subprocess.run(
                        ["/sbin/hammer2", "bulkfree", str(self.mountpoint)],
                        capture_output=True, text=True, timeout=self.options.timeout,
                    )
                    evidence["hammer2_bulkfree"].append({
                        "exit": reclaimed.returncode, "space": space_bytes(self.mountpoint),
                        "output": (reclaimed.stdout + reclaimed.stderr)[-4096:],
                    })
                    self.save()
                    reclaimed.check_returncode()
            evidence["after_freeing"] = space_bytes(self.mountpoint)
            with (self.mountpoint / "written-after-freeing.bin").open("xb") as stream:
                stream.write(self.payload)
                stream.flush()
                os.fsync(stream.fileno())
            db.execute("INSERT INTO profile VALUES (?, ?)", ("recovered", self.payload))
            db.commit()
            self.check_storage_rows(db, recovered=True)
        self.sync_dir(self.mountpoint)

    def check_storage_rows(self, db, recovered):
        rows = dict(db.execute("SELECT key, value FROM profile WHERE key IN (?, ?, ?)",
                               ("密碼", "aborted", "recovered")))
        expected = {"密碼": self.payload}
        if recovered:
            expected["recovered"] = self.payload
        if rows != expected:
            raise AssertionError("SQLite contents differ after storage exhaustion")

    def verify_storage_recovery(self):
        self.verify()
        if (self.mountpoint / "written-after-freeing.bin").read_bytes() != self.payload:
            raise AssertionError("File written after freeing space differs after reopen")
        with closing(sqlite3.connect(self.mountpoint / "browser-profile.sqlite")) as db:
            self.check_storage_rows(db, recovered=True)
        if (self.mountpoint / "owned-enospc-filler").exists():
            raise AssertionError("The removed filler reappeared after reopen")

    def verify_sqlite_full(self):
        evidence = self.result["full_storage"]
        if evidence["sqlite_writer_exit"] != 0 or evidence.get("sqlite_error") != "SQLITE_FULL":
            raise AssertionError("SQLite writer did not report SQLITE_FULL; see full_storage evidence")

    def run_full_storage(self):
        self.result["suite"] = "file-container-full-storage"
        faulthandler.enable()
        try:
            for name, function in [
                ("create", self.create), ("unlock", self.mount),
                ("baseline-file-and-wal", self.write_workload),
                ("enospc-and-resumed-writes", self.exhaust_storage),
                ("close", self.close), ("reopen", self.mount),
                ("persisted-files-and-sqlite", self.verify_storage_recovery), ("reclose", self.close),
                ("sqlite-full", self.verify_sqlite_full),
            ]:
                self.case(name, function)
            self.result["status"] = "passed"
        except Exception as error:
            self.result.update(status="failed", diagnostic=str(error))
        finally:
            self.finish()
        return self.result

    def finish(self):
        self.result["finished"] = time.time()
        self.result["duration_seconds"] = round(self.result["finished"] - self.result["started"], 3)
        self.result["counts"] = {name: sum(c["status"] == name for c in self.result["cases"])
                                 for name in ("passed", "failed", "skipped")}
        self.result["retained"] = True
        self.result["mount_present"] = os.path.ismount(self.mountpoint)
        self.save()

    def run(self):
        browser = None
        try:
            if getattr(self.options, "firefox", None):
                browser = BrowserProfile(self)
                self.result["firefox"] = {"path": str(self.options.firefox),
                                          "sha256": file_hash(self.options.firefox),
                                          "uid": browser.uid}
            hook = getattr(self.options, "session_close", False)
            payload = getattr(self.options, "payload", None)
            fat32 = getattr(self.options, "filesystem", None) == "fat32"
            dismount = getattr(self.options, "native_dismount", False)
            baseline = self.native_inventory() if dismount else None
            self.result["close_command"] = "session-close" if hook else "unmount"
            for name, function in [("create", self.create), ("no-overwrite", self.no_overwrite),
                                   ("unlock", self.mount)]:
                self.case(name, function)
            if fat32:
                self.case("application-io", skip="FAT32 exchange profile uses the synced ASCII file workload")
                self.case("file-io", self.write_lifecycle_file)
            else:
                self.case("application-io", self.write_workload)
                if browser:
                    self.case("firefox-profile-write", lambda: browser.exercise("write"))
                if payload:
                    self.case("payload-write", lambda: self.payload_phase("write"))
            for name, function in [
                ("duplicate", self.duplicate), ("aliased-duplicate", self.aliased_duplicate), ("busy", self.busy),
                ("close", self.close), ("wrong-password", self.incorrect),
                ("reopen", self.mount), ("persistence", self.verify), ("reclose", self.close),
            ]:
                self.case(name, function)
                if hook and name == "busy" and self.options.backend in DIRECTORIES:
                    self.case("mountpoint-is-not-source", self.reject_mountpoint_as_source)
                if (hook and name == "busy" and platform.system() == "Linux"
                        and self.options.backend not in DIRECTORIES and not self.options.unprivileged):
                    self.case("replaced-source", self.replaced_source)
                if browser and name == "persistence":
                    self.case("firefox-profile-read", lambda: browser.exercise("read"))
                if payload and name == "persistence":
                    self.case("payload-append", lambda: self.payload_phase("append"))
            if payload:
                for label in ("payload", "payload-repeat"):
                    self.case(f"{label}-reopen", self.mount)
                    self.case(f"{label}-verify", lambda: self.payload_phase("verify"))
                    self.case(f"{label}-close", self.close)
            if dismount:
                self.case("dismount-open", self.mount)
                self.case("native-dismount", self.native_dismount)
                self.case("close-after-native-dismount", self.close)
                self.case("reopen-after-native-dismount", self.mount)
                self.case("persistence-after-native-dismount", self.verify_native_dismount)
                self.case("close-reopened-by-source", lambda: self.close(by_source=True))
                if self.native_inventory() != baseline:
                    raise AssertionError("Native storage inventory changed after dismount recovery")
            self.result["status"] = "passed"
        except Exception as error:
            self.result.update(status="failed", diagnostic=str(error))
        finally:
            if browser:
                browser.close()
            self.finish()
        return self.result


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", type=Path, required=True, help="Exact CLI artifact; never search PATH")
    parser.add_argument("--backend", choices=sorted(BACKENDS), required=True)
    parser.add_argument("--cipher", choices=["aes", "serpent", "twofish"])
    parser.add_argument("--filesystem", choices=["hammer2", "fat32"],
                        help="Select the DragonFly VeraCrypt create profile. FAT32 tests synced ASCII files.")
    parser.add_argument("--native-dismount", action="store_true",
                        help="Exercise recovery after a native unmount of the owned DragonFly VeraCrypt fixture")
    parser.add_argument("--native-folder-authorization", action="store_true",
                        help="Authorize native DragonFly directory operations with sudo -n; Go/Cryptomator create and all payload I/O stay in the login session")
    parser.add_argument("--root", default="/tmp", help="Existing parent; a new private child is always allocated")
    parser.add_argument("--report-root", type=Path,
                        help="Separate existing parent for reports/logs, outside the filesystem being exhausted")
    parser.add_argument("--mount-root", type=Path,
                        help="Separate existing parent for owned directory mountpoints/aliases when testing a backing filesystem")
    parser.add_argument("--size-gb", default="0.25")
    parser.add_argument("--timeout", type=float, default=240)
    parser.add_argument("--commit", help="Source SHA supplied by the verified build coordinator")
    parser.add_argument("--firefox", type=Path, help="Run a fresh headless Firefox profile on the encrypted mount as the login user")
    parser.add_argument("--payload", type=Path,
                        help="Directory containing bitcoin.pdf, ethereum.pdf, transformer.pdf (or legacy lamport.pdf), and page.txt")
    parser.add_argument("--unprivileged", action="store_true", help="Use Linux's explicit VeraCrypt user route")
    parser.add_argument("--auto-detect", action="store_true",
                        help="Use --type auto for mount/unmount while creating the explicitly selected format")
    parser.add_argument("--session-close", action="store_true",
                        help="Use the opt-in bounded close hook for this owned fixture")
    parser.add_argument("--full-storage", action="store_true",
                        help="Run the bounded ENOSPC and recovery workload on a new file container")
    options = parser.parse_args(argv)
    if options.report_root:
        options.report_root = options.report_root.resolve()
        if not options.report_root.is_dir():
            parser.error("--report-root requires an existing report parent")
    if options.mount_root:
        options.mount_root = options.mount_root.resolve()
        if options.backend not in DIRECTORIES or not options.mount_root.is_dir():
            parser.error("--mount-root requires a directory backend and an existing mountpoint parent")
    if (options.filesystem or options.native_dismount) and not (
            platform.system() == "DragonFly" and options.backend == "veracrypt" and not options.unprivileged):
        parser.error("--filesystem and --native-dismount require native DragonFly VeraCrypt")
    if options.filesystem == "fat32" and (options.firefox or options.payload or options.full_storage):
        parser.error("The FAT32 exchange suite uses its own file workload")
    if options.native_dismount and (options.full_storage or options.session_close):
        parser.error("Native dismount recovery requires the ordinary lifecycle suite")
    validate_full_storage(parser, options)
    if options.session_close and platform.system() == "Darwin":
        parser.error("--session-close is available on Linux and BSD")
    options.binary = options.binary.resolve()
    if not options.binary.is_file() or not os.access(options.binary, os.X_OK):
        parser.error("--binary must name an existing executable artifact")
    if options.native_folder_authorization:
        if platform.system() != "DragonFly" or options.backend not in {"gocryptfs", "cryfs", "cryptomator"} or os.geteuid() == 0:
            parser.error("--native-folder-authorization requires DragonFly directory tests as the login user")
        try:
            options.binary = administrator_executable(options.binary)
            sudo = shutil.which("sudo", path="/usr/local/bin:/usr/bin:/bin")
            if not sudo:
                raise ValueError("sudo is required for the selected native folder test route")
            options.native_folder_sudo = administrator_executable(sudo)
        except (OSError, ValueError) as error:
            parser.error(str(error))
    if options.payload:
        options.payload = options.payload.resolve()
        if not options.payload.is_dir():
            parser.error("--payload requires an existing directory")
    if options.firefox:
        options.firefox = options.firefox.resolve()
        if not options.firefox.is_file() or not os.access(options.firefox, os.X_OK):
            parser.error("--firefox requires an executable Firefox")
        if os.geteuid() == 0:
            options.firefox_account = firefox_login_account()
            supported = PRIVILEGED_FIREFOX_BACKENDS.get(platform.system(), ())
            if options.backend not in supported or options.unprivileged or not options.firefox_account:
                parser.error("Privileged --firefox tests require sudo or doas from a login user and a supported native backend")
    if options.backend in DIRECTORIES and options.cipher:
        parser.error("Directory backend profiles do not accept --cipher")
    if options.timeout <= 0:
        parser.error("--timeout must be positive")
    if options.unprivileged and options.backend != "veracrypt":
        parser.error("--unprivileged is only for the Linux VeraCrypt user route")
    if platform.system() != "Darwin" and options.backend not in DIRECTORIES and not options.unprivileged and os.geteuid() != 0:
        parser.error("Native container tests require running this script as root; it never supplies sudo credentials")
    if options.backend in {"gocryptfs", "cryfs", "cryptomator"} and os.geteuid() == 0:
        parser.error("Userspace directory tests must run as the login user")
    return options


def main(argv=None):
    try:
        suite = Suite(parse_args(argv))
        result = suite.run_full_storage() if suite.options.full_storage else suite.run()
        print(json.dumps({"schema": SCHEMA, "status": result["status"], "backend": result["backend"],
                          "counts": result["counts"], "duration_seconds": result["duration_seconds"],
                          "result": str(suite.report_root / "result.json"), "diagnostic": result.get("diagnostic")}))
        return 0 if result["status"] == "passed" else 1
    except (OSError, ValueError) as error:
        print(json.dumps({"schema": SCHEMA, "status": "blocked", "diagnostic": str(error)}))
        return 2


if __name__ == "__main__":
    sys.exit(main())
