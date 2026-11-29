"""Conformance harness invariants; no real encryption, mount or device operation."""
import errno
import importlib.util
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("backend_conformance", ROOT / "scripts/test-backends.py")
harness = importlib.util.module_from_spec(spec)
spec.loader.exec_module(harness)


class HarnessTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="lurker-harness-unit-", dir="/tmp")
        self.root = Path(self.temp.name).resolve()
        self.binary = self.root / "fake-cli"
        self.binary.write_text("import sys\nsys.exit(0)\n")
        self.binary.chmod(0o700)

    def tearDown(self):
        self.temp.cleanup()

    def options(self, *extras):
        with mock.patch.object(harness.os, "geteuid", return_value=1000):
            return harness.parse_args(["--binary", str(self.binary), "--backend", "gocryptfs", "--root", str(self.root), *extras])

    def test_root_firefox_requires_a_login_identity_and_native_backend(self):
        args = ["--binary", str(self.binary), "--firefox", str(self.binary), "--backend", "luks"]
        account = mock.Mock(pw_uid=1300, pw_gid=1400)
        with mock.patch.object(harness.os, "geteuid", return_value=0), \
             mock.patch.object(harness.platform, "system", return_value="Linux"), \
             mock.patch.object(harness.pwd, "getpwuid", return_value=account) as lookup:
            for denied in ({}, {"SUDO_UID": "0"}, {"SUDO_UID": "+1300"}):
                with mock.patch.dict(os.environ, denied, clear=True), self.assertRaises(SystemExit):
                    harness.parse_args(args)
            with mock.patch.dict(os.environ, {"SUDO_UID": "1300"}, clear=True):
                self.assertIs(harness.parse_args(args).firefox_account, account)
                lookup.assert_called_once_with(1300)
                with self.assertRaises(SystemExit):
                    harness.parse_args([*args[:-1], "gocryptfs"])

    def test_native_folder_authorization_is_explicit_and_uses_only_trusted_programs(self):
        with mock.patch.object(harness.platform, "system", return_value="DragonFly"):
            plain = harness.Suite(self.options())
            self.assertEqual(plain.args("mount")[0], str(self.binary))
            with self.assertRaises(SystemExit):
                self.options("--native-folder-authorization")
            with mock.patch.object(harness, "administrator_executable", side_effect=lambda p: Path(p)) as trusted, \
                 mock.patch.object(harness.shutil, "which", return_value="/usr/local/bin/sudo"):
                suite = harness.Suite(self.options("--native-folder-authorization"))
            self.assertEqual(trusted.call_args_list, [mock.call(self.binary), mock.call("/usr/local/bin/sudo")])
        self.assertEqual(suite.args("create")[0], str(self.binary))
        for action in ["mount", "unmount", "session-close"]:
            self.assertEqual(suite.args(action)[:4], ["/usr/local/bin/sudo", "-n", "--", str(self.binary)])
        with mock.patch.object(harness.platform, "system", return_value="DragonFly"), \
             mock.patch.object(harness, "administrator_executable", side_effect=lambda p: Path(p)), \
             mock.patch.object(harness.shutil, "which", return_value="/usr/local/bin/sudo"):
            cryfs = harness.Suite(self.options("--backend", "cryfs", "--native-folder-authorization"))
            cryptomator = harness.Suite(self.options("--backend", "cryptomator", "--native-folder-authorization"))
        for action in ["create", "mount", "unmount", "session-close"]:
            self.assertEqual(cryfs.args(action)[:4], ["/usr/local/bin/sudo", "-n", "--", str(self.binary)])
        self.assertEqual(cryptomator.args("create")[0], str(self.binary))
        for action in ["mount", "unmount", "session-close"]:
            self.assertEqual(cryptomator.args(action)[:4], ["/usr/local/bin/sudo", "-n", "--", str(self.binary)])
        with self.assertRaisesRegex(ValueError, "administrator-owned"):
            harness.administrator_executable(self.binary)
        for system in ["Linux", "FreeBSD", "OpenBSD", "NetBSD", "Darwin"]:
            with mock.patch.object(harness.platform, "system", return_value=system), self.assertRaises(SystemExit):
                self.options("--native-folder-authorization")

    def test_backing_directory_targets_and_aliases_use_the_separate_plaintext_fixture(self):
        parent = self.root / "plaintext-parent"
        parent.mkdir()
        suite = harness.Suite(self.options("--mount-root", str(parent)))
        self.assertEqual(suite.source.parent, suite.root)
        self.assertNotEqual(suite.mount_root, suite.root)
        self.assertEqual(suite.mount_root.parent, parent)
        self.assertEqual(suite.mount_root.stat().st_mode & 0o777, 0o700)
        self.assertEqual(suite.mountpoint.parent, suite.mount_root)
        self.assertEqual(suite.other_mount.parent, suite.mount_root)
        suite.source.mkdir()
        with mock.patch.object(suite, "cli"), mock.patch.object(suite, "verify"), \
             mock.patch.object(harness.os.path, "ismount", return_value=False):
            suite.aliased_duplicate()
        self.assertTrue((suite.mount_root / "source alias").is_symlink())
        self.assertFalse((suite.root / "source alias").exists())
        self.assertEqual((suite.mount_root / "source alias").resolve(), suite.source)
        self.assertEqual(suite.result["mount_root"], str(suite.mount_root))
        with self.assertRaises(SystemExit):
            self.options("--mount-root", str(self.root / "missing-parent"))

    def test_reports_survive_enospc_on_the_separate_data_root(self):
        parent = self.root / "reports"
        parent.mkdir()
        suite = harness.Suite(self.options("--report-root", str(parent)))
        self.assertEqual(suite.report_root.parent, parent)
        self.assertEqual(suite.report_root.stat().st_mode & 0o777, 0o700)
        self.assertFalse(suite.report_root.is_relative_to(suite.root))
        original_open = os.open

        def data_full(path, *args, **kwargs):
            if Path(path).is_relative_to(suite.root):
                raise OSError(errno.ENOSPC, "owned data filesystem full")
            return original_open(path, *args, **kwargs)

        with mock.patch.object(harness.os, "open", side_effect=data_full):
            with self.assertRaises(OSError):
                suite.case("full-data-root", lambda: harness.private_text(suite.root / "data", "payload"))
            harness.private_text(suite.logs / "diagnostic.log", "report storage remains writable")
        result = json.loads((suite.report_root / "result.json").read_text())
        self.assertEqual(result["cases"][0]["status"], "failed")
        self.assertIn("owned data filesystem full", result["cases"][0]["diagnostic"])
        self.assertEqual(result["report_root"], str(suite.report_root))
        self.assertTrue((suite.report_root / "owner.json").is_file())
        self.assertFalse((suite.root / "result.json").exists())
        with self.assertRaises(SystemExit):
            self.options("--report-root", str(parent / "missing"))

    def test_reports_default_to_the_existing_suite_root(self):
        suite = harness.Suite(self.options())
        self.assertEqual(suite.report_root, suite.root)
        self.assertEqual(suite.logs.parent, suite.root)
        self.assertTrue((suite.root / "result.json").is_file())
        self.assertTrue((suite.root / "owner.json").is_file())

    def test_root_firefox_routes_native_bsd_backends_to_the_doas_user(self):
        args = ["--binary", str(self.binary), "--firefox", str(self.binary), "--backend"]
        account = mock.Mock(pw_uid=1300, pw_gid=1400)
        routes = {"FreeBSD": "geli", "OpenBSD": "softraid", "NetBSD": "cgd", "DragonFly": "luks1"}
        with mock.patch.object(harness.os, "geteuid", return_value=0), \
             mock.patch.object(harness.pwd, "getpwnam", return_value=account), \
             mock.patch.dict(os.environ, {"DOAS_USER": "fixture"}, clear=True):
            for system, native in routes.items():
                with self.subTest(system=system), mock.patch.object(harness.platform, "system", return_value=system):
                    self.assertIs(harness.parse_args([*args, native]).firefox_account, account)
                    with self.assertRaises(SystemExit):
                        harness.parse_args([*args, "luks"])

    def test_explicit_artifact_and_backend_are_mandatory(self):
        with self.assertRaises(SystemExit):
            harness.parse_args([])
        with self.assertRaises(SystemExit):
            harness.parse_args(["--binary", "/missing/cli", "--backend", "geli"])
        with self.assertRaises(SystemExit):
            self.options("--cipher", "aes")

    def test_private_reports_and_transcripts_need_no_followup_chmod(self):
        target = self.root / "report.json"
        self.binary.write_text("print('public diagnostic')\n")
        with mock.patch.object(harness.os, "chmod", side_effect=AssertionError("Unsupported backing chmod must not be needed")):
            harness.atomic_json(target, {"sequence": 1})
            with target.open("rb") as held:
                harness.atomic_json(target, {"sequence": 2})
                self.assertEqual(json.loads(held.read()), {"sequence": 1})
            log = self.root / "private.log"
            self.assertEqual(harness.terminal([sys.executable, str(self.binary)], None, 5, log)["exit_code"], 0)
        self.assertEqual(json.loads(target.read_text()), {"sequence": 2})
        for path in [target, log]:
            self.assertEqual(path.stat().st_mode & 0o777, 0o600)
        target.with_name("report.json.tmp").symlink_to(self.binary)
        with self.assertRaises(FileExistsError):
            harness.atomic_json(target, {"sequence": 3})
        self.assertEqual(json.loads(target.read_text()), {"sequence": 2})
        self.assertEqual(self.binary.read_text(), "print('public diagnostic')\n")

    def test_dragonfly_fat32_continues_lifecycle_after_skipping_application_io(self):
        args = ["--binary", str(self.binary), "--root", str(self.root), "--backend", "veracrypt",
                "--filesystem", "fat32", "--native-dismount"]
        with mock.patch.object(harness.os, "geteuid", return_value=0), \
             mock.patch.object(harness.platform, "system", return_value="DragonFly"):
            suite = harness.Suite(harness.parse_args(args))
        self.assertEqual(suite.create_args()[-2:], ["--filesystem", "fat32"])
        self.assertNotIn("--filesystem", suite.args("mount", suite.source, suite.mountpoint))
        operations = ("no_overwrite", "mount", "write_workload", "write_lifecycle_file",
                      "duplicate", "aliased_duplicate", "busy", "close", "incorrect", "verify",
                      "native_dismount", "verify_native_dismount", "native_inventory")
        with mock.patch.object(suite, "create"), \
             mock.patch.multiple(suite, **dict.fromkeys(operations, mock.DEFAULT)) as calls:
            calls["native_inventory"].return_value = []
            result = suite.run()
        self.assertEqual(result["status"], "passed")
        cases = {case["name"]: case["status"] for case in result["cases"]}
        self.assertEqual(cases["application-io"], "skipped")
        self.assertEqual(cases["native-dismount"], "passed")
        self.assertEqual(cases["persistence-after-native-dismount"], "passed")
        calls["write_workload"].assert_not_called()
        calls["write_lifecycle_file"].assert_called_once_with()

    def test_full_storage_requires_a_bounded_file_container(self):
        with self.assertRaises(SystemExit):
            self.options("--full-storage")
        args = ["--binary", str(self.binary), "--backend", "luks", "--full-storage"]
        with mock.patch.object(harness.os, "geteuid", return_value=0), \
             mock.patch.object(harness.platform, "system", return_value="Linux"):
            for size in ("nan", "2", "0", "-0.125"):
                with self.subTest(size=size), self.assertRaises(SystemExit):
                    harness.parse_args([*args, "--size-gb", size])
            self.assertTrue(harness.parse_args([*args, "--size-gb", "0.125"]).full_storage)

    def test_full_storage_never_fills_the_fixture_parent_filesystem(self):
        suite = harness.Suite(self.options())
        with mock.patch.object(harness.os.path, "ismount", return_value=True), \
             mock.patch.object(harness, "space_bytes", return_value={"total": harness.MIB}), \
             mock.patch.object(harness, "fill_to_enospc") as fill:
            with self.assertRaisesRegex(AssertionError, "separate, bounded owned mount"):
                suite.exhaust_storage()
        fill.assert_not_called()
        self.assertEqual(list(suite.mountpoint.iterdir()), [])

    def test_allocates_private_child_and_never_reuses_supplied_parent(self):
        sentinel = self.root / "user-data"
        sentinel.write_text("preserve")
        suite = harness.Suite(self.options())
        self.assertEqual(suite.root.parent, self.root)
        self.assertNotEqual(suite.root, self.root)
        self.assertEqual(suite.root.stat().st_mode & 0o777, 0o700)
        self.assertFalse(suite.source.exists())
        self.assertEqual(sentinel.read_text(), "preserve")
        record = json.loads((suite.root / "result.json").read_text())
        self.assertNotIn(suite.password, json.dumps(record))
        self.assertEqual(record["binary_sha256"], harness.file_hash(self.binary))

    def test_failed_stage_stops_and_retains_evidence(self):
        suite = harness.Suite(self.options())
        with mock.patch.object(suite, "create", side_effect=RuntimeError("backend unavailable")), mock.patch.object(suite, "mount") as mount:
            result = suite.run()
        self.assertEqual(result["status"], "failed")
        self.assertEqual(result["counts"], {"passed": 0, "failed": 1, "skipped": 0})
        self.assertTrue(result["retained"])
        mount.assert_not_called()
        self.assertTrue((suite.root / "result.json").exists())

    def test_application_io_records_independent_failures(self):
        suite = harness.Suite(self.options())
        invalid = OSError(errno.EINVAL, "Invalid argument")
        lock_error = harness.sqlite3.OperationalError("disk I/O error")
        lock_error.sqlite_errorname = "SQLITE_IOERR_LOCK"
        with mock.patch.object(suite, "write_profile_file", side_effect=invalid), \
             mock.patch.object(suite, "sync_dir", side_effect=invalid) as sync, \
             mock.patch.object(suite, "write_sqlite_workload", side_effect=lock_error):
            with self.assertRaisesRegex(AssertionError, "utf8-file-fsync.*sqlite-full-wal"):
                suite.case("application-io", suite.write_workload)
        self.assertEqual((suite.mountpoint / "atomic.data").read_bytes(), b"initial")
        self.assertEqual(sync.call_args_list, [mock.call(suite.mountpoint)] * 2)
        case = json.loads((suite.root / "result.json").read_text())["cases"][-1]
        self.assertEqual(case["status"], "failed")
        checks = {check["name"]: check for check in case["io_checks"]}
        self.assertEqual(checks["atomic-rename-and-truncate"]["status"], "passed")
        self.assertEqual(checks["utf8-file-fsync"]["errno"], errno.EINVAL)
        self.assertEqual(checks["rename-directory-fsync"]["errno"], errno.EINVAL)
        self.assertEqual(checks["application-directory-fsync"]["errno"], errno.EINVAL)
        self.assertEqual(checks["sqlite-full-wal"]["sqlite_error"], "SQLITE_IOERR_LOCK")

    def test_successful_cli_without_mount_is_not_a_pass(self):
        suite = harness.Suite(self.options())
        suite.result["cases"].append({"name": "unlock", "status": "running"})
        with mock.patch.object(suite, "cli"), mock.patch.object(harness.os.path, "ismount", return_value=False):
            with self.assertRaisesRegex(AssertionError, "without a mount"):
                suite.mount()

    def test_rejected_create_must_preserve_inode_and_cgd_metadata(self):
        suite = harness.Suite(self.options())
        suite.source.write_bytes(b"existing-image")
        params = suite.source.with_name(suite.source.name + ".cgdparams")
        params.write_bytes(b"necessary-recovery-metadata")
        before = harness.snapshot(suite.source)
        params.write_bytes(b"changed")
        self.assertNotEqual(before, harness.snapshot(suite.source))
        def replacement(*_args, **_kwargs):
            suite.source.unlink()
            suite.source.write_bytes(b"changed")
        with mock.patch.object(suite, "cli", side_effect=replacement):
            with self.assertRaisesRegex(AssertionError, "modified"):
                suite.no_overwrite()

    def test_native_prompt_is_answered_without_echo_or_logged_secret(self):
        self.binary.write_text("""import getpass
import sys

a = getpass.getpass('Enter passphrase for /tmp/my vault:disk: ')
b = getpass.getpass('Confirm passphrase: ')
sys.exit(0 if a == b and a.startswith('  ') and a.endswith('  ') else 1)
""")
        secret = "  密碼 secret  "
        log = self.root / "terminal.log"
        result = harness.terminal([sys.executable, str(self.binary)], secret, 5, log)
        self.assertEqual(result["exit_code"], 0)
        self.assertEqual(result["prompts"], 2)
        self.assertNotIn(secret, log.read_text())

    def test_diagnostic_with_password_in_a_path_is_not_a_prompt(self):
        diagnostic = "Error: mount /tmp/veracrypt-aes-password/mount: fixture unavailable"
        self.binary.write_text(f"import sys\nprint({diagnostic!r})\nsys.exit(1)\n")
        log = self.root / "password-in-path.log"
        result = harness.terminal([sys.executable, str(self.binary)], None, 5, log)
        self.assertEqual(result["exit_code"], 1)
        self.assertEqual(result["prompts"], 0)
        self.assertIn(diagnostic, log.read_text())

    def test_exec_failure_stays_in_the_child_process(self):
        log = self.root / "exec-failure.log"
        result = harness.terminal([str(self.binary)], None, 5, log)
        self.assertEqual(result["exit_code"], 127)
        self.assertFalse(result["timed_out"])
        self.assertIn("Cannot execute CLI", log.read_text())

    def test_prompt_before_delayed_noecho_and_flush_preserves_both_inputs(self):
        self.binary.write_text("""import sys, termios, time
fd = sys.stdin.fileno()
original = termios.tcgetattr(fd)
answers = []
for prompt in ['Passphrase: ', 'Verify passphrase: ']:
    termios.tcsetattr(fd, termios.TCSANOW, original)
    sys.stdout.write(prompt)
    sys.stdout.flush()
    time.sleep(0.08)
    hidden = termios.tcgetattr(fd)
    hidden[3] &= ~termios.ECHO
    termios.tcsetattr(fd, termios.TCSAFLUSH, hidden)
    answers.append(sys.stdin.readline().rstrip('\\n'))
termios.tcsetattr(fd, termios.TCSANOW, original)
sys.exit(0 if answers == ['  密碼 delayed secret  '] * 2 else 1)
""")
        secret = "  密碼 delayed secret  "
        log = self.root / "delayed-echo.log"
        result = harness.terminal([sys.executable, str(self.binary)], secret, 3, log)
        self.assertEqual(result["exit_code"], 0)
        self.assertEqual(result["prompts"], 2)
        self.assertFalse(result["timed_out"])
        self.assertNotIn(secret, log.read_text())

    def test_prompt_that_never_disables_echo_fails_without_sending_secret(self):
        self.binary.write_text("import sys, time\nsys.stdout.write('Password: '); sys.stdout.flush()\ntime.sleep(10)\n")
        log = self.root / "never-noecho.log"
        with mock.patch.object(harness, "ECHO_WAIT_TIMEOUT", 0.1):
            with self.assertRaisesRegex(RuntimeError, "never disabled terminal echo"):
                harness.terminal([sys.executable, str(self.binary)], "must-not-be-sent", 2, log)
        self.assertNotIn("must-not-be-sent", log.read_text())

    def test_echoed_credential_fails_and_is_redacted(self):
        self.binary.write_text("import getpass\nprint(getpass.getpass('Password: '))\n")
        secret = "must-never-be-logged"
        log = self.root / "echo.log"
        with self.assertRaisesRegex(RuntimeError, "exposed a credential"):
            harness.terminal([sys.executable, str(self.binary)], secret, 5, log)
        self.assertNotIn(secret, log.read_text())
        self.assertIn("[REDACTED]", log.read_text())

    def test_unexpected_sudo_prompt_never_receives_vault_secret(self):
        self.binary.write_text("import getpass\ngetpass.getpass('[sudo] password for user: ')\n")
        log = self.root / "sudo.log"
        with self.assertRaisesRegex(RuntimeError, "Unexpected authorization"):
            harness.terminal([sys.executable, str(self.binary)], "vault-secret", 5, log)
        self.assertNotIn("vault-secret", log.read_text())

    def test_timeout_is_recorded_and_only_owned_child_is_stopped(self):
        self.binary.write_text("import time\ntime.sleep(10)\n")
        log = self.root / "timeout.log"
        result = harness.terminal([sys.executable, str(self.binary)], None, 0.1, log)
        self.assertTrue(result["timed_out"])
        self.assertNotEqual(result["exit_code"], 0)

    def test_alias_duplicate_preserves_cgd_parameters_and_checks_real_mount(self):
        suite = harness.Suite(self.options())
        suite.source.write_bytes(b"vault")
        params = suite.source.with_name(suite.source.name + ".cgdparams")
        params.write_bytes(b"required parameters")
        with mock.patch.object(suite, "cli") as cli, \
             mock.patch.object(suite, "verify"), \
             mock.patch.object(harness.os.path, "ismount", return_value=False):
            suite.aliased_duplicate()
        alias = suite.root / "source alias"
        self.assertEqual(alias.stat().st_ino, suite.source.stat().st_ino)
        self.assertEqual(alias.with_name(alias.name + ".cgdparams").stat().st_ino, params.stat().st_ino)
        self.assertIn(str(alias), cli.call_args.args[0])
        self.assertFalse(cli.call_args.kwargs["expected"])

    def test_alias_duplicate_never_treats_attached_storage_as_a_pass(self):
        suite = harness.Suite(self.options())
        suite.source.mkdir()
        with mock.patch.object(suite, "cli"), \
             mock.patch.object(harness.os.path, "ismount", return_value=True):
            with self.assertRaisesRegex(AssertionError, "bypassed duplicate"):
                suite.aliased_duplicate()

    def test_auto_mode_keeps_create_explicit_and_routes_mounts_through_auto(self):
        suite = harness.Suite(self.options("--auto-detect"))
        create = suite.create_args()
        self.assertEqual(create[create.index("--type") + 1], "gocryptfs")
        for action in ["mount", "unmount"]:
            args = suite.args(action, "/owned/path")
            self.assertEqual(args[args.index("--type") + 1], "auto")
        self.assertEqual(suite.result["detection_mode"], "auto")

    def test_default_mode_still_requests_the_selected_format_explicitly(self):
        suite = harness.Suite(self.options())
        for action in ["create", "mount", "unmount"]:
            args = suite.args(action, "/owned/path")
            self.assertEqual(args[args.index("--type") + 1], "gocryptfs")
        self.assertEqual(suite.result["detection_mode"], "explicit")

    def test_profile_verification_closes_sqlite_before_unmount(self):
        suite = harness.Suite(self.options())
        (suite.mountpoint / "profile 密碼.bin").write_bytes(suite.payload)
        (suite.mountpoint / "atomic.data").write_bytes(b"initial")
        connection = mock.Mock()
        connection.execute.return_value.fetchone.side_effect = [("ok",), (suite.payload,)]
        with mock.patch.object(harness.sqlite3, "connect", return_value=connection):
            suite.verify()
        connection.close.assert_called_once_with()

    def test_failed_profile_verification_also_closes_sqlite(self):
        suite = harness.Suite(self.options())
        (suite.mountpoint / "profile 密碼.bin").write_bytes(suite.payload)
        connection = mock.Mock()
        connection.execute.return_value.fetchone.return_value = ("corrupt",)
        with mock.patch.object(harness.sqlite3, "connect", return_value=connection):
            with self.assertRaisesRegex(AssertionError, "integrity"):
                suite.verify()
        connection.close.assert_called_once_with()

    def test_explicit_skip_is_retained_and_not_counted_as_passed(self):
        suite = harness.Suite(self.options())
        suite.case("native-dismount", skip="native API is unavailable")
        case = suite.result["cases"][-1]
        self.assertEqual(case["status"], "skipped")
        self.assertIn("native API", case["reason"])


if __name__ == "__main__":
    unittest.main()
