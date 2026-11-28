#!/usr/bin/env python3
"""Bounded native caller/foreign-UID proof; no namespace supplement or kernel work."""
import os,sys,json,time,hashlib,subprocess,stat,shutil,secrets,importlib.util,traceback
from pathlib import Path
assert os.uname().nodename=='opensuse-core-01' and os.geteuid()==1300
plan=json.loads(Path(sys.argv[1]).read_text());root=Path(plan['remote_root']);public=Path(plan['plaintext_parent']);assert public.is_dir() and stat.S_IMODE(public.stat().st_mode)==0o711;assert root.is_dir() and not (root/'result-ufs2-v2.json').exists()
spec=importlib.util.spec_from_file_location('h',Path('/var/lib/lurker-native-fresh-20261127-data/unprivileged-e927e40-20261127/source/scripts/test-filesystem-cli.py'));h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
def digest(p):
 with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
assert digest(plan['helper'])==plan['helper_sha256'] and digest(plan['cli'])==plan['cli_sha256']
j={'status':'running','host':os.uname().nodename,'actual_uid':os.geteuid(),'source_commit':plan['product_source'],'controller_sha256':digest(__file__),'plan_sha256':digest(sys.argv[1]),'helper_sha256':digest(plan['helper']),'cli_sha256':digest(plan['cli']),'cases':[],'started':time.time(),'minimum_free_bytes':{}}
def save():h.atomic_json(root/'result-ufs2-v2.json',j)
def floor():
 for p in ['/',str(root)]:
  n=shutil.disk_usage(p).free;j['minimum_free_bytes'][p]=min(j['minimum_free_bytes'].get(p,n),n);assert n>=2*1024**3,'2GiB admission floor'
 save()
def request(row,action,**fields):
 floor();index=len(row['operations']);out=root/(row['name']+'-'+str(index)+'-'+action+'.stdout');err=out.with_suffix('.stderr');auth={}
 if action in ['create','mount']:
  auth={'keyfile':row.get('keyfile'),'passphrase':Path(row['passphrase_file']).read_text() if row.get('passphrase_file') else None}
 body=dict(action=action,volume_type=row['backend'] if action!='unmount' else 'auto',privilege_mode='privileged',**auth,**fields)
 env=dict(os.environ)
 for n in ['LD_PRELOAD','LD_LIBRARY_PATH','LURKER_USERSPACE_DIR','LURKER_FILESYSTEM_HELPER','LURKER_HELPER','LURKER_BACKEND_DIR']:env.pop(n,None)
 with out.open('wb') as a,err.open('wb') as b:
  p=subprocess.Popen([plan['helper'],'run'],stdin=subprocess.PIPE,stdout=a,stderr=b,env=env,start_new_session=True);p.stdin.write(json.dumps(body).encode());p.stdin.close();deadline=time.monotonic()+300
  while p.poll() is None:assert time.monotonic()<deadline,'bounded helper deadline; preserve resources';floor();time.sleep(.2)
 response=json.loads(out.read_bytes());row['operations'].append({'action':action,'exit_code':p.returncode,'strict_full_stdout_json':True,'ok':response['ok'],'stdout':str(out),'stderr':str(err)});save();assert p.returncode==0 and response['ok'],response
 return response
foreign_code=r"""import os,json,errno,stat
from pathlib import Path
cfg=json.loads(CFG);assert os.getuid()==os.geteuid()==65534 and 1300 not in os.getgroups();cap=next(l.strip() for l in open('/proc/self/status') if l.startswith('CapEff:'));assert int(cap.split()[1],16)==0
root=Path(cfg['mountpoint']);ancestors=list(reversed(root.parents));proof=[]
for p in ancestors:
 os.chdir(p);m=os.stat('.');proof.append({'path':str(p),'chdir_succeeded':True,'uid':m.st_uid,'gid':m.st_gid,'mode':oct(stat.S_IMODE(m.st_mode)),'device':m.st_dev,'inode':m.st_ino})
assert (Path(cfg['public_control']).read_bytes()==cfg['public_value'].encode());operations=[]
print(json.dumps({'event':'identity-and-all-ancestors-verified','uid':os.getuid(),'euid':os.geteuid(),'pid':os.getpid(),'cap_effective':cap,'ancestors':proof}),flush=True)
def expect_denial(name,fn):
 try:fn()
 except OSError as e:
  assert e.errno in [errno.EACCES,errno.EPERM],(name,e.errno);operations.append({'operation':name,'errno':e.errno,'outcome':'denied'})
 else:raise AssertionError('UNEXPECTED foreign success: '+name)
def listing():
 with os.scandir(root) as it:list(it)
def read():
 fd=os.open(root/cfg['probe_name'],os.O_RDONLY)
 try:os.read(fd,4096)
 finally:os.close(fd)
def write():
 fd=os.open(root/cfg['probe_name'],os.O_WRONLY|os.O_APPEND)
 try:os.write(fd,b'UNEXPECTED FOREIGN WRITE\n');os.fsync(fd)
 finally:os.close(fd)
def create():
 fd=os.open(root/cfg['foreign_name'],os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
 try:os.write(fd,b'UNEXPECTED FOREIGN CREATE\n');os.fsync(fd)
 finally:os.close(fd)
for name,fn in [('list',listing),('read',read),('write',write),('create',create)]:expect_denial(name,fn)
print(json.dumps({'status':'passed','uid':os.getuid(),'euid':os.geteuid(),'pid':os.getpid(),'gids':os.getgroups(),'cap_effective':cap,'every_plaintext_ancestor_traversed':proof,'public_control_read':True,'operations':operations}))
"""
def original_payload(row,m):
 if not row.get('expected_payload_sha256'):return {}
 hashes={n:digest(m/'Lurker payload'/n) for n in row['expected_payload_sha256']};assert hashes==row['expected_payload_sha256'];assert digest(m/'after-reboot.txt')==row['after_reboot_marker_sha256'];return hashes
def owner_before(row,m,probe,value):
 assert os.geteuid()==1300 and os.path.ismount(m);list(m.iterdir());hashes=original_payload(row,m)
 fd=os.open(m/probe,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
 with os.fdopen(fd,'wb') as f:f.write(value);f.flush();os.fsync(f.fileno())
 assert (m/probe).read_bytes()==value
 v=os.statvfs(m);s=m.stat();return {'status':'passed','actual_uid':os.geteuid(),'list_read_write_create_succeeded':True,'original_appended_payload_sha256':hashes,'probe_sha256':digest(m/probe),'root':{'uid':s.st_uid,'gid':s.st_gid,'mode':oct(stat.S_IMODE(s.st_mode)),'device':s.st_dev,'inode':s.st_ino,'fsid':v.f_fsid}}
def owner_after(row,m,probe,value,foreign_name):
 assert not (m/foreign_name).exists();assert (m/probe).read_bytes()==value;list(m.iterdir());hashes=original_payload(row,m)
 with (m/probe).open('ab') as f:f.write(b'Owner append after foreign refusal.\n');f.flush();os.fsync(f.fileno())
 second=m/(probe+'.owner-after');fd=os.open(second,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
 with os.fdopen(fd,'wb') as f:f.write(b'Owner can still create.\n');f.flush();os.fsync(f.fileno())
 return {'status':'passed','actual_uid':os.geteuid(),'list_read_write_create_succeeded':True,'original_appended_payload_sha256':hashes,'probe_after_sha256':digest(m/probe),'new_file_sha256':digest(second)}
def native_identity(row,m):
 record=h.linux_mount_record(Path('/proc/self/mountinfo').read_text(),m);assert record['mountpoint']==str(m)
 assert 'rw' in record['options'] and 'ro' not in record.get('superblock_options',[])
 if row['backend'] in ['gocryptfs','cryfs','cryptomator']:
  assert record['filesystem'].startswith('fuse');back=h.linux_mount_record(Path('/proc/self/mountinfo').read_text(),Path(row['source']));assert back['filesystem']=='ext4';return {'plaintext':record,'ciphertext_backing':back}
 if row['filesystem']=='ufs2':
  assert record['filesystem'].startswith('fuse')
  code="""import os,json,hashlib
from pathlib import Path
rows=[]
for p in Path('/proc').iterdir():
 if not p.name.isdecimal():continue
 try:exe=os.readlink(p/'exe');args=(p/'cmdline').read_bytes().replace(bytes([0]),b' ').decode(errors='replace')
 except OSError:continue
 if exe=='/usr/local/bin/fuse-ufs' and MOUNT in args:
  rows.append({'pid':int(p.name),'uid':p.stat().st_uid,'exe':exe,'sha256':hashlib.sha256(Path(exe).read_bytes()).hexdigest(),'command':args})
print(json.dumps(rows))
""".replace('MOUNT',repr(str(m)))
  r=subprocess.run(['sudo','-n','/usr/bin/python3','-c',code],capture_output=True,text=True,timeout=10);assert r.returncode==0;r=json.loads(r.stdout);assert len(r)==1 and r[0]['sha256']=='6ca60980b0963fe6f73b17098ba197f9fd77548e855d53fe571017812c9a0e63'
  # Expected native driver identity is checked by the frozen preflight hash below.
  return {'plaintext':record,'driver':r}
 expected={'btrfs':'btrfs','ext4':'ext4','exfat':'exfat','ntfs':'ntfs3'}[row['filesystem']];assert record['filesystem']==expected,record
 return {'plaintext':record}
save();floor();control=public/'public-traversal-control.txt';public_value='Unrelated uid can reach each test parent.\n';assert control.read_text()==public_value
try:
 allrows=[]
 assert plan['retained_fixtures']==[]
 for r in plan['fresh_minimal']:allrows.append(dict(r,name=r['backend']+'-'+r['filesystem'],fixture_kind='fresh-minimal'))
 for data in allrows:
  floor();row=dict(data,operations=[],status='running');j['cases'].append(row);case=root/row['name'];case.mkdir(mode=0o700);d=public/row['name'];d.mkdir(mode=0o711);d.chmod(0o711);m=d/'mount';m.mkdir(mode=0o700);row['mountpoint']=str(m);save()
  if row['fixture_kind']=='fresh-minimal':
   key=case/'binary-key.bin';fd=os.open(key,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
   with os.fdopen(fd,'wb') as f:f.write(b'\0\xff\n\r'+secrets.token_bytes(252));f.flush();os.fsync(f.fileno())
   row.update(source=str(case/'vault.img'),keyfile=str(key),keyfile_sha256=digest(key),passphrase_file=None);save();request(row,'create',target=row['source'],size_gb=row['size_gb'],source_kind='file',cipher='aes',filesystem=row['filesystem'],force=False)
  request(row,'mount',source=row['source'],mountpoint=str(m),tag=None)
  assert os.path.ismount(m);row['native_identity']=native_identity(row,m);save();probe='foreign-uid-owner-'+secrets.token_hex(8)+'.bin';foreign_name=probe+'.foreign-created';value=('Owner '+row['name']+' permission probe.\n').encode();row['probe_name']=probe;row['foreign_name']=foreign_name
  row['owner_before']=h.bounded_payload_call(lambda:owner_before(row,m,probe,value),30);save()
  cfg={'mountpoint':str(m),'public_control':str(control),'public_value':public_value,'probe_name':probe,'foreign_name':foreign_name};code=foreign_code.replace('CFG',repr(json.dumps(cfg)));out=case/'foreign.stdout';err=case/'foreign.stderr'
  with out.open('wb') as a,err.open('wb') as b:
   p=subprocess.Popen(['sudo','-n','-u','nobody','/usr/bin/python3','-'],stdin=subprocess.PIPE,stdout=a,stderr=b,start_new_session=True);row['foreign_worker']={'supervisor_pid':p.pid,'remaining':True,'stdout':str(out),'stderr':str(err)};save();p.stdin.write(code.encode());p.stdin.close();deadline=time.monotonic()+30
   while p.poll() is None:
    if time.monotonic()>=deadline:raise RuntimeError('Foreign subprocess timeout/unknown: preserve mount/backend/resources and exact worker; no automatic cleanup')
    floor();time.sleep(.1)
  row['foreign_worker'].update(remaining=False,exit_code=p.returncode);events=[json.loads(l) for l in out.read_text().splitlines() if l.startswith('{')];row['foreign_events']=events;save();assert p.returncode==0,'Foreign probe failed; preserve receipt and source';row['foreign']=events[-1];assert len(row['foreign']['operations'])==4;save();row['owner_after']=h.bounded_payload_call(lambda:owner_after(row,m,probe,value,foreign_name),30);save()
  request(row,'unmount',target=str(m));assert not os.path.ismount(m);row.update(status='passed',mount_remaining=False);save()
 j.update(status='passed',finished=time.time());save();print(json.dumps({'status':'passed','cases':len(j['cases']),'receipt':str(root/'result-ufs2-v2.json')}))
except BaseException as e:
 j.update(status='failed',error=repr(e),traceback=traceback.format_exc())
 if 'row' in globals():
  row['status']='failed';row['error']=repr(e)
  if hasattr(e,'worker'):row['payload_worker']=e.worker
  if os.path.ismount(row['mountpoint']) and not row.get('payload_worker',{}).get('remaining') and not row.get('foreign_worker',{}).get('remaining'):
   try:request(row,'unmount',target=row['mountpoint'])
   except BaseException as close_error:row['normal_close_error']=repr(close_error)
  row['mount_remaining']=os.path.ismount(row['mountpoint'])
 save();raise
