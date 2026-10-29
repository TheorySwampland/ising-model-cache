# An intrinsic thermal window for pressure, response and normalization

Date: 2026-10-28, America/Los_Angeles. Continuation from main
`56d8b6748f6528c962bb6f63b45124b61c485f04`. Direction 6; the complete
ENTRY.md was reread. This note develops an actual-model estimate from
finite-volume GKS/GHS, and uses the derivative bounds already derived in
this unit. It does not independently recheck those unchanged inputs.

## 1. Result and conventions

Let P_beta(h) denote the homogeneous magnetic pressure increment per site
of the nearest-neighbor Ising model on Z^3, with coupling beta on each
unordered nearest-neighbor edge and source h multiplying the spin sum.
Thus P_beta(0)=0, and P=P_beta_c is the pressure of the target model.
The source is dimensionless and is held fixed when beta is varied.

For every h>0 and 0<=beta_0<=beta_1,

\[
 \boxed{
 0\le\frac{h^2}{P_{\beta_0}(h)}
        -\frac{h^2}{P_{\beta_1}(h)}
 \le12(\beta_1-\beta_0).
 }
 \tag{TP1}
\]

This estimate is proved first on translation-invariant finite tori and
then passed to the pressure limit. It requires no temperature derivative
of the infinite-volume zero-field pressure at criticality.

Define the pressure-derived length in original lattice units by

\[
 \ell_P(h)=\frac{\sqrt{P(h)}}h,
 \qquad \tau(h)=12|\beta-\beta_c|\ell_P(h)^2.
 \tag{TP2}
\]

The quantity ell_P is a defined pressure scale; no equality with a
correlation length is asserted. TP1 gives a sufficient thermal window:
tau(h)->0 implies P_beta(h)/P(h)->1, even along a diagonal beta=beta(h).
The response derivatives in this statement always hold beta fixed.

The same ell_P appears independently in
[susceptibility-escape.md](susceptibility-escape.md): it is a lower
spatial scale for a fixed fraction of leading pressure response. The two
results identify a common intrinsic scale without identifying its exponent.

## 2. Finite-volume proof

On a cubic torus with N vertices and 3N edges, write

\[
 F_{\beta,N}(h)=\frac1N\log\frac{Z_{\beta,N}(h)}{Z_{\beta,N}(0)},
 \quad M_{\beta,N}(h)=\partial_hF_{\beta,N}(h),
 \quad\chi_{\beta,N}(h)=\partial_hM_{\beta,N}(h).
 \tag{TP3}
\]

Spin-flip symmetry gives M_beta,N(0)=0. Translation invariance makes
each one-site mean M_beta,N(h). For any edge uv, the exact cumulant
identity is

\[
 \frac{d}{dh}\langle\sigma_u\sigma_v\rangle_h
 =2M(h)\chi(h)+\sum_x
       \kappa_h(\sigma_u,\sigma_v,\sigma_x).
 \tag{TP4}
\]

GHS makes every third cumulant nonpositive. GKS makes the derivative of
the edge correlation under a nonnegative homogeneous field nonnegative.
Integrating TP4 from zero to h therefore gives

\[
 0\le\langle\sigma_u\sigma_v\rangle_h
        -\langle\sigma_u\sigma_v\rangle_0
 \le\int_0^h2M(t)\chi(t)\,dt=M(h)^2.
 \tag{TP5}
\]

Differentiate the finite pressure with respect to the actual edge coupling:

\[
 0\le\partial_\beta F_{\beta,N}(h)
 =\frac1N\sum_{uv}
    [\langle\sigma_u\sigma_v\rangle_h
        -\langle\sigma_u\sigma_v\rangle_0]
 \le3M_{\beta,N}(h)^2.
 \tag{TP6}
\]

The factor 3 counts unordered edges per vertex. GHS concavity of M and
M(0)=0 imply hM(h)<=2F(h). Hence

\[
 0\le\partial_\beta F_{\beta,N}(h)
              \le12\frac{F_{\beta,N}(h)^2}{h^2},
 \qquad
 -12\le\partial_\beta\frac{h^2}{F_{\beta,N}(h)}\le0.
 \tag{TP7}
\]

The denominator is positive: ferromagnetic comparison gives
F_beta,N(h)>=log cosh(h)>0. Integrating TP7 in beta proves TP1
at finite volume. The usual thermodynamic pressure limits exist for both
endpoint temperatures; passing to those limits proves TP1 as stated.
In dimension d the same proof gives 4d in place of 12.

The sharper finite-volume identity preceding TP7 retains
3(hM/F)^2 in place of 12. No limit of this running elasticity is used.

## 3. Two-sided pressure comparisons at the critical source

Fix h>0, put F=P_beta_c, G=P_beta, and let tau be TP2. When tau<1,

\[
 \boxed{
 \frac1{1+\tau}\le\frac{G(h)}{F(h)}\le\frac1{1-\tau}.
 }
 \tag{TP8}
\]

There is a stronger one-sided version: if beta>=beta_c the lower
bound is 1; if beta<=beta_c the upper bound is 1. This follows directly
from TP1, and states the monotone direction of the comparison.

To obtain derivative control one needs pressure comparison on a source
interval, not just at a single point. The actual pressure scale inequalities
pay that step. Convexity and GHS imply

\[
 \frac{P(y)}{y^2}\le2\frac{P(h)}{h^2}
       \quad(h/2\le y\le3h/2).
 \tag{TP9}
\]

For y<=h, use P(y)<=yP(h)/h; for y>=h, use the monotonicity of
P(y)/y^2. Thus tau(y)<=2tau(h) on this interval, with beta held fixed.
If tau(h)<=1/16, TP8 implies the convenient bound

\[
 |G(y)-F(y)|\le4\tau(h)F(y),\qquad h/2\le y\le3h/2.
 \tag{TP10}
\]

The sign of G-F is the same throughout the interval. This sign will
improve the second-difference estimate below.

## 4. Magnetization and susceptibility are stable in the same window

Define E_F=hF'/F and r_F=hF''/F'. The first-batch
[Lee--Yang derivative hierarchy](decimation-susceptibility.md), DS4,
applies at every nonnegative temperature: its finite-volume proof uses
only bounded nonnegative weighted Ising sums. In particular,

\[
 |F^{(4)}(y)|\le12F(y)/y^4,
 \qquad |G^{(4)}(y)|\le12G(y)/y^4,
 \qquad 1\le E_F,E_G\le2,\quad0\le r_F,r_G\le1.
 \tag{TP11}
\]

**Response theorem.** If tau=tau(h)<=1/16, then

\[
 \frac{h|G'(h)-F'(h)|}{F(h)}\le17\sqrt\tau,
 \qquad
 \frac{h^2|G''(h)-F''(h)|}{F(h)}\le37\sqrt\tau,
 \tag{TP12}
\]

and consequently

\[
 \boxed{|E_G(h)-E_F(h)|\le24\sqrt\tau,
 \qquad |r_G(h)-r_F(h)|\le64\sqrt\tau.}
 \tag{TP13}
\]

Here is the derivative argument with the two-sided error accounted for.
For the first derivative use convex secants at h(1+-delta), with
delta=sqrt(tau). TP10 bounds the perturbation of either secant by
at most 13tau F(h)/(delta h). The GHS second-derivative estimate
0<=F''(y)<=2F(y)/y^2 bounds the difference between a secant and
F'(h) by 4delta F(h)/h. This proves the first inequality in TP12.

For the second derivative use the symmetric second difference with
delta=tau^(1/4)<=1/2. Write e(y)=G(y)-F(y). Since e has constant
sign and |e(y)|<=4tau F(y),

\[
 |e(h+\delta h)-2e(h)+e(h-\delta h)|
 \le13\tau F(h).
 \tag{TP14}
\]

Indeed the sum of the two endpoint magnitudes is at most
4tau[(3/2)^2+1]F(h)=13tau F(h), and the doubled center
magnitude is at most 8tau F(h). They appear with opposite signs.

For either pressure the fourth derivative on [h/2,3h/2] is at most
96 times its value at h divided by h^4. This follows from TP11,
convexity below h and the GHS quadratic bound above h. The central
remainder is therefore at most 8delta^2 times that pressure at h
divided by h^2. Since G(h)<=2F(h), both remainders together cost
at most 24delta^2 F(h)/h^2. Adding TP14 divided by delta^2 h^2
gives 37sqrt(tau)F(h)/h^2, proving TP12.

Finally G(h)>=F(h)/(1+tau), G'(h)>=G(h)/h, and TP8 gives
|F(h)/G(h)-1|<=tau. Thus

\[
 |E_G-E_F|\le17(1+\tau)\sqrt\tau+2\tau,
 \quad
 |r_G-r_F|\le(37+17)(1+\tau)\sqrt\tau,
\]

which are bounded by the constants in TP13. No pressure power law
or lower bound on r_F is required. A relative estimate for G''/F''
would require such a lower bound and is not asserted.

## 5. Inverse normalizers and thermal diagonals

For every fixed beta>=0 define b_beta(a)=P_beta^(-1)(a^3), and put
b=b_beta_c. The inverse exists by the standard pressure bounds. At
the critical inverse source set

\[
 \tau_a=12|\beta-\beta_c|\frac{a^3}{b(a)^2}.
 \tag{TP15}
\]

For tau_a<=1/4,

\[
 \boxed{
 1-2\tau_a\le\frac{b_\beta(a)}{b(a)}\le1+\tau_a,
 \qquad
 \left|\log\frac{b_\beta(a)}{b(a)}\right|\le4\tau_a.
 }
 \tag{TP16}
\]

For beta>=beta_c monotonicity gives b_beta<=b. For the other
direction set theta=1-2tau_a. At y=theta b, convexity gives
P(y)<=theta a^3, and tau(y)<=tau_a/theta. Therefore
P_beta(y)<=theta^2 a^3/(theta-tau_a)<=a^3, because
theta(1-theta)>=tau_a for tau_a<=1/4. This proves the lower bound.
For beta<=beta_c, set theta=1+tau_a. At y=theta b,
P(y)>=theta a^3 and tau(y)<=tau_a, so TP8 gives
P_beta(y)>=theta a^3/(1+tau_a)=a^3. This proves the upper bound.

Let q_beta(a)=3/E_beta(b_beta(a)) be the inverse-normalizer
logarithmic derivative with beta held fixed. The earlier GHS bound
makes E_beta 2-Lipschitz in log h. For tau_a<=1/64, TP13 can be
used at h=b_beta(a), since its tau is at most 2tau_a. Together with
TP16 this gives

\[
 \boxed{|q_\beta(a)-q_{\beta_c}(a)|\le128\sqrt{\tau_a}.}
 \tag{TP17}
\]

For example the direct estimate is
3[24sqrt(2tau_a)+8tau_a], which is smaller than the displayed
constant. Likewise, using the 2-Lipschitz bound for r from DS28 gives
a matched-pressure susceptibility comparison of order sqrt(tau_a).

Equations TP16--TP17 may be evaluated along any beta=beta(a), but
TP17 remains a **frozen-temperature derivative**. It is not the derivative
of a varying-temperature diagonal. If beta(a) is C^1, that additional
term is explicit. With h(a)=b_beta(a)(a), at points where the
temperature derivative exists, implicit differentiation gives

\[
 \frac{d\log h(a)}{d\log a}
 =q_{\beta(a)}(a)
 -\frac{\partial_\beta P_{\beta(a)}(h(a))}
        {h(a)M_{\beta(a)}(h(a))}
       \frac{d\beta}{d\log a}.
 \tag{TP18}
\]

TP6 and hM<=2P give the following bound on that coefficient, first at
finite volume and then at differentiability points of the limit:

\[
 0\le\frac{\partial_\beta P_\beta(h)}{hM_\beta(h)}
          \le6\frac{P_\beta(h)}{h^2}.
 \tag{TP19}
\]

No differentiability of the infinite-volume zero-field pressure in beta
is needed for the diagonal bound. Here is an independent increment proof.
At finite volume the inverse pressure satisfies
|partial_beta log b_beta,N(a)|<=6a^3/b_beta,N(a)^2. Integrate between
two temperatures, then take the thermodynamic limit of the inverses:

\[
 |\log b_{\beta'}(a)-\log b_\beta(a)|
 \le\frac{6a^3|\beta'-\beta|}
 {\inf_{\gamma\in[\min(\beta,\beta'),\max(\beta,\beta')]}
          b_\gamma(a)^2}.
 \tag{TP19a}
\]

The inverse limits follow by monotonicity and continuity of the pressure;
the infimum is the endpoint with largest temperature. Split a nearby
diagonal increment into a mesh increment at frozen temperature and a
temperature increment at frozen mesh. TP19a and the continuous field
derivative then show that the diagonal is locally absolutely continuous
and that its derivative differs from q_beta(a)(a) by at most
6a^3|d beta/dlog a|/h(a)^2 almost everywhere. This proves the bound
even at paths where using a two-variable partial-derivative chain rule
would need additional justification.

Since h(a)>=b(a)/2 in the stated small window, a sufficient condition
for absolute logarithmic integrability of the diagonal derivative
difference from q_beta_c is

\[
 \int_0^{a_0}\left[
    \sqrt{\tau_a}
   +\frac{a^3}{b(a)^2}
      \left|\frac{d\beta}{d\log a}\right|
              \right]\frac{da}{a}<\infty.
 \tag{TP20}
\]

The corresponding integrand bound is 128sqrt(tau_a) plus 24
times the second displayed term. TP20 explicitly pays thermal motion;
pointwise closeness of a family of frozen pressures does not by itself
control differentiation along that family.

For values, the weaker condition tau_a->0 already gives
b_beta(a)(a)/b(a)->1. It transfers any existing fixed nonzero amplitude
or regular-variation conclusion without proving it. Since P(h)<=h
gives b(a)>=a^3, the very restrictive but exponent-free conditions
|beta(a)-beta_c|=O(a^(3+epsilon)) and
|d beta/dlog a|=O(a^(3+epsilon)), epsilon>0, imply TP20.
The sharper sufficient window is TP15, expressed in the actual pressure.

## 6. A joint thermal and exact-decimation window

The shared scale permits a useful constructive choice of field. For
critical exact decimation of period L, let Q_L have the original-volume
and source convention of [decimation-drift-transfer.md](decimation-drift-transfer.md).
Its small parameter and the thermal small parameter are

\[
 \epsilon_L(h)=\frac{h^2L^3}{P(h)}
                   =\frac{L^3}{\ell_P(h)^2},\qquad
 \tau(h)=12\delta\ell_P(h)^2,\quad
 \delta=|\beta-\beta_c|.
 \tag{TP21}
\]

Their product is the exact quantity 12delta L^3. Thus both parameters
can tend to zero only if delta L^3->0. Conversely this condition is
sufficient for the existence of sources along which both parameters
vanish, with quantitative pressure and response comparisons.

To see existence without assuming an exponent, ell_P(h)^2=P(h)/h^2
is continuous and nonincreasing in h by GHS, and tends to infinity
as h decreases to zero. The last assertion follows directly from the
established source comparison and critical susceptibility divergence:
for every fixed finite box B,

\[
 \log\mathbb E_\mu e^{hS_B}\le |B|P(h)
 \quad\Longrightarrow\quad
 \lim_{h\downarrow0}\frac{P(h)}{h^2}
       \ge\frac{\operatorname{Var}_\mu(S_B)}{2|B|}.
 \tag{TP22}
\]

By translation invariance and nonnegative correlations, the right side
is unbounded as B increases when the critical susceptibility is infinite.
Thus every sufficiently large proposed value of ell_P^2 is attained.

For any sequence L>=2 and delta>0 with
A=12delta L^3->0, choose h by

\[
 \ell_P(h)^2=L^3 A^{-2/3}.
 \tag{TP23}
\]

The selected h tends to zero, and epsilon_L=A^(2/3), tau=A^(1/3).
The existing decimation estimate has D_L=K sqrt(epsilon_L), so
the available pressure and response errors balance as follows:

\[
 \frac{Q_L(h)}{P(h)}=1+O(A^{1/3}),\qquad
 \frac{P_\beta(h)}{P(h)}=1+O(A^{1/3}),
\]
\[
 |E_{Q_L}(h)-E_{P_\beta}(h)|
       +|r_{Q_L}(h)-r_{P_\beta}(h)|=O(A^{1/6}).
 \tag{TP24}
\]

The constants depend on the fixed critical coupling and the proved
comparison constants, not on L or delta. This balances the available
bounds; it is not a claim of an optimal physical crossover exponent.
The necessity statement above concerns simultaneous vanishing of the
two defined error parameters, not a necessary condition for all possible
pressure comparisons. The case delta=0 has no thermal error and is
handled by choosing epsilon_L->0 directly.

This is an explicit compatible source window for a small thermal change
and exact critical decimation. It does not replace the critical retained
law by its local product limit, identify a fixed point, or compare an
arbitrary many-spin perturbation to a temperature change.

## 7. What the thermal estimate does not supply

Session 4's [thermal compensation][tc], TC18, identifies the same
dimensionless cost delta P(h)/h^2 for a coarse boundary-screening
algorithm. TP1 proves that cost is sufficient for homogeneous pressure
stability. It gives no estimate for an ordinary plus-boundary mean,
no subcritical cutset at the required radius and no control of the
mixed boundary response quotient. Those spatial obligations remain.

Likewise this note can control a nearest-neighbor thermal component in
the hardening comparison of session 7. Its generated longer-range and
many-spin action terms are not governed by TP1. Neither does the note
prove a rate for beta_c(g)-beta_c. The complete soft/hard critical
response cannot be obtained by treating it as this one thermal parameter.

At h=b(a), ell_P=a^(3/2)/b(a) in lattice units and
a ell_P=a^(5/2)/b(a) in continuum physical units. The parameter TP15
is 12|beta-beta_c|ell_P^2. No assumed exponent is used in identifying
this common spatial/thermal scale, and its existence as a defined
quantity does not establish scale invariance or fixed amplitude.

## 8. Sources and proof scope

* GKS and GHS are the classical finite ferromagnetic correlation inputs.
  The exact use of the third-cumulant sign is TP4--TP6. Primary source:
  Griffiths, Hurst and Sherman, *Concavity of magnetization of an Ising
  ferromagnet in a positive external field*, J. Math. Phys. 11 (1970),
  790--795, [DOI:10.1063/1.1665211](https://doi.org/10.1063/1.1665211).
* [Decimation susceptibility](decimation-susceptibility.md), DS4 and
  DS28: the bounded-variable Lee--Yang derivative hierarchy and the
  log-field response modulus. Their finite-volume proof applies to
  every ferromagnetic temperature used here. Newman--Wu,
  [Section 1 and Proposition 13](https://arxiv.org/html/1708.08820v3),
  states the positive weighted-spin Lee--Yang property and product input.
* [Pressure phase control](pressure-phase-control.md), PC4--PC9:
  the actual elasticity modulus used in TP17.
* [Session-4 thermal compensation][tc], especially TC4 and TC18:
  related boundary-screening cost and its distinct spatial obligation.
* [Session-2 source growth](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md),
  SG1, and the already adopted divergence of the original critical
  susceptibility: the short argument TP22. The critical free-state
  convention is the same throughout; no susceptibility of a different
  boundary prescription is substituted. The public inputs are
  Duminil-Copin--Tassion, [Proposition 2.2](https://arxiv.org/html/1502.03050v3),
  for critical susceptibility divergence, and
  Aizenman--Duminil-Copin--Sidoravicius,
  [critical magnetization continuity](https://arxiv.org/abs/1311.1937),
  which identifies the critical plus/free state in the present model.
* TP1 and TP6--TP24 are the new deductions written here. They concern
  the actual nearest-neighbor pressure and a specified thermal change;
  no full critical scaling limit or fixed amplitude is claimed.

[tc]: ../../critical-3d-ising-conformal-limit-phase-2-session-4/work/thermal-compensation.md
