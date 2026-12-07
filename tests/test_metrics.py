import unittest
import numpy as np
from mst_charge.metrics import evaluate

class MetricsTest(unittest.TestCase):
    def test_mask_and_values(self):
        r = evaluate([1, 3, np.nan], [2, 1, np.nan], np.array([True, True, False]))
        self.assertAlmostEqual(r["WAPE"], 75)
        self.assertAlmostEqual(r["MAE"], 1.5)
        self.assertAlmostEqual(r["RMSE"], np.sqrt(2.5))
        self.assertEqual(r["n_valid"], 2)

    def test_zero_denominator(self):
        with self.assertRaises(ValueError):
            evaluate([0], [1], np.array([True]))

    def test_nonfinite_valid(self):
        with self.assertRaises(ValueError):
            evaluate([1], [np.nan], np.array([True]))

    def test_bad_mask(self):
        with self.assertRaises(ValueError):
            evaluate([1], [1], [1])
