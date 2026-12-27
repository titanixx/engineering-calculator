import unittest
from calculator import stress, strain, heat_conduction, rotational_power


class CalculatorTests(unittest.TestCase):
    def test_stress(self):
        self.assertAlmostEqual(stress(1000, 0.0001), 1e7)

    def test_strain(self):
        self.assertAlmostEqual(strain(0.002, 1), 0.002)

    def test_conduction(self):
        self.assertAlmostEqual(heat_conduction(0.5, 2, 20, 0.1), 200)

    def test_power(self):
        self.assertAlmostEqual(rotational_power(10, 600), 628.3185307)

    def test_invalid_area(self):
        with self.assertRaises(ValueError):
            stress(100, 0)


if __name__ == "__main__":
    unittest.main()
