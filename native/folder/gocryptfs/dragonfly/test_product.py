"""Qualification input checks; no encryption, privileged execution or mounts."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import product


class InstalledProductTests(unittest.TestCase):
    def test_both_layouts_verify_payload_and_refuse_changed_binaries(self):
        for installed in [False, True]:
            with self.subTest(installed=installed), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                hashes = {}
                for name in ['bin/lurker', 'bin/lurker-helper', 'libexec/lurker/backends/gocryptfs',
                             'libexec/lurker/backends/lurker-dragonfly-native']:
                    p = root / name
                    p.parent.mkdir(parents=True, exist_ok=True)
                    p.write_bytes(name.encode())
                    hashes[name] = hashlib.sha256(p.read_bytes()).hexdigest()
                if installed:
                    record = root / 'share/lurker/manifest.json'
                    value = {'source_commit': 'a' * 40,
                             'files': {name: {'sha256': h} for name, h in hashes.items()}}
                else:
                    record = root / 'manifest.json'
                    value = {'source': 'a' * 40, 'sha256': hashes}
                record.parent.mkdir(parents=True, exist_ok=True)
                record.write_text(json.dumps(value))
                with patch.object(product, 'controlled') as trusted:
                    observed = product.read_product(root)
                    self.assertEqual(observed['source'], 'a' * 40)
                    self.assertEqual(observed['sha256'], hashes)
                    self.assertEqual(trusted.call_args_list[0].args, (record,))
                    (root / 'bin/lurker-helper').write_bytes(b'changed')
                    with self.assertRaisesRegex(RuntimeError, 'Installed product differs'):
                        product.read_product(root)


if __name__ == '__main__':
    unittest.main()
