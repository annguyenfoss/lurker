"""One user-authorized recovery of the original, following a matched clone.

This is a recovery receipt, never a normal-import qualification. No kernel or
host-ID changes, rewind, repair, forced export/unmount, or fixture replacement.
"""
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess

ROOT = Path('/srv/lurker-lkl-native-20261127')
ORIGINAL = ROOT / 'zfs-cgd-shutdown-config-proof-20261127'
CLONE = ROOT / 'host-finish-20261128-retained-reopen'
D = ROOT / 'host-finish-20261128-zfs-03'
POOL = 'lurker_1524-1795774893237520885-5'
GUID = '4204438331015295971'
IMAGE_SHA = '8190f3dd10d3e5bf7f14fffd685c604c02259aa779eef6b54d0926921057a690'
PARAMS_SHA = 'c9f50d67a748c4c53815caf723fe63cbb4b277e7241ca168eb0e7feeaefad8b8'
r = {'status': 'running-authorized-recovery', 'operations': [],
     'authorization': 'User explicitly authorizes destroying/rebuilding these test hosts in reply to the controlled recovery-import question. Overrides earlier no-force recovery constraint.',
     'qualification': 'Recovery only. Subsequent normal CLI tests remain distinct.'}


def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def save():
    p = D / 'recovery.tmp'
    with p.open('w') as f:
        json.dump(r, f, indent=2)
        f.write('\n')
        f.flush()
        os.fsync(f.fileno())
    p.replace(D / 'recovery.json')


def cmd(argv, secret=None):
    p = subprocess.run(list(map(str, argv)), input=secret, text=True,
                       capture_output=True, timeout=90)
    r['operations'].append(dict(argv=list(map(str, argv)), rc=p.returncode,
                                stdout=p.stdout, stderr=p.stderr))
    save()
    assert p.returncode == 0, r['operations'][-1]
    return p.stdout


assert os.getuid() == 0 and not os.path.lexists(D)
os.umask(0o077)
for p in [Path(__file__).absolute(), *Path(__file__).absolute().parents]:
    s = p.lstat()
    assert not stat.S_ISLNK(s.st_mode) and s.st_uid == 0 and not s.st_mode & 0o022
assert json.loads(Path('/tmp/lurker-matrix-1300/active-job/owner.json').read_text())['session'] == 'netbsd-finish-20261128-03'
assert (ORIGINAL / 'vault.img').stat().st_ino == 203920
assert (ORIGINAL / 'vault.img.cgdparams').stat().st_ino == 203921
for directory in [ORIGINAL, CLONE]:
    assert sha(directory / 'vault.img') == IMAGE_SHA
    assert sha(directory / 'vault.img.cgdparams') == PARAMS_SHA
D.mkdir(mode=0o700)
secret = (ORIGINAL / 'fixture-password').read_text()
(D / 'fixture-password').write_text(secret)
scan = Path('/var/run/lurker-netbsd-finish03-recovery')
assert not scan.exists()
scan.mkdir(mode=0o700)
(scan / 'device').symlink_to('/dev/cgd0a')
try:
    for directory, label in [(CLONE, 'clone'), (ORIGINAL, 'original')]:
        for argv in [['/sbin/cgdconfig', '-lv'], ['/usr/sbin/vndconfig', '-l']]:
            assert all('not in use' in line for line in cmd(argv).splitlines())
        assert cmd(['/sbin/zpool', 'list']).strip() == 'no pools available'
        cmd(['/usr/sbin/vndconfig', '-c', 'vnd0', directory / 'vault.img'])
        cmd(['/sbin/cgdconfig', '-p', '/dev/rcgd0d', '/dev/vnd0d',
             directory / 'vault.img.cgdparams'], secret)
        before = cmd(['/usr/sbin/zdb', '-l', '/dev/rcgd0a'])
        assert before.count('    state: 0\n') == 4
        assert before.count('    pool_guid: ' + GUID + '\n') == 4
        assert '    hostid:' not in before
        # The sole force action is explicit recovery. No dataset is mounted.
        cmd(['/sbin/zpool', 'import', '-f', '-N', '-o', 'cachefile=none',
             '-d', scan, POOL])
        assert cmd(['/sbin/zpool', 'get', '-Hp', '-o', 'value', 'guid', POOL]).strip() == GUID
        status = cmd(['/sbin/zpool', 'status', POOL])
        assert str(scan / 'device') in status and 'ONLINE' in status
        cmd(['/sbin/zpool', 'export', POOL])
        after = cmd(['/usr/sbin/zdb', '-l', '/dev/rcgd0a'])
        assert after.count('    state: 1\n') == 4
        assert after.count('    pool_guid: ' + GUID + '\n') == 4
        cmd(['/sbin/cgdconfig', '-u', '/dev/rcgd0d'])
        cmd(['/usr/sbin/vndconfig', '-u', 'vnd0'])
        r[label + '_closed_sha256'] = sha(directory / 'vault.img')
        assert sha(directory / 'vault.img.cgdparams') == PARAMS_SHA
        r[label + '_recovery'] = 'force import without mount; normal export; four EXPORTED labels; maps closed'
        save()
    (scan / 'device').unlink()
    scan.rmdir()
    r['status'] = 'authorized-original-recovery-exported-closed'
except BaseException as e:
    r.update(status='recovery-failed-preserved-no-autocleanup', error=repr(e))
    raise
finally:
    save()
    print(json.dumps({'status': r['status'], 'receipt': str(D / 'recovery.json')}))
