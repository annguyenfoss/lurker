#!/usr/bin/env python3
"""Reproduce the WRITE failure with the pinned upstream parser, without mounts."""
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess


def main():
    if platform.system() != "DragonFly" or os.getuid() != os.geteuid() or os.getuid() != 1300:
        raise RuntimeError("native login UID1300 required")
    baseline = Path.home() / (".cache/lurker/remote-test/native/5e3b1b2a02148f5f7545/"
                             "adapters-20261128T074949Z-4668e838-dragonflybsd")
    opcode = baseline / "go-fuse/fuse/opcode.go"
    if hashlib.sha256(opcode.read_bytes()).hexdigest() != "cd4cb6d8c8d8e4b53aba0ca4137056b10c780744139be7889a546dfe245a27ac":
        raise RuntimeError("baseline is no longer the unmodified pinned upstream WRITE parser")
    work = Path(os.environ["LURKER_NATIVE_CACHE_DIR"]) / "write-parser-baseline"
    work.mkdir()
    engine = work / "engine"
    shutil.copytree(baseline / "engine", engine)
    check = engine / "internal/dragonflycheck/adapter_test.go"
    shutil.copyfile(Path(__file__).with_name("adapter_test.go"), check)
    mod = work / "engine.mod"
    mod.write_text((engine / "go.mod").read_text() +
                   "\nreplace github.com/hanwen/go-fuse/v2 => " + str(baseline / "go-fuse") + "\n")
    (work / "engine.sum").write_bytes((engine / "go.sum").read_bytes())
    base = Path.home() / ".cache/lurker/native-fresh-20261127-dragonflybsd"
    env = os.environ | {"CGO_ENABLED": "0", "GOTOOLCHAIN": "local", "GOENV": "off",
        "GOTELEMETRY": "off", "GOPROXY": "off", "GOSUMDB": "off", "GOMAXPROCS": "1",
        "GOCACHE": str(base / "go-native-cache/build"),
        "GOMODCACHE": str(base / "go-native-cache/mod"), "TMPDIR": str(work)}
    argv = ["/usr/local/go126/bin/go", "test", "-p", "1", "-json", "-count=1",
            "-mod=readonly", "-modfile=" + str(mod), "-tags=without_openssl",
            "-run=^TestNativePaddedWriteProtocol$", "./internal/dragonflycheck"]
    log = work / "baseline.log"
    with log.open("wb") as stream:
        p = subprocess.run(argv, cwd=engine, env=env, stdout=stream,
                           stderr=subprocess.STDOUT, timeout=180)
    events = [json.loads(line) for line in log.read_text().splitlines() if line.startswith("{")]
    failed = [e for e in events if e.get("Action") == "fail" and e.get("Test") == "TestNativePaddedWriteProtocol"]
    diagnostic = "".join(e.get("Output", "") for e in events)
    reproduced = (p.returncode == 1 and len(failed) == 1 and
                  "captured=4096 declared=1674" in diagnostic)
    result = {"status": "reproduced-unmodified-upstream-parser-failure" if reproduced else "failed-control",
              "source": os.environ["LURKER_TEST_SOURCE_COMMIT"], "argv": argv,
              "native_exit": p.returncode, "expected_test_failures": len(failed),
              "upstream_opcode_sha256": hashlib.sha256(opcode.read_bytes()).hexdigest(),
              "log": str(log), "log_sha256": hashlib.sha256(log.read_bytes()).hexdigest(),
              "scope": "same native adapter and public protocol parser; no mount or backend process"}
    (work / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "result": str(work / "result.json")}))
    return not reproduced


if __name__ == "__main__":
    raise SystemExit(main())
