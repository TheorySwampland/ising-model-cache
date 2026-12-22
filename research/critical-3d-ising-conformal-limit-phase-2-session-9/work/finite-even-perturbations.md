# Finite even perturbations through an exact positive FK lift

Date: 2026-10-28 (America/Los_Angeles). Fourth exploratory batch, starting
from `main@64f94979ed2fff7b8623f0e20c02447b33f4c6db`. The complete
[ENTRY.md](../ENTRY.md) was reread. This is an author derivation without
independent review or a claim of literature priority.

**Concurrent-source update.** During integration, session 6 published
[weak-even-fk-comparison.md][parallel-even] at
`756b8757d63a79329b7747cb19a0de676afe130b`; it was then read in full.
That note gives a broader positive FK lift under an exponential connected-
support norm, using grouped overlap polymers and a stated abstract cluster
theorem. Its finite-strength and pressure conclusions already cover the
fixed-range class below. This record retains an elementary parallel-copy
construction, its explicit localized source bound, and its application to
the session-9 core. The overlapping comparison is credited to the parallel
result as well; no priority claim is made and its broader integration
problem is not listed as still wholly open.

## 1. Outcome and the remaining restriction

Every sufficiently small **fixed finite-range spin-flip-even interaction**
can be compared at finite strength with ordinary ferromagnetic pair
couplings. The comparison is exact, uniform in the containing volume,
and permits signed multispin coefficients. Its smallness constant depends
on the interaction supports and their overlap.

The construction gives a positive FK representation on a multigraph:
split each original edge coupling among finitely many parallel copies,
assign separate copies to the separate local interaction factors, and
apply the finite inverse spin-to-bond channel to each exponential factor.
The product of inverse factors is then exact and positive. Conditional
edge odds are bounded between ordinary FK odds at nearby pair couplings.
No attractiveness or GHS inequality is asserted for the perturbed
multispin spin law.

There are two useful consequences.

1. For a homogeneous fixed finite-range perturbation of size $\alpha$,
   its magnetic pressure increment $P_U(h)$ obeys
   $$
   \boxed{
   P_{\beta-C\alpha}(h)\le P_U(h)\le P_{\beta+C\alpha}(h),\qquad
   \left|\frac{h^2}{P_U(h)}-\frac{h^2}{P_\beta(h)}\right|
   \le12C\alpha.}
   \tag{FP1}
   $$
   This integrates the fixed-range even tangent at the pair reference;
   it does not integrate a GHS estimate through multispin measures.
2. For localized perturbations in the actual infinite critical Ising
   background, a weighted Green-potential budget controls the complete
   complex magnetic generating function and every fixed mixed moment.
   In a box of radius $R$, $\alpha_R R^2\to0$ suffices, with the original
   spin normalization unchanged.

The comparison does not select a compensated critical curve or identify a
thermal primary. The parallel-copy proof itself is not uniform for arbitrary
growing supports; the broader norm result is supplied by [session 6][parallel-even]
through a different construction. The actual scalar core is one fixed-range
application; its response at unit perturbation strength remains an open
part of the Ward problem.

## 2. A finite graph and dedicated edge copies

Let $G=(V,E)$ be a finite connected graph, with pair couplings $J_e>0$.
Fields $h_v\ge0$ are allowed. Let $F_\ell$ be even spin functions supported
on fixed finite sets $S_\ell$, and choose a finite tree $T_\ell$ in the
positive-coupling graph containing $S_\ell$. The perturbation is

$$
U(\sigma)=\sum_\ell\lambda_\ell F_\ell(\sigma).
\tag{FP2}
$$

For every original edge $e$, let $m_e$ be the number of chosen trees using
it. Replace $e$ by $m_e+1$ parallel edges, each of coupling

$$
j_{e,r}=J_e/(m_e+1).
\tag{FP3}
$$

Assign one distinct copy to each $T_\ell$ that uses $e$ and leave one
reserve copy. The dedicated edge sets $\widetilde T_\ell$ are disjoint
as sets of multigraph edges, even when their vertices and original edges
overlap. Summing the parallel couplings returns exactly $J_e$, so this
changes the auxiliary representation and not the unperturbed spin law.

For a dedicated edge $f$ of coupling $j_f$, set

$$
p_f=1-e^{-2j_f},\qquad
L_f(\omega_f)=\frac{2\omega_f}{p_f}-1,\qquad
c_f=\frac2{p_f}-1\ge1.
\tag{FP4}
$$

In the ordinary Edwards--Sokal joint law, all multigraph edges are
independent conditional on the spins, and

$$
\mathbb P(\omega_f=1\mid\sigma)
=p_f\mathbf1_{\{\sigma_{f^-}=\sigma_{f^+}\}},\qquad
\mathbb E[L_f\mid\sigma]=\sigma_{f^-}\sigma_{f^+}.
\tag{FP5}
$$

For each even $A\subseteq S_\ell$, the tree has a unique edge subset
$E_{\ell,A}$ with odd boundary $A$. Define the finite linear inverse

$$
\mathcal I_\ell f(\omega)
=\sum_{\substack{A\subseteq S_\ell\\|A|\text{ even}}}
\widehat f_A\prod_{e\in E_{\ell,A}}L_e(\omega_e).
\tag{FP6}
$$

The empty product is one. From (FP5),

$$
\mathbb E[\mathcal I_\ell f\mid\sigma]=f(\sigma),\qquad
\mathcal I_\ell1=1.
\tag{FP7}
$$

This is the finite inverse channel from session 6's
[local-even-response.md, LE4--LE6][even]. The present extension applies
it to exponential factors on dedicated copies, rather than multiplying
inverses on shared bond variables.

## 3. Positivity and the exact multispin marginal

Put

$$
H_\ell=\mathcal I_\ell(e^{\lambda_\ell F_\ell}),\qquad
A_\ell=\sum_{A\text{ even}}\prod_{e\in E_{\ell,A}}c_e,\qquad
M_\ell=\|F_\ell\|_\infty.
\tag{FP8}
$$

Every Walsh coefficient of $e^{\lambda F}-1$ has absolute value at most
$e^{|\lambda|M}-1$. Therefore

$$
\|H_\ell-1\|_\infty
\le\delta_\ell:=A_\ell(e^{|\lambda_\ell|M_\ell}-1).
\tag{FP9}
$$

Assume $\delta_\ell\le1/2$ for every $\ell$. Then each $H_\ell$ is
strictly positive. Conditional independence of the **dedicated** edge
sets now gives the exact product identity

$$
\boxed{
\mathbb E\!\left[\prod_\ell H_\ell(\omega)\,\middle|\,\sigma\right]
=\prod_\ell e^{\lambda_\ell F_\ell(\sigma)}=e^{U(\sigma)}.}
\tag{FP10}
$$

Weight the original joint spin/bond law by $\prod_\ell H_\ell$ and
normalize. Its spin marginal is precisely

$$
\mu_{J,U,h}(d\sigma)
=\frac{e^{U(\sigma)}}{\mu_{J,h}(e^U)}\mu_{J,h}(d\sigma).
\tag{FP11}
$$

Its bond marginal is an ordinary $q=2$ multigraph FK measure multiplied
by the positive local factors $H_\ell$. Its conditional cluster-color
law is unchanged, because the new weight depends only on the bonds.
Nonnegative fields use the usual ghost vertex, whose cluster has fixed
plus color; all other clusters have independent fair colors.

The copies are essential. On a single shared edge,
$\mathbb E[L_e^2\mid\sigma]$ need not equal one. For example, at
$p_e=1/2$, $L_e$ takes values $-1,3$, and

$$
\mathbb E[L_e^2\mid\sigma]=
\begin{cases}5,&\sigma_{e^-}\sigma_{e^+}=1,\\
1,&\sigma_{e^-}\sigma_{e^+}=-1.
\end{cases}
\tag{FP12}
$$

Thus multiplying two local inverse factors that reuse this edge changes
the spin interaction. Assigning distinct copies removes that error
exactly, without a volume-dependent expansion remainder.

## 4. The FK and spin-monomial sandwiches

Let $\widehat\phi$ be the weighted bond law. Conditional on all other
edges, the ordinary FK odds of opening $e$ are

$$
\frac{p_e}{1-p_e}\,2^{-\mathbf1_{\{e^-\not\leftrightarrow e^+\}}}.
\tag{FP13}
$$

For a dedicated edge in $\widetilde T_\ell$, the weight changes these
odds by $H_\ell(\omega_e=1)/H_\ell(\omega_e=0)$, a factor in
$[e^{-\eta_\ell},e^{\eta_\ell}]$, where

$$
\eta_\ell=\log\frac{1+\delta_\ell}{1-\delta_\ell}.
\tag{FP14}
$$

Set, on that copy,

$$
\frac{p_e^\pm}{1-p_e^\pm}
=e^{\pm\eta_\ell}\frac{p_e}{1-p_e},\qquad
j_e^\pm=\frac12\log\!left[1+e^{\pm\eta_\ell}(e^{2j_e}-1)\right].
\tag{FP15}
$$

Leave reserve copies and ghost edges unchanged. Then

$$
\boxed{\phi_{p^-}\preceq\widehat\phi\preceq\phi_{p^+}.}
\tag{FP16}
$$

Here is a direct justification that does not assume $\widehat\phi$ is
attractive. Its one-edge conditional probability is between the two
reference probabilities at the same configuration. The upper reference
is increasing in all other edge coordinates. Thus, whenever
$\omega\le\omega^+$, its update probability at $\omega^+$ exceeds the
weighted law's update probability at $\omega$. A common uniform random
variable preserves this ordering in coupled heat-bath updates. The lower
comparison is identical. Positivity makes each finite chain irreducible,
so taking equilibrium limits gives (FP16).

For any spin set $A$, conditional cluster coloring gives the indicator
$I_A^g$ that every cluster other than the ghost cluster contains an even
number of vertices of $A$. At zero field this is the analogous condition
on every cluster, and is identically false for odd $|A|$. These events
are increasing in the bonds: merging clusters preserves the condition
once it holds. Consequently (FP16) gives

$$
\boxed{
\mu_{J^-,h}(\sigma_A)
\le\mu_{J,U,h}(\sigma_A)
\le\mu_{J^+,h}(\sigma_A),\qquad h\ge0,}
\tag{FP17}
$$

where $J_e^\pm$ on an original edge is the sum of its parallel-copy
couplings. Repeated spin labels reduce by parity, so the same statement
covers every spin monomial. There is no stochastic ordering assertion
for arbitrary spin functions and no assertion of FKG for $\mu_{J,U,h}$.

Because the derivative of the right side of (FP15) with respect to its
log-odds shift is between zero and $1/2$,

$$
0\le J_e^+-J_e\le\varepsilon_e,\qquad
0\le J_e-J_e^-\le\varepsilon_e,\qquad
\varepsilon_e=\frac12\sum_{\ell:e\in T_\ell}\eta_\ell.
\tag{FP18}
$$

If $J_e\ge j_*>0$, the family has uniformly bounded tree sizes and
uniformly bounded edge load $m_e\le K$, and $M_\ell\le M_*$, then
$A_\ell\le A_*<\infty$. There are constants $\lambda_*,C$ depending
only on these data such that

$$
\sup_\ell|\lambda_\ell|\le\lambda_*
\quad\Longrightarrow\quad
\delta_\ell\le1/2,\qquad
\varepsilon_e\le C\sum_{\ell:e\in T_\ell}|\lambda_\ell|.
\tag{FP19}
$$

For example take
$\lambda_*\le M_*^{-1}\log(1+(2A_*)^{-1})$ when $M_*>0$ and use
$\eta_\ell\le4A_*M_*e^{\lambda_*M_*}|\lambda_\ell|$.
Constants can be very large; they are fixed geometric constants, not
universal constants or estimates uniform in support growth.

## 5. Finite-strength homogeneous pressure and normalization

On large periodic cubic boxes let
$U=\sum_{x,r}\lambda_rF_r(\tau_x\sigma)$ for a fixed finite list of
bounded even finite-range functions. Choose translated trees and the
uniform allocation above. Their edge load is bounded independently of
the box. For $\alpha=\max_r|\lambda_r|$ sufficiently small,

$$
\beta-C\alpha\le J_e^-\le\beta\le J_e^+\le\beta+C\alpha,
\qquad \beta-C\alpha\ge0.
\tag{FP20}
$$

Apply (FP17) to $\sigma_v$ at homogeneous $h\ge0$, then use ordinary
pair-coupling monotonicity. The mean magnetization is between that at
$\beta-C\alpha$ and $\beta+C\alpha$. Integrating in $h$ from zero
sandwiches the finite magnetic pressure increment, with the *same*
perturbed zero-field partition function subtracted. Passing to the
finite-range thermodynamic pressures gives the first part of (FP1).
This uses only pressure existence; differentiability or uniqueness of
the perturbed infinite-volume Gibbs state at every $h$ is not required.

Session 6's [thermal-pressure-window.md, TP1][thermal] proves

$$
0\le\frac{h^2}{P_{\beta_0}(h)}-
\frac{h^2}{P_{\beta_1}(h)}\le12(\beta_1-\beta_0),
\qquad 0\le\beta_0\le\beta_1.
\tag{FP21}
$$

Applying this inherited pair theorem at the two endpoints proves the
second part of (FP1). In particular, put

$$
\ell_P(h)^2=P_\beta(h)/h^2,\qquad
\tau(h)=12C\alpha\ell_P(h)^2.
$$

If $\tau(h)<1$, then

$$
\boxed{\frac1{1+\tau(h)}\le
\frac{P_U(h)}{P_\beta(h)}\le\frac1{1-\tau(h)}.}
\tag{FP22}
$$

The perturbed pressure is convex, even, positive for $h>0$, and grows
unboundedly; positivity and growth also follow from its pair lower
bound. Thus its positive inverse $b_U(a)=P_U^{-1}(a^3)$ exists. At
$\beta=\beta_c$, let $b(a)=P^{-1}(a^3)$ and
$\tau_a=12C\alpha a^3/b(a)^2$. The endpoint inverse bounds in the
same thermal note, TP16, give, for $\tau_a\le1/4$,

$$
1-2\tau_a\le b_U(a)/b(a)\le1+\tau_a.
\tag{FP23}
$$

This is an integrated comparison for the specified fixed-range even
family. It does not require a source-independent additive pressure
error to be divided by a small magnetic pressure. It does not transfer
the pair Lee--Yang derivative hierarchy to the perturbed model, nor
justify differentiating a diagonal $\lambda=\lambda(a)$. The condition
$\alpha(a)\ell_P(b(a))^2\to0$ transfers an existing normalizer amplitude
or regular-variation conclusion; it does not prove either conclusion.

## 6. Localized perturbations and complete source-law transfer

Return to the actual infinite-volume critical free state $\mu_0$, and
let (FP2) have finitely many terms. The perturbed state is the bounded
local tilt $d\mu_U=e^U d\mu_0/\mu_0(e^U)$. All finite-box comparisons
pass directly to it and to the finitely changed pair comparators.
No growing free boundary is substituted for the infinite critical
background.

At zero field both the perturbed and original monomials lie in the
same bracket (FP17). For finitely many real summable sources $w_j$,
write

$$
Z_U(z)=\mu_U e^{\sum_jz_j\sum_vw_j(v)\sigma_v},\qquad
W_v=\sum_j|z_j||w_j(v)|\ge0.
$$

Termwise expansion of the exponential therefore gives

$$
\boxed{
|Z_U(z)-Z_0(z)|
\le Z_+(W)-Z_-(W).}
\tag{FP24}
$$

This includes arbitrary signs and complex source parameters. It uses
the original monomial bracket, not stochastic ordering of a signed or
complex-field measure. Finite sources suffice first; summable sources
follow by dominated convergence at each mesh.

Let $G(v,u)=\mu_0(\sigma_v\sigma_u)$ and, using (FP18), define

$$
d_v=\sum_{u:\{u,v\}\in E}\varepsilon_{\{u,v\}},\qquad
\zeta=\sup_v\sum_uG(v,u)d_u,\qquad Q(W)=W^TGW.
\tag{FP25}
$$

These involve only the changed-edge endpoints and the original
covariance. Session 7's [spatial-response.md, SP1--SP20][spatial] proves
for genuine ferromagnetic pair changes, if $2\zeta<1$,

$$
|\log Z_\pm(W)-\log Z_0(W)|
\le A(W):=\frac{\zeta}{1-2\zeta}Q(W).
\tag{FP26}
$$

For precision, that theorem factors the edge discrepancy as columns
$\sqrt{\varepsilon_{uv}}(\mathbf e_u+\mathbf e_v)$, bounds its finite
Green matrix norm by $2\zeta$, and integrates GKS/GHS along the pair
path. Its auxiliary diagonal is a matrix bound, not a physical spin
interaction. The source state, background and finite-edge hypotheses
here match exactly. Neither theorem requires treating the full critical
Green kernel as a bounded operator on all of $\ell^2$.

The original Gaussian magnetic envelope gives $Z_0(W)\le e^{Q(W)/2}$.
Combining (FP24)--(FP26) with $2\sinh A\le2Ae^A$ yields

$$
\boxed{
|Z_U(z)-Z_0(z)|
\le\frac{2\zeta Q(W)}{1-2\zeta}
\exp\!\left\{\frac{Q(W)}{2(1-2\zeta)}\right\}.}
\tag{FP27}
$$

For $w_j(v)=b_a f_j(av)$ with fixed Schwartz $f_j$, the original
same-mesh M0 comparison bounds $Q(W)\le C_f M\|z\|_1^2$. Thus
$\zeta_a\to0$ implies locally uniform convergence of the *complete*
complex generating functions. Cauchy's formula on slightly larger
source polydiscs gives an $O_{\nu,T}(\zeta_a)$ difference for every
fixed derivative and every fixed mixed moment, when $M$ is bounded and
$\zeta_a$ is bounded away from $1/2$. It also gives finite-dimensional
law transfer and preserves any existing field limit when the same
Schwartz second-moment tightness bound is used. No new fixed-power
normalization or non-Gaussian lower bound is supplied.

If all perturbed trees meet a finite region $S$, then

$$
\zeta\le C\alpha\,\mathcal K(S),\qquad
\mathcal K(S)=\sup_v\sum_{u\in N[S]}G(v,u),
\tag{FP28}
$$

where $N[S]$ is the fixed-range enlargement containing the changed
endpoints. The established critical infrared bound gives
$\mathcal K(S)\le CR^2$ for a radius-$R$ box. Thus, at actual variance
normalization,

$$
\alpha_RR^2\to0
\quad\Longrightarrow\quad
Z_{U_R}-Z_0\to0
\text{ and all fixed mixed-moment differences tend to zero.}
\tag{FP29}
$$

The rate is $O(\alpha_RR^2)$ on every fixed source ball in the stated
small window. The more precise weighted potential, or the source energy
in SP14, should be retained for sparse or inhomogeneous perturbations.
For homogeneous perturbations on all of $\mathbb Z^3$, the absolute
Green-potential budget generally diverges. The pressure result in
Section 5 still applies, but (FP27) is not a homogeneous full-field
comparison at fixed nonzero $\alpha$.

## 7. Application to the explicit scalar core

Freeze all local functions at the original $\beta_c$:

$$
m_x=\tanh(\beta_cH_x),\quad q_x=1-m_x^2,\quad
D_x=\sum_\alpha(L_\alpha m(x))^2+\frac16\sum_{u\sim x}q_u,
$$

and define

$$
T_x=\frac14\left[m_xH_x+\sigma_x\sum_{u\sim x}m_u\right].
\tag{FP30}
$$

The previous temperature decomposition gives exactly
$C_{E,w}=\sum_xw(ax)T_x$. Therefore

$$
C_{w,\kappa}=\sum_xw(ax)F_\kappa(\tau_x\sigma),\qquad
F_\kappa=D_0+\kappa T_0.
\tag{FP31}
$$

These are even functions in a fixed radius-two neighborhood. For
$|\kappa|\le K$, their sup norms and a common connecting-tree size
are uniformly finite; for example $0\le D_0\le4$ and $|T_0|\le3$
are sufficient bounds. Thus the construction applies uniformly over
bounded $\kappa$, with coefficients
$\lambda_x=\lambda w(ax)$. The coefficients $m,q$ are not recomputed
in the tilted model: the score whose finite perturbation is being
compared is exactly the fixed score from the response identity.

For compact $w$, (FP29) controls the actual tilt by
$\lambda_R C_{w,\kappa}$ when $|\lambda_R|R^2\to0$. For its
homogeneous counterpart, (FP1)--(FP23) give magnetic-pressure and
normalizer comparisons for every sufficiently small finite $\lambda$.
These are nonlinear extensions of the scalar-core response interface.
They do not select a $\kappa$ for which the unscaled response is finite
or has the correct trace contact. In particular, domination by nearby
temperatures is not identification with the thermal scaling operator.

## 8. What has and has not been extended

The local inverse spin-to-bond channel, GKS/GHS source bounds, and pair
thermal/spatial comparison are inherited inputs with their original
ownership. The construction recorded here is the disjoint parallel-copy
allocation and its positive inverse exponential product. The resulting
finite-strength comparison overlaps the concurrently published, broader
[session-6 theorem][parallel-even]. All source fields and normalization
factors are retained.

This removes the first-derivative-only restriction for that family.
It does not remove the support dependence: allocating progressively
smaller copies to infinitely many overlapping interactions can make the
inverse constants grow much faster than the available decay. Session
7's complete exponentially local hardening remainder therefore cannot
be inserted into this particular allocation proof directly. The parallel
session-6 grouped-polymer construction does pay a sufficient exponential
norm and applies it to that remainder, with its sign-source convention
explicit. Its constructed lift and the canonical soft-FK comparison are
distinct representations. The present fixed-range argument does not show
that the nearby pair envelopes lie on the correct compensated critical
surface, or that they have the same full field law in an unsupplied
thermal window.

The full critical 3D Ising conformal-limit proposition remains open.
For this unit the next useful estimate is a sharper signed comparison
along the actual critically compensated scalar direction. Extending
support size should now start from the paid norm and source conventions
in the parallel theorem, rather than reproposing its existence as a gap.

## Sources

- [Session 6 local-even-response.md][even], read in full at the starting
  snapshot: finite inverse channel, local even response, and its explicit
  first-tangent scope. The exponential-factor construction here is not
  attributed to that note.
- [Session 6 thermal-pressure-window.md][thermal], read in full: TP1
  and TP16 only are adopted for (FP21)--(FP23). No pair Lee--Yang
  conclusion is assigned to the new multispin measure.
- [Session 7 spatial-response.md][spatial], SP1--SP20 read in full:
  the finite Green-matrix response, weighted potential, and infinite
  critical-background passage used in (FP26). Its soft-model conclusions
  are not premises here.
- [Session 6 weak-even-fk-comparison.md][parallel-even], read in full
  when its concurrent commit appeared: WE1--WE29 give the broader
  finite even-action lift, monomial/complex-source comparison and
  inverse-pressure bound. WE30--WE35 state its complete hardening
  application. This manuscript uses the elementary copy proof for its
  displayed fixed-range construction and does not reprove or independently
  review that separate polymer theorem.
- Edwards--Sokal, [Phys. Rev. D 38, 2009 (1988)](https://doi.org/10.1103/PhysRevD.38.2009),
  for the joint spin/bond representation; the multigraph conditional
  identities needed here are displayed in (FP5).
- Griffiths--Hurst--Sherman,
  [J. Math. Phys. 11, 790--795 (1970)](https://doi.org/10.1063/1.1665211),
  for the classical positive-field cumulant sign used by the inherited
  pair-response theorems. All applications remain on ferromagnetic pair
  comparison measures.

[even]: https://github.com/TheorySwampland/ising-model-cache/blob/64f94979ed2fff7b8623f0e20c02447b33f4c6db/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/local-even-response.md
[thermal]: https://github.com/TheorySwampland/ising-model-cache/blob/64f94979ed2fff7b8623f0e20c02447b33f4c6db/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/thermal-pressure-window.md
[spatial]: https://github.com/TheorySwampland/ising-model-cache/blob/64f94979ed2fff7b8623f0e20c02447b33f4c6db/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/spatial-response.md
[parallel-even]: https://github.com/TheorySwampland/ising-model-cache/blob/756b8757d63a79329b7747cb19a0de676afe130b/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/weak-even-fk-comparison.md
