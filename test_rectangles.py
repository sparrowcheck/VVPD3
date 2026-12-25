"""Контрольные примеры для обеих метрик."""

import unittest

from rectangles import cg_distance, corner_distance


class RectangleDistanceTests(unittest.TestCase):
    def assert_distances(self, coordinates, centers, corners):
        self.assertEqual(cg_distance(*coordinates), centers)
        self.assertEqual(corner_distance(*coordinates), corners)

    def test_assignment_example(self):
        self.assert_distances((1, 2, 3, 0, 3, 4, 5, 2), 2.83, 5.66)

    def test_identical_rectangles(self):
        self.assert_distances((-1, 2, 1, 0, -1, 2, 1, 0), 0.0, 0.0)

    def test_same_center_different_sizes(self):
        self.assert_distances((-1, 1, 1, -1, -2, 2, 2, -2), 0.0, 2.83)

    def test_half_integer_centers(self):
        self.assert_distances((-3, 3, 0, 0, -2, 3, 0, 0), 0.5, 1.0)

    def test_rounding_after_addition(self):
        self.assert_distances((0, 2, 2, 0, 1, 3, 3, 1), 1.41, 2.83)

    def test_symmetry(self):
        self.assert_distances((3, 4, 5, 2, 1, 2, 3, 0), 2.83, 5.66)


if __name__ == "__main__":
    unittest.main()

