#!/usr/bin/env python3
"""Native saved-context RPC against real, previously encrypted GELI fixtures."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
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
image = base / 'host-finish-20261128-guardian-image-03'
assert payload.file_hash(image / 'host-tool.json') == '9f8b5d8280063d07aa2c8d447ffee2170e2ff4562e2634c9e5c82c404ce7881e'
manifest = json.loads((image / 'host-tool.json').read_text())
assert manifest['guardian_protocol'] == 'freebsd-lkl-guardian-3'
assert payload.file_hash(image / 'lklfuse') == manifest['binary_sha256'] == '096ecce6e190a5bb2c1f7dd6ddbbf2ef25f16a480efc85624634338af4bc973c'
for name, expected in manifest['guardian_inputs'].items():
    assert payload.file_hash(source / name) == expected
assert payload.file_hash(Path(manifest['host_fuse']['path']).resolve()) == manifest['host_fuse']['sha256']
previous = base / 'host-finish-20261128-guardian-provider-pilot-02'
prior = json.loads((previous / 'result.json').read_text())
assert prior['status'] == 'passed'
output = base / 'host-finish-20261128-guardian-bound-pilot-01'
output.mkdir(mode=0o700)
binary = Path('/usr/local/libexec/lurker-host-finish-20261128-guardian03/bin/lklfuse')
private = Path('/var/run/lurker-guardian-bound-pilot-20261128-01')
report = dict(source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'], binary=str(binary),
              binary_sha256=manifest['binary_sha256'], rows=[], status='running',
              qualification='Native externally supplied saved RUNNING context, not persisted product Registry/Create/device/frontend admission')


def save():
    payload.atomic_json(output / 'result.json', report)


def run(argv, logs, label, required=True, data=None, timeout=30):
    p = subprocess.run(list(map(str, argv)), input=data, capture_output=True, timeout=timeout)
    (logs / (label + '.stdout')).write_bytes(p.stdout)
    (logs / (label + '.stderr')).write_bytes(p.stderr)
    if required and p.returncode:
        raise RuntimeError(label + ' failed; retained stderr')
    return p


def root(argv, logs, label, **kwargs):
    return run(['/usr/local/bin/sudo', '-n', *argv], logs, label, **kwargs)


def trusted(path, directory=False):
    for p in (path, *path.parents):
        m = p.lstat()
        assert m.st_uid == 0 and not m.st_mode & 0o022
        assert stat.S_ISDIR(m.st_mode) if p != path or directory else stat.S_ISREG(m.st_mode)


def read_status(directory):
    # Nonce-bearing discovery context remains in memory, never in test logs.
    p = subprocess.run(['/usr/local/bin/sudo', '-n', '/bin/cat', str(directory / 'status')],
                       stdin=subprocess.DEVNULL, capture_output=True, timeout=5)
    return p.stdout if p.returncode == 0 and len(p.stdout) == 512 else None


def field(data, offset, size=8):
    return int.from_bytes(data[offset:offset + size], 'big')


def wait_state(process, directory, wanted):
    deadline = time.monotonic() + 45
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError('Sudo wrapper exited before expected live state')
        frame = read_status(directory)
        if frame:
            if field(frame, 12, 2) == 5 or field(frame, 20, 4):
                raise RuntimeError('Guardian retained an actual runtime failure')
            if field(frame, 12, 2) == wanted:
                return frame
        time.sleep(0.05)
    raise RuntimeError('Observation deadline; no signals or automatic teardown')


def rpc(directory, operation, expected, row, label):
    p = root([binary, '--rpc-root-bound-v2', directory, operation], Path(row['logs']), label, data=expected, timeout=10)
    value = json.loads(p.stdout)
    assert value['verified'] and value['error'] == 0 and value['uid'] == 1300 and value['rpc_uid'] == value['guardian_uid'] == 0
    assert value['guardian_pid'] == field(expected, 112) and value['worker_pid'] == field(expected, 136)
    row.setdefault('rpc', []).append(value)
    save()
    return value


save()
assert shutil.disk_usage('/').free >= 2048 * 1024 * 1024 and shutil.disk_usage(base).free >= 6 * 1024 * 1024 * 1024
assert not root(['/sbin/mdconfig', '-lv'], output, 'initial-md').stdout.strip()
assert not binary.parent.parent.exists() and not private.exists()
trusted(binary.parent.parent.parent, True)
trusted(private.parent, True)
root(['/bin/mkdir', '-m', '0755', binary.parent.parent], output, 'install-prefix')
root(['/bin/mkdir', '-m', '0755', binary.parent], output, 'install-bin')
root(['/usr/bin/install', '-o', 'root', '-g', 'wheel', '-m', '0555', image / 'lklfuse', binary], output, 'install-elf')
trusted(binary)
assert payload.file_hash(binary) == manifest['binary_sha256']
root(['/bin/mkdir', '-m', '0700', private], output, 'private-root')
for filesystem in ('xfs', 'btrfs'):
    logs = output / filesystem
    logs.mkdir(mode=0o700)
    target = Path(tempfile.mkdtemp(prefix='lfbg-bound-', dir='/tmp'))
    directory = private / filesystem
    fixture = previous / filesystem
    row = dict(filesystem=filesystem, logs=str(logs), target=str(target), directory=str(directory),
               encrypted=str(fixture / 'encrypted.img'), status='starting', negative_cases=[])
    report['rows'].append(row)
    process = None
    try:
        root(['/bin/mkdir', '-m', '0700', directory], logs, 'private-phase')
        md = '/dev/' + root(['/sbin/mdconfig', '-a', '-t', 'vnode', '-f', fixture / 'encrypted.img', '-S', '512'], logs, 'md-attach').stdout.decode().strip()
        row.update(md=md, provider=md + '.eli', md_attached=True, geli_attached=False)
        save()
        root(['/sbin/geli', 'attach', '-j', fixture / '.test-password', md], logs, 'geli-attach', timeout=90)
        row['geli_attached'] = True
        with (logs / 'guardian.stdout').open('xb') as out, (logs / 'guardian.stderr').open('xb') as err:
            process = subprocess.Popen(['/usr/local/bin/sudo', '-n', str(binary), '--guardian-root-v2', str(directory), md + '.eli', str(target), filesystem, '1300'],
                                       stdin=subprocess.DEVNULL, stdout=out, stderr=err, start_new_session=True,
                                       env={'PATH': '/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin', 'LANG': 'C', 'LC_ALL': 'C'})
        row['sudo_wrapper_pid'] = process.pid
        save()
        expected = wait_state(process, directory, 2)
        row.update(guardian_pid=field(expected, 112), worker_pid=field(expected, 136),
                   saved_running_context_sha256=hashlib.sha256(expected).hexdigest())
        live = rpc(directory, 'query', expected, row, 'bound-live-query')
        assert live['state'] == 2
        mounted = native.mount_record(native.snapshot(job / 'mount-snapshot'), target)
        assert mounted['source'] == md + '.eli' and mounted['owner'] == 1300 and not mounted['readonly']
        assert live['native_fsid'] == [x & 0xffffffff for x in mounted['fsid']]
        row['native_mount'] = mounted
        root_read = root(['/usr/bin/stat', '-f', '%u:%g:%Lp', target], logs, 'root-native-access', required=False)
        row['root_native_access'] = dict(exit=root_read.returncode, value=root_read.stdout.decode().strip())
        names = {'session_nonce': 40, 'boot': 88, 'payload_uid': 111, 'guardian_pid': 119,
                 'guardian_birth': 127, 'worker_pid': 143, 'worker_birth': 151,
                 'status_inode': 175, 'source_inode': 191, 'source_bytes': 199,
                 'source_rdev': 207, 'filesystem': 215, 'native_fsid': 223,
                 'underlay_inode': 247, 'component_hash': 248, 'logical_sector': 307}
        candidates = [('partial', expected[:-1]), ('oversized', expected + b'x'),
                      ('old_text', b'freebsd-lkl-host-io-1\nnot-authority\ndrained\n')]
        for name, offset in names.items():
            changed = bytearray(expected)
            changed[offset] ^= 1
            candidates.append((name, bytes(changed)))
        for name, changed in candidates:
            for operation in ('close', 'retire'):
                refused = root([binary, '--rpc-root-bound-v2', directory, operation], logs,
                               'refuse-' + name + '-' + operation, required=False, data=changed, timeout=10)
                assert refused.returncode != 0 and not refused.stdout
            current = rpc(directory, 'query', expected, row, 'after-' + name)
            assert current['state'] == 2 and not current['flags'] and not current['wait_kind']
            assert native.mount_record(native.snapshot(job / 'mount-snapshot'), target) == mounted
            row['negative_cases'].append(name)
            save()
        content = payload.load_payload(base / 'payload', None)
        content['page.txt'] += payload.APPEND
        content['second.txt'] = payload.SECOND
        row['payload'] = payload.bounded_payload_call(lambda: payload.verify_payload(target, content), 60)
        root(['/usr/bin/procstat', '-s', str(row['worker_pid'])], logs, 'actual-worker-credentials')
        root(['/sbin/umount', target], logs, 'normal-native-unmount', timeout=45)
        wait_state(process, directory, 6)
        closed = rpc(directory, 'close', expected, row, 'bound-live-closed')
        assert closed['state'] == 6 and closed['flags'] == 127 and closed['checks'] == 1023 and closed['wait_kind'] == 1 and closed['wait_value'] == 0
        root(['/sbin/geli', 'detach', md], logs, 'normal-geli-detach')
        row['geli_attached'] = False
        root(['/sbin/mdconfig', '-d', '-u', md.removeprefix('/dev/md')], logs, 'normal-md-detach')
        row['md_attached'] = False
        retired = rpc(directory, 'retire', expected, row, 'bound-terminal-retire')
        assert retired['state'] == 7 and retired['flags'] == 127 and retired['checks'] == 1023
        row['sudo_wrapper_owned_wait'] = process.wait(timeout=5)
        assert row['sudo_wrapper_owned_wait'] == 0
        row.update(status='passed', guardian_exit_authority='native exact-live-guardian kqueue NOTE_EXIT exit0 and authenticated ACK')
        process = None
    except BaseException as error:
        row.update(status='failed-retained', error=repr(error), no_automatic_cleanup=True)
    finally:
        if process is not None:
            row['sudo_wrapper_observed_exit'] = process.poll()
        save()
    if row['status'] != 'passed':
        break
report['status'] = 'passed' if len(report['rows']) == 2 and all(x['status'] == 'passed' for x in report['rows']) else 'failed-retained'
save()
print(json.dumps({'status': report['status'], 'result': str(output / 'result.json')}))
raise SystemExit(0 if report['status'] == 'passed' else 1)
