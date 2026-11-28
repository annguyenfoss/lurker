#!/usr/bin/env python3
"""Bind Ubuntu installed acceptance plans to the one verified product candidate."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import shutil
import sys

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == 'ubuntu-core-01'
PRODUCT = '33b45aa2f7967027f245da9bbeb7e2b74498c06a'
SOURCE = Path.cwd()
HERE = SOURCE / 'scripts/host-finish-20261128/ubuntu'
WORK = Path.home() / '.cache/lurker/native-fresh-20261127-ubuntu/e927-build-storage'
OUT = WORK / 'host-finish-20261128' / PRODUCT
candidate = json.loads((OUT / 'candidate.json').read_text())
assert candidate['status'] == 'passed' and candidate['source_commit'] == PRODUCT
VALIDATION = OUT / 'validation'
VALIDATION.mkdir(mode=0o700, exist_ok=True)
PREFIX = Path('/usr/lib/lurker')
PUBLIC = Path('/tmp/lurker-ubuntu-host-finish-20261128')
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
for key in ['LD_PRELOAD', 'LD_LIBRARY_PATH', 'LURKER_HELPER', 'LURKER_BACKEND_DIR',
            'LURKER_USERSPACE_DIR', 'LURKER_FILESYSTEM_HELPER', 'JAVA_TOOL_OPTIONS',
            'JDK_JAVA_OPTIONS', '_JAVA_OPTIONS', 'CLASSPATH']:
    ENV.pop(key, None)


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def run(script, plan):
    path = VALIDATION / (script + '-plan.json')
    path.write_text(json.dumps(plan, indent=2) + '\n')
    subprocess.run([sys.executable, str(HERE / (script + '.py')), str(path)],
                   env=ENV, check=True, timeout=1800)


mode = sys.argv[1]
if mode == 'install':
    subprocess.run([sys.executable, str(HERE / 'install.py'), PRODUCT], env=ENV, check=True, timeout=600)
else:
    installed = json.loads((PREFIX / 'share/lurker/manifest.json').read_text())
    assert installed['source_commit'] == PRODUCT
    assert all(sha(PREFIX / 'bin' / name) == value for name, value in candidate['binaries'].items())
    harness = SOURCE / 'scripts/test-filesystem-cli.py'
    payload = WORK.parent / 'fixture-storage/payload'
    common = {'source_commit': PRODUCT, 'harness_commit': os.environ['LURKER_TEST_SOURCE_COMMIT'],
              'prefix': str(PREFIX), 'payload': str(payload)}
    if mode == 'permissions':
        PUBLIC.mkdir(mode=0o711)
        PUBLIC.chmod(0o711)
        run('permissions', dict(common, runtime_root=str(VALIDATION / 'first-four'),
            plaintext_parent=str(PUBLIC / 'permissions'), binaries=candidate['binaries'],
            source_file_sha256=sha(SOURCE / 'crates/lurker-core/src/linux_workflow.rs'),
            harness=str(harness), harness_sha256=sha(harness), retained_fixtures=[]))
    elif mode in ['old-metadata', 'namespace']:
        first = json.loads((VALIDATION / 'first-four/result.json').read_text())
        assert first['status'] == 'passed'
        cases = {row['name']: row for row in first['cases']}
        if mode == 'old-metadata':
            row = cases['luks1-ntfs-cli']
            run('old-metadata', dict(common, root=str(VALIDATION / 'old-metadata'),
                mountpoint=str(PUBLIC / 'old-metadata'), original=row['source'], keyfile=row['keyfile'],
                payload_sha256=row['verify_sha256']))
        else:
            row = cases['veracrypt-ntfs-cli']
            probe = SOURCE / 'scripts/test-mounted-namespace.py'
            assert sha(probe) == '9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6'
            run('namespace', dict(common, root=str(VALIDATION / 'namespace'), public=str(PUBLIC / 'namespace'),
                helper_sha256=candidate['binaries']['lurker-helper'], payload_harness=str(harness),
                payload_harness_sha256=sha(harness), namespace_script=str(probe), namespace_sha256=sha(probe),
                namespace_revision='0071bd80c7e9d45e37a163630836b78f6a0d8cf9',
                backing={key: row[key] for key in ['backend', 'source', 'keyfile', 'keyfile_sha256']},
                protected_payload_sha256=row['verify_sha256'], new_cipher_parent='host-finish-namespace-ciphers',
                cryptomator_helper_jar_sha256='216831ca8a3b8abadf2d5118056768423e20779ea3e788c9c68e3698dde2d65f',
                sdk_donor={key: candidate[key] for key in ['cryptomator_donor_commit', 'cryptomator_donor_archive_sha256']}))
    elif mode == 'desktop':
        subprocess.run([sys.executable, str(SOURCE / 'scripts/test-desktop-window.py'),
            '--binary', '/usr/bin/lurker-desktop', '--binary-sha256', candidate['binaries']['lurker-desktop'],
            '--commit', PRODUCT, '--expected-uid', '1300', '--output', str(PUBLIC / 'desktop')],
            env=ENV, check=True, timeout=120)
        shutil.copytree(PUBLIC / 'desktop', VALIDATION / 'desktop')
    else:
        raise ValueError(mode)
