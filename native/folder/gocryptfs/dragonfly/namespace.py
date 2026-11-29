#!/usr/bin/env python3
"""Use the existing namespace workload with public native DragonFly identity."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import subprocess


def main():
    if platform.system() != 'DragonFly' or not os.getuid() or os.getuid() != os.geteuid():
        raise RuntimeError('Native caller namespace test required')
    root = Path(__file__).resolve().parents[4]
    original = root / 'scripts/test-mounted-namespace.py'
    spec = importlib.util.spec_from_file_location('namespace_workload', original)
    workload = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(workload)
    helper = Path(os.environ['LURKER_DFLY_NATIVE'])
    digest = hashlib.sha256(helper.read_bytes()).hexdigest()
    if digest != os.environ['LURKER_DFLY_NATIVE_SHA256']:
        raise RuntimeError('Native identity helper differs from staged artifact')

    class NativeNamespace(workload.MountedNamespace):
        def guard(self):
            observed = json.loads(subprocess.check_output(
                [str(helper), 'identity', str(self.path), str(self.fd)],
                pass_fds=(self.fd,), text=True, timeout=15))
            if (observed['mount_id'], observed['source'], observed['fstype']) != (
                    self.args.expect_mount_id, self.args.expect_source, self.args.expect_fstype):
                raise RuntimeError('Native FSID/source/filesystem changed')
            if workload.identity(self.fd) != self.initial or os.geteuid() != self.args.expect_euid:
                raise RuntimeError('Held mount metadata or actual caller changed')
            self.receipt['native_identity_guard'] = {'helper_sha256': digest,
                'workload_sha256': hashlib.sha256(original.read_bytes()).hexdigest(),
                'mount_id_kind': 'native fsid_t bytes'}
            return observed

    workload.MountedNamespace = NativeNamespace
    return workload.main()


if __name__ == '__main__':
    raise SystemExit(main())
