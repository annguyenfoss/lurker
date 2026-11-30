#!/usr/bin/env python3
"""Narrow full-hierarchy persistence and missing GID acceptance on retained fixtures.

Reuses the reviewed supplement I/O, subprocess and permission procedures. It
never creates/reformats a volume or repeats namespace actions.
"""
import ast
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import secrets
import shutil
import stat
import subprocess
import sys
import time
import traceback

assert os.uname().nodename == 'opensuse-core-01' and os.getuid() == os.geteuid() == os.getgid() == os.getegid() == 1300
OUT = Path('/var/lib/lurker-native-fresh-20261127-data/host-finish-20261128-opensuse')
OLD = Path('/var/lib/lurker-native-fresh-20261127-data/ntfs-root-candidate-1-20261127')
PREFIX = Path('/usr/lib/lurker')
ROOT = OUT / 'final-hierarchy-identity'
ROOT.mkdir(mode=0o700)
J = dict(status='running', source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'],
         actual_uid=os.getuid(), actual_euid=os.geteuid(), actual_gid=os.getgid(), actual_egid=os.getegid(),
         boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip(), cases=[], commands=[],
         previous_receipts={}, minimum_free_bytes={})


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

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
    result = {'owner_uid': os.getuid(), 'owner_euid': os.geteuid(), 'owner_gid': os.getgid(), 'owner_egid': os.getegid(), 'owner_capabilities_zero': True, 'foreign': proof, 'command': J['commands'][-1]}
    assert proof['status'] == 'passed'
    assert proof['actual_uid'] == proof['effective_uid'] == proof['actual_gid'] == proof['effective_gid'] == 65534
    assert (m / name).read_bytes() == value and not (m / (name + '.foreign')).exists()
    with (m / name).open('ab') as stream:
        stream.write(b'Owner append.\n')
        stream.flush()
        os.fsync(stream.fileno())
    (m / (name + '.owner-after')).write_bytes(b'Owner can still create.\n')
    assert (m / (name + '.owner-after')).read_bytes() == b'Owner can still create.\n'
    result['owner_before_after_passed'] = True
    return result

assert sha(PREFIX / 'bin/lurker-helper') == 'bbf25ea9e8a871e94c8975b9b2c5a5a02939a6d45e3d71dae5b537714c9a01ee'
assert sha(PREFIX / 'bin/lurker') == '6ee98ef6920c24f353f6391a8071373f56a90b727f430b773b25eba39d4f9642'
for binary in (PREFIX / 'bin/lurker-helper', PREFIX / 'bin/lurker'):
    for item in (binary, *binary.parents):
        st = item.stat()
        assert st.st_uid == 0 and not st.st_mode & 0o022
payload = OLD / 'source/scripts/test-filesystem-cli.py'
assert sha(payload) == 'd13107882e5e2a769d1541a44db78215d2920a294590c10322b37b87545fd87f'
spec = importlib.util.spec_from_file_location('payload', payload)
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)
legacy = OLD / 'permission-runtime-v1.py'
assert sha(legacy) == '15221872dfd18557c728392013e702ed8650b0f1756f88a6fff6215c99f40730'
FOREIGN = next(ast.literal_eval(n.value) for n in ast.parse(legacy.read_text()).body
               if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'foreign_code' for t in n.targets))
assert FOREIGN.count("'effective_uid':os.geteuid(),") == 1
FOREIGN = FOREIGN.replace("'effective_uid':os.geteuid(),", "'effective_uid':os.geteuid(),'actual_gid':os.getgid(),'effective_gid':os.getegid(),")
FOREIGN = FOREIGN.replace('assert os.getuid()==os.geteuid()==65534', 'assert os.getgid()==os.getegid()==65534;assert os.getuid()==os.geteuid()==65534')
J['controller_sha256'] = sha(__file__)
J['derived_foreign_worker_sha256'] = hashlib.sha256(FOREIGN.encode()).hexdigest()


def request(row, action):
    assert action in ('mount', 'unmount')
    if action == 'mount':
        if row.get('keyfile'):
            assert sha(row['keyfile']) == row['keyfile_sha256']
        if row.get('passphrase_file'):
            assert sha(row['passphrase_file']) == row['passphrase_sha256']
    if row.get('frontend') == 'cli':
        args = [PREFIX / 'bin/lurker', action, '--type', 'auto', '--color=never']
        if action == 'mount':
            assert row.get('keyfile') and not row.get('passphrase_file')
            args += ['--key-file', row['keyfile'], row['source'], row['mountpoint']]
        else:
            args += [row['mountpoint']]
        run(args, row['name'] + '-' + action)
    else:
        body = dict(action=action, volume_type=row['backend'] if action == 'mount' else 'auto', privilege_mode='privileged', tag=None)
        if action == 'mount':
            body.update(source=row['source'], mountpoint=row['mountpoint'], keyfile=row.get('keyfile'),
                        passphrase=Path(row['passphrase_file']).read_text() if row.get('passphrase_file') else None)
        else:
            body['target'] = row['mountpoint']
        reply = json.loads(run([PREFIX / 'bin/lurker-helper', 'run'], row['name'] + '-' + action, json.dumps(body).encode()))
        assert reply['ok'], reply
    assert os.path.ismount(row['mountpoint']) == (action == 'mount')


def inspect(row, outer=None):
    m = Path(row['mountpoint'])
    assert os.path.ismount(m)
    rec = h.linux_mount_record(Path('/proc/self/mountinfo').read_text(), m)
    assert rec['mountpoint'] == str(m) and 'rw' in rec['options'] and 'rw' in rec['superblock_options']
    old = row.get('reopened_identity', row.get('native_before', {}))
    assert rec['filesystem'] == old['mount']['filesystem']
    st = m.stat()
    for key, value in [('uid', st.st_uid), ('gid', st.st_gid), ('mode', oct(stat.S_IMODE(st.st_mode)))]:
        assert value == old[key], (key, value, old[key])
    proof = dict(name=row['name'], mount=rec, root=dict(uid=st.st_uid, gid=st.st_gid, mode=oct(stat.S_IMODE(st.st_mode))), protected={})
    if outer is not None:
        backing = h.linux_mount_record(Path('/proc/self/mountinfo').read_text(), Path(row['source']))
        assert backing['mount_id'] == outer['mount']['mount_id']
        proof['backing'] = backing
    ns = row.get('namespace')
    if ns:
        assert ns['status'] == 'passed' and ns['worker_exited_zero']
        assert not Path(ns['test_directory']).exists()
        proof['namespace_absent'] = True
        for name, expected in ns['protected_before'].items():
            p = m / name
            st = p.stat()
            got = dict(sha256=sha(p), bytes=st.st_size, uid=st.st_uid, gid=st.st_gid, mode=oct(stat.S_IMODE(st.st_mode)))
            assert got == expected, (row['name'], name, got, expected)
            proof['protected'][name] = got
    else:
        for name, expected in row['verify_sha256'].items():
            proof['protected'][name] = sha(m / 'Lurker payload' / name)
            assert proof['protected'][name] == expected
    return proof


def load(path):
    data = json.loads(path.read_text())
    assert data['status'] == 'passed'
    J['previous_receipts'][str(path)] = sha(path)
    return data


try:
    for fs in ('ext4', 'btrfs', 'xfs', 'apfs', 'ufs1', 'hammer2', 'exfat', 'zfs', 'ufs2', 'ntfs'):
        previous = load(OUT / ('installed-namespace-ntfs' if fs == 'ntfs' else 'supplement-' + fs) / 'result.json')
        rows = previous['cases']
        assert len(rows) == 4 and all(not os.path.ismount(r['mountpoint']) for r in rows)
        global_control = Path(rows[0]['mountpoint']).parent / 'traversal-control.txt'
        control = global_control
        # NTFS namespace has no permission rerun here; its four fresh-create
        # frontends are checked separately below.
        outer = rows[0]
        request(outer, 'mount')
        backing = h.bounded_payload_call(lambda: inspect(outer), 45)
        J['cases'].append(dict(filesystem=fs, role='native-after-full-close', proof=backing))
        save()
        for row in rows:
            if row is not outer:
                request(row, 'mount')
            proof = h.bounded_payload_call(lambda: inspect(row, backing if row is not outer else None), 45)
            entry = dict(filesystem=fs, role='inner' if row is not outer else 'native', proof=proof)
            if fs in ('xfs', 'apfs', 'ufs1', 'hammer2'):
                entry['permission'] = h.bounded_payload_call(lambda: privacy(row), 60)
                J['commands'].append(entry['permission']['command'])
            J['cases'].append(entry)
            save()
            if row is not outer:
                request(row, 'unmount')
        J['cases'].append(dict(filesystem=fs, role='native-after-folder-work', proof=h.bounded_payload_call(lambda: inspect(outer), 45)))
        request(outer, 'unmount')
        save()
    fresh = load(OUT / 'installed-fresh4/result.json')
    control = Path(fresh['cases'][0]['mountpoint']).parents[1] / 'traversal-control.txt'
    assert control.read_bytes() == b'Unrelated uid can traverse the candidate test ancestors.\n'
    for row in fresh['cases']:
        assert not os.path.ismount(row['mountpoint'])
        # Preserve the original frontend and expected root metadata.
        row['native_before'] = dict(mount=row['verify_mount'], uid=row['initial_root_metadata']['uid'],
                                    gid=row['initial_root_metadata']['gid'], mode=row['initial_root_metadata']['mode'])
        request(row, 'mount')
        proof = h.bounded_payload_call(lambda: inspect(row), 45)
        permission = h.bounded_payload_call(lambda: privacy(row), 60)
        J['commands'].append(permission['command'])
        J['cases'].append(dict(filesystem='ntfs', role='fresh4-identity', frontend=row['frontend'], proof=proof, permission=permission))
        request(row, 'unmount')
        save()
    assert all(sha(path) == value for path, value in J['previous_receipts'].items())
    J.update(status='passed', normal_closes=True, finished=time.time())
    save()
    print(json.dumps(dict(status=J['status'], cases=len(J['cases']), receipt=str(ROOT / 'result.json'))))
except BaseException:
    J.update(status='failed-preserved', traceback=traceback.format_exc())
    save()
    raise
