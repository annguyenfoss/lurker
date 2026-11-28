#!/usr/bin/env python3
"""Build an unmodified pinned upstream control without touching failed originals."""
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import tarfile

assert os.uname().nodename == 'fedora-core-01' and os.getuid() == os.geteuid() == 1300
pin = 'ee5c4a447da98220a11edb69a225d51379afc4fb'
base = Path.home() / '.cache/lurker/host-finish-20261128-fedora'
source = base / 'ufs2-upstream-source-v3'
source.mkdir(mode=0o700)
old = Path.home() / '.cache/lurker/native-fresh-20261127/drivers/fuse-ufs'
archive = subprocess.check_output(['git', '-C', str(old), 'archive', pin], timeout=30)
with tarfile.open(fileobj=io.BytesIO(archive)) as tree:
    # Upstream's two README links are unnecessary for a build; preserve their
    # identities in the archive, but extract only ordinary files/directories.
    for item in tree.getmembers():
        if item.isfile() or item.isdir():
            tree.extract(item, source, filter='data')
manifest = {str(p.relative_to(source)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in source.rglob('*') if p.is_file()}
for name in manifest:
    # Archive mtimes predate warm Cargo fingerprints. Force Cargo to inspect
    # the actual unmodified inputs rather than reusing the installed driver.
    os.utime(source / name, None)
(base / 'ufs2-upstream-source-v3.json').write_text(json.dumps(dict(
    pin=pin, archive_sha256=hashlib.sha256(archive).hexdigest(), files=manifest), indent=2) + '\n')
target = Path.home() / '.cache/lurker/filesystem-round/fuse-ufs-target'
assert target.is_dir()
(source / 'target').symlink_to(target, target_is_directory=True)
env = dict(os.environ, CARGO_BUILD_JOBS='1', CARGO_NET_OFFLINE='true', CARGO_TARGET_DIR=str(target))
subprocess.run(['make', 'FUSE_UFS_FLAGS=-p fuse-ufs --ignore-rust-version --no-default-features -F Linux --locked --offline'],
               cwd=source, env=env, check=True, timeout=600)
binary = source / 'fuse-ufs-bin'
result = dict(status='built-unmodified-upstream', pin=pin, source=str(source), binary=str(binary),
              binary_sha256=hashlib.sha256(binary.read_bytes()).hexdigest(), workers=1,
              command='make FUSE_UFS_FLAGS=-p fuse-ufs --ignore-rust-version --no-default-features -F Linux --locked --offline')
(base / 'ufs2-upstream-build-v3.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result))
