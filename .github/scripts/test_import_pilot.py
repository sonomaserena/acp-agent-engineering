import hashlib
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from import_pilot import validate, extract, MANIFEST, ARCHIVE_SHA

ARCHIVE = Path(sys.argv.pop(1))


class PilotTests(unittest.TestCase):
    def test_exact_archive(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / 'out'
            result = extract(ARCHIVE, output)
            self.assertEqual((result['files'], result['bytes']), (31, 177030))
            self.assertTrue((output / MANIFEST).is_file())
            self.assertTrue((output / 'categories/code-5694d08a.json').is_file())
            with self.assertRaises(FileExistsError):
                extract(ARCHIVE, output)

    def test_wrong_archive_hash(self):
        with self.assertRaisesRegex(ValueError, 'Archive SHA-256'):
            validate(ARCHIVE, '0' * 64)

    def mutated(self, transform):
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / 'bad.zip'
            with zipfile.ZipFile(ARCHIVE) as src, zipfile.ZipFile(bad, 'w') as dst:
                for info in src.infolist():
                    name, data = transform(info.filename, src.read(info))
                    dst.writestr(name, data)
            with self.assertRaises(ValueError):
                validate(bad, hashlib.sha256(bad.read_bytes()).hexdigest())

    def test_tampered_output(self):
        self.mutated(lambda n, d: (n, d + b'x' if n.endswith('/START.md') else d))

    def test_tampered_manifest(self):
        self.mutated(lambda n, d: (n, d + b' ' if n.endswith('/' + MANIFEST) else d))

    def test_traversal(self):
        self.mutated(lambda n, d: ('knowledge/../START.md' if n.endswith('/START.md') else n, d))

    def test_extra_scope(self):
        self.mutated(lambda n, d: ('evidence/START.md' if n.endswith('/START.md') else n, d))

    def test_case_collision(self):
        self.mutated(lambda n, d: ('knowledge/start.md' if n.endswith('/CATALOG.md') else n, d))

    def test_git_control_file(self):
        self.mutated(lambda n, d: ('knowledge/.git/config.json' if n.endswith('/START.md') else n, d))


if __name__ == '__main__':
    unittest.main()
