# A scalar boundary-entropy criterion for nondegeneracy

Date: 2026-10-27. This deduction combines the actual inequalities in [source-growth.md](source-growth.md) and [boundary-pressure.md](boundary-pressure.md). Bounded scalar boundary entropy is an explicit additional hypothesis, not a proved property of critical Z^3 Ising. The final conformal-limit proposition remains open.

## 1. Exact quantities and the two inequalities being combined

Use the original critical free state. For integer R>=1, write

\[
\chi_R=\sum_{x\in B_R}\langle\sigma_0\sigma_x\rangle,
\qquad B_R=[-R,R]^3\cap\mathbb Z^3.
\]

Let d_R be the scalar relative entropy from BP3: the law of the block sum S_(B_R) in the plus state on B_(2R), relative to its law in the infinite-volume free state. Put r=floor(R/3). The exact bound BP15, valid for every b>0 and R>=6, is

\[
R^3P(b)\le C\sqrt{d_r Q_R(b)}+\tfrac12Q_R(b),
\qquad Q_R(b)=R^3b^2\chi_R.
\tag{PE1}
\]

The universal geometric C is independent of R and b. It comes from GHS, the entropy variational formula, and plus-domain comparison. No pressure exponent occurs in its proof.

Fix a nonnegative smooth compact bump psi>=1 on [-3,3]^3. For a<=1/2 and R=floor(1/a), positivity of correlations gives

\[
\begin{aligned}
\operatorname{Var}\!\left(b\sum_x\sigma_x\psi(ax)\right)
 &\ge b^2\operatorname{Var}(S_{B_{2R}})\\
 &\ge b^2|B_R|\chi_R\ge c_0 Q_R(b).
\end{aligned}
\tag{PE2}
\]

Indeed B_R+x is contained in B_(2R) for x in B_R, so its sum supplies one copy of chi_R for each of |B_R| first labels. The physical image of B_(2R) lies where psi>=1. This is a same-mesh inequality in the same state.

## 2. Pressure normalization: bounded entropy excludes collapse

Assume

\[
\boxed{D:=\sup_{R\ge1}d_R<\infty.}
\tag{PE3}
\]

Take the exact pressure normalization b_a=P^{-1}(a^3). For R=floor(1/a),

\[
R^3P(b_a)=(aR)^3\ge\tfrac18
\qquad(0<a\le1/2).
\tag{PE4}
\]

For small a, R>=6, so (PE1) implies, with Q=Q_R(b_a),

\[
\tfrac18\le C\sqrt{D Q}+\tfrac12Q.
\]

Solving the quadratic inequality in y=sqrt(Q) yields the mesh-independent positive bound

\[
\boxed{Q_R(b_a)\ge
 q_*(D):=\left(\sqrt{C^2D+\tfrac14}-C\sqrt D\right)^2>0.}
\tag{PE5}
\]

Combining with (PE2),

\[
\inf_{a\text{ sufficiently small}}
       \operatorname{Var}\Phi_a(\psi)\ge c_0q_*(D)>0.
\tag{PE6}
\]

The upper variance bound, tightness, and all-moment subsequential convergence for this normalization were already proved by the source inequality. Hence:

**Theorem PE-A, conditional only on (PE3).** Every pressure-normalized tangent is nonzero. Its variance on the same fixed bump psi is bounded above and bounded away from zero. No pressure power, regular variation, or critical covariance exponent is needed for this conclusion.

In particular pressure normalization and unit-bump variance normalization are comparable by constants uniformly in the mesh: if V_a=Var(sum_x sigma_x psi(ax)), then

\[
0<c\le b_a\sqrt{V_a}\le C'<\infty.
\tag{PE7}
\]

The ratio need not converge, and this comparison does not remove slowly varying factors or prove uniqueness of the tangent.

### What a collapsing pressure tangent would force

Even without (PE3), (PE1) yields a quantitative diagnostic. If Q_R(b_a)<=1/8, then

\[
d_r Q_R(b_a)\ge\frac1{256C^2}.
\tag{PE8}
\]

If a pressure tangent is the zero law, its bump variance tends to zero by the already established moment convergence. Equation (PE2) makes Q tend to zero on that sequence; (PE8) then forces d_(floor(R/3)) to diverge at least as a constant divided by Q. Thus collapse has a necessary scalar boundary-information signature. This statement does not assert that collapse occurs.

## 3. Two-sided pressure power plus entropy gives pure-power non-Gaussian tangents

Assume (PE3) and, for some 1<p<2, h_0>0, and 0<A_-<=A_+<infinity,

\[
A_-h^p\le P(h)\le A_+h^p
\qquad(0<h\le h_0).
\tag{PE9}
\]

For any fixed c>0 choose the original form of normalization

\[
b_a=c a^{3/p}=c a^{3-\Delta},
\qquad \Delta=3-3/p.
\tag{PE10}
\]

The upper pressure inequality, enlarged for large h using P(h)<=h, gives the uniform bound

\[
\log\mathbb E e^{t\Phi_a(f)}
 \le K |t|^p\|f\|_{p,a}^p
\tag{PE11}
\]

and therefore tightness, uniform moments of every fixed degree, and all mixed-moment convergence along every convergent subsequence. This is PS5--PS9.

The lower pressure inequality pays the variance premise at the same pure-power normalization. For R=floor(1/a) and all small a,

\[
R^3P(b_a)\ge A_-c^p(aR)^3\ge A_-c^p/8=:k_*>0.
\tag{PE12}
\]

Equations (PE1)--(PE2) now give

\[
\operatorname{Var}\Phi_a(\psi)
 \ge c_0\left(\sqrt{C^2D+2k_*}-C\sqrt D\right)^2>0.
\tag{PE13}
\]

Thus no separate conjectural variance exponent is required once both scalar hypotheses (PE3) and (PE9) are available.

**Theorem PE-B.** Under (PE3) and (PE9), the pure-power fields (PE10) are tight in S', every fixed mixed Schwartz moment converges along every convergent field subsequence, and every tangent has a nonzero non-Gaussian compact-smear marginal. Its fourth cumulant on psi is bounded above by a strictly negative constant, by LY4 in pressure-scaling. The desired dimension interval is obtained when 6/5<p<3/2.

The non-Gaussian conclusion follows because a nonzero Gaussian marginal has quadratic log Laplace growth, contrary to the limiting p-growth in (PE11). The quantitative Lee--Yang argument uses the nonnegative bump and moment transfer. Both are given in full in [pressure-scaling.md](pressure-scaling.md).

Continuous translations, cubic symmetry, and coordinate/diagonal reflection positivity transfer exactly as in pressure-tangent: the proof only needs a uniform Schwartz moment seminorm bound and all-moment subsequential convergence, both supplied by (PE11). The same Mellin lemma therefore supplies the complete polynomial spectral wedges. Adopting the explicitly named frozen covariance/hierarchy statements in [pressure-rotation-bridge.md](pressure-rotation-bridge.md), the one-bump comparison applies to every nonzero tangent here as well, and gives its full rotational invariance and analytic separated hierarchy.

This is still a subsequential theorem. It does not prove that all mesh sequences select the same law, that the two-point function is an exact power, that the required fixed coefficient normalizes it to one, that clustering survives the scaling limit, or that special conformal maps act covariantly.

## 4. Relation to weaker pressure assumptions and remaining difficulty

An upper pressure power alone only pays tightness and moment growth. A lower pressure power is used in (PE12) to prevent the whole free-energy increment from disappearing at the chosen pure-power mesh. The scalar entropy estimate then forces that increment to be visible in a bulk fluctuation on the corresponding scale.

For pressure normalization, its defining equation supplies this lower increment automatically; that is why Theorem PE-A needs only the entropy hypothesis. If pressure is in addition regularly varying with an index p<2, the existing SG argument makes every nonzero pressure tangent non-Gaussian. Regular variation alone still permits a slowly varying normalization factor.

The bounded entropy (PE3) is a strong, unproved original-model estimate. The unconditional bound derived in boundary-pressure is only O(R^2); even a suitable sublinear estimate would already yield a nontrivial upper bound for wired boundary magnetization. No existing GHS inequality or average mutual-information bound is substituted for (PE3).

This calculation reduces a useful package of conclusions to **two precisely defined scalar inputs**, magnetic pressure comparability and the relative entropy of one specified block sum. It does not solve those inputs or the remaining uniqueness/conformal obligations.
