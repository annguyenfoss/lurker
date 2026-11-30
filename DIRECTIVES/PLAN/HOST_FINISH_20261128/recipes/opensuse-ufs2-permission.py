#!/usr/bin/env python3
"""Adapt the prepared 128 MiB UFS2 permission sample after the shared remedy."""
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import sys

assert os.uname().nodename == 'opensuse-core-01' and os.getuid() == os.geteuid() == 1300
FAILED_DRIVER = '6ca60980b0963fe6f73b17098ba197f9fd77548e855d53fe571017812c9a0e63'
if len(sys.argv) != 2 or not re.fullmatch(r'[0-9a-f]{64}', sys.argv[1]) or sys.argv[1] == FAILED_DRIVER:
    raise SystemExit('Supply the reviewed remedied driver SHA-256; the failing driver is held')
expected_driver = sys.argv[1]


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


driver = Path('/usr/local/bin/fuse-ufs')
for item in [driver, *driver.parents]:
    info = item.stat()
    assert info.st_uid == 0 and not info.st_mode & 0o022, item
assert sha(driver) == expected_driver
base = Path('/var/lib/lurker-native-fresh-20261127-data')
old = Path(__file__).resolve().parent / 'ufs2-permission-inputs'
source = old / 'controller-v2.py'
original_plan = old / 'plan-ufs2-v2.json'
assert sha(source) == '4a3ca7d825a03ad22db7dda5b8063d41daeb86704d3c1c2f0475cfaa68273076'
assert sha(original_plan) == 'd3bb5577e069ba42677f240d470ac1eee1aa188d5bf2c7249ccda73fb910df9b'
payload = base / 'ntfs-root-candidate-1-20261127/source/scripts/test-filesystem-cli.py'
assert sha(payload) == 'd13107882e5e2a769d1541a44db78215d2920a294590c10322b37b87545fd87f'
root = base / 'host-finish-20261128-opensuse/prepared-ufs2-permission'
public = Path('/tmp/lurker-opensuse-prepared-ufs2-permission-20261128')
assert not root.exists() and not public.exists()
plan = json.loads(original_plan.read_text())
assert plan['retained_fixtures'] == [] and plan['fresh_minimal'] == [
    {'backend': 'luks1', 'filesystem': 'ufs2', 'size_gb': '0.125', 'credential': 'binary-keyfile'}]
delivery = json.loads((root.parent / 'delivery.json').read_text())
assert delivery['installed'] and delivery['rpm_verified']
for name in ['lurker', 'lurker-helper']:
    path = Path('/usr/lib/lurker/bin') / name
    assert sha(path) == delivery['binaries'][name]
    for item in [path, *path.parents]:
        info = item.stat()
        assert info.st_uid == 0 and not info.st_mode & 0o022, item
plan.update(remote_root=str(root), plaintext_parent=str(public), product_source=delivery['source_base'],
            source_overlay_sha256=delivery['overlay_sha256'],
            cli='/usr/lib/lurker/bin/lurker', cli_sha256=delivery['binaries']['lurker'],
            helper='/usr/lib/lurker/bin/lurker-helper', helper_sha256=delivery['binaries']['lurker-helper'],
            expected_driver_sha256=expected_driver, representative_scope=['external UFS2 FUSE'],
            harness_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'])
text = source.read_text()
previous_payload = '/var/lib/lurker-native-fresh-20261127-data/unprivileged-e927e40-20261127/source/scripts/test-filesystem-cli.py'
assert text.count(FAILED_DRIVER) == 1 and text.count(previous_payload) == 1
text = text.replace(FAILED_DRIVER, expected_driver).replace(previous_payload, str(payload))
# Preserve the historical original; measure all four identity fields in this derived run.
assert text.count("'euid':os.geteuid(),") == 2
text = text.replace("'euid':os.geteuid(),", "'euid':os.geteuid(),'gid':os.getgid(),'egid':os.getegid(),")
text = text.replace("assert os.getuid()==os.geteuid()==65534", "assert os.getgid()==os.getegid()==65534;assert os.getuid()==os.geteuid()==65534")
text = text.replace("'actual_uid':os.geteuid(),", "'actual_uid':os.getuid(),'actual_euid':os.geteuid(),'actual_gid':os.getgid(),'actual_egid':os.getegid(),")
root.mkdir(mode=0o700)
public.mkdir(mode=0o711)
public.chmod(0o711)
(public / 'public-traversal-control.txt').write_text('Unrelated uid can reach each test parent.\n')
(public / 'public-traversal-control.txt').chmod(0o644)
adapted = root / 'controller.py'
adapted.write_text(text)
path = root / 'plan.json'
path.write_text(json.dumps(plan, indent=2) + '\n')
(root / 'adaptation.json').write_text(json.dumps({
    'wrapper_sha256': sha(Path(__file__)), 'original_controller_sha256': sha(source),
    'original_plan_sha256': sha(original_plan), 'adapted_controller_sha256': sha(adapted),
    'plan_sha256': sha(path), 'payload_harness_sha256': sha(payload),
    'driver_sha256': expected_driver, 'product': delivery,
    'harness_commit': os.environ['LURKER_TEST_SOURCE_COMMIT'],
}, indent=2) + '\n')
sys.argv = [str(adapted), str(path)]
runpy.run_path(str(adapted), run_name='__main__')
