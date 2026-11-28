#!/usr/bin/env python3
"""Extract, audit and install one exact developer DMG with protected ownership."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

assert sys.platform == "darwin" and os.getuid() == os.geteuid() == 501
tree = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(tree / "scripts"))
from macos_backend import architectures, external_fuse_runtime, require_administrator_controlled

commit = os.environ["LURKER_TEST_SOURCE_COMMIT"]
job = Path(os.environ["LURKER_TEST_JOB_DIR"])
root = Path(tempfile.mkdtemp(prefix="lurker-frozen-package-", dir="/private/tmp"))
point, app = root / "dmg", root / "Lurker.app"
point.mkdir(mode=0o700)
dmg = tree / "dist/Lurker-0.1.0-macos-arm64.dmg"
prefix = Path("/usr/local/libexec/lurker-qualification") / ("host-finish-20261128-" + commit[:12])
assert not prefix.exists()
installed = prefix / "Lurker.app"
record = {"status": "running", "source_commit": commit, "root": str(root), "dmg": str(dmg),
          "installed_app": str(installed), "commands": [], "signing": "ad-hoc developer; no notarization/public release"}
receipt = job / "frozen-package.json"


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def save():
    temporary = receipt.with_suffix(".tmp")
    temporary.write_text(json.dumps(record, indent=2) + "\n")
    temporary.replace(receipt)


def run(argv, timeout=90):
    argv = list(map(str, argv))
    p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout)
    record["commands"].append({"argv": argv, "exit": p.returncode, "stdout": p.stdout, "stderr": p.stderr})
    save()
    assert p.returncode == 0, p.stderr
    return p.stdout


def inventory(app, protected=False):
    files, links = {}, {}
    for path in [app, *sorted(app.rglob("*"))]:
        st = path.lstat()
        if protected:
            assert st.st_uid == 0 and (path.is_symlink() or not st.st_mode & 0o022)
        relative = str(path.relative_to(app))
        if path.is_symlink():
            assert path.resolve(strict=True).is_relative_to(app.resolve())
            links[relative] = os.readlink(path)
        elif path.is_file():
            files[relative] = sha(path)
    return files, links


record["dmg_sha256"] = sha(dmg)
record["rust_ui_source_inputs"] = {str(path.relative_to(tree)): sha(path)
    for base in [tree / "crates", tree / "apps"] for path in sorted(base.rglob("*")) if path.is_file()}
record["rust_ui_source_inputs"].update({name: sha(tree / name) for name in ["Cargo.toml", "Cargo.lock"]})
run(["/usr/bin/hdiutil", "attach", "-readonly", "-nobrowse", "-noautoopen", "-mountpoint", point, dmg])
run(["/usr/bin/ditto", point / "Lurker.app", app])
run(["/usr/bin/hdiutil", "detach", point])
run(["/usr/bin/codesign", "--verify", "--deep", "--strict", app])
expected = inventory(app)
for parent in [prefix.parent, *prefix.parent.parents]:
    st = parent.lstat()
    assert st.st_uid == 0 and not st.st_mode & 0o022 and not parent.is_symlink()
run(["/usr/bin/sudo", "-n", "/usr/bin/install", "-d", "-o", "root", "-g", "wheel", "-m", "0755", prefix])
run(["/usr/bin/sudo", "-n", "/usr/bin/ditto", app, installed])
run(["/usr/bin/sudo", "-n", "/usr/sbin/chown", "-R", "root:wheel", prefix])
run(["/usr/bin/sudo", "-n", "/bin/chmod", "-R", "go-w", prefix])
actual = inventory(installed, protected=True)
assert actual == expected
record["files_sha256"], record["symlinks"] = actual
run(["/usr/bin/codesign", "--verify", "--deep", "--strict", installed])

# Independently resolve loader/rpath closure in the extracted installed bytes.
magic = {b"\xfe\xed\xfa\xce", b"\xce\xfa\xed\xfe", b"\xfe\xed\xfa\xcf", b"\xcf\xfa\xed\xfe",
         b"\xca\xfe\xba\xbe", b"\xbe\xba\xfe\xca"}
paths = []
for relative in actual[0]:
    path = installed / relative
    with path.open("rb") as stream:
        if stream.read(4) in magic:
            paths.append(path)
rpaths = {}
for path in paths:
    assert "arm64" in architectures(path)
    text = run(["/usr/bin/otool", "-l", path])
    rpaths[path] = re.findall(r"cmd LC_RPATH\s+cmdsize \d+\s+path (.*?) \(offset \d+\)", text)


def expand(value, owner, executable):
    if value.startswith("@loader_path/"):
        return owner.parent / value.removeprefix("@loader_path/")
    if value.startswith("@executable_path/"):
        return executable.parent / value.removeprefix("@executable_path/")
    return Path(value)


closure = []
for path in paths:
    runtime = next((parent for parent in path.parents if parent.name == "runtime"), None)
    executable = runtime / "bin/java" if runtime else installed / "Contents/MacOS/lurker-desktop"
    output = run(["/usr/bin/otool", "-L", path])
    dependencies = [line.strip().rsplit(" (", 1)[0] for line in output.splitlines()[1:]]
    identity = run(["/usr/bin/otool", "-D", path]).splitlines()[1:] if path.suffix == ".dylib" else []
    for dependency in dependencies:
        if dependency in identity or dependency.startswith(("/usr/lib/", "/System/Library/")):
            continue
        if external_fuse_runtime(dependency):
            require_administrator_controlled(dependency)
            closure.append({"image": str(path), "dependency": dependency, "external_sha256": sha(Path(dependency))})
            continue
        if dependency.startswith("@rpath/"):
            candidates = [expand(base, owner, executable) / dependency.removeprefix("@rpath/")
                          for owner in dict.fromkeys([path, executable]) for base in rpaths.get(owner, [])]
        else:
            candidates = [expand(dependency, path, executable)]
        resolved = {candidate.resolve(strict=True) for candidate in candidates if candidate.exists()}
        assert len(resolved) == 1 and next(iter(resolved)).is_relative_to(installed), (path, dependency, candidates)
        closure.append({"image": str(path), "dependency": dependency, "resolved": str(next(iter(resolved)))})
record["macho_images"] = len(paths)
record["dependency_closure"] = closure
cli, helper = installed / "Contents/MacOS/lurker", installed / "Contents/MacOS/lurker-helper"
run([cli, "--help"])
caps = json.loads(run([helper, "capabilities"]))
assert caps["macos_native_guardian_protocol"] == caps["cryptomator_fence_protocol"] == 1
record["helper_capabilities"] = caps
prerequisite = Path("/usr/local/libexec/lurker-filesystems/native-guardian-v2").resolve(strict=True)
native = json.loads((prerequisite / "build-manifest.json").read_text())
assert sha(prerequisite / "lklfuse-macfuse") == native["binary"]["sha256"]
for name, digest in native["guardian_headers_sha256"].items():
    candidate = tree / "native/lkl" / name
    if not candidate.exists():
        candidate = tree / "native/macos" / name
    assert sha(candidate) == digest
for name, digest in native["patches"].items():
    assert sha(tree / "native/macos" / Path(name).name) == digest
record["native_prerequisite"] = {"prefix": str(prerequisite), "driver_sha256": native["binary"]["sha256"],
    "library_sha256": native["archive"]["sha256"], "current_source_header_patch_match": True}
record["status"] = "frozen-native-package-installed-and-audited"
save()
print(json.dumps({"status": record["status"], "receipt": str(receipt), "app": str(installed),
    "dmg_sha256": record["dmg_sha256"], "macho_images": len(paths),
    "products": {name: actual[0]["Contents/MacOS/" + name] for name in ["lurker", "lurker-helper", "lurker-desktop"]}}))
