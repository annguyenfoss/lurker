#!/usr/bin/env python3
"""Audit the decisive pristine ext4 controls and preserve the upstream transport constraint."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--comparison", type=Path, required=True)
args = parser.parse_args()
assert os.getuid() == os.geteuid() == 501
job = Path(os.environ["LURKER_TEST_JOB_DIR"])
value = json.loads(args.comparison.read_text())
assert value["status"] == "passed-pristine-native-upstream-and-exact-ciphertext-controls"
assert value["source_patches"] == value["module_replacements"] == []
assert len(value["cases"]) == 2
cases = []
for row in value["cases"]:
    path = Path(row["receipt"])
    assert hashlib.sha256(path.read_bytes()).hexdigest() == row["sha256"]
    receipt = json.loads(path.read_text())
    assert receipt == row["summary"]
    configured = row["noapplexattr"]
    assert receipt["backing_noapplexattr"] == configured
    assert not receipt["backing_mounted"] and receipt["backing_worker_exit"] == 0
    assert "macfuse_ext2" in receipt["backing_native"]["row"]
    product, direct = receipt["cases"]
    assert "fskit" in product["probe_native"]["row"]
    assert " (macfuse," in direct["probe_native"]["row"]
    for case in [product, direct]:
        operations = case["workload"]["syscalls"]
        assert len(operations) == 15
        for operation in operations:
            expected = 66 if not configured and operation["operation"] in ["rmdir-empty", "rmdir-parent"] else 0
            assert operation["errno"] == expected, operation
        assert case["reopen"]["deleted_names_absent"] == configured
        assert case["reopen"]["protected_sha256"] == case["workload"]["protected_sha256"]
    assert direct["probe_worker_exit"] == direct["reopen_worker_exit"] == 0
    followup = product["pristine_followup"]
    assert followup["probe_worker_exit"] == followup["reopen_worker_exit"] == 0
    assert followup["reopen_protected_sha256"] == followup["protected_sha256"] == product["workload"]["protected_sha256"]
    assert len(followup["rmdir"]) == 3
    for operation in followup["rmdir"]:
        assert operation["errno"] == (0 if configured else 66)
        assert operation["exists_after"] == (not configured)
        assert followup["reopen_presence"][operation["name"]] == (not configured)
        if operation["name"] != "pristine-new-empty":
            assert operation["existed_before_operation"] == (not configured)
    cases.append({"configured_noapplexattr": configured, "fixture": receipt["root"],
                  "boundary_receipt": str(path), "sha256": row["sha256"],
                  "cli_and_pristine_rmdir_errno": 0 if configured else 66,
                  "pristine_exact_vault_three_rmdir_errno": 0 if configured else 66,
                  "direct_and_followup_workers_exit": [0, 0, 0, 0], "backing_exit": 0})

# This source check is not an attempted mount or a substitute FSKit runtime pass.
# The published vendor fork is also recorded so the absence of an unchanged
# pinned-upstream FSKit selector is a concrete constraint, not an untested guess.
vendor = "37474d962a878555599c596487277ad7b1266a70"
url = "https://raw.githubusercontent.com/macos-fuse-t/go-fuse/" + vendor + "/fuse/mount_darwin.go"
vendor_source = subprocess.check_output(["/usr/bin/curl", "-fsSL", "--max-time", "30", url], timeout=40)
(job / "published-fuse-t-mount_darwin.go").write_bytes(vendor_source)
assert b"func mount_fuset" in vendor_source and b"backend" not in vendor_source.lower()
build_path = Path(value["build_receipt"])
build = json.loads(build_path.read_text())
assert build["tracked_source_before"] == build["tracked_source_after"]
assert build["go_fuse_source_before"] == build["go_fuse_source_after"]
assert "/Library/Filesystems/macfuse.fs/Contents/Resources/mount_macfuse" in build["upstream_darwin_mount_source"]
assert "backend" not in build["upstream_darwin_mount_source"].lower()
prior = json.loads((job / "cli-finish-audit.json").read_text())
assert prior["status"] == "passed-cli-only-finish-audit" and prior["frozen_bundle_unchanged"]
record = {"status": "passed-pristine-gocryptfs-attribution-and-configured-cli-audit",
          "source": os.environ["LURKER_TEST_SOURCE_COMMIT"], "product_source": prior["product_source"],
          "comparison": str(args.comparison), "comparison_sha256": hashlib.sha256(args.comparison.read_bytes()).hexdigest(),
          "pristine_build": str(build_path), "pristine_build_sha256": hashlib.sha256(build_path.read_bytes()).hexdigest(),
          "pristine_binary_sha256": build["binary_sha256"], "cases": cases,
          "transport_constraint": "The original pinned upstream chooses native macFUSE and has no FSKit selector. Its pristine native control reproduces the same default-backing failure, including the exact ciphertext created by the CLI's FSKit route. The configured FSKit CLI and pristine native control both pass. No source-pristine FSKit runtime result is claimed.",
          "published_vendor_fork": {"revision": vendor, "url": url, "source_sha256": hashlib.sha256(vendor_source).hexdigest(),
                                    "disposition": "Source review only: this older adapter forwards ro but no backend=fskit selector; not built or mounted."},
          "frozen_bundle_unchanged": True, "resources_audit": str(job / "cli-finish-audit.json"),
          "desktop_tested": False}
destination = job / "gocryptfs-finish-audit.json"
destination.write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps({"status": record["status"], "receipt": str(destination)}))
