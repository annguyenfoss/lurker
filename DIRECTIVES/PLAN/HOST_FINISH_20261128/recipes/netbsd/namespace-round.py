"""Six CGD + five healthy CryFS namespace supplements; phase-A release required.

No physical/finished rows, force, full payload recopy, hook or reboot. Root must
release this controller after the exact prior ZFS phase-A receipt passes and idle gates pass.
Historical source: namespace-round.py SHA256
3aae85f7729af29944366f573433f84e396f5d9efabd9c4ce65012c2f5110c49.
Run 03 repeats the supplements after original-fixture ZFS, correcting ordering; installed product stays 8e09ac8.
"""
import hashlib,importlib.util,json,os,pathlib,pwd,secrets,shutil,stat,subprocess,sys,time,uuid
D=pathlib.Path('/srv/lurker-lkl-native-20261127/namespace-supplement-03-20261128')
T=pathlib.Path('/tmp/lurker-namespace-03-20261128')
U=pathlib.Path('/srv/lurker-lkl-native-20261127/namespace-user-03-20261128')
OLD=pathlib.Path('/home/adjutant/.cache/lurker/native-fresh-20261127-netbsd/installed-8e09ac8-matrix')
P=pathlib.Path('/opt/lurker-native-fresh-20261127-netbsd/installed-8e09ac8');B=P/'bin/lurker'
R=pathlib.Path('/var/tmp/lurker-native-fresh-20261127-netbsd');REG=pathlib.Path('/var/run/lurker-bsd')
PHASE_A=pathlib.Path('/srv/lurker-lkl-native-20261127/host-finish-20261128-zfs-03/phase-A.json')
REBOOT=PHASE_A.with_name('reboot-finish.json')
HARNESS=pathlib.Path(__file__).with_name('test-filesystem-cli.py')
FS=['ufs1','ufs2','ext4','hammer2','ntfs','exfat'];r={'pid':os.getpid(),'scope':'only missing namespace operations;6CGD+5CryFS','status':'running','operations':[],'cases':[]}
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
def trusted(p):
 for item in [p,*p.parents]:
  st=os.lstat(item);assert not stat.S_ISLNK(st.st_mode) and st.st_uid==0 and not st.st_mode&0o022,item
def release_gate():
 trusted(PHASE_A)
 proof=json.loads(PHASE_A.read_text())
 assert proof['status']=='passed-phaseA-closed-nohook-reboot'
 assert proof['current_identity']['source']=='/srv/lurker-lkl-native-20261127/zfs-cgd-shutdown-config-proof-20261127/vault.img'
 assert proof['current_identity']['source_metadata']['inode']==203920
 assert proof['current_identity']['pool_guid']=='4204438331015295971'
 assert len(proof['mismatch_controls'])==len(set(proof['mismatch_controls']))==14
 assert proof['actual_core_flock_gate']['worker_alive_while_parent_holds_lock']
 assert proof['actual_core_flock_gate']['mount_unchanged_while_lock_held']
 assert proof['hook_absent'] is True
 trusted(REBOOT);reboot=json.loads(REBOOT.read_text())
 assert reboot['status']=='passed-configured-encrypted-CGD-shutdown-reboot-no-force' and reboot['hook_restored_absent']
 return {'path':str(PHASE_A),'sha256':sha(PHASE_A),'status':proof['status'],'reboot':{'path':str(REBOOT),'sha256':sha(REBOOT),'status':reboot['status']},'fixture':'Retained original source inode 203920 and pool GUID 4204438331015295971 completed phase A and dependent configured reboot after separately authorized recovery.'}

def meta(p):
 s=os.lstat(p);return dict(device=s.st_dev,inode=s.st_ino,uid=s.st_uid,gid=s.st_gid,mode=stat.S_IMODE(s.st_mode),size=s.st_size)
def save():
 tmp=D/'result.json.tmp';tmp.write_text(json.dumps(r,indent=2)+'\n');os.chmod(tmp,0o600)
 with open(tmp,'rb') as f:os.fsync(f.fileno())
 tmp.replace(D/'result.json')
def cmd(a):
 p=subprocess.run(list(map(str,a)),capture_output=True,text=True,timeout=30);q=dict(argv=list(map(str,a)),rc=p.returncode,stdout=p.stdout,stderr=p.stderr);r['operations'].append(q);save();assert p.returncode==0,q;return q['stdout']
def native(m):return json.loads(cmd([D/'mount-identity',m]))
def idle():
 c=cmd(['/sbin/cgdconfig','-lv']);v=cmd(['/usr/sbin/vndconfig','-l']);assert all('not in use' in x for x in c.splitlines()+v.splitlines())
def user_call(target,function):
 before=native(target)
 def child():
  os.setgroups([1300]);os.setgid(1300);os.setuid(1300);assert os.getuid()==os.geteuid()==1300 and os.path.ismount(target)
  return function()
 value=h.bounded_payload_call(child,60);after=native(target);assert before==after;return {'native_before':before,'native_after':after,'result':value}
def outer_cli(action,operands,secret,C,kind='cgd'):
 old=os.environ.get('SUDO_UID');os.environ['SUDO_UID']='1300'
 try:
  log=C/(action+'-'+str(time.time_ns())+'.log');q=h.terminal([str(B),action,'--type',kind,'--color=never',*map(str,operands)],secret,180,log)
 finally:
  if old is None:os.environ.pop('SUDO_UID',None)
  else:os.environ['SUDO_UID']=old
 r['operations'].append({'kind':kind,'action':action,'operands':list(map(str,operands)),'log':str(log),**q});save();assert q['exit_code']==0 and not q['timed_out']
def inner_cli(action,operands,secret,kind='cryfs'):
 log=U/('cli-'+str(time.time_ns())+'.log')
 def child():
  who=pwd.getpwuid(1300);os.setgroups([1300]);os.setgid(1300);os.setuid(1300)
  os.environ.update(HOME=who.pw_dir,USER=who.pw_name,LOGNAME=who.pw_name,TMPDIR=str(U/'tmp'),LURKER_BACKEND_DIR=str(P/'libexec/lurker/backends'),PATH='/usr/pkg/bin:/usr/pkg/sbin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin')
  return {'uid':os.getuid(),'euid':os.geteuid(),**h.terminal([str(B),action,'--type',kind,'--color=never',*map(str,operands)],secret,120,log)}
 q=h.bounded_payload_call(child,150);r['operations'].append({'kind':kind,'action':action,'operands':list(map(str,operands)),'log':str(log),**q});save()
 if action=='unmount' and q['exit_code']==1 and not q['timed_out'] and 'Incomplete NetBSD process birth identity; preserve its session.' in log.read_text():
  assert native(operands[0])['target']!=str(operands[0]),'inner mount must already be absent'
  r.setdefault('natural_exit_close_continuations',[]).append({'first_log':str(log),'reason':'Native user area can disappear before zombie state; preserve refusal and retry normal CLI after mount absence, never infer death from query failure.'});save()
  log=U/('cli-'+str(time.time_ns())+'.log');q=h.bounded_payload_call(child,150)
  r['operations'].append({'kind':kind,'action':action,'operands':list(map(str,operands)),'log':str(log),'continuation':'one normal retry after incomplete birth observation',**q});save()
 assert q['uid']==q['euid']==1300 and q['exit_code']==0 and not q['timed_out']
def seed(target,name,body):
 def child():
  fd=os.open(target/name,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
  with os.fdopen(fd,'wb') as f:f.write(body);f.flush();os.fsync(f.fileno())
  ns.syncdir(target)
  return {'uid':os.getuid(),'euid':os.geteuid(),'name':name,'sha256':ns.digest(target/name)}
 return user_call(target,child)
def namespace(target,name,protected,remove):
 return user_call(target,lambda:(ns.remove_unique if remove else ns.check)(target,name,protected))
def outer_identity(source,target,filesystem):
 records=[json.loads(x.read_text()) for x in REG.glob('*.json')]
 matched=[s for s in records if s.get('source')==str(source)];assert len(matched)==1;s=matched[0];mapped=s['mapped'];assert mapped.startswith('/dev/cgd') and mapped.endswith('d')
 identity=native(target);assert os.path.ismount(target) and target.stat().st_uid==1300 and target.stat().st_mode&0o777==0o700
 raw='/dev/r'+mapped.removeprefix('/dev/');inner=raw[:-1]+'a'
 if filesystem in ['ufs1','ufs2']:
  assert identity['type']=='ffs' and identity['source']==mapped
  superblock=cmd(['/usr/sbin/dumpfs','-s',raw]);assert ('format\tFFSv1' if filesystem=='ufs1' else 'format\tFFSv2') in superblock
 elif filesystem=='ext4':
  assert identity['type'].startswith('puffs|') and mapped[:-1]+'a' in identity['type']
  superblock=cmd(['/usr/pkg/sbin/dumpe2fs','-h',inner]);assert '0xEF53' in superblock and 'extent' in superblock
 else:
  fd=os.open(inner,os.O_RDONLY|os.O_NONBLOCK|os.O_NOFOLLOW)
  try:head=os.pread(fd,512,0)
  finally:os.close(fd)
  expected={'ntfs':b'NTFS    ','exfat':b'EXFAT   '}
  if filesystem in expected:assert head[3:11]==expected[filesystem] and identity['type'].startswith('puffs|')
  else:assert filesystem=='hammer2' and head[:8]==bytes.fromhex('11201705324d4148') and identity['type']=='hammer2' and identity['source']==mapped[:-1]+'a@DATA'
 return {'native':identity,'core_session_id':s['id'],'mapped':mapped,'backing':s['backing'],'source_metadata':meta(source)}
def clone(old,new):
 fd=os.open(old,os.O_RDONLY|os.O_NOFOLLOW);before=os.fstat(fd);hcopy=hashlib.sha256();out=os.open(new,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
 try:
  with os.fdopen(out,'wb') as f:
   while True:
    b=os.read(fd,1024*1024)
    if not b:break
    hcopy.update(b);f.write(b)
   f.flush();os.fsync(f.fileno())
  after=os.fstat(fd);assert (before.st_dev,before.st_ino,before.st_size,before.st_mtime_ns)==(after.st_dev,after.st_ino,after.st_size,after.st_mtime_ns)
 finally:os.close(fd)
 os.chown(new,1300,1300);os.chmod(new,0o600);assert sha(new)==hcopy.hexdigest()
 return {'original':str(old),'original_metadata':meta(old),'copy':str(new),'sha256':hcopy.hexdigest(),'original_preserved':True}
policy=None
try:
 assert os.getuid()==0 and sys.flags.optimize==0 and sha(B)=='29c16368727ff1d776c9d32d133af85142ff8288cb83808ccc86327209ab1ba7'
 r['phase_A_release']=release_gate()
 assert not os.path.lexists('/etc/rc.shutdown.final') and not os.path.lexists('/etc/rc.shutdown.local')
 for path,want in [(B,'29c16368727ff1d776c9d32d133af85142ff8288cb83808ccc86327209ab1ba7'),(HARNESS,'540a21224474a8be240a314bb4dae67eaf1011434a5eec446b586bad586a50a1'),(D/'namespace_ops.py','52e75304efc3a1d47701e502a4d3b8972a1dc2419613bd6088babdc7ab070b36'),(D/'mount-identity','42f0f6955f8a96ab26685525ce3502c84b2e1ecbcd0f7e6f883657b6c1868de9')]:
  trusted(path);assert sha(path)==want
 for name,path in [('h',HARNESS),('ns',D/'namespace_ops.py')]:
  p=os.lstat(path);assert stat.S_ISREG(p.st_mode) and p.st_uid==0 and not p.st_mode&0o022
  spec=importlib.util.spec_from_file_location(name,path);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);globals()[name]=module
 resume=sys.argv[1:]==['--resume-ntfs-close']
 resume_ufs1=sys.argv[1:]==['--resume-ufs1-detached-close']
 assert not sys.argv[1:] or resume or resume_ufs1
 if resume_ufs1:
  prior=D/'result-first-attempt.json';assert not prior.exists();prior.write_bytes((D/'result.json').read_bytes());r=json.loads(prior.read_text())
  assert r['status']=='failed-preserved-stop-no-autocleanup' and len(r['cases'])==1
  row=r['cases'][0];assert row['filesystem']=='ufs1' and row['CGD_status']=='passed' and 'CryFS_remove' in row and 'CryFS_reopen_absence' not in row
  r['first_attempt']={'path':str(prior),'sha256':sha(prior),'status':r['status'],'error':r.pop('error')};r['status']='resuming-ufs1-natural-exit-close';r.pop('policy_restoration_pending',None);policy=r['policy_before'];save()
  C=D/'ufs1';V=pathlib.Path(row['source']);outer=T/'ufs1/outer';inner=T/'ufs1/inner'
  assert outer_identity(V,outer,'ufs1')==row['reopened_identity']
  key=(C/'cryfs-password').read_text().strip();secret=(C/'fixture-password').read_text().strip()
  assert native(inner)['target']!=str(inner)
  failed=[x for x in r['operations'] if x.get('kind')=='cryfs'][-1];assert 'Incomplete NetBSD process birth identity; preserve its session.' in pathlib.Path(failed['log']).read_text()
  inner_cli('unmount',[inner],key)
  previous_mount=[x for x in r['operations'] if x.get('kind') in ['cryfs','auto'] and x.get('action')=='mount' and len(x.get('operands',[]))==2 and x['operands'][1]==str(inner)][-1]
  vault=pathlib.Path(previous_mount['operands'][0]);inner_cli('mount',[vault,inner],key,'auto')
  result=row['CryFS_remove']['result'];row['CryFS_reopen_absence']=namespace(inner,result['absent'],result['protected_sha256'],False);inner_cli('unmount',[inner],key);row['CryFS_status']='passed'
  result=row['CGD_remove']['result'];row['protected_outer_final']=namespace(outer,result['absent'],result['protected_sha256'],False);outer_cli('unmount',[outer],secret,C);idle()
  row['closed_source_sha256']=sha(V);params=pathlib.Path(str(V)+'.cgdparams');row['params_sha256']=sha(params);row['status']='passed';save()
  assert meta(V)==row['initial_identity']['source_metadata'];V.unlink();params.unlink();ns.syncdir(C);row['successful_fixture_reclaimed']=True;save();FS=FS[1:]
 elif resume:
  prior=D/'result-first-attempt.json';trusted(prior)
  assert sha(prior)=='5d90524c6853edf5faddbfa54fb9abedc4c6f3007a5bebd56f1ca06e706f401d'
  r=json.loads(prior.read_text());assert r['status']=='failed-preserved-stop-no-autocleanup'
  assert [x['filesystem'] for x in r['cases']]==FS[:-1]
  assert all(x['status']=='passed' for x in r['cases'][:-1])
  row=r['cases'][-1];assert row['CGD_status']==row['CryFS_status']=='passed' and 'protected_outer_final' in row
  r['first_attempt']={'path':str(prior),'sha256':sha(prior),'status':r['status'],'error':r.pop('error')}
  r['status']='resuming-normal-ntfs-close';r.pop('policy_restoration_pending',None);policy=r['policy_before']
  assert cmd(['/sbin/sysctl','-n','vfs.generic.usermount']).strip()=='1'
  node=pathlib.Path('/dev/putter');assert node.stat().st_ino==policy['node']['inode'] and node.stat().st_rdev==policy['rdev']
  assert (node.stat().st_uid,node.stat().st_gid,stat.S_IMODE(node.stat().st_mode))==(0,1300,0o660)
  C=D/'ntfs';V=pathlib.Path(row['source']);outer=T/'ntfs/outer'
  assert outer_identity(V,outer,'ntfs')==row['reopened_identity']
  q=cmd(['/usr/bin/fstat','-f',outer]);assert len(q.splitlines())==1,'owned backing still has a listed consumer'
  result=row['protected_outer_final']['result'];row['before_close_continuation']=namespace(outer,result['absent'],result['protected_sha256'],False)
  secret=(C/'fixture-password').read_text().removesuffix('\n');outer_cli('unmount',[outer],secret,C);idle()
  row['normal_close_continuation']='passed after prior failed busy close; first failure retained'
  row['closed_source_sha256']=sha(V);row['params_sha256']=sha(pathlib.Path(str(V)+'.cgdparams'));row['status']='passed';save()
  FS=['exfat']
  assert meta(T)['uid']==0 and meta(T)['mode']==0o711 and meta(U)['uid']==1300 and meta(U)['mode']==0o700
 elif not resume_ufs1:
  assert not T.exists() and not U.exists();T.mkdir(mode=0o711);os.chmod(T,0o711);U.mkdir(mode=0o700);os.chown(U,1300,1300);(U/'tmp').mkdir(mode=0o700);os.chown(U/'tmp',1300,1300)
 idle();r['before_mounts']=cmd(['/sbin/mount']);assert len(r['before_mounts'].splitlines())==4
 node=pathlib.Path('/dev/putter')
 if policy is None:policy={'usermount':cmd(['/sbin/sysctl','-n','vfs.generic.usermount']).strip(),'node':meta(node),'rdev':node.stat().st_rdev};r['policy_before']=policy;save()
 os.chown(node,0,1300);os.chmod(node,0o660);cmd(['/sbin/sysctl','-w','vfs.generic.usermount=1'])
 payload=h.load_payload(R/'payload');body=payload['bitcoin.pdf'][:65536]+payload['page.txt']
 for filesystem in FS:
  idle();required=(1280 if filesystem=='hammer2' else (256 if filesystem in ['ntfs','exfat'] else 128))*1024**2;assert shutil.disk_usage(D).free>required+512*1024**2
  C=D/filesystem;C.mkdir(mode=0o700);V=C/'outer.img';case=T/filesystem;case.mkdir(mode=0o711);os.chmod(case,0o711);outer=case/'outer';outer.mkdir(mode=0o700);os.chown(outer,1300,1300)
  row={'filesystem':filesystem,'status':'running','source':str(V)};r['cases'].append(row);save()
  if filesystem in ['ntfs','exfat']:
   original=OLD/('container-'+filesystem);row['clones']=[clone(original/'backing.img',V),clone(original/'backing.img.cgdparams',pathlib.Path(str(V)+'.cgdparams'))];secret=(original/'backing-password').read_text().removesuffix('\n')
   protected={'Lurker payload/'+n:hashlib.sha256(b).hexdigest() for n,b in payload.items()};protected['Lurker payload/page.txt']=hashlib.sha256(payload['page.txt']+h.APPEND).hexdigest();protected['Lurker payload/second.txt']=hashlib.sha256(h.SECOND).hexdigest()
  else:
   secret=secrets.token_urlsafe(32);outer_cli('create',['--filesystem',filesystem,V,'1.25' if filesystem=='hammer2' else '0.125'],secret,C);protected={}
  (C/'fixture-password').write_text(secret+'\n');os.chmod(C/'fixture-password',0o600);outer_cli('mount',[V,outer],secret,C,'auto');row['initial_identity']=outer_identity(V,outer,filesystem)
  if not protected:
   marker='.namespace-protected-'+uuid.uuid4().hex;row['protected_seed']=seed(outer,marker,body);protected={marker:hashlib.sha256(body).hexdigest()};outer_cli('unmount',[outer],secret,C);outer_cli('mount',[V,outer],secret,C,'auto');row['baseline_reopened_identity']=outer_identity(V,outer,filesystem)
  name='.namespace-delete-'+uuid.uuid4().hex;row['CGD_remove']=namespace(outer,name,protected,True);outer_cli('unmount',[outer],secret,C);outer_cli('mount',[V,outer],secret,C,'auto');row['reopened_identity']=outer_identity(V,outer,filesystem);row['CGD_reopen_absence']=namespace(outer,name,protected,False);row['CGD_status']='passed';save()
  if filesystem!='exfat':
   vault=outer/('.namespace-cryfs-'+uuid.uuid4().hex);inner=case/'inner';inner.mkdir(mode=0o700);os.chown(inner,1300,1300);key=secrets.token_urlsafe(32);(C/'cryfs-password').write_text(key+'\n');os.chmod(C/'cryfs-password',0o600)
   inner_cli('create',[vault],key);inner_cli('mount',[vault,inner],key);m=native(inner);assert m['owner']==1300 and m['source']=='/dev/puffs' and m['type'].startswith('puffs|cryfs@')
   marker='.namespace-protected-'+uuid.uuid4().hex;row['CryFS_seed']=seed(inner,marker,body);inner_protected={marker:hashlib.sha256(body).hexdigest()};inner_cli('unmount',[inner],key);inner_cli('mount',[vault,inner],key,'auto')
   name2='.namespace-delete-'+uuid.uuid4().hex;row['CryFS_remove']=namespace(inner,name2,inner_protected,True);inner_cli('unmount',[inner],key);inner_cli('mount',[vault,inner],key,'auto');row['CryFS_reopen_absence']=namespace(inner,name2,inner_protected,False);inner_cli('unmount',[inner],key);row['CryFS_status']='passed'
  else:row['CryFS_status']='excluded-known-native-hardlink-publication-ENOSYS'
  row['protected_outer_final']=namespace(outer,name,protected,False)
  try:outer_cli('unmount',[outer],secret,C)
  except AssertionError:
   failed=r['operations'][-1]
   assert filesystem=='ntfs' and failed.get('exit_code')==1 and not failed['timed_out']
   assert 'Device busy' in pathlib.Path(failed['log']).read_text()
   assert outer_identity(V,outer,'ntfs')==row['reopened_identity']
   consumers=cmd(['/usr/bin/fstat','-f',outer]);assert len(consumers.splitlines())==1
   row['first_busy_close']={'operation':failed,'native_control':'/srv/lurker-lkl-native-20261127/ntfs-close-diagnosis-03/native.json','native_control_sha256':sha(pathlib.Path('/srv/lurker-lkl-native-20261127/ntfs-close-diagnosis-03/native.json')),'fstat':consumers}
   control=json.loads(pathlib.Path(row['first_busy_close']['native_control']).read_text());assert control['status']=='completed-diagnosis' and control['first_close_rc']==1 and control['retry_rc']==0
   row['protected_before_normal_retry']=namespace(outer,name,protected,False);outer_cli('unmount',[outer],secret,C);row['normal_close_continuation']='one normal CLI retry after matched native EBUSY; initial failure retained';save()
  idle();row['closed_source_sha256']=sha(V);row['params_sha256']=sha(pathlib.Path(str(V)+'.cgdparams'));row['status']='passed';save()
  if filesystem in ['ufs1','ufs2','ext4','hammer2']:
   # These new minimal fixtures have fully passed. Reclaim only their exact
   # closed files to preserve the 512 MiB reserve; retain every failed case,
   # the original NTFS/exFAT fixtures and their diagnostic clones.
   assert meta(V)==row['initial_identity']['source_metadata'] and sha(V)==row['closed_source_sha256']
   params=pathlib.Path(str(V)+'.cgdparams');assert sha(params)==row['params_sha256']
   V.unlink();params.unlink();ns.syncdir(C);row['successful_fixture_reclaimed']=True;save()
  print('PASS',filesystem,flush=True)
 r['status']='passed-six-CGD-five-CryFS-namespace-supplements'
except BaseException as error:r.update(status='failed-preserved-stop-no-autocleanup',error=repr(error))
finally:
 r['final_mounts']=cmd(['/sbin/mount'])
 if policy is not None:
  if r['status'].startswith('passed-') and not any(' on '+str(T)+'/' in x for x in r['final_mounts'].splitlines()):
   n=pathlib.Path('/dev/putter');assert n.stat().st_rdev==policy['rdev'] and n.stat().st_ino==policy['node']['inode'];os.chown(n,policy['node']['uid'],policy['node']['gid']);os.chmod(n,policy['node']['mode']);cmd(['/sbin/sysctl','-w','vfs.generic.usermount='+policy['usermount']]);r['policy_restored']=True
  else:r['policy_restoration_pending']='preserved until owned storage/consumers terminal; no forced teardown'
 save();print(json.dumps({'status':r['status'],'receipt':str(D/'result.json'),'error':r.get('error')}),flush=True)
raise SystemExit(0 if r['status'].startswith('passed-') else 1)
