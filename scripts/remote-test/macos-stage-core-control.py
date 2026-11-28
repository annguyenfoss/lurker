#!/usr/bin/env python3
"""Stage identified Rust development products with unchanged qualified engines.

This is a core smoke-test installation, not the frozen DMG/package candidate.
Only trusted system copy/install/signing tools run with administrator privileges.
"""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

assert sys.platform == "darwin" and os.getuid() == os.geteuid() == 501
commit = os.environ["LURKER_TEST_SOURCE_COMMIT"]
job = Path(os.environ["LURKER_TEST_JOB_DIR"])
target = Path(os.environ["CARGO_TARGET_DIR"]) / "debug"
baseline = Path("/usr/local/libexec/lurker-qualification/native-fresh-20261127-macos-renewed-package/Lurker.app")
prefix = baseline.parents[1] / ("host-finish-core-" + commit[:12])
assert not prefix.exists()
record = {"scope": __doc__, "source_commit": commit, "baseline": str(baseline), "prefix": str(prefix), "commands": []}
record["products_source_commit"] = os.environ.get("LURKER_PRODUCT_SOURCE_COMMIT", commit)


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def run(argv):
    argv = list(map(str, argv))
    p = subprocess.run(argv, capture_output=True, text=True, timeout=90)
    record["commands"].append({"argv": argv, "exit": p.returncode, "stdout": p.stdout, "stderr": p.stderr})
    (job / "development-install.json").write_text(json.dumps(record, indent=2) + "\n")
    assert p.returncode == 0, p.stderr


for path in [baseline, *baseline.parents]:
    st = path.stat()
    assert st.st_uid == 0 and not st.st_mode & 0o022
run(["/usr/bin/sudo", "-n", "/usr/bin/install", "-d", "-o", "root", "-g", "wheel", "-m", "0755", prefix])
app = prefix / "Lurker.app"
run(["/usr/bin/sudo", "-n", "/usr/bin/ditto", baseline, app])
for name in ["lurker", "lurker-helper", "lurker-desktop"]:
    source = target / name
    destination = app / "Contents/MacOS" / name
    run(["/usr/bin/sudo", "-n", "/usr/bin/install", "-o", "root", "-g", "wheel", "-m", "0555", source, destination])
    assert sha(source) == sha(destination)
    record.setdefault("unsigned_products", {})[name] = sha(source)
    run(["/usr/bin/sudo", "-n", "/usr/bin/codesign", "--force", "--sign", "-", "--options", "runtime", destination])
    record.setdefault("signed_products", {})[name] = sha(destination)
run(["/usr/bin/sudo", "-n", "/usr/bin/codesign", "--force", "--sign", "-", "--options", "runtime", app])
run(["/usr/bin/codesign", "--verify", "--deep", "--strict", app])
record["status"] = "development-core-control-installed"
(job / "development-install.json").write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps({"status": record["status"], "app": str(app)}))
