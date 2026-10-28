# Joint exceptional-response bounds through a nested conditional flow

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
c394e0d3b62d4cf01af7377e8dff2867598377a1. The complete unit ENTRY.md
was reread. This note supplies a probabilistic large-response estimate
for the Bałaban route, including hard block-magnetization records.
It is a forward author derivation, not an independent review.

## 1. What is controlled

For a fixed spatial family of local source charts, large conditional
response can be confined to rare connected regions. The probability
of a prescribed collection of bad charts decreases exponentially
in its cardinality. The estimate holds for the actual jointly
correlated retained record, without independent-record assumptions.
It also controls occurrence at **any common level** of an arbitrarily
long nested conditional flow, without a factor equal to the number
of levels.

The chart directions are linear spin observables represented by
finite-energy edge flows. Their normalized flow Gram matrix has a
bounded trace. This includes the weighted dyadic boundary-detail
chart of [balaban-boundary-mode.md](balaban-boundary-mode.md).
A fixed coloring makes charts in different outer cubes have disjoint
edge-flow supports.

The result applies to arbitrary conditioning sigma-algebras, including
hard constraints on block magnetizations. It therefore does not
require the posterior itself to remain a ferromagnetic pair model.
It is valid under every fixed source tilt with the stated Laplace
budget, including bounded pressure-normalized smooth sources.

The badness observable may be either a conditional covariance
trace or the stronger raw conditional quadratic score. For the
ordinary global separator-spin record, the boundary chart and its
raw-score label are local functions of adjacent separator spins.
Combining that score with the boundary-mode construction gives a
finite-dimensional nonlinear source-response record on good cubes.
For general hard records locality is not supplied. The theorem
does not estimate a complete nonlinear zero-source polymer activity.

## 2. Original-state Gaussian domination and a source tilt

Let mu be precisely the prescribed zero-field critical free state.
For a finitely supported real oriented edge flow F, set
\[
 Y_F=\sum_eF_e(\sigma_{\mathrm{tail}(e)}
                    -\sigma_{\mathrm{head}(e)}).
\]
The already used original-state Gaussian domination is
\[
 E_\mu e^{Y_F}\le
 \exp\left\{\frac1{2\beta_c}\|F\|_{\ell^2(E)}^2\right\}.
 \tag{BE1}
\]
Its source is Fröhlich--Simon--Spencer, Theorem 2.1, in the
unordered-bond normalization, as recorded in
[conditional-fluctuation.md](conditional-fluctuation.md), CF13.
The periodic-to-critical-free passage there uses critical uniqueness.
This theorem is adopted at its original-state scope; it is not
asserted for a hard constrained posterior.

For a finite family F_1,...,F_d, let Y=(Y_(F_i)) and
\[
 K_{ij}=\beta_c^{-1}\langle F_i,F_j\rangle.
\]
Linearity in (BE1) gives
\[
 E_\mu e^{t\cdot Y}\le e^{t^TKt/2},\qquad t\in\mathbb R^d.
 \tag{BE2}
\]
The sources can have either sign and need not be independent.

Let X be any fixed real random variable with 0<E e^X<infinity and
E e^(2X)<infinity. Define the actual tilted law
\[
 d\mu_X=\frac{e^X}{E_\mu e^X}d\mu,\qquad
 A_X=\frac{(E_\mu e^{2X})^{1/2}}{E_\mu e^X}\ge1.
 \tag{BE3}
\]
Cauchy--Schwarz and (BE2) imply
\[
 E_{\mu_X}e^{t\cdot Y}
 \le A_X e^{t^TKt}.
 \tag{BE4}
\]
The factor A_X permits a nonzero mean under the tilted law. No
signed-field covariance comparison is used.

For example, if X=X_a(f) is a pressure-normalized source with f in
a fixed bounded smooth source class, [source-growth.md](source-growth.md)
bounds E exp(2X) uniformly in a, whereas spin-flip Jensen gives
E exp(X)>=1. Hence A_X<=A_* uniformly in the mesh and source class.
The same conclusion is immediate for finite-energy edge-source
backgrounds from (BE1).

## 3. A trace-class chart and its quadratic exponential budget

Label a finite family of spatial charts by Q. Chart Q consists of
linear observables Y_(Q,alpha) with flows F_(Q,alpha), and a
deterministic scale tau_Q>0 such that
\[
 \beta_c^{-1}\sum_\alpha\|F_{Q,\alpha}\|_2^2\le\tau_Q.
 \tag{BE5}
\]
A finite chart suffices throughout. Countably many directions with
finite sum in (BE5) follow by increasing finite truncation.

First suppose that the flows belonging to different charts have
disjoint edge supports. Within one chart the flows need not be
orthogonal. Define
\[
 T_Q=\tau_Q^{-1}\sum_\alpha Y_{Q,\alpha}^2,\qquad
 T_I=\sum_{Q\in I}T_Q.
 \tag{BE6}
\]
The Gram matrix of the normalized flows F_(Q,alpha)/sqrt(tau_Q)
is block diagonal in Q. Each block is PSD with trace at most one,
so every eigenvalue lies in [0,1].

For an independent standard Gaussian vector g, apply (BE4) to
t=sqrt(2lambda)g and integrate. For 0<=lambda<1/4,
\[
 E_{\mu_X}e^{\lambda T_I}
 \le A_X\det(I-4\lambda K_I)^{-1/2}
 \le A_X(1-4\lambda)^{-|I|/2}.
 \tag{BE7}
\]
Indeed for eigenvalues kappa_l of one normalized block,
sum_l kappa_l<=1 and
\[
 -\log(1-4\lambda\kappa_l)
 \le-\kappa_l\log(1-4\lambda).
\]
This proves the last inequality even when the chart has many
directions. The count is the number of spatial charts, not the
total dimension of their source spaces.

For X=0, (BE2) improves 4lambda to 2lambda in (BE7).
The common version (BE7) is convenient for actual source-tilted
conditional laws.

## 4. An arbitrary retained record

Let R be any sigma-algebra on the original spin space. All
conditional quantities in this section are under mu_X. Put
\[
 V_Q(R)=\tau_Q^{-1}
       \sum_\alpha\operatorname{Var}_{\mu_X}(Y_{Q,\alpha}\mid R).
 \tag{BE8}
\]
By nonnegativity of the squared conditional mean,
\[
 \sum_{Q\in I}V_Q(R)
 \le E_{\mu_X}[T_I\mid R].
 \tag{BE9}
\]
Every subsequent estimate also holds with V_Q replaced by the
stronger normalized raw score
\[
 \widetilde V_Q(R)=E_{\mu_X}[T_Q\mid R].
 \tag{BE9a}
\]
For this choice (BE9) is an equality. Below either choice may
be used consistently. The raw version controls conditional
means as well as conditional covariance and will be used for
the local nonlinear response record in Section 8.
Convexity and conditional Jensen, followed by (BE7), prove
\[
 \boxed{
 E_{\mu_X}\exp\left\{\lambda\sum_{Q\in I}V_Q(R)\right\}
 \le A_X(1-4\lambda)^{-|I|/2}.
 }
 \tag{BE10}
\]
No spatial independence, pair representation, or FKG property
of the conditional record is needed. In particular R can contain
all block magnetizations, all separators, additional moments,
or any deterministic measurable coarsening of those records.

Call Q bad if V_Q(R)>K, where K is a freely chosen deterministic
threshold. At lambda=1/8, Markov's inequality yields
\[
 \boxed{
 \Pr_{\mu_X}\{V_Q(R)>K\text{ for every }Q\in I\}
 \le A_Xp_K^{|I|},\qquad
 p_K=\sqrt2\,e^{-K/8}.
 }
 \tag{BE11}
\]
For the original zero-source law one can replace K/8 by K/4.

The possibility of taking K sufficiently large is essential.
This is stronger than a uniform first moment for each chart,
which would not pay the number of possible connected exceptional
regions.

## 5. Uniform control over the whole nested schedule

Take any finite decreasing family of retained sigma-algebras
\[
 R_0\supseteq R_1\supseteq\cdots\supseteq R_J.
 \tag{BE12}
\]
For a fixed I, define
\[
 M_j=E_{\mu_X}[e^{\lambda T_I}\mid R_j].
\]
Read in the reverse order j=J,J-1,...,0, this is a nonnegative
martingale. From (BE9) and conditional Jensen,
\[
 \exp\left\{\lambda\sum_{Q\in I}V_Q(R_j)\right\}\le M_j.
\]
The elementary maximal inequality for a nonnegative martingale
then gives
\[
 \begin{aligned}
 &\Pr_{\mu_X}\left\{\text{for some }j,\ 
               V_Q(R_j)>K\ \text{for all }Q\in I\right\}\\
 &\hspace{1cm}\le
 e^{-\lambda K|I|}E_{\mu_X}e^{\lambda T_I}.
 \end{aligned}
\]
Using lambda=1/8 proves
\[
 \boxed{
 \Pr_{\mu_X}\{\exists j:\ I\text{ is all bad at level }j\}
 \le A_Xp_K^{|I|}.
 }
 \tag{BE13}
\]
The maximal inequality follows directly by stopping at the first
threshold crossing and taking expectation of the stopped
nonnegative martingale; no independence is used.

The same bound holds for a countably infinite nested schedule by
increasing finite truncation. There is no depth factor. The event
requires a common level j for all charts in I. It does not imply
the same bound when every chart may choose an unrelated level
and these events are then intersected.

One can also keep the scores defined under the fixed zero-source
law while estimating their events under a different source tilt.
At zero source, (BE7) has 2lambda in place of 4lambda; use
lambda=1/4 to obtain p_K^(0)=sqrt(2) exp(-K/4).
For any such event E, Cauchy--Schwarz gives
\[
 \Pr_{\mu_X}(E)\le A_X\Pr_\mu(E)^{1/2}.
 \tag{BE13a}
\]
Hence the same displayed bounds (BE11), (BE13), and (BE14) with
p_K=sqrt(2) exp(-K/8) also cover the zero-source-defined scores
under every fixed tilt mu_X. The square root actually gives the
slightly smaller factor 2^(1/4) exp(-K/8). Thus a local response
record may be chosen once from the original law; it need not
change with the ambient source whose exceptional probability is
being estimated.

## 6. Overlapping charts and connected exceptional regions

Suppose now that the chart labels admit a fixed coloring with c_0
colors, and that flow supports of distinct charts of the same
color are disjoint. Given I, choose deterministically its largest
color class I_*. Then |I_*|>=|I|/c_0. For p_K<1, (BE13) gives
\[
 \boxed{
 \Pr_{\mu_X}\{\exists j:\ I\text{ is all bad at level }j\}
 \le A_Xp_K^{|I|/c_0}.
 }
 \tag{BE14}
\]
The coloring introduces a fixed exponent loss, not a volume or
number-of-levels loss.

Let chart labels form a fixed adjacency graph of maximum degree
D_0>=2, and fix one label Q_0. A connected set of n vertices
containing Q_0 admits a depth-first traversal of a spanning tree
using 2(n-1) steps. Choosing the spanning tree and traversal by
a fixed rule makes its visited set determine the original set.
Thus there are at most D_0^(2(n-1)) such sets.

At level j let C_j(Q_0) be the bad connected component containing
Q_0, with the empty-set convention if Q_0 is good. If its size is
at least n, it contains a connected bad set of exactly n vertices
through Q_0. Union bounding (BE14) over such sets gives
\[
 \boxed{
 \Pr_{\mu_X}\left\{\sup_j|C_j(Q_0)|\ge n\right\}
 \le A_Xe^{-\kappa n},\qquad
 \kappa=\frac{K}{8c_0}
         -\frac{\log2}{2c_0}-2\log D_0,
 }
 \tag{BE15}
\]
whenever kappa>0; discarding the harmless factor D_0^(-2)
only weakens the bound.

Every fixed threshold
\[
 K>16c_0\log D_0+4\log2
 \tag{BE16}
\]
therefore gives a summable bad-region budget. The root component
has an exponential size tail uniformly over the entire nested
schedule. Its maximal diameter is bounded by its size and has
the same tail. For a finite collection of V possible root labels,
a further union bound makes the maximal bad-region size
O(log V) with the corresponding explicit probability estimate.
All constants are uniform in a family of actual source tilts
with A_X<=A_*.

This is a probability estimate for exceptional response regions
under the actual measure. It is not yet a factorized polymer
representation of their Boltzmann weights. Local measurability
requires additional structure of the particular retained record.

## 7. Application to a deterministic boundary source chart

Use the dyadic boundary construction in
[balaban-boundary-mode.md](balaban-boundary-mode.md).
For an outer cube of side n=2^L, on each of its six faces choose
nested spaces V_j of lattice restrictions of piecewise polynomials
of total degree at most p on dyadic patches. Let q_(j,k) be a
deterministic orthonormal basis of the detail space
V_(j+1) orthogonal to V_j, with each basis element supported on
one parent patch. Every such element has zero sum on that patch.
Writing r_p=(p+1)(p+2)/2, the number of details at level j on
all six faces is at most 18r_p4^j.

For the actual boundary insertion vector
B_u=beta_c sigma_(adjacent interior site), set
\[
 Z_{j,k}=n^{-1/2}\,q_{j,k}\cdot B,\qquad
 Y_{j,k}=2^{-sj}Z_{j,k},\qquad s>\tfrac12.
 \tag{BE17}
\]
The explicit outward-prism flow in the boundary-mode note gives
a Gaussian-domination energy at most
(5beta_c/4)2^(-j) for Z_(j,k). Its support stays within the cube
enlarged by n in each direction. Consequently the tail j>=J has
total flow trace bounded by
\[
 \begin{aligned}
 \tau_J
 &=\frac{18r_p(5\beta_c/4)}
              {1-2^{1-2s}}\,
                  2^{-(2s-1)J},\\
 \beta_c^{-1}\sum_{j\ge J,k}\|F_{Y_{j,k}}\|_2^2
 &\le\tau_J .
 \end{aligned}
 \tag{BE18}
\]
The sum stops at the finite lattice resolution; the displayed
infinite geometric sum is only an upper bound. No orthogonality
of the edge flows between different detail levels is needed,
because (BE7) uses their Gram trace.

For a family of disjoint outer cubes on one cubic coarse lattice,
coloring their labels by the three coordinates modulo four gives
c_0=64 colors. Cubes of one color have disjoint enlarged flow
supports. The adjacency graph can be the ordinary coarse cubic
graph, with D_0=6. Equations (BE14)--(BE16) now apply uniformly in
n and J.

On a good cube at a fixed retained record,
\[
 \sum_{j\ge J,k}2^{-2sj}
       \operatorname{Var}_{\mu_X}(Z_{j,k}\mid R)
 \le K\tau_J.
 \tag{BE19}
\]
For every detail coefficient vector a with
sum_(j,k) 2^(2sj)|a_(j,k)|^2<=R_*^2, conditional covariance is PSD,
so its operator norm is at most its trace. Therefore
\[
 \boxed{
 \operatorname{Var}_{\mu_X}
       \left(\sum_{j\ge J,k}a_{j,k}Z_{j,k}\mid R\right)
 \le K R_*^2\tau_J
 \le C_{p,s,K}R_*^2\,2^{-(2s-1)J}.
 }
 \tag{BE20}
\]
Thus the same fixed low-detail chart controls the entire specified
tail source ball on every good cube. The bad cubes have the
joint and connected-region estimates above. The norm is the
defined dyadic source norm; it is not identified with an ordinary
Sobolev norm for a discontinuous Haar basis. Sufficient polynomial
degree places fixed smooth profiles in this class as explained
in the boundary-mode note.

For the stronger raw-score choice, good cubes also satisfy
\[
 E_{\mu_X}\!\left[
       \sum_{j\ge J,k}2^{-2sj}Z_{j,k}^2\mid R\right]\le K\tau_J,
 \qquad
 \left|\sum_{j\ge J,k}a_{j,k}
                  E_{\mu_X}[Z_{j,k}\mid R]\right|
       \le R_*\sqrt{K\tau_J}.
 \tag{BE21}
\]
The second bound is conditional Jensen and Cauchy--Schwarz.
It is the mean estimate needed by the nonlinear source chart,
which a covariance score alone would not supply.

The finitely many coarsest modes with nonzero face charge remain
retained. They are not covered by a compact mean-zero prism flow,
and no mass or smallness is assigned to them.

## 8. A local nonlinear response record with paid exceptional regions

Take R to be the actual global separator-spin record, and choose
the raw score in (BE9a). Its zero-source form is exactly the
quadratic score BM40 in
[balaban-boundary-mode.md](balaban-boundary-mode.md), divided by
tau_J. For a given interior cube, the nearest-neighbor DLR
factorization makes this score and all its conditional moments
depend only on that cube's adjacent separator spins. Thus this
particular bad-cube label is local.

The arbitrary-field boundary Schur bound BM37--BM38 controls
the centered conditional log-MGF uniformly over all records.
On a raw-score good cube, retain the finite low-mode conditional
mean vector exactly and a finite quantized label for its centered
conditional moments. On a bad cube retain the original adjacent
separator record. Equations BM41--BM47 give the all-record
source-function error
\[
 \eta_{\rm src}
 =R_*\sqrt{K\tau_J}+C R_*^2 2^{-sJ}+\eta,
 \tag{BE22}
\]
where eta is the chosen finite-moment approximation error.
There are at most 6r_p4^J continuous relevant mean coordinates.
The centered-shape alphabet has finite size independent of the
interior side n. No artificial smallness is imposed on the
coarse means.

The entire prescribed source ball is controlled on every good
record, and the bad branch has zero approximation error because
it keeps the exact source function. The actual retained-source
laws therefore have symmetric relative entropy at most
eta_src^2 and TV at most eta_src/2, as in BM49. A common
integrable weight measurable with respect to the response record
preserves these estimates. For multiple cube sources the local
log errors must be allocated summably; no growing-volume
error-free statement is inferred.

Meanwhile (BE14)--(BE16) pay the joint and connected-region
cost of the bad cubes under the actual record law, including
fixed bounded source tilts by (BE13a). Thus the finite source
chart, the local bad label, and its exponential spatial cost
are now available together for this geometry. The probability
bound does not require factorization of the coarse spin law.

What remains is the complete zero-source weight of the new
response record and its interactions. The finite alphabet
describes source dependence; it does not determine that weight.
The exact source-dependent hidden kernel in BM49 is also still
part of its full-spin reconstruction.

## 9. Relation to scalar compression and the next missing estimate

The nonlinear scalar-compression construction in
[balaban-nonlinear-flow.md](balaban-nonlinear-flow.md) retains one
magnetization per cell. Its resulting hard posterior is outside
the scope of the uniform pair-graph DSS theorem. Equations
(BE8)--(BE20) nevertheless apply to that **actual** retained
sigma-algebra and to any nested aggregation of the cell sums.
They supply a quantified way to separate regular boundary source
responses from exceptional ones without discarding the original
critical record law.

Three parts are now distinct.

* The massive-network result controls a complete local interaction
  uniformly over every record for a particular hidden geometry.
* The boundary-mode construction controls a fixed deterministic
  low-dimensional source chart under the actual law.
* The present theorem pays exponential joint costs for large
  quadratic responses of its discarded detail source class,
  including occurrence at any common integration level.

The remaining requirement for a full large-field polymer
expansion is control of **local nonlinear zero-source interaction
activities** and of how the chart changes when new coarse cells
replace the old ones. For the separator-spin record, Section 8
now controls a complete bounded source ball with local labels;
the analogous locality is not proved for a moment-only hard
record. The present all-level estimate also uses one fixed
spatial chart family; it does not authorize an unbounded-overlap
family of new charts at all physical scales without a new flow
Gram bound.

The positive coarsest/constant modes still carry the critical
nonlinearity. The new bounds must be combined with lower response
control; they do not create a nonzero Binder floor, fix the
normalization amplitude, or prove the conformal limit.

