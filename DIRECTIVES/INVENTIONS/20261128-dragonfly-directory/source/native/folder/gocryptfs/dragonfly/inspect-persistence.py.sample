#!/usr/bin/env python3
"""Read a retained pilot's plaintext and process metadata without changing it."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--receipt", required=True, type=Path)
    p.add_argument("--process-info", required=True, type=Path)
    args = p.parse_args()
    record = json.loads(args.receipt.read_text())
    last = record["brokers"][-1]
    mount = Path(last["state"]) / "m"
    rows = [r.split() for r in subprocess.check_output(["/sbin/mount", "-p"], text=True, timeout=10).splitlines()]
    rows = [r for r in rows if r[1] == str(mount)]
    if len(rows) != 1 or rows[0][0] != last["state"] + "/fuse" or rows[0][2] != "fuse":
        raise RuntimeError("retained native mount identity is unavailable")
    native = json.loads(subprocess.check_output([str(args.process_info), str(last["worker_pid"])], text=True, timeout=10))
    if [native["birth_sec"], native["birth_usec"]] != last["worker_birth"]:
        raise RuntimeError("worker birth differs")
    output = {"worker": native, "broker": json.loads(subprocess.check_output(
        [str(args.process_info), str(native["ppid"])], text=True, timeout=10)),
        "native_mount": rows[0], "files": {}}
    payload = Path.home() / ".cache/lurker/native-fresh-20261127-dragonflybsd/evidence"
    for name in record["payload_sha256"]:
        actual = (mount / "Lurker test payload" / name).read_bytes()
        expected = (payload / name).read_bytes()
        first = next((i for i, (a, b) in enumerate(zip(actual, expected)) if a != b), None)
        output["files"][name] = {"actual_bytes": len(actual), "expected_bytes": len(expected),
            "actual_sha256": hashlib.sha256(actual).hexdigest(),
            "expected_sha256": hashlib.sha256(expected).hexdigest(), "first_difference": first,
            "common_prefix": len(actual) == len(expected) and first is None,
            "actual_zero_bytes": actual.count(0), "expected_zero_bytes": expected.count(0)}
    path = args.receipt.parent / "persistence-inspection.json"
    path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
