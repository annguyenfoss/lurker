#!/usr/bin/env python3
"""Archive a captured disposable failure, then perform explicit nonforced cleanup.

This is manual diagnostic cleanup after product close refusal, never a product
normal-close or payload-integrity pass. Failed originals are never selected.
"""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import time

assert os.uname().nodename == 'ubuntu-core-01' and os.getuid() == os.geteuid() == 1300
assert sys.argv[1] in ['installed-v2', 'upstream-v2']
BASE = Path.home() / '.cache/lurker/native-fresh-20261127-ubuntu/e927-build-storage/ufs2-independent-20261128'
root = BASE / ('diagnosis-' + sys.argv[1])
record = json.loads((root / 'result.json').read_text())
assert record['driver_exit_via_waiting_sudo'] == 101 and record['namespace']['worker_exit_code'] == 1
assert record['boot'] == Path('/proc/sys/kernel/random/boot_id').read_text().strip()
out = root / 'manual-cleanup'
out.mkdir(mode=0o700)
report = {'status':'running', 'product_close_pass':False, 'operations':[], 'captured_result':str(root/'result.json')}


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def save():
    p = out / 'result.tmp'
    p.write_text(json.dumps(report, indent=2) + '\n')
    p.replace(out / 'result.json')


def run(args):
    value = subprocess.run(list(map(str,args)), capture_output=True, text=True, timeout=30)
    report['operations'].append({'argv':list(map(str,args)), 'exit':value.returncode, 'stdout':value.stdout, 'stderr':value.stderr})
    save()
    assert value.returncode == 0, args
    return value.stdout


def alive(process):
    path = Path('/proc') / str(process['pid'])
    try:
        content = (path/'stat').read_text().rsplit(')',1)[1].split()
    except FileNotFoundError:
        return False
    assert path.stat().st_uid == 1300 and content[19] == process['birth'], 'Process identity replaced'
    return content[0] != 'Z'


try:
    save()
    spec = importlib.util.spec_from_file_location('payload',Path.cwd()/'scripts/test-filesystem-cli.py')
    h = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(h)
    plain = root/'plain'
    actual = h.linux_mount_record(Path('/proc/self/mountinfo').read_text(),plain)
    assert actual['mount_id'] == record['plaintext_mount']['mount_id'] and actual['source'] == record['plaintext_mount']['source']
    matches=[]
    for path in Path('/tmp/lurker-folders-1300').glob('session-*/session.json'):
        session=json.loads(path.read_text())
        if session['mountpoint']==str(plain) and session['source']==str(root/'backing/cryptomator'):
            matches.append((path.parent,session))
    assert len(matches)==1
    journal,session=matches[0]
    report['session']=session
    assert not os.path.ismount(root/'backing')
    image=root/'vault.img'
    report['image_before_sha256']=sha(image)
    shutil.copy2(image,out/'failure-image.img')
    os.chmod(out/'failure-image.img',0o600)
    assert sha(image)==sha(out/'failure-image.img')==report['image_before_sha256']
    shutil.copytree(journal,out/'session-before')
    save()
    run(['/usr/bin/fusermount3','-u',plain])
    assert not os.path.ismount(plain)
    process=session['process']
    if alive(process):
        report['cooperative_signal']={'pid':process['pid'],'birth':process['birth'],'signal':'SIGTERM','after_nonforced_native_unmount':True}
        save()
        os.kill(process['pid'],signal.SIGTERM)
    for process in [session['process'],session['supervisor']]:
        deadline=time.monotonic()+25
        while alive(process) and time.monotonic()<deadline:
            time.sleep(.1)
        assert not alive(process), 'Process retained; no escalation or forced signal'
    shutil.copytree(journal,out/'session-terminal')
    before={str(p.relative_to(journal)):sha(p) for p in journal.rglob('*') if p.is_file()}
    after={str(p.relative_to(out/'session-terminal')):sha(p) for p in (out/'session-terminal').rglob('*') if p.is_file()}
    assert before==after
    report['archived_session_files']=after
    # Only this proved-terminal session is retired, with every byte retained.
    shutil.rmtree(journal)
    mapped=Path(record['backing_mount']['source'])
    assert mapped.name.startswith('lurker_diag_'+record['mode']+'_')
    report['mapper_status']=run(['sudo','-n','/usr/sbin/cryptsetup','status',mapped.name])
    run(['sudo','-n','/usr/sbin/cryptsetup','close',mapped.name])
    assert not mapped.exists() and sha(image)==report['image_before_sha256']
    report.update(status='manual-nonforced-diagnostic-cleanup-complete', original_diagnostic_image_unchanged=True,
                  mounts_remaining=False, mapper_remaining=False, workers_remaining=False)
    save()
    print(json.dumps({'status':report['status'],'receipt':str(out/'result.json'),'product_close_pass':False}))
except BaseException as error:
    report.update(status='cleanup-incomplete-preserved',error=repr(error))
    save()
    raise
