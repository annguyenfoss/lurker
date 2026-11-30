#!/usr/bin/env python3
"""Check installed native JDK/FFM before building a DragonFly provider."""
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import time


def main():
    if platform.system() != "DragonFly" or os.getuid() != os.geteuid() or os.getuid() != 1300:
        raise RuntimeError("native DragonFly login UID 1300 required")
    work = Path(os.environ["LURKER_NATIVE_CACHE_DIR"]) / "jdk-prerequisites"
    work.mkdir()
    source = Path(__file__).with_name("Prerequisites.java").resolve()
    result = {"source": os.environ["LURKER_TEST_SOURCE_COMMIT"], "started": time.time(),
              "status": "running", "commands": [],
              "probe_sha256": hashlib.sha256(source.read_bytes()).hexdigest()}
    jdk = Path("/usr/local/openjdk25")
    env = os.environ.copy()
    for name in ("JAVA_TOOL_OPTIONS", "JDK_JAVA_OPTIONS", "_JAVA_OPTIONS", "CLASSPATH",
                 "LD_PRELOAD", "LD_LIBRARY_PATH"):
        env.pop(name, None)
    try:
        commands = [[jdk / "bin/java", "-version"], [jdk / "bin/jlink", "--version"],
                    [jdk / "bin/javac", "--release", "25", "-d", work, source],
                    [jdk / "bin/java", "--enable-native-access=ALL-UNNAMED", "-cp", work, "Prerequisites"]]
        for index, argv in enumerate(commands):
            log = work / (str(index) + ".log")
            with log.open("wb") as output:
                p = subprocess.run(list(map(str, argv)), env=env, stdout=output,
                                   stderr=subprocess.STDOUT, timeout=60)
            result["commands"].append({"argv": list(map(str, argv)), "exit": p.returncode,
                                       "log": str(log), "sha256": hashlib.sha256(log.read_bytes()).hexdigest()})
            if p.returncode:
                raise RuntimeError("native JDK prerequisite failed: " + str(log))
        result["status"] = "native-jdk-ffm-passed-no-provider"
    except Exception as error:
        result.update(status="failed", error=str(error))
    result["finished"] = time.time()
    temp = work / "result.json.tmp"
    temp.write_text(json.dumps(result, indent=2) + "\n")
    temp.replace(work / "result.json")
    print(json.dumps({"status": result["status"], "result": str(work / "result.json")}))
    return result["status"] == "failed"


if __name__ == "__main__":
    raise SystemExit(main())
