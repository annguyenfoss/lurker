#!/usr/bin/env python3
"""Audit the assigned receipts against the actual installed files and resources."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

assert os.uname().nodename == 'fedora-core-01' and os.getuid() == os.geteuid() == 1300
base = Path.home() / '.cache/lurker/host-finish-20261128-fedora'


def load(name):
    return json.loads((base / name).read_text())


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def command(args, expected=(0,)):
    result = subprocess.run(args, capture_output=True, text=True, timeout=30)
    assert result.returncode in expected, (args, result.stderr)
    return dict(argv=args, exit_code=result.returncode, stdout=result.stdout, stderr=result.stderr)


installed = load('installed.json')
prefix = Path(installed['prefix'])
manifest = json.loads((prefix / 'share/lurker/manifest.json').read_text())
assert manifest['source_commit'] == installed['source_commit']
assert sha(installed['rpm']) == installed['rpm_sha256']
assert sha(prefix / 'share/lurker/manifest.json') == installed['manifest_sha256']
for name, record in manifest['files'].items():
    path = prefix / name
    if 'symlink' in record:
        assert path.is_symlink() and os.readlink(path) == record['symlink']
        assert path.resolve(strict=True).is_relative_to(prefix.resolve())
    else:
        assert not path.is_symlink() and sha(path) == record['sha256'], name
        assert not path.stat().st_mode & 0o022 and bool(path.stat().st_mode & 0o111) == record['executable']
    assert path.lstat().st_uid == 0
assert not any(p.name in ('lurker-fs', 'lklfuse') or p.name.startswith('libfuse') for p in prefix.rglob('*'))
privacy = load('ntfs-first4/result.json')
assert privacy['status'] == 'passed' and len(privacy['cases']) == 4
denials = 0
for row in privacy['cases']:
    assert row['status'] == 'passed' and not row['mount_remaining'] and len(row['privacy_phases']) == 3
    for phase in row['privacy_phases']:
        proof = phase['native_identity']
        assert (proof['root_uid'], proof['root_gid'], proof['root_mode']) == (1300, 1300, '0o700')
        foreign = phase['foreign']
        assert foreign['actual_uid'] == foreign['effective_uid'] == 65534
        assert int(foreign['cap_effective'].split()[1], 16) == 0
        assert foreign['public_control_read'] and all(p['traversed'] for p in foreign['ancestors'])
        assert len(foreign['operations']) == 4 and all(p['result'] == 'denied' for p in foreign['operations'])
        denials += 4
old = load('ntfs-old-metadata/result.json')
assert old['status'] == 'passed-preservation-only' and not old['privacy_pass'] and len(old['opens']) == 2
assert old['opens'][0] == old['opens'][1] == old['before']
assert old['before']['.']['mode'] == '0o751'
namespaces = {}
for fs in ('ntfs', 'ufs2'):
    ns = load(fs + '-namespace/result.json')
    assert ns['status'] == 'passed' and len(ns['cases']) == 4
    for row in ns['cases']:
        receipt = row['namespace']
        assert row['status'] == 'passed' and not row['mount_remaining']
        assert len(receipt['actions']) == 11 and receipt['worker_exited_zero']
        assert receipt['status'] == 'passed' and receipt['protected_unchanged']
        assert not receipt['test_directory_remaining'] and not receipt.get('worker_remaining')
        assert row['namespace_absent_after_reopen']
    layered = load(fs + '-namespace-layered-reopen/result.json')
    assert layered['status'] == 'passed' and layered['normal_closes'] and len(layered['cases']) == 3
    assert layered['backing']['namespace_absent'] and all(c['namespace_absent'] for c in layered['cases'])
    namespaces[fs] = dict(scopes=4, actions=44, protected_unchanged=True, both_layers_reopened=True)
products = load('ufs2-products/result.json')
assert products['status'] == 'passed' and len(products['cases']) == 3
driver = load('ufs2-install.json')
assert sha('/usr/local/bin/fuse-ufs') == driver['sha256']
for row in products['cases']:
    assert row['status'] == 'passed' and not row['mount_remaining']
    assert len(row['verify_sha256']) == 5
    assert all(c['exit_code'] == 0 and not c['timed_out'] for c in row['cases'])
    for phase in ('write', 'append', 'verify'):
        assert row[phase + '_ufs2_proof']['sha256'] == driver['sha256']
native = load('ufs2-candidate-repro/result.json')
assert native['status'] == 'passed-no-failure-reproduced' and len(native['cases']) == 2
assert all(c['probe_exit'] == c['daemon_exit'] == 0 and not c['mount_remaining'] for c in native['cases'])
assert len(native['cases'][1]['prefill_sha256']) == 128
counts = re.findall(r'test result: ok\. (\d+) passed; (\d+) failed; (\d+) ignored', (base / 'ufs2-candidate/tests.log').read_text())
assert counts == [('28', '0', '0')]
mounts = Path('/proc/self/mountinfo').read_text().splitlines()
assert not any(' - fuse.' in line or ' - ntfs3 ' in line or '/dev/mapper/lurker_' in line for line in mounts)
loops = command(['sudo', '-n', '/usr/sbin/losetup', '-J', '-O', 'NAME,BACK-FILE'])
assert json.loads(loops['stdout'])['loopdevices'] == []
maps = command(['sudo', '-n', '/usr/sbin/dmsetup', 'ls'])
assert not maps['stdout'].strip() or maps['stdout'].strip() == 'No devices found'
processes = command(['sudo', '-n', '/usr/bin/pgrep', '-a', '-x', 'fuse-ufs|gocryptfs|cryfs|java|lurker|lurker-helper|lurker-desktop'], (1,))
original = '/home/adjutant/.cache/lurker/native-fresh-20261127/ufs2-container6-678/backing-ufs2-dt7rg9ve/backing.img'
custody = command(['sudo', '-n', '/usr/bin/sha256sum', original])
assert custody['stdout'].split()[0] == 'b260bb141c8e7438e868d6c82c56bff5311dcb8ebb4f4f41e73c18c423f7bfde'
integrity = command(['rpm', '-V', 'cryptsetup', 'fuse3-libs', 'ntfs-3g'])
old_prefixes = {}
for revision, digest in [('67894f6', '4be8699d321f4e4babbe40d290d5395700aaffd19fd09733de8dfa17e16c95a5'), ('e927e40', '6266f390a8ccab9b3f44ff2555e8a05f71a0e49e9399e8facc3f26c81970c594')]:
    path = Path('/usr/local/lib/lurker-native-fresh-20261127-fedora-package-' + revision) / 'bin/lurker'
    assert sha(path) == digest
    old_prefixes[str(path)] = digest
result = dict(status='passed', product_source=installed['source_commit'],
              harness_source=os.environ['LURKER_TEST_SOURCE_COMMIT'],
              rpm_sha256=installed['rpm_sha256'], package_files_verified=len(manifest['files']),
              binaries=installed['binaries'], driver=driver, privacy_denials=denials,
              old_metadata_preserved=True, namespaces=namespaces, ufs2_native_products=3,
              ufs2_driver_unit_tests=dict(passed=28, failed=0, ignored=0),
              loops=loops, maps=maps, processes=processes, original_failed_custody=custody,
              prerequisite_rpm_integrity=integrity, old_prefixes=old_prefixes,
              boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip(),
              kernel=os.uname().release, mounts=mounts,
              free_bytes={p: shutil.disk_usage(p).free for p in ('/', '/tmp', str(base), str(Path.home() / '.cargo'))},
              live_jobs='This audit runner only; verify runner lock removal after terminal collection',
              retained='Closed test images, generated test factors, failed originals, source/build caches and receipts; no new hook/authorization')
(base / 'final-audit.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({k: result[k] for k in ('status', 'package_files_verified', 'privacy_denials', 'namespaces')}))
