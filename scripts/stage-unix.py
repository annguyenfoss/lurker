#!/usr/bin/env python3
"""Stage verified Unix artifacts without building, installing or executing them."""
import argparse
import ast
import difflib
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile
import tomllib
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SUPPORTED = {"Linux", "FreeBSD", "DragonFly", "NetBSD", "OpenBSD"}
ALLOW = {
    "luks": {"Linux"}, "luks1": {"Linux", "DragonFly"},
    "veracrypt": {"Linux", "FreeBSD", "DragonFly", "OpenBSD"},
    "gocryptfs": {"Linux", "FreeBSD", "DragonFly"}, "cryfs": {"Linux", "FreeBSD", "DragonFly", "NetBSD", "OpenBSD"},
    "cryptomator": {"Linux", "FreeBSD", "DragonFly"}, "geli": {"FreeBSD"}, "pefs": {"FreeBSD"},
    "cgd": {"NetBSD"}, "softraid": {"OpenBSD"}, "raid1c": {"OpenBSD"},
}
ARTIFACTS = {"veracrypt-create": "veracrypt", "veracrypt-userspace": "veracrypt",
             "veracrypt-bsd": "veracrypt", "veracrypt-dragonfly": "veracrypt", "gocryptfs": "gocryptfs",
             "cryfs": "cryfs", "cryptomator": "cryptomator"}
ENTRY = {"veracrypt-create": ["lurker-veracrypt-create"],
         "veracrypt-userspace": ["lurker-veracrypt", "lurker-veracrypt-create"],
         "veracrypt-bsd": ["lurker-veracrypt-bsd"], "veracrypt-dragonfly": ["lurker-tcplay"], "gocryptfs": ["gocryptfs"],
         "cryfs": ["cryfs"], "cryptomator": ["lurker-cryptomator", "runtime/bin/java"]}
VERACRYPT_ARTIFACTS = {
    "Linux": {"veracrypt-create", "veracrypt-userspace"},
    "FreeBSD": {"veracrypt-bsd"}, "OpenBSD": {"veracrypt-bsd"},
    "DragonFly": {"veracrypt-dragonfly"},
}
TOOLS = {
    "Linux": {"luks": ["cryptsetup", "mkfs.btrfs", "mount", "umount", "lsblk", "losetup"],
              "luks1": ["cryptsetup", "mkfs.btrfs", "mount", "umount", "lsblk", "losetup"],
              "veracrypt": ["cryptsetup", "mkfs.btrfs", "mount", "umount", "losetup"],
              "gocryptfs": [["fusermount3", "fusermount"]], "cryfs": ["fusermount"], "cryptomator": ["fusermount3"]},
    "FreeBSD": {"geli": ["geli", "mdconfig", "newfs", "mount", "umount"],
                "pefs": ["pefs", "mount", "umount"], "gocryptfs": ["mount_fusefs"],
                "cryfs": ["mount_fusefs", "umount"], "cryptomator": ["mount_fusefs"]},
    "NetBSD": {"cgd": ["cgdconfig", "vnconfig", "newfs", "mount", "umount"],
               "cryfs": ["umount"]},
    "OpenBSD": {"softraid": ["bioctl", "vnconfig", "disklabel", "newfs", "mount", "umount"],
                "raid1c": ["bioctl", "vnconfig", "disklabel", "newfs", "mount", "umount"],
                "cryfs": ["umount"]},
    "DragonFly": {"gocryptfs": ["kldload"], "cryfs": ["kldload"], "cryptomator": ["kldload"],
                  "luks1": ["cryptsetup", "vnconfig", "dmsetup", "kldload", "newfs", "mount", "umount"],
                  "veracrypt": ["vnconfig", "dmsetup", "kldload", "fstyp", "newfs_hammer2",
                                "newfs_msdos", "mount_msdos", "umount"]},
}


def fail(message):
    raise ValueError(message)


def backend_entries(kind):
    names = ENTRY[kind]
    if platform.system() == "DragonFly" and kind in {"gocryptfs", "cryfs", "cryptomator"}:
        names = names + ["lurker-dragonfly-native"]
    return names


def digest(path):
    hasher = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def relative(value):
    path = Path(value)
    if path.is_absolute() or ".." in path.parts or not path.parts:
        fail("unsafe relative path: " + str(value))
    return path


def safe_root(path):
    path = Path(path).absolute()
    if path.is_symlink() or not path.is_dir():
        fail("artifact root must be a real directory: " + str(path))
    return path.resolve(strict=True)


def entries(root):
    root = safe_root(root)
    for directory, dirs, files in os.walk(root, followlinks=False):
        for name in sorted(dirs + files):
            path = Path(directory) / name
            mode = path.lstat().st_mode
            if stat.S_ISLNK(mode):
                try:
                    resolved = path.resolve(strict=True)
                except (OSError, RuntimeError) as error:
                    fail("broken/looping source symlink: " + str(path) + ": " + str(error))
                if not resolved.is_relative_to(root):
                    fail("external source symlink: " + str(path))
                yield path, "symlink"
            elif stat.S_ISREG(mode):
                if mode & (stat.S_ISUID | stat.S_ISGID):
                    fail("setuid/setgid input is forbidden: " + str(path))
                yield path, "file"
            elif stat.S_ISDIR(mode):
                continue
            else:
                fail("special file input is forbidden: " + str(path))


def file_manifest(root, exclude=()):
    return {str(path.relative_to(root)): ({"symlink": os.path.relpath(path.resolve(), path.parent)}
            if kind == "symlink" else {"sha256": digest(path), "executable": bool(path.stat().st_mode & 0o111)})
            for path, kind in entries(root) if str(path.relative_to(root)) not in exclude}


def copy_tree(source, destination):
    source = safe_root(source)
    # Validate the entire input before copying; never follow external links.
    listing = list(entries(source))
    destination.mkdir(parents=True, exist_ok=True)
    for path, kind in listing:
        target = destination / path.relative_to(source)
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists() or target.is_symlink():
            fail("colliding payload path: " + str(target))
        if kind == "symlink":
            target.symlink_to(os.path.relpath(path.resolve(), path.parent))
        else:
            shutil.copyfile(path, target, follow_symlinks=False)
            target.chmod(0o755 if path.stat().st_mode & 0o111 else 0o644)
    normalize_payload_modes(destination)


def normalize_payload_modes(root):
    """Public package modes are independent of the builder's private umask."""
    root = safe_root(root)
    listing = list(entries(root))
    for path in [root, *(p for p in root.rglob("*") if p.is_dir() and not p.is_symlink())]:
        path.chmod(0o755)
    for path, kind in listing:
        if kind == "file":
            path.chmod(0o755 if path.stat().st_mode & 0o111 else 0o644)


def json_file(path):
    if Path(path).is_symlink():
        fail("provenance file must not be a symlink: " + str(path))
    return json.loads(Path(path).read_text())


def architecture(value):
    return {"amd64": "x86_64", "arm64": "aarch64"}.get(value, value)


class Source:
    def __init__(self, root, commit, manifest=None):
        self.root = safe_root(root)
        if not re.fullmatch(r"[0-9a-f]{40}", commit):
            fail("source commit must be a complete 40-character Git SHA")
        self.commit = commit
        self.manifest = json_file(manifest) if manifest else None
        if self.manifest:
            if self.manifest.get("commit") != commit:
                fail("source manifest commit differs")
        else:
            actual = subprocess.check_output(["git", "-C", str(self.root), "rev-parse", commit + "^{commit}"], text=True).strip()
            if actual != commit:
                fail("source Git commit differs")

    def read(self, name):
        relative(name)
        if self.manifest:
            path = self.root / name
            expected = self.manifest["files"].get(name, {}).get("sha256")
            if path.is_symlink() or not expected or digest(path) != expected:
                fail("source manifest mismatch: " + name)
            return path.read_bytes()
        return subprocess.check_output(["git", "-C", str(self.root), "show", self.commit + ":" + name])

    def files(self, prefix):
        relative(prefix)
        if self.manifest:
            names = self.manifest["files"]
        else:
            output = subprocess.check_output([
                "git", "-C", str(self.root), "ls-tree", "-r", "-z", "--name-only",
                self.commit, "--", prefix,
            ])
            names = output.decode().rstrip("\0").split("\0")
        return sorted(name for name in names if name.startswith(prefix))

    def constant(self, name, variable):
        tree = ast.parse(self.read(name))
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == variable for t in node.targets):
                return ast.literal_eval(node.value)
        fail("source constant missing: " + variable)

    def verify_clean_build_source(self):
        if self.manifest:
            for name, entry in self.manifest["files"].items():
                if "sha256" in entry:
                    self.read(name)
        else:
            status = subprocess.check_output(["git", "-C", str(self.root), "status", "--porcelain", "--untracked-files=all"], text=True)
            current = subprocess.check_output(["git", "-C", str(self.root), "rev-parse", "HEAD"], text=True).strip()
            if status or current != self.commit:
                fail("record build provenance only from a clean checkout at the exact source commit")


def verify_files(root, expected):
    for name, value in expected.items():
        path = root / relative(name)
        wanted = value.get("sha256") if isinstance(value, dict) else value
        if isinstance(value, dict) and "symlink" in value:
            if not path.is_symlink() or os.path.relpath(path.resolve(), path.parent) != value["symlink"]:
                fail("artifact symlink differs: " + name)
        elif not path.is_file() or digest(path) != wanted:
            fail("artifact checksum differs: " + name)


def verify_platform(manifest):
    target = manifest.get("target")
    if target is not None:
        if not isinstance(target, dict):
            fail("native artifact target metadata is invalid")
        if "GOOS" in target:
            system = {"linux": "Linux", "freebsd": "FreeBSD", "dragonfly": "DragonFly", "darwin": "Darwin"}.get(target["GOOS"])
            machine = target.get("GOARCH")
        else:
            system, machine = target.get("os"), target.get("machine")
    else:
        system = manifest.get("os")
        if system is None and manifest.get("platform"):
            system = manifest["platform"].split("-")[0]
        machine = manifest.get("architecture", manifest.get("machine"))
    if system != platform.system() or architecture(machine) != architecture(platform.machine()):
        fail("native artifact OS/architecture differs from this packaging host")


def magic(path):
    with Path(path).open("rb") as stream:
        return stream.read(4)


def require_executable(path):
    if path.is_symlink() or not path.is_file() or not path.stat().st_mode & 0o111:
        fail("required executable missing or unsafe: " + str(path))


def verify_bsd_patches(manifest, source):
    patches = [
        ("native/veracrypt/utf8-console.patch", "COMMON_PATCH_SHA256"),
        ("native/bsd-veracrypt/auxiliary-path.patch", "PATCH_SHA256"),
    ]
    target = manifest.get("platform")
    if target == "FreeBSD":
        patches.append(("native/bsd-veracrypt/freebsd-md-sync.patch", "FREEBSD_MD_PATCH_SHA256"))
    elif target == "OpenBSD":
        patches.append(("native/bsd-veracrypt/openbsd-vnd-io.patch", "OPENBSD_VND_PATCH_SHA256"))
        patches.append(("native/bsd-veracrypt/openbsd-ffs-shutdown.patch", "OPENBSD_FFS_SHUTDOWN_PATCH_SHA256"))
        patches.append(("native/bsd-veracrypt/openbsd-device-discovery.patch", "OPENBSD_DEVICE_DISCOVERY_PATCH_SHA256"))
    expected = []
    for name, constant in patches:
        actual = hashlib.sha256(source.read(name)).hexdigest()
        if source.constant("scripts/build-bsd-backends.py", constant) != actual:
            fail("BSD VeraCrypt source patch differs from its reviewed digest: " + name)
        expected.append({"path": name, "sha256": actual})
    if manifest.get("patches") != expected:
        fail("BSD VeraCrypt artifact patch provenance differs from exact source")


def administrator_file(path):
    """Resolve every symlink while validating the full administrator-owned chain."""
    path = Path(path)
    if not path.is_absolute() or ".." in path.parts:
        fail("host prerequisite path must be absolute and normalized")
    pending = list(path.parts[1:])
    current, links = Path("/"), 0
    while True:
        info = current.lstat()
        if info.st_uid != 0 or (not stat.S_ISLNK(info.st_mode) and info.st_mode & 0o022):
            fail("host prerequisite is not administrator-controlled: " + str(current))
        if stat.S_ISLNK(info.st_mode):
            links += 1
            if links > 40:
                fail("host prerequisite symlink loop")
            target = Path(os.readlink(current))
            remaining = list(target.parts[1:] if target.is_absolute() else target.parts) + pending
            current = Path("/") if target.is_absolute() else current.parent
            pending = remaining
            continue
        if not pending:
            if not stat.S_ISREG(info.st_mode):
                fail("host prerequisite must resolve to a regular file")
            return current
        if not stat.S_ISDIR(info.st_mode):
            fail("host prerequisite ancestor is not a directory")
        component = pending.pop(0)
        current = current.parent if component == ".." else current / component


def verify_bsd_host_fuse(root, manifest, binary_name="lurker-veracrypt-bsd"):
    host = manifest.get("host_fuse", {})
    system = platform.system()
    library = host.get("library", "")
    pattern = r"libfuse\.so\.2" if system == "FreeBSD" else r"libfuse\.so\.[1-9][0-9]*\.[0-9]+"
    directory = Path("/usr/local/lib") if system == "FreeBSD" else Path("/usr/lib")
    if (host.get("api") != "fuse2" or not re.fullmatch(pattern, library)
            or host.get("path") != str(directory / library)
            or not re.fullmatch(r"[0-9a-f]{64}", host.get("sha256", ""))):
        fail("BSD private engine requires native host FUSE ABI provenance")
    provider = administrator_file(Path(host["path"]))
    if provider.parent != directory:
        fail("host FUSE alias must stay in the native library directory")
    readelf = shutil.which("readelf") or shutil.which("llvm-readelf")
    if not readelf:
        fail("readelf is required to validate the native host FUSE ABI")
    info = elf_info(provider, readelf)
    engine = elf_info(root / binary_name, readelf)
    if (not info or info.get("soname") != [library] or not engine
            or [name for name in engine.get("needed", []) if name.startswith("libfuse")] != [library]):
        fail("native host FUSE SONAME/engine ABI differs")
    # The producer hash is historical build provenance. Compatible root-managed
    # host updates are accepted; record the provider used for this staging run.
    return {"api": "fuse2", "library": library, "path": host["path"],
            "resolved_path": str(provider), "sha256": digest(provider),
            "build_sha256": host["sha256"]}


def verify_folder_patches(kind, manifest, source):
    paths = source.constant("scripts/build-folder-backends.py", "PATCHES").get(kind, [])
    platform_patches = source.constant("scripts/build-folder-backends.py", "PLATFORM_PATCHES")
    paths = paths + platform_patches.get(platform.system(), {}).get(kind, [])
    if platform.system() == "DragonFly" and kind == "gocryptfs":
        paths = paths + [source.constant("scripts/build-folder-backends.py", "DRAGONFLY_GO_FUSE_PATCH")]
    expected = {name: hashlib.sha256(source.read(name)).hexdigest() for name in paths}
    if manifest.get("patches", {}) != expected:
        fail("folder artifact patch provenance differs from exact source: " + kind)


def verify_dragonfly_folder_tool(root, manifest, source):
    binding = "native/folder/gocryptfs/dragonfly/native.c"
    tool = manifest.get("native_mount_adapter", {})
    if (tool.get("name") != "lurker-dragonfly-native" or tool.get("source") != binding
            or tool.get("source_sha256") != hashlib.sha256(source.read(binding)).hexdigest()
            or tool.get("sha256") != digest(root / "lurker-dragonfly-native")):
        fail("DragonFly native mount tool provenance differs from source/artifact")


def verify_dragonfly_cryfs(root, manifest, source):
    verify_dragonfly_folder_tool(root, manifest, source)
    if manifest.get("runtime") != {"privilege": "root", "source_kind": "directory", "allocator": "upstream"}:
        fail("DragonFly CryFS requires root execution with the upstream allocator")


def verify_dragonfly_gocryptfs(root, manifest, source):
    verify_dragonfly_folder_tool(root, manifest, source)
    module = manifest.get("go_fuse_module", {})
    if (module.get("path") != "github.com/hanwen/go-fuse/v2"
            or module.get("version") != source.constant("scripts/build-folder-backends.py", "DRAGONFLY_GO_FUSE_VERSION")
            or not re.fullmatch(r"h1:[A-Za-z0-9+/]{43}=", module.get("sum", ""))):
        fail("DragonFly Go-FUSE module provenance is missing or stale")



def verify_netbsd_cryfs(root, manifest):
    native = manifest.get("native_build", {})
    if (native.get("fuse_provider") != "NetBSD base ReFUSE" or native.get("fuse_api") != 29
            or native.get("fuse_entrypoint") != "__fuse_main"):
        fail("NetBSD CryFS requires the qualified base ReFUSE API29 build")
    readelf = shutil.which("readelf") or shutil.which("llvm-readelf")
    nm = shutil.which("nm")
    if not readelf or not nm:
        fail("readelf and nm are required to validate NetBSD ReFUSE")
    info = elf_info(root / "cryfs", readelf)
    needed = info.get("needed", []) if info else []
    if (not any(re.fullmatch(r"librefuse\.so\.[0-9.]+", name) for name in needed)
            or any(re.match(r"lib(?:fuse|perfuse)", name) for name in needed)):
        fail("NetBSD CryFS must link base ReFUSE without pkgsrc FUSE/perfuse")
    text = subprocess.check_output([nm, "-u", str(root / "cryfs")], text=True, timeout=30)
    symbols = {line.split()[-1].split("@", 1)[0] for line in text.splitlines() if line.split()}
    if "__fuse_main" not in symbols or any("fuse_main_real" in name for name in symbols):
        fail("NetBSD CryFS has an incompatible FUSE entry point")


def verify_openbsd_cryfs(root, manifest):
    native = manifest.get("native_build", {})
    runtime = manifest.get("runtime", {})
    if (native.get("fuse_provider") != "OpenBSD base FUSE" or native.get("privilege") != "root"
            or runtime.get("privilege") != "root" or runtime.get("source_kind") != "directory"
            or type(runtime.get("native_unveil_protocol")) is not int
            or runtime.get("native_unveil_protocol") != 1):
        fail("OpenBSD CryFS requires the qualified administrator/base-FUSE contract")
    verify_bsd_host_fuse(root, manifest, "cryfs")


def verify_cryptomator_sources(root, source):
    # The helper is Lurker code, so a dependency lock alone cannot identify its
    # runtime behavior. Documentation changes do not require rebuilding Java.
    prefix = "native/folder/cryptomator/"
    names = {name.removeprefix(prefix) for name in source.files(prefix + "src/main/")}
    names.update({"src/main/java/org/lurker/cryptomator/Main.java", "src/main/java/module-info.java"})
    actual = {str(path.relative_to(root / "source")) for path in (root / "source/src/main").rglob("*")
              if path.is_file() or path.is_symlink()}
    if names != actual:
        fail("Cryptomator helper source inventory differs from exact Lurker commit")
    for name in sorted(names | {"pom.xml"}):
        packaged = root / "source" / name
        expected = hashlib.sha256(source.read(prefix + name)).hexdigest()
        if not packaged.is_file() or packaged.is_symlink() or digest(packaged) != expected:
            fail("Cryptomator helper source differs from exact Lurker commit: " + name)


def verify_cryptomator_dependencies(root, lock, derived=None):
    modules = root / "mods"
    helper = "lurker-cryptomator-1.0.0.jar"
    if not (modules / helper).is_file():
        fail("Cryptomator helper JAR is missing")
    if any(path.is_symlink() or not path.is_file() or path.suffix != ".jar" for path in modules.iterdir()):
        fail("Cryptomator module path contains unreviewed entries")
    dependencies = {path.name: digest(path) for path in modules.iterdir() if path.name != helper}
    expected = dict(lock["sha256"])
    if derived is not None:
        for name in ("jfuse-api-0.7.3.jar", "fuse-nio-adapter-5.1.0.jar", "jfuse-dragonfly-0.7.3.jar"):
            expected[name] = derived[name]
    if dependencies != expected:
        fail("Cryptomator runtime dependencies differ from source lock")


def verify_dragonfly_cryptomator(root, manifest, source, lock):
    verify_dragonfly_folder_tool(root, manifest, source)
    proof = manifest.get("dragonfly")
    jars = {"jfuse-api-0.7.3.jar", "jfuse-dragonfly-0.7.3.jar", "fuse-nio-adapter-5.1.0.jar", "lurker-cryptomator-1.0.0.jar"}
    if not isinstance(proof, dict) or not isinstance(proof.get("jars"), dict) or set(proof["jars"]) != jars:
        fail("DragonFly Cryptomator derived module inventory differs")
    if manifest.get("mount") != source.constant("scripts/build-cryptomator.py", "MOUNT_PROFILES")["DragonFly"] or not proof.get("jextract"):
        fail("DragonFly Cryptomator native provider/generator provenance is missing")
    for name, expected in proof["jars"].items():
        if digest(root / "mods" / name) != expected:
            fail("DragonFly Cryptomator derived module differs: " + name)
    prefix = "native/folder/cryptomator/dragonfly/"
    expected_inputs = source.constant(prefix + "prepare.py", "INPUTS")
    if proof.get("sources") != {n: {"artifact": a, "sha256": h} for n, (a, h) in expected_inputs.items()}:
        fail("DragonFly Cryptomator upstream source pins differ")
    for name, (_, expected) in expected_inputs.items():
        if digest(root / "source/upstream" / name) != expected:
            fail("DragonFly Cryptomator source archive differs: " + name)
    for name in ("jfuse-api-0.7.3.jar", "fuse-nio-adapter-5.1.0.jar"):
        if digest(root / "source/base-jars" / name) != lock["sha256"][name]:
            fail("DragonFly Cryptomator original dependency differs: " + name)
    crypto = {name: lock["sha256"][name] for name in ("cryptofs-2.8.0.jar", "cryptolib-2.2.0.jar", "siv-mode-1.5.2.jar")}
    if proof.get("crypto_unchanged") != crypto or any(digest(root / "mods" / n) != h for n, h in crypto.items()):
        fail("DragonFly Cryptomator changed a locked crypto library")
    names = {n.removeprefix(prefix) for n in source.files(prefix)}
    packaged = root / "source/dragonfly"
    actual = {str(p.relative_to(packaged)) for p in packaged.rglob("*") if p.is_file() or p.is_symlink()}
    if actual != names:
        fail("DragonFly Cryptomator integration source inventory differs")
    for name in names:
        p = packaged / name
        if p.is_symlink() or digest(p) != hashlib.sha256(source.read(prefix + name)).hexdigest():
            fail("DragonFly Cryptomator integration source differs: " + name)
    generated = proof.get("generated")
    if not isinstance(generated, dict) or not generated:
        fail("DragonFly Cryptomator native header bindings are missing")
    for name, expected in generated.items():
        if not name.startswith("org/cryptomator/jfuse/dragonfly/extr/") or ".." in Path(name).parts or not name.endswith(".java"):
            fail("Unsafe DragonFly generated binding path")
        p = root / "source/dragonfly-generated/platform-source" / name
        if p.is_symlink() or digest(p) != expected:
            fail("DragonFly Cryptomator native binding differs: " + name)
    for packaged_name, original in [("JFUSE-LGPL-3.0.txt", prefix + "LGPL-3.0.txt"), ("JFUSE-GPL-3.0.txt", "LICENSE")]:
        if digest(root / "licenses" / packaged_name) != hashlib.sha256(source.read(original)).hexdigest():
            fail("DragonFly jFUSE license text differs")
    if digest(root / "source/lurker-dragonfly-native.c") != hashlib.sha256(source.read("native/folder/gocryptfs/dragonfly/native.c")).hexdigest():
        fail("DragonFly Cryptomator native mount source differs")
    return proof["jars"]



def verify_freebsd_cryptomator(root, manifest, source, lock):
    """Admit only the native source-derived provider; retain original jar pins."""
    if (manifest.get("backend") != "cryptomator" or manifest.get("protocol") != 1
            or type(manifest.get("managed_close_protocol")) is not int
            or manifest.get("managed_close_protocol") != 1
            or manifest.get("native_fs_fuse_bundled") is not False
            or manifest.get("crypto_algorithms_changed") is not False):
        fail("FreeBSD Cryptomator requires the native managed-close contract")
    prefix = "native/folder/cryptomator/"
    names = source.files(prefix) + ["scripts/build-freebsd-cryptomator.py", "scripts/build-cryptomator.py"]
    inputs = {name: hashlib.sha256(source.read(name)).hexdigest() for name in names}
    if manifest.get("source_files") != inputs or manifest.get("complete_build_source_kit") != inputs:
        fail("FreeBSD Cryptomator build inputs differ from selected source")
    verify_files(root / "source/build-inputs", inputs)
    configuration = json.loads(source.read(prefix + "freebsd/sources.json"))
    if manifest.get("port_inputs") != configuration or manifest.get("original_runtime_dependencies") != lock["sha256"]:
        fail("FreeBSD Cryptomator upstream input pins differ")
    for record in configuration["archives"].values():
        name = record["url"].rsplit("/", 1)[-1]
        verify_files(root / "source/upstream", {name: record["sha256"]})
    originals = lock["sha256"]
    replacements = {"jfuse-api-0.7.3.jar", "fuse-nio-adapter-5.1.0.jar"}
    derivations = manifest.get("derivations", {})
    if set(derivations) != replacements:
        fail("FreeBSD Cryptomator derived module inventory differs")
    expected = dict(originals)
    for name, record in derivations.items():
        if record.get("original_sha256") != originals.get(name) or not re.fullmatch(r"[0-9a-f]{64}", record.get("derived_sha256", "")):
            fail("FreeBSD Cryptomator module derivation is invalid")
        verify_files(root / "source/base-jars", {name: originals[name]})
        expected[name] = record["derived_sha256"]
    platform_hash = manifest.get("freebsd_platform_sha256", "")
    if not re.fullmatch(r"[0-9a-f]{64}", platform_hash):
        fail("FreeBSD Cryptomator native module identity is missing")
    expected["jfuse-freebsd-amd64-0.7.3.jar"] = platform_hash
    verify_cryptomator_dependencies(root, {"sha256": expected})
    return verify_freebsd_cryptomator_host_fuse()


def verify_freebsd_cryptomator_host_fuse():
    # FFM loads this host library by absolute path; it is never bundled.
    aliases = [Path("/usr/local/lib/libfuse3.so.4"), Path("/usr/local/lib/libfuse3.so.3")]
    alias = next((p for p in aliases if p.exists()), None)
    if alias is None:
        fail("FreeBSD Cryptomator host FUSE3 prerequisite is missing")
    provider = administrator_file(alias)
    readelf = shutil.which("readelf") or shutil.which("llvm-readelf")
    info = elf_info(provider, readelf) if readelf else None
    if (provider.parent != Path("/usr/local/lib") or not info
            or info.get("soname") != [alias.name]):
        fail("FreeBSD Cryptomator host FUSE3 ABI differs")
    return {"path": str(provider), "sha256": digest(provider), "api": "fuse3"}


def verify_cryptomator_patches(root, manifest, source, lock):
    prefix = "native/folder/cryptomator/linux-patches/"
    paths = sorted(name for name in source.files(prefix) if name.startswith(prefix))
    proof = manifest.get("linux_patches")
    if not paths:
        if proof is not None:
            fail("Cryptomator artifact has patches absent from its source commit")
        return
    configuration = source.read(prefix + "manifest.json")
    expected = json.loads(configuration)
    allowed = source.constant("scripts/build-cryptomator.py", "LINUX_PATCH_MODULES")
    if expected.get("schema") != 1 or not expected.get("modules") or not isinstance(proof, dict):
        fail("Cryptomator Linux patch provenance is missing")
    if proof.get("configuration_sha256") != hashlib.sha256(configuration).hexdigest():
        fail("Cryptomator Linux patch configuration differs from source")
    if proof.get("runtime_verified") is not True:
        fail("Cryptomator Linux runtime bridge was not verified")
    for name in paths:
        packaged = root / "source/linux-patches" / name.removeprefix(prefix)
        if packaged.is_symlink() or not packaged.is_file() or digest(packaged) != hashlib.sha256(source.read(name)).hexdigest():
            fail("Cryptomator Linux patch source differs: " + name)
    records = proof.get("modules", [])
    if not isinstance(records, list) or len(records) != len(expected["modules"]):
        fail("Cryptomator Linux patch module inventory differs")
    for entry, record in zip(expected["modules"], records):
        if not isinstance(record, dict):
            fail("Cryptomator Linux patch module record is invalid")
        module = entry.get("module")
        if module not in allowed or (entry.get("artifact"), entry.get("base_jar")) != tuple(allowed[module]):
            fail("Cryptomator Linux patch module is unreviewed")
        if any(record.get(key) != value for key, value in entry.items()):
            fail("Cryptomator Linux patch record differs from source")
        patch = source.read(prefix + str(relative(entry["patch"])))
        if record.get("patch_sha256") != hashlib.sha256(patch).hexdigest():
            fail("Cryptomator Linux patch checksum differs")
        base = root / "mods" / relative(entry["base_jar"])
        base_hash = lock["sha256"].get(entry["base_jar"])
        if record.get("base_sha256") != base_hash or digest(base) != base_hash:
            fail("Cryptomator Linux patch base module differs")
        output = root / "patches" / relative(entry["jar"])
        if digest(output) != record.get("jar_sha256"):
            fail("Cryptomator Linux patch binary differs")
        artifact = entry["artifact"].split(":")
        archive = root / "source/upstream" / (artifact[1] + "-" + artifact[2] + "-sources.jar")
        if digest(archive) != entry["source_sha256"]:
            fail("Cryptomator Linux patch upstream source differs")
        units = root / "source/patched-modules" / module
        files = record.get("source_files", {})
        actual = {str(path.relative_to(units)) for path in units.rglob("*") if path.is_file() or path.is_symlink()}
        if not isinstance(files, dict) or not files or set(files) != actual:
            fail("Cryptomator Linux patched source inventory differs")
        difference = []
        with zipfile.ZipFile(archive) as upstream:
            for name in sorted(files):
                path = units / relative(name)
                if not name.endswith(".java") or Path(name).name == "module-info.java" or path.is_symlink() or digest(path) != files[name]:
                    fail("Cryptomator Linux patched source differs: " + name)
                old = upstream.read(name).decode().replace("\r\n", "\n") if name in upstream.namelist() else ""
                new = path.read_text()
                difference.extend(difflib.unified_diff(old.splitlines(keepends=True), new.splitlines(keepends=True),
                                  fromfile="a/" + name if name in upstream.namelist() else "/dev/null", tofile="b/" + name))
        if "".join(difference).encode() != patch:
            fail("Cryptomator Linux patched sources do not reproduce the reviewed patch")


# These components belong to the host ABI and must never be shipped privately.
LINUX_SYSTEM_ELF = re.compile(r"^(?:ld(?:-linux[^/]*|64)?\.so(?:\..*)?|lib(?:c|m|pthread|dl|rt|resolv|util|anl|nss_[^/]+|BrokenLocale)\.so(?:\..*)?)$")
LINUX_CXX_RUNTIME_ELF = re.compile(r"^lib(?:stdc\+\+|gcc_s)\.so(?:\..*)?$")
# FUSE and the BSD puffs framework are host facilities, including user libraries.
HOST_FUSE_LIBRARY = re.compile(r"^lib(?:fuse(?:3|-t)?|osxfuse|refuse|puffs)(?:\.so(?:\.[0-9]+)*|(?:\.[0-9]+)*\.dylib)$")
LINUX_HOST_FUSE = re.compile(r"^libfuse(?:3)?\.so\.[0-9]+(?:\.[0-9]+)*$")
LINUX_HOST_LIBRARY_DIRS = tuple(Path(path) for path in (
    "/lib", "/lib64", "/usr/lib", "/usr/lib64", "/usr/local/lib",
    "/lib/x86_64-linux-gnu", "/usr/lib/x86_64-linux-gnu",
    "/lib/aarch64-linux-gnu", "/usr/lib/aarch64-linux-gnu"))


def verify_linux_static_wx(root, manifest, source):
    records = manifest.get("static_libraries", [])
    if len(records) != 1 or records[0].get("name") != "wxWidgets":
        fail("Linux helpers require pinned private static wxWidgets provenance")
    if any(item.get("soname", "").startswith("libwx") for item in manifest.get("libraries", [])):
        fail("Linux private wxWidgets must be linked statically")
    record = records[0]
    name = "licenses/wxwidgets/provenance.json"
    if record.get("provenance") != name or name not in manifest["files"]:
        fail("Linux static wxWidgets provenance inventory is missing")
    verify_files(root, {name: manifest["files"][name]})
    receipt = json_file(root / name)
    inputs = receipt.get("inputs", {})
    constants = {key: source.constant("scripts/linux_wx.py", key) for key in
                 ("VERSION", "URL", "SHA256", "FLAGS", "LICENSES", "ENV_FLAGS")}
    if receipt.get("schema") != 1 or any(inputs.get(key) != constants[constant] for key, constant in
            (("version", "VERSION"), ("url", "URL"), ("archive_sha256", "SHA256"))):
        fail("Linux static wxWidgets source pin differs from selected source")
    flags = inputs.get("flags", [])
    if not flags or not flags[0].startswith("--prefix=/") or flags[1:] != list(constants["FLAGS"]):
        fail("Linux static wxWidgets configuration differs from selected source")
    notices = ["licenses/wxwidgets/" + str(relative(path)) for path in constants["LICENSES"]]
    if sorted(record.get("license_files", [])) != sorted(notices) or sorted(receipt.get("license_files", [])) != sorted(notices):
        fail("Linux static wxWidgets license list differs from selected source")
    verify_files(root, {path: manifest["files"].get(path, {}) for path in notices})
    major_minor = ".".join(constants["VERSION"].split(".")[:2])
    expected = {"lib/libwx_baseu-" + major_minor + ".a", "lib/libwxregexu-" + major_minor + ".a"}
    libraries = receipt.get("static_libraries", {})
    if set(libraries) != expected or any(not re.fullmatch(r"[0-9a-f]{64}", value) for value in libraries.values()):
        fail("Linux static wxWidgets archive identities are missing")
    if not re.fullmatch(r"[0-9a-f]{64}", inputs.get("source_tree_sha256", "")) or not Path(inputs.get("source_dir", "")).is_absolute():
        fail("Linux static wxWidgets source-tree identity is missing")
    compilers = inputs.get("compilers", {})
    if set(compilers) != {"CC", "CXX"} or any(not Path(item.get("path", "")).is_absolute() or not item.get("version") or
            not re.fullmatch(r"[0-9a-f]{64}", item.get("sha256", "")) for item in compilers.values()):
        fail("Linux static wxWidgets compiler identity is missing")
    if set(inputs.get("environment", {})) != set(constants["ENV_FLAGS"]):
        fail("Linux static wxWidgets compiler flag provenance is missing")


def linux_host_library(name):
    """Resolve the native cache/default search without executing payload code."""
    candidates = []
    tool = shutil.which("ldconfig")
    if tool:
        result = subprocess.run([tool, "-p"], capture_output=True, text=True, timeout=30,
                                env={"PATH": "/usr/sbin:/usr/bin:/sbin:/bin", "LC_ALL": "C"})
        if result.returncode:
            fail("cannot inspect the native Linux loader cache")
        candidates.extend(Path(value) for value in re.findall(
            r"(?m)^\s*" + re.escape(name) + r"\s+[^\n]*?=>\s+(/\S+)\s*$", result.stdout))
    candidates.extend(directory / name for directory in LINUX_HOST_LIBRARY_DIRS)
    expected = {"x86_64": 62, "aarch64": 183}.get(architecture(platform.machine()))
    for candidate in candidates:
        if not candidate.is_file():
            continue
        with candidate.open("rb") as stream:
            header = stream.read(20)
        # ldconfig can list multiple architectures for the same SONAME.
        if (len(header) != 20 or not header.startswith(b"\x7fELF") or header[4] != 2
                or header[5] not in (1, 2)
                or int.from_bytes(header[18:20], "little" if header[5] == 1 else "big") != expected):
            continue
        return administrator_file(candidate)
    fail("unresolved native Linux host library: " + name)


def verify_linux_host_libraries(root, kind, manifest, readelf):
    entries = manifest.get("host_libraries", [])
    if not isinstance(entries, list) or len(entries) > 8:
        fail("Linux host library inventory is invalid")
    references = {}
    private = [item["name"] for item in manifest.get("libraries", [])]
    for name in ENTRY[kind] + ["lib/" + name for name in private]:
        info = elf_info(root / name, readelf)
        if info is None:
            fail("Linux private closure contains a non-ELF file: " + name)
        for dependency in info["needed"]:
            if LINUX_HOST_FUSE.fullmatch(dependency):
                references.setdefault(dependency, set()).add(Path(name).name)
    observed = {}
    for entry in entries:
        if not isinstance(entry, dict):
            fail("Linux host library record is invalid")
        name = entry.get("name", "")
        path = Path(entry.get("path", ""))
        required = entry.get("required_by", [])
        machine = entry.get("machine", "")
        target = architecture(platform.machine())
        machine_matches = isinstance(machine, str) and (
            (target == "x86_64" and machine in {"Advanced Micro Devices X86-64", "AMD x86-64", "EM_X86_64 (0x3E)"})
            or (target == "aarch64" and machine in {"AArch64", "EM_AARCH64 (0xB7)"}))
        if (not LINUX_HOST_FUSE.fullmatch(name) or name in observed or entry.get("soname") != name
                or path.name != name or path.parent not in LINUX_HOST_LIBRARY_DIRS
                or str(path) != entry.get("path") or not machine_matches
                or not re.fullmatch(r"[0-9a-f]{64}", entry.get("build_sha256", ""))
                or not Path(entry.get("build_resolved_path", "")).is_absolute()
                or not isinstance(required, list) or not required
                or any(not isinstance(value, str) for value in required)
                or len(required) != len(set(required)) or set(required) != references.get(name)):
            fail("Linux host FUSE ABI/provenance or required-by inventory differs")
        provider = administrator_file(path)
        if provider.parent not in {directory.resolve() for directory in LINUX_HOST_LIBRARY_DIRS}:
            fail("Linux host FUSE alias leaves native library directories")
        info = elf_info(provider, readelf)
        if info is None or info.get("soname") != [name] or info.get("interpreters"):
            fail("Linux host FUSE SONAME/native ELF identity differs")
        if linux_host_library(name) != provider:
            fail("Linux loader selects a different host FUSE provider")
        observed[name] = {"name": name, "soname": name, "path": str(path),
                          "resolved_path": str(provider), "sha256": digest(provider),
                          "build_sha256": entry["build_sha256"], "required_by": sorted(required)}
    if set(observed) != set(references):
        fail("Linux private closure is missing dependency " + ", ".join(sorted(set(references) - set(observed))))
    return [observed[name] for name in sorted(observed)]


def verify_linux_private_libraries(root, kind):
    manifest = json_file(root / "private-libraries.json")
    if manifest.get("schema") != 1 or not isinstance(manifest.get("files"), dict):
        fail("Linux private library manifest schema/inventory is missing")
    verify_files(root, manifest["files"])
    actual = {str(path.relative_to(root)) for path, _ in entries(root / "lib")}
    recorded = {name for name in manifest["files"] if name.startswith("lib/")}
    if actual != recorded:
        fail("Linux private library inventory has unmanifested/missing files")
    if any(not name.startswith(("lib/", "licenses/")) for name in manifest["files"]):
        fail("Linux private library inventory contains unrelated paths")
    readelf = shutil.which("readelf") or shutil.which("llvm-readelf")
    if not readelf:
        fail("readelf/llvm-readelf is required for private libraries")
    names = set()
    libraries = manifest.get("libraries", [])
    for library in libraries:
        name = str(relative(library["name"]))
        if "/" in name or name in names or LINUX_SYSTEM_ELF.fullmatch(name) or HOST_FUSE_LIBRARY.fullmatch(name):
            fail("forbidden/duplicate Linux private library: " + name)
        names.add(name)
        path = root / "lib" / name
        if path.is_symlink() or digest(path) != library.get("sha256"):
            fail("Linux private library checksum/regular-file identity differs: " + name)
        if not library.get("source_path") or not Path(library["source_path"]).is_absolute():
            fail("Linux private library source provenance is missing: " + name)
        notices = library.get("license_files", [])
        if not notices or any(not str(relative(notice)).startswith("licenses/") or notice not in manifest["files"] for notice in notices):
            fail("Linux private library license inventory is missing: " + name)
        info = elf_info(path, readelf)
        if info is None or info["soname"] != [library.get("soname")] or library.get("soname") != name:
            fail("Linux private library SONAME identity differs: " + name)
        if info["search"] != ["$ORIGIN"] or info["interpreters"]:
            fail("Linux private library needs an exact $ORIGIN search path: " + name)
    if recorded != {"lib/" + name for name in names}:
        fail("Linux private library inventory differs from its library records")
    host = {entry["name"] for entry in verify_linux_host_libraries(root, kind, manifest, readelf)}
    for name in ENTRY[kind] + ["lib/" + name for name in sorted(names)]:
        info = elf_info(root / name, readelf)
        if info is None:
            fail("Linux private closure contains a non-ELF file: " + name)
        if not name.startswith("lib/") and info["search"] != ["$ORIGIN/lib"]:
            fail("Linux helper needs an exact $ORIGIN/lib search path: " + name)
        for dependency in info["needed"]:
            if not (LINUX_SYSTEM_ELF.fullmatch(dependency) or LINUX_CXX_RUNTIME_ELF.fullmatch(dependency)) and dependency not in names | host:
                fail("Linux private closure is missing dependency " + dependency + " for " + name)
    return manifest


def verify_linux_crypto_contract(root, source, pin, archives):
    crypto = json_file(root / "userspace-crypto-source.json")
    expected = {"schema": 1, "protocol": "lurker-userspace-4",
        "contract": "private-crypto-external-filesystem",
        "source": list(pin["veracrypt"]),
        "source_archive_sha256": archives["veracrypt"],
        "patch_sha256": hashlib.sha256(source.read("native/linux-userspace/patches/veracrypt.patch")).hexdigest(),
        "binary_sha256": digest(root / "lurker-veracrypt"),
        "private_libraries_sha256": digest(root / "private-libraries.json")}
    if crypto != expected:
        fail("Linux private crypto/external filesystem contract or provenance differs")
    allowed = set(ENTRY["veracrypt-userspace"]) | {"creator-source.json", "userspace-crypto-source.json", "private-libraries.json", "artifact-manifest.json"}
    if any(str(path.relative_to(root)).split("/")[0] not in allowed | {"lib", "licenses"} for path, _ in entries(root)):
        fail("Linux private crypto artifact contains a filesystem driver or unrelated input")


def validate_backend(kind, directory, source):
    root = safe_root(directory)
    list(entries(root))
    for name in backend_entries(kind):
        require_executable(root / name)
        if kind != "cryptomator" and magic(root / name) != b"\x7fELF":
            fail("backend entry point is not a native ELF executable: " + name)
    if not (root / "licenses").is_dir() or not any(p.is_file() for p in (root / "licenses").rglob("*")):
        fail("backend licenses/notices are missing: " + kind)
    if kind in {"gocryptfs", "cryfs"}:
        manifest = json_file(root / (kind + ".json"))
        verify_platform(manifest)
        pin = source.constant("scripts/build-folder-backends.py", "PINS")[kind]
        if manifest.get("revision") != pin[1] or manifest.get("source") != pin[0] or digest(root / kind) != manifest.get("sha256"):
            fail("folder artifact source/binary differs from its pinned build manifest")
        verify_folder_patches(kind, manifest, source)
        if kind == "gocryptfs" and platform.system() == "DragonFly":
            verify_dragonfly_gocryptfs(root, manifest, source)
        if kind == "cryfs" and platform.system() == "DragonFly":
            verify_dragonfly_cryfs(root, manifest, source)
        if kind == "cryfs" and platform.system() == "NetBSD":
            verify_netbsd_cryfs(root, manifest)
        if kind == "cryfs" and platform.system() == "OpenBSD":
            verify_openbsd_cryfs(root, manifest)
        license_files = manifest.get("license_files")
        if not license_files:
            fail("folder artifact license inventory is missing")
        verify_files(root / "licenses" / kind, license_files)
    elif kind == "cryptomator":
        manifest = json_file(root / "manifest.json")
        verify_platform(manifest)
        verify_files(root, manifest["files"])
        actual = {str(p.relative_to(root)) for p, _ in entries(root)} - {"manifest.json"}
        if actual != set(manifest["files"]):
            fail("Cryptomator payload contains unmanifested/missing files")
        verify_cryptomator_sources(root, source)
        lock = json.loads(source.read("native/folder/cryptomator/dependencies.lock.json"))
        if manifest.get("sources") != lock:
            fail("Cryptomator dependency provenance differs from source lock")
        if platform.system() == "FreeBSD":
            verify_freebsd_cryptomator(root, manifest, source, lock)
        else:
            derived = verify_dragonfly_cryptomator(root, manifest, source, lock) if platform.system() == "DragonFly" else None
            verify_cryptomator_dependencies(root, lock, derived)
            if platform.system() == "Linux":
                verify_cryptomator_patches(root, manifest, source, lock)
            elif manifest.get("linux_patches") is not None:
                fail("Cryptomator contains patches for another platform")
        if not list((root / "mods").glob("*.jar")) or not (root / "runtime/lib").is_dir():
            fail("Cryptomator private Java runtime/modules are incomplete")
    elif kind == "veracrypt-dragonfly":
        manifest = json_file(root / "dragonfly-tcplay-source.json")
        verify_platform(manifest)
        upstream = "native/dragonfly-tcplay/"
        pin = json.loads(source.read(upstream + "sources.json"))
        inputs = {name: hashlib.sha256(source.read(upstream + name)).hexdigest()
                  for name in ("sources.json", "lurker.patch", "wrapper.c")}
        if (manifest.get("schema") != 1 or manifest.get("protocol") != "lurker-tcplay 2"
                or manifest.get("revision") != pin["revision"] or manifest.get("inputs") != inputs):
            fail("DragonFly tcplay provenance differs from the reviewed source inputs")
        files = {"lurker-tcplay", "licenses/DragonFly-tcplay.txt"}
        actual = {str(path.relative_to(root)) for path, _ in entries(root)}
        if set(manifest.get("files", {})) != files or actual != files | {"dragonfly-tcplay-source.json"}:
            fail("DragonFly tcplay runtime inventory differs")
        verify_files(root, manifest["files"])
        readelf = shutil.which("readelf") or shutil.which("llvm-readelf")
        if not readelf:
            fail("readelf/llvm-readelf is required to inspect the DragonFly wrapper")
        runtime = elf_info(root / "lurker-tcplay", readelf)
        # DragonFly's base compiler adds its own administrator-controlled
        # GCC directory even when this executable needs only /lib providers.
        if (any(not re.fullmatch(r"/usr/lib/gcc[0-9]+", path) for path in runtime["search"])
                or any(not re.fullmatch(r"lib(?:private_crypto|dm|prop|util|c)\.so\.[0-9]+", name)
                       or not (Path("/lib") / name).is_file() for name in runtime["needed"])):
            fail("DragonFly tcplay must use only base libraries and the base compiler search path")
    elif kind in {"veracrypt-create", "veracrypt-userspace"}:
        manifest = json_file(root / "creator-source.json")
        pin = source.constant("scripts/build-linux-userspace.py", "SOURCES")
        patch = source.read("native/linux-userspace/patches/veracrypt-create.patch")
        if tuple(manifest.get("source", [])) != tuple(pin["veracrypt-create"]) or manifest.get("patch_sha256") != hashlib.sha256(patch).hexdigest():
            fail("VeraCrypt creator source/patch provenance differs")
        archives = source.constant("scripts/build-linux-userspace.py", "SOURCE_ARCHIVE_SHA256")
        if manifest.get("source_archive_sha256") != archives["veracrypt-create"]:
            fail("VeraCrypt creator source archive checksum differs")
        if manifest.get("binary_sha256") != digest(root / "lurker-veracrypt-create"):
            fail("VeraCrypt creator binary checksum differs")
        private_manifest = verify_linux_private_libraries(root, kind)
        verify_linux_static_wx(root, private_manifest, source)
        if kind == "veracrypt-userspace":
            verify_linux_crypto_contract(root, source, pin, archives)
            envelope = json_file(root / "artifact-manifest.json")
            verify_envelope(envelope, root, source, kind)
    else:
        manifest = json_file(root / "bsd-veracrypt-source.json")
        verify_platform(manifest)
        verify_bsd_patches(manifest, source)
        verify_bsd_host_fuse(root, manifest)
        pins = source.constant("scripts/build-bsd-backends.py", "PINS")
        actual_pins = manifest.get("sources", {})
        expected_pins = {key: value for key, value in pins.items() if key != "libiconv" or platform.system() == "FreeBSD"}
        if actual_pins != expected_pins or manifest.get("binary") != "lurker-veracrypt-bsd":
            fail("BSD VeraCrypt source pins or executable identity differs")
        if manifest.get("binary_sha256") != digest(root / "lurker-veracrypt-bsd"):
            fail("BSD VeraCrypt binary checksum differs")
        for library in manifest.get("private_libraries", []):
            name = str(relative(library["name"]))
            if "/" in name or digest(root / "lib" / name) != library["sha256"]:
                fail("BSD VeraCrypt private library checksum differs")
        if not manifest.get("files"):
            fail("BSD VeraCrypt complete runtime file inventory is missing")
        notices = source.constant("scripts/build-bsd-backends.py", "WX_NOTICES")
        if not {f"licenses/{name}" for name in notices.values()} <= manifest["files"].keys():
            fail("BSD VeraCrypt wxWidgets license texts are missing from its manifest")
        verify_files(root, manifest["files"])
        runtime_files = {"lurker-veracrypt-bsd"} | {str(p.relative_to(root)) for p, _ in entries(root)
                         if str(p.relative_to(root)).startswith(("lib/", "licenses/"))}
        if set(manifest["files"]) != runtime_files:
            fail("BSD VeraCrypt runtime inventory has unmanifested/missing assets")
    return root


def verify_envelope(manifest, root, source, kind):
    verify_platform(manifest)
    if manifest.get("backend") != kind or manifest.get("source_commit") != source.commit:
        fail("native artifact envelope identity differs")
    verify_files(root, manifest["files"])
    if set(manifest["files"]) != {str(p.relative_to(root)) for p, _ in entries(root)} - {"artifact-manifest.json"}:
        fail("native payload contains unmanifested/missing files")


def elf_info(path, readelf):
    with path.open("rb") as stream:
        header = stream.read(20)
    if not header.startswith(b"\x7fELF"):
        return None
    if len(header) < 20 or header[4] != 2 or header[5] not in (1, 2):
        fail("malformed or unsupported ELF header: " + str(path))
    allowed_abi = {"Linux": {0, 3}, "FreeBSD": {9}, "NetBSD": {0, 2}, "OpenBSD": {12}, "DragonFly": {0, 9}}
    if header[7] not in allowed_abi.get(platform.system(), set()):
        fail("ELF OS ABI differs: " + str(path))
    machine = int.from_bytes(header[18:20], "little" if header[5] == 1 else "big")
    expected = {"x86_64": 62, "aarch64": 183}.get(architecture(platform.machine()))
    if machine != expected:
        fail("ELF architecture differs: " + str(path))
    result = subprocess.run([readelf, "--wide", "-l", "-d", "--version-info", str(path)], capture_output=True, text=True, timeout=30,
                            env=dict(os.environ, LC_ALL="C"))
    if result.returncode:
        fail("cannot inspect ELF metadata: " + str(path))
    text = result.stdout
    needed = re.findall(r"\(NEEDED\).*?\[([^]]+)\]", text)
    paths = re.findall(r"\((?:RUNPATH|RPATH)\).*?\[([^]]*)\]", text)
    interpreters = re.findall(r"Requesting program interpreter:\s*([^]]+)\]", text)
    versions, definitions = parse_elf_versions(text)
    return {"needed": needed, "search": [p for entry in paths for p in entry.split(":")], "interpreters": interpreters,
            "soname": re.findall(r"\(SONAME\).*?\[([^]]+)\]", text),
            "version_needs": versions, "version_definitions": definitions}


def parse_elf_versions(text):
    needs, definitions, section, provider = {}, set(), None, None
    for line in text.splitlines():
        if line.startswith("Version "):
            section = "needs" if line.startswith("Version needs section") else "definitions" if line.startswith("Version definition section") else None
            provider = None
        if section == "needs":
            match = re.search(r"\bFile:\s+(\S+)", line)
            if match:
                provider = match[1]
                needs.setdefault(provider, set())
            match = re.search(r"\bName:\s+(\S+)", line)
            if match:
                if provider is None:
                    fail("ELF symbol version has no provider")
                needs[provider].add(match[1])
        elif section == "definitions":
            match = re.search(r"\bName:\s+(\S+)", line)
            if match:
                definitions.add(match[1])
    return {name: sorted(values) for name, values in needs.items()}, sorted(definitions)


def verify_elf_versions(consumer, name, target, target_info):
    required = consumer.get("version_needs", {}).get(name, [])
    missing = set(required) - set(target_info.get("version_definitions", []))
    if missing:
        fail("shared library " + str(target) + " lacks required symbol versions: " + ", ".join(sorted(missing)))
    return required


def private_jre_preload(path, name, prefix, readelf):
    # JLI loads the server VM before Java opens these native java.base libraries.
    # This is a specific loader relationship, not a search of every packaged lib.
    runtime = prefix / "libexec/lurker/backends/cryptomator/runtime"
    consumers = {"libjava.so", "libzip.so", "libnet.so", "libverify.so", "libjimage.so"}
    if name != "libjvm.so" or path.parent != runtime / "lib" or path.name not in consumers:
        return None
    backend_manifest = json_file(runtime.parent / "manifest.json")
    if backend_manifest.get("backend") != "cryptomator" or backend_manifest.get("protocol") != 1:
        fail("private Java preload requires the verified Cryptomator runtime manifest")
    verify_platform(backend_manifest)
    for anchor in (runtime / "bin/java", runtime / "lib/libjli.so", runtime / "lib/server/libjvm.so"):
        if not anchor.is_file() or magic(anchor) != b"\x7fELF":
            fail("private Java preload anchor is missing: " + str(anchor))
    configuration = runtime / "lib/jvm.cfg"
    if not configuration.is_file() or not re.search(r"(?m)^-server\s+KNOWN\s*$", configuration.read_text()):
        fail("private Java runtime does not qualify the server JVM loader path")
    jvm = runtime / "lib/server/libjvm.so"
    if elf_info(jvm, readelf).get("soname") != ["libjvm.so"]:
        fail("private server JVM has an unexpected SONAME")
    return jvm


def audit_dependencies(prefix):
    readelf = shutil.which("readelf") or shutil.which("llvm-readelf")
    if not readelf:
        fail("readelf/llvm-readelf is a packaging prerequisite; ldd is deliberately not used")
    defaults = [Path(p) for p in ("/lib", "/lib64", "/usr/lib", "/usr/lib64", "/usr/local/lib", "/usr/pkg/lib")]
    defaults += list(Path("/lib").glob("*-linux-gnu")) + list(Path("/usr/lib").glob("*-linux-gnu"))
    host_search_paths = defaults.copy()
    if platform.system() == "NetBSD":
        # NetBSD's desktop explicitly links the native X11 library directory.
        # Accept its RUNPATH without treating X11 as a default loader location.
        host_search_paths.append(Path("/usr/X11R7/lib"))
    cache = {}
    ldconfig = shutil.which("ldconfig")
    if ldconfig:
        result = subprocess.run([ldconfig, "-p" if platform.system() == "Linux" else "-r"], capture_output=True, text=True, timeout=30)
        for name, path in re.findall(r"(\S+)\s+[^\n]*?=>\s+(/\S+)", result.stdout):
            cache.setdefault(name, Path(path))
    metadata = {}
    def inspect(path):
        real = path.resolve()
        if real not in metadata:
            metadata[real] = elf_info(path, readelf)
        return metadata[real]
    payload = list(entries(prefix))
    for path, _ in payload:
        if HOST_FUSE_LIBRARY.fullmatch(path.name):
            fail("FUSE libraries are a host prerequisite and cannot be bundled: " + str(path))
    pending = [path for path, kind in payload if kind == "file"]
    records, seen = [], set()
    while pending:
        path = pending.pop()
        real = path.resolve()
        if real in seen:
            continue
        seen.add(real)
        info = inspect(path)
        if info is None:
            if path.suffix == ".jar" and path.is_relative_to(prefix):
                with zipfile.ZipFile(path) as jar, tempfile.TemporaryDirectory(prefix="lurker-jar-audit-") as temporary:
                    for member in jar.infolist():
                        if member.is_dir():
                            continue
                        relative(member.filename)
                        if HOST_FUSE_LIBRARY.fullmatch(Path(member.filename).name):
                            fail("FUSE libraries are a host prerequisite and cannot be bundled inside a JAR: " + member.filename)
                        with jar.open(member) as stream:
                            header = stream.read(20)
                        if not header.startswith(b"\x7fELF"):
                            continue
                        machine = int.from_bytes(header[18:20], "little" if header[5] == 1 else "big")
                        target_machine = {"x86_64": 62, "aarch64": 183}.get(architecture(platform.machine()))
                        if machine != target_machine:
                            continue
                        if member.file_size > 128 * 1024 * 1024:
                            fail("oversized embedded native library: " + member.filename)
                        extracted = Path(temporary) / Path(member.filename).name
                        with jar.open(member) as stream, extracted.open("wb") as output:
                            shutil.copyfileobj(stream, output)
                        nested = elf_info(extracted, readelf)
                        if nested["search"]:
                            fail("embedded native library needs an unqualified private search path: " + member.filename)
                        refs = []
                        for name in nested["needed"]:
                            target = next((d / name for d in defaults if (d / name).is_file()), cache.get(name))
                            if target is None or not target.is_file():
                                fail("unresolved embedded shared library " + name + " in " + str(path))
                            target_info = inspect(target)
                            if target_info is None:
                                fail("shared library is not ELF: " + str(target))
                            required = verify_elf_versions(nested, name, target, target_info)
                            pending.append(target)
                            refs.append({"name": name, "path": str(target.resolve()), "bundled": False,
                                         "sha256": digest(target), "required_versions": required})
                        records.append({"file": str(path.relative_to(prefix)) + "!" + member.filename,
                                        "bundled": True, "dependencies": refs})
            continue
        if path.resolve().is_relative_to(prefix.resolve()) and any(HOST_FUSE_LIBRARY.fullmatch(name) for name in info.get("soname", [])):
            fail("FUSE libraries are a host prerequisite and cannot be bundled under another filename: " + str(path))
        if platform.system() == "Linux" and path.resolve().is_relative_to(prefix.resolve()):
            if any(LINUX_SYSTEM_ELF.fullmatch(name) for name in [path.name] + info.get("soname", [])):
                fail("host glibc/system loader cannot be bundled: " + str(path))
        search = []
        for item in info["search"]:
            if not item:
                fail("unsafe empty ELF library search path: " + str(path))
            expanded = item.replace("${ORIGIN}", str(path.parent)).replace("$ORIGIN", str(path.parent))
            directory = Path(expanded)
            if "$" in expanded or not directory.is_absolute():
                fail("unsupported/relative ELF search path: " + item)
            if not directory.resolve().is_relative_to(prefix.resolve()) and not any(directory.resolve().is_relative_to(base.resolve()) for base in host_search_paths):
                fail("developer/untrusted ELF search path: " + item)
            search.append(directory)
        dependencies = []
        for name in info["needed"] + info["interpreters"]:
            preloaded = private_jre_preload(path, name, prefix, readelf)
            if preloaded is not None:
                target = preloaded
            elif "/" in name:
                target = Path(name)
                if not target.is_absolute():
                    fail("relative ELF dependency: " + name)
            elif platform.system() == "Linux" and LINUX_HOST_FUSE.fullmatch(name):
                target = linux_host_library(name)
            else:
                target = next((d / name for d in search + defaults if (d / name).is_file()), cache.get(name))
            if target is None or not target.is_file():
                fail("unresolved shared library " + name + " needed by " + str(path))
            target_info = inspect(target)
            if target_info is None:
                fail("shared library is not ELF: " + str(target))
            required = verify_elf_versions(info, name, target, target_info)
            bundled = target.resolve().is_relative_to(prefix.resolve())
            dependencies.append({"name": name, "path": str(target.relative_to(prefix)) if bundled else str(target.resolve()),
                                 "bundled": bundled, "sha256": digest(target), "required_versions": required})
            if preloaded is not None:
                dependencies[-1]["resolution"] = "preloaded-by-private-java-launcher"
                dependencies[-1]["runtime_validation"] = "packaged native Java/Cryptomator tests required"
            pending.append(target)
        records.append({"file": str(path.relative_to(prefix)) if path.is_relative_to(prefix) else str(path),
                        "bundled": path.is_relative_to(prefix), "dependencies": dependencies})
    return records


def cargo_artifacts(log, source, binaries, products):
    lock = tomllib.loads(source.read("Cargo.lock").decode())
    locked = {f"{p['source']}#{p['name']}@{p['version']}": p
              for p in lock["package"] if "source" in p}
    dependencies = {}
    built = set()
    finished = False
    with log.open() as stream:
        for line in stream:
            if not line.startswith("{"):
                continue
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            if event.get("reason") == "build-finished":
                finished = event.get("success") is True
            if event.get("reason") != "compiler-artifact":
                continue
            identifier = event["package_id"]
            manifest = Path(event["manifest_path"]).resolve(strict=True)
            if identifier in locked:
                previous = dependencies.setdefault(identifier, manifest.parent)
                if previous != manifest.parent:
                    fail("Cargo reported multiple source directories for " + identifier)
            elif identifier.startswith("path+file://") and manifest.is_relative_to(source.root):
                if event.get("executable"):
                    executable = Path(event["executable"]).resolve(strict=True)
                    if executable.name in products and executable == binaries / executable.name:
                        built.add(executable.name)
            else:
                fail("Cargo artifact source is absent from the locked workspace: " + identifier)
    if not finished or built != set(products) or not dependencies:
        fail("Cargo build log misses a successful build of the required products and dependencies")
    return [(locked[key], dependencies[key]) for key in sorted(dependencies)]


def crate_notices(package, directory):
    name = package["name"] + "-" + package["version"]
    checksum = package["checksum"]
    build_manifest = (directory / "Cargo.toml").read_bytes()
    declared = tomllib.loads(build_manifest.decode())["package"]
    if (declared["name"], declared["version"]) != (package["name"], package["version"]):
        fail("Cargo manifest name or version differs from its locked artifact: " + name)
    license_file = declared.get("license-file")
    if license_file:
        license_file = str(relative(license_file))

    def is_notice(path):
        return (str(path) == license_file or any(part.lower() in {"licenses", "licences"} for part in path.parts[:-1])
                or re.match(r"^(licen[cs]e|copying|copyright|notice)([._-]|$)", path.name, re.IGNORECASE))

    contents = {}
    vendor_checksum = directory / ".cargo-checksum.json"
    if vendor_checksum.is_file():
        vendor = json_file(vendor_checksum)
        if vendor["package"] != checksum:
            fail("Vendored package checksum differs from Cargo.lock: " + name)
        if hashlib.sha256(build_manifest).hexdigest() != vendor["files"].get("Cargo.toml"):
            fail("Vendored Cargo manifest checksum differs: " + name)
        for entry, expected in vendor["files"].items():
            path = relative(entry)
            if is_notice(path):
                verified = (directory / path).resolve(strict=True)
                if not verified.is_relative_to(directory):
                    fail("Vendored Cargo notice is outside its package: " + name + "/" + entry)
                data = verified.read_bytes()
                if hashlib.sha256(data).hexdigest() != expected:
                    fail("Vendored Cargo notice checksum differs: " + name + "/" + entry)
                contents[str(path)] = data
    else:
        if directory.parent.parent.name != "src" or len(directory.parents) < 3:
            fail("Cargo package is outside the registry cache: " + name)
        archive = directory.parents[2] / "cache" / directory.parent.name / (name + ".crate")
        if not archive.is_file() or digest(archive) != checksum:
            fail("Cargo registry archive is missing or differs from Cargo.lock: " + name)
        with tarfile.open(archive) as bundle:
            manifest = bundle.extractfile(name + "/Cargo.toml")
            if manifest is None or manifest.read() != build_manifest:
                fail("Cargo build manifest differs from the verified registry archive: " + name)
            for member in bundle:
                if member.isfile() and member.name.startswith(name + "/"):
                    path = relative(member.name[len(name) + 1:])
                    if is_notice(path):
                        contents[str(path)] = bundle.extractfile(member).read()
    if license_file and license_file not in contents:
        fail("Cargo package is missing its declared license file: " + name)
    return {"name": package["name"], "version": package["version"], "source": package["source"],
            "archive_sha256": checksum, "license": declared.get("license"),
            "repository": declared.get("repository"), "notices": sorted(contents)}, contents


def record_rust_notices(log, source, binaries, products, destination):
    dependencies = cargo_artifacts(log, source, binaries, products)
    destination.mkdir()
    catalog = []
    for package, directory in dependencies:
        notice, files = crate_notices(package, directory)
        crate = destination / relative(package["name"] + "-" + package["version"])
        for name, data in files.items():
            target = crate / relative(name)
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as stream:
                stream.write(data)
        catalog.append(notice)
    (destination / "packages.json").write_text(json.dumps({"source_commit": source.commit,
        "scope": "Cargo compiler artifacts for the shipped products, including build-time crates",
        "products": sorted(products), "packages": catalog}, indent=2) + "\n")
    return {"cargo_log_sha256": digest(log), "files": file_manifest(destination)}


def record(args):
    source = Source(args.source_root, args.source_commit, args.source_manifest)
    source.verify_clean_build_source()
    root = safe_root(args.directory)
    if args.kind == "binaries":
        required = ["lurker", "lurker-helper"] + (["lurker-desktop"] if args.desktop else [])
        for name in required:
            require_executable(root / name)
        files = {name: {"sha256": digest(root / name)} for name in required}
    else:
        for name in backend_entries(args.kind):
            require_executable(root / name)
        files = file_manifest(root, exclude=("artifact-manifest.json",))
    manifest = {"schema": 1, "source_commit": source.commit, "backend": args.kind,
                "os": platform.system(), "architecture": platform.machine(), "files": files}
    if args.cargo_log:
        if args.kind != "binaries":
            fail("a Cargo build log applies only to the Rust product binaries")
        manifest["rust_notices"] = record_rust_notices(args.cargo_log, source, root, required,
                                                      args.output.parent / "rust-notices")
    if args.upstream_revision:
        manifest["upstream_revision"] = args.upstream_revision
    with args.output.open("x") as stream:
        json.dump(manifest, stream, indent=2)
        stream.write("\n")
    return 0


def desktop_display_requirements(system, desktop):
    if not desktop:
        return None
    displays = {"X11": {"session": "reachable X11/XWayland display with login-user authorization",
                         "libraries": ["libX11", "libXcursor", "libX11-xcb", "libXi", "libxcb", "libxkbcommon", "libxkbcommon-x11"]}}
    if system == "Linux":
        displays["Wayland"] = {"session": "reachable Wayland compositor in the login-user session",
                                "libraries": ["libwayland-client", "libxkbcommon"]}
    requirements = {"renderer": "Slint/winit software renderer", "display_sessions": displays,
                    "session_policy": "one supported display session and its matching native libraries are required",
                    "library_audit_scope": "winit loads display/keyboard libraries with dlopen; ELF NEEDED resolution alone does not qualify these dependencies",
                    "qualification": "not performed by staging; launch an actual native winit window with the installed package",
                    "test_only_tools": ["Xvfb", "xauth"]}
    if system == "Linux":
        requirements["system_fonts"] = "at least one readable system font indexed by Fontconfig"
    return requirements


def desktop_authorization(selected, desktop):
    privileged = set(selected) & {"luks", "luks1", "veracrypt", "geli", "cgd", "softraid", "raid1c", "pefs"}
    if platform.system() == "OpenBSD" and "cryfs" in selected:
        privileged.add("cryfs")
    if not desktop or not privileged:
        return None
    search = os.environ.get("PATH", "") + ":/usr/local/bin:/usr/pkg/bin:/usr/local/sbin:/usr/pkg/sbin"
    available = {name: path for name in ("pkexec", "sudo") if (path := shutil.which(name, path=search))}
    if not available:
        fail("desktop native operations require host pkexec or sudo plus an administrator policy authorizing the installed lurker-helper; install/configure authorization before staging")
    return {"required_for": sorted(privileged), "alternatives": ["pkexec", "sudo"], "available": available,
            "policy_requirement": "working administrator authorization for the installed lurker-helper",
            "qualification": "executable presence checked only; authorization policy and login-user desktop operation require native testing"}


def stage_freebsd_host_setup(prefix, source):
    # Dormant administrator materials only: never install an rc.d service or
    # enable host policy as a packaging side effect.
    destination = prefix / "share/lurker/host-setup/freebsd"
    destination.mkdir(parents=True)
    for name in ("README.md", "lurker_shutdown"):
        (destination / name).write_bytes(source.read("native/freebsd/" + name))


def stage(args):
    system = platform.system()
    if system not in SUPPORTED:
        fail("use native macOS packaging; supported staging targets are Linux and four BSDs")
    source = Source(args.source_root, args.source_commit, args.source_manifest)
    selected = set(args.select)
    if not selected:
        fail("select at least one backend explicitly; omission must not imply complete support")
    for name in selected:
        if name not in ALLOW or system not in ALLOW[name]:
            fail("backend/OS pair outside approved scope: " + name + "/" + system)
    artifacts = {}
    input_snapshots = {}
    for item in args.backend:
        name, separator, directory = item.partition("=")
        if not separator or name not in ARTIFACTS or name in artifacts:
            fail("invalid/duplicate backend artifact: " + item)
        if ARTIFACTS[name] not in selected:
            fail("artifact backend was not selected: " + name)
        if ARTIFACTS[name] == "veracrypt" and name not in VERACRYPT_ARTIFACTS.get(system, set()):
            fail("VeraCrypt artifact route does not match native OS")
        input_snapshots[name] = file_manifest(safe_root(directory))
        artifacts[name] = validate_backend(name, Path(directory), source)
    for name in selected & {"gocryptfs", "cryfs", "cryptomator"}:
        if name not in artifacts:
            fail("selected backend runtime missing: " + name)
    if "veracrypt" in selected and not any(name.startswith("veracrypt-") for name in artifacts):
        fail("selected VeraCrypt private runtime missing")
    if "veracrypt-userspace" in artifacts and "veracrypt-create" in artifacts:
        fail("creator is already part of userspace payload")
    binaries = safe_root(args.binaries)
    provenance = json_file(args.binary_manifest)
    verify_platform(provenance)
    if provenance.get("source_commit") != source.commit or provenance.get("backend") != "binaries" or provenance.get("schema") != 1:
        fail("compiled binaries source identity differs")
    required = {"lurker", "lurker-helper"} | ({"lurker-desktop"} if args.desktop else set())
    if not required <= set(provenance["files"]):
        fail("binary provenance misses required products")
    verify_files(binaries, {name: provenance["files"][name] for name in required})
    requirements = {}
    for backend in sorted(selected):
        for requirement in TOOLS.get(system, {}).get(backend, []):
            choices = requirement if isinstance(requirement, list) else [requirement]
            found = [(tool, shutil.which(tool, path=os.environ.get("PATH", "") + ":/sbin:/usr/sbin:/usr/local/sbin:/usr/pkg/sbin")) for tool in choices]
            match = next(((tool, path) for tool, path in found if path), None)
            if match is None:
                fail("selected backend host tool missing: " + " or ".join(choices))
            requirements[match[0]] = match[1]
    if "veracrypt-userspace" in artifacts:
        fuse = shutil.which("fusermount3")
        if not fuse:
            fail("userspace VeraCrypt requires the host fusermount3 helper")
        requirements["fusermount3"] = fuse
    authorization = desktop_authorization(selected, args.desktop)
    output = args.output.absolute()
    if ".." in output.parts or output.exists() or output.is_symlink():
        fail("output must not exist: " + str(output))
    parent = output.parent
    info = parent.lstat()
    if parent.is_symlink() or parent.resolve() != parent or not stat.S_ISDIR(info.st_mode) or info.st_uid != os.geteuid() or info.st_mode & 0o022:
        fail("output parent must be a real directory owned by current uid without group/world write")
    backing = Path(tempfile.mkdtemp(prefix="." + output.name + "-", dir=parent))
    published = False
    try:
        prefix = backing / "prefix"
        (prefix / "bin").mkdir(parents=True)
        private = prefix / "libexec/lurker/backends"
        private.mkdir(parents=True)
        share = prefix / "share/lurker"
        (share / "provenance").mkdir(parents=True)
        (share / "licenses").mkdir()
        for name in sorted(required):
            require_executable(binaries / name)
            with (binaries / name).open("rb") as stream:
                if stream.read(4) != b"\x7fELF":
                    fail("compiled product is not a native ELF executable: " + name)
            shutil.copyfile(binaries / name, prefix / "bin" / name)
            (prefix / "bin" / name).chmod(0o755)
        verify_files(prefix / "bin", {name: provenance["files"][name] for name in required})
        (share / "provenance/rust-binaries.json").write_text(json.dumps(provenance, indent=2) + "\n")
        (share / "licenses/LURKER-LICENSE").write_bytes(source.read("LICENSE"))
        if args.desktop:
            fonts = share / "licenses/fonts"
            fonts.mkdir()
            for name in ("InterTight-OFL.txt", "JetBrainsMono-OFL.txt", "README.md"):
                (fonts / name).write_bytes(source.read("apps/lurker-desktop/ui/fonts/" + name))
        if system == "FreeBSD":
            stage_freebsd_host_setup(prefix, source)
        if "rust_notices" in provenance:
            notices = args.binary_manifest.parent / "rust-notices"
            expected = provenance["rust_notices"]["files"]
            installed = share / "licenses/rust"
            if file_manifest(notices) != expected or "packages.json" not in expected:
                fail("Rust notice inventory differs from binary provenance")
            copy_tree(notices, installed)
            if file_manifest(installed) != expected:
                fail("Rust notices changed during staging")
        for kind, directory in artifacts.items():
            snapshot = input_snapshots[kind]
            def copied_file(name, target):
                expected = snapshot[name].get("sha256")
                if target.exists():
                    if not expected or digest(target) != expected:
                        fail("selected backends disagree on shared payload: " + str(target.relative_to(prefix)))
                else:
                    shutil.copyfile(directory / name, target)
                if not expected or digest(target) != expected:
                    fail("input changed during staging: " + name)
            def copied_tree(name, target):
                source_tree = directory / name if name else directory
                copy_tree(source_tree, target)
                prefix_name = name.rstrip("/") + "/" if name else ""
                expected = {key[len(prefix_name):]: value for key, value in snapshot.items() if key.startswith(prefix_name)}
                verify_files(target, expected)
            if kind == "cryptomator":
                copied_tree("", private / "cryptomator")
                if platform.system() == "DragonFly":
                    copied_file("lurker-dragonfly-native", private / "lurker-dragonfly-native")
                    (private / "lurker-dragonfly-native").chmod(0o755)
            elif kind in {"gocryptfs", "cryfs", "veracrypt-create", "veracrypt-dragonfly"}:
                for name in backend_entries(kind):
                    copied_file(name, private / name)
                    (private / name).chmod(0o755)
                metadata = {"veracrypt-create": "creator-source.json",
                            "veracrypt-dragonfly": "dragonfly-tcplay-source.json"}.get(kind, kind + ".json")
                copied_file(metadata, share / "provenance" / (kind + ".json"))
                licenses = "licenses/" + kind if kind in {"gocryptfs", "cryfs"} else "licenses"
                copied_tree(licenses, share / "licenses" / kind)
                if kind == "veracrypt-create":
                    copied_tree("lib", private / "lib")
                    # The privileged loader guard reads this before executing
                    # the creator. Provenance alone is not a runtime inventory.
                    copied_file("private-libraries.json", private / "private-libraries.json")
                    copied_file("private-libraries.json", share / "provenance/veracrypt-create-libraries.json")
            else:
                for name in backend_entries(kind):
                    copied_file(name, private / name)
                    (private / name).chmod(0o755)
                if (directory / "lib").is_dir():
                    copied_tree("lib", private / "lib")
                copied_tree("licenses", share / "licenses" / kind)
                if kind == "veracrypt-userspace":
                    copied_file("private-libraries.json", private / "private-libraries.json")
                metadata = ["bsd-veracrypt-source.json"] if kind == "veracrypt-bsd" else ["userspace-crypto-source.json", "creator-source.json", "artifact-manifest.json", "private-libraries.json"]
                for name in metadata:
                    if (directory / name).is_file():
                        target = share / "provenance" / kind
                        target.mkdir(exist_ok=True)
                        copied_file(name, target / name)
        dependencies = audit_dependencies(prefix)
        host_fuse = {}
        if "veracrypt-bsd" in artifacts:
            host_fuse["veracrypt-bsd"] = verify_bsd_host_fuse(artifacts["veracrypt-bsd"],
                json_file(artifacts["veracrypt-bsd"] / "bsd-veracrypt-source.json"))
        if "cryfs" in artifacts and system == "OpenBSD":
            host_fuse["cryfs"] = verify_bsd_host_fuse(artifacts["cryfs"],
                json_file(artifacts["cryfs"] / "cryfs.json"), "cryfs")
        if "cryptomator" in artifacts and system == "FreeBSD":
            host_fuse["cryptomator"] = verify_freebsd_cryptomator_host_fuse()
        host_libraries = {}
        for kind in ("veracrypt-create", "veracrypt-userspace"):
            if kind in artifacts:
                readelf = shutil.which("readelf") or shutil.which("llvm-readelf")
                host_libraries[kind] = verify_linux_host_libraries(artifacts[kind], kind,
                    json_file(artifacts[kind] / "private-libraries.json"), readelf)
        manifest = {"schema": 1, "source_commit": source.commit, "os": system, "architecture": platform.machine(),
                    "selected_backends": sorted(selected), "bundled_artifacts": sorted(artifacts),
                    "host_tools": requirements, "native_dependencies": dependencies, "host_fuse": host_fuse,
                    "host_libraries": host_libraries,
                    "userspace_filesystem": ({"bundled": False, "helper": "lurker-fs", "protocol": 5,
                        "contract": "private-crypto-external-filesystem"} if "veracrypt-userspace" in artifacts else None),
                    "desktop_authorization": authorization,
                    "desktop_runtime": desktop_display_requirements(system, args.desktop),
                    "host_tool_requirements": {backend: TOOLS.get(system, {}).get(backend, []) for backend in sorted(selected)},
                    "runtime_requirements": ["matching host kernel/filesystem and mount authorization"]
                        + (["Desktop requires a working native display session plus matching winit display/keyboard libraries, including xkbcommon; verify an actual window separately from ELF metadata"] if args.desktop else [])
                        + (["Desktop native operations require host pkexec or sudo and working administrator policy for the installed lurker-helper"] if authorization else [])
                        + ((["CryFS requires NetBSD base ReFUSE/puffs, /dev/putter access and native user-mount authorization"]
                            if system == "NetBSD" else ["CryFS requires administrator mounting with OpenBSD base FUSE2; the userspace library remains a host prerequisite"]
                            if system == "OpenBSD" else ["CryFS 1.x requires FUSE ABI 2 (libfuse.so.2 and "
                            + ("mount_fusefs)" if system == "FreeBSD" else "fusermount)")])
                           if "cryfs" in selected else [])
                        + (["gocryptfs requires FUSE; Linux accepts fusermount3 or fusermount, FreeBSD uses mount_fusefs"] if "gocryptfs" in selected else [])
                        + (["DragonFly gocryptfs requires native FUSE with /dev/fuse; mount/close use administrator authorization while encryption and file I/O run as the invoking account"] if system == "DragonFly" and "gocryptfs" in selected else [])
                        + (["FreeBSD login-user FUSE directory mounts require vfs.usermount=1"]
                           if system == "FreeBSD" and selected & {"gocryptfs", "cryfs", "cryptomator"} else [])
                        + ((["Cryptomator requires the separately installed native FUSE3 library, fusefs module and /dev/fuse access; Java is private"]
                            if system == "FreeBSD" else
                            ["Cryptomator requires the separately installed native libfuse2, fuse module and administrator-authorized mount/close; Java is private"]
                            if system == "DragonFly" else ["Cryptomator's qualified Linux adapter requires libfuse3 and fusermount3"])
                           if "cryptomator" in selected else [])
                        + (["VeraCrypt userspace requires host FUSE/fusermount3 and a separately installed protocol-5 lurker-fs filesystem driver"] if "veracrypt-userspace" in artifacts else [])
                        + (["VeraCrypt's creator requires the declared native host FUSE userspace ABI; FUSE libraries remain external prerequisites"]
                           if any(host_libraries.values()) else [])
                        + (["VeraCrypt requires the declared native host FUSE2 userspace library and kernel interface"] if "veracrypt-bsd" in artifacts else [])
                        + (["PEFS module must match the FreeBSD kernel"] if "pefs" in selected else [])
                        + (["LUKS1 requires the stock DragonFly dm_target_linear kernel module"] if system == "DragonFly" and "luks1" in selected else [])
                        + (["VeraCrypt requires the stock DragonFly dm_target_crypt kernel module"] if system == "DragonFly" and "veracrypt" in selected else []),
                    "self_contained": False, "native_operation_qualification": "not performed by staging",
                    "files": file_manifest(prefix)}
        (share / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
        # Keep the private temporary parent at 0700; only the installable tree
        # gets public modes, including generated metadata and nested runtimes.
        normalize_payload_modes(prefix)
        archive = prefix / "package.tar.gz"
        def archive_filter(info):
            info.uid = info.gid = 0
            info.uname = info.gname = ""
            if info.isdir():
                info.mode = 0o755
            return info
        with tarfile.open(archive, "w:gz", dereference=False) as tar:
            for child in sorted(prefix.iterdir()):
                if child != archive:
                    tar.add(child, arcname="lurker/" + child.name, filter=archive_filter)
        archive.chmod(0o644)
        archive_digest = digest(archive)
        (prefix / "package.sha256").write_text(archive_digest + "  package.tar.gz\n")
        (prefix / "package.sha256").chmod(0o644)
        # symlink(2) is atomic and fails for every existing destination type,
        # including an empty directory. Keep the completed backing tree on success.
        output.symlink_to(os.path.relpath(prefix, parent), target_is_directory=True)
        published = True
        print(json.dumps({"status": "staged", "prefix": str(output), "archive": str(output / "package.tar.gz"),
                          "archive_sha256": archive_digest, "source_commit": source.commit,
                          "selected_backends": sorted(selected)}))
    finally:
        if not published:
            shutil.rmtree(backing)
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("record", "stage"):
        cmd = sub.add_parser(name)
        cmd.add_argument("--source-root", type=Path, default=ROOT)
        cmd.add_argument("--source-commit", required=True)
        cmd.add_argument("--source-manifest", type=Path)
        cmd.add_argument("--output", type=Path, required=True)
        cmd.add_argument("--desktop", action="store_true")
    record_parser = sub.choices["record"]
    record_parser.add_argument("--kind", choices=["binaries", *ARTIFACTS], required=True)
    record_parser.add_argument("--directory", type=Path, required=True)
    record_parser.add_argument("--upstream-revision")
    record_parser.add_argument("--cargo-log", type=Path, help="Collect Rust dependency notices from this Cargo JSON build log")
    stage_parser = sub.choices["stage"]
    stage_parser.add_argument("--binaries", type=Path, required=True)
    stage_parser.add_argument("--binary-manifest", type=Path, required=True)
    stage_parser.add_argument("--select", action="append", default=[])
    stage_parser.add_argument("--backend", action="append", default=[])
    args = parser.parse_args()
    try:
        return record(args) if args.command == "record" else stage(args)
    except (ValueError, OSError, KeyError, tarfile.TarError, zipfile.BadZipFile, subprocess.SubprocessError) as error:
        print(json.dumps({"status": "blocked", "error": str(error)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
