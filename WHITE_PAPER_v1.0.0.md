# Independent Mathematical Audit of Muon Convergence Theory

**Author:** James Paul Jackson  
**Version:** 1.0.0  
**Audit date:** 3 December 2026  
**Primary source audited:** Nguyen et al., *Spectral Flattening Is All Muon Needs: How Orthogonalization Controls Learning Rate and Convergence*, arXiv:2605.13079v1.

## Abstract

This audit checks the global convergence argument in Nguyen et al. against an explicit one-dimensional, globally smooth, strongly convex objective. The proposed scalar witnesses at (x=\pi) and (x=2\pi) are valid: they violate Lemma 1(i) and Lemma 1(ii), respectively. At (x=\pi), the local constants prescribed by that lemma give a step of (2\pi), which maps (\pi) to (-\pi) without changing the strictly positive objective value, while Theorem 4's stated factor is zero. The failure is in promoting pointwise Hessian eigenvalues to global relative-smoothness and relative-PL constants; Appendix A.5 makes that promotion after replacing Taylor's formula by an approximation.

The audit supplies a corrected result. For a fixed positive-definite preconditioner (P), global Euclidean (L)-smoothness and a global Euclidean (\mu)-PL inequality imply relative constants (L\lambda_{\max}(P)) and (\mu\lambda_{\min}(P)), and hence a valid linear rate for the preconditioned step. For a changing (P_t), the rate is a product of step-specific contractions; convergence follows when the accumulated contraction diverges. Theorem 5's spectral comparison is algebraically correct for an exact, full-rank Kronecker model. Its strict advantage is conditional on genuine anisotropy and is not automatically stable under an unquantified curvature approximation.

**Scope:** This is a mathematical audit of stated lemmas and rate arguments. It does not claim that Muon itself fails, that the reported experiments are false, or that the corrected preconditioned-gradient theorem is new.

## Executive assessment

- **Lemma 1(i): rejected as stated.** The proposed (x=\pi, x'=0) witness violates the claimed global upper model.
- **Lemma 1(ii): rejected as stated.** The proposed (x=2\pi) witness violates the claimed global preconditioned PL inequality.
- **Theorem 4: its stated guarantee does not follow and is false under the paper's stated use of the pointwise constants.** The (x=\pi) step preserves positive loss although the claimed one-step factor is zero.
- **Appendix A.5: proof gap identified.** A second-order Taylor expansion at one point is local. Replacing the remainder by “approximately zero” cannot establish an inequality for every (W'); the Hessian at the base point is not a global curvature bound.
- **Theorem 5: conditional algebra is correct.** For exact (H=A\otimes B\succ0) and (P=I\otimes B^{-1/2}\succ0), the ratio improves strictly exactly when (B) is anisotropic. With (H\approx A\otimes B), strict improvement requires a quantitative error bound and margin; it does not follow from approximation alone.
- **Severity:** high for the unconditional mathematical convergence claim built on Lemma 1 and Theorem 4; limited to that proof scope. This does not overturn practical evidence or establish failure of Muon as an optimizer.

## 1. Source, notation, and status

The audited source is the arXiv HTML/PDF record identified as version 1, submitted 13 May 2026 [S1]. As checked on 3 December 2026, the arXiv submission history lists only v1. I found no dedicated erratum or correction in the exact-title and identifier searches recorded in `SOURCES.md`. I also found no primary conference or journal record establishing a peer-reviewed publication for this particular paper; therefore this audit labels it an arXiv preprint and does not infer a venue acceptance. This is a search-limited status statement, not proof that no private or newly posted notice exists.

The paper defines the idealized, no-momentum update using the exact polar factor. In vector form it writes (w^+=w-\eta P g), with (P=I_n\otimes(GG^\top)^{-1/2}). Its Lemma 1 uses (\tilde\beta=\lambda_{\max}(PH)) and (\tilde\alpha=\lambda_{\min}(PH)), where (H) is the Hessian at the current point. When (P,H\succ0), (PH) is generally not symmetric but is similar to the symmetric matrix (P^{1/2}HP^{1/2}); its eigenvalues are real and positive. The scalar case removes this matrix-ordering issue.

The exact inverse square root requires (GG^\top\succ0), equivalently full row rank of (G). At zero gradient it is undefined. Momentum and finite-step Newton–Schulz implementations add further distinctions from the idealized preconditioned-gradient update used in this convergence section.

## 2. Scalar objective and global hypotheses

Consider

\[
f(x)=\frac{x^2}{2}+\frac{1-\cos x}{2},\qquad
f'(x)=x+\frac{\sin x}{2},\qquad
f''(x)=1+\frac{\cos x}{2}.
\]

Since (-1\le\cos x\le1),

\[
\frac12\le f''(x)\le\frac32\quad\text{for every }x\in\mathbb R.
\]

Thus (f) is globally (L=3/2)-smooth and globally (\mu=1/2)-strongly convex. Also (f'(0)=0), so strict convexity makes (x^*=0) its unique minimizer and (f^*=0). Strong convexity implies the PL inequality in the paper's convention,

\[
\frac12|f'(x)|^2\ge\frac12\bigl(f(x)-f^*\bigr).
\]

For (f'(x)\ne0), the one-dimensional specialization of the paper's preconditioner is (P=1/|f'(x)|>0). The pointwise preconditioned curvature is (PH=f''(x)/|f'(x)|).

## 3. Counterexample checks

### Finding 1 — Lemma 1(i) at (x=\pi)

At (x=\pi),

\[
f'(\pi)=\pi,\qquad f''(\pi)=\frac12,\qquad
P=\frac1\pi,\qquad \tilde\beta=PH=\frac1{2\pi}.
\]

Set (x'=0), so (d=x'-x=-\pi). The left side of the proposed inequality is (f(0)=0). Its right side is

\[
f(\pi)+f'(\pi)d+\frac{\tilde\beta}{2}d^2P^{-1}
=\left(\frac{\pi^2}{2}+1\right)-\pi^2+\frac{\pi^2}{4}
=1-\frac{\pi^2}{4}<0.
\]

It therefore asserts (0\le1-\pi^2/4), which is false. This is an exact counterexample to Lemma 1(i)'s global inequality, not a numerical-rounding issue.

### Finding 2 — Lemma 1(ii) at (x=2\pi)

At (x=2\pi),

\[
f'(2\pi)=2\pi,\qquad f''(2\pi)=\frac32,\qquad
P=\frac1{2\pi},\qquad \tilde\alpha=PH=\frac3{4\pi}.
\]

Here (f(2\pi)-f^*=2\pi^2), while

\[
\frac12|f'(2\pi)|_P^2
=\frac12 P|f'(2\pi)|^2=\pi,
\qquad
\tilde\alpha\bigl(f(2\pi)-f^*\bigr)=\frac{3\pi}{2}.
\]

The proposed inequality would require (\pi\ge3\pi/2), which is false. This is an exact counterexample to Lemma 1(ii)'s global preconditioned PL inequality.

### Finding 3 — Theorem 4 at (x=\pi)

At (x=\pi), the scalar pointwise constants coincide:

\[
\tilde\alpha=\tilde\beta=\frac1{2\pi},\qquad \eta=1/\tilde\beta=2\pi.
\]

The prescribed update gives

\[
x^+=x-\eta P f'(x)=\pi-(2\pi)(1/\pi)(\pi)=-\pi.
\]

Since (f(-\pi)=f(\pi)=\pi^2/2+1>0), the actual gap is unchanged. But the claimed one-step factor is (1-\tilde\alpha/\tilde\beta=0), which predicts (f(x^+)-f^*=0). The stated guarantee is contradicted.

The objective satisfies the paper's global Euclidean smoothness and PL assumptions with valid constants (L=3/2) and (\mu=1/2). What fails is the additional inference that the **pointwise** values (PH(x)) supply global relative-smoothness and relative-PL constants for the preconditioned update.

![Exact scalar counterexample: the local quadratic model at pi falls below f(0), and the prescribed update maps pi to minus pi with unchanged positive loss.](figures/scalar_counterexample.png)

## 4. Appendix A.5: the invalid global step

For a twice differentiable objective, Taylor's formula along the segment from (w) to (w') is

\[
f(w')=f(w)+\nabla f(w)^\top d+
\int_0^1(1-s)\,d^\top\nabla^2f(w+sd)d\,ds,
\qquad d=w'-w.
\]

Equivalently, the second-order expansion with Hessian (H(w)) has a remainder (o(\|d\|^2)) only as (d\to0). The remainder has no globally valid sign and need not be negligible for a distant (w'). Appendix A.5 changes that expansion to an approximate quadratic and then applies the eigenvalue bound for (P^{1/2}H(w)P^{1/2}) as if it bounded the integral curvature along every segment. The scalar example shows it does not.

The same locality error affects both directions used in A.5:

1. **Upper model:** a local maximum eigenvalue at (w) does not upper-bound curvature at (w+sd) for all (s\in[0,1]), so it cannot establish the global relative-smoothness inequality in Lemma 1(i).
2. **Lower model / PL:** a local minimum eigenvalue at (w) does not lower-bound curvature along the segment from (w) to a minimizer. The proof's strong-convexity-style comparison with (w^*), and hence the claimed PL inequality, needs a global lower-curvature assumption or a direct global PL hypothesis.

For a (C^2) function on a convex domain and a **fixed** (P\succ0), a sufficient global relative-smoothness constant is

\[
\beta_P=\sup_{z\in\mathcal D}
\lambda_{\max}\!\left(P^{1/2}\nabla^2 f(z)P^{1/2}\right).
\]

A sufficient relative strong-convexity constant is the corresponding infimum of the minimum eigenvalue. These are domain-wide quantities. A global relative PL constant may instead be defined directly by the gap ratio; it need not equal a Hessian eigenvalue.

## 5. Corrected preconditioned-gradient theorem

### Theorem 1 — fixed positive-definite preconditioner

Let (f:\mathbb R^d\to\mathbb R) be differentiable, bounded below with minimum (f^*), globally (L)-smooth, and satisfy the global PL inequality

\[
\frac12\|\nabla f(x)\|^2\ge\mu\bigl(f(x)-f^*\bigr)
\quad\text{for all }x,
\]

for constants (L>0,\mu>0). Let (P\succ0) be fixed and set (x^+=x-\eta P\nabla f(x)). Then the global (P^{-1})-relative-smoothness and (P)-PL constants

\[
\beta_P=L\lambda_{\max}(P),\qquad
\alpha_P=\mu\lambda_{\min}(P)
\]

are valid. With (\eta=1/\beta_P),

\[
f(x^+)-f^*\le
\left(1-\frac{\mu\lambda_{\min}(P)}{L\lambda_{\max}(P)}\right)
\bigl(f(x)-f^*\bigr).
\]

**Proof.** For any displacement (d), Euclidean smoothness and (P\succ0) give

\[
\begin{aligned}
f(x+d)&\le f(x)+\nabla f(x)^\top d+\frac L2\|d\|^2\\
&\le f(x)+\nabla f(x)^\top d+
\frac{L\lambda_{\max}(P)}2\,d^\top P^{-1}d,
\end{aligned}
\]

because (\|d\|^2\le\lambda_{\max}(P)d^\top P^{-1}d). Also

\[
\frac12\|\nabla f(x)\|_P^2
=\frac12\nabla f(x)^\top P\nabla f(x)
\ge\frac{\lambda_{\min}(P)}2\|\nabla f(x)\|^2
\ge\mu\lambda_{\min}(P)(f(x)-f^*).
\]

Substitute (d=-\eta P\nabla f(x)) into the first inequality. At (\eta=1/\beta_P), the decrease is at least (\|\nabla f(x)\|_P^2/(2\beta_P)). The second inequality yields the claimed factor. \(\square\)

The constants are conservative: the exact fixed-metric smoothness constant can be smaller than (L\lambda_{\max}(P)). When (f) is twice differentiable, the generalized eigenvalue supremum above is the sharper relative-smoothness quantity.

### Theorem 2 — variable positive-definite preconditioners, without uniform bounds

Assume the same global Euclidean (L)-smoothness and (\mu)-PL conditions, with (0<\mu\le L). At step (t), choose any finite (P_t\succ0), set (m_t=\lambda_{\min}(P_t)), (M_t=\lambda_{\max}(P_t)), and use

\[
x_{t+1}=x_t-\eta_tP_t\nabla f(x_t),\qquad
\eta_t=\frac1{LM_t}.
\]

Then, writing (F_t=f(x_t)-f^*\),

\[
F_{t+1}\le
\left(1-\frac{\mu m_t}{LM_t}\right)F_t,
\qquad
F_T\le F_0\prod_{t=0}^{T-1}
\left(1-\frac{\mu m_t}{LM_t}\right).
\]

No uniform lower bound on (m_t/M_t) is assumed. A sufficient condition for (F_T\to0) is

\[
\sum_{t=0}^{\infty}\frac{\mu m_t}{LM_t}=\infty,
\]

since (0<\mu m_t/(LM_t)\le1) when (\mu\le L). If the sum is finite, this bound alone does not establish convergence.

**Proof.** Let (g_t=\nabla f(x_t)). The descent lemma and (P_t^2\preceq M_tP_t) yield

\[
f(x_{t+1})\le f(x_t)-\eta_tg_t^\top P_tg_t+
\frac{L\eta_t^2}{2}g_t^\top P_t^2g_t
\le f(x_t)-\eta_t\left(1-\frac{L\eta_tM_t}{2}\right)g_t^\top P_tg_t.
\]

For (\eta_t=1/(LM_t)), the coefficient is (\eta_t/2). Since (g_t^\top P_tg_t\ge m_t\|g_t\|^2\ge2\mu m_tF_t), the one-step bound follows. Iterating gives the product. The divergence condition forces the product to zero by (1-u\le e^{-u}). \(\square\)

More generally, if a state-dependent (P_t\succ0) has a valid step-specific relative-smoothness inequality with constant (\beta_t) and a valid preconditioned PL inequality with constant (0<\alpha_t\le\beta_t), then the step (\eta_t=1/\beta_t) gives (F_{t+1}\le(1-\alpha_t/\beta_t)F_t). The inequality must hold for the actual step (or globally for all displacements), and the PL bound must hold at each iterate. The product (\prod_t(1-\alpha_t/\beta_t)), rather than a single pointwise ratio, is the correct nonuniform statement.

### Application to the Muon-style (P_t)

These results apply to (P_t=I\otimes(G_tG_t^\top)^{-1/2}) only when that matrix is finite and positive definite. At a zero gradient, it is undefined; with rank-deficient (G_t), the exact inverse square root is also undefined. A damped inverse square root gives a different (P_t) whose eigenvalue bounds must be used. A pseudoinverse is positive semidefinite rather than positive definite and requires a separate range-space theorem, including invariance and objective-gap conditions on the nullspace. Thus the standard theorem does not silently cover these cases.

## 6. Theorem 5 — exact Kronecker model versus approximation

Let (A\succ0), (B\succ0), (H=A\otimes B), and (P=I\otimes B^{-1/2}\succ0). The eigenvalues of a Kronecker product are pairwise products, so

\[
\rho_{\rm GD}:=\frac{\lambda_{\min}(H)}{\lambda_{\max}(H)}
=\underbrace{\frac{\lambda_{\min}(A)}{\lambda_{\max}(A)}}_{\kappa_A}
\underbrace{\frac{\lambda_{\min}(B)}{\lambda_{\max}(B)}}_{\kappa_B},
\]

and (P^{1/2}HP^{1/2}=A\otimes B^{1/2}), hence

\[
\rho_P:=\frac{\lambda_{\min}(P^{1/2}HP^{1/2})}
{\lambda_{\max}(P^{1/2}HP^{1/2})}
=\kappa_A\sqrt{\kappa_B}.
\]

Because (0<\kappa_B\le1), (\rho_P\ge\rho_{\rm GD}), with strict inequality exactly when (B) is anisotropic ((\lambda_{\min}(B)<\lambda_{\max}(B))). If these ratios are valid global PL-to-smoothness ratios for the objective, the corresponding linear factors (1-\rho) are strictly ordered in the favorable direction. For an exact quadratic with Hessian (H), this condition is satisfied. A local Hessian or a local K-FAC surrogate does not by itself supply global constants.

### Rank and approximation qualifications

In the paper's application, (B=GG^\top). Positive definiteness requires full row rank of (G\in\mathbb R^{m\times n}), which in particular requires (m\le n). For (A=X^\top X\succ0), (X) must have full column rank. If either factor is singular, the minimum eigenvalue is zero, the inverse square root used in (P) is undefined as an SPD inverse, and the strict positive-definite rate comparison does not apply. Damping or a pseudoinverse changes the matrix and assumptions and must be analyzed separately.

The paper states (H\approx A\otimes B), but its displayed factorization and eigenvalue identities are exact identities for the surrogate (\widehat H=A\otimes B). They are not identities for a general true Hessian (H=\widehat H+E). Approximation alone does not preserve the strict ordering. A useful sufficient robustness test is to set (K=\widehat H), (S_0=P^{1/2}KP^{1/2}), (\epsilon=\|E\|_2), and (\delta=\|P^{1/2}EP^{1/2}\|_2). When (\epsilon<\lambda_{\max}(K)), (\delta<\lambda_{\min}(S_0)), and

\[
\frac{\lambda_{\min}(S_0)-\delta}
{\lambda_{\max}(S_0)+\delta}
>
\frac{\lambda_{\min}(K)+\epsilon}
{\lambda_{\max}(K)-\epsilon},
\]

Weyl's eigenvalue perturbation bounds certify (\rho_P(H)>\rho_{\rm GD}(H)). Without a quantified error/margin, strict improvement is not established. A deterministic near-model check in `results/synthetic_verification.json` has (\widehat H=\operatorname{diag}(1,1.01)), (H=\operatorname{diag}(1.02,1)), and spectral error (0.02); the approximate-factor preconditioned ratio is smaller than the unpreconditioned ratio. This illustrates that closeness in absolute norm alone need not protect a small exact-model margin.

Finally, Theorem 5 is a spectral comparison at the modeled curvature. To turn it into a trajectory-wide convergence claim, the smoothness and PL constants, the rank conditions, and the factorization or perturbation bounds must remain valid along the iterates. For gradient-dependent (P_t), the nonuniform product theorem above is the applicable form.

## 7. Prior art and novelty boundary

This audit's corrected result is a direct application of standard descent-lemma and PL reasoning after changing coordinates / bounding the metric. It is not presented as a novel theorem. The literature already contains analyses of Muon's non-Euclidean trust-region interpretation, preconditioning benefits of spectral orthogonalization, and convergence for practical Newton–Schulz variants [S2–S5]. Relative smoothness and geometry-dependent first-order analysis also predate this optimizer literature [S6]. Those works are not interchangeable with the target paper's particular claims, but they rule out framing this audit as the first general convergence theory for Muon or for preconditioned gradient methods.

The independent search did not identify a correction to the target paper. It did identify substantial related theory, including an ICLR 2026 paper analyzing Muon with practical Newton–Schulz orthogonalization [S3]. The target paper remains distinct in its spectral-flattening explanation and K-FAC convergence-factor comparison. This audit addresses a proof-validity issue in the latter global argument; it does not adjudicate the novelty of the paper's other contributions.

## 8. Deterministic verification and reproducibility

`src/muon_audit.py` computes the scalar witnesses, a fixed-(P) quadratic example, a nonuniform (P_t) product, an exact full-rank Kronecker example, an approximate-factorization counterexample, and a rank-deficient case. `tests/test_audit.py` contains nine deterministic unit tests. `results/synthetic_verification.json` stores the raw computed values, `results/TEST_OUTPUT.txt` stores the test run, and `figures/scalar_counterexample.png` visualizes the scalar witness. No stochastic sampling or training runs are used. The scripts and dependency versions are recorded in `PROVENANCE.md`.

Reproduce from the package root:

```powershell
python scripts/build_artifacts.py
python -m unittest discover -s tests -v
python scripts/finalize.py
```

## 9. Limitations and conclusion

The counterexamples refute the cited global inequalities and the theorem that depends on them as stated. They do not demonstrate that every step-size rule, damping choice, restricted-domain argument, approximate polar update, or practical Muon implementation fails. They do not test or invalidate the empirical experiments. The fixed- and variable-preconditioner results provide standard sufficient conditions; they may be conservative and are not an analysis of momentum, stochastic gradients, finite Newton–Schulz error, or nonconvex training.

The decisive correction is to replace pointwise Hessian eigenvalues with valid global or trajectory-wide curvature/PL bounds. Under those bounds, positive-definite preconditioned gradient descent has a clean rate. The exact Kronecker comparison is also sound within its full-rank model, but approximation and changing curvature require explicit control. These are mathematical scope corrections, not a verdict on Muon's practical value.

## References

Full source links, version checks, search notes, and access-date qualifications are in [`SOURCES.md`](SOURCES.md). The target source is [S1]. Closest Muon theory and classical relative-smoothness references are [S2]–[S6].
