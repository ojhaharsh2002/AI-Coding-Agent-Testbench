import math
import unittest

from discount import price_after_discount


class DiscountTests(unittest.TestCase):
    def test_valid_discount_boundaries_and_rounding(self):
        self.assertEqual(price_after_discount(10, 0), 10)
        self.assertEqual(price_after_discount(10, 100), 0)
        self.assertEqual(price_after_discount(19.99, 10), 17.99)

    def test_rejects_invalid_discount_and_price_values(self):
        for discount in (-1, 101, math.nan, math.inf):
            with self.subTest(discount=discount), self.assertRaises(ValueError):
                price_after_discount(10, discount)
        for price in (-1, math.nan, math.inf):
            with self.subTest(price=price), self.assertRaises(ValueError):
                price_after_discount(price, 10)


if __name__ == "__main__":
    unittest.main()
