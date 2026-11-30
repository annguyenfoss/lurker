#!/usr/bin/env python3
"""Reproduce the retained ext4 refusal on separate copies; no force or repair."""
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

assert platform.system() == 'FreeBSD' and os.getuid() == os.geteuid() == 1300
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
sys.path.insert(0, str(Path.cwd() / 'scripts'))
import native_mount_snapshot as native

spec = importlib.util.spec_from_file_location('payload', Path.cwd() / 'scripts/test-filesystem-cli.py')
payload = importlib.util.module_from_spec(spec)
spec.loader.exec_module(payload)
base = Path('/srv/lurker-fresh-20261127')
original = base / 'host-finish-20261128-ext4-preserved/failed-geli-ext4-original.img'
expected = '5fd8501bddb4c4e52c0f9812326beba77c82e10663ce67012b67f05ab1c2b9a7'
credential = base / 'fixtures/final-device-geli-ext4-4b81c91a49/.test-password'
output = base / 'host-finish-20261128-ext4-copy-diagnosis-01'
output.mkdir(mode=0o700)
report = dict(source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'], original=str(original),
              expected_sha256=expected, qualification='Diagnosis only; writable reopening remains failed',
              no_repair_or_force=True, status='running', commands=[], copies={})


def save():
    payload.atomic_json(output / 'result.json', report)


def run(argv, name, required=True, timeout=30):
    child = subprocess.run(list(map(str, argv)), capture_output=True, timeout=timeout)
    (output / (name + '.stdout')).write_bytes(child.stdout)
    (output / (name + '.stderr')).write_bytes(child.stderr)
    report['commands'].append(dict(argv=list(map(str, argv)), name=name, exit=child.returncode))
    save()
    if required and child.returncode:
        raise RuntimeError(name + ' failed; retain owned resources')
    return child


def native_attach(path, readonly):
    argv = ['sudo', '-n', '/sbin/mdconfig', '-a', '-t', 'vnode', '-f', str(path)]
    if readonly:
        argv += ['-o', 'readonly']
    name = 'readonly' if readonly else 'writable'
    device = run(argv, name + '-md-attach').stdout.decode().strip()
    assert device.startswith('md') and device[2:].isdigit()
    report['owned_native_device'] = device
    save()
    argv = ['sudo', '-n', '/sbin/geli', 'attach'] + (['-r'] if readonly else [])
    run(argv + ['-j', credential, '/dev/' + device], name + '-geli-attach')
    report['native_geli_attached'] = True
    run(['sudo', '-n', '/usr/sbin/diskinfo', '/dev/' + device + '.eli'], name + '-geometry')
    run(['sudo', '-n', '/sbin/geli', 'list', device + '.eli'], name + '-geli-state')
    return device


def native_detach(device, label):
    # Nonforced native APIs retain busy providers instead of removing their users.
    run(['sudo', '-n', '/sbin/geli', 'detach', device], label + '-geli-detach')
    report['native_geli_attached'] = False
    run(['sudo', '-n', '/sbin/mdconfig', '-d', '-u', device[2:]], label + '-md-detach')
    report['owned_native_device'] = None
    save()


save()
try:
    assert shutil.disk_usage('/').free >= 2048 * 1024 * 1024
    assert shutil.disk_usage(base).free >= 2048 * 1024 * 1024 + 2 * original.stat().st_size
    assert not run(['sudo', '-n', '/sbin/mdconfig', '-lv'], 'initial-md').stdout.strip()
    assert not run(['sudo', '-n', '/usr/bin/find', '/var/run/lurker-bsd', '-name', '*.json', '-type', 'f'], 'initial-sessions').stdout.strip()
    assert stat.S_IMODE(original.stat().st_mode) == 0o400
    report['original_before_sha256'] = payload.file_hash(original)
    assert report['original_before_sha256'] == expected and original.stat().st_size == 402653184
    for label in ('native', 'product'):
        copy = output / (label + '.img')
        shutil.copyfile(original, copy)
        copy.chmod(0o600)
        assert payload.file_hash(copy) == expected
        report['copies'][label] = dict(path=str(copy), before_sha256=expected)
    save()
    run(['/sbin/kldstat'], 'modules-before')
    device = native_attach(output / 'native.img', readonly=True)
    dump = run(['sudo', '-n', '/usr/local/sbin/dumpe2fs', '-h', '/dev/' + device + '.eli'], 'readonly-superblock')
    assert b'8c4dabb3-d19f-4fe5-9a24-2da69eb29267' in dump.stdout
    checked = run(['sudo', '-n', '/usr/local/sbin/e2fsck', '-n', '/dev/' + device + '.eli'],
                  'readonly-fsck-no', required=False, timeout=120)
    report['readonly_fsck_exit'] = checked.returncode
    assert checked.returncode == 4 and b'Inode bitmap differences' in checked.stdout
    native_detach(device, 'readonly')
    assert payload.file_hash(output / 'native.img') == expected
    device = native_attach(output / 'native.img', readonly=False)
    target = Path(tempfile.mkdtemp(prefix='lhf-ext4-diagnosis-', dir='/tmp'))
    report['native_target'] = str(target)
    mounted = run(['sudo', '-n', '/sbin/mount', '-t', 'ext2fs', '-o', 'rw',
                   '/dev/' + device + '.eli', target], 'native-ordinary-rw', required=False)
    report['native_rw_exit'] = mounted.returncode
    if mounted.returncode == 0:
        report['unexpected_native_rw_mount'] = native.mount_record(native.snapshot(job / 'mount-snapshot'), target)
        raise RuntimeError('Unexpected writable native mount; retain for review, not a qualification pass')
    assert b'Operation not permitted' in mounted.stderr
    native_detach(device, 'native-rw-refusal')
    report['copies']['native']['after_sha256'] = payload.file_hash(output / 'native.img')
    assert report['copies']['native']['after_sha256'] == expected
    binary = Path('/usr/local/libexec/lurker-host-finish-20261128-361d3c4/bin/lurker')
    for p in (binary, *binary.parents):
        m = p.lstat()
        assert m.st_uid == 0 and not m.st_mode & 0o022 and not stat.S_ISLNK(m.st_mode)
    assert payload.file_hash(binary) == 'b7cf5a21dbe9095a03555712ecc879fb2a5ff8ca91f3ebb1af7bd797a0916c29'
    # Credential bytes stay in this controller's memory and its private original file.
    secret = subprocess.run(['sudo', '-n', '/bin/cat', str(credential)], capture_output=True,
                            check=True, timeout=10).stdout.decode().rstrip('\n')
    target = Path(tempfile.mkdtemp(prefix='lhf-ext4-product-', dir='/tmp'))
    report['product_target'] = str(target)
    argv = ['/usr/local/bin/sudo', '-n', str(binary), 'mount', '--type', 'geli',
            '--color=never', str(output / 'product.img'), str(target)]
    result = payload.terminal(argv, secret, 120, output / 'product-ordinary-rw.log')
    report['product_rw'] = dict(argv=argv, **result)
    save()
    assert result['exit_code'] != 0 and not result['timed_out']
    assert b'Operation not permitted' in (output / 'product-ordinary-rw.log').read_bytes()
    assert not run(['sudo', '-n', '/sbin/mdconfig', '-lv'], 'final-md').stdout.strip()
    assert not run(['sudo', '-n', '/usr/bin/find', '/var/run/lurker-bsd', '-name', '*.json', '-type', 'f'], 'final-sessions').stdout.strip()
    report['copies']['product']['after_sha256'] = payload.file_hash(output / 'product.img')
    assert report['copies']['product']['after_sha256'] == expected
    report['original_after_sha256'] = payload.file_hash(original)
    assert report['original_after_sha256'] == expected
    assert stat.S_IMODE(original.stat().st_mode) == 0o400
    report.update(status='diagnosis-complete-writable-refusal-reproduced',
                  native_and_product_refuse_same_unchanged_bytes=True)
except BaseException as error:
    report.update(status='failed-retained', error=repr(error), no_automatic_cleanup=True)
finally:
    save()
print(json.dumps({'status': report['status'], 'receipt': str(output / 'result.json')}))
raise SystemExit(0 if report['status'] == 'diagnosis-complete-writable-refusal-reproduced' else 1)
