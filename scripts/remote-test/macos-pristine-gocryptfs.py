#!/usr/bin/env python3
"""Build the pinned gocryptfs and its original dependencies without source patches."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

assert sys.platform == "darwin" and os.getuid() == os.geteuid() == 501
job = Path(os.environ["LURKER_TEST_JOB_DIR"])
revision = "756cd453d7afe69fd2a00a7592fd2d9869a6f756"
module = "github.com/hanwen/go-fuse/v2@v2.12.1-0.20261018182834-2d50fff207d7"
original = Path.home() / ".cache/lurker/native/folder-build" / ("gocryptfs-" + revision)
root = Path(os.environ["LURKER_NATIVE_CACHE_DIR"]) / "pristine-gocryptfs" / job.name
root.mkdir(parents=True)
source = root / "source"
record = {"status": "building", "harness_source": os.environ["LURKER_TEST_SOURCE_COMMIT"],
          "upstream_revision": revision, "source_patches": [], "module_replacements": [],
          "root": str(root), "commands": []}


def sha(path):
    if path.is_symlink():
        return hashlib.sha256(os.fsencode(os.readlink(path))).hexdigest()
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def save():
    (job / "pristine-gocryptfs.json").write_text(json.dumps(record, indent=2) + "\n")


def run(argv, cwd=None, env=None, timeout=120):
    argv = list(map(str, argv))
    log = job / ("pristine-gocryptfs-" + str(len(record["commands"])) + ".log")
    with log.open("wb") as stream:
        value = subprocess.run(argv, cwd=cwd, env=env, stdout=stream,
                               stderr=subprocess.STDOUT, timeout=timeout)
    record["commands"].append({"argv": argv, "cwd": str(cwd) if cwd else None,
                               "exit": value.returncode, "log": str(log), "sha256": sha(log)})
    save()
    assert value.returncode == 0, str(log)
    return log.read_text()


def inventory():
    assert run(["/usr/bin/git", "rev-parse", "HEAD"], source).strip() == revision
    assert run(["/usr/bin/git", "diff", "--binary", "HEAD"], source) == ""
    paths = subprocess.check_output(["/usr/bin/git", "ls-files", "-z"], cwd=source).split(b"\0")
    return {os.fsdecode(name): sha(source / os.fsdecode(name)) for name in paths if name}


try:
    run(["/bin/cp", "-cR", original, source])
    record["tracked_source_before"] = inventory()
    go = "/opt/homebrew/bin/go"
    env = {**os.environ, "PATH": "/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin",
           "GOTOOLCHAIN": "local", "GOWORK": "off", "GOFLAGS": "", "GOPROXY": "off",
           "CGO_ENABLED": "0", "GOOS": "darwin", "GOARCH": "arm64", "GOMAXPROCS": "2"}
    record["build_environment"] = {name: env[name] for name in
        ["GOTOOLCHAIN", "GOWORK", "GOFLAGS", "GOPROXY", "CGO_ENABLED", "GOOS", "GOARCH", "GOMAXPROCS"]}
    run([go, "version"], env=env)
    modules = Path(run([go, "env", "GOMODCACHE"], env=env).strip())
    fuse = modules / module
    record["go_fuse_source_before"] = {str(p.relative_to(fuse)): sha(p)
        for p in sorted(fuse.rglob("*")) if p.is_file()}
    assert record["go_fuse_source_before"]
    record["upstream_darwin_mount_source"] = (fuse / "fuse/mount_darwin.go").read_text()
    run([go, "mod", "verify"], source, env)
    binary = root / "gocryptfs"
    run([go, "build", "-p", "2", "-mod=readonly", "-trimpath", "-o", binary, "."], source, env, 600)
    record["binary"] = str(binary)
    record["binary_sha256"] = sha(binary)
    record["binary_modules"] = run([go, "version", "-m", binary], env=env)
    assert "=>" not in record["binary_modules"]
    assert "github.com/hanwen/go-fuse/v2\tv2.12.1-0.20261018182834-2d50fff207d7" in record["binary_modules"]
    run([binary, "-version"], env=env)
    run(["/usr/bin/otool", "-L", binary])
    run([go, "mod", "verify"], source, env)
    record["tracked_source_after"] = inventory()
    record["go_fuse_source_after"] = {str(p.relative_to(fuse)): sha(p)
        for p in sorted(fuse.rglob("*")) if p.is_file()}
    assert record["tracked_source_before"] == record["tracked_source_after"]
    assert record["go_fuse_source_before"] == record["go_fuse_source_after"]
    record["status"] = "built-pristine-pinned-gocryptfs-original-dependencies"
except Exception as error:
    record.update(status="failed-retained", error=repr(error))
finally:
    save()
print(json.dumps({"status": record["status"], "receipt": str(job / "pristine-gocryptfs.json")}))
raise SystemExit(0 if record["status"].startswith("built-") else 1)
