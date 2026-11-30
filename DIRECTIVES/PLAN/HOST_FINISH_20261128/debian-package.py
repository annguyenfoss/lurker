"""Stage Debian's exact build with existing verified native-only backend inputs."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

assert os.getuid() == os.geteuid() == 1300
assert os.uname().nodename == "debian-core-01"
os.umask(0o077)
storage = Path("/var/tmp/lurker-native-fresh-20261127-debian-storage")
root = storage / "host-finish-20261128"
job = Path(sys.argv[1]).resolve(strict=True)
build = json.loads((job / "result.json").read_text())
assert build["status"] == "passed"
assert all(any(s["name"] == name and s["status"] == "passed"
               for s in build["stages"]) for name in ("rust-check", "rust-tests", "rust-build"))
source = job / "source"
commit = build["commit"]
out = root / ("package-" + commit[:12])
out.mkdir(mode=0o700)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", TMPDIR=str(out))
for name in list(env):
    if name.startswith(("LD_", "LURKER_")):
        del env[name]
sha = lambda p: hashlib.file_digest(open(p, "rb"), "sha256").hexdigest()
report = {"status": "running", "product_commit": commit, "build_job": str(job),
          "build_result_sha256": sha(job / "result.json"), "commands": [],
          "uid": os.getuid(), "euid": os.geteuid(), "pid": os.getpid()}


def save():
    temp = out / "result.json.tmp"
    temp.write_text(json.dumps(report, indent=2) + "\n")
    temp.replace(out / "result.json")


def run(name, args):
    log = out / (name + ".log")
    record = {"name": name, "argv": list(map(str, args)), "log": str(log)}
    report["commands"].append(record)
    save()
    with log.open("xb") as stream:
        child = subprocess.Popen(args, cwd=source, env=env, stdout=stream,
                                 stderr=subprocess.STDOUT)
        record["pid"] = child.pid
        save()
        deadline = time.monotonic() + 1200
        while child.poll() is None:
            if min(shutil.disk_usage(p).free for p in ("/", root)) < 2 * 1024**3:
                child.terminate()
                child.wait(timeout=30)
                raise RuntimeError("Storage safety floor reached")
            if time.monotonic() > deadline:
                raise RuntimeError("Command still live; preserve and reconcile pid " + str(child.pid))
            time.sleep(1)
    record.update(exit_code=child.returncode, log_sha256=sha(log))
    save()
    assert child.returncode == 0, log


try:
    python = sys.executable
    stage = [python, str(source / "scripts/stage-unix.py")]
    identity = ["--source-root", str(source), "--source-commit", commit,
                "--source-manifest", str(job / "source-manifest.json")]
    binaries = root / "cargo-target/debug"
    manifest = out / "binaries.json"
    run("record", stage + ["record", *identity, "--kind", "binaries", "--desktop",
                          "--directory", str(binaries), "--cargo-log", str(job / "rust-build.log"),
                          "--output", str(manifest)])
    command = stage + ["stage", *identity, "--desktop", "--binaries", str(binaries),
                       "--binary-manifest", str(manifest), "--output", str(out / "stage")]
    for backend in ("luks", "luks1", "veracrypt", "gocryptfs", "cryfs", "cryptomator"):
        command += ["--select", backend]
    inputs = {
        "veracrypt-create": storage / "inputs/veracrypt-create-host-fuse",
        "gocryptfs": Path.home() / ".cache/lurker/cryptomator-9ff2b5b0b240-release/gocryptfs",
        "cryfs": storage / "cryfs-builder/artifacts",
        "cryptomator": storage / "cryptomator-sdk-e71-linux-1/artifact",
    }
    report["backend_inputs"] = {name: str(path) for name, path in inputs.items()}
    for name, path in inputs.items():
        command += ["--backend", name + "=" + str(path)]
    run("stage", command)
    archive = out / "stage/package.tar.gz"
    package = out / ("lurker-" + commit[:12] + ".deb")
    version = "0.1.0+hostfinish20261128." + commit[:12]
    run("native-package", [python, str(source / "scripts/build-linux-package.py"),
                           "--archive", str(archive), "--sha256", sha(archive),
                           "--source-commit", commit, "--version", version,
                           "--output", str(package)])
    report.update(status="passed", archive_sha256=sha(archive),
                  package=str(package), package_sha256=sha(package), version=version,
                  products={p: sha(binaries / p) for p in ("lurker", "lurker-helper", "lurker-desktop")})
except BaseException as error:
    report.update(status="failed-preserved", error=repr(error))
    raise
finally:
    save()
    print(json.dumps({"status": report["status"], "receipt": str(out / "result.json")}))
