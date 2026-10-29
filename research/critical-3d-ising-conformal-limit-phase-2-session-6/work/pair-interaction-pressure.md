# Summable pair perturbations and a complete scalar hardening window

Date: 2026-10-28, America/Los_Angeles. Exploration from main
019237b81ace44cb09e2da689831736680094289. The unit ENTRY.md was reread
in full. Session 7 was read at that fixed snapshot; its files remain
unchanged. This note records new deductions with explicit adopted inputs,
without an independent-review or literature-priority claim.

**Fifth-batch continuation.** [physical-source-fk-pressure.md](physical-source-fk-pressure.md)
compares the complete bounded nonnegative physical source directly through
a hard ghost. It gives a global \(O(g^{-1})\) reciprocal-pressure error on
bounded field intervals and a direct inverse-normalizer certificate, with
no magnetic lower-power bound needed for that absolute estimate. The
pair-kernel and response derivations below retain their stated scope.

## 0. Outcome

The nearest-neighbor thermal pressure estimate extends to every
translation-invariant summable ferromagnetic pair kernel. Changes of
individual couplings may have either sign, provided the interpolation
remains ferromagnetic. The norm is the total absolute change of unordered
pair coupling per lattice site; no range weight or susceptibility factor
enters this norm.

The extension pays for the **entire first-order pair action** generated
by the quartic hardening expansion, including its range-two terms. Its
full many-spin remainder is kept separately. The resulting scalar
comparison has a useful consequence for the actual quartic family at its
own critical coupling:

\[
 \frac{\log(2g)}g\,\frac{P(h)}{h^2}\longrightarrow0
 \quad\Longrightarrow\quad
 \frac{{\cal P}_{\beta_c(g),g}(h)}{P(h)}\longrightarrow1,
 \tag{PI1}
\]

where $P$ is the target critical Ising pressure and ${\cal P}$ is the
actual soft-spin magnetic pressure, with both thermodynamic limits taken.
Magnetization and dimensionless susceptibility have quantitative
comparisons in the same window. These derivative conclusions are proved
using the Griffiths--Simon approximation of the **actual quartic model**,
not a correlation inequality for an arbitrary generated many-spin action.

This is a homogeneous pressure/response theorem. It does not identify
spatial field laws, a non-Gaussian scaling limit, a critical exponent,
or a fixed amplitude, and does not prove universality at any fixed $g$.

## 1. Pair conventions and the distance between interactions

Let $J=(J_z)_{z\in\mathbb Z^3}$ satisfy

\[
 J_0=0,\qquad J_z=J_{-z}\ge0,\qquad \sum_zJ_z<\infty.
 \tag{PI2}
\]

Use positive log weight
$\frac12\sum_{x,z}J_z\sigma_x\sigma_{x+z}
 +h\sum_x\sigma_x$, so each unordered pair is counted once. Let
$P_J(h)$ be the magnetic pressure increment per original lattice site,
with $P_J(0)=0$. The source $h$ is its actual coefficient in this
log weight and is held fixed when $J$ is changed.

For two such kernels set

\[
 d_\pm(J,K)=\frac12\sum_z(K_z-J_z)_\pm,\qquad
 d_{\rm pair}(J,K)=d_+(J,K)+d_-(J,K).
 \tag{PI3}
\]

The factor $1/2$ is essential. For two nearest-neighbor models on
$\mathbb Z^3$, $d_{\rm pair}=3|\beta_1-\beta_0|$.

**Pair pressure theorem.** For every $h>0$,

\[
 \boxed{
 -4d_+(J,K)\le
 \frac{h^2}{P_K(h)}-\frac{h^2}{P_J(h)}
 \le4d_-(J,K).
 }
 \tag{PI4}
\]

In particular
$|h^2/P_K-h^2/P_J|\le4d_{\rm pair}(J,K)$.
The two one-sided constants in (PI4) can be smaller than this
convenient symmetric bound. Ordered kernels retain the expected
monotonicity. No ordering of $J$ and $K$ is required for the theorem.

## 2. Proof and passage to summable interactions

First take finite-range kernels on a sufficiently large periodic cubic
torus with $N$ sites. Interpolate by $J_t=J+t(K-J)$, which is
ferromagnetic at every $0\le t\le1$. Let $F_t(h)$ be its finite pressure
increment and $M_t(h)=F_t'(h)$ the common one-site mean.

For every distinct pair $x,y$, the finite-volume GKS/GHS argument in
[thermal-pressure-window, TP4--TP5][thermal] gives

\[
 0\le
 \langle\sigma_x\sigma_y\rangle_{t,h}
 -\langle\sigma_x\sigma_y\rangle_{t,0}
 \le M_t(h)^2.
 \tag{PI5}
\]

This bound applies to a pair whether or not it was initially an
interaction edge. One direct derivation writes its homogeneous-field
derivative as $2M_t\chi_t$ plus a sum of nonpositive third cumulants,
then integrates from zero; finite-volume spin reversal gives $M_t(0)=0$.

Consequently the signed coupling derivative satisfies

\[
 -d_-M_t(h)^2\le\partial_tF_t(h)\le d_+M_t(h)^2.
 \tag{PI6}
\]

Here the torus edge count per site is exactly the measure in (PI3).
Since $hM_t(h)\le2F_t(h)$ by GHS concavity, and
$F_t(h)\ge\log\cosh h>0$,

\[
 -4d_+\le\partial_t\!\left(\frac{h^2}{F_t(h)}\right)
       \le4d_-.
 \tag{PI7}
\]

Integration in $t$ proves (PI4) on the torus; the thermodynamic pressure
limit proves it for finite-range kernels.

For a summable kernel, truncate at radius $R$. Removing the tail changes
the log weight in a finite volume by at most
$N d_{\rm pair}(J,J^{(R)})$. The pressure increment, being a difference
of two free energies, consequently changes by at most
$2d_{\rm pair}(J,J^{(R)})$, uniformly in volume and in real $h$.
Finite-range pressures are therefore uniformly Cauchy under this
truncation. This constructs the same summable-interaction pressure
limit and permits passage in (PI4), since its denominators stay at
least $\log\cosh h$. No first moment of the interaction range is needed.

The same argument applies to an absolutely continuous path in the
nonnegative summable cone. If

\[
 V_\pm(t)=\frac12\sum_z(\dot J_t(z))_\pm,\qquad
 V(t)=V_+(t)+V_-(t),
\]

then its reciprocal-pressure change is bounded below by
$-4\int V_+(t)dt$ and above by $4\int V_-(t)dt$.
The straight path gives (PI4) with no excess path length.
These statements allow signed perturbations of existing couplings;
they do not allow a negative pair coupling at an intermediate point.

## 3. Response and normalization in the pair window

Fix a reference $F=P_J$, a comparison $G=P_K$, and put

\[
 \tau(h)=4d_{\rm pair}(J,K)\frac{F(h)}{h^2}.
 \tag{PI8}
\]

For $\tau<1$, (PI4) implies

\[
 \frac1{1+\tau}\le\frac{G(h)}{F(h)}\le\frac1{1-\tau},
 \qquad \left|\frac{F(h)}{G(h)}-1\right|\le\tau.
 \tag{PI9}
\]

Every ferromagnetic pair pressure here inherits the finite-volume
Lee--Yang hierarchy from [decimation-susceptibility, DS4][susceptibility],

\[
 |F^{(k)}(h)|\le(k-1)!\frac{F'(h)}{h^{k-1}}
       \le2(k-1)!\frac{F(h)}{h^k},\quad k\ge2,
 \quad 1\le E_F:=\frac{hF'}F\le2,\quad
 0\le r_F:=\frac{hF''}{F'}\le1.
 \tag{PI10}
\]

The same is true for $G$. Finite-range and thermodynamic limits pass
these estimates on compact positive-field intervals by the derivative
compactness argument already used in DS4--DS12. Summable truncations do
as well, using the pressure convergence just proved. No zero-field
temperature derivative or uniqueness assumption at zero field is needed.

**Signed response bound.** For $\tau(h)\le1/16$,

\[
 \boxed{
 \frac{h|G'-F'|}{F}\le17\sqrt\tau,\qquad
 \frac{h^2|G''-F''|}{F}\le45\sqrt\tau,\qquad
 |E_G-E_F|\le24\sqrt\tau,\qquad
 |r_G-r_F|\le72\sqrt\tau.
 }
 \tag{PI11}
\]

All quantities in (PI11) are evaluated at $h$. To show explicitly the
cost of dropping interaction ordering, on $[h/2,3h/2]$ one has
$\tau(y)\le2\tau(h)$ and $|G(y)-F(y)|\le4\tau(h)F(y)$.
Convex secants with relative step $\delta=\sqrt\tau$ cost
$13\tau/\delta+4\delta$ in units $F(h)/h$, giving $17\sqrt\tau$.
For the symmetric second difference use $\delta=\tau^{1/4}$.
Its perturbation numerator now has the bound

\[
 |e(h+\delta h)-2e(h)+e(h-\delta h)|
 \le4\tau[(3/2)^2+2+1]F(h)=21\tau F(h).
 \tag{PI12}
\]

One cannot use the smaller ordered-sign constant from TP14 here:
$e=G-F$ may change sign with $h$. The fourth-derivative hierarchy
costs at most $24\delta^2F(h)/h^2$ for the two central remainders,
since $G(h)\le2F(h)$. Thus $21+24=45$ proves the second bound.
Finally convexity gives $G'(h)\ge G(h)/h$, and (PI9) gives

\[
 |E_G-E_F|\le17(1+\tau)\sqrt\tau+2\tau,\qquad
 |r_G-r_F|\le(45+17)(1+\tau)\sqrt\tau,
\]

which are bounded by (PI11). A relative comparison of $G''/F''$
still requires a positive lower bound on $r_F$.

### Inverse normalizers and a varying pair kernel

Write $b_J(a)=P_J^{-1}(a^3)$ and set
$\tau_a=4d_{\rm pair}(J,K)a^3/b_J(a)^2$. The same direct inverse
squeeze as in TP16, now using (PI9), yields

\[
 1-2\tau_a\le\frac{b_K(a)}{b_J(a)}\le1+\tau_a,\qquad
 \left|\log\frac{b_K(a)}{b_J(a)}\right|\le4\tau_a
 \quad(\tau_a\le1/4).
 \tag{PI13}
\]

It does not require ordered kernels: evaluate the pressure comparison
at $(1-2\tau_a)b_J$ and $(1+\tau_a)b_J$ and use the reference
convexity/GHS scale bounds. The frozen inverse derivatives
$q_J(a)=3/E_J(b_J(a))$ obey

\[
 |q_K(a)-q_J(a)|\le128\sqrt{\tau_a}
 \quad(\tau_a\le1/64),
 \tag{PI14}
\]

by (PI11), (PI13), and the established 2-Lipschitz log-field modulus
of $E$. These are derivatives at fixed kernels.

For clarity, motion of a kernel can also be paid. At fixed pressure
level $a^3$, the finite-volume inverse along a ferromagnetic path satisfies

\[
 \left|\frac{d}{dt}\log b_{J_t}(a)\right|
 \le V(t)\frac{M_{J_t}(b_{J_t})}{b_{J_t}}
 \le2V(t)\frac{a^3}{b_{J_t}(a)^2}.
 \tag{PI15}
\]

Integrate this inequality before taking the thermodynamic and range
limits. This gives the inverse increment bound without requiring a
temperature derivative of an infinite-volume zero-field free energy.
For a locally absolutely continuous kernel $J(a)$ in the summable cone,
let $V(a)=\frac12\sum_z|dJ_z(a)/d\log a|$. Splitting diagonal
increments into a frozen-kernel mesh increment and a frozen-mesh kernel
increment gives, almost everywhere,

\[
 \left|\frac{d\log b_{J(a)}(a)}{d\log a}-q_{J(a)}(a)\right|
 \le2V(a)\frac{a^3}{b_{J(a)}(a)^2}.
 \tag{PI16}
\]

Against a fixed reference $J_*$, small $\tau_a$ therefore gives
absolute integrability of the diagonal derivative error if

\[
 \int_0^{a_0}
 \left[\sqrt{\tau_a}
       +V(a)\frac{a^3}{b_{J_*}(a)^2}\right]\frac{da}{a}<\infty.
 \tag{PI17}
\]

This transfers a normalization criterion; it does not prove that the
reference normalization has a fixed pure-power amplitude.

## 4. Paying the complete first-order hardening pair action

Session 7's [local-effective-action.md, LE23--LE26][local] is uniform
in graph volume, bounded original coupling, and bounded real sources.
At zero source on the cubic lattice its full first-order sign action is

\[
 \beta\left(1-\frac3{8g}\right)
       \sum_{\langle xy\rangle}s_xs_y
 +\frac{\beta^2}{8g}
       \sum_x\sum_{\{y,z\}\subset N(x)}s_ys_z
 +\text{constant}.
 \tag{PI18}
\]

For $g\ge3/8$ this is a ferromagnetic pair model, denoted
$J^{(1)}_{\beta,g}$. Its nonzero displacement couplings are

| Displacements | Coupling per unordered pair |
| --- | --- |
| $\pm e_i$ | $\beta(1-3/(8g))$ |
| $\pm2e_i$ | $\beta^2/(8g)$ |
| $\pm e_i\pm e_j$, $i<j$ | $\beta^2/(4g)$ |

The face-diagonal multiplicity is two common neighbors. There are six
directed axis-double displacements and twelve directed face diagonals.
Against the nearest-neighbor model at the same $\beta$,

\[
 \boxed{
 d_-=\frac{9\beta}{8g},\qquad
 d_+=\frac{15\beta^2}{8g},\qquad
 d_{\rm pair}=\frac{9\beta+15\beta^2}{8g}.
 }
 \tag{PI19}
\]

Thus, writing $P^{(1)}_{\beta,g}=P_{J^{(1)}_{\beta,g}}$,

\[
 -\frac{15\beta^2}{2g}
 \le\frac{h^2}{P^{(1)}_{\beta,g}(h)}
       -\frac{h^2}{P_\beta(h)}
 \le\frac{9\beta}{2g}.
 \tag{PI20}
\]

This controls both signs of the first correction with their actual
multiplicities; it does not replace the range-two action by a
nearest-neighbor temperature shift.

Against the target critical coupling $\beta_I$, the exact distance is

\[
 d_{\rm pair}(J^{(1)}_{\beta,g},J_{\beta_I})
 =3\left|\beta\left(1-\frac3{8g}\right)-\beta_I\right|
       +\frac{15\beta^2}{8g}
 \le C_B\left(|\beta-\beta_I|+\frac1g\right)
 \tag{PI21}
\]

for bounded $\beta$. This is the pair cost used below.

For a translation-invariant finite-range base kernel $J$ to which
the local hardening theorem applies, the same algebra gives
$J^{(1)}=(1-3/(8g))J+(J*J)_{\ne0}/(8g)$. If
$j=\sum_zJ_z$, then

\[
 d_{\rm pair}(J^{(1)},J)
 \le\frac{3j+j^2-\sum_zJ_z^2}{16g}.
 \tag{PI22}
\]

The pair pressure theorem itself allows summable kernels. The imported
local hardening expansion assumes a bounded-degree graph; (PI22)
does not silently extend that expansion to an infinite-degree graph.

### The complete Gaussian walk kernel is another allowed example

The comparison model in session 7's [critical-shift-quantitative,
CQ15--CQ17][shift] has $v=1/(8g)$, $A=1+v$, nearest-neighbor
matrix $K$, and sign pair kernel
$Q=A^2K(I-vK)^{-1}$, with its diagonal discarded.
For $6\beta v<1$, all off-diagonal entries are nonnegative and
summable. The row-sum series gives

\[
 d_{\rm pair}(Q,K)
 \le3\beta\left[\frac{A^2}{1-6\beta v}-1\right]=O_B(g^{-1}).
 \tag{PI23}
\]

Hence (PI4) controls its homogeneous pressure directly. No
distance-weighted transport of the long edges is needed for this
pressure conclusion. This does not replace CQ's stronger comparison
of all spin monomial correlations, which has a different purpose.

## 5. The complete soft pressure is controlled in the pair window

Let ${\cal P}_{\beta,g}(h)$ denote the actual thermodynamic magnetic
pressure increment for the quartic model with positive log weight

\[
 \beta\sum_{\langle xy\rangle}\phi_x\phi_y
       -g\sum_x(\phi_x^2-1)^2+h\sum_x\phi_x .
 \tag{PI24}
\]

Fix a bounded nonnegative coupling interval containing $\beta_I$ and
a finite source bound $H_0>0$. The local expansion's constants are
uniform in $\beta$ in this interval, $|h|\le H_0$, and finite graph
volume, for all sufficiently large $g$. On a cubic torus, LE25 sends a
homogeneous source exactly to $s_{\beta,g}h$, where

\[
 s_{\beta,g}=1+\frac{12\beta-3}{16g}.
\]

Dividing LE26 by volume and taking the thermodynamic limit therefore
gives the full pressure comparison

\[
 \boxed{
 \left|{\cal P}_{\beta,g}(h)
       -\frac{h^2}{16g}
       -P^{(1)}_{\beta,g}(s_{\beta,g}h)\right|
       \le\frac{2C}{g^2}.
 }
 \tag{PI25}
\]

This use of LE26 keeps its complete source-dependent remainder, not just
its zero-source part. The required uniformity is present in LE3--LE4:
for fixed degree bound $D$, coupling bound $B$, real source bound $H_0$,
and any fixed $\kappa>0$,

\[
 \sup_x\sum_{S\ni x}e^{\kappa|S|}
             \|R_{g,S}(h,\cdot)\|_\infty\le C/g^2.
 \tag{PI26}
\]

The supports are connected, and the norm is that of each full local
function, rather than a sum of its Walsh coefficients. Constants may
depend on $D,B,H_0,\kappa$, not on volume or sign record. The bound
on the total log-generating-function remainder is consequently
$2C|V|/g^2$. One may instead use free boxes: the inhomogeneity of the
source multiplier at their boundary, and the omitted range-two bonds,
change the first-order sign free energy by $O(|\partial V|)$ at fixed
$g,h$. Bounded sign spins make these errors vanish per site. Both
constructions give (PI25).

Write $P=P_{\beta_I}$, and define

\[
 \ell_P(h)^2=\frac{P(h)}{h^2},\qquad
 \gamma_{\beta,g}=|\beta-\beta_I|+\frac1g,\qquad
 \theta_{\beta,g}(h)=\gamma_{\beta,g}\ell_P(h)^2.
 \tag{PI27}
\]

**Complete scalar hardening theorem.** There are constants
$h_0>0$, $g_0$, $\theta_0>0$, and $C_0<\infty$, depending only on
the indicated fixed coupling/source bounds and the adopted critical
magnetic lower bound, such that

\[
 \boxed{
 \left|\frac{{\cal P}_{\beta,g}(h)}{P(h)}-1\right|
       \le C_0\theta_{\beta,g}(h)
 }
 \tag{PI28}
\]

whenever $0<h\le h_0$, $g\ge g_0$, and
$\theta_{\beta,g}(h)\le\theta_0$.

**Proof.** The first-order pair cost (PI21) and (PI9), evaluated at
$s_{\beta,g}h$, give relative error $O(\theta_{\beta,g}(h))$.
Here $s_{\beta,g}=1+O(g^{-1})$, and the reference elasticity
$1\le E_P\le2$ gives
$P(s_{\beta,g}h)/P(h)=1+O(g^{-1})$ and comparability of
$\ell_P(s_{\beta,g}h)^2$ with $\ell_P(h)^2$.

The adopted critical magnetic lower bound is
$P(h)\ge A h^{4/3}$ for $0<h\le h_*$, with $A>0$
([decimation-drift-transfer, DT4][drift]). It implies
$\ell_P(h)^2\to\infty$, so we decrease $h_0$ to ensure
$\ell_P(h)^2\ge1$. Consequently the $O(g^{-1})$ source multiplier
error is $O(\theta)$, and the contact term in (PI25), divided by $P$,
is

\[
 \frac{h^2}{16gP(h)}
       =\frac1{16g\ell_P(h)^2}\le\frac{\theta}{16}.
\]

The absolute many-spin remainder is paid using the same magnetic bound:

\[
 \boxed{
 \frac1{g^2P(h)}
   \le A^{-3}\left(\frac{P(h)}{g h^2}\right)^2
   \le A^{-3}\theta_{\beta,g}(h)^2 .
 }
 \tag{PI29}
\]

Indeed this is exactly $P(h)^3\ge A^3h^4$.
Thus the complete remainder contributes $O(\theta^2)$, while the
pair/source terms contribute $O(\theta)$. Choosing $\theta_0$
small enough for the pair denominators proves (PI28). No expansion
in the total number of sites is made. $\square$

The scale $\ell_P$ is the same pressure-response length appearing
in [susceptibility-escape.md][escape] and
[thermal-pressure-window.md][thermal]. This identity does not identify
it with an actual correlation length or establish a sharp crossover
exponent.

## 6. Derivatives for the actual quartic pressure

The absolute real-source remainder in LE26 cannot itself be
differentiated. A separate structure of the actual soft model closes
this gap.

**Quartic derivative lemma.** For any fixed finite ferromagnetic graph,
$g>0$, and nonnegative pair couplings, its homogeneous quartic magnetic
pressure increment $U$ obeys

\[
 |U^{(k)}(h)|\le(k-1)!\frac{U'(h)}{h^{k-1}}
       \le2(k-1)!\frac{U(h)}{h^k},\quad k\ge2,
 \qquad 1\le E_U\le2,\quad 0\le r_U\le1.
 \tag{PI30}
\]

The same bounds hold for its thermodynamic pressure at $h>0$.

**Justification.** The single-site density in (PI24) is proportional
to $\exp[-g\phi^4+2g\phi^2]$. It is in the
Griffiths--Simon class for every $g>0$: this is the quartic family in
Duminil-Copin--Panis, Proposition 3.2, and in the explicit construction
of Gunaratnam--Panagiotis--Panis--Severo (GPPS), Definition 3.23 and
Proposition 3.24. In that construction each soft spin is a positive
multiple of a ferromagnetic Ising block sum. GPPS Proposition 3.24
gives convergence of every finite-volume moment at every nonnegative
source. Their convention uses $\beta h$ as source coefficient; replace
their field by $h/\beta$ to match (PI24). Here $\beta$ is bounded
away from zero near $\beta_I$; the independent-site case can also
be treated directly.

Apply the finite weighted-Ising bound DS4 to the sum of the positive
block spins, dividing by the number of original sites. At a fixed
$h>0$, each derivative of order at least one is a polynomial in
tilted finite-volume moments. Moment convergence therefore passes the
first inequality of (PI30) to the actual soft model, at every fixed
derivative order. The GHS third-cumulant sign passes by the same
argument. Finite-volume evenness gives $U'(0)=0$; concavity of $U'$
then gives $hU'(h)\le2U(h)$ and $hU''(h)\le U'(h)$.
Convexity gives $hU'(h)\ge U(h)$ and $U''\ge0$.
These prove the rest of (PI30). No assertion about a hypothetical
many-spin interpolation is used.

For the thermodynamic passage, finite-volume pressures are uniformly
bounded on compact positive-field intervals. In the present parameter
window this follows directly from (PI25)'s finite-volume form and
$P^{(1)}_V(s h)\le s h$; more generally quartic confinement supplies
such a bound at each fixed set of couplings. Equation (PI30) then gives
uniform derivative bounds of all orders. Arzela--Ascoli and integration
identify every derivative limit with that of the thermodynamic pressure,
as in DS4--DS12. The full sequence and all the inequalities converge.

In particular $E_U$ and $r_U$ are 2-Lipschitz in $\log h$.
Indeed
$dE_U/d\log h=E_U(1+r_U-E_U)$, while
$dr_U/d\log h=r_U(1-r_U)+h^2U'''/U'$;
the stated ranges, GHS, and (PI30) bound each derivative in absolute
value by two.

**Complete scalar response theorem.** Under the hypotheses of (PI28),
after decreasing $h_0$ and $\theta_0$ if necessary, $U={\cal P}_{\beta,g}$
satisfies

\[
 \boxed{
 \frac{h|U'(h)-P'(h)|}{P(h)}
 +\frac{h^2|U''(h)-P''(h)|}{P(h)}
 +|E_U(h)-E_P(h)|+|r_U(h)-r_P(h)|
 \le C_1\sqrt{\theta_{\beta,g}(h)} .
 }
 \tag{PI31}
\]

To see the rate without differentiating a remainder, fix $\beta,g,h$
and compare the pressures at nearby fields. On $[h/2,3h/2]$,
$\ell_P(y)^2\le2\ell_P(h)^2$, so (PI28) gives a uniform
relative error $O(\theta_{\beta,g}(h))$ throughout this interval.
Convex secants of relative step $\delta=\sqrt\theta$ give the
first-derivative error $O(\sqrt\theta)P(h)/h$. Symmetric second
differences of relative step $\delta=\theta^{1/4}$ have perturbation
error $O(\theta/\delta^2)P(h)/h^2$ and, by the fourth-derivative
case of (PI30), remainder $O(\delta^2)P(h)/h^2$.
This proves the second-derivative rate. Finally $U\asymp P$,
$U'\ge U/h$, and $r_P\le1$ give the elasticity and $r$ bounds
by quotient subtraction. Constants are independent of volume,
$\beta,g,h$ within the stated window.

The derivatives in (PI31) always hold $\beta,g$ fixed. The
magnetization comparison is relative as well, since $P'\ge P/h$.
A relative susceptibility conclusion $U''/P''\to1$ additionally
requires a lower bound on $r_P=hP''/P'$. No such lower bound is
asserted here.

## 7. Its own critical coupling and inverse normalization

Session 7's [critical-shift-quantitative, CQ3--CQ5][shift], at the
pinned snapshot, proves the two-sided quantitative localization

\[
 |\beta_c(g)-\beta_I|
       =O\!\left(\frac{\log(2g)}g\right).
 \tag{PI32}
\]

Define

\[
 \zeta_g(h)=\frac{\log(2g)}g\,\frac{P(h)}{h^2}.
 \tag{PI33}
\]

Equations (PI28) and (PI31), now for the actual quartic family at
its own critical point, give

\[
 \frac{{\cal P}_{\beta_c(g),g}(h)}{P(h)}
       =1+O(\zeta_g(h)),\qquad
 \text{the four response errors in (PI31)}
       =O(\sqrt{\zeta_g(h)}).
 \tag{PI34}
\]

These statements apply along every diagonal $h\downarrow0$, $g\to\infty$
with $\zeta_g(h)\to0$, with each thermodynamic pressure already taken.
They are not assertions about fixed-$g$ critical exponents or fixed-$g$
critical scaling laws. An explicit sufficient choice needing no exponent
is $g(h)=h^{-1-\varepsilon}$, for any $\varepsilon>0$:
$P(h)\le h$ gives $\zeta_g(h)\le\log(2g)/(g h)\to0$.
The pressure-dependent condition (PI33) can be much less restrictive.

For the unit's normalization let

\[
 b(a)=P^{-1}(a^3),\qquad
 \widehat b_g(a)={\cal P}_{\beta_c(g),g}^{-1}(a^3),\qquad
 \zeta_{g,a}=\frac{\log(2g)}g\,\frac{a^3}{b(a)^2}.
 \tag{PI35}
\]

The convex pressure bounds applied to (PI34) at
$(1\pm C\zeta_{g,a})b(a)$ give

\[
 \boxed{
 \frac{\widehat b_g(a)}{b(a)}=1+O(\zeta_{g,a}),\qquad
 \left|\frac3{E_{{\cal P}_{\beta_c(g),g}}
                    (\widehat b_g(a))}
          -\frac3{E_P(b(a))}\right|
       =O(\sqrt{\zeta_{g,a}}).
 }
 \tag{PI36}
\]

The matching-field $r$ values have the same
$O(\sqrt{\zeta_{g,a}})$ difference, by their log-field modulus.
In (PI36) the inverse elasticity for the soft model is computed at
fixed $g$ and fixed $\beta_c(g)$. A total derivative along
$g=g(a)$ is a different quantity and is not controlled by (PI36);
no regularity of the function $\beta_c(g)$ is being assumed.

If the reference inverse already has a pure-power amplitude or a
regular-variation limit, asymptotic equality in (PI36) transfers it
along such a hardening diagonal. It does not supply either missing
reference property. Nor does the scalar comparison transfer a fixed
spatial-source characteristic function or any joint field law.

## 8. What the pair estimate does and does not pay

**Fourth-batch continuation.** Session 7 has improved the absolute
critical shift to \(O(g^{-1})\), so the logarithm in PI32--PI36 is no
longer necessary in the same scalar argument.
[weak-even-fk-comparison.md](weak-even-fk-comparison.md) now gives a
finite comparison for a sufficiently small complete even remainder,
including \(O(g^{-2})\) matching to the full first-order pair critical
surface. [magnetic-thermal-modulus.md](magnetic-thermal-modulus.md)
separately compares the actual homogeneous infinite-volume spatial
fields under an explicit pressure-dependent condition. The historical
limits stated below describe the scope of the present note's proof.

The finite-interaction comparison (PI4) applies throughout a path of
ferromagnetic **pair** models. It permits arbitrary signed changes
within that cone and summable long-range pair tails. This is why it
pays the complete first-order LE23 action and the complete Gaussian
walk kernel.

The genuine many-spin remainder is handled in (PI25)--(PI29) only
through its absolute real-source pressure bound. The derivative theorem
then uses the independent Griffiths--Simon structure of the actual
quartic family. An arbitrary effective many-spin model need not possess
that structure, and it is not included in (PI4) or (PI30). In particular
we obtain no sign-record temperature sandwich of the kind excluded
by LE29.

The companion [local-even-response.md][local-even] bounds the tangent
response of arbitrary even local scores at an actual ferromagnetic
pair reference. Its FK-forest cost for a connected support of size $k$
is absorbed by the LE remainder norm (PI26) when the fixed activity
weight $\kappa$ exceeds $\log(2c_\beta)$, with
$c_\beta=2/(1-e^{-2\beta})-1$. This is a complementary tangent
statement, not a justification of a finite many-spin interpolation.
The full scalar theorem above does not need such an interpolation.

## 9. Source and provenance ledger

The new deductions are (PI4), its signed/summable path extension,
the signed response and inverse bounds, the exact first-order coupling
budget (PI19), and the complete scalar window (PI28)--(PI36).
They use the following explicitly adopted inputs.

- [thermal-pressure-window.md][thermal], TP4--TP10:
  finite-volume GKS/GHS pair-response bound, reciprocal-pressure
  method, and thermodynamic passage. The present note extends its
  nearest-neighbor temperature direction to arbitrary summable pair
  directions.
- [decimation-susceptibility.md][susceptibility], DS4--DS12:
  the finite weighted-Ising Lee--Yang derivative hierarchy and
  derivative compactness argument.
- [decimation-drift-transfer.md][drift], DT4:
  the actual critical magnetic lower bound
  $P(h)\ge A h^{4/3}$. Its primary provenance there is
  Duminil-Copin--Tassion, Proposition 2.3,
  [arXiv:1502.03050v3](https://arxiv.org/html/1502.03050v3).
  Here it is adopted, not independently re-proved.
- Session 7, [local-effective-action.md][local], LE3--LE4 and
  LE23--LE26, read directly from snapshot
  `019237b81ace44cb09e2da689831736680094289`,
  file blob `3f09e4ce44fe0bbf1a9702f9d51eef41f37004f4`:
  volume/source-uniform complete local expansion, first-order pair
  action, source multiplier, contact term, and full pressure remainder.
- Session 7, [critical-shift-quantitative.md][shift],
  CQ3--CQ5 and CQ15--CQ17, at the same snapshot,
  file blob `a427c924aa5bd555c1f776c71577693583afc0e0`:
  the already proved two-sided critical shift bound and the
  Gaussian walk pair kernel.
- Gunaratnam--Panagiotis--Panis--Severo,
  *Random tangled currents for $\varphi^4$: translation invariant
  Gibbs measures and continuity of the phase transition*,
  Definition 3.23 and Proposition 3.24,
  [arXiv:2211.00319v2](https://arxiv.org/html/2211.00319v2):
  explicitly verified here for positive weighted Ising block spins
  and all finite-volume moments at nonnegative source. Session 7's
  [quartic-transfer.md][quartic], section 4, already uses this input
  for GHS; (PI30) also passes the full derivative hierarchy.
- Duminil-Copin--Panis, *New lower bounds for the (near) critical
  Ising and $\varphi^4$ models' two-point functions*,
  Proposition 3.2,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2):
  explicitly verified membership of every density
  proportional to $e^{-g\phi^4-a\phi^2}$, $g>0$, $a\in\mathbb R$,
  in the Griffiths--Simon class.

Only the current unit's work note is changed. The imported session 7
results retain their original scope and have not been upgraded to
field convergence, fixed amplitudes, or conformal invariance.

[thermal]: thermal-pressure-window.md
[susceptibility]: decimation-susceptibility.md
[drift]: decimation-drift-transfer.md
[escape]: susceptibility-escape.md
[local-even]: local-even-response.md
[local]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/local-effective-action.md
[shift]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-shift-quantitative.md
[quartic]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/quartic-transfer.md
