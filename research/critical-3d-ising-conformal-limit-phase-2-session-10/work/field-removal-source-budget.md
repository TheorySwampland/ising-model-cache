# Field-removal certificates for a full source: a positive finite-block budget and its volume ceiling

Date: 2026-10-28 (America/Los_Angeles). Session 10 constructive followup.
This note uses the exact field-removal identity FP2 in
[field-removal-pin-certificate.md](field-removal-pin-certificate.md).
It extends that identity to a full nonnegative source and proves a quantitative
finite-block result. It is an exploratory derivation, not an independent audit,
a novelty claim, or a scale-uniform continuum lower bound.

**Synchronized scope.** Session 3's concurrent
[pin-budget.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-budget.md),
PB24, records the older Jensen lower bound for the separate regression
component and explicitly credits its Phase-1 source. Thus finite-source
positivity and volume-order lower bounds for the total fourth deficit
predate this note. The additional conclusion below is a quantitative
lower bound for the residual pinned component `K` itself through the
specific field-removal certificate `E`. Session 3's
[source-separation.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/source-separation.md),
SS15, also yields a volume-order ceiling for adjacent-pair sectors of
fixed compact diffuse profiles. The direct arbitrary-source estimate
(FS12) and the pressure/Schwartz formulation (FS14) are retained with
that overlap credited. Both companion notes were read at
`05897c0494ea356df13b8359859bce37649d4ac5`.

## 1. A lower certificate involving only two-point moments

Use the original zero-field ferromagnetic nearest-neighbor Ising free state.
Write

\[
t=\tanh\beta,\qquad G_{ia}=\mathbb E\sigma_i\sigma_a,
\quad X=\sum_jw_j\sigma_j,
\quad w_j\ge0,
\quad c_i=\mathbb E[\sigma_iX],
\quad v=\mathbb E X^2.
\tag{FS1}
\]

First take a finite source and a finite graph; the infinite free limit and
summable-source extension follow by finite exhaustion and source truncation.
The positive pinned budget from the session-2 note is

\[
\mathcal K(w)=\sum_iw_i[-\kappa_3(X\mid\sigma_i=+)].
\tag{FS2}
\]

For a neighbor `a` of the pin `i`, the pinned model has a nonnegative field
`beta` at `a`. Remove precisely that field, keeping every other coupling and
field unchanged. The resulting model still satisfies GHS. Applying FP2 with
both moving source directions equal to `X` gives

\[
-\kappa_3(\sigma_a,X,X\mid\sigma_i=+)
\ge
\frac{2t}{1-tG_{ia}}
\operatorname{Cov}(\sigma_a,X\mid\sigma_i=+)^2.
\tag{FS3}
\]

This follows by linearity from FP2, including repeated source indices. It can
also be read directly from the exact magnetization transformation
`m'=(m-t)/(1-tm)` under field removal and two differentiations in the source
of `X`. The source is nonnegative, so GHS applies in the field-removed model.

Zero-field spin flip gives the exact conditional identities

\[
\mathbb E[X\mid\sigma_i=+]=c_i,
\qquad
\operatorname{Cov}(\sigma_a,X\mid\sigma_i=+)
=c_a-G_{ia}c_i\ge0.
\tag{FS4}
\]

Decompose the first source index in the third cumulant. Every summand is
nonnegative after changing its sign by GHS, so retain only neighbors of `i`:

\[
\begin{aligned}
-\kappa_3(X\mid\sigma_i=+)
&=\sum_aw_a[-\kappa_3(\sigma_a,X,X\mid\sigma_i=+)]\\
&\ge\sum_{a\sim i}w_a\frac{2t}{1-tG_{ia}}
(c_a-G_{ia}c_i)^2.
\end{aligned}
\]

Thus the full source has the rigorous certificate

\[
\boxed{
\mathcal K(w)\ge\mathcal E(w):=
\sum_{i\sim a\;\mathrm{directed}}
\frac{2t}{1-tG_{ia}}
 w_iw_a(c_a-G_{ia}c_i)^2.
}
\tag{FS5}
\]

The other two source legs in (FS3) range over the entire support of `X`.
Therefore (FS5) is stronger than retaining only triples lying in a fixed
neighborhood of the pin. Its right side requires only two-point moments.
For a finite source, all `c_i` are linear combinations of those moments.
The denominator is at least `1-t>0`, and the covariance differences in
(FS4) are nonnegative. Certified moment intervals therefore give a direct
interval lower bound for (FS5); this is not a claim that its squared objective
is itself linear.

In a translation-invariant isotropic state, write `g=G_{ia}` for every
nearest-neighbor pair and `k=2t/(1-tg)`. Then

\[
\mathcal E(w)=k\sum_{i\sim a\;\mathrm{directed}}
 w_iw_a(c_a-gc_i)^2.
\tag{FS6}
\]

No translation invariance is needed for (FS5) or for the uniform constants
in the following finite-block bound.

## 2. A strictly positive pinned budget in every box source

Assume

\[
\frac15\le t\le\frac14,
\qquad w_i=b\,\mathbf1_{B_R}(i),
\qquad R\ge1,
\quad N=|B_R|,
\quad b>0.
\tag{FS7}
\]

The graph may be a finite free cubic box containing `B_R`, or the original
infinite-volume free state. Every site of `B_R` has at least three neighbors
inside `B_R`.

For any edge set with maximum degree six, the single-site conditional
expectation gives

\[
0\le G_{ia}\le\tanh(6\beta).
\]

The elementary beta-interval estimate already certified in the companion
note is `sech^2(6 beta)>1/6`. Consequently

\[
1-G_{ia}
=\frac{1-G_{ia}^2}{1+G_{ia}}
\ge\frac1{12},
\qquad
\frac{2t}{1-tG_{ia}}\ge\frac25.
\tag{FS8}
\]

Pair the two orientations of an internal edge. Since its `G_{ia}` and
prefactor are the same in the two orientations,

\[
(c_a-gc_i)^2+(c_i-gc_a)^2
=(1-g)^2(c_i^2+c_a^2)+2g(c_i-c_a)^2
\ge(1-g)^2(c_i^2+c_a^2).
\tag{FS9}
\]

Using (FS8), then the minimum internal degree, then Cauchy--Schwarz,

\[
\begin{aligned}
\mathcal E(b\mathbf1_{B_R})
&\ge\frac{b^2}{360}
 \sum_{\{i,a\}\subset B_R:\ i\sim a}(c_i^2+c_a^2)\\
&\ge\frac{b^2}{120}\sum_{i\in B_R}c_i^2\\
&\ge\frac{b^2}{120N}\left(\sum_{i\in B_R}c_i\right)^2
=\frac{v^2}{120N}.
\end{aligned}
\tag{FS10}
\]

Here `v=sum_i w_i c_i=b sum_{i in B_R}c_i` exactly. Combining with (FS5),

\[
\boxed{
\frac{\mathcal K(b\mathbf1_{B_R})}{v^2}
\ge\frac1{120|B_R|}>0.
}
\tag{FS11}
\]

This is a positive result about the original pinned budget, rather than
only the one-spin regression part of the fourth-cumulant decomposition.
Its constant does not require the unknown susceptibility or the numerical
critical temperature. The statement is uniform in the indicated continuous
beta interval. Its use at `beta_c` is subject to the companion note's
separate beta-interval inclusion input.

The volume decay in (FS11) is essential to its scope. It is not a uniform
positive continuum lower bound, and it does not establish the claimed
non-Gaussian scaling limit.

## 3. Even the full-source field-removal certificate has a volume ceiling

The distinction between the full budget `K` and its explicit lower
certificate `E` matters. Equation (FS4) and nonnegative correlations give

\[
0\le c_a-G_{ia}c_i\le c_a.
\]

Let `w_max=sup_i w_i` and `c_max=sup_i c_i`. For `t<=1/4`,

\[
\frac{2t}{1-tG_{ia}}\le\frac{2t}{1-t}\le\frac23.
\]

Since each vertex has at most six neighbors,

\[
\begin{aligned}
\mathcal E(w)
&\le\frac23\sum_a w_a c_a^2\sum_{i\sim a}w_i\\
&\le4w_{\max}\sum_a w_a c_a^2
\le4w_{\max}c_{\max}v.
\end{aligned}
\tag{FS12}
\]

For the actual pressure-normalized source `w_i=b_R psi(i/R)`, with fixed
bounded nonnegative `psi`, use the session-2 bounds CN12--CN16:

\[
b_R=P^{-1}(R^{-3}),\qquad
\sup_Rv_R<\infty,
\qquad
c_{\max,R}\le C_\psi\frac{P(b_R)}{b_R}
=C_\psi\frac{R^{-3}}{b_R}.
\tag{FS13}
\]

The last inequality follows from the positive-source GHS exponential bound
and homogeneous magnetization comparison; it is an existing actual-model
input, not a critical power-law assumption. Since
`w_max<=b_R ||psi||_infinity`, (FS12) gives

\[
\boxed{
0\le\mathcal E(w_R)\le C_\psi v_R R^{-3}=O_\psi(R^{-3}).
}
\tag{FS14}
\]

For box sources the same conclusion applies whenever their pressure-normalized
variance is uniformly bounded. That bound follows from the existing smooth
source variance upper bound by dominating the box indicator by a fixed
nonnegative smooth compact function and using correlation positivity.

Equation (FS14) bounds the **explicit lower certificate**, not `K` itself.
It proves that this particular local field-removal mechanism cannot alone
produce a positive limiting `K`, even though its other two source legs
range macroscopically. Equations (FS11) and (FS14) identify a rigorously
positive finite-block contribution on the natural volume scale. A further
propagation theorem must move the field-removal control beyond the fixed
number of neighbors of each pin, or use another collective observable.
The general one-leg full-defect transport inequality is available in
the later Phase-1 source identified in
[collective-transport.md](collective-transport.md). That continuation
uses it to transport the entire source, pays the regression subtraction
when returning to `K`, and proves a vanishing ceiling for compression
to growing blocks of single-spin anchors. The present field-removal
certificate is not by itself the required collective lower bound.

## 4. Dependency and result ledger

- [field-removal-pin-certificate.md](field-removal-pin-certificate.md), FP2:
  exact field deletion and GHS in the remaining nonnegative-field model.
  The interval bound used in (FS8) is taken from that same note.
- Session-2 [conditional-nonlinearity.md](https://github.com/TheorySwampland/ising-model-cache/blob/9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-nonlinearity.md), CN2--CN3 and CN12--CN16:
  definition of `K`, exact positive decomposition, and the pressure-scale
  bound for the largest one-spin source correlation.
- [finite-scale-gates.md](finite-scale-gates.md): the complementary
  localization obstruction for triples all lying near their pin. The
  present source estimate allows the other two legs to range over the full
  source and therefore addresses a distinct obstruction.

New deductions of this followup are (FS5), the finite-block lower bound
(FS11), and the direct estimate (FS12) with its pressure consequence
(FS14). For fixed compact diffuse profiles, the volume-order ceiling
also follows from concurrent SS15: every term retained in `E` is bounded
by the corresponding pinned kernel, then by the full fourth-deficit
kernel, and its distinguished pair `i,a` is adjacent. That route gives
`E(w_R)<=C_f v_R^2 R^-3` in its stated fixed-profile scope. It does not
provide (FS5) or the lower bound on `K` in (FS11).
No further random searches, independent proof audits, or unrelated source
checks were performed in this followup.
