#!/usr/bin/env python3
"""Copy an identified native pilot to a fresh administrator-controlled prefix."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import stat
import subprocess


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def controlled(path):
    for p in [path, *path.parents]:
        if p.exists():
            s = p.lstat()
            if s.st_uid or s.st_mode & 0o022 or stat.S_ISLNK(s.st_mode):
                raise RuntimeError("unsafe installed candidate ancestor: " + str(p))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--result", required=True, type=Path)
    p.add_argument("--source", required=True)
    p.add_argument("--engine-sha256", required=True)
    p.add_argument("--broker-sha256", required=True)
    p.add_argument("--name", required=True)
    args = p.parse_args()
    if platform.system() != "DragonFly" or os.getuid() != os.geteuid() or os.getuid() != 1300:
        raise RuntimeError("native login UID 1300 required")
    if not args.name.isalnum():
        raise RuntimeError("invalid candidate name")
    record = json.loads(args.result.read_text())
    if record["source"] != args.source or record["status"] != "compiled-native-controls-passed-no-live-mount":
        raise RuntimeError("native build result differs")
    expected = {"gocryptfs": args.engine_sha256, "broker": args.broker_sha256}
    for name, value in expected.items():
        if sha(args.result.parent / name) != value:
            raise RuntimeError("native build artifact differs: " + name)
    base = Path("/usr/local/libexec/lurker-dfly-pilot")
    prefix = base / args.name
    controlled(prefix)
    if prefix.exists():
        raise RuntimeError("candidate prefix already exists; reconcile before reuse")
    def run(argv):
        subprocess.run(["sudo", "-n", *map(str, argv)], check=True, timeout=30)
    if not base.exists():
        run(["/usr/bin/install", "-d", "-o", "root", "-g", "wheel", "-m", "0755", base])
    run(["/bin/mkdir", "-m", "0755", prefix])
    for name in expected:
        run(["/usr/bin/install", "-o", "root", "-g", "wheel", "-m", "0555", args.result.parent / name, prefix / name])
    manifest = {"source": args.source, "build_result": str(args.result), "sha256": expected,
                "phase": "staged-native-pilot-only", "installed_product": False,
                "inputs": record["inputs"], "native_test_counts": record["native_test_counts"],
                "components": record.get("components", {name:{"source":args.source} for name in expected}),
                "native_controls_reused_from": record.get("native_controls_reused_from")}
    temporary = Path(os.environ["LURKER_TEST_JOB_DIR"]) / "pilot-manifest.json"
    temporary.write_text(json.dumps(manifest, indent=2) + "\n")
    run(["/usr/bin/install", "-o", "root", "-g", "wheel", "-m", "0444", temporary, prefix / "manifest.json"])
    controlled(prefix)
    for name, value in expected.items():
        controlled(prefix / name)
        if sha(prefix / name) != value:
            raise RuntimeError("installed pilot differs: " + name)
    print(json.dumps({"status": "staged-native-pilot", "prefix": str(prefix), "manifest": str(prefix / "manifest.json")}))


if __name__ == "__main__":
    main()
