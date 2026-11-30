#!/usr/bin/env python3
"""Compare exact new-block publication calls on disposable caller-owned files."""
import errno
import hashlib
import json
import os
from pathlib import Path
import platform
import secrets
import stat
import subprocess
import time


def digest(body):return hashlib.sha256(body).hexdigest()


def main():
    if platform.system()!="DragonFly" or os.getuid()!=1300 or os.geteuid()!=1300:
        raise RuntimeError("native caller1300 required")
    work=Path.home()/".cache/lurker/host-finish-20261128-dragonflybsd"/("publication-control-"+Path(os.environ["LURKER_TEST_JOB_DIR"]).name)
    work.mkdir(mode=0o700)
    record={"source":os.environ["LURKER_TEST_SOURCE_COMMIT"],"status":"running","uid":os.getuid(),"euid":os.geteuid(),"started":time.time(),"cases":[]}
    prior=work.parent/"directory-backing-20261128T111138Z-51f54a33-dragonflybsd/result.json"
    frozen=json.loads(prior.read_text())
    session=frozen["cases"][0]["initial_identity"]["session"]
    if frozen["status"]!="failed-retained" or frozen["cases"][0]["filesystem"]!="ext4" or session["id"]!="8803-1795864399985867254-0":
        raise RuntimeError("retained backing identity changed")
    mounts=subprocess.check_output(["/sbin/mount","-p"],text=True,timeout=10)
    rows=[line.split() for line in mounts.splitlines()]
    expected=session["mounted"]
    if sum(row[:3]==[expected["source"],expected["target"],"fuse"] for row in rows)!=1:
        raise RuntimeError("exact retained external backing provider not mounted")
    info=Path(expected["target"]).stat()
    if info.st_uid!=1300 or stat.S_IMODE(info.st_mode)!=0o700:
        raise RuntimeError("retained backing root ownership changed")
    record["backing_identity"]={"prior_receipt":str(prior),"receipt_sha256":digest(prior.read_bytes()),"session":session,"mounts":mounts}
    def save():(work/"result.json").write_text(json.dumps(record,indent=2)+"\n")
    def syncdir(directory):
        fd=os.open(directory,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
        try:os.fsync(fd)
        finally:os.close(fd)
    def write(path,body):
        fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
        try:
            view=memoryview(body)
            while view:
                count=os.write(fd,view)
                if count<=0:raise RuntimeError("short dummy write")
                view=view[count:]
            os.fsync(fd)
            return fd
        except BaseException:os.close(fd);raise
    def observe(cell,label,operation):
        row={"action":label};cell["operations"].append(row)
        try:row.update(status="passed",observation=operation())
        except OSError as error:row.update(status="refused",errno=error.errno,path=error.filename)
        except BaseException as error:row.update(status="failed",error=repr(error))
        save();return row
    def read(path,expected):
        body=path.read_bytes()
        if body!=expected:raise RuntimeError("dummy publication bytes changed")
        return {"sha256":digest(body),"bytes":len(body)}
    for filesystem,parent in [("hammer2",work),("ext4",Path("/tmp/lhfb-o8wfh45l"))]:
        directory=parent/("publication-steps-"+secrets.token_hex(6));directory.mkdir(mode=0o700)
        cell={"filesystem":filesystem,"directory":str(directory),"operations":[]};record["cases"].append(cell);save()
        target=directory/"linked";temp=directory/"temporary"
        body=b"retained temporary descriptor\n"+bytes(range(256))*64
        fd=write(temp,body)
        try:
            observe(cell,"link-temporary-to-target",lambda:os.link(temp,target))
            observe(cell,"open-target-before-unlink",lambda:read(target,body))
            observe(cell,"unlink-temporary-with-fd-held",temp.unlink)
            observe(cell,"fsync-parent-after-unlink",lambda:syncdir(directory))
            observe(cell,"open-target-with-temporary-fd-held",lambda:read(target,body))
        finally:os.close(fd)
        observe(cell,"open-target-after-temporary-fd-close",lambda:read(target,body))
        def metadata():
            s=target.lstat();return {"inode":s.st_ino,"nlink":s.st_nlink,"bytes":s.st_size,"uid":s.st_uid,"mode":oct(s.st_mode&0o777)}
        observe(cell,"linked-target-metadata",metadata)
        # Existing upstream CryFS uses direct new-file creation. Compare the
        # stronger exclusive-create/file-fsync/parent-fsync sequence separately;
        # do not change the original failed CryFS store or its receipt.
        for index in range(8):
            target2=directory/("exclusive-%02d"%index)
            first=b"exclusive unpublished new block\n"+bytes([index])*16384
            def create():
                descriptor=write(target2,first);os.close(descriptor);syncdir(directory)
                return read(target2,first)
            observe(cell,"exclusive-new-write-file-parent-fsync-%02d"%index,create)
            def collision():
                try:descriptor=os.open(target2,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
                except OSError as error:
                    if error.errno!=errno.EEXIST:raise
                else:os.close(descriptor);raise RuntimeError("exclusive collision did not refuse")
                return read(target2,first)
            observe(cell,"exclusive-existing-no-clobber-%02d"%index,collision)
            replacement=directory/("replacement-%02d"%index);updated=b"atomic replacement\n"+bytes([index])*16384
            def replace():
                descriptor=write(replacement,updated);os.close(descriptor)
                with target2.open("rb") as held:
                    previous=held.read();os.rename(replacement,target2);syncdir(directory)
                    held.seek(0)
                    if held.read()!=previous:raise RuntimeError("replacement changed held old bytes")
                return read(target2,updated)
            observe(cell,"replace-open-file-and-parent-fsync-%02d"%index,replace)
    record.update(status="native-publication-comparison-recorded",finished=time.time());save()
    print(json.dumps({"status":record["status"],"result":str(work/"result.json")}))
    if any(o["status"]!="passed" for c in record["cases"] for o in c["operations"] if not (c["filesystem"]=="ext4" and o["action"].startswith("open-target-"))):
        return 1
    return 0


if __name__=="__main__":raise SystemExit(main())
