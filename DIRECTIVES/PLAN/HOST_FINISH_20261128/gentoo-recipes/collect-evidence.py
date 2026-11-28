"""Collect receipts, logs and the native package, preserving closed images remotely."""
import hashlib, json, os
from pathlib import Path
import tarfile

assert os.getuid()==os.geteuid()==1300 and os.uname().nodename=='gentoo-core-01'
os.umask(0o077)
base=Path('/srv/lurker-native-fresh-20261127-gentoo/host-finish-20261128')
assert json.loads((base/'final-audit.json').read_text())['status']=='passed'
lock=Path('/tmp/lurker-matrix-1300/active-job');lock.mkdir()
(lock/'owner.json').write_text(json.dumps({'pid':os.getpid(),'purpose':'Gentoo final evidence collection','boot':Path('/proc/sys/kernel/random/boot_id').read_text().strip()}))
def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
try:
    build=base/'build-89b1215f16f5';paths={p for p in base.glob('*.json') if p.is_file()}
    paths.update(p for p in build.iterdir() if p.is_file() and (p.suffix in ['.json','.log'] or p.name=='lurker-ntfs-candidate.gentoo.tar.gz'))
    for directory in [base/'old-package-baseline',base/'acceptance-89b1215f16f5',base/'admin-89b1215f16f5']:
        for root,dirs,files in os.walk(directory):
            dirs[:]=[d for d in dirs if d not in ['tmp','packages','distfiles','repository','runtime']]
            for name in files:
                p=Path(root)/name
                if p.suffix in ['.json','.log','.stdout','.stderr','.xwd'] and not p.is_symlink():paths.add(p)
    inventory={str(p.relative_to(base)):{'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(paths)}
    inventory_path=base/'evidence-inventory.json';assert not inventory_path.exists();inventory_path.write_text(json.dumps(inventory,indent=2)+'\n')
    archive=base/'evidence.tar.gz';assert not archive.exists()
    with tarfile.open(archive,'w:gz',compresslevel=1) as tar:
        for p in sorted(paths|{inventory_path}):tar.add(p,arcname=str(p.relative_to(base)),recursive=False)
    for p in paths:assert sha(p)==inventory[str(p.relative_to(base))]['sha256'],p
    receipt={'status':'passed','archive':str(archive),'archive_sha256':sha(archive),'members':len(inventory)+1,'bytes':archive.stat().st_size,'native_package_sha256':sha(build/'lurker-ntfs-candidate.gentoo.tar.gz')}
    (base/'collection.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt))
finally:
    (lock/'owner.json').unlink();lock.rmdir()
