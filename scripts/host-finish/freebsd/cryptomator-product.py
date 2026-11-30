#!/usr/bin/env python3
"""Verify the real native image and exercise the committed login-user CLI path."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import subprocess
import sys

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--verify-only', action='store_true')
args = parser.parse_args()
assert platform.system() == 'FreeBSD' and os.getuid() == os.geteuid() == 1300
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
source = Path.cwd()
output = Path('/srv/lurker-fresh-20261127/host-finish-20261128-cryptomator-product-01')
image = Path('/srv/lurker-fresh-20261127/host-finish-20261128-cryptomator-image-01')
output.mkdir(mode=0o700, exist_ok=True)


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


spec = importlib.util.spec_from_file_location('freebsd_stager', source / 'scripts/stage-unix.py')
stager = importlib.util.module_from_spec(spec)
spec.loader.exec_module(stager)
selected = stager.Source(source, os.environ['LURKER_TEST_SOURCE_COMMIT'], job / 'source-manifest.json')
stager.validate_backend('cryptomator', image, selected)
verification = {'source_commit': selected.commit, 'image': str(image),
                'manifest_sha256': sha(image / 'manifest.json'),
                'launcher_sha256': sha(image / 'lurker-cryptomator'),
                'java_sha256': sha(image / 'runtime/bin/java'),
                'host_fuse': stager.verify_freebsd_cryptomator_host_fuse(),
                'source_bound_native_image': True}
(output / 'image-verification.json').write_text(json.dumps(verification, indent=2) + '\n')
if args.verify_only:
    print(json.dumps({'status': 'verified-native-image', 'result': str(output / 'image-verification.json')}))
    raise SystemExit(0)
binary = Path('/srv/lurker-fresh-20261127/cache/cargo/2cdf04fe079cd0fda5b5/target/debug/lurker')
fixture_root = output / 'fixtures'
fixture_root.mkdir(mode=0o700)
argv = [sys.executable, str(source / 'scripts/test-filesystem-cli.py'),
        '--binary', str(binary), '--backend', 'cryptomator', '--filesystem', 'zfs',
        '--root', str(fixture_root), '--mount-root', '/tmp', '--auto-detect',
        '--commit', selected.commit, '--payload-dir', '/srv/lurker-fresh-20261127/payload',
        '--timeout', '60']
report = dict(verification, binary=str(binary), binary_sha256=sha(binary),
              argv=argv, status='running', uid=os.getuid(), euid=os.geteuid(),
              qualification='Development CLI/core on base ZFS; installed package and encrypted backing rows remain separate')
with (output / 'stdout').open('xb') as out, (output / 'stderr').open('xb') as err:
    child = subprocess.Popen(argv, env=dict(os.environ, LURKER_BACKEND_DIR=str(image)),
                             stdin=subprocess.DEVNULL, stdout=out, stderr=err, start_new_session=True)
    report['pid'] = child.pid
    (output / 'result.json').write_text(json.dumps(report, indent=2) + '\n')
    try:
        code = child.wait(timeout=900)
        report.update(status='passed' if code == 0 else 'failed-retained', exit=code)
    except subprocess.TimeoutExpired:
        report.update(status='observation-timeout-retained', no_signals_sent=True)
        code = 1
(output / 'result.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps({'status': report['status'], 'result': str(output / 'result.json')}))
raise SystemExit(code)
