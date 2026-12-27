import unittest
import openmech as m


class OpenMechTests(unittest.TestCase):
    def test_cycles(self):
        self.assertAlmostEqual(m.brayton(8), 1-8**(-2/7))
        self.assertAlmostEqual(m.otto(8), 1-8**(-.4))
        self.assertAlmostEqual(m.carnot(600, 300), .5)
        self.assertAlmostEqual(m.rankine(100, 110, 3000, 2100), 890/2890)

    def test_heat_transfer(self):
        self.assertEqual(m.convection(10, 2, 30), 600)
        self.assertAlmostEqual(m.wall_resistance(.1, .5, 2), .1)
        self.assertGreater(m.rectangular_fin_efficiency(25, 200, .05, .002, .08), 0)
        self.assertLess(m.rectangular_fin_efficiency(25, 200, .05, .002, .08), 1)

    def test_mechanics(self):
        self.assertAlmostEqual(m.cantilever(1000, 1, 200e9, 1e-6), 1/600)
        self.assertAlmostEqual(m.shaft_shear(100, .05), 4074366.54315, places=4)
        self.assertEqual(m.principal_stress(100, 0, 0), (100, 0, 50))

    def test_data(self):
        self.assertEqual(m.summarize([1, 2, 3]), (2, 1))
        self.assertEqual(m.linear_fit([1, 2, 3], [3, 5, 7]), (2, 1, 1))

    def test_units(self):
        self.assertAlmostEqual(m.convert(1, "in", "mm"), 25.4)
        self.assertAlmostEqual(m.convert(32, "F", "C"), 0)
        self.assertEqual(m.convert(1, "MPa", "kPa"), 1000)

    def test_errors(self):
        for fn, args in [(m.otto, (1,)), (m.carnot, (300, 500)),
                         (m.rankine, (100, 90, 3000, 2000)),
                         (m.wall_resistance, (0, 1, 1)),
                         (m.linear_fit, ([1, 1], [1, 2])),
                         (m.convert, (1, "N", "Pa"))]:
            with self.assertRaises(ValueError):
                fn(*args)
