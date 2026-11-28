#!/usr/bin/env python3
"""Run the four native-only CLI workflows against one identified protected app."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--manifest', type=Path, required=True)
parser.add_argument('--resume-receipt', type=Path, help='Reaudit completed workloads after a wrapper-only failure')
args = parser.parse_args()
assert sys.platform == 'darwin' and os.getuid() == os.geteuid() == 501
package = json.loads(args.manifest.read_text())
app = Path(package['installed_app'])
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
tree = Path(__file__).resolve().parents[2]

def verify():
    for name, expected in package['files_sha256'].items():
        path = app / name
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, name
        assert path.stat().st_uid == 0 and not path.stat().st_mode & 0o022
    subprocess.run(['/usr/bin/codesign', '--verify', '--deep', '--strict', str(app)], check=True, timeout=45)

verify()
provenance = json.loads((app / 'Contents/Resources/backend-provenance.json').read_text())
assert provenance['fuse_runtime']['implementation'] == 'macfuse'
record = {'source': os.environ['LURKER_TEST_SOURCE_COMMIT'], 'product_source': package['source_commit'],
          'app': str(app), 'dmg_sha256': package['dmg_sha256'], 'status': 'running', 'cases': []}
if args.resume_receipt:
    prior = json.loads(args.resume_receipt.read_text())
    assert prior['status'] == 'failed-retained'
    assert prior['product_source'] == package['source_commit'] and prior['app'] == str(app)
    assert {c['backend'] for c in prior['cases']} == {'veracrypt', 'gocryptfs', 'cryfs', 'cryptomator'}
    for case in prior['cases']:
        path = Path(case['receipt'])
        assert hashlib.sha256(path.read_bytes()).hexdigest() == case['receipt_sha256']
        detail = json.loads(path.read_text())
        assert detail['status'] == 'passed' and all(c['status'] == 'passed' for c in detail['cases'])
        assert detail['binary_sha256'] == package['files_sha256']['Contents/MacOS/lurker']
        assert detail['source_commit'] == package['source_commit']
    record['cases'] = prior['cases']
    record['resumed_wrapper_failure'] = str(args.resume_receipt)
receipt = job / 'native-policy-cli.json'
def save():
    receipt.write_text(json.dumps(record, indent=2) + '\n')

try:
    for backend in ([] if args.resume_receipt else ['veracrypt', 'gocryptfs', 'cryfs', 'cryptomator']):
        argv = [sys.executable, str(tree / 'scripts/test-backends.py'), '--binary', str(app / 'Contents/MacOS/lurker'),
                '--backend', backend, '--commit', package['source_commit'], '--root', '/private/tmp',
                '--payload', str(Path.home() / '.cache/lurker/host-finish-20261128/payload'), '--auto-detect']
        env = {k: v for k, v in os.environ.items() if not k.startswith(('DYLD_', 'LURKER_BACKEND_'))}
        # The production gocryptfs link-time FSKit selection must defeat this
        # experimental request. It must never cause a network mount.
        env['LURKER_EXPERIMENT_FUSE_T_TRANSPORT'] = 'smb'
        value = subprocess.run(argv, env=env, capture_output=True, text=True, timeout=900)
        log = job / (backend + '-native-cli.log')
        log.write_text(value.stdout + value.stderr)
        assert value.returncode == 0, str(log)
        summary = json.loads(value.stdout.strip().splitlines()[-1])
        detail = json.loads(Path(summary['result']).read_text())
        record['cases'].append({'backend': backend, 'summary': summary, 'receipt': summary['result'],
                                 'receipt_sha256': hashlib.sha256(Path(summary['result']).read_bytes()).hexdigest()})
        save()
        assert summary['status'] == detail['status'] == 'passed'
        assert all(row['status'] == 'passed' for row in detail['cases'])
    verify()
    mounts = subprocess.check_output(['/sbin/mount'], text=True)
    assert '/private/tmp/lurker-' not in mounts and 'native-lkl-' not in mounts
    assert not list(Path('/private/tmp/lurker-folders-501').glob('session-*/session.json'))
    record.update(status='passed-four-native-cli-workflows', final_mount_table=mounts,
                  retained_failed_attempts=[str(p) for p in Path('/private/tmp/lurker-folders-501').glob('failed-session-*/session.json')])
except Exception as error:
    record.update(status='failed-retained', error=repr(error))
finally:
    save()
print(json.dumps({'status': record['status'], 'receipt': str(receipt)}))
raise SystemExit(0 if record['status'].startswith('passed-') else 1)
