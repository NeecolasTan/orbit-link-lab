import unittest

from units import db, dbm_to_watts, linear, watts_to_dbm, wavelength


class UnitsTest(unittest.TestCase):
    def test_round_trip(self):
        for power in (1e-13, 0.001, 1, 100):
            self.assertAlmostEqual(dbm_to_watts(watts_to_dbm(power)) / power, 1)
            self.assertAlmostEqual(linear(db(power)) / power, 1)

    def test_noise_sum(self):
        self.assertAlmostEqual(watts_to_dbm(2 * dbm_to_watts(-100)), -96.9897, places=4)
        self.assertAlmostEqual(wavelength(2.2e9), 0.1362693, places=6)

    def test_invalid_inputs(self):
        for value in (0, -1, float("inf"), float("nan")):
            for convert in (db, watts_to_dbm, wavelength):
                with self.assertRaises(ValueError):
                    convert(value)
