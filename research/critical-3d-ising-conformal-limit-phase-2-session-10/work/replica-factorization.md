# Quadratic collar factorization and a physical affine variance repair

Date: 2026-10-29 (UTC). Session-10 fourth exploration batch, from
`TheorySwampland/ising-model-cache@15b515e7baef229dc48c925aa722bb5cb84227ca`.
The complete unit `ENTRY.md` was reread. This note concerns a new
factorization estimate for the actual mixed-DLR architecture; it does not
rerun the preceding finite LP or certify a growing critical collar.

**Fifth-batch continuation.**
[physical-defect-anchors.md](physical-defect-anchors.md) adds
finite free/wired fourth-defect anchors valid for the actual target
and an exact critical eight-spin Binder base.
[replica-scale-gate.md](replica-scale-gate.md) extends the affine
repair to covered moment cells and common-law cubic scale gates,
with a 13-cell original-model certificate and an explicit
fixed-replica-degree completion theorem. The global mixture of
cells is not assumed to factor at its averaged marginal.

## 1. Result: dependence costs a product of boundary oscillations

Let `Lambda` be a finite induced subgraph of the original nearest-neighbor
lattice, and include all its actual external neighbor spins. Let `Pi` be a
law on `k` replicas with full probability positivity and complete mixed
single-site DLR at every interior site in every copy. Require copy
permutation symmetry, so that all copies have the same one-copy marginal
`mu_bar`. The conditional-product theorem RL9 gives

\[
 \Pi(d\sigma^{(1)},\ldots,d\sigma^{(k)}\mid B_1,\ldots,B_k)
 =\bigotimes_{r=1}^k\gamma_\Lambda^{B_r}(d\sigma^{(r)}).
 \tag{QF1}
\]

The boundary records can be arbitrarily dependent. No extension to more
replicas is required for the first result.

A second, source-specific result below uses the independently justified
physical variance interval from CW7. Two additional affine rows then bound
the variance-factorization error by one quarter of the squared interval
width. With a certified collar bound `zeta>=u^2`, this makes the Binder
dependence correction at most `3 zeta^2/4`, without a known physical
marginal or a large replica extension.

For a one-copy interior observable `f_j`, put

\[
 a_j(b)=\gamma_\Lambda^b(f_j),\qquad
 M_j=\sup_b|a_j(b)|,\qquad
 \delta_j=\sup_{b,b'}|a_j(b)-a_j(b')|,
 \qquad m_j=\mu_{\rm bar}(f_j).
 \tag{QF2}
\]

Only these **conditional means** need bounds. The raw observables need not
be bounded uniformly in source size. Then

\[
 \boxed{
 \left|E_\Pi f_1^{(1)}f_2^{(2)}-m_1m_2\right|
 \le\frac{\delta_1\delta_2}{4}.
 }
 \tag{QF3}
\]

For three copies,

\[
 \boxed{
 \left|E_\Pi f_1^{(1)}f_2^{(2)}f_3^{(3)}-m_1m_2m_3\right|
 \le\frac14\sum_{i=1}^3M_i\prod_{j\ne i}\delta_j
      +\frac14\delta_1\delta_2\delta_3.
 }
 \tag{QF4}
\]

Thus the factorization error relative to the **same common marginal** is
quadratic in small boundary oscillations. It is different from comparing
that marginal with a finite-free reference or with the physical infinite
state; the latter comparisons can still have first-order collar errors.

### Proof and the general fixed-degree version

By (QF1), replace each replica observable by `a_j(B_j)` inside its product
expectation. Set `Z_j=a_j(B_j)-m_j`. Every `Z_j` has mean zero, range at most
`delta_j`, variance at most `delta_j^2/4`, and absolute value at most
`delta_j`. Cauchy--Schwarz gives

\[
 |E Z_iZ_j|\le\delta_i\delta_j/4.
\]

For any set `I` with at least two indices, use this bound on two factors
and the absolute bounds on the others to obtain

\[
 \left|E\prod_{i\in I}Z_i\right|
 \le\frac14\prod_{i\in I}\delta_i.
\]

Expanding the product around its means cancels all first-order terms.
Consequently, for any fixed `k`,

\[
 \left|E_\Pi\prod_{j=1}^k f_j^{(j)}-\prod_{j=1}^k m_j\right|
 \le\frac14
 \sum_{\substack{I\subseteq\{1,\ldots,k\}\\|I|\ge2}}
 \prod_{i\in I}\delta_i\prod_{j\notin I}M_j.
 \tag{QF5}
\]

This proves (QF3)--(QF4) and gives a direct coefficient-by-coefficient bound
for any fixed-degree lifted moment polynomial. It uses no independence
between the `B_j` and no signed covariance domination.

## 2. A source Binder correction of order u squared

Use the physical source and collar definitions of
[collar-moment-stability.md](collar-moment-stability.md):

\[
 X=\sum_{x\in\Lambda}w_x\sigma_x,\quad w_x\ge0,\qquad
 v_0=E_\Lambda^{\rm f}X^2>0,\qquad
 Y=X/\sqrt{v_0},\qquad
 u=E_\Lambda^+X/\sqrt{v_0},\quad s=\sqrt{1+u^2}.
 \tag{QF6}
\]

Its CM4/CM15 bounds imply that the conditional second-moment oscillation
is at most `4us`, and that fourth moments differ from their finite-free
reference by at most `8 sqrt(3) u s^3`. These are results of the companion
note, not new concentration claims made here.

Take `f=Y^2` in (QF3), and write

\[
 a=E_{\mu_{\rm bar}}Y^2,\qquad
 b=E_{\mu_{\rm bar}}Y^4,\qquad
 d=E_\Pi Y_1^2Y_2^2.
\]

Then

\[
 \boxed{|d-a^2|\le\varepsilon_2:=4u^2(1+u^2).}
 \tag{QF7}
\]

The common marginal assumption is essential to identifying the product as
`a^2`; with different copy marginals the same proof gives the product of
their respective second moments. The boundary law may still be correlated.

The finite-free second moment is one, and its fourth moment is at most
three. The companion collar bounds therefore give

\[
 a\ge v_-:=1-4us,\qquad
 b\le b_+:=3+8\sqrt3\,us^3.
 \tag{QF8}
\]

Define the replica Binder expression and the Binder expression of its own
common marginal by

\[
 \mathcal B_{\rm rep}=3-b/d,\qquad
 \mathcal B_{\rm marg}=3-b/a^2.
\]

Whenever `v_->0` and `v_-^2>epsilon_2`,

\[
 \boxed{
 |\mathcal B_{\rm rep}-\mathcal B_{\rm marg}|
 \le\frac{b_+\varepsilon_2}
 {v_-^2(v_-^2-\varepsilon_2)}=O(u^2).
 }
 \tag{QF9}
\]

Indeed `d>=a^2-epsilon_2>0`, and the exact difference has absolute value
`b|d-a^2|/(da^2)`. This distinguishes the error caused by finite-level
replica dependence from the error in the marginal itself. It does not
replace the companion `O(u)` marginal-to-reference comparison.

A simple rational rule, without optimizing constants, is

\[
 \boxed{0\le u\le1/16
 \quad\Longrightarrow\quad
 |\mathcal B_{\rm rep}-\mathcal B_{\rm marg}|\le80u^2.}
 \tag{QF10}
\]

For this rule use `s<=129/128` and `sqrt(3)<7/4`. They give
`a>7/10`, `epsilon_2<1/60`, `b<4`, and
`epsilon_2<(17/4)u^2`. Thus `d>9/20`, and the coefficient in (QF9) is
less than `34000/441<80`. The new finite checker verifies these rational
comparisons; it does not certify `u<=1/16` in the critical model.

These source constants are asserted for nonnegative `w` with its own
finite-free variance normalization. For a signed probe, the general theorem
still applies once its conditional-mean oscillations are bounded, for
example using the companion nonnegative envelope. Its free second moment
under the envelope normalization need not be one. A ratio statement then
needs a separate positive lower bound on that free second moment; the `1`
in (QF8) cannot be reused without justification.

### 2.1 Two affine rows using the actual free-state variance enclosure

The source variance enclosure CW7 in
[replica-collar-width.md](replica-collar-width.md) is a separate physical
input. For the prescribed infinite-volume zero-field free state,

\[
 1\le a_{\rm phys}=E_\mu X^2/v_0\le1+u^2.
 \tag{QF10a}
\]

The lower bound is GKS domain monotonicity. The upper bound uses DSS
conditional variance domination and the actual boundary mean bound `m`.
It is not asserted for every arbitrary boundary-conditioned law separately.

Let a certified finite computation supply a known number `zeta>=u^2`.
The actual independent product target satisfies
`a_phys in [1,1+zeta]` and `d_phys=a_phys^2`. Hence the following are
**additional target-valid affine restrictions** on the replica LP:

\[
\begin{gathered}
 1\le a\le1+\zeta,\qquad d\ge1,\\
 (2+\zeta)a-(1+\zeta/2)^2
 \ \le d\ \le
 (2+\zeta)a-(1+\zeta).
\end{gathered}
 \tag{QF10b}
\]

The last two rows have the same slope. The lower row is the tangent to
`a^2` at `a=1+zeta/2`; the upper row is its secant across
`[1,1+zeta]`. Their coefficients are known physical enclosure constants,
not unknown products of optimized moments. The floor `d>=1` follows from
the target identity `d_phys=a_phys^2` and (QF10a), so it can also be added
as a linear row. These restrictions are not claimed to follow automatically
from mixed DLR for an arbitrary candidate.

Put `c=1+zeta/2`. Subtracting `a^2` from the two parallel rows gives

\[
 -(a-c)^2\le d-a^2\le
 (a-1)(1+\zeta-a).
\]

Both squared distances are bounded by `zeta^2/4` on the specified mean
interval. Thus every candidate satisfying the added rows obeys

\[
 \boxed{|d-a^2|\le\zeta^2/4.}
 \tag{QF10c}
\]

Add the standard lifted zero-field Lebowitz row `b<=3d`, valid for the
nonnegative source in the actual product state. Since `a>=1` and `d>=1`,
the exact ratio difference now gives

\[
 \boxed{
 |\mathcal B_{\rm rep}-\mathcal B_{\rm marg}|
 =\frac{b|d-a^2|}{da^2}
 \le\frac34\zeta^2.
 }
 \tag{QF10d}
\]

For `zeta=u^2` this is quartic in the standardized collar mean. It requires
the additional physical interval, tangent/secant, and lifted Lebowitz rows;
it must not be attributed to the unrestricted relaxation of (QF7).
It still compares the replica expression with its own common marginal,
not directly with the actual physical marginal.

The same construction works without normalization. If independently
certified constants `0<L<=U` enclose the actual source variance, write
`V=E_Pi X^2`, `D=E_Pi X_1^2X_2^2`, and `c=(L+U)/2`. Add

\[
 L\le V\le U,\quad D\ge L^2,\qquad
 2cV-c^2\le D\le(L+U)V-LU.
 \tag{QF10e}
\]

Together with `E_Pi X^4<=3D`, this gives

\[
 |D-V^2|\le\frac{(U-L)^2}{4},\qquad
 |\mathcal B_{\rm rep}-\mathcal B_{\rm marg}|
 \le\frac{3(U-L)^2}{4L^2}.
 \tag{QF10f}
\]

Certified interval bounds on the finite-free variance and plus mean can
supply such `L,U` throughout a coupling interval. Their uncertainty must
be included in `U-L`; no endpoint monotonicity of a Binder ratio is assumed.
This provides a finite affine repair for a physical source variance, in
contrast with the earlier illustrative fixed-nearest-neighbor slice.

## 3. Completing the pinned polynomial on a physical collar

For a local spin monomial `sigma_A` in the interior, monotone coupling of
all boundary conditions between minus and plus gives

\[
 \delta_A\le2\sum_{x\in A}b_\Lambda(x),\qquad
 b_\Lambda(x)=E_\Lambda^+\sigma_x.
 \tag{QF11}
\]

The bound follows because a product can change only when at least one of
its spins disagrees, and its change is at most two. It uses the actual
finite interior graph and its actual nearest-neighbor boundary edges.

Assume independent whole-copy flip symmetry, so `mu_bar` is zero-field
spin-flip symmetric. For four distinct interior marks `i,a,b,c`, use RL1:

\[
 m=G_{ia},\ u=G_{ib},\ v=G_{ic},\quad
 x=G_{ab},\ y=G_{ac},\ z=G_{bc},\quad
 w=E\sigma_i\sigma_a\sigma_b\sigma_c.
\]

Let these be moments of the common marginal, and put

\[
 K=mz+uy+vx-w-2muv,
\]

with `Khat=E_Pi Phi_K` its linear replica lift. If
`B=max_{x in {i,a,b,c}} b_Lambda(x)`, every pair moment has oscillation
at most `4B` and conditional-mean modulus at most one. Applying
(QF3)--(QF4), while observing that the single moment `w` has no
factorization error, proves

\[
 \boxed{|\widehat K-K(\mu_{\rm bar})|
 \le36B^2+32B^3.}
 \tag{QF12}
\]

For the degree-three field-removal polynomial

\[
 F_t=K+t(mw-m^2z+muy+mvx-2xy),
\]

the four-point moment has oscillation at most `8B`. The same calculation
gives

\[
 \boxed{
 |\widehat F_t-F_t(\mu_{\rm bar})|
 \le(36+52t)B^2+(32+48t)B^3
 \le49B^2+44B^3\quad(t\le1/4).
 }
 \tag{QF13}
\]

For example, the additional `mw` term costs `8B^2`; the three cubic
moment products cost `3(12B^2+16B^3)`; and `2xy` costs `8B^2`.

Consequently a valid linear lifted row `Fhat_t>=0` implies the nonlinear
one-copy inequality
`F_t(mu_bar)>=-(49B^2+44B^3)` on the entire physically complete relaxation.
Likewise `Khat>=0` gives `K(mu_bar)>=-(36B^2+32B^3)`. A strict lifted
lower bound can be transferred by subtracting the same explicit error.
This is an objective-specific finite completion bound for the unknown
marginal, rather than an assumption that replicas already factor.

The argument applies term by term to the degree-three directional EM rows
in [cubic-terminal-sign.md](cubic-terminal-sign.md). New EM rows can improve
an LP, but they are not a replacement for the oscillation control required
to identify a lifted polynomial with the nonlinear polynomial of its
marginal.

Every site occurring in these observables must lie in the complete mixed-
DLR interior. The former seven-site model with only its central DLR equation
does not satisfy this requirement for leaf moments. If the whole seven-site
star is interior, all eighteen external neighbors must be represented; the
common support then has twenty-five sites.

## 4. What permutation extendibility adds, and what it does not

Suppose the `k`-copy law extends to `N>=k` exchangeable replicas with the
same complete mixed DLR conditions. For a finite vector of conditional
means `a(B_r)`, define

\[
 V=\operatorname{Cov}(a(B_1)),\qquad
 C=\operatorname{Cov}(a(B_1),a(B_2)).
\]

Copy symmetry makes `C` a symmetric matrix. Variances of differences of
two copies and of the sum of all `N` copies give the exact bounds

\[
 \boxed{-\frac{V}{N-1}\preceq C\preceq V.}
 \tag{QF14}
\]

For a scalar observable with conditional-mean range `delta`, this implies

\[
 -\frac{\delta^2}{4(N-1)}
 \le E_\Pi f^{(1)}f^{(2)}-\mu_{\rm bar}(f)^2
 \le\frac{\delta^2}{4}.
 \tag{QF15}
\]

Thus extendibility suppresses **negative** cross-copy covariance; it does
not suppress a positive variance of a shared boundary parameter. The
quadratic absolute bound itself already follows from (QF3) without an
extension.

The companion [replica-extendibility.md](replica-extendibility.md) supplies
a dimension-free finite mixture approximation, a quantitative localization
completion theorem, and an exact nearest-neighbor `Z^3` example with
extensions for every `N` but positive factorization defects. Its example
has all seven star spins interior. It separates the role of more replicas
from the physical collar information used in (QF11)--(QF13).

At the exact critical point and fixed marks, critical uniqueness makes
the plus-boundary means tend to zero as the spatial collar grows. This
turns the displayed local bounds into convergence statements. A useful
critical radius or a uniform growing-source rate remains an additional
physical estimate; increasing the replica count alone does not provide it.

## Sources and finite output

* [replica-bootstrap-lift.md](replica-bootstrap-lift.md), RL8--RL12:
  complete mixed-DLR disintegration and the monotone boundary coupling.
* [collar-moment-stability.md](collar-moment-stability.md), CM4/CM15:
  the source moment oscillations `4us` and `8 sqrt(3) u s^3` used in
  Section 2. Those are companion results, not independently rechecked here.
* [replica-collar-width.md](replica-collar-width.md), CW7: the actual
  free-state variance enclosure behind the additional affine rows
  (QF10a)--(QF10f). The affine square envelopes and the Binder correction
  are derived above; no actual value of the unknown marginal is assumed.
* [field-removal-pin-certificate.md](field-removal-pin-certificate.md)
  and [replica-bootstrap-lift.md](replica-bootstrap-lift.md), RL3:
  the original-model field deletion and the degree-three polynomial.
* Popoviciu's range-variance inequality, Cauchy--Schwarz, and exchangeable
  covariance block identities are elementary standard inputs; their uses
  are given explicitly above. No literature-priority claim is made.

[replica-extendibility-certificate.py](replica-extendibility-certificate.py)
and its [exact output](replica-extendibility-certificate.json) certify the
rational arithmetic for (QF10) together with the new physical graph
example in the companion note. They do not certify the analytic collar
premise or rerun an unchanged earlier checker.
