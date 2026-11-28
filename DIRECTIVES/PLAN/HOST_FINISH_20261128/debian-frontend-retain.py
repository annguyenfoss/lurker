"""Retain terminal frontend attempts and move closed failed fixtures off tmpfs."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == "debian-core-01"
os.umask(0o077)
base = Path("/var/tmp/lurker-native-fresh-20261127-debian-storage/host-finish-20261128")
out = base / "frontend-retention-1.json"
assert not out.exists()
sha = lambda p: hashlib.file_digest(open(p, "rb"), "sha256").hexdigest()
report = {"status": "running", "fixtures": [], "jobs": [],
          "harness_commit": os.environ["LURKER_TEST_SOURCE_COMMIT"]}


def inventory(root):
    result = {}
    for path in sorted(root.rglob("*")):
        assert not path.is_symlink(), path
        if path.is_file():
            result[str(path.relative_to(root))] = {"sha256": sha(path), "size": path.stat().st_size,
                                                  "mode": oct(path.stat().st_mode & 0o777)}
    return result


try:
    current = json.loads((base / "desktop-storage-3/result.json").read_text())
    assert current["status"] == "passed"
    assert not subprocess.check_output(["sudo", "-n", "losetup", "--list"], text=True).strip()
    assert subprocess.check_output(["sudo", "-n", "dmsetup", "ls"], text=True).strip() == "No devices found"
    mounts = Path("/proc/self/mountinfo").read_text()
    assert "lurker-debian-host-finish-desktop-storage" not in mounts
    for number in (1, 2):
        source = Path(f"/tmp/lurker-debian-host-finish-desktop-storage-{number}")
        target = base / f"desktop-storage-{number}/retained-fixture"
        assert source.is_dir() and source.stat().st_uid == 1300 and not source.is_symlink()
        before = inventory(source)
        shutil.copytree(source, target)
        assert inventory(target) == before
        shutil.rmtree(source)
        report["fixtures"].append({"original": str(source), "retained": str(target),
                                   "files": before, "original_removed_after_byte_verification": not source.exists()})
    retained = base / "retained-frontend-jobs-1"
    retained.mkdir(mode=0o700)
    for run in ("20261128T140443Z-aa0a41bc", "20261128T140709Z-697c7cbc", "20261128T140939Z-fc9ae842"):
        source = Path("/tmp/lurker-matrix-1300/runs") / (run + "-debian")
        result = json.loads((source / "result.json").read_text())
        assert result["status"] in ("passed", "failed")
        before = inventory(source)
        target = retained / source.name
        shutil.copytree(source, target)
        assert inventory(target) == before
        report["jobs"].append({"run_id": run, "status": result["status"], "retained": str(target),
                               "files": before})
    binary = base / "desktop-storage-3/test-binary"
    shutil.copy2(current["test_binary"], binary)
    assert sha(binary) == current["test_binary_sha256"]
    report.update(status="passed", test_binary=str(binary), test_binary_sha256=sha(binary))
except BaseException as error:
    report.update(status="failed", error=repr(error))
    raise
finally:
    out.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"status": report["status"], "receipt": str(out)}))
