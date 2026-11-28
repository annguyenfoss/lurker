#!/usr/bin/env python3
"""Bounded real released-library guardian pilot on a new regular-file image.

No encryption, devices, installation, reboot, forced teardown or kernel changes.
Failure preserves its exact service/worker/source for the owning controller.
"""
import argparse
import fcntl
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import plistlib
import secrets
import stat
import subprocess
import sys
import tempfile
import time


def sha(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("filesystem", choices=["xfs", "btrfs"])
    parser.add_argument("--driver-build", type=Path, required=True)
    parser.add_argument("--installed-driver", type=Path)
    parser.add_argument("--public-caller", action="store_true")
    parser.add_argument("--veracrypt", type=Path,
                        help="Qualify the actual pinned macFUSE decrypted-file provider instead of a raw file")
    parser.add_argument("--signal-before-unmount", action="store_true",
                        help="Real raw-file worker signal failure; retain the negative guardian/source")
    args = parser.parse_args()
    assert not (args.signal_before_unmount and args.veracrypt), "fault control has raw regular-file scope only"
    assert sys.platform == "darwin" and os.getuid() == os.geteuid() == 501
    os.umask(0o077)
    source_tree = Path(__file__).resolve().parents[2]
    root = Path(tempfile.mkdtemp(prefix="lgp-" + args.filesystem + "-", dir="/private/tmp"))
    image, point = root / "source.img", root / "mount"
    point.mkdir(mode=0o700)
    build = json.loads((args.driver_build / "build-manifest.json").read_text())
    driver = args.installed_driver or args.driver_build / "lklfuse-macfuse"
    assert sha(driver) == build["binary"]["sha256"]
    if args.installed_driver:
        for path in [driver.resolve(strict=True), *driver.resolve(strict=True).parents]:
            st = path.stat()
            assert st.st_uid == 0 and not st.st_mode & 0o022
    assert build["archive"]["sha256"] == "393adeda69a338c8085c68c5178337c27f67c6ba99d0f8db454be0b3827314cd"
    result = {"status": "running", "root": str(root), "image": str(image),
              "filesystem": args.filesystem, "source_commit": os.environ["LURKER_TEST_SOURCE_COMMIT"],
              "driver_sha256": sha(driver), "library_sha256": build["archive"]["sha256"],
              "controller_sha256": sha(__file__), "commands": [], "cycles": []}
    receipt = root / "result.json"

    def save():
        temp = receipt.with_suffix(".tmp")
        temp.write_text(json.dumps(result, indent=2) + "\n")
        temp.replace(receipt)

    def run(argv, expected=0, timeout=60, secret=None):
        argv = list(map(str, argv))
        completed = subprocess.run(argv, input=secret, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)
        # Protocol stdout is binary; retain the complete frame outside summaries.
        log = root / f"command-{len(result['commands'])}.stdout"
        log.write_bytes(completed.stdout)
        result["commands"].append({"argv": argv, "exit": completed.returncode,
                                   "stdout": str(log), "stdout_sha256": sha(log),
                                   "stderr": completed.stderr.decode(errors="replace")})
        save()
        if expected is not None and completed.returncode != expected:
            raise RuntimeError(f"{argv[0]} exit {completed.returncode}")
        return completed

    spec = importlib.util.spec_from_file_location("payload_harness", source_tree / "scripts/test-filesystem-cli.py")
    harness = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(harness)
    client = root / "client"
    service = None
    container, crypto_view = root / "encrypted.hc", None
    password = (secrets.token_urlsafe(36) + "\n").encode() if args.veracrypt else None

    def images():
        return plistlib.loads(run(["/usr/bin/hdiutil", "info", "-plist"]).stdout)["images"]

    def open_crypto():
        run([args.veracrypt, "-t", "--mount", "--filesystem=none", "--stdin", "--non-interactive",
             "--pim=0", "-k", "", "--protect-hidden=no", container], secret=password, timeout=90)
        listing = run([args.veracrypt, "-t", "--list", "--verbose", "--non-interactive", container]).stdout.decode()
        assert any(line.partition(":")[0].strip() == "Volume" and
                   line.partition(":")[2].strip() == str(container) for line in listing.splitlines())
        devices = [line.split(": ", 1)[1].strip() for line in listing.splitlines()
                   if line.startswith("Virtual Device: ")]
        assert len(devices) == 1
        matches = [entry for entry in images() if any(
            entity.get("dev-entry") == devices[0] for entity in entry.get("system-entities", []))]
        assert len(matches) == 1
        view = Path(matches[0]["image-path"]).resolve(strict=True)
        st = view.lstat()
        assert view.name == "volume.dmg" and stat.S_ISREG(st.st_mode)
        assert st.st_uid == 501 and st.st_nlink == 1 and not st.st_mode & 0o077
        assert st.st_size > 0 and st.st_size % 512 == 0
        run(["/usr/bin/hdiutil", "detach", devices[0]])
        assert not any(Path(entry["image-path"]) == view for entry in images())
        result.setdefault("crypto_opens", []).append({"view": str(view), "device": devices[0],
            "dev": st.st_dev, "ino": st.st_ino, "size": st.st_size, "uid": st.st_uid,
            "mode": oct(stat.S_IMODE(st.st_mode)), "native_attachment_detached": True})
        save()
        return view

    def close_crypto(view):
        # Refuse stale virtual-device reuse, as the product does. No other image
        # may occupy the engine's cached device at dismount time.
        old = result["crypto_opens"][-1]["device"]
        assert not any(entity.get("dev-entry") == old and Path(entry["image-path"]) != view
                       for entry in images() for entity in entry.get("system-entities", []))
        run([args.veracrypt, "-t", "--non-interactive", "--dismount", container])
        assert not view.exists()
    try:
        result["boot"] = run(["/usr/sbin/sysctl", "-n", "kern.boottime"]).stdout.decode()
        run(["/usr/bin/xcrun", "clang", "-std=c11", "-Wall", "-Wextra", "-Werror", "-O2",
             "-I", source_tree / "native/lkl", source_tree / "native/macos/tests/guardian-client-control.c",
             "-o", client])
        result["client_sha256"] = sha(client)
        tools = Path.home() / ".cache/lurker/host-finish-20261128/formatters"
        size = (512 if args.filesystem == "xfs" else 2048) * 1024**2
        if args.veracrypt:
            assert args.public_caller and args.installed_driver
            assert sha(args.veracrypt) == "e0646095fd9b45d1066b811f5962ddde217aac2c3d71ab635f2b325a49bfa6aa"
            result["veracrypt_sha256"] = sha(args.veracrypt)
            run([args.veracrypt, "-t", "--create", "--force", "--volume-type=normal", "--hash=SHA-512",
                 "--filesystem=none", "--random-source=/dev/urandom", "--pim=0", "--stdin",
                 "--non-interactive", "-k", "", "--encryption=AES", f"--size={size + 262144}", container],
                secret=password, timeout=180)
            crypto_view = open_crypto()
            size = crypto_view.stat().st_size
        if args.filesystem == "xfs":
            formatter = tools / "mkfs.xfs"
            assert sha(formatter) == "97029ffb6de7e8488b5fe187d909f0ef46d9707a26ab6f79968da01c87cf6552"
            run([formatter, "-b", "size=4096", "-s", "size=512", "-i", "size=512,sparse=0,nrext64=0",
                 "-m", "crc=1,finobt=1,rmapbt=0,reflink=0,inobtcount=0,bigtime=0,metadir=0",
                 "-n", "ftype=1", "-d", f"file=1,name={image},size={size}"])
        else:
            assert sha(tools / "mkntfs") == "d2517b3860a9bff04580abd90ed2f477f048d1f030db3af8d4c2d234c8a63a5c"
            assert sha(tools / "ntfs2btrfs") == "43488e5c8f10933bcd6c868f5a5cff78625a91c046768709df6aad41fe17a44a"
            with image.open("xb") as stream:
                stream.truncate(size)
            run([tools / "mkntfs", "-F", "-Q", "-s", "512", "-c", "4096", image])
            st = image.stat()
            run([tools / "ntfs2btrfs", f"--fresh-format={st.st_dev}:{st.st_ino}:{st.st_size}",
                 "--hash=crc32c", "--compress=none", image])
        image.chmod(0o600)
        if args.veracrypt:
            with image.open("rb") as source, crypto_view.open("r+b") as target:
                initial = os.fstat(target.fileno())
                assert initial.st_size == image.stat().st_size == size
                count = 0
                while block := source.read(4 * 1024**2):
                    assert target.write(block) == len(block)
                    count += len(block)
                target.flush()
                os.fsync(target.fileno())
                final = os.fstat(target.fileno())
                assert count == size and (initial.st_dev, initial.st_ino, initial.st_size) == (
                    final.st_dev, final.st_ino, final.st_size)
            # Only freshly formatted metadata was copied; this staging image
            # never receives payload, credentials or existing plaintext.
            image.unlink()
            image = crypto_view
        identity = image.stat()
        result["source_identity"] = {"device": identity.st_dev, "inode": identity.st_ino,
                                     "size": identity.st_size, "uid": identity.st_uid}
        for index in range(2):
            if args.veracrypt and index:
                image = open_crypto()
                identity = image.stat()
            directory = root / f"session{index}"
            directory.mkdir(mode=0o700)
            cycle = {"session": str(directory), "new_empty_root": index == 0, "replies": []}
            result["cycles"].append(cycle)
            argv = [str(driver), "--guardian-v2", str(image), str(point), args.filesystem, str(directory)]
            if index == 0:
                argv.append("--initialize-new-root")
            with (root / f"service{index}.log").open("wb") as output:
                service = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=output, stderr=output,
                                           start_new_session=True)
            cycle["service_pid"] = service.pid
            save()

            def rpc(action):
                argv = [driver, "--guardian-rpc-v2", directory, action] if args.public_caller else [client, directory, action]
                completed = run(argv, expected=None, timeout=8)
                if completed.returncode:
                    return None
                frame = completed.stdout
                assert len(frame) == 512 and frame[:4] == b"LFG2"
                integer = lambda offset, length: int.from_bytes(frame[offset:offset + length], "big")
                assert integer(176, 8) == identity.st_dev and integer(184, 8) == identity.st_ino
                assert integer(192, 8) == identity.st_size and integer(208, 4) == 1
                assert frame[248:280].hex() == result["driver_sha256"]
                row = {"action": action, "state": integer(12, 2), "error": integer(300, 4),
                       "wait_kind": integer(280, 4), "wait_value": integer(284, 4),
                       "native_id": [integer(216 + 8 * i, 8) for i in range(4)],
                       "worker_pid": integer(136, 8), "worker_birth": [integer(144, 8), integer(152, 8)]}
                cycle["replies"].append(row)
                save()
                return row

            deadline = time.monotonic() + 35
            while True:
                row = rpc("query")
                if row and row["error"]:
                    raise RuntimeError("live guardian retained startup error " + str(row["error"]))
                if row and row["state"] == 2:
                    break
                if service.poll() is not None or time.monotonic() >= deadline:
                    raise RuntimeError("real guardian startup incomplete; owned resources retained")
                time.sleep(0.15)
            assert os.path.ismount(point) and any(row["native_id"][:2])
            cycle["native_mount"] = run(["/sbin/mount"]).stdout.decode()
            cycle["root_metadata"] = {"uid": point.stat().st_uid, "mode": oct(stat.S_IMODE(point.stat().st_mode))}
            assert cycle["root_metadata"] == {"uid": 501, "mode": "0o700"}

            def workload():
                if index == 0:
                    with (point / "protected").open("xb") as stream:
                        stream.write(b"real guardian persistence canary\n")
                        stream.flush()
                        os.fsync(stream.fileno())
                    (point / "empty").mkdir()
                    os.rename(point / "empty", point / "renamed")
                    os.rmdir(point / "renamed")
                    fd = os.open(point, os.O_RDONLY | os.O_DIRECTORY)
                    try:
                        os.fsync(fd)
                    finally:
                        os.close(fd)
                assert (point / "protected").read_bytes() == b"real guardian persistence canary\n"
                assert not (point / "empty").exists() and not (point / "renamed").exists()
                return {"protected_sha256": sha(point / "protected"), "deleted_names_absent": True}

            cycle["workload"] = harness.bounded_payload_call(workload, 45)
            if args.signal_before_unmount:
                live = rpc("query")
                assert live and live["state"] == 2 and not live["error"]
                run([client, "signal-worker", live["worker_pid"], *live["worker_birth"]])
                cycle["signal"] = "SIGTERM after actual native PID/birth/UID revalidation"
            # A CLOSE request while the native mount is present cannot release
            # storage or report actual successful worker exit.
            busy = rpc("close")
            assert busy and busy["state"] != 6
            if not args.signal_before_unmount:
                assert not busy["error"]
            run(["/sbin/umount", point])
            if args.signal_before_unmount:
                deadline = time.monotonic() + 35
                while True:
                    failed = rpc("close")
                    if failed and failed["state"] == 5 and failed["error"] and failed["wait_kind"] == 1:
                        assert failed["wait_value"] == 1
                        break
                    assert time.monotonic() < deadline
                    time.sleep(0.15)
                for action in ["query", "close", "query"]:
                    sticky = rpc(action)
                    assert sticky and sticky["state"] == 5 and sticky["error"] == failed["error"]
                rejected = run([driver, "--guardian-rpc-v2", directory, "retire"], expected=None)
                assert rejected.returncode != 0 and service.poll() is None and not os.path.ismount(point)
                with image.open("r+b") as contender:
                    try:
                        fcntl.flock(contender, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    except BlockingIOError:
                        cycle["custody_exclusive_lock_retained"] = True
                    else:
                        raise RuntimeError("failed guardian lost exclusive provider custody")
                cycle["failed_owned_worker_wait"] = failed
                result["intentional_negative_guardian"] = {"session": str(directory), "pid": service.pid,
                    "owner": "macos-host-finish-20261128-root", "next_action": "preserve failed source/status/logs; any explicit recovery must revalidate boot/process birth and cannot be counted as normal completion"}
                result["status"] = "passed-native-signal-refusal-control-retained"
                break
            deadline = time.monotonic() + 35
            while True:
                closed = rpc("close")
                if closed and closed["error"]:
                    raise RuntimeError("live guardian retained drain error " + str(closed["error"]))
                if closed and closed["state"] == 6:
                    assert closed["wait_kind"] == 1 and closed["wait_value"] == 0
                    break
                if time.monotonic() >= deadline:
                    raise RuntimeError("live final storage completion unproven; retain custody")
                time.sleep(0.15)
            assert not os.path.ismount(point)
            # Actual worker/storage completion precedes outer-provider close.
            if args.veracrypt:
                close_crypto(image)
            retired = rpc("retire")
            assert retired and retired["state"] == 7
            cycle["service_wait"] = service.wait(timeout=10)
            assert cycle["service_wait"] == 0
            save()
        if not args.signal_before_unmount:
            result["status"] = "passed-native-veracrypt-provider-pilot" if args.veracrypt else "passed-native-regular-file-pilot"
    except Exception as error:
        result.update(status="failed-retained", error=repr(error))
    finally:
        result["mount_retained"] = os.path.ismount(point)
        result["service_exit_now"] = service.poll() if service else None
        save()
    print(json.dumps({"status": result["status"], "receipt": str(receipt)}))
    return 0 if result["status"].startswith("passed-native-") else 1


if __name__ == "__main__":
    sys.exit(main())
