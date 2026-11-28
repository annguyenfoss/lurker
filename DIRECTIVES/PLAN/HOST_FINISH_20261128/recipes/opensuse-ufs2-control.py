#!/usr/bin/env python3
"""openSUSE applicability sample adapted from Fedora c4898d98985c1b8210fc17304d378dddfc03c7ee."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
import traceback


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def main():
    assert os.uname().nodename == 'opensuse-core-01' and os.getuid() == os.geteuid() == 1300
    root, driver = Path(sys.argv[1]), Path(sys.argv[2]).resolve(strict=True)
    build = json.loads((root.parent / 'ufs2-candidate/result.json').read_text())
    assert driver == Path(build['candidate']) and sha(driver) == build['binary_sha256']
    for item in (driver, *driver.parents):
        info = item.stat()
        assert info.st_uid == 0 and not info.st_mode & 0o022
    root.mkdir(mode=0o700)
    probe = Path(__file__).resolve().parents[4] / 'scripts/test-mounted-namespace.py'
    assert sha(probe) == '9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6'
    record = dict(status='running', source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'],
                  controller_sha256=sha(__file__), driver=str(driver), driver_sha256=sha(driver),
                  formatter_sha256=sha('/usr/local/bin/makefs-freebsd'),
                  boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip(), cases=[])

    def save():
        temp = root / 'result.tmp'
        temp.write_text(json.dumps(record, indent=2) + '\n')
        temp.replace(root / 'result.json')

    def floor():
        assert shutil.disk_usage(root).free >= 2 * 1024**3

    assert shutil.disk_usage(root).free >= 4 * 1024**3
    save()
    try:
        for prefill in (False, True):
            floor()
            case = root / ('prefill' if prefill else 'empty')
            case.mkdir(mode=0o700)
            seed = case / 'seed'
            seed.mkdir(mode=0o700)
            image = case / 'native.img'
            with image.open('xb') as stream:
                stream.truncate(536870912)
            image.chmod(0o600)
            mount = case / 'mount'
            mount.mkdir(mode=0o700)
            row = dict(name=case.name, image=str(image), image_bytes=image.stat().st_size,
                       mount=str(mount), status='formatting')
            record['cases'].append(row)
            save()
            args = ['/usr/local/bin/makefs-freebsd', '-t', 'ffs', '-B', 'little', '-o',
                    'version=2,bsize=32768,fsize=4096', '-s', str(image.stat().st_size), str(image), str(seed)]
            with (case / 'format.log').open('wb') as log:
                subprocess.run(args, stdout=log, stderr=subprocess.STDOUT, timeout=120, check=True)
            row['formatted_sha256'] = sha(image)
            env = dict(os.environ, RUST_BACKTRACE='1')
            with (case / 'daemon.log').open('wb') as log:
                process = subprocess.Popen([str(driver), '-f', '-vvv', '-o',
                                            'rw,fsname=' + str(image), str(image), str(mount)],
                                           stdout=log, stderr=subprocess.STDOUT, env=env)
                row.update(driver_pid=process.pid,
                           driver_birth=Path(f'/proc/{process.pid}/stat').read_text(), status='mounting')
                save()
                for _ in range(200):
                    if os.path.ismount(mount) or process.poll() is not None:
                        break
                    time.sleep(.025)
                assert os.path.ismount(mount), 'No mounted filesystem; underlay access refused'
                info = subprocess.check_output(['findmnt', '-J', '-M', str(mount), '-o',
                                                'ID,SOURCE,FSTYPE,OPTIONS'], text=True, timeout=10)
                row['mount_identity'] = json.loads(info)['filesystems'][0]
                identity = row['mount_identity']
                assert identity['fstype'] == 'fuse.ufs' and identity['source'] == str(image)
                if prefill:
                    directory = mount / 'public-prefill'
                    directory.mkdir(mode=0o700)
                    row['prefill_sha256'] = {}
                    for i in range(128):
                        floor()
                        data = bytes((i+j) % 256 for j in range(256)) * 1024
                        path = directory / f'{i:03d}.bin'
                        with path.open('xb') as stream:
                            stream.write(data)
                            stream.flush()
                            os.fsync(stream.fileno())
                        row['prefill_sha256'][path.name] = sha(path)
                    fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY)
                    try:
                        os.fsync(fd)
                    finally:
                        os.close(fd)
                args = ['strace', '-f', '-tt', '-o', str(case / 'syscalls.log'), '-e',
                        'trace=unlink,unlinkat,rmdir,fsync,fdatasync,rename,renameat,renameat2',
                        sys.executable, str(probe), str(mount), '--expect-mount-id', str(identity['id']),
                        '--expect-source', str(image), '--expect-fstype', 'fuse.ufs',
                        '--expect-euid', '1300', '--receipt', str(case / 'namespace.json'), '--timeout', '45']
                if prefill:
                    args += ['--protect-tree', 'public-prefill']
                row['probe_argv'] = args
                save()
                with (case / 'probe.log').open('wb') as output:
                    worker = subprocess.Popen(args, stdout=output, stderr=subprocess.STDOUT)
                    row['probe_pid'] = worker.pid
                    save()
                    deadline = time.monotonic() + 60
                    while worker.poll() is None and time.monotonic() < deadline:
                        floor()
                        time.sleep(.1)
                    row['probe_exit'] = worker.poll()
                row['daemon_exit'] = process.poll()
                row['namespace'] = json.loads((case / 'namespace.json').read_text())
                save()
                if row['probe_exit'] != 0 or row['daemon_exit'] is not None:
                    if row['daemon_exit'] is None:
                        time.sleep(.2)
                        row['daemon_exit'] = process.poll()
                    row.update(status='failed-preserved', mount_remaining=os.path.ismount(mount))
                    record['status'] = 'failure-captured'
                    save()
                    return 0
                subprocess.run(['fusermount3', '-u', str(mount)], timeout=30, check=True)
                row['daemon_exit'] = process.wait(timeout=10)
                assert row['daemon_exit'] == 0 and not os.path.ismount(mount)
                row.update(status='passed', mount_remaining=False, closed_sha256=sha(image))
                save()
        record['status'] = 'passed-no-failure-reproduced'
        save()
        return 0
    except BaseException:
        record.update(status='failed-preserved', traceback=traceback.format_exc())
        save()
        raise


if __name__ == '__main__':
    raise SystemExit(main())
