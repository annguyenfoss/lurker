#!/usr/bin/env python3
"""Close the process-identity evidence gap using four existing NTFS fixtures."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

assert os.uname().nodename == 'fedora-core-01' and os.getuid() == os.geteuid() == 1300
base = Path.home() / '.cache/lurker/host-finish-20261128-fedora'
old = json.loads((base / 'ntfs-first4/result.json').read_text())
installed = json.loads((base / 'installed.json').read_text())
assert old['status'] == installed['status'] == 'passed' and len(old['cases']) == 4
prefix = Path(installed['prefix'])


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


for name, digest in installed['binaries'].items():
    path = prefix / 'bin' / name
    assert sha(path) == digest
    for component in (path, *path.parents):
        info = component.stat()
        assert info.st_uid == 0 and not info.st_mode & 0o022
assert not any(' - ntfs3 ' in line or '/dev/mapper/lurker_' in line
               for line in Path('/proc/self/mountinfo').read_text().splitlines())
source = Path.cwd()
harness = source / 'scripts/test-filesystem-cli.py'
rows = []
for row in old['cases']:
    assert row['status'] == 'passed' and not row['mount_remaining']
    assert Path(row['source']).is_file() and sha(row['keyfile']) == row['keyfile_sha256']
    rows.append({**{key: row[key] for key in ('name', 'backend', 'filesystem', 'frontend',
                                             'source', 'keyfile', 'keyfile_sha256')},
                 'expected_payload_sha256': row['verify_sha256']})
plan = dict(identity_supplement=True, source_base=installed['source_commit'],
            product_source_commit=installed['source_commit'],
            source_file_sha256=sha(source / 'crates/lurker-core/src/linux_workflow.rs'),
            binaries=installed['binaries'], prefix=str(prefix),
            runtime_root=str(base / 'ntfs-identity-supplement-1'),
            plaintext_parent='/tmp/lurker-fedora-ntfs-identity-supplement-1',
            harness=str(harness), harness_sha256=sha(harness),
            payload=str(Path.home() / '.cache/lurker/native-fresh-20261127/payload'),
            retained_fixtures=rows, original_receipt_sha256=sha(base / 'ntfs-first4/result.json'))
plan_file = base / 'ntfs-identity-supplement-plan-1.json'
assert not plan_file.exists()
plan_file.write_text(json.dumps(plan, indent=2) + '\n')
subprocess.run([sys.executable, str(source / 'DIRECTIVES/PLAN/HOST_FINISH_20261128/fedora-ntfs-permissions.py'),
                str(plan_file)], check=True, timeout=1200)
receipt = Path(plan['runtime_root']) / 'result.json'
result = json.loads(receipt.read_text())
assert result['status'] == 'passed' and len(result['cases']) == 4
denials = 0
for row in result['cases']:
    assert row['status'] == 'passed' and not row['mount_remaining'] and len(row['privacy_phases']) == 2
    for phase in row['privacy_phases']:
        foreign = phase['foreign']
        assert foreign['actual_uid'] == foreign['effective_uid'] == foreign['actual_gid'] == foreign['effective_gid'] == 65534
        assert int(foreign['cap_effective'].split()[1], 16) == 0
        assert foreign['public_control_read'] and all(a['traversed'] for a in foreign['ancestors'])
        assert len(foreign['operations']) == 4 and all(op['result'] == 'denied' for op in foreign['operations'])
        for side in ('owner_before', 'owner_after'):
            who = phase[side]['process_identity']
            assert who['uid'] == who['euid'] == who['gid'] == who['egid'] == 1300
            assert int(who['cap_effective'].split()[1], 16) == 0
        denials += 4
assert denials == 32 and sha(base / 'ntfs-first4/result.json') == plan['original_receipt_sha256']
print(json.dumps(dict(status='passed', receipt=str(receipt), cases=4, foreign_denials=denials,
                      owner_processes=16, foreign_processes=8,
                      harness_source=os.environ['LURKER_TEST_SOURCE_COMMIT'],
                      product_source=installed['source_commit'])))
