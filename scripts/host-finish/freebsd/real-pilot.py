#!/usr/bin/env python3
"""Run the reviewed, pinned first real pilot; preserve all resources on failure."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import stat
import subprocess
import time

BASE = Path('/srv/lurker-fresh-20261127')
IMAGE = BASE / 'cryptomator-real-pilot-image-v1/image'
BINARY = BASE / 'cryptomator-real-compile-freeze2-v2/native-core-tests'
LAUNCHER = BASE / 'cryptomator-real-runtime-review-1/lurker-cryptomator-pilot'
OUTPUT = BASE / 'host-finish-20261128-real-pilot-03'


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def command(argv):
    p = subprocess.run(argv, capture_output=True, text=True, timeout=30, check=True)
    return p.stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rebuild-controller', action='store_true')
    parser.add_argument('--recover-retained', action='store_true')
    args = parser.parse_args()
    binary = BINARY
    assert platform.system() == 'FreeBSD' and platform.machine() == 'amd64'
    assert os.getuid() == os.geteuid() == 1300
    # Invoked by the existing exact-source runner, which holds active-job.
    job = Path(os.environ['LURKER_TEST_JOB_DIR'])
    owner = json.loads((job.parents[1] / 'active-job/owner.json').read_text())
    assert owner['job'] == str(job)
    OUTPUT.mkdir(mode=0o700)
    report = {'status': 'preflight', 'source': os.environ['LURKER_TEST_SOURCE_COMMIT'],
              'job': str(job), 'pid': os.getpid(), 'output': str(OUTPUT),
              'boot': command(['/sbin/sysctl', '-n', 'kern.boottime']).strip()}

    def save():
        tmp = OUTPUT / 'result.json.tmp'
        tmp.write_text(json.dumps(report, indent=2) + '\n')
        tmp.replace(OUTPUT / 'result.json')

    save()
    try:
        pins = {BINARY: '79ceaf5d5e4ba949290690b7c8a8da4037a160e2a346b93525266cee96ceb1a6',
                LAUNCHER: 'a13692eba8f3bf576e2fefe65bf6da7b7085d842fd4ebd6f5737fc9d1a664381',
                IMAGE / 'candidate-manifest.json': '2bd353c5cdac7e83002e620bee9b0b78d48ce4f8216d508025591e11c9271f92'}
        for path, expected in pins.items():
            assert sha(path) == expected, str(path)
        manifest = json.loads((IMAGE / 'candidate-manifest.json').read_text())
        for name, expected in manifest['files'].items():
            assert sha(IMAGE / name) == expected, name
        for name, expected in manifest['symlinks'].items():
            assert (IMAGE / name).is_symlink() and os.readlink(IMAGE / name) == expected
        report['pins'] = {str(p): h for p, h in pins.items()}
        report['image_entries_verified'] = len(manifest['files'])
        report['image_links_verified'] = len(manifest['symlinks'])
        assert command(['/sbin/sysctl', '-n', 'vfs.usermount']).strip() == '1'
        command(['/sbin/kldstat', '-n', 'fusefs.ko'])
        node = Path('/dev/fuse').stat()
        assert stat.S_ISCHR(node.st_mode) and node.st_uid == 0 and stat.S_IMODE(node.st_mode) == 0o666
        alias = Path('/usr/local/lib/libfuse3.so.4')
        provider = alias.resolve(strict=True)
        assert provider.parent == Path('/usr/local/lib')
        for p in [alias, provider, *alias.parents]:
            s = p.lstat()
            assert s.st_uid == 0 and (stat.S_ISLNK(s.st_mode) or not s.st_mode & 0o022)
        report['fuse_provider'] = {'path': str(provider), 'sha256': sha(provider)}
        page = int(command(['/sbin/sysctl', '-n', 'hw.pagesize']))
        free = int(command(['/sbin/sysctl', '-n', 'vm.stats.vm.v_free_count']))
        inactive = int(command(['/sbin/sysctl', '-n', 'vm.stats.vm.v_inactive_count']))
        report['memory_after_288mib_heaps'] = (free + inactive) * page - 288 * 1024**2
        report['disk'] = {p: shutil.disk_usage(p)._asdict() for p in ['/', '/tmp', str(OUTPUT), str(IMAGE)]}
        save()
        assert report['memory_after_288mib_heaps'] >= 2 * 1024**3
        assert all(d['free'] >= 2 * 1024**3 for d in report['disk'].values())
        if args.rebuild_controller:
            build_env = dict(os.environ, CARGO_HOME=str(BASE / 'cargo-home'),
                             CARGO_TARGET_DIR=str(BASE / 'cache/cargo/2cdf04fe079cd0fda5b5/target'),
                             CARGO_PROFILE_DEV_DEBUG='0', CARGO_INCREMENTAL='0', CARGO_BUILD_JOBS='2',
                             TMPDIR=str(OUTPUT))
            build_argv = ['/home/adjutant/.cargo/bin/cargo', 'test', '-p', 'lurker-core',
                          '--lib', '--no-run', '--locked', '--offline', '--message-format=json']
            with (OUTPUT / 'compile.jsonl').open('xb') as out, (OUTPUT / 'compile.stderr').open('xb') as err:
                subprocess.run(build_argv, env=build_env, stdout=out, stderr=err, timeout=900, check=True)
            artifacts = [json.loads(line) for line in (OUTPUT / 'compile.jsonl').read_text().splitlines()]
            executables = [x['executable'] for x in artifacts if x.get('reason') == 'compiler-artifact'
                           and x.get('target', {}).get('name') == 'lurker_core' and x.get('executable')]
            assert len(executables) == 1
            binary = OUTPUT / 'native-core-tests'
            shutil.copy2(executables[0], binary)
            report['rebuilt_controller'] = {'path': str(binary), 'sha256': sha(binary), 'argv': build_argv,
                                            'target': build_env['CARGO_TARGET_DIR']}
            with (OUTPUT / 'managed-unit.log').open('xb') as stream:
                subprocess.run([str(binary), 'folder::managed::', '--test-threads=1'],
                               stdout=stream, stderr=subprocess.STDOUT, timeout=120, check=True)
            save()
        if args.recover_retained:
            assert args.rebuild_controller
            recovery_env = dict(os.environ,
                LURKER_TEST_REAL_EVIDENCE=str(BASE / 'host-finish-20261128-real-pilot-02/evidence'))
            with (OUTPUT / 'recovery.stdout').open('xb') as out, (OUTPUT / 'recovery.stderr').open('xb') as err:
                recovery = subprocess.Popen([str(binary), '--exact',
                    'folder::managed::real::native_cryptomator_real_recover', '--ignored',
                    '--nocapture', '--test-threads=1'], env=recovery_env, stdin=subprocess.DEVNULL,
                    stdout=out, stderr=err, start_new_session=True)
                report['recovery_pid'] = recovery.pid
                save()
                recovery_code = recovery.wait(timeout=60)
            report['recovery_exit'] = recovery_code
            save()
            assert recovery_code == 0, 'Original retained session requires further recovery review'
        evidence = OUTPUT / 'evidence'
        assert not evidence.exists()
        env = {'HOME': '/home/adjutant', 'PATH': '/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin',
               'LC_ALL': 'C', 'TMPDIR': str(OUTPUT),
               'LURKER_TEST_REAL_CRYPTOMATOR': str(LAUNCHER),
               'LURKER_TEST_REAL_EVIDENCE': str(evidence)}
        argv = [str(binary), '--exact', 'folder::managed::real::native_cryptomator_real_pilot',
                '--ignored', '--nocapture', '--test-threads=1']
        with (OUTPUT / 'stdout').open('xb') as out, (OUTPUT / 'stderr').open('xb') as err:
            child = subprocess.Popen(argv, env=env, cwd=OUTPUT, stdin=subprocess.DEVNULL,
                                     stdout=out, stderr=err, start_new_session=True)
            report.update(status='running', argv=argv, child_pid=child.pid,
                          child_birth=command(['/bin/ps', '-o', 'lstart=', '-p', str(child.pid)]).strip())
            save()
            try:
                code = child.wait(timeout=180)
            except subprocess.TimeoutExpired:
                report.update(status='observation-timeout-retained', no_signals_sent=True)
                save()
                return 1
        report.update(status='passed' if code == 0 else 'failed-retained', exit=code,
                      stdout_sha256=sha(OUTPUT / 'stdout'), stderr_sha256=sha(OUTPUT / 'stderr'))
        return 0 if code == 0 else 1
    except BaseException as error:
        report.update(status='preflight-or-observer-failed', error=repr(error))
        raise
    finally:
        report['finished_epoch'] = time.time()
        save()
        print(json.dumps({'status': report['status'], 'result': str(OUTPUT / 'result.json')}))


if __name__ == '__main__':
    raise SystemExit(main())
