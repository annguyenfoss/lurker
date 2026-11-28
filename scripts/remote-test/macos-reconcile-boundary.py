#!/usr/bin/env python3
"""Normally close the exact retained ext4 backing after GUI teardown diagnosis."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

assert os.getuid() == os.geteuid() == 501
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--fixture", choices=["lurker-boundary-ext4-x61hjymq", "lurker-boundary-ext4-dxdvl8zd", "lurker-boundary-ext4-g1v822k1"], required=True)
args = parser.parse_args()
root = Path("/private/tmp") / args.fixture
old = json.loads((root / "result.json").read_text())
retry = json.loads((root / ("gui-cleanup-normal-retry.json" if args.fixture.endswith("x61hjymq") else "gui-cleanup-native-rm.json")).read_text())
assert old["status"] == "failed-retained" and "lurker-desktop-tests exit 101" in old["error"]
assert (retry.get("errno") == 0 and not retry["exists_after"]) if "errno" in retry else (retry["exit"] == 0 and not retry["exists"] and retry["listing"] == [])
assert (root / "backing").stat().st_dev == old["backing_native"]["st_dev"]
assert old["backing_native"]["row"] in subprocess.check_output(["/sbin/mount"], text=True).splitlines()
driver = Path("/usr/local/libexec/lurker-filesystems/fuse-ext2-macfuse")
assert hashlib.file_digest(driver.open("rb"), "sha256").hexdigest() == old["driver_sha256"]
command = subprocess.check_output(["/bin/ps", "-p", str(old["driver_pid"]), "-o", "command="], text=True).strip()
assert command.startswith(str(driver) + " ") and str(root / "backing.dmg") in command
assert str(root / "backing") in command and "noapplexattr" in command
job = Path(os.environ["LURKER_TEST_JOB_DIR"])
tree = Path(__file__).resolve().parents[2]
binary = job / "normal-unmount-exit"
subprocess.run(["/usr/bin/xcrun", "clang", "-std=c11", "-Wall", "-Wextra", "-Werror", "-O2",
    "-I", str(tree / "native/lkl"), str(tree / "native/macos/tests/normal-unmount-exit.c"),
    "-o", str(binary)], check=True, timeout=45)
process = subprocess.run([str(binary), str(old["driver_pid"]), str(old["backing_native"]["st_dev"]),
    str(root / "backing"), str(root / "backing.dmg")], capture_output=True, text=True, timeout=45)
value = {"original_failed_receipt": str(root / "result.json"), "scope": __doc__,
    "observer_source_commit": os.environ["LURKER_TEST_SOURCE_COMMIT"], "observer_sha256": hashlib.file_digest(binary.open("rb"), "sha256").hexdigest(),
    "exit": process.returncode, "stdout": process.stdout, "stderr": process.stderr,
    "backing_mounted": (root / "backing").is_mount()}
if process.returncode == 0:
    value.update(status="normally-closed-retained-backing-with-native-exit0", proof=json.loads(process.stdout))
(root / "normal-backing-close.json").write_text(json.dumps(value, indent=2) + "\n")
print(json.dumps(value))
assert process.returncode == 0 and not value["backing_mounted"]
