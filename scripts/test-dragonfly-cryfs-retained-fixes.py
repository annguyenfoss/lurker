#!/usr/bin/env python3
"""Check retained CryFS block code without the excluded allocator or a mount."""
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess


ROOT = Path(__file__).resolve().parents[1]
UNIT = "src/blockstore/implementations/ondisk/OnDiskBlockStore2.cpp"
HEADER = "src/blockstore/implementations/ondisk/OnDiskBlockStore2.h"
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


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if platform.system() != "DragonFly" or not os.getuid() or os.getuid() != os.geteuid():
        raise RuntimeError("Native login-user control required")
    old = Path.home() / ".cache/lurker/native-fresh-20261127-dragonflybsd/cryfs-native"
    src, built = old / "patched", old / "patched-build"
    work = Path(os.environ["LURKER_NATIVE_CACHE_DIR"]) / "cryfs-retained-fixes"
    work.mkdir(mode=0o700)
    report = {"status": "incomplete", "source": os.environ["LURKER_TEST_SOURCE_COMMIT"],
              "scope": "actual blockstore unit only; no full engine, mount or product admission",
              "excluded_allocator_executed": False, "commands": [], "inputs": {}}

    def run(argv, timeout=180):
        row = {"argv": list(map(str, argv))}
        report["commands"].append(row)
        result = subprocess.run(row["argv"], cwd=work, capture_output=True, text=True, timeout=timeout)
        row.update(exit=result.returncode, stdout=result.stdout, stderr=result.stderr)
        if result.returncode:
            raise RuntimeError("Retained-fix control failed: " + str(argv[0]))
        return result.stdout

    try:
        if shutil.disk_usage(work).free < 2 * 1024 ** 3:
            raise RuntimeError("Build cache below 2GiB reserve")
        for name, digest in ARCHIVES.items():
            if sha(built / name) != digest:
                raise RuntimeError("Pre-allocator native library changed: " + name)
            report["inputs"][str(built / name)] = digest
        for name, digest in [(UNIT, "fdbac1611e078b8969dd499f6816f3887dab5b3b43522f9c024fe040299afc25"),
                             (HEADER, "baefa4e531277b7a294b6e14a2bbcd8dfdd9c39326e525a4b6c4b8077c5e9b28")]:
            if sha(src / name) != digest:
                raise RuntimeError("Native durability headers changed: " + name)
        for name in [UNIT, HEADER]:
            data = subprocess.check_output(["git", "-C", str(old / "source"), "show",
                                            "5d0cc36785d93e12250696a3ffc928042f2e8d61:" + name])
            path = work / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        run(["git", "apply", "--include=" + UNIT, "--include=" + HEADER,
             ROOT / "native/folder/cryfs/fsyncdir.patch"])
        patch = ROOT / "native/folder/cryfs/dragonfly-exclusive-create.patch"
        report["inputs"][str(patch.relative_to(ROOT))] = sha(patch)
        run(["git", "apply", patch])
        report["effective_blockstore_sha256"] = sha(work / UNIT)
        if sha(work / UNIT) != "67599a4204864d163a0863c83eb7fb537f2b4d50392fe7ad8aa81adfa2515368":
            raise RuntimeError("Retained block code differs from the earlier native control")
        flags = ["-std=gnu++17", "-O2", "-pthread", "-DBOOST_STACKTRACE_GNU_SOURCE_NOT_REQUIRED",
                 "-DBOOST_THREAD_VERSION=4", "-DFMT_SHARED", "-DSPDLOG_COMPILED_LIB",
                 "-DSPDLOG_FMT_EXTERNAL", "-DSPDLOG_SHARED_LIB", "-D_FILE_OFFSET_BITS=64",
                 "-I" + str(work / "src"), "-I" + str(src / "src"),
                 "-iquote", str((src / UNIT).parent), "-isystem", "/usr/local/include",
                 "-isystem", str(src / "vendor/cryptopp")]
        control = ROOT / "scripts/tests/fixtures/cryfs_blockstore.cpp"
        run(["/usr/bin/CC", *flags, "-c", control, "-o", work / "control.o"])
        run(["/usr/bin/CC", *flags, "-c", work / UNIT, "-o", work / "blockstore.o"])
        binary = work / "blockstore-control"
        run(["/usr/bin/CC", work / "control.o", work / "blockstore.o",
             *[built / name for name in ARCHIVES], "-pthread", "-L/usr/local/lib", "-lspdlog", "-lfmt",
             "-lboost_filesystem", "-lboost_thread", "-lboost_atomic", "-lboost_chrono",
             "-lboost_program_options", "-lfuse", "-Wl,--wrap=write", "-o", binary])
        run([binary, work / "fixture", "exclusive"])
        report["binary_sha256"] = sha(binary)
        report["status"] = "passed-retained-block-publication-without-custom-allocator"
    finally:
        (work / "result.json").write_text(json.dumps(report, indent=2) + "\n")
        print(json.dumps({"status": report["status"], "result": str(work / "result.json")}))


if __name__ == "__main__":
    main()
