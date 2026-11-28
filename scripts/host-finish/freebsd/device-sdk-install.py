#!/usr/bin/env python3
"""Install and verify the complete new private device backend before root tests."""
import hashlib
import json
import os
from pathlib import Path
import platform
import stat
import subprocess

assert platform.system() == 'FreeBSD' and os.getuid() == os.geteuid() == 1300
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
base = Path('/srv/lurker-fresh-20261127')
image = base / 'host-finish-20261128-veracrypt-device-image-03'
prefix = Path('/usr/local/libexec/lurker-host-finish-20261128-veracrypt-device03')
output = base / 'host-finish-20261128-device-sdk-install-01'
output.mkdir(mode=0o700)


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def trusted(path):
    for p in (path, *path.parents):
        m = p.lstat()
        assert m.st_uid == 0 and not m.st_mode & 0o022 and not stat.S_ISLNK(m.st_mode), str(p)


def root(argv, name):
    r = subprocess.run(['/usr/local/bin/sudo', '-n', *map(str, argv)], stdin=subprocess.DEVNULL,
                       capture_output=True, timeout=60)
    (output / (name + '.stdout')).write_bytes(r.stdout)
    (output / (name + '.stderr')).write_bytes(r.stderr)
    assert r.returncode == 0, name
    return r


assert not root(['/sbin/mdconfig', '-lv'], 'initial-md').stdout.strip()
assert not root(['/usr/bin/find', '/var/run/lurker-bsd', '-maxdepth', '1', '-type', 'f', '-name', '*.json'], 'initial-sessions').stdout.strip()
assert digest(image / 'bsd-veracrypt-source.json') == '97e1206022018dd753935ea3421ce5882a116072ecff6a900030b82be33ad91c'
m = json.loads((image / 'bsd-veracrypt-source.json').read_text())
assert m['binary_sha256'] == 'c4d8aba5f7f75c30f354aa0692ef5a6f3e62d61e17403b5bc62693d702d0e711'
assert m['runtime']['freebsd_device_flush_protocol'] == m['runtime']['physical_source_protocol'] == 1
trusted(prefix.parent)
assert not prefix.exists()
root(['/bin/mkdir', '-m', '0700', prefix], 'install-private-prefix')
files = dict(m['files'])
files['bsd-veracrypt-source.json'] = digest(image / 'bsd-veracrypt-source.json')
assert 1 < len(files) < 128
for index, (name, expected) in enumerate(sorted(files.items())):
    relative = Path(name)
    assert not relative.is_absolute() and all(part not in ('', '.', '..') for part in relative.parts)
    source = image / relative
    assert not source.is_symlink() and source.is_file() and digest(source) == expected
    target = prefix / relative
    if target.parent != prefix:
        root(['/usr/bin/install', '-d', '-o', 'root', '-g', 'wheel', '-m', '0755', target.parent], f'parent-{index:02d}')
    root(['/usr/bin/install', '-o', 'root', '-g', 'wheel', '-m', '0555' if name == m['binary'] else '0444', source, target], f'file-{index:02d}')
    assert root(['/sbin/sha256', '-q', target], f'installed-hash-{index:02d}').stdout.decode().strip() == expected
root(['/bin/chmod', '0755', prefix], 'publish-verified-prefix')
trusted(prefix)
for name, expected in files.items():
    trusted(prefix / name)
    assert digest(prefix / name) == expected
version = root([prefix / m['binary'], '--text', '--version'], 'installed-version').stdout.decode().strip()
report = dict(source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'], status='passed', prefix=str(prefix),
              backend_sha256=m['binary_sha256'], files=files, version=version,
              qualification='Complete administrator-controlled SDK installed/hash verified; native physical runtime still required')
(output / 'result.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(dict(status='passed', result=str(output / 'result.json'))))
