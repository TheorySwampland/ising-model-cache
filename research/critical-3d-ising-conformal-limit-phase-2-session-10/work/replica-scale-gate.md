# Affine replica cells for a common-law scale gate

Date: 2026-10-29 (UTC). Session-10 fifth exploration batch, from
`TheorySwampland/ising-model-cache@c2dee357a8aec69ab20467a588e44bd14622b964`.
The complete current `ENTRY.md` was reread. This note adds a finite,
proof-carrying way to use physical moment intervals without fixing the
unknown physical marginal. Only the new checker described below was run.

**Sixth-batch continuation.**
[source-aggregation-gate.md](source-aggregation-gate.md) gives a
two-replica threshold-preserving gate for actual rectangular source
merges, an exact interpolation cone, and new physical 16/32/64-spin
certificates. [lee-yang-source-gates.md](lee-yang-source-gates.md)
provides target-valid Newton rows and a one-copy characteristic-sign
objective. These specialize or complement the cell compiler here;
the earlier 13-cell checker was not rerun. The growing-source
connected surplus or equivalent scale-uniform zero window remains
unproved.

## 1. Result and scope

There are two results.

First, a polynomial of physical moments can be enclosed by **affine rows
on finitely many moment cells**. The cells are combined by an exact
disjunctive probability lift. This provides a finite error bound and a
convergent completion of any specified finite moment-polynomial program,
without increasing its replica degree. Physical variance and cumulant
anchors can be included among the rows. A cell mixture is never identified
with the independent product of its averaged marginal.

Second, this construction gives a small exact certificate in the original
cubic-lattice model. Set

\[
 X_1=\sigma_0+\sigma_{e_1},\qquad
 X_2=\sigma_0+\sigma_{e_1}+\sigma_{e_2},\qquad
 V_i=E X_i^2,\quad M_i=E X_i^4.
 \tag{SG1}
\]

For the zero-field cubic-symmetric free state, throughout
`t=tanh(beta) in [1/5,1/4]`, the new rational certificate proves

\[
 \boxed{\frac65M_1V_2^2-M_2V_1^2\ge1.}
 \tag{SG2}
\]

The computation uses **13 cells**, four subdivisions, depth at most four,
and 26 nonzero dual coefficients. Five cells use a lifted GKS constraint.
No numerical LP solver, fixed physical nearest-neighbor correlation, or
floating-point residual is used. The certificate covers the entire
necessary correlation range `r in [1/5,1]`. It is compatible with adding
the complete mixed-DLR hierarchy, but does not pretend to have solved a
large probability table.

This is a microscopic two-source gate. Its loss factor `6/5` is not an
all-scale induction rule. The useful advance is the covered-cell
certificate mechanism and an original-model execution of it, not a new
critical exponent or a proof of macroscopic non-Gaussianity.

## 2. A scale comparison that needs only three replicas

Let two fixed sources in the same physical state have positive variances,
and write

\[
 q_i=\frac{M_i}{V_i^2},\qquad B_i=3-q_i.
\]

For a known positive number `alpha`, use the polynomial

\[
 J_\alpha=\alpha M_1V_2^2-M_2V_1^2.
 \tag{SG3}
\]

Its degree in **moments** is three. Thus the replica lift of
[replica-bootstrap-lift.md](replica-bootstrap-lift.md) needs three copies,
even though the underlying source-spin observable has total degree eight.
At the independent physical target,

\[
 J_\alpha\ge0
 \iff q_2\le\alpha q_1
 \iff B_2\ge\alpha B_1-3(\alpha-1).
 \tag{SG4}
\]

If a certificate gives `J_alpha>=eta>0` and `V_i<=U_i`, it also gives

\[
 q_2\le\alpha q_1-\frac{\eta}{U_1^2U_2^2}.
 \tag{SG5}
\]

Separate known rescalings `X_i -> c_i X_i`, with `c_i>0`, multiply
`J_alpha` by `c_1^4 c_2^4`. Its sign is invariant. The program can therefore
use convenient finite-free or rational source units; an unknown physical
variance must not be inserted as a coefficient.

The choice (SG3) also avoids an unnecessary fourth replica. A direct
comparison `B_2>=rho B_1` contains
`3(1-rho)V_1^2 V_2^2` after clearing denominators. That term has moment
degree four unless `rho=1`. Keeping the multiplicative comparison of
`q=3-B` retains a cubic polynomial for arbitrary `alpha`.

For successive prescribed sources, gates with factors `alpha_j` imply

\[
 q_n\le q_0\prod_{j<n}\alpha_j,\qquad
 B_n\ge3-(3-B_0)\prod_{j<n}\alpha_j.
 \tag{SG6}
\]

A uniform positive Binder lower bound follows only if every required gate
is proved in the same critical state and the product fits the initial
Binder budget. A single finite gate establishes neither premise. In
particular, repeated use of `alpha=6/5` does not work. The exact critical
restriction and the finite-window obstruction of
[finite-scale-gates.md](finite-scale-gates.md) still apply.

## 3. The affine cell construction

### 3.1 Moment coordinates and the linear replica lift

Fix a finite support, a finite list of one-copy observables
`f_1,...,f_n`, and their moments `m_i=mu(f_i)`. Use one common law for every
source in a gate. Linear source identities and restriction identities
between overlapping blocks are imposed in that law, rather than assigning
each source a different optimized marginal.

For a moment polynomial `P(m)` of degree at most `d`, let `P_hat` be its
linear lift to `d` replicas: put the factors of each monomial in different
copies and average over copy permutations if desired. At the independent
target,

\[
 \widehat P(\mu^{\otimes d})=P(m(\mu)).
 \tag{SG7}
\]

At finite hierarchy level this identity is not assumed for an arbitrary
candidate. The new rows below are additional outer restrictions whose
validity follows at the physical product target.

Suppose independent physical arguments enclose the moment vector in a
known compact rectangle. Subdivide it into finitely many closed cells
`C=[c-h,c+h]`; shared faces cause no problem. Translate `P` exactly:

\[
 P(c+z)=P(c)+\nabla P(c)\cdot z+
 \sum_{2\le|\nu|\le d}p_{\nu,c}z^\nu.
\]

Define its affine part and a rational remainder bound by

\[
 T_C^P(m)=P(c)+\nabla P(c)\cdot(m-c),\qquad
 E_C(P)=\sum_{2\le|\nu|\le d}|p_{\nu,c}|h^\nu.
 \tag{SG8}
\]

Then `|P(m)-T_C^P(m)|<=E_C(P)` on the whole cell. Hence the two affine rows

\[
 \boxed{T_C^P(m)-E_C(P)\le\widehat P
             \le T_C^P(m)+E_C(P)}
 \tag{SG9}
\]

are valid for every independent target whose moment vector lies in `C`.
No unknown product appears in their coefficients. These are plain affine
Taylor envelopes; no priority claim is made for that optimization idea.
Their use here is to repair specified replica-polynomial objectives.

For example, for positive moment coordinates `M,v`, with centers
`c_M,c_v` and half-widths `h_M,h_v`, the cubic monomial `Mv^2` has the
particularly simple remainder bound

\[
 E_C(Mv^2)\le(c_M+h_M)h_v^2+2c_vh_vh_M.
 \tag{SG10}
\]

Indeed its remainder is `c_M z_v^2+2c_v z_M z_v+z_M z_v^2`.
Using (SG8) after exact source identities can be considerably smaller,
because it retains cancellations between polynomial terms. The checker
does this for the two-coordinate polynomial below.

### 3.2 The cells must be combined disjunctively

Let `p_C` be an unnormalized replica probability table on cell `C`, with
mass `lambda_C>=0`. Require

\[
 \sum_C\lambda_C=1,\qquad p_C\ge0,\qquad
 \mathbf1^Tp_C=\lambda_C.
 \tag{SG11}
\]

All chosen probability, symmetry, one-copy restriction, and mixed-DLR rows
are imposed on each table in homogeneous form. If `m_C` denotes the
unnormalized one-copy moment vector, cell bounds and (SG9) become

\[
 (c_i-h_i)\lambda_C\le m_{C,i}\le(c_i+h_i)\lambda_C,
\]

\[
 T_C^P(m_C,\lambda_C)-E_C(P)\lambda_C
 \le\widehat P_C\le
 T_C^P(m_C,\lambda_C)+E_C(P)\lambda_C.
 \tag{SG12}
\]

Here the constant term of the affine function is multiplied by
`lambda_C`. The same is done for physical anchor rows and any other
cell-valid constraint. Known coefficients can be fixed before solving.

The actual independent target belongs to at least one cell. Placing its
entire probability table in that branch proves inclusion. The resulting
LP is the convex hull of the branch outer relaxations. Consequently a
linear objective lower bound holding on every branch holds on the entire
LP. A branch excluded by a nonnegative Farkas certificate has zero mass.

**A cell mixture need not factor at its averaged moments.** Even after
arbitrarily fine subdivision, a mixture of two different product states
can remain feasible when both states satisfy the supplied physical
restrictions. There is generally no estimate
`|P_hat-P(sum_C m_C)| -> 0` for that mixture. None is needed for a uniform
linear lower certificate: its value is the weighted average of the branch
values. This is the distinction needed to avoid the extendible-mixture
obstruction in [replica-extendibility.md](replica-extendibility.md).

### 3.3 Explicit error and completion at fixed replica degree

Consider a finite one-copy moment program with a compact linear feasible
body `K_0`, polynomial constraints `g_j(m)>=0`, and objective `P(m)`.
For the probability version, `K_0` is the image of a compact simplex cut by
the required one-copy linear equations, including complete interior DLR.
Require every product of a law in `K_0` satisfying the `g_j` to pass the
chosen replica base rows. For mixed DLR, positivity, and independently
applied one-copy symmetries this holds directly. Any extra lifted
polynomial cuts are included among the `g_j`.

Let the cell LP impose `g_hat_j>=0`, together with (SG9) for the objective
and each constrained polynomial. For a normalized feasible branch,

\[
 |\widehat P-P(m)|\le2E_C(P),\qquad
 g_j(m)\ge-2E_C(g_j).
 \tag{SG13}
\]

The first inequality follows by comparing both quantities with the same
affine function; the second follows similarly from `g_hat_j>=0`. Thus,
if `epsilon_P` and `epsilon_j` bound the corresponding cell errors, its
global LP optimum satisfies

\[
 \boxed{
 \min_{\substack{m\in K_0\\g_j(m)\ge-2\epsilon_j}}P(m)
       -2\epsilon_P
 \ \le\ \operatorname{LP}_{\rm cells}(P)
 \ \le\ \min_{\substack{m\in K_0\\g_j(m)\ge0}}P(m).
 }
 \tag{SG14}
\]

The upper bound uses an admissible independent product in its cell. The
lower bound is branchwise and survives taking convex combinations.
No projection distance to the exact feasible set is assumed; the
explicit lower comparison is to its displayed relaxed constraints.

When the cell mesh tends to zero, all the errors vanish at least
quadratically on a fixed compact moment rectangle. Compactness then
proves convergence of both sides of (SG14) to the same nonlinear-program
minimum. To see the lower-limit step, take minimizing points in the
relaxed compact bodies, pass to a convergent subsequence, and use
continuity of every `g_j` and `P`. Their limit is feasible for the exact
program. This is a finite-geometry completion theorem, not a rate for
growing critical supports.

Only the largest **moment degree** among the objective and constrained
polynomials determines the number of replicas. The cell count can still
grow rapidly with the number of moment coordinates, and a full
probability table can still be exponentially large in spatial support.
There is no polynomial-time or spatial-mixing claim. Symmetries, exact
source identities, and narrow physical intervals are the practical way
to reduce the cell dimension.

## 4. Where genuinely physical information enters

Universal lifted GKS, GHS, EM, or field-removal inequalities preserve many
mixtures of different admissible boundary laws. The preceding cell
machinery does not distinguish the physical state merely by refining its
mesh. It must use physical restrictions when physical selection matters.

The new companion [physical-defect-anchors.md](physical-defect-anchors.md)
supplies such inputs from actual finite free and symmetrized wired
references. In the notation needed here, independently certified numbers
can give, for each nonnegative source,

\[
 0<L_i\le V_i^{\rm phys}\le U_i,\qquad
 A_i\le D_i^{\rm phys}:=3(V_i^{\rm phys})^2-M_i^{\rm phys}\le B_i.
 \tag{SG15}
\]

The companion derives the anchors using known alternating Ursell
monotonicity and specifies continuous coupling and source-weight
intervals. Those facts are inputs here, not new monotonicity claims.
The source transport interface in
[free-volume-source-coupling.md](free-volume-source-coupling.md) can also
supply common-source moment error intervals from a physical variance gap.
The earlier [replica-factorization.md](replica-factorization.md),
QF10a--QF10f, supplies another variance-interval interface.

Write `d_i=widehat(V_i^2)`. Add the target-valid **affine** rows

\[
 L_i\le V_i\le U_i,\qquad
 A_i\le3d_i-M_i\le B_i,
 \tag{SG16}
\]

and affine square envelopes for `d_i` on the selected cell. Finite-free
fourth-moment monotonicity and Jensen's inequality can give useful
one-copy ranges; for example the anchors alone imply

\[
 \max\{L_i^2,\ 3L_i^2-B_i\}\le M_i\le3U_i^2-A_i.
 \tag{SG17}
\]

If a reference fourth-moment lower bound is also available, take the
maximum with that bound on the left. All interval uncertainty, including
coupling uncertainty, belongs in the constants. These are restrictions
on the target, not assertions that each arbitrary boundary-conditioned
law satisfies them.

Keep `M_i` as a moment coordinate. Eliminating it algebraically in favor
of `D_i=3V_i^2-M_i` can turn the cubic gate (SG3) into a quartic expression.
The affine anchor rows (SG16) and the quadratic square envelopes retain a
three-replica formulation instead. This is one reason the common-law
cubic gate is useful alongside the new defect anchors.

For more than two sources, use a common moment vector containing the
required second, fourth, and mixed moments. Apply the same construction
to each requested polynomial relation, with exact linear identities for
source sums and block restrictions. It certifies a specified finite
family of multivariate inequalities; it does not automatically certify
all directions in a continuous source cone.

At fixed coupling the rows above are ordinary rational LP rows when the
input data are rational. For coupling-dependent Gibbs coefficients, a
uniform certificate must verify its dual identities and signs throughout
each coupling cell, for example after clearing known positive
denominators. Checking only interval endpoints is not a Binder argument.
The concrete example below avoids this issue: its only coupling input is
the uniform necessary bound `r>=t>=1/5`, so all certificate coefficients
are fixed rational numbers throughout the stated interval.

## 5. An actual lattice execution with an unknown physical correlation

### 5.1 Exact reduction to two moment coordinates

For (SG1), cubic symmetry gives

\[
 r=E\sigma_0\sigma_{e_1}=E\sigma_0\sigma_{e_2},\qquad
 s=E\sigma_{e_1}\sigma_{e_2}.
\]

The source identities are

\[
 V_1=2+2r,\quad M_1=8+8r,\qquad
 V_2=3+4r+2s,\quad M_2=21+40r+20s.
 \tag{SG18}
\]

For a pointwise formulation, take
`A=(sigma_0 sigma_e1+sigma_0 sigma_e2)/2` and
`S=sigma_e1 sigma_e2`. The symmetrized pair observables are `2+2A` and
`8+8A`; the triple source observables are `3+4A+2S` and `21+40A+20S`.
Their expectations give (SG18). The exact checker verifies these
identities on all eight three-spin configurations. This symmetrization
also gives a consistent replica lift without silently replacing an
observable inside an unsymmetrized mixed product.

The necessary physical domain follows from standard GKS inequalities:

\[
 \frac15\le t\le r\le1,\qquad r^2\le s\le1.
 \tag{SG19}
\]

For `r>=t`, delete every interaction except the edge `{0,e1}`; its
two-point function is exactly `t`, and GKS makes the correlation
nondecreasing when the deleted ferromagnetic interactions are restored.
For `s>=r^2`, apply GKS2 to the two spin monomials
`sigma_0 sigma_e1` and `sigma_0 sigma_e2`; their product is
`sigma_e1 sigma_e2`. These arguments pass to the infinite-volume free
state. No actual value of `r` is assumed. The computation in fact uses
only `t>=1/5`, so the stated upper endpoint is not essential to it.

Using (SG18), the polynomial in (SG2) is

\[
\begin{aligned}
 J(r,s)={}&\frac{12}{5}-\frac{56}{5}r-20r^2-\frac{32}{5}r^3
 +\frac{176}{5}s+\frac{544}{5}rs+\frac{368}{5}r^2s\\
 &+\frac{192}{5}s^2+\frac{192}{5}rs^2.
\end{aligned}
 \tag{SG20}
\]

The rectangle is `[1/5,1] x [1/25,1]`. The nonlinear condition
`s>=r^2` matters: at the rectangle corner `r=1,s=1/25`, the polynomial is
negative. Separate range bounds would therefore be insufficient.

### 5.2 Four variables per normalized branch

Use the branch moment coordinates
`r,s,R=widehat(r^2),z=widehat J`. For cell
`[l_r,u_r] x [l_s,u_s]`, set `c_r=(l_r+u_r)/2` and impose

\[
 l_r\le r\le u_r,\qquad l_s\le s\le u_s,
\]

\[
 s-R\ge0,\qquad R-2c_r r+c_r^2\ge0,
 \qquad z-T_C^J(r,s)+E_C(J)\ge0.
 \tag{SG21}
\]

The first nonlinear-information row is the lifted GKS inequality. The
second is a target-valid tangent to `r^2`, since
`r^2-2c_r r+c_r^2=(r-c_r)^2>=0`. The third is the affine lower envelope
(SG9). Only the lower halves of the square and objective envelopes are
needed for this one-sided certificate. The full two-sided construction
remains available for the completion theorem.

Eliminating `R` from these two rows gives
`s-2c_r r+c_r^2>=0`. Thus the projected branch LP is a two-dimensional
affine minimization. The checker finds its vertices and a two-row
nonnegative dual using exact fractions. This small projection is an
outer relaxation: adding a genuine replica probability table, supported
symmetries, and all complete mixed-DLR equations can only strengthen its
lower bound. It is not necessary to claim that every projected point is
a realizable Gibbs law.

Every source site must have all six actual neighbors represented if its
DLR equation is added. The microscopic certificate uses only the
necessary source identities and GKS/domain bounds; it does not replace
the missing neighbor equations by a central-only star equation.

### 5.3 What each saved dual certifies

List five affine rows on a cell:

\[
\begin{array}{lll}
 g_1=r-l_r,&g_2=u_r-r,&g_3=s-l_s,\\
 g_4=u_s-s,&g_5=s-2c_r r+c_r^2.&
\end{array}
\]

For every final cell the saved nonnegative coefficients `lambda_j`
satisfy the exact polynomial identity

\[
 T_C^J-E_C(J)-L_C=\sum_{j=1}^5\lambda_j g_j,
 \qquad L_C\ge1.
 \tag{SG22}
\]

Since `g_5=(s-R)+(R-2c_r r+c_r^2)`, adding the last row of (SG21) gives

\[
 z-L_C=(z-T_C^J+E_C(J))+
 \sum_{j=1}^4\lambda_j g_j+
 \lambda_5\big[(s-R)+(R-2c_r r+c_r^2)\big].
 \tag{SG23}
\]

This is a nonnegative LP dual certificate, not a sampled check of the
nonlinear polynomial. Homogenizing it by the branch mass and summing
over the covered cells proves the global lower bound.

The subdivision tree always splits a rectangle at both rational
midpoints and keeps all four children. Its leaves therefore cover the
entire original rectangle exactly. The saved report is:

| Quantity | Exact output |
| --- | --- |
| Certified leaves | 13 |
| Subdivision nodes | 4 |
| Maximum depth | 4 |
| Nonzero dual coefficients | 26 |
| Leaves using lifted GKS | 5 |
| Smallest leaf lower bound | `1311773/900000 > 1` |
| Uniform reported gate | `(6/5) M1 V2^2 - M2 V1^2 >= 1` |

No excluded leaves were needed in this run. The checker also implements
an exact Farkas exclusion for an empty tangent-clipped cell, so future
input rectangles need not retain impossible branches. It does not invoke
that capability as an unverified claim about the present output.

## 6. What this completes and what is still missing

The new construction completes a specific finite bridge: known physical
moment intervals and finite polynomial inequalities can feed a linear
replica program with explicit, reducible dependence errors. It avoids
both an assumed physical marginal and a large exchangeability extension.
The actual lattice calculation establishes a nontrivial two-source
relation uniformly over the unknown physical correlation, with a compact
rational proof object.

For a macroscopic step, the remaining work is to choose the actual
scale-indexed sources, obtain sufficiently informative physical anchors
and mixed-source rows, and certify a loss budget compatible with (SG6).
The companion physical defect anchors give a new source of such
restrictions; they do not themselves prove the scale gate. Cell
refinement removes an artificial finite-replica relaxation error. It
cannot create a missing physical cross-scale inequality, improve a loose
physical moment enclosure by itself, or establish the conformal-limit
quantifiers.

## Sources and reproducible output

- [replica-bootstrap-lift.md](replica-bootstrap-lift.md): the finite
  probability-positive mixed-DLR architecture and polynomial replica
  lift used in (SG7).
- [replica-factorization.md](replica-factorization.md), QF10a--QF10f:
  physical variance anchors and the earlier single-square affine repair.
- [replica-extendibility.md](replica-extendibility.md): exact
  correlated-boundary mixtures and the distinction between affine
  product-state lifts and nonlinear inequalities of a mixture's own
  marginal.
- [physical-defect-anchors.md](physical-defect-anchors.md): companion
  physical cumulant anchors from known alternating Ursell monotonicity,
  including its parameter scope. That theorem is not reproved here.
- [free-volume-source-coupling.md](free-volume-source-coupling.md):
  companion physical variance-gap transport for common source families.
- The GKS/domain monotonicity uses and all new source identities,
  envelope estimates, disjunction arguments, and dual identities are
  given explicitly above. The method is a specialized application of
  elementary affine envelopes and disjunctive linear programming, not a
  claim to have originated those optimization methods.

New files:
[replica-scale-gate.py](replica-scale-gate.py) and
[replica-scale-gate.json](replica-scale-gate.json).
The first execution built the certificate and replayed every exact
identity once; its report was `PASS`. It did not rerun older checkers.
The saved JSON contains the full covering tree, rational affine
envelopes, and nonnegative duals. A later verifier can replay it without
performing cell search:

```sh
UV_CACHE_DIR=/tmp/session10-uv-cache uv run --no-project python \
  replica-scale-gate.py --verify replica-scale-gate.json
```

This exact arithmetic certificate establishes (SG2) from the displayed
standard Ising constraints. It does not compute any growing critical
collar, certify the missing macroscopic scale gate, or solve the original
joint conformal-limit problem.

## Publication-source scope at the subsequent shared snapshot

A bounded publication sync read the latest unit-1 and unit-2 status
sections and the directly relevant theorem and scope statements at
`2b4400ed76ca5dc281ce0b6d05c7d4be92691549`. This is an adoption/scope
record, not a new proof review or computation. The certificate and its
checker above are unchanged.

**Unit 1 supplies stronger structural comparisons, with the critical
source budget still explicit.**
[overlap-block-18.md](https://github.com/TheorySwampland/ising-model-cache/blob/2b4400ed76ca5dc281ce0b6d05c7d4be92691549/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-block-18.md),
BT5--BT9/BT24--BT25, proves depth-independent full-overlap response
comparison on a forest of two-terminal blocks, with the source on its
backbone. The distributed rooted-source extension in
[overlap-decoration-18.md](https://github.com/TheorySwampland/ising-model-cache/blob/2b4400ed76ca5dc281ce0b6d05c7d4be92691549/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-decoration-18.md),
BD3--BD4, retains source-free transmission interiors and separately
certified rooted attachments. Both explicitly exclude the general
multi-attachment critical cubic geometry. The shared-output result in
[retained-response-18.md](https://github.com/TheorySwampland/ising-model-cache/blob/2b4400ed76ca5dc281ce0b6d05c7d4be92691549/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-18.md)
allows two interacting observations per articulation branch, with its
two stated correlation caps. Separating observations in the cubic
lattice does not create that articulation factorization. These results
therefore cannot be substituted for an original-lattice all-scale gate
in (SG6).

The graph-general new interface is
[overlap-source-18.md](https://github.com/TheorySwampland/ising-model-cache/blob/2b4400ed76ca5dc281ce0b6d05c7d4be92691549/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-source-18.md),
LI2/LI8:
`N <= d^T K d/4`, with `K_ij=G_ij^2` and `d_i` the maximal actual
overlap-coordinate source-variance insertion cost. Its domain variances
use the doubled-coupling free graphs. The needed uniform condition is
still `d^T K d <= 4 L F`, where `F=(3V^2-M4)/2`; neither that condition
nor an original critical source-signal floor is supplied. The convenient
doubled-correlation operator corollary explicitly excludes an
uncontrolled growing collective mode. LI19--LI21 retains the actual
connected-current gain in an exact edge-insertion differential
criterion, but its integrated budgets are also left unpaid. These are
potential finite inputs after their budgets are established; they do
not currently enclose the physical variance-capture error or prove a
summable family of `J_alpha` bounds.

**Unit 2 supplies local representation and reconstruction errors while
retaining the strong critical law.**
[balaban-logarithmic-window.md](https://github.com/TheorySwampland/ising-model-cache/blob/2b4400ed76ca5dc281ce0b6d05c7d4be92691549/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-logarithmic-window.md),
BLW24--BLW26, controls a whole-window finite-range retained-action
approximation with vanishing error and physical range. Its original
strong interior marginal `nu_int` and common retained factor remain
exact. The uncut locality theorem in
[balaban-positive-locality.md](https://github.com/TheorySwampland/ising-model-cache/blob/2b4400ed76ca5dc281ce0b6d05c7d4be92691549/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-positive-locality.md)
has the explicit positive-amplitude restriction of order `n^-3`; its
hidden-kernel uniqueness is not a contraction of the strong retained
critical law. The local cutoff result in
[balaban-uncut-activity.md](https://github.com/TheorySwampland/ising-model-cache/blob/2b4400ed76ca5dc281ce0b6d05c7d4be92691549/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-uncut-activity.md)
also distinguishes replacing a conditional insertion law under one
common retained marginal from separately renormalizing that marginal.

The particularly relevant consistency warning is
[balaban-stopping-moment.md](https://github.com/TheorySwampland/ising-model-cache/blob/2b4400ed76ca5dc281ce0b6d05c7d4be92691549/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-stopping-moment.md),
BSM35--BSM41. Its finite local-reference resampling preserves the actual
exterior marginal and has a paid symmetric-entropy error. Different
window replacements are not asserted to be marginals of one new global
reference law, and repeated resampling under a changed exterior is not
controlled by the one-step estimate. It therefore supplies no missing
iteration premise for (SG6) or for block extension/restriction closure.

The latest statuses explicitly retain these boundaries. None of the
newly synchronized statements establishes the original critical
growing-source variance capture, a physical scale-uniform positive
defect fraction, or the loss budget required in (SG6). The preceding
finite certificate and its all-scale open condition are unchanged.
