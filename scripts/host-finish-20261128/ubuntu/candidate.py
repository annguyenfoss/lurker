#!/usr/bin/env python3
"""Ubuntu-only frozen-source build/package recipe; run under remote-test host lock."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tarfile
import time

assert os.getuid() == os.geteuid() == 1300
assert os.uname().nodename == "ubuntu-core-01"
SOURCE = Path.cwd()
JOB = Path(os.environ["LURKER_TEST_JOB_DIR"])
COMMIT = os.environ["LURKER_TEST_SOURCE_COMMIT"]
WORK = Path.home() / ".cache/lurker/native-fresh-20261127-ubuntu/e927-build-storage"
assert os.path.ismount(WORK)
OUT = WORK / "host-finish-20261128" / COMMIT
OUT.mkdir(mode=0o700, parents=True, exist_ok=True)
ENV = dict(os.environ, CARGO_TARGET_DIR=str(WORK / "cargo-target"),
           CARGO_BUILD_JOBS="1", TMPDIR=str(WORK / "tmp"),
           PYTHONDONTWRITEBYTECODE="1")
for key in list(ENV):
    if key in {"RUSTFLAGS", "CARGO_ENCODED_RUSTFLAGS", "CARGO_BUILD_TARGET", "CARGO_INCREMENTAL"} or key.startswith("CARGO_PROFILE_"):
        ENV.pop(key)


def sha(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def guard():
    for path in [Path("/"), WORK, Path.home() / ".cargo"]:
        assert shutil.disk_usage(path).free >= 2 * 1024**3, ("space floor", str(path))
    available = next(int(line.split()[1]) * 1024 for line in Path("/proc/meminfo").read_text().splitlines() if line.startswith("MemAvailable:"))
    assert available >= 512 * 1024**2, ("RAM floor", available)


def run(args, timeout=3600):
    guard()
    child = subprocess.Popen(list(map(str, args)), env=ENV, start_new_session=True)
    deadline = time.monotonic() + timeout
    try:
        while child.poll() is None:
            guard()
            assert time.monotonic() < deadline, "stage timeout"
            time.sleep(2)
    finally:
        if child.poll() is None:
            os.killpg(child.pid, signal.SIGTERM)
            try:
                child.wait(timeout=10)
            except subprocess.TimeoutExpired:
                os.killpg(child.pid, signal.SIGKILL)
                child.wait()
    assert child.returncode == 0, (args[0], child.returncode)


mode = sys.argv[1]
if mode in {"check", "test", "build"}:
    args = ["cargo", mode, "--workspace", "--locked", "--offline"]
    if mode == "test":
        args.append("--no-fail-fast")
    if mode == "build":
        args.append("--message-format=json")
    run(args)
elif mode == "package":
    donor = WORK / "host-finish-20261128/inputs/cryptomator-sdk-e71-linux-x86_64.tar.gz"
    assert sha(donor) == "2e3ea3d71652932c79c724872fdbec4680eb9440defea6c58fd1c27e39c4657a"
    sdk = OUT / "donor"
    sdk.mkdir(mode=0o700)
    with tarfile.open(donor) as archive:
        archive.extractall(sdk, filter="data")
    identity = ["--source-root", SOURCE, "--source-commit", COMMIT,
                "--source-manifest", JOB / "source-manifest.json"]
    stage = [sys.executable, SOURCE / "scripts/stage-unix.py"]
    binaries = WORK / "cargo-target/debug"
    record = OUT / "rust-binaries.json"
    run([*stage, "record", *identity, "--kind", "binaries", "--desktop",
         "--directory", binaries, "--cargo-log", JOB / "rust-build.log", "--output", record])
    args = [*stage, "stage", *identity, "--desktop", "--binaries", binaries,
            "--binary-manifest", record, "--output", OUT / "stage"]
    for backend in ["luks", "luks1", "veracrypt", "gocryptfs", "cryfs", "cryptomator"]:
        args += ["--select", backend]
    for kind, path in [
        ("veracrypt-userspace", WORK / "crypto-ubuntu-e927"),
        ("gocryptfs", Path.home() / ".cache/lurker/final-16aa1f4/gocryptfs"),
        ("cryfs", WORK.parent / "cryfs-donor-195b56b"),
        ("cryptomator", sdk / "cryptomator"),
    ]:
        args += ["--backend", kind + "=" + str(path)]
    run(args)
    archive = OUT / "stage/package.tar.gz"
    package = OUT / "lurker.deb"
    run([sys.executable, SOURCE / "scripts/build-linux-package.py", "--archive", archive,
         "--sha256", sha(archive), "--source-commit", COMMIT,
         "--version", "0.1.0+hostfinish20261128." + COMMIT[:7], "--output", package])
    receipt = {"status": "passed", "source_commit": COMMIT, "runner_job": str(JOB),
               "cargo_target": str(binaries.parent), "archive": str(archive),
               "archive_sha256": sha(archive), "package": str(package), "package_sha256": sha(package),
               "cryptomator_donor_commit": "e71db1bd6b2d76567fbf0e61cb826a88fa6df817",
               "cryptomator_donor_archive_sha256": sha(donor),
               "binaries": {name: sha(binaries / name) for name in ["lurker", "lurker-helper", "lurker-desktop"]}}
    (OUT / "candidate.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt))
else:
    raise ValueError(mode)
