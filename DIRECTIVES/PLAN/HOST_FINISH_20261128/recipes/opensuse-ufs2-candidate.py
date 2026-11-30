#!/usr/bin/env python3
"""Build and install the confirmed external userspace correction on openSUSE."""
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile

assert os.uname().nodename == 'opensuse-core-01' and os.getuid() == os.geteuid() == 1300
base = Path('/var/lib/lurker-native-fresh-20261127-data/host-finish-20261128-opensuse')
out = base / 'ufs2-candidate'
pin = 'ee5c4a447da98220a11edb69a225d51379afc4fb'
env = dict(os.environ, CARGO_BUILD_JOBS='1', CARGO_NET_OFFLINE='true',
           CARGO_TARGET_DIR='/var/lib/lurker-native-fresh-20261127-data/fuse-ufs/target')


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def run(argv, **kwargs):
    assert min(shutil.disk_usage(p).free for p in ('/', base)) >= 2 * 1024**3
    return subprocess.run(list(map(str, argv)), env=env, timeout=kwargs.pop('timeout', 60),
                          check=True, **kwargs)


if sys.argv[1] == 'build':
    out.mkdir(mode=0o700)
    source = out / 'source'
    source.mkdir()
    archive = subprocess.check_output(['git', '-C', '/var/lib/lurker-native-fresh-20261127-data/fuse-ufs-readdir-retry/source',
                                       'archive', pin], timeout=30)
    with tarfile.open(fileobj=io.BytesIO(archive)) as tree:
        for item in tree.getmembers():
            if item.isfile() or item.isdir():
                tree.extract(item, source, filter='data')
    patches = Path.cwd() / 'native/linux-ufs2'
    run(['patch', '--batch', '--fuzz=0', '-p1', '-i', patches / 'retained-prerequisites.patch'], cwd=source)
    before = sha(source / 'rufs/src/ufs/balloc.rs')
    assert before == '917fc29e0abb2c761e90877978c06e65b1f6c46671bee13f95a4f3a084e89c53'
    run(['patch', '--batch', '--fuzz=0', '-p1', '-i', patches / 'fragment-boundary.patch'], cwd=source)
    files = {str(p.relative_to(source)): sha(p) for p in source.rglob('*') if p.is_file()}
    for name in files:
        os.utime(source / name, None)
    commands = [
        ('check', ['cargo', 'check', '-p', 'rufs', '-p', 'fuse-ufs', '--no-default-features', '-F', 'Linux', '--locked', '--offline']),
        ('tests', ['cargo', 'test', '-p', 'rufs', '--lib', '--locked', '--offline']),
        ('build', ['cargo', 'build', '--release', '-p', 'fuse-ufs', '--no-default-features', '-F', 'Linux', '--locked', '--offline']),
    ]
    for name, command in commands:
        with (out / (name + '.log')).open('wb') as log:
            run(command, cwd=source, stdout=log, stderr=subprocess.STDOUT, timeout=900)
    assert all(sha(source / n) == v for n, v in files.items())
    assert '28 passed; 0 failed' in (out / 'tests.log').read_text()
    binary = out / 'fuse-ufs'
    shutil.copy2(Path(env['CARGO_TARGET_DIR']) / 'release/fuse-ufs', binary)
    seal = Path('/usr/local/libexec/lurker-ufs2-opensuse-20261128')
    assert not seal.exists()
    run(['sudo', '-n', '/usr/bin/install', '-d', '-m', '755', seal])
    run(['sudo', '-n', '/usr/bin/install', '-m', '755', binary, seal / 'candidate-fuse-ufs'])
    run(['sudo', '-n', '/usr/bin/install', '-m', '644', patches / 'LICENSE.fuse-ufs', seal / 'LICENSE.fuse-ufs'])
    assert sha(seal / 'candidate-fuse-ufs') == sha(binary)
    result = dict(status='built', candidate=str(seal / 'candidate-fuse-ufs'), workers=1, rustc=subprocess.check_output(['rustc','-V'],text=True).strip(), boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip(), unit_counts={'passed':28,'failed':0,'ignored':0}, pin=pin, archive_sha256=hashlib.sha256(archive).hexdigest(),
                  patches={n: sha(patches / n) for n in ('retained-prerequisites.patch', 'fragment-boundary.patch')},
                  files=files, binary=str(binary), binary_sha256=sha(binary),
                  source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'], commands=commands)
    (out / 'result.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: result[k] for k in ('status', 'binary_sha256')}))
elif sys.argv[1] == 'install':
    result = json.loads((out / 'result.json').read_text())
    proof = json.loads((base / 'ufs2-candidate-repro/result.json').read_text())
    assert proof['status'] == 'passed-no-failure-reproduced'
    assert proof['driver_sha256'] == result['binary_sha256']
    assert len(proof['cases']) == 2 and all(c['daemon_exit'] == c['probe_exit'] == 0 and not c['mount_remaining'] for c in proof['cases'])
    assert ' - fuse.ufs ' not in Path('/proc/self/mountinfo').read_text()
    assert subprocess.run(['sudo', '-n', '/usr/bin/pgrep', '-x', 'fuse-ufs'], capture_output=True, timeout=10).returncode == 1
    active = Path('/usr/local/bin/fuse-ufs')
    assert sha(active) == '6ca60980b0963fe6f73b17098ba197f9fd77548e855d53fe571017812c9a0e63'
    for path in (active, *active.parents):
        info = path.stat()
        assert info.st_uid == 0 and not info.st_mode & 0o022
    backup = Path('/usr/local/libexec/lurker-ufs2-opensuse-20261128')
    assert backup.is_dir() and not (backup / 'driver-before').exists()
    run(['sudo', '-n', '/usr/bin/cp', '--preserve=mode,ownership,timestamps', active, backup / 'driver-before'])
    temporary = Path('/usr/local/bin/.fuse-ufs-opensuse-fragment-candidate')
    assert not temporary.exists()
    run(['sudo', '-n', '/usr/bin/install', '-m', '755', result['binary'], temporary])
    assert sha(temporary) == result['binary_sha256']
    run(['sudo', '-n', '/usr/bin/mv', '-T', temporary, active])
    assert sha(active) == result['binary_sha256']
    receipt = dict(status='installed', driver=str(active), sha256=sha(active),
                   old_driver_sha256=sha(backup / 'driver-before'), native_control_sha256=sha(base / 'ufs2-candidate-repro/result.json'))
    (base / 'ufs2-install.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps(receipt))
else:
    raise ValueError(sys.argv[1])
