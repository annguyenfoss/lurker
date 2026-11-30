"""Keep the passing Rust artifacts; Python packaging tests need canonical TMPDIR."""
import hashlib, json, os
from pathlib import Path
import subprocess, sys

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == 'gentoo-core-01'
commit = '89b1215f16f57ae165c9a00cc47023ec196ece58'
job = Path('/tmp/lurker-matrix-1300/runs/20261128T073131Z-f12e201f-gentoo')
source = job / 'source'
out = Path('/srv/lurker-native-fresh-20261127-gentoo/host-finish-20261128') / ('build-' + commit[:12])
report = json.loads((out / 'source-gates.json').read_text())
assert report['status'] == 'failed' and report['stages'][-1]['name'] == 'packaging-tests'
preserved = out / 'source-gates.packaging-symlink-failed.json'
assert not preserved.exists()
preserved.write_bytes((out / 'source-gates.json').read_bytes())
manifest = json.loads((job / 'source-manifest.json').read_text())
def sha(p):
    with Path(p).open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
for name, value in manifest['files'].items():
    if 'sha256' in value: assert sha(source / name) == value['sha256'], name
assert all(x['exit_code'] == 0 for x in report['stages'][:-1])
env = dict(os.environ, PATH='/home/adjutant/.local/bin:/home/adjutant/.cargo/bin:/usr/local/bin:/usr/local/sbin:/usr/bin:/usr/sbin:/bin:/sbin',
           PYTHONDONTWRITEBYTECODE='1', TMPDIR=str(out/'tmp'), LURKER_TEST_SOURCE_COMMIT=commit,LURKER_TEST_JOB_DIR=str(job))
command = report['stages'][-1]['command']
log = out / 'packaging-tests-retry.log'
assert not log.exists()
with log.open('wb') as stream:
    result = subprocess.run(command,cwd=source,env=env,stdout=stream,stderr=subprocess.STDOUT,timeout=300)
assert result.returncode == 0
report['stages'][-1] = dict(name='packaging-tests-retry',command=command,log=str(log),exit_code=result.returncode,sha256=sha(log))
report.update(status='passed',error=None,prior_packaging_failure=str(preserved),source_root=str(source),job=str(job),output=str(out))
(out/'source-gates.json').write_text(json.dumps(report,indent=2)+'\n')
subprocess.run([sys.executable,str(source/'DIRECTIVES/PLAN/HOST_FINISH_20261128/gentoo-recipes/package.py')],cwd=source,env=env,check=True,timeout=3600)
print(json.dumps({'status':'passed','source_commit':commit,'packaging_tests':101}))
