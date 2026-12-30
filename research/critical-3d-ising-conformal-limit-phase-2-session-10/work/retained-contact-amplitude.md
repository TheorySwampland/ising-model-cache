# Port exposure preserving the retained source contact

Date: 2026-10-29 (America/Los_Angeles). Read baseline:
`main@be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1`;
last own continuation `438ce1d`. The complete ENTRY was reread.
This is an exploratory author derivation. It uses the unchanged
original-current law of [CE][CE] and the actual free-complement FK
contact of [KC][KC]. No other unit was modified and no inherited
checker was rerun.

## 1. Outcome

[EA](exposure-amplitude-obstruction.md) identified the problem with
the all-cube exposure pattern: its two surviving ports are physical
singletons, so their source rows lose the susceptibility amplification.
There is a local modification which avoids that loss **on an explicit
bypass event**. It fills a tree only inside the old marked component,
leaves every old complement current untouched, and gives exactly

\[
                 C'=C\setminus\{y,z\},\qquad
                 D'=D\cup\{y,z\}.
\tag{RA1}
\]

Consequently all old vertices and edges of the actual induced free
complement survive. A second, normalized FK argument closes only the
unwanted new port edges. On that event the old free FK law is retained
exactly, including all its source masses; two independent pendant
edges bring its old distinct-cluster contact to the exposed ports.

The result is a multiplicative original-law contact bound, stated
precisely in RA15 below. It subtracts neither of CE14's row budgets.
Its remaining premise is the joint original-Q mass of bypass-safe,
source-carrying **distinct free FK contacts** at the incoming ports.
A new exact ten-vertex original-Q experiment gives a strictly positive
paid bound even when both exposed ports have zero source weight. A
positive-Q countergeometry shows why bypass feasibility cannot be
omitted from a modification preserving the entire old complement.

## 2. Laws, source mass, and what is already retained globally

Let H be a finite free, zero-field, nearest-neighbor induced subgraph
of the cubic lattice, with common coupling beta>0. Write

\[
 X=\sum_iw_i\sigma_i,\quad w_i\ge0,\quad
 v=\mu_HX^2>0,\quad t=\tanh\beta,\quad
 Z_0(H)=\sum_{\partial n=\varnothing}\prod_e\frac{\beta^{n_e}}{n_e!}.
\tag{RA2}
\]

The original law Q first chooses ordered marks a,b with probability
`w_a w_b G_H(a,b)/v`, then currents n1,n2 with boundaries
`a triangle b` and the empty set. C is the complete union component
of the marked vertex a, including when a=b, and D=H\C is its
actual induced free complement. Its joint unnormalized density is
particularly useful:

\[
 Q(a,b,n_1,n_2)
 =\frac{w_aw_b}{vZ_0(H)^2}\,w(n_1)w(n_2),
 \qquad w(n)=\prod_e\frac{\beta^{n_e}}{n_e!},
\tag{RA3}
\]

on the prescribed boundaries. The factor G_H(a,b) cancels the
two-source-current normalizer. All subsequent comparisons retain
this density and the same ordered marks. They do not replace Q by
a law conditioned on successful exposure or a new source.

For a deterministic retained graph D, put

\[
 c_i^D=\mathbf1_{\{i\in D\}}\sum_{j\in D}w_jG_D(i,j),\qquad
 A_D(i,j)=E_{\phi_D}
 [m_{K(i)}m_{K(j)}\mathbf1_{\{K(i)\ne K(j)\}}],
\tag{RA4}
\]

where phi_D is the normalized free q=2 FK law, `m_K=sum_(i in K)w_i`,
and absent-port contacts are zero. These FK clusters are not the
current-support components. In particular, retaining an unused
current component alone would not retain its physical free-Ising
row if vertices of D were removed.

There is already a useful global retention statement under a
hypothetical small Binder deficit. Let deterministic nonnegative
subsource coefficients alpha,gamma satisfy `alpha+gamma<=w`, and
write `X_A=sum alpha_i sigma_i`, `X_B=sum gamma_i sigma_i`,
`K=-kappa_4,H(X,X,X,X)`. Contracting CE4 in its two spin indices gives

\[
 E_Q\mu_D(X_A^DX_B^D)
 =\mu_H(X_AX_B)
   -\frac{-\kappa_{4,H}(X,X,X_A,X_B)}{2v}.
\tag{RA5}
\]

The marked four-spin Ursell sign, summed with nonnegative
coefficients, and the expansion of the last two X directions imply
`K>=2[-kappa_4,H(X,X,X_A,X_B)]`. Hence, with `c_AB=mu_H(X_AX_B)>0`,

\[
 E_Q[c_{AB}-\mu_D(X_A^DX_B^D)]\le\frac K{4v},\qquad
 Q\left(\mu_D(X_A^DX_B^D)<\frac{c_{AB}}2\right)
                  \le\frac K{2vc_{AB}}.
\tag{RA6}
\]

The difference is nonnegative by free-domain GKS; the probability
bound is Markov's inequality. Thus if `K/v^2` tends to zero and
`c_AB/v` stays bounded below, collective cross-covariance survives
in the actual D with probability tending to one. This does not
localize it at the ports used below. Also
`mu_D(X_A^D X_B^D)=E_phiD sum_K m_A(K)m_B(K)` counts mass in the
**same** free FK cluster. It is not a lower bound on RA4's
distinct-cluster contact. The remaining difficulty is therefore
more specific than a lack of all global retained source amplitude.

## 3. A protected-current exposure theorem

Fix a finite deterministic vertex block B. Let x be a vertex of B,
and y,z two distinct neighbors of x, with every physical neighbor
of y and z contained in B. For each realized C put

\[
 U=C\cap B,\qquad K_U=U\setminus\{y,z\},\qquad
 q_\beta=\min\{1,\cosh\beta-1\},\qquad
 \pi_U=e^{-2\beta|E(U)|}
                   q_\beta^{\,2(|K_U|-1)}.
\tag{RA7}
\]

E(U) is the set of original physical edges with both endpoints
in U. The main safe event G_0 requires:

- x,y,z all belong to the original C;
- neither original ordered mark equals y or z;
- the induced physical graph H[K_U] is connected.

The last condition concerns physical edges among old marked
vertices; those edges need not already carry current. Since
x belongs to K_U, the exponent in RA7 is nonnegative.

**Protected exposure.** For every nonnegative functional F of a
retained vertex set, with its original induced graph and source,

\[
 \boxed{\quad
 E_Q[\mathbf1_{\{x\in C,\ y,z\in D\}}F(D)]
 \ge E_Q[\mathbf1_{G_0}\,\pi_U\,F(D\cup\{y,z\})].
 \quad}
\tag{RA8}
\]

One may restrict the right side to any further measurable event.
There is no subtraction and no change of the law in either
expectation. The corresponding modification has exactly RA1,
rather than merely retaining selected source vertices.

For a block of b vertices and M internal edges, b>=3,

\[
 \pi_U\ge\pi_B:=e^{-2\beta M}q_\beta^{2(b-3)}>0.
\tag{RA9}
\]

This is independent of the outer graph and source scale. Keeping
the U-dependent factor is often much better. The exponent b-3
uses the two ports already in U. No claim that the bypass event
G_0 itself has a uniform probability is made.

### 3.1 Parity completion without touching the old D

Fix ordered marks, a candidate old C, and both currents outside
E(U). In particular, this fixes every old D current, all currents
outside B, and all edges crossing between old C and old D. The
last currents are zero in every record supporting this candidate C.

For each current its required odd set on U is prescribed by this
record and its original sources. Each port has no source and no
nonzero current outside E(U): its physical neighbors are in B,
and all edges to old D have current zero. Thus its required
parity is even. The required odd set on K_U has even cardinality,
because the record admits an old completion on U.

Fix a spanning tree of H[K_U]. Its unique binary parity join
realizes each required odd set. Set all other E(U) currents to
zero, including every edge incident to an old marked port. On
each tree edge require a **positive** current of the prescribed
parity. Summing its allowed values gives

\[
 \sum_{n>0,\ n\ \mathrm{even}}\frac{\beta^n}{n!}
       =\cosh\beta-1,\qquad
 \sum_{n\ \mathrm{odd}}\frac{\beta^n}{n!}=\sinh\beta.
\tag{RA10}
\]

Both are at least q_beta. Thus no large-current truncation or
pointwise ratio to an unbounded old current is involved. In each
current the tree is fully occupied and has the original parity.

### 3.2 Why the entire exterior marked part reconnects

All new positive edges lie in old C, so no old D vertex can enter
the new marked component. The ports are isolated in the two new
currents. If a lies in B, mark exclusion puts it in K_U. If a is
outside B, each first entry of an old marked path into B is a
boundary vertex of B. Such a vertex is in K_U because both ports
have no physical edge leaving B. The new tree connects every
such entry to x.

The same argument applies to every old marked vertex outside B:
decompose its old path to a into exterior pieces and passages
through B, and replace each interior passage between K_U vertices
by the tree. Every exterior piece is unchanged. Thus all of
`C\{y,z}` remains connected to a, and no other vertex is added.
This proves RA1. In particular no old D articulation vertex or
source-bearing branch is sacrificed to create the bypass.

### 3.3 Conditional mass and preimage accounting

For the fixed record, the summed weight of all old two-current
completions on E(U), even without imposing their parity or their
old marked component, is at most `exp(2 beta |E(U)|)`. The summed
weight of the prescribed positive-tree completions is at least
`q_beta^(2(|K_U|-1))`. Multiplication by the unchanged exterior
weights and RA3's unchanged mark factor therefore gives

\[
 \text{target fiber mass}\ \ge\ \pi_U\,
                              \text{old admissible fiber mass}.
\tag{RA11}
\]

Equivalently, before imposing the old C event, the original
conditional current law on the fixed E(U) assigns the target
pattern at least this conditional probability. The old-C event
only restricts the input completions. We do not condition on a
random C and then discard the resulting constraints.

Sum first over fixed exterior records, then candidate old C, then
ordered marks. For a fixed candidate, different exterior records
give disjoint target records. Since both ports were in old C,
the output C' determines that candidate uniquely as
`C=C' union {y,z}`. Thus there is no further preimage factor.
F is constant on the input/target retained domains of each
comparison, proving RA8.

There is also an extension allowing either old port to lie in D:
keep mark exclusion and connected K_U, and apply the same
construction only to U. It still gives RA1, now with the ports
already in D left there. An output C' has at most four possible
old sets `C' union S`, `S subset {y,z}`. Therefore RA8 remains
valid with a factor 1/4 on this enlarged right side. This
extension is not needed for the main contact bound or experiment.

## 4. Transfer of existing free-FK contact mass

For this section D is deterministic and y,z are absent. They are
distinct neighbors of x in the cubic lattice, hence are not
adjacent to each other. Choose distinct retained vertices u,v
with `u~y`, `v~z`, and put `D^+=D union {y,z}`. Let m_D count
the edges of D^+ incident to its two new vertices. The two chosen
edges are among them.

Close the other `m_D-2` new edges in the free FK law of D^+.
The normalized FK conditional closed probability of any edge is
at least `1-p=e^(-2 beta)`, where `p=1-e^(-2 beta)`. Successive
conditioning therefore pays this event at probability at least
`e^(-2 beta(m_D-2))`.

Conditional on those closures, the graph is exactly the original
free D with one pendant edge yu and one pendant edge zv. Summing
the leaf states multiplies the FK weight by constants independent
of the D configuration. Its D marginal is precisely phi_D, and
the pendant edges are independent Bernoulli(t) bonds. When both
are open, every old D cluster and its old source mass survives;
the two selected clusters gain only the nonnegative weights
w_y,w_z. If the old clusters of u,v were distinct they remain so.
Consequently

\[
 \boxed{\quad
 A_{D^+}(y,z)\ge
 \alpha_D A_D(u,v),\qquad
 \alpha_D=t^2e^{-2\beta(m_D-2)}.
 \quad}
\tag{RA12}
\]

This is not monotonicity of A under edge addition; such
monotonicity is not asserted. It is a lower bound from a
specified positive event whose conditional retained law is
normalized and known. It pays the change of the FK partition
function. No adversarial exterior FK connectivity has been
discarded: if u and v already lie in the same free FK cluster,
that configuration contributes zero to the input A_D(u,v).

When x is still deleted, each port has at most five surviving
neighbors, so m_D<=10 and

\[
                  \alpha_D\ge t^2e^{-16\beta}.
\tag{RA13}
\]

Rows require no FK closures. GKS in D^+, then domain monotonicity,
gives `G_(D^+)(y,j)>=t G_D(u,j)` for every j in D. Hence

\[
              c_y^{D^+}\ge t c_u^D,\qquad
              c_z^{D^+}\ge t c_v^D.
\tag{RA14}
\]

Both statements retain contributions from all old source vertices,
with no upper bound on the size of their physical or FK clusters.
If u and v belong to distinct physical components of D, their
free FK laws are independent and `A_D(u,v)=c_u^D c_v^D`.
Otherwise RA12 keeps the actual distinct-cluster observable.

## 5. The original-Q multiplicative retained-contact bound

Let G be G_0 together with `u,v in D` for the specified incoming
vertices. Applying RA8 with F=A_D(y,z), and then RA12, proves

\[
 \boxed{\quad
 E_Q[\mathbf1_{\{x\in C,\ y,z\in D\}}A_D(y,z)]
 \ge E_Q[\mathbf1_G\pi_U\alpha_D A_D(u,v)]
 \ge\pi_Bt^2e^{-16\beta}E_Q[\mathbf1_G A_D(u,v)].
 \quad}
\tag{RA15}
\]

The analogous row-product statement is

\[
 E_Q[\mathbf1_{\{x\in C,\ y,z\in D\}}c_y^Dc_z^D]
              \ge E_Q[\mathbf1_G\pi_Ut^2 c_u^Dc_v^D].
\tag{RA16}
\]

These expectations are all under one unchanged original Q. The
old D, its rows and its FK contact stay correlated with G inside
the expectation. No visit probability is factored from them.
The initial two marks are excluded explicitly; there is no claim
that excluding them has zero cost for arbitrary source weights.

For a fixed translated block and specified port/carrier choices
at deterministic connectors x in T, inequalities RA15 can be
summed. If an original-law estimate were to prove

\[
 E_Q\sum_{x\in T}\mathbf1_{G_x}A_D(u_x,v_x)
                         \ge\varepsilon\,E_QR_T,
\tag{RA17: unpaid}
\]

then CE27's actual contact sum would obey
`E_Q S_T >= pi_B t^2 exp(-16 beta) epsilon E_Q R_T`.
The output ordered pair is one term of S_T, so discarding the
other terms is legitimate. This is a sufficient conditional
extension retaining the critical reference scale. Unlike CE28's
two impossible subtractions identified in EA, the factor is
strictly positive and no required scalar budget contradicts
the exact mixed-current identities.

RA17 remains unproved for the original critical source. Global
retention RA6 does not put its mass at these local ports or in
two distinct free FK clusters. KC's repeated-contact overlap
bound also remains necessary for its subsequent fixed-time
certificate; RA15 does not pay it.

## 6. Necessary compatibility with the exterior current record

Connected K_U is a transparent sufficient condition, not a
necessary condition in every geometry. The exact feasibility
test for the present kind of protected operation makes the
exterior issue explicit. Fix the old component and all currents
outside E(U), keep every old D current untouched, and permit
new internal support only on H[K_U]. Let

\[
 \tau_r(i)=\mathbf1_{\{i\in\partial n_r\}}
    +\sum_{e\notin E(U):\ e\ni i}n_r(e)\pmod2,
       \qquad i\in K_U,\quad r=1,2.
\tag{RA18}
\]

For each connected physical component L of H[K_U], the necessary
and sufficient parity condition for an internal completion is
`sum_(i in L) tau_r(i)=0 mod 2`, for both currents. Necessity is
the degree-parity identity on L; sufficiency follows by the
binary parity join on its spanning tree.

Also form Gamma on `C\{y,z}` from the **fixed positive exterior
union support** and every allowed internal edge of H[K_U]. For
an exposure retaining x in the marked component it is necessary
that a and x lie in the same Gamma component. Together with
the parity conditions this is sufficient: occupy all the parity
trees positively and keep the exterior record. The new union
has exactly Gamma's connectivity. Distinct original marks are
in the same constructed component by the two-source parity law.
Some old marked pieces may be released when Gamma is not
connected, but no old D vertex is removed.

Thus a connected exterior route cannot simply be assumed away,
and an avoidance condition on an unused-current component does
not by itself pay the required parity or marked-path bypass.
For the stronger exact RA1, connectedness of Gamma is sufficient
as well as the parity conditions. The simple G_0 ensures all of
them and provides the bounded tree cost above.

There is a particularly elementary necessary obstruction even
if one allows arbitrary resampling: if the original marks and
x cannot be joined in the physical graph `H[C\{y,z}]`, then
exposing both ports while keeping all old D vertices out of the
marked component is impossible. An allowed bypass must then
consume some old D vertex. This does not by itself disprove a
weaker row-retention bound after such consumption; it rules out
an unconditional exact-complement preservation claim.

## 7. New exact original-law experiment

The [new checker](retained-contact-certificate.py) and
[exact record](retained-contact-certificate.json) use the induced
cubic-lattice graph with vertices

| Name | Coordinate | Source weight |
| --- | --- | ---: |
| x | (0,0,0) | 1 |
| y,z | (1,0,0), (-1,0,0) | 0,0 |
| a,b,c | (0,1,0), (1,1,0), (-1,1,0) | 1,1,1 |
| u,v | (2,0,0), (-2,0,0) | 1,1 |
| r,s | (3,0,0), (-3,0,0) | 2,2 |

There are eleven physical edges: two unit squares sharing xa,
and the two outward reservoir branches y-u-r and z-v-s. The
resampled block B omits r,s and has nine edges. Both ports have
all their physical neighbors in B. Incoming vertices are u,v.
Set `exp(beta)=5/4`, so

\[
 t=\frac9{41},\quad e^{-2\beta}=\frac{16}{25},\quad
 \cosh\beta-1=\frac1{40},\quad\sinh\beta=\frac9{40}.
\tag{RA19}
\]

This is a finite benchmark coupling, not an identification of
beta_c. All weights, sources and FK parameters of the experiment
are exact. The zero exposed-port weights make its separation
from EA17--EA19 particularly transparent: the isolated-terminal
contact of that pattern is exactly zero, whereas contact
transmitted from the surviving branches is positive.

### Exact summation of the original current law

For every induced subset S compute its spin partition function,
source variance v_S, and `Z_0(S)=2^(-|S|) Z_spin(S)`. Let k_C
be the total two-current weight, including all ordered and
repeated source marks in C, whose union is connected on C.
The exact decomposition by the complete marked component is

\[
 v_SZ_0(S)^2=\sum_{\varnothing\ne C\subseteq S}
                         k_C Z_0(S\setminus C)^2,\qquad
 Q(C)=\frac{k_CZ_0(H\setminus C)^2}{vZ_0(H)^2}.
\tag{RA20}
\]

The recursion computes k_C in increasing subset cardinality.
It sums all integer-current tails, not a bounded-current
approximation. The disconnected unmarked components contribute
their full vacuum partition functions. Source weights are the
original ones throughout; ports have zero mark probability
because their specified weights are zero, not because the
experiment replaces Q by a different mark law.

At RA19 each spin edge has weight 25/20 or 16/20, making all
squared current partition functions rational. Free FK contacts
are independently evaluated on each retained induced graph by
the exact weights `2^(cluster count) 9^(open edges) 16^(closed
edges)`. This is the original normalized free FK law. No FK
cluster is substituted for a source-current component.

The report checks normalization of Q, nonnegativity of every
component weight, the original visit identity at all ten sites,
and agreement of its computed FK source rows with the spin rows
on every evaluated domain. These checks validate this new
finite calculation; they are not a rerun of earlier artifacts.
It then checks the component transport and FK bounds separately
on the five positive-mass safe components. Fifteen additional
candidate subsets have zero original-Q mass and are retained
explicitly in the record.

| Original-Q quantity | Exact-calculation decimal |
| --- | ---: |
| Q(G), bypass safe with u,v in D | 0.0009225202727442445 |
| E[1_G A_D(u,v)] | 0.0019103468586690751 |
| E[1_G A_(D+ports)(y,z)] | 0.0001489627231703978 |
| Exposed contact, left side of RA15 | 0.0244877269845940 |
| Paid surgery bound E[1_G pi_U A_(D+ports)(y,z)] | 0.0000133230597258764 |
| Paid surgery and FK bound, RA15 | 0.00000163363887739425 |
| Exposed row product, left side of RA16 | 0.0254416640411937 |
| Paid row-product bound, RA16 | 0.00000398837532171000 |

Every comparison is between fractions; the displayed decimals
are diagnostics. These numbers demonstrate the positive
retained-amplitude mechanism on an original finite law, not its
critical-scale frequency or sharpness.

### A positive-Q impossible protected exposure

In the same graph take the old component `C={x,y,z,b}` and
ordered marks `(x,b)`. It is a tree. The first current is odd
on xy and yb; the vacuum current is even there. On xz both
currents are even and their union must be positive. Its exact
internal weight is

\[
 (\sinh\beta\cosh\beta)^2\sinh^2\beta>0.
\tag{RA21}
\]

Multiplying by the two-vacuum partition factor of the actual
complement and dividing by RA20's original normalizer gives
the positive probability
`8599633920000000/88142667026050618237`, approximately
`0.0000975649388673294`, for this one ordered-mark event.
After removing y,z the allowed old marked graph is the two
isolated vertices x,b. The prescribed two-source current cannot
exist there. In particular it cannot retain the marked x while
exposing both ports and preserving all old D vertices, even
though u,v and their source-bearing branches are present in D.
The original physical bypass x-a-b uses the old D vertex a.

This is an actual positive-weight exterior/mark obstruction,
not a changed current law or a zero-probability adversarial
configuration. It explains why the constructive theorem keeps
its compatibility predicate, while leaving open methods which
pay a controlled loss on a nonlocal protected source region.

From this unit, the new execution was:

```sh
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/retained-contact-certificate.py
```

The record is PASS. No unchanged certificate was executed.

## 8. Remaining research target and sources

The local current probability, its preimage accounting, the
retained free-FK normalization, and the transport of old source
mass are now paid on G. The next estimate is RA17, or an
alternative joint estimate relating the global retained
covariance in RA6 to bypass-compatible ports carrying two
distinct free FK masses. A local avoidance moat alone does not
provide that relation: physical source paths, current parity,
and FK connectivity are three different pieces of information.
Repeated use of the same FK cluster pair still needs KC's
overlap control. No all-scale Binder floor, pure two-point
scaling law, or conformal limit is concluded here.

- [EA](exposure-amplitude-obstruction.md), EA1, EA17--EA20:
  the two failed scalar subtractions and the loss of collective
  amplitude in the all-cube spanning-tree witness. The protected
  construction changes that witness rather than rechecking it.
- [Unit-4 CE][CE], blob
  `06c0560463da5ef012a78d7ad74412eafcef79fc`, read at the stated
  baseline: the original Q, its mixed row identity CE4, and
  the conditional current finite-energy method CE15--CE16.
  RA5--RA6 are the deterministic-subsource contraction of CE4;
  RA8--RA11 keep old D rather than filling all of B.
- [Unit-4 KC][KC], blob
  `b4a8cf812d9b6ebbe4c92ba07c2d16ce6204e2cc`, read at the same
  baseline: the normalized free FK edge conditionals, the actual
  distinct-cluster contact KC17--KC21, and its overlap limitation.
  RA12 is a new pendant-edge conditioning comparison which
  retains the full old free-D law on its paid event.
- [New exact certificate](retained-contact-certificate.py) and
  [record](retained-contact-certificate.json): the ten-vertex
  original law, all source marks, the source amplification example,
  and the positive-probability protected-exposure obstruction.

[CE]: https://github.com/TheorySwampland/ising-model-cache/blob/be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/current-exposure-budget.md
[KC]: https://github.com/TheorySwampland/ising-model-cache/blob/be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/fk-cut-contact.md
