import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from tide import next_high

READINGS = [(0, 100), (60, 180), (120, 110), (180, 90), (240, 200), (300, 120)]


class NextHighTest(unittest.TestCase):
    def test_first_peak(self):
        self.assertEqual(next_high(READINGS, 30), (60, 180))

    def test_later_peak(self):
        self.assertEqual(next_high(READINGS, 100), (240, 200))

    def test_none_left(self):
        self.assertIsNone(next_high(READINGS, 250))
    
    def test_empty_readings(self):
        self.assertIsNone(next_high([], 0))

if __name__ == "__main__":
    unittest.main()
