#!/usr/bin/env python3
"""Installed CLI/native payload and four helper namespace scopes on repaired UFS2."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

assert os.uname().nodename=='ubuntu-core-01' and os.getuid()==os.geteuid()==1300
SOURCE=Path.cwd()
WORK=Path.home()/'.cache/lurker/native-fresh-20261127-ubuntu/e927-build-storage'
ROOT=WORK/'ufs2-independent-20261128'
PRODUCT='33b45aa2f7967027f245da9bbeb7e2b74498c06a'
PREFIX=Path('/usr/lib/lurker')
ENV=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
for key in ['LD_PRELOAD','LD_LIBRARY_PATH','LURKER_HELPER','LURKER_BACKEND_DIR','LURKER_USERSPACE_DIR','LURKER_FILESYSTEM_HELPER','JAVA_TOOL_OPTIONS','JDK_JAVA_OPTIONS','_JAVA_OPTIONS','CLASSPATH']:
    ENV.pop(key,None)


def sha(path):
    with Path(path).open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()


installed=json.loads((PREFIX/'share/lurker/manifest.json').read_text())
assert installed['source_commit']==PRODUCT
build=json.loads((ROOT/'candidate-build.json').read_text())
assert sha('/usr/local/bin/fuse-ufs')==build['binary_sha256']
if sys.argv[1]=='qualify':
    root=ROOT/'qualification'
    root.mkdir(mode=0o700)
    native=root/'native'
    native.mkdir(mode=0o700)
    payload=WORK.parent/'fixture-storage/payload'
    h=SOURCE/'scripts/test-filesystem-cli.py'
    args=[sys.executable,str(h),'--binary','/usr/bin/lurker','--backend','luks','--cipher','aes','--credential','keyfile',
          '--auto-detect','--filesystem','ufs2','--size-gb','0.25','--root',str(native),'--commit',PRODUCT,'--payload-dir',str(payload)]
    subprocess.run(args,env=ENV,check=True,timeout=600)
    receipts=list(native.glob('lurker-fs-cli-*/result.json'))
    assert len(receipts)==1
    row=json.loads(receipts[0].read_text())
    assert row['status']=='passed' and not row['mount_remaining'] and row['verify_sha256']==row['append_sha256']
    plan={'source_commit':PRODUCT,'harness_commit':os.environ['LURKER_TEST_SOURCE_COMMIT'],'root':str(root/'namespace'),
          'public':str(root/'mounts'),'prefix':str(PREFIX),'payload':str(payload),'helper_sha256':sha(PREFIX/'bin/lurker-helper'),
          'payload_harness':str(h),'payload_harness_sha256':sha(h),'namespace_script':str(SOURCE/'scripts/test-mounted-namespace.py'),
          'namespace_sha256':'9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6',
          'namespace_revision':'0071bd80c7e9d45e37a163630836b78f6a0d8cf9',
          'backing':{key:row[key] for key in ['backend','source','keyfile','keyfile_sha256']},
          'protected_payload_sha256':row['verify_sha256'],'new_cipher_parent':'ufs2-candidate-folder-ciphers',
          'cryptomator_helper_jar_sha256':'216831ca8a3b8abadf2d5118056768423e20779ea3e788c9c68e3698dde2d65f',
          'sdk_donor':{'source':'e71db1bd6b2d76567fbf0e61cb826a88fa6df817','identity_policy':'retained exact producer; native mounted validation here'},
          'native_filesystem':'fuse.ufs','native_name':'native-ufs2','backing_label':'ufs2','prefill_bytes':33554432,'protect_payload_and_padding':True,
          'driver_path':'/usr/local/bin/fuse-ufs','driver_sha256':build['binary_sha256']}
    path=root/'namespace-plan.json'
    path.write_text(json.dumps(plan,indent=2)+'\n')
    subprocess.run([sys.executable,str(SOURCE/'scripts/host-finish-20261128/ubuntu/namespace.py'),str(path)],env=ENV,check=True,timeout=1200)
elif sys.argv[1]=='audit':
    namespace=json.loads((ROOT/'qualification/namespace/result.json').read_text())
    assert namespace['status']=='passed' and len(namespace['cases'])==4
    for row in namespace['cases']:
        probe=row['namespace']
        assert row['status']=='passed' and row['absence_after_reopen'] and not row['mount_remaining']
        assert len(probe['actions'])==11 and all(a['status']=='passed' for a in probe['actions'])
        assert probe['worker_exited_zero'] and probe['protected_unchanged'] and not probe['test_directory_remaining']
        if row['backend'] in ['gocryptfs','cryfs','cryptomator']:
            assert row['verified_after_backing_reopen'] and row['reopen_payload_sha256']==row['expected_payload_sha256']
    for relative,item in installed['files'].items():
        path=PREFIX/relative
        assert path.lstat().st_uid==0
        if 'symlink' in item:assert path.is_symlink() and os.readlink(path)==item['symlink']
        else:assert not path.is_symlink() and sha(path)==item['sha256'] and not path.stat().st_mode&0o022
    loops=subprocess.check_output(['sudo','-n','losetup','-l'],text=True,timeout=15)
    mappers=subprocess.check_output(['sudo','-n','dmsetup','ls'],text=True,timeout=15)
    assert not loops.strip() and mappers.strip()=='No devices found'
    mounts=[line for line in Path('/proc/self/mountinfo').read_text().splitlines() if ' - fuse.' in line or '/dev/mapper/lurker_' in line]
    assert not mounts
    processes=[line for line in subprocess.check_output(['sudo','-n','/usr/bin/ps','-eo','pid,ppid,uid,lstart,args'],text=True,timeout=15).splitlines() if '/usr/lib/lurker/' in line or '/usr/local/bin/fuse-ufs' in line or '/usr/local/libexec/lurker-ufs2-qualification-20261128/' in line]
    assert not processes
    sessions=list(Path('/tmp/lurker-folders-1300').glob('session-*/session.json'))
    assert not sessions
    verify=subprocess.check_output(['sudo','-n','dpkg','-V','lurker'],text=True,timeout=30)
    assert not verify.strip()
    report={'status':'passed','product_source':PRODUCT,'harness_source':os.environ['LURKER_TEST_SOURCE_COMMIT'],
            'driver_build':build,'driver_install':json.loads((ROOT/'driver-install.json').read_text()),
            'namespace_receipt_sha256':sha(ROOT/'qualification/namespace/result.json'),'namespace_actions':44,'namespace_scopes':4,
            'package_manifest_entries':len(installed['files']),'mounts':mounts,'loops':loops,'mappers':mappers,'processes':processes,
            'dpkg_verify':verify,'boot':Path('/proc/sys/kernel/random/boot_id').read_text().strip()}
    (ROOT/'qualification/final-audit.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:report[k] for k in ['status','product_source','namespace_actions','namespace_scopes','package_manifest_entries']}))
else:raise ValueError(sys.argv[1])
