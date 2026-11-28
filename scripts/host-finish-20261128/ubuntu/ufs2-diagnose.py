#!/usr/bin/env python3
"""Ubuntu disposable Cryptomator/UFS2 diagnosis with a waited foreground driver."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import secrets
import shutil
import subprocess
import sys
import tarfile
import time

assert os.uname().nodename == 'ubuntu-core-01' and os.getuid() == os.geteuid() == 1300
SOURCE = Path.cwd()
WORK = Path.home() / '.cache/lurker/native-fresh-20261127-ubuntu/e927-build-storage'
ROOT = WORK / 'ufs2-independent-20261128'
ROOT.mkdir(mode=0o700, exist_ok=True)
assert os.path.ismount(WORK)
ENV = dict(os.environ, PATH=str(Path.home() / '.cargo/bin') + ':' + os.environ['PATH'],
           PYTHONDONTWRITEBYTECODE='1', CARGO_BUILD_JOBS='1', RUST_BACKTRACE='1')
PIN = 'ee5c4a447da98220a11edb69a225d51379afc4fb'
PRODUCT = '33b45aa2f7967027f245da9bbeb7e2b74498c06a'


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def floor():
    assert shutil.disk_usage('/').free >= 2 * 1024**3
    assert shutil.disk_usage(WORK).free >= 2 * 1024**3
    available = next(int(line.split()[1]) * 1024 for line in Path('/proc/meminfo').read_text().splitlines() if line.startswith('MemAvailable:'))
    assert available >= 512 * 1024**2


def run(argv, timeout=180, data=None):
    floor()
    return subprocess.run(list(map(str, argv)), input=data, capture_output=True, env=ENV,
                          timeout=timeout, check=True)


mode = sys.argv[1]
if mode == 'prepare':
    print(run(['sudo', '-n', 'apt-get', 'update'], timeout=120).stdout.decode())
    upgrades = run(['apt', 'list', '--upgradable']).stdout.decode()
    assert len(upgrades.splitlines()) <= 1, upgrades
    assert shutil.which('strace'), 'strace prerequisite missing'
    print(upgrades)
elif mode in ['close-passing-initial','close-upstream-live']:
    root = ROOT / ('diagnosis-installed' if mode=='close-passing-initial' else 'diagnosis-upstream-v2')
    record = json.loads((root / 'result.json').read_text())
    if mode=='close-passing-initial':
        assert record['namespace']['status'] == 'passed' and record['namespace']['worker_exited_zero']
    else:
        assert record['driver_poll'] is None and record['mount_remaining'] and record['plaintext_remaining']
    assert record['boot'] == Path('/proc/sys/kernel/random/boot_id').read_text().strip()
    spec = importlib.util.spec_from_file_location('payload', SOURCE / 'scripts/test-filesystem-cli.py')
    h = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(h)
    for name, relative in [('backing_mount', 'backing'), ('plaintext_mount', 'plain')]:
        actual = h.linux_mount_record(Path('/proc/self/mountinfo').read_text(), root / relative)
        assert actual['mount_id'] == record[name]['mount_id'] and actual['source'] == record[name]['source']
    pid = record['foreground_launcher_pid']
    old = next(line.split() for line in record['daemon_process_inventory'].splitlines() if line.split() and line.split()[0] == str(pid))
    observed = run(['sudo', '-n', '/usr/bin/ps', '-p', str(pid), '-o', 'pid,ppid,uid,lstart,args']).stdout.decode().splitlines()[-1].split()
    assert old[0] == observed[0] and old[2:8] == observed[2:8] and str(root / 'backing') in ' '.join(observed)
    reply = json.loads(run(['/usr/lib/lurker/bin/lurker-helper', 'run'], data=json.dumps({'action':'unmount','volume_type':'auto','privilege_mode':'privileged','target':str(root/'plain')}).encode()).stdout)
    assert reply['ok']
    run(['sudo', '-n', '/usr/bin/umount', root / 'backing'])
    assert not os.path.ismount(root / 'plain') and not os.path.ismount(root / 'backing')
    mapped = Path(record['backing_mount']['source'])
    assert mapped.name.startswith('lurker_diag_installed_' if mode=='close-passing-initial' else 'lurker_diag_upstream_')
    run(['sudo', '-n', '/usr/sbin/cryptsetup', 'close', mapped.name])
    assert not mapped.exists()
    receipt = dict(status='normally-closed-initial-passing-diagnostic', original_result=str(root/'result.json'),
                   namespace_actions=11 if mode=='close-passing-initial' else 0, driver_exit='not recoverable after original parent exit; no zero-exit claim',
                   source_sha256=sha(root/'vault.img'), boot=record['boot'])
    (ROOT/('diagnosis-installed-cleanup.json' if mode=='close-passing-initial' else 'diagnosis-upstream-v2-cleanup.json')).write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt))
elif mode == 'upstream-build':
    original = WORK.parent / 'fuse-ufs'
    source = ROOT / 'upstream-source'
    source.mkdir(mode=0o700)
    archive = run(['git', '-C', original, 'archive', PIN]).stdout
    import io
    with tarfile.open(fileobj=io.BytesIO(archive)) as tree:
        for item in tree.getmembers():
            if item.isfile() or item.isdir():
                tree.extract(item, source, filter='data')
    manifest = {str(p.relative_to(source)): sha(p) for p in source.rglob('*') if p.is_file()}
    for path in source.rglob('*.rs'):
        os.utime(path, None)
    cache = WORK.parent / 'fuse-ufs-target'
    assert cache.is_dir()
    build_env = dict(ENV, CARGO_TARGET_DIR=str(cache))
    subprocess.run(['cargo', 'build', '--release', '-p', 'fuse-ufs', '--no-default-features', '-F', 'Linux', '--locked', '--offline'], cwd=source, env=build_env, check=True, timeout=900)
    binary = ROOT / 'upstream-fuse-ufs'
    shutil.copy2(cache / 'release/fuse-ufs', binary)
    seal = Path('/usr/local/libexec/lurker-ufs2-qualification-20261128')
    run(['sudo', '-n', '/usr/bin/install', '-d', '-m755', seal])
    installed = seal / 'upstream-fuse-ufs'
    assert not installed.exists()
    run(['sudo', '-n', '/usr/bin/install', '-m755', binary, installed])
    assert sha(installed) == sha(binary)
    receipt = dict(source_pin=PIN, source_archive_sha256=hashlib.sha256(archive).hexdigest(),
                   source_files=manifest, binary=str(installed), binary_sha256=sha(installed),
                   source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'])
    (ROOT / 'upstream-build.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps(receipt))
else:
    assert mode in ['installed', 'upstream', 'candidate', 'upstream-native']
    root = ROOT / ('diagnosis-' + mode + '-v2')
    root.mkdir(mode=0o700)
    driver = Path('/usr/local/bin/fuse-ufs') if mode == 'installed' else Path(json.loads((ROOT / ('candidate-build.json' if mode == 'candidate' else 'upstream-build.json')).read_text())['binary'])
    for path in [driver, *driver.parents]:
        info = path.stat()
        assert info.st_uid == 0 and not info.st_mode & 0o022
    expected_driver = '78c7e182b87d1e7ad7d3ba21ad49d79444e55db70c9a740788efff57a936b7cb' if mode == 'installed' else json.loads((ROOT / ('candidate-build.json' if mode == 'candidate' else 'upstream-build.json')).read_text())['binary_sha256']
    assert sha(driver) == expected_driver
    installed = json.loads(Path('/usr/lib/lurker/share/lurker/manifest.json').read_text())
    assert installed['source_commit'] == PRODUCT
    spec = importlib.util.spec_from_file_location('payload', SOURCE / 'scripts/test-filesystem-cli.py')
    h = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(h)
    record = dict(status='running', mode=mode, driver=str(driver), driver_sha256=sha(driver),
                  product_commit=PRODUCT, harness_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'],
                  controller_sha256=sha(__file__), boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip(), commands=[])
    def save():
        h.atomic_json(root / 'result.json', record)
    def command(label, args, data=None, timeout=180, check=True):
        floor()
        row = dict(label=label, argv=list(map(str, args)), started=time.time(), remaining=True)
        record['commands'].append(row)
        save()
        with (root / (label + '.stdout')).open('wb') as out, (root / (label + '.stderr')).open('wb') as err:
            child = subprocess.Popen(row['argv'], stdin=subprocess.PIPE if data is not None else subprocess.DEVNULL,
                                     stdout=out, stderr=err, env=ENV, start_new_session=True)
            row['pid'] = child.pid
            save()
            child.communicate(data, timeout=timeout)
        row.update(remaining=False, exit_code=child.returncode, finished=time.time())
        save()
        if check:
            assert child.returncode == 0, (label, (root / (label + '.stderr')).read_text()[-2000:])
        return (root / (label + '.stdout')).read_bytes()
    def helper(action):
        fields = dict(action=action, volume_type='cryptomator', privilege_mode='privileged')
        if action in ['create', 'mount']:
            fields['passphrase'] = password
        if action == 'create':
            fields.update(target=str(cipher), source_kind='directory', force=False)
        elif action == 'mount':
            fields.update(source=str(cipher), mountpoint=str(plain))
        else:
            fields.update(target=str(plain), volume_type='auto')
        data = command('helper-' + action, ['/usr/lib/lurker/bin/lurker-helper', 'run'], json.dumps(fields).encode())
        reply = json.loads(data)
        if action != 'unmount':
            assert reply['ok'], reply
        return reply
    mount = root / 'backing'
    plain = root / 'plain'
    mount.mkdir(mode=0o700)
    plain.mkdir(mode=0o700)
    key = root / 'binary-key'
    descriptor = os.open(key, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(descriptor, 'wb') as stream:
        stream.write(secrets.token_bytes(256))
        stream.flush()
        os.fsync(stream.fileno())
    image = root / 'vault.img'
    name = 'lurker_diag_' + mode + '_' + secrets.token_hex(4)
    mapped = Path('/dev/mapper') / name
    password = 'UFS2 namespace 密碼 ' + secrets.token_urlsafe(20)
    credential = root / 'cryptomator-factor'
    credential.write_text(password)
    credential.chmod(0o600)
    cipher = mount / 'cryptomator'
    process = None
    try:
        save()
        command('native-create', ['/usr/bin/lurker', 'create', '--type', 'luks', '--cipher', 'aes', '--filesystem', 'ufs2', '--key-file', key, image, '0.25', '--color=never'], timeout=300)
        command('native-open', ['sudo', '-n', '/usr/sbin/cryptsetup', 'open', '--type', 'luks', '--key-file', key, image, name])
        record['native_blkid'] = command('blkid', ['sudo', '-n', '/usr/sbin/blkid', '-p', '-o', 'export', mapped]).decode()
        assert 'VERSION=2' in record['native_blkid']
        args = ['sudo', '-n', '/usr/bin/env', 'RUST_BACKTRACE=1', str(driver), '-f', '-vvv', '-o',
                'rw,allow_other,default_permissions,fsname=' + str(mapped), str(mapped), str(mount)]
        with (root / 'daemon.log').open('wb') as log:
            process = subprocess.Popen(args, stdout=log, stderr=subprocess.STDOUT, env=ENV, start_new_session=True)
            record['foreground_launcher_pid'] = process.pid
            record['foreground_launcher_stat'] = Path(f'/proc/{process.pid}/stat').read_text()
            record['daemon_argv'] = args
            save()
            deadline = time.monotonic() + 10
            while not os.path.ismount(mount) and process.poll() is None and time.monotonic() < deadline:
                time.sleep(.05)
            assert os.path.ismount(mount)
            record['backing_mount'] = h.linux_mount_record(Path('/proc/self/mountinfo').read_text(), mount)
            record['daemon_process_inventory'] = command('daemon-processes', ['sudo', '-n', '/usr/bin/ps', '-eo', 'pid,ppid,uid,lstart,args']).decode()
            if mode!='upstream-native':
                helper('create')
                helper('mount')
            else:
                plain=mount
            record['plaintext_mount'] = h.linux_mount_record(Path('/proc/self/mountinfo').read_text(), plain)
            expected = h.load_payload(WORK.parent / 'fixture-storage/payload')
            record['payload_before'] = h.bounded_payload_call(lambda: h.payload_phase(plain, expected, 'write', None, 'luks' if mode=='upstream-native' else 'cryptomator', mapped if mode=='upstream-native' else cipher), 45)
            # The first small layout passed; reproduce the allocator state after prior backing writes.
            # Keep a 32MiB immutable backing file so subsequent full-block frees use fragment IDs above4096.
            def prefill():
                path = mount / 'allocator-state-padding.bin'
                with path.open('xb') as stream:
                    for _ in range(32):
                        stream.write(bytes(range(256)) * 4096)
                    stream.flush()
                    os.fsync(stream.fileno())
                return {'path': str(path), 'bytes': path.stat().st_size, 'sha256': sha(path)}
            record['allocation_state_padding'] = h.bounded_payload_call(prefill, 45)
            save()
            m = record['plaintext_mount']
            args = ['strace', '-f', '-tt', '-o', str(root / 'syscalls.log'), '-e',
                    'trace=unlink,unlinkat,rmdir,fsync,fdatasync,rename,renameat,renameat2', sys.executable,
                    str(SOURCE / 'scripts/test-mounted-namespace.py'), str(plain), '--expect-mount-id', m['mount_id'],
                    '--expect-source', m['source'], '--expect-fstype', m['filesystem'], '--expect-euid', '1300',
                    '--receipt', str(root / 'namespace.json'), '--protect-tree', 'Lurker payload', '--timeout', '45']
            command('namespace-worker', args, timeout=60, check=False)
            record['namespace'] = json.loads((root / 'namespace.json').read_text())
            # sudo waits for the foreground driver, preserving its exit status; it is separate from the worker.
            if mode == 'candidate':
                assert record['namespace']['worker_exited_zero'] and process.poll() is None
                assert sha(record['allocation_state_padding']['path']) == record['allocation_state_padding']['sha256']
                assert helper('unmount')['ok']
                command('native-normal-unmount', ['sudo', '-n', '/usr/bin/umount', mount])
            record['driver_exit_via_waiting_sudo'] = process.wait(timeout=10)
            save()
        if mode == 'candidate':
            assert record['driver_exit_via_waiting_sudo'] == 0
            command('native-close', ['sudo', '-n', '/usr/sbin/cryptsetup', 'close', name])
            assert not mapped.exists() and not os.path.ismount(plain) and not os.path.ismount(mount)
            record.update(status='candidate-matched-control-passed', mount_remaining=False, plaintext_remaining=False,
                          mapper_remaining=False, encrypted_final_sha256=sha(image))
            save()
            print(json.dumps({'status': record['status'], 'receipt': str(root / 'result.json')}))
        else:
            assert record['namespace']['worker_exit_code'] == 1
            assert record['driver_exit_via_waiting_sudo'] == 101
            assert 'balloc.rs:125' in (root / 'daemon.log').read_text()
            reply = {'ok':True} if mode=='upstream-native' else helper('unmount')
            if reply['ok']:
                if os.path.ismount(mount):
                    command('native-normal-unmount', ['sudo', '-n', '/usr/bin/umount', mount])
                assert not os.path.ismount(plain) and not os.path.ismount(mount)
                command('native-close', ['sudo', '-n', '/usr/sbin/cryptsetup', 'close', name])
                assert not mapped.exists()
                record.update(status='failure-captured-normally-closed', encrypted_failure_sha256=sha(image),
                              mount_remaining=False, mapper_remaining=False, driver_remaining=False)
            else:
                record.update(status='failure-captured-close-refused-retained', normal_close_refusal=reply,
                              mount_remaining=os.path.ismount(mount), plaintext_remaining=os.path.ismount(plain),
                              mapper_remaining=mapped.exists(), encrypted_failure_sha256=sha(image))
            save()
            print(json.dumps({'status': record['status'], 'receipt': str(root / 'result.json'), 'driver_exit': 101}))
    except BaseException as error:
        record.update(status='failed-preserved', error=repr(error), mount_remaining=os.path.ismount(mount),
                      plaintext_remaining=os.path.ismount(plain), mapper_remaining=mapped.exists(),
                      driver_poll=None if process is None else process.poll())
        save()
        raise
