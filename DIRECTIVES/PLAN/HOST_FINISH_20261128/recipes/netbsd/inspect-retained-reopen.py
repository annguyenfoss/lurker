"""Diagnose post-handoff reboot on a clone; never import/modify the original.

Run only on the exclusively owned NetBSD host from an administrator-controlled
directory beside the pinned historical test-filesystem-cli.py. No force, repair,
format, export, hook installation or reboot is performed. A successful clone
open is closed through the installed CLI; failed storage is retained.
"""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess

ORIGINAL = Path('/srv/lurker-lkl-native-20261127/zfs-cgd-shutdown-config-proof-20261127')
DEST = ORIGINAL.parent / 'host-finish-20261128-retained-reopen'
CLI = Path('/opt/lurker-native-fresh-20261127-netbsd/installed-8e09ac8/bin/lurker')
MOUNT = Path('/tmp/lurker-host-finish-retained-reopen-20261128')
LOCK = Path('/tmp/lurker-matrix-1300/active-job/owner.json')


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def trusted(path):
    for item in (path, *path.parents):
        info = item.lstat()
        assert not stat.S_ISLNK(info.st_mode)
        assert info.st_uid == 0 and not info.st_mode & 0o022, item


def command(argv):
    result = subprocess.run(argv, capture_output=True, text=True, timeout=30)
    return dict(argv=argv, exit_code=result.returncode,
                stdout=result.stdout, stderr=result.stderr)


def inventory():
    return [command(argv) for argv in [
        ['/sbin/sysctl', 'kern.boottime'], ['/sbin/mount'],
        ['/sbin/cgdconfig', '-lv'], ['/usr/sbin/vndconfig', '-l'],
        ['/sbin/zpool', 'list', '-o', 'name,guid'],
    ]]


assert os.getuid() == 0 and not __debug__ is False
os.umask(0o077)
assert json.loads(LOCK.read_text())['session'] == 'netbsd-finish-20261128-01'
trusted(Path(__file__).absolute())
trusted(CLI)
harness = Path(__file__).with_name('test-filesystem-cli.py')
trusted(harness)
assert sha(harness) == '540a21224474a8be240a314bb4dae67eaf1011434a5eec446b586bad586a50a1'
assert sha(CLI) == '29c16368727ff1d776c9d32d133af85142ff8288cb83808ccc86327209ab1ba7'
assert sha(ORIGINAL / 'phase-A.json') == '1d2f9601b3e178f36e633812f98f9ab6d5bcfb9959061fb37325ade1720519e2'
source = ORIGINAL / 'vault.img'
params = ORIGINAL / 'vault.img.cgdparams'
assert (source.stat().st_dev, source.stat().st_ino, source.stat().st_size) == (43011, 203920, 536870912)
assert sha(source) == '8190f3dd10d3e5bf7f14fffd685c604c02259aa779eef6b54d0926921057a690'
assert params.stat().st_ino == 203921
assert sha(params) == 'c9f50d67a748c4c53815caf723fe63cbb4b277e7241ca168eb0e7feeaefad8b8'
before = inventory()
assert all(row['exit_code'] == 0 for row in before)
assert all('not in use' in line for row in before[2:4] for line in row['stdout'].splitlines())
assert before[4]['stdout'].strip() == 'no pools available'
assert shutil.disk_usage(ORIGINAL).free > source.stat().st_size + 1024**3
assert not MOUNT.exists() and not DEST.exists()
assert not os.path.lexists('/etc/rc.shutdown.final')
DEST.mkdir(mode=0o700)
receipt = dict(scope='disposable-clone normal reopen after unexpected boot; not same-fixture qualification',
               pid=os.getpid(), before=before, original_sha256=sha(source), status='running')


def save():
    temporary = DEST / 'result.json.tmp'
    with temporary.open('w') as stream:
        json.dump(receipt, stream, indent=2)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())
    temporary.replace(DEST / 'result.json')


save()
try:
    for old, new in [(source, DEST / 'vault.img'), (params, DEST / 'vault.img.cgdparams')]:
        with old.open('rb') as incoming, new.open('xb') as outgoing:
            shutil.copyfileobj(incoming, outgoing, 1024**2)
            outgoing.flush()
            os.fsync(outgoing.fileno())
        assert sha(old) == sha(new)
        os.chown(new, 1300, 1300)
    spec = importlib.util.spec_from_file_location('historical_harness', harness)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    secret = (ORIGINAL / 'fixture-password').read_text().removesuffix('\n')
    os.environ['SUDO_UID'] = '1300'
    os.environ['SUDO_GID'] = '1300'
    MOUNT.mkdir(mode=0o700)
    os.chown(MOUNT, 1300, 1300)
    receipt['mount'] = module.terminal(
        [str(CLI), 'mount', '--type', 'auto', '--color=never', str(DEST / 'vault.img'), str(MOUNT)],
        secret, 120, DEST / 'mount.log')
    save()
    if receipt['mount']['exit_code'] == 0 and not receipt['mount']['timed_out']:
        receipt['close'] = module.terminal(
            [str(CLI), 'unmount', '--type', 'cgd', '--color=never', str(MOUNT)],
            secret, 120, DEST / 'close.log')
        assert receipt['close']['exit_code'] == 0 and not receipt['close']['timed_out']
        receipt['status'] = 'normal-clone-reopen-and-close-succeeded'
    else:
        receipt['status'] = 'normal-clone-reopen-failed-preserved'
except BaseException as error:
    receipt.update(status='diagnostic-failed-preserved', error=repr(error))
finally:
    receipt['after'] = inventory()
    receipt['original_sha256_after'] = sha(source)
    receipt['original_unchanged'] = receipt['original_sha256_after'] == receipt['original_sha256']
    receipt['params_sha256_after'] = sha(params)
    save()
    print(json.dumps({'status': receipt['status'], 'receipt': str(DEST / 'result.json')}))
