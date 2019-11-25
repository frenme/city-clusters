import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from cities import inertia_curve, load_cities

FRAME = load_cities(os.path.join(ROOT, "data", "cities.csv"))


class InertiaTest(unittest.TestCase):
    def test_one_value_per_k(self):
        self.assertEqual(4, len(inertia_curve(FRAME, [1, 2, 3, 4], 1)))

    def test_more_clusters_fit_better(self):
        values = inertia_curve(FRAME, [1, 2, 3, 4], 1)
        self.assertTrue(values[0] > values[-1])
        self.assertTrue(all(value >= 0.0 for value in values))
