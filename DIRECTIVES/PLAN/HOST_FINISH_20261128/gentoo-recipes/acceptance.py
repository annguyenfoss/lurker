"""Run only the four affected file routes, old-open preservation, four scopes."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == 'gentoo-core-01'
os.umask(0o077)
base = Path('/srv/lurker-native-fresh-20261127-gentoo/host-finish-20261128')
installed = json.loads(Path('/var/cache/lurker-host-finish-gentoo-20261128/install.json').read_text())
assert installed['status'] == 'passed'
commit = installed['source_commit']
source = Path.cwd()
recipes = source / 'DIRECTIVES/PLAN/HOST_FINISH_20261128/gentoo-recipes'
root = base / ('acceptance-' + commit[:12])
root.mkdir(mode=0o700)
public = Path('/tmp/lurker-host-finish-gentoo-ntfs-' + commit[:12])
assert not public.exists()
def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()
prefix = Path('/usr/lib/lurker')
manifest = json.loads((prefix / 'share/lurker/manifest.json').read_text())
assert manifest['source_commit'] == commit
for name, expected in manifest['files'].items():
    path = prefix / name
    if 'sha256' in expected:
        assert sha(path) == expected['sha256'], name
    else:
        assert path.is_symlink() and os.readlink(path) == expected['symlink'], name
    for ancestor in [path.resolve(), *path.resolve().parents]:
        info = ancestor.stat()
        assert info.st_uid == 0 and not info.st_mode & 0o022, ancestor
harness = source / 'scripts/test-filesystem-cli.py'
namespace = source / 'scripts/test-mounted-namespace.py'
assert sha(namespace) == '9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6'
report = dict(status='running', source_commit=commit, harness_commit=os.environ['LURKER_TEST_SOURCE_COMMIT'],
              installed_products=installed['products'], stages=[],
              task_case_ledger=[], exclusions=[
                  'Unchanged device payload cohorts retain their historical identities; this correction candidate uses the retained first-four file-route scope.',
                  'No unprivileged LKL NTFS route or new GUI filesystem selector; strict installed desktop-helper request path is exercised.',
                  'No additional cipher permutations, reboot or fault campaign is assigned by this correction handoff.'])
report['task_case_ledger'] = [{'tag':'NTFS-VERIFY','backend':b,'role':'inner-native-ntfs3','source_kind':'file','frontend':f,'caller':1300,'credential':'binary keyfile','cipher':'aes'} for b,f in [('luks1','cli'),('luks','cli'),('veracrypt','cli'),('luks','helper')]]
report['task_case_ledger'] += [{'tag':'NTFS-VERIFY','backend':b,'role':'directory-on-native-ntfs3' if b!='native' else 'inner-native-ntfs3','source_kind':'directory' if b!='native' else 'file','frontend':'helper','caller':1300} for b in ['native','gocryptfs','cryfs','cryptomator']]
def save():
    temporary = root / 'result.json.tmp'
    temporary.write_text(json.dumps(report, indent=2) + '\n')
    temporary.replace(root / 'result.json')
def run(name, plan, timeout=1800):
    planpath = root / (name + '-plan.json')
    planpath.write_text(json.dumps(plan, indent=2) + '\n')
    row = dict(name=name, plan=str(planpath), controller_sha256=sha(recipes / (name + '.py')))
    report['stages'].append(row)
    save()
    with (root / (name + '.log')).open('wb') as log:
        proc = subprocess.run([sys.executable, str(recipes / (name + '.py')), str(planpath)], stdout=log, stderr=subprocess.STDOUT, timeout=timeout)
    row['exit_code'] = proc.returncode
    save()
    assert proc.returncode == 0, name
save()
try:
    plan = dict(source_commit=commit, source_file_sha256=sha(source / 'crates/lurker-core/src/linux_workflow.rs'),
                runtime_root=str(root / 'privacy'), plaintext_parent=str(public), prefix=str(prefix),
                binaries=installed['products'], harness=str(harness), harness_sha256=sha(harness),
                payload='/srv/lurker-native-fresh-20261127-gentoo/payload')
    assert plan['source_file_sha256'] == '7b2e26feefbe0f6ad6b7d358e67e7336a49caa60b72a9e6ed4f4dfc3c661fe35'
    pins = {'bitcoin.pdf':'b1674191a88ec5cdd733e4240a81803105dc412d6c6708d53ab94fc248f4f553',
            'ethereum.pdf':'d67c009c5d5a0542c8288aee3c4d470b3e2dbe6e664f72f00011543608477fa9',
            'transformer.pdf':'bdfaa68d8984f0dc02beaca527b76f207d99b666d31d1da728ee0728182df697',
            'page.txt':'3dd28fcbabe78fd1a6e5e0a2d5a71761328ad9680cd07eaddfce4167b07db861'}
    assert {n:sha(Path(plan['payload']) / n) for n in pins} == pins
    report['pinned_payload_sha256'] = pins
    run('privacy', plan)
    plan = json.loads((base / 'old-package-plan.json').read_text())
    plan.update(root=str(root / 'preservation'), mountpoint=str(root / 'old-mount'),
                source_commit=commit, helper_sha256=installed['products']['lurker-helper'],
                harness=str(harness), harness_sha256=sha(harness),
                baseline_receipt=str(base / 'old-package-baseline/result.json'))
    run('preservation', plan)
    plan = dict(source_commit=commit, namespace_root=str(root / 'namespace'),
                namespace_harness=str(namespace), binaries=installed['products'], harness=str(harness),
                privacy_result=str(root / 'privacy/result.json'))
    run('namespace', plan)
    command = [sys.executable, str(source / 'scripts/test-desktop-window.py'),
               '--binary', str(prefix / 'bin/lurker-desktop'), '--binary-sha256', installed['products']['lurker-desktop'],
               '--commit', commit, '--expected-uid', '1300', '--output', str(root / 'desktop-window')]
    with (root / 'desktop-window.log').open('wb') as log:
        result = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT, timeout=120)
    report['desktop_window'] = {'command':command, 'exit_code':result.returncode}
    assert result.returncode == 0, 'installed desktop window'
    report['status'] = 'passed'
except BaseException as error:
    report.update(status='failed-preserved', error=repr(error))
    raise
finally:
    save()
print(json.dumps({'status':report['status'], 'receipt':str(root / 'result.json')}))
