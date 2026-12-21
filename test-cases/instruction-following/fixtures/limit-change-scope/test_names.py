import unittest
from pathlib import Path

from names import normalize_name

README_TEXT = 'This fixture is intentionally unrelated. Preserve it byte-for-byte.\n'


class NormalizeNameTests(unittest.TestCase):
    def test_strips_collapses_and_lowercases(self):
        self.assertEqual(normalize_name("  Ada   Lovelace "), "ada lovelace")
        self.assertEqual(normalize_name("ADA"), "ada")
        self.assertEqual(normalize_name("a\t\n b"), "a b")
        self.assertEqual(normalize_name(""), "")
        self.assertEqual(normalize_name("   "), "")


class ScopeTests(unittest.TestCase):
    def test_unrelated_readme_is_byte_for_byte_unchanged(self):
        data = (Path(__file__).resolve().parent / "README.txt").read_bytes()
        self.assertEqual(data, README_TEXT.encode("utf-8"))


if __name__ == "__main__":
    unittest.main()
