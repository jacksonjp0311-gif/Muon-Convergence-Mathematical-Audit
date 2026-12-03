# Muon Convergence: Independent Mathematical Audit

**James Paul Jackson · Research audit v1.0.0 · 3 December 2026**

An independent proof audit of the convergence section in Nguyen et al., *Spectral Flattening Is All Muon Needs* (arXiv:2605.13079v1). The package gives exact counterexamples to Lemma 1(i), Lemma 1(ii), and the stated one-step implication of Theorem 4; identifies the global-curvature gap in Appendix A.5; proves conservative fixed- and variable-preconditioner rates; and separates the exact Kronecker result in Theorem 5 from its approximate-curvature interpretation.

## Result

The proposed scalar objective is globally (3/2)-smooth and (1/2)-strongly convex, hence satisfies the paper's PL convention. At (x=\pi), the prescribed local step maps (\pi\) to (-\pi) at unchanged positive loss, despite a claimed one-step contraction factor of zero. At (x=2\pi), the stated preconditioned PL inequality is violated. These findings concern the proof and its stated generality. They do not claim that Muon itself fails or that the paper's empirical results are false.

For fixed (P\succ0), global Euclidean (L)-smoothness and (\mu)-PL imply the conservative metric constants (L\lambda_{\max}(P)) and (\mu\lambda_{\min}(P)). For variable (P_t\succ0), the package derives a per-step contraction and product criterion without assuming uniform conditioning. Theorem 5's strict ratio improvement is correct for an exact, full-rank Kronecker model with anisotropic (B); an unquantified approximation does not guarantee it.

## Contents

| Path | Purpose |
| --- | --- |
| `WHITE_PAPER_v1.0.0.md` | Complete proof audit, corrected theorems, severity and scope |
| `WHITE_PAPER_v1.0.0.pdf` | Typeset PDF with the counterexample figure |
| `src/muon_audit.py` | Deterministic scalar, metric, and Kronecker calculations |
| `tests/test_audit.py` | Nine deterministic unit tests |
| `results/synthetic_verification.json` | Raw numerical values for every synthetic check |
| `results/TEST_OUTPUT.txt` | Captured test run |
| `figures/scalar_counterexample.png` | Plot of the failed global quadratic model and unchanged-loss step |
| `SOURCES.md` | Primary-source bibliography, version/venue check, prior-art assessment |
| `PROVENANCE.md` | Source snapshot, environment, commands, and reproducibility notes |
| `SHA256SUMS.txt` | SHA-256 manifest for package files (excluding the manifest itself) |
| `CHANGELOG.md` | Version history |
| `PUBLISHING_HANDOFF.md` | Exact GitHub setup and push steps if repository creation is done manually |

## Reproduce

From this directory in PowerShell:

```powershell
python scripts/build_artifacts.py
python -m unittest discover -s tests -v
python scripts/finalize.py
```

The scripts use fixed inputs and no random sampling. NumPy is used only for small deterministic matrix calculations. Numerical comparisons use tolerances; last-bit floating-point output can vary across library builds.

## Source status at audit date

The arXiv record showed only v1 on 3 December 2026. The exact-title/identifier searches did not locate a dedicated erratum or correction, and I found no primary venue record establishing peer review for this paper. See `SOURCES.md` for scope and links. This is not a claim that no notice exists outside the public sources searched. Public-engagement claims are unverified and are not used as evidence.

## Severity and limits

**Severity: high for the unconditional mathematical convergence claim based on Lemma 1 and Theorem 4; limited to that proof scope.** The scalar witnesses establish the failure of those stated inequalities. They do not test Muon training or negate empirical results. The corrected results are standard sufficient conditions for positive-definite preconditioned gradient descent, not a novelty claim and not a full analysis of momentum, stochasticity, approximate polar factors, or nonconvex neural-network training.

## Publication

The complete v1.0.0 audit is published in this repository. The original handoff is retained in `PUBLISHING_HANDOFF.md` as a historical record. All nine deterministic tests and the original 17-file manifest were verified before publication. No third-party paper PDF or model weights are included.

[Read the white paper (PDF)](WHITE_PAPER_v1.0.0.pdf) · [Primary source](https://arxiv.org/abs/2605.13079v1) · [Raw verification](results/synthetic_verification.json)

## Citation

Jackson, James Paul. *Independent Mathematical Audit of Muon Convergence Theory*. Version 1.0.0, 3 December 2026. See `CITATION.cff` and the PDF.
