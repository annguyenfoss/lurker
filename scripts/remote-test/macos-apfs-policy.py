#!/usr/bin/env python3
"""Native ownership-policy control on a new disposable APFS image (Buran only).

Run under the remote runner's host lock. Never changes a mounted root's mode,
uses physical devices, forces teardown, or persists a password. Failures retain
the image and report its current attachments for reconciliation.
"""
import hashlib
import json
import os
from pathlib import Path
import plistlib
import secrets
import stat
import subprocess
import sys
import tempfile
import time


def main():
    assert sys.platform == "darwin" and os.getuid() == os.geteuid() == 501
    assert os.environ.get("LURKER_TEST_JOB_DIR"), "requires serialized remote runner"
    os.umask(0o022)
    root = Path(tempfile.mkdtemp(prefix="lurker-apfs-policy-", dir="/private/tmp"))
    # Searchable from the unrelated account, while fixture files remain private.
    root.chmod(0o711)
    point, image = root / "mount", root / "image.dmg"
    point.mkdir(mode=0o755)
    receipt = root / "result.json"
    result = {"status": "running", "root": str(root), "pid": os.getpid(),
              "source_commit": os.environ["LURKER_TEST_SOURCE_COMMIT"],
              "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "started": time.time(), "commands": [], "cases": []}

    def save():
        temporary = receipt.with_suffix(".tmp")
        temporary.write_text(json.dumps(result, indent=2) + "\n")
        os.replace(temporary, receipt)

    def run(argv, data=None, expected=0, timeout=70):
        argv = list(map(str, argv))
        completed = subprocess.run(argv, input=data, capture_output=True, timeout=timeout,
                                   env={"PATH": "/usr/bin:/bin:/usr/sbin:/sbin", "LC_ALL": "C"})
        result["commands"].append({"argv": argv, "exit": completed.returncode,
                                   "stdout": completed.stdout.decode(errors="replace"),
                                   "stderr": completed.stderr.decode(errors="replace")})
        save()
        if expected is not None and completed.returncode != expected:
            raise RuntimeError(f"{argv[0]} exit {completed.returncode}")
        return completed

    def foreign(tool, path):
        # Only administrator-controlled OS tools run via sudo. The Python
        # controller never runs elevated, and UID/EUID/groups are captured.
        script = 'cd /; /usr/bin/id; printf "DATA\\n"; exec "$@"'
        return run(["/usr/bin/sudo", "-n", "-u", "nobody", "/usr/bin/env", "-i",
                    "PATH=/usr/bin:/bin:/usr/sbin:/sbin", "LC_ALL=C", "/bin/sh", "-c",
                    script, "apfs-policy-foreign", tool, path], expected=None)

    def durable(path, data, mode):
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, mode)
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())

    def syncdir(path):
        fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)

    def identity():
        assert os.path.ismount(point)
        info = plistlib.loads(run(["/usr/sbin/diskutil", "info", "-plist", point]).stdout)
        assert info["FilesystemType"] == "apfs" and info["MountPoint"] == str(point)
        assert info["WritableVolume"] and info["WritableMedia"]
        return {"disk": info["DeviceIdentifier"], "uuid": info["VolumeUUID"],
                "owners": info["GlobalPermissionsEnabled"], "root_mode": oct(stat.S_IMODE(point.stat().st_mode)),
                "mounts": run(["/sbin/mount"]).stdout.decode()}

    def probe(policy, create=False):
        native = identity()
        if create:
            durable(point / "public", b"public native control\n", 0o644)
            durable(point / "secret", b"private native control\n", 0o600)
            (point / "private").mkdir(mode=0o700)
            (point / "empty").mkdir()
            os.rmdir(point / "empty")
            durable(point / "remove", b"delete\n", 0o600)
            os.rename(point / "remove", point / "renamed")
            os.unlink(point / "renamed")
            syncdir(point)
        assert (point / "secret").read_bytes() == b"private native control\n"
        assert not any((point / p).exists() for p in ["remove", "renamed", "empty"])
        public = foreign("/bin/cat", point / "public")
        private = foreign("/bin/cat", point / "secret")
        write = foreign("/usr/bin/touch", point / "private/foreign")
        assert public.returncode == 0, "searchable ancestry/public positive control failed"
        assert b"uid=4294967294(nobody)" in public.stdout
        if policy == "off":
            assert private.returncode == write.returncode == 0 and not native["owners"]
            os.unlink(point / "private/foreign")
        else:
            assert native["owners"] and private.returncode != 0 and write.returncode != 0
            assert b"Permission denied" in private.stderr and b"Permission denied" in write.stderr
        result["cases"].append({"policy": policy, "native": native,
                                 "caller_uid": os.getuid(), "caller_euid": os.geteuid(),
                                 "public_exit": public.returncode, "secret_exit": private.returncode,
                                 "private_write_exit": write.returncode, "deleted_absent": True,
                                 "secret_sha256": hashlib.sha256((point / "secret").read_bytes()).hexdigest()})
        save()
        return native

    save()
    try:
        result["boot_before"] = run(["/usr/sbin/sysctl", "-n", "kern.boottime"]).stdout.decode()
        run(["/usr/bin/id"])
        durable(root / "public-host", b"host public\n", 0o644)
        durable(root / "private-host", b"host private\n", 0o600)
        assert foreign("/bin/cat", root / "public-host").returncode == 0
        assert foreign("/bin/cat", root / "private-host").returncode != 0
        password = secrets.token_urlsafe(30).encode() + b"\0"
        run(["/usr/bin/hdiutil", "create", "-size", "256m", "-fs", "APFS", "-volname",
             "LurkerPolicy", "-encryption", "AES-256", "-stdinpass", image], password)
        # Create caller-owned files with owners enabled. Objects first created
        # under noowners may persist Darwin's UID99 "current user" sentinel;
        # remounting must preserve that existing metadata, not silently chown it.
        for index, policy in enumerate(["on", "off", "on", "on"]):
            run(["/usr/bin/hdiutil", "attach", "-plist", "-stdinpass", "-nobrowse",
                 "-owners", policy, "-mountpoint", point, image], password)
            native = probe(policy, create=index == 0)
            if index == 2:
                # Same APFS filesystem through the separately used diskutil
                # mount interface; ownership policy is passed directly to mount.
                run(["/usr/sbin/diskutil", "unmount", native["disk"]])
                run(["/usr/sbin/diskutil", "mount", "nobrowse", "-mountOptions", "owners",
                     "-mountPoint", point, native["disk"]])
                probe("on-diskutil")
            run(["/usr/bin/hdiutil", "detach", point])
            assert not os.path.ismount(point)
        result["boot_after"] = run(["/usr/sbin/sysctl", "-n", "kern.boottime"]).stdout.decode()
        assert result["boot_before"] == result["boot_after"]
        result["status"] = "passed-native-policy-control"
    except Exception as error:
        result.update(status="failed-retained", error=repr(error))
        run(["/usr/bin/hdiutil", "info"], expected=None)
    finally:
        save()
    print(json.dumps({"status": result["status"], "receipt": str(receipt)}))
    return 0 if result["status"] == "passed-native-policy-control" else 1


if __name__ == "__main__":
    sys.exit(main())
