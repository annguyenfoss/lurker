#!/usr/bin/env python3
"""Finish the owned Btrfs signal control after its overly strict harness check.

Preserves the original failure; only its already-assigned normal native unmount
and negative wait/custody checks run. No new signal, forced unmount or release.
"""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import subprocess
import time

assert os.getuid() == os.geteuid() == 501
root = Path("/private/tmp/lgp-btrfs-es7y18cl")
old = json.loads((root / "result.json").read_text())
assert old["status"] == "failed-retained" and old["error"] == "AssertionError()"
cycle = old["cycles"][0]
assert cycle["signal"] == "SIGTERM after actual native PID/birth/UID revalidation"
driver = Path("/usr/local/libexec/lurker-filesystems/host-finish-20261128-a0c2b7e5e5e8/lklfuse-macfuse")
assert hashlib.file_digest(driver.open("rb"), "sha256").hexdigest() == old["driver_sha256"]
source, point = root / "source.img", root / "mount"
record = {"original_failure": str(root / "result.json"), "scope": __doc__, "commands": []}
receipt = root / "signal-control-continuation.json"


def run(argv):
    argv = list(map(str, argv))
    p = subprocess.run(argv, capture_output=True, timeout=15)
    record["commands"].append({"argv": argv, "exit": p.returncode, "stdout_hex": p.stdout.hex(), "stderr": p.stderr.decode(errors="replace")})
    receipt.write_text(json.dumps(record, indent=2) + "\n")
    return p


def query(action="query"):
    p = run([driver, "--guardian-rpc-v2", cycle["session"], action])
    assert p.returncode == 0 and len(p.stdout) == 512
    b = p.stdout
    n = lambda offset, length: int.from_bytes(b[offset:offset + length], "big")
    assert n(112, 8) == cycle["service_pid"]
    identity = source.stat()
    assert [n(176, 8), n(184, 8), n(192, 8)] == [identity.st_dev, identity.st_ino, identity.st_size]
    assert [n(216 + 8 * i, 8) for i in range(4)] == cycle["replies"][-1]["native_id"]
    assert n(136, 8) == cycle["replies"][-1]["worker_pid"]
    assert [n(144, 8), n(152, 8)] == cycle["replies"][-1]["worker_birth"]
    return {"state": n(12, 2), "error": n(300, 4), "wait_kind": n(280, 4), "wait_value": n(284, 4),
            "guardian_birth": [n(120, 8), n(128, 8)]}


assert run(["/usr/sbin/sysctl", "-n", "kern.boottime"]).stdout.decode() == old["boot"]
before = query()
assert before["state"] == 5 and before["error"] == 5
assert point.is_mount()
assert run(["/sbin/umount", point]).returncode == 0
deadline = time.monotonic() + 35
while True:
    failed = query("close")
    if failed["wait_kind"] == 1:
        assert failed["wait_value"] == 1 and failed["state"] == 5 and failed["error"] == 5
        break
    assert time.monotonic() < deadline
    time.sleep(0.1)
for action in ["query", "close", "query"]:
    assert query(action) == failed
assert run([driver, "--guardian-rpc-v2", cycle["session"], "retire"]).returncode != 0
assert query() == failed and not point.is_mount()
with source.open("r+b") as contender:
    try:
        fcntl.flock(contender, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        record["exclusive_source_custody_retained"] = True
    else:
        raise RuntimeError("failed guardian lost provider custody")
record.update(status="passed-native-signal-refusal-continuation-retained", live_failure=failed,
              owner="macos-host-finish-20261128-root", next_action="preserve failed source/status/logs; any explicit recovery must revalidate native boot/process birth, distinct from normal completion")
receipt.write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps({"status": record["status"], "receipt": str(receipt)}))
