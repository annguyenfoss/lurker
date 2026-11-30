"""Original-fixture continuation after explicitly authorized recovery; reviewed v4 controls."""
import copy,fcntl,hashlib,importlib.util,json,os,pathlib,re,selectors,secrets,stat,subprocess,sys,time,uuid
D=pathlib.Path('/srv/lurker-lkl-native-20261127/host-finish-20261128-zfs-03')
ORIGINAL=pathlib.Path('/srv/lurker-lkl-native-20261127/zfs-cgd-shutdown-config-proof-20261127')
M=pathlib.Path('/tmp/lurker-zfs-cgd-sd-20261127');V=ORIGINAL/'vault.img';PARAMS=ORIGINAL/'vault.img.cgdparams'
PREFIX=pathlib.Path('/opt/lurker-native-fresh-20261127-netbsd/installed-8e09ac8');B=PREFIX/'bin/lurker'
C=pathlib.Path(__file__).parent
R=pathlib.Path('/var/tmp/lurker-native-fresh-20261127-netbsd');REG=pathlib.Path('/var/run/lurker-bsd')
RECEIPT='phase-A.json'
r={'pid':os.getpid(),'utc':time.time(),'scope':'retained original inode203920 GUID4204438331015295971 phaseA after authorized recovery; no hook/reboot/physical','status':'running','operations':[]}
busy=None
class AliasReview(Exception):pass
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for data in iter(lambda:f.read(1024*1024),b''):h.update(data)
 return h.hexdigest()
def metadata(p):
 s=os.lstat(p);return dict(device=s.st_dev,inode=s.st_ino,uid=s.st_uid,gid=s.st_gid,mode=stat.S_IMODE(s.st_mode),kind=stat.S_IFMT(s.st_mode),size=s.st_size)
def syncdir(p):
 fd=os.open(p,os.O_RDONLY|os.O_DIRECTORY)
 try:os.fsync(fd)
 finally:os.close(fd)
def write_json(p,value):
 t=p.with_suffix('.tmp');fd=os.open(t,os.O_WRONLY|os.O_CREAT|os.O_TRUNC|os.O_NOFOLLOW,0o600)
 with os.fdopen(fd,'w') as f:json.dump(value,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
 t.replace(p);syncdir(p.parent)
def save():write_json(D/RECEIPT,r)
def cmd(argv,good=True):
 p=subprocess.run(list(map(str,argv)),capture_output=True,text=True,timeout=30)
 q=dict(argv=list(map(str,argv)),rc=p.returncode,stdout=p.stdout,stderr=p.stderr);r['operations'].append(q);save()
 if good:assert p.returncode==0,q
 return q
def cli(action,operands,kind='cgd'):
 old=os.environ.get('SUDO_UID');os.environ['SUDO_UID']='1300'
 try:q=h.terminal([str(B),action,'--type',kind,'--color=never',*map(str,operands)],secret,180,D/('%s-%d.log'%(action,time.time_ns())))
 finally:
  if old is None:os.environ.pop('SUDO_UID',None)
  else:os.environ['SUDO_UID']=old
 r['operations'].append({'cli_action':action,'kind':kind,'operands':list(map(str,operands)),**q});save();assert q['exit_code']==0 and not q['timed_out'],q
def native_mount():return json.loads(cmd([C/'mount-identity',M])['stdout'])
def lock_registry():
 fd=os.open(REG/'lock',os.O_RDWR|os.O_NOFOLLOW);s=os.fstat(fd)
 assert s.st_uid==0 and stat.S_IMODE(s.st_mode)==0o600 and stat.S_ISREG(s.st_mode)
 fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB);return fd
def capture():
 fd=lock_registry()
 try:
  found=[]
  for path in REG.glob('*.json'):
   st=os.lstat(path);assert stat.S_ISREG(st.st_mode) and st.st_uid==0 and stat.S_IMODE(st.st_mode)==0o600
   data=path.read_bytes();s=json.loads(data)
   if s.get('source')==str(V):found.append((path,data,s))
  assert len(found)==1
  path,data,s=found[0];assert s['version']==1 and s['backend']=='cgd' and s.get('physical') is None
  cn=re.fullmatch(r'/dev/cgd([0-7])d',s['mapped']);vn=re.fullmatch(r'/dev/vnd([0-3])d',s['backing']);assert cn and vn
  chain=json.loads(cmd([C/'cgd-chain-probe',cn[1],vn[1]])['stdout']);mount=native_mount();pool=s['mounted']['source'];assert re.fullmatch(r'lurker_[A-Za-z0-9_-]+',pool)
  assert s['mounted']['target']==str(M) and mount['source']==pool and mount['target']==str(M) and mount['type']=='zfs'
  e={'source':str(V),'source_metadata':metadata(V),'params':str(PARAMS),'params_metadata':metadata(PARAMS),'params_sha256':sha(PARAMS),'profile':w.PROFILE,'session_file':str(path),'session_sha256':hashlib.sha256(data).hexdigest(),'chain':chain,'pool':pool,'pool_guid':cmd(['/sbin/zpool','get','-Hp','-o','value','guid',pool])['stdout'].strip(),'pool_vdev':'/dev/cgd%sa'%cn[1],'pool_vdev_metadata':chain['nodes']['inner_cgd'],'mount':mount,'cgd-chain-probe_sha256':sha(D/'cgd-chain-probe'),'mount-identity_sha256':sha(D/'mount-identity')}
  w.params_profile(PARAMS.read_bytes());r['current_identity']=e;r['actual_core_session']={'path':str(path),'metadata':metadata(path),'sha256':e['session_sha256'],'record':s}
  directory=REG/('zfs-'+pool);adfd=os.open(directory,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
  blockfd=None
  try:
   node=os.stat(e['pool_vdev'],follow_symlinks=False);assert stat.S_ISBLK(node.st_mode)
   e['import_alias']={'path':str(directory/'device'),'target':os.readlink('device',dir_fd=adfd),'directory':w.alias_node_metadata(os.fstat(adfd)),'link':w.alias_node_metadata(os.stat('device',dir_fd=adfd,follow_symlinks=False)),'node':w.alias_node_metadata(node)}
   alias=w.verify_import_alias(e)
  finally:
   if blockfd is not None:os.close(blockfd)
   os.close(adfd)
  status=cmd(['/sbin/zpool','status',pool])['stdout'];w.status_topology(status,pool,alias['path'])
  r['actual_zpool_status']=status;r['current_identity']=e;r.setdefault('captured_identities',[]).append(copy.deepcopy(e));save();write_json(D/'identity.json',e)
  return e
 finally:fcntl.flock(fd,fcntl.LOCK_UN);os.close(fd)
def user_call(function):
 before=native_mount()
 def child():
  os.setgroups([1300]);os.setgid(1300);os.setuid(1300);assert os.getuid()==os.geteuid()==1300 and os.path.ismount(M)
  return function()
 value=h.bounded_payload_call(child,60);after=native_mount();assert before==after
 return {'native_before':before,'native_after':after,'result':value}
def payload(phase):
 return user_call(lambda:{'uid':os.getuid(),'euid':os.geteuid(),**h.payload_phase(M,expected,phase)})
def namespace(which,protected):
 function=ns.remove_unique if which=='remove' else ns.check
 return user_call(lambda:function(M,r['namespace_relative'],protected))
def worker(expected_status,held_core_lock=None):
 log=D/('worker-%d.log'%time.time_ns());out=open(log,'x');os.chmod(log,0o600)
 p=subprocess.Popen(['/usr/pkg/bin/python3.14',str(C/'export-cgd-worker.py')],stdout=out,stderr=subprocess.STDOUT,start_new_session=True)
 row={'pid':p.pid,'log':str(log),'birth':cmd(['/bin/ps','-ww','-p',str(p.pid),'-o','pid,ppid,pgid,uid,lstart,args'])};r.setdefault('workers',[]).append(row);save()
 if held_core_lock is not None:
  try:
   time.sleep(.6);held=os.fstat(held_core_lock)
   row['actual_core_flock_gate']={'device':held.st_dev,'inode':held.st_ino,'worker_alive_while_parent_holds_lock':p.poll() is None,'mount_unchanged_while_lock_held':native_mount()==r['current_identity']['mount'],'held_seconds':.6};save()
  finally:fcntl.flock(held_core_lock,fcntl.LOCK_UN)  # caller remains sole FD closer
 deadline=time.monotonic()+20
 while p.poll() is None:
  if time.monotonic()>deadline:row['deadline_exceeded']='guardian retained; no kill/cleanup/reboot';r['status']='waiting-owned-guardian-actual-terminal';save()
  time.sleep(.1)
 row['returncode']=p.wait();out.close();lines=log.read_text().splitlines();brief=json.loads(lines[-1]);receipt=json.loads(pathlib.Path(brief['receipt']).read_text());row['receipt']=brief['receipt'];row['receipt_sha256']=sha(brief['receipt']);row['status']=receipt['status'];save()
 assert receipt['status']==expected_status and row['returncode']==(0 if expected_status=='exported' else 1)
 assert not receipt['live_owned_children'] and not receipt['open_capture_streams'] and receipt['all_children_terminal_before_lock_release'] is True and receipt['registry_lock']['held'] is False
 assert all(z['status']=='terminal' and all(v['eof'] is True for v in z['capture'].values()) for z in receipt['operations'])
 return receipt
def release_owned_busy():
 global busy
 if busy is None:return
 child=busy;note={'pid':child.pid,'authority':'same direct unreaped Popen; normal R release only, no signal/storage cleanup','errors':[]};r.setdefault('busy_releases',[]).append(note)
 try:
  if child.poll() is None:child.stdin.write(b'R');child.stdin.flush()
 except BaseException as error:note['errors'].append(repr(error))
 deadline=time.monotonic()+10;reported=False
 # Never lose the normal-release channel or reap authority on a failed assertion.
 while child.poll() is None:
  if time.monotonic()>deadline and not reported:
   r['status']='waiting-owned-busy-consumer-terminal-no-storage-cleanup';note['deadline_exceeded']=True;reported=True
   try:save()
   except BaseException as error:note['errors'].append(repr(error))
  try:time.sleep(.1)
  except BaseException as error:note['errors'].append(repr(error))
 note['terminal_rc']=child.wait();busy=None
 try:save()
 except BaseException as error:note['errors'].append(repr(error))
 return note
def trusted(path):
 for item in [path,*path.parents]:
  st=os.lstat(item);assert not stat.S_ISLNK(st.st_mode) and st.st_uid==0 and not st.st_mode&0o022,item

def load_modules():
 for path,want in [(B,'29c16368727ff1d776c9d32d133af85142ff8288cb83808ccc86327209ab1ba7'),(C/'test-filesystem-cli.py','540a21224474a8be240a314bb4dae67eaf1011434a5eec446b586bad586a50a1'),(C/'export-cgd-worker.py','255b3900246b9ba5cddf4d5d0bd8ad7c0615605e75f428d5895cb1b7eec28268'),(C/'namespace_ops.py','52e75304efc3a1d47701e502a4d3b8972a1dc2419613bd6088babdc7ab070b36'),(C/'cgd-chain-probe','7cb5ce8a88c676756642012cb0586061155a025aa920206869d1d081b5aeccd9'),(C/'mount-identity','42f0f6955f8a96ab26685525ce3502c84b2e1ecbcd0f7e6f883657b6c1868de9')]:
  trusted(path);assert sha(path)==want,path
 for name,path in [('h',C/'test-filesystem-cli.py'),('w',C/'export-cgd-worker.py'),('ns',C/'namespace_ops.py')]:
  trusted(path)
  spec=importlib.util.spec_from_file_location(name,path);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);globals()[name]=module

def resume_original():
 global secret
 assert json.loads(pathlib.Path('/tmp/lurker-matrix-1300/active-job/owner.json').read_text())['session']=='netbsd-finish-20261128-03'
 assert V.stat().st_ino==203920 and PARAMS.stat().st_ino==203921
 assert sha(PARAMS)=='c9f50d67a748c4c53815caf723fe63cbb4b277e7241ca168eb0e7feeaefad8b8'
 prior=json.loads((D/'recovery.json').read_text())
 assert prior['status']=='authorized-original-recovery-exported-closed'
 assert sha(V)==prior['original_closed_sha256']
 assert not (D/'resumed-fixture.json').exists() and not os.path.ismount(M)
 for argv in [['/sbin/cgdconfig','-lv'],['/usr/sbin/vndconfig','-l']]:
  assert all('not in use' in line for line in cmd(argv)['stdout'].splitlines())
 load_modules();secret=(D/'fixture-password').read_text().strip()
 if not M.exists():M.mkdir(mode=0o700);os.chown(M,1300,1300)
 assert M.stat().st_uid==1300 and stat.S_IMODE(M.stat().st_mode)==0o700 and not any(M.iterdir())
 cli('mount',[V,M],'auto');identity=capture()
 assert identity['pool']=='lurker_1524-1795774893237520885-5' and identity['pool_guid']=='4204438331015295971'
 assert identity['source_metadata']['inode']==203920
 frozen={'status':'original-recovered-frozen-mounted-no-payload','current_identity':identity,'namespace_relative':'.lurker-delete-'+uuid.uuid4().hex,'recovery_receipt_sha256':sha(D/'recovery.json'),'boot':cmd(['/sbin/sysctl','-n','kern.boottime'])['stdout'],'recovery':'User explicitly authorized test-host recovery overriding prior no-force constraint. Recovery is separate from normal workflow qualification.'}
 write_json(D/'resumed-fixture.json',frozen)
 print(json.dumps({'status':frozen['status'],'pool':identity['pool'],'guid':identity['pool_guid']}),flush=True)

def phase_a(resume=False):
 global expected,secret,busy,r
 try:
  assert os.getuid()==0 and sys.flags.optimize==0
  assert not os.path.lexists('/etc/rc.shutdown.final')
  assert sha(B)=='29c16368727ff1d776c9d32d133af85142ff8288cb83808ccc86327209ab1ba7'
  assert sha(C/'export-cgd-worker.py')=='255b3900246b9ba5cddf4d5d0bd8ad7c0615605e75f428d5895cb1b7eec28268'
  assert sha(C/'cgd-chain-probe')=='7cb5ce8a88c676756642012cb0586061155a025aa920206869d1d081b5aeccd9'
  assert sha(C/'test-filesystem-cli.py')=='540a21224474a8be240a314bb4dae67eaf1011434a5eec446b586bad586a50a1'
  assert sha(C/'namespace_ops.py')=='52e75304efc3a1d47701e502a4d3b8972a1dc2419613bd6088babdc7ab070b36'
  for file in [B,C/'export-cgd-worker.py',C/'cgd-chain-probe',C/'mount-identity',C/'namespace_ops.py',C/'test-filesystem-cli.py']:
   st=os.lstat(file);assert stat.S_ISREG(st.st_mode) and st.st_uid==0 and not st.st_mode&0o022
  for executable in [B,C/'export-cgd-worker.py',C/'cgd-chain-probe',C/'mount-identity',C/'namespace_ops.py',C/'test-filesystem-cli.py']:
   trusted(executable)
  for p in [pathlib.Path('/'),pathlib.Path('/srv'),D.parent,D]:
   st=os.lstat(p);assert stat.S_ISDIR(st.st_mode) and st.st_uid==0 and not st.st_mode&0o022
  if resume:
   prior=D/'phase-A-first-attempt.json';assert not prior.exists()
   prior.write_bytes((D/'phase-A.json').read_bytes())
   r=json.loads(prior.read_text());assert r['status']=='failed-preserved-no-autocleanup'
   assert r['busy_releases'][-1]['terminal_rc']==0 and 'final_payload' in r
   r['previous_attempt']={'path':str(prior),'sha256':sha(prior),'error':r.pop('error')}
   r['status']='resuming-original-controls-after-fixed-source-guard'
   load_modules();secret=(D/'fixture-password').read_text().strip()
   expected=h.load_payload(R/'payload');expected['page.txt']+=h.APPEND;expected['second.txt']=h.SECOND
   before=r['current_identity'];base=capture();assert base==before
   r['resumed_payload']=payload('verify');r['resumed_absence']=namespace('check',{'Lurker payload/'+n:hashlib.sha256(v).hexdigest() for n,v in expected.items()})
   bad=copy.deepcopy(base);bad['session_sha256']='0'*64;write_json(D/'identity.json',bad);lock=lock_registry()
   try:
    coupling=worker('rejected-or-terminal-timeout-failure',lock)
    gate=r['workers'][-1]['actual_core_flock_gate'];assert gate['worker_alive_while_parent_holds_lock'] and gate['mount_unchanged_while_lock_held']
    assert coupling['registry_lock']['device']==gate['device'] and coupling['registry_lock']['inode']==gate['inode']
    assert not any(x['argv'][:2]==['/sbin/zpool','export'] for x in coupling['operations'])
    r['actual_core_flock_gate']=gate
   finally:fcntl.flock(lock,fcntl.LOCK_UN);os.close(lock);write_json(D/'identity.json',base)
  else:
   old=json.loads((D/'resumed-fixture.json').read_text());assert old['status']=='original-recovered-frozen-mounted-no-payload'
   r['original_stop']={'path':str(D/'resumed-fixture.json'),'sha256':sha(D/'resumed-fixture.json')}
   r['before_cgd']=cmd(['/sbin/cgdconfig','-lv']);r['before_vnd']=cmd(['/usr/sbin/vndconfig','-l']);r['before_mounts']=cmd(['/sbin/mount'])
   assert len(r['before_mounts']['stdout'].splitlines())==5 and r['before_mounts']['stdout'].count('type zfs')==1
   r['before_pools']=cmd(['/sbin/zpool','list','-o','name,guid']);assert r['before_pools']['stdout'].splitlines()[1].split()==[old['current_identity']['pool'],old['current_identity']['pool_guid']] and len(r['before_pools']['stdout'].splitlines())==2
   r['before_processes']=cmd(['/bin/ps','-axww','-o','pid,ppid,pgid,uid,args']);assert not [x for x in r['before_processes']['stdout'].splitlines()[1:] if re.search(r'(?:^|/)(cargo|rustc|cmake|ninja|make|cryfs|ntfs-3g|lklfuse)(?:\s|$)',x)]
   r['resources']=cmd(['/bin/df','-k','/','/srv/lurker-lkl-native-20261127']);assert os.statvfs(D).f_bavail*os.statvfs(D).f_frsize>1024**3
   for name,path in [('h',C/'test-filesystem-cli.py'),('w',C/'export-cgd-worker.py'),('ns',C/'namespace_ops.py')]:
    spec=importlib.util.spec_from_file_location(name,path);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);globals()[name]=module
   secret=(D/'fixture-password').read_text().strip();r['namespace_relative']=old['namespace_relative']
   initial=capture()
   for key in ['source_metadata','params_metadata','params_sha256','session_file','session_sha256','chain','pool','pool_guid','pool_vdev','pool_vdev_metadata','mount']:
    assert initial[key]==old['current_identity'][key],key
   assert not (M/'Lurker payload').exists() and not (M/r['namespace_relative']).exists()
   # Actual SAME core flock coupling; invalid session hash guarantees no export after release.
   bad=copy.deepcopy(initial);bad['session_sha256']='0'*64;write_json(D/'identity.json',bad);lock=lock_registry()
   try:
    coupling=worker('rejected-or-terminal-timeout-failure',lock)
    gate=r['workers'][-1]['actual_core_flock_gate'];assert gate['worker_alive_while_parent_holds_lock'] and gate['mount_unchanged_while_lock_held']
    assert coupling['registry_lock']['device']==gate['device'] and coupling['registry_lock']['inode']==gate['inode']
    assert not any(z['argv'][:2]==['/sbin/zpool','export'] for z in coupling['operations']);assert native_mount()==initial['mount']
    r['actual_core_flock_gate']=gate;save()
   finally:
    if lock is not None:
     try:fcntl.flock(lock,fcntl.LOCK_UN);os.close(lock)
     except OSError:pass
    write_json(D/'identity.json',initial)
   expected=h.load_payload(R/'payload');r['initial_payload']=payload('write')
   protected={'Lurker payload/'+name:hashlib.sha256(data).hexdigest() for name,data in expected.items()};r['namespace_remove']=namespace('remove',protected)
   cli('unmount',[M]);cli('mount',[V,M],'auto');capture();r['namespace_after_reopen']=namespace('check',protected);r['original_hashes_after_reopen']=payload('verify')
   r['append']=payload('append');expected['page.txt']+=h.APPEND;expected['second.txt']=h.SECOND
   cli('unmount',[M]);cli('mount',[V,M],'auto');base=capture();r['final_payload']=payload('verify');r['namespace_final_absence']=namespace('check',{'Lurker payload/'+n:hashlib.sha256(v).hexdigest() for n,v in expected.items()})
  # Busy consumer exits only on the explicit R byte; EOF alone retains cwd.
  code="import os,sys,time,json;os.setgroups([1300]);os.setgid(1300);os.setuid(1300);os.chdir(%r);f=open('Lurker payload/bitcoin.pdf','rb');print(json.dumps({'pid':os.getpid(),'uid':os.getuid(),'euid':os.geteuid()}),flush=True);\nwhile sys.stdin.buffer.read(1)!=b'R':time.sleep(.05)"%str(M)
  busy=subprocess.Popen(['/usr/pkg/bin/python3.14','-u','-c',code],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=False)
  selector=selectors.DefaultSelector();selector.register(busy.stdout,selectors.EVENT_READ);assert selector.select(10),'busy readiness timeout';ready=json.loads(busy.stdout.readline());selector.close();assert ready=={'pid':busy.pid,'uid':1300,'euid':1300}
  r['busy']={'pid':busy.pid,'ready':ready,'birth':cmd(['/bin/ps','-ww','-p',str(busy.pid),'-o','pid,ppid,pgid,uid,lstart,args'])};save();worker('export-failed');assert native_mount()==base['mount'];assert busy.poll() is None
  released=release_owned_busy();assert released['terminal_rc']==0;r['busy']['terminal_rc']=released['terminal_rc'];save()
  mutations=[('source-inode',lambda x:x['source_metadata'].__setitem__('inode',x['source_metadata']['inode']+1)),('params-hash',lambda x:x.__setitem__('params_sha256','0'*64)),('vnd-source',lambda x:x['chain'].__setitem__('vnd_source_inode',x['chain']['vnd_source_inode']+1)),('cgd-target',lambda x:x['chain'].__setitem__('cgd_target_rdev',x['chain']['cgd_target_rdev']+1)),('whole-rdev',lambda x:x['chain']['nodes']['whole_cgd'].__setitem__('rdev',x['chain']['nodes']['whole_cgd']['rdev']+1)),('inner-rdev',lambda x:x['chain']['nodes']['inner_cgd'].__setitem__('rdev',x['chain']['nodes']['inner_cgd']['rdev']+1)),('inner-bounds',lambda x:x['chain'].__setitem__('inner_sectors',x['chain']['inner_sectors']-1)),('session-hash',lambda x:x.__setitem__('session_sha256','0'*64)),('pool-guid',lambda x:x.__setitem__('pool_guid',str(int(x['pool_guid'])+1))),('mount-fsid',lambda x:x['mount'].__setitem__('fsidx0',x['mount']['fsidx0']^1))]
  mutations.extend([('alias-directory-inode',lambda x:x['import_alias']['directory'].__setitem__('inode',x['import_alias']['directory']['inode']+1)),('alias-link-inode',lambda x:x['import_alias']['link'].__setitem__('inode',x['import_alias']['link']['inode']+1)),('alias-target',lambda x:x['import_alias'].__setitem__('target','/dev/cgd7a')),('alias-node-rdev',lambda x:x['import_alias']['node'].__setitem__('rdev',x['import_alias']['node']['rdev']+1))])
  for name,mutate in mutations:
   bad=copy.deepcopy(base);mutate(bad);write_json(D/'identity.json',bad)
   try:
    q=worker('rejected-or-terminal-timeout-failure');assert not any(z['argv'][:2]==['/sbin/zpool','export'] for z in q['operations']);assert native_mount()==base['mount'];r.setdefault('mismatch_controls',[]).append(name);save()
   finally:write_json(D/'identity.json',base)
  worker('exported');assert not os.path.ismount(M);cli('unmount',[M]);r['final_cgd']=cmd(['/sbin/cgdconfig','-lv']);r['final_vnd']=cmd(['/usr/sbin/vndconfig','-l']);assert all('not in use' in x for x in r['final_cgd']['stdout'].splitlines()+r['final_vnd']['stdout'].splitlines())
  r['final_pools']=cmd(['/sbin/zpool','list','-o','name']);assert r['final_pools']['stdout'].strip()=='no pools available';r['closed_source_sha256']=sha(V);r['status']='passed-phaseA-closed-nohook-reboot'
 except AliasReview as error:r.update(status='stopped-for-import-alias-review-preserved',error=str(error))
 except BaseException as error:r.update(status='failed-preserved-no-autocleanup',error=repr(error))
 finally:
  release_owned_busy()  # normal owned consumer release/reap even on failed evidence; preserve storage
  r['final_mounts']=cmd(['/sbin/mount'],False);r['hook_absent']=not os.path.lexists('/etc/rc.shutdown.final');save();print(json.dumps({'status':r['status'],'receipt':str(D/RECEIPT),'error':r.get('error')}),flush=True)
 raise SystemExit(0 if r['status'].startswith('passed-') else 1)

if __name__=='__main__':
 if sys.argv[1:]==['resume-original']:
  RECEIPT='resume-original.json';resume_original()
 elif sys.argv[1:]==['phase-a']:phase_a()
 elif sys.argv[1:]==['resume-controls']:phase_a(True)
 else:raise SystemExit('expected resume-original or phase-a; creation is forbidden')
