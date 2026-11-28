#!/usr/bin/env python3
"""Prepare and verify the assigned configured FreeBSD shutdown cohort."""
import argparse
import hashlib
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
import time

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('phase', choices=('prepare', 'postboot'))
parser.add_argument('--file-stack-cohort', action='store_true', help='Reuse the qualified file-container and Cryptomator file-backing fixtures')
arguments = parser.parse_args()
cohort = '02' if arguments.file_stack_cohort else '01'
assert platform.system() == 'FreeBSD' and os.getuid() == os.geteuid() == 1300
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
base = Path('/srv/lurker-fresh-20261127')
output = base / ('host-finish-20261128-shutdown-cohort-' + cohort)
parent = Path('/mnt/lurker-host-finish-shutdown-20261128-' + cohort)
protected = Path('/var/backups/lurker-host-finish-20261128-shutdown' + cohort)
service = Path('/usr/local/etc/rc.d/lurker_shutdown')
targets = Path('/usr/local/etc/lurker/host-finish-20261128-targets')
service_log = Path('/var/log/lurker-host-finish-20261128-shutdown' + cohort + '.log')
sys.path.insert(0, str(Path.cwd() / 'scripts'))
import native_mount_snapshot as native
spec = importlib.util.spec_from_file_location('payload_suite', Path.cwd() / 'scripts/test-filesystem-cli.py')
suite = importlib.util.module_from_spec(spec)
spec.loader.exec_module(suite)
if arguments.phase == 'prepare':
    output.mkdir(mode=0o700)
    report = dict(source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'], status='preflight', cases=[], commands=[])
else:
    report = json.loads((output / 'result.json').read_text())
    assert report['status'] == 'reboot-scheduled'
    report['postboot_harness_source'] = os.environ['LURKER_TEST_SOURCE_COMMIT']


def save():
    suite.atomic_json(output / 'result.json', report)


def run(argv, label, input=None, required=True, timeout=180):
    started = time.monotonic()
    name = f'{len(report["commands"]):04d}-{label}'
    child = subprocess.Popen(list(map(str, argv)), stdin=subprocess.PIPE if input is not None else subprocess.DEVNULL,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
    report['observed_command'] = dict(name=name, argv=list(map(str, argv)), pid=child.pid, started_unix=time.time())
    save()
    try:
        stdout, stderr = child.communicate(input=input, timeout=timeout)
    except subprocess.TimeoutExpired as error:
        (output / (name + '.partial.stdout')).write_bytes(error.stdout or b'')
        (output / (name + '.partial.stderr')).write_bytes(error.stderr or b'')
        report.update(status='command-observation-timeout-retained', no_signals_sent=True)
        save()
        raise
    r = subprocess.CompletedProcess(list(map(str, argv)), child.returncode, stdout, stderr)
    (output / (name + '.stdout')).write_bytes(r.stdout)
    (output / (name + '.stderr')).write_bytes(r.stderr)
    report['commands'].append(dict(argv=list(map(str, argv)), name=name, pid=child.pid, exit=r.returncode, elapsed_seconds=time.monotonic() - started))
    report.pop('observed_command', None)
    save()
    assert not required or r.returncode == 0, name
    return r


def root(argv, label, required=True):
    return run(['/usr/local/bin/sudo', '-n', *argv], label, required=required)


def trusted(path):
    for p in (path, *path.parents):
        m = p.lstat()
        assert m.st_uid == 0 and not m.st_mode & 0o022 and not stat.S_ISLNK(m.st_mode), str(p)


def digest(path):
    return suite.file_hash(path)


def root_hash(path):
    return root(['/sbin/sha256', '-q', path], 'protected-hash').stdout.decode().strip()


def resources(label):
    assert shutil.disk_usage('/').free >= 2048 * 1024**2
    assert shutil.disk_usage(base).free >= 8 * 1024**3
    values = run(['/sbin/sysctl', '-n', 'hw.pagesize', 'vm.stats.vm.v_free_count', 'vm.stats.vm.v_inactive_count'], label + '-memory').stdout.decode().split()
    assert int(values[0]) * (int(values[1]) + int(values[2])) >= 768 * 1024**2, 'split the cohort before arming shutdown'


def idle(label):
    assert not root(['/sbin/mdconfig', '-lv'], label + '-md').stdout.strip()
    assert not root(['/usr/bin/find', '/var/run/lurker-bsd', '-maxdepth', '1', '-name', '*.json', '-type', 'f'], label + '-sessions').stdout.strip()
    mounts = native.snapshot(job / 'mount-snapshot')
    assert not any(row['mountpoint'].startswith(str(parent) + '/') for row in mounts['mounts'])
    processes = run(['/bin/ps', '-axo', 'pid,ppid,uid,comm'], label + '-processes').stdout.decode()
    assert not any(len(line.split()) == 4 and line.split()[3].startswith(('lklfuse', 'java', 'lurker-veracrypt')) for line in processes.splitlines())
    return mounts


def credential(label):
    path = output / (label + '-password')
    with os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), 'w') as stream:
        stream.write('Lurker9!' + secrets.token_urlsafe(24))
        stream.flush()
        os.fsync(stream.fileno())
    return str(path)


def leaf(path, label):
    assert not path.exists()
    root(['/bin/mkdir', '-m', '0700', path], label + '-underlay')
    root(['/usr/sbin/chown', '1300:1300', path], label + '-unmounted-owner')


def helper(request, label):
    response = json.loads(run(['/usr/local/bin/lurker-helper', 'run'], label, input=json.dumps(request).encode()).stdout)
    assert response['ok'], (label, response)
    return response


def create(row, force=False, size=None):
    request = dict(action='create', privilege_mode='privileged', target=row['source'], peer_sources=[],
        size_gb=size, force=force, source_kind='block' if force else 'file' if size else 'directory',
        volume_type=row['backend'], cipher='aes', filesystem=row['filesystem'] if force or size else None,
        passphrase=Path(row['password_file']).read_text(), keyfile=None)
    row['create'] = helper(request, row['label'] + '-create')
    save()


def mount(row, phase):
    resources(row['label'] + '-pre-open')
    response = helper(dict(action='mount', privilege_mode='privileged', source=row['source'], peer_sources=[],
        allow_degraded=False, mountpoint=row['mountpoint'], tag=None, volume_type=row['backend'],
        passphrase=Path(row['password_file']).read_text(), keyfile=None, readonly=False), row['label'] + '-' + phase + '-open')
    row[phase + '_open'] = response
    row[phase + '_mount'] = native.mount_record(native.snapshot(job / 'mount-snapshot'), Path(row['mountpoint']))
    assert not row[phase + '_mount']['readonly']
    save()


def expected():
    data = suite.load_payload(base / 'payload', None)
    data['page.txt'] += suite.APPEND
    data['second.txt'] = suite.SECOND
    return data


def payload(row, phase):
    data = expected()
    def operation():
        proof = suite.payload_phase(Path(row['mountpoint']), data, 'verify', row['filesystem'], row['backend'],
            Path(row['source']), job / 'mount-snapshot', deleted_namespace=row.get('deleted_namespace'))
        proof['actual_uid'] = os.getuid()
        proof['actual_euid'] = os.geteuid()
        assert proof['actual_uid'] == proof['actual_euid'] == 1300
        if phase == 'postboot':
            value = ('postboot writable ' + row['label'] + '\n').encode()
            path = Path(row['mountpoint']) / 'postboot-write.txt'
            suite.payload_write(path, value)
            assert path.read_bytes() == value
            proof['new_write_sha256'] = hashlib.sha256(value).hexdigest()
        return proof
    row[phase + '_payload'] = suite.bounded_payload_call(operation, 180)
    save()


def seed(row):
    data = suite.load_payload(base / 'payload', None)
    def operation():
        suite.payload_phase(Path(row['mountpoint']), data, 'write', row['filesystem'], row['backend'], Path(row['source']), job / 'mount-snapshot')
        suite.payload_phase(Path(row['mountpoint']), data, 'append', row['filesystem'], row['backend'], Path(row['source']), job / 'mount-snapshot')
    suite.bounded_payload_call(operation, 180)
    payload(row, 'initial')


def new_row(label, backend, filesystem, source, password_file, login, target=None, deleted=None):
    target = target or parent / label
    leaf(target, label)
    row = dict(label=label, backend=backend, filesystem=filesystem, source=str(source), mountpoint=str(target),
               password_file=str(password_file), login=login, status='prepared')
    if deleted:
        row['deleted_namespace'] = deleted
    report['cases'].append(row)
    save()
    return row


save()
candidate = json.loads((base / 'host-finish-20261128-canonical-package-02/result.json').read_text())
assert candidate['status'] == 'passed'
assert json.loads((base / 'host-finish-20261128-package-desktop-04/result.json').read_text())['status'] == 'passed'
for name, value in candidate['products'].items():
    path = Path('/usr/local/bin') / name
    trusted(path)
    assert digest(path) == value
plan_path = Path('/var/run/lurker-host-finish-device-plan-20261128-01.json') if arguments.phase == 'prepare' and not arguments.file_stack_cohort else (Path('/var/backups/lurker-host-finish-20261128-shutdown01/device-plan.json') if arguments.phase == 'prepare' else protected / 'device-plan.json')
trusted(plan_path)
assert digest(plan_path) == 'b47c8864bae35031544b097bc549f026c56965dc127737284820b6ecc377dbd4'
plan = json.loads(plan_path.read_text())
assert plan['serial'] == 'lurker-hf28-freebsd' and plan['disk'] == '/dev/vtbd5'
assert root(['/sbin/geom', '-p', 'vtbd5'], 'owned-disk-serial').stdout.decode().count('ident: lurker-hf28-freebsd') == 1
assert root(['/usr/sbin/diskinfo', plan['disk']], 'owned-disk-geometry').stdout.decode().split()[:3] == [plan['disk'], '512', '25769803776']
boot = run(['/sbin/sysctl', '-n', 'kern.boottime'], 'boot-identity').stdout.decode().strip()
preserved_ext4 = Path('/srv/lurker-fresh-20261127/host-finish-20261128-ext4-preserved/failed-geli-ext4-original.img')
assert root_hash(preserved_ext4) == '5fd8501bddb4c4e52c0f9812326beba77c82e10663ce67012b67f05ab1c2b9a7'
report[arguments.phase + '_preserved_ext4_sha256'] = root_hash(preserved_ext4)

if arguments.phase == 'prepare':
    resources('initial')
    report['preparation_mounts'] = idle('initial')
    report.update(preboot_identity=boot, products=candidate['products'], product_source=candidate['product_source'])
    assert not parent.exists() and not protected.exists() and not service.exists() and not targets.exists() and not service_log.exists()
    root(['/bin/mkdir', '-m', '0711', parent], 'mount-parent')
    trusted(parent)
    seven = ('ext4', 'ufs1', 'ufs2', 'hammer2', 'ntfs', 'exfat', 'zfs')
    if arguments.file_stack_cohort:
        for number, backend in ((7, 'geli'), (8, 'veracrypt')):
            prior_output = base / f'host-finish-20261128-guardian-product-{number:02d}'
            prior = json.loads((prior_output / 'result.json').read_text())
            assert prior['status'] == 'passed' and prior['product_source'] == report['product_source']
            for previous in prior['rows']:
                filesystem = previous['filesystem']
                assert previous['status'] == 'passed' and previous['source_kind'] == 'file-container'
                row = new_row(backend + '-' + filesystem, backend, filesystem, previous['cli']['source'],
                    prior_output / (filesystem + '-password'), 'root', deleted=previous['cli']['deleted_namespace'])
                mount(row, 'initial')
                payload(row, 'initial')
        backings = {}
        for filesystem in seven:
            number = '03' if filesystem == 'ext4' else '01'
            prior_output = base / f'host-finish-20261128-cryptomator-backing-{filesystem}-{number}'
            prior = json.loads((prior_output / 'result.json').read_text())
            assert prior['status'] == 'passed' and Path(prior['outer']).is_file()
            backings[filesystem] = prior
            row = new_row('geli-' + filesystem, 'geli', filesystem, prior['outer'], prior_output / 'outer-password', 'root')
            mount(row, 'initial')
            seed(row)
        native_rows = list(report['cases'])
        for filesystem, prior in backings.items():
            inner = prior['inner_result']
            relocated = parent / ('geli-' + filesystem) / Path(inner['source']).relative_to(prior['outer_mount'])
            row = new_row(filesystem + '-cryptomator', 'cryptomator', filesystem, relocated,
                Path(prior['output']) / 'inner-password', 'adjutant', deleted=inner['deleted_namespace'])
            mount(row, 'initial')
            payload(row, 'initial')
        assert len(native_rows) == 11 and len(report['cases']) == 18
    else:
        for filesystem in seven:
            prior = json.loads((base / f'host-finish-20261128-cryptomator-backing-{filesystem}-01-device/result.json').read_text())
            assert prior['status'] == 'passed' and prior['outer'] == plan['cryptomator'][filesystem]
            row = new_row('geli-' + filesystem, 'geli', filesystem, prior['outer'], Path(prior['output']) / 'outer-password', 'root')
            mount(row, 'initial')
            seed(row)
        vc = json.loads((base / 'host-finish-20261128-guardian-product-11/result.json').read_text())
        assert vc['status'] == 'passed'
        for prior in vc['rows']:
            filesystem = prior['filesystem']
            assert prior['status'] == 'passed' and prior['cli']['source'] == plan['veracrypt_other'][filesystem]
            row = new_row('veracrypt-' + filesystem, 'veracrypt', filesystem, prior['cli']['source'],
                base / 'host-finish-20261128-guardian-product-11' / (filesystem + '-password'), 'root', deleted=prior['cli']['deleted_namespace'])
            mount(row, 'initial')
            payload(row, 'initial')
        for backend in ('geli', 'veracrypt'):
            for filesystem in ('xfs', 'btrfs'):
                label = backend + '-' + filesystem
                row = new_row(label, backend, filesystem, plan[backend][filesystem], credential(label), 'root')
                create(row, force=True)
                mount(row, 'initial')
                seed(row)
        row = new_row('helper-file-ufs2', 'geli', 'ufs2', output / 'helper-ufs2.img', credential('helper-file-ufs2'), 'root')
        create(row, size='0.125')
        mount(row, 'initial')
        seed(row)
        native_rows = list(report['cases'])
        for filesystem in seven:
            backing = parent / ('geli-' + filesystem)
            for backend in ('pefs', 'gocryptfs', 'cryfs'):
                if filesystem in ('ntfs', 'exfat') and backend != 'gocryptfs':
                    continue
                label = filesystem + '-' + backend
                target = backing / 'shutdown-pefs-plain' if filesystem == 'hammer2' and backend == 'pefs' else None
                row = new_row(label, backend, filesystem, backing / ('shutdown-' + backend), credential(label),
                              'root' if backend == 'pefs' else 'adjutant', target=target)
                create(row)
                mount(row, 'initial')
                seed(row)
            prior = json.loads((base / f'host-finish-20261128-cryptomator-backing-{filesystem}-01-device/result.json').read_text())
            inner = prior['inner_result']
            relocated = backing / Path(inner['source']).relative_to(prior['outer_mount'])
            row = new_row(filesystem + '-cryptomator', 'cryptomator', filesystem, relocated,
                          Path(prior['output']) / 'inner-password', 'adjutant', deleted=inner['deleted_namespace'])
            mount(row, 'initial')
            payload(row, 'initial')
        assert len(native_rows) == 19 and len(report['cases']) == 43
    order = [r for r in report['cases'] if r not in native_rows] + native_rows
    report['shutdown_order'] = [r['label'] for r in order]
    root(['/bin/mkdir', '-m', '0755', protected], 'protected-evidence-parent')
    root(['/bin/cp', '-p', '/etc/rc.conf', protected / 'rc.conf.before'], 'preserve-rc-conf')
    report['original_rc_conf_sha256'] = root_hash(protected / 'rc.conf.before')
    root(['/usr/bin/install', '-o', 'root', '-g', 'wheel', '-m', '0444', plan_path, protected / 'device-plan.json'], 'preserve-device-plan')
    if not targets.parent.exists():
        root(['/bin/mkdir', '-m', '0755', targets.parent], 'targets-parent')
    trusted(targets.parent)
    list_file = output / 'shutdown-targets'
    list_file.write_text(''.join(r['login'] + '\t' + r['mountpoint'] + '\n' for r in order))
    root(['/usr/bin/install', '-o', 'root', '-g', 'wheel', '-m', '0444', list_file, targets], 'install-exact-targets')
    report['targets_sha256'] = digest(targets)
    original = Path('/usr/local/share/lurker/host-setup/freebsd/lurker_shutdown')
    trusted(original)
    logging = ('umask 077\nexec >>' + str(service_log) + ' 2>&1\n'
        'printf "BEGIN action=%s\\n" "$1"\n/bin/date -u\n/sbin/sysctl kern.boottime\n'
        'trap \'lurker_result=$?; printf "END action=%s status=%s\\n" "$1" "$lurker_result"\' EXIT\n')
    proposed = output / 'lurker_shutdown'
    text = original.read_text()
    assert text.count('. /etc/rc.subr') == 1
    proposed.write_text(text.replace('. /etc/rc.subr', logging + '\n. /etc/rc.subr'))
    run(['/bin/sh', '-n', proposed], 'service-wrapper-shell-syntax')
    report['service_original_sha256'] = digest(original)
    report['service_installed_sha256'] = digest(proposed)
    root(['/usr/bin/install', '-o', 'root', '-g', 'wheel', '-m', '0555', proposed, service], 'install-service-with-log-only-wrapper')
    trusted(service)
    assert digest(service) == report['service_installed_sha256']
    root(['/usr/sbin/sysrc', 'lurker_shutdown_enable=NO', 'lurker_shutdown_targets=' + str(targets)], 'configure-disabled-service')
    root(['/usr/sbin/service', 'lurker_shutdown', 'oneplan'], 'service-plan')
    root(['/usr/sbin/service', 'lurker_shutdown', 'onestop'], 'explicit-service-normal-close')
    report['explicit_close_seconds'] = report['commands'][-1]['elapsed_seconds']
    report['explicit_close_idle'] = idle('after-explicit-service-close')
    for row in report['cases']:
        mount(row, 'preboot')
        payload(row, 'preboot')
    resources('full-cohort')
    report['preboot_mounts'] = native.snapshot(job / 'mount-snapshot')
    root(['/bin/ps', '-axo', 'pid,ppid,uid,rss,comm'], 'full-cohort-process-memory')
    # The stock rc.shutdown watchdog is 90 seconds. Size its documented
    # administrator setting from the measured complete normal-close cohort.
    watchdog = max(90, int(report['explicit_close_seconds'] * 2) + 30)
    assert watchdog <= 600
    report['configured_shutdown_watchdog_seconds'] = watchdog
    root(['/usr/sbin/sysrc', 'lurker_shutdown_enable=YES', 'rcshutdown_timeout=' + str(watchdog)], 'enable-service')
    report['configured_rc_conf_sha256'] = root_hash(Path('/etc/rc.conf'))
    report['status'] = 'prepared-for-orderly-reboot'
    save()
    root(['/sbin/shutdown', '-r', '+1'], 'schedule-ordinary-reboot')
    report.update(status='reboot-scheduled', reboot_delay_seconds=60, original_failed_ext4_untouched=True)
    save()
else:
    assert boot != report['preboot_identity']
    report['postboot_identity'] = boot
    report['postboot_preimport_mounts'] = idle('postboot-before-import')
    root(['/sbin/zpool', 'status', '-P'], 'postboot-base-pools')
    root(['/sbin/zpool', 'import'], 'postboot-import-observation-no-import')
    assert root_hash(Path('/etc/rc.conf')) == report['configured_rc_conf_sha256']
    assert digest(service) == report['service_installed_sha256'] and digest(targets) == report['targets_sha256']
    log = root(['/bin/cat', service_log], 'actual-shutdown-service-log').stdout.decode()
    assert 'BEGIN action=faststop\n' in log and 'END action=faststop status=0\n' in log
    actual_close = log.split('BEGIN action=faststop\n', 1)[1].split('END action=faststop status=0\n', 1)[0]
    assert actual_close.count('Closed native BSD container.') == (11 if arguments.file_stack_cohort else 24)
    assert actual_close.count('Directory vault closed.') == (7 if arguments.file_stack_cohort else 19)
    report['actual_service_log_sha256'] = hashlib.sha256(log.encode()).hexdigest()
    assert root(['/sbin/sysctl', '-n', 'vfs.usermount'], 'postboot-usermount').stdout.strip() == b'1'
    for row in report['cases']:
        mount(row, 'postboot')
        payload(row, 'postboot')
    root(['/usr/sbin/service', 'lurker_shutdown', 'onestop'], 'postboot-normal-close')
    report['final_idle'] = idle('final')
    assert root_hash(Path('/etc/rc.conf')) == report['configured_rc_conf_sha256']
    root(['/bin/cp', '-p', protected / 'rc.conf.before', '/etc/rc.conf'], 'restore-exact-rc-conf')
    assert root_hash(Path('/etc/rc.conf')) == report['original_rc_conf_sha256']
    assert digest(service) == report['service_installed_sha256'] and digest(targets) == report['targets_sha256']
    root(['/bin/rm', service, targets], 'remove-only-owned-service-and-targets')
    for row in report['cases']:
        row['status'] = 'passed'
    report.update(status='passed', hooks_restored=True, root_free_after=shutil.disk_usage('/').free)
    save()
print(json.dumps(dict(status=report['status'], result=str(output / 'result.json'))))
