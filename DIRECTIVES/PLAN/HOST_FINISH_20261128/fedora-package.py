#!/usr/bin/env python3
"""Build the native Fedora package from the runner's exact checked source."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == 'fedora-core-01'
source = Path.cwd()
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
commit = os.environ['LURKER_TEST_SOURCE_COMMIT']
out = Path.home() / '.cache/lurker/host-finish-20261128-fedora/package'
out.mkdir(parents=True, mode=0o700)
assert shutil.disk_usage(out).free >= 4 * 1024**3
identity = ['--source-root', str(source), '--source-commit', commit,
            '--source-manifest', str(job / 'source-manifest.json')]
stage = [sys.executable, 'scripts/stage-unix.py']
target = Path.home() / '.cache/lurker/remote-test/cargo/debug'
binary_manifest = out / 'binaries.json'
subprocess.run([*stage, 'record', *identity, '--kind', 'binaries', '--desktop',
                '--directory', str(target), '--cargo-log', str(job / 'rust-build.log'),
                '--output', str(binary_manifest)], check=True, timeout=180)
inputs = {
    'veracrypt-userspace': Path.home() / '.cache/lurker/fedora-e927-20261127/crypto-fedora-e927',
    'gocryptfs': Path.home() / '.cache/lurker/final-16aa1f4/gocryptfs',
    'cryfs': Path.home() / '.cache/lurker/native-fresh-20261127/cryfs-195b56b/artifact',
    'cryptomator': Path.home() / '.cache/lurker/final-16aa1f4/image',
}
command = [*stage, 'stage', *identity, '--desktop', '--binaries', str(target),
           '--binary-manifest', str(binary_manifest), '--output', str(out / 'stage')]
for backend in ('luks', 'luks1', 'veracrypt', 'gocryptfs', 'cryfs', 'cryptomator'):
    command += ['--select', backend]
for name, path in inputs.items():
    command += ['--backend', name + '=' + str(path)]
subprocess.run(command, check=True, timeout=600)
archive = out / 'stage/package.tar.gz'
rpm = out / ('lurker-hostfinish-' + commit[:7] + '.x86_64.rpm')
subprocess.run([sys.executable, 'scripts/build-linux-package.py', '--archive', str(archive),
                '--sha256', sha(archive), '--source-commit', commit,
                '--version', '0.1.0.hostfinish20261128.' + commit[:7], '--output', str(rpm)],
               check=True, timeout=600)
receipt = dict(status='passed', source_commit=commit, controller_sha256=sha(__file__),
               job=str(job), rpm=str(rpm), rpm_sha256=sha(rpm), archive=str(archive),
               archive_sha256=sha(archive), inputs={n: str(p) for n, p in inputs.items()},
               binaries=json.loads(binary_manifest.read_text()))
(out / 'result.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps({k: receipt[k] for k in ('status', 'source_commit', 'rpm', 'rpm_sha256')}))
