#!/usr/bin/env python3
"""Normally close only the identified ext4-02 fixture after a harness assertion."""
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys

sys.path.insert(0, str(Path.cwd() / 'scripts'))
import native_mount_snapshot as native

job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
output = Path('/srv/lurker-fresh-20261127/host-finish-20261128-cryptomator-backing-ext4-02')
old = json.loads((output / 'result.json').read_text())
assert old['status'] == 'failed-retained' and old['error'] == 'AssertionError()'
assert old['commands'][-1]['name'] == 'native-ext4' and old['commands'][-1]['exit'] == 0
binary = Path(old['prefix']) / 'bin/lurker'
for p in (binary, *binary.parents):
    m = p.lstat()
    assert m.st_uid == 0 and not m.st_mode & 0o022 and not stat.S_ISLNK(m.st_mode)
with binary.open('rb') as stream:
    assert hashlib.file_digest(stream, 'sha256').hexdigest() == old['installed_sha256']['lurker']
value = native.snapshot(job / 'mount-snapshot')
actual = native.mount_record(value, Path(old['outer_mount']))
assert actual == old['backing_mount']
assert old.get('inner_harness_pid') is None
argv = ['/usr/local/bin/sudo', '-n', str(binary), 'unmount', '--type', 'geli',
        '--color=never', old['outer_mount']]
result = subprocess.run(argv, capture_output=True, timeout=90)
(output / 'normal-recovery.stdout').write_bytes(result.stdout)
(output / 'normal-recovery.stderr').write_bytes(result.stderr)
record = dict(source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'], argv=argv,
              verified_mount=actual, exit=result.returncode,
              qualification='Ordinary product close after harness-only assertion; not a backing qualification pass')
(output / 'normal-recovery.json').write_text(json.dumps(record, indent=2) + '\n')
assert result.returncode == 0
remaining = subprocess.run(['/usr/local/bin/sudo', '-n', '/sbin/mdconfig', '-lv'],
                           check=True, capture_output=True, timeout=10)
assert not remaining.stdout.strip()
print(json.dumps({'status': 'normally-closed', 'receipt': str(output / 'normal-recovery.json')}))
