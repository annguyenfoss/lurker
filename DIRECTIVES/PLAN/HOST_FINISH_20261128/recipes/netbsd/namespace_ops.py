"""Assigned NetBSD namespace checks; run only inside a verified product mount.

Retains the reviewed helper's check/remove_unique interface. Extends the unique
owned tree with the rename operations required by netbsd.md section 4. This
module does not create/mount storage, change mount-root permissions or clean up
a failed case. The controller must record its own real worker exit status and
native mount identity before/after each bounded login-user call.
"""
import hashlib
import os
from pathlib import Path
import stat


def digest(path):
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
    try:
        assert stat.S_ISREG(os.fstat(fd).st_mode)
        with os.fdopen(fd, 'rb', closefd=False) as stream:
            return hashlib.file_digest(stream, 'sha256').hexdigest()
    finally:
        os.close(fd)


def syncdir(path):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def caller(target, relative):
    assert os.getuid() == os.geteuid() == 1300
    assert os.getgid() == os.getegid() == 1300
    assert os.getgroups() == [1300]
    assert os.path.ismount(target)
    assert relative.startswith(('.namespace-delete-', '.lurker-delete-'))
    assert '/' not in relative and '\\' not in relative


def check(target, relative, protected):
    target = Path(target)
    caller(target, relative)
    for name, want in protected.items():
        assert digest(target / name) == want, (name, 'protected payload changed')
    assert not os.path.lexists(target / relative), 'deleted namespace reappeared'
    return {'uid': os.getuid(), 'euid': os.geteuid(),
            'gid': os.getgid(), 'egid': os.getegid(), 'groups': os.getgroups(),
            'mountpoint': str(target), 'absent': relative,
            'protected_sha256': protected}


def remove_unique(target, relative, protected):
    target = Path(target)
    check(target, relative, protected)
    parent = target / relative
    left, right = parent / 'left', parent / 'right'
    leaf = left / 'leaf'
    parent.mkdir(mode=0o700)
    left.mkdir(mode=0o700)
    right.mkdir(mode=0o700)
    leaf.mkdir(mode=0o700)
    body = b'Owned namespace rename and removal control.\n'
    expected = hashlib.sha256(body).hexdigest()
    for name in ['unique.bin', 'directory-content.bin']:
        fd = os.open(leaf / name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
        with os.fdopen(fd, 'wb') as stream:
            stream.write(body)
            stream.flush()
            os.fsync(stream.fileno())
    for directory in [leaf, left, right, parent, target]:
        syncdir(directory)
    operations = []

    def rename(old, new, kind, content):
        assert not os.path.lexists(new)
        os.rename(old, new)
        syncdir(old.parent)
        if new.parent != old.parent:
            syncdir(new.parent)
        assert not os.path.lexists(old) and os.path.lexists(new)
        assert digest(content) == expected, 'rename changed owned content'
        operations.append({'operation': kind, 'old': str(old.relative_to(target)),
                           'new': str(new.relative_to(target)),
                           'content_sha256': expected, 'old_absent': True,
                           'parents_synced': True})

    renamed_file = leaf / 'renamed.bin'
    moved_file = right / 'moved-file.bin'
    renamed_leaf = left / 'renamed-leaf'
    moved_leaf = right / 'moved-leaf'
    rename(leaf / 'unique.bin', renamed_file, 'file-rename', renamed_file)
    rename(renamed_file, moved_file, 'cross-parent-file-rename', moved_file)
    rename(leaf, renamed_leaf, 'directory-rename', renamed_leaf / 'directory-content.bin')
    rename(renamed_leaf, moved_leaf, 'cross-parent-directory-rename',
           moved_leaf / 'directory-content.bin')
    for file in [moved_file, moved_leaf / 'directory-content.bin']:
        assert digest(file) == expected
        file.unlink()
        assert not os.path.lexists(file)
        syncdir(file.parent)
        operations.append({'operation': 'unlink', 'path': str(file.relative_to(target)),
                           'absent': True, 'parent_synced': True})
    for directory in [moved_leaf, left, right, parent]:
        directory.rmdir()
        assert not os.path.lexists(directory)
        syncdir(directory.parent)
        operations.append({'operation': 'rmdir',
                           'path': str(directory.relative_to(target)),
                           'absent': True, 'parent_synced': True})
    return {**check(target, relative, protected), 'operations': operations}
