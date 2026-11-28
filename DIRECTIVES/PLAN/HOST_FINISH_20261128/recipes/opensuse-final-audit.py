#!/usr/bin/env python3
"""Read-only final acceptance, artifact custody and native host inventory."""
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess

assert os.uname().nodename == 'opensuse-core-01' and os.getuid() == os.geteuid() == 1300
ROOT = Path('/var/lib/lurker-native-fresh-20261127-data/host-finish-20261128-opensuse')
PREFIX = Path('/usr/lib/lurker')
J = dict(status='running', utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
         harness_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'], receipts={}, logs={}, fixtures={})


def sha(p):
    with Path(p).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def run(args):
    p = subprocess.run(args, capture_output=True, text=True, timeout=45)
    assert p.returncode == 0, (args, p.returncode, p.stderr)
    return p.stdout


def logs(value):
    if isinstance(value, dict):
        for key in ('stdout', 'stderr'):
            if isinstance(value.get(key), str) and Path(value[key]).is_file():
                actual = sha(value[key])
                if key + '_sha256' in value:
                    assert actual == value[key + '_sha256'], value[key]
                J['logs'][value[key]] = actual
        for child in value.values():
            logs(child)
    elif isinstance(value, list):
        for child in value:
            logs(child)


def load(relative, expected='passed'):
    p = ROOT / relative
    j = json.loads(p.read_text())
    assert j['status'] == expected, relative
    J['receipts'][str(p)] = sha(p)
    logs(j)
    return j


def fixture(p, expected=None):
    p = Path(p)
    if str(p) in J['fixtures']:
        return
    s = p.stat()
    actual = sha(p)
    if expected:
        assert actual == expected, p
    J['fixtures'][str(p)] = dict(sha256=actual, bytes=s.st_size, uid=s.st_uid, gid=s.st_gid, mode=oct(stat.S_IMODE(s.st_mode)))


final = load('final-hierarchy-identity/result.json')
assert final['normal_closes'] and len(final['cases']) == 64
assert len(final['commands']) == 108
permission_workers = [r['permission'] for r in final['cases'] if 'permission' in r]
assert len(permission_workers) == 20
for row in permission_workers:
    assert row['owner_before_after_passed'] and row['owner_capabilities_zero']
    assert row['owner_uid'] == row['owner_euid'] == row['owner_gid'] == row['owner_egid'] == 1300
    f = row['foreign']
    assert f['actual_uid'] == f['effective_uid'] == f['actual_gid'] == f['effective_gid'] == 65534
    assert int(f['cap_effective'].split()[1], 16) == 0
    assert f['public_control_read'] and len(f['operations']) == 4
    assert [x['operation'] for x in f['operations']] == ['list', 'read', 'write', 'create']
    assert all(x['result'] == 'denied' and x['errno'] in (1, 13) for x in f['operations'])
for path, expected in final['previous_receipts'].items():
    assert sha(path) == expected
J['final_acceptance'] = dict(scopes=40, full_backing_filesystems=10, observations=64,
                             lifecycle_operations=88, foreign_workers=20, denials=80)
ns_scopes = ns_actions = helper_ops = 0
for fs in ('ext4', 'btrfs', 'xfs', 'apfs', 'ufs1', 'ufs2', 'hammer2', 'exfat', 'zfs', 'ntfs'):
    previous = load(('installed-namespace-ntfs' if fs == 'ntfs' else 'supplement-' + fs) + '/result.json')
    for row in previous['cases']:
        assert row['status'] == 'passed' and not row['mount_remaining']
        assert not os.path.ismount(row['mountpoint'])
        ns = row['namespace']
        assert ns['status'] == 'passed' and ns['worker_exited_zero'] and ns['worker_exit_code'] == 0
        assert len(ns['actions']) == 11 and ns['protected_unchanged'] and not ns['test_directory_remaining']
        assert ns['actual_uid'] == ns['actual_euid'] == ns['actual_gid'] == ns['actual_egid'] == 1300
        ns_scopes += 1
        ns_actions += len(ns['actions'])
        helper_ops += len(row.get('operations', []))
        if fs != 'ntfs':
            assert row['namespace_absent_after_normal_reopen'] and row['protected_before'] == row['protected_after_reopen']
    outer = previous['cases'][0]
    fixture(outer['source'])
    fixture(outer['keyfile'], outer['keyfile_sha256'])
    for row in previous['cases'][1:]:
        fixture(row['passphrase_file'], row['passphrase_sha256'])
assert (ns_scopes, ns_actions) == (40, 440)
J['namespace'] = dict(scopes=ns_scopes, actions=ns_actions, supplement_helper_operations=helper_ops)
permission = load('prepared-ufs2-permission/result-ufs2-v2.json')
row = permission['cases'][0]
assert len(permission['cases']) == 1 and row['status'] == 'passed' and not row['mount_remaining']
assert row['foreign_worker']['exit_code'] == 0 and not row['foreign_worker']['remaining']
assert all(row['foreign'][k] == 65534 for k in ('uid', 'euid', 'gid', 'egid'))
assert len(row['foreign']['operations']) == 4
assert all(x['outcome'] == 'denied' for x in row['foreign']['operations'])
fixture(row['source'])
fixture(row['keyfile'], row['keyfile_sha256'])
J['ufs2_permission'] = dict(cases=1, bytes=Path(row['source']).stat().st_size, foreign_denials=4, worker_exit=0)
assert J['ufs2_permission']['bytes'] == 134217728
build = load('ufs2-candidate/result.json', 'built')
assert build['unit_counts'] == dict(passed=28, failed=0, ignored=0)
for path, expected in build['files'].items():
    assert sha(ROOT / 'ufs2-candidate/source' / path) == expected
for path in ('check.log', 'tests.log', 'build.log'):
    J['logs'][str(ROOT / 'ufs2-candidate' / path)] = sha(ROOT / 'ufs2-candidate' / path)
control = load('ufs2-candidate-repro/result.json', 'passed-no-failure-reproduced')
assert len(control['cases']) == 2 and all(r['daemon_exit'] == r['probe_exit'] == 0 and not r['mount_remaining'] for r in control['cases'])
for row in control['cases']:
    fixture(row['image'], row['closed_sha256'])
    for name in ('daemon.log', 'syscalls.log', 'namespace.json', 'format.log', 'probe.log'):
        p = Path(row['image']).parent / name
        J['logs'][str(p)] = sha(p)
install = load('ufs2-install.json', 'installed')
assert install['sha256'] == build['binary_sha256'] == control['driver_sha256'] == sha('/usr/local/bin/fuse-ufs')
assert sha('/usr/local/libexec/lurker-ufs2-opensuse-20261128/driver-before') == install['old_driver_sha256'] == '6ca60980b0963fe6f73b17098ba197f9fd77548e855d53fe571017812c9a0e63'
J['driver'] = install
fixture(ROOT / 'ufs2-installed-applicability-1/empty/native.img', '4e88d41d9cb4973d18f7626c4bdd420fa769a4781a1f7d04175176ccc5f96f63')
delivery = json.loads((ROOT / 'delivery.json').read_text())
fixture(delivery['package'], delivery['package_sha256'])
J['binaries'] = {}
for name, expected in delivery['binaries'].items():
    binary = PREFIX / 'bin' / name
    assert sha(binary) == expected
    J['binaries'][name] = expected
    for item in (binary, *binary.parents):
        s = item.stat()
        assert s.st_uid == 0 and not s.st_mode & 0o022
J['rpm'] = run(['/usr/bin/rpm', '-q', 'lurker']).strip()
J['rpm_verify'] = run(['/usr/bin/rpm', '-V', 'lurker'])
assert J['rpm'] == 'lurker-0.1.0.20261128.1.ntfscandidate1-1.x86_64' and not J['rpm_verify']
J['helper_capabilities'] = json.loads(run([str(PREFIX / 'bin/lurker-helper'), 'capabilities']))
assert J['helper_capabilities']['protocol_version'] == 3 and J['helper_capabilities']['trusted_privileged_tools']
J['cli_help_sha256'] = hashlib.sha256(run([str(PREFIX / 'bin/lurker'), '--help']).encode()).hexdigest()
old = load('installed-old-open/result.json', 'observed-old-insecure-metadata-preserved-not-privacy-pass')
fixture(old['original'], old['original_sha256'])
fixture(Path(old['original']).parent / 'binary-key.bin', old['keyfile_sha256'])
fresh = load('installed-fresh4/result.json')
for row in fresh['cases']:
    assert row['status'] == 'passed' and not os.path.ismount(row['mountpoint'])
    fixture(row['source'])
    fixture(row['keyfile'], row['keyfile_sha256'])
J['boot'] = Path('/proc/sys/kernel/random/boot_id').read_text().strip()
assert J['boot'] == '2bdca963-ae17-4459-90f5-1a9765f79d29'
J['kernel'] = os.uname().release
J['fstab_sha256'] = sha('/etc/fstab')
assert J['fstab_sha256'] == 'b13773acec214f79fd7cd2fdfcc3eba7b2081a6447886111e256f16589863bb5'
J['mounts'] = run(['/usr/bin/findmnt', '-rn', '-o', 'TARGET,SOURCE,FSTYPE,PROPAGATION'])
assert not any(line.split()[2].startswith('fuse.') for line in J['mounts'].splitlines())
J['loops'] = run(['sudo', '-n', '/usr/sbin/losetup', '-l'])
assert not J['loops'].strip()
J['mappers'] = [p.name for p in Path('/dev/mapper').iterdir()]
assert J['mappers'] == ['control']
J['pools'] = run(['sudo', '-n', '/usr/local/sbin/zpool', 'list', '-H'])
assert not J['pools'].strip()
J['disks'] = run(['/usr/bin/lsblk', '-J', '-o', 'NAME,SERIAL,SIZE,FSTYPE,MOUNTPOINTS'])
J['free_bytes'] = {str(p): shutil.disk_usage(p).free for p in ('/', '/tmp', ROOT)}
# The runner owns its active-job lock until this stage returns; collect the
# post-run lock/process state independently, after remote-test collect is terminal.
J['runner_lock_during_audit'] = Path('/tmp/lurker-matrix-1300/active-job').exists()
root_code = '''import os,json,hashlib,stat
from pathlib import Path
result={'processes':[],'configuration':{},'sessions':{}}
for p in Path('/proc').iterdir():
 if not p.name.isdecimal():continue
 try:
  exe=os.readlink(p/'exe')
  if exe.startswith('/usr/lib/lurker/') or exe in ['/usr/local/bin/fuse-ufs','/usr/local/bin/hammer2-fuse','/usr/local/libexec/lurker-ufs2-opensuse-20261128/candidate-fuse-ufs']:
   result['processes'].append({'pid':int(p.name),'exe':exe,'birth':(p/'stat').read_text()})
 except OSError:pass
for directory in ['/etc/sudoers.d','/etc/polkit-1/rules.d','/etc/systemd/system','/etc/udev/rules.d']:
 for p in Path(directory).rglob('*'):
  if p.is_symlink():result['configuration'][str(p)]={'link':os.readlink(p)}
  elif p.is_file():result['configuration'][str(p)]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'mtime':p.stat().st_mtime}
for directory in ['/run/lurker','/run/user/1300/lurker','/home/adjutant/.local/state/lurker']:
 p=Path(directory)
 result['sessions'][directory]=[str(x) for x in p.rglob('*')] if p.exists() else []
print(json.dumps(result))
'''
J['root_inventory'] = json.loads(run(['sudo', '-n', '/usr/bin/python3', '-c', root_code]))
assert not J['root_inventory']['processes']
J.update(status='passed', raw_logs_rehashed=len(J['logs']), controller_sha256=sha(__file__))
(ROOT / 'final-audit.json').write_text(json.dumps(J, indent=2) + '\n')
print(json.dumps(dict(status=J['status'], scopes=ns_scopes, actions=ns_actions, raw_logs=J['raw_logs_rehashed'], receipt=str(ROOT / 'final-audit.json'))))
