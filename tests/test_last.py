import unittest

from app.last import last


class LastTest(unittest.TestCase):
    def test_returns_none_for_empty_list(self):
        self.assertIsNone(last([]))

    def test_returns_only_item_for_single_item_list(self):
        self.assertEqual(last([42]), 42)

    def test_returns_last_item_for_multi_item_list(self):
        self.assertEqual(last([1, 2, 3]), 3)


if __name__ == "__main__":
    unittest.main()
