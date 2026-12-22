# All-order even-field control from an FK oscillation lift

Date: 2026-10-28 (America/Los_Angeles). Fifth exploration batch. The complete session-9
`ENTRY.md` was reread. Sources were read at
`main@15b515e7baef229dc48c925aa722bb5cb84227ca`; the session-9 fourth
batch is at `add195702d91f7dae77a9241d1560ee972a30d28`.
Status: author derivation, without an independent review or a
literature-priority claim.

**Sixth-batch application.** The [moderate contact-tilt theorem](moderate-contact-tilts.md)
uses this exponential neighborhood to integrate a one-parity heatbath
contact action with coefficient $a$. The surviving action is an explicit
$a^2q$ field. Its vanishing under target-power M0 preserves all fixed
slow-field source experiments even while the full spin laws separate
in total variation.

**Tenth-batch continuation.** [The connected-carrier extension](fixed-strength-joint-sources.md),
FJ4--FJ13, pays the inverse FK cost for complete conditional cumulant
expansions: the carrier has only linearly many edges at each order,
and a smaller fixed action box absorbs its exponential cost. This
extends the present original-state bound to a specified quasilocal
even class and spatially varying families. Radius locality alone is
not substituted for that carrier budget.

## 1. Outcome and why this is a different remaining estimate

The earlier [even-core comparison][core] controls covariances and
joint limits with one even insertion. This note upgrades that result
to a uniform exponential neighborhood, all fixed even moments, and
all mixed moments with the magnetic field. It applies to every fixed
bounded local spin-flip-even record, including the actual retained
record $F_\kappa=D+\kappa T$.

The finite estimate has explicit coefficients. Given a finite even
spin observable $U$, reconstruct it as the conditional expectation
of a bond observable $L_U$ under Edwards--Sokal. Let $d_e\ge0$
dominate the full bond-coordinate oscillation of $L_U$, and put

\[
b_e=\sqrt{d_e/2}\,(\mathbf e_{e^-}+\mathbf e_{e^+}),\quad
B=(b_e)_e,\quad M=B^TGB,\quad q=\|M\|_{2\to2},
\]
\[
v=\frac14\sum_ed_e^2+\frac12\operatorname{Tr}(M^2).
\tag{EA1}
\]

Here $G$ is the original spin covariance on the finite set of changed
edge endpoints; no surrounding-volume susceptibility appears. Then

\[
\boxed{
\log\mu e^{t(U-\mu U)}
\le\frac{2v}{q^2}
       [-\log(1-q|t|)-q|t|]
\le\frac{vt^2}{1-q|t|},\qquad q|t|<1.}
\tag{EA2}
\]

The continuous limiting convention is used at $q=0$. In the
nonconstant cases considered below $q>0$.

For a fixed local even $F$ and a compact bounded profile $w$, define

\[
\mathcal E_a(F,w)=a^2\sum_xw(ax)(F_x-\mu F).
\tag{EA3}
\]

The explicit budgets can be chosen so that

\[
q_a\le C_{F,w}a^2\chi_{C/a},\qquad
v_a\le C_{F,w}aB_{C/a},\qquad
\chi_L=\sum_{|x|_\infty\le L}G(x),\quad
B_L=\sum_{|x|_\infty\le L}G(x)^2.
\tag{EA4}
\]

The actual critical infrared bound gives $\chi_L=O(L^2)$ and
$B_L=O(L)$, hence a uniform small real exponential neighborhood
for (EA3), with no critical-exponent assumption. At variance
normalization of the magnetic field, arbitrary fixed mixed moments
of finitely many even and magnetic fields are now uniformly
integrable and pass along their joint subsequences. Their joint
finite-dimensional limits are moment determinate.

Under the original one-bump M0 bound at
$b_a=c_\Phi a^{3-\Delta}$, $\Delta>1/2$, the previous same-mesh
estimate makes both parameters in (EA4) vanish. Thus (EA3) tends
to zero in **every** finite $L^p$, and its exponential transforms
tend to one locally uniformly on every fixed complex source set.
The result concerns the $a^2$ even-field scale. It does not
identify the actual thermal normalization or match the signed
response of $D+\kappa T$ to energy.

Before choosing this route, session 7's
[critical hardening flow][hardening] was read in full. Its HF18--HF35
already pay a lower thermal response, variance-calibration curves,
and bounded initial slopes; HF45--HF57 leave a specified projected
response integral unresolved. None of those calibration conclusions
is repeated or inferred from (EA2).

## 2. A centered exponential bound for an attractive binary reference

Let $\phi$ be a finite probability law on $\{0,1\}^{\mathcal B}$
with full support and increasing one-coordinate conditional
probabilities. Let $L$ be any real function, with

\[
|L(\omega^{e,1})-L(\omega^{e,0})|\le d_e,
\qquad H(\omega)=\sum_ed_e\omega_e.
\tag{EA5}
\]

For $s\ge0$, the conditional log odds under $e^{sL}\phi$ equal
the base conditional log odds plus
$s[L(\omega^{e,1})-L(\omega^{e,0})]$. At ordered outside
configurations, these probabilities lie between those of
$e^{-sH}\phi$ and $e^{sH}\phi$. The same is true of the base law.

Run four random-scan single-coordinate heat-bath chains, for
$\phi_{-sH},\phi_{sL},\phi,\phi_{sH}$, with common update sites
and uniforms. The bottom and top chains remain below and above
both middle chains. Averaging in time gives a stationary coupling
with the indicated marginals, since each finite chain is
irreducible. The tilted law $\phi_{sL}$ need not itself be attractive.
In this coupling,

\[
\phi_{sL}L-\phi L
\le\mathbb E|L(X^{sL})-L(X^0)|
\le\phi_{sH}H-\phi_{-sH}H.
\tag{EA6}
\]

Integrating from $0$ to $t\ge0$ and applying the same argument
to $-L$ for negative $t$ proves

\[
\boxed{
\log\phi e^{t(L-\phi L)}
\le\log\phi e^{tH}+\log\phi e^{-tH}.}
\tag{EA7}
\]

This is the centered version of the coordinate-oscillation
heat-bath mechanism used for the inherited spin comparison.
The two opposite bond-source logarithms replace the spin-flip
identity that was available for odd spin functions. Their linear
terms cancel without any symmetry assumption on the bond law.

## 3. Reconstruct the even spin score, then use only pair tilts

Work first in a finite free zero-field Ising graph with positive
couplings on all edges used below. Let $\phi$ be its $q=2$ FK law.
It has full support and increasing edge conditional probabilities:
opening other edges can only connect the endpoints and raise the
probability of the edge in question.

For $p_e=1-e^{-2J_e}$, set

\[
L_e=\frac{2\omega_e}{p_e}-1.
\]

For every even spin set $A$, choose a finite positive-edge set
$E_A$ with odd boundary $A$. The inverse from
[session 6][local-even] and [the previous even-core note][core]
is

\[
\mathbb E\!\left[\prod_{e\in E_A}L_e\,\middle|\,\sigma\right]
=\sigma_A.
\tag{EA8}
\]

For a Walsh expansion $U=\sum_A\widehat U_A\sigma_A$, choose

\[
L_U=\sum_A\widehat U_A\prod_{e\in E_A}L_e,
\qquad \mathbb E[L_U\mid\sigma]=U.
\tag{EA9}
\]

Conditional Jensen and (EA7) give

\[
\log\mu e^{t(U-\mu U)}
\le\log\phi e^{t(L_U-\phi L_U)}
\le\log\phi e^{tH}+\log\phi e^{-tH}.
\tag{EA10}
\]

For local sums it is more economical to reconstruct each local
record separately and add their translated lifts. If $v_e(F)$ is
the finite nonnegative budget of the prior even-core note, an
admissible oscillation bound for $U=\sum_xu_xF_x$ at the homogeneous
reference is

\[
d_e=\frac2p\sum_x|u_x|v_{e-x}(F),
\qquad p=1-e^{-2\beta_c}.
\tag{EA11}
\]

Signed coefficients and all internal repeated-spin reductions are
already included in this finite Walsh construction. Additive
constants do not affect $d_e$.

The inverse identity is used only at the original law. We do not
claim it remains the same inverse at shifted couplings, and do
not apply GHS or Lebowitz along a multispin Gibbs interpolation.
The only interpolations needed after (EA10) are the **linear FK
edge tilts** of $H$.

## 4. Exact pair representation of the majorant tilt

Under $e^{sH}\phi$, the FK factor
$(e^{2J_e}-1)^{\omega_e}$ becomes
$(e^{sd_e}(e^{2J_e}-1))^{\omega_e}$. Thus it is exactly the
ordinary zero-field pair Ising/FK model with

\[
J_e(s)=\frac12\log[1+(e^{2J_e}-1)e^{sd_e}].
\tag{EA12}
\]

Every real $s$ leaves $J_e(s)>0$ on these edges. In addition,

\[
0\le J_e'(s)\le d_e/2,
\quad J_e(s)\le J_e+sd_e/2\quad(s\ge0),
\quad J_e(-s)\le J_e\quad(s\ge0).
\tag{EA13}
\]

Let $S$ contain the endpoints of edges with $d_e>0$, and restrict
the original covariance $G$ to $S$. Set $D_{uv}=d_e/2$ on such
edges, $D_{uu}=0$, and $T=D+\operatorname{diag}(\sum_vD_{uv})=BB^T$,
with $B$ as in (EA1). This is the same positive matrix device as
[session 7's spatial response][spatial], SP2--SP12.

For $s\ge0$, GKS and Lebowitz give the covariance envelope

\[
G_{J(s)}\le C_s
=G+sGB(I-sM)^{-1}B^TG
\quad\text{entrywise},\qquad sq<1.
\tag{EA14}
\]

For clarity, compare first with the monotone linear pair path
$J+sD$. Its restricted covariance obeys
$G_s'\le G_sDG_s\le G_sTG_s$ entrywise. The displayed $C_s$
solves $C_s'=C_sTC_s$ with $C_0=G$, and the positivity-preserving
matrix-entry comparison gives $G_s\le C_s$. Equation (EA13) then
gives (EA14) by GKS. This is the already established SP5--SP12
argument, here restricted to the finite changed endpoint set.
For the negative edge tilt, GKS simply gives $G_{J(-s)}\le G$.

Multiplying by the nonnegative matrix $B$ gives

\[
B^TG_{J(s)}B\le M(I-sM)^{-1}\quad\text{entrywise}.
\tag{EA15}
\]

No positive-semidefinite order for $G_{J(s)}$ versus $C_s$ is
asserted. Entrywise comparison suffices for the following squared
entry sum.

## 5. A squared-matrix variance bound and the exponential theorem

Let $G_s$ be the pair covariance associated with the FK tilt
$e^{sH}\phi$, and let $p_e(s)=1-e^{-2J_e(s)}$. Given the spins,
the ordinary bonds remain independent. Therefore

\[
\mathbb E[H\mid\sigma]
=\sum_e\frac{d_ep_e(s)}2(1+\sigma_{e^-}\sigma_{e^+}),
\]
\[
\mathbb E\operatorname{Var}(H\mid\sigma)
\le\frac14\sum_ed_e^2.
\tag{EA16}
\]

For $e=\{u,v\}$ and $f=\{r,t\}$, Lebowitz, including repeated
labels, gives

\[
0\le\operatorname{Cov}(\sigma_u\sigma_v,\sigma_r\sigma_t)
\le G_s(u,r)G_s(v,t)+G_s(u,t)G_s(v,r).
\tag{EA17}
\]

All entries are nonnegative. If
$M_s=B^TG_sB$, then

\[
(M_s)_{ef}^2
=\frac{d_ed_f}{4}
 [G_s(u,r)+G_s(u,t)+G_s(v,r)+G_s(v,t)]^2
\]
\[
\hspace{8mm}\ge\frac{d_ed_f}{2}
 [G_s(u,r)G_s(v,t)+G_s(u,t)G_s(v,r)].
\tag{EA18}
\]

The energy coefficients in (EA16) are at most $d_e/2$. Hence the
law of total variance and (EA17)--(EA18) imply

\[
\operatorname{Var}_{\phi_{sH}}H
\le\frac14\sum_ed_e^2+\frac12\operatorname{Tr}(M_s^2).
\tag{EA19}
\]

By (EA15), squared-entry comparison and the spectral decomposition
of the positive semidefinite $M$ give

\[
\operatorname{Tr}(M_s^2)
\le\operatorname{Tr}\big([M(I-sM)^{-1}]^2\big)
\le\frac{\operatorname{Tr}(M^2)}{(1-sq)^2}.
\]

The negative tilt is bounded by the same expression with $s=0$.
Thus, for $0\le s<q^{-1}$,

\[
\boxed{\operatorname{Var}_{\phi_{sH}}H,
       \operatorname{Var}_{\phi_{-sH}}H
\le\frac{v}{(1-sq)^2}.}
\tag{EA20}
\]

If $K(s)=\log\phi e^{sH}$, then $K''(s)=
\operatorname{Var}_{\phi_{sH}}H$. The opposite first derivatives
cancel at zero, so

\[
K(t)+K(-t)
=\int_0^{|t|}(|t|-s)[K''(s)+K''(-s)]\,ds
\]
\[
\le\frac{2v}{q^2}[-\log(1-q|t|)-q|t|]
\le\frac{vt^2}{1-q|t|}.
\tag{EA21}
\]

Combining (EA10) and (EA21) proves (EA2). This proof keeps the
conditional Bernoulli variance, pair response, and centering terms
explicit. It supplies an exponential bound on the actual spin
observable, not merely on a formal first response.

### Consequences of the finite coefficient bound

Chernoff optimization gives, for $r>0$,

\[
\mu\{|U-\mu U|\ge2\sqrt{vr}+qr\}\le2e^{-r},
\qquad
\|U-\mu U\|_p\le C(\sqrt{vp}+qp),\quad p\ge1.
\tag{EA22}
\]

The first inequality follows from the usual minimization of
$-tx+vt^2/(1-qt)$; tail integration gives the second with a
numerical constant. These are two-sided bounds because (EA2)
holds for both signs. The bound is locally quadratic in the
source but does not assert a Gaussian law or a globally Gaussian
tail for the even observable.

## 6. Original infinite state and the $a^2$ field scale

For a finite-support $U$ in the infinite critical state, first take
finite free boxes containing its spin support and all chosen
reconstruction paths. The estimates above use only $G$ on the
fixed finite set $S$. Free-box covariances are entrywise bounded
by the infinite critical $G$ and converge locally. Consequently
their nonnegative matrices $M_\Lambda$ have $q_\Lambda\le q$ and
$\operatorname{Tr}(M_\Lambda^2)\le\operatorname{Tr}(M^2)$.
The fixed-mesh observable is bounded, so its centered exponential
moments converge. This proves (EA2) directly for the original
infinite free state.

For $U_a=a^2\sum_xw(ax)F_x$, the finite local budgets (EA11) give
$d_*:=\max_ed_e\le C_{F,w}a^2$. Their endpoints occupy a fixed
physical compact set, so $|S|\le Ca^{-3}$. If the graph degree is
at most $D=6$, then

\[
\|BB^T\|\le Dd_*,\qquad
q\le Dd_*\max_{x\in S}\sum_{y\in S}G(x-y).
\tag{EA23}
\]

Also, positivity of $G$ and $BB^T$ gives

\[
\operatorname{Tr}(M^2)
\le D^2d_*^2\operatorname{Tr}(G_S^2),\qquad
\sum_ed_e^2\le\frac D2d_*^2|S|.
\tag{EA24}
\]

For example $G^{1/2}BB^TG^{1/2}\le Dd_*G$ in positive-semidefinite
order, so its squared trace is at most
$D^2d_*^2\operatorname{Tr}(G^2)$. This is an inequality for these
explicit positive matrices, distinct from the entrywise comparison
used in (EA14). Finally
$\operatorname{Tr}(G_S^2)\le |S|B_{C/a}$ and $G(0)=1$.
Equations (EA23)--(EA24) prove (EA4).

The actual bound $G(x)\le C/(1+|x|_\infty)$ yields
$q_a\le C_{F,w}$ and $v_a\le C_{F,w}$. Therefore (EA2) gives
uniform exponential integrability of $\mathcal E_a(F,w)$ on a
fixed interval about zero, for every sufficiently small real mesh.
It does not require a magnetic-field normalization.

### Schwartz profiles

The same conclusion holds for any fixed real Schwartz profile.
Use finite truncations of its lattice weights and (EA11), dominated
by $d_{\{u,v\}}\le Ca^2(1+|au|)^{-s}$ for a fixed $s>3$,
after a harmless finite support shift. The weighted Green potential
$\sup_x\sum_yG(x-y)\sum_{e\ni y}d_e$ is uniformly bounded by
splitting at distance $a^{-1}$ and using the infrared bound.
The squared-edge sum in $\operatorname{Tr}(M^2)$ is bounded by

\[
Ca^4\sum_{x,y}(1+|ax|)^{-s}(1+|ay|)^{-s}
                    (1+|x-y|)^{-2}\le C.
\tag{EA25}
\]

For the last inequality, the inner kernel sum is $O(a^{-1})$:
inside distance $a^{-1}$ use the profile supremum; outside use
$a^2\sum_y(1+|ay|)^{-s}$. The outer sum is $O(a^{-3})$.
The weighted row-sum argument of SP13--SP16 bounds $q$ by the
same finite weighted potential. These estimates are uniform in
the truncation. At each fixed mesh the spin score converges
uniformly because its weights are summable, so (EA2) passes to
the full Schwartz score. Thus no growing compact-support
constant is hidden in this extension.

## 7. All joint moments and local analyticity of the even sector

Fix finitely many local even records $F^j$ and Schwartz profiles
$w_j$, and let $Y_{a,j}=\mathcal E_a(F^j,w_j)$. A real linear
combination has an FK lift with
$d_e(\mathbf t)\le\sum_j|t_j|d_e^{(j)}$. The preceding estimates
therefore give $q(\mathbf t)\le C\|\mathbf t\|_1$ and
$v(\mathbf t)\le C\|\mathbf t\|_1^2$. In particular, for one
fixed $t_0>0$,

\[
\sup_a\mathbb E\exp\!\left(t_0\sum_j|Y_{a,j}|\right)<\infty.
\tag{EA26}
\]

To obtain absolute values, sum the finitely many exponential
bounds corresponding to all coordinate sign choices. No moment
order restriction is present.

Let $X_a$ be any fixed finite vector of magnetic fields at the
same original normalization satisfying M0. Its inherited Gaussian
envelope, (EA26), and Holder give

\[
\sup_a\mathbb E\exp\!\left(
    t_1\sum_j|Y_{a,j}|+T\sum_k|X_{a,k}|\right)<\infty
\tag{EA27}
\]

for some $t_1>0$ and every fixed finite $T$. Thus every fixed
mixed moment, containing any number of even insertions, is
uniformly integrable. Along a joint law-convergent subsequence,
all these moments converge. The joint transforms converge locally
uniformly, with every derivative, in a complex neighborhood of
zero in the even variables and on fixed magnetic-source compacts.
Indeed the integrability bound supplies uniform domination on a
slightly larger real exponential neighborhood; Cauchy's formula
then pays the derivatives.

The limit has a moment-generating function near the origin and
is therefore moment determinate. A smaller common neighborhood
is zero-free for the centered joint transform, by its uniform
continuity at value one, so the corresponding joint cumulants
also have locally analytic generating functions. No zero-free
claim is made for arbitrary complex sources.

The earlier even-core note already supplies joint $\mathcal S'$
tightness from the second-moment seminorm. The present bound
upgrades all joint subsequences to these all-moment conclusions;
it does not prove uniqueness of the subsequence or identify a
limiting even field.

For bounded $\kappa_a$, take the fixed record pair $D,T$ from
the exact core $\mathcal C_{a,\kappa}=D_w+\kappa C_{E,w}$.
Then $a^2(\mathcal C_{a,\kappa_a}-\mu\mathcal C_{a,\kappa_a})$
is included uniformly in (EA26)--(EA27). Its unscaled scalar
response is not bounded independently of $a$ by this statement.

## 8. Stronger suppression under the original anomalous M0 premise

The same-mesh argument of the previous even-core note gives

\[
\chi_{C/a}\le C M\frac{a^3}{b_a^2},\qquad
B_{C/a}\le C\sqrt{\chi_{C/a}}.
\tag{EA28}
\]

The second inequality follows by splitting the bubble at a radius
$\ell$: the infrared bound gives
$B_L\le C\ell+C\chi_L/\ell$, and then choose
$\ell=\sqrt{\chi_L}$. No M0 assumption at the intermediate
radius is used. Therefore the parameters of (EA2) obey

\[
\boxed{
q_a\le CM\frac{a^5}{b_a^2},\qquad
v_a\le C\sqrt M\frac{a^{5/2}}{|b_a|}.}
\tag{EA29}
\]

Here is an explicit translated-cube argument for Schwartz weights.
Let $Q_N=[-N,N]^3\cap\mathbb Z^3$ and
$n_N(r)=|Q_N\cap(Q_N-r)|$. For a nonnegative positive-definite kernel
$K$, Cauchy--Schwarz for two translated block sums gives
$\sum_r n_N(r)K(z+r)\le\sum_r n_N(r)K(r)$. Since
$n_N(r)\ge(N+1)^3$ on $Q_N$, and $n_N\le(2N+1)^3$ with support
in $Q_{2N}$,

\[
\sup_z\sum_{r\in Q_N}K(z+r)\le8\sum_{r\in Q_{2N}}K(r).
\tag{EA29a}
\]

Apply this to $G$ and $G^2$, the latter positive definite by the Schur
product theorem. For a nonnegative rapidly decreasing envelope $W$, set
$\mathcal W(W)=\sum_{k\in\mathbb Z^3}\sup_{z\in k+[0,1)^3}W(z)$.
Cover each lattice physical unit cube by a translated $Q_N$ with
$N\asymp a^{-1}$. Then

\[
\sup_x\sum_yK(x-y)W(ay)
\le C\mathcal W(W)\sum_{|r|_\infty\le C/a}K(r).
\tag{EA29b}
\]

The vertex budget $r_x=\sum_{e\ni x}d_e$ is at most $Ca^2W(ax)$.
The signless edge matrix satisfies $BB^T\preceq\operatorname{diag}r$,
so a weighted Schur bound and the positive-matrix squared-trace bound
give

\[
\begin{split}
q&\le\sup_x\sum_yG(x-y)r_y\le Ca^2\chi_{C/a},\\
\operatorname{Tr}(M^2)
&\le\sum_{x,y}r_xr_yG(x-y)^2\le CaB_{C/a}.
\end{split}
\tag{EA29c}
\]

Also $\sum_ed_e^2\le Ca$, absorbed because $B_{C/a}\ge1$.
The same-mesh bound (EA28) and its infrared bubble split now prove
(EA29) for the full Schwartz score. All constants depend on fixed
Schwartz seminorms and the one original bump. No translated-row MMS
assumption or M0 at neighboring meshes is used.

At $b_a=c_\Phi a^{3-\Delta}$, $\Delta>1/2$, both right sides
tend to zero. From (EA22), for every fixed $p<\infty$,

\[
\boxed{
\|\mathcal E_a(F,w)\|_p
\le C_{p,F,w}\left[
 M^{1/4}c_\Phi^{-1/2}a^{(\Delta-1/2)/2}
 +Mc_\Phi^{-2}a^{2\Delta-1}\right]\longrightarrow0.}
\tag{EA30}
\]

Moreover $q_a\to0$ lets every fixed real source eventually lie
inside the interval of (EA2), while $v_a\to0$ makes the bound
vanish there. Tight local holomorphic bounds, or the exponential
remainder estimate with (EA22), give locally uniform convergence
of the entire transforms to one, with all fixed derivatives.
Jointly with magnetic fields satisfying M0, any fixed positive
number of these even insertions has a vanishing mixed moment.
Their insertion inside an exponential also changes each fixed
joint source function by $o(1)$.

Without the anomalous M0 premise, a separately proved bubble
deficit $B_L=o(L)$ still makes $v_a\to0$ while $q_a$ stays bounded.
Then (EA2) gives convergence to one in a fixed exponential
neighborhood, and all fixed $L^p$ moments vanish by Cauchy bounds
at a fixed radius or uniform integrability plus the vanishing
second moment. The existence of this deficit is not assumed or
claimed unconditionally.

## 9. Boundary of the advance

The finite matrix pair $(q,v)$ is a concrete mechanism for all-order
even-field control. It converts the spatial positive response
matrix into an actual exponential bound for arbitrary signed local
even spin records. It uses neither a thermal rank-one assertion
nor GHS for a multispin tilted law.

At the unconditional variance normalization, the $a^2$-scaled even
sector may still have nontrivial, nonunique subsequential laws.
The bound does not determine the thermal scaling dimension,
the sign of a response, the coefficient matching $D+\kappa T$
to nearest-neighbor energy, or a source-uniform cancelling
$\kappa$. It also does not control the calibrated residual
integral HF54 in the hardening-flow note. The analytic neighborhood
in the unscaled extensive score has size comparable to the inverse
spatial susceptibility parameter; it is not a fixed neighborhood
for an unscaled homogeneous critical deformation.

## Sources and derivation record

* [Session-7 critical-hardening-flow.md][hardening], read in full:
  its lower thermal response and finite calibration already address
  one proposed route. Its projected residual remains separate from
  the all-order result proved here.
* [Session-7 localized-response.md][localized] and
  [spatial-response.md][spatial], read in full: actual pair
  covariance inequalities, positive resolvent SP5--SP12, and
  localization to changed-edge endpoints. The source normal-family
  argument is compatible with, but not substituted for, the
  exponential bound on the even score above.
* [Session-6 local-even-response.md][local-even], and the previous
  [session-9 even-core note][core]: the local FK inverse, finite
  path/oscillation budgets, repeated-label conventions, and the
  same-mesh bubble estimate. Their first-response results alone
  did not provide (EA2).
* The inherited [coordinate-oscillation comparison][oscillation]
  supplies the heat-bath sandwich mechanism for a nonattractive
  tilt inside an attractive binary reference. Section 2 gives the
  required bond-law version, including both opposite-source terms.
* The classical original critical infrared bound is used only for
  the baseline $G$, as recorded with primary sources in the
  preceding notes. No such bound is assumed for arbitrary
  perturbed or multispin models.

The Jensen lift, centered FK comparison, squared-matrix variance
bound, exponential theorem, and all-even moment consequences are
the derivations of this continuation. No numerical experiment or additional independent review is used as
evidence for these derivations.

[hardening]: https://github.com/TheorySwampland/ising-model-cache/blob/15b515e7baef229dc48c925aa722bb5cb84227ca/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-hardening-flow.md
[localized]: https://github.com/TheorySwampland/ising-model-cache/blob/15b515e7baef229dc48c925aa722bb5cb84227ca/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/localized-response.md
[spatial]: https://github.com/TheorySwampland/ising-model-cache/blob/15b515e7baef229dc48c925aa722bb5cb84227ca/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/spatial-response.md
[local-even]: https://github.com/TheorySwampland/ising-model-cache/blob/756b8757d63a79329b7747cb19a0de676afe130b/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/local-even-response.md
[core]: https://github.com/TheorySwampland/ising-model-cache/blob/add195702d91f7dae77a9241d1560ee972a30d28/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/even-core-thermal-envelope.md
[oscillation]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/lipschitz-local-odd-moment-comparison.md
