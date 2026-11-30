"""Preservation-only NTFS control with deliberate existing metadata; no privacy claim."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import traceback

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == "debian-core-01"
os.umask(0o077)
base = Path("/var/tmp/lurker-native-fresh-20261127-debian-storage/host-finish-20261128")
prior = json.loads((base / "ntfs-installed-1/result.json").read_text())
assert prior["status"] == "passed"
original = next(row for row in prior["cases"] if row["name"] == "native-luks1")
assert original["status"] == "passed" and not os.path.ismount(original["mountpoint"])
root = base / "old-ntfs-preservation-1"
root.mkdir(mode=0o700)
source = root / "old-volume.img"
key = Path(original["keyfile"])
mount = root / "mount"
mount.mkdir(mode=0o700)
sha = lambda p: hashlib.file_digest(open(p, "rb"), "sha256").hexdigest()
before_original = sha(original["source"])
shutil.copyfile(original["source"], source)
assert sha(source) == before_original
src = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("payload", src / "scripts/test-filesystem-cli.py")
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)
report = {"status": "running", "purpose": "preserve deliberate pre-existing metadata, not privacy",
          "product_commit": prior["product_commit"], "harness_commit": os.environ["LURKER_TEST_SOURCE_COMMIT"],
          "uid": os.getuid(), "euid": os.geteuid(), "source": str(source),
          "original_source": original["source"], "original_sha256": before_original, "commands": []}


def save():
    h.atomic_json(root / "result.json", report)


def operation(action):
    command = ["/usr/lib/lurker/bin/lurker", action, "--type", "auto", "--color=never"]
    command += ["--key-file", str(key), str(source), str(mount)] if action == "mount" else [str(mount)]
    name = str(len(report["commands"])) + "-" + action
    out, err = root / (name + ".stdout"), root / (name + ".stderr")
    with out.open("xb") as a, err.open("xb") as b:
        result = subprocess.run(command, stdout=a, stderr=b, timeout=180)
    report["commands"].append({"argv": command, "exit": result.returncode,
                               "stdout": str(out), "stderr": str(err)})
    save()
    assert result.returncode == 0, err.read_text()


def inventory():
    record = h.linux_mount_record(Path("/proc/self/mountinfo").read_text(), mount)
    assert record["mountpoint"] == str(mount) and record["filesystem"] == "ntfs3"
    assert "rw" in record["options"] and "rw" in record["superblock_options"]
    result = {}
    for path in [mount, *sorted(mount.rglob("*"))]:
        st = path.lstat()
        result[str(path.relative_to(mount))] = {"uid": st.st_uid, "gid": st.st_gid,
            "mode": oct(st.st_mode & 0o777), "inode": st.st_ino,
            "sha256": sha(path) if path.is_file() else None}
    return result


try:
    operation("mount")
    # This is deliberate old-fixture preparation as the ordinary owner, separated
    # from the fresh-root tests. No elevated chmod/chown is used anywhere.
    def prepare():
        mount.chmod(0o755)
        payload = mount / "Lurker payload"
        payload.chmod(0o751)
        (payload / "page.txt").chmod(0o604)
        marker = mount / "deliberate-old-metadata"
        with marker.open("xb") as stream:
            stream.write(b"Pre-existing deliberately permissive root metadata.\n")
            stream.flush()
            os.fsync(stream.fileno())
        marker.chmod(0o640)
        for p in (payload, mount):
            fd = os.open(p, os.O_RDONLY | os.O_DIRECTORY)
            try:
                os.fsync(fd)
            finally:
                os.close(fd)
        return inventory()
    report["recorded_metadata"] = h.bounded_payload_call(prepare, 45)
    assert report["recorded_metadata"]["."]["mode"] == "0o755"
    operation("unmount")
    assert not os.path.ismount(mount)
    for index in range(2):
        operation("mount")
        observed = h.bounded_payload_call(inventory, 45)
        assert observed == report["recorded_metadata"]
        report.setdefault("preservation_opens", []).append(observed)
        operation("unmount")
        assert not os.path.ismount(mount)
    assert sha(original["source"]) == before_original
    report.update(status="passed", mount_remaining=False, original_unchanged=True)
except BaseException as error:
    report.update(status="failed-preserved", error=repr(error), traceback=traceback.format_exc())
    raise
finally:
    save()
    print(json.dumps({"status": report["status"], "receipt": str(root / "result.json")}))
