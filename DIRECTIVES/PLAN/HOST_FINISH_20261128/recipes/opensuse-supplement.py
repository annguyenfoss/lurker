#!/usr/bin/env python3
"""Host-scoped supplement using the existing payload and namespace workers."""
import ast
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import secrets
import re
import shutil
import stat
import subprocess
import sys
import time
import traceback

assert os.getuid() == os.geteuid() == 1300
assert os.uname().nodename == 'opensuse-core-01'
OLD = Path('/var/lib/lurker-native-fresh-20261127-data/ntfs-root-candidate-1-20261127')
OUT = Path('/var/lib/lurker-native-fresh-20261127-data/host-finish-20261128-opensuse')
PREFIX = Path('/usr/lib/lurker')
FS = sys.argv[1]
assert FS in ['ext4', 'btrfs', 'xfs', 'apfs', 'ufs1', 'ufs2', 'hammer2', 'exfat', 'zfs']
UFS2_DRIVER_SHA256 = None
if FS == 'ufs2':
    if len(sys.argv) != 3 or not re.fullmatch(r'[0-9a-f]{64}', sys.argv[2]):
        raise SystemExit('UFS2 requires the reviewed remedied driver SHA-256 argument')
    UFS2_DRIVER_SHA256 = sys.argv[2]
    if UFS2_DRIVER_SHA256 == '6ca60980b0963fe6f73b17098ba197f9fd77548e855d53fe571017812c9a0e63':
        raise SystemExit('The retained failing UFS2 driver cannot qualify product supplements')
    driver = Path('/usr/local/bin/fuse-ufs')
    for item in [driver, *driver.parents]:
        info = item.stat()
        assert info.st_uid == 0 and not info.st_mode & 0o022, item
    assert hashlib.sha256(driver.read_bytes()).hexdigest() == UFS2_DRIVER_SHA256
ROOT = OUT / ('supplement-' + FS)
PUBLIC = Path('/tmp/lurker-opensuse-supplement-20261128-' + FS)
ROOT.mkdir(mode=0o700)
PUBLIC.mkdir(mode=0o711)
PUBLIC.chmod(0o711)
HELPER_HASH = 'bbf25ea9e8a871e94c8975b9b2c5a5a02939a6d45e3d71dae5b537714c9a01ee'
NS_HASH = '9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6'
NS = OLD / 'test-mounted-namespace-0071bd8.py'
PAYLOAD = OLD / 'source/scripts/test-filesystem-cli.py'


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


assert sha(PREFIX / 'bin/lurker-helper') == HELPER_HASH
assert sha(NS) == NS_HASH
assert sha(PAYLOAD) == 'd13107882e5e2a769d1541a44db78215d2920a294590c10322b37b87545fd87f'
spec = importlib.util.spec_from_file_location('payload', PAYLOAD)
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)
legacy = OLD / 'permission-runtime-v1.py'
assert sha(legacy) == '15221872dfd18557c728392013e702ed8650b0f1756f88a6fff6215c99f40730'
FOREIGN = next(ast.literal_eval(node.value) for node in ast.parse(legacy.read_text()).body
               if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'foreign_code' for t in node.targets))
J = {'status': 'running', 'filesystem': FS, 'uid': os.geteuid(), 'started': time.time(),
     'boot': Path('/proc/sys/kernel/random/boot_id').read_text().strip(),
     'harness_commit': os.environ['LURKER_TEST_SOURCE_COMMIT'], 'controller_sha256': sha(__file__),
     'product': json.loads((OUT / 'delivery.json').read_text()), 'namespace_sha256': NS_HASH,
     'ufs2_driver_sha256': UFS2_DRIVER_SHA256,
     'cases': [], 'commands': [], 'minimum_free_bytes': {}}


def save():
    h.atomic_json(ROOT / 'result.json', J)


def floor():
    for path in ['/', str(ROOT), '/tmp']:
        free = shutil.disk_usage(path).free
        J['minimum_free_bytes'][path] = min(J['minimum_free_bytes'].get(path, free), free)
        assert free >= (256 * 1024**2 if path == '/tmp' else 2 * 1024**3)
    save()


def run(args, label, data=None, timeout=180):
    floor()
    out = ROOT / (str(len(J['commands'])) + '-' + label + '.stdout')
    err = out.with_suffix('.stderr')
    row = {'arguments': list(map(str, args)), 'stdout': str(out), 'stderr': str(err), 'remaining': True}
    J['commands'].append(row)
    env = dict(os.environ)
    for key in ['LD_PRELOAD', 'LD_LIBRARY_PATH', 'LURKER_BACKEND_DIR', 'LURKER_HELPER',
                'LURKER_USERSPACE_DIR', 'LURKER_FILESYSTEM_HELPER', 'JAVA_TOOL_OPTIONS',
                'JDK_JAVA_OPTIONS', '_JAVA_OPTIONS', 'CLASSPATH']:
        env.pop(key, None)
    with out.open('wb') as stdout, err.open('wb') as stderr:
        p = subprocess.Popen(list(map(str, args)), stdin=subprocess.PIPE if data is not None else subprocess.DEVNULL,
                             stdout=stdout, stderr=stderr, env=env, start_new_session=True)
        row['pid'] = p.pid
        row['process_start'] = Path('/proc/' + str(p.pid) + '/stat').read_text().split(') ', 1)[1].split()[19]
        save()
        if data is not None:
            p.stdin.write(data)
            p.stdin.close()
        deadline = time.monotonic() + timeout
        while p.poll() is None:
            if time.monotonic() > deadline:
                J['unknown_worker'] = row
                save()
                raise RuntimeError('Command deadline: preserve worker and fixture; no forced cleanup')
            floor()
            time.sleep(.2)
    row.update(exit_code=p.returncode, remaining=False, stdout_sha256=sha(out), stderr_sha256=sha(err))
    save()
    assert p.returncode == 0, (label, p.returncode, err.read_text()[-1800:])
    return out.read_bytes()


def helper(row, action):
    body = {'action': action, 'volume_type': row['backend'] if action != 'unmount' else 'auto', 'privilege_mode': 'privileged'}
    if action in ['create', 'mount']:
        body.update(keyfile=row.get('keyfile'), passphrase=Path(row['passphrase_file']).read_text() if row.get('passphrase_file') else None)
    if action == 'create':
        body.update(target=row['source'], source_kind='directory' if row['backend'] in ['gocryptfs', 'cryfs', 'cryptomator'] else 'file',
                    size_gb=None if row.get('passphrase_file') else '1', force=False)
        if row['backend'] == 'luks1':
            body.update(cipher='aes', filesystem=FS)
    elif action == 'mount':
        body.update(source=row['source'], mountpoint=row['mountpoint'], tag=None)
    else:
        body.update(target=row['mountpoint'], tag=None)
    reply = json.loads(run([PREFIX / 'bin/lurker-helper', 'run'], row['name'] + '-' + action, json.dumps(body).encode(), 300))
    assert reply['ok'], reply
    row['operations'].append({'action': action, 'strict_json': True, 'response': reply})
    if action == 'unmount':
        assert not os.path.ismount(row['mountpoint'])
    save()


def identity(row):
    m = Path(row['mountpoint'])
    assert os.path.ismount(m)
    rec = h.linux_mount_record(Path('/proc/self/mountinfo').read_text(), m)
    assert 'rw' in rec['options'] and 'rw' in rec['superblock_options']
    assert 'ro' not in rec['options'] + rec['superblock_options']
    if row['backend'] == 'luks1':
        assert rec['filesystem'] == {'ufs1': 'ufs', 'ufs2': 'fuse.ufs'}.get(FS, FS), rec
        if FS in ['ufs1', 'ufs2']:
            proof = run(['sudo', '-n', '/usr/sbin/blkid', '-p', '-o', 'export', rec['source']], FS + '-layout').decode()
            assert 'TYPE=ufs' in proof.splitlines() and 'VERSION=' + FS[-1] in proof.splitlines()
            row['independent_layout'] = proof
        if FS == 'ufs2':
            code = """import os,json,hashlib
from pathlib import Path
rows=[]
for proc in Path('/proc').iterdir():
 if not proc.name.isdecimal():continue
 try:
  exe=os.readlink(proc/'exe');args=(proc/'cmdline').read_bytes().replace(bytes([0]),b' ').decode(errors='replace')
  if exe=='/usr/local/bin/fuse-ufs' and MOUNT in args and SOURCE in args:
   rows.append({'pid':int(proc.name),'uid':proc.stat().st_uid,'exe':exe,'sha256':hashlib.sha256(Path(exe).read_bytes()).hexdigest(),'command':args,'birth':(proc/'stat').read_text()})
 except OSError:continue
print(json.dumps(rows))
""".replace('MOUNT', repr(str(m))).replace('SOURCE', repr(rec['source']))
            drivers = json.loads(run(['sudo', '-n', '/usr/bin/python3', '-c', code], 'ufs2-provider'))
            assert len(drivers) == 1 and drivers[0]['sha256'] == UFS2_DRIVER_SHA256
            assert drivers[0]['uid'] == 0
            row.setdefault('driver_observations', []).append(drivers[0])
    else:
        assert rec['filesystem'].startswith('fuse'), rec
        backing = h.linux_mount_record(Path('/proc/self/mountinfo').read_text(), Path(row['source']))
        assert backing['mount_id'] == J['outer_identity']['mount']['mount_id']
        row['backing_identity'] = backing
        engine = PREFIX / 'libexec/lurker/backends' / row['backend']
        if row['backend'] == 'cryptomator':
            engine /= 'runtime/bin/java'
        found = []
        for proc in Path('/proc').iterdir():
            if not proc.name.isdecimal():
                continue
            try:
                exe = os.readlink(proc / 'exe')
                args = (proc / 'cmdline').read_bytes().replace(b'\0', b' ').decode(errors='replace')
                if exe == str(engine.resolve()) and row['source'] in args and str(m) in args:
                    assert proc.stat().st_uid == 1300
                    found.append({'pid': int(proc.name), 'executable': exe, 'sha256': sha(exe), 'start': (proc / 'stat').read_text().split(') ', 1)[1].split()[19]})
            except OSError:
                continue
        assert found, row['backend']
        row['engines'] = found
    s = m.stat()
    return {'mount': rec, 'uid': s.st_uid, 'gid': s.st_gid, 'mode': oct(stat.S_IMODE(s.st_mode)), 'fsid': os.statvfs(m).f_fsid}


def protected(row, expected):
    m = Path(row['mountpoint'])
    result = {}
    for name, content in expected.items():
        p = m / 'Lurker payload' / name
        s = p.stat()
        result[name] = {'sha256': sha(p), 'uid': s.st_uid, 'gid': s.st_gid, 'mode': stat.S_IMODE(s.st_mode)}
        assert result[name]['sha256'] == hashlib.sha256(content).hexdigest()
    return result


control = PUBLIC / 'traversal-control.txt'
control.write_bytes(b'Unrelated uid can traverse the candidate test ancestors.\n')
control.chmod(0o644)


def privacy(row):
    m = Path(row['mountpoint'])
    name = 'owner-probe-' + secrets.token_hex(8)
    value = b'Owner I/O before and after foreign refusals.\n'
    assert os.getuid() == os.geteuid() == 1300
    assert int(next(l.split()[1] for l in Path('/proc/self/status').read_text().splitlines() if l.startswith('CapEff:')), 16) == 0
    list(m.iterdir())
    with (m / name).open('xb') as stream:
        stream.write(value)
        stream.flush()
        os.fsync(stream.fileno())
    assert (m / name).read_bytes() == value
    cfg = {'mountpoint': str(m), 'public_control': str(control), 'probe': name, 'create': name + '.foreign'}
    data = run(['sudo', '-n', '-u', 'nobody', '/usr/bin/python3', '-'], 'foreign-' + row['name'], FOREIGN.replace('CFG', repr(json.dumps(cfg))).encode(), 45)
    proof = json.loads(data.splitlines()[-1])
    result = {'owner_uid': os.geteuid(), 'owner_capabilities_zero': True, 'foreign': proof, 'command': J['commands'][-1]}
    assert proof['status'] == 'passed'
    assert (m / name).read_bytes() == value and not (m / (name + '.foreign')).exists()
    with (m / name).open('ab') as stream:
        stream.write(b'Owner append.\n')
        stream.flush()
        os.fsync(stream.fileno())
    (m / (name + '.owner-after')).write_bytes(b'Owner can still create.\n')
    assert (m / (name + '.owner-after')).read_bytes() == b'Owner can still create.\n'
    result['owner_before_after_passed'] = True
    return result


def qualify(row):
    expected = h.load_payload(Path('/var/tmp/lurker-native-fresh-20261127-opensuse/payload'))
    helper(row, 'create')
    for phase in ['write', 'append', 'verify']:
        helper(row, 'mount')
        row.setdefault('identities', []).append(identity(row))
        row.setdefault('payload', []).append(h.bounded_payload_call(lambda: h.payload_phase(Path(row['mountpoint']), expected, phase, None, row['backend'], Path(row['source'])), 45))
        if phase == 'append':
            expected['page.txt'] += h.APPEND
            expected['second.txt'] = h.SECOND
        if phase != 'verify':
            helper(row, 'unmount')
    row['protected_before'] = h.bounded_payload_call(lambda: protected(row, expected), 45)
    rec = identity(row)['mount']
    receipt = ROOT / (row['name'] + '-namespace.json')
    run(['/usr/bin/python3', NS, row['mountpoint'], '--expect-mount-id', rec['mount_id'],
         '--expect-source', rec['source'], '--expect-fstype', rec['filesystem'], '--expect-euid', '1300',
         '--receipt', receipt, '--protect-tree', 'Lurker payload', '--timeout', '45'], row['name'] + '-namespace', timeout=60)
    ns = json.loads(receipt.read_text())
    row['namespace'] = ns
    save()
    assert ns['status'] == 'passed' and ns['worker_exited_zero'] and len(ns['actions']) == 11 and ns['protected_unchanged']
    assert not ns.get('worker_remaining') and not ns['test_directory_remaining']
    # Only the uncovered representative permissions are repeated.
    if FS in ['xfs', 'apfs', 'ufs1', 'hammer2']:
        row['permission'] = h.bounded_payload_call(lambda: privacy(row), 60)
        J['commands'].append(row['permission']['command'])
        save()
    helper(row, 'unmount')
    helper(row, 'mount')
    row['reopened_identity'] = identity(row)
    m = Path(row['mountpoint'])
    assert not (m / Path(ns['test_directory']).name).exists()
    row['protected_after_reopen'] = h.bounded_payload_call(lambda: protected(row, expected), 45)
    assert row['protected_before'] == row['protected_after_reopen']
    row['namespace_absent_after_normal_reopen'] = True
    helper(row, 'unmount')
    row.update(status='passed', mount_remaining=False)
    save()


save()
try:
    key = ROOT / 'binary-key.bin'
    key.write_bytes(b'\0\xff\n\r' + secrets.token_bytes(252))
    key.chmod(0o600)
    outer = {'name': 'native-' + FS, 'backend': 'luks1', 'source': str(ROOT / 'vault.img'),
             'keyfile': str(key), 'keyfile_sha256': sha(key), 'mountpoint': str(PUBLIC / 'native'), 'operations': []}
    Path(outer['mountpoint']).mkdir(mode=0o700)
    J['cases'].append(outer)
    qualify(outer)
    helper(outer, 'mount')
    J['outer_identity'] = identity(outer)
    cipher_parent = Path(outer['mountpoint']) / 'supplement-ciphertexts'
    cipher_parent.mkdir(mode=0o700)
    for backend in ['gocryptfs', 'cryfs', 'cryptomator']:
        password = ROOT / (backend + '-credential')
        password.write_text('Supplement 密碼 9!' + secrets.token_urlsafe(24))
        password.chmod(0o600)
        row = {'name': backend + '-on-' + FS, 'backend': backend, 'source': str(cipher_parent / backend),
               'passphrase_file': str(password), 'passphrase_sha256': sha(password),
               'mountpoint': str(PUBLIC / backend), 'operations': []}
        Path(row['mountpoint']).mkdir(mode=0o700)
        J['cases'].append(row)
        qualify(row)
    helper(outer, 'unmount')
    J.update(status='passed', finished=time.time())
    save()
    print(json.dumps({'status': 'passed', 'filesystem': FS, 'scopes': 4, 'actions': 44, 'receipt': str(ROOT / 'result.json')}))
except BaseException as error:
    J.update(status='failed-preserved', error=repr(error), traceback=traceback.format_exc())
    if hasattr(error, 'worker'):
        J['unknown_worker'] = error.worker
    for row in J['cases']:
        row['mount_remaining'] = os.path.ismount(row['mountpoint'])
    save()
    raise
