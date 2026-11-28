"""Matched installed-Lurker/native NTFS+CryFS close diagnosis on two clones.

Run serially after original ZFS qualification. Original NTFS images/receipts are
untouched. Native case invokes the same installed NTFS/CryFS engines directly,
with identical UID, policy, flags, payload and namespace workload. No force.
"""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import pwd
import shutil
import stat
import subprocess
import sys
import time
import uuid

C = Path(__file__).parent
BASE = Path('/srv/lurker-lkl-native-20261127')
OLD = BASE / 'namespace-supplement-8e-20261127'
D = BASE / 'ntfs-close-diagnosis-03'
T = Path('/tmp/lurker-ntfs-close-03')
P = Path('/opt/lurker-native-fresh-20261127-netbsd/installed-8e09ac8')
B = P / 'bin/lurker'
ENGINE = P / 'libexec/lurker/backends/cryfs'
mode = sys.argv[1]
followup = sys.argv[2:3] in [['--followup-idle'], ['--followup-delay'], ['--followup-immediate'], ['--followup-stock'], ['--followup-candidate']]
if followup:
    label = sys.argv[2].removeprefix('--followup-')
    assert mode == ('cli' if label == 'candidate' else 'native')
    D = BASE / 'netbsd-close-04' / ('ntfs-' + label)
    T = Path('/tmp/lurker-close-04') / ('ntfs-' + label)
    if label == 'candidate':
        artifact = json.loads((C / 'candidate.json').read_text())
        P = Path(artifact['prefix']); B = P / 'bin/lurker'; ENGINE = P / 'libexec/lurker/backends/cryfs'
    if label == 'stock':
        os.environ['LD_LIBRARY_PATH'] = str(C / 'stock-libs')
assert mode in ['cli', 'native']
resume = sys.argv[2:] == ['--resume-mounted']
inspect_vnodes = sys.argv[2:] == ['--inspect-vnodes-last']
reuse_closed = sys.argv[2:] == ['--resume-native-closed'] or inspect_vnodes or (followup and sys.argv[3:] == ['--resume-native-closed'])
assert not sys.argv[2:] or (resume and mode == 'cli') or (reuse_closed and mode == 'native') or followup
receipt_name = 'native-vnodes' if inspect_vnodes else mode
r = dict(mode=mode, status='running', operations=[], cycles=[], product_prefix=str(P))


def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def save():
    tmp = D / (receipt_name + '.tmp')
    with tmp.open('w') as f:
        json.dump(r, f, indent=2)
        f.write('\n')
        f.flush()
        os.fsync(f.fileno())
    tmp.replace(D / (receipt_name + '.json'))


def cmd(argv, secret=None, check=True):
    p = subprocess.run(list(map(str, argv)), input=secret, text=True,
                       capture_output=True, timeout=90)
    q = dict(argv=list(map(str, argv)), rc=p.returncode,
             stdout=p.stdout, stderr=p.stderr, utc=time.time())
    r['operations'].append(q)
    save()
    if check:
        assert p.returncode == 0, q
    return q


def user(function):
    def child():
        who = pwd.getpwuid(1300)
        os.setgroups([1300]); os.setgid(1300); os.setuid(1300)
        os.environ.update(HOME=who.pw_dir, USER=who.pw_name, LOGNAME=who.pw_name,
                          TMPDIR=str(U), LURKER_BACKEND_DIR=str(P / 'libexec/lurker/backends'),
                          CRYFS_FRONTEND='noninteractive', CRYFS_NO_UPDATE_CHECK='1',
                          CRYFS_LOCAL_STATE_DIR=str(U / 'local-state'))
        assert os.getuid() == os.geteuid() == 1300
        return function()
    return h.bounded_payload_call(child, 150)


def cli(action, operands, inner=False, trace=False):
    argv = [str(B), action, '--type', 'cryfs' if inner else 'cgd',
            '--color=never', *map(str, operands)]
    if trace:
        argv = ['/usr/bin/ktrace', '-i', '-t', 'cn', '-f', str(case / 'close.ktrace'), *argv]
    log = (U if inner else case) / ('cli-' + str(time.time_ns()) + '.log')
    if inner:
        q = user(lambda: h.terminal(argv, inner_secret, 120, log))
    else:
        os.environ['SUDO_UID'] = '1300'; os.environ['SUDO_GID'] = '1300'
        try:
            q = h.terminal(argv, secret, 120, log)
        finally:
            os.environ.pop('SUDO_UID', None); os.environ.pop('SUDO_GID', None)
    r['operations'].append(dict(action=action, inner=inner, argv=argv, log=str(log), **q))
    save()
    assert not q['timed_out']
    return q['exit_code']


def identity(target):
    return json.loads(cmd([C / 'mount-identity', target])['stdout'])


def workload(target, protected, name, remove):
    before = identity(target)
    value = user(lambda: (ns.remove_unique if remove else ns.check)(target, name, protected))
    assert identity(target) == before
    return dict(native=before, result=value)


def native_inner_mount():
    # Create the actual direct child from root with child credential drop. Its
    # stdin is a pipe, while argv contains only public paths/flags.
    def drop():
        os.setgroups([1300]); os.setgid(1300); os.setuid(1300)
    env = dict(os.environ, HOME=pwd.getpwuid(1300).pw_dir, TMPDIR=str(U),
               CRYFS_FRONTEND='noninteractive', CRYFS_NO_UPDATE_CHECK='1',
               CRYFS_LOCAL_STATE_DIR=str(U / 'local-state'))
    output = (U / ('native-' + str(time.time_ns()) + '.log')).open('wb')
    p = subprocess.Popen([str(ENGINE), '--foreground', str(vault), str(inner)],
                         stdin=subprocess.PIPE, stdout=output, stderr=output,
                         env=env, preexec_fn=drop, start_new_session=True)
    p.stdin.write((inner_secret + '\n').encode()); p.stdin.close()
    deadline = time.monotonic() + 30
    while True:
        q = subprocess.run([str(C / 'mount-identity'), str(inner)], capture_output=True, text=True, timeout=5)
        current = json.loads(q.stdout) if q.returncode == 0 else {}
        if current.get('target') == str(inner) and current.get('type', '').startswith('puffs|cryfs@'): break
        assert p.poll() is None, 'direct CryFS exited before mounting'
        assert time.monotonic() < deadline, 'direct CryFS mount deadline'
        time.sleep(.05)
    return p, output


def vnode_snapshot(tag):
    # Explicit final-stage diagnostic: pstat reads kernel vnode structures.
    # No kernel writes, module/debugger injection or novel kernel code.
    path = case / ('vnodes-' + tag + '.txt')
    assert not path.exists()
    with path.open('wb') as f:
        p = subprocess.run(['/usr/sbin/pstat', '-vn'], stdout=f, stderr=subprocess.PIPE, timeout=30)
    selected = []
    selecting = False
    for line in path.read_text(errors='replace').splitlines():
        if line.startswith('*** MOUNT'):
            selecting = str(outer) in line
        if selecting:
            selected.append(line)
    r['vnodes_' + tag] = dict(path=str(path), sha256=sha(path), rc=p.returncode,
                              stderr=p.stderr.decode(errors='replace'), target_section=selected)
    save()


def idle():
    for argv in [['/sbin/cgdconfig', '-lv'], ['/usr/sbin/vndconfig', '-l']]:
        assert all('not in use' in s for s in cmd(argv)['stdout'].splitlines())


assert os.getuid() == 0 and sys.flags.optimize == 0
os.umask(0o077)
for p in [Path(__file__).absolute(), *Path(__file__).absolute().parents]:
    s = p.lstat(); assert s.st_uid == 0 and not s.st_mode & 0o022 and not stat.S_ISLNK(s.st_mode)
for name, want in [('test-filesystem-cli.py', '540a21224474a8be240a314bb4dae67eaf1011434a5eec446b586bad586a50a1'), ('namespace_ops.py', '52e75304efc3a1d47701e502a4d3b8972a1dc2419613bd6088babdc7ab070b36')]:
    assert sha(C / name) == want
    spec = importlib.util.spec_from_file_location(name, C / name)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    globals()['h' if name.startswith('test-') else 'ns'] = m
assert sha(B) == (artifact['files']['bin/lurker'] if followup and label == 'candidate' else '29c16368727ff1d776c9d32d133af85142ff8288cb83808ccc86327209ab1ba7')
assert sha(ENGINE) == 'e1b3f3c9663acdf3c933e0d40dbb352ccd279ac28b7b8cd135ee2413a8b5c7e8'
assert json.loads((BASE / 'host-finish-20261128-zfs-03/reboot-finish.json').read_text())['status'] == 'passed-configured-encrypted-CGD-shutdown-reboot-no-force'
assert json.loads(Path('/tmp/lurker-matrix-1300/active-job/owner.json').read_text())['session'] == ('netbsd-close-20261128-04' if followup else 'netbsd-finish-20261128-03')
if inspect_vnodes:
    ordinary = json.loads((BASE / 'namespace-supplement-03-20261128/result.json').read_text())
    assert ordinary['status'] == 'passed-six-CGD-five-CryFS-namespace-supplements' and ordinary['policy_restored']
if not D.exists():
    D.mkdir(mode=0o711); D.chmod(0o711); T.mkdir(mode=0o711); T.chmod(0o711)
case = D / mode; mountdir = T / mode
outer = mountdir / 'outer'; inner = mountdir / 'inner'; U = D / (mode + '-user')
if reuse_closed:
    prior = D / ('native-attempt-' + str(time.time_ns()) + '.json')
    prior.write_bytes((D / 'native.json').read_bytes()); r = json.loads(prior.read_text())
    assert (r['status'] == 'failed-preserved' and not r['cycles']) or (inspect_vnodes and r['status'] == 'completed-diagnosis')
    r = dict(mode=mode, status='repeating-native-close-with-vnode-evidence', operations=[], cycles=[],
             seed_sha256=sha(case / 'outer.img'), previous_attempt=dict(path=str(prior), sha256=sha(prior)))
elif resume:
    prior = D / ('cli-attempt-' + str(time.time_ns()) + '.json')
    prior.write_bytes((D / 'cli.json').read_bytes()); r = json.loads(prior.read_text())
    assert r['mode'] == 'cli' and r['status'] == 'failed-preserved' and not r['cycles']
    r['previous_attempt'] = dict(path=str(prior), sha256=sha(prior), error=r.pop('error'))
    r['status'] = 'resuming-after-namespace-prefix-guard'
else:
    assert not case.exists(); case.mkdir(mode=0o700)
    mountdir.mkdir(mode=0o711); mountdir.chmod(0o711)
    for p in [outer, inner]:
        p.mkdir(mode=0o700); os.chown(p, 1300, 1300)
    U.mkdir(mode=0o700); os.chown(U, 1300, 1300)
old = json.loads((OLD / 'result.json').read_text()); row = next(x for x in old['cases'] if x['filesystem'] == 'ntfs')
secret = (OLD / 'ntfs/fixture-password').read_text().strip()
inner_secret = (OLD / 'ntfs/cryfs-password').read_text().strip()
source = case / 'outer.img'; params = case / 'outer.img.cgdparams'
assert sha(OLD / 'ntfs/outer.img') == row['closed_source_sha256']
if not resume and not reuse_closed:
    for src, dst in [(OLD / 'ntfs/outer.img', source), (OLD / 'ntfs/outer.img.cgdparams', params)]:
        shutil.copyfile(src, dst); os.chown(dst, 1300, 1300); dst.chmod(0o600); assert sha(src) == sha(dst)
    r['seed_sha256'] = sha(source)
protected = row['CGD_reopen_absence']['result']['protected_sha256']
inner_protected = row['CryFS_reopen_absence']['result']['protected_sha256']
vault = outer / '.namespace-cryfs-fd0a1108f0ec49b3ba19dc9f823ef696'
node = Path('/dev/putter'); policy = dict(usermount=cmd(['/sbin/sysctl', '-n', 'vfs.generic.usermount'])['stdout'].strip(), uid=node.stat().st_uid, gid=node.stat().st_gid, mode=stat.S_IMODE(node.stat().st_mode), inode=node.stat().st_ino)
r['policy_before'] = policy
try:
    if not resume: idle()
    else:
        assert identity(outer) == r['outer_identity']
        current_inner = identity(inner)
        assert current_inner['type'].startswith('puffs|cryfs@') and current_inner['owner'] == 1300
        records = [json.loads(p.read_text()) for p in Path('/var/run/lurker-bsd').glob('*.json')]
        owned = [x for x in records if x['source'] == str(source)]
        assert len(owned) == 1 and owned[0]['identity'] == dict(dev=source.stat().st_dev, ino=source.stat().st_ino)
        assert owned[0]['mapped'] == '/dev/cgd0d' and owned[0]['backing'] == '/dev/vnd0d'
        assert sha(params) == row['params_sha256']
        r['resume_native_maps'] = [cmd(['/sbin/cgdconfig', '-lv']), cmd(['/usr/sbin/vndconfig', '-lv'])]
    os.chown(node, 0, 1300); node.chmod(0o660); cmd(['/sbin/sysctl', '-w', 'vfs.generic.usermount=1'])
    if resume: pass
    elif mode == 'cli':
        assert cli('mount', [source, outer]) == 0
    else:
        cmd(['/usr/sbin/vndconfig', '-c', 'vnd0', source])
        cmd(['/sbin/cgdconfig', '-p', '/dev/rcgd0d', '/dev/vnd0d', params], secret + '\n')
        # Same installed native NTFS engine, options and privilege as Lurker.
        p = subprocess.run(['/usr/pkg/bin/ntfs-3g', '-o', 'rw,uid=1300,gid=1300,umask=077', '/dev/cgd0a', str(outer)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True, timeout=30)
        assert p.returncode == 0
    deadline = time.monotonic() + 10
    while True:
        observed = identity(outer)
        if observed.get('target') == str(outer) and observed.get('source') == '/dev/cgd0a':
            break
        assert time.monotonic() < deadline, 'native NTFS mount readiness deadline'
        time.sleep(.05)
    r['outer_identity'] = observed
    assert r['outer_identity']['source'] == '/dev/cgd0a' and r['outer_identity']['type'] == 'puffs|perfuse|fuseblk'
    if followup and label == 'stock':
        r['stock_ldd'] = cmd(['/usr/bin/ldd', '/usr/pkg/bin/ntfs-3g'])
        lines = cmd(['/bin/ps','-axww','-o','pid,args'])['stdout'].splitlines()
        for line in lines:
            if str(outer) in line and ('ntfs-3g ' in line or 'perfused' in line):
                cmd(['/usr/bin/pmap', line.split()[0]])
    name = '.namespace-delete-' + uuid.uuid4().hex
    for i in range(0 if followup and label == 'idle' else 3):
        if resume and i == 0: pass
        elif mode == 'cli': assert cli('mount', [vault, inner], True) == 0
        else: process, output = native_inner_mount()
        if followup and label == 'stock':
            r['stock_inner_identity'] = identity(inner); save()
        proof = workload(inner, inner_protected, name, i == 1)
        if mode == 'cli': assert cli('unmount', [inner], True) == 0
        else:
            assert user(lambda: dict(rc=subprocess.run(['/sbin/umount', str(inner)], capture_output=True, timeout=30).returncode))['rc'] == 0
            assert process.wait(timeout=20) == 0; output.close()
        r['cycles'].append(proof); save()
    if not (followup and label == 'idle'):
        r['outer_protected'] = workload(outer, protected, row['CGD_reopen_absence']['result']['absent'], False)
    if followup and label == 'delay':
        r['pre_first_close_delay_seconds'] = 5
        save(); time.sleep(5)
    if inspect_vnodes: vnode_snapshot('before-close')
    if mode == 'cli': rc = cli('unmount', [outer], trace=True)
    else: rc = cmd(['/usr/bin/ktrace', '-i', '-t', 'cn', '-f', case / ('close-vnodes.ktrace' if inspect_vnodes else 'close.ktrace'), '/sbin/umount', outer], check=False)['rc']
    r['first_close_rc'] = rc; save()
    if rc:
        if inspect_vnodes: vnode_snapshot('after-busy')
        r['busy_fstat'] = cmd(['/usr/bin/fstat', '-f', outer])
        r['busy_processes'] = cmd(['/bin/ps', '-axww', '-o', 'pid,ppid,uid,lstart,args'])
        r['busy_identity'] = identity(outer)
        r['retry_rc'] = cli('unmount', [outer]) if mode == 'cli' else cmd(['/sbin/umount', outer], check=False)['rc']
        assert r['retry_rc'] == 0, 'normal close retry failed; preserve fixture'
    if mode == 'native':
        cmd(['/sbin/cgdconfig', '-u', '/dev/rcgd0d']); cmd(['/usr/sbin/vndconfig', '-u', 'vnd0'])
    idle(); r['status'] = 'completed-diagnosis'; r['closed_sha256'] = sha(source)
except BaseException as e:
    r.update(status='failed-preserved', error=repr(e)); save()
    if followup and label == 'stock' and 'stock_inner_identity' in r:
        assert identity(inner) == r['stock_inner_identity']
        assert user(lambda: dict(rc=subprocess.run(['/sbin/umount', str(inner)],capture_output=True,timeout=30).returncode))['rc'] == 0
        r['stock_cleanup_backend_exit'] = process.wait(timeout=20); output.close()
        assert r['stock_cleanup_backend_exit'] == 0
        assert identity(outer) == r['outer_identity']
        r['stock_cleanup_first_outer'] = cmd(['/sbin/umount', outer],check=False)['rc']
        if r['stock_cleanup_first_outer']:
            assert identity(outer) == r['outer_identity']
            assert cmd(['/sbin/umount', outer],check=False)['rc'] == 0
        cmd(['/sbin/cgdconfig','-u','/dev/rcgd0d']); cmd(['/usr/sbin/vndconfig','-u','vnd0']); idle()
        r['stock_cleanup'] = 'ordinary unmount and natural exit; maps idle; workload failure retained'
        save()
    raise
finally:
    assert node.stat().st_ino == policy['inode']
    os.chown(node, policy['uid'], policy['gid']); node.chmod(policy['mode'])
    cmd(['/sbin/sysctl', '-w', 'vfs.generic.usermount=' + policy['usermount']])
    r['final_mounts'] = cmd(['/sbin/mount']); save()
    print(json.dumps(dict(status=r['status'], mode=mode, first_close_rc=r.get('first_close_rc'), receipt=str(D / (receipt_name + '.json')))))
