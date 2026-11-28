#!/usr/bin/env python3
"""Use the reviewed payload harness with independent installed UFS2 proof."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess

source = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location('payload', source / 'scripts/test-filesystem-cli.py')
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)
original = h.payload_phase
base = Path.home() / '.cache/lurker/host-finish-20261128-fedora'
installed = json.loads((base / 'ufs2-install.json').read_text())


def identified(mountpoint, expected, phase, filesystem=None, backend=None, source=None):
    value = original(mountpoint, expected, phase, filesystem, backend, source)
    native = value.get(phase + '_backing_mount', value[phase + '_mount'])
    assert native['filesystem'] == 'fuse.ufs'
    mapped = native['source']
    assert mapped.startswith('/dev/mapper/lurker_')
    block = subprocess.check_output(['sudo', '-n', '/usr/sbin/blkid', '-p', '-o', 'export', mapped], text=True, timeout=15)
    assert 'TYPE=ufs' in block.splitlines() and 'VERSION=2' in block.splitlines()
    processes = subprocess.check_output(['sudo', '-n', '/usr/bin/pgrep', '-a', '-x', 'fuse-ufs'], text=True, timeout=15)
    matches = [line for line in processes.splitlines() if mapped in line and str(mountpoint) in line]
    assert len(matches) == 1
    pid = matches[0].split()[0]
    exe = subprocess.check_output(['sudo', '-n', '/usr/bin/readlink', '/proc/' + pid + '/exe'], text=True, timeout=15).strip()
    assert exe == '/usr/local/bin/fuse-ufs'
    with Path(exe).open('rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    assert digest == installed['sha256']
    value[phase + '_ufs2_proof'] = dict(blkid=block, daemon=matches[0], executable=exe,
                                       sha256=digest, birth=Path('/proc/' + pid + '/stat').read_text())
    return value


h.payload_phase = identified
raise SystemExit(h.main())
