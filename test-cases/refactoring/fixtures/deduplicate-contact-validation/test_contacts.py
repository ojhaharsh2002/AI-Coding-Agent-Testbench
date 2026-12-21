import ast
import unittest
from pathlib import Path

from contacts import validate_email, validate_phone


class ContactBehaviorTests(unittest.TestCase):
    def test_valid_values_are_stripped(self):
        self.assertEqual(validate_email("  a@b.co \n"), "a@b.co")
        self.assertEqual(validate_email("@"), "@")
        self.assertEqual(validate_phone(" +1 (555) 010-9999 "), "+1 (555) 010-9999")
        self.assertEqual(validate_phone("7"), "7")

    def test_invalid_text_raises_value_error_with_exact_message(self):
        for func, values in (
            (validate_email, ("", "   ", "no-at-sign")),
            (validate_phone, ("", "   ", "no digits", "--")),
        ):
            for value in values:
                with self.subTest(func=func.__name__, value=value):
                    with self.assertRaises(ValueError) as caught:
                        func(value)
                    self.assertEqual(str(caught.exception), "invalid contact")

    def test_non_text_raises_type_error_with_exact_message(self):
        for func in (validate_email, validate_phone):
            for value in (None, 5, b"a@b", ["a@b"]):
                with self.subTest(func=func.__name__, value=value):
                    with self.assertRaises(TypeError) as caught:
                        func(value)
                    self.assertEqual(str(caught.exception), "contact must be text")

    def test_email_and_phone_rules_are_not_mixed_up(self):
        with self.assertRaises(ValueError):
            validate_email("12345")
        with self.assertRaises(ValueError):
            validate_phone("a@b.co")


class ContactRefactorTests(unittest.TestCase):
    def test_shared_helper_was_extracted(self):
        source = (Path(__file__).resolve().parent / "contacts.py").read_text(encoding="utf-8")
        functions = [node.name for node in ast.walk(ast.parse(source)) if isinstance(node, ast.FunctionDef)]
        self.assertIn("validate_email", functions)
        self.assertIn("validate_phone", functions)
        self.assertGreaterEqual(len(functions), 3, "expected a shared helper besides the two validators")


if __name__ == "__main__":
    unittest.main()
