#!/usr/bin/env python3
"""Audit decisive installed receipts and final owned resources on Buran.

In particular, a completed diagnostic is not a namespace pass: every required
syscall, deletion/reopen result and actual backing/engine wait is checked here.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import plistlib
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--manifest", type=Path, required=True)
parser.add_argument("--qualification-job", type=Path, required=True)
parser.add_argument("--boundary-job", type=Path)
parser.add_argument("--backing-test-manifest", type=Path)
args = parser.parse_args()
assert os.getuid() == os.geteuid() == 501
package = json.loads(args.manifest.read_text())
app = Path(package["installed_app"])
job = args.qualification_job
run = json.loads((job / "result.json").read_text())
required = {"installed-native-xfs", "installed-native-btrfs", "installed-apfs-owners-regression", "installed-native-desktop-callbacks"}
assert required <= {row["name"] for row in run["stages"] if row["status"] == "passed"}
boundary_job = args.boundary_job or job
assert json.loads((boundary_job / "result.json").read_text())["status"] == "passed"
assert package["status"] == "frozen-native-package-installed-and-audited"
payload = Path.home() / ".cache/lurker/host-finish-20261128/payload"
initial = {
    "bitcoin.pdf": "b1674191a88ec5cdd733e4240a81803105dc412d6c6708d53ab94fc248f4f553",
    "ethereum.pdf": "d67c009c5d5a0542c8288aee3c4d470b3e2dbe6e664f72f00011543608477fa9",
    "transformer.pdf": "bdfaa68d8984f0dc02beaca527b76f207d99b666d31d1da728ee0728182df697",
    "page.txt": "3dd28fcbabe78fd1a6e5e0a2d5a71761328ad9680cd07eaddfce4167b07db861",
}


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


assert {name: sha(payload / name) for name in initial} == initial
expected = dict(initial)
expected["page.txt"] = hashlib.sha256((payload / "page.txt").read_bytes() + b"\nAppended after a normal encrypted-container reopen.\n").hexdigest()
expected["second.txt"] = hashlib.sha256(b"Created during the second mount.\n").hexdigest()
record = {"product_source": package["source_commit"], "qualification_job": str(job),
          "dmg_sha256": package["dmg_sha256"], "expected_five_sha256": expected, "receipts": {}, "resources": {}}
if args.boundary_job:
    assert args.backing_test_manifest
    harness = json.loads(args.backing_test_manifest.read_text())
    assert harness["status"] == "prepared-protected-backing-callback-tests"
    assert harness["frozen_bundle_unchanged"] and harness["test_only_source_correction"]
    record["backing_test_only_source_correction"] = harness["test_only_source_correction"]
    original = Path("/private/tmp/lurker-boundary-ext4-x61hjymq")
    failure = json.loads((original / "result.json").read_text())
    retry = json.loads((original / "gui-cleanup-normal-retry.json").read_text())
    recovery = json.loads((original / "normal-backing-close.json").read_text())
    assert failure["status"] == "failed-retained" and "lurker-desktop-tests exit 101" in failure["error"]
    assert retry["errno"] == 0 and not retry["exists_after"]
    assert recovery["proof"]["native_exit_wait"] == [1, 0] and not recovery["backing_mounted"]
    record["prior_gui_fixture_cleanup_failure"] = {"receipt": str(original / "result.json"),
        "sha256": sha(original / "result.json"), "original_remains_failed": True,
        "normal_empty_rmdir_retry": retry, "normal_backing_exit_proof": recovery["proof"]}


    second = Path("/private/tmp/lurker-boundary-ext4-dxdvl8zd")
    failure2 = json.loads((second / "result.json").read_text())
    cleanup2 = json.loads((second / "gui-cleanup-native-rm.json").read_text())
    recovery2 = json.loads((second / "normal-backing-close.json").read_text())
    assert failure2["status"] == "failed-retained" and "lurker-desktop-tests exit 101" in failure2["error"]
    assert cleanup2["exit"] == 0 and not cleanup2["exists"] and cleanup2["listing"] == []
    assert recovery2["proof"]["native_exit_wait"] == [1, 0] and not recovery2["backing_mounted"]
    record["bounded_retry_gui_fixture_cleanup_failure"] = {"receipt": str(second / "result.json"),
        "sha256": sha(second / "result.json"), "original_remains_failed": True,
        "ordinary_native_recursive_cleanup": cleanup2, "normal_backing_exit_proof": recovery2["proof"]}


    third = Path("/private/tmp/lurker-boundary-ext4-g1v822k1")
    failure3 = json.loads((third / "result.json").read_text())
    cleanup3 = json.loads((third / "gui-cleanup-native-rm.json").read_text())
    recovery3 = json.loads((third / "normal-backing-close.json").read_text())
    assert failure3["status"] == "failed-retained" and "lurker-desktop-tests exit 101" in failure3["error"]
    assert cleanup3["exit"] == 0 and not cleanup3["exists"] and cleanup3["listing"] == []
    assert recovery3["proof"]["native_exit_wait"] == [1, 0] and not recovery3["backing_mounted"]
    record["native_recursive_gui_fixture_cleanup_failure"] = {"receipt": str(third / "result.json"),
        "sha256": sha(third / "result.json"), "original_remains_failed": True,
        "ordinary_native_recursive_cleanup": cleanup3, "normal_backing_exit_proof": recovery3["proof"]}


def receipt(stage, source_job=job):
    lines = [line for line in (source_job / (stage + ".log")).read_text().splitlines() if line.startswith("{")]
    summary = json.loads(lines[-1])
    path = Path(summary["receipt"])
    value = json.loads(path.read_text())
    record["receipts"][stage] = {"path": str(path), "sha256": sha(path), "status": value["status"]}
    return value


for filesystem in ["xfs", "btrfs"]:
    value = receipt("installed-native-" + filesystem)
    assert value["status"] == "passed-native-encrypted-product-controls" and not value["mount_remaining"]
    assert value["product_source_commit"] == package["source_commit"]
    assert value["binary_sha256"] == package["files_sha256"]["Contents/MacOS/lurker"]
    assert value["write_sha256"] == initial and value["append_sha256"] == value["verify_sha256"] == expected
    assert value["namespace"]["status"] == "passed" and len(value["namespace"]["actions"]) == 11
    assert all(row["status"] == "passed" for row in value["namespace"]["actions"])
    assert value["namespace"]["protected_before"] == value["namespace"]["protected_after"]
    assert all(row["actual_veracrypt_provider_exclusive_custody"] for row in value["live_queries"])
    assert value["legacy_helper_refusal"]["ok"] is False
    assert value["foreign_root_admission"]["foreign_ancestor_positive_control"]
    assert value["foreign_root_admission"]["exit"] != 0
    assert value["busy_close_refusal_recovery"] and value["component_identity_refusal_recovery"]
    assert value["missing_prerequisite_refusal_and_recorded_component_close"] == "passed"
    assert value["prerequisite_alias_restored"]
    assert all(not row["timed_out"] for row in value["cases"])
apfs = receipt("installed-apfs-owners-regression")
assert apfs["status"] == "passed-installed-apfs-owners-privacy" and not apfs["mount_remaining"]
assert apfs["write_sha256"] == initial and apfs["append_sha256"] == apfs["verify_sha256"] == expected
assert len(apfs["cycles"]) == 3 and all(row["owners"] and row["deleted_absence"] for row in apfs["cycles"])
desktop = receipt("installed-native-desktop-callbacks")
assert desktop["status"] == "passed-shipped-native-launch-and-exact-helper-callbacks"
assert desktop["frozen_bundle_unchanged"] and desktop["shipped_native_windows"]
assert {row["filesystem"] for row in desktop["callbacks"]} == {"xfs", "btrfs", "apfs", "refreshed-cryptomator"}
assert all(row["five_sha256"] == expected and row["status"] == "passed" for row in desktop["callbacks"])
for filesystem in ["ext4", "exfat"]:
    value = receipt("installed-" + filesystem + "-boundary-and-desktop", boundary_job)
    assert value["status"] == "diagnostic-completed" and not value["backing_mounted"]
    assert value["backing_worker_exit"] == 0
    assert value["product_commit"] == package["source_commit"]
    assert value["backing_noapplexattr"] == (filesystem == "ext4")
    assert len(value["cases"]) == 2
    for case in value["cases"]:
        operations = case["workload"]["syscalls"]
        assert len(operations) >= 11 and all(row["errno"] == 0 for row in operations), operations
        assert {"rmdir-empty", "rename-file-cross-parent", "rename-directory", "unlink-file", "rmdir-parent", "fsync-root"} <= {row["operation"] for row in operations}
        assert case["reopen"]["deleted_names_absent"]
        assert case["reopen"]["protected_sha256"] == case["workload"]["protected_sha256"]
        if case["route"] != "product":
            assert case["probe_worker_exit"] == case["reopen_worker_exit"] == 0
    assert value["desktop_callback"]["status"] == "passed" and value["desktop_callback"]["five_payload_sha256"] == expected
    if args.backing_test_manifest:
        assert value["desktop_callback"]["sha256"] == harness["callback_test_binary"]["sha256"]
        retained = Path(value["desktop_callback"]["retained_closed_fixture"])
        assert retained.parent == Path(value["root"]) / "backing" and not retained.is_mount()
        assert not retained.parent.is_mount()

# The exact frozen shipped bundle remains untouched after all entry points.
for relative, digest in package["files_sha256"].items():
    path = app / relative
    assert sha(path) == digest and path.stat().st_uid == 0 and not path.stat().st_mode & 0o022
subprocess.run(["/usr/bin/codesign", "--verify", "--deep", "--strict", str(app)], check=True, capture_output=True, timeout=45)
registry = Path("/private/tmp/lurker-macos-filesystems-501")
assert not list(registry.glob("session-*"))
folder_registry = Path("/private/tmp/lurker-folders-501")
assert not list(folder_registry.glob("*/session.json"))
alias = Path("/usr/local/libexec/lurker-filesystems/native-guardian-v2")
assert str(alias.resolve(strict=True)) == package["native_prerequisite"]["prefix"]
assert not list(alias.parent.glob("native-guardian-v2.host-finish-held-*"))
mounts = subprocess.check_output(["/sbin/mount"], text=True)
assert "native-lkl-" not in mounts and "/private/tmp/lurker-" not in mounts
record["resources"]["mount_table"] = mounts
record["resources"]["boot"] = subprocess.check_output(["/usr/sbin/sysctl", "-n", "kern.boottime"], text=True)
assert "sec = 1795846978, usec = 652740" in record["resources"]["boot"]
images = plistlib.loads(subprocess.check_output(["/usr/bin/hdiutil", "info", "-plist"], timeout=20))["images"]
assert all("lurker-" not in row["image-path"] for row in images)
record["resources"]["hdiutil_images"] = [row["image-path"] for row in images]
volumes = subprocess.run([str(app / "Contents/Helpers/lurker-veracrypt"), "-t", "--list", "--verbose", "--non-interactive"],
                         capture_output=True, text=True, timeout=20)
text = volumes.stdout + volumes.stderr
assert volumes.returncode == 0 or "Error: No volumes mounted." in text
sources = [line.strip().partition(":")[2].strip() for line in text.splitlines() if line.strip().startswith("Volume:")]
assert all("/lurker-" not in source for source in sources)
if not sources:
    assert ".veracrypt_aux_mnt" not in mounts
record["resources"]["unrelated_veracrypt_sources_preserved"] = sources
guardians = []
for name in ["lgp-xfs-fuiky95g", "lgp-xfs-87hl4q8z", "lgp-btrfs-0n3mp5hq", "lgp-btrfs-c7ba41ky", "lgp-xfs-3d66bhoy", "lgp-btrfs-es7y18cl"]:
    root = Path("/private/tmp") / name
    p = subprocess.run([str(root / "client"), str(root / "session0"), "query"], capture_output=True, timeout=8)
    assert p.returncode == 0 and len(p.stdout) == 512 and not (root / "mount").is_mount()
    b = p.stdout
    number = lambda offset, length: int.from_bytes(b[offset:offset + length], "big")
    assert number(12, 2) == 5 and number(280, 4) == number(284, 4) == 1
    guardians.append({"fixture": str(root), "pid": number(112, 8), "birth": [number(120, 8), number(128, 8)],
                      "worker_pid": number(136, 8), "actual_worker_wait": [1, 1], "sticky_error": number(300, 4),
                      "mounted": False, "outer_crypto": False, "owner": "macos-host-finish-20261128-root"})
record["resources"]["intentional_negative_guardians"] = guardians
record.update(status="passed-installed-receipt-and-resource-audit", reboot="unexercised; prohibited on Buran")
destination = Path(os.environ["LURKER_TEST_JOB_DIR"]) / "installed-audit.json"
destination.write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps({"status": record["status"], "receipt": str(destination), "retained_negative_guardians": len(guardians)}))
