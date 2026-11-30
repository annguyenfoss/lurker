#!/usr/bin/env python3
"""Compile and prove the positive snapshot against held native descriptors."""
import json
import os
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path.cwd() / 'scripts'))
import native_mount_snapshot as native

job = Path(os.environ['LURKER_TEST_JOB_DIR'])
binary = job / 'mount-snapshot'
subprocess.run(['cc', '-std=c11', '-Wall', '-Wextra', '-Werror', '-O2',
                'scripts/host-finish/freebsd/mount-snapshot.c', '-o', str(binary)],
               check=True, timeout=60)
observations = []
for path in (Path('/'), Path('/tmp'), Path.cwd()):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        value = native.snapshot(binary, fd)
        row = native.mount_record(value, Path(value['held']['mountpoint']))
        native.validate_held(value, row)
        containing = native.mount_record(value, path, exact=False)
        assert containing['mount_id'] == row['mount_id']
        observations.append(dict(path=str(path), record=row))
    finally:
        os.close(fd)
(job / 'snapshot-controls.json').write_text(json.dumps(observations, indent=2) + '\n')
print(json.dumps({'status': 'passed', 'native_descriptor_cases': len(observations),
                  'receipt': str(job / 'snapshot-controls.json')}))
