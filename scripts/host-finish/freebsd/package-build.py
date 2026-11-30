#!/usr/bin/env python3
"""Package the exact qualified source and CLI/helper bytes, including Slint."""
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys

assert platform.system() == 'FreeBSD' and os.getuid() == os.geteuid() == 1300
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
base = Path('/srv/lurker-fresh-20261127')
qualified_job = Path('/tmp/lurker-matrix-1300/runs/20261128T124320Z-ee9b6778-freebsd')
source = qualified_job / 'source'
commit = '7c919a7ea6f3641449c204e33f4c5baabc08cbaf'
assert json.loads((qualified_job / 'source-manifest.json').read_text())['commit'] == commit
assert json.loads((qualified_job / 'result.json').read_text())['status'] == 'passed'
output = base / 'host-finish-20261128-canonical-package-02'
output.mkdir(mode=0o700)
target = base / 'cache/cargo/2cdf04fe079cd0fda5b5/target'
frozen = json.loads(Path('/usr/local/libexec/lurker-host-finish-20261128-guardian-product07/installed-candidate.json').read_text())
assert frozen['source_commit'] == commit
report = dict(harness_source=os.environ['LURKER_TEST_SOURCE_COMMIT'], product_source=commit,
              profile='dev,debug=0,incremental=0', status='preflight', output=str(output))


def save():
    temporary = output / 'result.partial'
    temporary.write_text(json.dumps(report, indent=2) + '\n')
    temporary.replace(output / 'result.json')


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def run(argv, label, timeout=1800, environment=None):
    with (output / (label + '.stdout')).open('xb') as out, (output / (label + '.stderr')).open('xb') as err:
        child = subprocess.Popen(list(map(str, argv)), cwd=source, env=environment,
                                 stdin=subprocess.DEVNULL, stdout=out, stderr=err, start_new_session=True)
        report.update(status=label, child_pid=child.pid)
        save()
        try:
            code = child.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            report.update(status='observation-timeout-retained', no_signals_sent=True)
            save()
            raise
    assert code == 0, label
    return (output / (label + '.stdout')).read_text()


save()
assert shutil.disk_usage('/').free >= 2048 * 1024**2
assert shutil.disk_usage(base).free >= 8 * 1024**3
environment = dict(os.environ, CARGO_HOME=str(base / 'cargo-home'), CARGO_TARGET_DIR=str(target),
                   CARGO_PROFILE_DEV_DEBUG='0', CARGO_INCREMENTAL='0', CARGO_BUILD_JOBS='2')
run(['cargo', 'build', '--locked', '--offline', '--message-format=json',
     '-p', 'lurker-cli', '-p', 'lurker-helper', '-p', 'lurker-desktop'], 'rust-build', environment=environment)
# Desktop dependencies unify extra Cargo features. Rebuild the two native
# products with their qualified feature graph, retaining both actual build logs.
run(['cargo', 'build', '--locked', '--offline', '--message-format=json',
     '-p', 'lurker-cli', '-p', 'lurker-helper'], 'qualified-cli-helper-build', environment=environment)
combined_log = output / 'rust-build-combined.jsonl'
combined_log.write_bytes((output / 'rust-build.stdout').read_bytes() + (output / 'qualified-cli-helper-build.stdout').read_bytes())
hashes = {name: digest(target / 'debug' / name) for name in ('lurker', 'lurker-helper', 'lurker-desktop')}
assert all(hashes[name] == expected for name, expected in frozen['binaries'].items())
report['products'] = hashes
source_args = ['--source-root', source, '--source-commit', commit,
               '--source-manifest', qualified_job / 'source-manifest.json']
record = output / 'rust-binaries.json'
run([sys.executable, source / 'scripts/stage-unix.py', 'record', *source_args,
     '--kind', 'binaries', '--directory', target / 'debug', '--output', record,
     '--cargo-log', combined_log, '--desktop'], 'rust-provenance', environment=environment)
argv = [sys.executable, source / 'scripts/stage-unix.py', 'stage', *source_args,
        '--output', output / 'stage', '--binaries', target / 'debug',
        '--binary-manifest', record, '--desktop']
for backend in ('geli', 'pefs', 'veracrypt', 'gocryptfs', 'cryfs', 'cryptomator'):
    argv += ['--select', backend]
for kind, directory in (
    ('veracrypt-bsd', base / 'host-finish-20261128-veracrypt-device-image-03'),
    ('gocryptfs', Path('/tmp/lurker-freebsd-goal-20261122-release-inputs/gocryptfs')),
    ('cryfs', base / 'cryfs-packaged'),
    ('cryptomator', base / 'host-finish-20261128-cryptomator-image-01'),
):
    argv += ['--backend', kind + '=' + str(directory)]
staged = json.loads(run(argv, 'stage', environment=environment))
report['stage'] = staged
packaged = json.loads(run([sys.executable, source / 'scripts/build-bsd-package.py',
    '--archive', staged['archive'], '--sha256', staged['archive_sha256'],
    '--commit', commit, '--version', '0.1.0', '--output', output / 'lurker-0.1.0.pkg'],
    'native-package', environment=environment))
report.update(status='passed', native_package=packaged,
              root_free_after=shutil.disk_usage('/').free, pool_free_after=shutil.disk_usage(base).free)
save()
print(json.dumps(dict(status=report['status'], result=str(output / 'result.json'))))
