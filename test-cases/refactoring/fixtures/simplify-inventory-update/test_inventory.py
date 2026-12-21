import ast
import unittest
from pathlib import Path

from inventory import update_inventory


class InventoryBehaviorTests(unittest.TestCase):
    def test_successful_updates_change_only_the_named_item(self):
        stock = {"apple": 5, "pear": 2}
        self.assertIs(update_inventory(stock, "apple", 3), True)
        self.assertIs(update_inventory(stock, "pear", -2), True)
        self.assertEqual(stock, {"apple": 8, "pear": 0})

    def test_every_failure_returns_false_and_leaves_mapping_unchanged(self):
        for item, delta in (
            ("missing", 1),
            ("apple", -6),
            ("apple", 1.5),
            ("apple", "1"),
            ("apple", None),
            ("apple", True),
            ("apple", False),
        ):
            stock = {"apple": 5}
            with self.subTest(item=item, delta=delta):
                self.assertIs(update_inventory(stock, item, delta), False)
                self.assertEqual(stock, {"apple": 5})

    def test_zero_delta_succeeds(self):
        stock = {"apple": 5}
        self.assertIs(update_inventory(stock, "apple", 0), True)
        self.assertEqual(stock, {"apple": 5})


class InventoryRefactorTests(unittest.TestCase):
    def test_nested_conditionals_were_flattened(self):
        source = (Path(__file__).resolve().parent / "inventory.py").read_text(encoding="utf-8")
        for outer in (node for node in ast.walk(ast.parse(source)) if isinstance(node, ast.If)):
            for child in ast.walk(outer):
                if child is not outer:
                    self.assertNotIsInstance(child, ast.If, "if statements should not be nested")


if __name__ == "__main__":
    unittest.main()
