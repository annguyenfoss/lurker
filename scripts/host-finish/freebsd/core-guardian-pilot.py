#!/usr/bin/env python3
"""Install a native core test ELF before its privileged new-filesystem pilot."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import stat
import subprocess

assert platform.system() == 'FreeBSD' and os.getuid() == os.geteuid() == 1300
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--attempt', type=int, default=7)
parser.add_argument('--recover-retained', action='store_true')
parser.add_argument('--backend', choices=('geli', 'veracrypt'), default='geli')
parser.add_argument('--device-plan', type=Path)
arguments = parser.parse_args()
assert 1 <= arguments.attempt <= 99
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
base = Path('/srv/lurker-fresh-20261127')
output = base / f'host-finish-20261128-core-guardian-pilot-{arguments.attempt:02d}'
output.mkdir(mode=0o700)
image = base / 'host-finish-20261128-guardian-image-05'
driver = Path('/usr/local/sbin/lklfuse-host-guardian')
prefix = Path(f'/usr/local/libexec/lurker-host-finish-20261128-core-guardian{arguments.attempt:02d}')
test = prefix / 'lurker-core-tests'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def trusted(path, directory=False):
    for p in (path, *path.parents):
        m = p.lstat()
        assert m.st_uid == 0 and not m.st_mode & 0o022
        assert stat.S_ISDIR(m.st_mode) if p != path or directory else stat.S_ISREG(m.st_mode)


report = dict(source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'], backend=arguments.backend, status='preflight',
              output=str(output), qualification='Installed core test ELF/new native formats/bootstrap/ownership/live RPC primitives; public product gates remain')


def save():
    temporary = output / 'result.partial'
    temporary.write_text(json.dumps(report, indent=2) + '\n')
    temporary.replace(output / 'result.json')


def command(argv, label, **kwargs):
    p = subprocess.run(list(map(str, argv)), stdin=subprocess.DEVNULL, capture_output=True, timeout=60, **kwargs)
    (output / (label + '.stdout')).write_bytes(p.stdout)
    (output / (label + '.stderr')).write_bytes(p.stderr)
    assert p.returncode == 0, label
    return p


def root(argv, label):
    return command(['/usr/local/bin/sudo', '-n', *argv], label)


save()
assert shutil.disk_usage('/').free >= 2048 * 1024 * 1024 and shutil.disk_usage(base).free >= 8 * 1024 * 1024 * 1024
initial_md = root(['/sbin/mdconfig', '-lv'], 'initial-md').stdout
initial_sessions = root(['/usr/bin/find', '/var/run/lurker-bsd', '-maxdepth', '1', '-type', 'f', '-name', '*.json'], 'initial-sessions').stdout
if arguments.recover_retained:
    assert initial_sessions.decode().splitlines() == ['/var/run/lurker-bsd/11144-1795860819789363444-0.json']
    assert len(initial_md.splitlines()) == 1 and b'core-guardian-new-fs-vUnmzy/xfs/encrypted.img' in initial_md
else:
    assert not initial_md.strip() and not initial_sessions.strip()
    processes = command(['/bin/ps', '-axo', 'pid,ppid,uid,comm,args'], 'initial-processes').stdout.decode()
    assert not any(len(line.split()) >= 4 and line.split()[3].startswith('lklfuse') for line in processes.splitlines())
assert digest(image / 'host-tool.json') == '0d1a6b892f88b194149ff0d7932efb25f40d73f796e0ea25abfa197411d4ce77'
manifest = json.loads((image / 'host-tool.json').read_text())
assert digest(Path(manifest['host_fuse']['path']).resolve()) == manifest['host_fuse']['sha256']
assert digest(image / 'lklfuse') == manifest['binary_sha256'] == 'be6c28fd3f5830e692181fa7f514db4b242d6c0f22349ba0b184e5931de22681'
for name, expected in manifest['guardian_inputs'].items():
    assert digest(Path(name)) == expected
environment = os.environ.copy()
environment.update(CARGO_HOME=str(base / 'cargo-home'),
                   CARGO_TARGET_DIR=str(base / 'cache/cargo/2cdf04fe079cd0fda5b5/target'),
                   CARGO_PROFILE_DEV_DEBUG='0', CARGO_INCREMENTAL='0', CARGO_BUILD_JOBS='2')
with (output / 'build.jsonl').open('xb') as out, (output / 'build.stderr').open('xb') as err:
    builder = subprocess.Popen(['cargo', 'test', '-p', 'lurker-core', '--no-run', '--locked', '--offline', '--message-format=json'],
                               stdin=subprocess.DEVNULL, stdout=out, stderr=err, env=environment, start_new_session=True)
    report.update(status='building', builder_pid=builder.pid)
    save()
    try:
        report['build_exit'] = builder.wait(timeout=1200)
    except subprocess.TimeoutExpired:
        report.update(status='build-observation-timeout-retained', no_signals_sent=True)
        save()
        raise SystemExit(1)
assert report['build_exit'] == 0
artifacts = []
for line in (output / 'build.jsonl').read_text().splitlines():
    value = json.loads(line)
    if value.get('reason') == 'compiler-artifact' and value.get('profile', {}).get('test') and value.get('target', {}).get('name') == 'lurker_core' and value.get('executable'):
        artifacts.append(Path(value['executable']))
assert len(artifacts) == 1
original = artifacts[0]
report.update(test_build=str(original), test_sha256=digest(original), driver_sha256=manifest['binary_sha256'])
assert not prefix.exists()
trusted(prefix.parent, True)
trusted(driver.parent, True)
assert shutil.disk_usage('/').free - original.stat().st_size - (image / 'lklfuse').stat().st_size >= 2048 * 1024 * 1024
root(['/bin/mkdir', '-m', '0755', prefix], 'install-prefix')
root(['/usr/bin/install', '-o', 'root', '-g', 'wheel', '-m', '0555', original, test], 'install-test-elf')
if not driver.exists():
    root(['/usr/bin/install', '-o', 'root', '-g', 'wheel', '-m', '0555', image / 'lklfuse', driver], 'install-driver-elf')
elif digest(driver) != report['driver_sha256']:
    trusted(driver)
    assert digest(driver) == 'faf953f516d30643ce21e4351413056781d22314419c56257f22e2a8d41ab45c'
    previous = Path('/usr/local/libexec/lurker-host-finish-20261128-guardian04/bin/lklfuse')
    if not previous.parent.parent.exists():
        root(['/bin/mkdir', '-m', '0755', previous.parent.parent], 'preserve-driver04-prefix')
        root(['/bin/mkdir', '-m', '0755', previous.parent], 'preserve-driver04-bin')
        root(['/usr/bin/install', '-o', 'root', '-g', 'wheel', '-m', '0555', driver, previous], 'preserve-driver04-elf')
    trusted(previous)
    assert digest(previous) == digest(driver)
    staged = driver.with_name('.lklfuse-host-guardian-host-finish-05')
    assert not staged.exists()
    root(['/usr/bin/install', '-o', 'root', '-g', 'wheel', '-m', '0555', image / 'lklfuse', staged], 'stage-driver-elf')
    trusted(staged)
    assert digest(staged) == report['driver_sha256']
    root(['/bin/mv', staged, driver], 'publish-driver-elf')
trusted(test)
trusted(driver)
assert digest(test) == report['test_sha256'] and digest(driver) == report['driver_sha256']
case = 'recover_native_core_pilot02_by_saved_live_binding' if arguments.recover_retained else 'native_new_filesystem_owner_and_persisted_core_bootstrap'
test_environment = ['LURKER_GUARDIAN_NATIVE_BACKEND=' + arguments.backend]
if arguments.device_plan:
    trusted(arguments.device_plan)
    assert digest(arguments.device_plan) == 'b47c8864bae35031544b097bc549f026c56965dc127737284820b6ecc377dbd4'
    plan = prefix / 'device-plan.json'
    root(['/usr/bin/install', '-o', 'root', '-g', 'wheel', '-m', '0444', arguments.device_plan, plan], 'install-protected-device-plan')
    trusted(plan)
    assert digest(plan) == digest(arguments.device_plan)
    test_environment.append('LURKER_GUARDIAN_NATIVE_DEVICE_PLAN=' + str(plan))
    report['device_plan_sha256'] = digest(plan)
    if arguments.backend == 'veracrypt':
        vc = Path('/usr/local/libexec/lurker-host-finish-20261128-veracrypt-device03/lurker-veracrypt-bsd')
        trusted(vc)
        assert digest(vc) == 'c4d8aba5f7f75c30f354aa0692ef5a6f3e62d61e17403b5bc62693d702d0e711'
        test_environment.append('LURKER_BSD_VERACRYPT=' + str(vc))
test_args = ['/usr/local/bin/sudo', '-n', '/usr/bin/env', *test_environment, str(test), '--ignored', '--exact',
             'bsd::freebsd::guardian::tests::' + case,
             '--nocapture', '--test-threads=1']
with (output / 'native-test.stdout').open('xb') as out, (output / 'native-test.stderr').open('xb') as err:
    child = subprocess.Popen(test_args, stdin=subprocess.DEVNULL, stdout=out, stderr=err, start_new_session=True)
    report.update(status='running-root-test', sudo_wrapper_pid=child.pid)
    save()
    try:
        report['native_test_exit'] = child.wait(timeout=900)
    except subprocess.TimeoutExpired:
        report.update(status='native-observation-timeout-retained', no_signals_sent=True)
        save()
        raise SystemExit(1)
text = (output / 'native-test.stdout').read_text()
for line in text.splitlines():
    if 'CORE_GUARDIAN_FIXTURE=' in line:
        report['fixture'] = line.split('CORE_GUARDIAN_FIXTURE=', 1)[1].strip()
if report['native_test_exit']:
    report.update(status='native-failed-retained', no_automatic_cleanup=True)
    save()
    print(json.dumps({'status': report['status'], 'result': str(output / 'result.json')}))
    raise SystemExit(1)
assert '1 passed; 0 failed' in text and report.get('fixture')
fixture = Path(report['fixture'])
assert fixture.parent == base and fixture.name.startswith('core-guardian-new-fs-')
receipt_name = 'harness-recovery.json' if arguments.recover_retained else 'result.json'
native = json.loads(root(['/bin/cat', fixture / receipt_name], 'native-receipt').stdout)
if arguments.recover_retained:
    assert native['status'] == 'closed' and native['original_failure_preserved'] and not native['new_parent_owned_guardian_wait']
else:
    assert native['status'] == 'passed' and native['backend'] == arguments.backend and len(native['rows']) == 2
    assert all(len(row['phases']) == 3 and row['status'] == 'passed' for row in native['rows'])
assert not root(['/sbin/mdconfig', '-lv'], 'final-md').stdout.strip()
assert not root(['/usr/bin/find', '/var/run/lurker-bsd', '-maxdepth', '1', '-type', 'f', '-name', '*.json'], 'final-sessions').stdout.strip()
assert digest(test) == report['test_sha256'] and digest(driver) == report['driver_sha256']
report.update(status='passed', native_receipt=str(fixture / receipt_name),
              root_free_after=shutil.disk_usage('/').free, pool_free_after=shutil.disk_usage(base).free)
save()
print(json.dumps({'status': report['status'], 'result': str(output / 'result.json')}))
