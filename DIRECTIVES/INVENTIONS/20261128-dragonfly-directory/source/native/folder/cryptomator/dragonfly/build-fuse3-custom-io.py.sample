#!/usr/bin/env python3
"""Build/test an external host-prerequisite candidate; never install or elevate it."""
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import tarfile
import urllib.request

VERSION="3.18.3"
DPORTS="40ee064a7f3a03b897130a8193a16feb67684934"
ARCHIVE_SHA="bcd19582c5e30f7fe45dd86a5540e998590aa01903afc7ebcbeea6c8ac5421ee"
URL="https://github.com/libfuse/libfuse/releases/download/fuse-3.18.3/fuse-3.18.3.tar.gz"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if platform.system()!="DragonFly" or os.getuid()!=1300 or os.geteuid()!=1300:
        raise RuntimeError("native login UID1300 required")
    here=Path(__file__).resolve().parent
    native=Path.home()/".cache/lurker/native-fresh-20261127-dragonflybsd/base-source/sys"
    work=Path(os.environ["LURKER_NATIVE_CACHE_DIR"])/("fuse3-custom-io-"+Path(os.environ["LURKER_TEST_JOB_DIR"]).name)
    work.mkdir(mode=0o700)
    if shutil.disk_usage(work).free<1024**3:
        raise RuntimeError("less than 1GiB free")
    record={"status":"incomplete","source":os.environ["LURKER_TEST_SOURCE_COMMIT"],
            "purpose":"same-version external FUSE3 host-prerequisite feature candidate; no install or mounted JVM pass",
            "version":VERSION,"dports_revision":DPORTS,"archive_url":URL,"archive_sha256":ARCHIVE_SHA,
            "before_system_fuse2_sha256":sha(Path("/usr/local/lib/libfuse.so.2")),
            "before_system_fuse3_sha256":sha(Path("/usr/local/lib/libfuse3.so.4")),"commands":[]}
    def run(argv,env=None,timeout=180):
        log=work/("command-%02d.log"%len(record["commands"]))
        with log.open("wb") as stream:
            p=subprocess.run(list(map(str,argv)),stdout=stream,stderr=subprocess.STDOUT,env=env,timeout=timeout)
        record["commands"].append({"argv":list(map(str,argv)),"exit":p.returncode,"log":str(log),"sha256":sha(log)})
        if p.returncode:raise RuntimeError("native prerequisite build/control failed; see "+str(log))
        return log.read_text()
    try:
        record["toolchains"]={name:run([path,"--version"]).splitlines()[0] for name,path in
                              [("meson","/usr/local/bin/meson"),("ninja","/usr/local/bin/ninja"),("cc","/usr/bin/cc")]}
        # Preserve primary official port inputs; the inspected directory has no
        # package-local patches. This candidate adds only documented custom I/O.
        port=work/"official-port";port.mkdir()
        for name in ["Makefile","distinfo","pkg-plist"]:
            url="https://raw.githubusercontent.com/DragonFlyBSD/DPorts/"+DPORTS+"/filesystems/fusefs-libs3/"+name
            with urllib.request.urlopen(url,timeout=30) as response:
                (port/name).write_bytes(response.read())
        distinfo=(port/"distinfo").read_text()
        if ARCHIVE_SHA not in distinfo or "2579900" not in distinfo:
            raise RuntimeError("official pinned distribution identity differs")
        record["official_inputs"]={name:sha(port/name) for name in ["Makefile","distinfo","pkg-plist"]}
        cache=Path.home()/".cache/lurker/host-finish-20261128-dragonflybsd/distfiles";cache.mkdir(mode=0o700,exist_ok=True)
        archive=cache/("fuse-"+VERSION+".tar.gz")
        if not archive.exists():
            temporary=archive.with_suffix(".download")
            with urllib.request.urlopen(URL,timeout=45) as response,temporary.open("wb") as out:
                shutil.copyfileobj(response,out)
            if sha(temporary)!=ARCHIVE_SHA or temporary.stat().st_size!=2579900:
                raise RuntimeError("upstream distribution hash/size differs")
            temporary.replace(archive)
        if sha(archive)!=ARCHIVE_SHA:raise RuntimeError("retained upstream archive changed")
        with tarfile.open(archive,"r:gz") as source:
            if any(not member.name.startswith("fuse-"+VERSION+"/") and member.name!="fuse-"+VERSION for member in source.getmembers()):
                raise RuntimeError("unexpected distribution prefix")
            source.extractall(work,filter="data")
        src=work/("fuse-"+VERSION);build=work/"build";stage=work/"stage"
        argv=["/usr/local/bin/meson","setup",build,src,"--prefix=/usr/local","--libdir=lib",
              "--buildtype=release","--default-library=shared","--wrap-mode=nodownload",
              "-Dtests=false","-Dexamples=false","-Denable-custom-io=true"]
        run(argv,timeout=180)
        options=json.loads(run(["/usr/local/bin/meson","introspect","--buildoptions",build]))
        record["build_options"]={o["name"]:o["value"] for o in options if o["name"] in
                                  ["prefix","libdir","buildtype","default_library","tests","examples","enable-custom-io"]}
        if record["build_options"].get("enable-custom-io") is not True:
            raise RuntimeError("documented feature not enabled")
        run(["/usr/local/bin/ninja","-C",build,"-j2"],timeout=300)
        run(["/usr/local/bin/meson","install","-C",build,"--destdir",stage,"--no-rebuild"],timeout=90)
        library=stage/"usr/local/lib/libfuse3.so.4"
        if not library.is_file():raise RuntimeError("staged native SONAME4 missing")
        record["library"]={"path":str(library),"resolved":str(library.resolve()),"sha256":sha(library)}
        binary=work/"fuse3-transport"
        run(["/usr/bin/cc","-std=gnu11","-O2","-Wall","-Wextra","-Werror","-D_FILE_OFFSET_BITS=64",
             "-I"+str(stage/"usr/local/include/fuse3"),"-I"+str(native),here/"fuse3-transport.c",
             "-L"+str(library.parent),"-lfuse3","-o",binary])
        # Deliberate unprivileged build-artifact control, not an app-private
        # FUSE runtime. Installation as an external host package is a later step.
        env=os.environ.copy();env["LD_LIBRARY_PATH"]=str(library.parent)
        text=run([binary],env=env)
        records=[json.loads(line) for line in text.splitlines() if line.startswith("{")]
        if len(records)!=1 or records[0]["status"]!="passed-native-fuse3-custom-io-controls":
            raise RuntimeError("candidate custom-I/O native controls did not pass")
        record["native_control"]=records[0]
        record["dependency_resolution"]=run(["/usr/bin/ldd",binary],env=env)
        record["stage_inventory"]={str(p.relative_to(stage)):{"sha256":sha(p),"mode":oct(p.stat().st_mode&0o7777)}
                                   for p in stage.rglob("*") if p.is_file() and not p.is_symlink()}
        record["stage_symlinks"]={str(p.relative_to(stage)):os.readlink(p) for p in stage.rglob("*") if p.is_symlink()}
        record["after_system_fuse2_sha256"]=sha(Path("/usr/local/lib/libfuse.so.2"))
        record["after_system_fuse3_sha256"]=sha(Path("/usr/local/lib/libfuse3.so.4"))
        if record["after_system_fuse2_sha256"]!=record["before_system_fuse2_sha256"] or record["after_system_fuse3_sha256"]!=record["before_system_fuse3_sha256"]:
            raise RuntimeError("build-only job changed installed prerequisites")
        record["status"]="passed-uninstalled-native-fuse3-custom-io-candidate"
    finally:
        (work/"result.json").write_text(json.dumps(record,indent=2)+"\n")
        print(json.dumps({"status":record["status"],"result":str(work/"result.json")}))


if __name__=="__main__":
    main()
