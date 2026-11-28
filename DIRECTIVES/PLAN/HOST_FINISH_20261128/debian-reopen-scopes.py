"""Verify namespace absence and protected payloads after reopening both layers."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import traceback

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == "debian-core-01"
base = Path("/var/tmp/lurker-native-fresh-20261127-debian-storage/host-finish-20261128")
prior = json.loads((base / sys.argv[1] / "result.json").read_text())
assert prior["status"] == "passed"
prefix = Path("/usr/lib/lurker")
sha = lambda p: hashlib.file_digest(open(p, "rb"), "sha256").hexdigest()
assert all(sha(prefix / "bin" / name) == value for name, value in prior["products"].items())
root = base / (sys.argv[1] + "-reopen")
root.mkdir(mode=0o700)
source = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("payload", source / "scripts/test-filesystem-cli.py")
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)
expected = h.load_payload(Path.home() / ".cache/lurker/native-fresh-20261127-debian/payload")
expected["page.txt"] += h.APPEND
expected["second.txt"] = h.SECOND
report = {"status": "running", "product_commit": prior["product_commit"],
          "harness_commit": os.environ["LURKER_TEST_SOURCE_COMMIT"], "uid": os.getuid(),
          "euid": os.geteuid(), "cases": [], "commands": []}


def save():
    h.atomic_json(root / "result.json", report)


def operation(row, action):
    if row["directory"]:
        body = {"action": action, "volume_type": row["backend"], "privilege_mode": "privileged"}
        if action == "mount":
            body.update(source=row["source"], mountpoint=row["mountpoint"],
                        passphrase=Path(row["credential"]).read_text(), keyfile=None)
        else:
            body.update(target=row["mountpoint"])
        command = [str(prefix / "bin/lurker-helper"), "run"]
        data = json.dumps(body).encode()
    else:
        command = [str(prefix / "bin/lurker"), action, "--type", "auto", "--color=never"]
        command += ["--key-file", row["keyfile"], row["source"], row["mountpoint"]] if action == "mount" else [row["mountpoint"]]
        data = None
    label = str(len(report["commands"])) + "-" + action
    out, err = root / (label + ".stdout"), root / (label + ".stderr")
    with out.open("xb") as a, err.open("xb") as b:
        result = subprocess.run(command, input=data, stdout=a, stderr=b, timeout=180)
    report["commands"].append({"argv": command, "exit": result.returncode,
                               "stdout": str(out), "stderr": str(err)})
    save()
    assert result.returncode == 0, err.read_text()
    if data is not None:
        assert json.loads(out.read_bytes())["ok"]


def verify(row):
    m = Path(row["mountpoint"])
    rec = h.linux_mount_record(Path("/proc/self/mountinfo").read_text(), m)
    assert rec["mountpoint"] == str(m) and "rw" in rec["options"] and "rw" in rec["superblock_options"]
    if row["directory"]:
        assert rec["filesystem"].startswith("fuse")
        backing = h.linux_mount_record(Path("/proc/self/mountinfo").read_text(), Path(row["source"]))
        native_types = {"ntfs": {"ntfs3", "ntfs"}, "hammer2": {"hammer2"}, "ufs2": {"fuse.ufs"}}
        assert backing["filesystem"] in native_types[prior["filesystem"]]
    hashes = h.bounded_payload_call(lambda: h.verify_payload(m, expected), 45)
    assert not Path(row["namespace"]["test_directory"]).exists()
    report["cases"].append({"name": row["name"], "native": rec, "payload_sha256": hashes,
                            "namespace_absent": True, "uid": os.geteuid(), "status": "passed"})
    save()


try:
    outer = next(row for row in prior["cases"] if row["name"] == "native-luks")
    assert all(not os.path.ismount(row["mountpoint"]) for row in prior["cases"])
    operation(outer, "mount")
    verify(outer)
    for row in prior["cases"]:
        if row["directory"]:
            operation(row, "mount")
            verify(row)
            operation(row, "unmount")
            assert not os.path.ismount(row["mountpoint"])
    operation(outer, "unmount")
    assert not os.path.ismount(outer["mountpoint"])
    report.update(status="passed", normal_closes=True)
except BaseException as error:
    report.update(status="failed-preserved", error=repr(error), traceback=traceback.format_exc())
    raise
finally:
    save()
    print(json.dumps({"status": report["status"], "receipt": str(root / "result.json")}))
