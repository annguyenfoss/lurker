"""Reject ambiguous, replaced, readonly and underlay mount identities."""
import copy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import native_mount_snapshot as native


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.row = dict(mount_id="10:-42", fsid=[10, -42], owner=1300, flags=0,
                        mountpoint="/mount space", source="cipher", fstype="fusefs",
                        readonly=False)
        self.value = dict(schema=1, mounts=[self.row], held=copy.deepcopy(self.row))

    def test_exact_mount_rejects_underlay_and_duplicates(self):
        native.mount_record(self.value, Path("/mount space"))
        with self.assertRaisesRegex(RuntimeError, "exactly one"):
            native.mount_record(self.value, Path("/mount space/child"))
        self.value["mounts"].append(copy.deepcopy(self.row))
        with self.assertRaisesRegex(RuntimeError, "exactly one"):
            native.mount_record(self.value, Path("/mount space"))

    def test_backing_selects_longest_component_ancestor(self):
        self.value["mounts"].append(dict(self.row, mountpoint="/", source="base"))
        selected = native.mount_record(self.value, Path("/mount space/vault"), exact=False)
        self.assertEqual(selected["source"], "cipher")
        selected = native.mount_record(self.value, Path("/mount spacer/vault"), exact=False)
        self.assertEqual(selected["source"], "base")

    def test_held_identity_replacement_or_flag_change_rejected(self):
        record = native.mount_record(self.value, Path("/mount space"))
        native.validate_held(self.value, record)
        for key, replacement in (("fsid", [10, 43]), ("source", "other"),
                                 ("fstype", "zfs"), ("owner", 0),
                                 ("mountpoint", "/elsewhere"), ("flags", 1)):
            with self.subTest(key=key):
                changed = copy.deepcopy(self.value)
                changed["held"][key] = replacement
                with self.assertRaisesRegex(RuntimeError, "different native mount"):
                    native.validate_held(changed, record)

    def test_readonly_and_invalid_fsid(self):
        self.row["readonly"] = True
        self.assertEqual(native.mount_record(self.value, Path("/mount space"))["options"], ["ro"])
        self.row["mount_id"] = "incorrect"
        with self.assertRaisesRegex(RuntimeError, "FSID"):
            native.mount_record(self.value, Path("/mount space"))


if __name__ == "__main__":
    unittest.main()
