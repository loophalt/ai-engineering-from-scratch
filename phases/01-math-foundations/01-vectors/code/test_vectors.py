import math
import unittest

from vectors import add, cosine_similarity, dot, norm, normalize, scale, subtract


class TestVectors(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add([1, 2], [3, 4]), [4, 6])

    def test_subtract(self):
        self.assertEqual(subtract([3, 4], [1, 2]), [2, 2])

    def test_scale(self):
        self.assertEqual(scale([1, -2], 3), [3, -6])

    def test_dot(self):
        self.assertEqual(dot([1, 2, 3], [4, 5, 6]), 32)

    def test_norm(self):
        self.assertAlmostEqual(norm([3, 4]), 5.0)

    def test_normalize_has_unit_length(self):
        self.assertAlmostEqual(norm(normalize([3, 4])), 1.0)

    def test_cosine_same_direction(self):
        self.assertAlmostEqual(cosine_similarity([1, 0], [5, 0]), 1.0)

    def test_cosine_orthogonal(self):
        self.assertAlmostEqual(cosine_similarity([1, 0], [0, 1]), 0.0)

    def test_dimension_mismatch_raises(self):
        with self.assertRaises(ValueError):
            add([1, 2], [1])

    def test_zero_vector_normalize_raises(self):
        with self.assertRaises(ValueError):
            normalize([0, 0])


if __name__ == "__main__":
    unittest.main()
