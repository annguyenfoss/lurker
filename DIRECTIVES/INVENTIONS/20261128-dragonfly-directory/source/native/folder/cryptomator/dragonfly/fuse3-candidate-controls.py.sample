#!/usr/bin/env python3
"""Retest the frozen uninstalled library; do not rebuild or install it."""
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess

BUILD_SOURCE = "7c9ca95997c17d2f6e72a9ef68fd9f006d420e0e"
LIBRARY_SHA = "a30396db0245531d84f34cef681fb670f9cdb628a029bf00b227e2eba27b2a71"
BUILD = Path.home()/".cache/lurker/remote-test/native/9061b4e378823515e5f1/fuse3-custom-io-20261128T102203Z-84676c10-dragonflybsd"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if platform.system() != "DragonFly" or os.getuid() != 1300 or os.geteuid() != 1300:
        raise RuntimeError("native login UID1300 required")
    receipt = BUILD/"result.json"
    previous = json.loads(receipt.read_text())
    archive = Path.home()/".cache/lurker/host-finish-20261128-dragonflybsd/distfiles/fuse-3.18.3.tar.gz"
    if sha(archive) != "bcd19582c5e30f7fe45dd86a5540e998590aa01903afc7ebcbeea6c8ac5421ee":
        raise RuntimeError("pinned upstream archive changed")
    library = Path(previous["library"]["path"])
    if (previous["source"] != BUILD_SOURCE or previous["library"]["sha256"] != LIBRARY_SHA
            or sha(library) != LIBRARY_SHA or previous["build_options"]["enable-custom-io"] is not True
            or len(previous["commands"]) != 9 or any(c["exit"] for c in previous["commands"][:8])
            or previous["commands"][8]["exit"] != 1):
        raise RuntimeError("frozen candidate identity/build history differs")
    for command in previous["commands"]:
        if sha(Path(command["log"])) != command["sha256"]:
            raise RuntimeError("original build evidence changed")
    here = Path(__file__).resolve().parent
    work = Path(os.environ["LURKER_NATIVE_CACHE_DIR"])/("fuse3-candidate-controls-"+Path(os.environ["LURKER_TEST_JOB_DIR"]).name)
    work.mkdir(mode=0o700)
    record = {"status":"incomplete", "source":os.environ["LURKER_TEST_SOURCE_COMMIT"],
              "build_source":BUILD_SOURCE, "original_receipt":str(receipt), "original_receipt_sha256":sha(receipt),
              "library":str(library), "library_sha256":LIBRARY_SHA,
              "probe_sha256":sha(here/"fuse3-transport.c"), "commands":[], "controls":[]}
    env = os.environ.copy()
    env["LD_LIBRARY_PATH"] = str(library.parent)
    def run(argv):
        log = work/("command-%02d.log"%len(record["commands"]))
        with log.open("wb") as output:
            process = subprocess.run(list(map(str,argv)), stdout=output, stderr=subprocess.STDOUT, env=env, timeout=60)
        record["commands"].append({"argv":list(map(str,argv)), "exit":process.returncode,
                                   "log":str(log), "sha256":sha(log)})
        if process.returncode:
            raise RuntimeError("candidate control failed; see "+str(log))
        return log.read_text()
    try:
        binary = work/"fuse3-transport"
        native = Path.home()/".cache/lurker/native-fresh-20261127-dragonflybsd/base-source/sys"
        run(["/usr/bin/cc","-std=gnu11","-O2","-Wall","-Wextra","-Werror","-D_FILE_OFFSET_BITS=64",
             "-I"+str(BUILD/"stage/usr/local/include/fuse3"),"-I"+str(native),here/"fuse3-transport.c",
             "-L"+str(library.parent),"-lfuse3","-o",binary])
        record["binary_sha256"] = sha(binary)
        record["dependency_resolution"] = run(["/usr/bin/ldd",binary])
        if str(library) not in record["dependency_resolution"]:
            raise RuntimeError("probe did not resolve the frozen library")
        for arguments in [[],["--device-eof"]]:
            output = run([binary,*arguments])
            controls = [json.loads(line) for line in output.splitlines() if line.startswith("{")]
            if len(controls)!=1 or controls[0]["status"]!="passed-native-fuse3-custom-io-controls":
                raise RuntimeError("one successful structured control required")
            record["controls"].append(controls[0])
        for name, expected in [("libfuse.so.2",previous["before_system_fuse2_sha256"]),
                               ("libfuse3.so.4",previous["before_system_fuse3_sha256"])]:
            actual = sha(Path("/usr/local/lib")/name)
            record[name+"_system_sha256"] = actual
            if actual != expected:
                raise RuntimeError("installed prerequisite changed")
        record["status"] = "passed-frozen-uninstalled-fuse3-candidate-controls"
    finally:
        (work/"result.json").write_text(json.dumps(record,indent=2)+"\n")
        print(json.dumps({"status":record["status"],"result":str(work/"result.json")}))


if __name__ == "__main__":
    main()
