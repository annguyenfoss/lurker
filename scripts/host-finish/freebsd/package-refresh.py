#!/usr/bin/env python3
"""Refresh only the shutdown guide in the qualified FreeBSD package."""
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tarfile

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from unix_package import STAGE, unpack_archive

assert platform.system() == 'FreeBSD' and os.getuid() == os.geteuid() == 1300
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
base = Path('/srv/lurker-fresh-20261127')
previous = json.loads((base / 'host-finish-20261128-canonical-package-02/result.json').read_text())
assert previous['status'] == 'passed'
assert previous['native_package']['package_sha256'] == '661d30f5b82d1046b66116144ebca6cd176068c01645326120fd7dee96843103'
assert previous['stage']['archive_sha256'] == 'c9c43a8fdfff894e6a84e93165704092e91f310159061b92f636b84ce6617ebb'
output = base / 'host-finish-20261128-canonical-package-03'
output.mkdir(mode=0o700)
report = dict(harness_source=os.environ['LURKER_TEST_SOURCE_COMMIT'],
              product_source=previous['product_source'], products=previous['products'],
              status='preflight', output=str(output))


def save():
    temporary = output / 'result.partial'
    temporary.write_text(json.dumps(report, indent=2) + '\n')
    temporary.replace(output / 'result.json')


save()
assert shutil.disk_usage('/').free >= 2048 * 1024**2
assert shutil.disk_usage(base).free >= 1024 * 1024**2
source = STAGE.Source(Path.cwd(), report['harness_source'], job / 'source-manifest.json')
prefix, manifest = unpack_archive(Path(previous['stage']['archive']),
                                 previous['stage']['archive_sha256'], report['product_source'], output)
before = manifest['files'].copy()
name = 'share/lurker/host-setup/freebsd/README.md'
guide = source.read('native/freebsd/README.md')
assert b'rcshutdown_timeout=251' in guide and b'111 seconds' in guide
(prefix / name).write_bytes(guide)
manifest['files'] = STAGE.file_manifest(prefix, exclude=('share/lurker/manifest.json',))
assert set(manifest['files']) == set(before)
changed = [path for path in before if before[path] != manifest['files'][path]]
assert changed == [name], changed
manifest['documentation_update'] = dict(source_commit=report['harness_source'],
    source_path='native/freebsd/README.md', installed_path=name,
    sha256=hashlib.sha256(guide).hexdigest(),
    previous_archive_sha256=previous['stage']['archive_sha256'])
(prefix / 'share/lurker/manifest.json').write_text(json.dumps(manifest, indent=2, sort_keys=True) + '\n')
archive = output / 'package.tar.gz'


def archive_filter(info):
    info.uid = info.gid = 0
    info.uname = info.gname = ''
    if info.isdir():
        info.mode = 0o755
    return info


with tarfile.open(archive, 'w:gz', dereference=False) as bundle:
    for child in sorted(prefix.iterdir()):
        bundle.add(child, arcname='lurker/' + child.name, filter=archive_filter)
report.update(status='packaging', changed_payload=changed,
              unchanged_payload_entries=len(before) - len(changed),
              documentation_update=manifest['documentation_update'])
report['stage'] = dict(archive=str(archive), archive_sha256=STAGE.digest(archive))
save()
argv = [sys.executable, 'scripts/build-bsd-package.py', '--archive', str(archive),
        '--sha256', report['stage']['archive_sha256'], '--commit', report['product_source'],
        '--version', '0.1.0', '--output', str(output / 'lurker-0.1.0.pkg')]
result = subprocess.run(argv, capture_output=True, timeout=300)
(output / 'native-package.stdout').write_bytes(result.stdout)
(output / 'native-package.stderr').write_bytes(result.stderr)
result.check_returncode()
report.update(status='passed', native_package=json.loads(result.stdout),
              root_free_after=shutil.disk_usage('/').free, pool_free_after=shutil.disk_usage(base).free)
save()
print(json.dumps(dict(status='passed', result=str(output / 'result.json'))))
