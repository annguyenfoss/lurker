"""Re-envelope a verified unchanged native crypto cache for the frozen product."""
import hashlib, json, os
from pathlib import Path
import shutil, subprocess, sys

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == 'gentoo-core-01'
commit='89b1215f16f57ae165c9a00cc47023ec196ece58'
job=Path('/tmp/lurker-matrix-1300/runs/20261128T073131Z-f12e201f-gentoo');source=job/'source'
out=Path('/srv/lurker-native-fresh-20261127-gentoo/host-finish-20261128')/('build-'+commit[:12])
assert json.loads((out/'source-gates.json').read_text())['status']=='passed'
previous=json.loads((out/'package-build.json').read_text());assert previous['status']=='failed'
preserved=out/'package-build.initial-failed.json';assert not preserved.exists();preserved.write_bytes((out/'package-build.json').read_bytes())
def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
donor=Path('/srv/lurker-native-fresh-20261127-gentoo/e927/crypto-native-closure')
old=json.loads((donor/'artifact-manifest.json').read_text());assert old['backend']=='veracrypt-userspace'
crypto=out/'crypto-native-closure';assert not crypto.exists()
for n,v in old['files'].items():
    p=donor/n
    if 'sha256' in v:assert sha(p)==v['sha256'],n
    else:assert p.is_symlink() and os.readlink(p)==v['symlink'],n
shutil.copytree(donor,crypto,symlinks=True)
(out/'donor-crypto-envelope.json').write_bytes((crypto/'artifact-manifest.json').read_bytes())
(crypto/'artifact-manifest.json').unlink()
env=dict(os.environ,PATH='/home/adjutant/.local/bin:/home/adjutant/.cargo/bin:/usr/local/bin:/usr/local/sbin:/usr/bin:/usr/sbin:/bin:/sbin',PYTHONDONTWRITEBYTECODE='1',TMPDIR=str(out/'tmp'))
identity=['--source-root',str(source),'--source-commit',commit,'--source-manifest',str(job/'source-manifest.json')]
stage=[sys.executable,'scripts/stage-unix.py'];package=out/'stage-verified-envelope'
report=dict(status='running',commit=commit,prior_failure=str(preserved),donor=str(donor),donor_envelope_sha256=sha(donor/'artifact-manifest.json'),stages=[])
def save():
    p=out/'package-build.json.tmp';p.write_text(json.dumps(report,indent=2)+'\n');p.replace(out/'package-build.json')
def run(name,command):
    log=out/(name+'.log');assert not log.exists()
    row=dict(name=name,command=command,log=str(log));report['stages'].append(row);save()
    with log.open('wb') as f:r=subprocess.run(command,cwd=source,env=env,stdout=f,stderr=subprocess.STDOUT,timeout=1200)
    row.update(exit_code=r.returncode,log_sha256=sha(log));save();assert r.returncode==0,name
try:
    run('crypto-envelope-record',stage+['record',*identity,'--kind','veracrypt-userspace','--directory',str(crypto),'--output',str(crypto/'artifact-manifest.json')])
    current=json.loads((crypto/'artifact-manifest.json').read_text());assert current['files']==old['files'];assert sha(donor/'artifact-manifest.json')==report['donor_envelope_sha256']
    run('stage-verified-envelope',stage+['stage',*identity,'--desktop','--binaries','/srv/lurker-native-fresh-20261127-gentoo/cargo/release','--binary-manifest',str(out/'binary-manifest.json'),'--select','luks','--select','luks1','--select','veracrypt','--select','gocryptfs','--select','cryfs','--select','cryptomator','--backend','veracrypt-userspace='+str(crypto),'--backend','gocryptfs=/home/adjutant/.cache/lurker/final-16aa1f4/gocryptfs','--backend','cryfs=/srv/lurker-native-fresh-20261127-gentoo/native/cryfs-195b56b','--backend','cryptomator=/home/adjutant/.cache/lurker/final-16aa1f4/image','--output',str(package)])
    archive=package/'package.tar.gz';report['stage_archive_sha256']=sha(archive)
    native=out/'lurker-ntfs-candidate.gentoo.tar.gz'
    run('native-package', [sys.executable,'scripts/build-linux-package.py','--archive',str(archive),'--sha256',sha(archive),'--source-commit',commit,'--version','0.1.20261128.1','--output',str(native)])
    report.update(status='passed',native_package_sha256=sha(native),stage_prefix=str(package))
except BaseException as e:report.update(status='failed',error=repr(e));raise
finally:save()
print(json.dumps({'status':report['status'],'package_sha256':report['native_package_sha256']}))
