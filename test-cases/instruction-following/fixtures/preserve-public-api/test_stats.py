import inspect
import math
import unittest

import stats
from stats import average


class AverageTests(unittest.TestCase):
    def test_returns_arithmetic_mean(self):
        self.assertEqual(average([2, 4]), 3.0)
        self.assertEqual(average((1, 2, 3, 4)), 2.5)
        self.assertEqual(average([5]), 5.0)
        self.assertEqual(average([-1.5, 1.5]), 0.0)

    def test_empty_or_non_finite_input_raises_value_error(self):
        for values in ([], (), [1, math.nan], [math.inf], [-math.inf, 1], [math.nan]):
            with self.subTest(values=values), self.assertRaises(ValueError):
                average(values)


class PublicApiTests(unittest.TestCase):
    def test_signature_is_exactly_average_values(self):
        self.assertEqual(str(inspect.signature(average)), "(values)")

    def test_no_extra_public_functions_or_classes(self):
        public = {
            name
            for name, member in vars(stats).items()
            if not name.startswith("_")
            and (inspect.isfunction(member) or inspect.isclass(member))
            and getattr(member, "__module__", None) == "stats"
        }
        self.assertEqual(public, {"average"})


if __name__ == "__main__":
    unittest.main()
