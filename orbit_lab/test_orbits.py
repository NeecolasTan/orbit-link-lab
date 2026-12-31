import unittest

import numpy as np

from coordinates import earth_fixed, rotate, SPIN
from gravity import R, circular, launch, propagate
from ground_tracks import geometry, intervals
from maneuvers import BURN1, BURN2, transfer
from orbital_elements import elements
from perturbations import drag, oblate, diagnostics, secular_rate
from propagator import ellipse


class OrbitTest(unittest.TestCase):
    def test_baseline_and_shift(self):
        times, states = propagate()
        self.assertEqual(len(states), 556)
        self.assertGreater(states[-1, 1], 0)
        np.testing.assert_allclose(states[:, :3], circular(times), atol=0.1, rtol=0)
        self.assertGreater(np.linalg.norm(states[1, :3]-states[0, :3]), 76000)
        self.assertIn("true_longitude_deg", elements(states[0]))

    def test_refinement(self):
        errors = []
        for step in (15, 7.5):
            times, states = propagate(step=step)
            errors.append(np.linalg.norm(states[-1,:3] - circular(times)[-1]))
        self.assertAlmostEqual(errors[0]/errors[1], 16, delta=1)

    def test_ellipse(self):
        times, states = propagate(launch(7800))
        self.assertAlmostEqual(elements(states[0])["apoapsis_km"], 869.17, delta=.01)
        np.testing.assert_allclose(states[:, :3], ellipse(times), atol=.1, rtol=0)

    def test_rotation(self):
        times, states = propagate()
        pos, _ = earth_fixed(times, states)
        np.testing.assert_allclose(np.linalg.norm(pos,axis=1), np.linalg.norm(states[:,:3],axis=1),
                                   atol=.001, rtol=0)
        station = rotate(np.tile([R,0,0], (len(times),1)), SPIN*times)
        _, v = earth_fixed(times, np.column_stack((station,np.cross([0,0,SPIN],station))))
        np.testing.assert_allclose(v,0,atol=1e-9)

    def test_access(self):
        times, states = propagate()
        _, _, elevation = geometry(times, states)
        self.assertEqual(times[elevation.argmax()], 330)
        a,b = intervals(times,elevation,5)[0]
        c,d = intervals(times,elevation,15)[0]
        self.assertTrue(a < c < d < b)
        self.assertEqual(intervals(np.arange(3), np.array([6,4,6]), 5), [(0,.5),(1.5,2)])

    def test_disturbances(self):
        start = launch(inclination=53)
        _, _, rate = diagnostics(*propagate(start,86400,10,acceleration=oblate))
        self.assertAlmostEqual(rate, secular_rate(), delta=.2)
        _, change, _ = diagnostics(*propagate(start,86400,10,acceleration=drag))
        self.assertLess(change[-1], -90)

    def test_transfer(self):
        _, states = transfer()
        self.assertAlmostEqual(BURN1+BURN2,217.02,delta=.1)
        self.assertLess(elements(states[-1])["e"], 1e-4)
        self.assertAlmostEqual(np.linalg.norm(states[-1,:3])-R,800000,delta=100)
