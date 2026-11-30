#!/usr/bin/env python3
"""Installed GELI/VeraCrypt XFS+Btrfs product pilot; preserve failed fixtures and receipts."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import platform
import secrets
import shutil
import stat
import subprocess
import sys

assert platform.system() == 'FreeBSD' and os.getuid() == os.geteuid() == 1300
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--attempt', type=int, default=5)
parser.add_argument('--backend', choices=('geli', 'veracrypt'), default='geli')
parser.add_argument('--install-candidate', action='store_true')
parser.add_argument('--candidate-id', type=int, default=5)
parser.add_argument('--candidate-source', help='Exact previously frozen product commit for a controller-only follow-up')
parser.add_argument('--device-plan', type=Path)
parser.add_argument('--filesystem', action='append', choices=('ext4', 'ufs1', 'ufs2', 'hammer2', 'ntfs', 'exfat', 'zfs'))
arguments = parser.parse_args()
assert 1 <= arguments.attempt <= 99
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
source = Path.cwd()
sys.path.insert(0, str(source / 'scripts'))
import native_mount_snapshot as native
spec = importlib.util.spec_from_file_location('payload_suite', source / 'scripts/test-filesystem-cli.py')
suite = importlib.util.module_from_spec(spec)
spec.loader.exec_module(suite)
base = Path('/srv/lurker-fresh-20261127')
output = base / f'host-finish-20261128-guardian-product-{arguments.attempt:02d}'
output.mkdir(mode=0o700)
assert 1 <= arguments.candidate_id <= 99
prefix = Path(f'/usr/local/libexec/lurker-host-finish-20261128-guardian-product{arguments.candidate_id:02d}')
product_source = arguments.candidate_source or os.environ['LURKER_TEST_SOURCE_COMMIT']
assert len(product_source) == 40 and all(c in '0123456789abcdef' for c in product_source)
assert not arguments.install_candidate or product_source == os.environ['LURKER_TEST_SOURCE_COMMIT']
build = base / 'cache/cargo/2cdf04fe079cd0fda5b5/target/debug'
parent = Path('/var/run/lurker-product-mounts-20261128')
report = dict(source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'], product_source=product_source, backend=arguments.backend, status='preflight',
              qualification='Installed development CLI/helper GELI and VeraCrypt file containers; final canonical package/Slint/device/shutdown qualification remains',
              output=str(output), prefix=str(prefix), commands=[], rows=[])


def save():
    suite.atomic_json(output / 'result.json', report)


def digest(path):
    return suite.file_hash(path)


def trusted(path):
    for p in (path, *path.parents):
        m = p.lstat()
        assert m.st_uid == 0 and not m.st_mode & 0o022 and not stat.S_ISLNK(m.st_mode), str(p)


def run(argv, label, timeout=60):
    p = subprocess.run(list(map(str, argv)), stdin=subprocess.DEVNULL, capture_output=True, timeout=timeout)
    (output / (label + '.stdout')).write_bytes(p.stdout)
    (output / (label + '.stderr')).write_bytes(p.stderr)
    report['commands'].append(dict(argv=list(map(str, argv)), name=label, exit=p.returncode))
    save()
    assert p.returncode == 0, label
    return p


def root(argv, label):
    return run(['/usr/local/bin/sudo', '-n', *argv], label)


def idle(label):
    assert not root(['/sbin/mdconfig', '-lv'], label + '-md').stdout.strip()
    assert not root(['/usr/bin/find', '/var/run/lurker-bsd', '-maxdepth', '1', '-type', 'f', '-name', '*.json'], label + '-registry').stdout.strip()
    processes = run(['/bin/ps', '-axo', 'pid,ppid,uid,comm,args'], label + '-processes').stdout.decode()
    assert not any(len(line.split()) >= 4 and line.split()[3].startswith('lklfuse') for line in processes.splitlines())
    value = native.snapshot(job / 'mount-snapshot')
    assert not any(r['mountpoint'].startswith(str(parent) + '/') for r in value['mounts'])
    return value


def helper(request, label, success=True):
    # Request/credential bytes are stdin only, never stored with commands.
    p = subprocess.run([str(prefix / 'lurker-helper'), 'run'], input=json.dumps(request).encode(), capture_output=True, timeout=120)
    (output / (label + '.stdout')).write_bytes(p.stdout)
    (output / (label + '.stderr')).write_bytes(p.stderr)
    response = json.loads(p.stdout)
    assert bool(response['ok']) == success and p.returncode == 0, label
    return dict(exit=p.returncode, response=response)


save()
try:
    assert shutil.disk_usage('/').free >= 2048 * 1024 * 1024
    assert shutil.disk_usage(base).free >= 8 * 1024 * 1024 * 1024
    report['initial_mounts'] = idle('initial')
    driver = Path('/usr/local/sbin/lklfuse-host-guardian')
    trusted(driver)
    assert digest(driver) == 'be6c28fd3f5830e692181fa7f514db4b242d6c0f22349ba0b184e5931de22681'
    assert run([driver, '--freebsd-guardian-version'], 'driver-version').stdout.strip() == b'freebsd-lkl-guardian-5'
    plan = None
    if arguments.device_plan:
        trusted(arguments.device_plan)
        assert digest(arguments.device_plan) == 'b47c8864bae35031544b097bc549f026c56965dc127737284820b6ecc377dbd4'
        plan = json.loads(arguments.device_plan.read_text())
        assert plan['serial'] == 'lurker-hf28-freebsd' and plan['disk'] == '/dev/vtbd5'
        listing = root(['/sbin/geom', '-p', 'vtbd5'], 'owned-disk-serial').stdout.decode()
        assert listing.count('ident: lurker-hf28-freebsd') == 1
        geometry = root(['/usr/sbin/diskinfo', plan['disk']], 'owned-disk-geometry').stdout.decode().split()
        assert geometry[:3] == [plan['disk'], '512', '25769803776']
        report.update(device_plan=plan, qualification='Installed development CLI/helper owned GPT devices; final canonical package/Slint/shutdown remains')
    if arguments.install_candidate:
        assert not prefix.exists()
        trusted(prefix.parent)
        root(['/bin/mkdir', '-m', '0755', prefix], 'install-prefix')
        sdk = Path('/usr/local/libexec/lurker-host-finish-20261128-veracrypt-device03')
        trusted(sdk / 'bsd-veracrypt-source.json')
        assert digest(sdk / 'bsd-veracrypt-source.json') == '97e1206022018dd753935ea3421ce5882a116072ecff6a900030b82be33ad91c'
        sdk_manifest = json.loads((sdk / 'bsd-veracrypt-source.json').read_text())
        for name, expected in sdk_manifest['files'].items():
            trusted(sdk / name)
            assert digest(sdk / name) == expected
        root(['/bin/cp', '-R', sdk, prefix / 'backends'], 'install-verified-private-sdk')
        for name, expected in sdk_manifest['files'].items():
            trusted(prefix / 'backends' / name)
            assert digest(prefix / 'backends' / name) == expected
        product_hashes = {}
        for name in ('lurker', 'lurker-helper'):
            product_hashes[name] = digest(build / name)
            root(['/usr/bin/install', '-o', 'root', '-g', 'wheel', '-m', '0555', build / name, prefix / name], 'install-' + name)
            trusted(prefix / name)
            assert digest(prefix / name) == product_hashes[name]
        manifest = dict(source_commit=product_source, binaries=product_hashes, native_driver_sha256=digest(driver))
        metadata = output / 'installed-candidate.json'
        metadata.write_text(json.dumps(manifest, indent=2) + '\n')
        root(['/usr/bin/install', '-o', 'root', '-g', 'wheel', '-m', '0444', metadata, prefix / 'installed-candidate.json'], 'install-provenance')
    trusted(prefix / 'installed-candidate.json')
    frozen = json.loads((prefix / 'installed-candidate.json').read_text())
    assert frozen['source_commit'] == product_source and frozen['native_driver_sha256'] == digest(driver)
    product_hashes = frozen['binaries']
    report['binaries'] = product_hashes
    for name, expected in product_hashes.items():
        trusted(prefix / name)
        assert digest(prefix / name) == expected
    caps = json.loads(run([prefix / 'lurker-helper', 'capabilities'], 'helper-capabilities').stdout)
    assert caps['freebsd_native_guardian_protocol'] == 1 and caps['cryptomator_managed_close_protocol'] == 1
    report['helper_capabilities'] = caps
    if not parent.exists():
        root(['/bin/mkdir', '-m', '0711', parent], 'mount-parent')
    trusted(parent)
    assert stat.S_IMODE(parent.stat().st_mode) == 0o711
    report['status'] = 'running'
    save()
    assert not arguments.filesystem or (plan and arguments.backend == 'veracrypt')
    rows = [(name, '0.5') for name in arguments.filesystem] if arguments.filesystem else [('xfs', '0.5'), ('btrfs', '2')]
    for filesystem, size in rows:
        row = dict(filesystem=filesystem, backend=arguments.backend, source_kind='owned-device' if plan else 'file-container', status='running')
        report['rows'].append(row)
        mountpoint = parent / f'{arguments.backend}-{filesystem}-{arguments.attempt:02d}'
        root(['/bin/mkdir', '-m', '0700', mountpoint], filesystem + '-mount-leaf')
        root(['/usr/sbin/chown', '1300:1300', mountpoint], filesystem + '-unmounted-leaf-owner')
        password = 'Lurker9!' + secrets.token_urlsafe(24)
        password_path = output / (filesystem + '-password')
        with os.fdopen(os.open(password_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), 'w') as stream:
            stream.write(password)
            stream.flush()
            os.fsync(stream.fileno())
        argv = [sys.executable, str(source / 'scripts/test-filesystem-cli.py'), '--binary', str(prefix / 'lurker'),
                '--backend', arguments.backend, '--sudo-cli', '--filesystem', filesystem, '--size-gb', size,
                '--root', str(output), '--mountpoint', str(mountpoint), '--auto-detect',
                '--commit', product_source, '--payload-dir', str(base / 'payload'),
                '--timeout', '180', '--freebsd-mount-snapshot', str(job / 'mount-snapshot'),
                '--namespace-probe', '--freebsd-privacy', '--password-file', str(password_path)]
        if plan:
            group = 'veracrypt_other' if arguments.filesystem else arguments.backend
            device = Path(plan[group][filesystem])
            assert device.parent == Path('/dev') and str(device).startswith(plan['disk'] + 'p')
            assert stat.S_ISCHR(device.lstat().st_mode)
            row['device_geometry'] = root(['/usr/sbin/diskinfo', device], filesystem + '-device-geometry').stdout.decode().split()
            assert row['device_geometry'][1] == '512'
            argv += ['--freebsd-device', str(device)]
        row['argv'] = argv
        save()
        with (output / (filesystem + '-cli.stdout')).open('xb') as out, (output / (filesystem + '-cli.stderr')).open('xb') as err:
            child = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out, stderr=err, start_new_session=True)
            row['controller_pid'] = child.pid
            save()
            row['cli_exit'] = child.wait(timeout=1500)
        summary = json.loads((output / (filesystem + '-cli.stdout')).read_text())
        receipt = json.loads(Path(summary['receipt']).read_text())
        row['cli'] = receipt
        assert row['cli_exit'] == 0 and receipt['status'] == 'passed' and not receipt['mount_remaining']
        image = Path(receipt['source'])
        row['ciphertext_metadata'] = dict(uid=image.stat().st_uid, mode=oct(stat.S_IMODE(image.stat().st_mode)))
        if plan:
            assert image == device and image.stat().st_uid == 0 and stat.S_ISCHR(image.stat().st_mode)
        else:
            assert image.stat().st_uid == 1300 and stat.S_IMODE(image.stat().st_mode) == 0o600
        alias = output / (filesystem + '-alias.img')
        alias.symlink_to(image)
        request = dict(action='mount', privilege_mode='privileged', source=str(alias),
                       peer_sources=[], allow_degraded=False, mountpoint=str(mountpoint), tag=None,
                       volume_type='auto', passphrase=password, keyfile=None, readonly=False)
        bad = dict(request, passphrase='deliberately wrong password')
        row['wrong_credentials'] = helper(bad, filesystem + '-wrong-password', False)
        credential_error = row['wrong_credentials']['response']['error'].lower()
        assert ('wrong key' in credential_error) if arguments.backend == 'geli' else ('incorrect' in credential_error and 'lurker-veracrypt-bsd' in credential_error)
        idle(filesystem + '-after-wrong-password')
        row['helper_open_alias'] = helper(request, filesystem + '-helper-open')
        row['helper_mount'] = native.mount_record(native.snapshot(job / 'mount-snapshot'), mountpoint)
        expected_types = {'ufs1': 'ufs', 'ufs2': 'ufs', 'ext4': 'ext2fs', 'hammer2': 'hammer2', 'zfs': 'zfs'}
        assert row['helper_mount']['fstype'] == expected_types.get(filesystem, 'fusefs') and not row['helper_mount']['readonly']
        if arguments.filesystem:
            provider = row['helper_mount']['source'].split('@')[0]
            if filesystem == 'zfs':
                status = root(['/sbin/zpool', 'status', '-P', provider], filesystem + '-native-pool').stdout.decode()
                providers = [line.split()[0] for line in status.splitlines() if line.strip().startswith('/dev/')]
                assert len(providers) == 1
                provider = providers[0]
            assert provider.startswith('/dev/md')
            row['native_superblock'] = root(['/usr/bin/file', '-s', provider], filesystem + '-superblock').stdout.decode()
            if filesystem in ('ufs1', 'ufs2'):
                details = root(['/sbin/dumpfs', '-s', provider], filesystem + '-ufs-version').stdout
                assert filesystem.upper().encode() in details
            elif filesystem == 'ext4':
                details = root(['/usr/local/sbin/dumpe2fs', '-h', provider], filesystem + '-ext4-features').stdout
                assert b'extent' in next(line.split(b':', 1)[1].split() for line in details.splitlines() if line.startswith(b'Filesystem features:'))
        duplicate = dict(request, source=str(image))
        row['duplicate_canonical_source'] = helper(duplicate, filesystem + '-duplicate-source', False)
        duplicate_error = row['duplicate_canonical_source']['response']['error'].lower()
        assert 'active or recoverable' in duplicate_error or 'already mounted' in duplicate_error
        expected = suite.load_payload(base / 'payload', None)
        expected['page.txt'] += suite.APPEND
        expected['second.txt'] = suite.SECOND
        row['helper_reopen_payload'] = suite.bounded_payload_call(
            lambda: suite.payload_phase(mountpoint, expected, 'verify', filesystem, arguments.backend, image,
                                      job / 'mount-snapshot', deleted_namespace=receipt['deleted_namespace']), 180)
        close = dict(action='unmount', privilege_mode='privileged', target=str(mountpoint), tag=None, volume_type='auto')
        consumer = subprocess.Popen(['/bin/cat'], cwd=mountpoint, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        row['busy_consumer_pid'] = consumer.pid
        save()
        row['busy_close_refused'] = helper(close, filesystem + '-busy-close', False)
        assert 'busy' in row['busy_close_refused']['response']['error'].lower()
        assert native.mount_record(native.snapshot(job / 'mount-snapshot'), mountpoint) == row['helper_mount']
        consumer.stdin.close()
        row['busy_consumer_owned_wait'] = consumer.wait(timeout=15)
        assert row['busy_consumer_owned_wait'] == 0
        row['helper_normal_close'] = helper(close, filesystem + '-helper-close')
        idle(filesystem + '-final')
        def ciphertext_fingerprint():
            if not plan:
                return digest(image)
            code = 'import os,hashlib,sys;f=os.open(sys.argv[1],os.O_RDONLY|os.O_NOFOLLOW);n=int(sys.argv[2]);print(hashlib.sha256(os.pread(f,65536,0)+os.pread(f,65536,n-65536)).hexdigest());os.close(f)'
            return root(['/usr/local/bin/python3.14', '-I', '-c', code, image, row['device_geometry'][2]], filesystem + '-ciphertext-ends-' + str(len(report['commands']))).stdout.decode().strip()
        before = ciphertext_fingerprint()
        overwrite = suite.terminal(['/usr/local/bin/sudo', '-n', str(prefix / 'lurker'), 'create', '--type', arguments.backend, '--filesystem', filesystem,
                                    '--color=never', str(image), *([] if plan else [size])], password, 180, output / (filesystem + '-overwrite-refusal.log'))
        assert overwrite['exit_code'] != 0 and not overwrite['timed_out'] and ciphertext_fingerprint() == before
        row['overwrite_refused_unchanged'] = overwrite
        row['status'] = 'passed'
        save()
    report['final_mounts'] = idle('final')
    report.update(status='passed', root_free_after=shutil.disk_usage('/').free, pool_free_after=shutil.disk_usage(base).free)
except BaseException as error:
    report.update(status='failed-retained', error=type(error).__name__ + ': ' + str(error), no_force_or_automatic_controller_retry=True)
    save()
    raise
save()
print(json.dumps(dict(status=report['status'], result=str(output / 'result.json'))))
