# The complete conditional mean has an exact first-color representative

**Date:** 2026-10-28, America/Los_Angeles. Ninth exploration batch.
**Base revision:** 534333a2609094e7afb9df3a50a9d7817a4a6dd9.
**Status:** author derivations using the stated inherited estimates;
no independent audit, numerical certification, or novelty claim.

## 1. Main result

Fix a sufficiently large finite \(g\), at the actual critical quartic
parameter \(\beta_g=\beta_c(g)\). Let \(\mu_g\) be its free physical law,
\(s_x=\operatorname{sign}\phi_x\), and \(\nu_g\) its own sign marginal.
Write \(r_x=|\phi_x|\), and retain the actual annealed FK bonds
\(\omega\). All their critical clusters are finite, and their colors
are independent fair signs, as paid in the preceding notes.

The exact physical conditional mean is
\[
 m_x(s)=\mathbb E[\phi_x\mid s].
 \tag{FC1}
\]
This note treats the entire \(m_x\). It does not truncate its
hardening expansion or leave an \(O(g^{-3})\) error floor.

There are two useful first-color representatives:
\[
 Z_x=s_x\,\overline r_x(\omega),\qquad
 \overline r_x(\omega)=\mathbb E[r_x\mid\omega],
 \qquad
 A_x=P_1m_x .
 \tag{FC2}
\]
Here \(P_1\) is the conditional orthogonal projection onto functions
linear in the FK cluster colors. The \(Z\) marks are conditional
amplitude means; the \(A\) marks are bounded geometric coefficients
computed from the complete quasilocal record \(m_x\).

Let
\[
 \widetilde m_x=\mathbb E[A_x\mid s],\qquad
 H_x=m_x-A_x,\qquad h_x=m_x-\widetilde m_x.
 \tag{FC3}
\]
The first correction \(H\) removes every odd color degree at least
three simultaneously. The second is a bounded correction on the
original sign probability space.

For every deterministic finitely supported real source \(w\), all
five records
\[
 \phi_w,\quad m_w,\quad Z_w,\quad A_w,\quad\widetilde m_w
 \tag{FC4}
\]
have pairwise differences bounded by
\[
 \boxed{
 \|Y_w-Y'_w\|_p
       \leq \frac{C_p}{\sqrt g}\|w\|_2
       \quad(1\leq p<\infty).}
 \tag{FC5}
\]
The constants are independent of the support and observation scale.
For \(p=2\) the common bound is paid by an exact orthogonal variance
budget, with no sum over color degrees.

For \(w_R(x)=f(x/R)\), with fixed nonzero nonnegative smooth
Schwartz \(f\), and \(V_R=\nu_g(S_{w_R}^2)\), this gives
\[
 \frac{\|Y_{w_R}-Y'_{w_R}\|_p}{\sqrt{V_R}}
 \leq \frac{C_{g,p,f}}{\sqrt{g\,\chi_{\rm eff}(w_R)}}
 \leq \frac{C_{g,p,f}}{\sqrt g}\,R^{-2/3},
 \qquad
 \chi_{\rm eff}(w_R)=\frac{V_R}{\|w_R\|_2^2}.
 \tag{FC6}
\]
In particular the complete conditional mean has a first-color
representative with a microscopic variance cost and no logarithm.
The surviving first-color marks have not been proved to approach
one scalar multiple of the cluster mass.

### Prior and concurrent projection mechanisms

The conditional-noise estimate is inherited, not a new clustering
theorem. Session 7's
[quadratic response geometry, QG16](https://github.com/TheorySwampland/ising-model-cache/blob/534333a2609094e7afb9df3a50a9d7817a4a6dd9/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/quadratic-response-geometry.md)
also bounds the noise of the complete radial velocity. The concurrent
session 6 note
[quasilocal color reduction, QC3 and QC15](https://github.com/TheorySwampland/ising-model-cache/blob/150eea200aa9a1db5d78485121f9ad0b0a77b930/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/quasilocal-color-reduction.md)
explicitly uses that a raw one-site odd velocity is first-color, so
the higher colors of its conditional mean are bounded by that noise.
Its QC10--QC12 give a general complete quasilocal color theorem,
and QC1 improves the radial-velocity coefficient uniformly toward
the hard endpoint.

The shared projection mechanism is credited here. This note develops
the physical mean's exact \(Z=sE[r\mid\omega]\) representation,
the three-part orthogonal variance budget, the no-logarithm
\(O(g^{-1})\|w\|_2^2\) comparison, and its full-moment, field,
source, and bounded-mark consequences. It does not claim the
general quasilocal extension or the radial-velocity uniform
coefficient as a new result.

## 2. Exact inputs and probability spaces

The following results are used as inputs.

* [Six-neighbor projection](six-neighbor-projection.md) (SN), published
  at ee7b1254488cc5b0127ad6350232ca9352404b52, pays the
  infinite-volume annealed FK cluster partition and its independent
  coloring, using [quartic current projection](quartic-current-projection.md)
  (QCP), Proposition 6. The actual law has no infinite FK clusters.
  The new proof below needs this coloring; it does not need another
  multiple-connection estimate.
* [Source matching](https://github.com/TheorySwampland/ising-model-cache/blob/534333a2609094e7afb9df3a50a9d7817a4a6dd9/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/source-matching.md),
  SM2, gives the complete conditional covariance row bound.
  With \(N_w=\phi_w-m_w\),
  \[
   Q(w):=\mathbb E[N_w^2]
      =\mathbb E\operatorname{Var}(\phi_w\mid s),\qquad
   \left|Q(w)-\frac{\|w\|_2^2}{8g}\right|
       \leq Cg^{-2}\|w\|_2^2 .
   \tag{FC7}
  \]
  Thus \(Q(w)\leq q_g\|w\|_2^2\), where
  \(q_g=(8g)^{-1}+Cg^{-2}\).
* [Conditional noise transfer](https://github.com/TheorySwampland/ising-model-cache/blob/534333a2609094e7afb9df3a50a9d7817a4a6dd9/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/conditional-noise-transfer.md)
  (CN), CN5, gives, for every fixed \(p\),
  \[
   \sup_s\|N_w\|_{L^p(\mu_g(\cdot\mid s))}
       \leq C_p g^{-1/2}\|w\|_2 .
   \tag{FC8}
  \]
  A single sufficiently large fixed \(g\) supports all fixed
  moment orders; no new hardening limit is imposed below.
* The complete source expansion and
  [observable projection energy](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/observable-projection-energy.md)
  (OP) give a bounded odd quasilocal \(m_0\) with exponentially
  summable coordinate oscillations:
  \[
   k_g(z)=\delta_zm_0,\qquad
   \sum_z e^{\lambda|z|_\infty}k_g(z)<\infty,\qquad
   K_g:=\sum_zk_g(z)=\mathcal A(m_0)<\infty .
   \tag{FC9}
  \]
  This statement includes the complete nonlinear remainder.
* OP6 and [quartic transfer](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/quartic-transfer.md)
  give the positive-source moment and physical/sign variance
  comparisons. [Block projection closure](block-projection-closure.md),
  PC9, gives \(\chi_{\rm eff}(w_R)\geq c_{g,f}R^{4/3}\).

Work on the common joint law of \(r,\omega\), and the cluster colors.
Let
\[
 \mathscr G=\sigma(s),\qquad
 \mathscr K=\sigma(\omega,s),\qquad
 \mathscr E=\sigma(r,\omega).
 \tag{FC10}
\]
The first two sigma fields satisfy \(\mathscr G\subseteq\mathscr K\).
Conditional on \(\mathscr E\), the colors are independent fair signs.
Their conditional distribution does not depend on \(r\). Consequently
amplitudes and colors are independent conditional on \(\omega\).

For a quasilocal sign record, the conditional color expansion is
defined by finite-coordinate approximations and \(L^2\) closure.
There are countably many finite clusters. The projection \(P_1\)
on the joint space allows coefficients measurable with respect to
\(\mathscr E\). When applied to a sign record such as \(m_x\), its
coefficients depend only on \(\omega\), because the color distribution
is independent of the amplitudes.

In particular
\[
 P_1\phi_x=\phi_x,\qquad
 P_1Z_x=Z_x,\qquad
 P_1s_x=s_x.
 \tag{FC11}
\]
The physical field is already first color, with amplitude marks.
The task is to replace those marks by scalar ones, not to remove
a higher color degree from the physical field itself.

## 3. An exact first-color conditional expectation

Since \(\phi_x=r_xs_x\) and \(r\) is independent of the colors
conditional on \(\omega\),
\[
 Z_x=\mathbb E[\phi_x\mid\mathscr K]
      =s_x\mathbb E[r_x\mid\omega].
 \tag{FC12}
\]
The tower property proves
\[
 \mathbb E[Z_x\mid\mathscr G]=m_x,\qquad
 Z_w-m_w=\mathbb E[N_w\mid\mathscr K].
 \tag{FC13}
\]
Therefore, without any conditional-on-bonds mixing estimate,
\[
 \|Z_w-m_w\|_p\leq\|N_w\|_p,\qquad
 \|\phi_w-Z_w\|_p\leq2\|N_w\|_p .
 \tag{FC14}
\]
This already produces an exact first-color representative of the
complete physical conditional mean, with FC8's microscopic source
cost.

Define the remaining radial variance after bonds are also retained:
\[
 Q_{\mathscr K}(w)
  =\mathbb E\operatorname{Var}(\phi_w\mid\mathscr K).
 \]
Nested conditional expectations give
\[
 \boxed{
 Q(w)=Q_{\mathscr K}(w)+\|Z_w-m_w\|_2^2,\qquad
 0\leq Q_{\mathscr K}(w)\leq q_g\|w\|_2^2 .}
 \tag{FC15}
\]
There is a geometric form of the second bound. Averaging the
conditional colors in the covariance expansion gives
\[
 Q_{\mathscr K}(w)
  =\mathbb E_\omega
     \sum_C\sum_{x,y\in C}w_xw_y
                   \operatorname{Cov}(r_x,r_y\mid\omega).
 \tag{FC16}
\]
Thus the within-cluster conditional amplitude covariance has an
annealed quadratic-form bound \(q_g\|w\|_2^2\). The conditional
covariances inside the sum need not be nonnegative.

FC15--FC16 apply to deterministic weights. They do not justify
choosing \(w\) after seeing a large cluster, and they are not
uniform quenched covariance-row or cluster-average concentration
estimates.

## 4. Every higher color of the full mean fits in the same noise budget

Put \(A_w=P_1m_w\) and \(H_w=(I-P_1)m_w\).
Oddness removes the constant and every even color degree, so \(H\)
contains precisely all the odd degrees at least three. No finite
upper bound on the degree is assumed.

The decomposition
\[
 Z_w-m_w=(Z_w-A_w)-H_w
 \]
is orthogonal: the first term is first color and the second is
orthogonal to the entire first-color space. Combining it with FC15
proves
\[
 \boxed{
 Q(w)=Q_{\mathscr K}(w)
       +\|Z_w-A_w\|_2^2+\|H_w\|_2^2 .}
 \tag{FC17}
\]
All three terms are nonnegative. The same identity can be written
as
\[
 \boxed{
 \|\phi_w-A_w\|_2^2+\|m_w-A_w\|_2^2=Q(w).}
 \tag{FC18}
\]
Indeed \(\phi_w-Z_w\) is orthogonal to every
\(\mathscr K\)-measurable variable, including \(Z_w-A_w\).

Thus
\[
 \|H_w\|_2^2\leq q_g\|w\|_2^2
 \tag{FC19}
\]
for arbitrary real deterministic \(w\). This is a covariance
operator bound at the microscopic scale. It does not require
summing separate estimates for the third, fifth, and arbitrarily
high color components. In contrast, SN's generic six-neighbor
estimate used a borderline spatial covariance sum and incurred
a logarithm.

For the actual-sign representative
\[
 \widetilde m_w=\mathbb E[A_w\mid\mathscr G],\qquad
 h_w=\mathbb E[H_w\mid\mathscr G],
 \tag{FC20}
\]
conditional contraction gives
\[
 \|h_w\|_2^2\leq\|H_w\|_2^2,\qquad
 \nu_g(h_xs_y)=0 .
 \tag{FC21}
\]
Since \(N_w\) is orthogonal to every sign-measurable function,
\[
 \|\phi_w-\widetilde m_w\|_2^2
       =Q(w)+\|h_w\|_2^2\leq2Q(w).
 \tag{FC22}
\]
The other pairwise differences in FC4 are also bounded in
squared \(L^2\) norm by \(2Q(w)\). For example,
\(\|A_w-\widetilde m_w\|_2^2
=\|H_w\|_2^2-\|h_w\|_2^2\), and
\(\|Z_w-\widetilde m_w\|_2^2
=\|Z_w-m_w\|_2^2+\|h_w\|_2^2\).

## 5. Moment bounds do not grow with the number of color degrees

For \(p\geq2\), the first-color projection obeys the
dimension-independent bound
\[
 \|P_1F\|_p\leq C\sqrt p\,\|F\|_p .
 \tag{FC23}
\]
Here \(F\) may depend on the amplitudes as well as the colors.
For completeness, condition on \(\mathscr E\). If
\(a_C=\mathbb E_\varepsilon[F\varepsilon_C\mid\mathscr E]\),
then Parseval gives
\(\sum_Ca_C^2\leq\mathbb E_\varepsilon[F^2\mid\mathscr E]\).
The independent-sign exponential bound
\(\prod_C\cosh(ta_C)\leq e^{t^2\sum_Ca_C^2/2}\)
gives
\[
 \|P_1F\|_{L^p(\varepsilon\mid\mathscr E)}
 \leq C\sqrt p\,
       \bigl(\mathbb E_\varepsilon[F^2\mid\mathscr E]\bigr)^{1/2}.
 \]
Conditional Jensen and integration prove FC23. Finite-color
approximation gives the same statement for countably many clusters.

Because \(P_1\phi_w=\phi_w\),
\[
 H_w=-(I-P_1)N_w,\qquad
 \phi_w-A_w=P_1N_w.
 \tag{FC24}
\]
FC8 and FC23 therefore imply
\[
 \|H_w\|_p+\|\phi_w-A_w\|_p
       \leq C_p g^{-1/2}\|w\|_2,\qquad p\geq2 .
 \tag{FC25}
\]
Conditional Jensen handles \(h\); FC14 handles \(Z\). For
\(p<2\), the \(L^2\) estimates suffice. Triangle inequalities
prove FC5. In particular the rate in FC6 holds at every fixed
moment order directly, without interpolation with a slower rate.

## 6. Bounded geometric marks and finite-neighborhood approximation

The first-color coefficients of \(m_x\) are
\[
 a_x(C;\omega)
  =\mathbb E_\varepsilon[m_x(s)\varepsilon_C\mid\omega],\qquad
 A_x=\sum_Ca_x(C;\omega)\varepsilon_C .
 \tag{FC26}
\]
They are independent of the amplitudes once the FK partition is
specified. Flipping a whole cluster and telescoping coordinate
oscillations gives
\[
 |a_x(C;\omega)|
     \leq\sum_{y\in C}k_g(y-x),\qquad
 \sum_C|a_x(C;\omega)|\leq K_g .
 \tag{FC27}
\]
Thus \(A_x\), \(m_x\), and \(\widetilde m_x\) are bounded by
\(K_g\). No monotonicity of \(m_x\) or positivity of its
first-color coefficients is needed.

For deterministic real \(w\), put
\(a_C(w)=\sum_xw_xa_x(C;\omega)\). Then
\[
 |a_C(w)|\leq\sum_{y\in C}(k_g*|w|)(y).
 \tag{FC28}
\]
Independent-sign convex comparison, followed by translation
invariance and the triangle inequality, gives
\[
 \boxed{
 \|A_w\|_p\leq K_g\|S_{|w|}\|_p,\qquad
 \|\widetilde m_w\|_p\leq K_g\|S_{|w|}\|_p,\quad p\geq1 .}
 \tag{FC29}
\]
This provides a uniform source budget for the complete first-color
record, despite its unrestricted color degree before projection.
It also pays the absolute convergence of the series in FC26.

There is a controlled approximation using a finite neighborhood.
Let \(m_0^{[\ell]}\) be the fair-spin truncation to \(B_\ell\),
and translate it to other sites. FC9 implies, after slightly
reducing the exponential rate,
\[
 \epsilon_\ell:=
   \mathcal A(m_0-m_0^{[\ell]})
       \leq C_ge^{-\kappa_g\ell}.
 \tag{FC30}
\]
One direct justification is that the uniform truncation error is
bounded by the oscillation tail outside \(B_\ell\). Inside the
ball, each oscillation of the difference is at most twice that
uniform error; summing introduces only \(O(\ell^3)\), which is
absorbed by a smaller exponential rate.

Define
\[
 A_x^{[\ell]}=P_1m_x^{[\ell]}.
 \]
Its coefficients are finite color averages determined by the FK
partition of \(B_\ell(x)\). Applying FC28--FC29 to the difference
record gives
\[
 \|(A-A^{[\ell]})_w\|_p
       \leq\epsilon_\ell\|S_{|w|}\|_p .
 \tag{FC31}
\]
For a fixed positive source shape this proves the constructive
all-order approximation
\[
 \frac{\|\phi_{w_R}-A_{w_R}^{[\ell]}\|_p}{\sqrt{V_R}}
 \leq C_{g,p,f}
      \left(\frac1{\sqrt{g\,\chi_{\rm eff}(w_R)}}
                         +e^{-\kappa_g\ell}\right).
 \tag{FC32}
\]
A logarithmically growing neighborhood makes the second term
smaller than any chosen polynomial rate. This uses the exact
complete \(m\), not a fixed-order polynomial in \(g^{-1}\).

The finite partition can involve paths outside that neighborhood;
FC32 is not a deterministic finite-halo error bound for the bond
configuration. SN's absence-of-infinite-clusters passage defines
the partition unambiguously, but does not supply a uniform
worst-boundary halo rate.

## 7. Exact geometric inequalities for all hardening orders

For the conditional-amplitude representative define
\[
 W_C(w)=\sum_{x\in C}w_x\overline r_x(\omega),\qquad
 M_C(w)=\sum_{x\in C}w_x.
 \tag{FC33}
\]
Then \(Z_w=\sum_CW_C(w)\varepsilon_C\), whereas
\(S_w=\sum_CM_C(w)\varepsilon_C\).
The marks \(W_C(w)\) are nonnegative when \(w\geq0\).
The middle term of FC17 is the quantitative comparison
\[
 \boxed{
 \mathbb E_\omega\sum_C[W_C(w)-a_C(w)]^2
     =Q(w)-Q_{\mathscr K}(w)-\|H_w\|_2^2
     \leq q_g\|w\|_2^2 .}
 \tag{FC34}
\]
Thus exact conditional-amplitude cluster marks and the bounded
geometric marks of the complete quasilocal mean differ by only
microscopic source variance. The full nonlinear remainder,
including every hardening order, is included in these marks.

For \(V_w=\nu_g(S_w^2)>0\), all five records in FC4 have exactly
the same spin response:
\[
 c_w=\frac{\mathbb E[\phi_wS_w]}{V_w}
     =\frac{\nu_g(m_wS_w)}{V_w}
     =\frac{\mathbb E[Z_wS_w]}{V_w}
     =\frac{\mathbb E[A_wS_w]}{V_w}
     =\frac{\nu_g(\widetilde m_wS_w)}{V_w}.
 \tag{FC35}
\]
The equalities use conditional orthogonality and \(P_1S_w=S_w\).

Let \(\mathscr D_Y(w)=\mathbb E[(Y_w-c_wS_w)^2]/V_w\).
The nested conditional expectations and color orthogonality give
\[
 \begin{aligned}
 \mathscr D_\phi-\mathscr D_Z
       &=Q_{\mathscr K}(w)/V_w,\\
 \mathscr D_Z-\mathscr D_m
       &=[Q(w)-Q_{\mathscr K}(w)]/V_w,\\
 \mathscr D_m-\mathscr D_A
       &=\|H_w\|_2^2/V_w,\\
 \mathscr D_m-\mathscr D_{\widetilde m}
       &=[2\|H_w\|_2^2-\|h_w\|_2^2]/V_w .
 \end{aligned}
 \tag{FC36}
\]
Every difference displayed is nonnegative and at most
\(2q_g/\chi_{\rm eff}(w)\). In particular the normalized
best-scalar errors for the complete mean and its exact
first-color representatives differ by
\[
 O\!\left(\frac1{g\,\chi_{\rm eff}(w_R)}\right)
       =O_{g,f}(g^{-1}R^{-4/3}).
 \tag{FC37}
\]
This has no \(O(g^{-3})\) error floor.

The exact remaining geometric error may be expressed, for example,
as
\[
 \mathscr D_Z(w)
   =\frac{\mathbb E_\omega\sum_C
          [W_C(w)-c_wM_C(w)]^2}
          {\mathbb E_\omega\sum_CM_C(w)^2}.
 \tag{FC38}
\]
No decay estimate for FC38 is proved here. In particular, neither
finite critical clusters, independent coloring, nor the
microscopic comparison FC34 makes their conditional-amplitude
marks a common scalar. A shape-independent limit of \(c_w\)
also remains unproved.

The gain over a finite-order determinant reduction is that FC38
contains the complete conditional mean up to an error already
vanishing with the observation scale. Higher hardening orders
are now part of this one exact mark problem; they are not a
second omitted error term to be controlled after a chosen
finite-order record has been projected.

## 8. The higher-color correction of the complete mean is nonzero

The all-order estimates above did not use an asymptotic expansion.
A finite-order coefficient can nevertheless certify that the
correction is not identically zero.

Let \(v=(8g)^{-1}\), and take two distinct neighbors \(u,v'\) of
the origin. Session 7's
[nonlinear observable correctors, NC8](https://github.com/TheorySwampland/ising-model-cache/blob/534333a2609094e7afb9df3a50a9d7817a4a6dd9/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/nonlinear-observable-correctors.md)
gives the exact identity
\[
 m_0=L_0(s)-\tfrac32\beta_g^2v^2s_0N_0^2+r_0^{(3)},
 \qquad
 \|r_0^{(3)}\|_\infty\leq C_Iv^3,
 \tag{FC39}
\]
where \(L_0\) is a linear combination of spins and \(I\) is the
fixed positive compact interval containing the actual critical
couplings. The entire remainder is kept in the displayed bound.

On the event that \(0,u,v'\) are three isolated FK clusters, the
conditional color coefficient of \(m_0\) for these three clusters
is
\[
 -3\beta_g^2v^2+\epsilon,\qquad
 |\epsilon|\leq C_Iv^3 .
 \tag{FC40}
\]
Indeed \(N_0^2=6+2\sum_{a<b,\ a,b\sim0}s_as_b\).
Only the pair \(u,v'\) can contribute that particular
three-color character, because the three selected sites are
isolated. Linear terms contribute zero to it.

The isolation event has a probability bounded below by a positive
constant uniformly for sufficiently large \(g\) and
\(\beta_g\in I\). To see this, close all edges incident to the
three sites. There are 16 such edges and at most 21 involved
vertices. QCP's uniform physical second-moment bound first gives
a positive probability that all those amplitudes are below one
fixed level. Given the physical field, the edges are independent,
and each is closed with probability at least
\(e^{-2(\sup I)L^2}>0\) on this amplitude event.

For sufficiently large \(g\), FC40 is bounded away from zero in
units of \(v^2\). Conditional Parseval, and the corresponding
upper bound from FC39, show
\[
 c_Iv^4\leq\mathbb E[H_0^2]\leq C_Iv^4 .
 \tag{FC41}
\]
Finally,
\[
 \nu_g(m_0h_0)
   =\mathbb E[m_0H_0]
   =\mathbb E[H_0^2]>0 .
 \tag{FC42}
\]
Thus the bounded actual-sign correction \(h_0\) is also nonzero.
Its microscopic nontriviality is compatible with the vanishing
field bound FC19. This argument is only a nontriviality witness;
no expansion is substituted for the complete records in
FC17--FC38.

## 9. Full-field and finite-source consequences

### 9.1 One Hilbert norm controls all five representatives

Let \(a\in(0,1]\), let \(b_a\) be a deterministic field
normalization, and define
\[
 \mathcal Y_a(f)=b_a\sum_{x\in\mathbb Z^3}f(ax)Y_x .
 \tag{FC43}
\]
Use CN's negative oscillator Sobolev norm
\[
 \|T\|_{-4}^2=\sum_{n\in\mathbb N^3}\lambda_n^{-8}|T(e_n)|^2,
 \qquad \lambda_n=4+2|n|,
 \]
where \(e_n\) are the three-dimensional Hermite functions.
The inherited sampling estimate is
\[
 a^3\sum_x|f(ax)|^2\leq C\|f\|_{H^3}^2,\qquad
 \|e_n\|_{H^3}^2\leq C\lambda_n^3 .
 \tag{FC44}
\]
Apply FC5 to the sampled Hermite sources. For \(p\geq2\),
Minkowski's inequality in \(L^{p/2}\) and
\(\sum_n\lambda_n^{-5}<\infty\) give
\[
 \boxed{
 \|\mathcal Y_a-\mathcal Y'_a\|_{L^p(H_{-4})}
       \leq C_p g^{-1/2}|b_a|a^{-3/2}.}
 \tag{FC45}
\]
The \(p<2\) statement follows from \(p=2\).
Uniform single-site moments define the lattice distributions by
weighted absolute summability; the same Hermite estimate puts
their differences in \(H_{-4}\).

At an allowed target normalization \(b_a=c\,a^{3-\Delta}\),
\(\Delta<3/2\), the right side is
\[
 C_p g^{-1/2}|c|\,a^{3/2-\Delta}\longrightarrow0 .
 \tag{FC46}
\]
At actual variance normalization \(a=R^{-1}\),
\(b_a=V_R^{-1/2}\), it is
\(O_{g,p,f}(g^{-1/2}R^{-2/3})\).
Thus tightness and possible full-field scaling laws transfer
between all the exact representatives in FC4, on the same
joint coupling. This does not establish tightness or a unique
scaling law for any one of them.

### 9.2 Bounded nonlinear source experiments

For a positive shape \(w_R\), normalize all five sources by
\(\sqrt{V_R}\). The physical source has a uniform sub-Gaussian
moment bound by quartic GHS and physical/sign variance comparison.
Conditional Jensen gives the same bound for \(m\) and \(Z\);
FC29 gives it for \(A\) and \(\widetilde m\).

Consequently, for each fixed \(T<\infty\) and every two
normalized sources \(X_R,Y_R\) from FC4,
\[
 \begin{aligned}
 \sup_{|t|\leq T}
  |\log\mathbb E e^{tX_R}-\log\mathbb E e^{tY_R}|
       &\leq C_{g,f,T}\delta_R,\\
 \sup_{|t|\leq T}
  D_{\rm sym}(\mathbb P_{tX_R},\mathbb P_{tY_R})
       &\leq C_{g,f,T}\delta_R,\qquad
 \delta_R=\sqrt{2q_g/\chi_{\rm eff}(w_R)} .
 \end{aligned}
 \tag{FC47}
\]
The tilt laws here use the common joint quartic/FK probability
space. For the sign-measurable pair \(m,\widetilde m\), the same
relative entropy is that of their tilts on \(\nu_g\).

The proof is the direct exponential-segment estimate used in SN40:
FC22 and its companion identities bound
\(\|X_R-Y_R\|_2\) by \(\delta_R\); Cauchy--Schwarz pays the
exponential factor using the uniform moments. Centering makes
each partition function at least one. Symmetric relative
entropy is
\[
 t\bigl(\mathbb E_{tX_R}[X_R-Y_R]
             -\mathbb E_{tY_R}[X_R-Y_R]\bigr),
 \]
and the same estimate applies. Finite fixed collections of
sources follow with a common positive envelope. These are
bounded-source statements, not an asserted moderate-source
window or an entropy-contraction theorem for \(P_1\).

## 10. What remains open

The complete physical conditional mean is now represented, with
microscopic all-moment, full-field, and finite-source errors, by
an exactly first-color field. The entire nonlinear hardening
expansion is included. The remaining task is the common scalar
behavior of the conditional-amplitude or bounded geometric
marks in FC33--FC38.

The estimates use deterministic sources averaged under the
actual law. They do not control the supremum of boundary
sensitivities in OP's block certificate, a conditional amplitude
average selected by a large random cluster, or a local-IIC
mixing theorem. No convergence of FC38, of a common scalar
coefficient, or of the full fixed-\(g\) Ising/quartic universality
bridge is claimed.

The root guide and the complete unit ENTRY were reread for this
batch. The new steps are the all-order first-color variance
budget, its dimension-independent moment extension, the
finite-neighborhood approximation, and their geometric and
source consequences. The previous conditional-noise estimates,
FK coloring, and quasilocal source expansion retain their
original provenance.
