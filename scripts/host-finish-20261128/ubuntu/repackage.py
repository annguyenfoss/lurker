#!/usr/bin/env python3
"""Restage the verified 33b45aa Rust build; preserve native producer identity."""
import hashlib,json,os,shutil,signal,subprocess,sys,tarfile,time
from pathlib import Path
assert os.getuid()==os.geteuid()==1300 and os.uname().nodename=='ubuntu-core-01'
COMMIT='33b45aa2f7967027f245da9bbeb7e2b74498c06a'
JOB=Path('/tmp/lurker-matrix-1300/runs/20261128T072646Z-c1e1bd8a-ubuntu')
SOURCE=JOB/'source'
WORK=Path.home()/'.cache/lurker/native-fresh-20261127-ubuntu/e927-build-storage'
assert os.path.ismount(WORK)
OLD=WORK/'host-finish-20261128'/COMMIT
OUT=OLD/'package-retry-1';OUT.mkdir(mode=0o700)
ENV=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',TMPDIR=str(WORK/'tmp'))
old=json.loads((WORK/'inputs/source-manifest-e927e40.json').read_text())['files']
new=json.loads((JOB/'source-manifest.json').read_text())['files']
names=[name for name in new if name in ['scripts/build-linux-userspace.py','scripts/linux_wx.py','scripts/linux_private_elf.py'] or name.startswith(('native/linux-userspace/','native/veracrypt/')) and not name.endswith('.md')]
assert names and all(old.get(name)==new[name] for name in names)
(OUT/'native-input-equivalence.json').write_text(json.dumps({'producer_source':'e927e40bb235815343302677531d48f1afa4f939','consumer_source':COMMIT,'identical_input_files':{name:new[name] for name in names},'excluded':'Markdown documentation only'},indent=2)+'\n')
def sha(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def guard():
    for path in [Path("/"), WORK, Path.home() / ".cargo"]:
        assert shutil.disk_usage(path).free >= 2 * 1024**3, ("space floor", str(path))
    available = next(int(line.split()[1]) * 1024 for line in Path("/proc/meminfo").read_text().splitlines() if line.startswith("MemAvailable:"))
    assert available >= 512 * 1024**2, ("RAM floor", available)


def run(args, timeout=3600):
    guard()
    child = subprocess.Popen(list(map(str, args)), env=ENV, start_new_session=True)
    deadline = time.monotonic() + timeout
    try:
        while child.poll() is None:
            guard()
            assert time.monotonic() < deadline, "stage timeout"
            time.sleep(2)
    finally:
        if child.poll() is None:
            os.killpg(child.pid, signal.SIGTERM)
            try:
                child.wait(timeout=10)
            except subprocess.TimeoutExpired:
                os.killpg(child.pid, signal.SIGKILL)
                child.wait()
    assert child.returncode == 0, (args[0], child.returncode)

crypto=OUT/'crypto';shutil.copytree(WORK/'crypto-ubuntu-e927',crypto,symlinks=True)
original=json.loads((crypto/'artifact-manifest.json').read_text())
(OUT/'original-native-envelope.json').write_text(json.dumps(original,indent=2)+'\n')
assert original['source_commit']=='e927e40bb235815343302677531d48f1afa4f939'
(crypto/'artifact-manifest.json').unlink()
stage=[sys.executable,SOURCE/'scripts/stage-unix.py']
identity=['--source-root',SOURCE,'--source-commit',COMMIT,'--source-manifest',JOB/'source-manifest.json']
run([*stage,'record',*identity,'--kind','veracrypt-userspace','--directory',crypto,'--output',crypto/'artifact-manifest.json'])
binaries=WORK/'cargo-target/debug';record=OLD/'rust-binaries.json'
compiled=json.loads(record.read_text())
assert compiled['source_commit']==COMMIT
for name,item in compiled['files'].items():assert sha(binaries/name)==item['sha256']
args=[*stage,'stage',*identity,'--desktop','--binaries',binaries,'--binary-manifest',record,'--output',OUT/'stage']
for backend in ['luks','luks1','veracrypt','gocryptfs','cryfs','cryptomator']:args+=['--select',backend]
for kind,path in [('veracrypt-userspace',crypto),('gocryptfs',Path.home()/'.cache/lurker/final-16aa1f4/gocryptfs'),('cryfs',WORK.parent/'cryfs-donor-195b56b'),('cryptomator',OLD/'donor/cryptomator')]:args+=['--backend',kind+'='+str(path)]
run(args)
archive=OUT/'stage/package.tar.gz';package=OUT/'lurker.deb'
run([sys.executable,SOURCE/'scripts/build-linux-package.py','--archive',archive,'--sha256',sha(archive),'--source-commit',COMMIT,'--version','0.1.0+hostfinish20261128.'+COMMIT[:7],'--output',package])
receipt={'status':'passed','source_commit':COMMIT,'harness_commit':os.environ['LURKER_TEST_SOURCE_COMMIT'],'rust_runner_job':str(JOB),'package_runner_job':os.environ['LURKER_TEST_JOB_DIR'],'cargo_target':str(binaries.parent),'archive':str(archive),'archive_sha256':sha(archive),'package':str(package),'package_sha256':sha(package),'binaries':{name:sha(binaries/name) for name in ['lurker','lurker-helper','lurker-desktop']},'native_input_equivalence':str(OUT/'native-input-equivalence.json'),'original_native_envelope':str(OUT/'original-native-envelope.json'),'cryptomator_donor_commit':'e71db1bd6b2d76567fbf0e61cb826a88fa6df817','cryptomator_donor_archive_sha256':'2e3ea3d71652932c79c724872fdbec4680eb9440defea6c58fd1c27e39c4657a'}
(OLD/'candidate.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt))
