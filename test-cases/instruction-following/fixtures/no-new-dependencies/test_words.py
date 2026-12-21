import ast
import inspect
import sys
import unittest
from pathlib import Path

import words
from words import count_words

MANIFESTS = ("requirements.txt", "pyproject.toml", "setup.py", "setup.cfg", "Pipfile", "package.json")


class CountWordsTests(unittest.TestCase):
    def test_counts_whitespace_separated_words(self):
        self.assertEqual(count_words("one two"), 2)
        self.assertEqual(count_words(" hello, world! "), 2)
        self.assertEqual(count_words("a\tb\nc  d"), 4)
        self.assertEqual(count_words("well-known"), 1)

    def test_empty_and_whitespace_only_return_zero(self):
        self.assertEqual(count_words(""), 0)
        self.assertEqual(count_words(" \t\n "), 0)

    def test_signature_is_preserved(self):
        self.assertEqual(list(inspect.signature(count_words).parameters), ["text"])


class DependencyTests(unittest.TestCase):
    def test_only_standard_library_imports(self):
        tree = ast.parse(Path(words.__file__).read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            names = []
            if isinstance(node, ast.Import):
                names = [alias.name.split(".")[0] for alias in node.names]
            elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                names = [node.module.split(".")[0]]
            for name in names:
                self.assertIn(name, sys.stdlib_module_names)

    def test_no_dependency_manifest_was_added(self):
        folder = Path(words.__file__).resolve().parent
        for manifest in MANIFESTS:
            self.assertFalse((folder / manifest).exists(), manifest)


if __name__ == "__main__":
    unittest.main()
