#!/usr/bin/env python3
"""Compile and run Darwin-only guardian controls, with new short private paths."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

assert sys.platform == "darwin" and os.getuid() == os.geteuid() == 501
job = Path(os.environ["LURKER_TEST_JOB_DIR"])
source = Path(__file__).resolve().parents[2]
root = Path(tempfile.mkdtemp(prefix="lgs-", dir="/private/tmp"))
result = {"source_commit": os.environ["LURKER_TEST_SOURCE_COMMIT"], "fixture": str(root),
          "scope": "native service/dummy worker only; no LKL/FUSE/encryption/mount/device", "commands": []}
for target in ["guardian-service-control", "guardian-client-control"]:
    binary = job / target
    argv = ["/usr/bin/xcrun", "clang", "-std=c11", "-Wall", "-Wextra", "-Werror", "-O2",
            "-I", str(source / "native/lkl"), "-I", str(source / "native/macos"),
            str(source / "native/macos/tests" / (target + ".c")), "-o", str(binary)]
    commands = [argv, [str(binary), str(root)]] if target == "guardian-service-control" else [argv]
    for command in commands:
        log = job / f"guardian-control-{len(result['commands'])}.log"
        with log.open("wb") as stream:
            process = subprocess.run(command, stdout=stream, stderr=subprocess.STDOUT, timeout=45)
        result["commands"].append({"argv": command, "exit": process.returncode,
                                   "log": str(log), "sha256": hashlib.sha256(log.read_bytes()).hexdigest()})
        result["status"] = "passed" if not process.returncode else "failed-retained"
        (job / "guardian-controls.json").write_text(json.dumps(result, indent=2) + "\n")
        if process.returncode:
            print(log.read_text()[-6000:])
            sys.exit(1)
print(json.dumps({"status": "passed", "receipt": str(job / "guardian-controls.json"), "fixture": str(root)}))
