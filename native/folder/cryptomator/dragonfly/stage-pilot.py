#!/usr/bin/env python3
"""Build broker variants, seal the frozen native image, then stage trusted data."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import stat
import subprocess
import tarfile


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def trusted(path):
    for item in [path,*path.parents,path.resolve(),*path.resolve().parents]:
        info=item.lstat()
        if info.st_uid or (not stat.S_ISLNK(info.st_mode) and info.st_mode&0o022):
            raise RuntimeError("untrusted administrator ancestry: "+str(item))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--result",type=Path,required=True)
    parser.add_argument("--source",required=True)
    args=parser.parse_args()
    if platform.system()!="DragonFly" or os.getuid()!=1300 or os.geteuid()!=1300:
        raise RuntimeError("native login UID1300 required")
    if any(name.startswith("LD_") for name in os.environ):raise RuntimeError("loader overrides refused")
    here=Path(__file__).resolve().parent
    if args.result.name!="result.json":raise RuntimeError("explicit native result.json required")
    build=args.result.parent
    previous=json.loads((build/"result.json").read_text());image=Path(previous["image"])
    expected_sync={name:True for name in ["native_directory_force","cryptofs_public_mapping","held_across_rename",
                                        "invalid_and_released_handle_refused","live_handle_close_refused"]}
    if (previous["status"]!="built-native-dragonfly-cryptomator-platform-no-mount" or previous["source"]!=args.source or
            previous.get("directory_sync_control")!=expected_sync):
        raise RuntimeError("frozen platform build differs")
    current={str(p.relative_to(image)):sha(p) for p in image.rglob("*") if p.is_file()}
    if current!=previous["image_files"]:raise RuntimeError("frozen image changed")
    prefix=Path("/usr/local/libexec/lurker-dfly-pilot/cryptomator02")
    trusted(prefix.parent)
    if prefix.exists():raise RuntimeError("fresh immutable pilot prefix required; reconcile before reuse")
    for program in ["/usr/bin/install","/usr/bin/tar","/bin/mkdir"]:trusted(Path(program))
    work=Path(os.environ["LURKER_NATIVE_CACHE_DIR"])/("cryptomator-stage-"+Path(os.environ["LURKER_TEST_JOB_DIR"]).name)
    work.mkdir(mode=0o700)
    record={"status":"incomplete","source":os.environ["LURKER_TEST_SOURCE_COMMIT"],
            "platform_source":previous["source"],"platform_receipt":str(build/"result.json"),
            "platform_receipt_sha256":sha(build/"result.json"),"prefix":str(prefix),"commands":[]}
    def save():
        (work/"result.json").write_text(json.dumps(record,indent=2)+"\n")
    def run(argv,root=False):
        command=["sudo","-n",*map(str,argv)] if root else list(map(str,argv))
        log=work/("command-%02d.log"%len(record["commands"]))
        with log.open("wb") as stream:
            process=subprocess.run(command,stdout=stream,stderr=subprocess.STDOUT,timeout=90)
        record["commands"].append({"argv":command,"exit":process.returncode,"log":str(log),"sha256":sha(log)});save()
        if process.returncode:raise RuntimeError("native stage failed; retain prefix/evidence: "+str(log))
        return log.read_text()
    try:
        broker_source=here.parents[1]/"gocryptfs/dragonfly/broker.c"
        native=Path.home()/".cache/lurker/native-fresh-20261127-dragonflybsd/base-source/sys"
        flags=["-std=gnu11","-O2","-Wall","-Wextra","-Werror","-I"+str(native)]
        record["broker_source_sha256"]=sha(broker_source)
        variants={"gocryptfs":[],"cryfs":["-DBROKER_CRYFS",'-DCRYFS_TRUSTED_ENGINE="/usr/local/libexec/lurker-dfly-pilot/cryfsmanaged05/cryfs"'],
                  "cryptomator":["-DBROKER_CRYPTOMATOR",'-DCRYPTOMATOR_TRUSTED_ENGINE="'+str(prefix/"cryptomator")+'"']}
        record["broker_variants"]={}
        for name,options in variants.items():
            binary=work/("broker-"+name)
            run(["/usr/bin/cc",*flags,*options,broker_source,"-o",binary])
            record["broker_variants"][name]=sha(binary)
        launcher=work/"cryptomator"
        launcher.write_text('#!/bin/sh\nexec '+str(prefix/"runtime/bin/java")+' -Xmx768m --enable-native-access=org.cryptomator.cryptofs,org.cryptomator.jfuse.dragonfly.amd64 --module-path '+str(prefix/"mods")+' -m org.lurker.cryptomator/org.lurker.cryptomator.DragonFlyPilotMain "$@"\n')
        launcher.chmod(0o555)
        payload=work/"payload";shutil.copytree(image,payload,symlinks=True)
        shutil.copyfile(launcher,payload/"cryptomator");(payload/"cryptomator").chmod(0o555)
        shutil.copyfile(work/"broker-cryptomator",payload/"broker");(payload/"broker").chmod(0o555)
        manifest={"source":record["source"],"platform_source":previous["source"],"platform_build":str(build/"result.json"),
                  "sha256":{"broker":sha(payload/"broker"),"cryptomator":sha(payload/"cryptomator")},
                  "bridge_sha256":sha(payload/"libdflyfuse.so"),"platform_image":previous["image_files"],
                  "scope":"staged native Cryptomator pilot only; no core/CLI/helper/desktop admission"}
        (payload/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
        archive=work/"cryptomator-pilot.tar"
        def metadata(info):
            if info.name.startswith("/") or ".." in Path(info.name).parts:raise RuntimeError("unsafe archive name")
            info.uid=info.gid=0;info.uname="root";info.gname="wheel"
            if info.isdir():info.mode=0o755
            elif info.isfile():info.mode=0o555 if info.mode&0o111 else 0o444
            elif info.issym():
                resolved=(payload/info.name).resolve(strict=True)
                if not resolved.is_relative_to(payload.resolve()) or Path(info.linkname).is_absolute():
                    raise RuntimeError("runtime link leaves the sealed image")
                info.mode=0o777
            else:raise RuntimeError("special archive member refused")
            return info
        with tarfile.open(archive,"w",dereference=False) as output:
            for path in sorted(payload.iterdir()):output.add(path,arcname=path.name,filter=metadata)
        record["archive_sha256"]=sha(archive);record["archive_bytes"]=archive.stat().st_size;save()
        inbox=Path("/usr/local/libexec/lurker-dfly-pilot")/("cryptomator02-"+record["archive_sha256"]+".tar")
        if inbox.exists():raise RuntimeError("root archive already exists; reconcile before reuse")
        run(["/usr/bin/install","-o","root","-g","wheel","-m","0444",archive,inbox],root=True)
        trusted(inbox)
        if sha(inbox)!=record["archive_sha256"]:raise RuntimeError("sealed root archive differs")
        run(["/bin/mkdir","-m","0755",prefix],root=True)
        run(["/usr/bin/tar","-xpf",inbox,"-C",prefix],root=True)
        for path in prefix.rglob("*"):
            trusted(path)
            if path.is_file() and sha(path)!=sha(payload/path.relative_to(prefix)):
                raise RuntimeError("installed pilot bytes differ")
        for path in payload.rglob("*"):
            if not (prefix/path.relative_to(payload)).exists():raise RuntimeError("installed pilot member missing")
        record["installed_manifest"]=manifest
        record["version"]=run([prefix/"cryptomator","--version"])
        record["status"]="staged-native-dragonfly-cryptomator-pilot-no-mount"
    finally:
        save();print(json.dumps({"status":record["status"],"result":str(work/"result.json")}))


if __name__=="__main__":
    main()
