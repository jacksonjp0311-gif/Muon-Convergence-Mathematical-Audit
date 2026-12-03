# Provenance and reproducibility

## Source snapshot

- Target: Nguyen et al., arXiv:2605.13079v1, available at <https://arxiv.org/html/2605.13079v1>.
- Version check: arXiv abstract/submission history checked 3 December 2026; only v1 was listed.
- No target-paper source bundle or PDF is redistributed in this package. The title, authors, version, equations under review, and short factual descriptions are identified with a direct citation in the white paper and `SOURCES.md`.
- No dedicated correction was located in the public searches described in `SOURCES.md`.

## Computational provenance

- Runtime observed during package creation: Python 3.12.10, NumPy 2.5.4, Matplotlib 3.11.2, ReportLab 4.5.1.
- Inputs are fixed scalar formulas and explicit diagonal matrices. No random generator, dataset, model checkpoint, network access, or training run is used by the synthetic verification.
- The scalar proof is exact algebra. Floating-point code checks the same identities numerically with tolerances.
- The matrix calculations are small eigendecompositions of explicit symmetric matrices. The approximate-model example is a constructed counterexample, not a sample from training.
- The PDF and figure are generated locally from the included Markdown and scripts.

## Reproduction commands

From the package root:

```powershell
python scripts/build_artifacts.py
python -m unittest discover -s tests -v
python scripts/finalize.py
```

`build_artifacts.py` regenerates the raw JSON and figure and converts the Markdown white paper to PDF. The test suite is run separately so its console output can be retained in `results/TEST_OUTPUT.txt`. `finalize.py` writes SHA-256 checksums for every package file except the checksum manifest itself.

## Determinism notes

The test inputs and branch choices are deterministic. Floating-point JSON may differ in the last few bits across Python/NumPy/BLAS versions, so tests assert mathematical identities with explicit tolerances. PDF metadata and compressed image bytes may vary if regeneration uses a different toolchain; the manifest verifies the exact delivered artifacts rather than promising byte-identical builds across all environments.
