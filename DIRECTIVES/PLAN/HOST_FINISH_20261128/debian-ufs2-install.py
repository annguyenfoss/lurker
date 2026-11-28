"""Install only the regression-qualified external UFS2 prerequisite on Debian."""
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == "debian-core-01"
os.umask(0o077)
base = Path("/var/tmp/lurker-native-fresh-20261127-debian-storage/host-finish-20261128")
candidate_root = base / "ufs2-fragment-candidate-1"
candidate = json.loads((candidate_root / "result.json").read_text())
sha = lambda p: hashlib.file_digest(open(p, "rb"), "sha256").hexdigest()
expected = "0526e98913c851c8c8781f174f295e57dcdae082c8c1889dbd6c22337e6ec65c"
old = "afcb489fdd1e441d418883c71d5abfe45d89d1f9548a1b2fe94479375641c30d"
assert candidate["status"] == "passed-native-regression"
assert candidate["harness_commit"] == "215c31b5af0c8f21a959dd56abb1c646d96a66f8"
assert candidate["binary_sha256"] == expected and sha(candidate["binary"]) == expected
native = json.loads(Path(candidate["native_receipt"]).read_text())
assert sha(candidate["native_receipt"]) == candidate["native_receipt_sha256"]
assert native["daemon_exit"] == 0 and native["namespace"]["worker_exited_zero"]
source = candidate_root / "source/fuse-ufs-ee5c4a447da98220a11edb69a225d51379afc4fb"
assert all(sha(source / name) == digest for name, digest in candidate["source_files"].items())
assert not any("fuse.ufs" in line or "/dev/mapper/lurker_" in line
               for line in Path("/proc/self/mountinfo").read_text().splitlines())
assert subprocess.check_output(["sudo", "-n", "dmsetup", "ls"], text=True).strip() == "No devices found"
driver = Path("/usr/local/bin/fuse-ufs")
assert sha(driver) == old
for p in (driver, *driver.parents):
    st = p.lstat()
    assert st.st_uid == 0 and not stat.S_ISLNK(st.st_mode) and not st.st_mode & 0o022
products = {name: sha(Path("/usr/lib/lurker/bin") / name)
            for name in ("lurker", "lurker-helper", "lurker-desktop")}
report = {"status": "running", "harness_commit": os.environ["LURKER_TEST_SOURCE_COMMIT"],
          "candidate_commit": candidate["harness_commit"], "candidate_receipt_sha256": sha(candidate_root / "result.json"),
          "previous_driver_sha256": old, "driver_sha256": expected, "commands": [],
          "products_before": products, "classification": "administrator-installed external userspace filesystem prerequisite"}


def run(command):
    result = subprocess.run(command, capture_output=True, text=True, timeout=60)
    report["commands"].append({"argv": list(map(str, command)), "exit": result.returncode,
                               "stdout": result.stdout, "stderr": result.stderr})
    assert result.returncode == 0, result.stderr
    return result.stdout


try:
    trusted = Path("/var/lib/lurker-host-finish-20261128")
    for p in (trusted, *trusted.parents):
        st = p.lstat()
        assert st.st_uid == 0 and not stat.S_ISLNK(st.st_mode) and not st.st_mode & 0o022
    backup = trusted / ("fuse-ufs-before-fragment-" + old)
    assert not backup.exists()
    run(["sudo", "-n", "/usr/bin/install", "-m", "755", str(driver), str(backup)])
    assert sha(backup) == old
    run(["sudo", "-n", "/usr/bin/install", "-m", "755", candidate["binary"], str(driver)])
    assert sha(driver) == expected
    for p in (driver, *driver.parents):
        st = p.lstat()
        assert st.st_uid == 0 and not stat.S_ISLNK(st.st_mode) and not st.st_mode & 0o022
    report["products_after"] = {name: sha(Path("/usr/lib/lurker/bin") / name) for name in products}
    assert report["products_after"] == products
    assert not run(["dpkg", "-V", "lurker"]).strip()
    report.update(status="passed", trusted_backup=str(backup), installed_driver=str(driver),
                  installed_uid=driver.stat().st_uid, installed_mode=oct(driver.stat().st_mode & 0o777),
                  ldd=run(["ldd", str(driver)]))
except BaseException as error:
    report.update(status="failed-preserved", error=repr(error))
    raise
finally:
    (base / "ufs2-install.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"status": report["status"], "receipt": str(base / "ufs2-install.json")}))
