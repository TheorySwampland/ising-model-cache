# Reflected-current susceptibility bounds and boundary load

Date: 2026-10-27 (America/Los_Angeles). Exploration continuation from main `49f1c565df74194b36742e46d1d820b2b6409726`. The complete unit `ENTRY.md` was read. This note imports the published Duminil-Copin--Panis reflected-current inequality with its exact scope, and derives consequences for the original critical nearest-neighbor three-dimensional Ising model. It does not prove bounded standardized boundary mean, or claim independent review, formal verification or literature novelty.

## 1. Results and the additional published input

Use the prescribed infinite free critical state, and write

\[
G(x)=\mu(\sigma_0\sigma_x),\qquad
g(k)=G(k e_1),\qquad
\chi_R=\sum_{x\in B_R}G(x),\qquad
H_R=\sum_{k=0}^R(k+2)g(k),
\tag{BL1}
\]

where B_R is the maximum-norm lattice box. The new actual-model conclusions are

\[
\boxed{
g(n)\sqrt{\chi_{4n}}\ge \frac{c}{n},\qquad
\chi_R\ge c R^{4/3},\qquad
\operatorname{Var}_{\mu}(S_{B_R})\ge c R^{13/3}.
}
\tag{BL2}
\]

Constants are positive and independent of the integer radii, with finitely many small radii absorbed into them. These are consequences of the external theorem below; no critical exponent is assumed to exist.

There is a distinct conditional payoff. If the original magnetic pressure satisfies the single additional upper bound

\[
P(h)\le A h^{4/3}\qquad(0<h\le h_0),
\tag{BL3}
\]

then

\[
\boxed{
G(x)\asymp (1+|x|)^{-3/2},\qquad
\chi_R\asymp R^{3/2},\qquad
\operatorname{Var}_{\mu}(S_{B_R})\asymp R^{9/2}.
}
\tag{BL4}
\]

Consequently the pure-power fields with normalization a^(9/4) are tight and every tangent is nonzero and non-Gaussian. No boundary-entropy or standardized-mean premise is needed for this particular implication. The new upper pressure premise (BL3) is not proved. It is the p=4/3 endpoint of the pressure powers compatible with the actual lower magnetic estimate; no assertion that the model has this exponent is made.

### Precisely imported theorem

Theorem 1.3, equation (1.13), of [Duminil-Copin and Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2) gives, in dimension three at beta_c,

\[
g(n)\ge
\frac{c}{\chi_{4n}+n H_{4n}},\qquad n\ge n_0.
\tag{BL5}
\]

Their sharp length is infinite at criticality. The factor 1/beta_c is included in c. Their equation (1.6) supplies the infrared bound. The MMS facts stated in footnote 1 give that g is decreasing and

\[
g(|x|_1)\le G(x)\le g(|x|_\infty).
\tag{BL6}
\]

These are adopted published inputs, not results re-proved in this note. The argument below uses only (BL5), (BL6), positivity, and g(k)<=C/(k+1).

## 2. An actual self-normalized lower bound

The integer l1 sphere of radius k has order (k+1)^2 vertices and lies in B_k. The lower MMS comparison therefore gives

\[
\sum_{k=0}^{4n}(k+1)^2g(k)\le C\chi_{4n}.
\tag{BL7}
\]

Let X=chi_(4n). For any integer 1<=T<=4n, split the defining sum for H_(4n) at T. Infrared control bounds the small-radius part by C(T+1); (BL7) bounds the remaining part by CX/T. Hence

\[
H_{4n}\le C\left(T+1+\frac XT\right).
\tag{BL8}
\]

Take T comparable to sqrt(X), unless it exceeds 4n. In that latter case the full infrared estimate H_(4n)<=Cn is already at most C sqrt(X). Since X>=1, both cases give

\[
\boxed{H_{4n}\le C\sqrt{\chi_{4n}}.}
\tag{BL9}
\]

Also chi_(4n)<=Cn^2 by the infrared bound. Therefore

\[
\chi_{4n}+nH_{4n}
\le C n\sqrt{\chi_{4n}}.
\]

Substitution into (BL5) proves the first assertion of (BL2). This is a self-normalized pointwise lower bound: a smaller susceptibility at the same macroscopic radius forces a larger correlation on its axis.

The l1 ball of radius n has order n^3 vertices and satisfies G(x)>=g(n). Consequently

\[
\chi_{4n}\ge c n^3g(n)
\ge\frac{c n^2}{\sqrt{\chi_{4n}}}.
\tag{BL10}
\]

Multiplying by sqrt(chi_(4n)) gives chi_(4n)^(3/2)>=c n^2. Monotonicity between consecutive radii proves chi_R>=cR^(4/3) for all integer R>=1.

For the block variance, restrict the first spin label to B_(floor(R/2)) and the displacement to the same box. Both labels then lie in B_R, so

\[
V_R:=\operatorname{Var}_{\mu}(S_{B_R})
\ge |B_{\lfloor R/2\rfloor}|\chi_{\lfloor R/2\rfloor}
\ge c R^{13/3}.
\tag{BL11}
\]

No volume sequence or continuum limit enters this proof.

## 3. What this does and does not pay for boundary load

Use the exact plus-box mean and FK load from [scalar-boundary-entropy.md](scalar-boundary-entropy.md):

\[
m_R^{\rm blk}=E_{B_{2R},+}S_{B_R}=E W_R,
\qquad u_R=\frac{m_R^{\rm blk}}{\sqrt{V_R}}.
\tag{BL12}
\]

For each x in B_R, the plus domain B_(2R) contains x+B_R. Plus-domain monotonicity therefore bounds its magnetization by the centered plus magnetization m_R^+. Together with (BL11), this yields the actual estimate

\[
\boxed{u_R\le C R^{5/6}m_R^+=o(R^{5/6}).}
\tag{BL13}
\]

The little-o uses only critical continuity, m_R^+->0. This still permits u_R to diverge and does not prove the uniform lower-quantile condition for W_R.

The direction of the missing estimate is significant. Uniformly bounded u_R, combined with the already available infrared susceptibility upper bound, would give m_R^+<=CR^(-1/2). The [van Engelenburg--Garban--Panis--Severo paper, arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), explicitly records after Theorem 1.12 that a polynomial upper bound for the three-dimensional wired or infinite-volume one-arm probability remains open. The new lower susceptibility estimate supplies fluctuation mass; it does not locate the mean of the outer-wired mass at that fluctuation scale.

In particular the variance inequality Var(W_R)<=V_R cannot close the remaining mean estimate. It bounds spread around E W_R, and allows W_R to be concentrated around a mean much larger than sqrt(V_R). No concentration argument based solely on that inequality can prove bounded u_R.

## 4. A pressure upper bound creates a reciprocal correlation bound

Assume, now explicitly conditionally,

\[
P(h)\le A h^p\quad(0<h\le h_0),
\qquad \frac65\le p\le\frac43,
\qquad \alpha=\frac6p-3\in\left[\frac32,2\right].
\tag{BL14}
\]

The arbitrary-source pressure estimate and the elementary cosh lower bound, already derived in PC6--PC9 of [pressure-covariance.md](pressure-covariance.md), give

\[
\chi_R\le C R^\alpha.
\tag{BL15}
\]

The l1-ball version of (BL7) implies g(k)<=C chi_k/(k+1)^3. Hence

\[
g(k)\le C(k+1)^{\alpha-3},\qquad
H_{4n}\le C\sum_{k=0}^{4n}(k+1)^{\alpha-2}
\le C n^{\alpha-1}.
\tag{BL16}
\]

Here alpha>1 ensures the stated power rather than a logarithm or a bounded sum. Substituting (BL15)--(BL16) into (BL5) gives g(n)>=cn^(-alpha). The two MMS comparisons transfer both axis estimates to every lattice direction. Thus

\[
\boxed{
c(1+|x|)^{-\alpha}\le G(x)
\le C(1+|x|)^{-(3-\alpha)},
\qquad
c R^{3-\alpha}\le\chi_R\le C R^\alpha.
}
\tag{BL17}
\]

The unconditional lower bound in (BL2) can also be retained, giving chi_R>=c max(R^(4/3),R^(3-alpha)). The exponents in (BL17) coincide exactly when alpha=3/2, equivalently p=4/3. For smaller p they leave a genuine power gap. This calculation does not justify replacing that gap by comparability.

## 5. The p=4/3 upper pressure bound alone prevents collapse

Under (BL3), (BL17) gives the first two comparisons in (BL4). Positivity and the usual interior-label lower comparison then yield V_R asymptotic up to constants to R^(9/2).

Fix any c_0>0 and set

\[
\Psi_a(f)=c_0 a^{9/4}\sum_{x\in\mathbb Z^3}\sigma_x f(ax).
\tag{BL18}
\]

For a nonnegative smooth compactly supported psi that is at least one on B_1, take R=floor(1/a). Positivity gives

\[
\operatorname{Var}\Psi_a(\psi)
\ge c_0^2a^{9/2}V_R\ge c>0
\quad\text{for all sufficiently small real }a.
\tag{BL19}
\]

The upper pressure/source estimate gives tightness in S', convergence of all fixed mixed Schwartz moments along each field subsequence, and the limiting inequality

\[
\log E e^{t\Psi(f)}
\le A c_0^{4/3}|t|^{4/3}\|f\|_{4/3}^{4/3}.
\tag{BL20}
\]

These are precisely the upper-bound deductions PS5--PS9; (BL19) now pays their nondegeneracy premise directly. Thus every tangent has a nonzero, non-Gaussian psi marginal. The Lee--Yang fourth-cumulant bound in pressure-scaling applies with p=4/3 and supplies a uniform strictly negative fourth cumulant. No boundary entropy, hard/noisy overlap, wired-mass quantile or bounded-u hypothesis was used.

The actual magnetic lower estimate P(h)>=c h^(4/3) combines with (BL3) to make b_a=P^(-1)(a^3) comparable to a^(9/4). Therefore every pressure-normalized tangent is nonzero as well. Along any pressure-tangent sequence, take a further subsequence on which b_a/a^(9/4) converges in a compact subinterval of (0,infinity); exact scalar multiplication transfers (BL19)--(BL20). This subsequence argument identifies the already fixed pressure-tangent law and does not assert convergence of the ratio along all meshes.

The covariance comparison in (BL4) also transfers directly to tangent covariance measures away from zero. With the named frozen radial-covariance and regular-hierarchy inputs adopted in pressure-rotation-bridge, it gives C_0(r) comparable to r^(-3/2). Contact removal follows from the already paid PC14 collision estimate with alpha=3/2. The existing rotation and association arguments give O(3) invariance and clustering at the same tangent scope.

This conditional package still does not give exact two-point amplitude, full-sequence uniqueness, exact scale covariance of all higher correlations, or special conformal covariance. The required pressure upper bound itself remains a substantial unpaid original-model estimate. In particular, no conclusion about bounded u_R follows in the reverse direction from this direct noncollapse argument.

## 6. Source and scope ledger

* **New external input:** Duminil-Copin and Panis, [New lower bounds for the (near) critical Ising and phi4 models' two-point functions, version 2](https://arxiv.org/html/2404.05700v2), Theorem 1.3 / (1.13). Its critical three-dimensional specialization is (BL5); the same paper records the infrared and MMS inputs used here. The cutoff argument (BL7)--(BL11) and the pressure combination (BL14)--(BL20) are written deductions in this note, without a novelty assertion.
* **Existing actual-model inputs:** the precise free state, critical continuity, pressure source bound and classical lower magnetic estimate are the same as in source-growth and pressure-record-selection. The plus-load definition and variance budget are SB12--SB16 of scalar-boundary-entropy.
* **Conditional source consequences:** PC6--PC16 and PS5--PS10 supply upper susceptibility, source compactness and moment passage; this note supplies the missing same-normalization variance only for the explicitly stated pressure endpoint (BL3).
* **Context only:** [arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), statement following Theorem 1.12, is cited to locate the one-arm obstacle. No high-dimensional theorem from that paper is applied in dimension three.
* **Frozen research imports:** the O(3), radial hierarchy and point-insertion conclusions in the optional tangent paragraph retain exactly the dependencies named in pressure-rotation-bridge. They are unnecessary for (BL2), (BL4), or nonzero/non-Gaussian subsequential compactness under (BL3).

Only this note was written by this branch. Other units and frozen sources were read only. The complete original conformal-limit proposition remains open.
