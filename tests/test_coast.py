import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from cities import coast_share, load_cities

FRAME = load_cities(os.path.join(ROOT, "data", "cities.csv"))


class CoastShareTest(unittest.TestCase):
    def test_shares_are_between_zero_and_one(self):
        for share in coast_share(FRAME, 2, 1).values():
            self.assertTrue(0.0 <= share <= 1.0)

    def test_one_share_per_cluster(self):
        self.assertEqual(3, len(coast_share(FRAME, 3, 1)))
