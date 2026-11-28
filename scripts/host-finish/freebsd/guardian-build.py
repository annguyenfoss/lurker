#!/usr/bin/env python3
"""Build one userspace guardian image with the audited unchanged Ports kernel."""
import argparse
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys

assert platform.system() == 'FreeBSD' and os.getuid() == os.geteuid() == 1300
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--attempt', type=int, default=4)
args = parser.parse_args()
assert 1 <= args.attempt <= 99
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
base = Path('/srv/lurker-fresh-20261127')
work = base / f'host-finish-20261128-guardian-build-{args.attempt:02d}'
output = base / f'host-finish-20261128-guardian-image-{args.attempt:02d}'
kernel = base / 'host-lkl-kernel-v6-audited'
assert not work.exists() and not output.exists()
assert shutil.disk_usage('/').free >= 2048 * 1024 * 1024
assert shutil.disk_usage(base).free >= 8192 * 1024 * 1024
work.mkdir(mode=0o700)
(work / 'downloads').mkdir(mode=0o700)
for original in (base / 'host-lkl-final-build/downloads').iterdir():
    if original.is_file() and not original.is_symlink():
        shutil.copyfile(original, work / 'downloads' / original.name)
report = dict(source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'], work=str(work),
              output=str(output), kernel_cache=str(kernel), status='running',
              qualification='Userspace guardian build only; root/provider runtime and product admission require separate evidence',
              root_free_before=shutil.disk_usage('/').free,
              pool_free_before=shutil.disk_usage(base).free)
argv = ['/usr/local/bin/python3.14', 'scripts/build-freebsd-lkl.py', '--guardian',
        '--work-dir', str(work), '--output', str(output), '--kernel-cache', str(kernel)]
report['argv'] = argv
with (work / 'controller.stdout').open('xb') as out, (work / 'controller.stderr').open('xb') as err:
    child = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out, stderr=err, start_new_session=True)
    report['pid'] = child.pid
    (work / 'result.json').write_text(json.dumps(report, indent=2) + '\n')
    try:
        code = child.wait(timeout=1500)
        report.update(status='passed' if code == 0 else 'failed-retained', exit=code)
    except subprocess.TimeoutExpired:
        code = 1
        report.update(status='observation-timeout-retained', no_signals_sent=True)
if code == 0:
    manifest = json.loads((output / 'host-tool.json').read_text())
    assert manifest['guardian_protocol'] == 'freebsd-lkl-guardian-4'
    assert manifest['common_guardian_version'] == 2
    assert manifest['kernel_reuse']['configuration_sha256'] == '2251866a011d7ad4ed9924e2fba26d0bc8f090766e24e14742faccff555fea0f'
    report.update(binary_sha256=manifest['binary_sha256'], kernel_reuse=manifest['kernel_reuse'],
                  guardian_inputs=manifest['guardian_inputs'], host_fuse=manifest['host_fuse'])
report.update(root_free_after=shutil.disk_usage('/').free, pool_free_after=shutil.disk_usage(base).free)
(work / 'result.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps({'status': report['status'], 'result': str(work / 'result.json')}))
raise SystemExit(code)
