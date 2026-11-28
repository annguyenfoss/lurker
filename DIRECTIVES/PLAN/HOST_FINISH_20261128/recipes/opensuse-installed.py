#!/usr/bin/env python3
"""Reuse hash-pinned native controllers against the exact installed candidate."""
import hashlib
import json
import os
from pathlib import Path
import runpy
import sys

OLD = Path('/var/lib/lurker-native-fresh-20261127-data/ntfs-root-candidate-1-20261127')
OUT = Path('/var/lib/lurker-native-fresh-20261127-data/host-finish-20261128-opensuse')
MODES = {
    'fresh4': ('runtime-plan-first4.json', 'permission-runtime-v1.py', '15221872dfd18557c728392013e702ed8650b0f1756f88a6fff6215c99f40730'),
    'old-open': ('old-open-plan-v1.json', 'old-open-diagnostic-v1.py', '822a1269ae0792394055c8b0f1724349e705ed44b65e80f8ea7492094b3deab9'),
    'namespace': ('namespace-plan-v1.json', 'namespace-cohort-v1.py', '316502ca0de78ae515d12eb34483dcd01ecc6da348a79c3f5397fe3cb3831a08'),
}


def main():
    assert os.getuid() == os.geteuid() == 1300
    mode = sys.argv[1]
    plan_name, controller_name, expected = MODES[mode]
    controller = OLD / controller_name
    assert hashlib.sha256(controller.read_bytes()).hexdigest() == expected
    plan = json.loads((OLD / plan_name).read_text())
    delivery = json.loads((OUT / 'delivery.json').read_text())
    assert delivery['installed'] and delivery['rpm_verified']
    plan['prefix'] = '/usr/lib/lurker'
    if mode == 'fresh4':
        plan['runtime_root'] = str(OUT / 'installed-fresh4')
        plan['plaintext_parent'] = '/tmp/lurker-opensuse-installed-fresh4-20261128'
    elif mode == 'old-open':
        plan['root'] = str(OUT / 'installed-old-open')
        plan['mountpoint'] = '/tmp/lurker-opensuse-installed-old-open-20261128'
        plan['helper'] = '/usr/lib/lurker/bin/lurker-helper'
    else:
        plan['root'] = str(OUT / 'installed-namespace-ntfs')
        plan['public'] = '/tmp/lurker-opensuse-installed-namespace-20261128'
        plan['new_cipher_parent'] = 'installed-namespace-ciphers-20261128'
    plan['delivery_receipt'] = str(OUT / 'delivery.json')
    plan['harness_commit'] = os.environ['LURKER_TEST_SOURCE_COMMIT']
    path = OUT / ('installed-' + mode + '-plan.json')
    with path.open('x') as stream:
        json.dump(plan, stream, indent=2)
    sys.argv = [str(controller), str(path)]
    runpy.run_path(str(controller), run_name='__main__')


if __name__ == '__main__':
    main()
