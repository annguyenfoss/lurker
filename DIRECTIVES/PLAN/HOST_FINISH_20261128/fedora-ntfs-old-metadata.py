#!/usr/bin/env python3
"""Separate old-root preservation control; intentionally not a privacy pass."""
import hashlib
import json
import os
from pathlib import Path
import secrets
import stat
import subprocess
import sys
import time
import traceback

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == 'fedora-core-01'
plan = json.loads(Path(sys.argv[1]).read_text())
root = Path(plan['root'])
root.mkdir(mode=0o700)
mount = root / 'mount'
mount.mkdir(mode=0o700)
key = root / 'key.bin'
key.write_bytes(b'\0\xff\n\r' + secrets.token_bytes(252))
key.chmod(0o600)
image = root / 'old-created.img'
result = dict(status='running', privacy_pass=False, source_commit=plan['source_commit'],
              old_helper=plan['old_helper'], candidate_helper=plan['candidate_helper'],
              operations=[], opens=[])


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def save():
    temp = root / 'result.tmp'
    temp.write_text(json.dumps(result, indent=2) + '\n')
    temp.replace(root / 'result.json')


def request(helper, action):
    body = dict(action=action, volume_type='luks' if action == 'create' else 'auto',
                privilege_mode='privileged')
    if action in ('create', 'mount'):
        body.update(keyfile=str(key), passphrase=None)
    if action == 'create':
        body.update(target=str(image), source_kind='file', size_gb='0.125', force=False,
                    cipher='aes', filesystem='ntfs')
    elif action == 'mount':
        body.update(source=str(image), mountpoint=str(mount), tag=None)
    else:
        body.update(target=str(mount), tag=None)
    out = root / (str(len(result['operations'])) + '-' + action + '.stdout')
    err = out.with_suffix('.stderr')
    row = dict(helper=helper, helper_sha256=sha(helper), action=action, stdout=str(out), stderr=str(err))
    result['operations'].append(row)
    save()
    with out.open('wb') as a, err.open('wb') as b:
        process = subprocess.Popen([helper, 'run'], stdin=subprocess.PIPE, stdout=a, stderr=b)
        row['pid'] = process.pid
        process.stdin.write(json.dumps(body).encode())
        process.stdin.close()
        deadline = time.monotonic() + 180
        while process.poll() is None:
            if time.monotonic() > deadline:
                row['unknown_worker'] = True
                save()
                raise RuntimeError('Unknown helper state; preserve fixture and worker')
            time.sleep(.1)
    row.update(exit_code=process.returncode, response=json.loads(out.read_bytes()))
    save()
    assert process.returncode == 0 and row['response']['ok'], row


def inspect():
    assert os.path.ismount(mount)
    rows = {}
    for name in ('.', 'recorded-directory', 'recorded-directory/data.bin'):
        path = mount / name
        info = path.stat()
        rows[name] = dict(uid=info.st_uid, gid=info.st_gid, mode=oct(stat.S_IMODE(info.st_mode)),
                          inode=info.st_ino, sha256=sha(path) if path.is_file() else None)
    return rows


try:
    assert sha(plan['old_helper']) == plan['old_helper_sha256']
    assert sha(plan['candidate_helper']) == plan['candidate_helper_sha256']
    request(plan['old_helper'], 'create')
    request(plan['old_helper'], 'mount')
    # Deliberate old-fixture metadata set as its owner, without elevated chmod.
    os.chmod(mount, 0o751)
    directory = mount / 'recorded-directory'
    directory.mkdir(mode=0o750)
    directory.chmod(0o750)
    path = directory / 'data.bin'
    with path.open('xb') as stream:
        stream.write(b'Pre-existing NTFS metadata must survive ordinary open.\n' + bytes(range(256)))
        stream.flush()
        os.fsync(stream.fileno())
    path.chmod(0o640)
    for p in (directory, mount):
        fd = os.open(p, os.O_RDONLY | os.O_DIRECTORY)
        os.fsync(fd)
        os.close(fd)
    result['before'] = inspect()
    save()
    request(plan['old_helper'], 'unmount')
    assert not os.path.ismount(mount)
    for _ in range(2):
        request(plan['candidate_helper'], 'mount')
        result['opens'].append(inspect())
        save()
        assert result['opens'][-1] == result['before']
        request(plan['candidate_helper'], 'unmount')
        assert not os.path.ismount(mount)
    result.update(status='passed-preservation-only', mount_remaining=False)
    save()
except BaseException:
    result.update(status='failed-preserved', traceback=traceback.format_exc(),
                  mount_remaining=os.path.ismount(mount))
    save()
    raise
