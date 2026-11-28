#!/usr/bin/env python3
"""Installed GELI/XFS+Btrfs product pilot; preserve failed fixtures and receipts."""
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
parser.add_argument('--attempt', type=int, default=4)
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
prefix = Path('/usr/local/libexec/lurker-host-finish-20261128-guardian-product01')
product_source = 'e95cd316487aa87cd64f28ff738872b171328c73'
product_hashes = {'lurker': 'fd2638b794ba598b90263c30490965a1320236deefa96a6931991135f5e52072',
                  'lurker-helper': '6bc9f2072717a8fa56b4675bf26c466beded7aae83aff057962791081e600bbd'}
parent = Path('/var/run/lurker-product-mounts-20261128')
report = dict(source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'], product_source=product_source, status='preflight',
              qualification='Installed development CLI/helper GELI file containers; final canonical package/Slint/device/shutdown qualification remains',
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
    assert digest(driver) == 'faf953f516d30643ce21e4351413056781d22314419c56257f22e2a8d41ab45c'
    assert run([driver, '--freebsd-guardian-version'], 'driver-version').stdout.strip() == b'freebsd-lkl-guardian-4'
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
    for filesystem, size in (('xfs', '0.5'), ('btrfs', '2')):
        row = dict(filesystem=filesystem, backend='geli', source_kind='file-container', status='running')
        report['rows'].append(row)
        if filesystem == 'xfs':
            # Reuse the completed, closed XFS CLI row from attempt03. Only its
            # following helper controls were interrupted by a harness assertion.
            previous = base / 'host-finish-20261128-guardian-product-03'
            prior = json.loads((previous / 'result.json').read_text())
            assert prior['product_source'] == product_source and prior['binaries'] == product_hashes
            old = prior['rows'][0]
            assert old['filesystem'] == 'xfs' and old['cli_exit'] == 0
            receipt = old['cli']
            assert receipt['commit'] == product_source and receipt['binary_sha256'] == product_hashes['lurker']
            assert receipt['status'] == 'passed' and not receipt['mount_remaining']
            mountpoint = Path(receipt['mountpoint'])
            assert mountpoint == parent / 'xfs-03' and not os.path.ismount(mountpoint)
            password = (previous / 'xfs-password').read_text()
            row.update(cli_exit=0, carried_cli_receipt=str(previous / 'result.json'))
        else:
            mountpoint = parent / f'{filesystem}-{arguments.attempt:02d}'
            root(['/bin/mkdir', '-m', '0700', mountpoint], filesystem + '-mount-leaf')
            root(['/usr/sbin/chown', '1300:1300', mountpoint], filesystem + '-unmounted-leaf-owner')
            password = 'Lurker9!' + secrets.token_urlsafe(24)
            password_path = output / (filesystem + '-password')
            with os.fdopen(os.open(password_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), 'w') as stream:
                stream.write(password)
                stream.flush()
                os.fsync(stream.fileno())
            argv = [sys.executable, str(source / 'scripts/test-filesystem-cli.py'), '--binary', str(prefix / 'lurker'),
                    '--backend', 'geli', '--sudo-cli', '--filesystem', filesystem, '--size-gb', size,
                    '--root', str(output), '--mountpoint', str(mountpoint), '--auto-detect',
                    '--commit', product_source, '--payload-dir', str(base / 'payload'),
                    '--timeout', '180', '--freebsd-mount-snapshot', str(job / 'mount-snapshot'),
                    '--namespace-probe', '--freebsd-privacy', '--password-file', str(password_path)]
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
        assert image.stat().st_uid == 1300 and stat.S_IMODE(image.stat().st_mode) == 0o600
        alias = output / (filesystem + '-alias.img')
        alias.symlink_to(image)
        request = dict(action='mount', privilege_mode='privileged', source=str(alias),
                       peer_sources=[], allow_degraded=False, mountpoint=str(mountpoint), tag=None,
                       volume_type='auto', passphrase=password, keyfile=None, readonly=False)
        bad = dict(request, passphrase='deliberately wrong password')
        row['wrong_credentials'] = helper(bad, filesystem + '-wrong-password', False)
        assert 'Wrong key' in row['wrong_credentials']['response']['error']
        idle(filesystem + '-after-wrong-password')
        row['helper_open_alias'] = helper(request, filesystem + '-helper-open')
        row['helper_mount'] = native.mount_record(native.snapshot(job / 'mount-snapshot'), mountpoint)
        assert row['helper_mount']['fstype'] == 'fusefs' and not row['helper_mount']['readonly']
        duplicate = dict(request, source=str(image))
        row['duplicate_canonical_source'] = helper(duplicate, filesystem + '-duplicate-source', False)
        expected = suite.load_payload(base / 'payload', None)
        expected['page.txt'] += suite.APPEND
        expected['second.txt'] = suite.SECOND
        row['helper_reopen_payload'] = suite.bounded_payload_call(
            lambda: suite.payload_phase(mountpoint, expected, 'verify', filesystem, 'geli', image,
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
        before = digest(image)
        overwrite = suite.terminal(['/usr/local/bin/sudo', '-n', str(prefix / 'lurker'), 'create', '--type', 'geli', '--filesystem', filesystem,
                                    '--color=never', str(image), size], password, 180, output / (filesystem + '-overwrite-refusal.log'))
        assert overwrite['exit_code'] != 0 and not overwrite['timed_out'] and digest(image) == before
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
