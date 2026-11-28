#!/usr/bin/env python3
"""Small installed-product APFS owners-on privacy and normal-reopen regression."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import plistlib
import secrets
import subprocess
import sys
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--binary", type=Path, required=True)
parser.add_argument("--sha256", required=True)
parser.add_argument("--product-commit", required=True)
parser.add_argument("--payload-dir", type=Path, required=True)
args = parser.parse_args()
assert sys.platform == "darwin" and os.getuid() == os.geteuid() == 501
assert hashlib.file_digest(args.binary.open("rb"), "sha256").hexdigest() == args.sha256
spec = importlib.util.spec_from_file_location("common", Path(__file__).parents[1] / "test-filesystem-cli.py")
common = importlib.util.module_from_spec(spec)
spec.loader.exec_module(common)
os.umask(0o022)
root = Path(tempfile.mkdtemp(prefix="lurker-apfs-product-", dir="/private/tmp"))
root.chmod(0o711)
point, source = root / "mount", root / "encrypted.dmg"
point.mkdir(mode=0o700)
password = "Lurker9!" + secrets.token_urlsafe(24)
expected = common.load_payload(args.payload_dir)
result = {"status": "running", "harness_commit": os.environ["LURKER_TEST_SOURCE_COMMIT"],
          "product_commit": args.product_commit, "cli_sha256": args.sha256, "root": str(root),
          "source": str(source), "point": str(point), "cases": [], "cycles": []}
receipt = root / "result.json"


def save():
    common.atomic_json(receipt, result)


def cli(action, operands):
    log = root / f"{len(result['cases'])}-{action}.log"
    value = common.terminal([str(args.binary), action, "--type", "apple", "--color=never", *map(str, operands)],
                            password, 120, log)
    result["cases"].append({"action": action, "log": str(log), **value})
    save()
    assert value["exit_code"] == 0 and not value["timed_out"]


def foreign(tool, path):
    p = subprocess.run(["/usr/bin/sudo", "-n", "-u", "nobody", "/usr/bin/env", "-i",
        "PATH=/usr/bin:/bin:/usr/sbin:/sbin", "/bin/sh", "-c", 'cd /; /usr/bin/id; exec "$@"',
        "foreign-apfs", tool, str(path)], capture_output=True, text=True, timeout=15, cwd="/")
    value = {"tool": tool, "path": str(path), "exit": p.returncode, "stdout": p.stdout, "stderr": p.stderr}
    assert "uid=4294967294(nobody)" in p.stdout
    return value


def durable(path, data, mode):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, mode)
    with os.fdopen(fd, "wb") as file:
        file.write(data)
        file.flush()
        os.fsync(file.fileno())


try:
    cli("create", [source, "0.25"])
    for index, phase in enumerate(["write", "append", "verify"]):
        cli("mount", [source, point])
        p = subprocess.run(["/usr/sbin/diskutil", "info", "-plist", str(point)], capture_output=True, timeout=15)
        assert p.returncode == 0
        info = plistlib.loads(p.stdout)
        assert info["FilesystemType"] == "apfs" and info["GlobalPermissionsEnabled"]
        assert info["WritableVolume"] and info["WritableMedia"] and info["MountPoint"] == str(point)
        root_before = point.stat()
        assert root_before.st_mode & 0o001 and all(path.stat().st_mode & 0o001 for path in point.parents)
        result.update(common.bounded_payload_call(lambda: common.payload_phase(point, expected, phase), 45))
        if phase == "append":
            expected["page.txt"] += common.APPEND
            expected["second.txt"] = common.SECOND
        if index == 0:
            durable(point / "public", b"public ancestry control\n", 0o644)
            durable(point / "protected", b"private APFS product canary\n", 0o600)
            (point / "private").mkdir(mode=0o700)
            (point / "remove").mkdir()
            os.rename(point / "remove", point / "renamed")
            os.rmdir(point / "renamed")
            fd = os.open(point, os.O_RDONLY | os.O_DIRECTORY)
            try:
                os.fsync(fd)
            finally:
                os.close(fd)
        assert (point / "protected").read_bytes() == b"private APFS product canary\n"
        assert (point / "protected").stat().st_uid == 501
        public, private, write = foreign("/bin/cat", point / "public"), foreign("/bin/cat", point / "protected"), foreign("/usr/bin/touch", point / "private/foreign")
        assert public["exit"] == 0 and "public ancestry control" in public["stdout"]
        assert private["exit"] != 0 and write["exit"] != 0
        assert "Permission denied" in private["stderr"] and "Permission denied" in write["stderr"]
        assert not any((point / name).exists() for name in ["remove", "renamed", "private/foreign"])
        assert point.stat().st_mode == root_before.st_mode
        result["cycles"].append({"owners": info["GlobalPermissionsEnabled"], "uuid": info["VolumeUUID"],
            "root_mode_unchanged": oct(root_before.st_mode & 0o777), "caller_uid": os.getuid(), "caller_euid": os.geteuid(),
            "foreign_public": public, "foreign_private": private, "foreign_write": write,
            "protected_sha256": common.file_hash(point / "protected"), "deleted_absence": True})
        save()
        cli("unmount", [source])
        assert not os.path.ismount(point)
    result["status"] = "passed-installed-apfs-owners-privacy"
except Exception as error:
    result.update(status="failed-retained", error=repr(error))
finally:
    result["mount_remaining"] = os.path.ismount(point)
    save()
print(json.dumps({"status": result["status"], "receipt": str(receipt), "mount_remaining": result["mount_remaining"]}))
sys.exit(0 if result["status"].startswith("passed-") else 1)
