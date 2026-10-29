# Finite even-interaction perturbations through a positive FK representation

Date: 2026-10-28, America/Los_Angeles. Continuation from main
`82d9df67e7ada7d8c56190158f78e12aea6f51d0`. The complete unit entry was
reread. Other units are read-only. These are author derivations using the
stated abstract polymer theorem, without an independent review or a claim
of literature novelty.

## 1. Result: the complete even perturbation can be compared at finite size

The previous [local-even-response.md](local-even-response.md) gives a
first derivative at a ferromagnetic pair reference. Here a convergent
local construction gives a comparison for a **finite perturbation**. The
interaction functions may have either sign and arbitrary even spin
degree. No GHS inequality for the perturbed measure is assumed.

Let a finite graph have ferromagnetic pair couplings \(J_e\ge0\). Choose
a backbone \(E_0\) on which \(J_e\ge j>0\). All interaction supports below
are connected in that backbone. Extra ferromagnetic edges are allowed;
their couplings need not have a positive lower bound. Set

\[
 c_j=\frac2{1-e^{-2j}}-1,\qquad
 \kappa=\log(2c_j)+3,
 \qquad
 \epsilon=\sup_x\sum_{S\ni x}e^{\kappa|S|}\|\Phi_S\|_\infty.
 \tag{WE1}
\]

Assume every \(\Phi_S\) is real and spin-flip even and

\[
 \epsilon\le\frac1{16},\qquad
 U(\sigma)=\sum_S\Phi_S(\sigma_S),\qquad \eta=2\epsilon.
 \tag{WE2}
\]

The supports and their internal functions form the data in (WE1).
Enlarging a disconnected observable to a connected support is permitted,
but the norm then counts that enlarged support. Constants can be removed
from \(U\), since they do not change its normalized spin law.

For any external field \(h_x\ge0\), let

\[
 d\mu_{\Phi,h}(\sigma)
 =\frac{e^{U(\sigma)}}{\mu_{J,h}(e^U)}d\mu_{J,h}(\sigma).
 \tag{WE3}
\]

There is a strictly positive function \(W(\omega)\) of ordinary
backbone bonds, independent of \(h\), with the exact identity

\[
 \boxed{\mathbb E_{J,h}[W(\omega)\mid\sigma]=e^{U(\sigma)}.}
 \tag{WE4}
\]

Reweighting the ordinary Edwards--Sokal joint law by \(W\) therefore
has spin marginal (WE3). Given its bonds, the usual cluster coloring
rule is unchanged. This is a constructed FK representation of the
perturbed spin law. It is not identified with a different model's
canonical radial FK representation.

Define comparison pair couplings by

\[
 J_e^\pm=
 \begin{cases}
 \frac12\log\!\left[1+e^{\pm2\eta}(e^{2J_e}-1)\right],&e\in E_0,\\
 J_e,&e\notin E_0.
 \end{cases}
 \qquad |J_e^\pm-J_e|\le\eta.
 \tag{WE5}
\]

On the graph with the usual ghost edges for \(h\ge0\), its bond law

\[
 \nu_{\Phi,h}(d\omega)
 =\frac{W(\omega)}{\nu_{J,h}(W)}\nu_{J,h}(d\omega)
\]

obeys

\[
 \boxed{\nu_{J^-,h}\preceq\nu_{\Phi,h}\preceq\nu_{J^+,h}.}
 \tag{WE6}
\]

In particular, for every spin monomial, with repetitions reduced by
\(\sigma_x^2=1\),

\[
 \boxed{
 \langle\sigma_A\rangle_{J^-,h}
 \le\langle\sigma_A\rangle_{\Phi,h}
 \le\langle\sigma_A\rangle_{J^+,h}.}
 \tag{WE7}
\]

The smallness condition is independent of \(|A|\), field magnitude,
and graph volume. The perturbed bond law need not itself be attractive.
The proof of its comparison uses the attractiveness of the two ordinary
FK comparison laws.

This closes a nonlinear comparison requirement for sufficiently small
even local actions. It does not select a critical exponent, prove
critical attraction under spatial rescaling, or give GHS/Lee--Yang
properties for arbitrary perturbed interactions.

## 2. A bounded local right inverse of the bond channel

For an ordinary backbone edge define

\[
 p_e=1-e^{-2J_e},\qquad L_e=\frac{2\omega_e}{p_e}-1.
 \tag{WE8}
\]

Conditional on the spin configuration, ordinary bonds are independent,
with probability \(p_e\mathbf1_{\{\sigma_{e^-}=\sigma_{e^+}\}}\) of
being open. This conditional channel is unchanged by external fields.
Hence

\[
 \mathbb E[L_e\mid\sigma]=\sigma_{e^-}\sigma_{e^+},
 \qquad \|L_e\|_\infty\le c_j.
 \tag{WE9}
\]

For each finite connected set \(S\), fix a spanning tree \(T_S\subset E_0\)
inside \(S\). For each even \(A\subseteq S\), the tree has a unique edge
subset \(E_{S,A}\) whose odd boundary is \(A\). For an even function
\(F=\sum_{A\text{ even}}\widehat F_A\sigma_A\), define

\[
 (\mathcal T_SF)(\omega)=
 \sum_{A\text{ even}}\widehat F_A
               \prod_{e\in E_{S,A}}L_e(\omega).
 \tag{WE10}
\]

The empty product is one. The map is linear, preserves constants, and

\[
 \mathbb E[\mathcal T_SF\mid\sigma]=F(\sigma),\qquad
 \|\mathcal T_SF\|_\infty
 \le 2^{|S|-1}c_j^{|S|-1}\|F\|_\infty
 \le (2c_j)^{|S|}\|F\|_\infty.
 \tag{WE11}
\]

For a singleton, an even \(F\) is constant and the same bounds hold.
The map is not claimed to preserve positivity or products. The
construction below deals explicitly with both facts. Its only product
rule is the following: if the sets \(S_i\) are pairwise disjoint, their
tree bonds are disjoint, so conditional bond independence gives

\[
 \mathbb E\left[\prod_i\mathcal T_{S_i}F_i\mid\sigma\right]
 =\prod_iF_i(\sigma).
 \tag{WE12}
\]

## 3. Group overlapping interaction factors before applying the inverse

Write \(u_S=e^{\Phi_S}-1\). Expanding the finite product gives

\[
 e^U=\prod_S(1+u_S)
     =\sum_{\mathcal A}\prod_{S\in\mathcal A}u_S.
 \tag{WE13}
\]

A polymer \(\gamma\) is a nonempty finite collection of distinct
interaction supports whose overlap graph is connected. Its vertex
support and spin function are

\[
 V(\gamma)=\bigcup_{S\in\gamma}S,\qquad
 F_\gamma=\prod_{S\in\gamma}u_S,
 \qquad
 z_\gamma(\omega)=\mathcal T_{V(\gamma)}F_\gamma(\omega).
 \tag{WE14}
\]

The union is connected in \(E_0\), so the map is defined. Two polymers
are compatible when their vertex supports are disjoint. Set

\[
 W(\omega)=\sum_{\{\gamma_1,\ldots,\gamma_m\}\ {\rm compatible}}
                       \prod_{i=1}^m z_{\gamma_i}(\omega),
 \tag{WE15}
\]

including the empty family with value one. Every interaction collection
\(\mathcal A\) has a unique partition into its overlap components.
Applying (WE12) to these components proves (WE4) exactly. In particular,
overlapping inverse polynomials were never multiplied as if their
conditional bond variables were independent.

The activities \(z_\gamma\) can have either sign. We next prove a
uniform small-activity estimate that makes their full partition
function \(W\) positive.

## 4. Uniform convergence and the local bond log-weight

Put \(C_0=2c_j\) and \(a_S=\|u_S\|_\infty\). Since
\(\|\Phi_S\|_\infty\le\epsilon\le1/16\),

\[
 a_S\le2\|\Phi_S\|_\infty,\qquad
 \|z_\gamma\|_\infty
 \le C_0^{|V(\gamma)|}\prod_{S\in\gamma}a_S.
 \tag{WE16}
\]

For clarity, the elementary connected-family bound used here is stated
with its proof. For nonnegative support activities \(\lambda_S\), assume

\[
 \sup_x\sum_{S\ni x}\lambda_Se^{|S|}\le\eta\le1.
 \tag{WE17}
\]

Then

\[
 \sum_{\substack{\gamma\ {\rm overlap\ connected}\\x\in V(\gamma)}}
                 \prod_{S\in\gamma}\lambda_S\le\eta.
 \tag{WE18}
\]

Indeed, choose a root support containing \(x\), and overcount every
connected collection by its rooted spanning trees in the overlap graph.
The tree generating functions, allowing repeated support labels and
therefore further overcounting, are the increasing limit of

\[
 T_S^{(0)}=\lambda_S,\qquad
 T_S^{(n+1)}=\lambda_S
       \exp\!\left(\sum_{S':S'\cap S\ne\varnothing}T_{S'}^{(n)}\right).
 \tag{WE19}
\]

The exponential accounts for unordered children with the usual
factorials; for trees with distinct labels its weight is exactly the
product of the support activities. Induction using (WE17) gives
\(T_S^{(n)}\le\lambda_Se^{|S|}\), because the sum in the exponential is
at most \(\eta|S|\le|S|\). Every connected collection has at least one
such rooted spanning tree. Summing over root supports containing \(x\)
proves (WE18).

Apply this with
\(\lambda_S=(C_0e^2)^{|S|}a_S\). Equations (WE1), (WE16), and
\(|V(\gamma)|\le\sum_{S\in\gamma}|S|\) give

\[
 \boxed{
 \sup_x\sum_{\gamma:x\in V(\gamma)}
       e^{2|V(\gamma)|}\|z_\gamma\|_\infty\le\eta=2\epsilon.}
 \tag{WE20}
\]

Use the abstract hard-core polymer theorem with incompatibility given
by intersecting vertex supports. For the activities multiplied by
\(e^{|V(\gamma)|}\), the Kotecký--Preiss condition with size function
\(a(\gamma)=|V(\gamma)|\) follows from

\[
 \sum_{\gamma':V(\gamma')\cap V(\gamma)\ne\varnothing}
 \|z_{\gamma'}\|_\infty e^{2|V(\gamma')|}
 \le\eta |V(\gamma)|\le |V(\gamma)|.
 \tag{WE21}
\]

Theorem 1 and its rooted bound (4) in Ueltschi's paper imply an
absolutely convergent real cluster expansion

\[
 W(\omega)=\exp\!\left(\sum_T K_T(\omega)\right),\qquad
 \sup_x\sum_{T\ni x}e^{|T|}\|K_T\|_\infty\le\eta.
 \tag{WE22}
\]

Here \(T\) is the union of the vertex supports in a connected polymer
cluster. Each \(K_T\) depends only on ordinary backbone bonds with both
endpoints in \(T\). To obtain the displayed local bound, root each
cluster at a polymer containing \(x\), sum the rooted theorem's
absolute bound, and use (WE20). This overcounts a cluster when several
of its polymers contain \(x\), which is harmless. The extra activity
weight pays \(e^{|T|}\le\prod_i e^{|V(\gamma_i)|}\).

All coefficients in this expansion are real. Its exponential equals
the finite partition function (WE15), so \(W(\omega)>0\) at every
bond configuration. In particular, positivity is established for the
full bond density, rather than assumed for the signed inverse map.
The argument also applies uniformly to finite truncations of an
absolutely summable interaction family.

Flipping a backbone edge \(e=uv\) can change only terms whose support
contains both \(u,v\). Therefore

\[
 \left|\log\frac{W(\omega^{e=1})}{W(\omega^{e=0})}\right|
 \le2\sum_{T\supset\{u,v\}}\|K_T\|_\infty\le2\eta.
 \tag{WE23}
\]

Flipping a non-backbone edge or a ghost edge does not change \(W\).
If all perturbation supports are inside a region \(S_0\), then only
backbone edges inside \(S_0\) need be changed in (WE5).

## 5. Conditional odds give the FK and source comparisons

For ordinary FK with cluster weight two, conditional edge odds are
\(e^{2J_e}-1\) when the endpoints are already connected without the
edge, and half that quantity otherwise. The same statement applies
on the graph with a ghost vertex; the ghost cluster's fixed color
does not change this ratio. Multiplication by \(W\) multiplies these
odds by \(W(\omega^{e=1})/W(\omega^{e=0})\).

Equation (WE23) places the conditional opening probability between
the two comparison FK probabilities with couplings (WE5), at every
fixed configuration of all other bonds. Each comparison FK
probability is increasing in that configuration. Starting all three
heatbath chains from an ordered triple and using the same updated
edge and uniform random variable preserves their ordering. The
chains are irreducible on the nondeterministic edges and converge
to their unique finite-volume laws. This proves (WE6), even if
the middle chain's conditional probabilities are not monotone.

Given bonds, the conditional expectation of \(\sigma_A\) is the
indicator that every cluster other than the ghost cluster contains
an even number of vertices in \(A\). This event is increasing under
edge addition: merging allowed clusters cannot violate the parity
condition, and merging with the ghost removes a condition. The
color rule is unchanged under reweighting by \(W\). This proves
(WE7). At zero field odd moments vanish in all three symmetric laws.

For \(h\ge0\), define the normalized zero-field source log MGF

\[
 \mathcal W_\Phi(h)=\log\mu_{\Phi,0}(e^{h\cdot\sigma}).
\]

Its derivative along \(th\), \(0\le t\le1\), is
\(\sum_xh_x\langle\sigma_x\rangle_{\Phi,th}\). Apply (WE7) to these
one-point functions and integrate from zero. Consequently

\[
 \boxed{\mathcal W_{J^-}(h)\le\mathcal W_\Phi(h)
                         \le\mathcal W_{J^+}(h),\qquad h\ge0.}
 \tag{WE24}
\]

This statement concerns linear sources applied to the fixed even
zero-source action \(U\). It must not be substituted for a
source-dependent effective action without also comparing its source
insertions.

There is a useful signed/complex extension at zero source. Put
\(X_z=\sum_x z_x\sigma_x\), \(w_x=|z_x|\), and let \(Z_K(w)\) denote
the normalized pair-model MGF. Since both the perturbed and original
moments are between the same ordered pair moments, termwise expansion
of the finite spin exponential gives

\[
 \boxed{
 |\mu_{\Phi,0}(e^{X_z})-\mu_{J,0}(e^{X_z})|
 \le Z_{J^+}(w)-Z_{J^-}(w).}
 \tag{WE25}
\]

Every coefficient on the right is nonnegative by GKS. The same
argument bounds each fixed mixed moment using its nonnegative source
envelope. There is no division by a complex partition function.
For infinite summable sources this follows first by truncation whenever
the comparison MGFs are finite; it is not an assertion that all
growing-source errors are already small.

## 6. A finite inverse-pressure bound for weak even actions

Consider a translation-invariant nearest-neighbor reference on
\(\mathbb Z^3\) at any fixed positive coupling and an even interaction
with the uniform norm (WE1). Take free boxes and then thermodynamic
limits. Absolute summability with an exponential connected-support
weight gives the usual pressure limits; boundary-crossing interaction
tails are subextensive. The finite-volume comparison (WE24) yields

\[
 P_{J^-}(h)\le P_\Phi(h)\le P_{J^+}(h),\qquad h>0.
 \tag{WE26}
\]

The [pair-interaction pressure](pair-interaction-pressure.md) theorem
PI4 applies to the two comparison pair models. Since
\(|J^\pm-J|\le\eta\) on three unordered nearest-neighbor edges per
site, it follows that

\[
 \boxed{
 \left|\frac{h^2}{P_\Phi(h)}-\frac{h^2}{P_J(h)}\right|
 \le12\eta=24\epsilon.}
 \tag{WE27}
\]

In particular, with \(\tau=24\epsilon P_J(h)/h^2<1\),

\[
 \frac1{1+\tau}\le\frac{P_\Phi(h)}{P_J(h)}
                         \le\frac1{1-\tau}.
 \tag{WE28}
\]

No derivative through a multispin interpolation was used. The pair
theorem is applied to ferromagnetic envelopes, and the perturbed
pressure is placed between them. This is stronger than a tangent
statement, but it does not by itself give the perturbed model a
Lee--Yang derivative hierarchy. At a possible singular field,
one-sided convex derivatives must be kept distinct.

When the reference also has additional ferromagnetic pair edges and
only its nearest-neighbor backbone is changed, the same constant
12 in (WE27) holds. The lower backbone coupling controls (WE1);
the extra pair couplings do not enter the inverse-channel norm.

For finite local perturbations, (WE24)--(WE25) may instead be combined
with session 7's spatial pair-resolvent estimate. If the comparison
edge changes \(D_{xy}\) have

\[
 \sup_x\sum_y G_J(x,y)\sum_zD_{yz}<\frac12,
 \tag{WE29}
\]

that theorem controls the envelope source difference without an
ambient-volume cost. For a homogeneous critical perturbation this
positive absolute Green-potential condition diverges. The
[magnetic regularization note](magnetic-thermal-modulus.md) treats
that separate infinite-volume issue by a different comparison.

## 7. The complete hardening remainder is an \(O(g^{-2})\) comparison

Session 7's complete local effective action at zero source is

\[
 H_{\rm sign}(s)=H^{(1)}_{\beta,g}(s)
                         +\sum_S R_{g,S}(s_S)+\text{constant},
 \qquad
 \sup_x\sum_{S\ni x}e^{\kappa|S|}\|R_{g,S}\|_\infty\le C_\kappa g^{-2}.
 \tag{WE30}
\]

It is uniform on finite free graphs of bounded degree and bounded
couplings, for every fixed \(\kappa>0\) at sufficiently large \(g\).
The supports can be chosen connected in the original nearest-neighbor
graph. Termwise spin-flip symmetrization preserves the total
zero-source action and its norm. Its first-order pair couplings on
the cubic lattice are

\[
 J^{(1)}_{\rm nn}=\beta\left(1-\frac3{8g}\right),\qquad
 J^{(1)}_{\rm axis\,2}=\frac{\beta^2}{8g},\qquad
 J^{(1)}_{\rm face\,diag}=\frac{\beta^2}{4g}.
 \tag{WE31}
\]

On any compact interval of positive \(\beta\), the nearest-neighbor
backbone stays uniformly positive for large \(g\). The range-two
couplings are ferromagnetic. Choose \(\kappa\) from (WE1) for this
backbone and apply the theorem to \(R_g\). It follows that the
**complete** zero-source sign law, including every generated even
interaction, has the monomial and linear-sign-source comparisons

\[
 \boxed{
 \langle s_A\rangle_{I,J^{(1),-}}
 \le\langle s_A\rangle_{\rm sign,\beta,g}
 \le\langle s_A\rangle_{I,J^{(1),+}},\qquad
 |J^{(1),\pm}_{\rm nn}-J^{(1)}_{\rm nn}|\le Cg^{-2},}
 \tag{WE32}
\]

with all range-two couplings unchanged. These bounds are uniform in
volume and source order. They are obtained from a constructed bond
representation of the exact sign law. They do not assert an
\(O(g^{-2})\) comparison between the *canonical soft FK* law and
the pair model's FK law.

Let \(P_{{\rm sign},\beta,g}(h)\) be pressure for a homogeneous field
coupled to the signs of the zero-source soft model. This is different
from the physical quartic pressure with source \(h\phi\). From (WE27),

\[
 \boxed{
 \left|\frac{h^2}{P_{{\rm sign},\beta,g}(h)}
       -\frac{h^2}{P^{(1)}_{\beta,g}(h)}\right|\le Cg^{-2}.}
 \tag{WE33}
\]

Thus its finite relative-pressure error is paid when
\(g^{-2}P^{(1)}_{\beta,g}(h)/h^2\to0\). There is no total-volume
\(|V|/g^2\) condition. Converting the sign source to a physical
quartic source still uses the own-sign source matching proved in
session 7; it is not built into (WE33).

### Matching the critical surface to the full first-order pair model

Let \(\beta_c^{(1)}(g)\) be the susceptibility threshold of the
ferromagnetic pair family (WE31). For \(\beta\) in a compact positive
interval, its nearest-neighbor derivative in \(\beta\) is bounded
below, and all range-two derivatives are nonnegative. Increasing or
decreasing \(\beta\) by \(C'g^{-2}\), with a sufficiently large fixed
\(C'\), therefore brackets the couplings in (WE32) componentwise.
Consequently

\[
 \langle\sigma_A\rangle_{J^{(1)}(\beta-C'g^{-2},g)}
 \le\langle s_A\rangle_{\rm sign,\beta,g}
 \le\langle\sigma_A\rangle_{J^{(1)}(\beta+C'g^{-2},g)}.
 \tag{WE34}
\]

Pass the finite free comparison to the respective infinite free
states and sum two-point functions. Session 7's radial FK-record
moment comparison places the physical quartic two-point function
between \(e^{-C/g}\langle s_xs_y\rangle\) and
\(e^{C/g}\langle s_xs_y\rangle\), uniformly in \(x,y\) and volume.
Thus sign and physical susceptibilities have the same finiteness
threshold. The known critical shift keeps that threshold in the
chosen compact \(\beta\) interval. It follows from (WE34) that

\[
 \boxed{|\beta_c(g)-\beta_c^{(1)}(g)|\le C'g^{-2}.}
 \tag{WE35}
\]

The argument uses only finiteness versus divergence away from the
threshold, so a convention about the susceptibility's value exactly
at its critical point is unnecessary.

Equation (WE35) matches the complete soft critical surface to the
**entire first-order pair family**, including its range-two terms.
It does not evaluate the derivative of that pair critical surface at
\(g^{-1}=0\). In particular, no coefficient or sign for
\(\beta_c(g)-\beta_I\) follows by discarding the range-two perturbation.

## 8. Scope for scaling rigidity and continuation

The finite representation and pressure theorem apply to a genuine
open norm-neighborhood of a positive pair backbone. They keep all
even local interaction terms. Therefore an unexplained nonlinear
remainder in this class is no longer, by itself, a reason to stop at
the tangent bound in the preceding batch.

The next comparison must still pay the actual critical change of
state. Uniform finite-source sandwiching alone does not make the
two envelopes close for a growing spatial source. At criticality a
homogeneous pair increment cannot be estimated by summing a
nonintegrable absolute susceptibility response. The companion
magnetic-thermal modulus supplies a pressure-dependent route
through this obstruction; its quantitative criterion remains
separate from the existence of a limiting field.

Odd interaction terms, a source-dependent effective remainder,
arbitrary boundary fields applied to a soft amplitude before taking
its sign, and order-one perturbations outside (WE2) are not covered
by the theorem as stated. The field \(h\ge0\) in (WE3) is allowed
at any magnitude because it is a source on the fixed Ising signs.

Neither this theorem nor critical matching (WE35) establishes a
fixed normalization amplitude, a nonzero scaling limit, universality
at a fixed hardening parameter, or conformal covariance.

## 9. Sources and dependencies

* [Local even response](local-even-response.md), LE4--LE6:
  the finite-path bond-channel identity, rederived here with its
  exact norm and disjoint-support product rule.
* D. Ueltschi, *Cluster expansions and correlation functions*,
  [arXiv:math-ph/0304003v3](https://arxiv.org/html/math-ph/0304003v3),
  Theorem 1, conditions (3) and rooted estimate (4): absolute
  hard-core polymer log expansion. The input activities, convergence
  condition, and local rooted bound are verified in (WE16)--(WE22).
  This is the only abstract cluster theorem imported here.
* [Pair-interaction pressure](pair-interaction-pressure.md), PI4:
  inverse-pressure comparison for the two pair envelopes. No
  multispin GHS assertion is taken from that note.
* Session 7, [local-effective-action.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/local-effective-action.md),
  LE3--LE4 and LE23--LE26, at the starting snapshot, blob
  `3f09e4ce44fe0bbf1a9702f9d51eef41f37004f4`: complete function norm,
  connected supports, and all first-order pair couplings.
* Session 7, [critical-boundary-comparison.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-boundary-comparison.md):
  BC22 and BC30--BC35 at the starting snapshot, blob
  d447d83d8160bc2b2e0b742ee85af91e8e20acfe: radial moments conditional
  on every canonical soft FK record,
  physical/sign susceptibility equivalence, and the established
  \(O(g^{-1})\) critical localization. Its canonical FK theorem is
  distinct from the reconstructed representation used in (WE32).
* Session 7, [spatial-response.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/spatial-response.md):
  the spatial pair-resolvent criterion mentioned after (WE29).

All graph/channel identities, the connected-family estimate, the
finite even-action representation, and their deductions above are
derived here. This is a comparison result for the specified
perturbation class, not a proof of the full research target.
