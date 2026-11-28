"""Close affected filesystem acceptance through real Slint callbacks/installed helper."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import time

assert os.getuid() == os.geteuid() == 1300 and os.uname().nodename == "debian-core-01"
os.umask(0o077)
repo = Path(__file__).resolve().parents[3]
base = Path("/var/tmp/lurker-native-fresh-20261127-debian-storage/host-finish-20261128")
out = base / "desktop-storage-2"
out.mkdir(mode=0o700)
root = Path("/tmp/lurker-debian-host-finish-desktop-storage-2")
root.mkdir(mode=0o700)
sha = lambda p: hashlib.file_digest(open(p, "rb"), "sha256").hexdigest()
package = json.loads((base / "package-6b58e2cb2f0e/result.json").read_text())
inputs_path = Path(__file__).with_name("debian-frontend-inputs.json")
inputs = json.loads(inputs_path.read_text())
report = {"status": "running", "harness_commit": os.environ["LURKER_TEST_SOURCE_COMMIT"],
          "product_commit": inputs["product_commit"], "products": package["products"],
          "route": "real Slint callbacks/MinimalSoftwareWindow + installed helper; separate winit window receipt",
          "uid": os.getuid(), "euid": os.geteuid(), "storage_operations": True,
          "controller_sha256": sha(__file__), "inputs_sha256": sha(inputs_path),
          "kernel": os.uname().release, "boot_id": Path("/proc/sys/kernel/random/boot_id").read_text().strip(),
          "started": time.time(), "cases": []}


def save():
    temp = out / "result.tmp"
    temp.write_text(json.dumps(report, indent=2) + "\n")
    temp.replace(out / "result.json")


def trusted(path):
    for item in (path, *path.parents):
        st = item.lstat()
        assert st.st_uid == 0 and not item.is_symlink() and not st.st_mode & 0o022, item


try:
    assert package["status"] == "passed" and package["product_commit"] == inputs["product_commit"]
    for name, expected in inputs["files"].items():
        data = (repo / name).read_bytes()
        if name == "apps/lurker-desktop/src/main.rs":
            data = data.split(b"#[cfg(test)]\nmod tests {")[0]
        assert hashlib.sha256(data).hexdigest() == expected, name
    report["production_inputs_verified"] = len(inputs["files"])
    prefix = Path("/usr/lib/lurker/bin")
    for name, expected in package["products"].items():
        trusted(prefix / name)
        assert sha(prefix / name) == expected
    driver = Path("/usr/local/bin/fuse-ufs")
    trusted(driver)
    report["driver_sha256"] = sha(driver)
    assert report["driver_sha256"] == "0526e98913c851c8c8781f174f295e57dcdae082c8c1889dbd6c22337e6ec65c"
    build_log = Path(os.environ["LURKER_TEST_JOB_DIR"]) / "desktop-tests.log"
    artifacts = []
    for line in build_log.read_text().splitlines():
        if not line.startswith("{"):
            continue
        row = json.loads(line)
        if row.get("reason") == "compiler-artifact" and row["target"]["name"] == "lurker-desktop" and row["profile"]["test"]:
            artifacts.append(row["executable"])
    assert len(artifacts) == 1 and artifacts[0]
    binary = Path(artifacts[0])
    report.update(test_binary=str(binary), test_binary_sha256=sha(binary),
                  build_log=str(build_log), build_log_sha256=sha(build_log))
    default_log = out / "default-create.log"
    default_env = {k: v for k, v in os.environ.items() if not k.startswith(("LD_", "LURKER_"))}
    default_env.update(PATH="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
                       LURKER_DESKTOP_NATIVE_TEST="1", LURKER_DESKTOP_NATIVE_ROOT=str(root),
                       LURKER_DESKTOP_NATIVE_HELPER=str(prefix / "lurker-helper"),
                       LURKER_DESKTOP_NATIVE_FORMAT="luks", LURKER_DESKTOP_NATIVE_EXPECT_UID="1300")
    with default_log.open("xb") as stream:
        default = subprocess.run([str(binary), "tests::native_gui_callbacks_create_mount_reopen_and_unmount",
                                  "--exact", "--ignored", "--nocapture", "--test-threads=1"],
                                 env=default_env, stdin=subprocess.DEVNULL, stdout=stream,
                                 stderr=subprocess.STDOUT, timeout=420)
    report["default_create"] = {"exit_code": default.returncode, "log": str(default_log),
                                "log_sha256": sha(default_log)}
    save()
    assert default.returncode == 0 and "1 passed; 0 failed" in default_log.read_text()
    for fs in ("ntfs", "ufs2"):
        assert min(shutil.disk_usage(p).free for p in ("/", base)) >= 2 * 1024**3
        assert shutil.disk_usage(root).free >= 1024**3
        log = out / (fs + ".log")
        env = {k: v for k, v in os.environ.items() if not k.startswith(("LD_", "LURKER_"))}
        env.update(PATH="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
                   LURKER_DESKTOP_NATIVE_TEST="1", LURKER_DESKTOP_NATIVE_ROOT=str(root),
                   LURKER_DESKTOP_NATIVE_HELPER=str(prefix / "lurker-helper"),
                   LURKER_DESKTOP_NATIVE_FORMAT="luks", LURKER_DESKTOP_NATIVE_EXPECT_UID="1300",
                   LURKER_DESKTOP_NATIVE_FILESYSTEM=fs)
        command = [str(binary), "tests::native_gui_callbacks_create_mount_reopen_and_unmount",
                   "--exact", "--ignored", "--nocapture", "--test-threads=1"]
        with log.open("xb") as stream:
            result = subprocess.run(command, env=env, stdin=subprocess.DEVNULL,
                                    stdout=stream, stderr=subprocess.STDOUT, timeout=420)
        text = log.read_text()
        events = [json.loads(line.split("DESKTOP_STORAGE_EVENT ", 1)[1]) for line in text.splitlines()
                  if line.startswith("DESKTOP_STORAGE_EVENT ")]
        row = {"filesystem": fs, "backend": "luks", "source_kind": "file", "create_route": "installed helper fixture preparation", "argv": command,
               "exit_code": result.returncode, "log": str(log), "log_sha256": sha(log),
               "events": events, "status": "failed"}
        report["cases"].append(row)
        save()
        assert result.returncode == 0 and "1 passed; 0 failed" in text, fs
        assert [e["phase"] for e in events] == ["prepared_by_helper", "mounted", "payload_written", "closed",
                "mounted", "payload_appended", "closed", "mounted", "payload_verified", "closed", "fixture_removed"]
        assert all(e["uid"] == 1300 and e["filesystem"] == fs for e in events)
        assert not list(root.iterdir())
        row["status"] = "passed"
        save()
    root.rmdir()
    report.update(status="passed", fixture_root_removed=not root.exists(), normal_closes=6,
                  payload="1 MiB deterministic bytes, synced append and second file; byte equality after reopen")
except BaseException as error:
    report.update(status="failed", error=repr(error), retained_fixture_root=str(root))
    raise
finally:
    report["finished"] = time.time()
    save()
    print(json.dumps({"status": report["status"], "receipt": str(out / "result.json")}))
