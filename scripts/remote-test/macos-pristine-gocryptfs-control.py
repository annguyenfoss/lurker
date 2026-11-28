#!/usr/bin/env python3
"""Bracket the ext4 FSKit result with pristine native upstream and exact-vault controls."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--build-receipt", type=Path, required=True)
args = parser.parse_args()
assert sys.platform == "darwin" and os.getuid() == os.geteuid() == 501
job = Path(os.environ["LURKER_TEST_JOB_DIR"])
tree = Path(__file__).resolve().parents[2]
build = json.loads(args.build_receipt.read_text())
assert build["status"] == "built-pristine-pinned-gocryptfs-original-dependencies"
assert build["source_patches"] == build["module_replacements"] == []
assert build["tracked_source_before"] == build["tracked_source_after"]
assert build["go_fuse_source_before"] == build["go_fuse_source_after"]
binary = Path(build["binary"])


def sha(path):
    if path.is_symlink():
        return hashlib.sha256(os.fsencode(os.readlink(path))).hexdigest()
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


assert sha(binary) == build["binary_sha256"]
source = Path(build["root"]) / "source"
assert not subprocess.check_output(["/usr/bin/git", "diff", "--binary", "HEAD"], cwd=source)
for name, expected in build["tracked_source_before"].items():
    assert sha(source / name) == expected, name
package_path = Path("/var/folders/v4/ygpb7xgn3vd_p18mtk1ggmfr0000gn/T/lurker-matrix-501/runs/20261128T090535Z-d18d74db-macos/frozen-package.json")
package = json.loads(package_path.read_text())
app = Path(package["installed_app"])
for name, expected in package["files_sha256"].items():
    assert sha(app / name) == expected, name
record = {"status": "running", "harness_source": os.environ["LURKER_TEST_SOURCE_COMMIT"],
          "build_receipt": str(args.build_receipt), "upstream_binary_sha256": sha(binary),
          "product_source": package["source_commit"], "source_patches": [], "module_replacements": [],
          "transport_boundary": "Pristine pinned Go-FUSE supports native macFUSE; the CLI uses local FUSE-T FSKit. Both controls use the same native ext4 backing. Followup reopens the exact CLI-created ciphertext.",
          "cases": []}
destination = job / "pristine-gocryptfs-comparison.json"


def save():
    destination.write_text(json.dumps(record, indent=2) + "\n")


try:
    save()
    for configured in [False, True]:
        argv = [sys.executable, str(tree / "scripts/remote-test/macos-namespace-boundary.py"), "ext4",
                "--app", str(app), "--cli-sha256", package["files_sha256"]["Contents/MacOS/lurker"],
                "--packaged-engine-sha256", package["files_sha256"]["Contents/Helpers/gocryptfs"],
                "--product-commit", package["source_commit"], "--direct-engine", str(binary),
                "--direct-engine-sha256", sha(binary), "--followup-engine", str(binary),
                "--followup-engine-sha256", sha(binary)]
        if configured:
            argv.append("--backing-noapplexattr")
        value = subprocess.run(argv, capture_output=True, text=True, timeout=600)
        log = job / ("gocryptfs-" + ("noapplexattr" if configured else "default") + "-boundary.log")
        log.write_text(value.stdout + value.stderr)
        assert value.returncode == 0, str(log)
        path = Path(json.loads(value.stdout.splitlines()[-1])["receipt"])
        receipt = json.loads(path.read_text())
        record["cases"].append({"noapplexattr": configured, "receipt": str(path),
                                "sha256": sha(path), "summary": receipt})
        save()
        assert receipt["status"] == "diagnostic-completed" and not receipt["backing_mounted"]
        assert receipt["backing_worker_exit"] == 0
        product, direct = receipt["cases"]
        assert product["route"] == "product" and direct["route"] == "direct-engine"
        assert "fskit" in product["probe_native"]["row"]
        assert " (macfuse," in direct["probe_native"]["row"]
        for case in [product, direct]:
            operations = case["workload"]["syscalls"]
            assert len(operations) == 15
            for operation in operations:
                allowed = [0, 66] if not configured and operation["operation"].startswith("rmdir-") else [0]
                assert operation["errno"] in allowed, operation
            assert case["workload"]["protected_sha256"] == case["reopen"]["protected_sha256"]
            if configured:
                assert case["reopen"]["deleted_names_absent"]
        assert direct["probe_worker_exit"] == direct["reopen_worker_exit"] == 0
        followup = product["pristine_followup"]
        assert followup["probe_worker_exit"] == followup["reopen_worker_exit"] == 0
        assert followup["protected_sha256"] == followup["reopen_protected_sha256"] == product["workload"]["protected_sha256"]
        for row in followup["rmdir"]:
            assert row["errno"] in ([0] if configured else [0, 66]), row
            assert row["exists_after"] == (row["errno"] != 0)
    record["status"] = "passed-pristine-native-upstream-and-exact-ciphertext-controls"
except Exception as error:
    record.update(status="failed-retained", error=repr(error))
finally:
    save()
print(json.dumps({"status": record["status"], "receipt": str(destination)}))
raise SystemExit(0 if record["status"].startswith("passed-") else 1)
