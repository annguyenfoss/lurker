#!/usr/bin/env python3
"""Build and exercise a native dummy-key allocator, never a CryFS support claim."""
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import stat
import subprocess


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def controlled(path):
    for item in [path, *path.parents]:
        if item.exists():
            info = item.lstat()
            if info.st_uid or info.st_mode & 0o022 or stat.S_ISLNK(info.st_mode):
                raise RuntimeError("untrusted installed path: " + str(item))


def main():
    if platform.system() != "DragonFly" or os.getuid() != 1300 or os.geteuid() != 1300:
        raise RuntimeError("native login UID1300 required")
    here = Path(__file__).resolve().parent
    job = Path(os.environ["LURKER_TEST_JOB_DIR"])
    work = Path(os.environ["LURKER_NATIVE_CACHE_DIR"]) / ("arena-" + job.name)
    work.mkdir(mode=0o700)
    if shutil.disk_usage(work).free < 1024 ** 3:
        raise RuntimeError("less than 1GiB free")
    result = {"status": "incomplete", "source": os.environ["LURKER_TEST_SOURCE_COMMIT"],
              "scope": "native dummy-key allocator only; no actual CryFS or mounted product pass",
              "inputs": {name: digest(here / name) for name in ["locked-arena.h", "locked-arena.c", "arena-control.c"]},
              "commands": []}
    def run(argv, timeout=60):
        log = work / ("command-%02d.log" % len(result["commands"]))
        with log.open("wb") as stream:
            command = subprocess.run(list(map(str, argv)), stdout=stream, stderr=subprocess.STDOUT, timeout=timeout)
        result["commands"].append({"argv": list(map(str, argv)), "exit": command.returncode,
                                   "log": str(log), "sha256": digest(log)})
        if command.returncode:
            raise RuntimeError("command failed; see " + str(log))
        return log.read_text()
    try:
        binary = work / "arena-control"
        run(["/usr/bin/cc", "-std=gnu11", "-Wall", "-Wextra", "-Werror", "-pthread",
             here / "locked-arena.c", here / "arena-control.c", "-o", binary])
        result["binary_sha256"] = digest(binary)
        # The elevated control may resolve only administrator-controlled native
        # libraries. Never elevate the user-writable build output itself.
        libraries = run(["/usr/bin/ldd", binary])
        for line in libraries.splitlines():
            if "=>" in line:
                library = Path(line.split("=>", 1)[1].strip().split()[0])
                if not library.is_absolute() or not str(library).startswith(("/lib/", "/usr/lib/")):
                    raise RuntimeError("non-base dependency: " + line)
                controlled(library)
        result["unprivileged"] = json.loads(run([binary, "--unprivileged"]))
        base = Path("/usr/local/libexec/lurker-dfly-pilot")
        prefix = base / ("arena" + job.name.replace("-", ""))
        controlled(prefix)
        if prefix.exists():
            raise RuntimeError("fresh administrator prefix required")
        if not base.exists():
            run(["sudo", "-n", "/usr/bin/install", "-d", "-o", "root", "-g", "wheel", "-m", "0755", base])
        run(["sudo", "-n", "/bin/mkdir", "-m", "0755", prefix])
        installed = prefix / "arena-control"
        run(["sudo", "-n", "/usr/bin/install", "-o", "root", "-g", "wheel", "-m", "0555", binary, installed])
        controlled(installed)
        if digest(installed) != result["binary_sha256"]:
            raise RuntimeError("installed control differs")
        result["installed"] = str(installed)
        result["control"] = json.loads(run(["sudo", "-n", installed]))
        result["status"] = "passed-native-dummy-key-arena-controls"
    finally:
        (work / "result.json").write_text(json.dumps(result, indent=2) + "\n")
        print(json.dumps({"status": result["status"], "result": str(work / "result.json")}))


if __name__ == "__main__":
    main()
