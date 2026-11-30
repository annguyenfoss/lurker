import os,pathlib,json,subprocess,time,hashlib,signal,shutil
assert os.geteuid()==1300 and os.uname().nodename=='gentoo-core-01'
commit=os.environ['LURKER_TEST_SOURCE_COMMIT'];job=pathlib.Path(os.environ['LURKER_TEST_JOB_DIR']);source=pathlib.Path.cwd()
base=pathlib.Path('/srv/lurker-native-fresh-20261127-gentoo/host-finish-20261128');base.mkdir(mode=0o700,exist_ok=True);out=base/('build-'+commit[:12]);out.mkdir(mode=0o700);(out/'tmp').mkdir();(out/'source-manifest.json').write_bytes((job/'source-manifest.json').read_bytes())
env=dict(os.environ,PATH='/home/adjutant/.local/bin:/home/adjutant/.cargo/bin:/usr/local/bin:/usr/local/sbin:/usr/bin:/usr/sbin:/bin:/sbin',PYTHONDONTWRITEBYTECODE='1',CARGO_TARGET_DIR='/srv/lurker-native-fresh-20261127-gentoo/check-cargo',TMPDIR=str(out/'tmp'),CARGO_PROFILE_DEV_DEBUG='0',CARGO_PROFILE_TEST_DEBUG='0',CARGO_INCREMENTAL='0',CARGO_BUILD_JOBS='1')
manifest=json.loads((job/'source-manifest.json').read_text());assert manifest['commit']==commit
for name,record in manifest['files'].items():
 if 'sha256' in record:assert hashlib.sha256((source/name).read_bytes()).hexdigest()==record['sha256'],name
report={'commit':commit,'source_manifest':str(job/'source-manifest.json'),'status':'running','stages':[]}
def save():(out/'source-gates.json').write_text(json.dumps(report,indent=2)+'\n')
stages=[('rust-check',['cargo','check','--workspace','--locked','--offline']),('rust-tests',['cargo','test','--workspace','--locked','--offline','--no-fail-fast']),('rust-build',['cargo','build','--workspace','--release','--locked','--offline','--message-format=json']),('packaging-tests',['python','-m','unittest','scripts.tests.test_linux_userspace_build','scripts.tests.test_unix_build','scripts.tests.test_stage_unix','scripts.tests.test_linux_package_builder','scripts.tests.test_linux_host_filesystem','-v'])]
try:
 for name,command in stages:
  assert shutil.disk_usage(out).free>=2*1024**3,'free-space floor'
  log=out/(name+'.log');row={'name':name,'command':command,'log':str(log),'started':time.time()};report['stages'].append(row);save()
  with log.open('wb') as stream:
   stageenv=env.copy()
   if name=='rust-build': stageenv['CARGO_TARGET_DIR']='/srv/lurker-native-fresh-20261127-gentoo/cargo'
   child=subprocess.Popen(command,cwd=source,env=stageenv,stdout=stream,stderr=subprocess.STDOUT,start_new_session=True)
   deadline=time.monotonic()+1800
   try:
    while child.poll() is None:
     if min(shutil.disk_usage(out).free,shutil.disk_usage('/').free)<2*1024**3:raise RuntimeError('free-space floor; preserve checkpoint')
     if time.monotonic()>deadline:raise RuntimeError('source gate timeout')
     time.sleep(1)
   finally:
    if child.poll() is None:
     os.killpg(child.pid,signal.SIGTERM)
     try:child.wait(timeout=10)
     except subprocess.TimeoutExpired:os.killpg(child.pid,signal.SIGKILL);child.wait()
  row.update(exit_code=child.returncode,finished=time.time(),sha256=hashlib.sha256(log.read_bytes()).hexdigest());save()
  assert child.returncode==0,name+' failed'
 for name,record in manifest['files'].items():
  if 'sha256' in record:assert hashlib.sha256((source/name).read_bytes()).hexdigest()==record['sha256'],name
 report['status']='passed';report['source_root']=str(source);report['job']=str(job);report['output']=str(out)
except BaseException as error:report['status']='failed';report['error']=repr(error);save();raise
finally:save()
print(json.dumps({'status':report['status'],'result':str(out/'source-gates.json')}))

for stage in report['stages']:
 if stage['name']=='rust-tests':
  import re
  for line in pathlib.Path(stage['log']).read_text().splitlines():
   if re.search(r'test result:',line):print(line)
