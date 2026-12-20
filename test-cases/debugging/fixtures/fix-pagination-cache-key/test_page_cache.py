import unittest

from page_cache import PageCache


class PageCacheTests(unittest.TestCase):
    def test_page_and_size_are_independent_cache_keys(self):
        cache = PageCache()
        cache.store_page(1, 10, ["a"])
        cache.store_page(1, 20, ["b"])
        self.assertEqual(cache.get_page(1, 10), ["a"])
        self.assertEqual(cache.get_page(1, 20), ["b"])

    def test_empty_page_is_distinct_from_cache_miss(self):
        cache = PageCache()
        cache.store_page(2, 10, [])
        self.assertEqual(cache.get_page(2, 10), [])
        self.assertIsNone(cache.get_page(3, 10))


if __name__ == "__main__":
    unittest.main()
