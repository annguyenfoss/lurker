"""Audit decisive Debian receipts, exact installed bytes and accounted resources."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == "debian-core-01"
os.umask(0o077)
repo = Path(__file__).resolve().parents[3]
base = Path("/var/tmp/lurker-native-fresh-20261127-debian-storage/host-finish-20261128")
out = base / "final-audit-2.json"
assert not out.exists()
sha = lambda p: hashlib.file_digest(open(p, "rb"), "sha256").hexdigest()
report = {"status": "running", "harness_commit": os.environ["LURKER_TEST_SOURCE_COMMIT"],
          "evidence": {}, "filesystem_scopes": {}, "product_commit": "6b58e2cb2f0ea7344f9ac101d691e39a7ca0ae02"}


def read(relative):
    path = base / relative
    report["evidence"][relative] = sha(path)
    return json.loads(path.read_text())


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def trusted(path):
    for p in (path.resolve(strict=True), *path.resolve(strict=True).parents):
        value = p.stat()
        assert value.st_uid == 0 and not value.st_mode & 0o022, p


try:
    h = load("payload", repo / "scripts/test-filesystem-cli.py")
    package_module = load("unix_package", repo / "scripts/unix_package.py")
    initial_bytes = h.load_payload(Path.home() / ".cache/lurker/native-fresh-20261127-debian/payload")
    initial = {n: hashlib.sha256(v).hexdigest() for n, v in initial_bytes.items()}
    final_bytes = dict(initial_bytes)
    final_bytes["page.txt"] += h.APPEND
    final_bytes["second.txt"] = h.SECOND
    final = {n: hashlib.sha256(v).hexdigest() for n, v in final_bytes.items()}
    report["payloads"] = {"initial": initial, "final": final}
    package = read("package-6b58e2cb2f0e/result.json")
    assert package["status"] == "passed" and sha(package["package"]) == package["package_sha256"]
    prefix = Path("/usr/lib/lurker")
    manifest = json.loads((prefix / "share/lurker/manifest.json").read_text())
    assert manifest["source_commit"] == report["product_commit"] == package["product_commit"]
    assert package_module.STAGE.file_manifest(prefix, exclude=("share/lurker/manifest.json",)) == manifest["files"]
    package_module.verify_rust_notices(prefix, report["product_commit"], manifest["files"])
    for name in manifest["files"]:
        assert (prefix / name).lstat().st_uid == 0
        trusted(prefix / name)
    for name, digest in package["products"].items():
        assert sha(prefix / "bin" / name) == digest
    check = subprocess.run(["dpkg", "-V", "lurker"], capture_output=True, text=True, timeout=30)
    assert check.returncode == 0 and not check.stdout.strip()
    report["package"] = {"files_verified": len(manifest["files"]), "package_sha256": package["package_sha256"],
                         "products": package["products"], "dpkg_verify_stdout": check.stdout}
    expected_names = {"native-luks", "directory-gocryptfs", "directory-cryfs", "directory-cryptomator"}
    ns_sha = "9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6"
    native_types = {"ntfs": {"ntfs3", "ntfs"}, "hammer2": {"hammer2"}, "ufs2": {"fuse.ufs"}}
    for fs in ("ntfs", "hammer2", "ufs2"):
        cases = read(fs + "-installed-1/result.json")
        reopened = read(fs + "-installed-1-reopen/result.json")
        assert cases["status"] == reopened["status"] == "passed"
        assert cases["products"] == package["products"] and cases["product_commit"] == report["product_commit"]
        assert cases["uid"] == cases["euid"] == cases["gid"] == cases["egid"] == 1300
        assert len(cases["cases"]) == (7 if fs == "ntfs" else 4)
        scopes, privacy_denials = [], 0
        for command in cases["commands"]:
            assert not command["remaining"] and command["exit_code"] == 0
            assert sha(command["stdout"]) == command["stdout_sha256"]
            assert sha(command["stderr"]) == command["stderr_sha256"]
        for row in cases["cases"]:
            assert row["status"] == "passed" and not row["mount_remaining"]
            assert len(row["payload"]) == 3
            assert row["payload"][0]["write_sha256"] == initial
            assert row["payload"][1]["append_sha256"] == row["payload"][2]["verify_sha256"] == final
            for proof in row["mount_proofs"]:
                rec = proof["mount"]
                assert "rw" in rec["options"] and "rw" in rec["superblock_options"]
                if row["directory"]:
                    assert proof["backing"]["filesystem"] in native_types[fs]
                    for engine in proof["actual_engines"]:
                        assert engine["uid"] == 1300 and sha(engine["exe"]) == engine["sha256"]
                        trusted(Path(engine["exe"]))
                else:
                    assert rec["fstype"] in native_types[fs]
                    assert (proof["uid"], proof["gid"], proof["mode"]) == (1300, 1300, "0o700")
                    if fs == "ufs2":
                        assert "TYPE=ufs" in proof["blkid"].splitlines() and "VERSION=2" in proof["blkid"].splitlines()
                        assert len(proof["actual_native_driver"]) == 1
                        assert proof["actual_native_driver"][0]["sha256"] == "0526e98913c851c8c8781f174f295e57dcdae082c8c1889dbd6c22337e6ec65c"
            if "namespace" in row:
                ns = row["namespace"]
                assert ns["status"] == "passed" and ns["worker_exited_zero"] and ns["worker_exit_code"] == 0
                assert ns["actual_uid"] == ns["actual_euid"] == ns["actual_gid"] == ns["actual_egid"] == 1300
                assert ns["script_sha256"] == ns_sha and len(ns["actions"]) == 11
                assert all(x["status"] == "passed" and x["actual_euid"] == 1300 for x in ns["actions"])
                assert ns["protected_unchanged"] and ns["protected_before"] == ns["protected_after"]
                assert len(ns["protected_before"]) == 5 and not ns["test_directory_remaining"]
                assert row["after_namespace_reopen"]["payload"] == final
                assert row["after_namespace_reopen"]["test_directory_absent"]
                scopes.append(row["name"])
            if fs == "ntfs" and not row["directory"]:
                assert len(row["privacy"]) == 3
                for proof in row["privacy"]:
                    f = proof["foreign"]
                    assert f["uid"] == f["euid"] == f["gid"] == f["egid"] == 65534
                    assert int(f["CapEff"], 16) == 0 and 1300 not in f["groups"]
                    assert f["control_read"] and f["ancestors_traversed"]
                    assert len(f["operations"]) == 4 and all(x["status"] == "denied" for x in f["operations"])
                    privacy_denials += 4
        assert set(scopes) == expected_names
        assert reopened["normal_closes"] and {x["name"] for x in reopened["cases"]} == expected_names
        assert all(x["status"] == "passed" and x["namespace_absent"] and x["payload_sha256"] == final for x in reopened["cases"])
        assert all(x["exit"] == 0 for x in reopened["commands"])
        report["filesystem_scopes"][fs] = {"namespace_scopes": len(scopes), "actions": 44,
                                           "both_layers_reopened": True, "privacy_denials": privacy_denials}
    assert report["filesystem_scopes"]["ntfs"]["privacy_denials"] == 48
    old = read("old-ntfs-preservation-1/result.json")
    assert old["status"] == "passed" and len(old["preservation_opens"]) == 2
    assert all(x == old["recorded_metadata"] for x in old["preservation_opens"])
    assert old["recorded_metadata"]["."]["mode"] == "0o755"
    assert sha(old["original_source"]) == old["original_sha256"]
    window = read("desktop-window/result.json")
    assert window["status"] == "passed" and window["desktop_sha256"] == package["products"]["lurker-desktop"]
    assert window["children_reaped"] and window["private_auth_removed"] and window["private_x_socket_removed"]
    frontend = read("desktop-storage-3/result.json")
    retention = read("frontend-retention-1.json")
    assert retention["status"] == "passed" and len(retention["fixtures"]) == 2 and len(retention["jobs"]) == 3
    assert all(x["original_removed_after_byte_verification"] for x in retention["fixtures"])
    assert sha(retention["test_binary"]) == frontend["test_binary_sha256"]
    gate = load("frontend_gate", Path(__file__).with_name("debian-frontend-gate.py"))
    inputs_path = Path(__file__).with_name("debian-frontend-inputs.json")
    gate.validate(frontend, report["product_commit"], package["products"], sha, sha(inputs_path))
    report["desktop_storage"] = {"filesystems": [x["filesystem"] for x in frontend["cases"]],
                                 "harness_commit": frontend["harness_commit"],
                                 "test_binary_sha256": frontend["test_binary_sha256"],
                                 "normal_closes": frontend["normal_closes"],
                                 "production_inputs_verified": frontend["production_inputs_verified"]}
    candidate = read("ufs2-fragment-candidate-1/result.json")
    regression = read("ufs2-fragment-regression-1/result.json")
    install = read("ufs2-install.json")
    assert candidate["status"] == "passed-native-regression" and candidate["reconstructed_installed_source_matches"]
    assert regression["daemon_exit"] == 0 and regression["namespace"]["worker_exited_zero"]
    assert install["status"] == "passed" and sha(install["trusted_backup"]) == install["previous_driver_sha256"]
    assert sha("/usr/local/bin/fuse-ufs") == candidate["binary_sha256"] == install["driver_sha256"]
    trusted(Path("/usr/local/bin/fuse-ufs"))
    report["driver"] = {"candidate_commit": candidate["harness_commit"], "sha256": candidate["binary_sha256"],
                        "patches": candidate["patches"], "native_daemon_exit": regression["daemon_exit"]}
    for p, expected in [(base.parent / "mounted-namespace-0071bd8-3/inner-ufs2-luks/failed-ciphertext-snapshot.img", "3fdd8bb48892d51cba4b39c1aac8653bebc5062fca1d3196e3fc9ce1f1cad474"),
                        (base / "ufs2-installed-reproduction-1/native.img", "5446495ce9364e62ce3accc29be369f9cb424c5d5eff5cc9951cf7c7bd538a5e"),
                        (base / "ufs2-upstream-reproduction-1/native.img", "ebfb86c8ad1ba5734bbd5cf0bc4eb070f0d850a90b051564eb535a513b1bc88c")]:
        assert sha(p) == expected
        report["evidence"][str(p)] = expected
    assert sha("/lib/modules/7.3.4+deb13-cloud-amd64/extra/hammer2.ko") == "73ecf4e8f34870e3a6254256a0d6fd79a6c1b88ba64b8487df5190b4d18621ba"
    assert os.uname().release == "6.12.118+deb13-cloud-amd64"
    assert Path("/etc/default/grub").read_bytes() == Path("/var/lib/lurker-host-finish-20261128/default-grub.before-hammer2").read_bytes()
    assert subprocess.check_output(["sudo", "-n", "/usr/bin/grub-editenv", "/boot/grub/grubenv", "list"], text=True).strip() == "next_entry="
    assert not subprocess.check_output(["sudo", "-n", "losetup", "--list"], text=True).strip()
    assert subprocess.check_output(["sudo", "-n", "dmsetup", "ls"], text=True).strip() == "No devices found"
    workers = [x for x in subprocess.check_output(["ps", "-eo", "pid=,comm="], text=True).splitlines()
               if x.split()[-1] in {"fuse-ufs", "gocryptfs", "cryfs", "java", "lurker", "lurker-helper", "lurker-desktop", "cargo", "rustc", "Xvfb"}]
    assert not workers, workers
    mounts = Path("/proc/self/mountinfo").read_text()
    assert not any("/dev/mapper/lurker_" in x or "fuse.ufs" in x for x in mounts.splitlines())
    report["resources"] = {"kernel": os.uname().release, "boot_id": Path("/proc/sys/kernel/random/boot_id").read_text().strip(),
                           "workers": workers, "loops": [], "mappers": [], "mountinfo": mounts,
                           "free_bytes": {p: shutil.disk_usage(p).free for p in ("/", str(base))}}
    assert min(report["resources"]["free_bytes"].values()) >= 2 * 1024**3
    report.update(status="passed", completed_tags=["NTFS-DEPLOY", "NTFS-PRIVACY", "NTFS-NAMESPACE",
                  "HAMMER2-NAMESPACE", "UFS2-UNLINK-DIAGNOSIS", "UFS2-REQUALIFICATION"])
except BaseException as error:
    report.update(status="failed", error=repr(error))
    raise
finally:
    out.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"status": report["status"], "receipt": str(out)}))
