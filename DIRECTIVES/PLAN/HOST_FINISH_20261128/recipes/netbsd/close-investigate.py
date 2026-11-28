"""Owned UFS1/CryFS baseline with public native process-state diagnostics.

Uses existing installed CLI and namespace harness. No product fallback or fix.
Each failed CLI operation remains a failure; one explicit ordinary cleanup retry
is recorded separately. Native sampler is observational and runs as UID1300.
"""
import hashlib, importlib.util, json, os, pathlib, pwd, secrets, stat, subprocess, sys, time, uuid
os.umask(0o077)
C=pathlib.Path(__file__).parent
D=pathlib.Path('/srv/lurker-lkl-native-20261127/netbsd-close-04')
P=pathlib.Path('/opt/lurker-native-fresh-20261127-netbsd/installed-8e09ac8')
B=P/'bin/lurker'
trial=sys.argv[1]; assert trial in ['ufs1-a','ufs1-b','ufs1-c','ufs1-d','candidate-cli']
candidate = trial == 'candidate-cli'
if candidate:
    manifest_path=C/'candidate.json';m=manifest_path.stat();assert m.st_uid==0 and not m.st_mode&0o022
    artifact=json.loads(manifest_path.read_text());P=pathlib.Path(artifact['prefix']);B=P/'bin/lurker'
W=D/trial; W.mkdir(mode=0o711);W.chmod(0o711)
U=W/'user'; U.mkdir(mode=0o700);os.chown(U,1300,1300)
T=pathlib.Path('/tmp/lurker-close-04');T.mkdir(mode=0o711,exist_ok=True);T.chmod(0o711)
M=T/trial;M.mkdir(mode=0o711);M.chmod(0o711)
outer=M/'outer';inner=M/'inner'
for p in [outer,inner]:p.mkdir(mode=0o700);os.chown(p,1300,1300)
r=dict(trial=trial,status='running',operations=[],samples=[],workload=[])
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def save():
 (W/'result.json').write_text(json.dumps(r,indent=2)+'\n')
def cmd(a):
 p=subprocess.run(list(map(str,a)),text=True,capture_output=True,timeout=30)
 q=dict(argv=list(map(str,a)),rc=p.returncode,stdout=p.stdout,stderr=p.stderr);r['operations'].append(q);save();assert p.returncode==0,q;return p.stdout
def idle():
 assert all('not in use' in x for x in (cmd(['/sbin/cgdconfig','-lv'])+cmd(['/usr/sbin/vndconfig','-l'])).splitlines())
def drop():os.setgroups([1300]);os.setgid(1300);os.setuid(1300)
def user(fn):
 def child():
  drop();who=pwd.getpwuid(1300);os.environ.update(HOME=who.pw_dir,USER=who.pw_name,LOGNAME=who.pw_name,TMPDIR=str(U),LURKER_BACKEND_DIR=str(P/'libexec/lurker/backends'))
  return fn()
 return h.bounded_payload_call(child,180)
def cli(action,operands,secret,kind):
 log=(U if kind=='cryfs' else W)/(action+'-'+str(time.time_ns())+'.log')
 args=[str(B),action,'--type',kind,'--color=never',*map(str,operands)]
 sampler=None; output=None
 if kind=='cryfs' and action=='unmount' and trial!='ufs1-c':
  records=[json.loads(p.read_text()) for p in pathlib.Path('/tmp/lurker-folders-1300').glob('*/session.json')]
  record=next(x for x in records if x['mountpoint']==str(inner))
  path=U/('process-'+str(time.time_ns())+'.jsonl');output=path.open('w')
  sampler=subprocess.Popen([str(C/'process-sample'),str(record['process']['pid']),str(record['supervisor']['pid'])],stdout=output,stderr=subprocess.PIPE,preexec_fn=drop)
  r['samples'].append(dict(path=str(path),record=record));save()
 if kind=='cryfs':q=user(lambda:h.terminal(args,secret,120,log))
 else:
  os.environ['SUDO_UID']='1300';os.environ['SUDO_GID']='1300'
  try:q=h.terminal(args,secret,120,log)
  finally:os.environ.pop('SUDO_UID');os.environ.pop('SUDO_GID')
 r['operations'].append(dict(action=action,kind=kind,log=str(log),**q));save()
 if sampler is not None:
  _,err=sampler.communicate(timeout=22);output.close();r['samples'][-1].update(rc=sampler.returncode,stderr=err.decode(),sha256=sha(path));save()
 assert not q['timed_out']
 return q['exit_code'],log
def checked(action,operands,secret,kind):
 rc,log=cli(action,operands,secret,kind)
 if rc:
  assert action=='unmount' and kind=='cryfs' and 'Incomplete NetBSD process birth identity' in log.read_text()
  assert json.loads(cmd([C/'mount-identity',inner]))['target']!=str(inner)
  r.setdefault('failed_closes',[]).append(str(log));save()
  rc,log=cli(action,operands,secret,kind)
  assert rc==0
  r.setdefault('explicit_cleanup_retries',[]).append(str(log));save()
 assert rc==0
for name,p in [('h',C/'test-filesystem-cli.py'),('ns',C/'namespace_ops.py')]:
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);globals()[name]=m
assert sha(B)==(artifact['files']['bin/lurker'] if candidate else '29c16368727ff1d776c9d32d133af85142ff8288cb83808ccc86327209ab1ba7')
r['product']={'prefix':str(P),'cli_sha256':sha(B),'candidate':candidate}
assert json.loads(pathlib.Path('/tmp/lurker-matrix-1300/active-job/owner.json').read_text())['session']=='netbsd-close-20261128-04'
node=pathlib.Path('/dev/putter');s=node.stat();policy=dict(uid=s.st_uid,gid=s.st_gid,mode=stat.S_IMODE(s.st_mode),inode=s.st_ino,usermount=cmd(['/sbin/sysctl','-n','vfs.generic.usermount']).strip());r['policy']=policy
try:
 idle();os.chown(node,0,1300);node.chmod(0o660);cmd(['/sbin/sysctl','-w','vfs.generic.usermount=1'])
 secret=secrets.token_urlsafe(32);key=secrets.token_urlsafe(32)
 (W/'password').write_text(secret);(W/'cryfs-password').write_text(key)
 image=W/'outer.img';checked('create',['--filesystem','ufs1',image,'0.125'],secret,'cgd');checked('mount',[image,outer],secret,'cgd')
 r['outer_identity']=json.loads(cmd([C/'mount-identity',outer]));assert r['outer_identity']['type']=='ffs'
 body=b'Close investigation protected payload.\n'
 if trial=='ufs1-d' or candidate:
  payload=h.load_payload(pathlib.Path('/var/tmp/lurker-native-fresh-20261127-netbsd/payload'));body=payload['bitcoin.pdf'][:65536]+payload['page.txt']
  def outer_seed():
   with (outer/'protected').open('wb') as f:f.write(body);f.flush();os.fsync(f.fileno())
   ns.syncdir(outer);return dict(sha256=ns.digest(outer/'protected'))
  outer_hash=user(outer_seed)['sha256'];outer_name='.namespace-delete-'+uuid.uuid4().hex
  r['outer_remove']=user(lambda:ns.remove_unique(outer,outer_name,{'protected':outer_hash}));save()
  checked('unmount',[outer],secret,'cgd');checked('mount',[image,outer],secret,'cgd')
  r['outer_reopen']=user(lambda:ns.check(outer,outer_name,{'protected':outer_hash}));save()
 vault=outer/'vault';checked('create',[vault],key,'cryfs')
 marker='.namespace-protected-'+uuid.uuid4().hex;r['protected_body_bytes']=len(body);protected={marker:hashlib.sha256(body).hexdigest()};name='.namespace-delete-'+uuid.uuid4().hex
 for i in range(3):
  checked('mount',[vault,inner],key,'cryfs')
  if i==0:
   def seed():
    with (inner/marker).open('wb') as f:f.write(body);f.flush();os.fsync(f.fileno())
    ns.syncdir(inner);return dict(sha256=ns.digest(inner/marker))
   user(seed)
  if candidate and i==1:
   ready_r,ready_w=os.pipe();stop_r,stop_w=os.pipe();pid=os.fork()
   if pid==0:
    os.close(ready_r);os.close(stop_w);drop();os.chdir(inner);os.write(ready_w,b'R');os.close(ready_w);os.read(stop_r,1);os._exit(0)
   os.close(ready_w);os.close(stop_r);assert os.read(ready_r,1)==b'R';os.close(ready_r)
   before=json.loads(cmd([C/'mount-identity',inner]))
   try:
    rc,log=cli('unmount',[inner],key,'cryfs');assert rc!=0
    assert json.loads(cmd([C/'mount-identity',inner]))==before
    r['busy_control']={'rc':rc,'log':str(log),'mount_unchanged':True};save()
   finally:
    os.write(stop_w,b'R');os.close(stop_w);_,status=os.waitpid(pid,0);assert os.WIFEXITED(status) and os.WEXITSTATUS(status)==0
  proof=user(lambda:(ns.remove_unique if i==1 else ns.check)(inner,name,protected));r['workload'].append(proof);save()
  checked('unmount',[inner],key,'cryfs')
 checked('unmount',[outer],secret,'cgd');idle();r['status']='completed-candidate' if candidate else 'completed-baseline';r['closed_sha256']=sha(image)
except BaseException as e:r.update(status='failed-preserved',error=repr(e));raise
finally:
 assert node.stat().st_ino==policy['inode'];os.chown(node,policy['uid'],policy['gid']);node.chmod(policy['mode']);cmd(['/sbin/sysctl','-w','vfs.generic.usermount='+policy['usermount']]);save();print(json.dumps(dict(trial=trial,status=r['status'],failed_closes=r.get('failed_closes',[]))))
