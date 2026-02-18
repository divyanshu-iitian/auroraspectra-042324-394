import unittest
from utils.helpers import add_two_numbers, subtract Numbers

class TestHelpers(unittest.TestCase):
    def test_add_two_numbers(self):
        self.assertEqual(add_two_numbers(2, 3), 5)
        self.assertEqual(add_two_numbers(-1, 1), 0)
        self.assertEqual(add_two_numbers(0, 0), 0)

    def test_subtract_numbers(self):
        self.assertEqual(subtract_numbers(5, 3), 2)
        self.assertEqual(subtract_numbers(10, -5), 15)
        self.assertEqual(subtract_numbers(0, 0), 0)

if __name__ == '__main__':
    unittest.main()