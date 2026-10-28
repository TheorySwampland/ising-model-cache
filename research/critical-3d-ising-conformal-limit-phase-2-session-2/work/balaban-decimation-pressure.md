# Leading magnetic pressure under exact scalar decimation

Date: 2026-10-28 (America/Los_Angeles). Continuation after main
`c394e0d3`. The complete unit ENTRY.md was reread. This note derives
one pressure consequence of the lead's anchor-source flow estimate.
It does not recheck that estimate or the hidden-graph certificate.
All conclusions concern the prescribed critical nearest-neighbor
Ising free state and its actual decimated marginal.

## 1. Result and normalization

Fix an integer L>=2. Let mu be the original critical free state and
let nu_L be the law of tau_z=sigma_(Lz), indexed by z in Z^3. Define
the magnetic pressure increment **per retained site** by

\[
 P_{\mathrm{dec},L}(t)
 =\lim_{n\to\infty}\frac1{n^3}
   \log E_{\nu_L}\exp\left(t\sum_{z\in\{0,\ldots,n-1\}^3}\tau_z\right).
 \tag{BDP1}
\]

Its existence and its boundary convention are verified in Section 2.
The quantity to compare with the original pressure per original
site is

\[
 Q_L(h):=L^{-3}P_{\mathrm{dec},L}(L^3h).
 \tag{BDP2}
\]

The factor L^3 in the source compensates the retained site density;
the factor L^(-3) outside the pressure converts back to the original
volume. For every real h and every epsilon>0,

\[
 \boxed{
 P(h)\le Q_L(h)
 \le(1+\epsilon)P(h)
   +\frac{29}{2\beta_c}(1+\epsilon^{-1})h^2L^3.
 }
 \tag{BDP3}
\]

Optimizing epsilon gives the equivalent useful estimate

\[
 \boxed{
 P(h)\le Q_L(h)
 \le\left(\sqrt{P(h)}
          +\sqrt{\frac{29}{2\beta_c}}\,|h|L^{3/2}\right)^2.
 }
 \tag{BDP4}
\]

The critical magnetic lower bound already established in this unit,
P(h)>=A h^(4/3) for small h>0, implies h^2/P(h)->0. Consequently
for every fixed L,

\[
 \boxed{
 \frac{L^{-3}P_{\mathrm{dec},L}(L^3h)}{P(h)}\longrightarrow1
                  \qquad(h\to0).
 }
 \tag{BDP5}
\]

This identifies the same leading small-field pressure after the
explicit density/source conversion. It does not assert that the
two functions differ only by an analytic quadratic counterterm.

## 2. Infinite-state source pressure and finite-box boundary

Working directly in the translation-invariant state mu avoids any
compatibility restriction between L and a finite torus size. Put

\[
 C_n=\{0,\ldots,n-1\}^3,\qquad
 \Lambda_{n,L}=\{0,\ldots,nL-1\}^3,
 \qquad |\Lambda_{n,L}|=n^3L^3.
 \tag{BDP6}
\]

For any source H supported in a finite box Lambda, the nearest-neighbor
DLR specification compares its MGF in mu with the free-box MGF:

\[
 \left|
 \log E_\mu e^H
 -\log\frac{Z_\Lambda^{\mathrm f}(H)}{Z_\Lambda^{\mathrm f}(0)}
 \right|
 \le2\beta_c|\partial_e\Lambda|.
 \tag{BDP7}
\]

To prove this, fix the outside spin record. The crossing interaction
V_eta has absolute value at most beta_c |partial_e Lambda| for
every inside configuration. Each of the two partition functions,
with and without H, changes in logarithm by at most that amount.
Their ratio is thus between exp(plus or minus 2 beta_c |partial_e
Lambda|) times the free-box ratio. Integrating the conditional MGF
over the outside record preserves this two-sided multiplicative
bound. No field-strength-dependent boundary constant is involved.

For Lambda_(n,L), |partial_e Lambda|=6(nL)^2. Dividing (BDP7) by
its volume therefore gives an error at most 12 beta_c/(nL).
The homogeneous source H=h sum_Lambda sigma consequently has

\[
 \lim_{n\to\infty}\frac1{|\Lambda_{n,L}|}
              \log E_\mu e^{h\sum_\Lambda\sigma}=P(h),
 \tag{BDP8}
\]

with P exactly as in source-growth.md, SG7.

The periodic source H=t sum_(z in C_n) sigma_(Lz) is the restriction
of a period-L field to the same box. Its finite-range original
partition function has a thermodynamic pressure: tiling with boxes
whose sides are multiples of L changes the energy only by the
crossing nearest-neighbor bonds, an order-boundary error. The same
standard box-tiling argument used for SG7 therefore applies to this
periodic field. Equation (BDP7) identifies its pressure increment
with the infinite-state MGF limit. Multiplication by L^3 gives
precisely the limit per retained site in (BDP1).

Thus neither an assumed finite-volume boundary prescription for an
effective many-spin Hamiltonian nor an estimate on its interaction
norm is needed for (BDP1). It is the pressure of the actual marginal
nu_L, with its thermodynamic limit inherited from an original
finite-range periodic-field experiment. Its zero-field increment
is subtracted before changing the volume convention.

All thermodynamic limits below are taken at fixed h and fixed
integer L. An L depending on h is allowed afterwards, since the
inequality is uniform in L; no simultaneous box-size/small-field
limit is being asserted.

## 3. Exact translation average and the lower bound

In the same probability space define

\[
 X_{n,h}=h\sum_{x\in\Lambda_{n,L}}\sigma_x,\qquad
 Y_{n,h}^{(r)}=L^3h\sum_{z\in C_n}\sigma_{Lz+r},
 \quad r\in\{0,\ldots,L-1\}^3.
 \tag{BDP9}
\]

Every site of Lambda_(n,L) belongs to exactly one residue class, so

\[
 X_{n,h}=L^{-3}\sum_rY_{n,h}^{(r)}.
 \tag{BDP10}
\]

Each Y^(r) is a translate of Y^(0), and mu is translation invariant.
Convexity of the exponential now gives the finite-volume inequality

\[
 E_\mu e^{X_{n,h}}
 \le L^{-3}\sum_rE_\mu e^{Y_{n,h}^{(r)}}
 =E_\mu e^{Y_{n,h}^{(0)}}.
 \tag{BDP11}
\]

There is no boundary correction in (BDP10)--(BDP11): the source box
is a complete union of L-cells, and the sources are evaluated in
the infinite translation-invariant state. Dividing logarithms by
|Lambda_(n,L)| and using Section 2 proves P(h)<=Q_L(h).

## 4. Hölder, GHS and the supplied flow energy

The source difference R_(n,h)=Y_(n,h)^(0)-X_(n,h) has zero total
coefficient in each complete L-cell. The lead's flow estimate in
[balaban-scalar-decimation.md](balaban-scalar-decimation.md) supplies
a flow supported in those cells with energy at most
29 L^3 h^2 |Lambda_(n,L)|. Its original-state Gaussian domination
consequence, in variance-proxy convention, is

\[
 \log E_\mu e^{sR_{n,h}}
 \le\frac{s^2}{2}d_{n,h,L}^2,
 \qquad
 d_{n,h,L}^2\le\frac{29}{\beta_c}h^2L^3|\Lambda_{n,L}|,
 \quad s\in\mathbb R.
 \tag{BDP12}
\]

Only this source estimate is imported here. The hidden-graph
susceptibility and its period dependence do not enter the proof.

For h>=0 the finite-source function
F_n(h)=log E_mu exp(h sum_Lambda sigma) satisfies

\[
 F_n(ph)\le p^2F_n(h),\qquad p\ge1.
 \tag{BDP13}
\]

Indeed GHS makes F_n' concave on the positive axis. Spin flip gives
F_n'(0)=0, so integration yields F_n(h)>=h F_n'(h)/2 and hence
F_n(h)/h^2 is nonincreasing. One may obtain this first in finite
free exhaustions containing Lambda and pass their finite-source
derivatives to mu; all those derivatives concern a bounded spin
sum. This is the finite-source version of SG9. Spin flip covers
h<0 as well.

Take p=1+epsilon and its Hölder conjugate q=p/(p-1)=1+epsilon^(-1).
Since Y=X+R, Hölder and (BDP12) give

\[
\begin{aligned}
 \log E_\mu e^{Y_{n,h}^{(0)}}
 &\le\frac1p\log E_\mu e^{pX_{n,h}}
       +\frac1q\log E_\mu e^{qR_{n,h}}\\
 &\le p F_n(h)+\frac q2 d_{n,h,L}^2.
\end{aligned}
 \tag{BDP14}
\]

Divide by the original volume and take n to infinity. Equations
(BDP8), (BDP1)--(BDP2) and (BDP12) give exactly the upper bound in
(BDP3), including its source rescaling and the constant 29/(2 beta_c).

For h!=0 put A_L(h)=29 h^2L^3/(2 beta_c). Minimizing
epsilon P(h)+A_L(h)/epsilon over epsilon>0 gives
epsilon=sqrt(A_L(h)/P(h)). The remaining terms are P(h)+A_L(h),
which proves (BDP4). At h=0 both pressures vanish and the assertion
is immediate.

## 5. Leading pressure and the allowed period window

The magnetic input is already paid in
[pressure-record-selection.md](pressure-record-selection.md),
RS3--RS4: the critical magnetization lower bound M(h)>=c h^(1/3)
implies

\[
 P(h)\ge A h^{4/3},\qquad 0<h\le h_0.
 \tag{BDP15}
\]

Its cited primary proof is Duminil-Copin--Tassion,
[arXiv:1502.03050v3](https://arxiv.org/html/1502.03050v3), Proposition
2.3 and Section 2.6, with the same dimensionless spin source h.
This note uses the established lower bound; it does not assume a
pressure exponent or a matching upper power.

In particular h^2/P(h)<=A^(-1)h^(2/3)->0. Dividing (BDP4) by
P(h) gives the explicit relative estimate

\[
 0\le\frac{Q_L(h)}{P(h)}-1
 \le2\sqrt{\frac{29}{2\beta_c}\frac{h^2L^3}{P(h)}}
       +\frac{29}{2\beta_c}\frac{h^2L^3}{P(h)}.
 \tag{BDP16}
\]

For fixed L this proves (BDP5), with the actual rate bound
O(L^(3/2)|h|^(1/3)+L^3|h|^(2/3)). More generally any integer
period L=L(h)>=2 satisfying

\[
 \frac{h^2L(h)^3}{P(h)}\longrightarrow0
 \tag{BDP17}
\]

has the same leading pressure equivalence. The already available
lower bound makes L(h)=o(|h|^(-2/9)) a sufficient window. The more
precise condition is L(h)=o((P(h)/h^2)^(1/3)); no growth estimate
for the hidden susceptibility is needed within this source window.

For fixed L, equivalently,

\[
 P_{\mathrm{dec},L}(t)
       =L^3P(t/L^3)\,[1+o(1)]\qquad(t\to0).
 \tag{BDP18}
\]

Because P(h)/h^2 tends to infinity, an analytic quadratic background
is lower order. Equation (BDP18) therefore preserves the leading
nonanalytic magnetic pressure in the precise relative sense shown.
The bound does not prove that the additive error is O(h^2), nor
does it identify an analytic difference of the two pressures.

If a separate asymptotic P(h)~A_0 |h|^p were eventually proved,
(BDP18) would give
P_dec,L(t)~A_0 L^(3-3p)|t|^p. Likewise an established regular
variation index would be inherited. These are consequences of a
future hypothesis, not claims that the index or amplitude exists.

The period window remains smaller than the pressure length. In
the notation R(h)=P(h)^(-1/3), its natural upper scale divided by R
is (P(h)/h)^(2/3), which tends to zero by the already used critical
magnetization continuity. Thus (BDP17) does not justify replacing
one pressure-sized volume by one retained spin, and it does not
pay pressure-tangent noncollapse. It supplies a normalized pressure
comparison for the actual finite-step scalar decimation, independent
of its hidden-mass constants.

## Source and derivation record

* [balaban-scalar-decimation.md](balaban-scalar-decimation.md): the
  supplied cell-flow energy 29 L^3 sum w_x^2 and its original-state
  Gaussian domination consequence, used only as (BDP12).
* [source-growth.md](source-growth.md), SG7--SG9: the original pressure
  convention, finite-range boundary comparison and GHS dilation
  inequality. Section 2 above gives the direct infinite-state and
  periodic-source boundary argument needed here.
* [pressure-record-selection.md](pressure-record-selection.md),
  RS3--RS4: the already established actual magnetic lower bound
  paying h^2/P(h)->0. No unproved pressure power is substituted.
* BDP10--BDP14 are the exact translation/Jensen and Hölder deductions;
  BDP16--BDP18 are their optimized and small-field consequences.

