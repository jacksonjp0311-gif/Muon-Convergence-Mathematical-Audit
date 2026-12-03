# Sources and prior-art audit

**Checked:** 3 December 2026 (America/New_York; web record crawls current on this date). Primary source pages are preferred. Search absence is reported as “not located,” never as proof of nonexistence.

## Target paper and version / correction status

**[S1]** Tien-Phat Nguyen, Truong Nguyen, Minh-Phuc Truong, Tuc Nguyen, James Bailey, and Trung Le. “Spectral Flattening Is All Muon Needs: How Orthogonalization Controls Learning Rate and Convergence.” [arXiv:2605.13079](https://arxiv.org/abs/2605.13079), submitted 13 May 2026. Audited text: [v1 HTML](https://arxiv.org/html/2605.13079v1). The arXiv submission-history panel lists v1 only. The canonical audit copy was the linked v1 text; the package does not redistribute the paper source or PDF.

The arXiv abstract page and v1 HTML were checked directly. The record identifies the v1 version and does not display a journal reference or conference citation. Exact-title and identifier searches for “erratum,” “correction,” “revised,” and later versions did not locate a dedicated correction. Exact-title searches of the official OpenReview and NeurIPS domains did not locate a venue page. **Status conclusion:** the public record located for this audit is an arXiv preprint; peer-reviewed publication/acceptance was not verified as of the audit date. No dedicated erratum was located. These bounded findings do not rule out a notice posted elsewhere or after the audit date.

No reliable source was found to support a quantitative claim of “high public engagement.” Engagement is unverified and has no role in the mathematical assessment.

## Closest Muon and orthogonalization theory located

**[S2]** Jianhao Ma, Yu Huang, Yuejie Chi, and Yuxin Chen. “Preconditioning Benefits of Spectral Orthogonalization in Muon.” [arXiv:2601.13474](https://arxiv.org/abs/2601.13474), submitted January 2026. This is prior work on the preconditioning interpretation and convergence behavior in matrix factorization and linear-transformer in-context learning. Its existence means the broad idea that spectral orthogonalization has preconditioning benefits is not unique to the target paper. The model classes and proof techniques differ from the target's K-FAC ratio calculation.

**[S3]** Gyu Yeol Kim and Min-hwan Oh. “Convergence of Muon with Newton–Schulz.” [ICLR 2026 proceedings page](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4c0129f1f7a036af5ed2409f1f9f8131-Abstract-Conference.html); [OpenReview PDF](https://openreview.net/pdf?id=lJSfxtLpLm). This peer-reviewed conference paper studies practical momentum orthogonalization with a finite number of Newton–Schulz steps and proves convergence guarantees under its assumptions. It is not the same claim as Lemma 1/Theorem 4 here, but it is a direct warning against framing this package as the first convergence analysis of Muon.

**[S4]** Dmitry Kovalev. “Understanding Gradient Orthogonalization for Deep Learning via Non-Euclidean Trust-Region Optimization.” [arXiv:2503.12645](https://arxiv.org/abs/2503.12645). This work interprets orthogonalized-gradient updates through a non-Euclidean trust-region lens and develops a stochastic method with momentum that includes Muon as a special case. It is relevant prior theory, though its focus is different from a PL rate under the target's local K-FAC curvature model.

## Classical geometry and preconditioning references

**[S5]** Haihao Lu, Robert M. Freund, and Yurii Nesterov. “Relatively-Smooth Convex Optimization by First-Order Methods, and Applications.” *SIAM Journal on Optimization* 28(1), 333–354 (2018). [SIAM record](https://epubs.siam.org/doi/abs/10.1137/16M1099546); [arXiv:1610.05708](https://arxiv.org/abs/1610.05708). Establishes a broad geometry-dependent smoothness framework; the audit's fixed-metric inequality is the quadratic-metric specialization needed here.

**[S6]** “Dual Space Preconditioning for Gradient Descent.” *SIAM Journal on Optimization* 31(1) (2021). [SIAM record](https://epubs.siam.org/doi/10.1137/19M130858X); [Oxford repository record](https://ora.ox.ac.uk/objects/uuid:d8afa7a6-7e95-4e67-834f-16a643ca01c4). This analyzes generalized preconditioning through relative smoothness in dual geometry, reinforcing that preconditioner-aware global assumptions are standard tools rather than a novel theorem here.

## Search method and boundaries

Searches used exact title and arXiv identifier queries, direct arXiv pages, OpenReview/NeurIPS domain queries, and literature searches for Muon convergence, spectral orthogonalization, preconditioned gradient descent, and relative smoothness. The target's v1 HTML was read at Sections 3–4 and Appendices A.4–A.8. Official arXiv/ICLR/SIAM sources were preferred for bibliographic assertions. Search engines can miss results; the audit's negative status findings are limited accordingly.

The corrected fixed- and variable-preconditioner estimates are derived in this package from the classical descent lemma and PL definition. No claim is made that these estimates are novel or that the targeted paper is the first, last, or only Muon convergence analysis.
