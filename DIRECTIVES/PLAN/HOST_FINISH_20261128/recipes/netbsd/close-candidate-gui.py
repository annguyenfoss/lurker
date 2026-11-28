"""Run the existing real Slint/helper callback on an owned CGD/UFS1 backing.

No CLI is used by desktop callbacks. The controller only prepares/closes backing
storage, with a separately installed root-controlled candidate package.
"""
import hashlib, importlib.util, json, os, pathlib, pwd, secrets, stat, subprocess, time
os.umask(0o077)
C=pathlib.Path(__file__).parent
D=pathlib.Path('/srv/lurker-lkl-native-20261127/netbsd-close-04')
W=D/'candidate-gui';W.mkdir(mode=0o700)
M=pathlib.Path('/tmp/lurker-close-04/candidate-gui');M.mkdir(mode=0o711);M.chmod(0o711)
outer=M/'outer';outer.mkdir(mode=0o700);os.chown(outer,1300,1300)
a=json.loads((C/'candidate.json').read_text());P=pathlib.Path(a['prefix']);B=P/'bin/lurker'
r=dict(status='running',candidate=a,operations=[])
def save():(W/'result.json').write_text(json.dumps(r,indent=2)+'\n')
def cmd(argv):
 p=subprocess.run(list(map(str,argv)),capture_output=True,text=True,timeout=30);q=dict(argv=list(map(str,argv)),rc=p.returncode,stdout=p.stdout,stderr=p.stderr);r['operations'].append(q);save();assert p.returncode==0,q;return p.stdout
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def idle():
 assert all('not in use' in s for s in (cmd(['/sbin/cgdconfig','-lv'])+cmd(['/usr/sbin/vndconfig','-l'])).splitlines())
def cli(action,operands):
 log=W/(action+'-'+str(time.time_ns())+'.log');os.environ['SUDO_UID']='1300';os.environ['SUDO_GID']='1300'
 try:q=h.terminal([str(B),action,'--type','cgd','--color=never',*map(str,operands)],secret,150,log)
 finally:os.environ.pop('SUDO_UID');os.environ.pop('SUDO_GID')
 r['operations'].append(dict(action=action,log=str(log),**q));save();assert q['exit_code']==0 and not q['timed_out']
def drop():os.setgroups([1300]);os.setgid(1300);os.setuid(1300)
s=importlib.util.spec_from_file_location('h',C/'test-filesystem-cli.py');h=importlib.util.module_from_spec(s);s.loader.exec_module(h)
assert sha(B)==a['files']['bin/lurker']
assert json.loads(pathlib.Path('/tmp/lurker-matrix-1300/active-job/owner.json').read_text())['session']=='netbsd-close-20261128-04'
node=pathlib.Path('/dev/putter');v=node.stat();policy=dict(uid=v.st_uid,gid=v.st_gid,mode=stat.S_IMODE(v.st_mode),inode=v.st_ino,usermount=cmd(['/sbin/sysctl','-n','vfs.generic.usermount']).strip());r['policy']=policy
try:
 idle();os.chown(node,0,1300);node.chmod(0o660);cmd(['/sbin/sysctl','-w','vfs.generic.usermount=1'])
 secret=secrets.token_urlsafe(32);(W/'password').write_text(secret)
 image=W/'outer.img';cli('create',['--filesystem','ufs1',image,'0.125']);cli('mount',[image,outer])
 r['outer_identity']=json.loads(cmd([C/'mount-identity',outer]));assert r['outer_identity']['type']=='ffs'
 test=pathlib.Path('/home/adjutant/.cache/lurker/remote-test/cargo/65b12bedef1ed835ded9/target/debug/build/lurker-desktop/6ac30b49d0e9f561/out/lurker_desktop-6ac30b49d0e9f561');r['callback_binary_sha256']=sha(test)
 who=pwd.getpwuid(1300);env=dict(os.environ,HOME=who.pw_dir,USER=who.pw_name,LOGNAME=who.pw_name,PATH='/home/adjutant/.cargo/bin:/usr/pkg/bin:/usr/pkg/sbin:/usr/sbin:/usr/bin:/sbin:/bin',LURKER_BACKEND_DIR=str(P/'libexec/lurker/backends'),LURKER_DESKTOP_NATIVE_TEST='1',LURKER_DESKTOP_NATIVE_ROOT=str(outer),LURKER_DESKTOP_NATIVE_HELPER=str(P/'bin/lurker-helper'),LURKER_DESKTOP_NATIVE_FORMAT='cryfs',LURKER_DESKTOP_NATIVE_EXPECT_UID='1300')
 env.pop('LD_LIBRARY_PATH',None)
 log=W/'callback.log'
 with log.open('w') as output:
  q=subprocess.run([str(test),'--ignored','--exact','tests::native_gui_callbacks_create_mount_reopen_and_unmount','--nocapture'],env=env,preexec_fn=drop,stdout=output,stderr=subprocess.STDOUT,timeout=200)
 r['callback']=dict(rc=q.returncode,log=str(log),sha256=sha(log));save();assert q.returncode==0
 cli('unmount',[outer]);idle();r['status']='passed-real-Slint-callback-through-installed-helper';r['closed_sha256']=sha(image)
except BaseException as e:r.update(status='failed-preserved',error=repr(e));raise
finally:
 assert node.stat().st_ino==policy['inode'];os.chown(node,policy['uid'],policy['gid']);node.chmod(policy['mode']);cmd(['/sbin/sysctl','-w','vfs.generic.usermount='+policy['usermount']]);save();print(json.dumps(dict(status=r['status'],callback=r.get('callback'))))
