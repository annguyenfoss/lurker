#!/usr/bin/env python3
"""Deliver the unchanged native NTFS candidate, retaining its overlay identity."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

BASE = 'e71db1bd6b2d76567fbf0e61cb826a88fa6df817'
OVERLAY = '4e9d1aa3704ca341e7c92e002b9bbaa04cce3ed8156bd80a7a6777c6f2e59f6e'
ARCHIVE_HASH = 'd9412f6dc0eacd3981f9aa4f1ef2b45cfd79f2b5796729267175f335340af42f'
OLD = Path('/var/lib/lurker-native-fresh-20261127-data/ntfs-root-candidate-1-20261127')
OUT = Path('/var/lib/lurker-native-fresh-20261127-data/host-finish-20261128-opensuse')
PREFIX = Path('/usr/local/lib/lurker-native-fresh-20261127-opensuse-ntfs-candidate-1-full6-v7')
BINS = {
    'lurker': '6ee98ef6920c24f353f6391a8071373f56a90b727f430b773b25eba39d4f9642',
    'lurker-helper': 'bbf25ea9e8a871e94c8975b9b2c5a5a02939a6d45e3d71dae5b537714c9a01ee',
    'lurker-desktop': 'fdf121793c596291b5d02dce144ef8c9ab4816eacb7d59ef36a0ca70485616ed',
}
PACKAGE = 'lurker-0.1.0.20261128.1.ntfscandidate1.x86_64.rpm'
TRUSTED = Path('/var/lib/lurker-host-finish-20261128/opensuse')


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def run(args, timeout=600):
    return subprocess.run(list(map(str, args)), check=True, timeout=timeout)


def trust(path):
    for item in [path, *path.parents]:
        info = item.stat()
        assert info.st_uid == 0 and not info.st_mode & 0o022, item


def main():
    assert os.getuid() == os.geteuid() == 1300
    assert os.uname().nodename == 'opensuse-core-01'
    assert min(shutil.disk_usage(p).free for p in ['/', OLD]) >= 2 * 1024**3
    mode = sys.argv[1]
    source = Path(__file__).resolve().parents[4]
    if mode == 'package':
        OUT.mkdir(mode=0o700, exist_ok=False)
        manifest = json.loads((OLD / 'source-manifest.json').read_text())
        assert manifest['commit'] == BASE and manifest['overlay_sha256'] == OVERLAY
        for name, entry in manifest['files'].items():
            assert sha(OLD / 'source' / name) == entry['sha256'], name
        assert sha(OLD / 'overlay.tar') == OVERLAY
        assert sha(OLD / 'source/crates/lurker-core/src/linux_workflow.rs') == sha(source / 'crates/lurker-core/src/linux_workflow.rs')
        for name, expected in BINS.items():
            trust(PREFIX / 'bin' / name)
            assert sha(PREFIX / 'bin' / name) == expected
        archive = OLD / '.stage-v7-1_tywaci/prefix/package.tar.gz'
        assert sha(archive) == ARCHIVE_HASH
        run([sys.executable, source / 'scripts/build-linux-package.py', '--archive', archive,
             '--sha256', ARCHIVE_HASH, '--source-commit', BASE,
             '--version', '0.1.0.20261128.1.ntfscandidate1', '--output', OUT / PACKAGE])
        receipt = {'source_base': BASE, 'overlay_sha256': OVERLAY,
                   'not_a_later_full_tree_build': True,
                   'harness_commit': os.environ['LURKER_TEST_SOURCE_COMMIT'],
                   'source_files_verified': len(manifest['files']),
                   'archive_sha256': ARCHIVE_HASH, 'package': str(OUT / PACKAGE),
                   'package_sha256': sha(OUT / PACKAGE), 'binaries': BINS}
        (OUT / 'delivery.json').write_text(json.dumps(receipt, indent=2) + '\n')
    elif mode == 'install':
        receipt = json.loads((OUT / 'delivery.json').read_text())
        assert sha(OUT / PACKAGE) == receipt['package_sha256']
        run(['sudo', '-n', '/usr/bin/install', '-d', '-m', '0755', TRUSTED])
        trust(TRUSTED)
        run(['sudo', '-n', '/usr/bin/install', '-m', '0644', OUT / PACKAGE, TRUSTED / PACKAGE])
        trust(TRUSTED / PACKAGE)
        assert sha(TRUSTED / PACKAGE) == receipt['package_sha256']
        run(['sudo', '-n', '/usr/bin/rpm', '-Uvh', TRUSTED / PACKAGE])
        run(['/usr/bin/rpm', '-V', 'lurker'])
        for name, expected in BINS.items():
            path = Path('/usr/lib/lurker/bin') / name
            trust(path)
            assert sha(path) == expected
        receipt.update(installed=True, installed_prefix='/usr/lib/lurker', rpm_verified=True)
        (OUT / 'delivery.json').write_text(json.dumps(receipt, indent=2) + '\n')
    else:
        raise ValueError(mode)
    print(json.dumps({'mode': mode, 'receipt': str(OUT / 'delivery.json')}))


if __name__ == '__main__':
    main()
