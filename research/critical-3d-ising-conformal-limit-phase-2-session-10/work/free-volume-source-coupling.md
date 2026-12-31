# Source-adapted FK transport: Hilbert budgets and physical coupling rows

Fifth exploration batch, frozen baseline
`TheorySwampland/ising-model-cache@c2dee357a8aec69ab20467a588e44bd14622b964`.
The scalar source-adapted coupling is **prior unit work**: session 1's
[overlap-source-16.md, Section 9](https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-source-16.md)
already proves DT2--DT7, including its exact variance-gap cost and one
coupling for every dominated signed probe. Session 3's MT20--MT21
adopts it for response transfer. A publication-scope comparison found
this overlap; the coupling is not presented as a discovery of this batch.
The additions here are its dimension-free Hilbert reformulation,
general monotone-partition scope, source-experiment/physical-constraint
interfaces, and the fourth-order increment consequence of PA7.
No literature-priority or independent-review claim is made.

## 1. Result: one positive envelope selects one coupling

Let `mu_0,mu_1` be finite zero-field ferromagnetic pair-Ising laws
whose FK cluster partitions can be coupled so that `P_0` refines `P_1`.
Increasing couplings and enlarging free domains have this property.
Finite wired upper comparisons can also be represented by a free ghost,
as in [physical-defect-anchors.md](physical-defect-anchors.md), PA2--PA4.
Adjoin isolated zero-weight vertices when necessary to use a common
vertex set.

Choose **one fixed nonnegative envelope** `w=(w_x)`, and set

\[
 X_j=\sum_xw_x\sigma_x^{(j)},\qquad
 v_j=E_{\mu_j}X_j^2,\qquad \delta=v_1-v_0\ge0.
 \tag{FC1}
\]

There is a joint spin coupling, selected using `w` but not a later
signed probe, with the following properties:

\[
\boxed{
 E[X_1\mid P_0,P_1,\sigma^{(0)}]=X_0,
 \qquad E(X_1-X_0)^2=\delta.}
 \tag{FC2}
\]

For **every** signed coefficient vector `a` with `|a_x|<=w_x`, under
that same coupling,

\[
 \boxed{E\left(\sum_xa_x
       [\sigma_x^{(1)}-\sigma_x^{(0)}]\right)^2\le\delta.}
 \tag{FC3}
\]

More generally, for vectors `F_x` in a real Hilbert space with
`||F_x||<=w_x`,

\[
 \boxed{E\left\|\sum_xF_x
       [\sigma_x^{(1)}-\sigma_x^{(0)}]\right\|^2\le\delta.}
 \tag{FC4}
\]

Thus a physical variance-gap enclosure can control a whole family
of signed sources, or a Hilbert-valued field, without a worst-case
plus-boundary mean. This compares the declared zero-field physical
laws. It is not asserted for all arbitrary signed boundary records
or nonlinear core reweightings.

## 2. The credited cluster-color construction at the stated scope

First sample a monotone coupling of the FK partitions. Conditional
on `(P_0,P_1)`, assign independent fair signs `epsilon_C` to all fine
clusters `C in P_0`. This gives the first spin configuration.

For a coarse cluster `D in P_1`, let its fine children have weights

\[
 w_C=\sum_{x\in C}w_x,\qquad W_D=\sum_{C\subset D}w_C.
\]

If `W_D>0`, independently choose one child `I_D` with probability
`w_C/W_D`, and assign the coarse sign
`eta_D=epsilon_(I_D)`. If `W_D=0`, use a new independent fair sign.
Different coarse clusters use disjoint sets of fine signs. Hence,
conditional on both partitions, all coarse signs are independent
and fair. Both marginal colorings are exactly Edwards--Sokal
colorings of their own FK laws.

This establishes the correct full spin marginals, not merely the
correct scalar source distributions. A positive envelope with zero
coordinates is allowed: zero-weight clusters contribute no probe
mass, and the stated independent coloring preserves the remaining
spin marginal.

This is the DT4--DT5 construction when the source is retained in a
free induced domain. That source also handles deleted source mass
by assigning the corresponding remaining anchor probability a fresh
fair sign. The present formulation uses a common vertex set and
ordered FK partitions; it covers arbitrary coupling increases as
well as source-supported free-domain enlargement. Its scalar proof
is included only to specify this scope and the later linear rows.

Conditional on the fine signs and both partitions,

\[
 E[W_D\eta_D\mid P_0,P_1,\epsilon]
       =\sum_{C\subset D}w_C\epsilon_C.
 \tag{FC5}
\]

Summing proves the martingale identity FC2. Its squared-distance
identity follows from `E X_0X_1=E X_0^2`. Equivalently, conditional
on the partitions, the second moments are

\[
 \sum_Cw_C^2,\qquad \sum_DW_D^2,
\]

and their nonnegative difference is

\[
 \sum_D\left(W_D^2-\sum_{C\subset D}w_C^2\right).
 \tag{FC6}
\]

In particular `X_0` is below `X_1` in convex order. This conclusion
uses nonnegative envelope weights; it is not a joint martingale
assertion for all signed probes.

## 3. Why the same coupling controls signed and Hilbert-valued probes

For one coarse cluster, put

\[
 A_C=\sum_{x\in C}F_x,\qquad \|A_C\|\le w_C.
\]

Condition on the selected child `I=i`. Its contribution to the
field difference is

\[
 \sum_{C\ne i}A_C(\epsilon_i-\epsilon_C).
\]

Average over the independent fair signs. In a real Hilbert space,

\[
\begin{split}
 E\left\|\sum_{C\ne i}A_C(\epsilon_i-\epsilon_C)\right\|^2
 &=\left\|\sum_{C\ne i}A_C\right\|^2+\sum_{C\ne i}\|A_C\|^2\\
 &\le(W-w_i)^2+\sum_{C\ne i}w_C^2.
\end{split}
 \tag{FC7}
\]

Average with weights `w_i/W`. The last expression becomes exactly

\[
 W^2-\sum_Cw_C^2.
 \tag{FC8}
\]

Contributions from distinct coarse clusters are conditionally
independent and centered, so their squared norms add. Averaging
FC8 over the partitions proves FC4; FC3 is its one-dimensional
case. For `F_x=w_x` equality holds, in agreement with FC2.

Equivalently, DT7 gives a conditionally entrywise nonnegative error
covariance `K_xy`. Then
`sum_(x,y) <F_x,F_y> K_xy <= sum_(x,y) w_x w_y K_xy = delta`.
Thus FC4 is a direct Hilbert-valued corollary of the credited coupling;
it does not require another construction. For a vector of probes, choose
`F_x=(a_x^(1),...,a_x^(m))` and the pointwise Euclidean envelope
`w_x>=(sum_j |a_x^(j)|^2)^(1/2)`. The joint quadratic Wasserstein
distance is at most `sqrt(delta)`. This uses a joint pointwise envelope:
if each of `m` coordinates is merely bounded separately by an envelope
`w`, choosing `sqrt(m) w` recovers the usual `m delta` squared cost.
For a distribution-valued field
realized in a Hilbert dual, one can similarly take `F_x` to be the
weighted point-evaluation vector and retain its actual evaluation
norm in `w_x`. That envelope's variance gap still has to be bounded.

## 4. Fixed-degree moment and source-experiment transfer

The following conversions are elementary consequences of the coupling
and the standard Ising Gaussian pairing inequality. They do not
assert a new correlation inequality.

For `|a_x|<=Lw_x`, zero-field symmetry and the Gaussian pairing bound
give

\[
 E_{\mu_j}|A_j|^{2p}\le(2p-1)!!L^{2p}v_j^p,
 \qquad E_{\mu_j}e^{tA_j}\le e^{t^2L^2v_j/2}.
 \tag{FC9}
\]

Indeed the absolute value of the signed even-moment expansion is
bounded by that of the positive envelope. See CM7--CM8 in
[collar-moment-stability.md](collar-moment-stability.md) for the
previously adopted pairing theorem and its repeated-occurrence scope.

For `p` probes with `|a_x^(l)|<=L_l w_x`, telescope their product
under the **same** coupling. Cauchy--Schwarz on the difference factor
and Holder on the other factors give

\[
 \left|E_1\prod_{l=1}^p A_l-E_0\prod_{l=1}^p A_l\right|
 \le p\sqrt{(2p-3)!!}\,
       \sqrt\delta\,v_1^{(p-1)/2}\prod_{l=1}^pL_l.
 \tag{FC10}
\]

For example, each remaining factor uses its `2(p-1)` moment in
FC9. The mixed endpoint assignment in a telescoping term is harmless:
Holder does not require independence between the coupled endpoints.

At degree two and four there is also a stronger direct comparison.
GKS makes each even-moment increment nonnegative, and [CJN] makes
each fourth-defect increment nonnegative. Applying PA7 after
contracting with the envelope gives

\[
\begin{split}
 |\Delta E(A_1A_2)|&\le\delta L_1L_2,\\
 |\Delta E(A_1A_2A_3A_4)|&\le
          3(v_1^2-v_0^2)\prod_{l=1}^4L_l,\\
 |\Delta[-\kappa_4(A_1,A_2,A_3,A_4)]|&\le
          3(v_1^2-v_0^2)\prod_{l=1}^4L_l.
\end{split}
 \tag{FC11}
\]

For the last two inequalities, first use the entrywise nonnegative
increment tensor to bound a signed contraction by the positive
envelope contraction, then apply PA7. A small variance gap therefore
controls every fixed signed fourth-order test, although the same
monotonicity is not available for the signed test itself.

### One decoder pair for a bounded source family

Let `Q` be the constructed spin coupling and let
`|a_x|<=r w_x`. Put `A_j=sum_x a_x sigma_x^(j)` and
`Z_j=E_Q exp(A_j)`. Both marginal means are zero, so `Z_j>=1`.
The mean-value identity, Cauchy--Schwarz, and Holder give

\[
\begin{split}
 E_Q|e^{A_1}-e^{A_0}|
 &\le\|A_1-A_0\|_2
   \int_0^1\left(E_Qe^{2[(1-u)A_0+uA_1]}\right)^{1/2}du\\
 &\le r\sqrt\delta\,e^{r^2v_1}=:\epsilon_r.
\end{split}
 \tag{FC12}
\]

Consequently

\[
 |\log Z_1-\log Z_0|\le\epsilon_r.
 \tag{FC13}
\]

Define the two tilted joint laws
`Q_j=exp(A_j)Q/Z_j`. Direct normalization of their densities, using
FC12 and `Z_j>=1`, gives

\[
 \|Q_1-Q_0\|_{\rm TV}\le\epsilon_r.
 \tag{FC14}
\]

Their exact symmetric relative entropy is

\[
 D_{\rm sym}(Q_1,Q_0)
       =E_{Q_1}(A_1-A_0)-E_{Q_0}(A_1-A_0).
\]

Each term in absolute value is at most `r sqrt(delta) exp(r^2 v_1)`
by Cauchy--Schwarz and FC9. Hence

\[
 D_{\rm sym}(Q_1,Q_0)\le2\epsilon_r.
 \tag{FC15}
\]

The zero-source conditional kernels of `Q` give decoders in both
directions. Under `Q_0`, the first marginal is `mu_0^(A_0)` and
the second is its decoded image; under `Q_1` the second marginal
is `mu_1^(A_1)`. Data processing transfers FC14--FC15 to these
source experiments, and analogously in the reverse direction.
The **same decoders** work for every `a` in this envelope ball.
They may depend on the two physical laws and on the chosen envelope;
no algorithmic claim is made for an uncomputed infinite-volume kernel.
No triangle inequality for relative entropy is used.
These decoders change the microscopic spin/overlap record, just as
DT9--DT11 do. They do not compare posteriors while fixing an original
shared observation. In particular this argument cannot be inserted
as a same-record strong-core covariance bound in SH18.

After normalizing by `sqrt(v_0)` and writing `zeta=delta/v_0`, the
source error in FC12--FC15 is bounded by

\[
 \epsilon_r\le r\sqrt\zeta\,e^{r^2(1+\zeta)}.
 \tag{FC16}
\]

This is useful for arbitrary fixed source radius. It is not an
assertion uniform in an unbounded source radius or in the microscopic
total source mass.

## 5. A finite target-valid coupling relaxation

For a finite source support `S`, retain the entire finite reference
graph `Lambda` for computing its free FK partition law. Project its
clusters onto `S`; call that known finite partition distribution `p_0`.
The restriction of an ambient physical FK partition to `S` stochastically
dominates it in refinement order. This follows from the usual
free-domain monotone coupling, followed by restriction.

One may therefore introduce nonnegative variables

\[
 \pi(P_0,P_1),\qquad P_0\preceq P_1,\qquad
 \sum_{P_1}\pi(P_0,P_1)=p_0(P_0).
 \tag{FC17}
\]

Color the two partitions with the explicit kernel of Sections 2--3.
Its coefficients are known once the envelope and partitions are fixed.
For rational weights they are rational. All projected spin moments,
including coupled moments, are linear in `pi`. At a rational `t`,
the reference probabilities themselves are ratios of finite
integer-weight partition sums. At a continuous parameter interval,
their coefficient uncertainty must be enclosed or the partition law
must be represented by explicit parameter-dependent constraints;
a single rational evaluation is not an interval certificate.

The actual physical target supplies a feasible `pi`, even though its
coarse partition marginal is not known. In a larger mixed-DLR table
the coarse spin marginal is identified with the table's one-copy
marginal. This is an additional physical restriction, not a consequence
of probability positivity or replica exchangeability alone.

A physical variance upper row `E_1X^2<=U` then guarantees

\[
 E_Q\|\Phi_1-\Phi_0\|^2\le U-v_0
 \tag{FC18}
\]

throughout this augmented feasible set. The right side is known.
Extra moment or DLR rows can be intersected without invalidating
this conclusion. A symmetrized wired upper computation provides
one fully finite choice of `U`; a sharper physical upper bound can
replace it. Bell-number growth of the partition table is a genuine
complexity cost, and no large table solve is claimed here.

The refinement condition alone does not prove that an arbitrary
coarse law is an Ising law. Thus FC9--FC16 require either the declared
physical endpoints or explicit valid Gaussian-moment/MGF restrictions
on the candidate marginal. FC18, being a statement about the explicit
label coupling, needs no such additional analytic inequality. This
distinction prevents the coupling relaxation from silently inheriting
all ferromagnetic inequalities.

## 6. Infinite-volume and scale interfaces

For fixed finite support, first compare finite free graphs and pass
to an ambient exhaustion. The finite spin/partition spaces on that
support are compact, so a subsequence of the joint couplings converges;
the target marginal is the stipulated free-state limit and FC2--FC4
pass exactly. No source is chosen after this compactness extraction:
the coupling was selected by the single envelope and works for all
its dominated probes.

For absolutely summable envelopes and Hilbert coefficients dominated
by them, truncate first. Bounded spin sums make the tails converge
uniformly; then use a projective compactness subsequence for the joint
spin configurations. More general infinite field constructions require
their actual tail and moment bounds; FC4 alone does not establish them.

For a diffuse scale `R`, a pruned or finite free graph is a useful
substitute only if its envelope variance captures almost all of the
original variance. In normalized units the criterion is

\[
 \frac{V_{\rm full}(w_R)-V_{\rm reference}(w_R)}
      {V_{\rm full}(w_R)}\longrightarrow0.
 \tag{FC19}
\]

Under this premise, FC4 and FC11 transfer the corresponding fields
and fourth moments. A computed **lower** fourth-defect anchor instead
uses PA8 and can tolerate a fixed variance ratio: if
`B_reference>=b_*>0` and `V_reference/V_full>=r_*>0`, then
`B_full>=b_* r_*^2`. This separates a lower-bound transfer from
an asymptotically exact full-source approximation.

Neither criterion is automatically satisfied by a local or tractable
reference graph. The companion [bridge/forest analysis](nonlinear-scale-transfer.md) gives a concrete
warning: thinning a cubic system to small blocks connected through a
bounded number of forest interfaces can discard essentially all its
normalized variance. Likewise the exact eight-spin base certificate
in PA1 is not a uniform estimate for growing `R`.

## 7. Attribution and computation scope

Session 1's [overlap-source-16.md](https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-source-16.md),
blob `4ec66ee846a752334cffc53f342bdef29891d890`, Section 9,
DT2--DT7, is the direct source of the envelope martingale and common
signed-source coupling. Its DT9--DT11 additionally use the actual
marked-current deletion and state the unchanged-posterior limitation.
Session 3's [marked-response-transfer.md](https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/marked-response-transfer.md),
MT20--MT29, adopts that coupling and pays finite-time marked nonlinear
response transfer. The present FC10--FC16 are elementary moment and
source-experiment consequences, not a replacement for that sharper
marked-response theorem. No additional coupling checker is needed.

The classical FK monotone coupling and independent cluster coloring
are documented in [Duminil-Copin--Goswami--Raoufi, Section 2.1](https://link.springer.com/article/10.1007/s00220-019-03633-y),
equations (2.1)--(2.5). Only this representation and ordering are used;
no off-critical mixing theorem is imported at criticality.
The stronger fourth-order increment comparison FC11 uses
[Camia--Jiang--Newman, Theorem 1](https://arxiv.org/html/2207.12247v2),
with its physical-graph application proved in PA4--PA7.

The Hilbert budget and finite physical-relaxation interface are the
present extensions of the credited envelope-weighted color coupling.
The moment, logarithmic-partition and source-experiment conversions
are given explicitly so their dependence on the variance gap is
visible. No all-scale gap estimate, model-independent boundary
comparison, or conformal-limit theorem has been obtained.
