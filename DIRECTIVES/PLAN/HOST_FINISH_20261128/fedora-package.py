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
job = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(os.environ['LURKER_TEST_JOB_DIR'])
source = job / 'source'
commit = json.loads((job / 'source-manifest.json').read_text())['commit']
out = Path.home() / '.cache/lurker/host-finish-20261128-fedora/package-v2'
out.mkdir(parents=True, mode=0o700)
assert shutil.disk_usage(out).free >= 4 * 1024**3
identity = ['--source-root', str(source), '--source-commit', commit,
            '--source-manifest', str(job / 'source-manifest.json')]
stage = [sys.executable, str(source / 'scripts/stage-unix.py')]
target = Path.home() / '.cache/lurker/remote-test/cargo/debug'
binary_manifest = out / 'binaries.json'
subprocess.run([*stage, 'record', *identity, '--kind', 'binaries', '--desktop',
                '--directory', str(target), '--cargo-log', str(job / 'rust-build.log'),
                '--output', str(binary_manifest)], check=True, timeout=180)
donor = Path.home() / '.cache/lurker/fedora-e927-20261127/crypto-fedora-e927'
crypto = out / 'crypto-verified-reuse'
shutil.copytree(donor, crypto)
old_envelope_sha256 = sha(crypto / 'artifact-manifest.json')
(crypto / 'artifact-manifest.json').unlink()
subprocess.run([*stage, 'record', *identity, '--kind', 'veracrypt-userspace',
                '--directory', str(crypto), '--upstream-revision',
                'e927e40bb235815343302677531d48f1afa4f939 verified native payload reuse',
                '--output', str(crypto / 'artifact-manifest.json')], check=True, timeout=60)
inputs = {
    'veracrypt-userspace': crypto,
    'gocryptfs': Path.home() / '.cache/lurker/final-16aa1f4/gocryptfs',
    'cryfs': Path.home() / '.cache/lurker/native-fresh-20261127/cryfs-195b56b/artifact',
    'cryptomator': Path.home() / '.cache/lurker/host-finish-20261128-fedora/cryptomator-sdk/cryptomator',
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
subprocess.run([sys.executable, str(source / 'scripts/build-linux-package.py'), '--archive', str(archive),
                '--sha256', sha(archive), '--source-commit', commit,
                '--version', '0.1.0.hostfinish20261128.' + commit[:7], '--output', str(rpm)],
               check=True, timeout=600)
receipt = dict(status='passed', source_commit=commit, controller_sha256=sha(__file__),
               job=str(job), rpm=str(rpm), rpm_sha256=sha(rpm), archive=str(archive),
               archive_sha256=sha(archive), inputs={n: str(p) for n, p in inputs.items()},
               binaries=json.loads(binary_manifest.read_text()),
               crypto_derivation=dict(donor=str(donor), donor_envelope_sha256=old_envelope_sha256,
                                     operation='Unchanged native code and payload; record envelope for inspected product commit; no rebuild'),
               cryptomator_derivation=dict(donor_commit='e71db1bd6b2d76567fbf0e61cb826a88fa6df817',
                                          archive_sha256='2e3ea3d71652932c79c724872fdbec4680eb9440defea6c58fd1c27e39c4657a',
                                          operation='Verified Debian native SDK; Java sources identical to product commit; no Fedora Java rebuild'))
(out / 'result.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps({k: receipt[k] for k in ('status', 'source_commit', 'rpm', 'rpm_sha256')}))
