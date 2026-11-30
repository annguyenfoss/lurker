#!/usr/bin/env python3
"""Real regular-file XFS/Btrfs guardian pilot; no product/provider admission."""
import fcntl
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import select
import shutil
import stat
import subprocess
import sys
import tempfile
import time

assert platform.system() == 'FreeBSD' and os.getuid() == os.geteuid() == 1300
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
source = Path.cwd()
sys.path.insert(0, str(source / 'scripts'))
import native_mount_snapshot as native
spec = importlib.util.spec_from_file_location('payload', source / 'scripts/test-filesystem-cli.py')
payload = importlib.util.module_from_spec(spec)
spec.loader.exec_module(payload)
base = Path('/srv/lurker-fresh-20261127')
image = base / 'host-finish-20261128-guardian-image-01'
binary = image / 'lklfuse'
assert payload.file_hash(binary) == '26eb18b27d60487492941d9c527fb49111fe51c3f7d8fed251ccdc88ceeed4a8'
assert payload.file_hash(image / 'host-tool.json') == '48457a39bf95ddbc1d7864a954ff5192b1b8db6aaa12eb3c4601d7edfa1705ff'
manifest = json.loads((image / 'host-tool.json').read_text())
for name, expected in manifest['guardian_inputs'].items():
    assert payload.file_hash(source / name) == expected
assert payload.file_hash(Path(manifest['host_fuse']['path']).resolve()) == manifest['host_fuse']['sha256']
seed = base / 'fixtures/lkl-native-request-lklfuse-host-io-final12-1795755840'
seed_result = json.loads((seed / 'result.json').read_text())
assert seed_result['status'] == 'passed' and seed_result['driver_sha256'] == '0535ad961bbbb06997586465288fdd47fc782b7a34f326b8e31116caecce93df'
output = base / 'host-finish-20261128-guardian-real-pilot-01'
output.mkdir(mode=0o700)
report = dict(source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'], binary=str(binary),
              binary_sha256=manifest['binary_sha256'], uid=os.getuid(), euid=os.geteuid(),
              qualification='Real external driver/guardian on copies of previously formatted regular-file controls; not new Create, provider, encrypted product or frontend admission',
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


def context(path):
    m = path.lstat()
    assert stat.S_ISREG(m.st_mode) and m.st_uid == 1300 and stat.S_IMODE(m.st_mode) == 0o600 and m.st_nlink == 1
    data = path.read_bytes()
    if len(data) != 512 or data[:4] != b'LFG2':
        return None
    # Discovery only; the C RPC validates the entire frame and native live peer.
    value = {name: int.from_bytes(data[offset:offset + size], 'big') for name, offset, size in
             [('state', 12, 2), ('error', 20, 4), ('uid', 104, 8), ('guardian_pid', 112, 8),
              ('worker_pid', 136, 8), ('source_dev', 176, 8), ('source_ino', 184, 8),
              ('source_size', 192, 8), ('error_stage', 296, 4)]}
    value['frame_sha256'] = hashlib.sha256(data).hexdigest()
    return value


def await_state(process, directory, wanted, row, phase):
    deadline = time.monotonic() + 45
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError('Guardian exited before its expected live state')
        try:
            value = context(directory / 'status')
        except FileNotFoundError:
            value = None
        if value:
            assert value['guardian_pid'] == process.pid and value['uid'] == 1300
            current = Path(row['copy']).stat()
            assert (value['source_dev'], value['source_ino'], value['source_size']) == (current.st_dev, current.st_ino, current.st_size)
            phase['last_discovery'] = value
            save()
            if value['state'] == 5 or value['error']:
                raise RuntimeError('Guardian retained an actual runtime failure')
            if value['state'] == wanted:
                return value
        time.sleep(0.05)
    raise RuntimeError('Guardian observation deadline; no signals or cleanup authorized')


def rpc(directory, operation, phase, label):
    result = command([binary, '--rpc-v2', directory, operation], directory, label, timeout=10)
    value = json.loads(result.stdout)
    assert value['verified'] and value['error'] == 0
    phase.setdefault('rpc', []).append(value)
    save()
    return value


save()
assert shutil.disk_usage('/').free >= 2048 * 1024 * 1024
assert shutil.disk_usage(base).free >= 6 * 1024 * 1024 * 1024
assert not command(['sudo', '-n', '/sbin/mdconfig', '-lv'], output, 'initial-md').stdout.strip()
for filesystem in ('xfs', 'btrfs'):
    root = output / filesystem
    root.mkdir(mode=0o700)
    target = Path(tempfile.mkdtemp(prefix='lfbg-real-', dir='/tmp'))
    original, copy = seed / filesystem / 'image.raw', root / 'image.raw'
    row = dict(filesystem=filesystem, seed=str(original), copy=str(copy), target=str(target),
               phases=[], status='running', original_seed_permissions='Historical native control assigned root owner1300 mode0755 before its original caller tests; this pilot never changes mounted-root permissions')
    report['rows'].append(row)
    process = None
    holder = None
    try:
        before = command(['sudo', '-n', '/sbin/sha256', '-q', original], root, 'seed-before', timeout=60).stdout.decode().strip()
        command(['sudo', '-n', '/usr/bin/install', '-o', '1300', '-g', '1300', '-m', '0600', original, copy], root, 'copy-seed', timeout=120)
        assert payload.file_hash(copy) == before
        row['seed_sha256'] = before
        row['format_control'] = command(['/usr/bin/file', copy], root, 'native-format').stdout.decode()
        expected = payload.load_payload(base / 'payload', None)
        deleted = None
        for operation in ('write', 'append', 'verify'):
            directory = root / operation
            directory.mkdir(mode=0o700)
            phase = dict(phase=operation, directory=str(directory), status='starting',
                         outer_detach='not applicable: regular source has no outer crypto/provider')
            row['phases'].append(phase)
            out = (directory / 'guardian.stdout').open('xb')
            err = (directory / 'guardian.stderr').open('xb')
            process = subprocess.Popen([str(binary), '--guardian-v2', str(directory), str(copy), str(target), filesystem],
                                       stdin=subprocess.DEVNULL, stdout=out, stderr=err, start_new_session=True,
                                       env={'PATH': '/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin', 'LANG': 'C', 'LC_ALL': 'C'})
            out.close()
            err.close()
            phase['guardian_pid'] = process.pid
            save()
            discovery = await_state(process, directory, 2, row, phase)
            live = rpc(directory, 'query', phase, 'live-query')
            assert live['state'] == 2 and live['worker_pid'] == discovery['worker_pid']
            mounted = native.mount_record(native.snapshot(job / 'mount-snapshot'), target)
            assert mounted['owner'] == 1300 and not mounted['readonly'] and mounted['source'] == str(copy) and mounted['fstype'] == 'fusefs'
            assert live['native_fsid'] == [value & 0xffffffff for value in mounted['fsid']]
            phase['native_mount'] = mounted
            command(['/usr/bin/procstat', '-f', str(live['worker_pid'])], directory, 'actual-worker-fds')
            with copy.open('rb') as held:
                try:
                    fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except BlockingIOError:
                    phase['source_custody_lock_held'] = True
                else:
                    raise RuntimeError('Expected guardian source custody is not held')
            proof = payload.bounded_payload_call(lambda: payload.payload_phase(
                target, expected, operation, filesystem, freebsd_snapshot=job / 'mount-snapshot',
                namespace_receipt=directory / 'namespace.json' if operation == 'write' else None,
                deleted_namespace=deleted), 90)
            phase['payload'] = proof
            if operation == 'write':
                deleted = proof['deleted_namespace']
                holder = subprocess.Popen([sys.executable, '-c',
                    'import os,sys;os.chdir(sys.argv[1]);print("held",flush=True);sys.stdin.buffer.read()', str(target)],
                    stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                assert select.select([holder.stdout], [], [], 5)[0]
                assert holder.stdout.readline().strip() == b'held'
                failed = command(['/sbin/umount', target], directory, 'busy-unmount', required=False)
                assert failed.returncode != 0 and native.mount_record(native.snapshot(job / 'mount-snapshot'), target) == mounted
                busy = rpc(directory, 'close', phase, 'busy-live-close')
                assert busy['state'] == 2 and not busy['flags'] and not busy['wait_kind'] and process.poll() is None
                phase['busy_preserved_payload'] = payload.bounded_payload_call(lambda: payload.verify_payload(target, expected), 30)
                holder.communicate(timeout=5)
                assert holder.returncode == 0
                holder = None
                phase['busy_retry_after_owned_consumer_exit'] = True
            if operation == 'append':
                expected['page.txt'] += payload.APPEND
                expected['second.txt'] = payload.SECOND
            command(['/sbin/umount', target], directory, 'normal-native-unmount', timeout=45)
            await_state(process, directory, 6, row, phase)
            closed = rpc(directory, 'close', phase, 'live-closed')
            assert closed['state'] == 6 and closed['flags'] == 127 and closed['checks'] == 1023 and closed['wait_kind'] == 1 and closed['wait_value'] == 0
            retired = rpc(directory, 'retire', phase, 'terminal-retire')
            assert retired['state'] == 7 and retired['flags'] == 127 and retired['checks'] == 1023
            phase['guardian_owned_wait'] = process.wait(timeout=5)
            assert phase['guardian_owned_wait'] == 0
            phase['status'] = 'passed'
            process = None
            save()
        after = command(['sudo', '-n', '/sbin/sha256', '-q', original], root, 'seed-after', timeout=60).stdout.decode().strip()
        assert after == before
        row.update(status='passed', original_seed_unchanged=True, final_sha256=row['phases'][-1]['payload']['verify_sha256'])
    except BaseException as error:
        row.update(status='failed-retained', error=repr(error), no_automatic_cleanup=True)
        if isinstance(error, payload.PayloadWorkerError):
            row['payload_worker'] = error.worker
    finally:
        if process is not None:
            row.update(guardian_pid=process.pid, guardian_observed_exit=process.poll(), guardian_retained=process.poll() is None)
        if holder is not None:
            row.update(consumer_pid=holder.pid, consumer_observed_exit=holder.poll(), consumer_retained=holder.poll() is None)
        save()
    if row['status'] != 'passed':
        break
report['status'] = 'passed' if len(report['rows']) == 2 and all(x['status'] == 'passed' for x in report['rows']) else 'failed-retained'
save()
print(json.dumps({'status': report['status'], 'result': str(output / 'result.json')}))
raise SystemExit(0 if report['status'] == 'passed' else 1)
