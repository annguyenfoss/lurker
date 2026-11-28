#!/usr/bin/env python3
"""Relocate two terminal historical run trees after exact copy verification."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--verify-only', action='store_true')
args = parser.parse_args()
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
base = Path('/srv/lurker-fresh-20261127/host-finish-20261128-historical-run-storage')
base.mkdir(mode=0o700, exist_ok=args.verify_only)
receipt = dict(source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'],
               root_free_before=shutil.disk_usage('/').free, trees=[])


def inventory(root):
    result = {}
    for p in (root, *sorted(root.rglob('*'))):
        m = p.lstat()
        entry = dict(mode=m.st_mode, uid=m.st_uid, gid=m.st_gid, mtime_ns=m.st_mtime_ns)
        if stat.S_ISREG(m.st_mode):
            with p.open('rb') as stream:
                entry.update(bytes=m.st_size, sha256=hashlib.file_digest(stream, 'sha256').hexdigest())
        elif stat.S_ISLNK(m.st_mode):
            entry['target'] = os.readlink(p)
        else:
            assert stat.S_ISDIR(m.st_mode)
        result[str(p.relative_to(root))] = entry
    return result


for name in ('20261119T200542Z-3b2501de-freebsd', '20261119T204122Z-30b37113-freebsd'):
    old = Path('/tmp/lurker-matrix-1300/runs-root-preserved-host-finish-20261128') / name
    target = base / name
    if args.verify_only:
        assert old.is_symlink() and old.resolve() == target
        expected = json.loads((base / (name + '-inventory.json')).read_text())
        assert inventory(target) == expected
        assert not old.with_name(old.name + '-verified-before-reclaim').exists()
        receipt['trees'].append(dict(original=str(old), preserved=str(target), entries=len(expected),
                                    content_and_metadata_reverified=True))
        continue
    assert old.is_dir() and not old.is_symlink() and not target.exists()
    status = json.loads((old / 'result.json').read_text())
    assert status['status'] == 'passed' and status['finished'] > status['started']
    processes = subprocess.run(['/bin/ps', 'axo', 'pid,command'], check=True,
                               capture_output=True, timeout=10).stdout.decode()
    assert str(old) not in processes and name not in processes
    before = inventory(old)
    subprocess.run(['/bin/cp', '-a', str(old), str(target)], check=True, timeout=120)
    assert inventory(target) == before == inventory(old)
    (base / (name + '-inventory.json')).write_text(json.dumps(before, indent=2) + '\n')
    backup = old.with_name(old.name + '-verified-before-reclaim')
    assert not backup.exists()
    os.rename(old, backup)
    try:
        os.symlink(target, old, target_is_directory=True)
    except BaseException:
        os.rename(backup, old)
        raise
    assert inventory(old.resolve()) == before == inventory(backup)
    # Only the verified duplicate is reclaimed; the exact tree remains at target.
    shutil.rmtree(backup)
    receipt['trees'].append(dict(original=str(old), preserved=str(target), entries=len(before),
                                result_status=status['status'], result_commit=status['commit'],
                                bytes=sum(x.get('bytes', 0) for x in before.values()),
                                full_content_mode_owner_group_time_links_verified=True))
    (base / 'result.json').write_text(json.dumps(receipt, indent=2) + '\n')
receipt.update(root_free_after=shutil.disk_usage('/').free,
               run_lock_unchanged=str(job.parents[1] / 'active-job'))
# Native ZFS may reclaim blocks after the copy operation's immediate sample.
# Preserve the original 2GiB floor and require a further 256MiB margin.
assert receipt['root_free_after'] >= (2048 + 256) * 1024 * 1024
if not args.verify_only:
    assert receipt['root_free_after'] > receipt['root_free_before']
receipt['status'] = 'passed'
receipt_path = base / ('verification.json' if args.verify_only else 'result.json')
receipt_path.write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps({'status': 'passed', 'receipt': str(receipt_path),
                  'root_free_after': receipt['root_free_after']}))
