#!/usr/bin/env python3
"""Build only the native held-cwd close control; reuse the unchanged engine."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--underlay", action="store_true")
    mode.add_argument("--parent", action="store_true")
    args = parser.parse_args()
    if platform.system() != "DragonFly" or os.getuid() != os.geteuid() or os.getuid() != 1300:
        raise RuntimeError("native login UID1300 required")
    old = Path.home() / (".cache/lurker/remote-test/native/4ebc4830b9954a0e3c58/"
                        "adapters-20261128T080623Z-5cdc2438-dragonflybsd")
    record = json.loads((old / "result.json").read_text())
    here = Path(__file__).resolve().parent
    for name in ["go-fuse.patch", "gocryptfs.patch"]:
        if sha(here / name) != record["inputs"][name]:
            raise RuntimeError("engine inputs changed; build the full candidate")
    if sha(here / "adapter_test.go") != sha(old / "engine/internal/dragonflycheck/adapter_test.go"):
        raise RuntimeError("native engine controls changed")
    if sha(old / "gocryptfs") != record["binary_sha256"]:
        raise RuntimeError("previous engine artifact changed")
    definition = "BROKER_PARENT_CLOSE_CONTROL" if args.parent else "BROKER_UNDERLAY_CLOSE_CONTROL" if args.underlay else "BROKER_HELD_CLOSE_CONTROL"
    work = Path(os.environ["LURKER_NATIVE_CACHE_DIR"]) / (("parent-close-" if args.parent else "underlay-close-" if args.underlay else "held-close-") + Path(os.environ["LURKER_TEST_JOB_DIR"]).name)
    work.mkdir(mode=0o700)
    if shutil.disk_usage(work).free < 1024 ** 3:
        raise RuntimeError("less than 1GiB free")
    shutil.copyfile(old / "gocryptfs", work / "gocryptfs")
    (work / "gocryptfs").chmod(0o755)
    base = Path.home() / ".cache/lurker/native-fresh-20261127-dragonflybsd"
    argv = ["cc", "-std=gnu11", "-Wall", "-Wextra", "-Werror", "-D" + definition,
            "-I" + str(base / "base-source/sys"), str(here / "broker.c"), "-o", str(work / "broker")]
    with (work / "compile.log").open("wb") as stream:
        p = subprocess.run(argv, stdout=stream, stderr=subprocess.STDOUT, timeout=60)
    result = {"status": "compiled-native-controls-passed-no-live-mount" if not p.returncode else "compile-failed",
              "source": os.environ["LURKER_TEST_SOURCE_COMMIT"], "commands": [{"argv": argv, "exit": p.returncode}],
              "binary_sha256": sha(work / "gocryptfs"),
              "native_test_counts": record["native_test_counts"], "inputs": record["inputs"],
              "native_controls_reused_from": str(old / "result.json"),
              "components": {"gocryptfs": {"source": record["source"], "reused": True},
                             "broker": {"source": os.environ["LURKER_TEST_SOURCE_COMMIT"],
                                        "compile_definition": definition}},
              "scope": "supported native unmount(cwd) control; no kernel modification or mount in build"}
    if not p.returncode:
        result["broker_sha256"] = sha(work / "broker")
    (work / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "result": str(work / "result.json")}))
    return bool(p.returncode)


if __name__ == "__main__":
    raise SystemExit(main())
