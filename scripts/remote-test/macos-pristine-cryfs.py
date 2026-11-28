#!/usr/bin/env python3
"""Build literal pinned upstream CryFS sources, with external compiler/pkg-config selection only."""
import hashlib
import json
import os
from pathlib import Path
import subprocess

assert os.getuid() == os.geteuid() == 501
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
tree = Path(__file__).resolve().parents[2]
cache = Path.home()/'.cache/lurker/native/folder-build'
original = cache/'cryfs-5d0cc36785d93e12250696a3ffc928042f2e8d61'
root = Path(os.environ['LURKER_NATIVE_CACHE_DIR'])/'pristine-cryfs'
root.mkdir(parents=True)
src = root/'source'
record = {'status':'building','source_commit':os.environ['LURKER_TEST_SOURCE_COMMIT'], 'upstream_revision':'5d0cc36785d93e12250696a3ffc928042f2e8d61','source_patches':[], 'root':str(root),'commands':[]}
def save(): (job/'pristine-cryfs.json').write_text(json.dumps(record,indent=2)+'\n')
def run(argv, cwd=None, env=None, timeout=120):
    argv=list(map(str,argv));log=job/('pristine-cryfs-'+str(len(record['commands']))+'.log')
    with log.open('wb') as stream: p=subprocess.run(argv,cwd=cwd,env=env,stdout=stream,stderr=subprocess.STDOUT,timeout=timeout)
    record['commands'].append({'argv':argv,'cwd':str(cwd) if cwd else None,'exit':p.returncode,'log':str(log),'sha256':hashlib.file_digest(log.open('rb'),'sha256').hexdigest()});save()
    if p.returncode:raise RuntimeError(str(log))
    return log.read_text()
def inventory():
    assert run(['git','rev-parse','HEAD'],src).strip()==record['upstream_revision']
    assert run(['git','diff','--binary','HEAD'],src)==''
    assert not run(['git','submodule','status','--recursive'],src).startswith(('-','+','U'))
    paths=subprocess.check_output(['git','ls-files','-z','--recurse-submodules'],cwd=src).split(b'\0')
    return {os.fsdecode(p):hashlib.sha256((src/os.fsdecode(p)).read_bytes()).hexdigest() for p in paths if p}
try:
    run(['/bin/cp','-cR',original,src])
    record['tracked_source_before']=inventory()
    pkg = root/'pkgconfig';pkg.mkdir()
    metadata=Path('/usr/local/lib/pkgconfig/fuse-t.pc').read_bytes();(pkg/'fuse.pc').write_bytes(metadata)
    record['pkgconfig_selection']={'source':'/usr/local/lib/pkgconfig/fuse-t.pc','alias':str(pkg/'fuse.pc'),'sha256':hashlib.sha256(metadata).hexdigest(),'scope':'unmodified upstream find-module fuse selects the same installed FUSE-T1.2.9 runtime; no CMake/source patch'}
    llvm=Path('/opt/homebrew/opt/llvm@19')
    env={**os.environ,'PATH':'/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin','CONAN_HOME':str(cache/'conan'),'CC':str(llvm/'bin/clang'),'CXX':str(llvm/'bin/clang++'),'CXXFLAGS':'-nostdinc++ -isystem '+str(llvm/'include/c++/v1'),'PKG_CONFIG_PATH':str(pkg)+':/usr/local/lib/pkgconfig:/opt/homebrew/lib/pkgconfig','CMAKE_BUILD_PARALLEL_LEVEL':'2'}
    record['build_environment']={k:env[k] for k in ['CC','CXX','CXXFLAGS','PKG_CONFIG_PATH','CONAN_HOME']}
    run([env['CXX'],'--version']);save()
    conan=['/opt/homebrew/bin/uv','tool','run','--from','conan==2.32.0','conan']
    run(conan+['build','.','-s','build_type=Release','--build=missing','-c','tools.build:jobs=2','-o','&:build_tests=False','-o','&:update_checks=False','--lockfile',tree/'native/folder/cryfs/conan.lock'],src,env,timeout=1200)
    binary=src/'build/Release/src/cryfs-cli/cryfs'
    record['binary']=str(binary);record['binary_sha256']=hashlib.file_digest(binary.open('rb'),'sha256').hexdigest()
    run([binary,'--version'],src,env)
    record['tracked_source_after']=inventory()
    assert record['tracked_source_before']==record['tracked_source_after']
    run(['/usr/bin/otool','-L',binary]);record['status']='built-pristine-pinned-upstream'
except Exception as error:
    record.update(status='failed-retained',error=repr(error))
finally:save()
print(json.dumps({'status':record['status'],'receipt':str(job/'pristine-cryfs.json')}))
raise SystemExit(0 if record['status']=='built-pristine-pinned-upstream' else 1)
