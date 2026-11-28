#!/usr/bin/env python3
"""Preserve deliberately nonprivate old NTFS metadata; this is not a privacy pass."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import time

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == 'ubuntu-core-01'
plan = json.loads(Path(sys.argv[1]).read_text())
root = Path(plan['root'])
root.mkdir(mode=0o700)
mount = Path(plan['mountpoint'])
mount.mkdir(mode=0o700)
original = Path(plan['original'])
clone = root / 'disposable-preexisting.img'
report = {'status': 'running', 'privacy_pass': False, 'source_commit': plan['source_commit'],
          'operations': [], 'snapshots': [], 'mountpoint': str(mount)}


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def save():
    temp = root / 'result.json.tmp'
    temp.write_text(json.dumps(report, indent=2) + '\n')
    temp.replace(root / 'result.json')


def request(action):
    body = {'action': action, 'volume_type': 'auto', 'privilege_mode': 'privileged'}
    if action == 'mount':
        body.update(source=str(clone), mountpoint=str(mount), keyfile=plan['keyfile'])
    else:
        body.update(target=str(mount))
    record = {'action': action, 'remaining': True}
    report['operations'].append(record)
    child = subprocess.Popen(['/usr/lib/lurker/bin/lurker-helper', 'run'], stdin=subprocess.PIPE,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
    record['pid'] = child.pid
    save()
    stdout, stderr = child.communicate(json.dumps(body).encode(), timeout=180)
    reply = json.loads(stdout)
    record.update(remaining=False, exit_code=child.returncode, response=reply,
                  stderr=stderr.decode(errors='replace'), strict_full_stdout_json=True)
    save()
    assert child.returncode == 0 and reply['ok']


def snapshot():
    assert os.path.ismount(mount)
    record = subprocess.check_output(['findmnt', '-n', '-o', 'SOURCE,FSTYPE,OPTIONS', str(mount)], text=True, timeout=10)
    assert 'ntfs3' in record and ',ro,' not in record
    metadata = {}
    for relative in ['.', 'deliberate-directory', 'deliberate-directory/recorded.bin']:
        path = mount / relative
        info = path.stat()
        metadata[relative] = {'uid': info.st_uid, 'gid': info.st_gid, 'mode': oct(stat.S_IMODE(info.st_mode))}
        metadata[relative]['acl'] = subprocess.check_output(['getfacl', '-cp', str(path)], text=True, timeout=10)
    return {'metadata': metadata, 'data_sha256': sha(mount / 'deliberate-directory/recorded.bin'),
            'payload_sha256': {name: sha(mount / 'Lurker payload' / name) for name in plan['payload_sha256']}}


try:
    report['original_sha256_before'] = sha(original)
    with original.open('rb') as stream:
        fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        descriptor = os.open(clone, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(descriptor, 'wb') as output:
            shutil.copyfileobj(stream, output, 1024**2)
            output.flush()
            os.fsync(output.fileno())
    assert sha(clone) == report['original_sha256_before']
    request('mount')
    # Preparation only: caller changes a separate clone to deliberately old metadata.
    # The fresh-root privacy controller never changes filesystem-root permissions.
    (mount / 'deliberate-directory').mkdir(mode=0o700)
    file = mount / 'deliberate-directory/recorded.bin'
    with file.open('xb') as stream:
        stream.write(b'Pre-existing NTFS metadata preservation control.\n' + bytes(range(256)))
        stream.flush()
        os.fsync(stream.fileno())
    os.chmod(file, 0o640)
    os.chmod(mount / 'deliberate-directory', 0o750)
    os.chmod(mount, 0o755)
    for path in [mount / 'deliberate-directory', mount]:
        descriptor = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(descriptor)
        finally:
            os.close(descriptor)
    expected = snapshot()
    assert expected['metadata']['.']['mode'] == '0o755'
    assert expected['payload_sha256'] == plan['payload_sha256']
    report['recorded_before_first_close'] = expected
    save()
    request('unmount')
    for _ in range(2):
        request('mount')
        actual = snapshot()
        report['snapshots'].append(actual)
        save()
        assert actual == expected, (actual, expected)
        request('unmount')
        assert not os.path.ismount(mount)
    assert sha(original) == report['original_sha256_before']
    report.update(status='passed-existing-metadata-preserved-not-privacy-pass', original_unchanged=True,
                  mount_remaining=False, clone_sha256_after=sha(clone))
    save()
except BaseException as error:
    report.update(status='failed-preserved', error=repr(error), mount_remaining=os.path.ismount(mount))
    save()
    raise
