"""One configured encrypted-CGD shutdown reboot, after the real phase-A controls.

Reuses the reviewed identity/caller helpers and normal export worker. Inspection
maps only read labels before the first import, then close normally. No force.
"""
import hashlib,importlib.util,json,os,pathlib,re,stat,subprocess,sys,time
C=pathlib.Path(__file__).parent
for item in [C/'zfs-round.py',*(C/'zfs-round.py').parents]:
 info=os.lstat(item);assert not stat.S_ISLNK(info.st_mode) and info.st_uid==0 and not info.st_mode&0o022,item
assert hashlib.sha256((C/'zfs-round.py').read_bytes()).hexdigest()=='edecc6178804160f8eb5bf3ba6d1bf06a99bed244f882cbd3ef0e85894c1ffec'
spec=importlib.util.spec_from_file_location('z',C/'zfs-round.py');z=importlib.util.module_from_spec(spec);spec.loader.exec_module(z)
D,M,V,PARAMS=z.D,z.M,z.V,z.PARAMS
HOOK=pathlib.Path('/etc/rc.shutdown.final')
APPEND=b'\nAppended after configured encrypted-CGD shutdown.\n'
NEW=b'Created after configured encrypted-CGD shutdown.\n'
NEWNAME='after-configured-reboot.txt'

def setup(action):
 assert os.getuid()==0 and sys.flags.optimize==0
 z.trusted(pathlib.Path(__file__).absolute());z.trusted(C/'zfs-round.py')
 assert z.sha(C/'zfs-round.py')=='edecc6178804160f8eb5bf3ba6d1bf06a99bed244f882cbd3ef0e85894c1ffec'
 z.load_modules();z.secret=(D/'fixture-password').read_text().strip()
 z.RECEIPT='reboot-'+action+'.json'
 z.r={'pid':os.getpid(),'utc':time.time(),'scope':'one configured encrypted-CGD ordinary shutdown; no force/repair','status':'running','operations':[]}
 z.expected=z.h.load_payload(z.R/'payload');z.expected['page.txt']+=z.h.APPEND;z.expected['second.txt']=z.h.SECOND

def idle():
 for a in [['/sbin/cgdconfig','-lv'],['/usr/sbin/vndconfig','-l']]:
  assert all('not in use' in s for s in z.cmd(a)['stdout'].splitlines())
 assert z.cmd(['/sbin/zpool','list','-o','name'])['stdout'].strip()=='no pools available'

def ensure_mountpoint():
 if not os.path.lexists(M):M.mkdir(mode=0o700);os.chown(M,1300,1300)
 s=os.lstat(M);assert stat.S_ISDIR(s.st_mode) and s.st_uid==1300 and stat.S_IMODE(s.st_mode)==0o700 and not any(M.iterdir())

def arm():
 a=json.loads((D/'phase-A.json').read_text())
 assert a['status']=='passed-phaseA-closed-nohook-reboot' and len(set(a['mismatch_controls']))==14
 assert a['actual_core_flock_gate']['worker_alive_while_parent_holds_lock'] and a['actual_core_flock_gate']['mount_unchanged_while_lock_held']
 assert z.sha(V)==a['closed_source_sha256'] and z.metadata(PARAMS)==a['current_identity']['params_metadata']
 assert not os.path.lexists(HOOK) and not os.path.lexists('/etc/rc.shutdown.local') and not (D/'reboot-arm.json').exists()
 idle();ensure_mountpoint();z.cli('mount',[V,M],'auto');e=z.capture()
 assert e['pool_guid']==a['current_identity']['pool_guid'] and e['source_metadata']==a['current_identity']['source_metadata']
 z.r['payload_before']=z.payload('verify');z.r['before_boot']=z.cmd(['/sbin/sysctl','-n','kern.boottime'])['stdout']
 z.r['before_hostid']=z.cmd(['/sbin/sysctl','-n','kern.hostid'])['stdout']
 z.r['armed_identity']=e;z.r['params_sha256']=z.sha(PARAMS)
 z.r['binary_sha256']={str(p):z.sha(p) for p in [z.B,C/'export-cgd-worker.py',C/'cgd-chain-probe',C/'mount-identity',pathlib.Path('/netbsd'),pathlib.Path('/sbin/zpool'),pathlib.Path('/sbin/zfs')]}
 z.r['prior_export_receipts']=sorted(p.name for p in D.glob('export-cgd-*.json'))
 hook=('# Owned temporary NetBSD encrypted-CGD/ZFS qualification hook.\ncase "$1" in\n reboot|halt|poweroff|shutdown)\n  /usr/pkg/bin/python3.14 /opt/lurker-host-finish-20261128-netbsd/finish-02b/export-cgd-worker.py >> /srv/lurker-lkl-native-20261127/host-finish-20261128-zfs-02/shutdown-worker.log 2>&1\n  ;;\nesac\n').encode()
 fd=os.open(HOOK,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
 with os.fdopen(fd,'wb') as f:f.write(hook);f.flush();os.fsync(f.fileno())
 z.syncdir('/etc');z.r['installed_hook']={'metadata':z.metadata(HOOK),'sha256':z.sha(HOOK)}
 z.r['status']='armed-for-one-ordinary-shutdown';z.save()

def preimport():
 a=json.loads((D/'reboot-arm.json').read_text());assert a['status']=='armed-for-one-ordinary-shutdown'
 z.r['before_boot']=a['before_boot'];z.r['after_boot']=z.cmd(['/sbin/sysctl','-n','kern.boottime'])['stdout'];assert z.r['after_boot']!=a['before_boot']
 # Wedge names/fsdev can be renumbered across boot. Authenticate the unchanged
 # disk/partition GUID, wedge geometry and FFS ID before accepting only that
 # device-number change; preserve the original preboot receipt untouched.
 gpt=z.cmd(['/sbin/gpt','show','-a','/dev/rld2d'])['stdout']
 assert 'b704b412-4c7a-4af9-a6ee-c2a6c25296a6' in gpt and '866861f7-c850-4cd7-9b3e-5468c5a5db97' in gpt
 wedges=z.cmd(['/sbin/dkctl','ld2','listwedges'])['stdout']
 found=re.findall(r'^(dk\d+): LurkerLKLBuild20261127, 16777144 blocks at 36, type: ffs$',wedges,re.M);assert len(found)==1
 assert '[ 6b08efda 127a281d ]' in z.cmd(['/usr/sbin/dumpfs','-s','/dev/r'+found[0]])['stdout']
 assert '/dev/'+found[0]+' on /srv/lurker-lkl-native-20261127 type ffs ' in z.cmd(['/sbin/mount'])['stdout']
 current=z.metadata(V);expected=dict(a['armed_identity']['source_metadata']);expected['device']=D.stat().st_dev
 assert current==expected and z.sha(PARAMS)==a['params_sha256']
 z.r['source_identity_after_boot']=current;z.r['workdisk_wedge_after_boot']=found[0]
 assert z.metadata(HOOK)==a['installed_hook']['metadata'] and z.sha(HOOK)==a['installed_hook']['sha256']
 assert {p:z.sha(p) for p in a['binary_sha256']}==a['binary_sha256']
 receipts=[p for p in D.glob('export-cgd-*.json') if p.name not in a['prior_export_receipts']]
 assert len(receipts)==1,receipts
 e=json.loads(receipts[0].read_text());assert e['status']=='exported' and e['exit_code']==0 and e['all_children_terminal_before_lock_release']
 assert e['expected']==a['armed_identity'] and not e['live_owned_children'] and not e['open_capture_streams']
 z.r['shutdown_export_receipt']={'path':str(receipts[0]),'sha256':z.sha(receipts[0]),'result':e}
 idle();assert not list(z.REG.glob('*.json'))
 data=PARAMS.read_bytes();z.w.params_profile(data)
 snapshot=D/'inspection.cgdparams';fd=os.open(snapshot,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
 with os.fdopen(fd,'wb') as f:f.write(data);f.flush();os.fsync(f.fileno())
 z.cmd(['/usr/sbin/vndconfig','-c','vnd0',V])
 argv=['/sbin/cgdconfig','-p','/dev/rcgd0d','/dev/vnd0d',str(snapshot)]
 p=subprocess.run(argv,input=z.secret+'\n',capture_output=True,text=True,timeout=90)
 z.r['operations'].append({'argv':argv,'rc':p.returncode,'stdout':p.stdout,'stderr':p.stderr});z.save();assert p.returncode==0
 chain=json.loads(z.cmd([C/'cgd-chain-probe','0','0'])['stdout']);z.r['inspection_chain']=chain
 old=dict(a['armed_identity']['chain']);old['vnd_source_device']=current['device'];assert chain==old
 # zdb -l only reads labels; no pool import occurs in this phase.
 q=z.cmd(['/usr/sbin/zdb','-l','/dev/rcgd0a']);labels=q['stdout'];z.r['labels_before_import']=labels
 assert re.findall(r'^    state: (\d+)$',labels,re.M)==['1']*4
 assert re.findall(r'^    pool_guid: (\d+)$',labels,re.M)==[a['armed_identity']['pool_guid']]*4
 assert z.cmd(['/sbin/zpool','list','-o','name'])['stdout'].strip()=='no pools available'
 assert json.loads(z.cmd([C/'cgd-chain-probe','0','0'])['stdout'])==chain
 z.cmd(['/sbin/cgdconfig','-u','/dev/rcgd0d']);z.cmd(['/usr/sbin/vndconfig','-u','vnd0']);idle()
 z.r['status']='hook-export-and-four-exported-labels-proven-before-import';z.save()

def finish():
 pre=json.loads((D/'reboot-preimport.json').read_text());a=json.loads((D/'reboot-arm.json').read_text())
 assert pre['status']=='hook-export-and-four-exported-labels-proven-before-import'
 idle();ensure_mountpoint();z.cli('mount',[V,M],'auto');e=z.capture();assert e['pool_guid']==a['armed_identity']['pool_guid']
 z.r['payload_after_boot']=z.payload('verify')
 assert z.r['payload_after_boot']['result']['verify_sha256']==a['payload_before']['result']['verify_sha256']
 def append():
  page=M/'Lurker payload/page.txt';new=M/'Lurker payload'/NEWNAME
  fd=os.open(page,os.O_WRONLY|os.O_APPEND|os.O_NOFOLLOW)
  with os.fdopen(fd,'ab') as f:f.write(APPEND);f.flush();os.fsync(f.fileno())
  fd=os.open(new,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
  with os.fdopen(fd,'wb') as f:f.write(NEW);f.flush();os.fsync(f.fileno())
  z.ns.syncdir(new.parent);return {'uid':os.getuid(),'euid':os.geteuid(),'gid':os.getgid(),'page_sha256':z.sha(page),'new_sha256':z.sha(new)}
 z.r['postboot_append']=z.user_call(append);z.expected['page.txt']+=APPEND;z.expected[NEWNAME]=NEW
 z.cli('unmount',[M]);z.cli('mount',[V,M],'auto');z.capture();z.r['final_payload']=z.payload('verify');z.cli('unmount',[M]);idle()
 assert z.metadata(HOOK)==a['installed_hook']['metadata'] and z.sha(HOOK)==a['installed_hook']['sha256']
 HOOK.unlink();z.syncdir('/etc');z.r['hook_restored_absent']=not os.path.lexists(HOOK)
 z.r['closed_source_sha256']=z.sha(V);z.r['params_sha256']=z.sha(PARAMS)
 z.r['status']='passed-configured-encrypted-CGD-shutdown-reboot-no-force';z.save()

if __name__=='__main__':
 action=sys.argv[1];assert action in ['arm','preimport','finish'];setup(action)
 try:globals()[action]()
 except BaseException as error:z.r.update(status='failed-preserved-no-autocleanup',error=repr(error));z.save();raise
 finally:
  z.r['final_mounts']=z.cmd(['/sbin/mount'],False);z.save();print(json.dumps({'status':z.r['status'],'receipt':str(D/z.RECEIPT),'error':z.r.get('error')}),flush=True)
