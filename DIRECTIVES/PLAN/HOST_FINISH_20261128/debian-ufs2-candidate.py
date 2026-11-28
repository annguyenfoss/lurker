"""Build the minimal Debian host-userspace correction and run its native regression."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == "debian-core-01"
os.umask(0o077)
repo = Path(__file__).resolve().parents[3]
storage = Path("/var/tmp/lurker-native-fresh-20261127-debian-storage")
base = storage / "host-finish-20261128"
root = base / "ufs2-fragment-candidate-1"
root.mkdir(mode=0o700)
assert min(shutil.disk_usage(p).free for p in ("/", root)) >= 2 * 1024**3
sha = lambda p: hashlib.file_digest(open(p, "rb"), "sha256").hexdigest()
archive = storage / "inputs/ufs2-current.tar.gz"
assert sha(archive) == "b8b75a51a12f05090388f5aeff1f11b53f0482ab8299edfee7ccac40d4923243"
source_root = root / "source"
source_root.mkdir(mode=0o700)
with tarfile.open(archive) as tree:
    for member in tree.getmembers():
        if member.isfile() or member.isdir():
            tree.extract(member, source_root, filter="data")
        else:
            assert member.issym(), member.name
source = source_root / "fuse-ufs-ee5c4a447da98220a11edb69a225d51379afc4fb"
target = root / "target"
shutil.copytree(storage / "driver-build/ufs2-target", target, symlinks=True)
(source / "target").symlink_to(target, target_is_directory=True)
env = dict(os.environ, PATH=str(Path.home() / ".cargo/bin") + ":" + os.environ.get("PATH", ""),
           CARGO_TARGET_DIR=str(target), CARGO_BUILD_JOBS="1", CARGO_NET_OFFLINE="true")
report = {"status": "running", "harness_commit": os.environ["LURKER_TEST_SOURCE_COMMIT"],
          "upstream_revision": "ee5c4a447da98220a11edb69a225d51379afc4fb",
          "archive_sha256": sha(archive), "workers": 1, "commands": [], "patches": [],
          "installed_driver_before": sha("/usr/local/bin/fuse-ufs"),
          "classification": "Existing native userspace driver correction; no kernel code"}


def save():
    temp = root / "result.json.tmp"
    temp.write_text(json.dumps(report, indent=2) + "\n")
    temp.replace(root / "result.json")


def run(name, command):
    assert min(shutil.disk_usage(p).free for p in ("/", root)) >= 2 * 1024**3
    log = root / (name + ".log")
    with log.open("xb") as stream:
        result = subprocess.run(command, cwd=source, env=env, stdout=stream,
                                stderr=subprocess.STDOUT, timeout=600)
    report["commands"].append({"argv": list(map(str, command)), "exit": result.returncode,
                               "log": str(log), "log_sha256": sha(log)})
    save()
    assert result.returncode == 0, log


try:
    previous = repo / "DIRECTIVES/PLAN/NATIVE_FRESH_20261127"
    for suffix, digest in [
        ("NOREPLACE", "c9d71d6a6c24f69b0e1d64653983ad9995e9fd8e7b0b3409dc8deabdc352dc13"),
        ("BARRIER", "292718aec4842afc10668c293dc5d3137abaad77bae49fed8e539be5325932a7"),
        ("READDIR", "e5749cfe9b04b036843c43d5a75ccdb03af2f28c46add783dccdcca64ee41134")]:
        patch = previous / ("FEDORA_FUSE_UFS_" + suffix + ".patch")
        assert sha(patch) == digest
        run("apply-" + suffix.lower(), ["git", "apply", "--unidiff-zero", str(patch)])
        report["patches"].append({"path": str(patch), "sha256": digest})
    qualified = json.loads((storage / "driver-build/ufs2-pagination-provenance.json").read_text())
    for name, digest in qualified["source_files"].items():
        assert sha(source / name) == digest, name
    report["reconstructed_installed_source_matches"] = True
    baseline = {str(p.relative_to(source)): sha(p) for p in source.rglob("*") if p.is_file()}
    patch = Path(__file__).with_name("DEBIAN_FUSE_UFS_FRAGMENT_BOUNDARY.patch")
    run("apply-fragment-boundary", ["git", "apply", "--unidiff-zero", str(patch)])
    report["patches"].append({"path": str(patch), "sha256": sha(patch)})
    candidate = {str(p.relative_to(source)): sha(p) for p in source.rglob("*") if p.is_file()}
    assert set(candidate) == set(baseline)
    assert [name for name in baseline if baseline[name] != candidate[name]] == ["rufs/src/ufs/balloc.rs"]
    report["source_files"] = candidate
    for name in candidate:
        os.utime(source / name, None, follow_symlinks=False)
    run("rufs-tests", ["cargo", "test", "--locked", "--offline", "-p", "rufs", "--lib", "--ignore-rust-version"])
    run("native-build", ["make", "FUSE_UFS_FLAGS=-p fuse-ufs --ignore-rust-version --no-default-features -F Linux --locked --offline"])
    assert all(sha(source / name) == digest for name, digest in candidate.items())
    binary = root / "fuse-ufs-candidate"
    shutil.copy2(source / "fuse-ufs-bin", binary)
    report.update(binary=str(binary), binary_sha256=sha(binary))
    save()
    run("native-regression", [sys.executable, str(Path(__file__).with_name("debian-ufs2-reproduce.py")),
                              "--run", "ufs2-fragment-regression-1", "--driver", str(binary),
                              "--driver-sha256", sha(binary)])
    native = json.loads((base / "ufs2-fragment-regression-1/result.json").read_text())
    assert native["status"] == "passed-no-failure-reproduced" and native["daemon_exit"] == 0
    assert native["namespace"]["status"] == "passed" and native["namespace"]["worker_exited_zero"]
    assert len(native["namespace"]["actions"]) == 11 and not native["mount_remaining"]
    assert report["installed_driver_before"] == sha("/usr/local/bin/fuse-ufs")
    report.update(status="passed-native-regression", native_receipt=str(base / "ufs2-fragment-regression-1/result.json"),
                  native_receipt_sha256=sha(base / "ufs2-fragment-regression-1/result.json"),
                  daemon_exit=0, namespace_actions=11, installed_driver_unchanged=True)
except BaseException as error:
    report.update(status="failed-preserved", error=repr(error))
    raise
finally:
    save()
    print(json.dumps({"status": report["status"], "receipt": str(root / "result.json")}))
