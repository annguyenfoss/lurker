"""Installed Arch NTFS acceptance, using the retained reviewed controllers."""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import shutil
import stat
import subprocess
import sys
import time

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == 'archlinux-core-01'
base = Path('/srv/build/lurker-ufs1-archlinux/workspace/host-finish-20261128')
package = base / 'package-v3'
receipt = json.loads((package / 'receipt.json').read_text())
assert receipt['status'] == 'passed'
product = receipt['product_commit']
prefix = Path('/usr/lib/lurker')
root = base / 'installed'
root.mkdir(mode=0o700)
here = Path(__file__).resolve().parent
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
harness = job / 'source/scripts/test-filesystem-cli.py'
namespace = job / 'source/scripts/test-mounted-namespace.py'
state = {'product_commit': product, 'harness_commit': os.environ['LURKER_TEST_SOURCE_COMMIT'],
         'started': time.time(), 'status': 'running', 'commands': []}
def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()
def save():
    temp = root / 'result.tmp'
    temp.write_text(json.dumps(state, indent=2) + '\n')
    temp.replace(root / 'result.json')
def run(name, argv, data=None, timeout=1200):
    assert min(shutil.disk_usage(p).free for p in ['/', base]) >= 2 * 1024**3
    out = root / (name + '.stdout')
    err = root / (name + '.stderr')
    row = {'argv': list(map(str, argv)), 'stdout': str(out), 'stderr': str(err)}
    state['commands'].append(row); save()
    with out.open('wb') as a, err.open('wb') as b:
        done = subprocess.run(row['argv'], input=data, stdout=a, stderr=b, timeout=timeout)
    row.update(exit_code=done.returncode, stdout_sha256=sha(out), stderr_sha256=sha(err)); save()
    assert done.returncode == 0, (name, str(err))
    return out.read_bytes()
def helper(action, image, mount, key, name):
    fields = {'action': action, 'volume_type': 'auto', 'privilege_mode': 'privileged'}
    if action == 'mount':
        fields.update(source=str(image), mountpoint=str(mount), keyfile=str(key), passphrase=None, tag=None)
    else:
        fields.update(target=str(mount), tag=None)
    response = json.loads(run(name, [prefix / 'bin/lurker-helper', 'run'], json.dumps(fields).encode()))
    assert response['ok'], response
try:
    assert sha(Path(receipt['package'])) == receipt['package_sha256']
    run('package-info', ['pacman', '-Qip', receipt['package']])
    run('install', ['sudo', '-n', 'pacman', '-U', '--noconfirm', receipt['package']])
    run('package-integrity', ['pacman', '-Qkk', 'lurker'])
    for path in [prefix, *prefix.parents, *prefix.rglob('*')]:
        if path.is_symlink(): continue
        info = path.stat()
        assert info.st_uid == 0 and not info.st_mode & 0o022, str(path)
    binaries = {n: sha(prefix / 'bin' / n) for n in ['lurker', 'lurker-helper', 'lurker-desktop']}
    recorded = json.loads((package / 'binaries.json').read_text())
    for name, digest in binaries.items(): assert digest == recorded['files'][name]['sha256']
    state.update(binaries=binaries, package_sha256=receipt['package_sha256'],
                 installed_manifest_sha256=sha(prefix / 'share/lurker/manifest.json')); save()
    plan = {'product_commit': product, 'reference_controller': 'opensuse/permission-runtime-v1.py',
            'source_file_sha256': sha(job / 'source/crates/lurker-core/src/linux_workflow.rs'),
            'binaries': binaries, 'prefix': str(prefix), 'runtime_root': str(root / 'privacy'),
            'plaintext_parent': '/tmp/lurker-archlinux-ntfs-finish-privacy',
            'harness': str(harness), 'harness_sha256': sha(harness),
            'payload': str(base.parent / 'payload-inputs'), 'retained_fixtures': []}
    p = root / 'privacy-plan.json'; p.write_text(json.dumps(plan, indent=2) + '\n')
    run('privacy', [sys.executable, here / 'privacy.py', p], timeout=3600)
    privacy = json.loads((root / 'privacy/result.json').read_text())
    assert privacy['status'] == 'passed' and len(privacy['cases']) == 4
    # A distinct disposable old-root fixture: deliberate metadata is setup ONLY,
    # never part of a fresh-create privacy result. No privileged chmod is used.
    old = root / 'pre-existing'; old.mkdir(mode=0o700)
    first = privacy['cases'][0]
    image = old / 'old-root.img'; shutil.copyfile(first['source'], image); image.chmod(0o600)
    mount = old / 'mount'; mount.mkdir(mode=0o700); key = Path(first['keyfile'])
    helper('mount', image, mount, key, 'old-setup-open')
    mount.chmod(0o777)
    probe = mount / 'pre-existing-recorded.txt'
    with probe.open('xb') as stream:
        stream.write(b'Deliberate pre-existing metadata; preservation is not a privacy pass.\n')
        stream.flush(); os.fsync(stream.fileno())
    probe.chmod(0o640)
    spec = importlib.util.spec_from_file_location('h', harness)
    h = importlib.util.module_from_spec(spec); spec.loader.exec_module(h)
    def inspect():
        assert os.path.ismount(mount)
        record = h.linux_mount_record(Path('/proc/self/mountinfo').read_text(), mount)
        assert record['filesystem'] == 'ntfs3' and 'rw' in record['options']
        paths = [mount, probe, *(mount / 'Lurker payload').iterdir()]
        metadata = {str(p.relative_to(mount)): {'uid': p.stat().st_uid, 'gid': p.stat().st_gid,
                    'mode': oct(stat.S_IMODE(p.stat().st_mode)),
                    'sha256': sha(p) if p.is_file() else None} for p in paths}
        return {'metadata': metadata, 'mount': record}
    expected = h.bounded_payload_call(inspect, 30)
    state['old_metadata_setup'] = expected; state['old_privacy_pass_claimed'] = False; save()
    helper('unmount', image, mount, key, 'old-setup-close')
    state['old_reopens'] = []
    for n in range(2):
        helper('mount', image, mount, key, 'old-open-' + str(n))
        actual = h.bounded_payload_call(inspect, 30)
        assert actual['metadata'] == expected['metadata']
        state['old_reopens'].append(actual); save()
        helper('unmount', image, mount, key, 'old-close-' + str(n))
        assert not os.path.ismount(mount)
    backing = privacy['cases'][1]  # Fresh installed LUKS2 fixture, closed normally.
    plan = {'product_commit': product, 'reference_controller': 'opensuse/namespace-cohort-v1.py',
            'root': str(root / 'namespace'), 'public': '/tmp/lurker-archlinux-ntfs-finish-namespace',
            'prefix': str(prefix), 'helper_sha256': binaries['lurker-helper'],
            'namespace_script': str(namespace), 'namespace_sha256': sha(namespace),
            'namespace_revision': '0071bd80c7e9d45e37a163630836b78f6a0d8cf9',
            'payload_harness': str(harness), 'payload_harness_sha256': sha(harness),
            'sdk_donor': receipt['cryptomator_reuse'],
            'backing': {k: backing[k] for k in ['backend', 'source', 'keyfile', 'keyfile_sha256']},
            'protected_payload_sha256': backing['verify_sha256'], 'new_cipher_parent': 'Namespace vaults',
            'cryptomator_helper_jar_sha256': sha(prefix / 'libexec/lurker/backends/cryptomator/mods/lurker-cryptomator-1.0.0.jar')}
    p = root / 'namespace-plan.json'; p.write_text(json.dumps(plan, indent=2) + '\n')
    run('namespace', [sys.executable, here / 'namespace.py', p], timeout=1800)
    state.update(status='passed', finished=time.time()); save()
except BaseException as error:
    state.update(status='failed-preserved', error=repr(error)); save(); raise
