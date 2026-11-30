#!/usr/bin/env python3
"""Preserve the old package, then validate canonical install/remove/reinstall."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import stat
import subprocess

assert platform.system() == 'FreeBSD' and os.getuid() == os.geteuid() == 1300
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
parser = argparse.ArgumentParser()
parser.add_argument('--documentation-refresh', action='store_true')
refresh = parser.parse_args().documentation_refresh
base = Path('/srv/lurker-fresh-20261127')
build = base / ('host-finish-20261128-canonical-package-03' if refresh else 'host-finish-20261128-canonical-package-02')
output = base / ('host-finish-20261128-canonical-install-02' if refresh else 'host-finish-20261128-canonical-install-01')
output.mkdir(mode=0o700)
candidate = json.loads((build / 'result.json').read_text())
assert candidate['status'] == 'passed'
protected = Path('/var/backups/lurker-host-finish-20261128-package02' if refresh else '/var/backups/lurker-host-finish-20261128-package01')
pkg = Path('/usr/local/sbin/pkg')
report = dict(harness_source=os.environ['LURKER_TEST_SOURCE_COMMIT'], product_source=candidate['product_source'],
              status='preflight', output=str(output), commands=[])


def save():
    temporary = output / 'result.partial'
    temporary.write_text(json.dumps(report, indent=2) + '\n')
    temporary.replace(output / 'result.json')


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def trusted(path):
    for p in (path, *path.parents):
        m = p.lstat()
        assert m.st_uid == 0 and not m.st_mode & 0o022 and not stat.S_ISLNK(m.st_mode), str(p)


def root(argv, label, required=True):
    r = subprocess.run(['/usr/local/bin/sudo', '-n', *map(str, argv)], capture_output=True,
                       stdin=subprocess.DEVNULL, timeout=180)
    (output / (label + '.stdout')).write_bytes(r.stdout)
    (output / (label + '.stderr')).write_bytes(r.stderr)
    report['commands'].append(dict(argv=list(map(str, argv)), name=label, exit=r.returncode))
    save()
    assert not required or r.returncode == 0, label
    return r


def idle(label):
    assert not root(['/sbin/mdconfig', '-lv'], label + '-md').stdout.strip()
    assert not root(['/usr/bin/find', '/var/run/lurker-bsd', '-maxdepth', '1', '-name', '*.json', '-type', 'f'], label + '-sessions').stdout.strip()
    processes = root(['/bin/ps', '-axo', 'pid,uid,comm'], label + '-processes').stdout.decode()
    assert not any(len(line.split()) == 3 and line.split()[2].startswith(('lklfuse', 'java', 'lurker-veracrypt')) for line in processes.splitlines())


def verify(label):
    root([pkg, 'check', '-s', 'lurker'], label + '-pkg-check')
    metadata = Path('/usr/local/share/lurker/manifest.json')
    trusted(metadata)
    installed = json.loads(metadata.read_text())
    assert installed['source_commit'] == candidate['product_source']
    if refresh:
        assert installed['documentation_update'] == candidate['documentation_update']
        guide = Path('/usr/local/share/lurker/host-setup/freebsd/README.md')
        assert digest(guide) == candidate['documentation_update']['sha256']
        assert 'rcshutdown_timeout=251' in guide.read_text()
    for name, entry in installed['files'].items():
        relative = Path(name)
        assert not relative.is_absolute() and '..' not in relative.parts
        path = Path('/usr/local') / relative
        m = path.lstat()
        assert m.st_uid == 0, str(path)
        if 'symlink' in entry:
            assert stat.S_ISLNK(m.st_mode) and os.readlink(path) == entry['symlink']
            resolved = path.resolve(strict=True)
            assert resolved.is_relative_to('/usr/local')
            trusted(resolved)
        else:
            assert not m.st_mode & 0o022, str(path)
            trusted(path)
            assert stat.S_ISREG(m.st_mode) and digest(path) == entry['sha256'], str(path)
    for name, expected in candidate['products'].items():
        binary = Path('/usr/local/bin') / name
        trusted(binary)
        assert digest(binary) == expected
    caps = json.loads(root(['/usr/local/bin/lurker-helper', 'capabilities'], label + '-capabilities').stdout)
    assert caps['freebsd_native_guardian_protocol'] == caps['cryptomator_managed_close_protocol'] == 1
    report[label] = dict(files=len(installed['files']), products=candidate['products'], capabilities=caps,
                         manifest_sha256=digest(metadata))
    save()


save()
trusted(pkg.resolve())
# Refresh reuses the already protected original archive, so only the new package
# needs root-disk space. Keep the same 2 GiB floor plus the copy and 32 MiB margin.
headroom = Path(candidate['native_package']['package']).stat().st_size + 32 * 1024**2 if refresh else 160 * 1024**2
assert shutil.disk_usage('/').free >= 2048 * 1024**2 + headroom
idle('initial')
original = root([pkg, 'query', '-e', '%n = lurker', '%n %v %o'], 'original-package').stdout.decode().strip()
assert original == 'lurker 0.1.0 security/lurker'
report['original_products'] = {name: digest(Path('/usr/local/bin') / name) for name in candidate['products']}
assert not protected.exists()
trusted(protected.parent)
root(['/bin/mkdir', '-m', '0755', protected], 'protected-package-directory')
if refresh:
    old = Path('/var/backups/lurker-host-finish-20261128-package01/lurker-0.1.0.pkg')
    assert digest(old) == '661d30f5b82d1046b66116144ebca6cd176068c01645326120fd7dee96843103'
    assert report['original_products'] == candidate['products']
    root([pkg, 'check', '-s', 'lurker'], 'original-package-integrity')
else:
    root(['/bin/mkdir', '-m', '0755', protected / 'original'], 'original-backup-directory')
    root([pkg, 'create', '-o', protected / 'original', 'lurker'], 'preserve-original-native-package')
    old = protected / 'original/lurker-0.1.0.pkg'
trusted(old)
report.update(original_package=str(old), original_package_sha256=digest(old))
artifact = Path(candidate['native_package']['package'])
expected = candidate['native_package']['package_sha256']
assert digest(artifact) == expected
installed_artifact = protected / 'lurker-0.1.0.pkg'
root(['/usr/bin/install', '-o', 'root', '-g', 'wheel', '-m', '0444', artifact, installed_artifact], 'preserve-new-native-package')
trusted(installed_artifact)
assert digest(installed_artifact) == expected
report.update(status='installing', package=str(installed_artifact), package_sha256=expected)
save()
root([pkg, 'add', '-f', installed_artifact], 'canonical-install')
verify('first-install')
idle('before-remove')
root([pkg, 'delete', '-y', 'lurker'], 'canonical-remove')
assert root([pkg, 'info', '-e', 'lurker'], 'removed-package-query', False).returncode != 0
assert all(not (Path('/usr/local/bin') / name).exists() for name in candidate['products'])
root([pkg, 'add', installed_artifact], 'canonical-reinstall')
verify('reinstall')
idle('final')
assert shutil.disk_usage('/').free >= 2048 * 1024**2
report.update(status='passed', root_free_after=shutil.disk_usage('/').free)
save()
print(json.dumps(dict(status='passed', result=str(output / 'result.json'))))
