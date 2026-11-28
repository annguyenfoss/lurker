"""Install the verified Debian candidate using administrator-controlled dpkg."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import stat
import subprocess

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == "debian-core-01"
base = Path("/var/tmp/lurker-native-fresh-20261127-debian-storage/host-finish-20261128")
source = Path(__file__).resolve().parents[3]
record = json.loads((base / "package-6b58e2cb2f0e/result.json").read_text())
assert record["status"] == "passed"
sha = lambda p: hashlib.file_digest(open(p, "rb"), "sha256").hexdigest()
assert sha(record["package"]) == record["package_sha256"]
assert not any("/dev/mapper/lurker_" in line or "fuse.cryfs" in line or "fuse.gocryptfs" in line
               for line in Path("/proc/self/mountinfo").read_text().splitlines())
assert subprocess.check_output(["sudo", "-n", "/sbin/dmsetup", "ls"], text=True).strip() == "No devices found"
report = {"product_commit": record["product_commit"], "package_sha256": record["package_sha256"],
          "previous_version": subprocess.check_output(["dpkg-query", "-W", "-f=${Version}", "lurker"], text=True),
          "commands": [], "status": "running"}


def run(command):
    result = subprocess.run(command, capture_output=True, text=True, timeout=180)
    report["commands"].append({"argv": list(map(str, command)), "exit": result.returncode,
                               "stdout": result.stdout, "stderr": result.stderr})
    assert result.returncode == 0, result.stderr
    return result.stdout


try:
    # Preserve the already-retained e927 installer; copy candidate bytes to a trusted prefix.
    previous = base.parent / "unprivileged-e927/lurker-e927e40.deb"
    assert previous.is_file()
    report["previous_package"] = {"path": str(previous), "sha256": sha(previous)}
    trusted = Path("/var/lib/lurker-host-finish-20261128")
    run(["sudo", "-n", "/usr/bin/install", "-d", "-m", "755", str(trusted)])
    package = trusted / Path(record["package"]).name
    run(["sudo", "-n", "/usr/bin/install", "-m", "644", record["package"], str(package)])
    assert sha(package) == record["package_sha256"]
    for p in (package, *package.parents):
        st = p.lstat()
        assert st.st_uid == 0 and not stat.S_ISLNK(st.st_mode) and not st.st_mode & 0o022
    run(["sudo", "-n", "/usr/bin/dpkg", "--install", str(package)])
    assert not run(["dpkg", "-V", "lurker"]).strip()
    prefix = Path("/usr/lib/lurker")
    manifest = json.loads((prefix / "share/lurker/manifest.json").read_text())
    assert manifest["source_commit"] == record["product_commit"]
    spec = importlib.util.spec_from_file_location("unix_package", source / "scripts/unix_package.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.STAGE.file_manifest(prefix, exclude=("share/lurker/manifest.json",)) == manifest["files"]
    module.verify_rust_notices(prefix, record["product_commit"], manifest["files"])
    for name in manifest["files"]:
        path = prefix / name
        assert path.lstat().st_uid == 0
        for p in (path.resolve(), *path.resolve().parents):
            st = p.stat()
            assert st.st_uid == 0 and not st.st_mode & 0o022, p
    for name, digest in record["products"].items():
        assert sha(prefix / "bin" / name) == digest
    report.update(status="passed", files_verified=len(manifest["files"]),
                  installed_version=run(["dpkg-query", "-W", "-f=${Version}", "lurker"]),
                  installed_manifest_sha256=sha(prefix / "share/lurker/manifest.json"),
                  capabilities=json.loads(run([str(prefix / "bin/lurker-helper"), "capabilities"])))
except BaseException as error:
    report.update(status="failed-preserved", error=repr(error))
    raise
finally:
    (base / "install.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"status": report["status"], "receipt": str(base / "install.json")}))
