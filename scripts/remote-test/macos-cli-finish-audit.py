#!/usr/bin/env python3
"""Finish the explicitly CLI-only host scope with exact prior receipts and the new pristine control."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import plistlib
import subprocess

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--comparison',type=Path,required=True)
args=parser.parse_args()
assert os.getuid()==os.geteuid()==501
base=Path('/var/folders/v4/ygpb7xgn3vd_p18mtk1ggmfr0000gn/T/lurker-matrix-501/runs')
package=json.loads((base/'20261128T090535Z-d18d74db-macos/frozen-package.json').read_text())
prior=json.loads((base/'20261128T094804Z-2a6b6754-macos/installed-audit.json').read_text())
comparison=json.loads(args.comparison.read_text())
assert comparison['status']=='passed-pristine-upstream-and-corrected-installed-cli-comparison'
assert comparison['upstream_source_patches']==[] and comparison['corrected_cli_all_15_errno0'] and comparison['pristine_mkdir_errno0_chmod_errno5']
def sha(p):return hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
app=Path(package['installed_app'])
for name,digest in package['files_sha256'].items():
    p=app/name;assert sha(p)==digest and p.stat().st_uid==0 and not p.stat().st_mode&0o022,name
for name,target in package['symlinks'].items():assert os.readlink(app/name)==target
subprocess.run(['/usr/bin/codesign','--verify','--deep','--strict',str(app)],check=True,capture_output=True,timeout=45)
carried={}
for stage in ['installed-native-xfs','installed-native-btrfs','installed-apfs-owners-regression','installed-ext4-boundary-and-desktop','installed-exfat-boundary-and-desktop']:
    receipt=prior['receipts'][stage];path=Path(receipt['path']);assert sha(path)==receipt['sha256']
    value=json.loads(path.read_text());assert not value.get('mount_remaining',value.get('backing_mounted',True))
    carried[stage]={'receipt':str(path),'sha256':receipt['sha256'],'scope':'Previously passed exact frozen CLI operations; desktop evidence is not a required gate under the explicit current user instruction.'}
for registry,pattern in [(Path('/private/tmp/lurker-macos-filesystems-501'),'session-*'),(Path('/private/tmp/lurker-folders-501'),'*/session.json')]:assert not list(registry.glob(pattern))
alias=Path('/usr/local/libexec/lurker-filesystems/native-guardian-v2');assert str(alias.resolve(strict=True))==package['native_prerequisite']['prefix']
assert not list(alias.parent.glob('native-guardian-v2.host-finish-held-*'))
assert not Path('/usr/local/libexec/lurker-qualification/release-ui-20261128').exists()
mounts=subprocess.check_output(['/sbin/mount'],text=True);assert '/private/tmp/lurker-' not in mounts and 'native-lkl-' not in mounts
boot=subprocess.check_output(['/usr/sbin/sysctl','-n','kern.boottime'],text=True);assert 'sec = 1795846978, usec = 652740' in boot
images=plistlib.loads(subprocess.check_output(['/usr/bin/hdiutil','info','-plist']))['images'];assert all('lurker-' not in row['image-path'] for row in images)
crypto=subprocess.run([str(app/'Contents/Helpers/lurker-veracrypt'),'-t','--list','--verbose','--non-interactive'],capture_output=True,text=True,timeout=20)
assert 'Error: No volumes mounted.' in crypto.stdout+crypto.stderr
assert '.veracrypt_aux_mnt' not in mounts
guardians=[]
for old in prior['resources']['intentional_negative_guardians']:
    root=Path(old['fixture']);p=subprocess.run([str(root/'client'),str(root/'session0'),'query'],capture_output=True,timeout=10)
    assert p.returncode==0 and len(p.stdout)==512 and not (root/'mount').is_mount()
    n=lambda at,size:int.from_bytes(p.stdout[at:at+size],'big')
    assert n(12,2)==5 and n(280,4)==n(284,4)==1
    assert n(112,8)==old['pid'] and [n(120,8),n(128,8)]==old['birth'] and n(300,4)==old['sticky_error']
    guardians.append(old)
value={'status':'passed-cli-only-finish-audit','source':os.environ['LURKER_TEST_SOURCE_COMMIT'],'product_source':package['source_commit'],'dmg_sha256':package['dmg_sha256'],'scope':'User explicitly excludes desktop testing; no UI permission required or changed. Existing CLI evidence carried forward only under verified unchanged receipts and shipped artifact hashes.','carried_cli_receipts':carried,'pristine_comparison':str(args.comparison),'pristine_comparison_sha256':sha(args.comparison),'frozen_bundle_unchanged':True,'boot':boot,'mount_table':mounts,'intentional_negative_guardians':guardians,'unused_ui_tool_removed':True}
p=Path(os.environ['LURKER_TEST_JOB_DIR'])/'cli-finish-audit.json';p.write_text(json.dumps(value,indent=2)+'\n');print(json.dumps({'status':value['status'],'receipt':str(p)}))
