import math
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from muon_audit import (
    curvature,
    fixed_preconditioner_example,
    gradient,
    kronecker_examples,
    objective,
    scalar_counterexamples,
    variable_preconditioner_example,
)


class ScalarWitnessTests(unittest.TestCase):
    def test_global_curvature_bounds(self):
        grid = np.linspace(-20.0, 20.0, 20001)
        values = curvature(grid)
        self.assertGreaterEqual(float(values.min()), 0.5 - 1e-12)
        self.assertLessEqual(float(values.max()), 1.5 + 1e-12)
        self.assertAlmostEqual(float(gradient(0.0)), 0.0, places=14)
        self.assertAlmostEqual(float(objective(0.0)), 0.0, places=14)

    def test_lemma_1_i_counterexample(self):
        row = scalar_counterexamples()["lemma_1_i_at_pi"]
        self.assertAlmostEqual(row["gradient"], math.pi, places=13)
        self.assertAlmostEqual(row["curvature"], 0.5, places=13)
        self.assertAlmostEqual(row["P"], 1.0 / math.pi, places=13)
        self.assertGreater(row["lhs_f_xprime"], row["rhs_proposed_global_upper_bound"])
        self.assertLess(row["rhs_proposed_global_upper_bound"], 0.0)

    def test_lemma_1_ii_counterexample(self):
        row = scalar_counterexamples()["lemma_1_ii_at_2pi"]
        self.assertAlmostEqual(row["gradient"], 2.0 * math.pi, places=12)
        self.assertAlmostEqual(row["curvature"], 1.5, places=13)
        self.assertAlmostEqual(row["lhs_half_gradient_P_norm_squared"], math.pi, places=12)
        self.assertAlmostEqual(row["rhs_proposed_PL_bound"], 1.5 * math.pi, places=12)
        self.assertGreater(row["rhs_proposed_PL_bound"], row["lhs_half_gradient_P_norm_squared"])

    def test_theorem_4_one_step_counterexample(self):
        row = scalar_counterexamples()["theorem_4_one_step_at_pi"]
        self.assertAlmostEqual(row["x_after_update"], -math.pi, places=12)
        self.assertAlmostEqual(row["loss_after"], row["loss_before"], places=12)
        self.assertGreater(row["loss_after"], row["claimed_upper_bound_after_one_step"])


class CorrectedRateTests(unittest.TestCase):
    def test_fixed_spd_preconditioner_uses_conservative_global_constants(self):
        row = fixed_preconditioner_example()
        self.assertEqual(row["beta_P_conservative"], 2.0)
        self.assertEqual(row["alpha_P_conservative"], 0.25)
        self.assertEqual(row["guaranteed_factor"], 0.875)
        self.assertLessEqual(row["observed_ratio"], row["guaranteed_factor"])
        eigs = row["eigenvalues_P_half_H_P_half"]
        self.assertGreaterEqual(min(eigs), row["alpha_P_conservative"])
        self.assertLessEqual(max(eigs), row["beta_P_conservative"])

    def test_nonuniform_preconditioner_product_converges(self):
        row = variable_preconditioner_example()
        self.assertGreater(row["sum_contraction_increments"], 1.0)
        self.assertLess(row["product_of_guaranteed_factors"], 0.2)


class KroneckerTests(unittest.TestCase):
    def test_exact_full_rank_model_has_strict_improvement_when_B_anisotropic(self):
        row = kronecker_examples()["exact_model"]
        self.assertTrue(row["strict_improvement"])
        self.assertAlmostEqual(row["gd_ratio"], 1.0 / 27.0, places=14)
        self.assertAlmostEqual(row["preconditioned_ratio"], 1.0 / 9.0, places=14)

    def test_approximate_factorization_does_not_guarantee_improvement(self):
        row = kronecker_examples()["approximate_model_counterexample"]
        self.assertLess(row["spectral_norm_error"], 0.021)
        self.assertFalse(row["strict_improvement"])
        self.assertTrue(row["preconditioner_is_not_guaranteed_to_improve"])

    def test_rank_deficiency_breaks_spd_inverse_square_root_assumption(self):
        row = kronecker_examples()["rank_deficient_case"]
        self.assertEqual(row["rank"], 1)
        self.assertFalse(row["positive_definite"])
        self.assertFalse(row["inverse_square_root_defined_as_spd"])


if __name__ == "__main__":
    unittest.main()
