#!/usr/bin/env python3
"""Fresh encrypted backing qualification; failed/unknown layers stay retained."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import secrets
import stat
import subprocess
import sys
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--filesystem', required=True,
                    choices=('ext4', 'ufs1', 'ufs2', 'hammer2', 'ntfs', 'exfat', 'zfs'))
parser.add_argument('--attempt', type=int, default=1)
parser.add_argument('--device-plan', type=Path)
args = parser.parse_args()
assert platform.system() == 'FreeBSD' and os.getuid() == os.geteuid() == 1300
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
source = Path.cwd()
sys.path.insert(0, str(source / 'scripts'))
import native_mount_snapshot as native

spec = importlib.util.spec_from_file_location('payload_suite', source / 'scripts/test-filesystem-cli.py')
suite = importlib.util.module_from_spec(spec)
spec.loader.exec_module(suite)
base = Path('/srv/lurker-fresh-20261127')
assert 1 <= args.attempt <= 99
output = base / ('host-finish-20261128-cryptomator-backing-' + args.filesystem + f'-{args.attempt:02d}' + ('-device' if args.device_plan else ''))
output.mkdir(mode=0o700)
image = base / 'host-finish-20261128-cryptomator-image-01'
frozen = base / 'host-finish-20261128-cryptomator-product-01/binaries'
prefix = Path('/usr/local/libexec/lurker-host-finish-20261128-361d3c4')
hashes = {'lurker': 'b7cf5a21dbe9095a03555712ecc879fb2a5ff8ca91f3ebb1af7bd797a0916c29',
          'lurker-helper': '2a4346b7ab289eb758a85ec0859d21be6d56776b0614a82cea3f770e0ec70525'}
report = dict(source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'],
              product_source='361d3c411d6f105dd39580821f8c7b9a7273cf65',
              output=str(output), uid=os.getuid(), euid=os.geteuid(),
              filesystem=args.filesystem, backend='cryptomator', outer_backend='geli',
              source_kind='file-container', status='running', commands=[])


def save():
    suite.atomic_json(output / 'result.json', report)


def run(argv, name, timeout=30, required=True):
    child = subprocess.run(list(map(str, argv)), capture_output=True, timeout=timeout)
    (output / (name + '.stdout')).write_bytes(child.stdout)
    (output / (name + '.stderr')).write_bytes(child.stderr)
    report['commands'].append(dict(argv=list(map(str, argv)), name=name, exit=child.returncode))
    save()
    if required and child.returncode:
        raise RuntimeError(name + ' failed; retain fixture and inspect log')
    return child


def terminal(action, operands, password, root=False, name=None):
    argv = (['/usr/local/bin/sudo', '-n'] if root else []) + [str(prefix / 'bin/lurker'), action,
            '--type', 'geli' if root else 'cryptomator', '--color=never'] + list(map(str, operands))
    name = name or f'{len(report["commands"]):02d}-{action}'
    result = suite.terminal(argv, password, 180, output / (name + '.log'))
    report['commands'].append(dict(argv=argv, name=name, **result))
    save()
    if result['exit_code'] or result['timed_out']:
        raise RuntimeError(name + ' failed; retain all layers')


def sha(path):
    return suite.file_hash(path)


def trusted(path):
    for p in (path, *path.parents):
        m = p.lstat()
        if m.st_uid != 0 or m.st_mode & 0o022 or stat.S_ISLNK(m.st_mode):
            raise RuntimeError('Untrusted privileged prefix ancestor: ' + str(p))


def ciphertext_inventory(root):
    return {str(p.relative_to(root)): sha(p) for p in sorted(root.rglob('*')) if p.is_file()}


save()
try:
    # The runner lock is already held. No prior storage job/fixture is adopted.
    assert not run(['sudo', '-n', '/sbin/mdconfig', '-lv'], 'initial-md').stdout.strip()
    assert not run(['sudo', '-n', '/usr/bin/find', '/var/run/lurker-bsd', '-name', '*.json', '-type', 'f'],
                   'initial-registry').stdout.strip()
    report['preflight_mounts'] = native.snapshot(job / 'mount-snapshot')
    assert sha(image / 'manifest.json') == '4a7576746b484a1da7bf42b4c95cccf3ba5847718c5ce4c2ddddedf42033c8a5'
    for name, expected in hashes.items():
        assert sha(frozen / name) == expected
    if not prefix.exists():
        trusted(prefix.parent)
        run(['sudo', '-n', '/bin/mkdir', '-m', '0755', prefix], 'prefix-create')
        run(['sudo', '-n', '/usr/bin/install', '-d', '-o', 'root', '-g', 'wheel', '-m', '0755', prefix / 'bin'], 'prefix-bin')
        for name in hashes:
            run(['sudo', '-n', '/usr/bin/install', '-o', 'root', '-g', 'wheel', '-m', '0555',
                 frozen / name, prefix / 'bin' / name], 'install-' + name)
    for name, expected in hashes.items():
        trusted(prefix / 'bin' / name)
        assert sha(prefix / 'bin' / name) == sha(frozen / name) == expected
    report['prefix'] = str(prefix)
    report['installed_sha256'] = hashes
    report['qualification'] = 'Frozen development-profile binaries in administrator prefix; canonical package/frontend qualification remains separate'
    outer_password, inner_password = ['Lurker9!' + secrets.token_urlsafe(24) for _ in range(2)]
    for name, password in (('outer-password', outer_password), ('inner-password', inner_password)):
        fd = os.open(output / name, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, 'w') as stream:
            stream.write(password)
            stream.flush()
            os.fsync(stream.fileno())
    outer = output / 'outer.img'
    if args.device_plan:
        trusted(args.device_plan)
        assert sha(args.device_plan) == 'b47c8864bae35031544b097bc549f026c56965dc127737284820b6ecc377dbd4'
        plan = json.loads(args.device_plan.read_text())
        assert plan['serial'] == 'lurker-hf28-freebsd' and plan['disk'] == '/dev/vtbd5'
        serial = run(['sudo', '-n', '/sbin/geom', '-p', 'vtbd5'], 'owned-disk-serial').stdout.decode()
        assert serial.count('ident: lurker-hf28-freebsd') == 1
        geometry = run(['sudo', '-n', '/usr/sbin/diskinfo', plan['disk']], 'owned-disk-geometry').stdout.decode().split()
        assert geometry[:3] == [plan['disk'], '512', '25769803776']
        outer = Path(plan['cryptomator'][args.filesystem])
        assert outer.parent == Path('/dev') and str(outer).startswith(plan['disk'] + 'p')
        assert outer.resolve() == outer and stat.S_ISCHR(outer.lstat().st_mode) and outer.lstat().st_uid == 0
        report.update(source_kind='owned-device', device_plan=plan)
    outer_mount = Path(tempfile.mkdtemp(prefix='lhf-' + args.filesystem + '-', dir='/tmp'))
    report.update(outer=str(outer), outer_mount=str(outer_mount))
    save()
    terminal('create', ['--filesystem', args.filesystem, *(['--force', outer] if args.device_plan else [outer, '0.5'])], outer_password, root=True)
    terminal('mount', [outer, outer_mount], outer_password, root=True)
    report['outer_mounted'] = True
    value = native.snapshot(job / 'mount-snapshot')
    backing = native.mount_record(value, outer_mount)
    assert not backing['readonly']
    report['backing_mount'] = backing
    m = outer_mount.stat()
    report['initial_backing_root'] = dict(uid=m.st_uid, gid=m.st_gid, mode=oct(m.st_mode & 0o7777))
    assert m.st_uid == 1300 and stat.S_IMODE(m.st_mode) == 0o700
    provider = backing['source'].split('@')[0]
    if args.filesystem == 'zfs':
        status = run(['sudo', '-n', '/sbin/zpool', 'status', '-P', backing['source']], 'native-pool')
        providers = [line.split()[0] for line in status.stdout.decode().splitlines()
                     if line.strip().startswith('/dev/')]
        assert len(providers) == 1
        provider = providers[0]
    if args.device_plan:
        assert provider == str(outer) + '.eli'
    else:
        assert provider.startswith('/dev/md') and provider.endswith('.eli')
    run(['sudo', '-n', '/sbin/mdconfig', '-lv'], 'mapped-md')
    run(['sudo', '-n', '/sbin/geli', 'list', provider.removeprefix('/dev/')], 'native-geli')
    run(['sudo', '-n', '/usr/bin/file', '-s', provider], 'native-superblock')
    if args.filesystem in ('ufs1', 'ufs2'):
        dump = run(['sudo', '-n', '/sbin/dumpfs', '-s', provider], 'native-ufs')
        assert args.filesystem.upper().encode() in dump.stdout
    if args.filesystem == 'ext4':
        features = run(['sudo', '-n', '/usr/local/sbin/dumpe2fs', '-h', provider], 'native-ext4')
        assert b'extent' in next(line.split(b':', 1)[1].split() for line in features.stdout.splitlines()
                                 if line.startswith(b'Filesystem features:'))
    argv = [sys.executable, str(source / 'scripts/test-filesystem-cli.py'), '--binary', str(prefix / 'bin/lurker'),
            '--backend', 'cryptomator', '--filesystem', args.filesystem, '--root', str(outer_mount),
            '--mount-root', '/tmp', '--auto-detect', '--commit', report['product_source'],
            '--payload-dir', str(base / 'payload'), '--timeout', '90', '--freebsd-mount-snapshot',
            str(job / 'mount-snapshot'), '--namespace-probe', '--freebsd-privacy',
            '--password-file', str(output / 'inner-password')]
    with (output / 'inner.stdout').open('xb') as out, (output / 'inner.stderr').open('xb') as err:
        child = subprocess.Popen(argv, stdout=out, stderr=err, stdin=subprocess.DEVNULL,
                                 env=dict(os.environ, LURKER_BACKEND_DIR=str(image)), start_new_session=True)
        report['inner_harness_pid'] = child.pid
        save()
        code = child.wait(timeout=1000)
    summary = json.loads((output / 'inner.stdout').read_text())
    inner = json.loads(Path(summary['receipt']).read_text())
    report['inner_result'] = inner
    for name in ('result.json', 'namespace.json', 'privacy.json'):
        (output / ('inner-' + name)).write_bytes((Path(inner['fixture']) / name).read_bytes())
    assert code == 0 and inner['status'] == 'passed' and not inner['mount_remaining']
    report['ciphertext_before_outer_close'] = ciphertext_inventory(Path(inner['source']))
    terminal('unmount', [outer_mount], None, root=True)
    report['outer_mounted'] = False
    terminal('mount', [outer, outer_mount], outer_password, root=True)
    report['outer_mounted'] = True
    report['backing_reopen_mount'] = native.mount_record(native.snapshot(job / 'mount-snapshot'), outer_mount)
    assert report['ciphertext_before_outer_close'] == ciphertext_inventory(Path(inner['source']))
    os.environ['LURKER_BACKEND_DIR'] = str(image)
    terminal('mount', [inner['source'], inner['mountpoint']], inner_password)
    report['inner_mounted'] = True
    expected = suite.load_payload(base / 'payload', None)
    expected['page.txt'] += suite.APPEND
    expected['second.txt'] = suite.SECOND
    report['after_outer_reopen'] = suite.bounded_payload_call(
        lambda: suite.payload_phase(Path(inner['mountpoint']), expected, 'verify', args.filesystem,
                                  'cryptomator', Path(inner['source']), job / 'mount-snapshot',
                                  deleted_namespace=inner['deleted_namespace']), 90)
    terminal('unmount', [inner['mountpoint']], None)
    report['inner_mounted'] = False
    terminal('unmount', [outer_mount], None, root=True)
    report['outer_mounted'] = False
    report['final_mounts'] = native.snapshot(job / 'mount-snapshot')
    assert not run(['sudo', '-n', '/sbin/mdconfig', '-lv'], 'final-md').stdout.strip()
    assert not run(['sudo', '-n', '/usr/bin/find', '/var/run/lurker-bsd', '-name', '*.json', '-type', 'f'], 'final-registry').stdout.strip()
    for name, expected in hashes.items():
        trusted(prefix / 'bin' / name)
        assert sha(prefix / 'bin' / name) == expected
    report['status'] = 'passed'
except BaseException as error:
    report.update(status='failed-retained', error=repr(error), no_automatic_outer_cleanup=True)
finally:
    save()
print(json.dumps({'status': report['status'], 'result': str(output / 'result.json')}))
raise SystemExit(0 if report['status'] == 'passed' else 1)
