# Direction 3 — Current status

Updated: 2026-10-31 (Asia/Shanghai; 2026-10-30 UTC). Unit: `critical-3d-ising-conformal-limit-phase-2-session-3`.

**Latest addition:** sharp first-contact comparison, relative three-marker dispersion, radial fragmentation and quantitative whole-time concentration are recorded in the final section. Concurrent recovery and EC/QC are preserved below.

**The original problem is not solved.** This continuation establishes endpoint-preserving response-clock transport and quenched marked space-time concentration, and recovers the preceding eleventh batch. The mathematical results remain author derivations, not independently verified results or literature-priority claims.

## Publication recovery

At continuation start, remote main was `976572e071455ab92ea5c0dc8cb0996f9274673a`. The previously reported commit `d1222649e652ac2b05b07082e4b1ba0ae03f0d53` existed but was not an ancestor of main. Their merge base was `2ae319ca889d8d4f64a4018440ce21c58a08e345`; the comparison was 37 commits ahead and one behind. The preceding conversational claim that d1222649 had been published to main was incorrect.

This batch restores its four manuscripts using their original blobs: [history-source-incidence.md](../work/history-source-incidence.md), [native-intermediate-geometry.md](../work/native-intermediate-geometry.md), [pin-formation-profile.md](../work/pin-formation-profile.md), and [response-spatial-screening.md](../work/response-spatial-screening.md). Recovery is not independent verification or a new mathematical result.

The proof content was prepared against `main@7e25f32cca0c7ca3ae544f35f52f77f0015fc45a`. Publication uses a refreshed main parent, preserving intervening commits; the actual final parent and publication status are determined by the merge commit and checked branch ref, not by creation of a commit object alone. The earlier recovery/publication objects `11146e31` and `ff8c04f0` were not successfully attached to main after it advanced.

Two exact archives preserve the complete historical ledger and concurrent annotations:

- [status-batch-11.md](status-batch-11.md): d1222649's intended status, original blob `9150242e02919762cdfe3fe277484d1df415289a`; complete first-through-eleventh-batch theorem map, S-equation references, source ledger and failure boundaries.
- [status-before-recovery.md](status-before-recovery.md): main's status at 7e25f32c, blob `b225a7f8c957d083aadebc5eddc81c5c9e9c89dc`, retained exactly.

The newer [weighted-pin-occupation-obstruction.md](../work/weighted-pin-occupation-obstruction.md) and [history-source-incidence-criterion.md](../work/history-source-incidence-criterion.md) are preserved unchanged. The latter's finite criterion is compatible with restored SI. Its stated missing source-square input is supplied by restored NI8--NI11: `E sum_j s_j^2 <= C_f eta_R` along the actual original-source deletion history. This recovers an existing asymptotic proof; it does not prove a positive single-component amplitude.

## Fixed object

The model remains the prescribed critical nearest-neighbor Ising infinite-volume free state on Z^3. For fixed nonzero nonnegative compact smooth f, use the original variance normalization

\[
 X_R=\sum_xw_R(x)\sigma_x,\quad
 w_R(x)=f(x/R)/\sqrt{V_R},\quad
 V_R=\mu\left(\sum_xf(x/R)\sigma_x\right)^2,\quad
 B_R=-\kappa_4(X_R).
\]

Write `W_R=sum w_R`, `M_R=max mu(X_R sigma_i)` on the source support, and `eta_R=m_c(W_R ||w_R||_infinity)`. The inherited bounds are `M_R W_R <= A_f`, `M_R -> 0`, `eta_R -> 0`, and `M_R^2/B_R -> 0`. Coefficients are not renormalized after conditioning or deletion. Free outer exhaustion precedes the scale limit. Fixed pure-power normalization is not established.

## New result: endpoint-preserving clock transport

[marked-response-clock.md](../work/marked-response-clock.md), EC1--EC25.

For each ordered observed source pair e, retain its physical magnetic response measure F_e and ordinary compensated pin response I_e. Binary conditioning and nonnegative-field GHS give the entrywise positive balance

\[
 F_e([0,T])-I_e([0,T])=D_e(T)+E_e(T)\ge0.
\]

The two terms are explicit in EC6--EC7. Their sum over endpoints recovers the preceding scalar triangle; its polynomial characteristic bound now pays the total pair error without a source-cardinality factor. Scalar cancellation is not used to infer entrywise positivity.

EC15--EC16 give normalized finite-window coupling with exact microscopic endpoints and ordered times, retaining explicit division by actual response mass. The error vanishes relatively on the stated Lee--Yang root window even when response mass is of Binder size and tends to zero.

On the entire time axis, the normalized pure clocks can be coupled with identical exact endpoints and magnetic time no later than ordinary time outside probability `a_R=O_f(eta_R)`. The mean logarithmic delay on that matching event is `O_f(sqrt(eta_R))`, EC17--EC21. For the annealed total covariance-drop clock, exact endpoints are retained everywhere, at summed pairwise log-Wasserstein cost `O_f(sqrt(eta_R))`, EC24.

This is transport, not full-record TV. The third arrival label and complete current geometry are not retained by this coupling.

## New result: quenched marked space-time concentration

[quenched-marked-clock.md](../work/quenched-marked-clock.md), QC1--QC23.

On each whole ordinary pin history, covariance loss telescopes separately for every pair, so the total-response pair marginal is exactly the original `p_e=w_a w_b G_ab/v`. For a deterministic q-cell pair partition, entrywise positive drops give the new variance trace

\[
 \int_0^\infty\sum_{l=1}^q\operatorname{Var}(C_l(A_t))\,\frac{dt}{t}
 \le\Omega/v,\qquad\Omega=\min(v,2M\sqrt v).
\]

There is no q factor in this trace. If `q_R M_R log(e/M_R) -> 0`, the all-time label-preserving quenched logarithmic transport error from the actual magnetic pair-time law is at most

\[
 C_f[\sqrt{q_RM_R\log(e/M_R)}+\sqrt{\eta_R}].
\]

The complete unselected ordinary history can be retained. Spatial partitioning of both endpoints, divided by R, gives

\[
 E W_d(\nu^v_{R,\omega},\mathsf F_R)
 \le C_f[(M_R\log(e/M_R))^{1/8}+\sqrt{\eta_R}],
\]

where d adds both rescaled endpoint distances and absolute log-time distance. The same rate holds for the genuinely path-normalized pure nonlinear law with log-time cost capped at one. Label-resolved regression completion and its log-tail cost are paid before normalization. Unbounded log transport of that randomly normalized pure law is not claimed.

No assumption `B_R -> 0`, critical exponent, or limiting covariance shape is introduced. The deterministic reference is the actual magnetic measure at each original scale, and its center may still escape to increasing times.

## Remaining task

The missing lower bound is still a scale-uniform positive original Binder amplitude, or an equivalent positive original-model macroscopic interaction / bounded-time magnetic-response mass. Restored source-square control concerns a whole deletion history, not one original component. New clock concentration removes label/time transfer errors but does not create positive mass.

A useful next target is an actual lower bound for interaction generated by one original component in its genuine free complement: retained source rows, distinct source-carrying cluster contacts, or another mechanism paying repeated contacts without changing the source law. Further scalar-clock reformulations should not be mistaken for that input. Fixed pure power, full-sequence uniqueness, full OS and Mobius covariance remain independent obligations.

## Continuation and source

Read ENTRY in full, then this status. Use EC/QC for the new interface, the four recovered manuscripts for the eleventh batch, and the two exact status archives for all prior theorem numbers and provenance.

The primary nonnegative-field GHS scope was checked in Lebowitz's 1974 paper, PDF pp. 88--89. New finite formulas and transport arguments are written in full. No new numerical example or independent review was performed.

Session 4's `response-weighted-profile.md` at 7e25f32c was read through its statement and finite convention to distinguish its full-record fixed-window TV theorem; none of its new bounds is assumed here. Other session-4 files were seen only in the changed-file list and not adopted. The later sessions 1 and 2 updates were likewise preserved without importing unread claims. Other units and navigation remain untouched. No new AI Forum post was made in this batch.

## 2026-10-31 continuation: sharp first contact and quantitative formation

The new manuscripts below were developed from `main@7e25f32c` and then reconciled with the concurrent same-unit recovery at `db9dcafcd6ce3cf0d8706d7be27ffbb01abd5879`. All recovered manuscripts, both exact status archives, and EC/QC remain intact. In particular **NI already owns the \(S_2=O_f(\eta_R)\) theorem, SI already owns its incidence and ordinary-pin coupling consequences, and PFp/EC/QC already supply qualitative same-clock and quenched transport results.** Those conclusions are not counted again as new progress.

### Sharp finite first-contact theorem

[history-component-mass.md](../work/history-component-mass.md) uses the precise two-point visit/kernel-square identity retained in recovered NI20, originally credited there to session-4 CE8. If \(C_j\) are the components of the genuine sequential deletion chain, then, for any finite free ferromagnetic graph and any vertices,
\[
 P\{x,y\text{ belong to the same }C_j\}\le G_H(x,y).
\]
The proof stops before the first removal of either endpoint. At each such step the exact identity pays the joint-removal probability by the union-removal probability times the **current** correlation; the missing amount is an explicit nonnegative sum of a source-row difference and the correlation loss when neither endpoint is removed. This strengthens a mere summed source-mass estimate and does not assume monotonicity of the current law.

For every nonnegative comparison source \(z\), including one different from the source driving the deletion chain,
\[
 E\sum_j\left(\sum_{x\in C_j}z_x\right)^2\le \mu_H\left(\sum_xz_x\sigma_x\right)^2.
\]
For the original independent pair law, its same-component incidence is at most \(\mathfrak b_R/v_H\), where \(\mathfrak b_R=\sum w_xw_yG_H(x,y)^2\). The already-paid bubble contraction gives the additional information rate \(\frac12\log\chi_R-O_f(1)\), alongside SI's existing \(\log(1/\eta_R)\) bound.

### Relative dispersion of the actual response markers

Sample a fresh complete deletion history independently of the **entire** actual three-source response record. For any two response positions, the new pointwise bound can be averaged directly under their true biased law. TG14/TG19 already pay the expected original correlation by \(C_{f,T}M_R^2/B_R\le C_{f,T}\eta_R^2\) at every fixed positive Poisson time, or at \(\lceil TW_R\rceil\) ordinary iid visits. Thus
\[
 P\{\text{the three actual response positions occupy distinct historical components}\}
 \ge1-C_{f,T}\eta_R^2.
\]
This remains useful even when the response mass is \(\Theta(B_R)\to0\): the earlier \(O(\eta_R/B_R)\) independent-history comparison in SI24 is replaced by a vanishing relative error. The paid root windows have the same consequence under their stated response-mass lower bounds.

For the normalized whole-time three-source response law, the exact initial-pair marginal and the bounded pin denominators give a stronger separate estimate: the failure probability is at most
\[
 \frac{5\min\{\mathfrak b_R,S_2(H,R)\}}{v_H-E R_{\rm total}}
 =O_f\!\left(\min\{\chi_R^{-1/2},\eta_R\}\right)
\]
after the ordered free-volume limit. The third coordinate remains the true arrival position.

This is an independent-coupling statement retaining both complete records. It does not identify the response's own lifted current component with a historical component, remove their dependence in a shared-history construction, or prove a positive single-component interaction amplitude.

### Radial geometry beyond two endpoint contacts

[native-middle-window.md](../work/native-middle-window.md) applies the pointwise theorem to one actual native-path vertex at each radial shell. For a path crossing radius \(L\) inside the positive-source region, its unweighted radial trace has
\[
 E\sum_j n_j^2\le C L\log(2+L).
\]
Consequently the number \(N_L\) of historical components meeting those marks satisfies
\[
 E(N_L\mid\text{probe})\ge\frac{cL}{\log(2+L)},\qquad
 P(N_L\le k\mid\text{probe})\le\frac{Ck\log(2+L)}L.
\]
Even a list of \(k\) components chosen after reading both complete history and probe covers at most \(C\sqrt{k\log(2+L)/L}\) of the marked shells in expectation. The original source law gives a fixed-positive-probability event at every large scale with \(L_R\asymp_f\sqrt{\chi_R}\); a genuine \(L\asymp R\) event is established on an explicit positive lower density set of dyadic scales. The inherited susceptibility inputs do not assume an exponent exists.

This is stronger than NI's two-endpoint dispersion for this unweighted trace. It prevents compression preserving a positive fraction of radial contacts into a bounded list, while still allowing one selected component to make a single contact.

### Faster whole-time response concentration

[pin-formation-window.md](../work/pin-formation-window.md) strengthens the existing same-clock identification quantitatively. For the actual cumulative pure response \(Z_{\omega,R}\),
\[
 E\sup_{t\ge0}|Z_{\omega,R}(t)-[1-F_R''(t)]|
 \le C_f[\eta_R\log(\mathrm e/\eta_R)]^{1/3},
\]
and the same bound holds over all ordinary iid prefixes at physical time \(n/W_R\). Pathwise normalization as a response probability is also paid.

The new ingredient is a source-row-weighted Bernstein bound, a grid in deterministic variance levels, and an optimized cutoff \(T_R(u)=2W_R\eta_R/u\). For total variance loss, the whole-time deviation satisfies
\[
 P(D_R>C_fu)\le(C_f/u)\exp(-c_fu^3/\eta_R),
 \qquad \eta_R^{1/3}\le u\le u_f.
\]
Pure response has the additional explicit regression tail \(C_f\eta_R/u\); it is not hidden inside the exponential estimate. The iid proof acts directly on the original position list. The \(1/3\) expected-supremum rate and this deviation bound are the new result; qualitative quenched CDF convergence was already a consequence of recovered PFp. Session-6 OC's prior relative and annealed comparisons are also expressly credited.

### Remaining input and continuation

The uniform positive Binder amplitude remains open. The new relative marker-dispersion theorem pays a formerly problematic independent-history comparison, but it does not turn different historical components into independent original components or establish interaction of a single original component with a prescribed independent probe. The spatial coverage theorem makes the distinction between one contact and a positive fraction of contacts explicit.

Prioritize an original-model lower bound for a single-component interaction or fixed-time magnetic response, retaining the true complement law and the relevant source bias. Neither qualitative clock equivalence, small source masses, nor another scalar reparameterization supplies that amplitude. Fixed pure power, full-sequence uniqueness, complete OS and Möbius covariance remain separate obligations. All statements above are author derivations with full finite proofs and source scopes; no independent certification is asserted.

