#!/usr/bin/env python3
"""Real Slint callbacks and canonical helper/payload checks on qualified inputs."""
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

assert platform.system() == 'FreeBSD' and os.getuid() == os.geteuid() == 1300
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
base = Path('/srv/lurker-fresh-20261127')
qualified_job = Path('/tmp/lurker-matrix-1300/runs/20261128T124320Z-ee9b6778-freebsd')
source = qualified_job / 'source'
output = base / 'host-finish-20261128-package-desktop-03'
output.mkdir(mode=0o700)
candidate = json.loads((base / 'host-finish-20261128-canonical-package-02/result.json').read_text())
assert candidate['status'] == 'passed'
assert json.loads((base / 'host-finish-20261128-canonical-install-01/result.json').read_text())['status'] == 'passed'
sys.path.insert(0, str(source / 'scripts'))
import native_mount_snapshot as native
spec = importlib.util.spec_from_file_location('payload_suite', source / 'scripts/test-filesystem-cli.py')
suite = importlib.util.module_from_spec(spec)
spec.loader.exec_module(suite)
report = dict(harness_source=os.environ['LURKER_TEST_SOURCE_COMMIT'], product_source=candidate['product_source'],
              status='preflight', rows=[], commands=[])


def save():
    suite.atomic_json(output / 'result.json', report)


def run(argv, name, timeout=180, input=None, environment=None):
    r = subprocess.run(list(map(str, argv)), cwd=source, input=input, capture_output=True,
                       env=environment, timeout=timeout)
    (output / (name + '.stdout')).write_bytes(r.stdout)
    (output / (name + '.stderr')).write_bytes(r.stderr)
    report['commands'].append(dict(name=name, argv=list(map(str, argv)), exit=r.returncode))
    save()
    assert r.returncode == 0, name
    return r


def root(argv, name):
    return run(['/usr/local/bin/sudo', '-n', *argv], name)


def trusted(path):
    for p in (path, *path.parents):
        m = p.lstat()
        assert m.st_uid == 0 and not m.st_mode & 0o022 and not stat.S_ISLNK(m.st_mode), str(p)


def helper(request, name):
    r = run(['/usr/local/bin/lurker-helper', 'run'], name, input=json.dumps(request).encode())
    response = json.loads(r.stdout)
    assert response['ok'], name
    return response


def idle(name):
    assert not root(['/sbin/mdconfig', '-lv'], name + '-md').stdout.strip()
    assert not root(['/usr/bin/find', '/var/run/lurker-bsd', '-maxdepth', '1', '-type', 'f', '-name', '*.json'], name + '-sessions').stdout.strip()
    processes = run(['/bin/ps', '-axo', 'pid,ppid,uid,comm'], name + '-processes').stdout.decode()
    assert not any(len(line.split()) == 4 and line.split()[3].startswith(('lklfuse', 'java', 'lurker-veracrypt')) for line in processes.splitlines())


def cli(action, operands, password, name):
    argv = ['/usr/local/bin/sudo', '-n', '/usr/local/bin/lurker', action, '--type', 'geli', '--color=never', *map(str, operands)]
    result = suite.terminal(argv, password, 180, output / (name + '.log'))
    assert result['exit_code'] == 0 and not result['timed_out'], name
    return result


save()
idle('initial')
assert shutil.disk_usage('/').free >= 2048 * 1024**2
for name, expected in candidate['products'].items():
    binary = Path('/usr/local/bin') / name
    trusted(binary)
    assert suite.file_hash(binary) == expected
plan_path = Path('/var/run/lurker-host-finish-device-plan-20261128-01.json')
trusted(plan_path)
assert suite.file_hash(plan_path) == 'b47c8864bae35031544b097bc549f026c56965dc127737284820b6ecc377dbd4'
plan = json.loads(plan_path.read_text())
assert plan['serial'] == 'lurker-hf28-freebsd' and plan['disk'] == '/dev/vtbd5'
assert root(['/sbin/geom', '-p', 'vtbd5'], 'owned-disk-serial').stdout.decode().count('ident: lurker-hf28-freebsd') == 1
assert root(['/usr/sbin/diskinfo', plan['disk']], 'owned-disk-geometry').stdout.decode().split()[:3] == [plan['disk'], '512', '25769803776']
target = base / 'cache/cargo/2cdf04fe079cd0fda5b5/target'
environment = dict(os.environ, CARGO_HOME=str(base / 'cargo-home'), CARGO_TARGET_DIR=str(target),
                   CARGO_PROFILE_DEV_DEBUG='0', CARGO_INCREMENTAL='0', CARGO_BUILD_JOBS='2')
build = run(['cargo', 'test', '-p', 'lurker-desktop', '--no-run', '--locked', '--offline', '--message-format=json'],
            'desktop-test-build', timeout=1200, environment=environment)
artifacts = [Path(v['executable']) for line in build.stdout.decode().splitlines()
             if (v := json.loads(line)).get('reason') == 'compiler-artifact'
             and v.get('target', {}).get('name') == 'lurker-desktop' and v.get('profile', {}).get('test') and v.get('executable')]
assert len(artifacts) == 1
test = artifacts[0]
report.update(desktop_test=str(test), desktop_test_sha256=suite.file_hash(test), products=candidate['products'])
prior = json.loads((base / 'host-finish-20261128-package-desktop-02/result.json').read_text())
assert prior['products'] == candidate['products']
carried = [row for row in prior['rows'] if row['status'] == 'passed']
assert [(row['backend'], row['filesystem'], row['partition']) for row in carried] == [('geli', 'xfs', None), ('geli', 'btrfs', None), ('veracrypt', 'xfs', None)]
report.update(rows=carried, carried_receipt=str(base / 'host-finish-20261128-package-desktop-02/result.json'))
storage = Path('/tmp/lurker-host-finish-desktop-storage-20261128')
dataset = 'lurkerfresh20261127/host-finish-desktop-fixtures-20261128'
assert not storage.exists()
root(['/sbin/zfs', 'create', '-o', 'mountpoint=' + str(storage), '-o', 'exec=off', '-o', 'setuid=off', '-o', 'devices=off', dataset], 'provision-owned-desktop-data-storage')
assert storage.resolve() == storage and storage.stat().st_uid == 0 and not storage.stat().st_mode & 0o022
assert native.mount_record(native.snapshot(job / 'mount-snapshot'), storage)['source'] == dataset
# Only this private data subdirectory changes owner; no mounted product root is changed.
fixture = storage / 'fixtures03'
root(['/bin/mkdir', '-m', '0700', fixture], 'private-data-workspace')
root(['/usr/sbin/chown', '1300:1300', fixture], 'private-data-workspace-owner')
assert shutil.disk_usage(fixture).free >= 8 * 1024**3
report['fixture_storage'] = dict(dataset=dataset, mountpoint=str(storage), private_workspace=str(fixture))
save()
parent = Path('/mnt/lurker-host-finish-desktop-20261128-03')
trusted(parent.parent)
root(['/bin/mkdir', '-m', '0711', parent], 'native-mount-parent')
trusted(parent)


def gui(backend, root_path, label, filesystem=None, partition=None):
    env = dict(environment, LURKER_DESKTOP_NATIVE_TEST='1', LURKER_DESKTOP_NATIVE_EXPECT_UID='1300',
               LURKER_DESKTOP_NATIVE_ROOT=str(root_path), LURKER_DESKTOP_NATIVE_HELPER='/usr/local/bin/lurker-helper',
               LURKER_DESKTOP_NATIVE_FORMAT=backend)
    if filesystem:
        env['LURKER_DESKTOP_NATIVE_FILESYSTEM'] = filesystem
        leaf = parent / label
        root(['/bin/mkdir', '-m', '0700', leaf], label + '-mount-leaf')
        root(['/usr/sbin/chown', '1300:1300', leaf], label + '-unmounted-leaf-owner')
        env['LURKER_DESKTOP_NATIVE_MOUNTPOINT'] = str(leaf)
    if partition:
        assert partition == Path(plan[backend][filesystem]) and stat.S_ISCHR(partition.lstat().st_mode)
        env['LURKER_DESKTOP_NATIVE_PARTITION'] = str(partition)
    row = dict(backend=backend, filesystem=filesystem, partition=str(partition) if partition else None, status='running')
    report['rows'].append(row)
    save()
    # Test ELF stays unprivileged; only the actual canonical helper elevates.
    run([test, '--ignored', '--exact', 'tests::native_gui_callbacks_create_mount_reopen_and_unmount',
         '--nocapture', '--test-threads=1'], label, timeout=900, environment=env)
    row['status'] = 'passed'
    save()


for kind in ('file', 'device'):
    for backend in ('geli', 'veracrypt'):
        for filesystem in ('xfs', 'btrfs'):
            if kind == 'file' and (backend, filesystem) in {('geli', 'xfs'), ('geli', 'btrfs'), ('veracrypt', 'xfs')}:
                continue
            label = f'{kind}-{backend}-{filesystem}'
            gui(backend, fixture, label, filesystem,
                Path(plan[backend][filesystem]) if kind == 'device' else None)
            idle(label + '-final')

for filesystem in ('ext4', 'ufs1', 'ufs2', 'hammer2', 'ntfs', 'exfat', 'zfs'):
    prior = json.loads((base / f'host-finish-20261128-cryptomator-backing-{filesystem}-01-device/result.json').read_text())
    assert prior['status'] == 'passed' and prior['outer'] == plan['cryptomator'][filesystem]
    backing = Path(prior['outer_mount'])
    password = (Path(prior['output']) / 'outer-password').read_text()
    cli('mount', [prior['outer'], backing], password, filesystem + '-backing-open')
    inner = prior['inner_result']
    request = dict(action='mount', privilege_mode='privileged', source=inner['source'], peer_sources=[],
                   allow_degraded=False, mountpoint=inner['mountpoint'], tag=None, volume_type='cryptomator',
                   passphrase=(Path(prior['output']) / 'inner-password').read_text(), keyfile=None, readonly=False)
    helper(request, filesystem + '-canonical-existing-vault-open')
    expected = suite.load_payload(base / 'payload', None)
    expected['page.txt'] += suite.APPEND
    expected['second.txt'] = suite.SECOND
    proof = suite.bounded_payload_call(lambda: suite.payload_phase(Path(inner['mountpoint']), expected, 'verify',
        filesystem, 'cryptomator', Path(inner['source']), job / 'mount-snapshot', deleted_namespace=inner['deleted_namespace']), 180)
    helper(dict(action='unmount', privilege_mode='privileged', target=inner['mountpoint'], tag=None,
                volume_type='cryptomator'), filesystem + '-canonical-existing-vault-close')
    gui('cryptomator', backing, 'cryptomator-' + filesystem)
    report['rows'][-1].update(backing_filesystem=filesystem, existing_payload=proof)
    cli('unmount', [backing], None, filesystem + '-backing-close')
    idle(filesystem + '-final')
report.update(status='passed', root_free_after=shutil.disk_usage('/').free)
save()
print(json.dumps(dict(status='passed', result=str(output / 'result.json'))))
