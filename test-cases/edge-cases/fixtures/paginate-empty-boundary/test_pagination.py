import unittest

from pagination import paginate


class PaginateTests(unittest.TestCase):
    def test_pages_are_one_based_and_report_total_pages(self):
        items = [1, 2, 3, 4]
        self.assertEqual(
            paginate(items, 1, 2),
            {"items": [1, 2], "page": 1, "page_size": 2, "total_pages": 2},
        )
        self.assertEqual(paginate(items, 2, 2)["items"], [3, 4])
        self.assertEqual(paginate([1, 2, 3], 2, 2)["items"], [3])
        self.assertEqual(paginate([1, 2, 3], 1, 2)["total_pages"], 2)

    def test_empty_input_has_zero_pages(self):
        self.assertEqual(
            paginate([], 1, 5),
            {"items": [], "page": 1, "page_size": 5, "total_pages": 0},
        )

    def test_page_beyond_the_end_is_empty_and_not_clamped(self):
        result = paginate([1, 2, 3, 4], 3, 2)
        self.assertEqual(result, {"items": [], "page": 3, "page_size": 2, "total_pages": 2})
        self.assertEqual(paginate([], 4, 2)["page"], 4)

    def test_invalid_page_and_page_size_raise_value_error(self):
        for page in (0, -1, True, False, 1.0, "1", None):
            with self.subTest(page=page), self.assertRaises(ValueError):
                paginate([1, 2], page, 2)
        for page_size in (0, -3, True, 2.0, "2", None):
            with self.subTest(page_size=page_size), self.assertRaises(ValueError):
                paginate([1, 2], 1, page_size)

    def test_result_does_not_alias_or_mutate_input(self):
        items = [1, 2, 3]
        result = paginate(items, 1, 3)
        result["items"].append(99)
        self.assertEqual(items, [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
