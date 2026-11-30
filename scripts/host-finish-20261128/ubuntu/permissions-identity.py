#!/usr/bin/env python3
"""Repeat only the first-four NTFS permission cases with complete process IDs."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

assert os.uname().nodename == 'ubuntu-core-01'
assert (os.getuid(), os.geteuid(), os.getgid(), os.getegid()) == (1300, 1300, 1300, 1300)
PRODUCT = '33b45aa2f7967027f245da9bbeb7e2b74498c06a'
SOURCE = Path.cwd()
JOB = Path(os.environ['LURKER_TEST_JOB_DIR'])
WORK = Path.home() / '.cache/lurker/native-fresh-20261127-ubuntu/e927-build-storage'
OUT = WORK / 'host-finish-20261128' / PRODUCT
ROOT = OUT / ('identity-permissions-' + JOB.name)
PUBLIC = Path('/tmp') / ('lurker-ubuntu-ntfs-identity-' + JOB.name)
PREFIX = Path('/usr/lib/lurker')
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
for key in ['LD_PRELOAD', 'LD_LIBRARY_PATH', 'LURKER_HELPER', 'LURKER_BACKEND_DIR',
            'LURKER_USERSPACE_DIR', 'LURKER_FILESYSTEM_HELPER', 'JAVA_TOOL_OPTIONS',
            'JDK_JAVA_OPTIONS', '_JAVA_OPTIONS', 'CLASSPATH']:
    ENV.pop(key, None)


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def command(argv):
    return subprocess.check_output(argv, text=True, timeout=30)


candidate = json.loads((OUT / 'candidate.json').read_text())
installed = json.loads((PREFIX / 'share/lurker/manifest.json').read_text())
assert candidate['source_commit'] == installed['source_commit'] == PRODUCT
assert all(sha(PREFIX / 'bin' / name) == value for name, value in candidate['binaries'].items())
if sys.argv[1] == 'run':
    assert os.path.ismount(WORK)
    assert not ROOT.exists() and not PUBLIC.exists()
    assert shutil.disk_usage(WORK).free >= 3 * 1024**3
    assert not command(['sudo', '-n', 'losetup', '-l']).strip()
    assert command(['sudo', '-n', 'dmsetup', 'ls']).strip() == 'No devices found'
    ROOT.mkdir(mode=0o700)
    harness = SOURCE / 'scripts/test-filesystem-cli.py'
    plan = {'source_commit': PRODUCT, 'harness_commit': os.environ['LURKER_TEST_SOURCE_COMMIT'],
            'prefix': str(PREFIX), 'runtime_root': str(ROOT / 'cases'), 'plaintext_parent': str(PUBLIC),
            'binaries': candidate['binaries'], 'payload': str(WORK.parent / 'fixture-storage/payload'),
            'source_file_sha256': sha(SOURCE / 'crates/lurker-core/src/linux_workflow.rs'),
            'harness': str(harness), 'harness_sha256': sha(harness), 'retained_fixtures': []}
    path = ROOT / 'plan.json'
    path.write_text(json.dumps(plan, indent=2) + '\n')
    subprocess.run([sys.executable, str(SOURCE / 'scripts/host-finish-20261128/ubuntu/permissions.py'), str(path)],
                   env=ENV, check=True, timeout=1800)
elif sys.argv[1] == 'audit':
    result = json.loads((ROOT / 'cases/result.json').read_text())
    assert result['status'] == 'passed' and len(result['cases']) == 4
    denial_count = 0
    owner_proofs = 0
    for case in result['cases']:
        assert case['status'] == 'passed' and not case['mount_remaining'] and len(case['operations']) == 7
        assert len(case['verify_sha256']) == 5 and case['verify_sha256'] == case['append_sha256']
        assert len(case['privacy_phases']) == 3
        for phase in case['privacy_phases']:
            for key in ['owner_before', 'owner_after']:
                proof = phase[key]
                assert tuple(proof[name] for name in ['actual_uid', 'effective_uid', 'actual_gid', 'effective_gid']) == (1300, 1300, 1300, 1300)
                assert int(proof['cap_effective'].split()[1], 16) == 0
                assert proof['list_read_write_create_succeeded']
                owner_proofs += 1
            foreign = phase['foreign']
            assert tuple(foreign[name] for name in ['actual_uid', 'effective_uid', 'actual_gid', 'effective_gid']) == (65534, 65534, 65534, 65534)
            assert int(foreign['cap_effective'].split()[1], 16) == 0
            assert foreign['public_control_read'] and all(row['traversed'] for row in foreign['ancestors'])
            assert len(foreign['operations']) == 4 and all(row['result'] == 'denied' for row in foreign['operations'])
            denial_count += len(foreign['operations'])
    for relative, item in installed['files'].items():
        path = PREFIX / relative
        assert path.lstat().st_uid == 0
        if 'symlink' in item:
            assert path.is_symlink() and os.readlink(path) == item['symlink']
        else:
            assert not path.is_symlink() and sha(path) == item['sha256'] and not path.stat().st_mode & 0o022
    loops = command(['sudo', '-n', 'losetup', '-l'])
    mappers = command(['sudo', '-n', 'dmsetup', 'ls'])
    mounts = [line for line in Path('/proc/self/mountinfo').read_text().splitlines()
              if '/dev/mapper/lurker_' in line or ' - fuse.' in line]
    processes = [line for line in command(['sudo', '-n', '/usr/bin/ps', '-eo', 'pid,ppid,uid,lstart,args']).splitlines()
                 if '/usr/lib/lurker/' in line or '/usr/local/bin/fuse-ufs' in line]
    assert not loops.strip() and mappers.strip() == 'No devices found' and not mounts and not processes
    verify = command(['sudo', '-n', 'dpkg', '-V', 'lurker'])
    assert not verify.strip()
    report = {'status': 'passed', 'product_commit': PRODUCT, 'harness_commit': os.environ['LURKER_TEST_SOURCE_COMMIT'],
              'runner_job': str(JOB), 'result': str(ROOT / 'cases/result.json'),
              'result_sha256': sha(ROOT / 'cases/result.json'), 'fresh_cases': 4, 'phases': 12,
              'owner_identity_proofs': owner_proofs, 'foreign_identity_proofs': 12, 'foreign_denials': denial_count,
              'verified_package_entries': len(installed['files']), 'dpkg_verify': verify,
              'loops': loops, 'mappers': mappers, 'mounts': mounts, 'backend_processes': processes,
              'preserved_scope': 'Original receipts retained; fresh four-case permission rerun only. No package or UFS2 changes.'}
    (ROOT / 'audit.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report))
else:
    raise ValueError(sys.argv[1])
