#!/usr/bin/env python3
"""Test pinned CryFS key owners through the replacement locked allocator."""
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import stat
import subprocess


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def trusted(path):
    # Installed package library SONAME symlinks are allowed only when both the
    # link and every resolved ancestor are administrator controlled.
    for item in [path, *path.parents, path.resolve(), *path.resolve().parents]:
        info = item.lstat()
        if info.st_uid or (not stat.S_ISLNK(info.st_mode) and info.st_mode & 0o022):
            raise RuntimeError("untrusted installed path: " + str(item))


def main():
    if platform.system() != "DragonFly" or os.getuid() != 1300 or os.geteuid() != 1300:
        raise RuntimeError("native login UID1300 required")
    if any(name.startswith("LD_") for name in os.environ):
        raise RuntimeError("loader overrides refused")
    here = Path(__file__).resolve().parent
    base = Path.home() / ".cache/lurker/native-fresh-20261127-dragonflybsd/cryfs-native"
    src, built = base / "patched", base / "patched-build"
    expected = {
        src / "src/cpp-utils/system/memory_nonwindows.cpp": "fcc278457f576a345917da86300bedbf271016fb717754cbe9672d7728d405a1",
        src / "src/cpp-utils/crypto/symmetric/EncryptionKey.h": "4f651c25267bb5ffbdef8143a5fe823d4a8810b8ef424a1fd0ec2350fd7b6492",
        built / "src/cpp-utils/libcpp-utils.a": "1d4d3991fe88427035750c2888328a57b053080ef99d96219af2369c10311afb",
        built / "vendor/cryptopp/vendor_cryptopp_cmake/cryptopp/libcryptopp.a": "2a3460e008da48a621a6c2bb47c781f27a4e5b90c93009dc469c05c7ced63286",
    }
    if subprocess.check_output(["git", "-C", str(base / "source"), "rev-parse", "HEAD"], text=True).strip() != "5d0cc36785d93e12250696a3ffc928042f2e8d61":
        raise RuntimeError("CryFS source pin differs")
    for path, value in expected.items():
        if sha(path) != value:
            raise RuntimeError("retained source/artifact changed: " + str(path))
    job = Path(os.environ["LURKER_TEST_JOB_DIR"])
    work = Path(os.environ["LURKER_NATIVE_CACHE_DIR"]) / ("cryfs-keys-" + job.name)
    work.mkdir(mode=0o700)
    if shutil.disk_usage(work).free < 1024 ** 3:
        raise RuntimeError("less than 1GiB free")
    record = {"status": "incomplete", "source": os.environ["LURKER_TEST_SOURCE_COMMIT"],
              "cryfs_pin": "5d0cc36785d93e12250696a3ffc928042f2e8d61",
              "scope": "actual upstream key classes; no CryFS executable or mounted workflow pass",
              "reused_inputs": {str(path): value for path, value in expected.items()},
              "inputs": {name: sha(here / name) for name in ["allocator.patch", "locked-arena.h", "locked-arena.c", "encryption-key-control.cpp"]},
              "commands": []}
    def run(argv, timeout=120):
        log = work / ("command-%02d.log" % len(record["commands"]))
        with log.open("wb") as stream:
            process = subprocess.run(list(map(str, argv)), stdout=stream, stderr=subprocess.STDOUT, timeout=timeout)
        record["commands"].append({"argv": list(map(str, argv)), "exit": process.returncode,
                                   "log": str(log), "sha256": sha(log)})
        if process.returncode:
            raise RuntimeError("native command failed; see " + str(log))
        return log.read_text()
    try:
        # Preserve all historical sources/builds. Apply only the allocator seam
        # to a new single-file copy; reuse verified upstream dependency objects.
        memory = work / "src/cpp-utils/system/memory_nonwindows.cpp"
        memory.parent.mkdir(parents=True)
        shutil.copyfile(src / "src/cpp-utils/system/memory_nonwindows.cpp", memory)
        run(["/usr/bin/patch", "-d", work, "-p1", "-i", here / "allocator.patch"])
        run(["/usr/bin/cc", "-std=gnu11", "-Wall", "-Wextra", "-Werror", "-pthread", "-c",
             here / "locked-arena.c", "-o", work / "arena.o"])
        flags = ["-std=gnu++17", "-O2", "-Wall", "-Wextra", "-Werror", "-pthread",
                 "-DBOOST_STACKTRACE_GNU_SOURCE_NOT_REQUIRED", "-DBOOST_THREAD_VERSION=4", "-DFMT_SHARED",
                 "-DSPDLOG_COMPILED_LIB", "-DSPDLOG_FMT_EXTERNAL", "-DSPDLOG_SHARED_LIB",
                 "-I" + str(here), "-I" + str(src / "src"),
                 "-iquote", str(src / "src/cpp-utils/system"),
                 "-isystem", "/usr/local/include", "-isystem", str(src / "vendor/cryptopp")]
        run(["/usr/bin/CC", *flags, "-c", memory, "-o", work / "memory.o"])
        binary = work / "encryption-key-control"
        run(["/usr/bin/CC", *flags, here / "encryption-key-control.cpp", work / "memory.o", work / "arena.o",
             built / "src/cpp-utils/libcpp-utils.a", built / "vendor/cryptopp/vendor_cryptopp_cmake/cryptopp/libcryptopp.a",
             "-L/usr/local/lib", "-lspdlog", "-lfmt", "-lboost_filesystem", "-lboost_thread",
             "-lboost_atomic", "-lboost_chrono", "-Wl,-Map," + str(work / "link.map"), "-o", binary])
        record["binary_sha256"] = sha(binary)
        dynamic = run(["/usr/bin/readelf", "-d", binary])
        search_paths = []
        for line in dynamic.splitlines():
            if "RPATH" in line or "RUNPATH" in line:
                paths = line.split("[", 1)[1].split("]", 1)[0].split(":")
                for directory in paths:
                    if directory != "/usr/lib/gcc120":
                        raise RuntimeError("unexpected runtime search path: " + directory)
                    trusted(Path(directory))
                search_paths.extend(paths)
        record["compiler_runtime_search_paths"] = search_paths
        libraries = []
        for line in run(["/usr/bin/ldd", binary]).splitlines():
            if "=>" in line:
                library = Path(line.split("=>",1)[1].strip().split()[0])
                if not library.is_absolute():
                    raise RuntimeError("unresolved runtime library: " + line)
                trusted(library)
                libraries.append({"path": str(library), "resolved": str(library.resolve()), "sha256": sha(library)})
        record["libraries"] = libraries
        prefix = Path("/usr/local/libexec/lurker-dfly-pilot") / ("cryfskeys" + job.name.replace("-", ""))
        trusted(prefix.parent)
        if prefix.exists():
            raise RuntimeError("fresh administrator prefix required")
        run(["sudo", "-n", "/bin/mkdir", "-m", "0755", prefix])
        installed = prefix / binary.name
        run(["sudo", "-n", "/usr/bin/install", "-o", "root", "-g", "wheel", "-m", "0555", binary, installed])
        trusted(installed)
        if sha(installed) != record["binary_sha256"]:
            raise RuntimeError("installed binary differs")
        record["installed"] = str(installed)
        record["control"] = json.loads(run(["sudo", "-n", installed], timeout=30))
        record["status"] = "passed-actual-cryfs-key-owner-controls"
    finally:
        (work / "result.json").write_text(json.dumps(record,indent=2)+"\n")
        print(json.dumps({"status": record["status"], "result": str(work / "result.json")}))


if __name__ == "__main__":
    main()
