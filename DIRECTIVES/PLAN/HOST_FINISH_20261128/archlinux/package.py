"""Package the identified remote build with the existing pinned Arch engines."""
import hashlib
import json
import os
import shutil
import tarfile
from pathlib import Path
import subprocess
import sys

job = Path(sys.argv[1]).resolve()
output = Path(sys.argv[2]).resolve()
assert os.uname().nodename == 'archlinux-core-01' and os.geteuid() == 1300
result = json.loads((job / 'result.json').read_text())
assert result['status'] == 'passed', result['status']
commit = result['commit']
source = job / 'source'
output.mkdir(mode=0o700, parents=True, exist_ok=False)
binaries = Path(result['cache']) / 'target/debug'
old = Path.home() / '.cache/lurker/native-fresh-20261127-archlinux'
backends = {
    'veracrypt-userspace': old / 'unprivileged-repair/crypto-e927e40',
    'gocryptfs': Path.home() / '.cache/lurker/final-16aa1f4/gocryptfs',
    'cryfs': old / 'build/cryfs-donor',
    'cryptomator': Path.home() / '.cache/lurker/final-16aa1f4/image',
}
# stage-unix verifies pinned sources/patches, dependency closure, and all bytes
# against existing backend manifests. Crypto envelope reuse is attested below.
common = ['--source-root', str(source), '--source-commit', commit,
          '--source-manifest', str(job / 'source-manifest.json'), '--desktop']
receipt = {'product_commit': commit, 'build_result': str(job / 'result.json'),
           'backends': {k: str(v) for k, v in backends.items()}, 'steps': []}
def run(name, args):
    log = output / (name + '.log')
    with log.open('wb') as stream:
        completed = subprocess.run(args, cwd=source, stdout=stream,
                                   stderr=subprocess.STDOUT, timeout=1800)
    receipt['steps'].append({'name': name, 'argv': args, 'exit_code': completed.returncode,
                             'log': str(log), 'sha256': sha(log)})
    (output / 'receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
    assert completed.returncode == 0, (name, str(log))
def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()
stager = [sys.executable, str(source / 'scripts/stage-unix.py')]
run('record', stager + ['record', *common, '--kind', 'binaries', '--directory', str(binaries),
                      '--cargo-log', str(job / 'rust-build.log'), '--output', str(output / 'binaries.json')])
# Preserve the original cache/envelope; copy only after complete input/payload verification.
equivalence = json.loads((Path(__file__).parent / 'backend-equivalence.json').read_text())
assert equivalence['candidate_commit'] == commit
for name, expected in equivalence['identical_sha256'].items():
    assert sha(source / name) == expected, name
original = backends['veracrypt-userspace']
envelope = json.loads((original / 'artifact-manifest.json').read_text())
assert envelope['source_commit'] == equivalence['original_commit']
for name, record in envelope['files'].items():
    assert sha(original / name) == record['sha256'], name
receipt['backend_reuse'] = {'equivalence': equivalence, 'original_envelope': envelope,
                           'original_envelope_sha256': sha(original / 'artifact-manifest.json')}
reused = output / 'reused-crypto'
shutil.copytree(original, reused)
(reused / 'artifact-manifest.json').unlink()
run('record-reused-crypto', stager + ['record', *common, '--kind', 'veracrypt-userspace',
    '--directory', str(reused), '--upstream-revision', equivalence['original_commit'],
    '--output', str(reused / 'artifact-manifest.json')])
backends['veracrypt-userspace'] = reused
# Reuse the retained current Java SDK, never another distribution's Rust products.
# The stager checks every helper source, locked JAR, patch and private runtime byte.
sdk_archive = output.parent / 'cryptomator-sdk-e71-linux-x86_64.tar.gz'
assert sha(sdk_archive) == '2e3ea3d71652932c79c724872fdbec4680eb9440defea6c58fd1c27e39c4657a'
with tarfile.open(sdk_archive) as archive:
    assert all(m.name == 'cryptomator' or m.name.startswith('cryptomator/') for m in archive)
    archive.extractall(output / 'sdk', filter='data')
sdk = output / 'sdk/cryptomator'
assert sha(sdk / 'manifest.json') == '221618253157369d50264bedb777b0e48eea159c46a900bfc55d9a7ac7d05325'
sdk_manifest = json.loads((sdk / 'manifest.json').read_text())
for name, expected in sdk_manifest['files'].items():
    assert sha(sdk / name) == expected, name
receipt['cryptomator_reuse'] = {'archive_sha256': sha(sdk_archive),
    'manifest_sha256': sha(sdk / 'manifest.json'), 'original_host': 'debian-core-01',
    'original_source': 'e71db1bd6b2d76567fbf0e61cb826a88fa6df817',
    'local_build_claimed': False}
backends['cryptomator'] = sdk
args = stager + ['stage', *common, '--binaries', str(binaries), '--binary-manifest', str(output / 'binaries.json')]
for name in ['luks', 'luks1', 'veracrypt', 'gocryptfs', 'cryfs', 'cryptomator']:
    args += ['--select', name]
for name, path in backends.items():
    args += ['--backend', name + '=' + str(path)]
run('stage', args + ['--output', str(output / 'stage')])
archive = output / 'stage/package.tar.gz'
package = output / 'lurker.pkg.tar.zst'
run('package', [sys.executable, str(source / 'scripts/build-linux-package.py'),
                '--archive', str(archive), '--sha256', sha(archive), '--source-commit', commit,
                '--version', '0.1.0.finish20261128.' + commit[:7], '--output', str(package)])
receipt.update(status='passed', package=str(package), package_sha256=sha(package),
               archive_sha256=sha(archive))
(output / 'receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(receipt))
