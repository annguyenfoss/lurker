#!/usr/local/bin/python3.12
"""Bounded native Go pilot using ordinary processes and native mount commands."""
import hashlib
import json
import os
from pathlib import Path
import pwd
import secrets
import select
import signal
import stat
import subprocess
import sys
import time


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def controlled(path):
    for item in [path, *path.parents]:
        metadata = item.lstat()
        if metadata.st_uid or metadata.st_mode & 0o022 or stat.S_ISLNK(metadata.st_mode):
            raise RuntimeError('Candidate path is not administrator controlled: ' + str(item))


def opened(path):
    if not path.is_absolute():
        raise RuntimeError('Absolute held directory required')
    fd = os.open('/', os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC)
    try:
        for part in path.parts[1:]:
            if part in ('.', '..'):
                raise RuntimeError('Normalized held directory required')
            new = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC, dir_fd=fd)
            os.close(fd)
            fd = new
        return fd
    except BaseException:
        os.close(fd)
        raise


def root_pilot():
    if os.getuid() != 0 or len(sys.argv) != 4:
        raise RuntimeError('Authorized native pilot invocation required')
    prefix = Path(__file__).resolve().parent
    controlled(prefix)
    manifest = json.loads((prefix / 'manifest.json').read_text())
    for name, expected in manifest['sha256'].items():
        controlled(prefix / name)
        if sha(prefix / name) != expected:
            raise RuntimeError('Installed pilot input differs: ' + name)
    uid = int(os.environ['SUDO_UID'])
    if uid == 0:
        raise RuntimeError('Nonroot invoking account required')
    account = pwd.getpwuid(uid)
    groups = os.getgrouplist(account.pw_name, account.pw_gid)
    caller = {'user': uid, 'group': account.pw_gid, 'extra_groups': groups}
    source, mountpoint, checkout = map(Path, sys.argv[1:])
    payload = Path(account.pw_dir) / '.cache/lurker/native-fresh-20261127-dragonflybsd/evidence'
    native, engine = prefix / 'lurker-dragonfly-native', prefix / 'gocryptfs'
    sourcefd, targetfd, parentfd = opened(source), opened(mountpoint), opened(mountpoint.parent)
    for fd in [sourcefd, targetfd]:
        metadata = os.fstat(fd)
        if metadata.st_uid != uid or metadata.st_mode & 0o077:
            raise RuntimeError('Caller-owned private source and target required')
    underlay = os.fstat(targetfd)
    source_identity = os.fstat(sourcefd)
    state = Path('/var/run') / ('lurker-go-pilot-' + secrets.token_hex(8))
    state.mkdir(mode=0o700)
    os.umask(0o077)
    report = {'status': 'running', 'candidate': manifest, 'state': str(state),
              'source': str(source), 'target': str(mountpoint), 'uid': uid,
              'commands': [], 'mounts': [], 'force': False, 'custom_allocator': False,
              'preallocation': 'upstream -noprealloc; native KEEP_SIZE reservation unavailable'}
    receipt = state / 'receipt.json'

    def save():
        temporary = state / 'receipt.tmp'
        with temporary.open('w') as stream:
            json.dump(report, stream, indent=2)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, receipt)

    env = {'PATH': '/sbin:/bin:/usr/sbin:/usr/bin:/usr/local/bin', 'HOME': account.pw_dir,
           'LC_ALL': 'C', 'GOMAXPROCS': '1', 'LURKER_DFLY_NATIVE': str(native),
           'LURKER_DFLY_NATIVE_SHA256': manifest['sha256']['lurker-dragonfly-native']}

    def run(argv, as_caller=False, inherited=(), timeout=120, expected=0):
        entry = {'argv': list(map(str, argv)), 'caller': as_caller}
        report['commands'].append(entry)
        save()
        child = subprocess.Popen(entry['argv'], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                 stderr=subprocess.PIPE, env=env, pass_fds=inherited,
                                 **(caller if as_caller else {}))
        entry['pid'] = child.pid
        save()
        # Do not automatically kill a native storage syscall on observation timeout.
        out, err = child.communicate(timeout=timeout)
        entry.update(exit=child.returncode, stdout=out.decode(), stderr=err.decode())
        save()
        if child.returncode != expected:
            raise RuntimeError('Native pilot command failed: ' + str(argv[0]))
        return entry['stdout']

    secret = sys.stdin.buffer.read(65538)
    if not secret.endswith(b'\n') or len(secret) > 65537 or b'\n' in secret[:-1]:
        raise RuntimeError('Private credential framing differs')
    current = None
    try:
        for number, phase in enumerate(['write', 'append', 'verify']):
            native_source = str(state / ('fuse-%d' % number))
            os.symlink('/dev/fuse', native_source)
            fusefd = os.open('/dev/fuse', os.O_RDWR | os.O_CLOEXEC | os.O_NOFOLLOW)
            log = (state / ('engine-%d.log' % number)).open('xb')
            def enter_source():
                os.fchdir(sourcefd)
                os.close(sourcefd)
            # Use the upstream option for platforms without KEEP_SIZE allocation.
            # This does not claim protection from partial blocks on ENOSPC.
            worker = subprocess.Popen([str(engine), '-fg', '-q', '-noprealloc', '-passfile', '/dev/stdin', '.',
                                       '/dev/fd/' + str(fusefd)], stdin=subprocess.PIPE,
                                      stdout=log, stderr=subprocess.STDOUT, env=env,
                                      pass_fds=(fusefd, sourcefd), preexec_fn=enter_source, **caller)
            current = {'phase': phase, 'pid': worker.pid, 'native_source': native_source, 'mounted': False}
            report['mounts'].append(current)
            save()
            worker.stdin.write(secret)
            worker.stdin.close()
            identity = json.loads(run([native, 'process', str(worker.pid)]))
            if any(identity[key] != uid for key in ['uid', 'ruid', 'svuid']):
                raise RuntimeError('Engine retained a privileged identity')
            current['process'] = identity
            try:
                mounted = json.loads(run([native, 'mount', str(fusefd), str(targetfd), str(uid), native_source],
                    inherited=(fusefd, targetfd), timeout=60))
            finally:
                os.close(fusefd)
            rows = [r for r in json.loads(run([native, 'mounts']))
                    if r['source'] == native_source and r['target'] == str(mountpoint)]
            if len(rows) != 1 or rows[0]['target'] != str(mountpoint) or rows[0]['readonly']:
                raise RuntimeError('Native RW mount publication differs')
            row = rows[0]
            if mounted != row:
                raise RuntimeError('Native mount result differs from the observed filesystem')
            current.update(mounted=True, identity=row)
            save()
            current['capacity'] = json.loads(run([sys.executable, '-c',
                "import os,json,sys; a,b=map(os.statvfs,sys.argv[1:]); p=os.sysconf('SC_PAGE_SIZE'); "
                "x,y=a.f_blocks*a.f_frsize,b.f_blocks*b.f_frsize; "
                "print(json.dumps(dict(source_bytes=x,mount_bytes=y,source_fragment=a.f_frsize,mount_fragment=b.f_frsize))); "
                "assert b.f_frsize==p and b.f_bsize==p and 0<=x-y<p",
                source, mountpoint], True))
            save()
            if number:
                previous = report['mounts'][number - 1]['identity']
                # A stale close must fail even when the kernel reuses an FSID.
                run([native, 'unmount', row['fsid'], str(parentfd), mountpoint.name, previous['source']],
                    inherited=(parentfd,), expected=1)
                if worker.poll() is not None:
                    raise RuntimeError('Stale source identity affected the current engine')
                current['stale_source_refused'] = True
                current['fsid_reused'] = previous['fsid'] == row['fsid']
            run([sys.executable, checkout / 'scripts/test-mounted-payload.py', phase, mountpoint, payload], True)
            if number == 0:
                run([sys.executable, checkout / 'native/folder/gocryptfs/dragonfly/namespace.py', mountpoint,
                     '--expect-mount-id', row['fsid'], '--expect-source', native_source, '--expect-fstype', 'fuse',
                     '--expect-euid', str(uid), '--receipt', source.parent / 'namespace.json',
                     '--protect-tree', 'Lurker test payload'], True)
                nobody = pwd.getpwnam('nobody')
                code = "import os,sys;os.stat(sys.argv[1]);\ntry:os.listdir(sys.argv[2])\nexcept PermissionError:sys.exit(0)\nsys.exit(1)"
                foreign = subprocess.run([sys.executable, '-c', code, str(mountpoint.parent), str(mountpoint)],
                    user=nobody.pw_uid, group=nobody.pw_gid, extra_groups=[], cwd='/', env=env,
                    capture_output=True, timeout=30)
                if foreign.returncode:
                    raise RuntimeError('Foreign listing was not denied after traversable parent')
                current['foreign_denial'] = True
                busy = subprocess.Popen([sys.executable, '-c',
                    "import sys;f=open(sys.argv[1],'rb');print('ready',flush=True);sys.stdin.read()",
                    str(mountpoint / 'Lurker test payload/page.txt')], stdin=subprocess.PIPE,
                    stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, **caller)
                current['busy_pid'] = busy.pid
                save()
                if not select.select([busy.stdout], [], [], 30)[0] or busy.stdout.readline() != b'ready\n':
                    raise RuntimeError('Caller busy-file control did not open')
                try:
                    run([native, 'unmount', row['fsid'], str(parentfd), mountpoint.name, native_source],
                        inherited=(parentfd,), timeout=60, expected=1)
                    if 'busy' not in report['commands'][-1]['stderr'].lower():
                        raise RuntimeError('Native close failure was not EBUSY')
                    os.kill(worker.pid, signal.SIGTERM)
                    time.sleep(0.2)
                    if worker.poll() is not None:
                        raise RuntimeError('Signal exited the still-mounted engine')
                    run([sys.executable, '-c', "import pathlib,sys;assert pathlib.Path(sys.argv[1]).read_bytes()",
                         mountpoint / 'Lurker test payload/page.txt'], True)
                    current['busy_and_signal_retention'] = True
                finally:
                    busy.stdin.close()
                    if busy.wait(timeout=10):
                        raise RuntimeError('Busy caller did not exit normally')
            run([native, 'unmount', row['fsid'], str(parentfd), mountpoint.name, native_source],
                inherited=(parentfd,), timeout=60)
            current['normal_unmount'] = True
            current['wait'] = worker.wait(timeout=30)
            log.close()
            if current['wait'] != 0:
                raise RuntimeError('Engine did not exit naturally with zero')
            current['mounted'] = False
            rows = json.loads(run([native, 'mounts']))
            if any(r['fsid'] == row['fsid'] for r in rows):
                raise RuntimeError('Original native FSID remains after normal close')
            now = os.stat(mountpoint, follow_symlinks=False)
            if (now.st_dev, now.st_ino, now.st_uid, stat.S_IMODE(now.st_mode)) != (
                    underlay.st_dev, underlay.st_ino, underlay.st_uid, stat.S_IMODE(underlay.st_mode)):
                raise RuntimeError('Original target underlay changed')
            if (os.fstat(sourcefd).st_dev, os.fstat(sourcefd).st_ino) != (source_identity.st_dev, source_identity.st_ino):
                raise RuntimeError('Held source changed')
            save()
        report['status'] = 'passed-native-go-payload-namespace-and-normal-lifecycle'
    except BaseException as error:
        report.update(status='failed-retained', error=repr(error))
        # Original failure stays failed. Only attempt normal, identity-bound
        # cleanup while this controller still owns the child wait handle.
        if current and current.get('mounted') and not current.get('normal_unmount'):
            try:
                run([native, 'unmount', current['identity']['fsid'], str(parentfd), mountpoint.name, current['identity']['source']],
                    inherited=(parentfd,), timeout=60)
                current['recovery_normal_unmount'] = True
                current['recovery_wait'] = worker.wait(timeout=30)
            except BaseException as recovery:
                report['retained_recovery_error'] = repr(recovery)
        elif current and not current.get('mounted'):
            try:
                rows = json.loads(run([native, 'mounts']))
                if not any(row['target'] == str(mountpoint) for row in rows):
                    # No mount was published; terminate this still-owned startup
                    # child cooperatively and preserve its actual failure wait.
                    if worker.poll() is None:
                        worker.terminate()
                    current['failed_startup_wait'] = worker.wait(timeout=10)
            except BaseException as recovery:
                report['retained_recovery_error'] = repr(recovery)
        raise
    finally:
        save()
        print(json.dumps({'status': report['status'], 'receipt': str(receipt)}), flush=True)
        for fd in [sourcefd, targetfd, parentfd]:
            os.close(fd)


def caller_pilot():
    if os.getuid() == 0 or os.getuid() != os.geteuid():
        raise RuntimeError('Native login-user staging required')
    job = Path(os.environ['LURKER_TEST_JOB_DIR'])
    shared = os.environ.get('LURKER_DFLY_GO_SHARED_OUTPUT')
    if shared:
        build = Path(shared)
        manifest = json.loads((build / 'gocryptfs.json').read_text())
        root = Path(__file__).resolve().parents[4]
        patches = ['native/folder/gocryptfs/dragonfly/gocryptfs.patch',
                   'native/folder/gocryptfs/dragonfly/go-fuse.patch']
        if manifest['target'] != {'GOOS': 'dragonfly', 'GOARCH': 'amd64'} or manifest['patches'] != {
                name: sha(root / name) for name in patches}:
            raise RuntimeError('Shared builder target/patch provenance differs')
        adapter = manifest['native_mount_adapter']
        if adapter['name'] != 'lurker-dragonfly-native' or adapter['source_sha256'] != sha(Path(__file__).with_name('native.c')):
            raise RuntimeError('Shared builder native tool differs')
        result = {'source': os.environ['LURKER_TEST_SOURCE_COMMIT'],
                  'binary_sha256': manifest['sha256'], 'native_helper_sha256': adapter['sha256']}
    else:
        build = Path(os.environ['LURKER_NATIVE_CACHE_DIR']) / ('native-go-' + job.name)
        result = json.loads((build / 'result.json').read_text())
        if result['source'] != os.environ['LURKER_TEST_SOURCE_COMMIT'] or result['status'] != 'compiled-native-controls-passed-no-live-mount':
            raise RuntimeError('Native build gate differs')
    parent = Path('/usr/local/libexec')
    controlled(parent)
    prefix = parent / ('lurker-go-pilot-' + result['source'][:12])
    if prefix.exists():
        raise RuntimeError('Existing candidate must be reconciled')
    subprocess.run(['sudo', '-n', '/usr/bin/install', '-d', '-o', 'root', '-g', 'wheel', '-m', '0755', str(prefix)], check=True)
    inputs = {'gocryptfs': build / 'gocryptfs', 'lurker-dragonfly-native': build / 'lurker-dragonfly-native',
              'pilot.py': Path(__file__).resolve()}
    expected = {'gocryptfs': result['binary_sha256'], 'lurker-dragonfly-native': result['native_helper_sha256'],
                'pilot.py': sha(Path(__file__).resolve())}
    for name, path in inputs.items():
        if name in expected and sha(path) != expected[name]:
            raise RuntimeError('Native artifact changed before staging')
        subprocess.run(['sudo', '-n', '/usr/bin/install', '-o', 'root', '-g', 'wheel', '-m', '0555', str(path), str(prefix / name)], check=True)
    manifest = {'source': result['source'], 'phase': 'native-pilot-only', 'installed_product': False,
                'sha256': expected, 'shared_builder': bool(shared)}
    for name, digest in expected.items():
        if sha(prefix / name) != digest:
            raise RuntimeError('Installed artifact differs from verified build/source: ' + name)
    temporary = job / 'native-go-pilot-manifest.json'
    temporary.write_text(json.dumps(manifest, indent=2) + '\n')
    subprocess.run(['sudo', '-n', '/usr/bin/install', '-o', 'root', '-g', 'wheel', '-m', '0444', str(temporary), str(prefix / 'manifest.json')], check=True)
    controlled(prefix)
    controlled(prefix / 'manifest.json')
    if json.loads((prefix / 'manifest.json').read_text()) != manifest:
        raise RuntimeError('Installed manifest differs from the approved candidate')
    for name in inputs:
        controlled(prefix / name)
    fixture = Path.home() / '.cache/lurker/host-finish-20261128-dragonflybsd' / ('native-go-pilot-' + secrets.token_hex(8))
    fixture.mkdir(mode=0o700)
    source = fixture / 'vault'
    source.mkdir(mode=0o700)
    target_parent = Path('/tmp') / ('lng-pilot-' + secrets.token_hex(8))
    target_parent.mkdir(mode=0o711)
    os.chmod(target_parent, 0o711)  # Traversable parent; never alter the served root.
    target = target_parent / 'mount'
    target.mkdir(mode=0o700)
    password = secrets.token_urlsafe(32).encode() + b'\n'
    descriptor = os.open(fixture / 'credential', os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(descriptor, 'wb') as stream:
        stream.write(password)
        stream.flush()
        os.fsync(stream.fileno())
    subprocess.run([str(prefix / 'gocryptfs'), '-q', '-init', '-scryptn', '16', '-passfile', '/dev/stdin', str(source)],
                   input=password, check=True, timeout=120)
    (fixture / 'invocation.json').write_text(json.dumps({'prefix': str(prefix), 'target': str(target),
        'source': str(source), 'candidate': manifest}, indent=2) + '\n')
    checkout = Path(__file__).resolve().parents[4]
    process = subprocess.run(['sudo', '-n', str(prefix / 'pilot.py'), str(source), str(target), str(checkout)],
                             input=password, capture_output=True, timeout=540)
    (fixture / 'root-pilot.stdout').write_bytes(process.stdout)
    (fixture / 'root-pilot.stderr').write_bytes(process.stderr)
    print(json.dumps({'fixture': str(fixture), 'exit': process.returncode,
                     'root_result': process.stdout.decode().strip()}), flush=True)
    if process.returncode:
        raise RuntimeError('Native Go pilot failed; retained fixture: ' + str(fixture))


if __name__ == '__main__':
    if os.geteuid() == 0:
        root_pilot()
    else:
        caller_pilot()
