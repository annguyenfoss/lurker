"""Resume the same frozen candidate after a too-long Unix-socket TMPDIR."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import time

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == 'gentoo-core-01'
commit = '89b1215f16f57ae165c9a00cc47023ec196ece58'
job = Path('/tmp/lurker-matrix-1300/runs/20261128T073131Z-f12e201f-gentoo')
source = job / 'source'
out = Path('/srv/lurker-native-fresh-20261127-gentoo/host-finish-20261128') / ('build-' + commit[:12])
report = json.loads((out / 'source-gates.json').read_text())
assert report['status'] == 'failed' and report['error'] == "AssertionError('rust-tests failed')"
assert report['commit'] == commit
preserved = out / 'source-gates.initial-failed.json'
assert not preserved.exists()
preserved.write_bytes((out / 'source-gates.json').read_bytes())
manifest = json.loads((job / 'source-manifest.json').read_text())
assert manifest['commit'] == commit
def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()
for name, value in manifest['files'].items():
    if 'sha256' in value:
        assert sha(source / name) == value['sha256'], name
short = Path('/tmp/gn-' + commit[:12])
assert not short.exists() and not short.is_symlink()
short.symlink_to(out / 'tmp', target_is_directory=True)
env = dict(os.environ, PATH='/home/adjutant/.local/bin:/home/adjutant/.cargo/bin:/usr/local/bin:/usr/local/sbin:/usr/bin:/usr/sbin:/bin:/sbin',
           PYTHONDONTWRITEBYTECODE='1', CARGO_TARGET_DIR='/srv/lurker-native-fresh-20261127-gentoo/check-cargo',
           TMPDIR=str(short), CARGO_PROFILE_DEV_DEBUG='0', CARGO_PROFILE_TEST_DEBUG='0', CARGO_INCREMENTAL='0', CARGO_BUILD_JOBS='1',
           LURKER_TEST_SOURCE_COMMIT=commit, LURKER_TEST_JOB_DIR=str(job))
report.update(status='running', prior_failure=str(preserved), continuation_harness_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'],
              temporary_path=str(short), error=None, stages=[report['stages'][0]])
def save():
    tmp = out / 'source-gates.json.tmp'
    tmp.write_text(json.dumps(report, indent=2) + '\n')
    tmp.replace(out / 'source-gates.json')
save()
stages = [
    ('rust-tests-retry', ['cargo', 'test', '--workspace', '--locked', '--offline', '--no-fail-fast']),
    ('rust-build', ['cargo', 'build', '--workspace', '--release', '--locked', '--offline', '--message-format=json']),
    ('packaging-tests', ['python', '-m', 'unittest', 'scripts.tests.test_linux_userspace_build', 'scripts.tests.test_unix_build', 'scripts.tests.test_stage_unix', 'scripts.tests.test_linux_package_builder', 'scripts.tests.test_linux_host_filesystem', '-v'])]
try:
    for name, command in stages:
        log = out / (name + '.log')
        assert not log.exists()
        row = dict(name=name, command=command, log=str(log), started=time.time())
        report['stages'].append(row)
        save()
        stageenv = dict(env)
        if name == 'rust-build':
            stageenv['CARGO_TARGET_DIR'] = '/srv/lurker-native-fresh-20261127-gentoo/cargo'
        with log.open('wb') as stream:
            proc = subprocess.Popen(command, cwd=source, env=stageenv, stdout=stream, stderr=subprocess.STDOUT, start_new_session=True)
            deadline = time.monotonic() + 1800
            try:
                while proc.poll() is None:
                    assert min(shutil.disk_usage('/').free, shutil.disk_usage(out).free) >= 2 * 1024**3
                    assert time.monotonic() < deadline
                    time.sleep(.5)
            finally:
                if proc.poll() is None:
                    os.killpg(proc.pid, signal.SIGTERM)
                    proc.wait(timeout=10)
        row.update(exit_code=proc.returncode, finished=time.time(), sha256=sha(log))
        save()
        assert proc.returncode == 0, name
        if name == 'rust-tests-retry':
            for line in log.read_text().splitlines():
                if 'test result:' in line:
                    print(line, flush=True)
    for name, value in manifest['files'].items():
        if 'sha256' in value:
            assert sha(source / name) == value['sha256'], name
    report.update(status='passed', source_root=str(source), job=str(job), output=str(out))
    save()
    subprocess.run([sys.executable, str(source / 'DIRECTIVES/PLAN/HOST_FINISH_20261128/gentoo-recipes/package.py')], cwd=source, env=env, check=True, timeout=3600)
except BaseException as error:
    report.update(status='failed', error=repr(error))
    raise
finally:
    save()
    # Unlink only the known alias; keep all temporary contents/evidence on work storage.
    assert short.is_symlink() and short.readlink() == out / 'tmp'
    short.unlink()
