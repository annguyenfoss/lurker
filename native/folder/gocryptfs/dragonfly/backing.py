#!/usr/local/bin/python3.12
"""Qualify the current Go product on already-qualified encrypted backings."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import secrets
import stat
import subprocess
import sys
import time

from pilot import controlled, sha
from product import read_product

DISK = Path('/opt/lurker-native-fresh-20261127/candidate/bin/lurker')
DISK_SHA = '9d6fb4e4a24ab192ec7dfcb8a3720035969517276c312354f4b0f622d6e3e93b'
PRODUCT = Path('/usr/local/libexec/lurker-go-product-3c364226af10')
REGISTRY_READ = '''import json,pathlib,sys
records=[]
for p in pathlib.Path('/var/run/lurker-bsd').glob('*.json'):
 r=json.loads(p.read_text())
 if r['source']==sys.argv[1]: records.append(dict(record_path=str(p),session=r))
print(json.dumps(records))
'''


def private_file(path, data):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, 'wb') as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())


def backing_capacity(source, target):
    backing, mounted = map(os.statvfs, (source, target))
    page = os.sysconf('SC_PAGE_SIZE')
    evidence = dict(source_bytes=backing.f_blocks * backing.f_frsize,
                    mount_bytes=mounted.f_blocks * mounted.f_frsize,
                    source_fragment=backing.f_frsize, mount_fragment=mounted.f_frsize)
    valid = (mounted.f_frsize == page and mounted.f_bsize == page
             and 0 <= evidence['source_bytes'] - evidence['mount_bytes'] < page)
    return evidence, valid


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('filesystem', choices=['hammer2', 'ext4', 'ufs1', 'ntfs', 'exfat'])
    parser.add_argument('--full-storage', action='store_true',
                        help='Run the shared bounded ENOSPC/SQLite recovery workload on UFS1')
    parser.add_argument('--product-prefix', type=Path, default=PRODUCT)
    args = parser.parse_args()
    if args.full_storage and args.filesystem != 'ufs1':
        parser.error('The bounded directory full-storage control uses native UFS1 backing')
    product = args.product_prefix
    if os.geteuid() == 0 or os.getuid() != os.geteuid():
        raise RuntimeError('Run the backing controller as the login user')
    checkout = Path(__file__).resolve().parents[4]
    job = Path(os.environ['LURKER_TEST_JOB_DIR'])
    controlled(DISK)
    if sha(DISK) != DISK_SHA:
        raise RuntimeError('Previously qualified native disk candidate changed')
    manifest = read_product(product)
    controlled(Path('/usr/local/bin/python3.12'))
    fixture = Path.home() / '.cache/lurker/host-finish-20261128-dragonflybsd' / (
        'go-backing-' + args.filesystem + '-' + secrets.token_hex(6))
    fixture.mkdir(mode=0o700)
    outer = Path('/tmp') / ('lg-outer-' + secrets.token_hex(6))
    outer.mkdir(mode=0o700)
    image, key = fixture / 'backing.img', fixture / 'backing.key'
    private_file(key, os.urandom(64))
    native = product / 'libexec/lurker/backends/lurker-dragonfly-native'
    report = {'status': 'running', 'filesystem': args.filesystem, 'role': 'encrypted directory backing',
              'fixture': str(fixture), 'outer_image': str(image), 'outer_target': str(outer),
              'outer_keyfile': str(key), 'uid': os.getuid(), 'commands': [], 'outer_mounts': [],
              'product_source': manifest['source'], 'harness_source': os.environ['LURKER_TEST_SOURCE_COMMIT'],
              'workload': 'bounded-full-storage' if args.full_storage else 'normal-lifecycle',
              'native_disk_source': '8ca1a4e26d5f3701c379bb256382a72b388e2078', 'native_disk_sha256': DISK_SHA,
              'boot': subprocess.check_output(['sysctl', 'kern.boottime'], text=True).strip(),
              'force': False, 'created': time.time()}

    def save():
        temporary = fixture / 'result.tmp'
        fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, 'w') as stream:
            json.dump(report, stream, indent=2)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, fixture / 'result.json')

    def run(argv, timeout=180):
        entry = {'argv': list(map(str, argv))}
        report['commands'].append(entry)
        save()
        child = subprocess.Popen(entry['argv'], stdin=subprocess.DEVNULL,
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        entry['pid'] = child.pid
        save()
        # Do not kill a native storage operation on an observation timeout.
        out, err = child.communicate(timeout=timeout)
        entry.update(exit=child.returncode, stdout=out.decode(), stderr=err.decode())
        save()
        if child.returncode:
            raise RuntimeError('Backing command failed; fixture and native state retained')
        return out

    def records():
        return json.loads(run(['sudo', '-n', '/usr/local/bin/python3.12', '-c', REGISTRY_READ, image]))

    def mounts():
        return json.loads(run(['sudo', '-n', native, 'mounts']))

    def native_cli(action, operands, extra=()):
        return run(['sudo', '-n', DISK, '--color=never', action, '--type', 'luks1', *extra, *operands], timeout=300)

    def open_outer():
        native_cli('mount', [image, outer], ['--key-file', key])
        found = records()
        if len(found) != 1:
            raise RuntimeError('Outer source has no unique native disk session')
        session = found[0]['session']
        rows = [row for row in mounts() if row['target'] == str(outer) and not row['readonly']]
        metadata = outer.stat()
        if (len(rows) != 1 or metadata.st_uid != os.getuid() or stat.S_IMODE(metadata.st_mode) != 0o700
                or session['readonly'] or session['mounted']['target'] != str(outer)
                or bytes(session['mounted']['fsid']).hex() != rows[0]['fsid']
                or session['mounted']['source'] != rows[0]['source']):
            raise RuntimeError('Outer writable/caller-owned mount differs from its native session')
        mapped = session['mapped']
        # Inspect only our mapped provider, selected from its protected journal.
        header = subprocess.check_output(['sudo', '-n', '/bin/dd', 'if=' + mapped, 'bs=4096', 'count=1'], stderr=subprocess.DEVNULL)
        if args.filesystem == 'ext4':
            valid = header[1080:1082] == b'\x53\xef'
        elif args.filesystem in ['ntfs', 'exfat']:
            valid = header[3:11] == {'ntfs': b'NTFS    ', 'exfat': b'EXFAT   '}[args.filesystem]
        else:
            detected = run(['sudo', '-n', '/usr/sbin/fstyp', mapped]).decode().strip()
            valid = detected == {'hammer2': 'hammer2', 'ufs1': 'ufs'}[args.filesystem]
        if not valid:
            raise RuntimeError('The actual mapped backing superblock differs from the selected filesystem')
        report['outer_mounts'].append({'record': found[0], 'native_row': rows[0], 'header_sha256': hashlib.sha256(header).hexdigest(),
                                      'uid': metadata.st_uid, 'mode': oct(stat.S_IMODE(metadata.st_mode))})
        save()

    def close_outer():
        # Every successful inner close already requires its real monitor/engine result.
        native_cli('unmount', [image])
        if records() or any(row['target'] == str(outer) for row in mounts()):
            raise RuntimeError('Native outer close left a session or mount; retained')

    def export_conformance(suite, name):
        destination = fixture / name
        destination.mkdir(mode=0o700)
        for log in suite.logs.iterdir():
            if log.is_file():
                private_file(destination / log.name, log.read_bytes())
        private_file(destination / 'result.json', (json.dumps(suite.result, indent=2) + '\n').encode())

    save()
    try:
        if os.statvfs(fixture).f_bavail * os.statvfs(fixture).f_frsize < 1536 * 1024 * 1024:
            raise RuntimeError('Insufficient backing storage while preserving the existing cache floor')
        native_cli('create', [image, '0.375'], ['--filesystem', args.filesystem, '--key-file', key])
        open_outer()
        spec = importlib.util.spec_from_file_location('conformance', checkout / 'scripts/test-backends.py')
        conformance = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(conformance)
        options = conformance.parse_args(['--binary', str(product / 'bin/lurker'), '--backend', 'gocryptfs',
            '--native-folder-authorization', '--root', str(outer), '--mount-root', '/tmp', '--commit', manifest['source'],
            '--report-root', str(fixture),
            '--timeout', '120'] + ([] if args.full_storage else
            ['--payload', str(Path.home() / '.cache/lurker/native-fresh-20261127-dragonflybsd/evidence')]))
        class BackingSuite(conformance.Suite):
            def mount(self):
                super().mount()
                evidence, valid = backing_capacity(self.source, self.mountpoint)
                self.result.setdefault('backing_capacity', []).append(evidence)
                self.save()
                if not valid:
                    raise RuntimeError('Mounted capacity differs from the native backing byte units')

        suite = BackingSuite(options)
        private_file(fixture / 'inner-password', suite.password.encode())
        private_file(fixture / 'expected-application-payload', suite.payload)
        report.update(inner_source=str(suite.source), inner_mountpoint=str(suite.mountpoint),
                      conformance_result=str(suite.report_root / 'result.json'))
        save()
        result = suite.run_full_storage() if args.full_storage else suite.run()
        if args.full_storage:
            result['suite'] = 'encrypted-backing-directory-full-storage'
            suite.save()
        if result['status'] != 'passed':
            raise RuntimeError('Shared Go backing conformance failed; outer and inner state retained')
        export_conformance(suite, 'initial-conformance')
        close_outer()
        open_outer()
        checks = [('inner-after-outer-reopen', suite.mount)]
        if args.full_storage:
            checks.append(('full-storage-recovery-after-outer-reopen', suite.verify_storage_recovery))
        else:
            checks.extend([('application-after-outer-reopen', suite.verify),
                           ('payload-after-outer-reopen', lambda: suite.payload_phase('verify'))])
        checks.append(('close-after-outer-reopen', suite.close))
        for name, function in checks:
            suite.case(name, function)
        suite.finish()
        export_conformance(suite, 'outer-reopen-conformance')
        close_outer()
        with image.open('rb') as stream:
            image_hash = hashlib.file_digest(stream, 'sha256').hexdigest()
        report.update(status='passed-current-go-encrypted-backing-and-outer-reopen', counts=suite.result['counts'],
                      image_sha256=image_hash, conformance=suite.result)
    except BaseException as error:
        report.update(status='failed-retained', error=repr(error))
        raise
    finally:
        save()
        summary = {'status': report['status'], 'result': str(fixture / 'result.json'), 'filesystem': args.filesystem}
        (job / ('go-backing-' + args.filesystem + '.json')).write_text(json.dumps(summary, indent=2) + '\n')
        print(json.dumps(summary), flush=True)


if __name__ == '__main__':
    main()
