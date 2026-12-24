import unittest

from app.average import average


class AverageTest(unittest.TestCase):
    def test_empty_list_returns_zero(self):
        self.assertEqual(average([]), 0)

    def test_single_item(self):
        self.assertEqual(average([5]), 5)

    def test_integers(self):
        self.assertEqual(average([1, 2, 3, 4]), 2.5)

    def test_floats(self):
        self.assertAlmostEqual(average([0.1, 0.2, 0.3]), 0.2)

    def test_negative_numbers(self):
        self.assertEqual(average([-2, -4, 6]), 0)

    def test_tuple_input(self):
        self.assertEqual(average((2, 4, 6)), 4)


if __name__ == "__main__":
    unittest.main()
