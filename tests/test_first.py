import unittest

from app.first import first


class FirstTests(unittest.TestCase):
    def test_returns_none_for_empty_list(self):
        self.assertIsNone(first([]))

    def test_returns_first_element_of_single_item_list(self):
        self.assertEqual(first([42]), 42)

    def test_returns_first_element_of_multi_item_list(self):
        self.assertEqual(first([1, 2, 3]), 1)

    def test_returns_falsy_first_element_unchanged(self):
        self.assertEqual(first([0, 1]), 0)
        self.assertIsNone(first([None, 1]))


if __name__ == "__main__":
    unittest.main()
