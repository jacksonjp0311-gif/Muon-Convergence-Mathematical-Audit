"""Deterministic numerical checks for the Muon convergence audit.

The accompanying paper contains the exact symbolic derivations.  This module
evaluates the stated scalar witnesses and small SPD/Kronecker examples using
NumPy; it does not implement or benchmark the Muon optimizer.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

import numpy as np


def objective(x: float | np.ndarray) -> float | np.ndarray:
    """f(x) = x^2/2 + (1-cos(x))/2."""
    return 0.5 * np.asarray(x) ** 2 + 0.5 * (1.0 - np.cos(x))


def gradient(x: float | np.ndarray) -> float | np.ndarray:
    return np.asarray(x) + 0.5 * np.sin(x)


def curvature(x: float | np.ndarray) -> float | np.ndarray:
    return 1.0 + 0.5 * np.cos(x)


def scalar_counterexamples() -> dict[str, Any]:
    pi = math.pi
    x1 = pi
    g1 = float(gradient(x1))
    h1 = float(curvature(x1))
    p1 = 1.0 / abs(g1)
    beta1 = p1 * h1
    y1 = 0.0
    d1 = y1 - x1
    lhs1 = float(objective(y1))
    rhs1 = float(objective(x1) + g1 * d1 + 0.5 * beta1 * d1 * d1 / p1)

    x2 = 2.0 * pi
    g2 = float(gradient(x2))
    h2 = float(curvature(x2))
    p2 = 1.0 / abs(g2)
    alpha2 = p2 * h2
    lhs2 = 0.5 * p2 * g2 * g2
    gap2 = float(objective(x2))
    rhs2 = alpha2 * gap2

    eta3 = 1.0 / beta1
    x3 = x1 - eta3 * p1 * g1

    return {
        "objective": "f(x)=x^2/2+(1-cos(x))/2",
        "global_bounds": {
            "smoothness_L": 1.5,
            "strong_convexity_mu": 0.5,
            "PL_parameter_mu": 0.5,
            "curvature_range": [0.5, 1.5],
            "minimum_value": 0.0,
            "minimizer": 0.0,
        },
        "lemma_1_i_at_pi": {
            "x": pi,
            "x_prime": y1,
            "gradient": g1,
            "curvature": h1,
            "P": p1,
            "tilde_beta": beta1,
            "lhs_f_xprime": lhs1,
            "rhs_proposed_global_upper_bound": rhs1,
            "violation_lhs_minus_rhs": lhs1 - rhs1,
            "exact_rhs_expression": "1-pi^2/4",
        },
        "lemma_1_ii_at_2pi": {
            "x": x2,
            "gradient": g2,
            "curvature": h2,
            "P": p2,
            "tilde_alpha": alpha2,
            "lhs_half_gradient_P_norm_squared": lhs2,
            "objective_gap": gap2,
            "rhs_proposed_PL_bound": rhs2,
            "violation_rhs_minus_lhs": rhs2 - lhs2,
            "exact_lhs_expression": "pi",
            "exact_rhs_expression": "3*pi/2",
        },
        "theorem_4_one_step_at_pi": {
            "tilde_alpha": beta1,
            "tilde_beta": beta1,
            "eta": eta3,
            "x_after_update": x3,
            "loss_before": float(objective(x1)),
            "loss_after": float(objective(x3)),
            "claimed_factor": 0.0,
            "claimed_upper_bound_after_one_step": 0.0,
            "exact_x_after_update": "-pi",
            "exact_loss_after_update": "pi^2/2+1 > 0",
        },
    }


def fixed_preconditioner_example() -> dict[str, Any]:
    h = np.diag([1.0, 4.0])
    p = np.diag([0.5, 0.25])
    l = float(np.linalg.eigvalsh(h)[-1])
    mu = float(np.linalg.eigvalsh(h)[0])
    p_eigs = np.linalg.eigvalsh(p)
    beta = l * float(p_eigs[-1])
    alpha = mu * float(p_eigs[0])
    eta = 1.0 / beta
    x0 = np.array([1.0, 1.0])
    x1 = x0 - eta * (p @ h @ x0)
    initial = 0.5 * float(x0 @ h @ x0)
    final = 0.5 * float(x1 @ h @ x1)
    metric_hessian = np.linalg.multi_dot([np.sqrt(p), h, np.sqrt(p)])
    return {
        "H": h.tolist(),
        "P": p.tolist(),
        "L": l,
        "mu": mu,
        "lambda_min_P": float(p_eigs[0]),
        "lambda_max_P": float(p_eigs[-1]),
        "beta_P_conservative": beta,
        "alpha_P_conservative": alpha,
        "step_eta": eta,
        "guaranteed_factor": 1.0 - alpha / beta,
        "eigenvalues_P_half_H_P_half": np.linalg.eigvalsh(metric_hessian).tolist(),
        "x0": x0.tolist(),
        "x1": x1.tolist(),
        "initial_gap": initial,
        "final_gap": final,
        "observed_ratio": final / initial,
    }


def variable_preconditioner_example(steps: int = 1000) -> dict[str, Any]:
    """Nonuniform P_t with harmonic condition ratios and vanishing product."""
    L = 4.0
    mu = 1.0
    product = 1.0
    ratios: list[float] = []
    for t in range(steps):
        q_t = 1.0 / (t + 1.0)
        r_t = 1.0
        eta_t = 1.0 / (L * r_t)
        c_t = mu * q_t / (L * r_t)
        ratios.append(c_t)
        product *= 1.0 - c_t
    return {
        "steps": steps,
        "L": L,
        "mu": mu,
        "eta_t": "1/(L*lambda_max(P_t))=1/4",
        "lambda_min_over_lambda_max_P_t": "1/(t+1)",
        "sum_contraction_increments": float(sum(ratios)),
        "product_of_guaranteed_factors": product,
        "criterion": "sum(mu*lambda_min(P_t)/(L*lambda_max(P_t))) diverges; product tends to zero",
    }


def kronecker_examples() -> dict[str, Any]:
    a = np.diag([1.0, 3.0])
    b = np.diag([1.0, 9.0])
    k = np.kron(a, b)
    b_inv_sqrt = np.diag(1.0 / np.sqrt(np.diag(b)))
    p = np.kron(np.eye(a.shape[0]), b_inv_sqrt)
    p_half = np.kron(np.eye(a.shape[0]), np.diag(np.diag(b) ** (-0.25)))
    s = p_half @ k @ p_half
    gd_ratio = float(np.linalg.eigvalsh(k)[0] / np.linalg.eigvalsh(k)[-1])
    muon_ratio = float(np.linalg.eigvalsh(s)[0] / np.linalg.eigvalsh(s)[-1])

    b_hat = np.diag([1.0, 1.01])
    h_true = np.diag([1.02, 1.0])
    p_approx = np.diag(1.0 / np.sqrt(np.diag(b_hat)))
    p_approx_half = np.diag(np.diag(b_hat) ** (-0.25))
    s_true = p_approx_half @ h_true @ p_approx_half
    approx_gd_ratio = float(np.linalg.eigvalsh(h_true)[0] / np.linalg.eigvalsh(h_true)[-1])
    approx_pre_ratio = float(np.linalg.eigvalsh(s_true)[0] / np.linalg.eigvalsh(s_true)[-1])
    rank_deficient_b = np.diag([1.0, 0.0])
    return {
        "exact_model": {
            "A": a.tolist(),
            "B": b.tolist(),
            "lambda_ratio_A": 1.0 / 3.0,
            "lambda_ratio_B": 1.0 / 9.0,
            "gd_ratio": gd_ratio,
            "preconditioned_ratio": muon_ratio,
            "strict_improvement": muon_ratio > gd_ratio,
            "eigenvalues_H": np.linalg.eigvalsh(k).tolist(),
            "eigenvalues_preconditioned_H": np.linalg.eigvalsh(s).tolist(),
        },
        "approximate_model_counterexample": {
            "B_hat": b_hat.tolist(),
            "H_true": h_true.tolist(),
            "spectral_norm_error": float(np.linalg.norm(h_true - b_hat, ord=2)),
            "gd_ratio": approx_gd_ratio,
            "preconditioned_ratio": approx_pre_ratio,
            "strict_improvement": approx_pre_ratio > approx_gd_ratio,
            "preconditioner_is_not_guaranteed_to_improve": approx_pre_ratio < approx_gd_ratio,
        },
        "rank_deficient_case": {
            "B": rank_deficient_b.tolist(),
            "rank": int(np.linalg.matrix_rank(rank_deficient_b)),
            "dimension": int(rank_deficient_b.shape[0]),
            "positive_definite": bool(np.all(np.linalg.eigvalsh(rank_deficient_b) > 0.0)),
            "inverse_square_root_defined_as_spd": False,
        },
    }


def all_results() -> dict[str, Any]:
    return {
        "package": "Muon Convergence Mathematical Audit",
        "version": "1.0.0",
        "verification_mode": "deterministic synthetic calculations; NumPy eigensolvers",
        "scalar_counterexamples": scalar_counterexamples(),
        "fixed_preconditioner": fixed_preconditioner_example(),
        "variable_preconditioner": variable_preconditioner_example(),
        "kronecker": kronecker_examples(),
    }


def write_results(path: str | Path) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(all_results(), indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    print(json.dumps(all_results(), indent=2, sort_keys=True))
