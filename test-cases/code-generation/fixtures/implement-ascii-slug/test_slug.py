import unittest

from slug import slugify


class SlugifyTests(unittest.TestCase):
    def test_normalizes_ascii_words_and_separators(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")
        self.assertEqual(slugify("  A--B  "), "a-b")

    def test_empty_punctuation_and_non_ascii(self):
        self.assertEqual(slugify(""), "")
        self.assertEqual(slugify("!!!"), "")
        self.assertEqual(slugify("café"), "caf")


if __name__ == "__main__":
    unittest.main()
