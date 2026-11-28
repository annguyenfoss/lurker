#!/usr/bin/env python3
"""Refresh native metadata and refuse candidate freeze if upgrades remain pending."""
import json
import os
from pathlib import Path
import platform
import subprocess

assert platform.system() == 'FreeBSD' and os.getuid() == os.geteuid() == 1300
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
output = Path('/srv/lurker-fresh-20261127/host-finish-20261128-maintenance-01')
output.mkdir(mode=0o700)
report = {'source': os.environ['LURKER_TEST_SOURCE_COMMIT'], 'commands': [],
          'status': 'running', 'policy': 'No upgrade or qualified module/kernel change without reconciling the dry-run plan'}


def run(name, argv):
    p = subprocess.run(argv, capture_output=True, timeout=180, check=False)
    (output / (name + '.stdout')).write_bytes(p.stdout)
    (output / (name + '.stderr')).write_bytes(p.stderr)
    report['commands'].append({'name': name, 'argv': argv, 'exit': p.returncode})
    (output / 'result.json').write_text(json.dumps(report, indent=2) + '\n')
    assert p.returncode == 0, name
    return p.stdout.decode()


try:
    run('versions', ['/bin/freebsd-version', '-kru'])
    run('update', ['sudo', '-n', '/usr/sbin/pkg', 'update'])
    plan = run('upgrade-plan', ['sudo', '-n', '/usr/sbin/pkg', '-o', 'REPO_AUTOUPDATE=false', 'upgrade', '-n'])
    assert 'Your packages are up to date' in plan, 'Pending maintenance plan must be reconciled before candidate freeze'
    report['status'] = 'current-no-upgrades-pending'
finally:
    (output / 'result.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({'status': report['status'], 'result': str(output / 'result.json')}))
