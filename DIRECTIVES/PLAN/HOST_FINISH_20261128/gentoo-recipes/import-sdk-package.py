"""Use the retained exact-source Linux Java SDK; keep its Debian provenance."""
import hashlib, json, os
from pathlib import Path
import subprocess, sys, tarfile

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == 'gentoo-core-01'
commit='89b1215f16f57ae165c9a00cc47023ec196ece58'
job=Path('/tmp/lurker-matrix-1300/runs/20261128T073131Z-f12e201f-gentoo');source=job/'source'
out=Path('/srv/lurker-native-fresh-20261127-gentoo/host-finish-20261128')/('build-'+commit[:12])
previous=json.loads((out/'package-build.json').read_text());assert previous['status']=='failed'
preserved=out/'package-build.old-java-sdk-failed.json';assert not preserved.exists();preserved.write_bytes((out/'package-build.json').read_bytes())
def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
archive=out/'donor-cryptomator-sdk-e71.tar.gz';assert sha(archive)=='2e3ea3d71652932c79c724872fdbec4680eb9440defea6c58fd1c27e39c4657a'
base=out/'imported-cryptomator-sdk-e71';base.mkdir(mode=0o700)
with tarfile.open(archive) as tar:
    for item in tar:
        p=Path(item.name);assert not p.is_absolute() and '..' not in p.parts and p.parts[0]=='cryptomator'
    tar.extractall(base,filter='data')
sdk=base/'cryptomator';assert sha(sdk/'manifest.json')=='221618253157369d50264bedb777b0e48eea159c46a900bfc55d9a7ac7d05325'
m=json.loads((sdk/'manifest.json').read_text());assert m['os']=='Linux' and m['architecture']=='x86_64'
assert m['tests']==dict(errors=0,failures=0,skipped=0,tests=16)
for name,value in m['files'].items():assert sha(sdk/name)==value,name
src='native/folder/cryptomator/';manifest=json.loads((job/'source-manifest.json').read_text());matched={}
for name,value in manifest['files'].items():
    if name.startswith(src+'src/main/') or name==src+'pom.xml':
        relative=name.removeprefix(src);assert sha(sdk/'source'/relative)==value['sha256'],name;matched[relative]=value['sha256']
lock=json.loads((source/src/'dependencies.lock.json').read_text())
for name,value in lock['sha256'].items():assert sha(sdk/'mods'/name)==value,name
report=dict(status='running',commit=commit,prior_failure=str(preserved),stages=[],
            crypto_donor=previous['donor'],crypto_donor_envelope_sha256=previous['donor_envelope_sha256'],
            sdk_import=dict(donor_host='debian-core-01',source_commit='e71db1bd6b2d76567fbf0e61cb826a88fa6df817',
                            archive_sha256=sha(archive),manifest_sha256=sha(sdk/'manifest.json'),
                            helper_jar_sha256=sha(sdk/'mods/lurker-cryptomator-1.0.0.jar'),runtime_sources_verified=matched,
                            locked_dependencies=len(lock['sha256']),native_java_build_on_gentoo=False))
def save():
    p=out/'package-build.json.tmp';p.write_text(json.dumps(report,indent=2)+'\n');p.replace(out/'package-build.json')
env=dict(os.environ,PATH='/home/adjutant/.local/bin:/home/adjutant/.cargo/bin:/usr/local/bin:/usr/local/sbin:/usr/bin:/usr/sbin:/bin:/sbin',PYTHONDONTWRITEBYTECODE='1',TMPDIR=str(out/'tmp'))
def run(name,command):
    log=out/(name+'.log');assert not log.exists();row=dict(name=name,command=command,log=str(log));report['stages'].append(row);save()
    with log.open('wb') as f:r=subprocess.run(command,cwd=source,env=env,stdout=f,stderr=subprocess.STDOUT,timeout=1200)
    row.update(exit_code=r.returncode,log_sha256=sha(log));save();assert r.returncode==0,name
try:
    run('current-sdk-version',[str(sdk/'lurker-cryptomator'),'--version'])
    run('current-sdk-capabilities',[str(sdk/'lurker-cryptomator'),'--capabilities'])
    command=list(previous['stages'][-1]['command']);i=command.index('--output');command[i+1]=str(out/'stage-current-sdk')
    command=[('cryptomator='+str(sdk)) if x.startswith('cryptomator=') else x for x in command]
    run('stage-current-sdk',command)
    package=out/'stage-current-sdk/package.tar.gz';native=out/'lurker-ntfs-candidate.gentoo.tar.gz'
    run('native-package-current-sdk',[sys.executable,'scripts/build-linux-package.py','--archive',str(package),'--sha256',sha(package),'--source-commit',commit,'--version','0.1.20261128.1','--output',str(native)])
    report.update(status='passed',stage_archive_sha256=sha(package),native_package_sha256=sha(native),stage_prefix=str(out/'stage-current-sdk'))
except BaseException as e:report.update(status='failed',error=repr(e));raise
finally:save()
print(json.dumps({'status':report['status'],'package_sha256':report['native_package_sha256']}))
