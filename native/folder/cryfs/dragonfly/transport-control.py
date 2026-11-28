#!/usr/bin/env python3
"""Reproduce the exact historical callback error and check native zero-ID INIT."""
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if platform.system() != "DragonFly" or os.getuid() != 1300 or os.geteuid() != 1300:
        raise RuntimeError("native login UID1300 required")
    here = Path(__file__).resolve().parent
    work = Path(os.environ["LURKER_NATIVE_CACHE_DIR"]) / ("transport-" + Path(os.environ["LURKER_TEST_JOB_DIR"]).name)
    work.mkdir(mode=0o700)
    old = Path.home() / (".cache/lurker/remote-test/native/b54c40c4c62b326183eb/"
                        "managed-20261128T091100Z-53b8d38e-dragonflybsd/result.json")
    previous = json.loads(old.read_text())
    historical = Path("/tmp/lurker-matrix-1300/runs/20261128T091100Z-53b8d38e-dragonflybsd/source/native/folder/cryfs/dragonfly")
    before = work / "before";before.mkdir()
    for name in ["managed.c","managed.h","locked-arena.h"]:
        if not (historical / name).is_file():
            raise RuntimeError("restore the exact historical run source archive for zero-ID regression control")
        if sha(historical / name) != previous["inputs"][name]:
            raise RuntimeError("historical source hash differs: " + name)
        shutil.copyfile(historical / name,before / name)
    if shutil.disk_usage(work).free < 1024 ** 3:
        raise RuntimeError("less than 1GiB free")
    native = Path.home() / ".cache/lurker/native-fresh-20261127-dragonflybsd/base-source/sys"
    record = {"status":"incomplete","source":os.environ["LURKER_TEST_SOURCE_COMMIT"],
              "historical_source":previous["source"],"historical_build_result":str(old),
              "historical_managed_sha256":sha(before / "managed.c"),
              "inputs":{name:sha(here / name) for name in ["managed.c","managed.h","locked-arena.c","transport-control.c","close-authority-control.c"]},
              "scope":"actual public FUSE2 session/channel over native packet socket; no mount or privilege",
              "commands":[]}
    def run(argv):
        log=work / ("command-%02d.log" % len(record["commands"]))
        with log.open("wb") as stream:
            result=subprocess.run(list(map(str,argv)),stdout=stream,stderr=subprocess.STDOUT,timeout=60)
        record["commands"].append({"argv":list(map(str,argv)),"exit":result.returncode,"log":str(log),"sha256":sha(log)})
        if result.returncode:
            raise RuntimeError("native control failed; see " + str(log))
        return log.read_text()
    try:
        flags=["-std=gnu11","-O2","-Wall","-Wextra","-Werror","-pthread","-D_FILE_OFFSET_BITS=64",
               "-I"+str(here),"-I"+str(native),"-I/usr/local/include/fuse"]
        for name,extra in [("before",["-DDF_EXPECT_HISTORICAL_GUARD",'-DDF_MANAGED_SOURCE="'+str(before / "managed.c")+'"']),
                           ("corrected",[])]:
            binary=work / ("transport-"+name)
            run(["/usr/bin/cc",*flags,*extra,here / "transport-control.c",here / "locked-arena.c",
                 "-L/usr/local/lib","-lfuse","-o",binary])
            record[name]=json.loads(run([binary]))
        binary=work / "close-authority-control"
        run(["/usr/bin/cc",*flags,here / "close-authority-control.c",here / "locked-arena.c",
             "-L/usr/local/lib","-lfuse","-o",binary])
        record["close_authority"]=json.loads(run([binary]))
        record["status"]="passed-native-transport-and-close-authority-controls"
    finally:
        (work / "result.json").write_text(json.dumps(record,indent=2)+"\n")
        print(json.dumps({"status":record["status"],"result":str(work / "result.json")}))


if __name__=="__main__":
    main()
