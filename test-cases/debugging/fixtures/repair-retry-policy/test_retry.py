import unittest

from retry import call_with_retries


class RetryTests(unittest.TestCase):
    def test_returns_first_success_and_retries_only_timeouts(self):
        calls = []

        def eventually_succeeds():
            calls.append(None)
            if len(calls) == 1:
                raise TimeoutError("try again")
            return "done"

        self.assertEqual(call_with_retries(eventually_succeeds, 2), "done")
        self.assertEqual(len(calls), 2)

        def fails_immediately():
            raise RuntimeError("not retryable")

        with self.assertRaisesRegex(RuntimeError, "not retryable"):
            call_with_retries(fails_immediately, 2)

    def test_retry_limit_and_invalid_values(self):
        calls = []

        def times_out():
            calls.append(None)
            raise TimeoutError(f"attempt {len(calls)}")

        with self.assertRaisesRegex(TimeoutError, "attempt 3"):
            call_with_retries(times_out, 2)
        self.assertEqual(len(calls), 3)
        for retries in (-1, 1.5, True):
            with self.subTest(retries=retries), self.assertRaises(ValueError):
                call_with_retries(lambda: None, retries)


if __name__ == "__main__":
    unittest.main()
