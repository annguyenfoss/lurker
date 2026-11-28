#!/usr/bin/env python3
"""Preserve the failed receipt, inspect its payload, then attempt ordinary close."""
import argparse
import errno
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
    parser.add_argument("--sync-privacy-failure",action="store_true")
    args=parser.parse_args()
    if platform.system()!="DragonFly" or os.getuid()!=1300 or os.geteuid()!=1300:
        raise RuntimeError("native caller1300 required")
    identifier="c9047958ccec3eb6" if args.sync_privacy_failure else "7ff5c61af9314cee"
    worker_pid=13035 if args.sync_privacy_failure else 7869
    birth=[1795876926,507632] if args.sync_privacy_failure else [1795863069,253813]
    fixture=Path.home()/".cache/lurker/host-finish-20261128-dragonflybsd"/("cryptomator-pilot-"+identifier)
    original=fixture/"receipt.json";failed=json.loads(original.read_text())
    if failed["status"]!="failed-retained" or failed["brokers"][0]["worker_birth"]!=birth or failed["brokers"][0]["worker_pid"]!=worker_pid:
        raise RuntimeError("failed pilot identity differs")
    target=Path("/var/run/ldf-750abcdec21a27b7/m" if args.sync_privacy_failure else "/var/run/ldf-1fcf1e3a72c3a0d9/m")
    state=target.parent;label=state/"fuse"
    prefix=Path("/usr/local/libexec/lurker-dfly-pilot/cryptomator02" if args.sync_privacy_failure else "/usr/local/libexec/lurker-dfly-pilot/cryptomator01")
    if json.loads((prefix/"manifest.json").read_text())!=failed["candidate"]:
        raise RuntimeError("original installed candidate differs")
    for name,digest in failed["candidate"]["sha256"].items():
        if sha(prefix/name)!=digest:raise RuntimeError("original installed artifact differs")
    work=fixture/("diagnosis-"+Path(os.environ["LURKER_TEST_JOB_DIR"]).name);work.mkdir(mode=0o700)
    record={"status":"incomplete","source":os.environ["LURKER_TEST_SOURCE_COMMIT"],
            "original_receipt_sha256":sha(original),"original_status":failed["status"],"commands":[]}
    def run(argv):
        log=work/("command-%02d.log"%len(record["commands"]))
        with log.open("wb") as out:
            process=subprocess.run(list(map(str,argv)),stdout=out,stderr=subprocess.STDOUT,timeout=90)
        record["commands"].append({"argv":list(map(str,argv)),"exit":process.returncode,"log":str(log),"sha256":sha(log)})
        if process.returncode:raise RuntimeError("diagnostic command failed; retain state: "+str(log))
        return log.read_text()
    def directory_sync(path):
        descriptor=os.open(path,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
        try:
            try:os.fsync(descriptor);return 0
            except OSError as error:return error.errno
        finally:os.close(descriptor)
    try:
        mounts=run(["/sbin/mount","-p"])
        rows=[line.split() for line in mounts.splitlines() if line.split()[1]==str(target)]
        if len(rows)!=1 or rows[0][0]!=str(label) or rows[0][2]!="fuse":raise RuntimeError("failed mount identity differs")
        process=run(["/bin/ps","-axo","pid,ppid,uid,stat,lstart,args"])
        record["owned_process_rows"]=[line for line in process.splitlines() if line.split()[0] in [str(worker_pid-2),str(worker_pid-1),str(worker_pid)]]
        if len(record["owned_process_rows"])!=3:raise RuntimeError("reconcile original worker/broker identity before close")
        record["engine_log_before"]=run(["sudo","-n","/bin/cat",state/"engine.log"])
        payload=Path.home()/".cache/lurker/native-fresh-20261127-dragonflybsd/evidence"
        record["payload"]={}
        for name in ["bitcoin.pdf","ethereum.pdf","transformer.pdf","page.txt"]:
            path=target/"Lurker test payload"/name
            actual=sha(path)
            if actual!=sha(payload/name):raise RuntimeError("written failed-fixture payload differs")
            descriptor=os.open(path,os.O_RDONLY|os.O_NOFOLLOW)
            try:os.fsync(descriptor)
            finally:os.close(descriptor)
            record["payload"][name]={"sha256":actual,"file_fsync_errno":0}
        record["directory_fsync_errno"]={"plaintext_payload":directory_sync(target/"Lurker test payload"),
                                         "plaintext_root":directory_sync(target),"native_backing":directory_sync(fixture/"vault")}
        expected_sync=0 if args.sync_privacy_failure else errno.ENOSYS
        if record["directory_fsync_errno"]!={"plaintext_payload":expected_sync,"plaintext_root":expected_sync,"native_backing":0}:
            raise RuntimeError("directory fsync observation differs")
        # The exact existing root broker retains its original owned child and
        # revalidates mount FSID/source before its own nonforced unmount call.
        record["normal_close_reply"]=[json.loads(s) for s in run(["sudo","-n",prefix/"broker","--close",state]).splitlines()]
        events={row["event"] for row in record["normal_close_reply"]}
        if not {"normal_unmount_proved","closed"}<=events:raise RuntimeError("normal close proof incomplete")
        worker=json.loads(run(["sudo","-n","/bin/cat",state/"worker-exit.json"]))
        record["durable_worker_wait"]=worker
        if worker!={"pid":worker_pid,"wait_status":0}:raise RuntimeError("worker did not exit zero")
        record["engine_log_after"]=run(["sudo","-n","/bin/cat",state/"engine.log"])
        mounts=run(["/sbin/mount","-p"])
        if any(row.split()[1] in [str(target),str(state/"b"),str(state/"s")] for row in mounts.splitlines()):
            raise RuntimeError("owned plaintext/aliases remain after ordinary close")
        if sha(original)!=record["original_receipt_sha256"]:raise RuntimeError("original failed receipt changed")
        record["status"]="diagnosed-upstream-fsyncdir-limit-payload-intact-and-normally-closed"
        record["qualification"]="partial diagnostic only; original mandatory directory-fsync pilot remains failed; no reopen/append/product pass"
        if args.sync_privacy_failure:
            record["status"]="passed-directory-sync-and-normal-recovery-original-privacy-failure-preserved"
            record["qualification"]="payload and directory sync pass; namespace passed in original attempt; privacy failure remains failed; no reopen/append/product pass"
    finally:
        (work/"result.json").write_text(json.dumps(record,indent=2)+"\n")
        print(json.dumps({"status":record["status"],"result":str(work/"result.json")}))


if __name__=="__main__":
    main()
