#!/usr/bin/env python3
"""Bounded native upstream-provider controls; no mounts, secrets or local ports."""
import ctypes
import errno
import hashlib
import json
import mmap
import os
from pathlib import Path
import platform
import shutil
import subprocess
import urllib.parse


ROOT = Path(__file__).resolve().parents[1]
BASE = Path.home() / ".cache/lurker/native-fresh-20261127-dragonflybsd"
JAVA = Path("/usr/local/openjdk25/bin/java")
CONTROL = """import org.cryptomator.jfuse.api.Fuse;
import org.cryptomator.jfuse.api.FuseBuilder;
import java.util.ServiceLoader;
class UpstreamProviderControl {
  public static void main(String[] args) {
    var os = System.getProperty("os.name");
    System.out.println("native.os=" + os);
    if (!os.equalsIgnoreCase("DragonFlyBSD") && !os.equalsIgnoreCase("DragonFly"))
      throw new AssertionError("Unexpected native JVM platform");
    var providers = ServiceLoader.load(FuseBuilder.class).stream().toList();
    providers.forEach(p -> System.out.println("upstream.provider=" + p.type().getName()));
    if (providers.size() != 4) throw new AssertionError("Incomplete upstream platform inventory");
    try {
      Fuse.builder();
      throw new AssertionError("Upstream now supplies a supported provider; reassess the route");
    } catch (UnsupportedOperationException expected) {
      System.out.println("upstream.selection=" + expected);
    }
  }
}
"""


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if platform.system() != "DragonFly" or not os.getuid() or os.getuid() != os.geteuid():
        raise RuntimeError("Native DragonFly login user required")
    job = Path(os.environ["LURKER_TEST_JOB_DIR"])
    work = job / "directory-prerequisites"
    work.mkdir(mode=0o700)
    report = {"status": "incomplete", "source": os.environ["LURKER_TEST_SOURCE_COMMIT"],
              "uid": os.getuid(), "euid": os.geteuid(), "commands": [],
              "scope": "upstream prerequisite controls only; no mount or product qualification",
              "archived_implementation_executed": False}
    env = os.environ.copy()
    for key in ("JAVA_TOOL_OPTIONS", "JDK_JAVA_OPTIONS", "_JAVA_OPTIONS", "CLASSPATH",
                "LD_PRELOAD", "LD_LIBRARY_PATH"):
        env.pop(key, None)

    def run(argv, expected=0):
        result = subprocess.run(list(map(str, argv)), env=env, capture_output=True,
                                text=True, timeout=60)
        report["commands"].append({"argv": list(map(str, argv)), "exit": result.returncode,
                                   "stdout": result.stdout, "stderr": result.stderr})
        if result.returncode != expected:
            raise RuntimeError("Unexpected native control result: " + str(argv[0]))
        return result.stdout

    try:
        sdk = BASE / "base-source"
        report["kernel_source"] = run(["git", "-c", "safe.directory=" + str(sdk),
                                       "-C", sdk, "rev-parse", "HEAD"]).strip()
        if report["kernel_source"] != "e17b9176356e3afb3427d71c21108a8a849cd4d5":
            raise RuntimeError("Kernel source cohort changed; review before relying on source findings")
        report["boot"] = run(["/sbin/sysctl", "-n", "kern.boottime"]).strip()
        report["usermount"] = run(["/sbin/sysctl", "-n", "vfs.usermount"]).strip()
        mounts = run(["/sbin/mount", "-p"])
        report["mount_table_before"] = mounts
        report["native_source_inputs"] = {}
        paths = [sdk / name for name in (
            "sbin/mount_fuse/mount_fusefs.c", "sys/vfs/fuse/fuse_vfsops.c",
            "sys/kern/kern_caps.c", "sys/vm/vm_mmap.c")]
        paths += [BASE / "cryfs-native/source/src/cpp-utils/system/memory_nonwindows.cpp",
                  Path("/sbin/mount_fusefs"), Path("/boot/kernel/kernel")]
        for path in paths:
            report["native_source_inputs"][str(path)] = sha(path)
        run(["/sbin/mount_fusefs", "-h"], expected=1)

        # Exercise the same public mlock call used by the unchanged upstream
        # allocator. No substitute allocator, credential change or sysctl write.
        libc = ctypes.CDLL(None, use_errno=True)
        libc.mlock.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
        libc.mlock.restype = ctypes.c_int
        libc.munlock.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
        libc.munlock.restype = ctypes.c_int
        with mmap.mmap(-1, mmap.PAGESIZE) as memory:
            address = ctypes.addressof(ctypes.c_char.from_buffer(memory))
            result = libc.mlock(address, mmap.PAGESIZE)
            error = ctypes.get_errno() if result else 0
            report["caller_mlock"] = {"return": result, "errno": error,
                                      "bytes": mmap.PAGESIZE}
            if result == 0:
                libc.munlock(address, mmap.PAGESIZE)
            if (result, error) != (-1, errno.EPERM):
                raise RuntimeError("Memory-lock prerequisite changed; reassess CryFS")

        # Use every released platform module, rather than manufacturing a
        # negative result by supplying only the API jar. No platform spoofing.
        lock = json.loads((ROOT / "native/folder/cryptomator/dependencies.lock.json").read_text())
        modules = work / "mods"
        modules.mkdir()
        report["upstream_jars"] = {}
        for artifact in lock["artifacts"]:
            name = artifact["file"]
            if not name.startswith(("jfuse-", "slf4j-api-")):
                continue
            relative = urllib.parse.urlparse(artifact["binary"]).path.removeprefix("/maven2/")
            original = Path.home() / ".m2/repository" / relative
            if sha(original) != lock["sha256"][name]:
                raise RuntimeError("Upstream jar differs from dependency lock: " + name)
            shutil.copyfile(original, modules / name)
            report["upstream_jars"][name] = sha(original)
        control = work / "UpstreamProviderControl.java"
        control.write_text(CONTROL)
        report["java_control_sha256"] = sha(control)
        report["java_version"] = run([JAVA, "--version"])
        run([JAVA, "--module-path", modules, "--add-modules", "ALL-MODULE-PATH", control])
        report["mount_table_after"] = run(["/sbin/mount", "-p"])
        if mounts != report["mount_table_after"]:
            raise RuntimeError("Mount inventory changed during non-mounting controls")
        report["status"] = "passed-prerequisite-constraints-reproduced"
    finally:
        (work / "result.json").write_text(json.dumps(report, indent=2) + "\n")
        print(json.dumps({"status": report["status"], "result": str(work / "result.json")}))


if __name__ == "__main__":
    main()
