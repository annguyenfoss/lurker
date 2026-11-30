#!/usr/bin/env python3
"""Remove only the unused, identified test UI tool after the user's CLI-only scope clarification."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
assert os.getuid() == os.geteuid() == 501
prefix=Path('/usr/local/libexec/lurker-qualification/release-ui-20261128')
binary=prefix/'Lurker Release UI Qualification.app/Contents/MacOS/release-ui'
assert hashlib.file_digest(binary.open('rb'),'sha256').hexdigest()=='cfe8251f03f56054cad0845f64ad4d173cb7dbc8a17e313ddc2785e8b70f1867'
for p in [prefix,*prefix.rglob('*')]:
    st=p.lstat();assert st.st_uid==0 and not st.st_mode&0o022 and not p.is_symlink()
processes=subprocess.check_output(['/bin/ps','-axo','command='],text=True)
assert str(prefix) not in processes
subprocess.run(['/usr/bin/sudo','-n','/bin/rm','-r',str(prefix)],check=True,timeout=30)
assert not prefix.exists()
value={'status':'removed-unused-ui-qualification-tool','prefix':str(prefix),'scope':'User clarified only CLI testing is required; no privacy permission, security setting, app product or retained storage fixture was changed.'}
p=Path(os.environ['LURKER_TEST_JOB_DIR'])/'removed-ui-tool.json';p.write_text(json.dumps(value,indent=2)+'\n');print(json.dumps(value))
