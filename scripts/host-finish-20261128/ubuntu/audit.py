#!/usr/bin/env python3
"""Read-only acceptance/cleanup audit for the frozen Ubuntu NTFS candidate."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == 'ubuntu-core-01'
PRODUCT = '33b45aa2f7967027f245da9bbeb7e2b74498c06a'
WORK = Path.home() / '.cache/lurker/native-fresh-20261127-ubuntu/e927-build-storage'
OUT = WORK / 'host-finish-20261128' / PRODUCT
VALIDATION = OUT / 'validation'
report = {'status': 'running', 'source_commit': PRODUCT, 'harness_commit': os.environ['LURKER_TEST_SOURCE_COMMIT'],
          'boot_id': Path('/proc/sys/kernel/random/boot_id').read_text().strip(), 'receipts': {}}


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def load(name):
    path = VALIDATION / name / 'result.json'
    value = json.loads(path.read_text())
    report['receipts'][name] = {'path': str(path), 'sha256': sha(path), 'status': value['status']}
    return value


first = load('first-four')
assert first['status'] == 'passed' and len(first['cases']) == 4
foreign_denials = 0
for row in first['cases']:
    assert row['status'] == 'passed' and not row['mount_remaining'] and len(row['operations']) == 7
    assert row['verify_sha256'] == row['append_sha256'] and len(row['verify_sha256']) == 5
    assert len(row['privacy_phases']) == 3
    for phase in row['privacy_phases']:
        foreign = phase['foreign']
        assert foreign['actual_uid'] == foreign['effective_uid'] == 65534
        assert foreign['public_control_read'] and foreign['status'] == 'passed'
        assert int(foreign['cap_effective'].split()[1], 16) == 0
        assert len(foreign['operations']) == 4 and all(item['result'] == 'denied' for item in foreign['operations'])
        foreign_denials += len(foreign['operations'])
old = load('old-metadata')
assert old['status'] == 'passed-existing-metadata-preserved-not-privacy-pass'
assert old['privacy_pass'] is False and old['original_unchanged'] and len(old['snapshots']) == 2
assert all(snapshot == old['recorded_before_first_close'] for snapshot in old['snapshots'])
desktop = load('desktop')
assert desktop['status'] == 'passed'
namespace = load('namespace')
assert namespace['status'] == 'passed' and len(namespace['cases']) == 4
actions = 0
for row in namespace['cases']:
    probe = row['namespace']
    assert row['status'] == 'passed' and not row['mount_remaining'] and row['absence_after_reopen']
    assert probe['status'] == 'passed' and probe['worker_exited_zero'] and not probe.get('worker_remaining')
    assert probe['protected_unchanged'] and not probe['test_directory_remaining'] and len(probe['actions']) == 11
    assert all(action['status'] == 'passed' for action in probe['actions'])
    if row['name'] != 'native-ntfs':
        assert row['verified_after_backing_reopen'] and row['expected_payload_sha256'] == row['reopen_payload_sha256']
    actions += len(probe['actions'])
installed = json.loads((Path('/usr/lib/lurker/share/lurker/manifest.json')).read_text())
assert installed['source_commit'] == PRODUCT
for relative, item in installed['files'].items():
    path = Path('/usr/lib/lurker') / relative
    if 'symlink' in item:
        assert path.is_symlink() and os.readlink(path) == item['symlink'] and path.lstat().st_uid == 0
    else:
        assert not path.is_symlink() and path.stat().st_uid == 0 and not path.stat().st_mode & 0o022
        assert sha(path) == item['sha256']
report['dpkg_verify'] = subprocess.check_output(['sudo', '-n', 'dpkg', '-V', 'lurker'], text=True, timeout=30)
assert not report['dpkg_verify'].strip()
report['loops'] = subprocess.check_output(['sudo', '-n', 'losetup', '-l'], text=True, timeout=15)
report['mappers'] = subprocess.check_output(['sudo', '-n', 'dmsetup', 'ls'], text=True, timeout=15)
assert not report['loops'].strip() and report['mappers'].strip() == 'No devices found'
mounts = Path('/proc/self/mountinfo').read_text().splitlines()
report['remaining_lurker_mounts'] = [line for line in mounts if '/tmp/lurker-' in line or '/dev/mapper/lurker_' in line or ' - fuse.' in line]
assert not report['remaining_lurker_mounts']
report['remaining_backend_processes'] = []
for process in Path('/proc').iterdir():
    if not process.name.isdecimal():
        continue
    try:
        executable = os.readlink(process / 'exe')
    except OSError:
        continue
    if executable.startswith('/usr/lib/lurker/') or executable == '/usr/local/bin/fuse-ufs':
        report['remaining_backend_processes'].append({'pid': process.name, 'executable': executable})
assert not report['remaining_backend_processes']
processes = subprocess.check_output(['sudo', '-n', '/usr/bin/ps', '-eo', 'pid,ppid,uid,lstart,args'], text=True, timeout=15)
report['remaining_privileged_backend_processes'] = [line for line in processes.splitlines() if any(path in line for path in ['/usr/lib/lurker/', '/usr/local/bin/fuse-ufs'])]
assert not report['remaining_privileged_backend_processes']
report['free_bytes'] = {str(path): shutil.disk_usage(path).free for path in [Path('/'), Path('/tmp'), WORK, WORK.parent / 'fixture-storage']}
report.update(status='passed', manifest_entries_verified=len(installed['files']), fresh_cases=4,
              foreign_denials=foreign_denials, namespace_scopes=4, namespace_actions=actions,
              retained_storage='Closed encrypted fixtures/factors, build cache, historical failures and existing evidence/build disk mounts retained; no hooks or authorization added')
(VALIDATION / 'audit.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report))
