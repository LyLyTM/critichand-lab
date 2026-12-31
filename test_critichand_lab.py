import unittest
from fractions import Fraction

from critichand_lab import (
    REDUCTION_LO, REDUCTION_HI, remaining, improvement_factor, final_error,
    saved_error, rounding_interval, mean_bounds_with_extremes,
    adapted_still_worse_ratio, frames_in_hour, independent_samples,
    min_bias_share_rms, paired_n_for_z, sign_test_p,
)


class TestCriticHandCensus(unittest.TestCase):
    def test_remaining(self):
        self.assertEqual(remaining(REDUCTION_LO), Fraction(67, 100))
        self.assertEqual(remaining(REDUCTION_HI), Fraction(26, 100))

    def test_improvement_factor(self):
        self.assertEqual(improvement_factor(REDUCTION_LO), Fraction(100, 67))
        self.assertEqual(improvement_factor(REDUCTION_HI), Fraction(50, 13))

    def test_range_width_ratios(self):
        # Dau cao giam gap may lan dau thap; phan con lai chenh may lan.
        self.assertEqual(REDUCTION_HI / REDUCTION_LO, Fraction(74, 33))
        self.assertEqual(remaining(REDUCTION_LO) / remaining(REDUCTION_HI),
                         Fraction(67, 26))

    def test_absolute_unanchored(self):
        # Cung 74%: baseline 100 -> 26 van thua baseline 30 giam 33% -> 20,1.
        self.assertEqual(final_error(Fraction(100), REDUCTION_HI), Fraction(26))
        self.assertEqual(final_error(Fraction(30), REDUCTION_LO), Fraction(201, 10))
        self.assertGreater(final_error(Fraction(100), REDUCTION_HI),
                           final_error(Fraction(30), REDUCTION_LO))

    def test_saved_scales_with_baseline(self):
        self.assertEqual(saved_error(Fraction(10), REDUCTION_HI), Fraction(37, 5))
        self.assertEqual(saved_error(Fraction(50), REDUCTION_LO), Fraction(33, 2))

    def test_rounding_interval(self):
        self.assertEqual(rounding_interval(33), (Fraction(65, 2), Fraction(67, 2)))
        self.assertEqual(rounding_interval(74), (Fraction(147, 2), Fraction(149, 2)))

    def test_mean_bounds_k2_exact(self):
        lo, hi = mean_bounds_with_extremes(2)
        self.assertEqual(lo, hi)
        self.assertEqual(lo, Fraction(107, 200))  # 53,5%

    def test_mean_bounds_widen_with_k(self):
        lo3, hi3 = mean_bounds_with_extremes(3)
        lo10, hi10 = mean_bounds_with_extremes(10)
        self.assertEqual(lo3, Fraction(7, 15))
        self.assertEqual(hi3, Fraction(181, 300))
        self.assertLess(lo10, lo3)
        self.assertGreater(hi10, hi3)

    def test_adapted_weak_still_worse(self):
        # Baseline yeu gap > 50/13 lan baseline manh thi giam 74% van thua
        # model manh chua thich ung.
        self.assertEqual(adapted_still_worse_ratio(REDUCTION_HI, REDUCTION_LO),
                         Fraction(50, 13))

    def test_frames_in_hour(self):
        self.assertEqual(frames_in_hour(30), 108000)
        self.assertEqual(frames_in_hour(24), 86400)
        self.assertEqual(frames_in_hour(60), 216000)

    def test_independent_samples(self):
        self.assertEqual(independent_samples(1), Fraction(3600))
        self.assertEqual(independent_samples(5), Fraction(720))
        self.assertEqual(independent_samples(30), Fraction(120))

    def test_min_bias_share(self):
        # Giam 74% chi bang sua bias doi bias >= ~96,6% loi RMS ban dau.
        self.assertAlmostEqual(min_bias_share_rms(REDUCTION_HI), 0.9657, places=3)
        self.assertAlmostEqual(min_bias_share_rms(REDUCTION_LO), 0.7424, places=3)

    def test_paired_n(self):
        self.assertAlmostEqual(paired_n_for_z(REDUCTION_LO, 0.5), 8.82, places=2)
        self.assertAlmostEqual(paired_n_for_z(REDUCTION_LO, 1.0), 35.28, places=2)
        self.assertAlmostEqual(paired_n_for_z(REDUCTION_HI, 1.0), 7.02, places=2)

    def test_sign_test(self):
        # 3 tuyen bo dinh tinh (unseen tot hon, joint tot hon, largely
        # preserving) khong con so: p = 1/8 neu doc lap.
        self.assertEqual(sign_test_p(3), Fraction(1, 8))
        self.assertEqual(sign_test_p(5), Fraction(1, 32))


if __name__ == "__main__":
    unittest.main()
