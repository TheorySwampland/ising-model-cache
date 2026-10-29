# Source-weighted collar certificates for the replica LP

Research baseline: `f6a4090f4d374749c4c7fc8757a9da56e3d029e4`.
This is a third-batch author derivation. The original conformal-limit
problem remains open. The new result concerns the **whole mixed-DLR
replica relaxation**, including its correlated boundary records. It
does not assert a uniform critical collar estimate or a positive
macroscopic Binder ratio.

Fourth-batch continuation:
[collar-moment-stability.md](collar-moment-stability.md), CM3--CM25,
removes the logarithmic loss for fixed-degree source polynomials by
using plus-law odd Gaussian pairing bounds and monotone polynomial
envelopes. Its sufficient Binder rule is `m^2<=v_0/1600^2`, with the
same full mixed-DLR and finite-free Binder premises. The bounds below
remain valid. [replica-factorization.md](replica-factorization.md)
separately bounds replica dependence relative to the law's own common
marginal, rather than its distance to the finite-free reference.

## 1. The quantity that replaces a microscopic occurrence count

Let `Lambda` be a finite induced subgraph of the original lattice, with
all its actual nearest-neighbor boundary edges. Fix a nonzero finite
nonnegative source supported inside it:

\[
 X=\sum_{x\in\Lambda}w_x\sigma_x,\qquad
 v_0=\langle X^2\rangle_\Lambda^{\mathrm f}>0,
 \qquad m=\langle X\rangle_\Lambda^+,
 \qquad u=\frac{m}{\sqrt{v_0}}.
 \tag{CW1}
\]

The free reference has **the same interior graph and couplings**, with
the boundary edges removed. The plus law fixes every actual external
neighbor to plus. Neither is an artificial assignment of free
boundary conditions to the infinite-volume target.

The earlier [replica note](replica-bootstrap-lift.md), RL12--RL14,
bounds a local polynomial's LP diameter by its absolute spin-occurrence
sum times finite plus magnetizations. For a growing fourth-order source
this introduces a total-weight factor of order `(sum w)^4`.
Here the source is treated before expansion into individual spins.
For every fixed moment degree `p`, the new bound is

\[
 \text{diameter of normalized source moments}
 \le C_{p,k}\,u[1+\log(1/u)]^{(p-1)/2}
 \quad(0<u\le\tfrac12).
 \tag{CW2}
\]

The constants count the number `k` of replicas, not the number of source
sites. Formula CW9 below gives the nonasymptotic bound. In particular,
two replicas suffice for the complete fourth deficit and its variance
denominator. The pinned correction remains a separate observable.

The source-weighted mean `u` is still a substantive boundary quantity.
Replacing the previous large coefficient by `u` identifies the exact
finite input needed; it does not bound that input uniformly in scale.

## 2. Full mixed DLR, and a reference which need not be feasible

Let `pi` be any nonnegative joint probability table on `k` copies of
`Lambda` and their external neighbor spins. Impose the exact heat-bath
equations at **every interior site in every copy**, tested against all
functions of every other spin in every copy. The conditional-product
argument RL9 gives

\[
 \pi(d\sigma^{(1)},\ldots,d\sigma^{(k)}\mid b_1,\ldots,b_k)
 =\bigotimes_{r=1}^k\gamma_\Lambda^{b_r}(d\sigma^{(r)}).
 \tag{CW3}
\]

The joint boundary law is arbitrary. Independent copy flips and copy
permutations may be added but are not needed here. One-copy DLR tests
alone do not imply CW3 and do not suffice for this theorem.

We compare any two such laws, and also compare either with
`rho_0=(gamma_Lambda^f)^{tensor k}`. The latter is used only as a
reference distribution; it need not be a member of the chosen
boundary-table feasible set. The proof below applies equally to a copy
with zero boundary field. No spurious boundary realization of `rho_0`
is assumed.

The restriction of the actual infinite-volume free product state is
feasible. Thus a conclusion for every feasible `pi` is an outer
certificate for the prescribed model. The finite argument works at
every fixed ferromagnetic coupling; criticality enters only when
discussing growing collars.

## 3. Conditional concentration and a finite variance enclosure

The published Ding--Song--Sun inequality, Corollary 1.3, states that
on the finite interior pair graph, at every real site field `h`,

\[
 \operatorname{Cov}_h(\sigma_x,\sigma_y)
 \le\langle\sigma_x\sigma_y\rangle_0.
 \tag{CW4}
\]

Multiplication by `w_x w_y>=0` and summation gives
`Var_h(X)<=v_0`. This is an entrywise comparison used on a nonnegative
source, not a signed-vector Loewner comparison. It remains applicable
after adding `z w` for **any real** `z`. Two integrations of the source
log-partition function therefore yield

\[
 \log\langle e^{z(X-\langle X\rangle_h)}\rangle_h
 \le\tfrac12v_0z^2\qquad(z\in\mathbb R).
 \tag{CW5}
\]

For an actual boundary record `b`, ferromagnetic order puts its mean
between `-m` and `m`. If `Y=X/sqrt(v_0)`, CW5 implies, under every
conditional law, every boundary mixture, and the free reference,

\[
 \Pr(|Y|>t)\le2\exp[-(t-u)^2/2]\qquad(t\ge u).
 \tag{CW6}
\]

Session 4's `boundary-response.md`, BR5--BR8, already uses CW4 to
obtain two-sided concentration along its positive boundary path.
That concentration mechanism is inherited. The use here is its
combination with the complete mixed-DLR conditional-product structure
to bound a correlated replica relaxation.

There is also a useful normalization enclosure. Write
`v_infty=E_mu X^2` for the actual zero-field free state. By GKS domain
monotonicity and total variance after conditioning its exterior,

\[
 v_0\le v_\infty
 =E\operatorname{Var}(X\mid b)+E\langle X\rangle_b^2
 \le v_0+m^2,
 \qquad 1\le\frac{v_\infty}{v_0}\le1+u^2.
 \tag{CW7}
\]

Here the actual free state is spin-flip symmetric. CW7 supplies a
finite normalization interval without using its unknown variance as
an input to CW1. It does not assert the lower inequality for every
arbitrary boundary condition separately.

## 4. Coupling the complete boundary mixtures

Fix two boundary tuples, or one tuple and the zero-field reference.
For each copy use the monotone heat-bath grand coupling of its
all-minus, all-plus, and two intermediate field laws. Its limiting
source variables satisfy

\[
 |Y_r-Y'_r|\le Y_r^+-Y_r^-\quad\hbox{pointwise},
 \qquad E|Y_r-Y'_r|\le2u.
 \tag{CW8}
\]

Separate random streams for the copies preserve the conditional
products in CW3 on both sides. The two boundary tuples themselves
may be sampled from any coupling of their joint laws. Consequently
CW8 remains true after mixing, irrespective of intercopy boundary
dependence. For the free reference, its conditional law is independent
of the sampled tuple, so its output is indeed a product of free laws.

This immediately bounds the difference of expectations of any
`L`-Lipschitz function of `k` source coordinates, in the `ell^1` metric,
by `2kLu`. The polynomial bound needs the additional concentration
input because its derivative is unbounded uniformly in source size.

Let `alpha=(alpha_1,...,alpha_k)` have nonnegative integer entries and
total degree `p>=1`. For `T>u`, set

\[
 \begin{aligned}
 H_p(T,u)&=T^p e^{-(T-u)^2/2}
       +p\int_T^\infty t^{p-1}e^{-(t-u)^2/2}\,dt,\\
 \Delta_{p,k}(u,T)&=2puT^{p-1}+4kH_p(T,u).
 \end{aligned}
 \tag{CW9}
\]

Then every two laws in the augmented comparison family satisfy

\[
 \boxed{
 \left|E\prod_rY_r^{\alpha_r}
       -E\prod_r(Y'_r)^{\alpha_r}\right|
 \le\Delta_{p,k}(u,T).
 }
 \tag{CW10}
\]

**Proof.** Clip every coordinate to `[-T,T]`. The clipped monomial
has coordinate Lipschitz constants `alpha_r T^{p-1}`. CW8 bounds
the difference of its expectations by `2puT^{p-1}`. If
`M=max_r |Y_r|`, clipping preserves the sign of the monomial and
decreases its absolute value. Its error is at most
`M^p 1_{M>T}`. By CW6 and a union bound,

\[
 E[M^p1_{M>T}]
 =T^p\Pr(M>T)+\int_T^\infty pt^{p-1}\Pr(M>t)\,dt
 \le2kH_p(T,u).
 \tag{CW11}
\]

Apply this once to each law. No independence between the source
coordinates is used in this tail bound.

For a polynomial, sum CW10 with its absolute coefficients, keeping
each monomial's degree and the number of used copies. Choosing
`T=u+sqrt(4 log(e/u))` gives CW2. The extra factor `u` in the tail
`exp[-(T-u)^2/2]=u^2/e^2` absorbs its additional half power of the
logarithm. If `u=0`, CW8 itself makes every source-coordinate law in
the comparison family identical, and the error is zero.

## 5. A fourth-moment formula with elementary certified constants

For two copies take `p=4`. Put `T=u+q`, `q>0`. Since
`t^3<=(T/q)^3(t-u)^3` for `t>=T`, and

\[
 \int_q^\infty s^3e^{-s^2/2}\,ds=(q^2+2)e^{-q^2/2},
\]

the same bound works for both `Y_1^4` and `Y_1^2Y_2^2`:

\[
 \boxed{
 \varepsilon(u,q)=8u(u+q)^3+
 8\left[(u+q)^4+4(1+u/q)^3(q^2+2)\right]e^{-q^2/2}.
 }
 \tag{CW12}
\]

One-copy fourth moments could use a smaller tail constant, but no
improvement is needed for this interface. For fixed `q`, the right
side is increasing in `u>=0`, so a certified upper bound on `u` can
be substituted directly.

For an explicit rational acceptance condition, suppose

\[
 m^2\le2^{-40}v_0.
 \tag{CW13}
\]

Use `u_*=2^{-20}`, `q=8`, and the elementary estimate
`e^{-32}<2^{-32}`. The entirely rational upper bound is

\[
 \varepsilon_*
 =\frac{2540573026199774289772214239233}
        {649037107316853453566312041152512}
 <\frac1{250}.
 \tag{CW14}
\]

This is a conservative illustrative threshold, not an optimized
critical constant. The [finite checker](replica-collar-certificate.py)
reproduces the fraction, its strict comparison, and the ratio margins
below with exact integers. It does not certify CW13 for a critical
three-dimensional source or verify the published DSS theorem.

## 6. A certified normalized Binder interval

For a feasible law `pi`, define

\[
 a_\pi=E_\pi(Y_1^2Y_2^2),\quad
 b_\pi=E_\pi Y_1^4,\quad
 \mathcal B_\pi=3-\frac{b_\pi}{a_\pi}.
 \tag{CW15}
\]

The copy-symmetrized version has the same bounds. At the independent
free reference, `a_0=1`; write `b_0=E_f X^4/v_0^2` and
`B_0=3-b_0`. The ordinary zero-field ferromagnetic fourth-moment
inequality and Jensen give `1<=b_0<=3`, hence `0<=B_0<=2`.

If a value of CW12 is at most `epsilon<1`, CW10 gives

\[
 a_\pi\ge1-\epsilon>0,\qquad
 |a_\pi-1|\le\epsilon,\quad |b_\pi-b_0|\le\epsilon,
\]

and therefore

\[
 \boxed{
 |\mathcal B_\pi-B_0|
 \le\frac{4\epsilon}{1-\epsilon}.
 }
 \tag{CW16}
\]

For any two feasible laws, use CW10 directly to compare their `a`
and `b`. Since each `b<=3+epsilon` and `a>=1-epsilon`, this also gives

\[
 \operatorname{diam}\{\mathcal B_\pi\}
 \le\frac{4\epsilon}{(1-\epsilon)^2}.
 \tag{CW17}
\]

In unnormalized variables CW15 is exactly the linear-fractional
objective with numerator `E[3 X_1^2 X_2^2-X_1^4]` and denominator
`E[X_1^2 X_2^2]`. The normalization `sqrt(v_0)` cancels. The positive
denominator permits the same exact LP conversion as RL19--RL20.
In addition to the old finite-energy floor, CW16 now gives the
source-adapted floor `(1-epsilon)v_0^2` on the entire feasible set.

For the actual free product state, CW15 equals its actual Binder ratio
`B_infty=3-E_mu X^4/(E_mu X^2)^2`. Thus a certified finite-free bound
`B_0>=b` and a collar certificate imply

\[
 B_\infty\ge b-\frac{4\epsilon}{1-\epsilon}.
 \tag{CW18}
\]

As a completely explicit acceptance rule, CW13 together with
`B_0>=1/8` gives, **for every feasible replica law and the actual state**,

\[
 \mathcal B_\pi>
 \frac18-\frac4{249}=\frac{217}{1992}>\frac1{10}.
 \tag{CW19}
\]

This is a conditional implication with fully specified finite inputs.
No such sequence of critical inputs has been produced in this batch.

### 6.1 Fixed mixed source families and signed probes

CW8--CW11 also apply to a fixed list of source coordinates, with more
than one coordinate allowed in the same copy. Give each nonnegative
source its own finite-free variance proxy and boundary ratio `u_j`.
For a degree-`p` monomial in `d` such coordinates, replace its coupling
term by `2 T^(p-1) sum_j alpha_j u_j` and its tail bound by the union
bound over those `d` coordinates. No independence within a copy is
assumed. Thus the same finite interface controls a fixed mixed source
jet, rather than only a single scalar fourth moment.

There is a precise signed-source variant. For real weights `a_x`,
use the envelope `w_x=|a_x|`, and normalize `sum a_x sigma_x` by
`sqrt(v_0(w))`. FKG gives nonnegative conditional covariance entries;
together with DSS this bounds its conditional variance by `v_0(w)`.
Its conditional mean is bounded by `m(w)`, and the absolute source
difference in the monotone coupling is bounded by the envelope's
plus-minus difference. CW6 and CW10 therefore remain valid with
`u(w)`, for those signed normalized moments.

The free second moment of this signed normalized source need not
equal one. Nor does the nonnegative-source fourth-cumulant sign
automatically transfer to signed weights. Consequently CW7 and
CW16--CW19 are not asserted with a signed source's own variance.
To form such a ratio one must additionally certify its free variance
relative to the envelope and its fourth moment, then perform the
same elementary denominator calculation with those actual constants.
This keeps cancellation costs explicit when using the interface for
mixed test functions.

## 7. What a finite computation must supply

For a chosen finite source and collar, the required inputs are `m`,
`v_0` and a free-box Binder interval. These are properties of actual
finite pair-Ising models. They can be bounded by finite probability
LPs with their **actual boundary prescription**, or by exact finite
partition calculations. A floating-point simulation is not a
certificate for any of these inputs.

The seven-site prototype with only the central heat-bath equation
does not meet CW3 for a source involving its leaves. To make those
seven sites interior, all six leaf neighborhoods must also be
included; on the cubic lattice their union is the twenty-five-site
`ell^1` ball of radius two. The collar theorem must not be applied
to the smaller central-only relaxation under a different name.

With rational source weights and homogeneous `t=tanh beta`, each
finite partition ratio is a rational function: expand the positive
edge factors `1+t sigma_x sigma_y`, keeping actual plus boundary
factors. A parameter interval certificate must control the rational
functions throughout the interval, with positive denominator bounds.

There is one legitimate endpoint simplification. Both `m(t)` and
`v_0(t)` are nondecreasing for `t>=0`, by GKS on the graph with a
fixed plus ghost and on the free graph, respectively. Consequently

\[
 \frac{m(t)^2}{v_0(t)}
 \le\frac{m(t_+)^2}{v_0(t_-)}
 \quad(t\in[t_-,t_+]).
 \tag{CW20}
\]

This bounds two separately monotone functions; it does not assert
monotonicity of their ratio or of the Binder ratio. A Binder lower
bound still needs its own continuous-interval proof. The interval
must be rigorously known to contain `beta_c` after the change of
variables. No fitted critical temperature is substituted.

At exact criticality and a fixed source, plus-state magnetization
continuity and Gibbs uniqueness make `m` tend to zero as the collar
grows, while `v_0` tends to a positive value. CW2 then quantifies the
source-moment convergence of the full replica hierarchy. It does not
give a radius at which CW13 will hold. A broad parameter interval
extending into the ordered phase need not have this convergence
uniformly; narrowing it is a separate critical-parameter problem.

A possible shortcut through a published power bound for the wired
one-arm probability was also checked. Van Engelenburg--Garban--Panis--
Severo, [arXiv:2510.23423v1](https://arxiv.org/html/2510.23423v1),
Theorems 1.2 and 1.4 and Section 3.2, give their wired upper bounds in
dimensions above four and in dimension four. Their Section 4.6.3
concerns the free/infinite-volume three-dimensional one-arm event,
under an exponent-existence assumption. Those statements do not
supply the three-dimensional plus-boundary upper modulus required
here. No power-law collar radius is inferred from them.

## 8. Relation to the current localization result and the scale gap

Session 3's [native-window.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/native-window.md),
NW21--NW24, already proves a stronger **actual free-box comparison**
for a critical source supported in radius `R` and an outer free box
of radius `L`: its Binder error is `O(R/L)`, without a logarithmic
loss. That theorem uses the true source-weighted two-current marked
record and its exact total-variation comparison. It is inherited and
is not replaced or improved here.

The different object in CW10--CW17 is every law in the mixed-DLR LP,
including arbitrary correlated boundary tuples which are not the
boundary law of the original free product state. The native-current
argument cannot be assigned to those tuples without a new
realizability argument. CW3, monotone coupling and conditional
concentration do apply to them and supply the stated relaxation
diameter. For a computation of only the actual free-box Binder,
the existing current comparison can be preferable.

Neither comparison proves a positive Binder at all large scales.
A finite certificate satisfying CW19 establishes a result for the
chosen source and collar. A finite-to-infinite **scale induction**
would still need a mechanism ensuring comparable acceptance conditions
at subsequent source scales, with exact criticality retained.
The openness obstruction in [finite-scale-gates.md](finite-scale-gates.md)
continues to apply. A bounded `u_R` at a fixed collar ratio is also
different from the small `u` used here; the definitions and quantifiers
must not be interchanged.

For diffuse smooth nonnegative sources, a positive complete Binder
can subsequently be transferred to the nonlinear pinned fraction
using session 3's `pin-evolution.md`, PE12--PE13, as already recorded
in [collective-transport.md](collective-transport.md). That transfer
does not turn the three-copy pinned observable itself into a
source-only polynomial satisfying CW10.

## Sources and finite-check scope

- Ding--Song--Sun, *A New Correlation Inequality for Ising Models with
  External Fields*, [arXiv:2107.09243v3](https://arxiv.org/abs/2107.09243v3),
  Corollary 1.3, equation (1.4). The primary PDF and exact arbitrary
  field hypotheses were read. This is the published input CW4;
  no arbitrary-field signed-vector domination is used.
- Session 4 [boundary-response.md](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/boundary-response.md),
  read in full at the research baseline, BR5--BR8: the already used
  DSS concentration mechanism. Its uniform boundary-mean premise
  remains open.
- [replica-bootstrap-lift.md](replica-bootstrap-lift.md), RL8--RL12 and
  RL15--RL20: full mixed-DLR disintegration, the earlier microscopic
  error budget and the exact positive-denominator LP conversion.
- Session 3 `native-window.md`, read in full at the research baseline:
  actual native-record and free-box comparisons, distinctly scoped
  above. No new verification of its inherited current inputs was run.
- Critical uniqueness and the zero-field fourth-moment inequality
  are the published inputs already recorded in the replica note and
  the native-current source ledger. Only the fixed-source convergence
  paragraph and the bound `b_0<=3`, respectively, use them.

The new finite script verifies CW14 and the rational acceptance
margins. The analytic coupling, concentration and moment arguments
are given above as author derivations, without an independent review
claim. No exact checker from a previous batch was rerun.
