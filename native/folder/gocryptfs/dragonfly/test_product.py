"""Qualification input checks; no encryption, privileged execution or mounts."""
import hashlib
import itertools
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import product


class InstalledProductTests(unittest.TestCase):
    def test_both_layouts_verify_payload_and_refuse_changed_binaries(self):
        for installed, backend in itertools.product([False, True], ['gocryptfs', 'cryfs', 'cryptomator']):
            with self.subTest(installed=installed, backend=backend), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                hashes = {}
                engine = {'gocryptfs': 'gocryptfs', 'cryfs': 'cryfs', 'cryptomator': 'cryptomator/lurker-cryptomator'}[backend]
                for name in ['bin/lurker', 'bin/lurker-helper', 'libexec/lurker/backends/' + engine,
                             'libexec/lurker/backends/lurker-dragonfly-native']:
                    p = root / name
                    p.parent.mkdir(parents=True, exist_ok=True)
                    p.write_bytes(name.encode())
                    hashes[name] = hashlib.sha256(p.read_bytes()).hexdigest()
                links = {}
                if backend == 'cryptomator':
                    legal = 'libexec/lurker/backends/cryptomator/runtime/legal/'
                    original = root / (legal + 'java.base/LICENSE')
                    original.parent.mkdir(parents=True)
                    original.write_bytes(b'legal notice')
                    hashes[str(original.relative_to(root))] = hashlib.sha256(original.read_bytes()).hexdigest()
                    link = root / (legal + 'java.compiler/LICENSE')
                    link.parent.mkdir()
                    link.symlink_to('../java.base/LICENSE')
                    links[str(link.relative_to(root))] = '../java.base/LICENSE'
                if installed:
                    record = root / 'share/lurker/manifest.json'
                    value = {'source_commit': 'a' * 40,
                             'files': {**{name: {'sha256': h} for name, h in hashes.items()},
                                       **{name: {'symlink': target} for name, target in links.items()}}}
                else:
                    record = root / 'manifest.json'
                    value = {'source': 'a' * 40, 'sha256': hashes, 'symlinks': links}
                record.parent.mkdir(parents=True, exist_ok=True)
                record.write_text(json.dumps(value))
                with patch.object(product, 'controlled') as trusted:
                    observed = product.read_product(root, backend)
                    self.assertEqual(observed['source'], 'a' * 40)
                    self.assertEqual(observed['sha256'], hashes)
                    self.assertEqual(trusted.call_args_list[0].args, (record,))
                    if backend == 'cryptomator':
                        link.unlink()
                        link.symlink_to('../java.base/missing')
                        with self.assertRaisesRegex(RuntimeError, 'legal symlink differs'):
                            product.read_product(root, backend)
                        link.unlink()
                        link.symlink_to('../java.base/LICENSE')
                    (root / 'bin/lurker-helper').write_bytes(b'changed')
                    with self.assertRaisesRegex(RuntimeError, 'Installed product differs'):
                        product.read_product(root, backend)


if __name__ == '__main__':
    unittest.main()
