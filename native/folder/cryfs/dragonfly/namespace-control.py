#!/usr/bin/env python3
"""Exercise native source anchoring; all dummy payload I/O belongs to UID1300."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import tempfile


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def controlled(path):
    for item in [path, *path.parents]:
        info = item.lstat()
        if info.st_uid or info.st_mode & 0o022 or item.is_symlink():
            raise RuntimeError("untrusted installed path: " + str(item))


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--target", action="store_true")
    mode.add_argument("--finish-failed-targets", action="store_true")
    args = parser.parse_args()
    if platform.system() != "DragonFly" or os.getuid() != 1300 or os.geteuid() != 1300:
        raise RuntimeError("native login UID1300 required")
    here = Path(__file__).resolve().parent
    control = here / ("target-failure-close.c" if args.finish_failed_targets else "target-control.c" if args.target else "namespace-control.c")
    job = Path(os.environ["LURKER_TEST_JOB_DIR"])
    work = Path(os.environ["LURKER_NATIVE_CACHE_DIR"]) / ("namespace-" + job.name)
    work.mkdir(mode=0o700)
    if shutil.disk_usage(work).free < 1024 ** 3:
        raise RuntimeError("less than 1GiB free")
    record = {"status": "incomplete", "source": os.environ["LURKER_TEST_SOURCE_COMMIT"],
              "scope": "stock native null-mount namespace control; no actual CryFS support claim",
              "input_sha256": sha(control), "commands": []}
    def run(argv, timeout=60):
        log = work / ("command-%02d.log" % len(record["commands"]))
        with log.open("wb") as stream:
            result = subprocess.run(list(map(str, argv)),stdout=stream,stderr=subprocess.STDOUT,timeout=timeout)
        record["commands"].append({"argv": list(map(str, argv)), "exit": result.returncode,
                                   "log": str(log), "sha256": sha(log)})
        if result.returncode:
            raise RuntimeError("native command failed; see " + str(log))
        return log.read_text()
    try:
        base = Path.home() / ".cache/lurker/native-fresh-20261127-dragonflybsd/base-source/sys"
        record["native_null_header_sha256"] = sha(base / "vfs/nullfs/null.h")
        binary = work / "namespace-control"
        run(["/usr/bin/cc", "-std=gnu11", "-Wall", "-Wextra", "-Werror", "-I" + str(base),
             control, "-o", binary])
        record["binary_sha256"] = sha(binary)
        for line in run(["/usr/bin/ldd",binary]).splitlines():
            if "=>" in line:
                library = Path(line.split("=>",1)[1].strip().split()[0])
                if not library.is_absolute() or not str(library).startswith(("/lib/", "/usr/lib/")):
                    raise RuntimeError("non-base dependency")
                controlled(library)
        prefix = Path("/usr/local/libexec/lurker-dfly-pilot") / ("namespace" + job.name.replace("-", ""))
        controlled(prefix.parent)
        if prefix.exists():
            raise RuntimeError("fresh administrator prefix required")
        run(["sudo", "-n", "/bin/mkdir", "-m", "0755", prefix])
        installed = prefix / binary.name
        run(["sudo", "-n", "/usr/bin/install", "-o", "root", "-g", "wheel", "-m", "0555", binary, installed])
        controlled(installed)
        if sha(installed) != record["binary_sha256"]:
            raise RuntimeError("installed control differs")
        if args.finish_failed_targets:
            record["events"] = [json.loads(line) for line in run(["sudo","-n",installed]).splitlines()]
            record["status"] = record["events"][-1]["status"]
            return
        if args.target:
            # The native cached mount names are eighty-byte arrays. Keep every
            # target variant untruncated so the identity observation is useful.
            fixture = Path(tempfile.mkdtemp(prefix="ldt-",dir="/tmp"))
        else:
            fixture = Path.home() / ".cache/lurker/host-finish-20261128-dragonflybsd" / ("namespace-" + job.name)
            fixture.mkdir(mode=0o700)
        source = fixture / "source"; source.mkdir(mode=0o700)
        (source / "original").write_bytes(b"original")
        if args.target:
            parent = fixture / "targets"; parent.mkdir(mode=0o700)
            (parent / "target").mkdir(mode=0o700)
        record["fixture"] = str(fixture)
        events = [json.loads(line) for line in run(["sudo", "-n", installed, source]).splitlines()]
        record["events"] = events
        record["status"] = events[-1]["status"]
    finally:
        (work / "result.json").write_text(json.dumps(record,indent=2)+"\n")
        print(json.dumps({"status": record["status"], "result": str(work / "result.json")}))


if __name__ == "__main__":
    main()
