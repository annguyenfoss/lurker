#!/usr/bin/env python3
"""Targeted native encrypted lifecycle, namespace, refusal and recovery controls.

Uses the existing terminal/payload and mounted namespace workloads. Never
forces a mount away; failed custody remains named in its private receipt.
"""
import argparse
import fcntl
import importlib.util
import json
import os
from pathlib import Path
import secrets
import subprocess
import sys
import tempfile
import types

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--binary", type=Path, required=True)
parser.add_argument("--filesystem", choices=["xfs", "btrfs"], required=True)
parser.add_argument("--payload-dir", type=Path, required=True)
parser.add_argument("--legacy-helper", type=Path, required=True)
args = parser.parse_args()
assert sys.platform == "darwin" and os.getuid() == os.geteuid() == 501
os.umask(0o077)
tree = Path(__file__).resolve().parents[2]


def module(name, file):
    spec = importlib.util.spec_from_file_location(name, tree / "scripts" / file)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


common = module("payload", "test-filesystem-cli.py")
namespace = module("namespace", "test-mounted-namespace.py")
root = Path(tempfile.mkdtemp(prefix="lurker-native-product-", dir="/private/tmp"))
point, other, source = root / "mount", root / "other", root / "encrypted.hc"
point.mkdir(mode=0o700)
other.mkdir(mode=0o700)
password = "Lurker9!" + secrets.token_urlsafe(24)
expected = common.load_payload(args.payload_dir)
result = {"status": "running", "harness_source_commit": os.environ["LURKER_TEST_SOURCE_COMMIT"],
          "product_source_commit": os.environ.get("LURKER_PRODUCT_SOURCE_COMMIT", os.environ["LURKER_TEST_SOURCE_COMMIT"]),
          "filesystem": args.filesystem, "binary": str(args.binary), "binary_sha256": common.file_hash(args.binary),
          "fixture": str(root), "source": str(source), "mountpoint": str(point), "cases": []}
receipt = root / "result.json"


def save():
    common.atomic_json(receipt, result)


def cli(action, operands, success=True, secret=password):
    argv = [str(args.binary), action, "--type", "auto" if action != "create" else "veracrypt", "--color=never", *map(str, operands)]
    log = root / f"command-{len(result['cases'])}-{action}.log"
    status = common.terminal(argv, secret, 240, log)
    result["cases"].append({"argv": argv, "log": str(log), **status})
    save()
    assert not status["timed_out"] and (status["exit_code"] == 0) == success, str(log)
    return status


def record():
    rows = []
    for path in Path("/private/tmp/lurker-macos-filesystems-501").glob("session-*/session.json"):
        row = json.loads(path.read_text())
        if Path(row["source"]) == source:
            rows.append((path, row))
    assert len(rows) == 1
    path, row = rows[0]
    assert row["kind"] == {"xfs": "NativeGuardianXfs", "btrfs": "NativeGuardianBtrfs"}[args.filesystem]
    assert not row["apple"] and row["native_device"] is None
    return path, row


def query():
    path, row = record()
    p = subprocess.run([row["guardian"]["driver"], "--guardian-rpc-v2", str(path.parent), "query"],
                       capture_output=True, timeout=10)
    assert p.returncode == 0 and len(p.stdout) == 512
    frame = p.stdout
    value = {"state": int.from_bytes(frame[12:14], "big"),
             "error": int.from_bytes(frame[300:304], "big"),
             "pid": int.from_bytes(frame[112:120], "big"),
             "birth": [int.from_bytes(frame[n:n + 8], "big") for n in (120, 128)],
             "source": [int.from_bytes(frame[n:n + 8], "big") for n in (176, 184, 192)],
             "native_id": [int.from_bytes(frame[n:n + 8], "big") for n in (216, 224, 232, 240)]}
    assert value["state"] == 2 and value["error"] == 0
    with Path(row["image"]).open("r+b") as contender:
        st = os.fstat(contender.fileno())
        assert [st.st_dev, st.st_ino, st.st_size] == value["source"]
        assert st.st_uid == 501 and st.st_nlink == 1 and st.st_mode & 0o077 == 0
        try:
            fcntl.flock(contender, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            value["actual_veracrypt_provider_exclusive_custody"] = True
        else:
            raise RuntimeError("encrypted regular-file provider lacks exclusive guardian custody")
    result.setdefault("live_queries", []).append(value)
    save()
    return row


def native_mount():
    p = subprocess.run(["/sbin/mount"], capture_output=True, text=True, timeout=10)
    assert p.returncode == 0
    rows = [line for line in p.stdout.splitlines() if " on " + str(point) + " (" in line]
    assert len(rows) == 1 and rows[0].startswith("native-lkl-" + args.filesystem + " on ")
    assert " (macfuse," in rows[0] and "read-only" not in rows[0]
    return rows[0]


try:
    save()
    size = "2.1" if args.filesystem == "btrfs" else "0.75"
    cli("create", ["--filesystem", args.filesystem, source, size])
    cli("create", ["--filesystem", args.filesystem, source, size], success=False)
    cli("mount", [source, point], success=False, secret="Incorrect9!" + secrets.token_urlsafe(24))
    assert not os.path.ismount(point)
    for phase in ("write", "append", "verify", "extra-reopen"):
        cli("mount", [source, point])
        row = query()
        result.setdefault("mounts", []).append(native_mount())
        assert point.stat().st_uid == 501 and point.stat().st_mode & 0o777 == 0o700
        result.update(common.bounded_payload_call(
            lambda: common.payload_phase(point, expected, "verify" if phase == "extra-reopen" else phase), 60))
        if phase == "append":
            expected["page.txt"] += common.APPEND
            expected["second.txt"] = common.SECOND
        if phase == "write":
            initial_mount = native_mount()

            class NativeNamespace(namespace.MountedNamespace):
                def guard(self):
                    assert native_mount() == initial_mount and os.geteuid() == 501
                    assert namespace.identity(self.fd) == self.initial
                    st = self.path.stat()
                    assert (st.st_dev, st.st_ino) == (self.initial["device"], self.initial["inode"])
                    return {"native_mount": initial_mount, "held_root": self.initial}

            ns_receipt = root / "namespace.json"

            def workload():
                value = {"status": "running", "actions": []}
                probe = NativeNamespace(types.SimpleNamespace(mountpoint=point, expect_euid=501,
                    receipt=ns_receipt, protect_tree=["Lurker payload"]), value)
                try:
                    probe.run()
                finally:
                    os.close(probe.fd)
                namespace.save(ns_receipt, value)
                return value

            result["namespace"] = common.bounded_payload_call(workload, 60)
            cli("mount", [source, other], success=False)
            alias = root / "encrypted-alias.hc"
            os.link(source, alias)
            try:
                cli("mount", [alias, other], success=False)
            finally:
                alias.unlink()
            assert not os.path.ismount(other)
            # Searchable real ancestors; the fresh product root itself remains
            # 0700. This proves root admission privacy, not selective file ACLs.
            root.chmod(0o755)
            assert all(path.stat().st_mode & 0o001 for path in root.parents)
            visible = root / "foreign-positive-control"
            visible.write_text("Searchable ancestry positive control\n")
            visible.chmod(0o644)
            positive = subprocess.run(["/usr/bin/sudo", "-n", "-u", "nobody", "/bin/cat", str(visible)],
                capture_output=True, text=True, timeout=15, cwd="/")
            assert positive.returncode == 0 and positive.stdout == visible.read_text()
            p = subprocess.run(["/usr/bin/sudo", "-n", "-u", "nobody", "/usr/bin/env", "-i",
                "PATH=/usr/bin:/bin:/usr/sbin:/sbin", "/bin/sh", "-c",
                'cd /; /usr/bin/id; exec /bin/ls "$1"', "foreign-root-probe", str(point)],
                capture_output=True, text=True, timeout=15, cwd="/")
            result["foreign_root_admission"] = {"exit": p.returncode, "stdout": p.stdout, "stderr": p.stderr,
                "searchable_ancestors": True, "foreign_ancestor_positive_control": True,
                "scope": "macFUSE mount admission; selective inner-file permission denial is not inferred",
                "root_mode_unchanged": oct(point.stat().st_mode & 0o777)}
            assert p.returncode != 0 and "uid=4294967294(nobody)" in p.stdout
            assert "Permission denied" in p.stderr or "No such file or directory" in p.stderr
            # Real old helper must reject the unknown native Session kind.
            p = subprocess.run([str(args.legacy_helper), "run"], input=json.dumps({"action": "unmount",
                "target": str(source), "tag": None, "volume_type": "auto"}).encode(), capture_output=True, timeout=30)
            legacy = json.loads(p.stdout)
            assert legacy["ok"] is False and "NativeGuardian" in legacy["error"]
            result["legacy_helper_refusal"] = legacy
            query()
            consumer = subprocess.Popen(["/bin/sleep", "600"], cwd=point,
                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            try:
                cli("unmount", [source], success=False)
                assert os.path.ismount(point)
                query()
                common.bounded_payload_call(lambda: common.verify_payload(point, expected), 30)
            finally:
                consumer.terminate()
                assert consumer.wait(timeout=10) == -15
            result["busy_close_refusal_recovery"] = "consumer actually exited; provider still live and all payload bytes intact"
            path, original = record()
            changed = json.loads(json.dumps(original))
            changed["guardian"]["sha256"] = "0" * 64
            common.atomic_json(path, changed)
            try:
                cli("unmount", [source], success=False)
                assert os.path.ismount(point)
            finally:
                common.atomic_json(path, original)
            query()
            result["component_identity_refusal_recovery"] = "invalid component digest refused; exact original owned record restored before normal close"
        if phase != "write":
            assert not Path(result["namespace"]["test_directory"]).exists()
        if phase == "write":
            # This alias was installed solely for this owned qualification.
            # Existing close must use its recorded versioned component even
            # when new-session discovery is temporarily unavailable.
            alias = Path("/usr/local/libexec/lurker-filesystems/native-guardian-v2")
            held = alias.with_name("native-guardian-v2.host-finish-held-" + str(os.getpid()))
            assert alias.is_symlink() and alias.lstat().st_uid == 0 and not held.exists()
            assert alias.resolve(strict=True) == Path(row["guardian"]["driver"]).parent
            result["prerequisite_alias_hold"] = {"alias": str(alias), "held": str(held), "target": os.readlink(alias)}
            save()

            def move(old, new):
                p = subprocess.run(["/usr/bin/sudo", "-n", "/bin/mv", str(old), str(new)], capture_output=True, timeout=15)
                result.setdefault("prerequisite_commands", []).append({"old": str(old), "new": str(new), "exit": p.returncode})
                save()
                assert p.returncode == 0

            move(alias, held)
            try:
                rejected = root / "missing-prerequisite-must-not-exist.hc"
                status = cli("create", ["--filesystem", args.filesystem, rejected, size], success=False)
                assert status["prompts"] == 0 and not rejected.exists()
                query()
                cli("unmount", [source])
                result["missing_prerequisite_refusal_and_recorded_component_close"] = "passed"
            finally:
                move(held, alias)
                assert alias.resolve(strict=True) == Path(row["guardian"]["driver"]).parent
                result["prerequisite_alias_restored"] = True
                save()
        else:
            cli("unmount", [source])
        assert not os.path.ismount(point) and not Path(row["image"]).exists()
        assert not Path("/private/tmp/lurker-macos-filesystems-501").joinpath(
            "session-" + str(source.stat().st_dev) + "-" + str(source.stat().st_ino)).exists()
    result["status"] = "passed-native-encrypted-product-controls"
except Exception as error:
    result.update(status="failed-retained", error=repr(error))
finally:
    result["mount_remaining"] = os.path.ismount(point)
    save()
print(json.dumps({"status": result["status"], "receipt": str(receipt), "mount_remaining": result["mount_remaining"]}))
sys.exit(0 if result["status"].startswith("passed-") else 1)
