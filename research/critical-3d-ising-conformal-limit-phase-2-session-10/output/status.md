# Session 10: certified finite responses and the remaining scale bridge

Date: 2026-10-28 (America/Los_Angeles).
Read baseline: `ACACIA0047/ising-model-cache@9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`.
The repository `AGENTS.md`, the complete unit `ENTRY.md`, and all three
input documents were read. Other research units and the Phase-1 source
repository were treated as read-only. This is the first exploration batch
in this unit.

## 1. Overall status

**The original joint proposition remains unresolved.** This batch does
not construct the anomalous exponent, a fixed pure-power normalization,
the full scaling limit, a positive continuum fourth-cumulant budget, or
Möbius covariance. It gives no counterexample to the specified critical
nearest-neighbor model.

The batch supplies finite certificates, a response-information interface,
and a concrete map of the finite-to-scale obstruction:

* An explicit rational stencil and checker implement the existing
  geometric boundary projection. A selector-information inequality
  quantifies the cost of record-adaptive probes and connects to the
  concurrent finite response code. The geometric compression, averaged
  response, and integration-depth results are inherited; the full-law
  entropy extension overlaps the concurrent session-8 derivation.
* Applying GHS after deleting a specified edge incident to a pinned spin
  gives a new usable finite-moment constraint. It proves an explicit
  positive local pinned response and a positive finite-block pinned
  budget. The same mechanism is proved to have a vanishing volume-order
  ceiling at pressure normalization.
* A rational first-support bootstrap witness demonstrates why the listed
  ordinary local constraints permit zero distinct central-pin response.
  The field-removal constraint excludes that witness. Separate analytic
  results show why fixed-support positivity, even when genuine, cannot
  carry the required continuum budget.

The mathematical notes contain complete author derivations at their
stated scopes. Exact finite checkers support the algebra and finite
certificates. No independent mathematical review or formal proof is
claimed; the checkers do not verify the full original proposition.

### Source synchronization and attribution

The parallel units were consulted again at
`05897c0494ea356df13b8359859bce37649d4ac5`. This exposed overlap missed
in the initial roadmap-based reading. Session 2's
[boundary-mode note](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-boundary-mode.md),
BM3--12, and
[exceptional-response note](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-exceptional-response.md)
were already present, unchanged, at the starting baseline. They prove
the geometric projection, source MGF, averaged response, common stage
budget, and stronger exceptional-response statements. The present
six-face constant is not sharper than their disjoint-prism constant.
Session 8's
[infrared-average-coordinates.md](../../critical-3d-ising-conformal-limit-phase-2-session-8/work/infrared-average-coordinates.md),
IC3 and IC18--21, also supplies the full-law entropy extension.

Accordingly, Section 3 records an explicit implementation and synthesis,
not a newly discovered geometric or entropy compression theorem. Its
additional selector-information formulation can be combined with
session 2's concurrent
[response code](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-response-code.md)
as described below. Session 3's concurrent
[source-separation.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/source-separation.md)
has stronger spatial separation conclusions for fixed compact diffuse
profiles; the general-source contact and localization bounds here are
credited alongside those results. The field-removal inequality, its
two-point lower certificate for the pinned component, and the exact
first-support witness were not found in the consulted companion notes.
No literature-priority claim is made.

## 2. Deliverables and dependencies

| File | Main result | Logical scope |
|---|---|---|
| [Boundary response under entropy control](../work/entropy-controlled-boundary-stencils.md) | Rational implementation of inherited flow bounds; selector-information criterion and response-code interface | Actual original law and its specified changes of measure; averaged conditional response |
| [Field-removal pin certificate](../work/field-removal-pin-certificate.md) | Exact GHS reweighting inequality and local floor `1/72,900,000` | Original Ising model, `tanh(beta) in [1/5,1/4]` |
| [Full-source field-removal budget](../work/field-removal-source-budget.md) | `K(b 1_B)/v^2 >= 1/(120 |B|)`; explicit lower certificate `E=O(R^-3)` at pressure normalization | Positive finite-block result, with an explicit failure to propagate a nonzero continuum budget |
| [First-support bootstrap obstruction](../work/star_pinned_obstruction.md) | Exact feasible zero-response family on the whole parameter interval | Precisely listed constraints; excludes all-pin and field-removed GHS from its feasibility claim |
| [Four-distinct-site pinned budget](../work/distinct_pin_budget.md) | Repeated indices cost at most `2 epsilon^2 v+6 epsilon v^(3/2)` | Bounded source variance and microscopic weights tending to zero |
| [Finite-scale gates](../work/finite-scale-gates.md) | Critical-tuning obstruction; quantitative spatial localization; exact two-terminal transport | Original-model deductions and explicitly delimited finite-graph statements |

The main adopted inputs are the published FSS Gaussian edge-flow
domination at the exact normalization recorded in session 2, ordinary
GKS/GHS/FKG, the prior rational critical-coupling bracket, and the cited
sharpness theorem. Pressure-normalized consequences additionally use
the session-2 pressure and source envelopes. Their sources and exact
uses are identified in each note. The prior separator integer count and
fixed-record cubic spectral budget were reused at their recorded scopes,
not recomputed or presented as new results.

## 3. A certified boundary implementation and a selector-information cost

The projection and entropy statements below have the ancestry specified
above. Their explicit rational implementation is retained to support
finite certificates; the information formulation is an additional
interface among the consulted notes.

For the cube `I_m={1,...,m-1}^3`, let `B_u=beta_c sigma_{x(u)}` be its
boundary-force coordinates. Partition each of its six faces into tiles
of side at most `ell`, and let `P_ell` project onto tile-constant vectors.
The rank is at most

\[
 6\left\lceil\frac{m-1}{\ell}\right\rceil^2.
\]

For a zero-mean source on a single tile, spreading an explicit planar
flow through `ell` layers has energy at most
`(ell-1)||q||_2^2/2`. Accounting for all six faces and applying original
Gaussian domination gives

\[
 E_\mu e^{tq\cdot B}
 \le\exp\left\{\frac{t^2}{2}s_\ell^2\|q\|_2^2\right\},
 \qquad
 s_\ell^2=3\beta_c(\ell-1)
 \le\frac{1531}{2000}(\ell-1),\quad P_\ell q=0.
 \tag{S10.1}
\]

Let `nu << mu`, `D(nu||mu)<=D`, let `G` be the exterior record, and let
`H_m^nu(G)=Cov_nu(B|G)` be **nu's own** conditional covariance. Then

\[
 \boxed{
 (I-P_\ell)E_\nu H_m^\nu(G)(I-P_\ell)
 \preceq4s_\ell^2\left(D+\tfrac12\log2\right)(I-P_\ell).
 }
 \tag{S10.2}
\]

The same projection works for every law in the stated entropy class.
An explicit integer choice of `ell` makes the right side at most
`epsilon m`, with rank bounded by

\[
 6\left[1+\frac{(1531/500)(D+1)}{\epsilon}\right]^2,
 \tag{S10.3}
\]

independently of `m`. This controls the discarded quadratic block
`Q(E H)Q`. The geometric projection need not commute with `E H`, so
this is not the same norm estimate for the full difference `E H-P(E H)P`.

If a unit discarded probe `Q` is selected using only the exterior
record, with a specified randomized selection kernel, a joint-law
entropy argument gives

\[
 E[Q^\mathsf T H_m^\nu(G)Q]
 \le4s_\ell^2\left[D+I(Q;G)+\tfrac12\log2\right].
 \tag{S10.4}
\]

Finite dictionaries have a `log N` cost; a prescribed finite-dimensional
probe space has an explicit net-size cost. Arbitrary record-adapted
directions are not controlled without paying their information or
complexity. In particular, choosing an exact strong eigenvector for
every record is not a free operation in this estimate.

This also gives a concrete use of the concurrent response code. In its
notation, let `n=m-1=2^N`, let `T` be its local code, and let
`mu_X=e^X mu/mu(e^X)` with `A_X=mu(e^(2X))^(1/2)/mu(e^X)<=A_*`.
BRQ1 and BRQ17--23 give `H_mu_X(T)=n^(o(1))` uniformly in that stated
class. Jensen gives `D(mu_X||mu)<=2 log A_*`. For any unit discarded
probe selected solely from `T`, (S10.4) therefore gives

\[
 E_{\mu_X}[Q^{\mathsf T}H_m^{\mu_X}(G)Q]
 \le4s_\ell^2
 \left[2\log A_*+H_{\mu_X}(T)+\tfrac12\log2\right].
 \tag{S10.4a}
\]

Taking `ell=floor(n^alpha)`, `0<alpha<1`, makes this response divided by
`n` tend to zero. This does not assert that an actual strong eigenvector
is measurable, or accurately approximable, from `T`; proving that link
is the remaining encoder-to-response question.

For deterministic nested integrations inside one cube, conditional
martingale orthogonality makes the sum of all stage covariances equal
to the original conditional covariance. Thus (S10.2) has no depth
factor. At geometric sizes `m_j=m_0 2^j`, tiles of size approximately
`m_j/(j+1)^(2p)`, `p>1`, give summable `L^2` errors for the specified
probes of norm at most `m_j^(-1/2)`, with retained rank at most
`54(j+1)^(4p)`. This is a proved all-scale statement for those linear
errors. It is not a theorem that the full strong retained action
produces errors with the required normalization, cancellation and
entropy budget.

## 4. A positive actual-model certificate obtained by field removal

Use the original zero-field moments and put

\[
 K_i(a,b,c)=-\kappa_3(\sigma_a,\sigma_b,\sigma_c\mid\sigma_i=+),
 \qquad C^i_{ab}=G_{ab}-G_{ia}G_{ib}.
\]

If `a~i`, the plus pin creates field `beta` at `a`. Delete just that
pin edge. All remaining fields are nonnegative, so GHS is still valid.
The exact one-spin density ratio yields

\[
 \boxed{
 K_i(a,b,c)\ge
 \frac{2t}{1-tG_{ia}}C^i_{ab}C^i_{ac},\qquad t=\tanh\beta.
 }
 \tag{S10.5}
\]

The denominator is positive. This is a constraint on finite moments
already present when the four sites lie in the bootstrap support.
It is a polynomial/rational constraint, not automatically an LP row.

For any three distinct neighbors of the pin, one neighbor is
perpendicular to both others. Two induced paths of length two avoid
the pin. On `t in [1/5,1/4]`, conditional-chain regression and FKG give
each required covariance a lower bound `1/5400`, proving

\[
 \boxed{K_i(a,b,c)\ge\frac1{72\,900\,000}.}
 \tag{S10.6}
\]

For a full nonnegative source `X=sum_j w_j sigma_j`, let
`c_i=E(X sigma_i)` and `v=E X^2`. The stronger source-level form is

\[
 \mathcal K(w)\ge\mathcal E(w):=
 \sum_{i\sim a\ {\rm directed}}
 \frac{2t}{1-tG_{ia}}w_iw_a(c_a-G_{ia}c_i)^2.
 \tag{S10.7}
\]

For every box source `w=b 1_{B_R}`, `R>=1`, this gives

\[
 \boxed{\mathcal K(w)/v^2\ge1/(120|B_R|).}
 \tag{S10.8}
\]

The right side concerns the genuine pinned nonlinear budget, beyond
the separate one-spin regression term in the fourth-cumulant identity.
It depends on no unknown infinite-volume denominator. Nevertheless,

\[
 \mathcal E(w)\le4\|w\|_\infty c_{\max}v,
 \qquad
 \mathcal E(w_R)=O(R^{-3})
 \tag{S10.9}
\]

at the stated pressure normalization. The upper bound is on the
explicit lower certificate `E`, not on `K` itself. This identifies the
precise limit of this local field-removal mechanism, even when its
other two source legs range over the whole macroscopic block.

## 5. What the finite LP experiment proves

The support is the seven-site star. There are 128 probabilities, reduced
to six neighbor-orbit masses by central Gibbs equations and symmetry.
An explicit rational family, with construction parameter
`m_{0,e1}=3/10`, has zero central-pin third cumulants for every triple
of distinct leaves throughout `t in [1/5,1/4]`.

The checker certifies 9,421 inequalities on that entire interval:
probability positivity, GKS1/GKS2, full MTP2, the supported reflection
matrices, star and plaquette deletion bounds, and **central-pin** GHS.
There are 87 distinct rational functions after reduction; their
Bernstein coefficients certify the interval with no subdivision.
The zero optimum is a primal witness, not a floating-point solver
conclusion. The discovery LP is saved separately from the exact checker.

Two limits are explicit. GHS after a leaf pin fails at the lower endpoint;
the exact negative rational value is in the note and report. Moreover,
the center-pinned off-diagonal covariance of the family is strictly
positive on the whole interval, so (S10.5) excludes the family throughout.
Thus the calculation identifies an additional physical constraint at
the same support, rather than proving that a larger support is always
necessary. It does not claim feasibility for every valid Ising
inequality or for an infinite Gibbs extension.

## 6. Why a separate propagation theorem is still necessary

### Finite strict inequalities do not select criticality

Every finite free-state marginal is left-continuous in beta. Hence a
finite collection of continuous strict inequalities holding at `beta_c`
also holds at some nearby subcritical parameters. At every fixed
subcritical beta, finite susceptibility gives

\[
 \operatorname{Var}\left(ca^{3-\Delta}\sum_x\sigma_x f(ax)\right)
 =O(a^{3-2\Delta})\longrightarrow0\qquad(\Delta<3/2).
\]

An anomalous noncollapse induction must therefore use exact criticality
or another premise excluding those subcritical laws. This does not
prohibit an open finite-window criterion for bounded boundary ratio
`u_R`; a separate critical pressure theorem could be applied afterward.

### The surviving pin budget must escape microscopic neighborhoods

For nonnegative weights and bounded `v`, repeated indices contribute at
most `2 epsilon^2 v+6 epsilon v^(3/2)`, where `epsilon=||w||_infinity`.
The limiting fourth-cumulant budget is consequently carried by four
distinct sites under the existing moment and normalization hypotheses.
For fixed compact diffuse profiles, concurrent session-3 SS15--SS23
removes every near pair and is geometrically stronger. The estimate
here is a direct arbitrary-source inequality without that profile
assumption.

More strongly, if `K_{<=L}` contains only triples within distance `L`
of their pin, then

\[
 \boxed{
 K_{\le L}(w)\le2v\sup_i\operatorname{Var}
 \left(\sum_{j\in B_L(i)}w_j\sigma_j\right)
 \le C v b^2(L+1)^5.
 }
 \tag{S10.10}
\]

At pressure normalization this vanishes for every
`L=o(R^(9/10))`. For a supplied pure power
`b_R=cR^{-(3-Delta)}`, it vanishes when
`L=o(R^((6-2Delta)/5))`, assuming bounded source variance. These are
necessary spatial-support gates under the stated upper inputs, not new
critical exponents or proofs that a nonzero budget exists.

The exact four-point defect does transport by nonnegative linear
weights through any source-avoiding component with one or two boundary
terminals, even if that component has cycles. At three terminals, odd
cubic boundary terms enter. The general one-leg comparison remains
unproved; the unsuccessful switching attempt and its missing
intersection/admissibility condition are preserved in the note.

## 7. Certificate record and reproduction

All three exact checkers use Python's standard library only. Their
scope is finite algebra and the listed certificates, not an independent
validation of the analytic Ising inputs.

| Checker | Result | Exact finite content |
|---|---|---|
| [boundary-stencil-certificate.py](../work/boundary-stencil-certificate.py) / [report](../work/boundary-stencil-certificate.json) | PASS | Seven flow layouts; divergence on full zero-sum bases; rational PSD Gram bounds; scalar constants; two-spin Loewner counterexample |
| [field-removal-pin-certificate.py](../work/field-removal-pin-certificate.py) / [report](../work/field-removal-pin-certificate.json) | PASS | Universal cleared one-spin-tilt polynomial identity; parameter constants; all 20 neighbor triples and 40 two-edge paths |
| [star_pinned_certificate.py](../work/star_pinned_certificate.py) / [report](../work/star_pinned_certificate.json) | PASS | 9,421 listed inequalities on the continuous parameter interval; exact zero objective and omitted-constraint diagnosis |

From the unit directory, the exact checkers can be reproduced with:

```bash
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/boundary-stencil-certificate.py
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/field-removal-pin-certificate.py
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/star_pinned_certificate.py
```

The optional [discovery LP](../work/star_pinned_lp.py) requires SciPy;
its floating-point output is explicitly exploratory and is not an input
to the exact claims.

## 8. Continuation priorities

1. **Use the proved response class on an actual retained-law step.**
   Identify the full-law entropy and the selector information required
   by the nonlinear response probes of that step. The new bound makes
   these explicit quantities to estimate. Keeping every original latent
   spin is allowed; substituting signed DSS Loewner domination is not.
2. **Choose a scale-propagating quantity before another large solve.**
   A bounded standardized boundary response `u_R`, or a genuinely
   cross-block pin/current quantity, remains more promising than
   optimizing the volume-order certificate `E`. A proposed recursion
   must specify how exact criticality is used and how its errors sum.
3. **Strengthen finite constraints with the actual field-removal
   operation and all required pin choices.** Equation (FP14) is an
   explicit finite polynomial cut. Its products and denominators need
   certified treatment. Improving the local constant alone cannot
   overcome (S10.9)--(S10.10).
4. **For a transport route, isolate the first three-terminal term.**
   The two-terminal case is paid exactly. Preserve the complete defect
   and source-exclusion conditions when studying the cubic response.
   Repeating random finite-graph searches without a new mechanism is
   not recommended.

Resume by rereading `ENTRY.md` in full and this status file. Consult
other units at their current remote state as needed; their results may
have advanced since the read baseline above.
