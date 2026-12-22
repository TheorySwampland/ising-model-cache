# Physical source aggregation: a full microscopic doubling and the remaining invariant gate

Date: 2026-10-28 (America/Los_Angeles). Session-10 sixth exploration batch, starting from
`TheorySwampland/ising-model-cache@d544628bd040d602f735c20fbd9ace3ccf9d4d3a`.
The complete current `ENTRY.md` was reread locally before this work.
These are author derivations and a new exact calculation, not an
independent review. No unchanged checker was rerun.

**Seventh-batch continuation.**
[source-cone-propagation.md](source-cone-propagation.md) contracts
the adopted fixed-pair cumulant positivity to the complete two-source
cone. It isolates a positive square-correlation loss and derives a
sufficient mixed `2+2` moment gate with a positive-definite quadratic
part, hence globally valid one-copy affine tangents. The finite
bounds below were the strongest executed cube certificates at the
end of that batch; the growing-source gate was not certified.

**Eighth-batch continuation.**
[disagreement-aggregation-gate.md](disagreement-aggregation-gate.md)
certifies a homogeneous free 32-spin merge throughout the rigorous
coupling interval, with a strict normalized mixed-gate margin.
[finite-volume-aggregation-transfer.md](finite-volume-aggregation-transfer.md)
transfers its new defect anchor to the original state, strengthening
the 32/64-spin bounds to \(123/500\) and \(123/1000\).
It separately pays the boundary-variance conditions needed to transfer
the mixed gate; those variance conditions remain unexecuted.

## 1. What is proved in the original critical state

For the prescribed infinite-volume zero-field critical free state, let
`X_Q=sum_{x in Q} sigma_x`, `V_Q=E X_Q^2`, and
`D_Q=3 V_Q^2-E X_Q^4`. The following **physical**, unnormalized-source
Binder certificates were obtained in this sixth batch:

| Source support `Q` | Number of spins | Proved `D_Q/V_Q^2` lower bound |
| --- | ---: | ---: |
| `{0,1}^3` | 8 | `>307/500` |
| `{0,1,2,3} x {0,1} x {0,1}` | 16 | `>2/5` |
| `{0,1,2,3}^2 x {0,1}` | 32 | `>1/5` |
| `{0,1,2,3}^3` | 64 | `>1/10` |

**Table SA1.**

The eight-spin improvement uses the already saved exact PA defect
anchor, with new arithmetic and a new combination of existing
inequalities. The only new partition calculation is for the 16-spin
rectangle in its complete 56-site one-neighbor collar. The 32- and
64-spin results use translated copies of that physical defect anchor,
the sign of every mixed fourth-defect coefficient, and the same
variance-elimination lemma. They require no new partition enumeration.

Thus there is now a complete microscopic spatial doubling from the
eight-spin cube to the 64-spin cube at threshold `1/10`, in one and the
same original critical state. The construction does **not** prove a
uniform bound for further dilations. A second result below gives an
exact threshold-preserving mixed-cumulant gate, including its remaining
physical inputs, without multiplying a fixed loss factor at each step.

## 2. Existing inputs and a variance-elimination lemma

### 2.1 The adopted pin bound

For a nonnegative finite source `X=sum_i w_i sigma_i`, write

\[
 W=\sum_iw_i>0,\qquad V=EX^2,\qquad
 g_i=E[X\sigma_i],\qquad D=-\kappa_4(X).
\]

The existing pinned-GHS decomposition gives

\[
 D=2\sum_iw_i g_i^3+
       \sum_iw_i[-\kappa_3(X\mid\sigma_i=+)]
 \ge2\sum_iw_i g_i^3.
 \tag{SA2}
\]

This is an adopted result, not a new source inequality. Its provenance
is session 2's `conditional-nonlinearity.md` and session 3's
`pin-budget.md`, PB24; the session-10 discussion in
[field-removal-source-budget.md](field-removal-source-budget.md)
already distinguishes this regression term from the remaining positive
pinned component. Since `sum_i w_i g_i=V`, Jensen gives

\[
 \boxed{D\ge\frac{2V^3}{W^2}.}
 \tag{SA3}
\]

For an equal-spin source, `W=N` is its number of spins. The companion
[lee-yang-source-gates.md](lee-yang-source-gates.md) retains other
physical moment cuts and the direct variance-only use of (SA3). The
stronger finite certificates here also use a defect anchor.

### 2.2 Eliminate the unknown physical variance

Suppose a separately proved physical bound supplies `D>=d>0`. Then

\[
 \frac{D}{V^2}\ge
 \max\left\{\frac d{V^2},\frac{2V}{W^2}\right\}.
\]

The first function decreases and the second increases. Their crossing
is `V=(dW^2/2)^(1/3)`, so

\[
 \boxed{\frac D{V^2}\ge\left(\frac{4d}{W^4}\right)^{1/3}.}
 \tag{SA4}
\]

Equivalently, a rational threshold `b>0` is certified strictly whenever

\[
 \boxed{d>\frac{b^3W^4}{4}.}
 \tag{SA5}
\]

There is no physical variance value hidden in this test. For a direct
two-case proof put `v_*=bW^2/2`. If `V>v_*`, (SA3) gives `D/V^2>b`.
If `V<=v_*`, the strict anchor condition gives `d/V^2>b`.
At equality `V=v_*`, the strict anchor still gives a strict conclusion.

The bound is the exact minimum obtainable from these two scalar lower
inequalities when `V` is otherwise unrestricted. If a physical interval
for `V` is also supplied, minimize the same maximum on that interval;
its minimizer is the crossing clipped to the interval. The unrestricted
test already suffices for all four certificates in (SA1).

### 2.3 One weighted-square dual instead of a case split

The following identity was contributed during integration of this
batch. Set

\[
 A=D-d,\qquad C=D-\frac{2V^3}{W^2},\qquad
 \Delta=d-\frac{b^3W^4}{4},\qquad v_*=\frac{bW^2}{2}.
\]

Then exactly

\[
 \boxed{
 D-bV^2
 =\frac13A+\frac23C+\frac\Delta3+
 \frac4{3W^2}(V-v_*)^2(V+v_*/2).
 }
 \tag{SA6}
\]

To check the identity, expand
`(V-v_*)^2(V+v_*/2)=V^3-(3v_*/2)V^2+v_*^3/2`.
The cubic and constant terms cancel, leaving `D-bV^2`. Every term on
the right of (SA6) is nonnegative when the two physical lower bounds
hold and `V>=0`. In particular

\[
 \boxed{D-bV^2\ge\Delta/3>0.}
 \tag{SA7}
\]

This is a rational polynomial certificate of moment degree three.
The new checker verifies its coefficients and the four exact positive
margins used in (SA1).

### 2.4 Precisely what the replica version assumes

Let `L` denote the linear replica lift. With three replicas, add the
target-valid rows

\[
 \widehat D\ge d,\qquad
 \widehat D-\frac2{W^2}\mathcal L(V^3)\ge0,\qquad
 \mathcal L\big((V-v_*)^2(V+v_*/2)\big)\ge0,
 \quad \widehat D=3\mathcal L(V^2)-EX^4.
 \tag{SA8}
\]

The first row is the physical PA anchor, the second is the lift of the
adopted regression inequality, and the last is a nonnegative polynomial
of the physical variance. Their coefficients are known. Lifting (SA6)
gives the strict **linear** consequence

\[
 (3-b)\mathcal L(V^2)-EX^4\ge\Delta/3.
 \tag{SA9}
\]

The weighted-square row is an additional product-target-valid row. It
is not asserted to follow from probability positivity of an arbitrary
correlated three-replica law: a polynomial nonnegative in a mean need
not have a nonnegative lift on such a law. The physical independent
target satisfies all three rows, and convex mixtures satisfying the
rows preserve their linear dual consequence. No factorization at the
mixture's own averaged marginal is claimed. Since `EX^4>=0` and
`widehat D>=d>0`, the lifted square denominator is also positive.

## 3. The one new aggregation calculation

### 3.1 Exact original graph

Take

\[
 Q=\{0,1,2,3\}\times\{0,1\}\times\{0,1\},\qquad
 \Lambda=Q\cup\{y:\operatorname{dist}_1(y,Q)=1\}.
 \tag{SA10}
\]

There are 16 source sites, 56 total sites, 28 core edges, and 116
internal nearest-neighbor edges. Every source site has all six original
neighbors represented. The 40 exterior sites form six disjoint faces:
two four-site squares and four eight-site `4 x 2` rectangles. No edge
joins two different exterior faces. Conditional on the 16 source spins,
the six face sums therefore factor. The wired-plus calculation adds
one edge for each missing exterior neighbor, 104 edges in total, to
the usual free ghost; even moments are those of the symmetrized wired
zero-field law, as in PA2--PA4.

For rational `t=a/b`, each edge has the proportional integer weight
`b+a sigma_x sigma_y`. The two distinct face shapes require tables of
sizes `2^4` and `2^8`; each entry is a sum over the corresponding face
spins. The remaining enumeration has `2^16=65536` source records.
All moments and cumulants are rational. This is not an enumeration of
all `2^56` spin configurations.

Split the source into its left and right eight-spin cubes, `X` and `Y`.
Reflection exchanges them. Write

\[
 v=EX^2=EY^2,\quad c=EXY,\quad
 d=-\kappa_4(X),\quad
 e=-\kappa_4(X,X,X,Y)=-\kappa_4(X,Y,Y,Y),\quad
 f=-\kappa_4(X,X,Y,Y).
 \tag{SA11}
\]

For the directly computed raw mixed moments,

\[
 d=3v^2-EX^4,\qquad
 e=3vc-EX^3Y,\qquad
 f=v^2+2c^2-EX^2Y^2.
 \tag{SA12}
\]

The source sums satisfy the exact identities

\[
 V_{X+Y}=2(v+c),\qquad
 D_{X+Y}=2d+8e+6f.
 \tag{SA13}
\]

The checker also accumulates the moments of `X+Y` directly and verifies
these identities and the reflection equalities by integer arithmetic.

### 3.2 Physical anchors and what the initial interval test says

The inherited PA critical bracket is
`101/500<=tanh(beta_c)<1/4`. PA's mixed alternating-Ursell comparison
applies with a different nonnegative source in each slot. Thus free
values at the lower endpoint are physical lower anchors for `d,e,f`,
and symmetrized wired values at the upper endpoint are upper anchors
for `v,c`. No monotonicity of a Binder ratio is assumed.

| Quantity | New finite reference | Decimal display only |
| --- | --- | ---: |
| `v_-` | Free, `t=101/500` | 17.37236421797 |
| `c_-` | Free, `t=101/500` | 4.20168610201 |
| `d_-` | Free, `t=101/500` | 246.17580220091 |
| `e_-` | Free, `t=101/500` | 60.16408170922 |
| `f_-` | Free, `t=101/500` | 24.16758560742 |
| `V_{Q,-}` | Free, `t=101/500` | 43.14810063996 |
| `d_{16}=D_{Q,-}` | Free, `t=101/500` | 1118.66977172007 |
| `v_+` | Symmetrized wired, `t=1/4` | 47.62919800507 |
| `c_+` | Symmetrized wired, `t=1/4` | 44.31092125273 |
| `V_{Q,+}` | Symmetrized wired, `t=1/4` | 183.88023851560 |

**Table SA14.**

The separate PA ratio `d_16/V_{Q,+}^2` is only
`0.03308504929...`. This loose upper variance is why that direct test
does not retain even threshold `1/10`. It is not evidence that the
physical Binder ratio is small.

The variance-elimination test uses the same **new exact defect** and
the adopted regression inequality, without the loose wired denominator.
For `W=16,b=2/5`, it requires

\[
 d_{16}>\frac{(2/5)^3\,16^4}{4}
       =\frac{131072}{125}=1048.576.
 \tag{SA15}
\]

The exact rational margin is positive; its decimal display is
`70.0937717200678...`. Equations (SA6)--(SA7) prove the 16-spin claim
in (SA1). The equivalent two-cell split is `V_Q=256/5`.

For comparison, the same scalar test at threshold `1/2` would require
`d_16>=2048`, which this anchor does not supply. This is a failed
acceptance test, not a counterexample to the actual physical
`B_Q>=1/2` statement. No further collar or temperature scan was made.

## 4. Inherited-data upgrade and a complete finite doubling

### 4.1 Eight spins, without rerunning their partition sum

The saved PA exact anchor is
`d_8=237.841675524895...`. With `W=8`, (SA5) at `b=307/500` requires

\[
 d_8>1024(307/500)^3=237.030957056.
 \tag{SA16}
\]

New arithmetic on the saved fraction gives margin
`0.810718468895...>0`. This proves the first line of (SA1), improving
the earlier weaker finite lower bounds. The old PA checker was not
run. The old pin inequality and old exact defect data are credited;
the new step is their variance-eliminating combination and the
explicit dual (SA6).

### 4.2 Tiling physical anchors uses the same state

For nonnegative sources `X_1,...,X_q` in the same zero-field
ferromagnetic state, every mixed fourth-defect tensor entry is
nonnegative. Multilinearity therefore gives

\[
 D\left(\sum_{j=1}^qX_j\right)
 =\sum_{i,j,k,l=1}^q[-\kappa_4(X_i,X_j,X_k,X_l)]
 \ge\sum_{j=1}^qD(X_j).
 \tag{SA17}
\]

This drops positive mixed terms; it does not make the sources or their
graphs independent. Translation invariance gives the same physical
anchor `d_16` to every translated `4 x 2 x 2` rectangle.

Tile `4 x 4 x 2` by two such rectangles and `4 x 4 x 4` by four.
The physical anchors are respectively `2d_16` and `4d_16`. Their
variance-elimination tests are exactly the same strict inequality
(SA15):

\[
\begin{array}{c|c|c|c}
 N & b & \text{defect anchor} & b^3N^4/4\\ \hline
 16 & 2/5 & d_{16} & 131072/125\\
 32 & 1/5 & 2d_{16} & 262144/125\\
 64 & 1/10 & 4d_{16} & 524288/125.
\end{array}
 \tag{SA18}
\]

The margins are `Delta_16`, `2 Delta_16`, and `4 Delta_16`, all strictly
positive. The root contributor identified this tiling consequence
during batch integration. The new report verifies all three exact
weighted-square duals without recomputing the partition sums.

Together with the eight-spin base, these bounds cover the three
successive rectangular merges in a full microscopic spatial doubling.
They are all statements about original spin sources in the prescribed
state. They are not statements about separately optimized or replaced
block marginals.

### 4.3 Why this positive engine alone cannot close all scales

If one tiles `q` copies of an anchored source of size `N`, the same
argument gives

\[
 \left(\frac{4qd}{(qN)^4}\right)^{1/3}
 =\frac1q\left(\frac{4d}{N^4}\right)^{1/3}.
 \tag{SA19}
\]

Thus dropping all mixed defects loses a factor `q`. Iterating this
tiling bound cannot preserve a positive Binder threshold.

There is also a broader limitation of scalar variance elimination.
For growing equal-spin boxes, critical zero magnetization/ergodicity
gives `V_N/N^2 -> 0`. This is the already adopted critical-state input,
not an assumed critical exponent. For example the mean ergodic theorem
applied to the box magnetization gives this convergence in `L^2` in
the unique zero-field critical state. Jensen gives `D_N<=2V_N^2`.
Consequently every valid lower anchor `d_N<=D_N` satisfies

\[
 \left(\frac{4d_N}{N^4}\right)^{1/3}
 \le2\left(\frac{V_N}{N^2}\right)^{2/3}\longrightarrow0.
 \tag{SA20}
\]

This is an upper bound on what the **two scalar lower inequalities**
can certify, not an upper bound on the physical Binder ratio. Even a
perfect defect anchor, used only through (SA4), would have this
limitation. Additional variance capture or a genuine mixed-defect
propagation inequality is required. The result is consistent with
the fixed-support budget obstruction in
[finite-scale-gates.md](finite-scale-gates.md).

## 5. An exact threshold-preserving aggregation gate

### 5.1 The analytic induction claim stated before computation

Fix `b>0`. For a reflection-exchanged pair of nonnegative sources `X,Y`
in the same physical state, use the notation (SA11) and define its
child slack and connected gain by

\[
 A_b=d-bv^2,
\qquad
 H_b=8e+6f-b(2v^2+8vc+4c^2).
 \tag{SA21}
\]

Equation (SA13) gives the exact identity

\[
 \boxed{
 D_{X+Y}-bV_{X+Y}^2=2A_b+H_b.
 }
 \tag{SA22}
\]

Therefore `A_b>=0` and `H_b>=0` imply `B(X+Y)>=b`, with no multiplicative
kurtosis loss. The term `8e+6f` is the connected mixed-defect gain.
Its required size includes the cost of adding a second variance even
when `c=0`; positivity of `e,f` alone does not pay that cost.

For the actual box source family, at each `R` use successively the
reflection-related halves in

\[
 R\times R\times R
 \ \longrightarrow\ 2R\times R\times R
 \ \longrightarrow\ 2R\times2R\times R
 \ \longrightarrow\ 2R\times2R\times2R.
 \tag{SA23}
\]

Translation invariance makes the child marginals equal, and lattice
reflection exchanges each pair. If the physical inequalities
`H_b>=0` hold for these three actual rectangle types at every dyadic
scale, a base `B>=b` propagates to every dyadic cube. All higher mixed
terms between the eight original children are retained: they appear
inside `e` and `f` at the later mergers. No surrogate coarse pair-Ising
law for the blocks is assumed.

This is a conditional induction theorem. The present work does not
prove its `H_b` premise on growing critical rectangles. The finite
results (SA1) establish one doubling by the different anchor engine;
they do not imply that every `H_b` in (SA23) is positive.

### 5.2 A nonnegative slack multiplier can improve the criterion

For any known `lambda>=0`, define

\[
\begin{aligned}
 K_{b,\lambda}
 &=D_{X+Y}-bV_{X+Y}^2-\lambda(d-bv^2)\\
 &=(2-\lambda)d+8e+6f
   -b\big[(4-\lambda)v^2+8vc+4c^2\big].
\end{aligned}
 \tag{SA24}
\]

A certificate `K_{b,lambda}>=0`, together with the inherited child
condition, preserves the same threshold. `lambda=2` gives `H_b`, while
`lambda=0` gives a direct parent threshold certificate. The multiplier
may be optimized as a dual coefficient, including separately on
different physical moment cells. It is a known coefficient in the
certificate, not an optimized physical correlation or variance.
There is no condition that a product of these multipliers remain
bounded: the preserved set is the cone `D-bV^2>=0`.

All these polynomials have degree two in ordinary moments. In raw
coordinates the connected gate is

\[
 H_b=2(3-b)(v^2+4vc+2c^2)-8EX^3Y-6EX^2Y^2.
 \tag{SA25}
\]

It is therefore a linear objective in a **two-replica** common-law
program. The source-aggregation base engine (SA8) uses three replicas
because its adopted regression cut is cubic. These are distinct
degrees, not conflicting independence assumptions.

The physical cell construction SG8--SG14 in
[replica-scale-gate.md](replica-scale-gate.md) applies directly to
`v^2,vc,c^2` and (SA24). Each branch uses one common probability table
for the two source regions and all required external neighbors.
The child threshold is an induction hypothesis for the physical
target at the exact critical point. It must not be declared a
universal property of arbitrary boundary laws or of every coupling
in an open parameter interval.

### 5.3 What the new monotone anchor intervals do and do not certify

From PA's mixed-source comparison, let `d_-,e_-,f_-` be free lower
anchors and `v_+,c_+` be symmetrized wired upper anchors on a common
finite graph. For `0<=lambda<=2`, all coefficient signs give

\[
\begin{aligned}
 K_{b,\lambda}\ge L_{b,\lambda}
 &:=(2-\lambda)d_-+8e_-+6f_-\\
 &\quad-b\big[(4-\lambda)v_+^2+8v_+c_++4c_+^2\big].
\end{aligned}
 \tag{SA26}
\]

This elementary interval criterion is affine in `lambda`, so its best
value on `[0,2]` is attained at an endpoint. An interior multiplier
alone cannot improve it without joint physical moment information or
cell localization.

For the new first merge, the guaranteed mixed gain is
`8e_-+6f_-=626.318167318...`. At threshold `1/10`, the separate upper
covariance bounds demand `2927.486111134...` in (SA21), so the lower
bound on `H_b` is negative. At `b=1/2` the demand is
`14637.430555670...`. The exact report records both failures and the
optimized endpoint-multiplier bounds. These are failures of the
specified interval tests. They neither invalidate (SA1) nor give a
physical counterexample to a sharper connected-gain inequality.

The next useful LP can therefore retain the conditional child row,
the actual covariance/mixed-moment relations, and the exact physical
anchors rather than independently maximizing every covariance entry.
That is a concrete remaining optimization problem on the original
source pair. No larger solve is claimed in this batch.

## 6. An exact positivity cone for source interpolation

Source interpolation can check more than the endpoint, but changing
the interpolation path cannot repair a negative endpoint slack. The
following gives the complete condition for the reflection-symmetric
two-source path, without a discretized search in its parameter.

For `tau>=0`, use `X_tau=X+tau Y` in the same physical state and put

\[
 a=d-bv^2,\qquad p=e-bvc,\qquad
 q=6f-b(2v^2+4c^2),\qquad c_*=2a+8p+q.
 \tag{SA27}
\]

Multilinearity and reflection give the palindromic quartic

\[
 F_b(\tau):=D(X_\tau)-bV(X_\tau)^2
 =a(1+\tau^4)+4p(\tau+\tau^3)+q\tau^2,
 \quad c_*=F_b(1).
 \tag{SA28}
\]

For `tau>0`, let `u=tau+tau^{-1}-2`, which ranges over all `[0,infinity)`.
Then

\[
 \boxed{F_b(\tau)/\tau^2
       =a u^2+4(a+p)u+c_*.}
 \tag{SA29}
\]

Thus the entire nonnegative source path stays above threshold exactly
when

\[
 a\ge0,\qquad c_*\ge0,\qquad
 \begin{cases}
 \text{no further condition},& a+p\ge0,\\
 a c_*\ge4(a+p)^2,& a+p<0.
 \end{cases}
 \tag{SA30}
\]

When `a=0`, the second case is impossible, as it should be: the
linear coefficient of the quadratic in `u` must then be nonnegative.
For `a>0,a+p<0`, completing the square gives minimum
`c_*-4(a+p)^2/a` at `u=-2(a+p)/a>0`. When `a+p>=0`, the quadratic is
nondecreasing on the half-line and its minimum is `c_*`. This proves
necessity and sufficiency, including the zero and large-`tau` limits.

Equivalently the matrix

\[
 \begin{pmatrix}
 a&2(a+p)\\2(a+p)&c_*
 \end{pmatrix}
 \tag{SA31}
\]

is copositive on nonnegative two-vectors. In dimension two the explicit
conditions (SA30) are the complete cone description. The easy branch
needs only the three affine moment-degree-two acceptance inequalities
`a>=0`, `a+p>=0`, and `c_*>=0`. The negative-off-diagonal branch needs
the displayed quadratic determinant condition on those coefficients.

This cone is a **criterion to be proved** for the physical target.
Adding `c_*>=0` as an unexplained feasible-set restriction and observing
feasibility would not certify the desired gate. A valid LP/SDP dual,
or independently established physical bounds on the coefficients,
must pay its conditions. The discriminant condition can require more
moment degree if expanded into a purely polynomial replica program;
the two-replica statement above concerns the affine coefficient and
endpoint objectives themselves.

The role of (SA30) is to identify precisely when an endpoint certificate
also controls all positive relative weights of the two blocks. It
uses the actual common-law mixed cumulants and no invented block-spin
interaction. It does not assert that this cone holds automatically
for critical Ising source pairs.

## 7. Evidence, attribution, and continuation boundary

The new [script](source-aggregation-gate.py) and
[exact report](source-aggregation-gate.json) record the 56-site geometry,
the two rational-endpoint partition sums, the raw mixed-source
identities, the unsuccessful separate-interval gain tests, and the
four successful variance-elimination duals. The new partition sums
were run once. Subsequent new acceptance arithmetic and coefficient
identities used their saved fractions and the inherited PA fraction;
neither new nor old partition sums were rerun for those additions.

Reproduction, from this directory:

```sh
UV_CACHE_DIR=/tmp/session10-uv-cache uv run --no-project python \
  source-aggregation-gate.py --output source-aggregation-gate.json
```

The script reads `physical-anchor-certificate.json` for the inherited
eight-spin fraction. It does not invoke that older checker. Its `PASS`
label concerns new exact geometry, partition ratios, source identities,
and acceptance/dual arithmetic; it does not certify the adopted
analytic Ising theorems or an all-scale induction.

Sources and scope:

- [physical-defect-anchors.md](physical-defect-anchors.md), PA2--PA6:
  the zero-field symmetrized wired construction, mixed alternating
  Ursell monotonicity, and physical comparison. PA13 supplies the
  inherited exact critical interval. PA18 and its saved fraction supply
  the eight-spin defect anchor. Those results are reused unchanged.
- Session 2
  [conditional-nonlinearity.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-nonlinearity.md),
  and session 3
  [pin-budget.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-budget.md),
  PB24: the existing pinned decomposition and Jensen regression bound.
  The companion [lee-yang-source-gates.md](lee-yang-source-gates.md)
  separates these old inputs from its additional Lee--Yang moment cuts.
- [replica-scale-gate.md](replica-scale-gate.md), SG8--SG14:
  exact disjunctive physical-moment cells and their factorization scope.
  The present invariant-threshold gate replaces a fixed multiplicative
  kurtosis loss by the mixed-gain/slack identities (SA22)--(SA24).
- [replica-bootstrap-lift.md](replica-bootstrap-lift.md): the adopted
  critical uniqueness input and complete mixed-DLR/product-target
  architecture. [finite-scale-gates.md](finite-scale-gates.md) retains
  the critical-tuning and microscopic-budget limits.

The root contributor identified the four-rectangle tiling consequence
and the weighted-square form (SA6) during integration; both are
included with full proofs. No new source/coupling monotonicity lemma
or literature-priority claim is made. The named new unit-1 balance and
triangle manuscripts are not used as hidden proof inputs here.

The strongest completed result is (SA1), including an actual
`2 x 2 x 2` to `4 x 4 x 4` finite doubling. The next unresolved claim
is quantitative connected gain or variance capture for the growing
rectangles of (SA23), at the exact critical state. Fixed-threshold
preservation, fixed pure-power normalization, full-sequence field and
moment convergence, and the original joint conformal-limit statement
remain open.
