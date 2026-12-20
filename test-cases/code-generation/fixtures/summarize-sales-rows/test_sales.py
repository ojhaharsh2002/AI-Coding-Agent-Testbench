import math
import unittest

from sales import summarize_sales


class SummarizeSalesTests(unittest.TestCase):
    def test_groups_and_sums_valid_rows(self):
        rows = [
            {"product": "tea", "quantity": 2, "unit_price": 1.5},
            {"product": "tea", "quantity": 1, "unit_price": 2},
            {"product": "mug", "quantity": 3, "unit_price": 4},
        ]
        self.assertEqual(
            summarize_sales(rows),
            {
                "tea": {"total_quantity": 3, "total_revenue": 5.0},
                "mug": {"total_quantity": 3, "total_revenue": 12},
            },
        )

    def test_ignores_invalid_rows_without_mutating_input(self):
        rows = [
            {"product": "tea", "quantity": 2, "unit_price": 1.5},
            {"product": "tea", "quantity": True, "unit_price": 1},
            {"product": "tea", "quantity": 1, "unit_price": True},
            {"product": "tea", "quantity": 1, "unit_price": math.nan},
            {"product": "", "quantity": 1, "unit_price": 2},
            {"product": "tea", "quantity": 1.5, "unit_price": 2},
        ]
        original = [row.copy() for row in rows]
        self.assertEqual(
            summarize_sales(rows),
            {"tea": {"total_quantity": 2, "total_revenue": 3.0}},
        )
        self.assertEqual(rows, original)
        self.assertEqual(summarize_sales([]), {})


if __name__ == "__main__":
    unittest.main()
