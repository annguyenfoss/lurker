import os,pathlib,json,hashlib,subprocess,time,shutil,signal
assert os.geteuid()==1300
commit=os.environ['LURKER_TEST_SOURCE_COMMIT'];base=pathlib.Path('/srv/lurker-native-fresh-20261127-gentoo/host-finish-20261128');out=base/('build-'+commit[:12]);job=pathlib.Path(os.environ['LURKER_TEST_JOB_DIR']);source=pathlib.Path.cwd();target=pathlib.Path('/srv/lurker-native-fresh-20261127-gentoo/cargo/release')
assert json.loads((out/'source-gates.json').read_text())['status']=='passed'
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',TMPDIR=str(out/'tmp'),PATH='/home/adjutant/.local/bin:/home/adjutant/.cargo/bin:/usr/local/bin:/usr/local/sbin:/usr/bin:/usr/sbin:/bin:/sbin')
identity=['--source-root',str(source),'--source-commit',commit,'--source-manifest',str(job/'source-manifest.json')];stage=['python','scripts/stage-unix.py'];crypto=pathlib.Path('/srv/lurker-native-fresh-20261127-gentoo/e927/crypto-native-closure');package=out/'stage';record=out/'binary-manifest.json'
commands=[('binary-record',[*stage,'record',*identity,'--kind','binaries','--desktop','--directory',str(target),'--cargo-log',str(out/'rust-build.log'),'--output',str(record)]),('stage',[*stage,'stage',*identity,'--desktop','--binaries',str(target),'--binary-manifest',str(record),'--select','luks','--select','luks1','--select','veracrypt','--select','gocryptfs','--select','cryfs','--select','cryptomator','--backend','veracrypt-userspace='+str(crypto),'--backend','gocryptfs=/home/adjutant/.cache/lurker/final-16aa1f4/gocryptfs','--backend','cryfs=/srv/lurker-native-fresh-20261127-gentoo/native/cryfs-195b56b','--backend','cryptomator=/home/adjutant/.cache/lurker/final-16aa1f4/image','--output',str(package)])]
report={'commit':commit,'status':'running','stages':[]}
def save():(out/'package-build.json').write_text(json.dumps(report,indent=2)+'\n')
def run(name,command):
 assert shutil.disk_usage(out).free>=2*1024**3
 row={'name':name,'command':command,'free_start':shutil.disk_usage(out).free};report['stages'].append(row);save();log=out/(name+'.log')
 with log.open('wb') as f:
  child=subprocess.Popen(command,cwd=source,env=env,stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
  try:
   deadline=time.monotonic()+1200
   while child.poll() is None:
    if min(shutil.disk_usage(out).free,shutil.disk_usage('/').free)<2*1024**3:raise RuntimeError('free-space floor; checkpoint preserved')
    if time.monotonic()>deadline:raise RuntimeError('package stage timeout')
    time.sleep(1)
  finally:
   if child.poll() is None:
    os.killpg(child.pid,signal.SIGTERM)
    try:child.wait(timeout=10)
    except subprocess.TimeoutExpired:os.killpg(child.pid,signal.SIGKILL);child.wait()
 row.update(exit_code=child.returncode,free_end=shutil.disk_usage(out).free,log=str(log),log_sha256=hashlib.sha256(log.read_bytes()).hexdigest());save();assert child.returncode==0,name
try:
 for name,command in commands:run(name,command)
 archive=package/'package.tar.gz';sha=hashlib.file_digest(archive.open('rb'),'sha256').hexdigest()
 run('native-package',['python','scripts/build-linux-package.py','--archive',str(archive),'--sha256',sha,'--source-commit',commit,'--version','0.1.20261128.1','--output',str(out/'lurker-ntfs-candidate.gentoo.tar.gz')])
 report.update(status='passed',stage_archive_sha256=sha,native_package_sha256=hashlib.file_digest((out/'lurker-ntfs-candidate.gentoo.tar.gz').open('rb'),'sha256').hexdigest())
except BaseException as e:report.update(status='failed',error=repr(e));save();raise
finally:save()
print(json.dumps({'status':report['status'],'result':str(out/'package-build.json')}))
