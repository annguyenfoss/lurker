#!/usr/bin/env python3
"""Install exact external native prerequisites using trusted OS install only.

Creates a new versioned administrator-controlled prefix; existing tools and
sessions remain intact. No private executable is run under sudo.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


def sha(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--driver-build", required=True, type=Path)
args = parser.parse_args()
assert sys.platform == "darwin" and os.getuid() == os.geteuid() == 501
job = Path(os.environ["LURKER_TEST_JOB_DIR"])
commit = os.environ["LURKER_TEST_SOURCE_COMMIT"]
assert len(commit) == 40 and all(c in "0123456789abcdef" for c in commit)
parent = Path("/usr/local/libexec/lurker-filesystems")
for path in [parent, *parent.parents]:
    st = path.lstat()
    assert st.st_uid == 0 and not st.st_mode & 0o022 and not path.is_symlink()
prefix = parent / ("host-finish-20261128-" + commit[:12])
assert not prefix.exists()
build = json.loads((args.driver_build / "build-manifest.json").read_text())
assert build["archive"]["sha256"] == "393adeda69a338c8085c68c5178337c27f67c6ba99d0f8db454be0b3827314cd"
driver = args.driver_build / "lklfuse-macfuse"
assert sha(driver) == build["binary"]["sha256"]
tools = Path.home() / ".cache/lurker/host-finish-20261128/formatters"
inputs = {"lklfuse-macfuse": (driver, sha(driver)),
          "mkfs.xfs": (tools / "mkfs.xfs", "97029ffb6de7e8488b5fe187d909f0ef46d9707a26ab6f79968da01c87cf6552"),
          "mkntfs": (tools / "mkntfs", "d2517b3860a9bff04580abd90ed2f477f048d1f030db3af8d4c2d234c8a63a5c"),
          "ntfs2btrfs": (tools / "ntfs2btrfs", "43488e5c8f10933bcd6c868f5a5cff78625a91c046768709df6aad41fe17a44a")}
record = {"source_commit": commit, "prefix": str(prefix), "commands": [], "files": {}}


def run(argv, expected=0):
    argv = list(map(str, argv))
    p = subprocess.run(argv, capture_output=True, text=True, timeout=45)
    record["commands"].append({"argv": argv, "exit": p.returncode, "stdout": p.stdout, "stderr": p.stderr})
    (job / "installed-guardian.json").write_text(json.dumps(record, indent=2) + "\n")
    assert expected is None or p.returncode == expected, p.stderr
    return p


run(["/usr/bin/sudo", "-n", "/usr/bin/install", "-d", "-o", "root", "-g", "wheel", "-m", "0755", prefix])
for name, (source, digest) in inputs.items():
    assert sha(source) == digest
    destination = prefix / name
    run(["/usr/bin/sudo", "-n", "/usr/bin/install", "-o", "root", "-g", "wheel", "-m", "0555", source, destination])
    st = destination.lstat()
    assert st.st_uid == 0 and st.st_nlink == 1 and not st.st_mode & 0o022 and sha(destination) == digest
    record["files"][name] = digest
run(["/usr/bin/sudo", "-n", "/usr/bin/install", "-o", "root", "-g", "wheel", "-m", "0444",
     args.driver_build / "build-manifest.json", prefix / "build-manifest.json"])
capabilities = json.loads(run([prefix / "lklfuse-macfuse", "--lurker-capabilities"]).stdout)
assert capabilities["macos_guardian_protocol"] == 2 and capabilities["caller_protocol"] == 1
# Root-owned executable beneath a user-owned parent must still refuse startup.
unsafe = Path(tempfile.mkdtemp(prefix="lgs-unsafe-", dir="/private/tmp"))
for child in ["point", "session"]:
    (unsafe / child).mkdir(mode=0o700)
with (unsafe / "source").open("xb") as stream:
    stream.truncate(4096)
(unsafe / "source").chmod(0o600)
run(["/usr/bin/sudo", "-n", "/usr/bin/install", "-o", "root", "-g", "wheel", "-m", "0555",
     driver, unsafe / "driver"])
run([unsafe / "driver", "--guardian-v2", unsafe / "source", unsafe / "point", "xfs", unsafe / "session"], expected=77)
assert not os.path.ismount(unsafe / "point") and not (unsafe / "session/s").exists()
record.update(status="installed-exact-prerequisites", unsafe_prefix_refused=str(unsafe))
(job / "installed-guardian.json").write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps({"status": record["status"], "prefix": str(prefix), "driver_sha256": sha(prefix / "lklfuse-macfuse")}))
