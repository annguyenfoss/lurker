"""Bounded Gentoo namespace supplement, retained closed native fixtures, frozen e927."""
import pathlib,os,json,subprocess,hashlib,sys,time,secrets,importlib.util,shutil,threading,types
assert os.getuid()==os.geteuid()==1300 and os.uname().nodename=='gentoo-core-01';os.umask(0o077)
plan=json.loads(pathlib.Path(sys.argv[1]).read_text());B=pathlib.Path('/srv/lurker-native-fresh-20261127-gentoo');J=pathlib.Path(plan['namespace_root']);J.mkdir(mode=0o700);script=pathlib.Path(plan['namespace_harness']);helper=pathlib.Path('/usr/lib/lurker/bin/lurker-helper');C=plan['source_commit'];expected=plan['binaries']
def sha(p):return hashlib.file_digest(pathlib.Path(p).open('rb'),'sha256').hexdigest()
assert sha(script)=='9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6';assert os.uname().release=='7.3.6-gentoo-dist-bin'
for n,v in expected.items():assert sha(helper.parent/n)==v
spec=importlib.util.spec_from_file_location('h',plan['harness']);h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
spec=importlib.util.spec_from_file_location('ns',script);ns=importlib.util.module_from_spec(spec);spec.loader.exec_module(ns)
r={'source_commit':C,'namespace_harness_commit':'0071bd80c7e9d45e37a163630836b78f6a0d8cf9','namespace_harness_sha256':sha(script),'controller_sha256':sha(__file__),'products':expected,'uid':os.getuid(),'euid':os.geteuid(),'kernel':os.uname().release,'boot':pathlib.Path('/proc/sys/kernel/random/boot_id').read_text().strip(),'started':time.time(),'pid':os.getpid(),'status':'running','cases':[],'NTFS_status':'four assigned installed candidate scopes','existing_complete_namespace_proofs_subtracted':0,'maximum_current_sessions':2,'minimum_free':{},'failures':[]}
unsafe=False;stop=threading.Event();floor_failed=threading.Event();runtime=J/'runtime';runtime.mkdir(mode=0o700,exist_ok=False);env=dict(os.environ,XDG_RUNTIME_DIR=str(runtime));[env.pop(k,None) for k in ['LD_PRELOAD','LURKER_BACKEND_DIR','LURKER_USERSPACE_DIR','LURKER_FILESYSTEM_HELPER']]
def save():h.atomic_json(J/'result.json',r)
def floor():
 values={str(p):shutil.disk_usage(p).free for p in [pathlib.Path('/'),J]}
 for p,v in values.items():r['minimum_free'][p]=min(r['minimum_free'].get(p,v),v)
 if min(values.values())<2*1024**3:floor_failed.set()
 assert not floor_failed.is_set(),'2GiB floor reached; no new action'
def watch():
 while not stop.wait(1):
  try:floor()
  except Exception:floor_failed.set()
threading.Thread(target=watch,daemon=True).start()
def command(a):
 q=subprocess.run(a,capture_output=True,text=True,timeout=25);return {'command':list(map(str,a)),'exit':q.returncode,'stdout':q.stdout,'stderr':q.stderr}
def filemeta(p):
 s=pathlib.Path(p).stat();return {'uid':s.st_uid,'gid':s.st_gid,'mode':oct(s.st_mode&0o7777),'size':s.st_size}
def request(row,action,**kw):
 global unsafe
 if action!='unmount':floor()
 obj=dict(action=action,volume_type='auto' if action in ['mount','unmount'] else row['backend'],privilege_mode='unprivileged' if row['backend'] in ['gocryptfs','cryfs','cryptomator'] else 'privileged',**kw)
 if action in ['create','mount']:obj.update(keyfile=row.get('keyfile'),passphrase=pathlib.Path(row['password_file']).read_text() if row.get('password_file') else None)
 idx=len(row.setdefault('operations',[]));log=pathlib.Path(row['evidence'])/f'{idx:02}-{action}'
 proc=subprocess.Popen([str(helper),'run'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,env=env)
 try:out,err=proc.communicate(json.dumps(obj).encode(),timeout=180)
 except subprocess.TimeoutExpired:unsafe=True;row['unknown_helper_pid']=proc.pid;save();raise RuntimeError('Unknown helper state; preserve source/mount without cleanup')
 log.with_suffix('.stdout.json').write_bytes(out);log.with_suffix('.stderr.log').write_bytes(err);v=json.loads(out);row['operations'].append({'action':action,'exit':proc.returncode,'strict_stdout_JSON':True,'ok':v['ok'],'response':v,'stdout':str(log.with_suffix('.stdout.json'))});save();assert proc.returncode==0 and v['ok'],v

def mount(row):request(row,'mount',source=row['source'],mountpoint=row['mountpoint'],readonly=False);assert os.path.ismount(row['mountpoint'])
def close(row):request(row,'unmount',target=row['mountpoint']);assert not os.path.ismount(row['mountpoint'])
def native_identity(point,fs):
 m=h.linux_mount_record(pathlib.Path('/proc/self/mountinfo').read_text(),point);gate=h.check_linux_filesystem(m,fs);v={'mount':m,'requested_filesystem':fs,'identity_gate':gate,'caller_euid':os.geteuid(),'blkid':command(['sudo','-n','/usr/bin/blkid','-p','-o','export',m['source']])}
 if fs in ['ufs1','ufs2']:assert v['blkid']['exit']==0 and 'TYPE=ufs' in v['blkid']['stdout'].splitlines() and 'VERSION='+('1' if fs=='ufs1' else '2') in v['blkid']['stdout'].splitlines()
 elif gate=='driver-or-superblock-proof-required':assert v['blkid']['exit']==0
 if fs=='ufs1':
  p=pathlib.Path('/lib/modules/7.3.6-gentoo-dist-bin/updates/lurker-config/ufs.ko');assert sha(p)=='56347fbf63e0ae5d02251fa6cd1801767284ff11831f57d82e48ebd84300a369';v['configured_module_sha256']=sha(p)
 if fs=='ufs2':
  p=pathlib.Path('/usr/local/bin/fuse-ufs');assert sha(p)=='939a76370ace5e688fa4a56582a6ca748200e7bf33c57cfd1d1330024d7d3729';v['native_driver_sha256']=sha(p)
 return v

def protect_snapshot(point,names):
 global unsafe
 def snap():
  m=ns.mount_record(pathlib.Path('/proc/self/mountinfo').read_text(),pathlib.Path(point));a=types.SimpleNamespace(mountpoint=pathlib.Path(point),receipt=J/'unused-snapshot.json',expect_euid=1300,expect_mount_id=m['mount_id'],expect_source=m['source'],expect_fstype=m['fstype'],protect_tree=names);o=ns.MountedNamespace(a,{})
  try:return {'root':o.initial,'files':o.protected()}
  finally:os.close(o.fd)
 try:return h.bounded_payload_call(snap,45)
 except h.PayloadWorkerError as e:
  if e.worker.get('remaining'):unsafe=True
  raise

def probe(row,names):
 global unsafe
 m=h.linux_mount_record(pathlib.Path('/proc/self/mountinfo').read_text(),row['mountpoint']);dest=pathlib.Path(row['evidence'])/'namespace.json';a=[sys.executable,'-I',str(script),row['mountpoint'],'--expect-mount-id',m['mount_id'],'--expect-source',m['source'],'--expect-fstype',m['filesystem'],'--expect-euid','1300','--receipt',str(dest),'--timeout','45']
 for name in names:a+=['--protect-tree',name]
 try:q=subprocess.run(a,capture_output=True,text=True,env=env,timeout=60)
 except subprocess.TimeoutExpired:unsafe=True;row['namespace_controller_timeout_unknown_worker']=True;save();raise
 dest.with_suffix('.stdout.log').write_text(q.stdout);dest.with_suffix('.stderr.log').write_text(q.stderr);v=json.loads(dest.read_text());row.update(namespace_receipt=str(dest),namespace_sha256=sha(dest),namespace_result=v,namespace_command=a,namespace_exit=q.returncode);save()
 if v.get('worker_remaining'):unsafe=True;raise RuntimeError('Unknown namespace worker; preserve mount without cleanup')
 assert q.returncode==0 and v['status']=='passed' and v['worker_exited_zero'],v.get('error',v['status'])
def sentinel(point):
 folder=pathlib.Path(point)/'namespace-owner-payload';folder.mkdir(mode=0o700);h.payload_write(folder/'sentinel.bin',b'Caller-owned namespace sentinel\x00\n');fd=os.open(folder,os.O_RDONLY|os.O_DIRECTORY);os.fsync(fd);os.close(fd);return folder.name
save()
try:
 for fs in ['ntfs']:
  floor();backend='luks';prior=json.loads(pathlib.Path(plan['privacy_result']).read_text())['cases'][1];assert prior['backend']=='luks' and prior['status']=='passed' and pathlib.Path(prior['source']).is_file();case=J/fs;case.mkdir(mode=0o700);native=case/'native';native.mkdir(mode=0o700)
  row={'filesystem':fs,'role':'native-filesystem','backend':backend,'source_kind':'file','evidence':str(case),'mountpoint':str(native),'status':'running','operations':[],'source':prior['source'],'keyfile':prior['keyfile'],'keyfile_sha256':sha(prior['keyfile']),'reused_candidate_fixture':True,'historical_receipt_cohort':C,'source_metadata_before':filemeta(prior['source']),'keyfile_metadata_before':filemeta(prior['keyfile']),'engines':[]};r['cases'].append(row);save()
  try:
   mount(row);row['native_before']=native_identity(native,fs);row['protected_trees']=['Lurker payload'];row['original_payload_before']=protect_snapshot(native,row['protected_trees']);probe(row,row['protected_trees']);row['status']='passed';vaults=native/('namespace-vaults-'+secrets.token_hex(8));vaults.mkdir(mode=0o700);row['new_vault_parent']=str(vaults);save()
   for engine in ['gocryptfs','cryfs','cryptomator']:
    floor();evidence=case/engine;evidence.mkdir(mode=0o700);plain=case/('plaintext-'+engine);plain.mkdir(mode=0o700);secret=evidence/'synthetic-password';secret.write_text('Namespace9!'+secrets.token_urlsafe(24));child={'filesystem':fs,'role':'directory-on-native-filesystem','backend':engine,'source_kind':'directory','source':str(vaults/engine),'mountpoint':str(plain),'evidence':str(evidence),'password_file':str(secret),'status':'running','operations':[]};row['engines'].append(child);save()
    try:
     request(child,'create',target=child['source'],source_kind='directory',force=False);mount(child);child['backing_before']=native_identity(native,fs);child['protected_trees']=[sentinel(plain)];probe(child,child['protected_trees']);close(child);mount(child);child['reopen_protected']=protect_snapshot(plain,child['protected_trees']);assert child['reopen_protected']['files']==child['namespace_result']['protected_after'];assert not pathlib.Path(child['namespace_result']['test_directory']).exists();child['deleted_namespace_absent_after_normal_reopen']=True;close(child);child['status']='passed'
    except Exception as error:
     child.update(status='failed',error=repr(error));r['failures'].append({'fs':fs,'backend':engine,'error':repr(error)});save()
     if unsafe:raise
     if os.path.ismount(plain):close(child)
    save()
   row['native_after']=native_identity(native,fs);row['original_payload_after']=protect_snapshot(native,row['protected_trees']);assert row['original_payload_before']==row['original_payload_after'],'Original payload bytes/owner/modes or root identity changed';close(row);mount(row);row['reopen_protected']=protect_snapshot(native,row['protected_trees']);assert row['reopen_protected']['files']==row['original_payload_before']['files'];assert not pathlib.Path(row['namespace_result']['test_directory']).exists();row['deleted_namespace_absent_after_normal_reopen']=True;close(row)
  except Exception as error:
   row.update(status='failed',error=repr(error));r['failures'].append({'fs':fs,'backend':backend,'error':repr(error)});save()
   if unsafe:raise
   if os.path.ismount(native):
    if any(os.path.ismount(x['mountpoint']) for x in row['engines']):unsafe=True;raise
    close(row)
  row['source_metadata_after']=filemeta(row['source']);row['keyfile_metadata_after']=filemeta(row['keyfile']);assert row['source_metadata_after']==row['source_metadata_before'] and row['keyfile_metadata_after']==row['keyfile_metadata_before'] and sha(row['keyfile'])==row['keyfile_sha256'];save()
 assert not r['failures'];r['status']='passed'
except BaseException as error:r.update(status='stopped-for-review' if unsafe else 'controller-failed',controller_error=repr(error));raise
finally:
 stop.set();r['finished']=time.time();r['counts']={'passed_native':sum(x['status']=='passed' for x in r['cases']),'passed_directory':sum(y['status']=='passed' for x in r['cases'] for y in x['engines'])};r['unknown_state']=unsafe;r['floor_failed']=floor_failed.is_set();r['owned_mounts_remaining']=[l for l in pathlib.Path('/proc/self/mountinfo').read_text().splitlines() if str(J) in l];save();print(json.dumps({k:r[k] for k in ['status','counts','unknown_state','floor_failed','owned_mounts_remaining']}))
