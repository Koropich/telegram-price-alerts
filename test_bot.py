import unittest
from bot import crossing


class TestCrossing(unittest.TestCase):
    def test_baseline(self):
        self.assertIsNone(crossing(None, 12, 10))

    def test_directions(self):
        self.assertEqual(crossing(9, 10, 10), "up")
        self.assertEqual(crossing(11, 9, 10), "down")

    def test_no_repeat(self):
        self.assertIsNone(crossing(10, 11, 10))
        self.assertIsNone(crossing(11, 12, 10))
