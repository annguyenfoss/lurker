#!/usr/bin/env python3
"""Preserve the original failed cipher store; compare ordinary publication calls."""
import hashlib
import json
import os
from pathlib import Path
import platform
import secrets
import shutil
import stat
import subprocess
import time


def sha(path):
    with path.open("rb") as stream:return hashlib.file_digest(stream,"sha256").hexdigest()


def main():
    if platform.system()!="DragonFly" or os.getuid()!=1300 or os.geteuid()!=1300:
        raise RuntimeError("native caller1300 required")
    original=Path("/tmp/lhfb-o8wfh45l/cryfs-pilot-b84f689615dc4e05")
    failed=json.loads((original/"receipt.json").read_text())
    if failed["status"]!="failed-retained" or failed["brokers"][0]["worker_birth"]!=[1795865008,8975]:
        raise RuntimeError("failed cipher-store identity differs")
    base=Path.home()/".cache/lurker/host-finish-20261128-dragonflybsd"
    work=base/("cryfs-ext4-diagnosis-"+Path(os.environ["LURKER_TEST_JOB_DIR"]).name)
    work.mkdir(mode=0o700)
    record={"status":"incomplete","source":os.environ["LURKER_TEST_SOURCE_COMMIT"],"started":time.time(),
            "original_fixture":str(original),"original_receipt_sha256":sha(original/"receipt.json"),"commands":[]}
    def save():
        (work/"result.json").write_text(json.dumps(record,indent=2)+"\n")
    def run(argv):
        log=work/("command-%02d.log"%len(record["commands"]))
        with log.open("wb") as out:
            p=subprocess.run(list(map(str,argv)),stdout=out,stderr=subprocess.STDOUT,timeout=90)
        record["commands"].append({"argv":list(map(str,argv)),"exit":p.returncode,"log":str(log),"sha256":sha(log)});save()
        if p.returncode:raise RuntimeError("diagnosis command failed; retain resources: "+str(log))
        return log.read_text()
    def inventory(root):
        result={};total=0
        for path in sorted(root.rglob("*")):
            info=path.lstat()
            if stat.S_ISDIR(info.st_mode):continue
            if not stat.S_ISREG(info.st_mode):raise RuntimeError("unexpected special file in failed store")
            total+=info.st_size
            if len(result)>=10000 or total>512*1024**2:raise RuntimeError("failed-store inventory exceeds bound")
            result[str(path.relative_to(root))]={"sha256":sha(path),"bytes":info.st_size}
        return result
    def preserve(name):
        before=inventory(original/name);destination=work/(name+"-before-close")
        shutil.copytree(original/name,destination)
        if inventory(destination)!=before or inventory(original/name)!=before:
            raise RuntimeError("cipher-store copy differs or changed during copy; preserve both")
        return {"source":str(original/name),"copy":str(destination),"files":before,"verified_equal":True}
    def preserve_image(label):
        source=base/"directory-backing-20261128T111138Z-51f54a33-dragonflybsd/ext4/backing.img"
        target=work/("backing-"+label+".img")
        if shutil.disk_usage(work).free<source.stat().st_size+2*1024**3:
            raise RuntimeError("insufficient space for failed-image evidence plus2GiB floor")
        before=sha(source)
        fd=os.open(target,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
        with source.open("rb") as src,os.fdopen(fd,"wb") as dst:
            shutil.copyfileobj(src,dst,1024**2);dst.flush();os.fsync(dst.fileno())
        copied=sha(target);after=sha(source)
        return {"source":str(source),"copy":str(target),"bytes":target.stat().st_size,
                "source_sha256_before":before,"copy_sha256":copied,"source_sha256_after":after,
                "stable_byte_copy":before==copied==after,"scope":"observed backing bytes, not a claim of clean filesystem or quiescent engine memory"}
    def sync_directory(path):
        fd=os.open(path,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
        try:os.fsync(fd)
        finally:os.close(fd)
    def publication(parent,label):
        directory=parent/("publication-"+label+"-"+secrets.token_hex(6));directory.mkdir(mode=0o700)
        result={"directory":str(directory),"uid":os.getuid(),"euid":os.geteuid(),"operations":[],"status":"running"}
        def observe(action,operation):
            entry={"action":action};result["operations"].append(entry)
            try:entry["observation"]=operation();entry["status"]="passed"
            except BaseException as error:entry.update(status="failed",error=repr(error));raise
        def write(path,body):
            fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
            with os.fdopen(fd,"wb") as stream:stream.write(body);stream.flush();os.fsync(stream.fileno())
        try:
            for index in range(32):
                target=directory/("block-%02d"%index)
                first=b"new encrypted-block primitive\n"+bytes([index])*16384
                temp=directory/(".new-%02d"%index);write(temp,first)
                def publish():
                    os.link(temp,target);temp.unlink();sync_directory(directory)
                    if target.read_bytes()!=first:raise RuntimeError("exclusive new-block link/unlink changed bytes")
                    return {"sha256":sha(target),"bytes":target.stat().st_size}
                observe("new-block-link-unlink-fsync-%02d"%index,publish)
                for revision in range(3):
                    body=b"updated encrypted-block primitive\n"+bytes([index,revision])*8192
                    replacement=directory/(".replace-%02d-%d"%(index,revision));write(replacement,body)
                    def replace():
                        with target.open("rb") as held:
                            previous=held.read();os.rename(replacement,target);sync_directory(directory)
                            held.seek(0)
                            if held.read()!=previous:raise RuntimeError("replacement changed old open-file bytes")
                        if target.read_bytes()!=body:raise RuntimeError("atomic replacement differs from synced input")
                        return {"sha256":sha(target),"bytes":target.stat().st_size}
                    observe("replace-open-target-fsync-%02d-%d"%(index,revision),replace)
            result["status"]="passed"
        except BaseException as error:result.update(status="failed-retained",error=repr(error))
        return result
    try:
        record["mounts_before"]=run(["/sbin/mount","-p"])
        record["engine_log_before"]=run(["sudo","-n","/bin/cat","/var/run/ldf-e85f559514ea0de1/engine.log"])
        record["backing_before_close"]=preserve_image("before-close");save()
        record["preserved"]={}
        for name in ["vault","localstate"]:
            try:record["preserved"][name]=preserve(name)
            except BaseException as error:record["preserved"][name]={"status":"copy-failed-retained","error":repr(error)}
            save()
        record["hammer2_publication"]=publication(work,"hammer2");save()
        record["ext4_publication"]=publication(original.parent,"ext4");save()
        # Original failure/cipher store is never repaired or overwritten.
        # An ordinary close is recorded separately and cannot relabel its data.
        reply=run(["sudo","-n","/usr/local/libexec/lurker-dfly-pilot/cryfsmanaged05/broker","--close","/var/run/ldf-e85f559514ea0de1"])
        record["normal_close_reply"]=[json.loads(line) for line in reply.splitlines()]
        record["worker_wait"]=json.loads(run(["sudo","-n","/bin/cat","/var/run/ldf-e85f559514ea0de1/worker-exit.json"]))
        record["engine_log_after"]=run(["sudo","-n","/bin/cat","/var/run/ldf-e85f559514ea0de1/engine.log"])
        record["mounts_after"]=run(["/sbin/mount","-p"])
        record["backing_after_close"]=preserve_image("after-close");save()
        if sha(original/"receipt.json")!=record["original_receipt_sha256"]:raise RuntimeError("original failure receipt changed")
        record["status"]="failed-cipher-store-preserved-publication-compared-and-ordinary-close-recorded"
    finally:
        record["finished"]=time.time();save()
        print(json.dumps({"status":record["status"],"result":str(work/"result.json")}))


if __name__=="__main__":
    main()
