# FK entropy and normalization on actual pressure records

Date: 2026-10-28, America/Los_Angeles. Continuation from main
15b515e7baef229dc48c925aa722bb5cb84227ca. The complete unit entry,
root guide and direction were read. Other units are read-only.
These are author derivations, without independent review or a
literature-priority claim.

**Sixth-batch continuation.** [fk-entropy-response-coercivity.md](fk-entropy-response-coercivity.md),
EC40--EC44, pays the additive mesh floor using actual microscopic
finite energy. On the same fixed-\(p\) records it gives
\(v_a\le C H_a^{2(2-p)/[415(4-p)]}\) and the corresponding
boundary entropy floor without positive-part subtraction.
The earlier bounds below remain useful in their different rate
regime; neither theorem proves pressure noncollapse.

## 1. A finite entropy certificate for pressure-field collapse

Use the prescribed critical nearest-neighbor Ising free state, its
homogeneous magnetic pressure \(P\), and its actual normalization
\[
 b(a)=P^{-1}(a^3),\qquad
 X_a(g)=b(a)\sum_xg(ax)\sigma_x.
 \tag{RN1}
\]
Fix one nonzero nonnegative compact smooth source \(f\) and \(t_*>0\).
Set
\[
 v_a=\operatorname{Var}X_a(f),\qquad
 H_a=\mathcal H_{a,f}(t_*),\qquad
 \Xi_a=H_a^{1/3}+a^2,
 \tag{RN2}
\]
where \(\mathcal H\) is the relative entropy of the ordinary FK bond
law under the spin source, relative to its zero-source law. It is
not the entropy of the scalar spin observable or of a boundary record.

Suppose \(h=b(a)\) has the finite pressure-growth envelope
\[
 \frac{P(sh)}{P(h)}\le C_{\rm rec}s^p,\qquad
 1\le s\le h_0/h,\qquad 1<p<2.
 \tag{RN3}
\]
Then, at every sufficiently small such mesh,
\[
 \boxed{
 v_a\le C\Xi_a^{\kappa_p},\qquad
 \kappa_p=\frac{2-p}{59(4-p)}.}
 \tag{RN4}
\]
Equivalently,
\[
 \boxed{
 H_a\ge
 \left[c\,v_a^{1/\kappa_p}-a^2\right]_+^3.}
 \tag{RN5}
\]
Constants depend on the fixed source, source amplitude, \(p,h_0\)
and \(C_{\rm rec}\). They can be chosen uniformly when \(p\) stays
in a compact subinterval of \((1,2)\) and \(C_{\rm rec}\) stays
bounded. The powers are deliberately coarse.

For example, \(p=3/2\) gives
\[
 v_a\le C(H_a^{1/3}+a^2)^{1/295},\qquad
 H_a\ge[c\,v_a^{295}-a^2]_+^3.
 \tag{RN6}
\]
These exponents describe the estimate, not a proposed Ising critical
exponent. No regular variation, pressure amplitude, variance floor,
or selected continuum limit is assumed.

The result combines the new quantitative spatial FK estimate in
[fk-entropy-quantitative-gaussian.md](fk-entropy-quantitative-gaussian.md)
with the already established finite pressure--Binder theorem in
session 4's [pressure-binder.md][pb]. The latter's finite source
window is essential. A limiting Laplace envelope cannot simply be
applied to a source amplitude that grows with the mesh.

## 2. The exact fourth-moment balance supplies the bridge

For the ordinary zero-field FK clusters, define
\[
 m_C=b(a)\sum_{x\in C}f(ax),\qquad
 B_a=\sum_Cm_C^2,\qquad D_a=\sum_Cm_C^4.
 \tag{RN7}
\]
Conditional on the bonds, the spin source is a sum of independent
fair cluster signs with coefficients \(m_C\). Thus
\[
 \mathbb E[X_a(f)^2\mid\omega]=B_a,\qquad
 \mathbb E[X_a(f)^4\mid\omega]=3B_a^2-2D_a.
 \tag{RN8}
\]
In particular, \(v_a=\mathbb EB_a\), and
\[
 -\kappa_4(X_a(f))
 =2\mathbb ED_a-3\operatorname{Var}B_a
 \le2\mathbb ED_a.
 \tag{RN9}
\]
The left side is nonnegative by the original-model fourth-cumulant
inequality. Define the dimensionless Binder deficit
\[
 \mathfrak b_a=
 \frac{-\kappa_4(X_a(f))}{v_a^2}.
 \tag{RN10}
\]
This \(\mathfrak b_a\) is distinct from the pressure normalizer \(b(a)\)
and the random conditional variance \(B_a\).

Under (RN3), the finite theorem PB3 gives
\[
 v_a\le C\mathfrak b_a^\gamma,\qquad
 \gamma=\frac{2-p}{p}.
 \tag{RN11}
\]
For clarity, the finite theorem's mechanism is as follows. Write
\(V_a=\operatorname{Var}\sum_xf(ax)\sigma_x\), so \(v_a=h^2V_a\).
The repeated-source-mark bound in PB7 gives
\(\mathfrak b_a V_a\ge c_f>0\). A source
\[
 T=\frac{\delta}{\sqrt{\mathfrak b_a v_a}}
\]
therefore obeys \(hT\|f\|_\infty\le h_0\) for one sufficiently
small fixed \(\delta>0\). The finite Lee--Yang lower estimate for
its logarithmic moment generating function is at least
\(\delta^2/(4\mathfrak b_a)\). The actual spatial source comparison
and (RN3) bound it above by \(A_fT+C_{\rm rec}J_{f,p}T^p\).
Solving the two resulting inequalities, and using
\(0\le\mathfrak b_a\le2\), yields (RN11). This is the previously
proved PB7--PB17 argument; it remains within the finite field
window throughout.

Combining (RN9)--(RN11), with \(v_a>0\), gives
\[
 v_a^{1+2\gamma}\le C(\mathbb ED_a)^\gamma,
 \qquad
 \boxed{
 v_a\le C(\mathbb ED_a)^{(2-p)/(4-p)}.}
 \tag{RN12}
\]
There is no assumed lower bound on \(v_a\) in this rearrangement.
For all sufficiently small meshes the sampled nonzero source has
strictly positive variance; the zero-variance case would satisfy
the desired upper bound directly.

Pressure normalization satisfies QG2, the bounded reference-variance
premise of the quantitative FK theorem, by the actual arbitrary-source
pressure bound. QG5 therefore applies:
\[
 \mathbb ED_a\le C(H_a^{1/3}+a^2)^{1/59}.
 \tag{RN13}
\]
Substitution into (RN12) proves (RN4), including its stated exponent.
Raising to \(1/\kappa_p\), rearranging, and taking the positive part
proves (RN5). The \(a^2\) term is retained; no mesh-uniform entropy
floor is asserted when the variance is below that explicit error.

The new ingredient in (RN13) is spatial. The actual MMS and
sliding-scale infrared bounds imply an \(O(R^{-1})\) variance for
large translated source averages at every bounded variance
normalization. A finite translation grid then makes persistent
cluster mass incompatible with concentration of \(B_a\).
Neither scalar GHS alone nor the sign of the fourth cumulant
supplies that implication.

## 3. Equivalence with whole-field collapse on the same records

The converse direction needs no pressure-record hypothesis.
From conditional Jensen, GHS fourth-moment domination, and (RN8),
\[
 \mathbb ED_a\le\mathbb EB_a^2
 \le\mathbb E X_a(f)^4\le3v_a^2.
 \tag{RN14}
\]
The forward entropy estimate QG5 thus gives
\[
 H_a\le C(\mathbb ED_a)^{1/2}\le C v_a
 \quad\text{on all sufficiently small meshes}.
 \tag{RN15}
\]
The constants are uniform because the pressure-normalized source
family has bounded moments and exponential source moments.

For a fixed Schwartz seminorm \(q_N\), source-variance comparison
and positive-source GHS give
\[
 \|X_a(g)\|_{L^r}\le C_{r,f,N}\sqrt{v_a}\,q_N(g),
 \qquad g\in\mathcal S_{\mathbb R},\quad r<\infty.
 \tag{RN16}
\]
These are the variance-normalized field bounds used in PB18,
rescaled back by \(\sqrt{v_a}\). A compact region on which \(f\)
is bounded below controls fixed-size translated cubes; positivity
of correlations, translation invariance and a Schwartz envelope
extend the bound to arbitrary \(g\).

Consequently, on records satisfying one fixed (RN3),
\[
 \|X_a(g)\|_{L^r}
 \le C q_N(g)\Xi_a^{\kappa_p/2},
 \tag{RN17}
\]
and for every fixed mixed moment,
\[
 \left|\mathbb E\prod_{i=1}^nX_a(g_i)\right|
 \le C\Xi_a^{n\kappa_p/2}\prod_{i=1}^nq_N(g_i).
 \tag{RN18}
\]
Choose a negative Hermite--Sobolev Hilbert space \(\mathcal E\)
large enough for the fixed-seminorm Hermite sum to converge. The
same summation as PB21 gives
\[
 \mathbb E\|X_a\|_{\mathcal E}^2\le C v_a
                                      \le C\Xi_a^{\kappa_p}.
 \tag{RN19}
\]
Thus, along any sequence of these records tending to zero,
\[
 \boxed{
 H_a\to0
 \ \Longleftrightarrow\ v_a\to0
 \ \Longleftrightarrow\
 X_a\to0\text{ in }L^2(\mathcal E),
 \text{ with all fixed mixed moments vanishing}.}
 \tag{RN20}
\]
The last implication back to \(v_a\to0\) uses the continuous
coordinate \(f\). No additional subsequence is needed.

Outside the record hypothesis, QG38 still says that vanishing
entropy forces Gaussian approximation with the actual covariance.
It does not force that covariance to vanish. Conversely, Gaussian
field convergence alone does not imply vanishing FK entropy.
The record input supplies the extra subquadratic restriction in
(RN20); the statements keep these directions separate.

## 4. An explicit boundary and endpoint-information alternative

For this section use the fixed compact bump \(\psi\) from PS15:
\(0\le\psi\le1\), \(\psi=1\) on \([-2,2]^3\), and support in
\([-3,3]^3\). Put
\[
 L=\lfloor a^{-1}\rfloor,\qquad r=\lfloor L/3\rfloor.
\]
Let \(S_r\) be the spin sum in \(B_r=[-r,r]^3\), let \(\nu_r\)
be the ordinary plus law on \(B_{2r}\), and use the original
infinite free-state variance:
\[
 u_r=\frac{\nu_r(S_r)}
            {\sqrt{\operatorname{Var}_{\mu}S_r}}.
 \tag{RN21}
\]
The scalar boundary bridge PS14--PS15, equivalently PB25, gives
\[
 v_a(\psi)\ge\frac{c}{(1+u_r)^2}.
 \tag{RN22}
\]
This is an existing actual-model inequality. No uniform or
averaged upper bound on \(u_r\) is supplied here.

At every record (RN3), (RN5) and (RN22) imply
\[
 \boxed{
 \mathcal H_{a,\psi}(t_*)\ge
 \left[c(1+u_r)^{-2/\kappa_p}-a^2\right]_+^3.}
 \tag{RN23}
\]
For \(p=3/2\), the exponent inside the brackets is \(590\).
In particular, a bounded ordinary-plus load on these records
forces a positive lower FK geometry entropy for all sufficiently
small meshes. If that entropy tends to zero, the boundary load
must diverge.

The boundary load has an exact information interpretation from
[coherent-boundary-information.md](coherent-boundary-information.md),
CI10. Add Gaussian noise of fixed variance \(\gamma>0\) to
\(S_r/\sqrt{\operatorname{Var}_{\mu}S_r}\), and let \(d_r^\gamma\)
be either relative entropy orientation between its free and plus
laws. Then
\[
 \frac{u_r^2}{2(1+\gamma)}
 \le d_r^\gamma\le\frac{u_r^2+2}{2\gamma}.
 \tag{RN24}
\]
From (RN4), (RN22), and
\((1+u_r)^2\le2(1+u_r^2)\), it follows that
\[
 \boxed{
 d_r^\gamma\ge
 c_\gamma
 \left[\mathcal H_{a,\psi}(t_*)^{1/3}+a^2\right]^{-\kappa_p}
 -C_\gamma.}
 \tag{RN25}
\]
This compares two different entropies: the spatial-source FK
geometry entropy and the noisy scalar boundary-endpoint entropy.
Smallness of the former on actual pressure records requires a
large cost in the latter. Neither is a Shannon entropy bound
for an average boundary code.

## 5. Existing record occupation gives an entropy occupation result

The critical magnetic lower bound gives
\[
 P(h)\ge c_0h^\alpha,\qquad\alpha=4/3,\quad0<h\le h_0.
 \tag{RN26}
\]
This is the established Duminil-Copin--Tassion input, not an exact
pressure exponent. Fix \(p\in(4/3,2)\). The finite counting lemmas
PS6--PS9 and PS17--PS20 in [pressure-scale.md][ps] supply the
following two distinct grids. In each row let
\[
 D=\log_2\frac{P(h_0)}{c_0h_0^\alpha}\ge0,
\]
using that grid's starting \(h_0\), and call \(j\) a strict record
if \(P(h_j)/h_j^p\) exceeds all earlier values, including \(j=0\).

| Grid | Pressure mesh and field | Nonrecord count through \(N\) | Record envelope constant |
| --- | --- | --- | --- |
| Magnetic | \(h_j=h_0 2^{-j}\), \(a_j=P(h_j)^{1/3}\) | at most \(\bigl[(\alpha-1)N+D\bigr]/(p-1)\) | \(C_{\rm rec}=2^p\) |
| Spatial | \(a_j=a_0 2^{-j}\), \(h_j=b(a_j)\) | at most \(p(N+D)/[4(p-1)]\) for \(\alpha=4/3\) | \(C_{\rm rec}=8\) |

These counting and interpolation results predate this note. They
do not follow by intersecting two unrelated favorable subsequences.
Write \(B_p(N)\) for the relevant nonrecord upper bound in the
table, and let
\[
 r_j=\left\lfloor\frac{\lfloor a_j^{-1}\rfloor}{3}\right\rfloor,
 \qquad A_U(N)=\#\{1\le j\le N:u_{r_j}\le U\}.
 \tag{RN27}
\]
For every fixed finite \(U\), (RN23) supplies constants
\(\eta_{U,p}>0\) and \(j_0<\infty\), independent of \(N\), such that
\[
 \boxed{
 \#\{1\le j\le N:
       j\text{ is a }p\text{-record and }
       \mathcal H_{a_j,\psi}(t_*)\ge\eta_{U,p}\}
 \ge A_U(N)-B_p(N)-j_0.}
 \tag{RN28}
\]
Indeed, remove at most \(B_p(N)\) nonrecords from the
boundary-good set and at most \(j_0\) initial indices. At every
remaining index, \(u_{r_j}\le U\), and the \(a_j^2\) term in
(RN23) is at most half its positive constant. This proves the
finite-prefix inequality.

For a fixed \(p\), good boundary indices with upper density
greater than \(1/[3(p-1)]\) on the magnetic grid, or greater than
\(p/[4(p-1)]\) on the spatial grid, therefore force positive
upper density of record indices with a definite FK entropy cost.
Letting \(p\) be chosen sufficiently close to \(2\), the familiar
strict thresholds are \(1/3\) and \(1/2\), respectively.
No claim at equality is made.

The conditional nonzero non-Gaussian tangent and record-density
mechanism were already proved in session 4. The new conclusion
in (RN28) identifies a quantitatively nonvanishing ordinary-FK
geometry response on those same scales. The boundary premise,
including the sufficient prefix-average bound
\[
 \liminf_{N\to\infty}N^{-1}
          \sum_{j=1}^N\log(1+u_{r_j})<\infty,
\]
remains unproved. A density on one of the two grids cannot be
transferred to the other without a separate argument.

## 6. Remaining scope

The finite record theorem removes the pressure regular-variation
premise from the earlier entropy/collapse implication on its
specified record scales. The quantitative spatial theorem also
applies to every bounded variance normalization and to any tight
candidate pure-power family. Neither result proves that the
actual entropy is small or large, that the boundary cost is
controlled, or that pressure normalization is noncollapsed.

V3, the intrinsic signed normalization drift, the independent
scale-3 phase, a fixed nonzero amplitude, field uniqueness, and
the full conformal conclusion remain open. This note supplies a
finite obstruction to a proposed mechanism; it is not a
refutation of the target model or a construction of its limit.

## Source and scope ledger

* [fk-entropy-quantitative-gaussian.md](fk-entropy-quantitative-gaussian.md),
  QG2--QG5, QG33--QG38: the new finite spatial entropy-to-fourth-mass
  modulus and its full-source propagation. Its normalization
  premise is checked explicitly above for the actual pressure family.
* Session 4, [pressure-binder.md][pb], PB1--PB4, PB10--PB21 and
  PB7--PB9 and PB25, at the starting snapshot, blob
  13df7ceca97afb415c0dd490de80b4d2b390e53c: finite pressure--Binder
  inequality, repeated-mark control of the growing source window,
  whole-field variance bounds and the compact boundary bridge.
* Session 4, [pressure-scale.md][ps], PS6--PS9, PS14--PS20, at
  the starting snapshot, blob
  50dd2b373a4ff540504fc619380cfebc14f8e193: the two finite-prefix
  record counts, their distinct source interpolation constants,
  and the actual ordinary-plus conventions.
* [fk-source-entropy-tangents.md](fk-source-entropy-tangents.md),
  ST19--ST26: the exact fourth-cumulant balance and entropy
  concentration estimates. [coherent-boundary-information.md](coherent-boundary-information.md),
  CI10: the two-sided noisy-endpoint entropy bounds.
* H. Duminil-Copin and V. Tassion,
  [arXiv:1502.03050v3](https://arxiv.org/html/1502.03050v3),
  Proposition 2.3, read directly: critical \(M(h)\ge c h^{1/3}\);
  integrating gives (RN26). Its field convention is dimensionless
  here. This lower bound does not establish an exact exponent.

All FK and boundary quantities in this note retain their original
lattice laws. No multispin surrogate, continuum cluster independence,
or unconditional noncollapse assumption is inserted.

[pb]: ../../critical-3d-ising-conformal-limit-phase-2-session-4/work/pressure-binder.md
[ps]: ../../critical-3d-ising-conformal-limit-phase-2-session-4/work/pressure-scale.md
