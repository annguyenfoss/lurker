#!/usr/bin/env python3
"""Attribute the assigned ext4/gocryptfs and exFAT/CryFS syscall boundaries.

Fresh file fixtures only, under the existing runner host lock. Direct-engine
controls keep their actual patch/artifact identity; they are not automatically
called unmodified-upstream controls. Failed namespace entries are preserved.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import secrets
import subprocess
import sys
import tempfile
import time


APP = Path("/usr/local/libexec/lurker-qualification/native-fresh-20261127-macos-renewed-package/Lurker.app")
DRIVERS = Path("/usr/local/libexec/lurker-filesystems")
HASHES = {
    "cli": "4054078be9a26388be0d5c7ccfadb9b4a3e610eefc691e40cfdbf95c4974dc54",
    "ext4": "4d9c707622f1744a9860fc0c782587b76e66cc2346823c3c940097c3785904d8",
    "exfat": "c11f6960a81e52c37e43d6655d2339796d24cf783e1383385a8700e3fa599a73",
    "gocryptfs": "a41e5a377a8ba31d3f1c1809b160a838ed3ffa7b7406561f868592fce2d2c578",
}


def digest(path):
    return hashlib.file_digest(Path(path).open("rb"), "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("filesystem", choices=["ext4", "exfat"])
    parser.add_argument("--backing-noapplexattr", action="store_true",
                        help="documented macFUSE option; new disposable backing only")
    parser.add_argument("--direct-engine", type=Path)
    parser.add_argument("--direct-engine-sha256")
    parser.add_argument("--direct-only", action="store_true")
    parser.add_argument("--followup-engine", type=Path,
                        help="Pristine gocryptfs native control reopens the exact CLI-created ciphertext")
    parser.add_argument("--followup-engine-sha256")
    parser.add_argument("--app", type=Path, help="Exact frozen candidate app instead of the initial baseline")
    parser.add_argument("--cli-sha256")
    parser.add_argument("--packaged-engine-sha256")
    parser.add_argument("--product-commit")
    parser.add_argument("--desktop-test", type=Path, help="Same-source protected callback test executable")
    parser.add_argument("--payload-dir", type=Path)
    args = parser.parse_args()
    assert sys.platform == "darwin" and os.getuid() == os.geteuid() == 501
    assert os.environ.get("LURKER_TEST_JOB_DIR"), "requires serialized runner"
    os.umask(0o022)
    os.environ["PATH"] = "/usr/bin:/bin:/usr/sbin:/sbin"
    os.environ["LC_ALL"] = "C"
    for key in list(os.environ):
        if key.startswith(("DYLD_", "LURKER_BACKEND_")):
            del os.environ[key]
    backend = "gocryptfs" if args.filesystem == "ext4" else "cryfs"
    assert bool(args.followup_engine) == bool(args.followup_engine_sha256)
    if args.followup_engine:
        assert backend == "gocryptfs" and not args.direct_only
        assert digest(args.followup_engine) == args.followup_engine_sha256
    candidate = args.app or APP
    assert bool(args.app) == bool(args.cli_sha256) == bool(args.packaged_engine_sha256) == bool(args.product_commit)
    assert not args.desktop_test or (args.app and args.payload_dir)
    binary = candidate / "Contents/MacOS/lurker"
    engine = candidate / "Contents/Helpers/backends" / backend
    # Package layout is resolved explicitly, never by PATH/developer overrides.
    if not engine.exists():
        engine = candidate / "Contents/Helpers" / backend
    assert digest(binary) == (args.cli_sha256 or HASHES["cli"])
    if args.packaged_engine_sha256:
        assert digest(engine) == args.packaged_engine_sha256
    assert bool(args.direct_engine) == bool(args.direct_engine_sha256)
    if args.direct_engine:
        engine = args.direct_engine.resolve(strict=True)
        assert digest(engine) == args.direct_engine_sha256
    elif backend in HASHES and not args.app:
        assert digest(engine) == HASHES[backend]
    driver = DRIVERS / ("fuse-ext2-macfuse" if backend == "gocryptfs" else "fuse-exfat-macfuse")
    assert digest(driver) == HASHES[args.filesystem]
    spec = importlib.util.spec_from_file_location("cli_harness", Path(__file__).parents[1] / "test-filesystem-cli.py")
    harness = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(harness)
    root = Path(tempfile.mkdtemp(prefix="lurker-boundary-" + args.filesystem + "-", dir="/private/tmp"))
    backing = root / "backing"
    backing.mkdir(mode=0o700)
    image = root / "backing.dmg"
    result = {"status": "running", "root": str(root), "started": time.time(),
              "controller_commit": os.environ["LURKER_TEST_SOURCE_COMMIT"],
              "product_commit": args.product_commit or "025f558499695a9962ff9754ee9663c0ba7bc95e",
              "controller_sha256": digest(__file__), "uid": os.getuid(), "euid": os.geteuid(),
              "backend": backend, "filesystem": args.filesystem,
              "backing_noapplexattr": args.backing_noapplexattr,
              "engine": str(engine), "engine_sha256": digest(engine),
              "driver_sha256": digest(driver), "commands": [], "cases": []}
    receipt = root / "result.json"

    def save():
        temporary = receipt.with_suffix(".tmp")
        temporary.write_text(json.dumps(result, indent=2) + "\n")
        temporary.replace(receipt)

    def run(argv, data=None, expected=0, timeout=100, env=None):
        argv = list(map(str, argv))
        value = subprocess.run(argv, input=data, capture_output=True, timeout=timeout, env=env)
        result["commands"].append({"argv": argv, "exit": value.returncode,
                                   "stdout": value.stdout.decode(errors="replace"),
                                   "stderr": value.stderr.decode(errors="replace")})
        save()
        if expected is not None and value.returncode != expected:
            raise RuntimeError(f"{argv[0]} exit {value.returncode}")
        return value

    def mounted(point, process):
        deadline = time.monotonic() + 35
        while not os.path.ismount(point):
            if process.poll() is not None:
                raise RuntimeError(f"owned driver/engine exited {process.returncode} before mount")
            if time.monotonic() >= deadline:
                raise RuntimeError(f"owned mount startup timed out; process {process.pid} retained")
            time.sleep(0.1)
        rows = run(["/sbin/mount"]).stdout.decode().splitlines()
        row = next(row for row in rows if " on " + str(point) + " (" in row)
        assert "macfuse" in row or ("fuse-t" in row and "fskit" in row)
        return {"row": row, "st_dev": point.stat().st_dev}

    def payload_probe(point):
        # Each syscall is recorded independently; metadata after an error is
        # evidence only and cannot retroactively make that syscall successful.
        rows = []

        def operation(label, fn):
            try:
                fn()
                rows.append({"operation": label, "errno": 0})
                return True
            except OSError as error:
                rows.append({"operation": label, "errno": error.errno, "error": str(error)})
                return False

        def durable(path, data):
            with path.open("xb") as stream:
                stream.write(data)
                stream.flush()
                os.fsync(stream.fileno())

        def syncdir(path):
            fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
            try:
                os.fsync(fd)
            finally:
                os.close(fd)

        assert os.path.ismount(point)
        operation("protected-create-write-fsync", lambda: durable(point / "protected", b"protected namespace canary\n"))
        directory = point / "Lurker namespace proof"
        made = operation("mkdir-0755", lambda: directory.mkdir(mode=0o755))
        if made or directory.is_dir():
            operation("chmod-0755", lambda: os.chmod(directory, 0o755))
            operation("chmod-0700", lambda: os.chmod(directory, 0o700))
            operation("chmod-0755-restore", lambda: os.chmod(directory, 0o755))
            empty = directory / "remove-me"
            if operation("mkdir-empty-0700", lambda: empty.mkdir(mode=0o700)):
                operation("rmdir-empty", lambda: os.rmdir(empty))
            operation("create-file-fsync", lambda: durable(directory / "file", b"rename canary\n"))
            if operation("mkdir-parent", lambda: (directory / "parent").mkdir()):
                operation("rename-file-cross-parent", lambda: os.rename(directory / "file", directory / "parent/renamed"))
                operation("unlink-file", lambda: os.unlink(directory / "parent/renamed"))
                operation("rename-directory", lambda: os.rename(directory / "parent", directory / "parent-renamed"))
                operation("rmdir-parent", lambda: os.rmdir(directory / "parent-renamed"))
            operation("fsync-directory", lambda: syncdir(directory))
        operation("fsync-root", lambda: syncdir(point))
        return {"syscalls": rows, "plaintext_names": sorted(str(p.relative_to(point)) for p in point.rglob("*")),
                "protected_sha256": digest(point / "protected") if (point / "protected").is_file() else None}

    driver_process = None
    try:
        result["boot"] = run(["/usr/sbin/sysctl", "-n", "kern.boottime"]).stdout.decode()
        if args.filesystem == "ext4":
            with image.open("xb") as stream:
                stream.truncate(512 * 1024**2)
            seed = root / "seed"
            seed.mkdir(mode=0o700)
            run(["/opt/homebrew/opt/e2fsprogs/sbin/mkfs.ext4", "-F", "-E", "root_owner=501:20", "-d", seed, image])
            argv = [driver, image, backing, "-o", "rw+,debug"]
        else:
            # OS formatter, same native macFUSE backing transport. With no
            # partition map the exFAT boot record starts at byte0, not at a
            # guessed physical-device offset. Keep this formatter identity.
            run(["/usr/bin/hdiutil", "create", "-size", "512m", "-layout", "NONE",
                 "-fs", "exFAT", image])
            argv = [driver, "-d", "-o", "rw,uid=501,gid=20,umask=077,fmask=177,dmask=077", image, backing]
        if args.backing_noapplexattr:
            option_index = argv.index("-o") + 1
            argv[option_index] += ",noapplexattr"
        with image.open("rb") as stream:
            head = stream.read(4096)
        assert (head[1080:1082] == b"\x53\xef" if args.filesystem == "ext4" else head[3:11] == b"EXFAT   ")
        with (root / "backing-driver.log").open("wb") as output:
            driver_process = subprocess.Popen(list(map(str, argv)), stdout=output, stderr=output, start_new_session=True)
        result["driver_pid"] = driver_process.pid
        result["backing_native"] = mounted(backing, driver_process)
        direct_route = "direct-engine" if args.direct_engine else "direct-packaged-engine"
        routes = ["direct-engine"] if args.direct_only else ["product", direct_route]
        for route in routes:
            vault = backing / route
            point = root / route
            point.mkdir(mode=0o700)
            password = secrets.token_urlsafe(30)
            case = {"route": route, "vault": str(vault), "point": str(point), "cli": []}
            result["cases"].append(case)

            def cli(action, operands):
                log = root / f"{route}-{len(case['cli'])}-{action}.log"
                value = harness.terminal([str(binary), action, "--type", backend, "--color=never", *map(str, operands)],
                                         password, 120, log)
                case["cli"].append({"action": action, "log": str(log), **value})
                save()
                assert not value["timed_out"] and value["exit_code"] == 0

            if route == "product":
                cli("create", [vault])
            else:
                vault.mkdir(mode=0o700)
                if backend == "gocryptfs":
                    run([engine, "-q", "-init", "-scryptn", "16", "-passfile", "/dev/stdin", vault], password.encode() + b"\n")
            for phase in ["probe", "reopen"]:
                process = None
                if route == "product":
                    cli("mount", [vault, point])
                    assert os.path.ismount(point)
                    case[phase + "_native"] = mounted(point, None)
                else:
                    argv = ([engine, "-fg", "-fusedebug", "-passfile", "/dev/stdin", vault, point]
                            if backend == "gocryptfs" else [engine, "--foreground", "-o", "backend=fskit", vault, point])
                    env = dict(os.environ, CRYFS_FRONTEND="noninteractive", CRYFS_NO_UPDATE_CHECK="1")
                    with (root / f"direct-{phase}.log").open("wb") as output:
                        process = subprocess.Popen(list(map(str, argv)), stdin=subprocess.PIPE, stdout=output, stderr=output,
                                                   env=env, start_new_session=True)
                    process.stdin.write(password.encode() + b"\n")
                    process.stdin.close()
                    case[phase + "_pid"] = process.pid
                    case[phase + "_native"] = mounted(point, process)
                if phase == "probe":
                    case["workload"] = harness.bounded_payload_call(lambda: payload_probe(point), 60)
                else:
                    case["reopen"] = harness.bounded_payload_call(lambda: {
                        "protected_sha256": digest(point / "protected"),
                        "deleted_names_absent": not any((point / "Lurker namespace proof" / name).exists()
                            for name in ["file", "parent", "parent/renamed", "parent-renamed", "remove-me"]),
                        "plaintext_names": sorted(str(p.relative_to(point)) for p in point.rglob("*"))}, 45)
                    assert case["reopen"]["protected_sha256"] == case["workload"]["protected_sha256"]
                save()
                if route == "product":
                    cli("unmount", [point])
                else:
                    # Retry only ordinary transient busy after rechecking that
                    # this exact owned process and mount are still present.
                    value = run(["/sbin/umount", point], expected=None)
                    if value.returncode and os.path.ismount(point) and process.poll() is None:
                        time.sleep(0.3)
                        run(["/sbin/umount", point])
                    case[phase + "_worker_exit"] = process.wait(timeout=25)
                    assert process.returncode == 0
                assert not os.path.ismount(point)
            if route == "product" and args.followup_engine:
                # Preserve the exact FSKit-created ciphertext, including sidecars.
                # The unchanged upstream dependency chooses macFUSE, independently
                # of the packaged Go-FUSE adapter. Never call this an FSKit mount.
                followup = {"binary": str(args.followup_engine), "sha256": args.followup_engine_sha256,
                            "scope": "same ciphertext/backing; pristine upstream macFUSE plaintext, not FSKit"}
                case["pristine_followup"] = followup
                expected_presence = {}
                for phase in ["probe", "reopen"]:
                    with (root / f"pristine-followup-{phase}.log").open("wb") as output:
                        process = subprocess.Popen([str(args.followup_engine), "-fg", "-fusedebug",
                            "-passfile", "/dev/stdin", str(vault), str(point)], stdin=subprocess.PIPE,
                            stdout=output, stderr=output, start_new_session=True)
                    process.stdin.write(password.encode() + b"\n")
                    process.stdin.close()
                    followup[phase + "_pid"] = process.pid
                    followup[phase + "_native"] = mounted(point, process)
                    assert " (macfuse," in followup[phase + "_native"]["row"]
                    assert digest(point / "protected") == case["workload"]["protected_sha256"]
                    if phase == "probe":
                        rows = []
                        followup["rmdir"] = rows
                        for name in ["remove-me", "parent-renamed", "pristine-new-empty"]:
                            target = point / "Lurker namespace proof" / name
                            existed = target.exists()
                            if not existed:
                                target.mkdir(mode=0o700)
                            try:
                                target.rmdir()
                                code = 0
                            except OSError as error:
                                code = error.errno
                            rows.append({"name": name, "existed_before_operation": existed,
                                         "errno": code, "exists_after": target.exists()})
                            expected_presence[name] = target.exists()
                        followup["protected_sha256"] = digest(point / "protected")
                    else:
                        followup["reopen_presence"] = {name: (point / "Lurker namespace proof" / name).exists()
                                                       for name in expected_presence}
                        assert followup["reopen_presence"] == expected_presence
                        followup["reopen_protected_sha256"] = digest(point / "protected")
                    save()
                    run(["/sbin/umount", point])
                    followup[phase + "_worker_exit"] = process.wait(timeout=25)
                    assert process.returncode == 0 and not os.path.ismount(point)
            case["ciphertext_names"] = sorted(str(p.relative_to(vault)) for p in vault.rglob("*"))
            save()
        if args.desktop_test:
            test = args.desktop_test.resolve(strict=True)
            for path in [test, *test.parents]:
                st = path.stat()
                assert st.st_uid == 0 and not st.st_mode & 0o022
            env = dict(os.environ, LURKER_DESKTOP_NATIVE_TEST="1", LURKER_DESKTOP_NATIVE_ROOT=str(backing),
                LURKER_DESKTOP_NATIVE_HELPER=str(candidate / "Contents/MacOS/lurker-helper"),
                LURKER_DESKTOP_NATIVE_FORMAT=backend, LURKER_DESKTOP_NATIVE_EXPECT_UID="501",
                LURKER_DESKTOP_NATIVE_PAYLOAD_DIR=str(args.payload_dir),
                LURKER_DESKTOP_NATIVE_RETAIN_CLOSED_FIXTURE="1")
            env.pop("LURKER_DESKTOP_NATIVE_FILESYSTEM", None)
            value = run([test, "--ignored", "--exact", "tests::native_gui_callbacks_create_mount_reopen_and_unmount",
                         "--nocapture", "--test-threads=1"], timeout=600, env=env)
            assert b"1 passed; 0 failed" in value.stdout
            hashes = {name: digest(args.payload_dir / name) for name in ["bitcoin.pdf", "ethereum.pdf", "transformer.pdf"]}
            hashes["page.txt"] = hashlib.sha256((args.payload_dir / "page.txt").read_bytes() + harness.APPEND).hexdigest()
            hashes["second.txt"] = hashlib.sha256(harness.SECOND).hexdigest()
            lines = value.stderr.decode(errors="replace").splitlines()
            for name, wanted in hashes.items():
                assert any(line.startswith(wanted + "  ") and line.endswith("/" + name) for line in lines)
            retained = [line.removeprefix("normally closed native GUI fixture retained: ") for line in lines
                        if line.startswith("normally closed native GUI fixture retained: ")]
            assert len(retained) == 1 and Path(retained[0]).parent == backing
            assert Path(retained[0]).is_dir() and not (Path(retained[0]) / "mount").is_mount()
            result["desktop_callback"] = {"retained_closed_fixture": retained[0], "status": "passed", "test_binary": str(test), "sha256": digest(test),
                "five_payload_sha256": hashes, "ciphertext_backing": result["backing_native"]}
            save()
        run(["/sbin/umount", backing])
        result["backing_worker_exit"] = driver_process.wait(timeout=25)
        assert driver_process.returncode == 0 and not os.path.ismount(backing)
        result["status"] = "diagnostic-completed"
    except Exception as error:
        result.update(status="failed-retained", error=repr(error))
    finally:
        result["backing_mounted"] = os.path.ismount(backing)
        result["backing_worker_exit_now"] = driver_process.poll() if driver_process else None
        save()
    print(json.dumps({"status": result["status"], "receipt": str(receipt)}))
    return 0 if result["status"] == "diagnostic-completed" else 1


if __name__ == "__main__":
    sys.exit(main())
