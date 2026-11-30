#!/usr/bin/env python3
"""Ubuntu adaptation of the retained four-scope namespace controller."""
from pathlib import Path
import os,sys,json,time,stat,hashlib,subprocess,secrets,shutil,importlib.util,traceback
assert os.getuid()==os.geteuid()==1300 and os.uname().nodename=='ubuntu-core-01'
plan=json.loads(Path(sys.argv[1]).read_text());native_filesystem=plan.get('native_filesystem','ntfs3');backing_label=plan.get('backing_label','ntfs');root=Path(plan['root']);public=Path(plan['public']);prefix=Path(plan['prefix']);assert not root.exists() and not public.exists();root.mkdir(mode=0o700);public.mkdir(mode=0o700)
def sha(p):
 with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
assert sha(prefix/'bin/lurker-helper')==plan['helper_sha256'] and sha(plan['namespace_script'])==plan['namespace_sha256'] and sha(plan['payload_harness'])==plan['payload_harness_sha256']
spec=importlib.util.spec_from_file_location('h',plan['payload_harness']);h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
j={'status':'running','source_commit':plan['source_commit'],'harness_commit':plan['harness_commit'],'actual_uid':os.geteuid(),'controller_sha256':sha(__file__),'plan_sha256':sha(sys.argv[1]),'namespace_revision':plan['namespace_revision'],'namespace_sha256':plan['namespace_sha256'],'prefix':str(prefix),'sdk_donor':plan['sdk_donor'],'cases':[],'commands':[],'started':time.time(),'minimum_free_bytes':{}}
def save():h.atomic_json(root/'result.json',j)
def floor():
 for p in ['/',str(root)]:
  n=shutil.disk_usage(p).free;j['minimum_free_bytes'][p]=min(j['minimum_free_bytes'].get(p,n),n);assert n>=2*1024**3
 save()
def run(args,label,data=None,timeout=180,check=True):
 floor();out=root/(label+'.stdout');err=out.with_suffix('.stderr');rec={'arguments':args,'stdout':str(out),'stderr':str(err),'started':time.time(),'remaining':True};j['commands'].append(rec);save();env=dict(os.environ)
 for name in ['LURKER_BACKEND_DIR','LURKER_USERSPACE_DIR','LURKER_FILESYSTEM_HELPER','LURKER_HELPER','LD_PRELOAD','LD_LIBRARY_PATH','JAVA_TOOL_OPTIONS','JDK_JAVA_OPTIONS','_JAVA_OPTIONS','CLASSPATH']:env.pop(name,None)
 with out.open('wb') as a,err.open('wb') as b:
  p=subprocess.Popen(args,stdin=subprocess.PIPE if data is not None else subprocess.DEVNULL,stdout=a,stderr=b,env=env,start_new_session=True);rec['pid']=p.pid;save()
  if data is not None:p.stdin.write(data);p.stdin.close()
  deadline=time.monotonic()+timeout
  while p.poll() is None:
   if time.monotonic()>deadline:j['unknown_worker']=dict(rec);save();raise RuntimeError('Unknown command timeout: preserve all mounts/sessions/backing/worker')
   floor();time.sleep(.1)
 rec.update(remaining=False,exit_code=p.returncode,finished=time.time(),stdout_sha256=sha(out),stderr_sha256=sha(err));save()
 if check:assert p.returncode==0,(label,err.read_text()[-2000:])
 return p.returncode,out.read_bytes()
def helper(row,action):
 body={'action':action,'volume_type':row['backend'] if action!='unmount' else 'auto','privilege_mode':'privileged'}
 if action in ['create','mount']:body.update(keyfile=row.get('keyfile'),passphrase=Path(row['passphrase_file']).read_text() if row.get('passphrase_file') else None)
 if action=='create':body.update(target=row['source'],source_kind='directory',size_gb=None,force=False)
 elif action=='mount':body.update(source=row['source'],mountpoint=row['mountpoint'],tag=None)
 else:body.update(target=row['mountpoint'],tag=None)
 code,data=run([str(prefix/'bin/lurker-helper'),'run'],row['name']+'-'+str(len(row['operations']))+'-'+action,json.dumps(body).encode());reply=json.loads(data);assert reply['ok'],reply;row['operations'].append({'action':action,'exit_code':code,'strict_full_stdout_json':True,'response':reply});save()
def mount_proof(m):
 assert os.path.ismount(m);r=h.linux_mount_record(Path('/proc/self/mountinfo').read_text(),m);assert 'rw' in r['options'] and 'rw' in r['superblock_options'] and 'ro' not in r['options']+r['superblock_options'];s=m.stat();result={'mount':r,'uid':s.st_uid,'gid':s.st_gid,'mode':oct(stat.S_IMODE(s.st_mode)),'device':s.st_dev,'inode':s.st_ino,'fsid':os.statvfs(m).f_fsid}
 if plan.get('driver_path') and r['filesystem']=='fuse.ufs':
  assert sha(plan['driver_path'])==plan['driver_sha256']
  processes=subprocess.check_output(['sudo','-n','/usr/bin/ps','-eo','pid,ppid,uid,lstart,args'],text=True,timeout=15)
  matched=[line for line in processes.splitlines() if plan['driver_path'] in line and str(m) in line]
  assert len(matched)==1,matched
  result['driver_process']=matched[0];result['driver_sha256']=plan['driver_sha256']
 return result
def engine_proof(row):
 p=prefix/'libexec/lurker/backends'/row['backend']
 if row['backend']=='cryptomator':p=p/'runtime/bin/java'
 expected=str(p.resolve());matches=[]
 for proc in Path('/proc').iterdir():
  if not proc.name.isdecimal():continue
  try:exe=os.readlink(proc/'exe');args=(proc/'cmdline').read_bytes().replace(bytes([0]),b' ').decode(errors='replace');uid=proc.stat().st_uid
  except OSError:continue
  if exe==expected and row['source'] in args and row['mountpoint'] in args:assert uid==1300;matches.append({'pid':int(proc.name),'uid':uid,'exe':exe,'sha256':sha(exe),'source_argument_bound':True,'mount_argument_bound':True})
 assert matches;return matches
def namespace(row,protect):
 m=Path(row['mountpoint']);proof=mount_proof(m);row['native_before']=proof;rec=proof['mount'];receipt=root/(row['name']+'-namespace.json');row['namespace_receipt']=str(receipt);save();args=['/usr/bin/python3',plan['namespace_script'],str(m),'--expect-mount-id',rec['mount_id'],'--expect-source',rec['source'],'--expect-fstype',rec['filesystem'],'--expect-euid','1300','--receipt',str(receipt),'--protect-tree',protect,'--timeout','45'];
 if plan.get('protect_payload_and_padding'):
  args+=['--protect-tree','Lurker payload'] if row['backend'] in ['gocryptfs','cryfs','cryptomator'] else ['--protect-tree','Allocation guard']
 code,_=run(args,row['name']+'-namespace',timeout=60,check=False);result=json.loads(receipt.read_text());row['namespace']=result;save();assert code==0 and result['status']=='passed' and result['worker_exited_zero'] and not result.get('worker_remaining') and not result['test_directory_remaining'] and len(result['actions'])==11 and result['protected_unchanged'] and result['script_sha256']==plan['namespace_sha256'];row['native_after']=mount_proof(m);row['status']='passed';save()
def seed_guard(m):
 d=m/'Namespace guard';d.mkdir(mode=0o700)
 with (d/'data.bin').open('xb') as f:f.write(b'Protected original directory-engine namespace guard.\n'+bytes(range(256)));f.flush();os.fsync(f.fileno())
 fd=os.open(d,os.O_RDONLY|os.O_DIRECTORY)
 try:os.fsync(fd)
 finally:os.close(fd)
 return {'sha256':sha(d/'data.bin'),'uid':os.geteuid()}
save();floor()
try:
 outer=dict(plan['backing'],name=plan.get('native_name','native-ntfs'),operations=[],status='opening');outer['mountpoint']=str(public/('native-'+backing_label));Path(outer['mountpoint']).mkdir(mode=0o700);j['backing']=outer;assert sha(outer['keyfile'])==outer['keyfile_sha256'];helper(outer,'mount');backing=Path(outer['mountpoint']);proof=mount_proof(backing);assert proof['mount']['filesystem']==native_filesystem and (proof['uid'],proof['gid'],proof['mode'])==(1300,1300,'0o700');j['backing_initial']=proof
 expected=plan['protected_payload_sha256'];j['protected_payload_before']=h.bounded_payload_call(lambda:{n:sha(backing/'Lurker payload'/n) for n in expected},30);assert j['protected_payload_before']==expected
 if plan.get('prefill_bytes'):
  def padding():
   directory=backing/'Allocation guard';directory.mkdir(mode=0o700);path=directory/'padding.bin'
   with path.open('xb') as stream:
    for _ in range(plan['prefill_bytes']//1048576):stream.write(bytes(range(256))*4096)
    stream.flush();os.fsync(stream.fileno())
   return {'sha256':sha(path),'bytes':path.stat().st_size}
  j['allocation_state_padding']=h.bounded_payload_call(padding,45);save()
 j['cases'].append(outer);namespace(outer,'Lurker payload');cipher_parent=backing/plan['new_cipher_parent'];cipher_parent.mkdir(mode=0o700)
 for backend in ['gocryptfs','cryfs','cryptomator']:
  d=root/backend;d.mkdir(mode=0o700);password='Namespace 密碼 9!'+secrets.token_urlsafe(24);assert len(password.encode())<64;passfile=d/'private-credential';passfile.write_text(password);passfile.chmod(0o600);mount=public/backend;mount.mkdir(mode=0o700);row={'name':backend+'-on-'+backing_label,'backend':backend,'source':str(cipher_parent/backend),'mountpoint':str(mount),'passphrase_file':str(passfile),'passphrase_sha256':sha(passfile),'operations':[],'status':'creating'};j['cases'].append(row);save();helper(row,'create');helper(row,'mount');plain=mount_proof(mount);assert plain['mount']['filesystem'].startswith('fuse') and plain['uid']==1300;row['actual_engine']=engine_proof(row);row['backing_identity']=h.linux_mount_record(Path('/proc/self/mountinfo').read_text(),Path(row['source']));assert row['backing_identity']['filesystem']==native_filesystem and row['backing_identity']['mount_id']==j['backing_initial']['mount']['mount_id']
  if backend=='cryptomator':row['helper_jar_sha256']=sha(prefix/'libexec/lurker/backends/cryptomator/mods/lurker-cryptomator-1.0.0.jar');assert row['helper_jar_sha256']==plan['cryptomator_helper_jar_sha256']
  folder_payload=h.load_payload(Path(plan['payload']));row['payload_phases']=[]
  for phase in ['write','append','verify']:
   row['payload_phases'].append(h.bounded_payload_call(lambda:h.payload_phase(mount,folder_payload,phase,None,row['backend'],Path(row['source'])),45))
   if phase=='append':folder_payload['page.txt']+=h.APPEND;folder_payload['second.txt']=h.SECOND
   if phase!='verify':helper(row,'unmount');assert not os.path.ismount(mount);helper(row,'mount');mount_proof(mount)
  row['expected_payload_sha256']={n:__import__('hashlib').sha256(v).hexdigest() for n,v in folder_payload.items()}
  row['protected_guard']=h.bounded_payload_call(lambda:seed_guard(mount),30);save();namespace(row,'Namespace guard');helper(row,'unmount');assert not os.path.ismount(mount);helper(row,'mount');row['reopen_native']=mount_proof(mount);assert not Path(row['namespace']['test_directory']).exists();assert sha(mount/'Namespace guard/data.bin')==row['protected_guard']['sha256'];row['reopen_payload_sha256']=h.bounded_payload_call(lambda:{n:sha(mount/'Lurker payload'/n) for n in row['expected_payload_sha256']},30);assert row['reopen_payload_sha256']==row['expected_payload_sha256'];row['absence_after_reopen']=True;helper(row,'unmount');assert not os.path.ismount(mount);row['mount_remaining']=False;save()
 j['protected_payload_after']=h.bounded_payload_call(lambda:{n:sha(backing/'Lurker payload'/n) for n in expected},30);assert j['protected_payload_after']==expected;helper(outer,'unmount');assert not os.path.ismount(backing);helper(outer,'mount');j['outer_reopen']=mount_proof(backing);assert not Path(outer['namespace']['test_directory']).exists();assert h.bounded_payload_call(lambda:{n:sha(backing/'Lurker payload'/n) for n in expected},30)==expected;outer['absence_after_reopen']=True
 if plan.get('prefill_bytes'):assert sha(backing/'Allocation guard/padding.bin')==j['allocation_state_padding']['sha256']
 for row in j['cases'][1:]:
  helper(row,'mount');mount=Path(row['mountpoint']);mount_proof(mount);assert not Path(row['namespace']['test_directory']).exists();assert sha(mount/'Namespace guard/data.bin')==row['protected_guard']['sha256'];assert h.bounded_payload_call(lambda:{n:sha(mount/'Lurker payload'/n) for n in row['expected_payload_sha256']},30)==row['expected_payload_sha256'];row['verified_after_backing_reopen']=True;helper(row,'unmount');assert not os.path.ismount(mount)
 helper(outer,'unmount');assert not os.path.ismount(backing);outer['mount_remaining']=False;j.update(status='passed',finished=time.time());save();print(json.dumps({'status':'passed','scopes':len(j['cases']),'actions':sum(len(r['namespace']['actions']) for r in j['cases']),'receipt':str(root/'result.json')}))
except BaseException as e:
 j.update(status='failed-preserved',error=repr(e),traceback=traceback.format_exc())
 if hasattr(e,'worker'):j['unknown_worker']=e.worker
 for row in j.get('cases',[]):row['mount_remaining']=os.path.ismount(row['mountpoint'])
 save();raise
