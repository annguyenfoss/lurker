#!/usr/bin/env python3
"""Restore the exact failed pilot's ancestor, then ask its broker to close."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess

from pilot import trusted


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--external-guard-failure",action="store_true")
    args=parser.parse_args()
    if platform.system() != "DragonFly" or os.getuid() != os.geteuid() or os.getuid() != 1300:
        raise RuntimeError("native caller1300 required")
    identifier="11cad8c6ac4211f7" if args.external_guard_failure else "9fb48bad902972d9"
    worker_pid=13255 if args.external_guard_failure else 10454
    birth=[1795877234,993276] if args.external_guard_failure else [1795867868,718691]
    fixture = Path.home() / ".cache/lurker/host-finish-20261128-dragonflybsd" / ("gocryptfs-pilot-"+identifier)
    original = fixture / "receipt.json"
    failed = json.loads(original.read_text())
    state = Path("/var/run/ldf-40c166ec97a64897" if args.external_guard_failure else "/var/run/ldf-1e2e4387d20a4019")
    prefix = Path("/usr/local/libexec/lurker-dfly-pilot/gocproducttarget01" if args.external_guard_failure else "/usr/local/libexec/lurker-dfly-pilot/gocbrokerparent01")
    if (failed["status"] != "failed-retained" or len(failed["brokers"]) != 1 or
            failed["brokers"][0]["state"] != str(state) or
            failed["brokers"][0]["worker_birth"] != birth or
            failed["brokers"][0]["worker_pid"] != worker_pid):
        raise RuntimeError("original failed pilot identity differs")
    for name in ["broker", "gocryptfs", "manifest.json"]:
        trusted(prefix / name)
        if name != "manifest.json" and sha(prefix / name) != failed["candidate"]["sha256"][name]:
            raise RuntimeError("original installed artifact changed")
    if json.loads((prefix / "manifest.json").read_text()) != failed["candidate"]:
        raise RuntimeError("original manifest changed")
    work = fixture / ("recovery-" + Path(os.environ["LURKER_TEST_JOB_DIR"]).name)
    work.mkdir(mode=0o700)
    record = {"status": "incomplete", "source": os.environ["LURKER_TEST_SOURCE_COMMIT"],
              "original_receipt_sha256": sha(original), "commands": []}

    def run(argv):
        log = work / ("command-%02d.log" % len(record["commands"]))
        with log.open("wb") as stream:
            result = subprocess.run(list(map(str, argv)), stdout=stream, stderr=subprocess.STDOUT, timeout=75)
        record["commands"].append({"argv": list(map(str, argv)), "exit": result.returncode,
                                   "log": str(log), "sha256": sha(log)})
        if result.returncode:
            raise RuntimeError("recovery command failed: " + str(log))
        return log.read_text()

    try:
        parent = state / "p"
        target = parent / "a-retained/m"
        if args.external_guard_failure:
            target=Path("/tmp/ldfp-qsca5cyd/a/view")
            if failed["brokers"][0]["accepted_target"]!=str(target):raise RuntimeError("external target differs")
        identity = lambda p: [p.stat().st_dev, p.stat().st_ino, os.statvfs(p).f_fsid]
        rows = [line.split() for line in run(["/sbin/mount", "-p"]).splitlines()]
        matches = [r for r in rows if r[1] == str(target)]
        if len(matches) != 1 or matches[0][0] != str(state / "fuse") or matches[0][2] != "fuse":
            raise RuntimeError("retained native mount differs")
        expected = failed["brokers"][0]["root_identity"]
        if identity(target) != expected:
            raise RuntimeError("retained mounted root identity differs")
        processes = run(["/bin/ps", "-axww", "-o", "pid,ppid,uid,stat,lstart,args"])
        record["processes_before"] = [line for line in processes.splitlines() if line.split()[0] in [str(worker_pid-2),str(worker_pid-1),str(worker_pid)]]
        worker = [line.split() for line in record["processes_before"] if line.split()[0] == str(worker_pid)]
        if len(worker) != 1 or worker[0][1:3] != [str(worker_pid-1), "1300"] or str(prefix / "gocryptfs") not in " ".join(worker[0]):
            raise RuntimeError("original worker ancestry differs")
        # These two empty caller-owned decoys were created by this exact pilot.
        # No recursive removal and no mounted-root metadata modification.
        for path in ([] if args.external_guard_failure else [parent / "a/m", parent / "a"]):
            metadata = path.lstat()
            if path.is_symlink() or not path.is_dir() or metadata.st_uid != 1300:
                raise RuntimeError("decoy identity differs")
            if set(path.iterdir()) != (set() if path.name == "m" else {parent / "a/m"}):
                raise RuntimeError("decoy is not the known empty pilot layout")
        record["root_identity_before"] = expected
        if not args.external_guard_failure:
            (parent / "a/m").rmdir()
            (parent / "a").rmdir()
            (parent / "a-retained").rename(parent / "a")
            if identity(parent / "a/m") != expected:
                raise RuntimeError("restored ancestor does not name original root")
            record["ancestor_restored_as_caller"] = True
        else:
            payload=Path.home()/".cache/lurker/native-fresh-20261127-dragonflybsd/evidence"
            record["original_payload_sha256"]={}
            for name in ["bitcoin.pdf","ethereum.pdf","transformer.pdf","page.txt"]:
                actual=sha(target/"Lurker test payload"/name)
                if actual!=sha(payload/name):raise RuntimeError("original payload differs")
                record["original_payload_sha256"][name]=actual
        replies = [json.loads(line) for line in run(["sudo", "-n", prefix / "broker", "--close", state]).splitlines()]
        record["close_reply"] = replies
        if not {"held_close_succeeded", "normal_unmount_proved", "closed"} <= {r["event"] for r in replies}:
            raise RuntimeError("normal held-parent close proof missing")
        wait = json.loads(run(["sudo", "-n", "/bin/cat", state / "worker-exit.json"]))
        record["durable_worker_wait"] = wait
        if wait != {"pid": worker_pid, "wait_status": 0}:
            raise RuntimeError("original worker did not exit zero")
        if any(line.split()[0] == str(state / "fuse") for line in run(["/sbin/mount", "-p"]).splitlines()):
            raise RuntimeError("original mount remains")
        if sha(original) != record["original_receipt_sha256"]:
            raise RuntimeError("original failed receipt changed")
        if args.external_guard_failure:
            metadata=target.stat()
            actual=[metadata.st_dev,metadata.st_ino,metadata.st_uid,metadata.st_gid,metadata.st_mode&0o7777]
            if actual!=failed["brokers"][0]["target_underlay_before"]:raise RuntimeError("original underlay metadata differs")
            record["external_underlay_preserved"]=actual
        record["status"] = "passed-separate-normal-recovery-original-pilot-remains-failed"
    finally:
        (work / "result.json").write_text(json.dumps(record, indent=2) + "\n")
        print(json.dumps({"status": record["status"], "result": str(work / "result.json")}))


if __name__ == "__main__":
    main()
