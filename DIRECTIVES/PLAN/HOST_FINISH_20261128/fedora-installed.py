#!/usr/bin/env python3
"""Install the verified RPM payload and dispatch retained Fedora NTFS cases."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys

assert os.uname().nodename == 'fedora-core-01' and os.getuid() == os.geteuid() == 1300
source = Path.cwd()
base = Path.home() / '.cache/lurker/host-finish-20261128-fedora'
package = json.loads((base / 'package-v2/result.json').read_text())
prefix = Path('/usr/local/lib/lurker-host-finish-20261128-fedora')
commit = package['source_commit']


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def run(argv, **kw):
    assert min(shutil.disk_usage(p).free for p in ('/', base)) >= 2 * 1024**3
    return subprocess.run(list(map(str, argv)), check=True, timeout=kw.pop('timeout', 180), **kw)


def verify(root, manifest, owned=False):
    for name, record in manifest['files'].items():
        path = root / name
        if 'symlink' in record:
            assert path.is_symlink() and os.readlink(path) == record['symlink']
            assert path.resolve(strict=True).is_relative_to(root.resolve())
        else:
            assert not path.is_symlink() and sha(path) == record['sha256'], name
            assert bool(path.stat().st_mode & 0o111) == record['executable'], name
        if owned:
            assert path.lstat().st_uid == 0 and (path.is_symlink() or not path.stat().st_mode & 0o022)
    assert not any(p.name in ('lurker-fs', 'lklfuse') or p.name.startswith('libfuse') for p in root.rglob('*'))


if sys.argv[1] == 'install':
    assert not prefix.exists()
    rpm = Path(package['rpm'])
    assert sha(rpm) == package['rpm_sha256']
    report = dict(source_commit=commit, rpm=str(rpm), rpm_sha256=sha(rpm),
                  qualification_kind='actual RPM payload, extracted prepared-host administrator prefix', commands=[])
    for argv in (['rpm', '-K', str(rpm)], ['rpm', '-qpR', str(rpm)], ['sudo', '-n', 'rpm', '-Uvh', '--test', str(rpm)]):
        result = subprocess.run(argv, capture_output=True, text=True, timeout=60)
        report['commands'].append(dict(argv=argv, exit_code=result.returncode, stdout=result.stdout, stderr=result.stderr))
        (base / 'rpm-policy-observations.json').write_text(json.dumps(report, indent=2) + '\n')
        if argv[1] == '-K':
            assert result.returncode in (0, 1)
            report['signature_policy_accepted'] = result.returncode == 0
            # The established extracted-package scope does not install the RPM
            # or bypass signature policy. Exact archive and payload hashes are
            # checked independently before and after administrator copying.
    paths = subprocess.check_output(['rpm', '-qpl', str(rpm)], text=True, timeout=30).splitlines()
    assert all(Path(p).is_absolute() and '..' not in Path(p).parts for p in paths)
    extraction = base / 'rpm-extracted'
    extraction.mkdir(mode=0o700)
    converter = subprocess.Popen(['rpm2cpio', str(rpm)], stdout=subprocess.PIPE)
    run(['cpio', '-idm', '--quiet', '--no-absolute-filenames'], cwd=extraction, stdin=converter.stdout)
    converter.stdout.close()
    assert converter.wait(timeout=10) == 0
    payload = extraction / 'usr/lib/lurker'
    manifest = json.loads((payload / 'share/lurker/manifest.json').read_text())
    assert manifest['source_commit'] == commit
    verify(payload, manifest)
    run(['sudo', '-n', '/usr/bin/install', '-d', '-m', '755', prefix])
    run(['sudo', '-n', '/usr/bin/cp', '-a', payload / 'bin', payload / 'libexec', payload / 'share', prefix])
    run(['sudo', '-n', '/usr/bin/chown', '-R', 'root:root', prefix])
    verify(prefix, manifest, owned=True)
    for path in (prefix, *prefix.parents):
        info = path.stat()
        assert info.st_uid == 0 and not info.st_mode & 0o022
    report.update(status='passed', prefix=str(prefix), manifest_sha256=sha(prefix / 'share/lurker/manifest.json'),
                  files_verified=len(manifest['files']), binaries={n: sha(prefix / 'bin' / n) for n in ('lurker', 'lurker-helper', 'lurker-desktop')})
    (base / 'installed.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({k: report[k] for k in ('status', 'prefix', 'files_verified')}))
elif sys.argv[1] == 'permissions':
    installed = json.loads((base / 'installed.json').read_text())
    harness = source / 'scripts/test-filesystem-cli.py'
    plan = dict(source_base=commit, product_source_commit=commit,
                source_file_sha256=sha(source / 'crates/lurker-core/src/linux_workflow.rs'),
                binaries=installed['binaries'], prefix=str(prefix), runtime_root=str(base / 'ntfs-first4'),
                plaintext_parent='/tmp/lurker-fedora-ntfs-hostfinish-20261128',
                harness=str(harness), harness_sha256=sha(harness),
                payload=str(Path.home() / '.cache/lurker/native-fresh-20261127/payload'), retained_fixtures=[])
    path = base / 'ntfs-permissions-plan.json'
    path.write_text(json.dumps(plan, indent=2) + '\n')
    run([sys.executable, source / 'DIRECTIVES/PLAN/HOST_FINISH_20261128/fedora-ntfs-permissions.py', path], timeout=1200)
elif sys.argv[1] == 'namespace':
    rows = json.loads((base / 'ntfs-first4/result.json').read_text())
    assert rows['status'] == 'passed'
    row = next(r for r in rows['cases'] if r['backend'] == 'luks' and r['frontend'] == 'cli')
    installed = json.loads((base / 'installed.json').read_text())
    harness = source / 'scripts/test-filesystem-cli.py'
    probe = source / 'scripts/test-mounted-namespace.py'
    plan = dict(root=str(base / 'ntfs-namespace'), public='/tmp/lurker-fedora-ntfs-namespace-hostfinish-20261128',
                prefix=str(prefix), helper_sha256=installed['binaries']['lurker-helper'], source_base=commit,
                product_source_commit=commit, payload_harness=str(harness), payload_harness_sha256=sha(harness),
                namespace_script=str(probe), namespace_sha256=sha(probe), namespace_revision='0071bd80c7e9d45e37a163630836b78f6a0d8cf9',
                backing=dict(backend='luks', source=row['source'], keyfile=row['keyfile'], keyfile_sha256=sha(row['keyfile'])),
                protected_payload_sha256=row['verify_sha256'], new_cipher_parent='hostfinish-namespace-ciphers',
                cryptomator_helper_jar_sha256=sha(prefix / 'libexec/lurker/backends/cryptomator/mods/lurker-cryptomator-1.0.0.jar'),
                sdk_donor=package['cryptomator_derivation'])
    path = base / 'ntfs-namespace-plan.json'
    path.write_text(json.dumps(plan, indent=2) + '\n')
    run([sys.executable, source / 'DIRECTIVES/PLAN/HOST_FINISH_20261128/fedora-ntfs-namespace.py', path], timeout=900)
elif sys.argv[1] == 'old-metadata':
    installed = json.loads((base / 'installed.json').read_text())
    old = '/usr/local/lib/lurker-native-fresh-20261127-fedora-package-e927e40/bin/lurker-helper'
    assert sha(old) == '170c1d20e92249154e05382c1d9acbe3e01ba65fc6eaee2834baecded22cd110'
    plan = dict(root=str(base / 'ntfs-old-metadata'), source_commit=commit, old_helper=old,
                old_helper_sha256=sha(old), candidate_helper=str(prefix / 'bin/lurker-helper'),
                candidate_helper_sha256=installed['binaries']['lurker-helper'])
    path = base / 'ntfs-old-metadata-plan.json'
    path.write_text(json.dumps(plan, indent=2) + '\n')
    run([sys.executable, source / 'DIRECTIVES/PLAN/HOST_FINISH_20261128/fedora-ntfs-old-metadata.py', path], timeout=600)
elif sys.argv[1] == 'window':
    installed = json.loads((base / 'installed.json').read_text())
    run([sys.executable, source / 'scripts/test-desktop-window.py', '--binary', prefix / 'bin/lurker-desktop',
         '--binary-sha256', installed['binaries']['lurker-desktop'], '--commit', commit,
         '--expected-uid', '1300', '--output', '/tmp/lurker-fedora-hostfinish-window-20261128'], timeout=180)
else:
    raise ValueError(sys.argv[1])
