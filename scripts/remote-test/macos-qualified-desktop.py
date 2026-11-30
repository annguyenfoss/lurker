#!/usr/bin/env python3
"""Verify frozen native desktop launch and actual callbacks through its helper.

The shipped app stays byte-for-byte unchanged. A separately labeled protected
clone receives the same-source test executable, following the established native
GUI callback harness. Both tests use the exact shipped helper and private engines.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--manifest", type=Path, required=True)
parser.add_argument("--prepare-backing-tests", action="store_true", help="Prepare only the test-only teardown correction in a separate protected layout")
args = parser.parse_args()
assert sys.platform == "darwin" and os.getuid() == os.geteuid() == 501
manifest = json.loads(args.manifest.read_text())
assert manifest["status"] == "frozen-native-package-installed-and-audited"
tree = Path(__file__).resolve().parents[2]
job = Path(os.environ["LURKER_TEST_JOB_DIR"])
app = Path(manifest["installed_app"])
root = Path(tempfile.mkdtemp(prefix="lurker-qualified-desktop-", dir="/private/tmp"))
suffix = "-backing-tests-" + os.environ["LURKER_TEST_SOURCE_COMMIT"][:12] if args.prepare_backing_tests else "-tests"
test_prefix = app.parent.with_name(app.parent.name + suffix)
assert not test_prefix.exists()
record = {"status": "running", "harness_source": os.environ["LURKER_TEST_SOURCE_COMMIT"],
          "product_source": manifest["source_commit"], "frozen_manifest": str(args.manifest),
          "app": str(app), "root": str(root), "commands": []}
receipt = job / "qualified-desktop.json"


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def save():
    receipt.write_text(json.dumps(record, indent=2) + "\n")


def run(argv, timeout=90, env=None):
    argv = list(map(str, argv))
    p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, env=env)
    log = root / f"command-{len(record['commands'])}.log"
    log.write_text(p.stdout + p.stderr)
    record["commands"].append({"argv": argv, "exit": p.returncode, "log": str(log), "log_sha256": sha(log)})
    save()
    assert p.returncode == 0, str(log)
    return p.stdout, p.stderr


def verify_frozen():
    for relative, digest in manifest["files_sha256"].items():
        assert sha(app / relative) == digest
    for relative, target in manifest["symlinks"].items():
        assert os.readlink(app / relative) == target


for relative, digest in manifest["rust_ui_source_inputs"].items():
    if sha(tree / relative) != digest:
        assert relative == "apps/lurker-desktop/src/main.rs", relative
        original = args.manifest.parent / "source" / relative
        patch = tree / "native/macos/tests/gui-fixture-cleanup.patch"
        assert sha(original) == digest
        expected = root / "expected-test-only-main.rs"
        run(["/usr/bin/patch", "--batch", "--forward", "-o", expected, original, patch])
        assert sha(expected) == sha(tree / relative)
        record["test_only_source_correction"] = {"patch": str(patch), "sha256": sha(patch),
            "scope": "Only optional retention of the normally closed disposable test fixture for evidence; production callbacks and shipped bytes unchanged"}
verify_frozen()
if not args.prepare_backing_tests:
    # Launch the actual delivered winit/software-rendered desktop, with no storage
    # operation. Inspect only this child's native WindowServer windows.
    log = (root / "shipped-desktop-launch.log").open("wb")
    desktop = subprocess.Popen([str(app / "Contents/MacOS/lurker-desktop")],
        stdin=subprocess.DEVNULL, stdout=log, stderr=log, cwd="/")
    record["shipped_desktop_pid"] = desktop.pid
    save()
    try:
        deadline = time.monotonic() + 20
        while True:
            assert desktop.poll() is None, "shipped desktop exited before native window proof"
            swift = '''import CoreGraphics
    import Foundation
    let pid = Int(CommandLine.arguments[1])!
    let rows = CGWindowListCopyWindowInfo([.optionOnScreenOnly, .excludeDesktopElements], kCGNullWindowID) as? [[String: Any]] ?? []
    let own = rows.filter { ($0[kCGWindowOwnerPID as String] as? NSNumber)?.intValue == pid }
    let data = try JSONSerialization.data(withJSONObject: own)
    print(String(data: data, encoding: .utf8)!)
    '''
            output, _ = run(["/usr/bin/swift", "-e", swift, str(desktop.pid)], timeout=45)
            windows = json.loads(output)
            if windows:
                record["shipped_native_windows"] = windows
                break
            assert time.monotonic() < deadline, "no native window owned by the actual shipped desktop"
            time.sleep(0.2)
    finally:
        if desktop.poll() is None:
            desktop.terminate()
        record["shipped_desktop_wait"] = desktop.wait(timeout=15)
        log.close()
        save()
    assert record["shipped_desktop_wait"] in (0, -15)

# Ask Cargo for the exact same-source test executable; never guess a stale
# output path or replace anything in the frozen installed bundle.
output, _ = run(["cargo", "test", "-p", "lurker-desktop", "--no-run", "--message-format=json"], timeout=180)
artifacts = [json.loads(line) for line in output.splitlines() if line.startswith("{")]
executables = [Path(row["executable"]) for row in artifacts if row.get("reason") == "compiler-artifact"
    and row.get("target", {}).get("name") == "lurker-desktop" and row.get("profile", {}).get("test")
    and row.get("executable")]
assert len(executables) == 1
binary = executables[0]
record["callback_test_binary"] = {"path": str(binary), "sha256": sha(binary), "profile": "test; distinct from shipped release desktop"}
run(["/usr/bin/sudo", "-n", "/usr/bin/install", "-d", "-o", "root", "-g", "wheel", "-m", "0755", test_prefix])
run(["/usr/bin/sudo", "-n", "/usr/bin/ditto", app, test_prefix / "Lurker.app"])
test_binary = test_prefix / "Lurker.app/Contents/MacOS/lurker-desktop-tests"
run(["/usr/bin/sudo", "-n", "/usr/bin/install", "-o", "root", "-g", "wheel", "-m", "0555", binary, test_binary])
assert sha(test_binary) == sha(binary)
if args.prepare_backing_tests:
    verify_frozen()
    record.update(status="prepared-protected-backing-callback-tests", test_binary=str(test_binary),
                  frozen_bundle_unchanged=True)
    save()
    print(json.dumps({"status": record["status"], "receipt": str(receipt), "test_binary": str(test_binary)}))
    sys.exit(0)
payload = Path.home() / ".cache/lurker/host-finish-20261128/payload"
expected = {name: sha(payload / name) for name in ["bitcoin.pdf", "ethereum.pdf", "transformer.pdf"]}
expected["page.txt"] = hashlib.sha256((payload / "page.txt").read_bytes() + b"\nAppended after a normal encrypted-container reopen.\n").hexdigest()
expected["second.txt"] = hashlib.sha256(b"Created during the second mount.\n").hexdigest()
for filesystem, backend, selection in [("xfs", "veracrypt", "xfs"), ("btrfs", "veracrypt", "btrfs"),
                                       ("apfs", "apple", None), ("refreshed-cryptomator", "cryptomator", None)]:
    parent = root / filesystem
    parent.mkdir(mode=0o700)
    env = {key: value for key, value in os.environ.items() if not key.startswith(("DYLD_", "LURKER_BACKEND_"))}
    env.update(LURKER_DESKTOP_NATIVE_TEST="1", LURKER_DESKTOP_NATIVE_ROOT=str(parent),
        LURKER_DESKTOP_NATIVE_HELPER=str(app / "Contents/MacOS/lurker-helper"),
        LURKER_DESKTOP_NATIVE_FORMAT=backend,
        LURKER_DESKTOP_NATIVE_EXPECT_UID="501", LURKER_DESKTOP_NATIVE_PAYLOAD_DIR=str(payload))
    env.pop("LURKER_DESKTOP_NATIVE_FILESYSTEM", None)
    if selection:
        env["LURKER_DESKTOP_NATIVE_FILESYSTEM"] = selection
    stdout, stderr = run([test_binary, "--ignored", "--exact", "tests::native_gui_callbacks_create_mount_reopen_and_unmount",
                         "--nocapture", "--test-threads=1"], timeout=900, env=env)
    assert "1 passed; 0 failed" in stdout
    for name, digest in expected.items():
        assert any(line.startswith(digest + "  ") and line.endswith("/" + name)
                   for line in stderr.splitlines()), (filesystem, name)
    record.setdefault("callbacks", []).append({"filesystem": filesystem, "status": "passed", "five_sha256": expected})
    save()
env = dict(os.environ, LURKER_UI_SNAPSHOT_DIR=str(root / "snapshots"))
run([test_binary, "--exact", "tests::macos_native_filesystem_form_renders_at_native_scales", "--nocapture"], env=env)
for image in sorted((root / "snapshots").glob("*.ppm")):
    run(["/usr/bin/sips", "-s", "format", "png", image, "--out", image.with_suffix(".png")])
verify_frozen()
run(["/usr/bin/codesign", "--verify", "--deep", "--strict", app])
record.update(status="passed-shipped-native-launch-and-exact-helper-callbacks", frozen_bundle_unchanged=True)
save()
print(json.dumps({"status": record["status"], "receipt": str(receipt), "root": str(root)}))
