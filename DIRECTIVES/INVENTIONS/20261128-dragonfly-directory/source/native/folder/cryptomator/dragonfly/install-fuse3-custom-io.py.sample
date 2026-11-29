#!/usr/bin/env python3
"""Recorded external prerequisite maintenance; execute only trusted system tools."""
import hashlib
import json
import os
from pathlib import Path
import platform
import stat
import subprocess


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def trusted(path):
    for item in [path,*path.parents,path.resolve(),*path.resolve().parents]:
        info = item.lstat()
        if info.st_uid or (not stat.S_ISLNK(info.st_mode) and info.st_mode & 0o022):
            raise RuntimeError("untrusted administrator path: "+str(item))


def main():
    if platform.system()!="DragonFly" or os.getuid()!=1300 or os.geteuid()!=1300:
        raise RuntimeError("native login UID1300 required")
    if any(name.startswith("LD_") for name in os.environ):
        raise RuntimeError("loader overrides refused")
    prepared = Path.home()/".cache/lurker/remote-test/native/f2bae3a8f4344828de06/fuse3-package-20261128T103119Z-927445ad-dragonflybsd/result.json"
    candidate = json.loads(prepared.read_text())
    expected = "8ac258a02610e712db2a9a29fdbbddc7a568c8a7324dfda5544f4e567b82dfe7"
    if (candidate["status"]!="prepared-external-fuse3-custom-io-package-not-installed"
            or candidate["package_sha256"]!=expected or sha(Path(candidate["package"]))!=expected):
        raise RuntimeError("prepared package differs")
    prefix = Path("/usr/local/share/lurker-dragonfly-host-finish-20261128-fuse3")
    trusted(prefix.parent)
    if prefix.exists():
        raise RuntimeError("maintenance prefix already exists; reconcile before reuse")
    for program in ["/usr/bin/install","/bin/mkdir","/usr/local/sbin/pkg","/sbin/ldconfig"]:
        trusted(Path(program))
    work = Path(os.environ["LURKER_TEST_JOB_DIR"])
    record = {"status":"incomplete","source":os.environ["LURKER_TEST_SOURCE_COMMIT"],
              "prepared_receipt":str(prepared),"prepared_receipt_sha256":sha(prepared),
              "prefix":str(prefix),"commands":[]}
    def run(argv,root=False):
        command = ["sudo","-n",*map(str,argv)] if root else list(map(str,argv))
        log = work/("fuse3-maintenance-%02d.log"%len(record["commands"]))
        with log.open("wb") as out:
            process = subprocess.run(command,stdout=out,stderr=subprocess.STDOUT,timeout=90)
        record["commands"].append({"argv":command,"exit":process.returncode,"log":str(log),"sha256":sha(log)})
        if process.returncode:
            raise RuntimeError("maintenance command failed; retain state: "+str(log))
        return log.read_text()
    try:
        record["boot"] = run(["/sbin/sysctl","-n","kern.boottime"])
        record["mounts_before"] = run(["/sbin/mount","-p"])
        record["processes_before"] = run(["/bin/ps","-axo","pid,ppid,uid,stat,lstart,command"])
        record["packages_before"] = run(["/usr/local/sbin/pkg","query","%n %v"])
        if sha(Path("/usr/local/lib/libfuse3.so.4"))!="48459cd9119c8aa8a157f4fae6a0cb725e8ccde642d045ced144214564abb647":
            raise RuntimeError("old external FUSE3 cohort changed")
        fuse2 = sha(Path("/usr/local/lib/libfuse.so.2"))
        if fuse2!="3e792a8ccbc99e7722b79a98fd9076b8745cccb4d544ca496ba8d0a562a84eb5":
            raise RuntimeError("qualified FUSE2 cohort differs")
        run(["/bin/mkdir","-m","0755",prefix],root=True)
        trusted(prefix)
        artifacts = {candidate["package"]:expected,**candidate["rollback_packages"]}
        staged = {}
        for source,digest in artifacts.items():
            if sha(Path(source))!=digest:
                raise RuntimeError("package/rollback input changed")
            target = prefix/Path(source).name
            run(["/usr/bin/install","-o","root","-g","wheel","-m","0444",source,target],root=True)
            trusted(target)
            if sha(target)!=digest:
                raise RuntimeError("root-staged package differs")
            staged[str(target)] = digest
        record["root_staged_packages"] = staged
        # Both the old and new packages' scripts are suppressed. Refresh the
        # linker cache explicitly with the native system tool afterward.
        run(["/usr/local/sbin/pkg","add","-I","-f",prefix/Path(candidate["package"]).name],root=True)
        run(["/sbin/ldconfig","-m","/usr/local/lib"],root=True)
        run(["/usr/local/sbin/pkg","check","-s","fusefs-libs3"])
        for path,digest in candidate["payload"].items():
            target = Path(path);trusted(target)
            if sha(target)!=digest:
                raise RuntimeError("installed external payload differs: "+path)
        if sha(Path("/usr/local/lib/libfuse.so.2"))!=fuse2:
            raise RuntimeError("qualified FUSE2 changed")
        record["packages_after"] = run(["/usr/local/sbin/pkg","query","%n %v"])
        old = set(record["packages_before"].splitlines());new = set(record["packages_after"].splitlines())
        if old-new!={"fusefs-libs3 3.18.3"} or new-old!={"fusefs-libs3 3.18.3_1"}:
            raise RuntimeError("unexpected package inventory delta")
        record.update(status="installed-external-fuse3-custom-io-prerequisite",
                      installed_fuse3_sha256=sha(Path("/usr/local/lib/libfuse3.so.4")),unchanged_fuse2_sha256=fuse2)
    finally:
        (work/"fuse3-maintenance-result.json").write_text(json.dumps(record,indent=2)+"\n")
        print(json.dumps({"status":record["status"],"result":str(work/"fuse3-maintenance-result.json")}))


if __name__=="__main__":
    main()
