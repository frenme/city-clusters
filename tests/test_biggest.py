import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from cities import biggest_city, load_cities

FRAME = load_cities(os.path.join(ROOT, "data", "cities.csv"))


class BiggestCityTest(unittest.TestCase):
    def test_one_city_per_cluster(self):
        found = biggest_city(FRAME, 2, 1)
        self.assertEqual([0, 1], sorted(found))

    def test_names_come_from_table(self):
        names = set(FRAME["name"])
        for name in biggest_city(FRAME, 3, 1).values():
            self.assertIn(name, names)
