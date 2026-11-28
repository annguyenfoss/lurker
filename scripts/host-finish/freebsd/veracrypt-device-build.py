#!/usr/bin/env python3
"""Build the FreeBSD native-device flush adapter using the verified wx cache."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys

assert platform.system() == 'FreeBSD' and os.getuid() == os.geteuid() == 1300
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
assert json.loads((job.parents[1] / 'active-job/owner.json').read_text())['job'] == str(job)
base = Path('/srv/lurker-fresh-20261127')
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--attempt', type=int, default=3)
parser.add_argument('--reuse-prepared-02', action='store_true')
options = parser.parse_args()
assert 1 <= options.attempt <= 99
work = base / f'host-finish-20261128-veracrypt-device-build-{options.attempt:02d}'
image = base / f'host-finish-20261128-veracrypt-device-image-{options.attempt:02d}'
cache = Path('/tmp/lurker-bsd-vc-builder')
assert not work.exists() and not image.exists()
assert shutil.disk_usage('/').free >= 2048 * 1024 * 1024
assert shutil.disk_usage(base).free >= 8 * 1024 * 1024 * 1024
work.mkdir(mode=0o700)
sources = (base / 'host-finish-20261128-veracrypt-device-build-02/sources') if options.reuse_prepared_02 else work / 'sources'
if options.reuse_prepared_02:
    previous = json.loads((sources.parent / 'result.json').read_text())
    assert previous['source_commit'] == 'f90f32c3ce1bbebc40c3fdc1d08f01e8dd9d5310'
    assert previous['status'] == 'preflight' and 'builder_pid' not in previous
    assert not (base / 'host-finish-20261128-veracrypt-device-image-02').exists()
else:
    sources.mkdir(mode=0o700)
report = dict(source_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'], status='preflight',
              work=str(work), image=str(image), existing_cache=str(cache),
              privilege_route='unprivileged native build; no backend installation or storage mutation',
              root_free_before=shutil.disk_usage('/').free, pool_free_before=shutil.disk_usage(base).free)


def save():
    temporary = work / 'result.partial'
    temporary.write_text(json.dumps(report, indent=2) + '\n')
    temporary.replace(work / 'result.json')


save()
spec = importlib.util.spec_from_file_location('bsd_builder', Path.cwd() / 'scripts/build-bsd-backends.py')
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)
# Prepare only the new engine tree on owned buildpool storage. The old cache's
# absolute wx prefix remains intact; its original source/objects are not edited.
archive = cache / ('veracrypt-' + builder.PINS['veracrypt']['revision'] + '.tar.gz')
assert builder.digest(archive) == builder.PINS['veracrypt']['sha256']
if not options.reuse_prepared_02:
    shutil.copyfile(archive, sources / archive.name)
prepared = builder.prepare('veracrypt', sources, offline=True)
alias = cache / prepared.name
if options.reuse_prepared_02:
    assert alias.is_symlink() and alias.resolve() == prepared
else:
    assert not os.path.lexists(alias) and not alias.with_name(alias.name + '.inputs.json').exists()
    shutil.copyfile(sources / (prepared.name + '.inputs.json'), cache / (prepared.name + '.inputs.json'))
    alias.symlink_to(prepared, target_is_directory=True)
assert alias.resolve() == prepared
assert builder.prepare('veracrypt', cache, offline=True) == prepared
wx = builder.prepare('wxwidgets', cache, offline=True)
reused = builder.compatible_wx_build(cache / 'wx-build.json', alias, wx)
assert reused is not None, 'Preserve cache and inspect the native wx identity before building'
report.update(status='building', source_alias=str(alias), actual_source=str(prepared),
              wx_build=str(reused), wx_stamp_sha256=builder.digest(cache / 'wx-build.json'))
argv = ['/usr/local/bin/python3.14', 'scripts/build-bsd-backends.py', '--source-dir', str(cache),
        '--output-dir', str(image), '--jobs', '2', '--offline']
report['argv'] = argv
with (work / 'build.stdout').open('xb') as out, (work / 'build.stderr').open('xb') as err:
    child = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out, stderr=err, start_new_session=True)
    report['builder_pid'] = child.pid
    save()
    try:
        report['build_exit'] = child.wait(timeout=1800)
    except subprocess.TimeoutExpired:
        report.update(status='observation-timeout-retained', no_signals_sent=True)
        save()
        raise SystemExit(1)
if report['build_exit']:
    report['status'] = 'failed-retained'
    save()
    raise SystemExit(1)
manifest = json.loads((image / 'bsd-veracrypt-source.json').read_text())
assert manifest['runtime']['freebsd_device_flush_protocol'] == 1
assert manifest['runtime']['physical_source_protocol'] == 1
assert manifest['patches'][-1]['sha256'] == builder.FREEBSD_MD_PATCH_SHA256
assert builder.digest(image / manifest['binary']) == manifest['binary_sha256']
assert builder.digest(cache / 'wx-build.json') == report['wx_stamp_sha256']
assert 'WX_BUILD_DIR=' + str(reused) in manifest['build_options']
report.update(status='passed', binary_sha256=manifest['binary_sha256'],
              manifest_sha256=builder.digest(image / 'bsd-veracrypt-source.json'),
              patch_sha256=builder.FREEBSD_MD_PATCH_SHA256,
              root_free_after=shutil.disk_usage('/').free, pool_free_after=shutil.disk_usage(base).free)
save()
print(json.dumps(dict(status=report['status'], result=str(work / 'result.json'))))
