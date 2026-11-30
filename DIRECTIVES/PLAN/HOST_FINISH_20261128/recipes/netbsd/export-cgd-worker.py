"""Fixed original fixture; reviewed v4 worker with explicit receipt/source separation.

No configure/detach/repair; unknown native children retain this guardian and the
same core registry flock until actual terminal status. Never kill on timeout.
"""
import errno,fcntl,hashlib,json,os,pathlib,re,selectors,signal,stat,subprocess,time

D=pathlib.Path('/srv/lurker-lkl-native-20261127/host-finish-20261128-zfs-03')
M='/tmp/lurker-zfs-cgd-sd-20261127'
REGISTRY=pathlib.Path('/var/run/lurker-bsd')
PROFILE={'algorithm':'aes-xts','key_bits':512,'kernel_block_bytes':16,'ivmode':2,
         'keygen':'argon2id','iterations':3,'memory':262144,'parallelism':2,
         'version':19,'verify_method':'disklabel'}

def metadata(p):
    s=os.lstat(p)
    return dict(device=s.st_dev,inode=s.st_ino,uid=s.st_uid,gid=s.st_gid,
                mode=stat.S_IMODE(s.st_mode),kind=stat.S_IFMT(s.st_mode),size=s.st_size)

def trusted_file(p,owner=0):
    s=os.lstat(p)
    assert stat.S_ISREG(s.st_mode) and s.st_uid==owner and stat.S_IMODE(s.st_mode)==0o600

def trusted_directory(p,private=False):
    s=os.lstat(p)
    assert stat.S_ISDIR(s.st_mode) and s.st_uid==0
    assert not s.st_mode&(0o077 if private else 0o022)

def params_profile(data):
    tokens=[x for x in re.split(r'[\s{};]+',data.decode('ascii')) if x]
    prefix=['algorithm','aes-xts','iv-method','encblkno1','keylength','512',
            'verify_method','disklabel','keygen','argon2id','iterations','3',
            'memory','262144','parallelism','2','version','19','salt']
    assert len(tokens)==20 and tokens[:19]==prefix
    assert re.fullmatch(r'AAAAg[A-Za-z0-9+/=]{22}=',tokens[19])

def status_topology(text,pool,vdev):
    """Exactly the two-row native shape for this fresh single-device fixture."""
    lines=[s.strip() for s in text.splitlines()]
    assert [s for s in lines if s.startswith('pool:')]==['pool: '+pool]
    assert [s for s in lines if s.startswith('state:')]==['state: ONLINE']
    assert lines.count('config:')==1
    errors=[(i,s) for i,s in enumerate(lines) if s.startswith('errors:')]
    assert len(errors)==1 and errors[0][1]=='errors: No known data errors'
    begin=lines.index('config:');end=errors[0][0];assert begin<end
    assert not any(lines[end+1:])
    rows=[s.split() for s in lines[begin+1:end] if s]
    assert rows==[['NAME','STATE','READ','WRITE','CKSUM'],
                  [pool,'ONLINE','0','0','0'],[vdev,'ONLINE','0','0','0']]
    assert vdev.startswith('/')

def alias_node_metadata(s):
    return dict(device=s.st_dev,inode=s.st_ino,rdev=s.st_rdev,uid=s.st_uid,
                gid=s.st_gid,mode=stat.S_IMODE(s.st_mode),kind=stat.S_IFMT(s.st_mode))

def verify_import_alias(e):
    # Exact core-generated private directory/name, never a prefix or resolve().
    directory=REGISTRY/('zfs-'+e['pool']);path=directory/'device';a=e['import_alias']
    assert a['path']==str(path) and a['target']==e['pool_vdev']
    trusted_directory(directory,True)
    fd=os.open(directory,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    targetfd=None
    try:
        before=os.fstat(fd)
        assert alias_node_metadata(before)==a['directory']
        link=os.stat('device',dir_fd=fd,follow_symlinks=False)
        assert stat.S_ISLNK(link.st_mode) and link.st_uid==0 and not link.st_mode&0o022 and link.st_nlink==1
        assert alias_node_metadata(link)==a['link']
        assert os.readlink('device',dir_fd=fd)==e['pool_vdev']
        # NetBSD refuses a second block open while ZFS holds the mounted vdev.
        # The independent raw-device ioctl probe already authenticates its CGD
        # chain under this same core flock; inspect the root-owned block node
        # without opening a competing device consumer.
        target=os.stat(e['pool_vdev'],follow_symlinks=False);assert stat.S_ISBLK(target.st_mode)
        expected={k:e['pool_vdev_metadata'][k] for k in alias_node_metadata(target)}
        assert alias_node_metadata(target)==a['node']==expected
        assert alias_node_metadata(os.stat('device',dir_fd=fd))==expected
        assert alias_node_metadata(os.stat('device',dir_fd=fd,follow_symlinks=False))==a['link']
        assert os.readlink('device',dir_fd=fd)==e['pool_vdev']
        assert alias_node_metadata(os.stat(e['pool_vdev'],follow_symlinks=False))==expected
        assert alias_node_metadata(os.lstat(directory))==alias_node_metadata(before)
        return {'path':str(path),'directory':a['directory'],'link':a['link'],
                'target':e['pool_vdev'],'node':expected,'method':'held directory FD/readlinkat/fstatat + repeated nofollow block-node metadata + independent raw-device CGD ioctl chain; core flock held'}
    finally:
        if targetfd is not None:os.close(targetfd)
        os.close(fd)

class Guardian:
    def __init__(self):
        self.r={'utc':time.time(),'pid':os.getpid(),'uid':os.getuid(),
                'status':'checking','operations':[],'events':[]}
        self.receipt=D/('export-cgd-%d-%d.json'%(time.time_ns(),os.getpid()))
        self.children=[];self.lockfd=None;self.timeout=False;self.stop_requested=False
        self.record_failed=False;self.streams={};self.selector=selectors.DefaultSelector()
        self.operation_counter=0
    def note_record_failure(self,error):
        self.record_failed=True
        try:self.r['recording_error']=repr(error)[:512]
        except BaseException:pass
    def raw_save(self):
        self.r['live_owned_children']=[{'pid':p.pid,'argv':q['argv'],'role':role}
            for p,q,role in self.children if p.poll() is None]
        self.r['open_capture_streams']=[{'leader_pid':v['pid'],'stream':v['which']}
            for v in self.streams.values()]
        self.r['recording_failed']=self.record_failed
        tmp=self.receipt.with_suffix('.tmp')
        fd=os.open(tmp,os.O_WRONLY|os.O_CREAT|os.O_TRUNC|os.O_NOFOLLOW,0o600)
        with os.fdopen(fd,'w') as f:
            json.dump(self.r,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
        tmp.replace(self.receipt)
        fd=os.open(D,os.O_RDONLY|os.O_DIRECTORY)
        try:os.fsync(fd)
        finally:os.close(fd)
    def save(self):
        # ENOSPC/rename/fsync failure must NEVER unwind a live-child wait.
        try:self.raw_save();return True
        except BaseException as error:self.note_record_failure(error);return False
    def request_stop(self,number,_frame):
        self.stop_requested=True
        self.r['events'].append({'utc':time.time(),'signal':number,
            'action':'recorded; retain guardian/flock until every child is terminal'})
        # No reentrant filesystem I/O in signal handlers.
    def lock(self):
        trusted_directory(REGISTRY,True);p=REGISTRY/'lock';trusted_file(p)
        before=os.lstat(p);self.lockfd=os.open(p,os.O_RDWR|os.O_NOFOLLOW)
        held=os.fstat(self.lockfd);now=os.lstat(p)
        assert held.st_dev==before.st_dev==now.st_dev and held.st_ino==before.st_ino==now.st_ino
        assert held.st_uid==0 and stat.S_ISREG(held.st_mode) and stat.S_IMODE(held.st_mode)==0o600 and held.st_nlink==1
        deadline=time.monotonic()+15
        while True:
            try:fcntl.flock(self.lockfd,fcntl.LOCK_EX|fcntl.LOCK_NB);break
            except BlockingIOError:
                if time.monotonic()>=deadline:raise TimeoutError('same core registry flock unavailable; no export')
                time.sleep(0.05)
        self.r['registry_lock']={'path':str(p),'device':held.st_dev,'inode':held.st_ino,
            'holder_pid':os.getpid(),'held':True,'inherited_by_child':False}
        assert self.save(),'cannot record acquired registry lock; no native operation'
    def start(self,argv,role):
        i=self.operation_counter;self.operation_counter+=1
        prefix=D/(self.receipt.stem+'-op%d'%i)
        out=str(prefix)+'.stdout';err=str(prefix)+'.stderr';ofd=None;efd=None
        try:
            ofd=os.open(out,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
            efd=os.open(err,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
            p=subprocess.Popen(argv,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,close_fds=True)
        except BaseException:
            for fd in [ofd,efd]:
                if fd is not None:
                    try:os.close(fd)
                    except OSError:pass
            raise
        q={'argv':argv,'role':role,'pid':p.pid,'parent_pid':os.getpid(),
           'spawn_monotonic':time.monotonic(),'stdout_file':out,'stderr_file':err,
           'status':'running','ownership':'direct Popen child retained until wait/reap',
           'capture':{k:{'bytes':0,'stored':0,'discarded':0,'eof':False,'error':None}
                      for k in ['stdout','stderr']}}
        self.r['operations'].append(q);self.children.append((p,q,role))
        # Store ownership BEFORE any operation which can fail. A registration
        # failure still leaves both pipes available to exception-proof pumping.
        for which,stream,logfd in [('stdout',p.stdout,ofd),('stderr',p.stderr,efd)]:
            fd=stream.fileno();os.set_blocking(fd,False)
            self.streams[fd]={'pid':p.pid,'which':which,'stream':stream,
                'logfd':logfd,'stats':q['capture'][which]}
            try:self.selector.register(fd,selectors.EVENT_READ)
            except BaseException as error:self.note_record_failure(error)
        self.save();return p,q
    def consume(self,fd):
        v=self.streams.get(fd)
        if v is None:return
        try:data=os.read(fd,65536)
        except BlockingIOError:return
        except InterruptedError:return
        except BaseException as error:
            self.note_record_failure(error);return
        stats=v['stats']
        if data:
            stats['bytes']+=len(data);stored=0
            if stats['error'] is None:
                portion=data[:max(0,1024*1024-stats['stored'])]
                try:
                    while stored<len(portion):
                        n=os.write(v['logfd'],portion[stored:])
                        if n<=0:raise OSError('short bounded log write')
                        stored+=n
                except BaseException as error:
                    stats['error']=repr(error)[:512];self.note_record_failure(error)
            stats['stored']+=stored;stats['discarded']+=len(data)-stored
            return  # Always drain/discard; never SIGXFSZ or pipe backpressure.
        stats['eof']=True
        try:self.selector.unregister(fd)
        except BaseException:pass
        try:os.fsync(v['logfd'])
        except BaseException as error:stats['error']=repr(error)[:512];self.note_record_failure(error)
        try:os.close(v['logfd'])
        except OSError as error:self.note_record_failure(error)
        try:v['stream'].close()
        except BaseException as error:self.note_record_failure(error)
        self.streams.pop(fd,None)
    def pump(self,timeout=0.1):
        try:ready=self.selector.select(timeout)
        except BaseException as error:
            self.note_record_failure(error);ready=[]
            time.sleep(min(timeout,0.05))
        for key,_ in ready:self.consume(key.fd)
        # Also handles a failed selector registration without abandoning pipes.
        for fd in list(self.streams):self.consume(fd)
    def captured(self,p):return not any(v['pid']==p.pid for v in self.streams.values())
    def wait_for(self,p,seconds):
        deadline=time.monotonic()+seconds
        while p.poll() is None or not self.captured(p):
            if time.monotonic()>=deadline:return False
            self.pump(min(0.1,max(0,deadline-time.monotonic())))
        return True
    def finish(self,p,q):
        assert p.poll() is not None and self.captured(p)
        q.update(rc=p.wait(),status='terminal',terminal_utc=time.time())
        for key in ['stdout','stderr']:
            try:
                with open(q[key+'_file'],'rb') as f:data=f.read(1024*1024+1)
                assert len(data)<=1024*1024
                q[key]=data.decode('utf-8','backslashreplace')
            except BaseException as error:
                self.note_record_failure(error);q[key]='';q[key+'_read_error']=repr(error)[:512]
        self.save();return q
    def observe_after_timeout(self):
        for argv in [['/sbin/mount'],['/sbin/zpool','list','-o','name,guid']]:
            try:
                p,q=self.start(argv,'timeout-inventory')
                if self.wait_for(p,2):self.finish(p,q)
                else:
                    q.update(timeout=True,status='inventory-timeout-unknown-retained')
                    self.r['events'].append({'utc':time.time(),'inventory_timeout_pid':p.pid})
                    self.save()
            except BaseException as error:
                self.r['events'].append({'utc':time.time(),'inventory_start_error':repr(error)[:512]})
                self.note_record_failure(error);self.save()
    def drain(self):
        # Outer lifecycle guarantee: recording/logging/selector errors cannot
        # release the core lock or close pipes while ANY child remains unknown.
        while True:
            try:
                if not any(p.poll() is None for p,q,role in self.children) and not self.streams:break
                self.pump(0.1)
            except BaseException as error:self.note_record_failure(error)
            self.save()
        for p,q,role in self.children:
            try:
                if q['status']!='terminal':self.finish(p,q)
            except BaseException as error:self.note_record_failure(error)
    def run(self,argv,role='inspection',deadline=15):
        assert not self.stop_requested,'stop requested before native operation'
        if role not in ['final-inventory','timeout-inventory']:
            assert not self.record_failed,'recording failure; no new native mutation'
        p,q=self.start(argv,role)
        if not self.wait_for(p,deadline):
            self.timeout=True;q.update(timeout=True,status='timeout-unknown-retained')
            self.r.update(status='native-process-timeout-guardian-retains-core-lock',exit_code=1)
            self.r['events'].append({'utc':time.time(),'timeout_pid':p.pid,
                'action':'no signal; drain output; no cleanup/reboot; core flock retained'})
            self.save()
            if role!='final-inventory':self.observe_after_timeout()
            self.drain()
        q=self.finish(p,q)
        if q.get('timeout'):raise TimeoutError('native deadline failed; actual terminal now retained in receipt')
        return q
    def close(self):
        # No failure path may jump past drain into lock release.
        self.drain()
        if self.lockfd is not None:
            if 'registry_lock' in self.r:self.r['registry_lock']['held']=False
            try:fcntl.flock(self.lockfd,fcntl.LOCK_UN)
            except BaseException as error:self.note_record_failure(error)
            try:os.close(self.lockfd)
            except BaseException as error:self.note_record_failure(error)
            self.lockfd=None
        self.r['all_children_terminal_before_lock_release']=True
        self.save()


def validate_and_export(g):
    assert os.getuid()==0
    for p in [pathlib.Path('/'),pathlib.Path('/srv'),D.parent]:trusted_directory(p)
    trusted_directory(D,True)
    g.lock()  # SAME core flock held before reading session or native chain.
    trusted_file(D/'identity.json');assert (D/'identity.json').stat().st_size<65536
    e=json.loads((D/'identity.json').read_text());g.r['expected']=e
    assert e['profile']==PROFILE
    original=D.parent/'zfs-cgd-shutdown-config-proof-20261127'
    assert e['source']==str(original/'vault.img') and e['params']==str(original/'vault.img.cgdparams')
    assert e['source_metadata']['inode']==203920 and e['pool_guid']=='4204438331015295971'
    trusted_file(e['source'],1300);trusted_file(e['params'],1300)
    assert metadata(e['source'])==e['source_metadata'] and e['source_metadata']['size']==536870912
    assert metadata(e['params'])==e['params_metadata'] and e['params_metadata']['size']<4096
    params=pathlib.Path(e['params']).read_bytes();assert hashlib.sha256(params).hexdigest()==e['params_sha256'];params_profile(params)
    session=pathlib.Path(e['session_file']);assert session.parent==REGISTRY
    trusted_file(session);assert session.stat().st_size<65536
    data=session.read_bytes();assert hashlib.sha256(data).hexdigest()==e['session_sha256']
    s=json.loads(data);assert s['version']==1 and re.fullmatch(r'[A-Za-z0-9_-]+',s['id']) and session.name==s['id']+'.json'
    assert s.get('physical') is None and s.get('create_target') is None and not s.get('peer_sources',[]) and s['readonly'] is False
    assert s.get('netbsd_detach') is None and s.get('initialization_directory') is None
    c=e['chain'];cn=c['cgd_unit'];vn=c['vnd_unit'];assert type(cn) is int and 0<=cn<8 and type(vn) is int and 0<=vn<4
    assert s['backend']=='cgd' and s['source']==e['source'] and s['mapped']==f'/dev/cgd{cn}d' and s['backing']==f'/dev/vnd{vn}d'
    assert s['identity']=={'dev':e['source_metadata']['device'],'ino':e['source_metadata']['inode']}
    assert s['mounted']['target']==M and s['mounted']['source']==e['pool']
    for key in ['cgd-chain-probe','mount-identity']:
        p=D/key;m=os.lstat(p);assert stat.S_ISREG(m.st_mode) and m.st_uid==0 and not m.st_mode&0o022 and p.stat().st_size<2*1024*1024
        assert hashlib.sha256(p.read_bytes()).hexdigest()==e[key+'_sha256']
    q=g.run([str(D/'cgd-chain-probe'),str(cn),str(vn)]);assert q['rc']==0;now=json.loads(q['stdout']);assert now==c
    assert (c['algorithm'],c['keylen'],c['blocksize'],c['ivmode'])==('aes-xts',512,16,2)
    for name,unit,partition in [('raw_cgd',cn,3),('whole_cgd',cn,3),('inner_cgd',cn,0),('raw_vnd',vn,3),('backing_vnd',vn,3)]:
        assert c['nodes'][name]['unit']==unit and c['nodes'][name]['partition']==partition
    assert c['vnd_source_device']==e['source_metadata']['device'] and c['vnd_source_inode']==e['source_metadata']['inode']
    assert c['cgd_target_rdev']==c['nodes']['backing_vnd']['rdev']
    assert c['sector_bytes']==512 and c['whole_offset']==0 and c['whole_sectors']==1048576
    assert c['inner_offset']==2048 and c['inner_sectors']==1046528 and c['inner_fstype']==33
    assert e['pool_vdev']==f'/dev/cgd{cn}a' and e['pool_vdev_metadata']==c['nodes']['inner_cgd']
    assert re.fullmatch(r'lurker_[A-Za-z0-9_-]+',e['pool']) and re.fullmatch(r'[1-9][0-9]*',e['pool_guid'])
    q=g.run(['/sbin/zpool','get','-Hp','-o','value','guid',e['pool']]);assert q['rc']==0 and q['stdout'].strip()==e['pool_guid']
    g.r['verified_import_alias']=verify_import_alias(e);g.save()
    q=g.run(['/sbin/zpool','status',e['pool']]);assert q['rc']==0;status_topology(q['stdout'],e['pool'],g.r['verified_import_alias']['path'])
    q=g.run([str(D/'mount-identity'),M]);assert q['rc']==0;mount=json.loads(q['stdout'])
    assert mount==e['mount'] and mount['type']=='zfs' and mount['source']==e['pool'] and mount['target']==M
    q=g.run(['/sbin/zpool','export',e['pool']],'export')
    g.r.update(status='exported' if q['rc']==0 else 'export-failed',exit_code=q['rc'])


def main():
    g=Guardian()
    for number in [signal.SIGTERM,signal.SIGHUP,signal.SIGINT]:signal.signal(number,g.request_stop)
    try:
        try:validate_and_export(g)
        except BaseException as error:g.r.update(status='rejected-or-terminal-timeout-failure',exit_code=1,error=repr(error)[:2048])
        finally:
            for key,argv in [('after_mounts',['/sbin/mount']),('after_pools',['/sbin/zpool','list','-o','name,guid'])]:
                try:g.r[key]=g.run(argv,'final-inventory',2)
                except BaseException as error:g.r[key]={'inventory_error':repr(error)[:512],'timeout':g.timeout};g.r['exit_code']=1
    finally:
        # This cannot drop the registry flock on receipt/logging failure while
        # any owned child or still-open output writer remains unknown.
        g.close()
    if g.timeout or g.stop_requested or g.record_failed:
        g.r.update(status='failed-timeout-stop-or-recording-all-children-terminal',exit_code=1)
    g.save()
    if g.record_failed:g.r.update(status='failed-recording-all-children-terminal',exit_code=1)
    print(json.dumps({'status':g.r['status'],'receipt':str(g.receipt),
        'error':g.r.get('error'),'recording_failed':g.record_failed,
        'all_children_terminal':g.r['all_children_terminal_before_lock_release']}),flush=True)
    return g.r.get('exit_code',1)

if __name__=='__main__':raise SystemExit(main())
