# Source-free vertex splitting and exact four-terminal response

Date: 2026-10-29 (UTC). Read baseline:
`main@1b06ccbc400418ef9e568767ae95ea48c3e18d9f`.
The repository guide, complete unit `ENTRY.md`, the exact problem,
CP, TT and the relevant RC response statements were read. This is
new exploration and a new finite calculation; no independent review
of the inherited results or all-scale conclusion is claimed.

## 1. Results and scope

The corridor and three-terminal certificates can accommodate
**shared interior vertices**. Replace a selected patch's source-free
interior by private spin copies, divide each original edge's physical
coupling among its copies, and then identify copies by increasing
ferromagnetic tie couplings to infinity. Fourth-Ursell monotonicity
proves a comparison with the original graph. At zero tie coupling,
the private interiors integrate independently. Thus the same CP
determinant certificate applies to edge-disjoint corridors that cross
at a vertex, and even to fractionally overlapping corridors when their
edge-coupling budgets are paid. It is not necessary for the original
interiors to be vertex-disjoint.

This finite comparison also handles a six-arm cubic star by splitting
its center into two private tripods. Its simple response certificate
is exactly twice the best previous single three-terminal-patch
certificate for that finite example. The argument is a ferromagnetic
vertex-splitting comparison, not an exact pair representation of the
unsplit star; its negative higher-spin logarithmic terms are retained
in the original model.

Separately, an exact four-terminal moment interface keeps the signed
four-spin channel instead of reducing to pairs. Executing it on the
original nine-spin `3 x 3` planar square, with its center removed as
the component and the eight-spin boundary cycle kept as the actual
free complement, gives on the entire critical coupling enclosure

\[
 \boxed{I_{\rm four}>6,\qquad
 I_{\rm four}>2 I_{\rm best\ three}>0.}
 \tag{FT1}
\]

The source is the sum of the four side-midpoint spins, unchanged in
every graph. These are unnormalized fourth-defect gains, not Binder
ratios. The second comparison concerns the best physical deletion
to at most three arms, with the entire original complement retained.
Both claims have exact positive Bernstein certificates.

The original-current law and its response-amplitude problem are
unchanged. The new geometry does not evade TT's short-complement-return
ceiling for the initial-response determinant certificate. No growing
capture fraction, Binder floor or conformal limit is obtained.

## 2. Monotone identification of source-free copies

Work first on a finite zero-field pair-ferromagnetic graph `H`.
Fix the realized component `C`, its actual induced free complement
`D=H\C`, and the same restricted nonnegative source as CP and RC:

\[
 X_D=\sum_{x\in D}w_x\sigma_x,\quad w_x\ge0,\qquad
 \mathscr D_G(X_D)=-\kappa_{4,G}(X_D),\qquad
 I_C=\mathscr D_H(X_D)-\mathscr D_D(X_D).
 \tag{FT2}
\]

The following construction is deterministic after `C` is realized.
It does not resample or bias that realization.

Let `\widetilde H` be a finite expanded graph. Retain each physical
vertex and every original bond of `D`. Every other vertex is a copy
of a site in `C`; let `\pi` map it to that physical site, and act as
the identity on `D`. Every non-`D` edge of the expanded graph must
map to an original edge of `H` with at least one endpoint in `C`.
Put a finite nonnegative coupling `\widetilde J_a` on each such edge,
with the budget

\[
 \boxed{\quad
 \sum_{a:\,\pi(a)=e}\widetilde J_a\le J_e
 \quad\text{for every original edge }e\text{ touching }C.
 \quad}
 \tag{FT3}
\]

There is no source on any copied vertex. Several expanded edges may
map to the same physical edge; FT3 counts all of them. The budget is
in the Ising coupling `J`, not its transmission `tanh J`.

For each original site `v` represented by at least two copies, choose
a tree joining all its copies and give every tree edge coupling `K`.
Write `\widetilde H_K` for the resulting finite pair model. At every
finite `K`, CJN's zero-field fourth-Ursell monotonicity, contracted
with the fixed nonnegative source weights, gives

\[
 \mathscr D_{\widetilde H_0}(X_D)
 \le \mathscr D_{\widetilde H_K}(X_D).
 \tag{FT4}
\]

The limit `K\to\infty` is an elementary finite spin sum. If `m`
tie edges were introduced, divide numerator and denominator of any
source moment by `exp(Km)`. Configurations with a disagreeing tie
edge vanish. All surviving copies of each `v` agree, and their
incident coupling contributions add. The surviving configurations
are in bijection with configurations of the identified graph; any
unused original vertices contribute a source-independent constant.
Thus

\[
 \lim_{K\to\infty}\mathscr D_{\widetilde H_K}(X_D)
  =\mathscr D_{H_{\rm id}}(X_D),
 \qquad J^{\rm id}_e=\sum_{a:\pi(a)=e}\widetilde J_a.
 \tag{FT5}
\]

All moments are finite sums, so the cumulant limit follows directly.
FT3 makes `H_id` a lower coupling graph of the original `H`; adding
the missing original bonds and unused vertices gives

\[
 \boxed{\quad
 I_C\ge
 \mathscr D_{\widetilde H_0}(X_D)-\mathscr D_D(X_D)\ge0.
 \quad}
 \tag{FT6}
\]

The last inequality follows by increasing the copied patch bonds
from zero; all extra spins are initially independent and source-free.
The infinite tie coupling is only a proof of comparison. No physical
original bond is changed from its stipulated value in `H`, and no
claim is made that the expanded model itself is an original cubic
subgraph. The argument is the familiar ferromagnetic identification
principle, used here to enlarge the admissible return geometry.

## 3. Shared corridors and branching patches

Choose a finite collection of embedded patches. Each has its terminals
in `D` and its other vertices in `C`. Give each patch private copies
of its interior sites, leaving its actual terminal spins shared.
Different physical interiors may overlap. Assign patch edge couplings
obeying FT3. At `K=0` their copied interiors are disjoint, which is
exactly the factorization condition needed for CP or TT integration.

If each patch has at most three distinct terminals, its copied
interior integrates to a constant times a ferromagnetic pair weight
on those terminals, by TT3--TT5. More generally, TT's allowed
elimination order may be used when every currently eliminated
vertex has at most three distinct neighbors. Sum the resulting
pair coefficients into `L_uv>=0`, retaining every original edge
of the actual complement `D`. Then

\[
 \boxed{\quad
 I_C\ge \mathscr D_{D+L}(X_D)-\mathscr D_D(X_D).
 \quad}
 \tag{FT7}
\]

All source moments after integration are exactly those of `D+L`.
Spin-independent partition factors cancel before the response cost
is estimated. Apply the inherited CP certificate with

\[
 T=G_D^{1/2}LG_D^{1/2},\quad
 P=\tfrac12\operatorname{tr}T,\quad
 a(L)=\sum_{u<v}L_{uv}\ell^D_{uv}(X_D),
 \qquad\ell^D_{uv}=\partial_{J_{uv}}\mathscr D_D(X_D).
\]

The conclusion is

\[
 \boxed{
 I_C\ge a(L)\int_0^{\min\{1,\|T\|_{\rm op}^{-1}\}}
                \det(I-sT)^{3/2}\,ds
 \ge\frac{a(L)}{16\max\{1,P+\|T\|_{\rm HS}\}}.}
 \tag{FT8}
\]

The `T=0` convention is as in CP. No positive-semidefiniteness of
`L` or `T` is assumed. Every response and covariance still belongs
to the same actual free complement before patch restoration.

### A rational fractional-path rule

For paths `p` with distinct endpoints in `D` and interiors in `C`,
choose rational fractions

\[
 0\le\theta_{p,e}\le1,\qquad
 \sum_{p:e\in p}\theta_{p,e}\le1.
 \tag{FT9}
\]

Use `\widetilde J_{p,e}=\theta_{p,e}J_e` in the private copy of
path `p`. Its exact effective pair coupling is

\[
 \lambda_p=\operatorname{arctanh}
       \prod_{e\in p}\tanh(\theta_{p,e}J_e).
 \tag{FT10}
\]

For homogeneous original bonds and `tanh(beta)>=t_-=101/500`,
concavity of `tanh` on the nonnegative axis and `tanh(0)=0` give
`tanh(theta beta)>=theta tanh(beta)`. Therefore

\[
 \boxed{\quad
 \lambda_p\ge t_-^{|p|}\prod_{e\in p}\theta_{p,e}.
 \quad}
 \tag{FT11}
\]

This is a rational, simultaneous lower matrix for FT8. It can be
further weakened in the reduced pair model as in CP17. Selecting
fractions and paths is not automatically a convex optimization:
the products in FT11 and the discrete geometry must not be mislabeled
as one LP. Once a selection is fixed, its edge budget and induced
coupling lower bounds are finite certificate data.

Taking every used fraction equal to one admits **edge-disjoint**
paths with shared interior vertices. At a cubic vertex at most three
such paths can cross, since each uses two of the six incident edges.
For example, four arms at one center can form two private two-arm
paths, or six arms can form two private tripods. One may not copy a
shared original edge at full strength several times: that violates
FT3 and the identified graph would exceed the original coupling.

## 4. An exact four-terminal moment interface

Vertex splitting gives a lower pair model. To retain an entire
four-arm star itself, use its terminal weight directly. Let the
four distinct terminals be `1,2,3,4` in the same actual `D`, with
one center in `C`, and give its four original arms equal coupling
`beta`. Put

\[
 z=\tanh^2\beta,\qquad
 A=\sum_{1\le i<j\le4}\sigma_i\sigma_j,
 \qquad B=\sigma_1\sigma_2\sigma_3\sigma_4.
 \tag{FT12}
\]

Summing the center in the high-temperature product gives the exact
normalized terminal weight

\[
 W=1+zA+z^2B,\qquad Z=E_DW=1+az+bz^2,
 \quad a=E_DA,\quad b=E_DB.
 \tag{FT13}
\]

`W>0` at finite `beta`; GKS also gives `a,b>=0`, hence `Z>=1`.
The logarithm of `W` has TT16's strictly negative four-spin
coefficient. Nothing in the following algebra removes that term.

For `X=X_D`, define in the original reference law `D`

\[
 \begin{split}
 V&=E_DX^2,\qquad R=E_DX^4,\\
 h&=\operatorname{Cov}_D(X^2,A),\quad
 k=\operatorname{Cov}_D(X^2,B),\\
 p&=6Vh-\operatorname{Cov}_D(X^4,A),\quad
 q=6Vk-\operatorname{Cov}_D(X^4,B).
 \end{split}
 \tag{FT14}
\]

Here `h,k>=0` by GKS and `p=sum_{i<j}ell^D_ij>=0` by CJN.
The symbol `q` denotes a signed four-spin response; it is not a
boundary-prediction quantity or a coupling derivative known to be
nonnegative. Direct normalization of `E_D(X^jW)` gives

\[
 \boxed{
 \mathscr D_{D+\mathrm{star}}(X)-\mathscr D_D(X)
  =\frac{zp+z^2q}{Z}
       +3\frac{(zh+z^2k)^2}{Z^2}.}
 \tag{FT15}
\]

Indeed the variance increment is `(zh+z^2k)/Z`; expand
`3(V+Delta V)^2-(R+Delta R)` and group the linear terms.
Its cleared numerator is

\[
 \begin{split}
 N={}&zp+z^2(ap+q+3h^2)\\
    &+z^3(bp+aq+6hk)+z^4(bq+3k^2).
 \end{split}
 \tag{FT16}
\]

For any proposed numerical lower bound `d`, certification of
`N-d Z^2>=0` in that same complement law yields `I_C>=d` after
the physical lower-star comparison. Bounds on its separate signed
terms must be paid jointly; arbitrary independent moment extrema
need not belong to one law. FT16 is a polynomial moment objective,
not a single affine one-copy LP row. With its displayed definitions
expanded, products of up to four ordinary moments occur. The small
terminal set does not make the source moments local when `X_D` has
large support.

For four independent terminal spins and their equal-weight source,
the exact values are `V=4`, `h=12`, `k=0`, `p=96`, `q=-24`,
`a=b=0`. Thus

\[
 I_{\rm star}=96z+408z^2.
 \tag{FT17}
\]

The negative channel really occurs. The positive variance-square
term in FT15 pays it in this example; replacing `q` by zero would
give an invalid lower bound. No general positivity of the separate
coefficients in FT16 is asserted.

## 5. Execution on an original correlated four-terminal complement

Take the nine sites `{-1,0,1}^2 x {0}` with all twelve induced
nearest-neighbor bonds at the same original coupling `beta`.
Let `C={(0,0,0)}`. The actual free complement is the eight-site
boundary cycle, not four independent terminals. The source is

\[
 X=\sigma_{(1,0,0)}+\sigma_{(0,1,0)}
      +\sigma_{(-1,0,0)}+\sigma_{(0,-1,0)}.
 \tag{FT18}
\]

Write `F` for the full four-arm graph, `T` for any graph keeping
three center arms, and `D` for the complete boundary cycle. Their
unnormalized fourth-defect increments are
`I_F=mathscr D_F(X)-mathscr D_D(X)` and similarly `I_T`.
The four possible three-arm deletions are equivalent under a
rotation of this graph and source. Any deletion with at most two
arms has no larger deficit than a containing three-arm deletion.
Thus `I_T` is the best gain in this physical at-most-three-arm class.
Its gain is strictly positive: retaining only two arms already adds
a positive effective pair coupling between two source terminals.
The fourth-source contraction includes the positive occurrence term
`-kappa_4(sigma_i,sigma_i,sigma_i,sigma_j)=2G_D(i,j)`, whose
derivative at that pair is `2(1-G_D(i,j)^2)>0` at every finite
coupling. The other contracted derivatives are nonnegative by CJN.

The new checker performs integer high-temperature spin sums, keeping
partition and source-moment polynomials rather than substituting a
numerical critical value. If

\[
 Z_G(t)=2^{-|G|}\sum_\sigma\prod_{e\in E_G}
                  (1+t\sigma_{e_-}\sigma_{e_+}),\qquad
 M_{j,G}(t)=2^{-|G|}\sum_\sigma X^j
                  \prod_{e\in E_G}(1+t\sigma_{e_-}\sigma_{e_+}),
 \tag{FT19}
\]

then `mathscr D_G=(3M_2,G^2-M_4,G Z_G)/Z_G^2`.
It also keeps the three channels `1,A,B` of FT13 in `D`, and checks
the full polynomial identities

\[
 M_{j,F}=M_{j,D}+t^2M_{j,D}^{A}+t^4M_{j,D}^{B},
 \qquad j=0,2,4.
 \tag{FT20}
\]

The complete coefficients are in the report. The uniform acceptance
uses exact rational Bernstein coefficients on
`[101/500,1/4]`, after multiplying by the strictly positive partition
denominators. All Bernstein coefficients are strictly positive for
`I_F-6` and `I_F-2I_T`, proving FT1. The latter is the degree-68
cleared polynomial used by the checker; the extra common positive
partition factor is retained and does not affect the implication.
No monotonicity or endpoint-minimum assumption for the signed ratio
is inserted.

As diagnostics only, the exact rational endpoint evaluations give
`I_F` approximately `6.10950` and `11.49628`, and `I_F/I_T`
approximately `2.13452` and `2.18424`, respectively. Those endpoint
numbers do not establish the interval claims; the saved Bernstein
data do. The factor-two strengthening was computed from the newly
saved moment polynomials, without repeating any spin sum.

The same calculation splits the center into two private copies,
one serving the two horizontal terminals and one the two vertical
terminals. This graph retains all eight complement edges. FT3 is
satisfied with each original center arm used exactly once. The
report gives strictly positive Bernstein certificates for its gain
and for the full-star gain minus this split gain. This is a finite
correlated-complement check of the new comparison; the general
identification argument remains the proof of FT6.

The nine-site example is an original nearest-neighbor subgraph with
coupling `beta_c` enclosed rigorously. It does not bound the frequency
of such a return under the original current-component law or the
response of a growing source in a typical complement.

## 6. A six-arm cubic crossing retains two tripods

Consider the seven-site cubic star with center zero and leaves
`+/-e_1,+/-e_2,+/-e_3`. For this finite comparison graph, `D`
consists of six independent leaves and `X` is their sum. Divide the
six arms into two groups of three and give each group a private
center. Every original arm is used once, so FT3 is exact.

Each private tripod integrates to an equal-coupling triangle with

\[
 J_\triangle=\frac14\log\frac{1+3z}{1-z},\qquad
 \frac{z}{1+z}\le J_\triangle\le\frac{z}{1-z}.
 \tag{FT21}
\]

The resulting `L` is the direct sum of two triangles. In the actual
reference here `G_D=I_6`, `P=0`, every pair response is `16`, and

\[
 a(L)=96J_\triangle,\qquad
 \|T\|_{\rm HS}^2=12J_\triangle^2
      \le\frac{12}{225}<1
          \quad(t\le1/4).
 \tag{FT22}
\]

FT8 therefore gives

\[
 \boxed{
 I_C\ge6J_\triangle\ge\frac{6t^2}{1+t^2}
      \ge\frac{61206}{260201}.}
 \tag{FT23}
\]

Under the old vertex-disjoint selection rule, the one available
center could belong to at most one nontrivial patch. The best simple
certificate from a patch with at most three terminals was
`3J_triangle`; the other source leaves remain independent in that
reference. FT23 doubles this specified best certificate. It is not
an optimality claim over all methods or over the full star response.

There is a transparent exact tie interpolation. Couple the two
private centers by `K>=0` and let `u=tanh K`. Direct spin sums give

\[
 \begin{split}
 V(u)&=6+(12+18u)z,\\
 E X^4&=96+(336+504u)z+(216+144u)z^2,\\
 \mathscr D(u)&=12+(96+144u)z
                    +(216+1152u+972u^2)z^2.
 \end{split}
 \tag{FT24}
\]

The coefficients of the tie-dependent gain are positive. At `u=0`
the two tripods give `I_split=96z+216z^2`; at `u=1` the identified
original six-star gives `I_full=240z+2340z^2`. The new checker sums
the 256 configurations of the two-center graph and the 128
configurations of the original six-star and verifies the exact
identification limit and edge budgets. It also records

\[
 (1+z)I_{\rm split}-6z=90z+312z^2+216z^3>0,
 \tag{FT25}
\]

which pays the whole-interval rational consequence in FT23.

## 7. What improves and what remains unpaid

The selection problem has expanded from vertex-disjoint interiors to
an explicit **edge-coupling budget**. Branches and crossings can
share physical source-free sites; fractions can share physical edges
when FT3 is respected. A geometric construction need no longer throw
away a useful excursion solely because another selected excursion
visits the same interior vertex. The four-terminal moment interface
also permits keeping a full physical branching patch when its joint
signed response can be certified.

For the reduced-pair certificates FT8, the algebra underlying TT18--TT22
is unchanged. If all selected terminal pairs have `G_D(u,v)>=g_*>0`,
then

\[
 \Gamma_{\det}(L)\le\frac{16}{3g_*}\,vM^2,
 \tag{FT26}
\]

where `M` bounds every terminal source row in the actual complement.
The inherited original all-site row estimate still makes uniformly
short complement returns negligible compared with the Binder deficit.
Crossing more corridors at the same site does not cancel this
normalization cost. The exact non-pair formula FT15 is outside that
particular determinant family, but its required joint moments and
scale-normalized amplitude have not been established either.

Every constructed certificate remains pointwise below the same
original `I_C`. Thus the original-current expectation budget and
conditional Binder implication from RC3/CP27 continue to apply.
No event probability, recurrence of useful branching geometry, or
order-`B_R` lower expectation is supplied by these finite examples.

The next useful target is an edge-budget packing with substantial
response on pairs weakly connected in the actual complement, or a
growing joint-moment certificate for FT15 that retains the four-spin
channel. Increasing only the number of locally redundant paths is
still insufficient for the all-scale task.

## 8. Reproduction and attribution

The new [checker](four-terminal-certificate.py) and
[exact report](four-terminal-certificate.json) use only Python's
standard library. From the unit directory:

```bash
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/four-terminal-certificate.py
```

The new finite computations passed. No unchanged earlier checker,
Perron transfer or old partition sum was rerun. The report contains
all source/partition polynomials and positive Bernstein coefficients
needed for the stated finite claims. It does not independently prove
the analytic comparison inputs.

- Camia, Jiang and Newman,
  [Monotonicity of Ursell functions in the Ising model](https://arxiv.org/html/2207.12247v2),
  Theorem 1, equation (7): zero-field pair-ferromagnetic Ursell
  monotonicity, explicitly including repeated source marks. The
  primary statement was read for FT4. FT5 is the finite identification
  limit derived above.
- [corridor-response-reduction.md](corridor-response-reduction.md),
  CP2--CP18: the original source/complement convention and the paid
  determinant certificate used in FT8.
- [three-terminal-response.md](three-terminal-response.md),
  TT3--TT12: exact integration of private three-terminal patches;
  TT16: the negative four-spin logarithmic coefficient;
  TT18--TT22: the short-return ceiling retained in FT26.
- [collective-response-certificate.md](collective-response-certificate.md),
  RC1--RC3: the original sourced-plus-vacuum component law and its
  response budget. These are not replaced by the finite spin examples.

The fixed-model conformal-limit proposition remains open.
