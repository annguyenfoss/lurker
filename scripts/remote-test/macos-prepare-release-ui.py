#!/usr/bin/env python3
"""Prepare one externally controlled native UI tool, never modifying the app."""
import hashlib
import json
import os
from pathlib import Path
import plistlib
import subprocess

assert os.getuid() == os.geteuid() == 501
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
tree = Path(__file__).resolve().parents[2]
root = job / 'Lurker Release UI Qualification.app'
(root/'Contents/MacOS').mkdir(parents=True)
info = {'CFBundleIdentifier':'org.lurker.qualification.release-ui', 'CFBundleName':'Lurker Release UI Qualification', 'CFBundleExecutable':'release-ui', 'CFBundlePackageType':'APPL', 'LSUIElement':True}
(root/'Contents/Info.plist').write_bytes(plistlib.dumps(info))
subprocess.run(['/usr/bin/xcrun','swiftc',str(tree/'native/macos/tests/release-ui.swift'),'-o',str(root/'Contents/MacOS/release-ui')],check=True,timeout=90)
prefix = Path('/usr/local/libexec/lurker-qualification/release-ui-20261128')
assert not prefix.exists()
subprocess.run(['/usr/bin/sudo','-n','/usr/bin/install','-d','-o','root','-g','wheel','-m','0755',str(prefix)],check=True)
installed = prefix/root.name
subprocess.run(['/usr/bin/sudo','-n','/usr/bin/ditto',str(root),str(installed)],check=True)
subprocess.run(['/usr/bin/sudo','-n','/usr/sbin/chown','-R','root:wheel',str(prefix)],check=True)
subprocess.run(['/usr/bin/sudo','-n','/bin/chmod','-R','go-w',str(prefix)],check=True)
subprocess.run(['/usr/bin/sudo','-n','/usr/bin/codesign','--force','--sign','-',str(installed)],check=True)
request, output = job/'ui-preflight-request.json', job/'ui-preflight-output.json'
request.write_text(json.dumps({'action':'preflight'}))
subprocess.run(['/usr/bin/open','-n','-W',str(installed),'--args',str(request),str(output)],check=True,timeout=45)
v={'source':os.environ['LURKER_TEST_SOURCE_COMMIT'],'app':str(installed),'sha256':hashlib.file_digest((installed/'Contents/MacOS/release-ui').open('rb'),'sha256').hexdigest(),'preflight':json.loads(output.read_text())}
(job/'release-ui-tool.json').write_text(json.dumps(v,indent=2)+'\n')
print(json.dumps(v))
