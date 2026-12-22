# Provenance correction: inherited field order and distinct continuation results

Continuation batch, 2026-10-27 UTC.

## What was corrected

Reading the complete frozen Phase 1 manuscript identified an incorrect new-result attribution in this unit's earlier batches. The mathematical comparisons remain valid. The attribution of the signed envelope theorem as a Phase 2 strengthening is withdrawn.

The authoritative source is:

[Phase 1 unit 3.3.2, fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md)

Frozen repository commit: ad44e35149b82033b1705c47aabe30227b469c73. File blob: 0737ca3d32e3fbb2078b86e61830b2560bdb92c7. The full original was read in this continuation.

In particular it already proves

\[
\operatorname{Cov}_{H}\preceq\operatorname{Cov}_{g},
\qquad H\geq|g|,
\]

with arbitrary signed quadratic directions, using two free auxiliary spins and the fixed-pair fourth-cumulant positive form. It already includes the associated two-terminal conditional covariance order and monotonicity on the positive-field orthant.

The first-batch statement that the two-terminal sign newly closes a Phase 1 gap, and the third-batch statement that the full Loewner order is a new strengthening, must therefore be read with this correction. The earlier published commit subjects and descriptions are preserved as history; this continuation supplies the explicit correction in the affected manuscripts and current status.

## Exact inherited inputs

| Result | Frozen original location | Treatment in this unit |
|---|---|---|
| Fixed-pair form \(D^{ab}(Z,Z)=-\kappa_4(Z,Z,\sigma_a,\sigma_b)\geq0\) for signed \(Z\) | Section 1 | Existing input from DSS on an enlarged ferromagnetic graph |
| Two-pin conditional covariance matrix order | Section 2 | Existing theorem; reconciles the sign question recorded in a different unit |
| Full absolute-field signed Loewner order and positive-field covariance monotonicity | Section 3 | Existing theorem; local conditional-projection formulas and subsequent applications remain recorded |
| Exact tree Gram representation of the fourth form | Section 4 | Existing representation |
| Quantitative rooted signed fourth lower \(-\kappa_4(Z,Z,W,W)\geq2\sum_iw_i(Gw)_i(Gz)_i^2\) | Section 6 | Existing endpoint; finite-strength refinement is developed separately |
| Positive-source fourth-root Minkowski and convolution contraction | Section 7 | Existing endpoint theorem; not counted again through Poisson or Mellin applications |

The cached frontier recorded the stronger two-terminal variance sign as open in unit 3.3.6. That record is compatible with another frozen unit already proving a sufficient theorem. It is a navigation entry, not proof of a globally unresolved claim. The cache remains unchanged and read-only.

A similar reconciliation was already recorded for one-leg transport: [Phase 1 unit 3.3.3, exact-singleton-product-transport.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/exact-singleton-product-transport.md), Theorem 1, proves the odd occurrence-list transport and its critical free-state passage. Its use in the new finite-support Markov bound is an application.

## What remains useful in the earlier session manuscripts

* [non-gaussian-01.md](non-gaussian-01.md) gives the exact disagreement-set law, stochastic domination construction, and its explicit retained-source coefficient application. The underlying covariance and two-terminal sign are inherited. The companion [replica-boundary-moment.md](replica-boundary-moment.md) records its all-even occurrence and symmetrized-pressure consequences.
* [normalization-02.md](normalization-02.md) gives a conditional-linear-residual presentation of the inherited comparison, its local dissipation notation, and summable-source use. Its quartet-supported all-even-order generating-function calculation is a distinct continuation of the earlier sixth-order quartet result. No arbitrary exterior direction or general macroscopic all-order Hessian is thereby proved.
* [retained-response-02.md](retained-response-02.md) preserves the actual conditional-variance remainder and pays full-observation-strength errors. Its application to the original cubic grid and to the concurrent record construction keeps its stated hypotheses.
* [symmetry-02.md](symmetry-02.md) and [scale-pressure-02.md](scale-pressure-02.md) use the inherited matrix order to construct actual defect angle measures and derive the original Poisson-source differential identities. Those geometric and scale calculations retain their content; the positive matrix input is correctly credited.

No mathematical withdrawal of these derived identities is implied by the attribution correction. Their author-proof status, scopes, and open limiting assumptions remain explicit.

## Distinct developments in this continuation

### Magnetic inverse and finite-strength signed loss

[magnetic-inverse-01.md](magnetic-inverse-01.md) derives an exact conditional-covariance remainder for \(\partial_{h_i}C_h^{-1}\). It proves the corrected-inverse monotonicity and the explicit finite-field resolvent

\[
C_h\preceq
\left(G^{-1}+\operatorname{diag}(\sinh^2h_i)\right)^{-1}.
\]

Its source-sensitive form gives

\[
\operatorname{Var}_0Z-\operatorname{Var}_{tw}Z
\geq
\frac{t^2}{1+\frac32Vt^2}
\sum_iw_i(Gw)_i(Gz)_i^2.
\]

The zero-strength fourth-form limit is inherited; the recorded development is the finite-strength bound, exact remainder, and its quantitative fractional-Hessian insertion. The earlier [thermal inverse flow](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-3/work/native-scale-comparison.md) is separately credited.

### Complementary Mellin range

[normalization-03.md](normalization-03.md) constructs

\[
F_p(w)=\frac1{c_p}\int_0^\infty
\left(\frac{Vt^2}{2}-\log Ee^{tW_w}\right)t^{-p-1}\,dt,
\quad 2<p<4,
\]

and its exact signed magnetic covariance-gap Hessian, source stability, smoothing production, and uniformly controlled strength tails. Frozen [unit 3.3.8, pressure-mellin-flow-batch-06.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/pressure-mellin-flow-batch-06.md) already develops an unsubtracted-pressure Mellin construction for \(1<p<2\); the complementary subtraction and open parameter range are explicitly distinguished. The fourth-root endpoint is inherited.

### A genuine tree response theorem

[retained-response-03.md](retained-response-03.md) proves \(\operatorname{Var}(m_t)\leq t^2A/8\) for a positive source on one edge of a tree, with the original signal and actual Gaussian overlap output law. Its cut density retains the reciprocal normalization. The result extends through exact one-terminal source decorations when observations remain on the tree core. The reduction for one-terminal components and the odd-channel signal lower are inherited; the finite-strength source-sensitive even-response estimate is the development.

### Actual-model obstructions for defect angular mechanisms

[symmetry-03.md](symmetry-03.md) gives an exact four-chain failure of reflection positivity for the instantaneous, integrated, and fourth-order covariance-loss kernels, including genuine Poisson source weights. It also gives a fixed two-spin Poisson model whose angular selection error changes sign with source strength. These statements identify failed universal mechanisms; they are not counterexamples to the original infinite homogeneous critical cubic lattice.

## Research status after the correction

All work remains inside the assigned session-1 unit. Frozen sources and other units were read only. The correction followed a concrete source overlap encountered in exploration; no new independent review round was commissioned.

The original conjunction remains open. In particular, none of the inherited or new finite-strength inequalities supplies a positive macroscopic fourth-defect floor, the specified fixed exponent and amplitude, all-real-mesh full-sequence convergence, or the complete conformal Ward hierarchy.
