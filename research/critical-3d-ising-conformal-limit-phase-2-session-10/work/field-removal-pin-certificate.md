# A field-removal GHS certificate for a positive local pinned response

Date: 2026-10-28 (America/Los_Angeles). Session-10 author derivation from
`TheorySwampland/ising-model-cache@9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`.
The entry, exact problem and direction were read in full. This note is a
constructive continuation of the finite-support experiment, not an
independent review or a literature-priority claim.

## 1. Result

In the actual zero-field nearest-neighbor Ising free state on `Z^3`, put
`t=tanh(beta)`. For distinct sites define

\[
 G_{uv}=E(\sigma_u\sigma_v),\qquad
 C^i_{uv}=G_{uv}-G_{iu}G_{iv},\qquad
 K_i(a,b,c)=-\kappa_3(\sigma_a,\sigma_b,\sigma_c\mid\sigma_i=+).
 \tag{FP1}
\]

The conditional covariance `C^i` is the actual covariance after a plus
pin. If `a` is a nearest neighbor of `i`, deleting just their pin edge
and applying GHS gives the finite-moment inequality

\[
 \boxed{
 K_i(a,b,c)\ \ge\
 \frac{2t}{1-tG_{ia}}\,C^i_{ab}C^i_{ac}.
 }
 \tag{FP2}
\]

The sites `b,c` can be arbitrarily far away. The denominator is at least
`1-t>0`; no fitted critical exponent or covariance-matrix comparison is
used. The ordinary nonnegative-field GHS theorem is used after a
specified, legal change of one field, not just at the original field.

An elementary path estimate makes this a strictly positive, entirely
rational local certificate. Throughout

\[
 \frac15\le t\le\frac14,
 \tag{FP3}
\]

for **every three distinct nearest neighbors** `a,b,c` of the pin `i`,

\[
 \boxed{K_i(a,b,c)\ge\frac1{72\,900\,000}>0.}
 \tag{FP4}
\]

The true critical parameter lies in (FP3): the lower endpoint is the
elementary `5t<1` high-temperature path criterion, and the upper
endpoint is weaker than the already recorded Watson-integral bound.
The estimate holds first in sufficiently large free boxes and then in
the prescribed infinite-volume free state.

This certificate does not establish non-Gaussianity of a scaling limit.
The companion [finite-scale-gates.md](finite-scale-gates.md), (FG11)--(FG16),
proves that the entire contribution from translated fixed neighborhoods
vanishes at the stated bounded-variance normalizations. The new useful
fact is that a concrete additional model constraint rejects the zero
response admitted by the chosen finite relaxation.

## 2. Exact one-spin reweighting and GHS

Work first on any finite ferromagnetic pair graph with nonnegative site
fields. Suppose the field at `a` is at least `h_*>0`. Let `mu` be its
law, let `mu'` be the law after subtracting `h_*` at `a`, and write

\[
 r=\tanh h_*,\quad m=E_\mu\sigma_a,\quad
 C_{ab}=\operatorname{Cov}_\mu(\sigma_a,\sigma_b),\quad
 T=\kappa_{3,\mu}(\sigma_a,\sigma_b,\sigma_c).
\]

The new law still has ferromagnetic pair interactions and nonnegative
fields. Its density and first mean are exactly

\[
 \frac{d\mu'}{d\mu}=\frac{1-r\sigma_a}{1-rm},\qquad
 m'_a=\frac{m-r}{1-rm}.
 \tag{FP5}
\]

Hold the amount `h_*` being removed fixed while differentiating the
fields at `b,c`. Since field derivatives of means are covariances,

\[
 C'_{ab}=A C_{ab},\qquad
 A=\frac{1-r^2}{(1-rm)^2}>0,
\]

and a second derivative gives

\[
 \boxed{
 T'=A\left[T+\frac{2r}{1-rm}C_{ab}C_{ac}\right].
 }
 \tag{FP6}
\]

This identity can also be checked directly from the seven moments of
the three spins. The accompanying checker verifies that direct identity
as a formal multivariate polynomial after clearing `(1-rm)^3`, rather
than testing a collection of floating-point models.

GHS gives `T'<=0`. Dividing by the positive `A` proves

\[
 -T\ge\frac{2r}{1-rm}C_{ab}C_{ac}.
 \tag{FP7}
\]

The same argument, with derivatives in nonnegative linear source
directions, permits the last two spins to be replaced by nonnegative
linear spin observables. The local version (FP2) needs only distinct
spins, so no convention concerning repeated derivative parameters is
required for its application below.

For (FP2), start from a zero-field free box and pin `i` plus. Removing
the pinned vertex leaves field `beta` on each of its remaining nearest
neighbors. At `a`, remove exactly that field. This is equivalent to
deleting the original edge `{i,a}` while keeping the pin and all other
edges. Every remaining field is nonnegative. Spin flip in the original
zero-field law gives

\[
 E(\sigma_a\mid\sigma_i=+)=G_{ia},\qquad
 \operatorname{Cov}(\sigma_a,\sigma_b\mid\sigma_i=+)=C^i_{ab}.
\]

Equation (FP7) with `r=t` is (FP2). For the infinite-volume free state,
all terms are finite cylinder moments and the positive denominator is
uniformly separated from zero. Taking the free-box limit proves the
same inequality without assuming that a generic finite marginal has a
pair-interaction representation.

## 3. A uniform conditional covariance floor on a short path

### 3.1 The path lemma

In the pinned original model, let `v_0,...,v_L` be an induced simple
nearest-neighbor path avoiding the pin. Condition on every spin outside
that path. Its conditional law is a chain with edge coupling `beta`.
Its exterior field has absolute value at most `5 beta` at the endpoints
and `4 beta` at the internal vertices.

Successively integrate the chain from its first endpoint. A message
through one edge has absolute value at most `beta`, since it is of the
form `arctanh(t tanh H)`. The effective field seen while regressing
`sigma_{v_j}` onto `sigma_{v_{j+1}}` therefore has absolute value at most
`5 beta`. The positive linear regression coefficient is

\[
 b_j=\frac{\tanh(H_j+\beta)-\tanh(H_j-\beta)}2
 \ge \beta\operatorname{sech}^2(6\beta)
 \ge t\operatorname{sech}^2(6\beta).
 \tag{FP8}
\]

The final endpoint's marginal field has absolute value at most
`6 beta`, and hence its variance is at least `sech^2(6 beta)`.
Exact composition of the chain regressions gives

\[
 \operatorname{Cov}(\sigma_{v_0},\sigma_{v_L}\mid\text{outside path})
 \ge q(tq)^L,\qquad q=\operatorname{sech}^2(6\beta).
 \tag{FP9}
\]

Passing from conditional to unconditional covariance does not lose the
bound. The conditional endpoint means are increasing functions of the
outside spins by ferromagnetic boundary monotonicity. The outside
marginal of the pinned law is associated by FKG. The second term in the
law of total covariance is consequently nonnegative. Thus

\[
 \boxed{C^i_{v_0v_L}\ge q(tq)^L.}
 \tag{FP10}
\]

The argument uses the original conditional chain and the actual FKG
outside law. It does not apply FKG to an arbitrary truncated effective
interaction.

### 3.2 Rational constants over the full parameter interval

The function `sech^2(6 beta)` decreases for `beta>=0`. At the upper
endpoint `t=1/4`, the addition formula for `tanh` gives

\[
 q\ge 1-\left(\frac{5^6-3^6}{5^6+3^6}\right)^2
 =\frac{11\,390\,625}{66\,863\,329}
 >\frac16.
 \tag{FP11}
\]

Together with `t>=1/5`, (FP8)--(FP10) imply the two-edge bound

\[
 C^i_{ab}\ge\frac16\left(\frac1{30}\right)^2
 =\frac1{5400}
 \tag{FP12}
\]

whenever `a,b` are perpendicular nearest neighbors of `i`. The path is
`a, a+b-i, b`; it avoids `i` and is induced.

Among any three distinct neighbors of one cubic-lattice site there is
a distinguished neighbor perpendicular to the other two. If the triple
contains an opposite pair, select its third member; otherwise select
any member. Relabel that neighbor `a`. Apply (FP12) to `(a,b)` and
`(a,c)`, then (FP2). Since `1-tG_{ia}<=1`,

\[
 K_i(a,b,c)\ge\frac25\left(\frac1{5400}\right)^2
 =\frac1{72\,900\,000}.
\]

This proves (FP4). All uses of the parameter interval cover its
interior analytically; no claim is inferred by checking its endpoints
alone.

For completeness, the lower critical-parameter bracket follows from
the ordinary path expansion:

\[
 \chi(\beta)\le1+\frac{6t}{1-5t}\qquad(5t<1).
 \tag{FP13}
\]

The degree-six nonbacktracking count suffices here. Together with
critical susceptibility divergence it implies `tanh(beta_c)>=1/5`.
The prior bound `beta_c<1531/6000` implies `tanh(beta_c)<1/4`, as
recorded in session 2's `balaban-separator-mass.md`. This note does not
rerun or replace its separator count or its Watson-integral certificate.

## 4. What the finite relaxation misses

The [star experiment](star_pinned_obstruction.md) constructs an exact
probability law on the seven-site support that satisfies its listed
central Gibbs, symmetry, probability, reflection, MTP2, GKS and
central-pin GHS constraints, yet has `K_0(a,b,c)=0` for distinct leaves.
Its distinct pinned pair covariance is strictly positive. Equation
(FP2) therefore excludes it immediately.

This identifies an explicit additional model operation: **apply GHS
after deleting one pin edge, and express the changed moments by the
known one-spin density ratio**. The altered law is a real original
ferromagnet. One does not assume the arbitrary seven-site candidate is
itself an Ising Hamiltonian, or that ordinary positivity inequalities
automatically remain valid after this reweighting.

After multiplication by the positive denominator, the new cut is

\[
 (1-tG_{ia})K_i(a,b,c)-2t C^i_{ab}C^i_{ac}\ge0.
 \tag{FP14}
\]

It involves only moments already present on the support when the four
indices lie there. It is a polynomial constraint on these moments, not
a linear LP row. A future optimization must use certified interval
linearizations, a polynomial/replica lift with its assumptions recorded,
or an appropriate nonlinear certificate. The analytic estimate (FP4)
does not depend on a floating-point optimizer.

**Second-batch implementation.**
[bootstrap-field-cuts.md](bootstrap-field-cuts.md) now gives explicit
affine tangent rows and rational dual certificates for the selected
symmetric seven-site parameter slices. The general polynomial is
handled by [replica-bootstrap-lift.md](replica-bootstrap-lift.md): its
degree-four terms cancel, and a three-copy lift is linear in joint
replica probabilities. Complete mixed DLR and probability positivity
specify the outer hierarchy; finite replica independence is not
assumed. These constructions pay the finite encoding issue above,
while leaving the scale-propagation obligation in Section 5 intact.

## 5. Scope for the scaling problem

The distinction between a strictly positive local response and a
positive macroscopic budget is now explicit on both sides. The model
has the positive constant (FP4), while the localization upper bound in
[finite-scale-gates.md](finite-scale-gates.md) proves that the sum of
all terms confined to fixed neighborhoods disappears under the stated
scaling hypotheses. Merely adding copies of (FP4) cannot prove a
nonzero limiting fourth cumulant.

The more useful version for future work is (FP2), with unrestricted
locations of `b,c`, or its nonnegative-source version. It carries actual
pinned covariances on the right, rather than a fictitious independent
block law. It still fixes one moving site adjacent to the pin, so it
does not by itself transport the whole four-point defect to a new
macroscopic scale. The exact criticality and cross-block propagation
gates identified in the companion note remain open.

## 6. Sources and certificate boundary

* The ordinary nonnegative-field GHS theorem is the same published
  input used in session 2's
  [conditional-nonlinearity.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-nonlinearity.md),
  (CN7)--(CN10). See also Lebowitz,
  [GHS and other inequalities, primary PDF](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf),
  *Commun. Math. Phys.* 35 (1974), 87--92.
* The original-model critical bracket and its provenance are in
  [balaban-separator-mass.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-separator-mass.md),
  Sections 2 and 4, and session 1's cited Watson-integral certificate.
* Critical susceptibility divergence and the separate criticality
  gate are recorded in [finite-scale-gates.md](finite-scale-gates.md),
  (FG4)--(FG6), with the Duminil-Copin--Tassion primary reference.
* Equations (FP5)--(FP12) are explicitly derived here using finite
  conditional probability, field differentiation, and FKG. No
  literature-priority claim is made for these elementary deductions.

`field-removal-pin-certificate.py` checks the universal cleared
polynomial identity (FP6), the rational constants, and all 20 cubic
neighbor-triple geometries. It does not check GHS, FKG, the infinite
volume passage, or the full conformal-limit proposition. The written
proof supplies those model identifications using the stated inputs.
