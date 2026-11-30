#!/usr/bin/env python3
"""Check the installed native FUSE3 custom-I/O prerequisite before JVM provider work."""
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
    if platform.system()!="DragonFly" or os.getuid()!=1300 or os.geteuid()!=1300:
        raise RuntimeError("native login UID1300 required")
    here=Path(__file__).resolve().parent
    native=Path.home()/".cache/lurker/native-fresh-20261127-dragonflybsd/base-source/sys"
    work=Path(os.environ["LURKER_NATIVE_CACHE_DIR"])/("fuse3-transport-"+Path(os.environ["LURKER_TEST_JOB_DIR"]).name)
    work.mkdir(mode=0o700)
    if shutil.disk_usage(work).free<1024**3:
        raise RuntimeError("less than 1GiB free")
    inputs=[here/"fuse3-transport.c",Path("/usr/local/include/fuse3/fuse_lowlevel.h"),native/"vfs/fuse/fuse_abi.h",
            Path("/usr/local/lib/libfuse3.so.4"),Path("/usr/local/lib/libfuse.so.2")]
    result={"status":"incomplete","source":os.environ["LURKER_TEST_SOURCE_COMMIT"],
            "scope":"native external FUSE3 public API/socket prerequisite; no mounted JVM/provider claim",
            "inputs":{str(path):sha(path) for path in inputs},"commands":[]}
    def run(argv):
        log=work/("command-%02d.log"%len(result["commands"]))
        with log.open("wb") as stream:
            p=subprocess.run(list(map(str,argv)),stdout=stream,stderr=subprocess.STDOUT,timeout=60)
        result["commands"].append({"argv":list(map(str,argv)),"exit":p.returncode,"log":str(log),"sha256":sha(log)})
        if p.returncode:raise RuntimeError("native prerequisite command failed; see "+str(log))
        return log.read_text()
    try:
        binary=work/"fuse3-transport"
        run(["/usr/bin/cc","-std=gnu11","-O2","-Wall","-Wextra","-Werror","-D_FILE_OFFSET_BITS=64",
             "-I/usr/local/include/fuse3","-I"+str(native),here/"fuse3-transport.c","-L/usr/local/lib","-lfuse3","-o",binary])
        result["binary_sha256"]=sha(binary)
        output=run([binary])
        records=[json.loads(line) for line in output.splitlines() if line.startswith("{")]
        if len(records)!=1 or "status" not in records[0]:
            raise RuntimeError("one structured native prerequisite result required")
        result["control"]=records[0]
        result["dependency_resolution"]=run(["/usr/bin/ldd",binary])
        result["status"]=result["control"]["status"]
    finally:
        (work/"result.json").write_text(json.dumps(result,indent=2)+"\n")
        print(json.dumps({"status":result["status"],"result":str(work/"result.json")}))
    return result["status"]!="passed-native-fuse3-custom-io-controls"


if __name__=="__main__":
    raise SystemExit(main())
