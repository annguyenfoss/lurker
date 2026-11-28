#!/usr/bin/env python3
"""Preserve the assigned failed GELI/ext4 provider without opening or repairing it."""
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess

assert platform.system() == 'FreeBSD' and os.getuid() == os.geteuid() == 1300
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
output = Path('/srv/lurker-fresh-20261127/host-finish-20261128-ext4-preserved')
output.mkdir(mode=0o700)
assert shutil.disk_usage(output).free > 3 * 1024**3
report = {'source_commit': os.environ['LURKER_TEST_SOURCE_COMMIT'],
          'provider': '/dev/vtbd3p1', 'status': 'preflight',
          'scope': '384 MiB encrypted failed provider copy only; no attach/mount/repair'}


def run(name, argv):
    result = subprocess.run(argv, capture_output=True, timeout=90, check=True)
    (output / (name + '.stdout')).write_bytes(result.stdout)
    (output / (name + '.stderr')).write_bytes(result.stderr)
    return result.stdout.decode()


try:
    report['boot'] = run('boot', ['/sbin/sysctl', '-n', 'kern.boottime']).strip()
    geom = run('disk', ['sudo', '-n', '/sbin/geom', 'disk', 'list', 'vtbd3'])
    assert 'ident: lurker-fb-final-data' in geom and 'Mediasize: 8589934592' in geom
    assert 'Mode: r0w0e0' in geom
    parts = run('partitions', ['sudo', '-n', '/sbin/gpart', 'show', '-p', 'vtbd3'])
    assert any(row.split()[:3] == ['2048', '786432', 'vtbd3p1'] for row in parts.splitlines())
    assert not run('md-before', ['sudo', '-n', '/sbin/mdconfig', '-l']).strip()
    mounts = run('mounts-before', ['/sbin/mount', '-p'])
    assert 'vtbd3p1' not in mounts
    before = run('original-before', ['sudo', '-n', '/sbin/sha256', '-q', '/dev/vtbd3p1']).strip()
    image = output / 'failed-geli-ext4-original.img'
    with image.open('xb') as stream, (output / 'copy.stderr').open('xb') as err:
        subprocess.run(['sudo', '-n', '/bin/dd', 'if=/dev/vtbd3p1', 'bs=1m'],
                       stdout=stream, stderr=err, timeout=90, check=True)
        stream.flush()
        os.fsync(stream.fileno())
    assert image.stat().st_size == 384 * 1024**2
    with image.open('rb') as stream:
        copied = hashlib.file_digest(stream, 'sha256').hexdigest()
    after = run('original-after', ['sudo', '-n', '/sbin/sha256', '-q', '/dev/vtbd3p1']).strip()
    assert before == after == copied
    image.chmod(0o400)
    report.update(status='preserved', bytes=image.stat().st_size, sha256=copied,
                  original_unchanged=True, image=str(image), mode='0400',
                  next_action='Diagnose a separate working copy using native controls; no writable-reopen pass yet')
finally:
    (output / 'result.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({'status': report['status'], 'result': str(output / 'result.json')}))
