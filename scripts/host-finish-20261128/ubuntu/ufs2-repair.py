#!/usr/bin/env python3
"""Build and deliver only the external Ubuntu UFS2 userspace prerequisite."""
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile

assert os.uname().nodename == 'ubuntu-core-01' and os.getuid() == os.geteuid() == 1300
WORK = Path.home() / '.cache/lurker/native-fresh-20261127-ubuntu/e927-build-storage'
ROOT = WORK / 'ufs2-independent-20261128'
PIN = '51f0f3cc5c1c68b2b1e93d23cfdd6e0d720c841f'
SEAL = Path('/usr/local/libexec/lurker-ufs2-qualification-20261128')
ENV = dict(os.environ, PATH=str(Path.home()/'.cargo/bin')+':'+os.environ['PATH'], CARGO_BUILD_JOBS='1',
           CARGO_TARGET_DIR=str(WORK.parent/'fuse-ufs-target'), PYTHONDONTWRITEBYTECODE='1')


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def run(args, **kwargs):
    assert shutil.disk_usage('/').free >= 2*1024**3 and shutil.disk_usage(WORK).free >= 2*1024**3
    return subprocess.run(list(map(str,args)), env=ENV, check=True, timeout=kwargs.pop('timeout',180), **kwargs)


if sys.argv[1] == 'build':
    out = ROOT/'candidate-build'
    out.mkdir(mode=0o700)
    source=out/'source'
    source.mkdir(mode=0o700)
    archive=subprocess.check_output(['git','-C',str(WORK.parent/'fuse-ufs'),'archive',PIN],timeout=25)
    with tarfile.open(fileobj=io.BytesIO(archive)) as tree:
        for item in tree.getmembers():
            if item.isfile() or item.isdir(): tree.extract(item,source,filter='data')
    before={str(p.relative_to(source)):sha(p) for p in source.rglob('*') if p.is_file()}
    patch=Path.cwd()/'native/linux-ufs2/fragment-boundary.patch'
    assert before['rufs/src/ufs/balloc.rs']=='917fc29e0abb2c761e90877978c06e65b1f6c46671bee13f95a4f3a084e89c53'
    run(['patch','--batch','--fuzz=0','-p1','-i',patch],cwd=source)
    after={str(p.relative_to(source)):sha(p) for p in source.rglob('*') if p.is_file()}
    assert {name for name in before if before[name]!=after[name]}=={'rufs/src/ufs/balloc.rs'}
    for path in source.rglob('*.rs'):os.utime(path,None)
    stages=[]
    for label,args in [('check',['cargo','check','-p','rufs','-p','fuse-ufs','--no-default-features','-F','Linux','--locked','--offline']),('unit',['cargo','test','-p','rufs','--lib','--locked','--offline']),('build',['cargo','build','--release','-p','fuse-ufs','--no-default-features','-F','Linux','--locked','--offline'])]:
        log=out/(label+'.log')
        with log.open('wb') as stream:run(args,cwd=source,stdout=stream,stderr=subprocess.STDOUT,timeout=900)
        stages.append({'name':label,'argv':args,'log':str(log),'sha256':sha(log),'exit_code':0})
    counts=re.findall(r'test result: ok\. (\d+) passed; (\d+) failed; (\d+) ignored', (out/'unit.log').read_text())
    assert counts and all(int(f)==0 for _,f,_ in counts)
    binary=out/'fuse-ufs'
    shutil.copy2(Path(ENV['CARGO_TARGET_DIR'])/'release/fuse-ufs',binary)
    installed=SEAL/'candidate-fuse-ufs'
    assert not installed.exists()
    run(['sudo','-n','/usr/bin/install','-m755',binary,installed])
    assert sha(installed)==sha(binary)
    receipt={'status':'built','source_commit':os.environ['LURKER_TEST_SOURCE_COMMIT'],'driver_base_pin':PIN,
             'source_archive_sha256':hashlib.sha256(archive).hexdigest(),'patch_sha256':sha(patch),
             'source_files_before':before,'source_files_after':after,'stages':stages,
             'unit_counts':{'passed':sum(int(p) for p,_,_ in counts),'failed':0,'ignored':sum(int(i) for _,_,i in counts)},
             'binary':str(installed),'binary_sha256':sha(installed),'workers':1,
             'rustc':subprocess.check_output([str(Path.home()/'.cargo/bin/rustc'),'-V'],text=True).strip()}
    (ROOT/'candidate-build.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps({k:receipt[k] for k in ['status','binary','binary_sha256','unit_counts']}))
elif sys.argv[1]=='verify-reconstruction':
    build=json.loads((ROOT/'candidate-build.json').read_text())
    source=ROOT/'reconstructed-source'
    source.mkdir(mode=0o700)
    upstream='ee5c4a447da98220a11edb69a225d51379afc4fb'
    archive=subprocess.check_output(['git','-C',str(WORK.parent/'fuse-ufs'),'archive',upstream],timeout=25)
    with tarfile.open(fileobj=io.BytesIO(archive)) as tree:
        for item in tree.getmembers():
            if item.isfile() or item.isdir():tree.extract(item,source,filter='data')
    patches=Path.cwd()/'native/linux-ufs2'
    run(['patch','--batch','--fuzz=0','-p1','-i',patches/'retained-prerequisites.patch'],cwd=source)
    before={str(p.relative_to(source)):sha(p) for p in source.rglob('*') if p.is_file()}
    assert before==build['source_files_before']
    run(['patch','--batch','--fuzz=0','-p1','-i',patches/'fragment-boundary.patch'],cwd=source)
    after={str(p.relative_to(source)):sha(p) for p in source.rglob('*') if p.is_file()}
    assert after==build['source_files_after']
    old=WORK/'mounted-namespace-0071bd8-fresh'
    originals={}
    for name,value in [('ufs2-failure-before-close-v2.tar','57bb7179fa819a861700b91f15e70d4234b57f7198d9925ccb0ac0c5e35c72ef'),('fixtures/ufs2/vault.img','d45dc18df873d53f0e33e20d428fa4f11ca88d20693e83f389fa1c625921836c')]:
        assert sha(old/name)==value
        originals[str(old/name)]=value
    receipt={'status':'passed','upstream_pin':upstream,'compiled_base_pin':PIN,
             'regular_source_files_verified_before_and_after':len(after),
             'retained_prerequisites_patch_sha256':sha(patches/'retained-prerequisites.patch'),
             'fragment_patch_sha256':sha(patches/'fragment-boundary.patch'),
             'compiled_binary_sha256':build['binary_sha256'],'originals_unchanged':originals,
             'harness_source':os.environ['LURKER_TEST_SOURCE_COMMIT']}
    (ROOT/'reconstruction-custody.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt))
elif sys.argv[1]=='install':
    build=json.loads((ROOT/'candidate-build.json').read_text())
    control=json.loads((ROOT/'diagnosis-candidate-v2/result.json').read_text())
    assert control['status']=='candidate-matched-control-passed' and control['driver_exit_via_waiting_sudo']==0
    assert not any(' - fuse.' in line for line in Path('/proc/self/mountinfo').read_text().splitlines())
    ps=subprocess.check_output(['sudo','-n','/usr/bin/ps','-eo','pid,args'],text=True,timeout=15)
    assert not any('/usr/local/bin/fuse-ufs' in line or str(SEAL/'candidate-fuse-ufs') in line for line in ps.splitlines())
    active=Path('/usr/local/bin/fuse-ufs')
    assert sha(active)=='78c7e182b87d1e7ad7d3ba21ad49d79444e55db70c9a740788efff57a936b7cb'
    assert sha(build['binary'])==build['binary_sha256']
    backup=SEAL/'installed-before-fragment-repair'
    assert not backup.exists()
    run(['sudo','-n','/usr/bin/cp','--preserve=mode,ownership,timestamps',active,backup])
    assert sha(backup)==sha(active)
    temporary=Path('/usr/local/bin/.fuse-ufs-ubuntu-fragment-candidate')
    assert not temporary.exists()
    run(['sudo','-n','/usr/bin/install','-m755',build['binary'],temporary])
    run(['sudo','-n','/usr/bin/mv','-T',temporary,active])
    assert sha(active)==build['binary_sha256']
    receipt={'status':'installed','driver_path':str(active),'driver_sha256':sha(active),'backup':str(backup),
             'backup_sha256':sha(backup),'build_receipt_sha256':sha(ROOT/'candidate-build.json'),
             'package_unchanged':subprocess.check_output(['dpkg-query','-W','lurker'],text=True).strip()}
    (ROOT/'driver-install.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt))
else:
    raise ValueError(sys.argv[1])
