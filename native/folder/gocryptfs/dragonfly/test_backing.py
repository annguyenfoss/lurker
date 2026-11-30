"""Capacity guard regression from the measured native UFS1/FUSE mismatch."""
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from backing import backing_capacity


class BackingCapacityTests(unittest.TestCase):
    def test_native_units_and_historical_doubled_capacity(self):
        source = SimpleNamespace(f_blocks=192517, f_frsize=2048)
        for blocks, expected in [(96258, True), (192517, False), (96257, False)]:
            with self.subTest(blocks=blocks):
                target = SimpleNamespace(f_blocks=blocks, f_frsize=4096, f_bsize=4096)
                with patch('backing.os.statvfs', side_effect=[source, target]), \
                     patch('backing.os.sysconf', return_value=4096):
                    evidence, valid = backing_capacity('source', 'mount')
                self.assertEqual(valid, expected)
                self.assertEqual(evidence['source_bytes'], 394274816)
                if blocks == 192517:
                    self.assertEqual(evidence['mount_bytes'], 788549632)


if __name__ == '__main__':
    unittest.main()
