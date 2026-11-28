# Retained openSUSE controller adapted only for Arch host and honest full-source provenance.
# Original: /home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/native-fresh-20261127/hosts/opensuse/build/ntfs-root-candidate-1/permission-runtime-v1.py
#!/usr/bin/env python3
from pathlib import Path
import os,sys,json,time,stat,hashlib,subprocess,secrets,shutil,importlib.util,traceback

def digest(p):
 with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
if len(sys.argv)>1 and sys.argv[1]=='driver':
 assert os.geteuid()==0
 here=Path(__file__).resolve()
 for p in [here,*here.parents]:s=p.stat();assert s.st_uid==0 and not s.st_mode&0o022
 m=sys.argv[2];assert m.startswith('/tmp/lurker-opensuse-ntfs-candidate1-20261127/')
 rows=[]
 for p in Path('/proc').iterdir():
  if not p.name.isdecimal():continue
  try:exe=os.readlink(p/'exe');args=(p/'cmdline').read_bytes().replace(bytes([0]),b' ').decode(errors='replace')
  except OSError:continue
  if exe=='/usr/local/bin/fuse-ufs' and m in args:rows.append({'pid':int(p.name),'uid':p.stat().st_uid,'executable':exe,'sha256':digest(exe),'command':args})
 print(json.dumps(rows));raise SystemExit(0)
assert os.uname().nodename=='archlinux-core-01' and os.geteuid()==1300
plan=json.loads(Path(sys.argv[1]).read_text());root=Path(plan['runtime_root']);public=Path(plan['plaintext_parent']);prefix=Path(plan['prefix']);assert not root.exists() and not public.exists();root.mkdir(mode=0o700);public.mkdir(mode=0o711);public.chmod(0o711)
for n,v in plan['binaries'].items():assert digest(prefix/'bin'/n)==v
hpath=Path(plan['harness']);assert digest(hpath)==plan['harness_sha256'];spec=importlib.util.spec_from_file_location('h',hpath);h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
j={'status':'running','product_commit':plan['product_commit'],'reference_controller':plan['reference_controller'],'source_file_sha256':plan['source_file_sha256'],'actual_uid':os.geteuid(),'controller_sha256':digest(__file__),'plan_sha256':digest(sys.argv[1]),'binaries':plan['binaries'],'prefix':str(prefix),'cases':[],'minimum_free_bytes':{},'started':time.time()}
def save():h.atomic_json(root/'result.json',j)
def floor():
 for p in ['/',str(root)]:
  n=shutil.disk_usage(p).free;j['minimum_free_bytes'][p]=min(j['minimum_free_bytes'].get(p,n),n);assert n>=2*1024**3
 save()
def bounded_command(row,args,label,stdin=None,timeout=300,expect=0):
 floor();out=root/(row['name']+'-'+label+'.stdout');err=out.with_suffix('.stderr');rec={'arguments':args,'stdout':str(out),'stderr':str(err),'started':time.time()};row['commands'].append(rec);save();env=dict(os.environ)
 for n in ['LD_PRELOAD','LD_LIBRARY_PATH','LURKER_USERSPACE_DIR','LURKER_FILESYSTEM_HELPER','LURKER_HELPER','LURKER_BACKEND_DIR']:env.pop(n,None)
 with out.open('wb') as a,err.open('wb') as b:
  p=subprocess.Popen(args,stdin=subprocess.PIPE if stdin is not None else subprocess.DEVNULL,stdout=a,stderr=b,env=env,start_new_session=True);rec.update(pid=p.pid,remaining=True);save()
  if stdin is not None:p.stdin.write(stdin);p.stdin.close()
  deadline=time.monotonic()+timeout
  while p.poll() is None:
   if time.monotonic()>deadline:row['unknown_worker']=dict(rec);save();raise RuntimeError('Unknown command/foreignworker timeout: preserve mount/session/process/image')
   floor();time.sleep(.1)
 rec.update(remaining=False,exit_code=p.returncode,finished=time.time(),stdout_sha256=digest(out),stderr_sha256=digest(err));save();assert p.returncode==expect,(label,p.returncode,err.read_text()[-1500:]);return out.read_bytes()
def operation(row,action):
 count=len(row['operations']);label=str(count)+'-'+action;source=row['source'];m=row['mountpoint']
 if row['frontend']=='cli':
  args=[str(prefix/'bin/lurker'),action,'--type','auto' if action!='create' else row['backend'],'--color=never']
  if action in ['create','mount']:args+=['--key-file',row['keyfile']]
  if action=='create':args+=['--cipher','aes','--filesystem',row['filesystem'],source,row['size_gb']]
  elif action=='mount':args+=[source,m]
  else:args+=[m]
  bounded_command(row,args,label)
 else:
  fields={'action':action,'volume_type':row['backend'] if action!='unmount' else 'auto','privilege_mode':'privileged'}
  if action in ['create','mount']:fields.update(keyfile=row.get('keyfile'),passphrase=Path(row['passphrase_file']).read_text() if row.get('passphrase_file') else None)
  if action=='create':fields.update(target=source,size_gb=row['size_gb'],force=False,source_kind='file',cipher='aes',filesystem=row['filesystem'])
  elif action=='mount':fields.update(source=source,mountpoint=m,tag=None)
  else:fields.update(target=m,tag=None)
  data=bounded_command(row,[str(prefix/'bin/lurker-helper'),'run'],label,json.dumps(fields).encode());response=json.loads(data);assert response['ok'],response;row.setdefault('strict_helper_replies',[]).append(response)
 row['operations'].append({'action':action,'frontend':row['frontend'],'status':'passed'});save()
def identity(row):
 m=Path(row['mountpoint']);record=h.linux_mount_record(Path('/proc/self/mountinfo').read_text(),m);assert record['mountpoint']==str(m) and 'rw' in record['options'] and 'ro' not in record.get('superblock_options',[]);s=m.stat();v=os.statvfs(m);r={'mount':record,'actual_caller_uid':os.geteuid(),'root_uid':s.st_uid,'root_gid':s.st_gid,'root_mode':oct(stat.S_IMODE(s.st_mode)),'root_device':s.st_dev,'root_inode':s.st_ino,'fsid':v.f_fsid}
 if row['filesystem']=='ntfs':assert record['filesystem']=='ntfs3'
 elif row['filesystem']=='ufs2':
  assert record['filesystem'].startswith('fuse');data=bounded_command(row,['sudo','-n','/usr/bin/python3',str(Path(__file__).resolve()),'driver',str(m)],str(len(row['commands']))+'-ufs-driver',timeout=15);drivers=json.loads(data);assert len(drivers)==1 and drivers[0]['sha256']=='6ca60980b0963fe6f73b17098ba197f9fd77548e855d53fe571017812c9a0e63';r['driver']=drivers
 elif row['backend'] in ['gocryptfs','cryfs','cryptomator']:
  assert record['filesystem'].startswith('fuse');r['backing']=h.linux_mount_record(Path('/proc/self/mountinfo').read_text(),Path(row['source']));assert r['backing']['filesystem']=='ext4'
 else:assert record['filesystem']==row['filesystem']
 if row['filesystem'] in ['ntfs','ufs2']:
  mapped=record['source'];assert mapped.startswith('/dev/mapper/lurker_');data=bounded_command(row,['sudo','-n','/usr/sbin/blkid','-p','-o','export',mapped],str(len(row['commands']))+'-blkid',timeout=15).decode();r['independent_blkid']=data;assert 'TYPE='+('ntfs' if row['filesystem']=='ntfs' else 'ufs') in data.splitlines()
  if row['filesystem']=='ufs2':assert 'VERSION=2' in data.splitlines()
 return r
foreign_code=r'''from pathlib import Path
import os,json,errno,stat
cfg=json.loads(CFG);assert os.getuid()==os.geteuid()==65534 and 1300 not in os.getgroups();cap=next(l.strip() for l in open('/proc/self/status') if l.startswith('CapEff:'));assert int(cap.split()[1],16)==0
m=Path(cfg['mountpoint']);ancestors=[]
for p in reversed(m.parents):
 os.chdir(p);s=os.stat('.');ancestors.append({'path':str(p),'traversed':True,'uid':s.st_uid,'gid':s.st_gid,'mode':oct(stat.S_IMODE(s.st_mode)),'device':s.st_dev,'inode':s.st_ino})
assert Path(cfg['public_control']).read_bytes()==b'Unrelated uid can traverse the candidate test ancestors.\n';r={'actual_uid':os.getuid(),'effective_uid':os.geteuid(),'pid':os.getpid(),'groups':os.getgroups(),'cap_effective':cap,'ancestors':ancestors,'public_control_read':True,'operations':[]};print(json.dumps({'event':'identity-ancestors','proof':r}),flush=True)
def listing():
 with os.scandir(m) as it:list(it)
def reading():
 fd=os.open(m/cfg['probe'],os.O_RDONLY)
 try:os.read(fd,1024)
 finally:os.close(fd)
def writing():
 fd=os.open(m/cfg['probe'],os.O_WRONLY|os.O_APPEND)
 try:os.write(fd,b'UNEXPECTED foreignwrite\n');os.fsync(fd)
 finally:os.close(fd)
def creating():
 fd=os.open(m/cfg['create'],os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
 with os.fdopen(fd,'wb') as f:f.write(b'UNEXPECTED foreigncreate\n');f.flush();os.fsync(f.fileno())
for name,fn in [('list',listing),('read',reading),('write',writing),('create',creating)]:
 try:fn();item={'operation':name,'result':'unexpected-success'}
 except OSError as e:item={'operation':name,'result':'denied' if e.errno in [1,13] else 'unexpected-error','errno':e.errno}
 r['operations'].append(item);print(json.dumps({'event':'operation',**item}),flush=True)
r['status']='passed' if all(x['result']=='denied' for x in r['operations']) else 'failed';print(json.dumps(r),flush=True)
'''
control=public/'traversal-control.txt';control.write_bytes(b'Unrelated uid can traverse the candidate test ancestors.\n');control.chmod(0o644)
def owner(row,expected,phase,before,probe,value,foreign_name):
 assert os.geteuid()==1300;mount=Path(row['mountpoint']);assert os.path.ismount(mount);list(mount.iterdir());hashes={n:digest(mount/'Lurker payload'/n) for n in expected};assert hashes=={n:hashlib.sha256(v).hexdigest() for n,v in expected.items()}
 if row.get('after_reboot_marker_sha256'):assert digest(mount/'after-reboot.txt')==row['after_reboot_marker_sha256']
 if before:
  fd=os.open(mount/probe,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
  with os.fdopen(fd,'wb') as f:f.write(value);f.flush();os.fsync(f.fileno())
 else:
  assert not (mount/foreign_name).exists() and (mount/probe).read_bytes()==value
  with (mount/probe).open('ab') as f:f.write(b'Ownerappend afterforeign refusal.\n');f.flush();os.fsync(f.fileno())
  fd=os.open(mount/(probe+'.owner-after'),os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
  with os.fdopen(fd,'wb') as f:f.write(b'Ownercanstillcreate.\n');f.flush();os.fsync(f.fileno())
 assert (mount/probe).read_bytes().startswith(value)
 return {'actual_uid':os.geteuid(),'phase':phase,'list_read_write_create_succeeded':True,'payload_sha256':hashes,'probe_sha256':digest(mount/probe)}
def privacy(row,expected,phase):
 m=Path(row['mountpoint']);proof=identity(row);assert (proof['root_uid'],proof['root_gid'],proof['root_mode'])==(1300,1300,'0o700'),proof
 probe='candidate-owner-'+secrets.token_hex(8)+'.bin';foreign_name=probe+'.foreign';value=('Candidate '+row['name']+' '+phase+' owner.\n').encode();r={'phase':phase,'native_identity':proof};row.setdefault('privacy_phases',[]).append(r);save();r['owner_before']=h.bounded_payload_call(lambda:owner(row,expected,phase,True,probe,value,foreign_name),30);save();cfg={'mountpoint':str(m),'public_control':str(control),'probe':probe,'create':foreign_name};code=foreign_code.replace('CFG',repr(json.dumps(cfg)));data=bounded_command(row,['sudo','-n','-u','nobody','/usr/bin/python3','-'],'foreign-'+phase,code.encode(),45);events=[json.loads(l) for l in data.splitlines() if l.startswith(b'{')];r['foreign']=events[-1];save();assert r['foreign']['status']=='passed';r['owner_after']=h.bounded_payload_call(lambda:owner(row,expected,phase,False,probe,value,foreign_name),30);save()
save();floor()
try:
 rows=[]
 for backend in ['luks1','luks','veracrypt']:rows.append({'name':backend+'-ntfs-cli','backend':backend,'filesystem':'ntfs','frontend':'cli','kind':'fresh','size_gb':'0.125'})
 rows.append({'name':'luks-ntfs-helper','backend':'luks','filesystem':'ntfs','frontend':'helper','kind':'fresh','size_gb':'0.125'})
 for r in plan['retained_fixtures']:rows.append(dict(r,name=r['backend']+'-'+r['filesystem']+'-retained',frontend='helper',kind='retained'))
 for data in rows:
  floor();row=dict(data,operations=[],commands=[],status='running');j['cases'].append(row);d=root/row['name'];d.mkdir(mode=0o700);p=public/row['name'];p.mkdir(mode=0o711);p.chmod(0o711);m=p/'mount';m.mkdir(mode=0o700);row['mountpoint']=str(m);save()
  if row['kind']=='fresh':
   key=d/'binary-key.bin';fd=os.open(key,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
   with os.fdopen(fd,'wb') as f:f.write(b'\0\xff\n\r'+secrets.token_bytes(252));f.flush();os.fsync(f.fileno())
   row.update(source=str(d/'vault.img'),keyfile=str(key),keyfile_sha256=digest(key),passphrase_file=None);operation(row,'create');expected=h.load_payload(Path(plan['payload']))
   for phase in ['write','append','verify']:
    operation(row,'mount');proof=identity(row);row.setdefault('mount_phases',[]).append(proof);assert (proof['root_uid'],proof['root_gid'],proof['root_mode'])==(1300,1300,'0o700'),proof;save();row.update(h.bounded_payload_call(lambda:h.payload_phase(m,expected,phase,None,row['backend'],Path(row['source'])),45))
    if phase=='append':expected['page.txt']+=h.APPEND;expected['second.txt']=h.SECOND
    privacy(row,expected,phase);operation(row,'unmount');assert not os.path.ismount(m)
  else:
   expected=h.load_payload(Path(plan['payload']));expected['page.txt']+=h.APPEND;expected['second.txt']=h.SECOND;assert {n:hashlib.sha256(v).hexdigest() for n,v in expected.items()}==row['expected_payload_sha256'];operation(row,'mount');privacy(row,expected,'retained-reopen');operation(row,'unmount');assert not os.path.ismount(m)
  row.update(status='passed',mount_remaining=False);save()
 j.update(status='passed',finished=time.time());save();print(json.dumps({'status':'passed','cases':len(j['cases']),'receipt':str(root/'result.json')}))
except BaseException as e:
 j.update(status='failed-preserved',error=repr(e),traceback=traceback.format_exc())
 if 'row' in globals():
  row['status']='failed-preserved';row['error']=repr(e)
  if hasattr(e,'worker'):row['unknown_worker']=e.worker
  row['mount_remaining']=os.path.ismount(row['mountpoint'])
 save();raise
