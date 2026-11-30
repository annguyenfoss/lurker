#!/usr/bin/env python3
"""Compare actual pinned upstream/current/corrected blockstore units natively."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import secrets
import shutil
import subprocess


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if platform.system()!="DragonFly" or os.getuid()!=1300 or os.geteuid()!=1300:
        raise RuntimeError("native caller1300 required")
    here=Path(__file__).resolve().parent
    spec=importlib.util.spec_from_file_location("frozen_cryfs_build",here/"build-managed.py")
    frozen=importlib.util.module_from_spec(spec);spec.loader.exec_module(frozen)
    old=Path.home()/".cache/lurker/native-fresh-20261127-dragonflybsd/cryfs-native"
    src,built=old/"patched",old/"patched-build"
    unit="src/blockstore/implementations/ondisk/OnDiskBlockStore2.cpp"
    inputs={old/"source"/unit:"2b58829178c5a5faac5351338cb61f60f81970e71b67531c62e138dcadb03b9b",
            src/unit:"fdbac1611e078b8969dd499f6816f3887dab5b3b43522f9c024fe040299afc25",
            src/Path(unit).with_suffix(".h"):"baefa4e531277b7a294b6e14a2bbcd8dfdd9c39326e525a4b6c4b8077c5e9b28"}
    inputs.update({built/name:value for name,value in frozen.ARCHIVES.items()})
    for path,value in inputs.items():
        if sha(path)!=value:raise RuntimeError("frozen blockstore input changed: "+str(path))
    work=Path(os.environ["LURKER_NATIVE_CACHE_DIR"])/("blockstore-"+Path(os.environ["LURKER_TEST_JOB_DIR"]).name)
    work.mkdir(mode=0o700)
    if shutil.disk_usage(work).free<2*1024**3:raise RuntimeError("less than2GiB free")
    record={"status":"incomplete","source":os.environ["LURKER_TEST_SOURCE_COMMIT"],"inputs":{str(p):v for p,v in inputs.items()},
            "control_sha256":sha(here/"blockstore-control.cpp"),"patch_sha256":sha(here/"exclusive-create.patch"),
            "scope":"actual blockstore implementation and file fault controls only; no engine/product admission","commands":[],"cases":[]}
    def run(argv,expected=0,timeout=120):
        log=work/("command-%02d.log"%len(record["commands"]))
        with log.open("wb") as out:r=subprocess.run(list(map(str,argv)),stdout=out,stderr=subprocess.STDOUT,timeout=timeout)
        record["commands"].append({"argv":list(map(str,argv)),"exit":r.returncode,"expected":expected,"log":str(log),"sha256":sha(log)})
        if r.returncode!=expected:raise RuntimeError("native blockstore command differed: "+str(log))
        return log.read_text()
    try:
        record["boot"]=run(["/sbin/sysctl","-n","kern.boottime"])
        record["mounts"]=run(["/sbin/mount","-p"])
        rows=[line.split() for line in record["mounts"].splitlines()]
        if sum(row[:3]==["/var/run/lurker-bsd/fuse-lurker_luks1_8803_1795864399985867254_0","/tmp/lhfb-o8wfh45l","fuse"] for row in rows)!=1:
            raise RuntimeError("exact retained ext4 backing provider absent")
        for variant,source in [("upstream",old/"source"/unit),("durable",src/unit),("exclusive",src/unit)]:
            destination=work/variant/unit;destination.parent.mkdir(parents=True)
            shutil.copyfile(source,destination)
            if variant=="exclusive":run(["/usr/bin/patch","-d",work/variant,"-p1","-i",here/"exclusive-create.patch"])
        flags=["-std=gnu++17","-O2","-Wall","-Wextra","-Werror","-Wno-maybe-uninitialized","-pthread",
               "-DBOOST_STACKTRACE_GNU_SOURCE_NOT_REQUIRED","-DBOOST_THREAD_VERSION=4","-DFMT_SHARED",
               "-DSPDLOG_COMPILED_LIB","-DSPDLOG_FMT_EXTERNAL","-DSPDLOG_SHARED_LIB","-D_FILE_OFFSET_BITS=64",
               "-I"+str(src/"src"),"-iquote",str((src/unit).parent),"-isystem","/usr/local/include","-isystem",str(src/"vendor/cryptopp")]
        run(["/usr/bin/CC",*flags,"-c",here/"blockstore-control.cpp","-o",work/"control.o"])
        for variant in ["upstream","durable","exclusive"]:
            source=work/variant/unit;binary=work/(variant+"-control")
            run(["/usr/bin/CC",*flags,"-c",source,"-o",work/(variant+".o")])
            run(["/usr/bin/CC",work/"control.o",work/(variant+".o"),*[built/name for name in frozen.ARCHIVES],
                 "-pthread","-L/usr/local/lib","-lspdlog","-lfmt","-lboost_filesystem","-lboost_thread","-lboost_atomic","-lboost_chrono",
                 "-lboost_program_options","-lfuse","-Wl,--wrap=write","-Wl,-Map,"+str(work/(variant+".map")),"-o",binary])
            for filesystem,parent in [("hammer2",work),("ext4",Path("/tmp/lhfb-o8wfh45l"))]:
                target=parent/("blockstore-"+variant+"-"+secrets.token_hex(6))
                expected=42 if filesystem=="ext4" and variant=="durable" else 0
                text=run([binary,target,variant],expected=expected)
                record["cases"].append({"filesystem":filesystem,"variant":variant,"directory":str(target),"expected_exit":expected,
                    "unit_sha256":sha(source),"binary_sha256":sha(binary),"events":[json.loads(line) for line in text.splitlines() if line.startswith("{")]})
        record["status"]="passed-native-upstream-and-exclusive-blockstore-controls-with-current-ext4-failure-reproduced"
    finally:
        (work/"result.json").write_text(json.dumps(record,indent=2)+"\n")
        print(json.dumps({"status":record["status"],"result":str(work/"result.json")}))


if __name__=="__main__":main()
