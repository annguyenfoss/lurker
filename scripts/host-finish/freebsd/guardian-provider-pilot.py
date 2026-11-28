#!/usr/bin/env python3
"""Real GELI512 guardian prototype; retain failures and keep product gates shut."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import secrets
import select
import shutil
import stat
import subprocess
import sys
import tempfile
import time

assert platform.system() == 'FreeBSD' and os.getuid() == os.geteuid() == 1300
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--attempt', type=int, default=2)
parser.add_argument('--recover-initial-harness', action='store_true')
arguments = parser.parse_args()
assert 1 <= arguments.attempt <= 99
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
source = Path.cwd()
sys.path.insert(0, str(source / 'scripts'))
import native_mount_snapshot as native
spec = importlib.util.spec_from_file_location('payload', source / 'scripts/test-filesystem-cli.py')
payload = importlib.util.module_from_spec(spec)
spec.loader.exec_module(payload)
base = Path('/srv/lurker-fresh-20261127')
image = base / 'host-finish-20261128-guardian-image-02'
assert payload.file_hash(image / 'host-tool.json') == '3287827a150358389fabab5867f0d9501e49423cb50e96f82513205f1695ea60'
manifest = json.loads((image / 'host-tool.json').read_text())
assert manifest['guardian_protocol'] == 'freebsd-lkl-guardian-2'
assert payload.file_hash(image / 'lklfuse') == manifest['binary_sha256'] == 'ce5cc8a8763f56d9e7ffda8f3860e4586a201661a831be556a32d0d130c260c8'
for name, expected_hash in manifest['guardian_inputs'].items():
    assert payload.file_hash(source / name) == expected_hash
assert payload.file_hash(Path(manifest['host_fuse']['path']).resolve()) == manifest['host_fuse']['sha256']
seed = base / 'fixtures/lkl-native-request-lklfuse-host-io-final12-1795755840'
seed_result = json.loads((seed / 'result.json').read_text())
assert seed_result['status'] == 'passed' and seed_result['driver_sha256'] == '0535ad961bbbb06997586465288fdd47fc782b7a34f326b8e31116caecce93df'
output = base / f'host-finish-20261128-guardian-provider-pilot-{arguments.attempt:02d}'
if not arguments.recover_initial_harness:
    output.mkdir(mode=0o700)
binary = Path('/usr/local/libexec/lurker-host-finish-20261128-guardian02/bin/lklfuse')
private = Path(f'/var/run/lurker-guardian-provider-pilot-20261128-{arguments.attempt:02d}')
report = dict(source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'], binary=str(binary),
              binary_sha256=manifest['binary_sha256'], uid=os.getuid(), euid=os.geteuid(),
              qualification='Native external guardian on GELI512-encrypted copies of prepared filesystems; not product Create, device, package or frontend admission',
              no_mounted_root_permission_changes=True, rows=[], status='running')


def save():
    payload.atomic_json(output / 'result.json', report)


def command(argv, root, name, required=True, timeout=30):
    child = subprocess.run(list(map(str, argv)), stdin=subprocess.DEVNULL,
                           capture_output=True, timeout=timeout)
    (root / (name + '.stdout')).write_bytes(child.stdout)
    (root / (name + '.stderr')).write_bytes(child.stderr)
    if required and child.returncode:
        raise RuntimeError(name + ' failed: see retained stderr')
    return child


def privileged(argv, root, name, **kwargs):
    return command(['/usr/local/bin/sudo', '-n', *argv], root, name, **kwargs)


def trusted(path, directory=False):
    for current in (path, *path.parents):
        m = current.lstat()
        assert m.st_uid == 0 and not m.st_mode & 0o022
        assert stat.S_ISDIR(m.st_mode) if current != path or directory else stat.S_ISREG(m.st_mode)


def context(directory):
    # Never archive the nonce-bearing raw status. Discovery is not completion.
    child = subprocess.run(['/usr/local/bin/sudo', '-n', '/bin/cat', str(directory / 'status')],
                           stdin=subprocess.DEVNULL, capture_output=True, timeout=5)
    if child.returncode:
        return None
    data = child.stdout
    if len(data) != 512 or data[:4] != b'LFG2':
        return None
    value = {name: int.from_bytes(data[offset:offset + size], 'big') for name, offset, size in
             [('state', 12, 2), ('error', 20, 4), ('uid', 104, 8), ('guardian_pid', 112, 8),
              ('worker_pid', 136, 8), ('source_dev', 176, 8), ('source_ino', 184, 8),
              ('source_size', 192, 8), ('source_rdev', 200, 8), ('error_stage', 296, 4),
              ('logical_sector', 304, 4), ('physical_sector', 308, 4)]}
    value['frame_sha256'] = hashlib.sha256(data).hexdigest()
    return value


def await_state(process, directory, wanted, row, phase):
    deadline = time.monotonic() + 45
    while time.monotonic() < deadline:
        if process is not None and process.poll() is not None:
            raise RuntimeError('Sudo wrapper exited before expected live guardian state')
        value = context(directory)
        if value:
            assert value['uid'] == 1300
            if phase.get('guardian_pid'):
                assert phase['guardian_pid'] == value['guardian_pid']
            phase['guardian_pid'] = value['guardian_pid']
            current = Path(phase['provider']).stat()
            assert (value['source_dev'], value['source_ino'], value['source_rdev']) == (current.st_dev, current.st_ino, current.st_rdev)
            assert value['source_size'] == row['filesystem_bytes']
            assert value['logical_sector'] == 512 and value['physical_sector'] == 0
            phase['last_discovery'] = value
            save()
            if value['state'] == 5 or value['error']:
                raise RuntimeError('Guardian retained an actual runtime failure')
            if value['state'] == wanted:
                return value
        time.sleep(0.05)
    raise RuntimeError('Guardian observation deadline; retain all resources without signals')


def rpc(directory, operation, phase, logs, label):
    result = privileged([binary, '--rpc-root-v2', directory, operation], logs, label, timeout=10)
    value = json.loads(result.stdout)
    assert value['verified'] and value['error'] == 0
    assert value['uid'] == 1300 and value['rpc_uid'] == value['guardian_uid'] == 0
    assert value['guardian_pid'] == phase['guardian_pid']
    phase.setdefault('rpc', []).append(value)
    save()
    return value


if arguments.recover_initial_harness:
    # Recover only the exact live mount retained before the first payload call.
    # Preserve the failed receipt; never claim a new parent owns the old child.
    output = base / 'host-finish-20261128-guardian-provider-pilot-01'
    report = json.loads((output / 'result.json').read_text())
    assert report['status'] == 'failed-retained' and len(report['rows']) == 1
    row = report['rows'][0]
    assert row['filesystem'] == 'xfs' and row['error'] == 'AssertionError()' and len(row['phases']) == 1
    phase = row['phases'][0]
    assert 'payload' not in phase and 'native_worker_credentials' in phase
    assert phase['guardian_pid'] == 8253 and phase['last_discovery']['worker_pid'] == 8257
    directory, target = Path(phase['directory']), Path(row['target'])
    trusted(binary)
    assert payload.file_hash(binary) == manifest['binary_sha256']
    assert native.mount_record(native.snapshot(job / 'mount-snapshot'), target) == phase['native_mount']
    recovery = output / 'harness-recovery'
    recovery.mkdir(mode=0o700)
    # save() now writes the recovery-only receipt, preserving original failure.
    output = recovery
    report = dict(source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'],
                  original_failure=str(recovery.parent / 'result.json'), rows=[row], status='recovering')
    live = rpc(directory, 'query', phase, recovery, 'live-query')
    assert live['state'] == 2 and live['worker_pid'] == 8257
    privileged(['/sbin/umount', target], recovery, 'normal-native-unmount', timeout=45)
    await_state(None, directory, 6, row, phase)
    closed = rpc(directory, 'close', phase, recovery, 'live-closed')
    assert closed['state'] == 6 and closed['flags'] == 127 and closed['checks'] == 1023 and closed['wait_kind'] == 1 and closed['wait_value'] == 0
    privileged(['/sbin/geli', 'detach', phase['md']], recovery, 'normal-geli-detach')
    privileged(['/sbin/mdconfig', '-d', '-u', phase['md'].removeprefix('/dev/md')], recovery, 'normal-md-detach')
    terminal = rpc(directory, 'retire', phase, recovery, 'native-terminal-retire')
    assert terminal['state'] == 7
    report.update(status='closed', worker_owned_wait_authority='live root guardian wait0',
                  guardian_exit_authority='native RPC exact live kqueue NOTE_EXIT exit0 and ACK',
                  original_sudo_wrapper_wait='original Python controller exited; no new owned-wait claim')
    phase.update(md_attached=False, geli_attached=False)
    save()
    print(json.dumps({'status': report['status'], 'result': str(output / 'result.json')}))
    raise SystemExit(0)

save()
assert shutil.disk_usage('/').free >= 2048 * 1024 * 1024
assert shutil.disk_usage(base).free >= 6 * 1024 * 1024 * 1024
assert not privileged(['/sbin/mdconfig', '-lv'], output, 'initial-md').stdout.strip()
assert not private.exists()
trusted(binary.parent.parent.parent, directory=True)
trusted(private.parent, directory=True)
if not binary.parent.parent.exists():
    privileged(['/bin/mkdir', '-m', '0755', binary.parent.parent], output, 'install-prefix')
    privileged(['/bin/mkdir', '-m', '0755', binary.parent], output, 'install-bin')
    privileged(['/usr/bin/install', '-o', 'root', '-g', 'wheel', '-m', '0555', image / 'lklfuse', binary], output, 'install-elf')
trusted(binary)
assert payload.file_hash(binary) == manifest['binary_sha256']
privileged(['/bin/mkdir', '-m', '0700', private], output, 'private-root')
for filesystem in ('xfs', 'btrfs'):
    root = output / filesystem
    root.mkdir(mode=0o700)
    target = Path(tempfile.mkdtemp(prefix='lfbg-provider-', dir='/tmp'))
    original, outer = seed / filesystem / 'image.raw', root / 'encrypted.img'
    size = (512 if filesystem == 'xfs' else 2048) * 1024 * 1024
    row = dict(filesystem=filesystem, seed=str(original), encrypted=str(outer), target=str(target),
               filesystem_bytes=size, phases=[], status='running',
               format_origin='Previously formatted native control with caller-owned root; no chmod/chown after mounting')
    report['rows'].append(row)
    process = holder = None
    try:
        before = privileged(['/sbin/sha256', '-q', original], root, 'seed-before', timeout=90).stdout.decode().strip()
        row['seed_sha256'] = before
        fd = os.open(outer, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        with os.fdopen(fd, 'wb') as stream:
            stream.truncate(size + 512)
            stream.flush()
            os.fsync(stream.fileno())
        password = root / '.test-password'
        fd = os.open(password, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        with os.fdopen(fd, 'wb') as stream:
            stream.write((secrets.token_urlsafe(48) + '\n').encode())
            stream.flush()
            os.fsync(stream.fileno())
        expected = payload.load_payload(base / 'payload', None)
        deleted = None
        for operation in ('write', 'append', 'verify'):
            logs = root / operation
            logs.mkdir(mode=0o700)
            directory = private / (filesystem + '-' + operation)
            privileged(['/bin/mkdir', '-m', '0700', directory], logs, 'private-phase')
            phase = dict(phase=operation, directory=str(directory), status='starting')
            row['phases'].append(phase)
            md = '/dev/' + privileged(['/sbin/mdconfig', '-a', '-t', 'vnode', '-f', outer, '-S', '512'], logs, 'md-attach').stdout.decode().strip()
            phase.update(md=md, provider=md + '.eli', md_attached=True, geli_attached=False)
            save()
            if operation == 'write':
                privileged(['/sbin/geli', 'init', '-B', 'none', '-e', 'AES-XTS', '-l', '256', '-s', '512', '-i', '600000', '-J', password, md], logs, 'geli-init', timeout=90)
            privileged(['/sbin/geli', 'attach', '-j', password, md], logs, 'geli-attach', timeout=90)
            phase['geli_attached'] = True
            provider = Path(phase['provider'])
            geometry = privileged(['/usr/sbin/diskinfo', provider], logs, 'provider-geometry').stdout.decode().split()
            assert int(geometry[1]) == 512 and int(geometry[2]) == size
            phase['provider_geometry'] = geometry
            m = provider.lstat()
            assert stat.S_ISCHR(m.st_mode) and m.st_uid == 0 and not m.st_mode & 0o022
            phase['provider_metadata'] = dict(uid=m.st_uid, gid=m.st_gid, mode=oct(stat.S_IMODE(m.st_mode)), rdev=m.st_rdev, device=m.st_dev, inode=m.st_ino)
            phase['native_md_binding'] = privileged(['/sbin/mdconfig', '-l', '-v', '-u', md.removeprefix('/dev/md')], logs, 'md-binding').stdout.decode()
            assert str(outer) in phase['native_md_binding']
            if operation == 'write':
                privileged(['/bin/dd', 'if=' + str(original), 'of=' + str(provider), 'bs=1m'], logs, 'seed-provider', timeout=180)
            out = (logs / 'guardian.stdout').open('xb')
            err = (logs / 'guardian.stderr').open('xb')
            process = subprocess.Popen(['/usr/local/bin/sudo', '-n', str(binary), '--guardian-root-v2', str(directory), str(provider), str(target), filesystem, '1300'],
                                       stdin=subprocess.DEVNULL, stdout=out, stderr=err, start_new_session=True,
                                       env={'PATH': '/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin', 'LANG': 'C', 'LC_ALL': 'C'})
            out.close()
            err.close()
            phase['sudo_wrapper_pid'] = process.pid
            save()
            discovery = await_state(process, directory, 2, row, phase)
            live = rpc(directory, 'query', phase, logs, 'live-query')
            assert live['state'] == 2 and live['worker_pid'] == discovery['worker_pid']
            mounted = native.mount_record(native.snapshot(job / 'mount-snapshot'), target)
            assert mounted['owner'] == 1300 and not mounted['readonly'] and mounted['source'] == str(provider) and mounted['fstype'] == 'fusefs'
            assert live['native_fsid'] == [value & 0xffffffff for value in mounted['fsid']]
            phase['native_mount'] = mounted
            ids = privileged(['/usr/bin/procstat', '-s', str(live['worker_pid'])], logs, 'actual-worker-credentials').stdout.decode().splitlines()
            columns = ids[0].split()
            values = ids[1].split()
            credentials = dict(zip(columns, values))
            assert int(credentials['PID']) == live['worker_pid']
            assert all(int(credentials[key]) == 1300 for key in ('EUID', 'RUID', 'SVUID', 'EGID', 'RGID', 'SVGID'))
            phase['native_worker_credentials'] = credentials
            fds = privileged(['/usr/bin/procstat', '-f', str(live['worker_pid'])], logs, 'actual-worker-fds').stdout.decode()
            assert str(provider) in fds and str(directory / 'status') not in fds and str(directory / 'guardian.sock') not in fds
            privileged(['/usr/bin/procstat', '-f', str(live['guardian_pid'])], logs, 'actual-root-guardian-fds')
            failed = privileged(['/sbin/geli', 'detach', md], logs, 'busy-provider-detach', required=False)
            assert failed.returncode != 0 and provider.exists()
            busy_provider = rpc(directory, 'query', phase, logs, 'after-provider-busy-query')
            assert busy_provider['state'] == 2 and native.mount_record(native.snapshot(job / 'mount-snapshot'), target) == mounted
            phase['native_provider_busy_refusal'] = True
            proof = payload.bounded_payload_call(lambda: payload.payload_phase(
                target, expected, operation, filesystem, freebsd_snapshot=job / 'mount-snapshot',
                namespace_receipt=logs / 'namespace.json' if operation == 'write' else None,
                deleted_namespace=deleted), 90)
            phase['payload'] = proof
            if operation == 'write':
                deleted = proof['deleted_namespace']
                holder = subprocess.Popen([sys.executable, '-c',
                    'import os,sys;os.chdir(sys.argv[1]);print("held",flush=True);sys.stdin.buffer.read()', str(target)],
                    stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                assert select.select([holder.stdout], [], [], 5)[0]
                assert holder.stdout.readline().strip() == b'held'
                failed = privileged(['/sbin/umount', target], logs, 'busy-unmount', required=False)
                assert failed.returncode != 0 and native.mount_record(native.snapshot(job / 'mount-snapshot'), target) == mounted
                busy = rpc(directory, 'close', phase, logs, 'busy-live-close')
                assert busy['state'] == 2 and not busy['flags'] and not busy['wait_kind'] and process.poll() is None
                phase['busy_preserved_payload'] = payload.bounded_payload_call(lambda: payload.verify_payload(target, expected), 30)
                holder.communicate(timeout=5)
                assert holder.returncode == 0
                holder = None
                phase['busy_retry_after_owned_consumer_exit'] = True
            if operation == 'append':
                expected['page.txt'] += payload.APPEND
                expected['second.txt'] = payload.SECOND
            privileged(['/sbin/umount', target], logs, 'normal-native-unmount', timeout=45)
            await_state(process, directory, 6, row, phase)
            closed = rpc(directory, 'close', phase, logs, 'live-closed')
            assert closed['state'] == 6 and closed['flags'] == 127 and closed['checks'] == 1023 and closed['wait_kind'] == 1 and closed['wait_value'] == 0
            privileged(['/sbin/geli', 'detach', md], logs, 'normal-geli-detach')
            phase['geli_attached'] = False
            privileged(['/sbin/mdconfig', '-d', '-u', md.removeprefix('/dev/md')], logs, 'normal-md-detach')
            phase['md_attached'] = False
            phase['outer_detach'] = 'native nonforced GELI and MD detach completed after live released-clean proof, before RETIRE'
            retired = rpc(directory, 'retire', phase, logs, 'terminal-retire')
            assert retired['state'] == 7 and retired['flags'] == 127 and retired['checks'] == 1023
            phase['sudo_wrapper_owned_wait'] = process.wait(timeout=5)
            assert phase['sudo_wrapper_owned_wait'] == 0
            phase['guardian_terminal_wait_authority'] = 'Exact live root guardian kqueue NOTE_EXIT exit0 and authenticated terminal ACK inside native RPC; Python wait owns only sudo wrapper'
            phase['status'] = 'passed'
            process = None
            save()
        after = privileged(['/sbin/sha256', '-q', original], root, 'seed-after', timeout=90).stdout.decode().strip()
        assert after == before
        row.update(status='passed', original_seed_unchanged=True, final_sha256=row['phases'][-1]['payload']['verify_sha256'])
    except BaseException as error:
        row.update(status='failed-retained', error=repr(error), no_automatic_cleanup=True)
        if isinstance(error, payload.PayloadWorkerError):
            row['payload_worker'] = error.worker
    finally:
        if process is not None:
            row.update(sudo_wrapper_pid=process.pid, sudo_wrapper_observed_exit=process.poll(), sudo_wrapper_retained=process.poll() is None)
        if holder is not None:
            row.update(consumer_pid=holder.pid, consumer_observed_exit=holder.poll(), consumer_retained=holder.poll() is None)
        save()
    if row['status'] != 'passed':
        break
report['status'] = 'passed' if len(report['rows']) == 2 and all(x['status'] == 'passed' for x in report['rows']) else 'failed-retained'
save()
print(json.dumps({'status': report['status'], 'result': str(output / 'result.json')}))
raise SystemExit(0 if report['status'] == 'passed' else 1)
