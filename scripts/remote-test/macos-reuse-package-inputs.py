#!/usr/bin/env python3
"""Restore independently verified native package inputs without blanket rebuilds.

VeraCrypt reuses its pinned source/object/wx cache through the normal builder;
gocryptfs reuses the pinned Go cache because its raw FSKit staging was lost.
Corrected CryFS is copied after manifest checks. Cryptomator is reused only when
its reviewed source pins match; otherwise its wrapper/runtime are refreshed.
"""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

assert sys.platform == "darwin" and os.getuid() == os.geteuid() == 501
tree = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(tree / "scripts"))
from macos_backend import (sha256, verify_cryptomator_manifest, verify_folder_manifest,
                           verify_veracrypt_manifest)

target = Path(os.environ["CARGO_TARGET_DIR"]) / "release"
job = Path(os.environ["LURKER_TEST_JOB_DIR"])
record = {"source_commit": os.environ["LURKER_TEST_SOURCE_COMMIT"], "commands": [], "inputs": {}}


def save():
    (job / "package-inputs.json").write_text(json.dumps(record, indent=2) + "\n")


def run(argv, env=None):
    argv = list(map(str, argv))
    record["commands"].append(argv)
    save()
    subprocess.run(argv, check=True, timeout=1800, env=env)


vc = target / "macos-backends"
if not vc.exists():
    run([sys.executable, tree / "scripts/build-macos-backends.py", "--fuse-runtime", "macfuse",
         "--cache-dir", Path.home() / ".cache/lurker/macos-backends-1.26.31", "--jobs", "2", "--offline",
         "--output-dir", vc])
verify_veracrypt_manifest(vc, json.loads((vc / "provenance.json").read_text()), tree)
folders = target / "backends"
if not (folders / "gocryptfs.json").exists():
    run([sys.executable, tree / "scripts/build-folder-backends.py", "gocryptfs",
         "--cache", Path.home() / ".cache/lurker/native/folder-build", "--jobs", "2",
         "--output", folders])
verify_folder_manifest(folders, "gocryptfs", json.loads((folders / "gocryptfs.json").read_text()), tree, "arm64")
fixed = Path.home() / ".cache/lurker/remote-test/native/6c3a9abb281b7cc395d4/fixed-backends"
verify_folder_manifest(fixed, "cryfs", json.loads((fixed / "cryfs.json").read_text()), tree, "arm64")
for relative in ["cryfs", "cryfs.json", "cryfs-libs", "licenses/cryfs"]:
    source, destination = fixed / relative, folders / relative
    if destination.exists():
        if source.is_file():
            assert sha256(source) == sha256(destination)
        continue  # Full digest-bound inventory is checked below.
    destination.parent.mkdir(parents=True, exist_ok=True)
    if source.is_dir():
        shutil.copytree(source, destination, symlinks=True)
    else:
        shutil.copy2(source, destination)
crypto = Path.home() / ".cache/lurker/release-cargo/release/backends/cryptomator"
manifest = json.loads((crypto / "manifest.json").read_text())
if not (folders / "cryptomator").exists():
    try:
        verify_cryptomator_manifest(crypto, manifest, tree, "arm64")
    except RuntimeError as error:
        # The historical image predates the reviewed jdk.net/managed-source
        # changes already in the handoff. Never relabel that jar as current.
        record["cryptomator_refresh_reason"] = str(error)
        # Homebrew's existing JDK need not be registered with java_home.
        java_home = next((path for path in [
            Path("/opt/homebrew/opt/openjdk/libexec/openjdk.jdk/Contents/Home"),
            Path("/usr/local/opt/openjdk/libexec/openjdk.jdk/Contents/Home"),
        ] if (path / "bin/javac").is_file()), None)
        if java_home is None:
            java_home = Path(subprocess.check_output(["/usr/libexec/java_home"], text=True).strip())
        test_temp = Path(tempfile.mkdtemp(prefix="j-", dir="/private/tmp"))
        # Darwin's ordinary sockaddr_un bound also applies to the managed
        # control's unit fixtures. Shorten their JDK temp root, not the protocol.
        record["cryptomator_test_temp"] = str(test_temp)
        # Pass properties explicitly to Maven/Surefire. JAVA_TOOL_OPTIONS adds
        # a banner to every child JVM and would corrupt the retained-child
        # test's deliberate first-line handshake.
        maven = shutil.which("mvn")
        assert maven
        wrapper = job / "mvn-short-native-fixtures"
        flags = ["-Djava.io.tmpdir=" + str(test_temp), "-DargLine=-Djava.io.tmpdir=" + str(test_temp)]
        wrapper.write_text("#!" + sys.executable + "\nimport os, sys\nos.execv(" + repr(maven)
                           + ", [" + repr(maven) + ", *" + repr(flags) + ", *sys.argv[1:]])\n")
        wrapper.chmod(0o700)
        record["cryptomator_test_maven_flags"] = flags
        env = {key: value for key, value in os.environ.items()
               if key not in {"JAVA_TOOL_OPTIONS", "_JAVA_OPTIONS", "JDK_JAVA_OPTIONS"}}
        run([sys.executable, tree / "scripts/build-cryptomator.py", "--java-home", java_home,
             "--maven", wrapper, "--output", folders / "cryptomator", "--test"], env=env)
        manifest = json.loads((folders / "cryptomator/manifest.json").read_text())
    else:
        shutil.copytree(crypto, folders / "cryptomator", symlinks=True)
else:
    manifest = json.loads((folders / "cryptomator/manifest.json").read_text())
verify_cryptomator_manifest(folders / "cryptomator", manifest, tree, "arm64")
verify_folder_manifest(folders, "cryfs", json.loads((folders / "cryfs.json").read_text()), tree, "arm64")
for name, path in {"veracrypt": vc / "lurker-veracrypt", "gocryptfs": folders / "gocryptfs",
                   "cryfs": folders / "cryfs", "cryptomator_manifest": folders / "cryptomator/manifest.json"}.items():
    record["inputs"][name] = {"path": str(path), "sha256": sha256(path)}
record["status"] = "verified-native-package-inputs-restored"
save()
print(json.dumps(record["inputs"]))
