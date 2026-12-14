import unittest

from drink_order import calculate_order


class DrinkOrderTests(unittest.TestCase):
    def test_below_discount_threshold(self):
        self.assertEqual(calculate_order(50, 3, False), (150, 0, 0, 150))

    def test_discount_at_threshold(self):
        self.assertEqual(calculate_order(50, 4, False), (200, 20, 0, 180))

    def test_discount_with_delivery(self):
        self.assertEqual(calculate_order(50, 4, True), (200, 20, 30, 210))