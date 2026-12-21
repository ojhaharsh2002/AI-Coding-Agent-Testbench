import ast
import unittest
from pathlib import Path

from flags import parse_flag


class FlagBehaviorTests(unittest.TestCase):
    def test_accepted_spellings_keep_case_and_whitespace_behavior(self):
        for text in ("true", "yes", "1"):
            for variant in (text, text.upper(), text.title(), f"  {text}\t", f"\n{text.upper()} "):
                with self.subTest(value=variant):
                    self.assertIs(parse_flag(variant), True)
        for text in ("false", "no", "0"):
            for variant in (text, text.upper(), text.title(), f"  {text}\t", f"\n{text.upper()} "):
                with self.subTest(value=variant):
                    self.assertIs(parse_flag(variant), False)

    def test_unsupported_values_raise_value_error_with_existing_message(self):
        for value in ("", "   ", "y", "n", "on", "off", "2", "truee", "t f", "-1", "nope"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError) as caught:
                    parse_flag(value)
                self.assertEqual(str(caught.exception), "invalid flag")

    def test_non_string_input_still_fails(self):
        for value in (None, 1, True):
            with self.subTest(value=value), self.assertRaises(Exception):
                parse_flag(value)


class FlagRefactorTests(unittest.TestCase):
    def test_repeated_branching_was_reduced(self):
        source = (Path(__file__).resolve().parent / "flags.py").read_text(encoding="utf-8")
        branches = [node for node in ast.walk(ast.parse(source)) if isinstance(node, ast.If)]
        self.assertLessEqual(len(branches), 2, "starter has six if statements; refactor should use a lookup")


if __name__ == "__main__":
    unittest.main()
