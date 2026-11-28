#!/usr/bin/env python3
"""Build reviewed native Go bindings and adopted-FD adapter; no mount in this recipe."""
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import time


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if platform.system() != "DragonFly" or platform.machine() != "x86_64" or os.getuid() != os.geteuid() or os.getuid() == 0:
        raise RuntimeError("native unprivileged DragonFly build required")
    base = Path.home() / ".cache/lurker/native-fresh-20261127-dragonflybsd"
    pristine = Path("/var/lurker-native-fresh-20261127/lkl-work/build/gocryptfs-abi-002")
    original = base / "evidence/build/gocryptfs-abi-002"
    job = Path(os.environ["LURKER_TEST_JOB_DIR"])
    # The runner source lives in a ~1 GiB tmpfs. Put copies, compiler temporary
    # files and the linked executable on measured persistent cache storage.
    work = Path(os.environ["LURKER_NATIVE_CACHE_DIR"]) / ("native-go-" + job.name)
    work.mkdir(mode=0o700)
    result = {"source": os.environ["LURKER_TEST_SOURCE_COMMIT"], "uid": os.getuid(),
              "started": time.time(), "status": "running", "commands": [], "inputs": {},
              "scope": "native compatibility and upstream adopted-FD style; no custom broker/allocator/close protocol, live mount or product admission"}
    env = os.environ | {"GOTOOLCHAIN": "local", "GOTELEMETRY": "off", "GOENV": "off",
                        "GOPROXY": "off", "GOSUMDB": "off", "CGO_ENABLED": "0",
                        "GOMAXPROCS": "1", "GOCACHE": str(base / "go-native-cache/build"),
                        "GOMODCACHE": str(base / "go-native-cache/mod"), "TMPDIR": str(work)}
    go = "/usr/local/go126/bin/go"

    def run(argv, cwd=work, timeout=300, expected=0):
        name = "command-%02d.log" % len(result["commands"])
        record = {"argv": list(map(str, argv)), "cwd": str(cwd), "log": name}
        result["commands"].append(record)
        with (work / name).open("wb") as output:
            p = subprocess.run(record["argv"], cwd=cwd, env=env, stdout=output,
                               stderr=subprocess.STDOUT, timeout=timeout)
        record.update(exit=p.returncode, log_sha256=digest(work / name))
        if p.returncode != expected:
            raise RuntimeError(f"command failed ({p.returncode}): {work / name}")

    try:
        run(["/sbin/sysctl", "-n", "kern.boottime"])
        result["boot"] = (work / result["commands"][-1]["log"]).read_text().strip()
        result["kernel_sha256"] = digest(Path("/boot/kernel/kernel"))
        result["free_bytes"] = {str(p): shutil.disk_usage(p).free for p in [work, base, pristine]}
        if min(result["free_bytes"].values()) < 1024 ** 3:
            raise RuntimeError("less than 1 GiB free on build/cache/pristine storage")
        for component, manifest in [("engine", "engine-original-files.json"),
                                    ("go-fuse", "go-fuse-original-files.json")]:
            rows = json.loads((original / manifest).read_text())
            root = pristine / component
            expected = {r["path"] for r in rows}
            actual = {str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()}
            if actual != expected:
                raise RuntimeError("pristine inventory differs: " + component)
            for row in rows:
                path = root / row["path"]
                if path.is_symlink() or digest(path) != row["sha256"]:
                    raise RuntimeError("pristine bytes differ: " + str(path))
            result["inputs"][manifest] = digest(original / manifest)
            shutil.copytree(root, work / component)
        for component, patch in [("go-fuse", "go-fuse.patch"), ("engine", "gocryptfs.patch")]:
            patch = Path(__file__).with_name(patch).resolve()
            result["inputs"][patch.name] = digest(patch)
            run(["patch", "--batch", "--fuzz=0", "-p1", "-i", patch], work / component)
            changed = [line[6:] for line in patch.read_text().splitlines() if line.startswith("+++ b/")]
            run(["/usr/local/go126/bin/gofmt", "-w", *changed], work / component)
        mod = work / "engine.mod"
        mod.write_text((work / "engine/go.mod").read_text() +
                       "\nreplace github.com/hanwen/go-fuse/v2 => " + str(work / "go-fuse") + "\n")
        (work / "engine.sum").write_bytes((work / "engine/go.sum").read_bytes())
        run([go, "version"])
        run([go, "build", "-p", "1", "-mod=readonly", "-modfile=" + str(mod),
             "-tags=without_openssl", "-trimpath",
             "-ldflags=-X main.GitVersion=v2.7.0 -X main.BuildDate=2026-11-11",
             "-o", work / "gocryptfs", "."], work / "engine", 600)
        result["binary_sha256"] = digest(work / "gocryptfs")
        run([work / "gocryptfs", "-version"])
        probe = Path(__file__).with_name("abi-probe.c").resolve()
        run(["cc", "-Wall", "-Wextra", "-Werror", "-I" + str(base / "base-source/sys"),
             probe, "-o", work / "abi-probe"])
        run([work / "abi-probe"])
        abi = json.loads((work / result["commands"][-1]["log"]).read_text())
        if abi != json.loads((original / "native-abi.json").read_text()):
            raise RuntimeError("native ABI differs from frozen ABI002")
        run(["cc", "-Wall", "-Wextra", "-Werror", Path(__file__).with_name("time-control.c").resolve(),
             "-o", work / "time-control"])
        env["DF_TIME_CONTROL"] = str(work / "time-control")
        check = work / "engine/internal/dragonflycheck"
        check.mkdir()
        shutil.copyfile(Path(__file__).with_name("adapter_test.go"), check / "adapter_test.go")
        run([go, "test", "-p", "1", "-json", "-count=1", "-mod=readonly", "-modfile=" + str(mod),
             "-tags=without_openssl", "./internal/dragonflycheck"], work / "engine")
        counts = {"pass": 0, "fail": 0, "skip": 0}
        for line in (work / result["commands"][-1]["log"]).read_text().splitlines():
            event = json.loads(line)
            if event.get("Test") and event.get("Action") in counts:
                counts[event["Action"]] += 1
        result["native_test_counts"] = counts
        if counts != {"pass": 7, "fail": 0, "skip": 0}:
            raise RuntimeError("required native adapter tests did not all execute")
        native_source = Path(__file__).with_name("native.c").resolve()
        native = work / "lurker-dragonfly-native"
        result["inputs"]["native.c"] = digest(native_source)
        for header in ["/usr/include/vfs/fuse/fuse_mount.h", "/usr/include/sys/user.h"]:
            result["inputs"][header] = digest(Path(header))
        run(["cc", "-std=gnu11", "-O2", "-Wall", "-Wextra", "-Werror", native_source, "-o", native])
        run([native, "--version"])
        run([native, "mounts"])
        table = json.loads((work / result["commands"][-1]["log"]).read_text())
        if not any(row["target"] == "/" and row["filesystem"] == "hammer2" for row in table):
            raise RuntimeError("native cached mount snapshot omits the expected root")

        run([native, "process", str(os.getpid())])
        observed = json.loads((work / result["commands"][-1]["log"]).read_text())
        if observed["pid"] != os.getpid() or observed["uid"] != os.getuid() or observed["zombie"]:
            raise RuntimeError("native caller process observation differs")
        child = os.fork()
        if child == 0:
            os._exit(7)
        try:
            for _ in range(20):
                run([native, "process", str(child)])
                observed = json.loads((work / result["commands"][-1]["log"]).read_text())
                if observed.get("zombie"):
                    break
                time.sleep(0.01)
            if not observed.get("zombie") or observed["ppid"] != os.getpid():
                raise RuntimeError("unreaped native process was mistaken for absence")
        finally:
            reaped, status = os.waitpid(child, 0)
            if reaped != child or os.waitstatus_to_exitcode(status) != 7:
                raise RuntimeError("owned dummy child wait differs")
        run([native, "process", str(child)])
        if json.loads((work / result["commands"][-1]["log"]).read_text()) != {"absent": True}:
            raise RuntimeError("reaped native process still reported present")
        run([native, "mount", "3", "4", str(os.getuid()), "lurker-folder-negative"], expected=77)
        run([native, "unmount", "0000000000000000", "3", "target"], expected=77)
        result["native_helper_sha256"] = digest(native)
        result["native_helper_controls"] = {"caller": True, "unreaped_child": True,
            "reaped_child": True, "unprivileged_mutations_refused": True}
        result["status"] = "compiled-native-controls-passed-no-live-mount"
    except Exception as error:
        result.update(status="failed", error=str(error))
    finally:
        result["finished"] = time.time()
        temp = work / "result.json.tmp"
        temp.write_text(json.dumps(result, indent=2) + "\n")
        temp.replace(work / "result.json")
    print(json.dumps({"status": result["status"], "result": str(work / "result.json")}))
    return result["status"] == "failed"


if __name__ == "__main__":
    raise SystemExit(main())
