#!/usr/bin/env python3
"""Staged native broker pilot; retain every uncertain mount/process/fixture."""
import argparse
import errno
import hashlib
import json
import os
from pathlib import Path
import platform
import secrets
import select
import signal
import stat
import subprocess
import sys
import tempfile
import time


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def trusted(path):
    for entry in [path, *path.parents]:
        info = entry.lstat()
        if info.st_uid or info.st_mode & 0o022 or stat.S_ISLNK(info.st_mode):
            raise RuntimeError("candidate path is not administrator controlled: " + str(entry))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prefix", type=Path, required=True)
    parser.add_argument("--engine", choices=["gocryptfs", "cryfs", "cryptomator"], default="gocryptfs")
    parser.add_argument("--fixture-parent",type=Path)
    parser.add_argument("--backing-fs",choices=["ext4","ufs1","hammer2","ntfs","exfat"],default="hammer2")
    parser.add_argument("--namespace",action="store_true")
    parser.add_argument("--parent-target-control",action="store_true")
    parser.add_argument("--product-target-control",action="store_true")
    parser.add_argument("--caller-access-control", action="store_true")
    parser.add_argument("--durable-close-proof", action="store_true")
    parser.add_argument("--existing-fixture",type=Path,help="Only verify the final five hashes after backing-storage reopen")
    args = parser.parse_args()
    if args.product_target_control:args.parent_target_control=True
    if args.parent_target_control and args.engine!="gocryptfs" and not args.product_target_control:
        raise RuntimeError("parent target control requires the adopted-FD Go engine")
    if platform.system() != "DragonFly" or os.getuid() != os.geteuid() or os.getuid() != 1300:
        raise RuntimeError("native login UID 1300 required")
    trusted(args.prefix)
    manifest = json.loads((args.prefix / "manifest.json").read_text())
    for name in ["broker", args.engine, "manifest.json"]:
        trusted(args.prefix / name)
        if name != "manifest.json" and sha(args.prefix / name) != manifest["sha256"][name]:
            raise RuntimeError("staged candidate differs: " + name)
    base = Path.home() / ".cache/lurker/host-finish-20261128-dragonflybsd"
    base.mkdir(mode=0o700, exist_ok=True)
    fixture = args.existing_fixture or (args.fixture_parent or base) / (args.engine + "-pilot-" + secrets.token_hex(8))
    if not args.existing_fixture:
        fixture.mkdir(mode=0o700)
    source = fixture / "vault"
    if not args.existing_fixture:
        source.mkdir(mode=0o700)
    localstate = fixture / "localstate"
    if args.engine in ["cryfs", "cryptomator"] and not args.existing_fixture:
        localstate.mkdir(mode=0o700)
    credential = fixture / "credential"
    previous=None
    output=fixture
    receipt_path=fixture/"receipt.json"
    if args.existing_fixture:
        previous=json.loads(receipt_path.read_text())
        if previous["status"]!="passed-staged-native-pilot" or previous["candidate"]!=manifest:
            raise RuntimeError("original passed fixture/candidate differs")
        password=credential.read_bytes()
        if not password.endswith(b"\n") or b"\n" in password[:-1]:
            raise RuntimeError("private fixture credential framing differs")
        password=password[:-1]
        output=fixture/("backing-reopen-"+Path(os.environ["LURKER_TEST_JOB_DIR"]).name)
        output.mkdir(mode=0o700)
        receipt_path=output/"receipt.json"
    else:
        password = secrets.token_urlsafe(32).encode()
        descriptor=os.open(credential,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
        with os.fdopen(descriptor,"wb") as stream:
            stream.write(password+b"\n");stream.flush();os.fsync(stream.fileno())
        metadata=credential.stat()
        if metadata.st_uid!=1300 or metadata.st_mode&0o077:
            raise RuntimeError("fixture credential was not created private to the caller")
    result = {"status": "running", "fixture": str(fixture), "started": time.time(),
              "source": manifest["source"], "harness": os.environ["LURKER_TEST_SOURCE_COMMIT"],
              "candidate": manifest, "commands": [], "brokers": [],
              "filesystem": args.backing_fs, "filesystem_role": "directory-backing",
              "route": "staged native engine/broker; no installed product admission",
              "uid": os.getuid(), "euid": os.geteuid(), "gid": os.getgid(), "groups": os.getgroups()}
    active = []

    def save():
        temp = receipt_path.with_suffix(".json.tmp")
        with temp.open("w") as stream:
            json.dump(result, stream, indent=2)
            stream.flush()
            os.fsync(stream.fileno())
        temp.replace(receipt_path)

    def run(argv, timeout=45, credential_input=None, expected=0):
        log = output / ("command-%02d.log" % len(result["commands"]))
        with log.open("wb") as stream:
            process = subprocess.run(list(map(str, argv)), input=credential_input, stdout=stream, stderr=subprocess.STDOUT, timeout=timeout)
        result["commands"].append({"argv": list(map(str, argv)), "exit": process.returncode, "expected":expected,
                                    "log": str(log), "sha256": sha(log)})
        save()
        if process.returncode != expected:
            raise RuntimeError("native pilot command failed: " + str(log))
        return log.read_text()

    def cryfs_identity():
        values = {}
        def flatten(value, prefix=""):
            for name, item in value.items():
                key = prefix + name
                if isinstance(item, dict):
                    flatten(item, key + ".")
                else:
                    values[key] = item
        flatten(json.loads((localstate / "basedirs").read_text()))
        if set(values) != {str(source) + ".filesystemId"}:
            raise RuntimeError("CryFS source identity history used a session alias or changed label")
        return values

    def ciphertext_metadata():
        return {str(path.relative_to(source)):[info.st_uid,info.st_gid,stat.S_IMODE(info.st_mode)]
                for path in [source,*source.rglob("*")] for info in [path.lstat()]}

    def check_ciphertext_metadata():
        if "initial_ciphertext_metadata" not in result:return
        actual=ciphertext_metadata()
        if any(actual.get(name)!=value for name,value in result["initial_ciphertext_metadata"].items()):
            raise RuntimeError("existing encrypted-vault permissions changed during ordinary open")
        result["existing_ciphertext_permissions_preserved"]=True

    class Broker:
        def __init__(self):
            self.state = Path("/var/run/ldf-" + secrets.token_hex(8))
            self.mount = self.state / ("p/a/m" if args.parent_target_control else "m")
            if args.product_target_control:
                parent=Path(tempfile.mkdtemp(prefix="ldfp-",dir="/tmp"));parent.chmod(0o711)
                (parent/"a").mkdir(mode=0o711);(parent/"a/view").mkdir(mode=0o700)
                self.mount=parent/"a/view"
            self.cached_mount = self.mount
            self.underlay=None
            if args.product_target_control:
                metadata=self.mount.stat()
                self.underlay=[metadata.st_dev,metadata.st_ino,metadata.st_uid,metadata.st_gid,stat.S_IMODE(metadata.st_mode)]
            self.label = self.state / "fuse"
            self.pending = b""
            self.stderr = (output / ("broker-%d.stderr" % len(active))).open("wb")
            command = ["sudo", "-n", str(args.prefix / "broker"),
                       str(source), str(self.state), str(args.prefix / args.engine)]
            if args.engine in ["cryfs", "cryptomator"]:
                command.append(str(localstate))
            if args.product_target_control:command.append(str(self.mount))
            self.process = subprocess.Popen(command,
                stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=self.stderr,
                start_new_session=True, bufsize=0)
            self.record = {"launcher_pid": self.process.pid, "state": str(self.state), "events": []}
            if self.underlay is not None:
                self.record["target_underlay_before"]=self.underlay
                self.record["accepted_target"]=str(self.mount)
            result["brokers"].append(self.record)
            active.append(self)
            save()
            self.process.stdin.write(password + b"\n")
            self.event({"mounted"}, timeout=240 if args.engine == "cryfs" else 60)
            self.identity = (os.stat(self.mount).st_dev, os.stat(self.mount).st_ino,
                             os.statvfs(self.mount).f_fsid)
            self.record["root_identity"] = self.identity
            self.record["native_process"] = run(["/bin/ps", "-p", str(self.record["worker_pid"]),
                                                  "-o", "pid,ppid,uid,lstart,command"])
            save()

        def event(self, wanted, timeout=60):
            deadline = time.monotonic() + timeout
            while time.monotonic() < deadline:
                if b"\n" in self.pending:
                    line, self.pending = self.pending.split(b"\n", 1)
                    value = json.loads(line)
                    self.record["events"].append(value)
                    if value["event"] == "worker":
                        self.record["worker_pid"] = value["pid"]
                        self.record["worker_birth"] = [value["birth_sec"], value["birth_usec"]]
                    save()
                    if value["event"] in wanted:
                        return value
                    if "unconfirmed" in value["event"] or "unknown" in value["event"]:
                        raise RuntimeError("broker retained uncertain state: " + value["event"])
                    continue
                readable, _, _ = select.select([self.process.stdout], [], [], min(1, deadline - time.monotonic()))
                if readable:
                    data = os.read(self.process.stdout.fileno(), 8192)
                    if not data:
                        raise RuntimeError("broker output closed before required acknowledgment")
                    self.pending += data
                elif self.process.poll() is not None:
                    raise RuntimeError("broker exited unexpectedly: " + str(self.process.returncode))
            raise RuntimeError("broker observation expired; live fixture retained")

        def guard(self):
            rows = [line.split() for line in subprocess.check_output(["/sbin/mount", "-p"], text=True, timeout=10).splitlines()]
            rows = [row for row in rows if len(row) >= 4 and row[1] == str(self.mount)]
            identity = (os.stat(self.mount).st_dev, os.stat(self.mount).st_ino, os.statvfs(self.mount).f_fsid)
            if len(rows) != 1 or rows[0][0] != str(self.label) or rows[0][2] != "fuse" or identity != self.identity:
                raise RuntimeError("native mount/source/root identity changed")
            if self.process.poll() is not None:
                raise RuntimeError("owned broker exited")
            return rows[0]

        def close(self, busy=False):
            self.guard()
            self.process.stdin.write(b"CLOSE\n")
            value = self.event({"closed", "close_refused_retained"})
            if busy:
                if value["event"] != "close_refused_retained" or value["errno"] != errno.EBUSY:
                    raise RuntimeError("busy native close did not refuse with EBUSY")
                self.guard()
            else:
                if value["event"] != "closed" or self.process.wait(timeout=10) != 0:
                    raise RuntimeError("normal close did not confirm zero broker/worker exit")
                self.process.stdin.close()
                self.stderr.close()
                self.record["exit"] = self.process.returncode
                if any(row.split()[1] == str(self.mount) for row in subprocess.check_output(
                        ["/sbin/mount", "-p"], text=True, timeout=10).splitlines()):
                    raise RuntimeError("mount remains after normal close")
                if args.engine in ["cryfs", "cryptomator"] and any(row.split()[1] in [str(self.state / "b"), str(self.state / "s")]
                        for row in subprocess.check_output(["/sbin/mount", "-p"], text=True, timeout=10).splitlines()):
                    raise RuntimeError("Managed source/state alias remains after normal close")
                self.check_underlay()
                self.check_close_proof()
            save()

        def check_close_proof(self):
            if not args.durable_close_proof:return
            worker=next(row for row in self.record["events"] if row["event"]=="worker")
            mounted=next(row for row in self.record["events"] if row["event"]=="mounted")
            proof=json.loads(run(["sudo","-n","/bin/cat",self.state/"normal-unmount.json"]))
            expected={"protocol":1,"pid":worker["pid"],"source_dev":worker["source_dev"],
                      "source_ino":worker["source_ino"],"fsid":[mounted["fsid0"],mounted["fsid1"]],"status":0}
            if proof!=expected:raise RuntimeError("durable normal-unmount proof is not correlated with original worker/source/FSID")
            waited=json.loads(run(["sudo","-n","/bin/cat",self.state/"worker-exit.json"]))
            if waited!={"pid":worker["pid"],"wait_status":0}:raise RuntimeError("worker wait proof differs")
            terminal=json.loads(run(["sudo","-n","/bin/cat",self.state/"closed.json"]))
            if terminal!={**expected,"worker_wait_status":0,"aliases_closed":True}:raise RuntimeError("durable terminal broker proof differs")
            self.record["durable_close_proof"]={"unmount":proof,"wait":waited,"closed":terminal}

        def check_underlay(self):
            if self.underlay is None:return
            metadata=self.mount.stat()
            actual=[metadata.st_dev,metadata.st_ino,metadata.st_uid,metadata.st_gid,stat.S_IMODE(metadata.st_mode)]
            if actual!=self.underlay:raise RuntimeError("caller target underlay identity/metadata changed")
            self.record["target_underlay_after"]=actual

    try:
        payload = Path.home() / ".cache/lurker/native-fresh-20261127-dragonflybsd/evidence"
        harness = Path(__file__).resolve().parents[4] / "scripts/test-mounted-payload.py"
        names = ["bitcoin.pdf", "ethereum.pdf", "transformer.pdf", "page.txt"]
        result["payload_sha256"] = {name: sha(payload / name) for name in names}
        if args.existing_fixture:
            result["original_receipt_sha256"]=sha(fixture/"receipt.json")
            if args.engine=="cryptomator":result["initial_ciphertext_metadata"]=ciphertext_metadata()
            current=Broker();current.guard()
            result["verify"]=json.loads(run([sys.executable,harness,"verify",current.mount,payload]))
            if "namespace" in previous:
                deleted=Path(previous["namespace"]["test_directory"]).name
                if (current.mount/deleted).exists():raise RuntimeError("deleted namespace returned after backing reopen")
            current.close()
            check_ciphertext_metadata()
            result["status"]="passed-staged-native-backing-reopen"
            return 0
        if not Path("/dev/fuse").exists():
            run(["sudo", "-n", "/sbin/kldload", "fuse"])
        if args.engine == "gocryptfs":
            run([args.prefix / args.engine, "-q", "-init", "-passfile", credential, source], 120)
        elif args.engine == "cryptomator":
            run([args.prefix / args.engine, "init", source], 120, password+b"\n")
            result["initial_ciphertext_metadata"]=ciphertext_metadata()
        if args.product_target_control:
            negative=fixture/"target-refusals";negative.mkdir(mode=0o700)
            nonempty=negative/"nonempty";nonempty.mkdir(mode=0o700)
            (nonempty/"keep").write_bytes(b"caller-owned existing data\n")
            # The backing may be exFAT, whose native provider has no symlinks.
            # Exercise broker alias refusal on the native /tmp control tree.
            alias_parent=Path(tempfile.mkdtemp(prefix="ldfn-",dir="/tmp"))
            alias=alias_parent/"alias";alias.symlink_to(nonempty,target_is_directory=True)
            result["target_alias_control_tree"]=str(alias_parent)
            result["target_admission_refusals"]=[]
            for target in [nonempty,alias,source]:
                state=Path("/var/run/ldf-"+secrets.token_hex(8))
                command=["sudo","-n",args.prefix/"broker",source,state,args.prefix/args.engine]
                if args.engine in ["cryfs","cryptomator"]:command.append(localstate)
                command.append(target)
                reply=[json.loads(line) for line in run(command,credential_input=b"dummy-never-read\n",expected=1).splitlines()]
                if state.exists() or any(e["event"] not in ["target_not_empty","target_owner_or_underlay"] for e in reply) or not reply:
                    raise RuntimeError("target refusal did not occur before session/native mount acquisition")
                result["target_admission_refusals"].append({"target":str(target),"reply":reply,"state_absent":True})
            if (nonempty/"keep").read_bytes()!=b"caller-owned existing data\n":raise RuntimeError("existing target data changed")
            save()
        if args.caller_access_control:
            if not args.product_target_control:raise RuntimeError("access controls require product-target broker")
            hidden=Path("/var/run/ldf-access-"+secrets.token_hex(8))
            run(["sudo","-n","/bin/mkdir","-m","0700",hidden])
            child=hidden/"owned"
            run(["sudo","-n","/usr/bin/install","-d","-o",str(os.getuid()),"-g",str(os.getgid()),"-m","0700",child])
            try:
                os.open(child,os.O_RDONLY|os.O_DIRECTORY)
            except OSError as error:
                if error.errno!=errno.EACCES:raise
            else:raise RuntimeError("root-private ancestor control is accessible to caller")
            target=fixture/"accessible-empty-target";target.mkdir(mode=0o700)
            cases=[("source",child,target,localstate,"caller_source_access"),
                   ("target",source,child,localstate,"caller_target_access")]
            if args.engine in ["cryfs","cryptomator"]:cases.append(("local-state",source,target,child,"caller_state_access"))
            result["caller_access_refusals"]=[]
            for label,vault,mount,local,event in cases:
                state=Path("/var/run/ldf-"+secrets.token_hex(8))
                command=["sudo","-n",args.prefix/"broker",vault,state,args.prefix/args.engine]
                if args.engine in ["cryfs","cryptomator"]:command.append(local)
                command.append(mount)
                reply=[json.loads(line) for line in run(command,credential_input=b"dummy-never-read\n",expected=1).splitlines()]
                if state.exists() or len(reply)!=1 or reply[0]["event"]!=event or reply[0]["errno"]!=errno.EACCES:
                    raise RuntimeError("caller access denial did not precede state/worker acquisition")
                result["caller_access_refusals"].append({"role":label,"reply":reply,"state_absent":True})
            run(["sudo","-n","/bin/rmdir",child,hidden]);result["caller_access_control_removed_empty_directories"]=True;save()
        first = Broker()
        first.guard()
        if args.engine == "cryfs":
            result["cryfs_source_identity_initial"] = cryfs_identity()
        result["write"] = json.loads(run([sys.executable, harness, "write", first.mount, payload]))
        if args.namespace:
            published=next(row for row in first.record["events"] if row["event"]=="mounted")
            receipt=fixture/"namespace.json"
            wrapper=Path(__file__).with_name("namespace.py")
            run([sys.executable,wrapper,first.mount,"--expect-mount-id="+str(published["fsid0"])+":"+str(published["fsid1"]),
                 "--expect-source",first.label,"--expect-fstype","fuse","--expect-euid","1300",
                 "--receipt",receipt,"--protect-tree","Lurker test payload"],120)
            result["namespace"]=json.loads(receipt.read_text())
        if (first.mount / "foreign-created").exists():
            raise RuntimeError("foreign-create control name already exists")
        foreign = '''import errno,json,os,pathlib,socket,sys
root=pathlib.Path(sys.argv[1]);control=sys.argv[2]
assert os.getuid()==os.geteuid()==65534 and 0 not in os.getgroups()
ancestors=list(root.parents)
assert all(os.access(p,os.X_OK) for p in ancestors)
results={}
operations={'list':lambda:list(root.iterdir()),'read':lambda:(root/'Lurker test payload/page.txt').read_bytes(),
 'write':lambda:os.open(root/'Lurker test payload/page.txt',os.O_WRONLY|os.O_APPEND),
 'create':lambda:os.open(root/'foreign-created',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),
 'control':lambda:socket.socket(socket.AF_UNIX).connect(control)}
for name,operation in operations.items():
 try: operation()
 except OSError as error:
  if error.errno not in [errno.EACCES,errno.EPERM] and not (name=='create' and error.errno==errno.EEXIST): raise
  results[name]={'refused':True,'errno':error.errno}
 else: raise AssertionError('foreign access succeeded: '+name)
print(json.dumps({'uid':os.getuid(),'euid':os.geteuid(),'gid':os.getgid(),'egid':os.getegid(),
 'groups':os.getgroups(),'ancestors_traversable':True,'results':results}))
'''
        result["foreign_denials"] = json.loads(run(["sudo", "-n", "-u", "#65534", sys.executable,
                                                    "-c", foreign, first.mount, first.state / "control.sock"]))
        # Native VFS may report EEXIST for this foreign O_EXCL request. Prove
        # refusal had no side effect, and that the actual caller can create the
        # identical absent name with identical flags, without metadata changes.
        path = first.mount / "foreign-created"
        if path.exists():
            raise RuntimeError("foreign caller created an entry despite its refusal")
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        os.fsync(fd)
        os.close(fd)
        path.unlink()
        result["same_name_caller_create_succeeded"] = True
        # Keep an actual caller cwd open during the normal unmount attempt.
        busy = subprocess.Popen([sys.executable, "-c",
            "import os,sys;os.chdir(sys.argv[1]);print('ready',flush=True);sys.stdin.read()", str(first.mount)],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        result["busy_worker_pid"] = busy.pid
        save()
        if not select.select([busy.stdout], [], [], 10)[0] or busy.stdout.readline() != b"ready\n":
            raise RuntimeError("busy worker did not hold its actual cwd")
        first.close(busy=True)
        busy.stdin.close()
        if busy.wait(timeout=10) != 0:
            raise RuntimeError("busy worker did not exit zero")
        result["busy_worker_exit"] = busy.returncode
        first.guard()
        os.kill(first.record["worker_pid"], signal.SIGTERM)
        time.sleep(0.2)
        first.guard()
        # A fresh write/read proves the signalled process still serves requests.
        signal_file = first.mount / "signal-check"
        with signal_file.open("xb") as stream:
            stream.write(b"retained after SIGTERM\n"); stream.flush(); os.fsync(stream.fileno())
        if signal_file.read_bytes() != b"retained after SIGTERM\n":
            raise RuntimeError("signal retention I/O differs")
        signal_file.unlink()
        if args.parent_target_control:
            # These are real caller mutations in a writable, traversable target
            # parent. The broker retains its original parent FD throughout.
            parent=first.mount.parent;probe=parent/"writable-probe"
            fd=os.open(probe,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600);os.close(fd);probe.unlink()
            decoy=parent/"decoy";decoy.mkdir(mode=0o700)
            observations=[]
            for label,operation in [("rename-mounted-root",lambda:os.rename(first.mount,parent/"moved")),
                    ("overwrite-mounted-root",lambda:os.rename(decoy,first.mount)),
                    ("remove-mounted-root",lambda:first.mount.rmdir())]:
                try:operation()
                except OSError as error:
                    if error.errno not in [errno.EBUSY,errno.EINVAL,errno.ENOENT]:raise
                    observations.append({"action":label,"refused":True,"errno":error.errno})
                else:raise RuntimeError("caller changed the mounted target root")
                first.guard()
            moved=parent.with_name("a-retained")
            parent.rename(moved);parent.mkdir(mode=0o711);(parent/first.cached_mount.name).mkdir(mode=0o700)
            first.mount=moved/first.cached_mount.name
            first.guard()
            if not (first.cached_mount/"decoy-marker").exists():
                (first.cached_mount/"decoy-marker").write_bytes(b"replacement underlay only\n")
            if (first.mount/"decoy-marker").exists():raise RuntimeError("original FUSE target followed replacement ancestry")
            result["target_namespace"]={"uid":os.getuid(),"parent_write_succeeded":True,
                "operations":observations,"cached_target":str(first.cached_mount),"held_target_after_ancestor_replacement":str(first.mount),
                "original_root_identity_retained":True,"replacement_is_separate":True}
            save()
        first.close()
        second = Broker()
        if "namespace" in result and (second.mount/Path(result["namespace"]["test_directory"]).name).exists():
            raise RuntimeError("deleted namespace returned after first reopen")
        if args.engine == "cryfs" and cryfs_identity() != result["cryfs_source_identity_initial"]:
            raise RuntimeError("CryFS source identity history differs after reopen")
        result["append"] = json.loads(run([sys.executable, harness, "append", second.mount, payload]))
        second.close()
        third = Broker()
        if "namespace" in result and (third.mount/Path(result["namespace"]["test_directory"]).name).exists():
            raise RuntimeError("deleted namespace returned after second reopen")
        if args.engine == "cryfs" and cryfs_identity() != result["cryfs_source_identity_initial"]:
            raise RuntimeError("CryFS source identity history differs after second reopen")
        result["verify"] = json.loads(run([sys.executable, harness, "verify", third.mount, payload]))
        # Disconnect the original command transport, then authenticate a new
        # root helper connection to the same protected socket and owned mount.
        third.process.stdin.close()
        third.event({"controller_lost_retained"})
        third.guard()
        result["reconnected_close"] = [json.loads(line) for line in run(
            ["sudo", "-n", args.prefix / "broker", "--close", third.state], 70).splitlines()]
        if third.process.wait(timeout=10) != 0:
            raise RuntimeError("reconnected supervisor did not exit zero")
        third.record["exit"] = third.process.returncode
        third.stderr.close()
        third.check_underlay()
        third.check_close_proof()
        check_ciphertext_metadata()
        if any(row.split()[1] == str(third.mount) for row in subprocess.check_output(
                ["/sbin/mount", "-p"], text=True, timeout=10).splitlines()):
            raise RuntimeError("reconnected close left a native mount")
        if args.engine in ["cryfs", "cryptomator"]:
            if any(row.split()[1] in [str(third.state / "b"), str(third.state / "s")]
                    for row in subprocess.check_output(["/sbin/mount", "-p"], text=True, timeout=10).splitlines()):
                raise RuntimeError("reconnected close left a managed source/state alias")
        if args.engine == "cryfs":
            result["cryfs_source_identity_final"] = cryfs_identity()
            if result["cryfs_source_identity_final"] != result["cryfs_source_identity_initial"]:
                raise RuntimeError("CryFS source identity history differs after final close")
        if args.parent_target_control:
            events=[e for b in result["brokers"] for e in b["events"]]+result["reconnected_close"]
            succeeded=[e for e in events if e["event"]=="held_close_succeeded"]
            refused=[e for e in events if e["event"]=="held_close_refused"]
            if len(succeeded)!=3 or len(refused)!=1 or refused[0]["errno"]!=errno.EBUSY:
                raise RuntimeError("parent-relative close not proved for all three mounts with one busy refusal")
            result["parent_relative_close"]={"normal":3,"busy_refusal":1,"pathname_fallback":False}
        result["status"] = "passed-staged-native-pilot"
    except BaseException as error:
        result.update(status="failed-retained", error=repr(error))
    finally:
        result["finished"] = time.time()
        result["live_or_unknown_brokers"] = [{"state": str(b.state), "launcher_pid": b.process.pid,
            "launcher_exit": b.process.poll()} for b in active if b.process.poll() is None]
        save()
        print(json.dumps({"status": result["status"], "receipt": str(receipt_path)}))
    return result["status"] != "passed-staged-native-pilot"


if __name__ == "__main__":
    raise SystemExit(main())
