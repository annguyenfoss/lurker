"""Retry only the renderer probe after its output-directory admission refusal."""
import json, os
from pathlib import Path
import shutil, subprocess, sys

assert os.getuid()==os.geteuid()==1300 and os.uname().nodename=='gentoo-core-01'
base=Path('/srv/lurker-native-fresh-20261127-gentoo/host-finish-20261128')
install=json.loads(Path('/var/cache/lurker-host-finish-gentoo-20261128/install.json').read_text());commit=install['source_commit']
root=base/('acceptance-'+commit[:12]);report=json.loads((root/'result.json').read_text())
assert report['status']=='failed-preserved' and report['error']=="AssertionError('installed desktop window')"
assert all(row['exit_code']==0 for row in report['stages'])
prior=root/'result.window-location-failed.json';assert not prior.exists();prior.write_bytes((root/'result.json').read_bytes())
output=Path('/tmp/lurker-gntfs-window-'+commit[:12]);assert not output.exists()
command=[sys.executable,str(Path.cwd()/'scripts/test-desktop-window.py'),'--binary','/usr/lib/lurker/bin/lurker-desktop','--binary-sha256',install['products']['lurker-desktop'],'--commit',commit,'--expected-uid','1300','--output',str(output)]
with (root/'desktop-window-retry.log').open('wb') as log:
    result=subprocess.run(command,env=dict(os.environ,TMPDIR='/tmp'),stdout=log,stderr=subprocess.STDOUT,timeout=120)
assert result.returncode==0,(result.returncode,root/'desktop-window-retry.log')
window=json.loads((output/'result.json').read_text());assert window['status']=='passed'
shutil.copytree(output,root/'desktop-window')
report.update(status='passed',error=None,prior_frontend_admission_failure=str(prior),desktop_window=dict(command=command,exit_code=0,receipt=str(root/'desktop-window/result.json'),original_temporary_output=str(output)),frontend_harness_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'])
(root/'result.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'status':'passed','receipt':str(root/'result.json')}))
