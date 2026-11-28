#!/usr/bin/env python3
"""Partition only the newly attached, serial-bound host-finish VM data disk."""
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shutil
import stat
import subprocess

assert platform.system() == 'FreeBSD' and os.getuid() == os.geteuid() == 1300
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
base = Path('/srv/lurker-fresh-20261127')
output = base / 'host-finish-20261128-device-prepare-01'
output.mkdir(mode=0o700)
plan_path = Path('/var/run/lurker-host-finish-device-plan-20261128-01.json')
serial = 'lurker-hf28-freebsd'
report = dict(source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'], status='preflight',
              owner='freebsd-host-finish-20261128-root', serial=serial, commands=[],
              hypervisor_domain='freebsd-core-01', hypervisor_uuid='04179a0f-f945-4351-bb07-c4235a9e60c7',
              hypervisor_source='/srv/build/lurker-host-finish-20261128/freebsd/native-data-01.qcow2')


def save():
    temporary = output / 'result.partial'
    temporary.write_text(json.dumps(report, indent=2) + '\n')
    temporary.replace(output / 'result.json')


def root(argv, name, required=True):
    child = subprocess.run(['/usr/local/bin/sudo', '-n', *map(str, argv)], stdin=subprocess.DEVNULL,
                           capture_output=True, timeout=60)
    (output / (name + '.stdout')).write_bytes(child.stdout)
    (output / (name + '.stderr')).write_bytes(child.stderr)
    report['commands'].append(dict(argv=list(map(str, argv)), name=name, exit=child.returncode))
    save()
    if required:
        assert child.returncode == 0, name
    return child


save()
try:
    assert not plan_path.exists()
    assert shutil.disk_usage('/').free >= 2048 * 1024 * 1024
    assert not root(['/sbin/mdconfig', '-lv'], 'initial-md').stdout.strip()
    assert not root(['/usr/bin/find', '/var/run/lurker-bsd', '-maxdepth', '1', '-name', '*.json', '-type', 'f'], 'initial-sessions').stdout.strip()
    listing = root(['/sbin/geom', 'disk', 'list'], 'disk-list').stdout.decode()
    matches = []
    for block in listing.split('Geom name: ')[1:]:
        name = block.splitlines()[0].strip()
        found = re.search(r'(?m)^\s+ident:\s*(\S+)\s*$', block)
        if found and found[1] == serial:
            matches.append((name, block))
    assert len(matches) == 1
    name, block = matches[0]
    assert re.fullmatch(r'vtbd[0-9]+', name) and 'Mode: r0w0e0' in block
    disk = Path('/dev') / name
    m = disk.lstat()
    assert stat.S_ISCHR(m.st_mode) and m.st_uid == 0 and disk.resolve() == disk
    geometry = root(['/usr/sbin/diskinfo', disk], 'disk-geometry').stdout.decode().split()
    assert geometry[:3] == [str(disk), '512', str(24 * 1024**3)]
    pools = root(['/sbin/zpool', 'status', '-P'], 'base-pools').stdout.decode()
    swaps = root(['/usr/sbin/swapinfo', '-k'], 'swaps').stdout.decode()
    mounts = root(['/sbin/mount', '-p'], 'base-mounts').stdout.decode()
    assert str(disk) not in pools + swaps + mounts
    scheme = root(['/sbin/gpart', 'show', '-p', name], 'no-existing-partition-scheme', False)
    assert scheme.returncode != 0 and b'No such geom' in scheme.stderr
    read_code = '''import os,sys,json,hashlib,stat
p=sys.argv[1];fd=os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC)
m=os.fstat(fd);assert stat.S_ISCHR(m.st_mode)
a=os.pread(fd,4096,0);b=os.pread(fd,4096,24*1024**3-4096)
assert len(a)==len(b)==4096 and not any(a+b)
os.close(fd)
print(json.dumps(dict(first_sha256=hashlib.sha256(a).hexdigest(),last_sha256=hashlib.sha256(b).hexdigest(),all_zero=True)))'''
    report.update(disk=str(disk), geometry=geometry,
                  initial_device=dict(dev=m.st_dev, ino=m.st_ino, rdev=m.st_rdev),
                  initial_zeros=json.loads(root(['/usr/local/bin/python3.14', '-I', '-c', read_code, disk], 'new-disk-zero-control').stdout))
    report['status'] = 'partitioning-owned-new-disk'
    save()
    root(['/sbin/gpart', 'create', '-s', 'GPT', name], 'create-new-gpt')
    rows = [('geli', 'xfs', '1G'), ('geli', 'btrfs', '3G'),
            ('veracrypt', 'xfs', '1G'), ('veracrypt', 'btrfs', '3G')]
    filesystems = ['ext4', 'ufs1', 'ufs2', 'hammer2', 'ntfs', 'exfat', 'zfs']
    rows += [('cryptomator', fs, '512M') for fs in filesystems]
    rows += [('veracrypt_other', fs, '512M') for fs in filesystems]
    plan = dict(schema=1, owner=report['owner'], serial=serial, disk=str(disk),
                hypervisor_domain=report['hypervisor_domain'], hypervisor_uuid=report['hypervisor_uuid'],
                hypervisor_source=report['hypervisor_source'])
    report['partitions'] = []
    for index, (backend, fs, size) in enumerate(rows, 1):
        label = 'lhf28-' + ('cm' if backend == 'cryptomator' else 'vc' if backend.startswith('veracrypt') else 'geli') + '-' + fs
        root(['/sbin/gpart', 'add', '-a', '1m', '-s', size, '-t', 'freebsd-ufs', '-l', label, name], f'add-partition-{index:02d}')
        target = Path(str(disk) + 'p' + str(index))
        fields = root(['/usr/sbin/diskinfo', target], f'partition-{index:02d}-geometry').stdout.decode().split()
        assert fields[0] == str(target) and fields[1] == '512'
        plan.setdefault(backend, {})[fs] = str(target)
        report['partitions'].append(dict(index=index, backend=backend, filesystem=fs, source=str(target), geometry=fields))
        save()
    root(['/sbin/gpart', 'show', '-p', name], 'final-gpt-layout')
    root(['/sbin/gpart', 'list', name], 'final-gpt-identities')
    local = output / 'device-plan.json'
    local.write_text(json.dumps(plan, indent=2) + '\n')
    root(['/usr/bin/install', '-o', 'root', '-g', 'wheel', '-m', '0444', local, plan_path], 'install-protected-device-plan')
    installed = root(['/bin/cat', plan_path], 'installed-plan').stdout
    assert installed == local.read_bytes()
    report.update(status='passed', plan=str(plan_path), plan_sha256=hashlib.sha256(installed).hexdigest())
except BaseException as error:
    report.update(status='failed-retained', error=type(error).__name__ + ': ' + str(error), no_automatic_cleanup=True)
    save()
    raise
save()
print(json.dumps(dict(status=report['status'], result=str(output / 'result.json'))))
