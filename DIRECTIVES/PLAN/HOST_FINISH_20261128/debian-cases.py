"""Bounded installed Debian NTFS/HAMMER2 qualification; retain every failed fixture."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import secrets
import shutil
import stat
import subprocess
import sys
import time
import traceback

parser = argparse.ArgumentParser(__doc__)
parser.add_argument("filesystem", choices=("ntfs", "hammer2", "ufs2"))
parser.add_argument("--run", required=True)
parser.add_argument("--ufs2-driver-sha256")
args = parser.parse_args()
assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == "debian-core-01"
assert args.filesystem != "ufs2" or args.ufs2_driver_sha256
os.umask(0o077)
source = Path(__file__).resolve().parents[3]
storage = Path("/var/tmp/lurker-native-fresh-20261127-debian-storage")
base = storage / "host-finish-20261128"
root = base / args.run
root.mkdir(mode=0o700)
# Foreign users must reach the mount root independently of the private evidence directory.
public = Path("/var/tmp") / ("lurker-debian-" + args.run)
public.mkdir(mode=0o711)
public.chmod(0o711)
prefix = Path("/usr/lib/lurker")
package = json.loads((base / "package-6b58e2cb2f0e/result.json").read_text())
assert package["status"] == "passed"
sha = lambda p: hashlib.file_digest(open(p, "rb"), "sha256").hexdigest()
native_types = {"ntfs": {"ntfs3", "ntfs"}, "hammer2": {"hammer2"}, "ufs2": {"fuse.ufs"}}
if args.filesystem == "ufs2":
    assert sha("/usr/local/bin/fuse-ufs") == args.ufs2_driver_sha256
for name, wanted in package["products"].items():
    path = prefix / "bin" / name
    assert sha(path) == wanted
    for ancestor in (path, *path.parents):
        st = ancestor.lstat()
        assert st.st_uid == 0 and not stat.S_ISLNK(st.st_mode) and not st.st_mode & 0o022


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


h = load("payload", source / "scripts/test-filesystem-cli.py")
ns_path = source / "scripts/test-mounted-namespace.py"
ns = load("namespace", ns_path)
assert sha(ns_path) == "9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6"
payload = h.load_payload(Path.home() / ".cache/lurker/native-fresh-20261127-debian/payload")
report = {"status": "running", "product_commit": package["product_commit"],
          "harness_commit": os.environ["LURKER_TEST_SOURCE_COMMIT"],
          "controller_sha256": sha(__file__), "namespace_sha256": sha(ns_path),
          "namespace_commit": "0071bd80c7e9d45e37a163630836b78f6a0d8cf9",
          "products": package["products"], "uid": os.getuid(), "euid": os.geteuid(),
          "gid": os.getgid(), "egid": os.getegid(), "pid": os.getpid(),
          "kernel": os.uname().release,
          "boot_id": Path("/proc/sys/kernel/random/boot_id").read_text().strip(),
          "filesystem": args.filesystem, "cases": [], "commands": [],
          "payload_sha256": {n: hashlib.sha256(v).hexdigest() for n, v in payload.items()},
          "started": time.time()}


def save():
    h.atomic_json(root / "result.json", report)


def run(command, label, data=None, timeout=240):
    assert min(shutil.disk_usage(p).free for p in ("/", root)) >= 2 * 1024**3
    log = root / (f'{len(report["commands"]):03d}-' + label)
    row = {"argv": list(map(str, command)), "stdout": str(log) + ".stdout",
           "stderr": str(log) + ".stderr", "remaining": True}
    report["commands"].append(row)
    env = dict(os.environ)
    for name in list(env):
        if name.startswith(("LD_", "LURKER_")) or name in (
                "JAVA_TOOL_OPTIONS", "JDK_JAVA_OPTIONS", "_JAVA_OPTIONS", "CLASSPATH"):
            del env[name]
    env.update(PATH="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
               PYTHONDONTWRITEBYTECODE="1")
    with open(row["stdout"], "xb") as out, open(row["stderr"], "xb") as err:
        child = subprocess.Popen(command, stdin=subprocess.PIPE if data is not None else subprocess.DEVNULL,
                                 stdout=out, stderr=err, env=env)
        row["pid"] = child.pid
        save()
        try:
            child.communicate(data, timeout=timeout)
        except subprocess.TimeoutExpired:
            report["unknown_worker"] = dict(row)
            save()
            raise
    row.update(remaining=False, exit_code=child.returncode,
               stdout_sha256=sha(row["stdout"]), stderr_sha256=sha(row["stderr"]))
    save()
    assert child.returncode == 0, (label, Path(row["stderr"]).read_text()[-2000:])
    return Path(row["stdout"]).read_bytes()


def operation(row, action):
    mount, target = row["mountpoint"], row["source"]
    if row["frontend"] == "cli":
        command = [str(prefix / "bin/lurker"), action, "--color=never",
                   "--type", row["backend"] if action == "create" else "auto"]
        if action in ("create", "mount"):
            command += ["--key-file", row["keyfile"]]
        if action == "create":
            command += ["--cipher", "aes", "--filesystem", args.filesystem, target,
                        "0.5" if args.filesystem in ("hammer2", "ufs2") else "0.125"]
        elif action == "mount":
            command += [target, mount]
        else:
            command += [mount]
        run(command, action)
    else:
        body = {"action": action, "privilege_mode": "privileged",
                "volume_type": row["backend"] if action != "unmount" else "auto"}
        if action in ("create", "mount"):
            body.update(keyfile=row.get("keyfile"),
                        passphrase=Path(row["credential"]).read_text() if row.get("credential") else None)
        if action == "create":
            body.update(target=target, source_kind="directory" if row.get("directory") else "file",
                        force=False, size_gb=None if row.get("directory") else (
                            "0.5" if args.filesystem in ("hammer2", "ufs2") else "0.125"))
            if not row.get("directory"):
                body.update(cipher="aes", filesystem=args.filesystem)
        elif action == "mount":
            body.update(source=target, mountpoint=mount, tag=None)
        else:
            body.update(target=mount, tag=None)
        reply = json.loads(run([str(prefix / "bin/lurker-helper"), "run"], action,
                               json.dumps(body).encode()))
        assert reply["ok"], reply
        row.setdefault("helper_replies", []).append(reply)
    row.setdefault("operations", []).append({"action": action, "status": "passed"})
    save()


def native(row):
    m = Path(row["mountpoint"])
    rec = ns.mount_record(Path("/proc/self/mountinfo").read_text(), m)
    ns.validate_record(rec, rec["mount_id"], rec["source"], rec["fstype"])
    st = m.stat()
    proof = {"mount": rec, "uid": st.st_uid, "gid": st.st_gid, "mode": oct(st.st_mode & 0o777)}
    if not row.get("directory"):
        assert rec["fstype"] in native_types[args.filesystem]
        if args.filesystem in ("ntfs", "ufs2"):
            proof["blkid"] = run(["sudo", "-n", "/usr/sbin/blkid", "-p", "-o", "export", rec["source"]], "blkid").decode()
            assert ("TYPE=ntfs" if args.filesystem == "ntfs" else "TYPE=ufs") in proof["blkid"].splitlines()
            if args.filesystem == "ufs2":
                assert "VERSION=2" in proof["blkid"].splitlines()
                cfg = {"source": rec["source"], "mount": str(m), "sha256": args.ufs2_driver_sha256}
                code = '''import os,json,pathlib,hashlib
cfg=json.loads(CFG);rows=[]
for p in pathlib.Path('/proc').iterdir():
 if not p.name.isdecimal():continue
 try:
  exe=os.readlink(p/'exe');cmd=(p/'cmdline').read_bytes().replace(b'\\0',b' ').decode(errors='replace')
  if exe=='/usr/local/bin/fuse-ufs' and cfg['source'] in cmd and cfg['mount'] in cmd:
   with open(exe,'rb') as f:digest=hashlib.file_digest(f,'sha256').hexdigest()
   assert digest==cfg['sha256'];rows.append({'pid':int(p.name),'uid':p.stat().st_uid,'exe':exe,'sha256':digest,'birth':(p/'stat').read_text()})
 except (FileNotFoundError,PermissionError):continue
assert len(rows)==1;print(json.dumps(rows))
'''.replace("CFG", repr(json.dumps(cfg)))
                proof["actual_native_driver"] = json.loads(run(["sudo", "-n", "/usr/bin/python3", "-"], "ufs2-driver-identity", code.encode(), 30))
        else:
            # Debian libblkid has no HAMMER2 probe; inspect only the owned
            # mapper's eight-byte volume magic, as the native product does.
            magic = bytes.fromhex(run(["sudo", "-n", "/usr/bin/od", "-An", "-tx1", "-N8", rec["source"]], "hammer2-magic").decode())
            assert int.from_bytes(magic, "little") == 0x48414D3205172011 or int.from_bytes(magic, "big") == 0x48414D3205172011
            proof["volume_magic"] = magic.hex()
    else:
        assert rec["fstype"].startswith("fuse")
        proof["backing"] = h.linux_mount_record(Path("/proc/self/mountinfo").read_text(), Path(row["source"]))
        assert proof["backing"]["filesystem"] in native_types[args.filesystem]
        engine = prefix / "libexec/lurker/backends" / row["backend"]
        if row["backend"] == "cryptomator":
            engine = engine / "runtime/bin/java"
        matches = []
        for proc in Path("/proc").iterdir():
            if not proc.name.isdecimal():
                continue
            try:
                exe = os.readlink(proc / "exe")
                cmd = (proc / "cmdline").read_bytes().replace(b"\0", b" ").decode(errors="replace")
                if exe == str(engine.resolve()) and row["source"] in cmd and str(m) in cmd:
                    assert proc.stat().st_uid == 1300
                    matches.append({"pid": int(proc.name), "exe": exe, "sha256": sha(exe), "uid": 1300})
            except (FileNotFoundError, PermissionError):
                continue
        assert matches
        proof["actual_engines"] = matches
    row.setdefault("mount_proofs", []).append(proof)
    save()
    return proof


FOREIGN = r'''
import os,json,errno
from pathlib import Path
cfg=json.loads(CFG);m=Path(cfg['mount']);control=Path(cfg['control'])
assert os.getuid()==os.geteuid()==65534 and 1300 not in os.getgroups()
cap=next(x.split()[1] for x in open('/proc/self/status') if x.startswith('CapEff:'))
assert int(cap,16)==0
ancestors=[]
for p in reversed(m.parents):
 os.chdir(p);ancestors.append(str(p))
assert control.read_text()=='public traversal control\n'
def listing():
 with os.scandir(m) as entries:list(entries)
def reading():return (m/'owner-probe').read_bytes()
def writing():
 with (m/'owner-probe').open('ab') as f:f.write(b'foreign write');f.flush();os.fsync(f.fileno())
def creating():
 with (m/'foreign-probe').open('xb') as f:f.write(b'foreign create');f.flush();os.fsync(f.fileno())
results=[]
for name,fn in [('list',listing),('read',reading),('write',writing),('create',creating)]:
 try:fn();results.append({'operation':name,'status':'unexpected-success'})
 except OSError as e:results.append({'operation':name,'status':'denied' if e.errno in (1,13) else 'unexpected-error','errno':e.errno})
print(json.dumps({'uid':os.getuid(),'euid':os.geteuid(),'gid':os.getgid(),'egid':os.getegid(),'groups':os.getgroups(),'CapEff':cap,'ancestors_traversed':ancestors,'control_read':True,'operations':results}))
assert all(x['status']=='denied' for x in results)
'''


def privacy(row):
    proof = native(row)
    assert (proof["uid"], proof["gid"], proof["mode"]) == (1300, 1300, "0o700")
    m = Path(row["mountpoint"])
    probe = m / "owner-probe"
    def owner():
        list(m.iterdir())
        with probe.open("ab") as stream:
            stream.write(b"owner success\n")
            stream.flush()
            os.fsync(stream.fileno())
        return sha(probe)
    before = h.bounded_payload_call(owner, 30)
    cfg = {"mount": str(m), "control": str(public / "control")}
    foreign = json.loads(run(["sudo", "-n", "-u", "nobody", "/usr/bin/python3", "-"],
                             "foreign", FOREIGN.replace("CFG", repr(json.dumps(cfg))).encode(), 45))
    assert h.bounded_payload_call(lambda: sha(probe), 30) == before
    assert not (m / "foreign-probe").exists()
    after = h.bounded_payload_call(owner, 30)
    row.setdefault("privacy", []).append({"foreign": foreign, "owner_before_sha256": before,
                                          "owner_after_sha256": after, "owner_uid": os.geteuid()})
    save()


def namespace(row):
    rec = native(row)["mount"]
    receipt = root / (row["name"] + "-namespace.json")
    run([sys.executable, str(ns_path), row["mountpoint"], "--expect-mount-id", rec["mount_id"],
         "--expect-source", rec["source"], "--expect-fstype", rec["fstype"], "--expect-euid", "1300",
         "--receipt", str(receipt), "--protect-tree", "Lurker payload", "--timeout", "45"], "namespace", timeout=60)
    result = json.loads(receipt.read_text())
    row["namespace"] = result
    save()
    assert result["status"] == "passed" and result["worker_exited_zero"]
    assert len(result["actions"]) == 11 and result["protected_unchanged"]
    assert result["protected_before"] == result["protected_after"] and result["protected_before"]
    assert not result["test_directory_remaining"]


def fresh(name, backend, frontend="cli", directory=False, outer=None):
    d = root / name
    d.mkdir(mode=0o700)
    m = public / name
    m.mkdir(mode=0o700)
    row = {"name": name, "backend": backend, "frontend": frontend, "directory": directory,
           "source_kind": "directory" if directory else "file", "status": "running",
           "source": str(outer / name if directory else d / "vault.img"), "mountpoint": str(m)}
    if directory:
        password = "Namespace 密碼 9!" + secrets.token_urlsafe(20)
        (d / "private-credential").write_text(password)
        row["credential"] = str(d / "private-credential")
    else:
        key = d / "binary-key"
        key.write_bytes(b"\0\xff\n\r" + secrets.token_bytes(252))
        row["keyfile"] = str(key)
    report["cases"].append(row)
    save()
    operation(row, "create")
    expected = dict(payload)
    for phase in ("write", "append", "verify"):
        operation(row, "mount")
        native(row)
        result = h.bounded_payload_call(lambda: h.payload_phase(m, expected, phase,
                            args.filesystem, backend, Path(row["source"])), 45)
        row.setdefault("payload", []).append(result)
        if phase == "append":
            expected["page.txt"] += h.APPEND
            expected["second.txt"] = h.SECOND
        if args.filesystem == "ntfs" and not directory:
            privacy(row)
        if phase == "verify" and (directory or name == "native-luks"):
            namespace(row)
        operation(row, "unmount")
        assert not os.path.ismount(m)
    if "namespace" in row:
        operation(row, "mount")
        native(row)
        row["after_namespace_reopen"] = h.bounded_payload_call(lambda: {
            "payload": h.verify_payload(m, expected),
            "test_directory_absent": not Path(row["namespace"]["test_directory"]).exists()}, 45)
        assert row["after_namespace_reopen"]["test_directory_absent"]
        operation(row, "unmount")
    row.update(status="passed", mount_remaining=os.path.ismount(m))
    # Credentials remain only in private files, never in structured results/logs.
    row.pop("password", None)
    save()
    return row


try:
    (public / "control").write_text("public traversal control\n")
    (public / "control").chmod(0o644)
    run(["dpkg", "-V", "lurker"], "package-verify")
    if args.filesystem == "hammer2":
        assert os.uname().release == "7.3.4+deb13-cloud-amd64"
        assert sha("/lib/modules/7.3.4+deb13-cloud-amd64/extra/hammer2.ko") == "73ecf4e8f34870e3a6254256a0d6fd79a6c1b88ba64b8487df5190b4d18621ba"
    outer = fresh("native-luks", "luks")
    if args.filesystem == "ntfs":
        fresh("native-luks1", "luks1")
        fresh("native-veracrypt", "veracrypt")
        fresh("helper-luks", "luks", "helper")
    operation(outer, "mount")
    native(outer)
    backing = Path(outer["mountpoint"])
    for backend in ("gocryptfs", "cryfs", "cryptomator"):
        fresh("directory-" + backend, backend, "helper", True, backing)
    operation(outer, "unmount")
    assert not os.path.ismount(backing)
    report.update(status="passed", finished=time.time())
except BaseException as error:
    report.update(status="failed-preserved", error=repr(error), traceback=traceback.format_exc())
    if hasattr(error, "worker"):
        report["unknown_worker"] = error.worker
    for row in report["cases"]:
        row.pop("password", None)
    raise
finally:
    report["final_mountinfo"] = Path("/proc/self/mountinfo").read_text()
    save()
    print(json.dumps({"status": report["status"], "receipt": str(root / "result.json")}))
