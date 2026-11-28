#!/usr/bin/env python3
"""Verify namespace absence and protected bytes after closing both layers."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import traceback

assert os.uname().nodename == 'fedora-core-01' and os.getuid() == os.geteuid() == 1300
plan = json.loads(Path(sys.argv[1]).read_text())
previous = json.loads((Path(plan['root']) / 'result.json').read_text())
assert previous['status'] == 'passed'
root = Path(plan['root'] + '-layered-reopen')
root.mkdir(mode=0o700)
spec = importlib.util.spec_from_file_location('payload', plan['payload_harness'])
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)
helper = str(Path(plan['prefix']) / 'bin/lurker-helper')
result = dict(status='running', product_source_commit=plan['product_source_commit'], cases=[], commands=[])


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def save():
    h.atomic_json(root / 'result.json', result)


def request(row, action):
    body = dict(action=action, volume_type=row['backend'] if action == 'mount' else 'auto',
                privilege_mode='privileged', tag=None)
    if action == 'mount':
        body.update(source=row['source'], mountpoint=row['mountpoint'], keyfile=row.get('keyfile'),
                    passphrase=Path(row['passphrase_file']).read_text() if row.get('passphrase_file') else None)
    else:
        body['target'] = row['mountpoint']
    label = str(len(result['commands'])) + '-' + action
    with (root / (label + '.stdout')).open('wb') as out, (root / (label + '.stderr')).open('wb') as err:
        process = subprocess.Popen([helper, 'run'], stdin=subprocess.PIPE, stdout=out, stderr=err)
        record = dict(action=action, backend=row['backend'], pid=process.pid)
        result['commands'].append(record)
        save()
        process.stdin.write(json.dumps(body).encode())
        process.stdin.close()
        deadline = time.monotonic() + 180
        while process.poll() is None:
            if time.monotonic() > deadline:
                record['unknown_worker'] = True
                save()
                raise RuntimeError('Unknown helper state; preserve both layers')
            time.sleep(.1)
    record.update(exit_code=process.returncode, response=json.loads((root / (label + '.stdout')).read_bytes()))
    save()
    assert process.returncode == 0 and record['response']['ok']


def inspect(row):
    mount = Path(row['mountpoint'])
    assert os.path.ismount(mount)
    identity = h.linux_mount_record(Path('/proc/self/mountinfo').read_text(), mount)
    assert 'rw' in identity['options'] and 'rw' in identity['superblock_options']
    assert not Path(row['namespace']['test_directory']).exists()
    proof = dict(mount=identity, namespace_absent=True)
    if row is previous['backing']:
        assert identity['filesystem'] == plan.get('backing_filesystem', 'ntfs3')
        proof['payload'] = {n: sha(mount / 'Lurker payload' / n) for n in plan['protected_payload_sha256']}
        assert proof['payload'] == plan['protected_payload_sha256']
    else:
        assert identity['filesystem'].startswith('fuse')
        proof['guard_sha256'] = sha(mount / 'Namespace guard/data.bin')
        assert proof['guard_sha256'] == row['protected_guard']['sha256']
        if plan.get('full_payload'):
            proof['payload'] = {n: sha(mount / 'Lurker payload' / n) for n in row['verify_sha256']}
            assert proof['payload'] == row['verify_sha256']
    return proof


try:
    assert sha(helper) == plan['helper_sha256']
    outer = previous['backing']
    assert not os.path.ismount(outer['mountpoint'])
    request(outer, 'mount')
    result['backing'] = h.bounded_payload_call(lambda: inspect(outer), 45)
    save()
    for row in previous['cases'][1:]:
        request(row, 'mount')
        proof = h.bounded_payload_call(lambda: inspect(row), 45)
        proof['backend'] = row['backend']
        result['cases'].append(proof)
        save()
        request(row, 'unmount')
        assert not os.path.ismount(row['mountpoint'])
    request(outer, 'unmount')
    assert not os.path.ismount(outer['mountpoint'])
    result.update(status='passed', normal_closes=True)
    save()
except BaseException:
    result.update(status='failed-preserved', traceback=traceback.format_exc())
    save()
    raise
