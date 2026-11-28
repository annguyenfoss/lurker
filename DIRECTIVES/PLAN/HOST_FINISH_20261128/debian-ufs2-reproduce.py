"""One disposable ordinary UFS2 namespace reproduction; capture the real daemon exit."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
import traceback

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == "debian-core-01"
assert os.uname().release == "6.12.118+deb13-cloud-amd64"
parser = argparse.ArgumentParser(__doc__)
parser.add_argument("--run", default="ufs2-installed-reproduction-1")
parser.add_argument("--driver", type=Path, default=Path("/usr/local/bin/fuse-ufs"))
parser.add_argument("--driver-sha256", default="afcb489fdd1e441d418883c71d5abfe45d89d1f9548a1b2fe94479375641c30d")
args = parser.parse_args()
assert Path(args.run).name == args.run and args.run not in ("", ".", "..")
os.umask(0o077)
base = Path("/var/tmp/lurker-native-fresh-20261127-debian-storage/host-finish-20261128")
root = base / args.run
root.mkdir(mode=0o700)
assert min(shutil.disk_usage(p).free for p in ("/", root)) >= 2 * 1024**3
source = Path(__file__).resolve().parents[3]
probe = source / "scripts/test-mounted-namespace.py"
sha = lambda p: hashlib.file_digest(open(p, "rb"), "sha256").hexdigest()
assert sha(probe) == "9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6"
driver = args.driver.resolve(strict=True)
assert sha(driver) == args.driver_sha256
spec = importlib.util.spec_from_file_location("namespace", probe)
ns = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ns)
seed, mount, image = root / "seed", root / "mount", root / "native.img"
seed.mkdir(mode=0o700)
mount.mkdir(mode=0o700)
with image.open("xb") as stream:
    stream.truncate(536870912)
report = {"status": "running", "harness_commit": os.environ["LURKER_TEST_SOURCE_COMMIT"],
          "controller_sha256": sha(__file__), "driver": str(driver), "driver_sha256": sha(driver),
          "formatter_sha256": sha("/usr/local/bin/makefs-freebsd"),
          "uid": os.getuid(), "euid": os.geteuid(), "kernel": os.uname().release,
          "boot_id": Path("/proc/sys/kernel/random/boot_id").read_text().strip(),
          "image": str(image), "image_bytes": image.stat().st_size,
          "transport": "native userspace FUSE over disposable regular file",
          "comparison_limit": "Original product failure used LUKS2 mapped block storage; this isolates the same userspace driver/layout/workload without outer crypto.",
          "commands": []}


def save():
    temp = root / "result.json.tmp"
    temp.write_text(json.dumps(report, indent=2) + "\n")
    temp.replace(root / "result.json")


try:
    command = ["/usr/local/bin/makefs-freebsd", "-t", "ffs", "-B", "little", "-o",
               "version=2,bsize=32768,fsize=4096", "-s", str(image.stat().st_size), str(image), str(seed)]
    with (root / "format.log").open("xb") as log:
        result = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT, timeout=120)
    report["commands"].append({"argv": command, "exit": result.returncode})
    assert result.returncode == 0
    report["formatted_sha256"] = sha(image)
    command = [str(driver), "-f", "-vvv", "-o", "rw,fsname=" + str(image), str(image), str(mount)]
    with (root / "daemon.log").open("xb") as log:
        process = subprocess.Popen(command, stdout=log, stderr=subprocess.STDOUT,
                                   env=dict(os.environ, RUST_BACKTRACE="1"))
        report.update(daemon_pid=process.pid, daemon_argv=command,
                      daemon_birth=Path(f"/proc/{process.pid}/stat").read_text())
        save()
        for _ in range(200):
            if os.path.ismount(mount) or process.poll() is not None:
                break
            time.sleep(.025)
        assert os.path.ismount(mount), "No native mount; refuse underlay access"
        record = ns.mount_record(Path("/proc/self/mountinfo").read_text(), mount)
        ns.validate_record(record, record["mount_id"], str(image), "fuse.ufs")
        report["native_mount"] = record
        command = ["strace", "-f", "-tt", "-o", str(root / "syscalls.log"), "-e",
                   "trace=unlink,unlinkat,rmdir,fsync,fdatasync,rename,renameat,renameat2",
                   sys.executable, str(probe), str(mount), "--expect-mount-id", record["mount_id"],
                   "--expect-source", str(image), "--expect-fstype", "fuse.ufs", "--expect-euid", "1300",
                   "--receipt", str(root / "namespace.json"), "--timeout", "45"]
        with (root / "namespace.log").open("xb") as output:
            result = subprocess.run(command, stdout=output, stderr=subprocess.STDOUT, timeout=60)
        report["commands"].append({"argv": command, "exit": result.returncode})
        report["namespace"] = json.loads((root / "namespace.json").read_text())
        report["daemon_exit_before_close"] = process.poll()
        save()
        assert not report["namespace"].get("worker_remaining")
        assert not report["namespace"].get("cleanup_prohibited_until_worker_and_mount_reviewed")
        # Ordinary native unmount accounts for this diagnostic resource only;
        # it cannot convert a failed namespace into a product success.
        if os.path.ismount(mount):
            result_close = subprocess.run(["fusermount3", "-u", str(mount)], capture_output=True,
                                          text=True, timeout=30)
            report["normal_native_unmount"] = {"exit": result_close.returncode,
                                               "stdout": result_close.stdout, "stderr": result_close.stderr}
            assert result_close.returncode == 0
        else:
            report["normal_native_unmount"] = {"status": "already-unmounted-by-daemon"}
        report["daemon_exit"] = process.wait(timeout=10)
        report["mount_remaining"] = os.path.ismount(mount)
        assert not report["mount_remaining"]
        report["status"] = "failure-captured" if result.returncode or process.returncode else "passed-no-failure-reproduced"
except BaseException as error:
    report.update(status="failed-preserved", error=repr(error), traceback=traceback.format_exc())
    raise
finally:
    save()
    print(json.dumps({"status": report["status"], "receipt": str(root / "result.json")}))
