#!/usr/bin/env python3
"""Build the native CryFS adapter while reusing frozen native dependency objects."""
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


ARCHIVES = {
    "src/cryfs-cli/libcryfs-cli_lib.a": "b49829c673a54de65f31319babc7b8bce36c86513f2dbbc3fb9f92140884294e",
    "src/cryfs/libcryfs.a": "e393cbaef477f24af4c0fef422a91a2c95a879b61c9550cae28b05d1fb4d5c0e",
    "src/blobstore/libblobstore.a": "fe60f17373dd79a04d56e44aad7198f7713890251265d9dd75098ef55775c25a",
    "src/blockstore/libblockstore.a": "3529f6c42d0a9dd60a752777bc0667fe671642e79a64cef9978f7e8e43b0d069",
    "src/gitversion/libgitversion.a": "a2e31d56aea94d3fd63461c27259172a306e40cb82cc88e11d86b50cc5bd7227",
    "src/fspp/fuse/libfspp-fuse.a": "a93c0e1c9f16793c11667aa095c918fece92b30c51fcdda7dc2e01260ba27788",
    "src/fspp/fs_interface/libfspp-interface.a": "5fd477f0b50ef0da08415096b3b77b20b797ad60c93e27b1da466291cdd07101",
    "src/cpp-utils/libcpp-utils.a": "1d4d3991fe88427035750c2888328a57b053080ef99d96219af2369c10311afb",
    "vendor/cryptopp/vendor_cryptopp_cmake/cryptopp/libcryptopp.a": "2a3460e008da48a621a6c2bb47c781f27a4e5b90c93009dc469c05c7ced63286",
}


def main():
    if platform.system() != "DragonFly" or os.getuid() != 1300 or os.geteuid() != 1300:
        raise RuntimeError("native login UID1300 required")
    here = Path(__file__).resolve().parent
    old = Path.home() / ".cache/lurker/native-fresh-20261127-dragonflybsd/cryfs-native"
    src, built = old / "patched", old / "patched-build"
    if subprocess.check_output(["git", "-C", str(old / "source"), "rev-parse", "HEAD"], text=True).strip() != "5d0cc36785d93e12250696a3ffc928042f2e8d61":
        raise RuntimeError("CryFS pin changed")
    for path, value in ARCHIVES.items():
        if sha(built / path) != value:
            raise RuntimeError("retained native archive changed: " + path)
    work = Path(os.environ["LURKER_NATIVE_CACHE_DIR"]) / ("managed-" + Path(os.environ["LURKER_TEST_JOB_DIR"]).name)
    work.mkdir(mode=0o700)
    if shutil.disk_usage(work).free < 1024 ** 3:
        raise RuntimeError("less than 1GiB free")
    prefix = "/usr/local/libexec/lurker-dfly-pilot/cryfsmanaged07"
    native_headers = old.parent / "base-source/sys"
    record = {"status": "incomplete", "source": os.environ["LURKER_TEST_SOURCE_COMMIT"],
              "scope": "native candidate compilation; no mounted or installed product qualification",
              "cryfs_pin": "5d0cc36785d93e12250696a3ffc928042f2e8d61", "trusted_prefix": prefix,
              "reused_archives": ARCHIVES, "commands": [],
              "inputs": {name: sha(here / name) for name in ["locked-arena.c", "locked-arena.h", "allocator.patch", "managed.c", "managed.h", "managed.patch", "exclusive-create.patch"]}}
    record["inputs"]["broker.c"] = sha(here.parents[1] / "gocryptfs/dragonfly/broker.c")
    def run(argv, expected=0, timeout=180):
        log = work / ("command-%02d.log" % len(record["commands"]))
        with log.open("wb") as stream:
            p = subprocess.run(list(map(str, argv)), stdout=stream, stderr=subprocess.STDOUT, timeout=timeout)
        record["commands"].append({"argv": list(map(str, argv)), "exit": p.returncode, "expected": expected,
                                   "log": str(log), "sha256": sha(log)})
        if p.returncode != expected:
            raise RuntimeError("native command failed; see " + str(log))
        return log.read_text()
    try:
        # These translation units own the changed behavior. Link their
        # complete replacement objects before the verified upstream archives.
        blockstore = "src/blockstore/implementations/ondisk/OnDiskBlockStore2.cpp"
        if sha(src / blockstore) != "fdbac1611e078b8969dd499f6816f3887dab5b3b43522f9c024fe040299afc25":
            raise RuntimeError("retained durability blockstore source changed")
        names = ["src/cryfs-cli/main.cpp", "src/fspp/fuse/Fuse.cpp", "src/cpp-utils/system/memory_nonwindows.cpp", "src/cryfs-cli/Cli.cpp", blockstore]
        record["original_translation_units"] = {}
        for name in names:
            destination = work / name
            destination.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(src / name,destination)
            record["original_translation_units"][name] = sha(src / name)
        record["header_inputs"] = {str(path.relative_to(src)): sha(path) for path in src.rglob("*.h")}
        for patch in ["allocator.patch", "managed.patch", "exclusive-create.patch"]:
            run(["/usr/bin/patch", "-d", work, "-p1", "-i", here / patch])
        record["effective_translation_units"] = {name: sha(work / name) for name in names}
        if record["effective_translation_units"][blockstore] != "67599a4204864d163a0863c83eb7fb537f2b4d50392fe7ad8aa81adfa2515368":
            raise RuntimeError("effective blockstore differs from passed native controls")
        cflags = ["-std=gnu11", "-O2", "-Wall", "-Wextra", "-Werror", "-pthread",
                  "-I" + str(here), "-I" + str(native_headers), "-I/usr/local/include/fuse", "-D_FILE_OFFSET_BITS=64"]
        prior = Path.home() / (".cache/lurker/remote-test/native/f9d0641a6fd4fc61ca43/"
                               "managed-20261128T142107Z-47705f60-dragonflybsd")
        previous = json.loads((prior / "result.json").read_text()) if prior.exists() else None
        engine_sha = "94579000afd30e9a88318dcf3583e127e164ca4fab52155bf4ca3428b1530a3a"
        reusable = previous is not None and all(
            previous["inputs"].get(name) == value for name, value in record["inputs"].items() if name != "broker.c")
        reusable = reusable and previous["header_inputs"] == record["header_inputs"] and \
            previous["effective_translation_units"] == record["effective_translation_units"] and \
            previous["reused_archives"] == ARCHIVES and sha(prior / "cryfs") == engine_sha
        if reusable:
            for command in previous["commands"]:
                if command["exit"] != command["expected"] or sha(Path(command["log"])) != command["sha256"]:
                    raise RuntimeError("previous completed engine compilation/link evidence changed")
            shutil.copyfile(prior / "cryfs", work / "cryfs")
            (work / "cryfs").chmod(0o755)
            record["reused_engine"] = {"source": previous["source"], "result": str(prior / "result.json"),
                                       "sha256": engine_sha, "prior_overall_status": previous["status"],
                                       "scope": "unchanged complete exclusive-create engine; new broker startup timing/budget only"}
        else:
            for name in ["locked-arena", "managed"]:
                run(["/usr/bin/cc", *cflags, "-c", here / (name + ".c"), "-o", work / (name + ".o")])
            cppflags = ["-std=gnu++17", "-O2", "-Wall", "-Wextra", "-Werror", "-Wno-maybe-uninitialized", "-pthread",
                        "-DBOOST_STACKTRACE_GNU_SOURCE_NOT_REQUIRED", "-DBOOST_THREAD_VERSION=4", "-DFMT_SHARED",
                        "-DSPDLOG_COMPILED_LIB", "-DSPDLOG_FMT_EXTERNAL", "-DSPDLOG_SHARED_LIB", "-D_FILE_OFFSET_BITS=64",
                        "-I" + str(here), "-I" + str(src / "src"),
                        "-isystem", "/usr/local/include", "-isystem", "/usr/local/include/fuse", "-isystem", str(src / "vendor/cryptopp")]
            objects = []
            for index, name in enumerate(names):
                obj = work / ("upstream-%d.o" % index)
                run(["/usr/bin/CC", *cppflags, "-iquote", (src / name).parent, "-c", work / name, "-o", obj])
                objects.append(obj)
            run(["/usr/bin/CC", *cppflags, *objects, work / "managed.o", work / "locked-arena.o",
                 *[built / name for name in ARCHIVES], "-L/usr/local/lib", "-lspdlog", "-lfmt",
                 "-lboost_filesystem", "-lboost_thread", "-lboost_atomic", "-lboost_chrono", "-lboost_program_options",
                 "-lfuse", "-Wl,--export-dynamic", "-Wl,-Map," + str(work / "link.map"), "-o", work / "cryfs"])
        broker = here.parents[1] / "gocryptfs/dragonfly/broker.c"
        run(["/usr/bin/cc", *cflags, "-DBROKER_CRYFS", '-DCRYFS_TRUSTED_ENGINE="' + prefix + '/cryfs"', broker, "-o", work / "broker"])
        run(["/usr/bin/cc", *cflags, broker, "-o", work / "gocryptfs-broker-compile-control"])
        run([work / "cryfs", "--version"], expected=81)
        record["unprivileged_direct_bootstrap_refused"] = True
        record["sha256"] = {name: sha(work / name) for name in ["cryfs", "broker"]}
        record["dynamic_sections"] = run(["/usr/bin/readelf", "-d", work / "cryfs"])
        record["native_dependency_resolution"] = run(["/usr/bin/ldd", work / "cryfs"])
        record["status"] = "compiled-native-cryfs-managed-candidate"
    finally:
        (work / "result.json").write_text(json.dumps(record,indent=2)+"\n")
        print(json.dumps({"status": record["status"], "result": str(work / "result.json")}))


if __name__ == "__main__":
    main()
