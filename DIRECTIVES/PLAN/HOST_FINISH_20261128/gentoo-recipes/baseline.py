"""Record old-package metadata on an exclusive disposable copy before upgrade."""
import hashlib, json, os, pathlib, subprocess, sys

assert os.getuid() == os.geteuid() == 1300
assert os.uname().nodename == 'gentoo-core-01'
source = pathlib.Path.cwd()
base = pathlib.Path('/srv/lurker-native-fresh-20261127-gentoo')
out = base / 'host-finish-20261128'
out.mkdir(mode=0o700, exist_ok=True)
old = json.loads((base / 'followup-reboot/reboot-batch.json').read_text())
row = next(c for c in old['cases'] if c['filesystem'] == 'ntfs')
assert row['status'] == 'passed'
def sha(path):
    with pathlib.Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()
helper = pathlib.Path('/usr/lib/lurker/bin/lurker-helper')
assert sha(helper) == '6a0cfdd015cd84f701e04855896f228d381364b33b446422eb656138cecc90d6'
plan = dict(root=str(out / 'old-package-baseline'), mountpoint=str(out / 'old-package-mount'),
            original=row['source'], original_sha256=sha(row['source']),
            keyfile=row['credential'], keyfile_sha256=sha(row['credential']),
            helper=str(helper), helper_sha256=sha(helper),
            harness=str(source / 'scripts/test-filesystem-cli.py'),
            harness_sha256=sha(source / 'scripts/test-filesystem-cli.py'),
            source_commit='e927e40bb235815343302677531d48f1afa4f939',
            known_probe_hashes={'Lurker payload/' + k: v for k, v in row['after_reboot_sha256'].items()})
planpath = out / 'old-package-plan.json'
assert not planpath.exists()
planpath.write_text(json.dumps(plan, indent=2) + '\n')
subprocess.run([sys.executable, str(source / 'DIRECTIVES/PLAN/HOST_FINISH_20261128/gentoo-recipes/preservation.py'), str(planpath)], check=True, timeout=600)
