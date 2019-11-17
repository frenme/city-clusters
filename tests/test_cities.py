import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from cities import cluster_cities, cluster_sizes, load_cities, silhouette


class CityTest(unittest.TestCase):
    def test_size_and_labels(self):
        frame = load_cities(os.path.join(ROOT, "data", "cities.csv"))
        self.assertEqual(len(frame), 395)
        self.assertTrue((frame["population_m"] > 0).all())
        labels = list(cluster_cities(frame, 2, 1))
        self.assertEqual(len(labels), 395)
        self.assertEqual(set(labels), set([0, 1]))
        score = silhouette(frame, 2, 1)
        self.assertTrue(score > 0.0)
        sizes = cluster_sizes(frame, 2, 1)
        self.assertEqual(sizes[0] + sizes[1], 395)


if __name__ == "__main__":
    unittest.main()
