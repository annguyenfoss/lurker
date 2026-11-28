#!/usr/bin/env python3
"""Build native caller-target brokers around the exact shared-builder Go image."""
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
    if platform.system() != "DragonFly" or os.getuid() != os.geteuid() or os.getuid() != 1300:
        raise RuntimeError("native caller1300 required")
    here = Path(__file__).resolve().parent
    shared = Path.home() / ".cache/lurker/remote-test/native/b5de0a2bb8681c35dddd/shared-folder-output"
    manifest = json.loads((shared / "gocryptfs.json").read_text())
    expected = {"native/folder/gocryptfs/dragonfly/" + name: sha(here / name)
                for name in ["go-fuse.patch", "gocryptfs.patch"]}
    if (manifest["patches"] != expected or manifest["revision"] != "756cd453d7afe69fd2a00a7592fd2d9869a6f756" or
            manifest["go_fuse_revision"] != "2d50fff207d78c197869fa492eff3a79bc1d8408" or
            manifest["target"] != {"GOOS": "dragonfly", "GOARCH": "amd64"} or
            manifest["sha256"] != "7ef5fbcaf0213e9c83f7866cd4eb4c136fd031dcda5bc6bb4036afb70e0fd072" or
            sha(shared / "gocryptfs") != manifest["sha256"]):
        raise RuntimeError("exact shared-builder artifact/pins changed")
    for name, digest in manifest["license_files"].items():
        if sha(shared / "licenses/gocryptfs" / name) != digest:
            raise RuntimeError("shared dependency notice changed")
    old = Path.home() / (".cache/lurker/remote-test/native/4ebc4830b9954a0e3c58/"
                         "adapters-20261128T080623Z-5cdc2438-dragonflybsd/result.json")
    original = json.loads(old.read_text())
    if any(original["inputs"][name] != sha(here / name) for name in ["go-fuse.patch", "gocryptfs.patch"]):
        raise RuntimeError("qualified adapter implementation changed")
    work = Path(os.environ["LURKER_NATIVE_CACHE_DIR"]) / ("caller-target-" + Path(os.environ["LURKER_TEST_JOB_DIR"]).name)
    work.mkdir(mode=0o700)
    if shutil.disk_usage(work).free < 1024 ** 3:
        raise RuntimeError("less than1GiB native-cache space")
    record = {"status": "incomplete", "source": os.environ["LURKER_TEST_SOURCE_COMMIT"], "commands": [],
              "binary_sha256": manifest["sha256"], "inputs": original["inputs"],
              "native_test_counts": original["native_test_counts"], "native_controls_reused_from": str(old),
              "shared_builder_manifest": str(shared / "gocryptfs.json"), "shared_manifest_sha256": sha(shared / "gocryptfs.json"),
              "components": {"gocryptfs": {"source": "1d26850af9df18f4ac42d84defc5989f2168f522", "reused": True},
                             "broker": {"source": os.environ["LURKER_TEST_SOURCE_COMMIT"], "compile_definition": "BROKER_PRODUCT_TARGET"}},
              "scope": "native caller-chosen target candidate; no core/helper/CLI/desktop admission"}
    try:
        shutil.copyfile(shared / "gocryptfs", work / "gocryptfs");(work / "gocryptfs").chmod(0o755)
        headers = Path.home() / ".cache/lurker/native-fresh-20261127-dragonflybsd/base-source/sys"
        variants = {"broker": [], "cryfs-compile-control": ["-DBROKER_CRYFS", '-DCRYFS_TRUSTED_ENGINE="/usr/local/libexec/lurker-dfly-pilot/cryfsmanaged07/cryfs"'],
                    "cryptomator-compile-control": ["-DBROKER_CRYPTOMATOR", '-DCRYPTOMATOR_TRUSTED_ENGINE="/usr/local/libexec/lurker-dfly-pilot/cryptomator02/cryptomator"']}
        for name, definitions in variants.items():
            argv = ["cc", "-std=gnu11", "-Wall", "-Wextra", "-Werror", "-DBROKER_PRODUCT_TARGET",
                    *definitions, "-I" + str(headers), str(here / "broker.c"), "-o", str(work / name)]
            log = work / (name + ".log")
            with log.open("wb") as output:
                result = subprocess.run(argv, stdout=output, stderr=subprocess.STDOUT, timeout=60)
            record["commands"].append({"argv": argv, "exit": result.returncode, "log": str(log), "sha256": sha(log)})
            if result.returncode:
                raise RuntimeError("native target broker compile failed: " + str(log))
        record["broker_sha256"] = sha(work / "broker")
        record["status"] = "compiled-native-controls-passed-no-live-mount"
    finally:
        (work / "result.json").write_text(json.dumps(record, indent=2) + "\n")
        print(json.dumps({"status": record["status"], "result": str(work / "result.json")}))


if __name__ == "__main__":
    main()
