import unittest

from ranges import merge_ranges


class MergeRangesTests(unittest.TestCase):
    def test_sorts_and_merges_overlapping_or_touching_ranges(self):
        self.assertEqual(
            merge_ranges([[5, 8], [1, 3], [3, 5], [12, 12], [20, 22]]),
            [[1, 8], [12, 12], [20, 22]],
        )

    def test_ignores_invalid_pairs_and_preserves_input(self):
        ranges = [[2, 1], [1, 2, 3], [True, 4], ["1", 2], [4, 5]]
        original = [item[:] for item in ranges]
        self.assertEqual(merge_ranges(ranges), [[4, 5]])
        self.assertEqual(ranges, original)
        self.assertEqual(merge_ranges([]), [])


if __name__ == "__main__":
    unittest.main()
