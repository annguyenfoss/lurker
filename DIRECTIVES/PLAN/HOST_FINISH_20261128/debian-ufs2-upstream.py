"""Unmodified pinned upstream UFS2 control, built/tested only on Debian."""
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
storage = Path("/var/tmp/lurker-native-fresh-20261127-debian-storage")
base = storage / "host-finish-20261128"
root = base / "ufs2-unmodified-upstream-1"
root.mkdir(mode=0o700)
assert min(shutil.disk_usage(p).free for p in ("/", root)) >= 2 * 1024**3
sha = lambda p: hashlib.file_digest(open(p, "rb"), "sha256").hexdigest()
archive = storage / "inputs/ufs2-current.tar.gz"
expected_archive = "b8b75a51a12f05090388f5aeff1f11b53f0482ab8299edfee7ccac40d4923243"
assert sha(archive) == expected_archive
source_root = root / "source"
source_root.mkdir(mode=0o700)
with tarfile.open(archive) as tree:
    links = {}
    for member in tree.getmembers():
        if member.isfile() or member.isdir():
            tree.extract(member, source_root, filter="data")
        elif member.issym():
            links[member.name] = member.linkname
        else:
            raise RuntimeError("Unexpected source archive member: " + member.name)
source = source_root / "fuse-ufs-ee5c4a447da98220a11edb69a225d51379afc4fb"
before = {str(p.relative_to(source)): sha(p) for p in source.rglob("*") if p.is_file()}
target = root / "target"
# Copy the small closed host-driver cache; neither its source nor output is changed.
cache = storage / "driver-build/ufs2-target"
shutil.copytree(cache, target, symlinks=True)
env = dict(os.environ, PATH=str(Path.home() / ".cargo/bin") + ":" + os.environ.get("PATH", ""),
           CARGO_TARGET_DIR=str(target), CARGO_BUILD_JOBS="1", CARGO_NET_OFFLINE="true")
report = {"status": "running", "harness_commit": os.environ["LURKER_TEST_SOURCE_COMMIT"],
          "upstream_revision": "ee5c4a447da98220a11edb69a225d51379afc4fb",
          "source_archive_sha256": expected_archive, "source_files": before,
          "unextracted_documentation_links": links, "commands": [], "workers": 1,
          "purpose": "Unmodified upstream comparison; no driver installation or competing correction"}


def save():
    temp = root / "result.json.tmp"
    temp.write_text(json.dumps(report, indent=2) + "\n")
    temp.replace(root / "result.json")


def run(name, command, cwd):
    log = root / (name + ".log")
    with log.open("xb") as output:
        result = subprocess.run(command, cwd=cwd, env=env, stdout=output,
                                stderr=subprocess.STDOUT, timeout=600)
    report["commands"].append({"argv": list(map(str, command)), "cwd": str(cwd),
                               "exit": result.returncode, "log": str(log), "log_sha256": sha(log)})
    save()
    assert result.returncode == 0, log


try:
    # The archive timestamps predate the copied cache. Refresh actual source inputs.
    for name in before:
        os.utime(source / name, None, follow_symlinks=False)
    run("rufs-tests", ["cargo", "test", "--locked", "--offline", "-p", "rufs", "--lib"], source)
    run("upstream-build", ["cargo", "build", "--release", "--locked", "--offline", "--bin", "fuse-ufs",
                            "--no-default-features", "--features", "Linux"], source)
    assert before == {str(p.relative_to(source)): sha(p) for p in source.rglob("*") if p.is_file()}
    binary = root / "fuse-ufs-unmodified"
    shutil.copy2(target / "release/fuse-ufs", binary)
    report.update(binary=str(binary), binary_sha256=sha(binary), source_unchanged=True)
    save()
    controller = Path(__file__).with_name("debian-ufs2-reproduce.py")
    run("upstream-reproduction", [sys.executable, str(controller), "--run", "ufs2-upstream-reproduction-1",
                                  "--driver", str(binary), "--driver-sha256", sha(binary)], source)
    observed = json.loads((base / "ufs2-upstream-reproduction-1/result.json").read_text())
    report.update(status="comparison-captured", native_outcome=observed["status"],
                  daemon_exit=observed["daemon_exit"], namespace_status=observed["namespace"]["status"],
                  mount_remaining=observed["mount_remaining"],
                  installed_driver_unchanged=sha("/usr/local/bin/fuse-ufs") ==
                  "afcb489fdd1e441d418883c71d5abfe45d89d1f9548a1b2fe94479375641c30d")
    assert report["installed_driver_unchanged"]
except BaseException as error:
    report.update(status="failed-preserved", error=repr(error))
    raise
finally:
    save()
    print(json.dumps({"status": report["status"], "receipt": str(root / "result.json")}))
