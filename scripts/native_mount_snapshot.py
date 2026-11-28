"""Read a bounded native FreeBSD identity snapshot; never infer safe release."""
import json
from pathlib import Path
import platform
import subprocess


def snapshot(executable, fd=None):
    if platform.system() != "FreeBSD":
        raise RuntimeError("The native FreeBSD snapshot requires a FreeBSD host")
    argv = [str(Path(executable).resolve(strict=True))]
    if fd is not None:
        argv += ["--fd", str(fd)]
    result = subprocess.run(argv, check=True, capture_output=True, timeout=10,
                            pass_fds=() if fd is None else (fd,))
    if len(result.stdout) > 4 * 1024 * 1024:
        raise RuntimeError("Native mount snapshot exceeded its output bound")
    value = json.loads(result.stdout)
    if value.get("schema") != 1 or not 0 < len(value["mounts"]) < 4096:
        raise RuntimeError("Invalid native mount snapshot")
    return value


def mount_record(value, path, exact=True):
    target = str(path)
    matches = [row for row in value["mounts"]
               if row["mountpoint"] == target or (not exact and
                   target.startswith(row["mountpoint"].rstrip("/") + "/"))]
    if matches:
        longest = max(len(row["mountpoint"]) for row in matches)
        matches = [row for row in matches if len(row["mountpoint"]) == longest]
    if len(matches) != 1:
        raise RuntimeError("Expected exactly one positive native FreeBSD mount identity")
    row = dict(matches[0])
    if (row["mount_id"] != ":".join(map(str, row["fsid"]))
            or len(row["fsid"]) != 2 or row["fsid"] == [0, 0]):
        raise RuntimeError("Invalid native FSID")
    row["filesystem"] = row["fstype"]
    row["options"] = row["superblock_options"] = ["ro" if row["readonly"] else "rw"]
    return row


def validate_held(value, record):
    held = value["held"]
    if held is None or any(held[key] != record[key] for key in
                           ("fsid", "source", "fstype", "mountpoint", "owner", "flags")):
        raise RuntimeError("Held descriptor belongs to a different native mount")
