"""Audit exact installed acceptance receipts and leave no owned live resources."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == 'gentoo-core-01'
base = Path('/srv/lurker-native-fresh-20261127-gentoo/host-finish-20261128')
installed = json.loads(Path('/var/cache/lurker-host-finish-gentoo-20261128/install.json').read_text())
commit = installed['source_commit']
root = base / ('acceptance-' + commit[:12])
acceptance = json.loads((root / 'result.json').read_text())
assert acceptance['status'] == 'passed' and acceptance['source_commit'] == commit
privacy = json.loads((root / 'privacy/result.json').read_text())
assert privacy['status'] == 'passed' and len(privacy['cases']) == 4
assert privacy['actual_uid'] == privacy['actual_euid'] == privacy['actual_gid'] == privacy['actual_egid'] == 1300
foreign_count = 0
for case in privacy['cases']:
    assert case['status'] == 'passed' and len(case['final_five_payload_sha256']) == 5 and not case['mount_remaining']
    assert len(case['privacy_phases']) == 3
    for phase in case['privacy_phases']:
        p = phase['native_identity']
        assert (p['root_uid'], p['root_gid'], p['root_mode']) == (1300,1300,'0o700')
        assert p['mount']['filesystem'] == 'ntfs3' and 'TYPE=ntfs' in p['independent_blkid']
        f = phase['foreign']
        assert f['status'] == 'passed' and f['actual_uid'] == f['effective_uid'] == 65534
        assert f['public_control_read'] and int(f['cap_effective'].split()[1],16) == 0
        assert len(f['operations']) == 4 and all(x['result']=='denied' for x in f['operations'])
        foreign_count += len(f['operations'])
preservation = json.loads((root / 'preservation/result.json').read_text())
assert preservation['status'] == 'observed-old-insecure-metadata-preserved-not-privacy-pass'
assert preservation['original_unchanged'] and preservation['key_unchanged'] and not preservation['mount_remaining']
namespace = json.loads((root / 'namespace/result.json').read_text())
assert namespace['status'] == 'passed' and namespace['counts'] == {'passed_native':1,'passed_directory':3}
assert not namespace['unknown_state'] and not namespace['floor_failed'] and not namespace['owned_mounts_remaining']
scopes = [namespace['cases'][0], *namespace['cases'][0]['engines']]
for scope in scopes:
    worker = scope['namespace_result']
    assert scope['status'] == 'passed' and scope['deleted_namespace_absent_after_normal_reopen']
    assert worker['worker_exited_zero'] and worker['worker_exit_code'] == 0 and worker['native_wait_status'] == 0
    assert len(worker['actions']) == 11 and all(a['status']=='passed' for a in worker['actions'])
    assert worker['protected_before'] == worker['protected_after'] and worker['protected_unchanged']
def command(args):
    result = subprocess.run(args, capture_output=True, text=True, timeout=30)
    assert result.returncode == 0, (args,result.stderr)
    return dict(command=args,exit_code=result.returncode,stdout=result.stdout,stderr=result.stderr)
loops = command(['/usr/bin/sudo','-n','/usr/bin/losetup','--list','--json'])
assert not json.loads(loops['stdout']).get('loopdevices',[])
mappers = command(['/usr/bin/sudo','-n','/usr/bin/dmsetup','ls'])
assert not mappers['stdout'].strip() or mappers['stdout'].strip() == 'No devices found'
mounts = Path('/proc/self/mountinfo').read_text().splitlines()
assert not any('/acceptance-' in line or '/tmp/lurker-host-finish-gentoo-ntfs-' in line for line in mounts)
processes = []
for p in Path('/proc').iterdir():
    if not p.name.isdecimal(): continue
    try:
        executable = os.readlink(p / 'exe')
        args = (p / 'cmdline').read_bytes().replace(b'\0',b' ').decode(errors='replace')
    except (FileNotFoundError,PermissionError,ProcessLookupError): continue
    if Path(executable).name in ['gocryptfs','cryfs','java','lurker-helper','lurker-veracrypt-create','lurker-veracrypt-userspace']:
        processes.append({'pid':int(p.name),'executable':executable,'arguments':args})
assert not processes, processes
root_process_inventory = command(['/usr/bin/sudo','-n','/usr/bin/ps','-eo','uid,pid,ppid,lstart,comm'])
root_backend_rows = [line for line in root_process_inventory['stdout'].splitlines()[1:] if line.split()[-1] in ['gocryptfs','cryfs','java','lurker-helper','lurker-desktop','lurker-veracryp']]
assert not root_backend_rows, root_backend_rows
prefix = Path('/usr/lib/lurker')
manifest = json.loads((prefix/'share/lurker/manifest.json').read_text())
def sha(path):
    with Path(path).open('rb') as stream: return hashlib.file_digest(stream,'sha256').hexdigest()
assert manifest['source_commit'] == commit
for name,value in manifest['files'].items():
    path=prefix/name
    if 'sha256' in value: assert sha(path)==value['sha256'],name
    else: assert path.is_symlink() and os.readlink(path)==value['symlink'],name
    for p in [path.resolve(),*path.resolve().parents]:
        s=p.stat(); assert s.st_uid==0 and not s.st_mode&0o022,p
module=Path(subprocess.check_output(['/usr/bin/modinfo','-n','ntfs3'],text=True).strip())
identity=dict(kernel=os.uname().release,boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip(),
              ntfs3_module={'path':str(module),'sha256':sha(module)},formatter={'path':'/usr/bin/mkntfs','sha256':sha('/usr/bin/mkntfs')})
capabilities=command([str(prefix/'bin/lurker-helper'),'capabilities'])
trusted=Path('/opt/lurker-host-finish-gentoo-20261128')
script=Path.cwd()/'DIRECTIVES/PLAN/HOST_FINISH_20261128/gentoo-recipes/finalize-admin.py'
subprocess.run(['/usr/bin/sudo','-n','/usr/bin/install','-m','0644',str(script),str(trusted/'finalize-admin.py')],check=True,timeout=30)
assert sha(script)==sha(trusted/'finalize-admin.py')
cleanup=command(['/usr/bin/sudo','-n','/usr/bin/python3',str(trusted/'finalize-admin.py')])
result=dict(status='passed',source_commit=commit,installed_products=installed['products'],
            fresh_cases=4,privacy_phases=12,foreign_denials=foreign_count,old_metadata_preserved=True,
            namespace_scopes=4,namespace_actions=44,namespace_worker_exits=[s['namespace_result']['worker_exit_code'] for s in scopes],
            identity=identity,manifest_entries_verified=len(manifest['files']),portage_objects_verified=installed['portage_objects_verified'],
            loops=loops,mappers=mappers,remaining_backend_processes=processes,root_backend_rows=root_backend_rows,capabilities=capabilities,cleanup=cleanup,
            free_bytes={p:shutil.disk_usage(p).free for p in ['/',str(base),'/tmp']},
            retained_closed_fixtures=[c['source'] for c in privacy['cases']]+[preservation['clone']],
            controller_sha256=sha(__file__))
(base/'final-audit.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['status','fresh_cases','foreign_denials','namespace_scopes','namespace_actions']}))
