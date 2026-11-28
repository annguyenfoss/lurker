#!/usr/bin/env python3
"""Read native UI authorization and compiler inputs for the bounded finish batch."""
import hashlib
import json
import os
from pathlib import Path
import subprocess

assert os.getuid() == os.geteuid() == 501
job = Path(os.environ['LURKER_TEST_JOB_DIR'])
manifest = json.loads(Path('/var/folders/v4/ygpb7xgn3vd_p18mtk1ggmfr0000gn/T/lurker-matrix-501/runs/20261128T090535Z-d18d74db-macos/frozen-package.json').read_text())
app = Path(manifest['installed_app'])
for relative, expected in manifest['files_sha256'].items():
    with (app / relative).open('rb') as stream:
        assert hashlib.file_digest(stream, 'sha256').hexdigest() == expected, relative
record = {'source': os.environ['LURKER_TEST_SOURCE_COMMIT'], 'bundle_unchanged': True, 'commands': []}
def run(argv):
    p = subprocess.run(argv, capture_output=True, text=True, timeout=45)
    record['commands'].append({'argv': argv, 'exit': p.returncode, 'stdout': p.stdout, 'stderr': p.stderr})
    return p
swift = '''import AppKit
import ApplicationServices
import Foundation
let result: [String: Any] = ["accessibility": AXIsProcessTrusted(), "post_event": CGPreflightPostEventAccess(), "screen_capture": CGPreflightScreenCaptureAccess(), "console_uid": getuid(), "frontmost_bundle": NSWorkspace.shared.frontmostApplication?.bundleIdentifier ?? ""]
print(String(data: try JSONSerialization.data(withJSONObject: result, options: [.sortedKeys]), encoding: .utf8)!)
'''
p = run(['/usr/bin/swift', '-e', swift])
assert p.returncode == 0, p.stderr
record['native_ui_preflight'] = json.loads(p.stdout)
pristine = Path.home() / '.cache/lurker/native/folder-build/cryfs-5d0cc36785d93e12250696a3ffc928042f2e8d61'
for args in [['git','-C',str(pristine),'status','--porcelain'], ['git','-C',str(pristine),'rev-parse','HEAD'], ['/usr/bin/xcode-select','-p'], ['/usr/bin/xcrun','--find','clang++']]:
    run(args)
record['source_files'] = {name: (pristine / name).read_text() for name in ['src/blockstore/utils/IdWrapper.h', 'CMakeLists.txt', 'src/fspp/fuse/CMakeLists.txt']}
record['developer_roots'] = [str(p) for root in [Path('/Applications'), Path('/Library/Developer'), Path('/opt/homebrew/opt')] for p in root.glob('*') if any(s in p.name.lower() for s in ['xcode','commandline','llvm','gcc'])]
run(['/usr/sbin/sysctl','-n','kern.boottime'])
run(['/bin/df','-k','/private/tmp',str(pristine)])
run(['/usr/bin/memory_pressure','-Q'])
(job/'finish-preflight.json').write_text(json.dumps(record, indent=2)+'\n')
print(json.dumps({'receipt':str(job/'finish-preflight.json'), 'native_ui_preflight':record['native_ui_preflight']}))
