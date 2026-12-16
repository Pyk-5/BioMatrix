"""
BioMatrix - Model Verification Tests
Written by Parmida YK ;P
"""

import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from kinetics import monod
from bioreactor import bioreactor

data = pd.read_csv(ROOT / "data/parameters.csv")
params = dict(zip(data["parameter"], data["value"]))


class TestBioMatrix(unittest.TestCase):

    def test_zero_substrate_growth(self):
        self.assertEqual(
            monod(0, 0.45646, 45.7344), 0
        )

    def test_half_saturation(self):
        mu_max = params["mu_max"]
        Ks = params["Ks"]

        self.assertAlmostEqual(
            monod(Ks, mu_max, Ks),
            mu_max / 2
        )

    def test_negative_substrate(self):
        with self.assertRaises(ValueError):
            monod(-1, 0.45646, 45.7344)

    def test_zero_biomass(self):
        rates = bioreactor(
            0, [0, 25, 0], params
        )

        np.testing.assert_allclose(
            rates, [0, 0, 0]
        )

    def test_rate_directions(self):
        dXdt, dSdt, dPdt = bioreactor(
            0, [0.5, 25, 0], params
        )

        self.assertGreater(dXdt, 0)
        self.assertLess(dSdt, 0)
        self.assertGreater(dPdt, 0)

    def test_substrate_depletion(self):

        def depletion(t, y):
            return y[1]

        depletion.terminal = True
        depletion.direction = -1

        solution = solve_ivp(
            lambda t, y: bioreactor(t, y, params),
            (0, 100),
            [0.5, 25, 0],
            events=depletion,
            rtol=1e-8,
            atol=1e-10
        )

        self.assertTrue(solution.success)
        self.assertEqual(solution.status, 1)

        Xf, Sf, Pf = solution.y[:, -1]

        self.assertAlmostEqual(Sf, 0, places=6)
        self.assertGreater(Xf, 0.5)
        self.assertGreater(Pf, 0)

        self.assertTrue(
            np.all(solution.y >= -1e-8)
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)