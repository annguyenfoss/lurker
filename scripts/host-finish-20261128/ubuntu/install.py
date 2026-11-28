import os,pathlib,json,hashlib,subprocess,time,tarfile,gzip,shutil,stat
assert os.geteuid()==1300 and os.uname().nodename=='ubuntu-core-01'
import sys
commit=sys.argv[1];r=pathlib.Path.home()/'.cache/lurker/native-fresh-20261127-ubuntu/e927-build-storage/host-finish-20261128'/commit;build=json.loads((r/'candidate.json').read_text());assert build['status']=='passed';archive=pathlib.Path(build['package']);prefix=pathlib.Path('/usr/lib/lurker');old_commit='e927e40bb235815343302677531d48f1afa4f939';report={'status':'running','uid':os.geteuid(),'started':time.time(),'controller_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()}
def sha(p):
 with pathlib.Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def sudo(*argv):return subprocess.check_output(['sudo','-n',*map(str,argv)],text=True)
def save():(r/'native-install.json').write_text(json.dumps(report,indent=2)+'\n')
def floor():assert all(shutil.disk_usage(p).free>=2*1024**3 for p in ['/',r])
try:
 save();floor();assert sha(archive)==build['package_sha256'];report['package_sha256']=sha(archive);report['old_package']=subprocess.check_output(['dpkg-query','-W','-f','${Status} ${Version}\n','lurker'],text=True);assert '0.1.0+native20261127.e927e40'in report['old_package'];assert json.loads((prefix/'share/lurker/manifest.json').read_text())['source_commit']==old_commit
 report['old_dpkg_verify']=sudo('dpkg','-V','lurker');assert not report['old_dpkg_verify'].strip();report['preserved_old_deb']='e927-build-storage/package/lurker_0.1.0+native20261127.e927e40_amd64.deb'
 active=[]
 for p in pathlib.Path('/proc').iterdir():
  if not p.name.isdigit():continue
  try:exe=os.readlink(p/'exe')
  except OSError:continue
  if exe.startswith(str(prefix)+'/'):active.append({'pid':p.name,'exe':exe})
 assert not active;report['active_installed_processes_before']=active
 # Copy only a verified native package into the administrator-controlled seal.
 # Compute actual unpacked size; generated DEB has no Installed-Size field.
 child=subprocess.Popen(['dpkg-deb','--fsys-tarfile',str(archive)],stdout=subprocess.PIPE,stderr=subprocess.PIPE);unpacked=0;count=0
 with tarfile.open(fileobj=child.stdout,mode='r|') as t:
  for m in t:
   p=pathlib.PurePosixPath(m.name);assert not p.is_absolute() and '..'not in p.parts
   assert m.isfile() or m.isdir() or m.issym() or m.islnk()
   if m.isfile():unpacked+=m.size;count+=1
 assert child.wait(timeout=60)==0;report['unpacked_bytes']=unpacked;report['unpacked_regular_files']=count
 assert shutil.disk_usage('/').free>=2*1024**3+unpacked+256*1024**2
 seal_dir=pathlib.Path('/var/lib/lurker-native-qualification/ubuntu-host-finish-20261128');sudo('install','-d','-m700',seal_dir);sealed=seal_dir/'candidate.deb';assert not sealed.exists();sudo('install','-m600',archive,sealed);assert sudo('sha256sum',sealed).split()[0]==report['package_sha256'];report['sealed_archive']=str(sealed);report['root_free_before']=shutil.disk_usage('/').free;save()
 log=r/'dpkg-install.log'
 with log.open('wb') as f:
  child=subprocess.Popen(['sudo','-n','dpkg','-i',str(sealed)],stdout=f,stderr=subprocess.STDOUT);deadline=time.monotonic()+300
  while child.poll() is None:floor();assert time.monotonic()<deadline;time.sleep(.2)
 assert child.returncode==0,log;report['dpkg_install_exit']=child.returncode;report['installed_package']=subprocess.check_output(['dpkg-query','-W','-f','${Status} ${Version}\n','lurker'],text=True);assert ('0.1.0+hostfinish20261128.'+commit[:7]) in report['installed_package'];report['dpkg_verify']=sudo('dpkg','-V','lurker');assert not report['dpkg_verify'].strip()
 manifest=json.loads((prefix/'share/lurker/manifest.json').read_text());assert manifest['source_commit']==commit and manifest['userspace_filesystem']['protocol']==5 and manifest['userspace_filesystem']['bundled'] is False
 for name,record in manifest['files'].items():
  path=prefix/name
  if 'symlink'in record:assert path.is_symlink() and os.readlink(path)==record['symlink'] and path.lstat().st_uid==0,name
  else:assert not path.is_symlink() and sha(path)==record['sha256'] and path.stat().st_uid==0 and not path.stat().st_mode&0o022,name
 assert not any(p.name in ['lurker-fs','lklfuse'] or p.name.startswith('libfuse') for p in prefix.rglob('*'))
 report['manifest_entries_verified']=len(manifest['files']);report['bundled_artifacts']=manifest['bundled_artifacts'];report['userspace_filesystem']=manifest['userspace_filesystem'];report['host_libraries']=manifest['host_libraries'];report['installed_manifest_sha256']=sha(prefix/'share/lurker/manifest.json');report['products']={n:{'path':str(prefix/'bin'/n),'sha256':sha(prefix/'bin'/n)} for n in ['lurker','lurker-helper','lurker-desktop']};report['launcher_resolution']={n:str(pathlib.Path('/usr/bin/'+n).resolve()) for n in ['lurker','lurker-desktop']}
 assert report['launcher_resolution']['lurker']==str(prefix/'bin/lurker');sudo('rm','--',sealed);report.update(status='passed',finished=time.time(),root_free_after=shutil.disk_usage('/').free);save();floor()
except BaseException as e:report.update(status='failed',error=repr(e),finished=time.time());save();raise
print(json.dumps({'status':report['status'],'package':report['installed_package'].strip(),'verified_entries':report['manifest_entries_verified'],'products':report['products']}))
