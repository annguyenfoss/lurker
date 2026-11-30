#!/usr/bin/env python3
"""Requalify the three native methods and four retained UFS2 namespace scopes."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import traceback

assert os.uname().nodename == 'fedora-core-01' and os.getuid() == os.geteuid() == 1300
source = Path.cwd()
base = Path.home() / '.cache/lurker/host-finish-20261128-fedora'
root = base / 'ufs2-products'
root.mkdir(mode=0o700)
installed = json.loads((base / 'installed.json').read_text())
prefix = Path(installed['prefix'])
driver = json.loads((base / 'ufs2-install.json').read_text())
result = dict(status='running', product_source=installed['source_commit'],
              harness_source=os.environ['LURKER_TEST_SOURCE_COMMIT'], driver=driver, cases=[])


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def save():
    temp = root / 'result.tmp'
    temp.write_text(json.dumps(result, indent=2) + '\n')
    temp.replace(root / 'result.json')


def command(args, label):
    with (root / (label + '.stdout')).open('wb') as out, (root / (label + '.stderr')).open('wb') as err:
        process = subprocess.run(list(map(str, args)), stdout=out, stderr=err, timeout=1200)
    assert process.returncode == 0, label


try:
    assert sha('/usr/local/bin/fuse-ufs') == driver['sha256']
    for backend in ('luks', 'luks1', 'veracrypt'):
        case = root / backend
        case.mkdir(mode=0o700)
        command([sys.executable, source / 'DIRECTIVES/PLAN/HOST_FINISH_20261128/fedora-ufs2-payload.py',
                 '--binary', prefix / 'bin/lurker', '--backend', backend, '--filesystem', 'ufs2',
                 '--cipher', 'aes', '--credential', 'keyfile', '--auto-detect', '--root', case,
                 '--payload-dir', Path.home() / '.cache/lurker/native-fresh-20261127/payload',
                 '--size-gb', '0.25', '--commit', installed['source_commit']], backend)
        summary = json.loads((root / (backend + '.stdout')).read_text().splitlines()[-1])
        row = json.loads(Path(summary['receipt']).read_text())
        assert row['status'] == 'passed' and not row['mount_remaining']
        assert all(c['exit_code'] == 0 and not c['timed_out'] for c in row['cases'])
        result['cases'].append(row)
        save()
    row = next(r for r in result['cases'] if r['backend'] == 'veracrypt')
    plan = json.loads((base / 'ntfs-namespace-plan.json').read_text())
    plan.update(root=str(base / 'ufs2-namespace'), public='/tmp/lurker-fedora-ufs2-namespace-hostfinish-20261128',
                backing_filesystem='fuse.ufs', filesystem='ufs2', full_payload=True, ufs2_driver_sha256=driver['sha256'],
                payload=str(Path.home() / '.cache/lurker/native-fresh-20261127/payload'),
                backing=dict(backend='veracrypt', source=row['source'], keyfile=row['keyfile'], keyfile_sha256=sha(row['keyfile'])),
                protected_payload_sha256=row['verify_sha256'], new_cipher_parent='ufs2-hostfinish-namespace-ciphers')
    path = base / 'ufs2-namespace-plan.json'
    path.write_text(json.dumps(plan, indent=2) + '\n')
    command([sys.executable, source / 'DIRECTIVES/PLAN/HOST_FINISH_20261128/fedora-ntfs-namespace.py', path], 'namespace')
    result.update(status='passed', namespace_receipt=str(base / 'ufs2-namespace/result.json'))
    save()
except BaseException:
    result.update(status='failed-preserved', traceback=traceback.format_exc())
    save()
    raise
