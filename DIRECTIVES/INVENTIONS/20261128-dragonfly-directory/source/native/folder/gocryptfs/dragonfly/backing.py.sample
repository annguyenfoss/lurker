#!/usr/bin/env python3
"""Bounded directory-backing cases over the already qualified disk package."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import secrets
import shutil
import stat
import subprocess
import sys
import tempfile
import time

DISK=Path("/opt/lurker-native-fresh-20261127/candidate/bin/lurker")
DISK_SHA="9d6fb4e4a24ab192ec7dfcb8a3720035969517276c312354f4b0f622d6e3e93b"
PREFIX=Path("/usr/local/libexec/lurker-dfly-pilot")
ENGINES={"gocryptfs":PREFIX/"gocproducttarget01","cryfs":PREFIX/"cryfsmanaged07",
         "cryptomator":PREFIX/"cryptomator03"}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def trusted(path):
    for p in [path,*path.parents,path.resolve(),*path.resolve().parents]:
        info=p.lstat()
        if info.st_uid or (not stat.S_ISLNK(info.st_mode) and info.st_mode&0o022):
            raise RuntimeError("untrusted privileged executable ancestry: "+str(p))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filesystem",choices=["ext4","ufs1","hammer2","ntfs","exfat"],action="append")
    parser.add_argument("--resume-backing-receipt",type=Path,help="Resume the selected exact retained backing before any engine passed on that backing")
    parser.add_argument("--accounted-backing-receipt",type=Path,action="append",default=[],help="Leave each exact failed backing session untouched while testing separate containers")
    parser.add_argument("--engine",choices=list(ENGINES),action="append",help="Engines with completed representative pilots; defaults to Go and CryFS")
    args=parser.parse_args()
    selected=args.filesystem or ["ext4","ufs1","hammer2","ntfs","exfat"]
    engines={name:ENGINES[name] for name in args.engine or ["gocryptfs","cryfs"]}
    if args.engine and len(set(args.engine))!=len(args.engine):raise RuntimeError("duplicate engine cases refused")
    resumed=None
    baseline={}
    if args.accounted_backing_receipt:
        for receipt in args.accounted_backing_receipt:
            original=json.loads(receipt.read_text())
            if original["status"]!="failed-retained" or len(original["cases"])!=1:
                raise RuntimeError("each accounted baseline requires one failed retained backing")
            session=original["cases"][0]["initial_identity"]["session"]
            name=session["id"]+".json"
            if name in baseline:raise RuntimeError("duplicate retained baseline refused")
            baseline[name]=session
    if args.resume_backing_receipt:
        original=json.loads(args.resume_backing_receipt.read_text())
        candidates=[cell for cell in original["cases"] if cell["filesystem"]==selected[0]]
        if (original["status"]!="failed-retained" or len(candidates)!=1 or candidates[0]["engines"]
                or "initial_identity" not in candidates[0] or candidates[0].get("first_outer_close")
                or any(cell is not candidates[0] and cell["status"]!="passed-staged-directory-backing-container"
                       for cell in original["cases"])):
            raise RuntimeError("resume requires one exact retained backing before its engine qualification; other batch cases must be closed passes")
        resumed=candidates[0]
    if len(set(selected))!=len(selected):raise RuntimeError("duplicate backing cases refused")
    if platform.system()!="DragonFly" or os.getuid()!=1300 or os.geteuid()!=1300:
        raise RuntimeError("native caller1300 required")
    if any(n.startswith("LD_") for n in os.environ):raise RuntimeError("loader overrides refused")
    trusted(DISK)
    if sha(DISK)!=DISK_SHA:raise RuntimeError("qualified disk artifact changed")
    for name in ["/bin/dd","/bin/ls","/bin/cat"]:trusted(Path(name))
    for engine,prefix in engines.items():
        trusted(prefix)
        manifest=json.loads((prefix/"manifest.json").read_text())
        for name in [engine,"broker"]:
            trusted(prefix/name)
            if sha(prefix/name)!=manifest["sha256"][name]:raise RuntimeError("qualified engine image changed")
    here=Path(__file__).resolve().parent
    root=Path.home()/".cache/lurker/host-finish-20261128-dragonflybsd"/("directory-backing-"+Path(os.environ["LURKER_TEST_JOB_DIR"]).name)
    root.mkdir(mode=0o700)
    record={"status":"running","source":os.environ["LURKER_TEST_SOURCE_COMMIT"],"started":time.time(),
            "disk_source":"8ca1a4e26d5f3701c379bb256382a72b388e2078","disk_binary_sha256":DISK_SHA,
            "role":"directory-backing containers; native inner disk matrix remains closed; no directory product admission",
            "uid":os.getuid(),"euid":os.geteuid(),"gid":os.getgid(),"selected":selected,"commands":[],"cases":[]}
    record["selected_engines"]={name:str(prefix) for name,prefix in engines.items()}
    def save():
        temporary=root/"result.json.tmp";temporary.write_text(json.dumps(record,indent=2)+"\n");temporary.replace(root/"result.json")
    def run(argv,timeout=180,raw=False):
        if shutil.disk_usage(root).free<2*1024**3 or shutil.disk_usage("/tmp").free<256*1024**2:
            raise RuntimeError("resource safety floor reached; retain current state")
        log=root/("command-%03d.log"%len(record["commands"]))
        row={"argv":list(map(str,argv)),"log":str(log),"started":time.time()};record["commands"].append(row);save()
        with log.open("wb") as stream:
            p=subprocess.run(row["argv"],stdout=subprocess.PIPE if raw else stream,stderr=stream,timeout=timeout)
        row.update(exit=p.returncode,sha256=sha(log));save()
        if p.returncode:raise RuntimeError("backing command failed; preserve resources: "+str(log))
        if raw:
            binary=log.with_suffix(".bin");binary.write_bytes(p.stdout);row.update(binary=str(binary),binary_sha256=sha(binary));save();return p.stdout
        return log.read_text()
    def sessions():
        registry=Path("/var/run/lurker-bsd")
        if not registry.exists():return {}
        names=run(["sudo","-n","/bin/ls","-1",registry]).splitlines()
        result={}
        for name in names:
            if name.endswith(".json"):
                if Path(name).name!=name:raise RuntimeError("unexpected registry name")
                result[name]=json.loads(run(["sudo","-n","/bin/cat",registry/name]))
        return result
    def backing_identity(cell):
        current=sessions()
        if {name:current.get(name) for name in baseline}!=baseline:
            raise RuntimeError("accounted failed session changed; retain all fixtures")
        owned={name:value for name,value in current.items() if name not in baseline}
        if len(owned)!=1:raise RuntimeError("expected exactly one new owned outer disk session")
        session=next(iter(owned.values()));mounted=session["mounted"]
        if session["source"]!=cell["container"] or not mounted or mounted["target"]!=cell["mountpoint"] or mounted["readonly"]:
            raise RuntimeError("outer disk session identity differs")
        wanted={"ext4":"fuse","ntfs":"fuse","exfat":"fuse","ufs1":"ufs","hammer2":"hammer2"}[cell["filesystem"]]
        if mounted["filesystem"]!=wanted:raise RuntimeError("wrong native backing provider")
        mapped=session["mapped"]
        if not mapped.startswith("/dev/mapper/lurker_luks1_"):raise RuntimeError("unexpected owned mapper")
        raw=run(["sudo","-n","/bin/dd","if="+mapped,"bs=16384","count=1"],raw=True)
        if len(raw)!=16384:raise RuntimeError("short key-free filesystem metadata probe")
        fs=cell["filesystem"]
        correct={"ufs1":int.from_bytes(raw[9564:9568],"little")==0x11954,
                 "hammer2":int.from_bytes(raw[:8],"little")==0x48414d3205172011,
                 "ext4":raw[1080:1082]==bytes.fromhex("53ef") and bool(int.from_bytes(raw[1120:1124],"little")&0x40),
                 "ntfs":raw[3:11]==b"NTFS    ","exfat":raw[3:11]==b"EXFAT   "}[fs]
        if not correct:raise RuntimeError("backing superblock differs from exact requested filesystem")
        target=Path(cell["mountpoint"]);info=target.stat()
        if not os.path.ismount(target) or info.st_uid!=1300 or stat.S_IMODE(info.st_mode)!=0o700:
            raise RuntimeError("actual backing root is not privately caller accessible")
        return {"session":session,"superblock_sha256":hashlib.sha256(raw).hexdigest(),"superblock_matches":True,
                "native_mounts":run(["/sbin/mount","-p"]),"root_uid":info.st_uid,"root_gid":info.st_gid,"root_mode":oct(stat.S_IMODE(info.st_mode))}
    try:
        record["boot"]=run(["/sbin/sysctl","-n","kern.boottime"])
        record["mounts_before"]=run(["/sbin/mount","-p"])
        record["space_before"]={p:shutil.disk_usage(p).free for p in ["/","/tmp",str(root)]}
        existing=sessions()
        if resumed:
            session=resumed["initial_identity"]["session"]
            expected={**baseline,session["id"]+".json":session}
            if existing!=expected or session["id"]+".json" in baseline:
                raise RuntimeError("retained outer session or accounted baseline changed; reconcile before reuse")
            record["resumed_receipt"]={"path":str(args.resume_backing_receipt),"sha256":sha(args.resume_backing_receipt)}
        elif existing!=baseline:raise RuntimeError("existing disk sessions differ from the accounted baseline")
        if args.accounted_backing_receipt:
            record["accounted_baseline"]={"receipts":[{"path":str(p),"sha256":sha(p)} for p in args.accounted_backing_receipt],"sessions":baseline,
                    "scope":"retained failed backing is never read, closed or modified by this controller"};save()
        for fs in selected:
            fixture=root/fs;fixture.mkdir(mode=0o700)
            resume_this=resumed is not None and fs==resumed["filesystem"]
            if resume_this:
                container=Path(resumed["container"]);key=container.with_name("backing.key");target=Path(resumed["mountpoint"])
            else:
                key=fixture/"backing.key"
                descriptor=os.open(key,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
                with os.fdopen(descriptor,"wb") as stream:
                    stream.write(secrets.token_bytes(4096));stream.flush();os.fsync(stream.fileno())
                container=fixture/"backing.img"
                target=Path(tempfile.mkdtemp(prefix="lhfb-",dir="/tmp"))
            cell={"filesystem":fs,"source_kind":"container","container":str(container),"mountpoint":str(target),"status":"starting","engines":{}}
            record["cases"].append(cell);record["live_backing"]=cell;save()
            common=["sudo","-n",DISK]
            if not resume_this:
                run([*common,"create","--type","luks1","--color=never","--key-file",key,"--filesystem",fs,"--cipher","aes",container,"0.3"],240)
            mount=[*common,"mount","--type","auto","--color=never","--key-file",key,container,target]
            close=[*common,"unmount","--type","luks1","--color=never",target]
            if not resume_this:run(mount)
            cell["initial_identity"]=backing_identity(cell);save()
            for engine,prefix in engines.items():
                text=run([sys.executable,here/"pilot.py","--prefix",prefix,"--engine",engine,
                          "--fixture-parent",target,"--backing-fs",fs,"--namespace",
                          *(["--product-target-control"] if engine=="gocryptfs" else [])],900)
                rows=[json.loads(line) for line in text.splitlines() if line.startswith("{")]
                if len(rows)!=1 or rows[0]["status"]!="passed-staged-native-pilot":raise RuntimeError("directory backing pilot incomplete")
                receipt=Path(rows[0]["receipt"]);observed=json.loads(receipt.read_text())
                preserved=fixture/(engine+"-pilot-receipt.json");shutil.copyfile(receipt,preserved)
                cell["engines"][engine]={"fixture":observed["fixture"],"receipt":str(receipt),"receipt_sha256":sha(receipt),"collected":str(preserved)};save()
            run(close)
            if sessions()!=baseline or os.path.ismount(target):raise RuntimeError("outer backing close remains unconfirmed or retained baseline changed")
            cell["first_outer_close"]=True;save()
            run(mount);cell["reopen_identity"]=backing_identity(cell);save()
            for engine,prefix in engines.items():
                entry=cell["engines"][engine]
                text=run([sys.executable,here/"pilot.py","--prefix",prefix,"--engine",engine,
                          "--backing-fs",fs,"--existing-fixture",entry["fixture"],
                          *(["--product-target-control"] if engine=="gocryptfs" else [])],900)
                rows=[json.loads(line) for line in text.splitlines() if line.startswith("{")]
                if len(rows)!=1 or rows[0]["status"]!="passed-staged-native-backing-reopen":raise RuntimeError("backing-reopen verification incomplete")
                receipt=Path(rows[0]["receipt"]);shutil.copyfile(receipt,fixture/(engine+"-backing-reopen-receipt.json"))
                entry.update(backing_reopen_receipt=str(receipt),backing_reopen_sha256=sha(receipt));save()
            run(close)
            if sessions()!=baseline or os.path.ismount(target):raise RuntimeError("final outer backing close remains unconfirmed or retained baseline changed")
            cell["status"]="passed-staged-directory-backing-container";record["live_backing"]=None;save()
        record["status"]="passed-staged-directory-backing-containers"
    except BaseException as error:
        record.update(status="failed-retained",error=repr(error))
    finally:
        record["finished"]=time.time();save()
        print(json.dumps({"status":record["status"],"result":str(root/"result.json")}))
    return record["status"]!="passed-staged-directory-backing-containers"


if __name__=="__main__":
    raise SystemExit(main())
