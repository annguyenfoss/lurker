#!/usr/bin/env python3
"""Check the two affected backing combinations against the frozen native package."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--manifest', type=Path, required=True)
parser.add_argument('--resources', type=Path, required=True)
args = parser.parse_args()
assert sys.platform == 'darwin' and os.getuid() == os.geteuid() == 501
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
tree = Path(__file__).resolve().parents[2]
package = json.loads(args.manifest.read_text())
prior_resources = json.loads(args.resources.read_text())
app = Path(package['installed_app'])


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def inventory():
    for name, expected in package['files_sha256'].items():
        path = app / name
        assert sha(path) == expected, name
        for ancestor in [path, *path.parents]:
            st = ancestor.stat()
            assert st.st_uid == 0 and not st.st_mode & 0o022, str(ancestor)
    for name, target in package['symlinks'].items():
        assert os.readlink(app / name) == target
    subprocess.run(['/usr/bin/codesign', '--verify', '--deep', '--strict', str(app)],
                   check=True, capture_output=True, timeout=45)
    mounts = subprocess.check_output(['/sbin/mount'], text=True, timeout=20)
    assert '/private/tmp/lurker-' not in mounts and 'native-lkl-' not in mounts
    assert not list(Path('/private/tmp/lurker-folders-501').glob('session-*/session.json'))
    assert not list(Path('/private/tmp/lurker-macos-filesystems-501').glob('session-*'))
    boot = subprocess.check_output(['/usr/sbin/sysctl', '-n', 'kern.boottime'], text=True, timeout=20)
    assert 'sec = 1795846978, usec = 652740' in boot
    guardians = []
    for old in prior_resources['intentional_negative_guardians']:
        root = Path(old['fixture'])
        value = subprocess.run([str(root / 'client'), str(root / 'session0'), 'query'],
                               capture_output=True, check=True, timeout=10)
        assert len(value.stdout) == 512 and not (root / 'mount').is_mount()
        number = lambda at, size: int.from_bytes(value.stdout[at:at + size], 'big')
        assert number(12, 2) == 5 and number(280, 4) == number(284, 4) == 1
        assert number(112, 8) == old['pid']
        assert [number(120, 8), number(128, 8)] == old['birth']
        assert number(300, 4) == old['sticky_error']
        guardians.append(old)
    return {'boot': boot, 'mounts': mounts, 'intentional_negative_guardians': guardians,
            'archived_failed_sessions': sorted(str(p) for p in Path('/private/tmp/lurker-folders-501').glob('failed-session-*/session.json'))}


record = {'status': 'running', 'harness_source': os.environ['LURKER_TEST_SOURCE_COMMIT'],
          'product_source': package['source_commit'], 'dmg_sha256': package['dmg_sha256'],
          'cli_sha256': package['files_sha256']['Contents/MacOS/lurker'], 'cases': []}
receipt = job / 'native-policy-boundaries.json'
try:
    record['before'] = inventory()
    for filesystem, backend in [('ext4', 'gocryptfs'), ('exfat', 'cryfs')]:
        argv = [sys.executable, str(tree / 'scripts/remote-test/macos-namespace-boundary.py'), filesystem,
                '--app', str(app), '--cli-sha256', record['cli_sha256'],
                '--packaged-engine-sha256', package['files_sha256']['Contents/Helpers/' + backend],
                '--product-commit', package['source_commit']]
        if filesystem == 'ext4':
            argv.append('--backing-noapplexattr')
        value = subprocess.run(argv, capture_output=True, text=True, timeout=600)
        (job / (filesystem + '-boundary.log')).write_text(value.stdout + value.stderr)
        assert value.returncode == 0, value.stdout + value.stderr
        summary = json.loads(value.stdout.strip().splitlines()[-1])
        path = Path(summary['receipt'])
        result = json.loads(path.read_text())
        assert result['status'] == 'diagnostic-completed'
        assert result['product_commit'] == package['source_commit']
        assert result['backing_noapplexattr'] == (filesystem == 'ext4')
        assert not result['backing_mounted'] and result['backing_worker_exit'] == 0
        assert 'macfuse' in result['backing_native']['row']
        assert len(result['cases']) == 2 and result['cases'][0]['route'] == 'product'
        for case in result['cases']:
            operations = case['workload']['syscalls']
            assert len(operations) == 15 and all(row['errno'] == 0 for row in operations), operations
            assert case['reopen']['deleted_names_absent']
            assert case['reopen']['protected_sha256'] == case['workload']['protected_sha256']
            for phase in ['probe', 'reopen']:
                mount = case[phase + '_native']['row']
                assert ' (fuse-t, ' in mount and 'local' in mount and 'fskit' in mount
            if case['route'] != 'product':
                assert case['probe_worker_exit'] == case['reopen_worker_exit'] == 0
        record['cases'].append({'filesystem': filesystem, 'backend': backend,
                                'receipt': str(path), 'sha256': sha(path), 'result': result})
    record['after'] = inventory()
    assert record['before']['archived_failed_sessions'] == record['after']['archived_failed_sessions']
    record['status'] = 'passed-two-targeted-native-cli-boundaries'
except Exception as error:
    record.update(status='failed-retained', error=repr(error))
finally:
    receipt.write_text(json.dumps(record, indent=2) + '\n')
print(json.dumps({'status': record['status'], 'receipt': str(receipt)}))
raise SystemExit(0 if record['status'].startswith('passed-') else 1)
