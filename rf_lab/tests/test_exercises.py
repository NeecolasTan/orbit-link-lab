import math
from pathlib import Path
import tomllib
import unittest

from antenna import dish_gain, pointing_loss, polarization_loss
from atmosphere import london_benchmark
from doppler import distance, doppler, range_rate, tone
from link_budget import budget, friis_watts, slant_range
from modulation import ber, required_ebn0
from receiver import cascade, receiver
from simulate import simulate
from units import watts_to_dbm


class ExerciseTest(unittest.TestCase):
    def test_dish(self):
        self.assertAlmostEqual(dish_gain(1, 2.2e9), 25.03655, places=4)
        self.assertEqual(pointing_loss(5, 10), 3)
        self.assertAlmostEqual(polarization_loss(45), 3.0103, places=4)
        self.assertEqual(polarization_loss(90), math.inf)

    def test_budget(self):
        self.assertAlmostEqual(slant_range(400000, 90), 400000)
        for km in (400, 20200, 35786):
            self.assertAlmostEqual(budget(km * 1000)["power_dbm"],
                                   watts_to_dbm(friis_watts(km * 1000)))
        self.assertAlmostEqual(budget(400000)["power_dbm"], -93.3374, places=4)
        link = budget(930873.333)
        self.assertAlmostEqual(receiver(link)["cn_db"] - 10, 10.301139, places=5)

    def test_receiver(self):
        self.assertAlmostEqual(cascade([(-2, 2), (20, 1)]), 3)
        self.assertAlmostEqual(cascade([(20, 1), (-2, 2)]), 1.02, places=2)
        result = receiver(budget(400000))
        self.assertAlmostEqual(result["residual_db"], 0)
        self.assertAlmostEqual(result["noise_dbm"], -120.9752, places=4)

    def test_london(self):
        self.assertAlmostEqual(london_benchmark(), 0.495317069, places=6)

    def test_motion(self):
        for t in (-60, -10, 0, 10, 60):
            self.assertAlmostEqual(range_rate(t), (distance(t+.01)-distance(t-.01))/.02, delta=.01)
        self.assertGreater(doppler(-1), 0)
        self.assertEqual(doppler(0), 0)
        bins, power = tone()
        self.assertAlmostEqual(bins[power.argmax()], 7338.41, delta=31.25)

    def test_modem(self):
        self.assertAlmostEqual(ber(0), 0.07865, places=5)
        self.assertAlmostEqual(required_ebn0(), 9.5879, places=4)
        self.assertAlmostEqual(ber(required_ebn0()), 1e-5)

    def test_flyby(self):
        path = Path(__file__).resolve().parents[1] / "configs/s_band.toml"
        with path.open("rb") as stream:
            config = tomllib.load(stream)
        rows = simulate(config, "fixed")
        self.assertEqual(len(rows), 121)
        self.assertAlmostEqual(rows[60]["orbitlab_margin_db"], 17.6378, places=4)
        self.assertAlmostEqual(rows[60]["faded_margin_db"], -1.95, places=2)
        self.assertGreater(simulate(config, "dish")[60]["gain_dbi"], 18)
        masked = simulate({**config, "mask_deg": 80}, "fixed")[0]
        self.assertGreater(masked["bpsk_margin_db"], 0)
        self.assertFalse(masked["bpsk_active"])
