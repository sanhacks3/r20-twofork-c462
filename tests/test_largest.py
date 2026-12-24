import unittest

from app.largest import largest


class LargestTests(unittest.TestCase):
    def test_empty_list_returns_none(self):
        self.assertIsNone(largest([]))

    def test_empty_iterator_returns_none(self):
        self.assertIsNone(largest(iter([])))

    def test_single_item(self):
        self.assertEqual(largest([7]), 7)

    def test_returns_max_of_list(self):
        self.assertEqual(largest([3, 9, 1, 4]), 9)

    def test_negative_numbers(self):
        self.assertEqual(largest([-5, -2, -9]), -2)

    def test_generator(self):
        self.assertEqual(largest(x * 2 for x in [1, 5, 3]), 10)

    def test_strings(self):
        self.assertEqual(largest(["apple", "pear", "banana"]), "pear")

    def test_mixed_incomparable_types_still_raise(self):
        with self.assertRaises(TypeError):
            largest([1, "a"])


if __name__ == "__main__":
    unittest.main()
