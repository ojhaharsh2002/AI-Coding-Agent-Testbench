import math
import unittest
from fractions import Fraction

from average import safe_average


class SafeAverageTests(unittest.TestCase):
    def test_returns_float_mean(self):
        self.assertEqual(safe_average([1, 2, 3]), 2.0)
        self.assertIsInstance(safe_average([1, 2, 3]), float)
        self.assertEqual(safe_average([1.5, 2.5]), 2.0)
        self.assertEqual(safe_average((7,)), 7.0)
        self.assertEqual(safe_average(range(1, 5)), 2.5)

    def test_iterators_are_consumed_exactly_once(self):
        self.assertEqual(safe_average(iter([2, 4])), 3.0)
        self.assertEqual(safe_average(value for value in (1, 2, 3, 6)), 3.0)

    def test_empty_input_raises_value_error(self):
        for empty in ([], (), iter([]), range(0)):
            with self.subTest(empty=empty), self.assertRaises(ValueError):
                safe_average(empty)

    def test_unsupported_types_raise_type_error(self):
        for values in ([1, True], [False], ["1", 2], [None], [1, "x"], [Fraction(1, 2)], [1, [2]]):
            with self.subTest(values=values), self.assertRaises(TypeError):
                safe_average(values)

    def test_non_finite_values_raise_value_error(self):
        for values in ([1, math.nan], [math.inf], [1, -math.inf], iter([2.0, math.nan])):
            with self.subTest(values=values), self.assertRaises(ValueError):
                safe_average(values)


if __name__ == "__main__":
    unittest.main()
