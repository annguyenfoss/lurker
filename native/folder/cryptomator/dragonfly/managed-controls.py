#!/usr/bin/env python3
"""Compile the caller-only bridge and exercise its actual I/O/authority callbacks."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path)
    parser.add_argument("--kernel-headers",type=Path,default=Path(os.environ.get("LURKER_DRAGONFLY_KERNEL_HEADERS","/usr/src/sys")))
    args=parser.parse_args()
    if platform.system()!="DragonFly" or not os.getuid() or os.geteuid()!=os.getuid():
        raise RuntimeError("native unprivileged login user required")
    library=Path("/usr/local/lib/libfuse3.so.4")
    if sha(library)!="a30396db0245531d84f34cef681fb670f9cdb628a029bf00b227e2eba27b2a71":
        raise RuntimeError("qualified external FUSE3 cohort changed")
    here=Path(__file__).resolve().parent
    work=args.output or Path(os.environ["LURKER_NATIVE_CACHE_DIR"])/("cryptomator-managed-"+Path(os.environ["LURKER_TEST_JOB_DIR"]).name)
    work.mkdir(mode=0o700)
    native=args.kernel_headers.resolve(strict=True)
    source_commit=os.environ.get("LURKER_TEST_SOURCE_COMMIT") or os.environ.get("LURKER_BUILD_SOURCE_COMMIT")
    if not source_commit:
        source_commit=subprocess.check_output(["git","-C",str(here.parents[3]),"rev-parse","HEAD"],text=True).strip()
    record={"status":"incomplete","source":source_commit,
            "library_sha256":sha(library),"inputs":{n:sha(here/n) for n in
                ["managed.c","managed-transport-control.c","close-authority-control.c"]},"commands":[]}
    def run(argv):
        log=work/("command-%02d.log"%len(record["commands"]))
        with log.open("wb") as stream:
            process=subprocess.run(list(map(str,argv)),stdout=stream,stderr=subprocess.STDOUT,timeout=60)
        record["commands"].append({"argv":list(map(str,argv)),"exit":process.returncode,"log":str(log),"sha256":sha(log)})
        if process.returncode:raise RuntimeError("native bridge control failed; see "+str(log))
        return log.read_text()
    try:
        flags=["-std=gnu11","-O2","-Wall","-Wextra","-Werror","-pthread","-D_FILE_OFFSET_BITS=64",
               "-I"+str(here),"-I"+str(native),"-I/usr/local/include/fuse3"]
        for name in ["close-authority-control","managed-transport-control"]:
            binary=work/name
            run(["/usr/bin/cc",*flags,here/(name+".c"),"-L/usr/local/lib","-lfuse3","-o",binary])
            output=run([binary]);rows=[json.loads(s) for s in output.splitlines() if s.startswith("{")]
            controls=[row for row in rows if "uid" in row]
            if len(controls)!=1:raise RuntimeError("one structured control required")
            record[name]=controls[0]
            record[name+"_events"]=[row for row in rows if "event" in row]
        bridge=work/"libdflyfuse.so"
        run(["/usr/bin/cc",*flags,"-shared","-fPIC",here/"managed.c","-L/usr/local/lib","-lfuse3","-o",bridge])
        record["bridge_sha256"]=sha(bridge)
        record["dependency_resolution"]=run(["/usr/bin/ldd",bridge])
        record["status"]="passed-native-managed-fuse3-transport-and-authority-controls"
    finally:
        (work/"result.json").write_text(json.dumps(record,indent=2)+"\n")
        print(json.dumps({"status":record["status"],"result":str(work/"result.json")}))


if __name__=="__main__":
    main()
