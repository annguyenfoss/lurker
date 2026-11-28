"""Install the reviewed root wrapper into a trusted prefix, then invoke it."""
import hashlib
import json
import os
from pathlib import Path
import subprocess

assert os.getuid() == os.geteuid() == 1300
commit = '89b1215f16f57ae165c9a00cc47023ec196ece58'
build = Path('/srv/lurker-native-fresh-20261127-gentoo/host-finish-20261128') / ('build-' + commit[:12])
report = json.loads((build / 'package-build.json').read_text())
assert report['status'] == 'passed' and report['commit'] == commit
source = Path.cwd() / 'DIRECTIVES/PLAN/HOST_FINISH_20261128/gentoo-recipes/install.py'
trusted = Path('/opt/lurker-host-finish-gentoo-20261128')
subprocess.run(['/usr/bin/sudo', '-n', '/usr/bin/install', '-d', '-m', '0755', str(trusted)], check=True, timeout=30)
subprocess.run(['/usr/bin/sudo', '-n', '/usr/bin/install', '-m', '0644', str(source), str(trusted / 'install.py')], check=True, timeout=30)
assert hashlib.sha256(source.read_bytes()).digest() == hashlib.sha256((trusted / 'install.py').read_bytes()).digest()
subprocess.run(['/usr/bin/sudo', '-n', '/usr/bin/python3', str(trusted / 'install.py'), str(build), commit], check=True, timeout=900)
