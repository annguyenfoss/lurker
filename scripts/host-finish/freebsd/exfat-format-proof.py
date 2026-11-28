#!/usr/bin/env python3
"""Prove exFAT's native superblock behind its generic FUSE mount label."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import stat
import subprocess
import sys

sys.path.insert(0, str(Path.cwd() / 'scripts'))
import native_mount_snapshot as native

spec = importlib.util.spec_from_file_location('payload', Path.cwd() / 'scripts/test-filesystem-cli.py')
payload = importlib.util.module_from_spec(spec)
spec.loader.exec_module(payload)
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
output = Path('/srv/lurker-fresh-20261127/host-finish-20261128-cryptomator-backing-exfat-01')
receipt = output / 'native-format-proof.json'
assert not receipt.exists()
old = json.loads((output / 'result.json').read_text())
assert old['status'] == 'passed' and not old['outer_mounted'] and not old['inner_mounted']
binary = Path(old['prefix']) / 'bin/lurker'
for p in (binary, *binary.parents):
    m = p.lstat()
    assert m.st_uid == 0 and not m.st_mode & 0o022 and not stat.S_ISLNK(m.st_mode)
assert payload.file_hash(binary) == old['installed_sha256']['lurker']
assert not subprocess.run(['sudo', '-n', '/sbin/mdconfig', '-lv'], check=True,
                          capture_output=True, timeout=10).stdout.strip()
password = (output / 'outer-password').read_text()
report = dict(source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'],
              product_source=old['product_source'], binary_sha256=old['installed_sha256']['lurker'],
              status='running', commands=[])


def cli(action):
    operands = [old['outer'], old['outer_mount']] if action == 'mount' else [old['outer_mount']]
    argv = ['/usr/local/bin/sudo', '-n', str(binary), action, '--type', 'geli', '--color=never', *operands]
    result = payload.terminal(argv, password if action == 'mount' else None, 90,
                              output / ('native-format-' + action + '.log'))
    report['commands'].append(dict(argv=argv, **result))
    payload.atomic_json(receipt, report)
    assert result['exit_code'] == 0 and not result['timed_out']


try:
    cli('mount')
    report['outer_mounted'] = True
    row = native.mount_record(native.snapshot(job / 'mount-snapshot'), Path(old['outer_mount']))
    assert row['fstype'] == 'fusefs' and not row['readonly']
    provider = row['source']
    assert provider.startswith('/dev/md') and provider.endswith('.eli')
    md = subprocess.run(['sudo', '-n', '/sbin/mdconfig', '-lv'], check=True,
                        capture_output=True, timeout=10).stdout.decode()
    fields = md.split()
    assert len(md.splitlines()) == 1 and fields[0] == provider[5:-4] and fields[3] == old['outer']
    data = subprocess.run(['sudo', '-n', '/bin/dd', 'if=' + provider, 'bs=4096', 'count=1'],
                          check=True, capture_output=True, timeout=15).stdout
    assert len(data) == 4096 and data[3:11] == b'EXFAT   ' and data[510:512] == b'\x55\xaa'
    report.update(native_mount=row, mdconfig=md, header_sha256=hashlib.sha256(data).hexdigest(),
                  oem=data[3:11].decode('ascii'), boot_signature=data[510:512].hex(),
                  revision=int.from_bytes(data[104:106], 'little'),
                  sector_shift=data[108], cluster_shift=data[109])
    cli('unmount')
    report['outer_mounted'] = False
    assert not subprocess.run(['sudo', '-n', '/sbin/mdconfig', '-lv'], check=True,
                              capture_output=True, timeout=10).stdout.strip()
    report['status'] = 'passed'
except BaseException as error:
    report.update(status='failed-retained', error=repr(error), no_automatic_outer_cleanup=True)
finally:
    payload.atomic_json(receipt, report)
print(json.dumps({'status': report['status'], 'receipt': str(receipt)}))
raise SystemExit(0 if report['status'] == 'passed' else 1)
