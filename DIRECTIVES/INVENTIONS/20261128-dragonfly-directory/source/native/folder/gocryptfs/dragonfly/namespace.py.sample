#!/usr/bin/env python3
"""Reuse the reviewed namespace workload with genuine native DragonFly guards."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import subprocess


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if platform.system()!="DragonFly" or os.getuid()!=1300 or os.geteuid()!=1300:
        raise RuntimeError("native caller1300 required")
    here=Path(__file__).resolve().parent
    original=here.parents[3]/"scripts/test-mounted-namespace.py"
    spec=importlib.util.spec_from_file_location("reviewed_namespace_workload",original)
    reviewed=importlib.util.module_from_spec(spec);spec.loader.exec_module(reviewed)
    source=here/"mount-identity.c"
    cache=Path(os.environ["LURKER_NATIVE_CACHE_DIR"])/("namespace-guard-"+sha(source)[:16])
    if not cache.exists():
        cache.mkdir(mode=0o700)
        subprocess.run(["/usr/bin/cc","-std=gnu11","-O2","-Wall","-Wextra","-Werror",str(source),"-o",str(cache/"mount-identity")],check=True,timeout=60)
        (cache/"manifest.json").write_text(json.dumps({"source_sha256":sha(source),"binary_sha256":sha(cache/"mount-identity")}))
    identity=cache/"mount-identity";frozen=json.loads((cache/"manifest.json").read_text())
    if frozen!={"source_sha256":sha(source),"binary_sha256":sha(identity)}:
        raise RuntimeError("native identity guard changed")
    class DragonFlyNamespace(reviewed.MountedNamespace):
        def guard(self):
            native=json.loads(subprocess.check_output([str(identity),str(self.path),str(self.fd)],pass_fds=(self.fd,),text=True,timeout=10))
            self.receipt["native_identity_observation"]=native
            if (native["mount_id"],native["source"],native["fstype"])!=(self.args.expect_mount_id,self.args.expect_source,self.args.expect_fstype):
                raise RuntimeError("native FSID/source/filesystem differs from original broker publication")
            if reviewed.identity(self.fd)!=self.initial or os.getuid()!=1300 or os.geteuid()!=self.args.expect_euid:
                raise RuntimeError("held root metadata or native caller changed")
            self.receipt.update(native_identity_guard=frozen,dragonfly_wrapper_sha256=sha(Path(__file__)),
                                reviewed_workload_sha256=sha(original),native_mount_id_kind="DragonFly fsid_t pair")
            return native
    reviewed.MountedNamespace=DragonFlyNamespace
    return reviewed.main()


if __name__=="__main__":
    raise SystemExit(main())
