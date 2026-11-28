#!/usr/bin/env python3
"""Native phase-A composition and changed platform regressions; no real storage."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import tempfile

controls = ['platform', 'spawn', 'ipc', 'status', 'public', 'endpoint', 'service', 'terminal', 'native']
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--only', choices=controls)
args = parser.parse_args()
assert platform.system() == 'FreeBSD' and os.getuid() == os.geteuid() == 1300
source = Path.cwd()
output = Path(tempfile.mkdtemp(prefix='guardian-phase-a-', dir='/srv/lurker-fresh-20261127'))
short = Path(tempfile.mkdtemp(prefix='lfg-a-', dir='/tmp'))
report = {'source_commit': os.environ['LURKER_TEST_SOURCE_COMMIT'], 'output': str(output),
          'fixtures': str(short), 'commands': [], 'scope': 'regular files and dummy workers only'}


def run(name, argv):
    log = output / (name + '.log')
    with log.open('xb') as stream:
        p = subprocess.run(list(map(str, argv)), stdout=stream, stderr=subprocess.STDOUT,
                           timeout=90, check=False)
    row = {'name': name, 'argv': list(map(str, argv)), 'exit': p.returncode,
           'log': str(log), 'sha256': hashlib.sha256(log.read_bytes()).hexdigest()}
    report['commands'].append(row)
    (output / 'result.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(row), flush=True)
    return p.returncode == 0


failed = False
for name in [args.only] if args.only else controls:
    binary = output / ('guardian-' + name + '-control')
    unit = source / ('native/freebsd/lkl/tests/guardian-' + name + '-control.c')
    if not run(name + '-compile', ['/usr/bin/cc', '-std=c11', '-O2', '-Wall', '-Wextra',
                                  '-Werror', '-pthread', '-o', binary, unit, '-lmd']):
        failed = True
        continue
    fixture = short / name
    fixture.mkdir(mode=0o700)
    golden = source / 'native/lkl/tests/released-clean-v2.hex'
    args = [] if name == 'platform' else [golden] if name == 'ipc' else [fixture, golden] if name in ['status', 'public'] else [fixture]
    if not run(name + '-run', [binary, *args]):
        failed = True
        # Do not dispatch further cases after a service failure with owned children.
        if name in {'service', 'terminal'}:
            break
report['status'] = 'failed-retained' if failed else 'passed'
(output / 'result.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps({'status': report['status'], 'result': str(output / 'result.json')}))
raise SystemExit(1 if failed else 0)
