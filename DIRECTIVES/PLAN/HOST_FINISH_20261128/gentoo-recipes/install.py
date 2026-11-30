"""Trusted administrator copy only: upgrade the exact verified Gentoo bundle."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tarfile
import time

assert os.geteuid() == 0 and os.uname().nodename == 'gentoo-core-01'
for path in [Path(__file__).resolve(), *Path(__file__).resolve().parents]:
    info = path.stat()
    assert info.st_uid == 0 and not info.st_mode & 0o022, path
build = Path(sys.argv[1])
commit = sys.argv[2]
assert re.fullmatch(r'[0-9a-f]{40}', commit)
assert build == Path('/srv/lurker-native-fresh-20261127-gentoo/host-finish-20261128') / ('build-' + commit[:12])
report = json.loads((build / 'package-build.json').read_text())
assert report['status'] == 'passed' and report['commit'] == commit
bundle = build / 'lurker-ntfs-candidate.gentoo.tar.gz'
def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()
assert sha(bundle) == report['native_package_sha256']
# A root-controlled bind path keeps Portage staging and distfiles on owned work storage.
backing = build.parent / ('admin-' + commit[:12])
backing.mkdir(mode=0o755)
mount = Path('/var/cache/lurker-host-finish-gentoo-20261128')
mount.mkdir(mode=0o755)
subprocess.run(['/usr/bin/mount', '--bind', str(backing), str(mount)], check=True, timeout=30)
receipt = dict(status='installing', source_commit=commit, native_package_sha256=sha(bundle),
               administrator_bind=str(mount), backing=str(backing), started=time.time())
def save():
    (mount / 'install.json').write_text(json.dumps(receipt, indent=2) + '\n')
save()
trusted = mount / 'candidate.tar.gz'
shutil.copyfile(bundle, trusted)
trusted.chmod(0o644)
assert sha(trusted) == report['native_package_sha256']
with tarfile.open(trusted) as archive:
    for item in archive:
        relative = Path(item.name)
        assert not relative.is_absolute() and '..' not in relative.parts
        assert item.isdir() or item.isfile()
        target = mount / relative
        if item.isdir():
            target.mkdir(mode=0o755, parents=True, exist_ok=True)
        else:
            target.parent.mkdir(mode=0o755, parents=True, exist_ok=True)
            with archive.extractfile(item) as src, target.open('xb') as dst:
                shutil.copyfileobj(src, dst)
            target.chmod(0o644)
for path in mount.rglob('*'):
    info = path.stat()
    assert info.st_uid == 0 and not info.st_mode & 0o022, path
config = Path('/etc/portage/repos.conf/lurker-native-fresh-e927.conf')
receipt['original_repo_config'] = config.read_text()
config.write_text('[lurker-local]\nlocation = ' + str(mount / 'repository') + '\nauto-sync = no\npriority = 1\n')
config.chmod(0o644)
for name in ['tmp', 'packages']:
    (mount / name).mkdir(mode=0o755)
env = dict(os.environ, DISTDIR=str(mount / 'distfiles'), PORTAGE_TMPDIR=str(mount / 'tmp'),
           PKGDIR=str(mount / 'packages'), ACCEPT_KEYWORDS='~amd64', MAKEOPTS='-j1')
command = ['/usr/bin/emerge', '--oneshot', '--usepkg=n', '--autounmask=n', '=app-crypt/lurker-0.1.20261128.1']
pretend = subprocess.run([command[0], '-p', *command[1:]], env=env, capture_output=True, text=True, timeout=120)
(mount / 'portage-pretend.log').write_text(pretend.stdout + pretend.stderr)
assert pretend.returncode == 0
planned = [line for line in pretend.stdout.splitlines() if re.search(r'\[(?:ebuild|binary)', line)]
assert len(planned) == 1 and 'app-crypt/lurker-0.1.20261128.1' in planned[0], planned
receipt.update(planned=planned, command=command, root_free_before=shutil.disk_usage('/').free)
save()
with (mount / 'portage-install.log').open('wb') as log:
    proc = subprocess.Popen(command, env=env, stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
    deadline = time.monotonic() + 600
    while proc.poll() is None:
        assert min(shutil.disk_usage('/').free, shutil.disk_usage(mount).free) >= 2 * 1024**3, '2GiB floor reached; preserve install state'
        assert time.monotonic() < deadline, 'installation timeout; preserve worker'
        time.sleep(.25)
receipt['exit_code'] = proc.returncode
save()
assert proc.returncode == 0
prefix = Path('/usr/lib/lurker')
manifest = json.loads((prefix / 'share/lurker/manifest.json').read_text())
assert manifest['source_commit'] == commit
for name, expected in manifest['files'].items():
    path = prefix / name
    if 'sha256' in expected:
        assert sha(path) == expected['sha256'], name
    else:
        assert path.is_symlink() and os.readlink(path) == expected['symlink'], name
    for ancestor in [path.resolve(), *path.resolve().parents]:
        info = ancestor.stat()
        assert info.st_uid == 0 and not stat.S_IMODE(info.st_mode) & 0o022, ancestor
assert not any(p.name in ['lurker-fs', 'lklfuse'] or p.name.startswith('libfuse') for p in prefix.rglob('*'))
database = Path('/var/db/pkg/app-crypt/lurker-0.1.20261128.1')
count = 0
for line in (database / 'CONTENTS').read_text().splitlines():
    if line.startswith('obj '):
        name, digest, modified = line[4:].rsplit(' ', 2)
        with Path(name).open('rb') as stream:
            assert hashlib.file_digest(stream, 'md5').hexdigest() == digest, name
        count += 1
receipt.update(status='passed', manifest_files_verified=len(manifest['files']), portage_objects_verified=count,
               products={n:sha(prefix / 'bin' / n) for n in ['lurker', 'lurker-helper', 'lurker-desktop']},
               portage_database=str(database), root_free_after=shutil.disk_usage('/').free, finished=time.time())
save()
print(json.dumps(receipt))
