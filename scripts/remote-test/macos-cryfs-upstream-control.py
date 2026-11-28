#!/usr/bin/env python3
"""Build pinned CryFS without Lurker storage changes for the matched control.

Uses the existing builder/cache and only the pre-existing Darwin compiler and
FUSE-T selection compatibility patch. The chmod repair is explicitly excluded.
This separate diagnostic artifact must never replace packaged backend inputs.
"""
import hashlib
import argparse
import importlib.util
import json
import os
from pathlib import Path
import sys


assert sys.platform == "darwin" and os.getuid() == os.geteuid() == 501
assert os.environ.get("LURKER_TEST_JOB_DIR")
root = Path(__file__).resolve().parents[2]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--reuse-compat-patch", type=Path,
                    help="reuse the exact verified patch identity and compiled source cache")
args = parser.parse_args()
sys.path.insert(0, str(root / "scripts"))
output = Path(os.environ["LURKER_TEST_JOB_DIR"]) / "upstream-cryfs"
output.mkdir(mode=0o700)
original = (root / "native/macos/cryfs-fuse-t.patch").read_bytes()
compat, separator, _ = original.partition(b"diff --git a/src/fspp/fuse/Fuse.cpp")
assert separator and b"FilesystemImpl.cpp" not in compat and b"OnDiskBlockStore2.cpp" not in compat
patch = output / "darwin-compiler-transport-only.patch"
patch.write_bytes(compat)
if args.reuse_compat_patch:
    assert args.reuse_compat_patch.read_bytes() == compat
    patch = args.reuse_compat_patch.resolve(strict=True)
spec = importlib.util.spec_from_file_location("folder_builder", root / "scripts/build-folder-backends.py")
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)
builder.PATCHES["cryfs"] = []
builder.PLATFORM_PATCHES["Darwin"]["cryfs"] = [str(patch)]
cache = Path.home() / ".cache/lurker/native/folder-build"
manifest = builder.build("cryfs", cache, output, 2)
manifest.update(scope="pinned upstream filesystem/storage code; only Darwin compiler/transport compatibility",
                excluded_patches=["fsyncdir", "exclusive-publication", "FSKit chmod normalization"],
                compat_sha256=hashlib.sha256(compat).hexdigest())
(output / "cryfs.json").write_text(json.dumps(manifest, indent=2) + "\n")
print(json.dumps({"status": "built-upstream-control", "output": str(output), "sha256": manifest["sha256"]}))
