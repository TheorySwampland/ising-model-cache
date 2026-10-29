# Local exceptional-core factors against the exact interior law

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
53cf77c3a579a643986171e287003d2462717fa8. The unit ENTRY was read
in full. This note assembles the parallel core-localization and
marked-locality arguments into a positive, simultaneous replacement
of actual exceptional sectors. These are author derivations, not an
independent review or a claim of literature novelty.

## 1. The improvement and the retained obligation

The earlier complete component kernels retained a strong raw collar.
The new representation first disintegrates through **all original
interior spins**. Conditional separator mass then permits a product
of local core factors with a relative error proportional to the
number of original bad cells. The error has no inverse bad-event
probability and no factor counting alternative core witnesses.

The product describes the replaced core factors. The exact critical
interior marginal, the exact remaining-separator decoder, and every
actual good-halo constraint are still present. In particular this is
not a product approximation of the full response law.

The principal quantitative conclusion is the following. For a
finite chart window with N cells, let q be the previously proved
joint bad-cell parameter. There is a positive full-spin replacement
with density proportional to exp(U) relative to the original law,
where

\[
 |U|\le b_{n,r}N_{\rm bad},\qquad
 b_{n,r}=864\beta_c^2\chi n^2\rho^{(n+1)r-2},\qquad
 \chi=105,\quad \rho=2895/2956.
 \tag{BIA1}
\]

For a common source X with Laplace ratio A_X, put x=Nq and
B=1+q(e^{b_{n,r}}-1). The two source-tilted full-spin laws obey

\[
 \boxed{
 D_{\rm sym}\le
 b_{n,r}^2 A_X
 e^{\,2b_{n,r}+b_{n,r}A_Xx}B^N(x+x^2).
 }
 \tag{BIA2}
\]

The dependence on bad-cell count, rather than buffered volume,
comes from retaining the actual core in each sector until the
relative comparison is completed. The proof below also gives a
complete marked activity norm and the corresponding partition bound.

## 2. One exact original measure throughout

Write m=n+1, with n a dyadic integer at least two, and split the
original lattice into the ordinary separator and its interiors:

\[
 H=\{x:x_i\in m\mathbb Z\text{ for at least one }i\},\qquad
 I=\mathbb Z^3\setminus H,\qquad
 \sigma=(\tau,S).
 \tag{BIA3}
\]

Let mu be the prescribed infinite-volume critical free state and
nu_I its actual I-spin marginal. The unique massive hidden kernel
from the separator-mass manuscript gives the disintegration

\[
 \mu(d\tau,dS)=\nu_I(d\tau)K^\tau(dS).
 \tag{BIA4}
\]

For fixed tau, K is an ordinary ferromagnetic pair model on H.
Its fields are the actual fields induced by adjacent retained
spins. On every deleted hidden subgraph and at arbitrary common
real fields, its covariance is bounded by the corresponding
zero-field correlation, with row tail chi rho^R. The maximum
degree is Delta=6. These are the previously paid separator-mass
and Ding--Song--Sun inputs.

Finite graph identities below can first be proved in an original
finite free box containing the named supports and patches. The
uniform hidden-kernel limit then gives (BIA4) at the prescribed
original state. The bad-event estimates are used at that original
state; no additional finite-volume bad-event theorem is assumed.

Fix the same zero-source BM/BE chart as before. Its flag b_z(S)
depends only on the adjacent raw separator set Gamma_z, with
|Gamma_z|=6n^2. For a finite cell set A, put

\[
 F_A=\bigcup_{z\in A}\Gamma_z,\qquad |F_A|\le6n^2|A|.
 \tag{BIA5}
\]

Every response label in A and its bad-branch raw boundary is a
function of S on F_A. The label maps are frozen; they are not
redefined under the lifted conditioning or a source tilt.

## 3. The simultaneous ratio estimate

Here is the part of the marked-locality argument needed in this
note. For disjoint raw hidden supports F_i,F_j without a direct
edge between them, define

\[
 \mathcal K_{ij}=
 4\!\!\sum_{\substack{x\in F_i,\ u\notin F_i\cup F_j\\x\sim u}}
 \ \sum_{\substack{y\in F_j,\ v\notin F_i\cup F_j\\y\sim v}}
 J_{xu}J_{yv}\,\mathcal G(u,v).
 \tag{BIA6}
\]

The dominating kernel G may be the zero-field correlation on the
whole potential separator graph. Deleting vertices, weakening bonds,
or fixing ordinary spins preserves its upper comparison.

To see the origin of this bound, pin two raw configurations on each
support. In the four-weight cross-ratio, all terms confined to one
support cancel. The remaining expression is a rectangular mixed
difference of log Z on the deleted hidden graph. Each changed
boundary field has size at most twice the sum of its incident
couplings. Double interpolation and the entrywise covariance
bound give (BIA6). Thus the oscillation of the conditional
log-likelihood ratio is at most K_ij. Normalization then places
the likelihood ratio itself between exp(-K_ij) and exp(K_ij).
This calculation never conditions a pair-model inequality on a
hard response label.

Sequentially exposing the raw supports gives the pointwise bound

\[
 e^{-\mathcal E_F}\prod_i K^\tau_{F_i}(s_i)
 \le K^\tau_{\cup_iF_i}(s_1,\ldots,s_k)
 \le e^{\mathcal E_F}\prod_i K^\tau_{F_i}(s_i),
 \qquad
 \mathcal E_F=\sum_{i<j}\mathcal K_{ij}.
 \tag{BIA7}
\]

Each exposure uses ordinary raw pins. The last common dominating
kernel remains valid after any previous exposure.

Suppose the supports are mutually at hidden graph distance at
least d>=2. Their disjointness bounds the total number of edges
from all other supports entering any fixed hidden vertex by Delta.
The row tail therefore gives

\[
 \sum_{j\ne i}\mathcal K_{ij}
 \le4\beta_c^2\Delta^2\chi |F_i|\rho^{d-2},
 \qquad
 \boxed{\mathcal E_F
 \le2\beta_c^2\Delta^2\chi\rho^{d-2}\sum_i|F_i|.}
 \tag{BIA8}
\]

This is an extensive bound for arbitrarily large cores. It does
not require a uniform upper bound on each |F_i| or a small
Dobrushin row sum. Those stronger conditions are used only for
the separate complete marked-action theorem.

## 4. Localize each actual core

Let Lambda be a finite chart window. Form the bad components
A_i of {z in Lambda:b_z=1} in the coarse graph joining distinct
sites at l-infinity distance at most 2r+2, with r>=1. Put

\[
 D_i=N_r^\infty(A_i),\qquad
 U_{D_i}=\bigcup_{z\in D_i}S_z,\qquad
 F_i=F_{A_i}.
 \tag{BIA9}
\]

Here S_z is the fixed ownership separator block from CW/BCF.
Distinct cores are at coarse distance at least 2r+3. Their
buffered domains have mutual coarse distance at least three, and
their raw supports obey

\[
 d_H(F_i,F_j)\ge m(2r+2),\qquad
 d_H(F_i,H\setminus U_{D_i})\ge mr.
 \tag{BIA10}
\]

The first inequality follows by placing each Gamma_z in its
ownership-cell closed coordinate box. The second is the buffered
ownership geometry of the core-localization manuscript.

This finite-window convention classifies flags only in Lambda.
Cells outside Lambda are not declared good. Any additional
prescribed outside-halo restriction is retained as a common
positive factor in the exact decoder; the relative comparison
survives, while an averaged rarity bound after that restriction
requires its own stated original change-of-measure factor.

Let L_A^tau be the F_A marginal of the ordinary hidden Ising law
on U_{N_r(A)}, with its actual retained-interior fields and free
boundary in the hidden graph. This kernel depends on tau only
through original interior neighbors of that finite patch.
Core localization gives

\[
 e^{-\epsilon_{n,r}|A|}L_A^\tau
 \le K^\tau_{F_A}
 \le e^{\epsilon_{n,r}|A|}L_A^\tau,\qquad
 \epsilon_{n,r}=432\beta_c^2\chi n^2\rho^{mr-2}.
 \tag{BIA11}
\]

For completeness, the relative bound comes from differentiating
log probability of a raw F_A atom as the patch boundary fields
are changed. The derivative is a difference of ordinary spin
means. Express the unpinned mean as a mixture over other raw
F_A atoms, then interpolate the bounded fields produced by those
pins on the deleted graph. The covariance row tail supplies the
second factor. This is why no minimum atom probability appears.

Combine (BIA7), (BIA8), (BIA10) and (BIA11). The pair contribution
is at most
432 beta_c^2 chi n^2 rho^(m(2r+2)-2) times the total core size.
Since m(2r+2)>=mr, the following convenient bound holds:

\[
 \boxed{
 e^{-b_{n,r}\sum_i|A_i|}
 \prod_i L_{A_i}^\tau(s_i)
 \le K^\tau_{\cup_iF_i}(s)
 \le
 e^{b_{n,r}\sum_i|A_i|}
 \prod_i L_{A_i}^\tau(s_i).
 }
 \tag{BIA12}
\]

The product is a normalized raw-core kernel for every fixed tau.
Its factors are finite local kernels. The exact law nu_I used
to average them is unchanged.

## 5. Complete local bad weights and their actual-law norm

For a deterministic separated core family, restrict each factor
to its actual event E_A={all cells of A are bad}, and push it
through any common positive local mark channel. This channel may
include all BM/BRQ response outputs and every full raw bad boundary.
It may also include a bounded insertion exp(V_A) with
|V_A|<=h|A|. Define the exact simultaneous marked measure using
K on the joint raw support, and the local product measure using
the factors L_A in (BIA12).

Positive restrictions and pushforwards preserve the two measure
inequalities. If k=sum_i|A_i|, the complete signed difference has
total variation mass at most

\[
 (e^{b_{n,r}k}-1)e^{hk}
 K^\tau\!\left(\bigcap_i E_{A_i}\right).
 \tag{BIA13}
\]

In this note total variation mass for a signed kernel is its
variation norm; probability distance is one half of that norm.
This convention makes (BIA13) apply directly to unnormalized
positive marked kernels.

The same original joint bad-event estimate, averaged through
(BIA4), gives

\[
 \int K^\tau\!\left(\bigcap_iE_{A_i}\right)d\nu_I(\tau)
 \le q^k,\qquad
 q=(\sqrt2 e^{-K/8})^{1/64}.
 \tag{BIA14}
\]

Since this conditional probability lies in [0,1], for 1<=p<infinity
the resulting bounds are

\[
 \begin{aligned}
 \left\|\|\mathsf L_{\boldsymbol A}^{\,\tau}\|_{\rm var}\right\|_{L^p(\nu_I)}
 &\le e^{(h+b_{n,r})k}q^{k/p},\\
 \left\|\|\mathsf L_{\boldsymbol A}^{\,\tau}
             -\mathsf B_{\boldsymbol A}^{\,\tau}\|_{\rm var}\right\|_{L^p(\nu_I)}
 &\le(e^{b_{n,r}k}-1)e^{hk}q^{k/p}.
 \end{aligned}
 \tag{BIA15}
\]

No marginal probabilities are multiplied under nu_I. The
conditional factorization error was paid before this one common
actual-law integral.

For the coarse core graph let
Delta_r=(4r+5)^3-1. The usual connected-set walk count gives at
most Delta_r^(2(k-1)) rooted cores of size k. Thus, writing
t=exp(a+h)q^(1/p),

\[
 \sum_{A\ni z}e^{a|A|}
 \left\|\|\mathsf L_A^\tau\|_{\rm var}\right\|_p
 \le\frac{te^{b_{n,r}}}{1-\Delta_r^2te^{b_{n,r}}},
 \tag{BIA16}
\]

provided the denominator is positive. The corresponding summed
localization difference is bounded by the same rational function
at te^b minus its value at t. Compatible-family sums use (BIA15)
with their total core size, so the simultaneous bound has the
same paid exponent.

For the existing K_n of order log n and r_n^3 of order log n,
log Delta_r=O(log log n), whereas -log q is of order log n.
This pays the core count. The sharper fixed degree-124 buffered
domain count, and the sectorwise sum avoiding an extra witness
count, remain available from BCF and BCL. Neither count requires
independence of the retained interiors.

## 6. Assemble all actual sectors without discarding the decoder

Let F(S) denote the actual finite core family determined by flags
in Lambda. For a deterministic family F, write
F_raw=union_A F_A and disintegrate the original hidden kernel:

\[
 K^\tau(dS)
 =K^\tau_{F_{\rm raw}}(ds)\,
   \Gamma_F^\tau(dS_{F_{\rm raw}^c}\mid s).
 \tag{BIA17}
\]

The kernel Gamma is the exact original conditional decoder.
For the empty family the raw marginal is the unit mass and
Gamma is K itself.

Define a positive, initially unnormalized joint measure by

\[
 \begin{split}
 \widetilde\mu(d\tau,dS,dF)
 ={}&\nu_I(d\tau)
       \prod_{A\in F}L_A^\tau(ds_A)\,
       \Gamma_F^\tau(dS_{F_{\rm raw}^c}\mid s)\\
    &{}\times {\bf1}_{\{F(S)=F\}} .
 \end{split}
 \tag{BIA18}
\]

The sector indicator is indispensable. It retains the exact
in-window maximality condition and every good-buffer or halo
condition imposed by that finite-window sector. It is applied
after the original decoder. Hence (BIA18) is not the unconstrained product of local
bad probabilities. The reference nu_I is unchanged, but after
this state-dependent selection and normalization the replacement's
interior marginal need not equal nu_I. Its difference is covered
by the full-law estimates below.

For comparison, replacing the product L in (BIA18) by the joint
raw marginal in (BIA17), then summing F, gives exactly mu.
All local raw atoms have positive probability. Therefore the
Radon--Nikodym density is explicitly

\[
 R(\tau,S)=
 \frac{\prod_{A\in F(S)}L_A^\tau(S_{F_A})}
      {K^\tau_{F_{\rm raw}(S)}(S_{F_{\rm raw}(S)})},
 \qquad R=1\text{ when }F(S)=\varnothing .
 \tag{BIA19}
\]

Put U=log R and Z=mu(R), and let hat mu=R mu/Z. Equation
(BIA12) proves the pointwise estimate (BIA1), because actual
cores partition the bad cells:

\[
 \boxed{
 |\log R|\le b_{n,r}\sum_{A\in F(S)}|A|
             =b_{n,r}N_{\rm bad}(S).
 }
 \tag{BIA20}
\]

There is no factor (2r+1)^3 in this estimate. Introducing the
buffered volume before the sectorwise comparison would lose
that improvement unnecessarily.

This is a replacement of complete core factors in a positive
full-spin representation, including every remaining multispin
dependence in Gamma and nu_I. Any deterministic output map, or
any identical stochastic marking of both laws, inherits the
resulting entropy and TV bounds by data processing.

## 7. Rarity pays the normalizer and a quadratic entropy bound

The next argument uses only the original joint bad-cell bound.
It does not apply DSS to the reweighted law or to its hard sectors.
Let N=|Lambda|, Z_b=N_bad, and x=Nq. To avoid confusing a count
with a partition function, Z_b below always denotes the count.
For any integrable original source X, set

\[
 \mu_X=\frac{e^X\mu}{\mu(e^X)},\qquad
 A_X=\frac{\mu(e^{2X})^{1/2}}{\mu(e^X)}\ge1.
 \tag{BIA21}
\]

BE gives E_(mu_X) product_(z in A)b_z<=A_X q^|A|. Expanding
products with nonnegative coefficients yields, for s>=0,

\[
 \begin{aligned}
 E_{\mu_X}Z_b&\le A_Xx,\\
 E_{\mu_X}e^{sZ_b}
 &\le1+A_X\{[1+q(e^s-1)]^N-1\}.
 \end{aligned}
 \tag{BIA22}
\]

The corresponding factorial-moment expansion, with one or two
flag factors singled out, gives

\[
 \begin{split}
 E_{\mu_X}Z_b^2e^{sZ_b}
 \le A_X\bigl[
 Nq e^s B_s^{N-1}
 +N(N-1)q^2e^{2s}B_s^{N-2}\bigr]\\
 \le A_X e^{2s}B_s^N(x+x^2),
 \qquad B_s=1+q(e^s-1).
 \end{split}
 \tag{BIA23}
\]

For N=0 or 1 the absent factorial terms are interpreted as zero.
This is a direct positive-polynomial estimate, not differentiation
of an inequality with an uncontrolled sign.

Tilt both original and replaced full-spin laws by the same X.
Their relative density remains exp(U) divided by its mu_X mean.
Write b=b_(n,r). Jensen, (BIA20) and (BIA22) give

\[
 \boxed{
 -bA_Xx\le
 \log\mu_X(e^U)
 \le\log\{1+A_X(B_b^N-1)\}.
 }
 \tag{BIA24}
\]

For the entropy, let mu_(X,t) be proportional to e^(X+tU) mu.
The exact one-parameter exponential-family identity is

\[
 D(\widehat\mu_X\Vert\mu_X)+D(\mu_X\Vert\widehat\mu_X)
 =\int_0^1\operatorname{Var}_{\mu_{X,t}}(U)\,dt .
 \tag{BIA25}
\]

Its numerator is bounded by
b^2 E_(mu_X)[Z_b^2 e^(bZ_b)]. Its denominator is at least
exp(-b A_X x), uniformly for 0<=t<=1, by Jensen. Equation
(BIA23) now proves (BIA2). In particular,

\[
 \boxed{
 \|\widehat\mu_X-\mu_X\|_{\rm TV}
 \le\frac b2
 \sqrt{A_Xe^{2b+bA_Xx}B_b^N(x+x^2)}.
 }
 \tag{BIA26}
\]

The factor one half follows by adding Pinsker in both directions.
All estimates concern the complete full-spin laws, so they also
control the full recorded law with all original compatibility
constraints. An inverse sector probability never enters.

If A_X is bounded, b tends to zero, and
b(sqrt(x)+x) tends to zero, then

\[
 D_{\rm sym}=O_{A_*}\!\left(b^2(x+x^2)\right),\qquad
 \|\widehat\mu_X-\mu_X\|_{\rm TV}
 =O_{A_*}\!\left(b(\sqrt x+x)\right).
 \tag{BIA27}
\]

The conclusion applies to arbitrary sources satisfying the stated
original Laplace budget. Its proof uses the zero-source
construction U and a change of measure; it does not assert a pair
posterior under a general nonlinear source.

## 8. A growing physical window and the source interface

For a fixed compact physical window, the number of coarse cells
obeys N<=C a^(-3)m^(-3). Choose a dyadic n(a) comparable to
log(1/a), the already compatible K_n of order log n, and the
BCF buffer schedule r_n^3 comparable to log n. Then

\[
 b_{n,r_n}
 =O\!\left(n^2e^{-c n(\log n)^{1/3}}\right),\qquad
 a m r_n\longrightarrow0 .
 \tag{BIA28}
\]

Thus b decays faster than every fixed power of a, whereas x=Nq
is at most C a^(-3)m^(-3). Equations (BIA24)--(BIA27) give
vanishing complete-law replacement errors, uniformly for a
bounded original pressure-source class. Every replaced core
factor depends on retained interiors within a physical buffer
whose thickness tends to zero. Large cores still have their own
physical diameter; no uniform diameter bound is assigned to them.

The exact remaining decoder is retained at every a. Therefore
(BIA28) is not a finite-range approximation of the entire
spin specification. It localizes the exceptional factors in the
specified representation.

The BRR pointwise stochastic-source identity may be attached to
both laws by the same channel. It then reconstructs each law's
block-constant source exactly through that law's own zero-source
decoder. Their source-tilted spin marginals are compared by
(BIA26); an exact decoder from one law is not substituted for
the other without this comparison. The chosen logarithmic block
schedule is inside BRR's pressure window L=o(a^(-3/4)).
The separate smooth-to-block source approximation can therefore
be combined with this exceptional-factor replacement.

## 9. What the new bounds do not remove

The original interior marginal nu_I carries the critical bulk
correlations. The decoder Gamma in (BIA18) still carries the
strong halo and collar dependence, including constraints shared
by different output labels. Product core factors conditional on
nu_I do not imply independent activities after averaging nu_I.
In particular no convergent connected logarithm for the full
critical retained law follows from (BIA15).

The parallel marked-locality manuscript separately controls a
complete conditional marked action for uniformly bounded,
sufficiently separated raw cores. Arbitrarily large actual
components need only the extensive estimate (BIA8) here; they
are not assigned that stronger uniform row condition.

The result improves zero-source exceptional integration: the
complete positive sector representation has a local replacement
whose error is paid by original rare-cell moments. Closing the
strong interior/decoder pair under changing-scale integration,
and producing a positive macroscopic non-Gaussian amplitude,
remain substantive open requirements. The original fixed-power,
full-sequence conformal-limit proposition remains open.

## Source and derivation record

* [balaban-separator-mass.md](balaban-separator-mass.md):
  the previously paid graph constants, arbitrary-field scope,
  and unique conditional kernel on the intersecting separator.
* [balaban-core-localization.md](balaban-core-localization.md):
  BCL1--BCL28, the free-patch core comparison, the exact CW
  disintegration bridge and the full-decoder sector interface.
* [balaban-marked-locality.md](balaban-marked-locality.md):
  the double-boundary-field cross-ratio and simultaneous
  extensive pair-cost bound used in (BIA6)--(BIA8).
* [balaban-buffered-component.md](balaban-buffered-component.md)
  and [balaban-exceptional-response.md](balaban-exceptional-response.md):
  actual buffered geometry, common chart, and joint original
  bad-event estimates.
* [balaban-weighted-activity.md](balaban-weighted-activity.md):
  the earlier positive free-energy budget. The present
  factorial-moment calculation gives a quadratic small-error
  entropy estimate for the actual replacement density.
* Ding--Song--Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
  Corollary 1.3, equation (1.4): the primary arbitrary-real-field
  entrywise covariance comparison was consulted at this scope.

The simultaneous local-factor assembly, its exact sector density,
and the rarity-weighted full-law entropy estimates are derived
in this note. No numerical certificate was needed or rerun.
