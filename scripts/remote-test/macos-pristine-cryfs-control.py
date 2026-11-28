#!/usr/bin/env python3
"""Compare corrected installed CLI with literal upstream CryFS on one native exFAT backing."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

assert os.getuid() == os.geteuid() == 501
job=Path(os.environ['LURKER_TEST_JOB_DIR']);tree=Path(__file__).resolve().parents[2]
build_path=Path('/var/folders/v4/ygpb7xgn3vd_p18mtk1ggmfr0000gn/T/lurker-matrix-501/runs/20261128T141614Z-ca8ad6d4-macos/pristine-cryfs.json')
build=json.loads(build_path.read_text());assert build['status']=='built-pristine-pinned-upstream' and build['source_patches']==[]
assert build['tracked_source_before']==build['tracked_source_after']
binary=Path(build['binary']);assert hashlib.file_digest(binary.open('rb'),'sha256').hexdigest()==build['binary_sha256']
source=Path(build['root'])/'source'
assert not subprocess.check_output(['git','diff','--binary','HEAD'],cwd=source)
for name,digest in build['tracked_source_before'].items():assert hashlib.sha256((source/name).read_bytes()).hexdigest()==digest,name
argv=[sys.executable,str(tree/'scripts/remote-test/macos-namespace-boundary.py'),'exfat','--app','/usr/local/libexec/lurker-qualification/host-finish-20261128-b1219d28fd90/Lurker.app','--cli-sha256','bbd09481b3522b8965accb11f513c33e44ec83a35839ca2b435e17de35a00997','--packaged-engine-sha256','d124a2e0f02221fb2da9d356f29e27064e19a7cb6b91936c8b80ffdfd9551a61','--product-commit','b1219d28fd90bbc26c0c20378fe27fc66efd34df','--direct-engine',str(binary),'--direct-engine-sha256',build['binary_sha256']]
p=subprocess.run(argv,capture_output=True,text=True,timeout=500)
(job/'pristine-boundary.log').write_text(p.stdout+p.stderr)
assert p.returncode==0,p.stdout+p.stderr
path=Path(json.loads(p.stdout.splitlines()[-1])['receipt']);value=json.loads(path.read_text())
assert value['status']=='diagnostic-completed' and value['backing_worker_exit']==0 and not value['backing_mounted']
assert len(value['cases'])==2
product,direct=value['cases'];assert product['route']=='product' and direct['route']=='direct-engine'
assert len(product['workload']['syscalls'])==len(direct['workload']['syscalls'])==15
assert all(row['errno']==0 for row in product['workload']['syscalls'])
for row in direct['workload']['syscalls']:
    assert row['errno']==(5 if row['operation'].startswith('chmod-') else 0),row
assert direct['probe_worker_exit']==direct['reopen_worker_exit']==0
for case in [product,direct]:
    assert case['reopen']['deleted_names_absent']
    assert case['reopen']['protected_sha256']==case['workload']['protected_sha256']
record={'status':'passed-pristine-upstream-and-corrected-installed-cli-comparison','harness_source':os.environ['LURKER_TEST_SOURCE_COMMIT'],'pristine_build_receipt':str(build_path),'upstream_revision':build['upstream_revision'],'upstream_source_patches':[],'upstream_binary_sha256':build['binary_sha256'],'boundary_receipt':str(path),'boundary_sha256':hashlib.file_digest(path.open('rb'),'sha256').hexdigest(),'corrected_cli_all_15_errno0':True,'pristine_mkdir_errno0_chmod_errno5':True,'both_reopen_hashes_and_deleted_absence':True,'direct_workers_exit':[0,0],'backing_exit':0,'desktop_tested':False}
destination=job/'pristine-comparison.json';destination.write_text(json.dumps(record,indent=2)+'\n');print(json.dumps({'status':record['status'],'receipt':str(destination)}))
