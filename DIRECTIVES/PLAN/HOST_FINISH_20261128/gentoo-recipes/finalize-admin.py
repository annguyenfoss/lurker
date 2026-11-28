"""Restore the pre-existing Portage configuration and close owned staging bind."""
import json
import os
from pathlib import Path
import subprocess

assert os.geteuid() == 0 and os.uname().nodename == 'gentoo-core-01'
for path in [Path(__file__).resolve(), *Path(__file__).resolve().parents]:
    info = path.stat()
    assert info.st_uid == 0 and not info.st_mode & 0o022, path
mount = Path('/var/cache/lurker-host-finish-gentoo-20261128')
receipt = json.loads((mount / 'install.json').read_text())
assert receipt['status'] == 'passed'
config = Path('/etc/portage/repos.conf/lurker-native-fresh-e927.conf')
expected = '[lurker-local]\nlocation = ' + str(mount / 'repository') + '\nauto-sync = no\npriority = 1\n'
assert config.read_text() == expected
config.write_text(receipt['original_repo_config'])
config.chmod(0o644)
trusted = Path(__file__).resolve().parent
(trusted / 'install.json').write_text(json.dumps(receipt, indent=2) + '\n')
subprocess.run(['/usr/bin/umount', str(mount)], check=True, timeout=30)
mount.rmdir()
result = {'status':'passed','original_repository_config_restored':True,'staging_bind_closed_normally':True,
          'retained_admin_backing':receipt['backing'],'installed_source_commit':receipt['source_commit']}
(trusted / 'cleanup.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result))
