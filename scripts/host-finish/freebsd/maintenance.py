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
output = Path('/srv/lurker-fresh-20261127/host-finish-20261128-maintenance-02')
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


changed_lock = False
try:
    run('versions', ['/bin/freebsd-version', '-kru'])
    run('update', ['sudo', '-n', '/usr/sbin/pkg', 'update'])
    installed = run('installed-lurker', ['/usr/sbin/pkg', 'query', '%n %v %o %k %c', 'lurker']).strip()
    repository = run('repository-lurker', ['/usr/sbin/pkg', 'rquery', '%n %v %o %c', 'lurker']).strip()
    assert installed.startswith('lurker 0.1.0 security/lurker '), 'Unexpected installed package identity'
    assert 'mail/lurker Mailing list archiver' in repository, 'Review changed repository collision'
    report['local_package_collision'] = {'installed': installed, 'repository': repository}
    previously_locked = installed.split()[3] == '1'
    if not previously_locked:
        run('temporary-local-package-lock', ['sudo', '-n', '/usr/sbin/pkg', 'lock', '-y', 'lurker'])
        changed_lock = True
    plan = run('upgrade-plan', ['sudo', '-n', '/usr/sbin/pkg', '-o', 'REPO_AUTOUPDATE=false', 'upgrade', '-n'])
    assert 'Your packages are up to date' in plan, 'Pending maintenance plan must be reconciled before candidate freeze'
    report['status'] = 'current-no-dependency-upgrades; local-product-collision-excluded'
except BaseException as error:
    report.update(status='failed-retained', error=repr(error))
    raise
finally:
    if changed_lock:
        run('restore-local-package-unlocked', ['sudo', '-n', '/usr/sbin/pkg', 'unlock', '-y', 'lurker'])
    (output / 'result.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({'status': report['status'], 'result': str(output / 'result.json')}))
