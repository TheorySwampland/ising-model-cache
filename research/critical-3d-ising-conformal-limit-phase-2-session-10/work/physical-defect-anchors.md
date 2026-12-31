# Physical fourth-defect anchors and an exact critical cubic base certificate

Fifth exploration batch, from
`TheorySwampland/ising-model-cache@c2dee357a8aec69ab20467a588e44bd14622b964`.
The complete unit entry was reread. These are author derivations and a new
finite certificate; no independent mathematical review is claimed.

**Sixth-batch continuation.** The saved physical anchors below now
support the stronger eight-spin bound `B>307/500`, by combining the
defect anchor with the inherited pinned-GHS regression inequality.
[source-aggregation-gate.md](source-aggregation-gate.md) gives the
exact variance-elimination certificate and a new 56-site collar
calculation proving `B>2/5` on a 16-spin rectangle, hence `B>1/10`
on the full 64-spin cube. [lee-yang-source-gates.md](lee-yang-source-gates.md)
adds physical Newton cuts and a fixed-degree one-copy sign gate.
The present calculation was not rerun, and its original lower bound
remains valid. None of these microscopic certificates is an
all-scale propagation theorem.

## 1. Result and the remaining scale quantifier

For the **prescribed infinite-volume critical free state**, let

\[
 X=\sum_{x\in\{0,1\}^3}\sigma_x,
 \qquad V=\mu_{\beta_c}^{\rm f}(X^2),\qquad
 D=3V^2-\mu_{\beta_c}^{\rm f}(X^4).
\]

The finite calculation below, combined with the stated comparison
theorems, proves

\[
 \boxed{D/V^2>51/500>1/10.}
 \tag{PA1}
\]

This is an eight-spin source in the actual critical cubic model. It is
not the Binder ratio of a fitted seven-site marginal. Its finite
32-site neighborhood contains all six neighbors of every source site,
and the comparison includes the entire exterior through a wired upper
bound. The certificate covers a continuous parameter interval containing
the exact critical coupling; it does not substitute a numerical estimate
of that coupling.

PA1 is a **microscopic base certificate**. No result here propagates it
to the dilated source family. In particular it does not establish a
positive asymptotic Binder floor or settle the conformal-limit problem.

The general reusable input is the coupling monotonicity of alternating
Ursell functions, not just their sign. The known Camia--Jiang--Newman
theorem [CJN, Theorem 1] turns an explicitly computed finite fourth
defect into a physical lower anchor. This gives target-valid replica
rows and a multiplicative finite-volume Binder lower comparison.

## 2. Free and symmetrized wired comparisons

Let `Lambda` be a finite induced lattice graph and let
`X=sum_x w_x sigma_x`, with `w_x>=0`, have support in `Lambda`.
Write `mu_Lambda^f` for its zero-field free law. Introduce one additional
ghost spin `g` and, for each missing exterior neighbor of `x`, an edge
from `x` to `g` with the original coupling. The ghost is a **free spin**:
the augmented model has zero field. Its interior marginal is

\[
 \mu_\Lambda^{\rm w}
   =\tfrac12\gamma_\Lambda^++\tfrac12\gamma_\Lambda^-.
 \tag{PA2}
\]

Equivalently, condition the ghost to plus to compute any even moment.
Thus `V_w=E_+X^2` and `M4_w=E_+X^4`, but

\[
 D_{\rm w}=3(E_+X^2)^2-E_+X^4
 \tag{PA3}
\]

is the zero-mean fourth defect of the **symmetrized** law. It is not
the centered fourth cumulant of the plus law. All uses of [CJN] below
refer to a zero-field pair model, including this augmented graph.

The theorem of [CJN] says that, for every occurrence list, including
repeated sites, `(-1)^(k-1) u_(2k)` is nondecreasing in each nonnegative
pair coupling. Contracting its fourth-order case with nonnegative
weights gives monotonicity of `D(w)`. GKS gives monotonicity of `V(w)`
and of `M4(w)`.

For completeness, the exterior comparison is a coupling comparison on
finite pair graphs. Start with any finite free ambient graph `H`
containing `Lambda` and all its exterior neighbors. Removing all
couplings except the interior ones gives the lower free law. For the
upper comparison, add ferromagnetic edges connecting all vertices of
`H\Lambda` and let those added couplings tend to infinity. All exterior
spins then agree. Conditional on their common sign, the interior law
is exactly `gamma_Lambda^+` or `gamma_Lambda^-`; the exterior Hamiltonian
contributes only a common constant. Monotonicity and the finite limit
therefore give

\[
 V_{\rm f}\le V_H\le V_{\rm w},\qquad
 M4_{\rm f}\le M4_H\le M4_{\rm w},\qquad
 D_{\rm f}\le D_H\le D_{\rm w}.
 \tag{PA4}
\]

Exhaust `H` at fixed `Lambda,w`. All source polynomials are bounded
finite-spin functions, so PA4 passes to the stipulated infinite free
state. This argument does not require a new infinite-volume uniqueness
theorem or a rate of boundary mixing.

The same argument works for every alternating even cumulant and for
different nonnegative source vectors in its slots. No analogous
monotonicity is claimed after contracting with arbitrary signed weights.

### Continuous coupling and source intervals

Suppose `0<=t_-<=tanh(beta)<=t_+<1`. Known rational endpoint weights
may also satisfy `0<=w^-<=w<=w^+` pointwise. Since the relevant
defect tensor and even correlation tensors are nonnegative, PA4 gives

\[
\begin{split}
 V_-&:=V_{\Lambda,\operatorname{atanh}t_-}^{\rm f}(w^-)
           \le V_\mu(w)\le
 V_+:=V_{\Lambda,\operatorname{atanh}t_+}^{\rm w}(w^+),\\
 D_-&:=D_{\Lambda,\operatorname{atanh}t_-}^{\rm f}(w^-)
           \le D_\mu(w)\le
 D_+:=D_{\Lambda,\operatorname{atanh}t_+}^{\rm w}(w^+).
\end{split}
 \tag{PA5}
\]

Consequently, if `V_->0`,

\[
 \boxed{\frac{D_-}{V_+^2}
       \le\mathcal B_\mu(w)
       \le\min\{2,D_+/V_-^2\}.}
 \tag{PA6}
\]

The cap at two follows from `E X^4>=(E X^2)^2`. Endpoint evaluation
is justified separately for the monotone numerator and denominator.
There is **no assertion that the Binder ratio is monotone** in the
temperature, in the domain, or in the weights. Inhomogeneous couplings
can be enclosed edge by edge in exactly the same manner.

## 3. A sharper finite-free comparison when a variance gap is known

Consider two zero-field free pair graphs on a common vertex set, with
couplings `J_0<=J_1`, and use the same nonnegative source in both.
Additional vertices can be adjoined as isolated spins at the lower
endpoint. Write `v_j=E_jX^2`, `d_j=-kappa_(4,j)(X)`, and
`b_j=d_j/v_j^2`. Then

\[
 \boxed{0\le d_1-d_0\le3(v_1^2-v_0^2).}
 \tag{PA7}
\]

The first inequality is [CJN]. The second follows from
`d_1-d_0=3(v_1^2-v_0^2)-(E_1X^4-E_0X^4)` and GKS.
For `r=v_0/v_1`, this implies

\[
 \boxed{r^2b_0\le b_1\le3-(3-b_0)r^2.}
 \tag{PA8}
\]

In particular a finite positive certificate loses only the variance
ratio on transfer to the infinite state. A small lower bound `b_0`
does not have to dominate an additive escape error in order for its
transferred lower bound to remain useful. On the other hand, a small
**upper** bound on a finite Binder quantity need not give a small
infinite one unless `r` is close to one.

If `v_1<=v_0(1+zeta)`, then

\[
 b_1\ge\frac{b_0}{(1+\zeta)^2},\qquad
 |b_1-b_0|\le3\{1-(1+\zeta)^{-2}\}\le6\zeta.
 \tag{PA9}
\]

This applies to actual free-volume comparisons. It does not hold
automatically for every arbitrary boundary-conditioned law in the
full mixed-DLR relaxation. The companion
[free-volume-source-coupling.md](free-volume-source-coupling.md)
gives a simultaneous signed-source coupling from the same variance
gap, with a different purpose: transfer of whole source families
and of general fixed-degree moments.

## 4. Affine physical deficit anchors in the replica hierarchy

Let an independently justified calculation give

\[
 0<L\le V_{\rm phys}\le U,\qquad
 0<d_-\le D_{\rm phys}\le d_+.
\]

For a common-law replica table write

\[
 a=E_\Pi X^2,\qquad d=E_\Pi X_1^2X_2^2,\qquad b=E_\Pi X^4.
\]

The actual independent product state satisfies the following affine
constraints:

\[
\begin{gathered}
 L\le a\le U,\quad d\ge L^2,\\
 2ca-c^2\le d\le(L+U)a-LU,\qquad c=(L+U)/2,\\
 \boxed{d_-\le3d-b\le d_+.}
\end{gathered}
 \tag{PA10}
\]

The first two lines are the physical interval construction QF10e
from [replica-factorization.md](replica-factorization.md). The boxed
rows are the additional fourth-defect anchors furnished by PA5.
They are distinct from universal zero-field positivity rows: their
right sides encode a specific finite graph within the prescribed
physical model.

Every feasible table satisfying PA10 obeys `0<d<=U^2`, and hence

\[
 \frac{3d-b}{d}\ge d_-/U^2.
 \tag{PA11}
\]

For a proposed Binder threshold `b_*`, the known arithmetic condition
`d_->b_*U^2` even gives the strict **linear** row

\[
 (3-b_*)d-b\ge d_--b_*U^2>0.
 \tag{PA12}
\]

No optimizer's marginal has been substituted for the unknown physical
one. These are extra target-valid restrictions; arbitrary correlated
boundary laws are not asserted to satisfy them. A mixture of cells
in a disjunctive relaxation must continue to be interpreted cell by
cell, as in [replica-scale-gate.md](replica-scale-gate.md).

As one simple comparison rule, if a fixed finite-free source has
Binder at least `1/8` and a physical variance bound
`V_phys<=10 V_free/9`, then PA9 gives
`B_phys>=81/800>1/10`. The same conclusion holds for the PA10-strengthened
replica relaxation. DSS supplies this variance bound whenever
`m_plus^2<=V_free/9`; direct computation of `V_w` can be better.
This is a different feasible set from the unanchored collar theorem CM:
the extra physical defect rows are essential to the larger permitted
uncertainty. No uniform growing-source collar estimate is supplied here.

## 5. A rational critical interval from a short path count

The upper endpoint `tanh(beta_c)<1/4` is inherited from session 1's
Watson-integral certificate [FL, FL9--FL10]. No unchanged checker is
rerun. The following elementary lower endpoint is useful for the
new finite calculation:

\[
 \boxed{101/500\le\tanh(\beta_c)<1/4.}
 \tag{PA13}
\]

Here is the complete additional counting argument. After a specified
oriented lattice edge, there are `5^3=125` nonbacktracking three-step
continuations. Exactly four complete a unit square back to the vertex
preceding that edge: choose one of the four perpendicular first steps,
then the reverse of the incoming direction, then the reverse of the
first step. A self-avoiding walk cannot use these continuations.
Apply this exclusion to consecutive blocks of three new edges, each
after its preceding edge. Further self-intersections may reduce the
number, so the number `c_n` of length-`n` self-avoiding walks obeys

\[
 c_{1+3k+r}\le6\,121^k5^r,\qquad k\ge0,\quad r=0,1,2.
 \tag{PA14}
\]

Thus the weighted path sum is finite whenever `121t^3<1`:

\[
 \sum_{n\ge0}c_nt^n
 \le1+\frac{6t(1+5t+25t^2)}{1-121t^3}.
 \tag{PA15}
\]

To connect this to criticality, use the high-temperature edge expansion
on a finite plus box represented by its free ghost. Every edge subset
with odd sources `{0,g}` contains a simple path between those sources.
Removing a chosen path leaves an even edge subset disjoint from that
path. Its weight is bounded by the full even partition sum, so the
two-point function is at most the sum of products of `tanh J_e` over
simple paths. Combine parallel ghost edges into one field edge at
each boundary vertex; its `tanh` is at most one. A path reaching the
ghost must first reach the boundary by interior lattice edges.
Consequently the plus magnetization at the origin is bounded by a
tail of PA15, which tends to zero as the box grows. This proves
absence of spontaneous magnetization for `121t^3<1`.

At the rational value used here,

\[
 121(101/500)^3=124666421/125000000<1,
 \qquad 1-121(101/500)^3=333579/125000000.
 \tag{PA16}
\]

This proves the lower inclusion in PA13 with a strict open margin.
The count is only a convenient sufficient bound, not an optimized
critical-temperature estimate or a literature-priority claim.

## 6. The actual cubic finite graph and exact computation

Let `K={0,1}^3`. Take

\[
 \Lambda=K\cup\{y:\operatorname{dist}_1(y,K)=1\}.
 \tag{PA17}
\]

There are 32 vertices and 60 internal nearest-neighbor edges. Every
site of `K` has all six neighbors in `Lambda`. The 24 remaining sites
form six disjoint four-site square faces, each attached to the
corresponding four core vertices. Each such outer site has three
neighbors outside `Lambda`, so the wired graph has 72 boundary edges
to its ghost.

Conditional on the eight core spins, the six outer faces are independent.
Each face partition sum has only 16 terms. For `t=a/b`, replace each
internal edge Boltzmann factor by the proportional integer factor
`b+a sigma_x sigma_y`. In the wired-plus computation, each outer
site contributes the further factor `(b+a sigma_x)^3`. The omitted
positive common factors cancel in normalized moments. Thus 256 core
records and six small face tables suffice; no `2^32` enumeration is
needed.

The new [script](physical-anchor-certificate.py) and
[exact rational output](physical-anchor-certificate.json) compute

| Quantity | Endpoint and law | Decimal display only |
|---|---|---:|
| `V_-` | Free `Lambda`, `t=101/500` | 17.1870403927 |
| `D_-` | Free `Lambda`, `t=101/500` | 237.841675525 |
| `V_+` | Symmetrized wired `Lambda`, `t=1/4` | 48.2143383546 |
| `D_-/V_+^2` | Exact ratio of those rational values | 0.102314110530 |

The saved fractions prove, by integer arithmetic,

\[
 D_-/V_+^2>51/500>1/10.
 \tag{PA18}
\]

PA5--PA6 now prove PA1 for the original infinite state at the exact
critical coupling. They also prove the PA12 affine margin on the
physically anchored replica relaxation.

An initial exploratory endpoint `t_-=1/5` gave the weaker lower bound
`0.0990397...`. The four-square exclusion was introduced to refine a
specific unresolved acceptance margin, not to repeat an unchanged
test. The final checker verifies the six incoming-direction counts,
the exact positive margin in PA16, the 32-site geometry and its actual
neighbor sets, the partition ratios, and PA18.
No preceding batch's checker was rerun.

Run from this directory with:

```bash
UV_CACHE_DIR=/tmp/session10-uv-cache uv run --no-project python physical-anchor-certificate.py --output physical-anchor-certificate.json
```

The finite arithmetic does not certify [CJN], the inherited upper
critical bound, or the model-to-comparison arguments above. Those
are separate analytic inputs/proofs. The checkpoint establishes
one physical microscopic lower bound and a reusable finite acceptance
interface. The missing scale propagation remains explicit in
[replica-scale-gate.md](replica-scale-gate.md).

## Sources and attribution

* **[CJN]** F. Camia, J. Jiang, C. M. Newman,
  [*Monotonicity of Ursell functions in the Ising model*, arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2),
  Theorem 1, equation (7), and the nonnegative weighted contraction
  (18). The full theorem, including its zero-field pair-interaction
  setting and repeated occurrences, was read for the new monotonicity
  use. This known theorem is not claimed as a result of the unit.
* **[ES]** H. Duminil-Copin, S. Goswami, A. Raoufi,
  [*Exponential Decay of Truncated Correlations for the Ising Model in any Dimension for all but the Critical Temperature*](https://link.springer.com/article/10.1007/s00220-019-03633-y),
  CMP **374** (2020), 891--921, Section 2.1: the classical FK/Ising
  correspondence, boundary ordering and GKS; Section 2.2: the ghost
  graph with one edge for each actual exterior neighbor. No off-critical
  exponential-decay conclusion from that paper is used at criticality.
* **[FL]** Session 1,
  [interface-boundary-02.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/interface-boundary-02.md),
  FL9--FL10; source blob `62fdbc97c6906d42d5e6ee10599ad7edb443b143`.
  Its previously adopted rational certificate gives the upper critical
  inclusion. No fitted temperature or unchanged certificate rerun is used.
* [replica-factorization.md](replica-factorization.md), QF10a--f:
  the previously derived affine variance envelopes. PA10 adds the
  physical defect anchors; it does not reinterpret those earlier
  envelopes as a factorization identity.
