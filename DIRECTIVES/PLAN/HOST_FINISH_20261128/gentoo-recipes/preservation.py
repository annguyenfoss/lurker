from pathlib import Path
import os,json,sys,stat,time,hashlib,subprocess,shutil,fcntl,importlib.util,traceback
assert os.geteuid()==1300 and os.uname().nodename=='gentoo-core-01'
plan=json.loads(Path(sys.argv[1]).read_text());base=Path(plan['root']);assert not base.exists();base.mkdir(mode=0o700);m=Path(plan['mountpoint']);assert not m.exists();m.mkdir(mode=0o700);original=Path(plan['original']);key=Path(plan['keyfile']);clone=base/'old-failure-byte-clone.img'
def sha(p):
 with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
assert sha(original)==plan['original_sha256'] and sha(key)==plan['keyfile_sha256'] and sha(plan['helper'])==plan['helper_sha256']
assert sha(plan['harness'])==plan['harness_sha256'];spec=importlib.util.spec_from_file_location('h',plan['harness']);h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
j={'status':'running','diagnostic_only_not_a_privacy_pass':True,'source_commit':plan['source_commit'],'controller_sha256':sha(__file__),'actual_uid':os.geteuid(),'original':str(original),'original_sha256':sha(original),'keyfile_sha256':sha(key),'clone':str(clone),'helper':plan['helper'],'helper_sha256':sha(plan['helper']),'operations':[],'opens':[],'started':time.time()}
def save():h.atomic_json(base/'result.json',j)
def request(action):
 n=len(j['operations']);out=base/(str(n)+'-'+action+'.stdout');err=out.with_suffix('.stderr');fields={'action':action,'volume_type':'auto','privilege_mode':'privileged'}
 if action=='mount':fields.update(source=str(clone),mountpoint=str(m),keyfile=str(key),passphrase=None,tag=None)
 else:fields.update(target=str(m),tag=None)
 rec={'action':action,'stdout':str(out),'stderr':str(err),'remaining':True};j['operations'].append(rec);save()
 with out.open('wb') as a,err.open('wb') as b:
  p=subprocess.Popen([plan['helper'],'run'],stdin=subprocess.PIPE,stdout=a,stderr=b,start_new_session=True);rec['pid']=p.pid;save();p.stdin.write(json.dumps(fields).encode());p.stdin.close();deadline=time.monotonic()+180
  while p.poll() is None:
   assert min(shutil.disk_usage(x).free for x in ['/',str(base)])>=2*1024**3
   if time.monotonic()>deadline:j['unknown_worker']=dict(rec);save();raise RuntimeError('Unknown helper state; retain clone/mount/worker')
   time.sleep(.1)
 response=json.loads(out.read_bytes());rec.update(remaining=False,exit_code=p.returncode,response=response,strict_full_stdout_json=True);save();assert p.returncode==0 and response['ok']
def inspect():
 assert os.path.ismount(m);s=m.stat();record=h.linux_mount_record(Path('/proc/self/mountinfo').read_text(),m);assert record['filesystem']=='ntfs3';p=subprocess.run(['/usr/bin/getfacl','-cp',str(m)],capture_output=True,text=True,timeout=10);assert p.returncode==0
 metadata={name:{'uid':(m/name).stat().st_uid,'gid':(m/name).stat().st_gid,'mode':oct(stat.S_IMODE((m/name).stat().st_mode))} for name in plan['known_probe_hashes']};hashes={name:sha(m/name) for name in plan['known_probe_hashes']};assert hashes==plan['known_probe_hashes'];assert (s.st_uid,s.st_gid,stat.S_IMODE(s.st_mode))==(1300,1300,0o777)
 return {'actual_uid':os.geteuid(),'uid':s.st_uid,'gid':s.st_gid,'mode':oct(stat.S_IMODE(s.st_mode)),'mount':record,'root_acl':p.stdout,'known_probe_hashes':hashes,'file_metadata':metadata,'root_device':s.st_dev,'root_inode':s.st_ino,'fsid':os.statvfs(m).f_fsid}
try:
 with original.open('rb') as source:
  fcntl.flock(source,fcntl.LOCK_EX|fcntl.LOCK_NB);fd=os.open(clone,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
  with os.fdopen(fd,'wb') as f:shutil.copyfileobj(source,f,1024**2);f.flush();os.fsync(f.fileno())
  assert sha(clone)==plan['original_sha256'] and clone.stat().st_ino!=original.stat().st_ino
 j['initial_clone_sha256']=sha(clone);save()
 for _ in range(2):
  request('mount');j['opens'].append(h.bounded_payload_call(inspect,30));save();request('unmount');assert not os.path.ismount(m)
 assert j['opens'][0]['file_metadata']==j['opens'][1]['file_metadata'];assert j['opens'][0]['mode']==j['opens'][1]['mode']=='0o777' and j['opens'][0]['root_acl']==j['opens'][1]['root_acl'];assert sha(original)==plan['original_sha256'] and sha(key)==plan['keyfile_sha256'];
 if plan.get('baseline_receipt'):
  reference=json.loads(Path(plan['baseline_receipt']).read_text())['opens'][0]
  for observed in j['opens']:
   for name in ['uid','gid','mode','root_acl','known_probe_hashes','file_metadata']:assert observed[name]==reference[name],name
 j.update(status='observed-old-insecure-metadata-preserved-not-privacy-pass',original_unchanged=True,key_unchanged=True,mount_remaining=False,final_clone_sha256=sha(clone),finished=time.time());save();print(json.dumps({'status':j['status'],'receipt':str(base/'result.json')}))
except BaseException as e:
 j.update(status='failed-preserved',error=repr(e),traceback=traceback.format_exc(),mount_remaining=os.path.ismount(m))
 if hasattr(e,'worker'):j['unknown_worker']=e.worker
 save();raise
