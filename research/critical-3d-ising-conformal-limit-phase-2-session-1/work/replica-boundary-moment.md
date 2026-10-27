# Positive-source replica contrast under a field envelope

Phase 2, session 1, 2026-10-27. Status: complete finite-model derivation, with the explicit infinite-volume passage below; not separately independently reviewed. This note extends the disagreement-set comparison developed in [non-gaussian-01.md](non-gaussian-01.md). It makes no literature-priority claim. All fields and expectations are those of the stated Ising model.

## 1. Statement

Let \(V\) be finite, \(J_{ij}\geq0\) finite, and

\[
 \mu_h(\sigma)=Z(h)^{-1}\exp\left(\sum_{i<j}J_{ij}\sigma_i\sigma_j+\sum_i h_i\sigma_i\right).
\]

Let \(H,h\in\mathbb R^V\) satisfy \(H_i\geq |h_i|\). Use two independent replicas \((\sigma,\tau)\) of each law and write \(d_i=\sigma_i-\tau_i\). For every even occurrence list \(i_1,\ldots,i_{2k}\), with repetitions permitted,

\[
 0\leq \mathbb E_H\prod_{r=1}^{2k}d_{i_r}
 \leq \mathbb E_h\prod_{r=1}^{2k}d_{i_r}. \tag{RM1}
\]

Here and below the expectation of an expression in both replicas means the product law. In particular, for nonnegative weights \(w^{(r)}_i\),

\[
 0\leq\mathbb E_H\prod_{r=1}^{2k}\sum_iw^{(r)}_i d_i
 \leq\mathbb E_h\prod_{r=1}^{2k}\sum_iw^{(r)}_i d_i. \tag{RM2}
\]

For one nonnegative source \(w\), all real \(t\), and \(P(h)=\log Z(h)\),

\[
 \boxed{P(H+tw)+P(H-tw)-2P(H)
 \leq P(h+tw)+P(h-tw)-2P(h).} \tag{RM3}
\]

The coefficientwise assertion RM1 is stronger than merely comparing the second derivative of RM3 at zero. No ordering for signed source weights, for the individual centered moment-generating functions, or for every convex function of the contrast is asserted.

## 2. The disagreement order used by the proof

Put \(D=\{i:\sigma_i\ne\tau_i\}\), \(A=V\setminus D\). Let \(Z_A(K,b)\) denote the free partition function on the induced graph \(A\), with its indicated interactions and fields; \(Z_\varnothing=1\). The replica change of variables is bijective and gives the exact weight

\[
 \pi_h(D)=\frac{Z_D(2J,0)Z_A(2J,2h)}{Z_V(J,h)^2}. \tag{RM4}
\]

Conditional on \(D\), the spins \(\sigma_D\) have the free zero-field Ising law with interactions \(2J\); the agreement spins have the law on \(A\) with fields \(2h\). The two groups are conditionally independent. This is a decomposition of the original pair of replicas, not a replacement by a different observation experiment.

For completeness, the core comparison has two ingredients. For nonnegative fields, \(A\mapsto\log Z_A(J,b)\) is supermodular. To see this directly, activate vertices by \(u\in[0,1]^V\) in the full-volume Hamiltonian

\[
 \sum_{i<j}J_{ij}u_i u_j\sigma_i\sigma_j+\sum_i b_i u_i\sigma_i.
\]

For \(i\ne j\), the mixed derivative of its log partition function is

\[
 J_{ij}\langle\sigma_i\sigma_j\rangle+
 \operatorname{Cov}\left(b_i\sigma_i+\sum_\ell J_{i\ell}u_\ell\sigma_i\sigma_\ell,
 b_j\sigma_j+\sum_\ell J_{j\ell}u_\ell\sigma_j\sigma_\ell\right)\geq0. \tag{RM5}
\]

GKS applies because all coefficients and all active fields are nonnegative. The inactive-spin factor is modular in the active set. Integrating RM5 proves the set inequality. Complementation preserves supermodularity, so RM4 with \(H\geq0\) satisfies the FKG lattice condition.

Write \(p=(H+h)/2\geq0\), \(q=(H-h)/2\geq0\). On each agreement domain \(A\), add two free zero-field spins \(a,b\), coupled to site \(i\) with strengths \(2p_i,2q_i\), respectively. Denote their correlation by \(r_A\). Global flip symmetry in this auxiliary, finite, ferromagnetic graph gives

\[
 \frac{Z_A(2J,2h)}{Z_A(2J,2H)}=\frac{1-r_A}{1+r_A}. \tag{RM6}
\]

Indeed the numerator is the partition function with ghost signs \((+,-)\), and the denominator has signs \((+,+)\); the other two sign choices give the same two respective weights. Adding vertices and their nonnegative couplings increases \(r_A\) by GKS. Thus the right side of RM6 is increasing in \(D=A^c\). The normalized likelihood ratio \(\pi_h/\pi_H\) is consequently increasing. FKG for \(\pi_H\) yields

\[
 \mathbb E_{\pi_H}F(D)\leq\mathbb E_{\pi_h}F(D)
 \quad\text{for every increasing }F. \tag{RM7}
\]

Only the two finite auxiliary spins in RM6 are introduced; the source observables in RM1 remain in the original model. The covariance application and the two-terminal variance improvement are developed in the companion note.

## 3. All even occurrence lists

Let \(K\) be the set of sites appearing in the list and \(O\subset K\) those with odd multiplicity. Then \(|O|\) is even. The conditional identity is

\[
 \mathbb E_h\left[\prod_{r=1}^{2k}d_{i_r}\mid D\right]
 =2^{2k}\mathbf1_{K\subset D}\langle\sigma_O\rangle_{D,2J,0}. \tag{RM8}
\]

Even multiplicities cancel only inside the spin product. Their membership in \(K\) must still be retained in the indicator: if a repeated site is outside \(D\), its replica difference is zero. This prevents a coincident-label error.

The right side of RM8 is nonnegative and increasing in \(D\). For two domains containing \(K\), add the other vertices as initially isolated spins and increase their incident couplings from zero; GKS increases the even correlation. If a domain does not contain \(K\), the expression is zero. Applying RM7 proves RM1. Nonnegative multilinear expansion proves RM2. Odd-length replica products have expectation zero by exchanging the replicas, and impose no additional inequality.

For a single source, \(Y=\sum_iw_i(\sigma_i-\tau_i)\) is symmetric and bounded. Its absolutely convergent expansion

\[
 \mathbb E_h e^{tY}=\sum_{k\geq0}\frac{t^{2k}}{(2k)!}\mathbb E_hY^{2k}
 =\frac{Z(h+tw)Z(h-tw)}{Z(h)^2}
\]

therefore proves RM3, including negative \(t\), by RM2 and the increasing logarithm.

An explicit fourth-order consequence, with \(V_h=\operatorname{Var}_h(M_w)\), is

\[
 \kappa_{4,H}(M_w)+6V_H^2
 \leq \kappa_{4,h}(M_w)+6V_h^2, \tag{RM9}
\]

because \(\mathbb E_h(M_w-M_w')^4=2\kappa_{4,h}(M_w)+12V_h^2\), regardless of the nonzero mean. RM9 does not order the fourth cumulants separately: the variance terms are part of the proved expression.

## 4. Actual critical-state scope and remaining work

Apply the finite theorem to free boxes of the original nearest-neighbor model, with a fixed finite set of spins pinned. Mixed boundary signs create a field \(h_i\), and changing all those signs to plus creates an envelope \(H_i\geq|h_i|\). Conditioning on any fixed finite spin pattern commutes with free-box exhaustion: every finite pattern has positive probability by finite energy, and every joint cylinder probability converges. Hence RM1 and RM2 pass to the corresponding conditional laws of the actual infinite-volume free state, including at \(\beta_c\). For a fixed absolutely summable source, truncate its support and use the deterministic bound \(|M_w-M_w'|\leq2\|w\|_1\) to pass all finite moments and each fixed exponential moment. Thus the inequalities apply at every fixed lattice scale to nonnegative Schwartz sources, without assuming a critical exponent or a continuum limit.

This controls a real conditional-law comparison uniformly in the size of the source; it gives no nonzero lower floor for the normalized fourth defect. Nor does it order the Gram inverse or signed regression coefficients. In particular, the general covariance inverse-M route and the macroscopic normalization and Möbius-response estimates remain open. The new all-even contrast comparison is a reusable strengthening of the two-terminal interface, not a proof of the target conjunction.

## 5. Provenance

* The finite disagreement-set order is developed jointly in this batch and written in full in [non-gaussian-01.md](non-gaussian-01.md). The all-occurrence moment lift RM8 and pressure consequence RM3 are the extension in this note.
* The concrete Phase 1 target is the two-terminal variance coefficient in `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch13-two-terminal-source.md` at the frozen source commit `ad44e35149b82033b1705c47aabe30227b469c73`, especially TP28. The old GHS bounds and stronger-sign gap are described in the same unit's `msg/batch13-direction-and-intake.md`, section 4.
* GKS and the finite FKG theorem are established inputs. The proof above supplies the necessary model and sign hypotheses at every use; no numerical test supplies any step.
