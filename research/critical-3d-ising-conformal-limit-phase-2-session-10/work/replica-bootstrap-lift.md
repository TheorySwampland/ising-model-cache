# Linear replica certificates for pinned response and normalized deficits

Date: 2026-10-29 (UTC). Session-10 second exploration batch, based on
`ising-model-cache@b5775d1ec486153a2fba37a7ec23cbb7b6e922b5`.
The root `AGENTS.md` and the complete unit `ENTRY.md` were reread. Other
units are read-only. This is an author derivation and a finite certificate
interface, not an independent review or a claim of a new general lifting
method.

## 1. Result and purpose

The first batch's field-removal constraint FP14 is polynomial in ordinary
moments. It cannot be inserted unchanged as an LP row. This note gives
an exact alternative:

1. Its apparent fourth-degree terms cancel. Three independent replicas
   suffice to represent both the pinned kernel and the field-removal cut
   as linear expectations of explicit finite spin polynomials.
2. Full probability positivity and **mixed** single-site Gibbs equations
   define a genuine linear outer hierarchy containing the actual product
   critical state. At finite support it does not assume replica
   independence. A boundary disintegration identifies exactly what extra
   couplings that relaxation allows.
3. A finite plus-boundary magnetization controls the width of this full
   hierarchy for fixed local objectives. Critical uniqueness makes the
   bounds converge, without supplying a critical spatial rate.
4. A positive denominator permits an exact linear-fractional formulation
   for the Binder ratio or the normalized pinned budget. There is no need
   to treat a ratio as a linear moment.

The companion `bootstrap-field-cuts.md` supplies a smaller practical
alternative for the seven-site example: interval-valid affine cuts and
an explicit positive lower certificate over its entire stated family.
The present construction is a general architecture, not a large LP solve.

Fourth-batch continuations separate two remaining errors:
[replica-factorization.md](replica-factorization.md) bounds dependence
relative to the common one-copy marginal quadratically in conditional
moment oscillations, while
[collar-moment-stability.md](collar-moment-stability.md) gives linear
source-moment convergence to the finite-free reference without a
logarithmic loss. [replica-extendibility.md](replica-extendibility.md)
identifies the mixture left by arbitrarily many exchangeable copies
and gives a witness using genuine cubic-lattice volumes with all seven
star sites interior. More replicas alone do not select the physical
boundary law.

## 2. Degree cancellation and three-copy observables

Use the original zero-field free state. For four distinct sites put

\[
 m=G_{ia},\quad u=G_{ib},\quad v=G_{ic},\quad
 x=G_{ab},\quad y=G_{ac},\quad z=G_{bc},\quad
 w=\langle\sigma_i\sigma_a\sigma_b\sigma_c\rangle.
 \tag{RL1}
\]

Here `w` is a moment, not a source weight. The pinned kernel and the
cleared field-removal polynomial are

\[
 K=mz+uy+vx-w-2muv,
 \qquad
 F_t=(1-tm)K-2t(x-mu)(y-mv).
 \tag{RL2}
\]

For `a~i`, FP14 proves `F_t>=0`. Direct expansion gives

\[
 \boxed{
 F_t=K+t\bigl(mw-m^2z+muy+mvx-2xy\bigr).
 }
 \tag{RL3}
\]

In particular, the two occurrences of `2t m^2uv` cancel. All remaining
products have moment degree at most three.

For a spin set `A`, write `S_A^(r)=prod_{j in A} sigma_j^(r)` in copy
`r`. For a product of at most three ordinary moments, define its lift by

\[
 \mathcal L(m_{A_1}\cdots m_{A_j})
 =\operatorname{Sym}_3
   \left[\prod_{r=1}^j S_{A_r}^{(r)}\right],\qquad j\le3,
 \tag{RL4}
\]

where unused factors are one and `Sym_3` averages over all six copy
permutations. Extend `L` linearly. Then

\[
 E_{\mu^{\otimes3}}\mathcal L(P)=P((m_A)_A)
 \tag{RL5}
\]

for every moment polynomial of degree at most three. Thus

\[
 E_{\mu^{\otimes3}}\Phi_K=K,\qquad
 E_{\mu^{\otimes3}}\Phi_F(t)=F_t,\qquad
 \Phi_K=\mathcal L(K),\quad \Phi_F(t)=\mathcal L(F_t).
 \tag{RL6}
\]

The actual model therefore satisfies the **linear** inequalities
`E Phi_K>=0` and, when `a~i`, `E Phi_F(t)>=0`. Linearity here is in
joint replica probabilities. It does not mean that arbitrary finite
replica candidates factor into three copies of a common marginal.

The full fourth defect requires only two copies:

\[
 D_4(i,a,b,c)=mz+uy+vx-w,
 \qquad \Phi_D=\mathcal L(mz+uy+vx-w).
 \tag{RL7}
\]

Repeated physical sites may be handled by reducing each spin monomial
modulo `sigma_j^2=1` before applying RL4. The distinct-site compiler below
does not itself certify every such specialization.

### 2.1 The same lift represents the three-terminal cubic correction

The companion [collective-transport.md](collective-transport.md), CT34,
isolates a cubic cross-correlation as the first additional term after a
three-terminal elimination. It also fits the present three-copy
architecture. For two triples `A,B` of distinct sites within each triple,
write `m_C=E sigma_C` and

\[
 W_A=\sigma_A-\sum_{a\in A}m_{A\setminus a}\sigma_a,
 \qquad
 W_B=\sigma_B-\sum_{b\in B}m_{B\setminus b}\sigma_b.
\]

Expanding the product gives exactly

\[
 \begin{aligned}
 E[W_AW_B]={}&m_{A\triangle B}
 -\sum_{a\in A}m_{A\setminus a}\,m_{\{a\}\triangle B}
 -\sum_{b\in B}m_{B\setminus b}\,m_{A\triangle\{b\}}\\
 &+\sum_{a\in A,b\in B}
 m_{A\setminus a}\,m_{B\setminus b}\,m_{\{a\}\triangle\{b\}}.
 \end{aligned}
 \tag{RL7a}
\]

All products again have degree at most three. Applying RL4 therefore
turns this six-point correction into a linear objective in the same
replica hierarchy. For disjoint triples its coefficient-weighted spin
occurrence sum is at most `6(1+3+3+9)=96`; the finite-boundary argument
below gives interval width at most `192 B_N`, with `B_N` maximized over
the six marks. Overlap only reduces the spin-set sizes after Boolean
reduction. This supplies a concrete bootstrap target for the exact
three-terminal correction, without asserting the sign of an off-diagonal
cubic cross-correlation. The identity follows from the displayed product
expansion; it is not one of the four-site rows compiled by the accompanying
script.

**Third-batch sign cuts.**
[cubic-terminal-sign.md](cubic-terminal-sign.md), CS9--CS15, supplies
six directional Ellis--Monroe rows and a compact paid-sign bound for
this objective. Four replicas prove the underlying classical sign,
but every resulting term uses at most three original moments, so
these are valid affine cuts in the present three-copy architecture.
The universal row is `E[W_A W_B]+permanent(G_AB)>=0`; the stronger
unrestricted row `E[W_A W_B]>=0` has not been proved here.

## 3. A probability-positive mixed-DLR hierarchy

Let `Lambda_N=[-N,N]^3`, let `partial_ext Lambda_N` be its external
nearest-neighbor boundary, and let
`S_N=Lambda_N union partial_ext Lambda_N`. At level `N`, the unknown is
a probability law `pi_N` on the `k`-copy spins of `S_N`, with fixed
`k=3` for RL6. Require all configuration probabilities to be nonnegative
and sum to one.

For each interior site `x`, copy `r`, and every function `f` of the
other spins in **all copies** on `S_N`, impose

\[
 E_{\pi_N}\left[
 \left(\sigma_x^{(r)}-
 \tanh\!\left(\beta\sum_{y\sim x}\sigma_y^{(r)}\right)\right)f
 \right]=0.
 \tag{RL8}
\]

It suffices to use indicators of assignments of those other spins, or
the complete Walsh basis. These are linear equations. The coefficient
`tanh(beta s)`, `s in {-6,-4,-2,0,2,4,6}`, is a rational function of
`t=tanh beta`, with positive denominators for `0<t<1`.

Independent copy flips, copy permutations, and supported lattice
symmetries may also be imposed. So may the linear lifts of valid GKS,
GHS, field-removal and other moment-polynomial constraints. Every added
row must be justified for the actual product state. Neither the full
FKG lattice condition on `pi_N` nor nonlinear factorization identities
are required by this LP definition.

The projection of `mu_beta^f tensor ... tensor mu_beta^f` is feasible
at every `N`: conditional on all other spins, the heat-bath rule in a
copy sees only its six neighbors in that copy. This proves the needed
outer-bound property even when Gibbs uniqueness is unavailable.

### 3.1 What the finite relaxation actually allows

Let `b=(b_1,...,b_k)` be the complete tuple of boundary spin records.
For every `b` with positive `pi_N` probability, RL8 implies

\[
 \boxed{
 \pi_N(d\sigma_{\Lambda_N}^{(1)},...,d\sigma_{\Lambda_N}^{(k)}\mid b)
 =\bigotimes_{r=1}^k\gamma_{\Lambda_N,\beta}^{b_r}
      (d\sigma_{\Lambda_N}^{(r)}).
 }
 \tag{RL9}
\]

**Proof.** With the boundary fixed, the indicator versions of RL8 give
each interior spin its strictly positive Ising conditional probability.
Two configurations differing at that spin have the usual Boltzmann
probability ratio. Positivity propagates along the connected finite
configuration hypercube. All probability ratios are consequently those
of the finite Gibbs weight. That weight has no intercopy interactions,
so its unique normalized law is the product in RL9. Equivalently, each
single-site heat-bath update preserves the conditional law, and the
finite irreducible chain has the displayed unique stationary law.

Thus `pi_N` is a mixture of products of finite Gibbs laws, with an
arbitrary **joint boundary law**. Correlation between those boundary
records is the precise source of finite-level replica dependence.
Replica symmetry or equal one-copy marginals alone does not remove it.
Testing DLR only against functions in the same copy would not imply
RL9; the mixed test functions are essential.

### 3.2 Monotone bounds and the unique-state limit

Choose nested supports and impose a compatible growing family of valid
rows. Projection of a feasible level `N+1` law to level `N` is feasible.
For any fixed local replica polynomial `Phi`, its LP lower bound
increases and its upper bound decreases with `N`.

At a parameter with a unique Gibbs state `mu`, both limits equal
`E_{mu^tensor k} Phi`. One proof takes a diagonal subsequence of all
finite marginals, uses full probability positivity for consistency,
and passes RL8 to the limit. Conditioning on all copies except one
leaves a Gibbs law for that copy; uniqueness identifies it with `mu`
independently of the conditioning. Repeating this proves the product
law. Section 4 gives a more quantitative finite-boundary proof.

For the specified nearest-neighbor critical 3D Ising model, uniqueness
at `beta_c` is a published input, supplied by the vanishing critical
spontaneous magnetization and the usual monotone comparison of Gibbs
states. Therefore the lifted hierarchy converges to the actual nonlinear
local objectives at the exact critical parameter.

This is a fixed-observable convergence statement. It neither provides
a rate as the physical source support grows nor identifies `beta_c`
with a numerical estimate. Over an interval extending above criticality,
the actual free product state remains feasible, but the uniqueness
conclusion is not asserted uniformly over the interval.

## 4. A finite boundary certificate for hierarchy width

Put

\[
 b_N(x)=\langle\sigma_x\rangle_{\Lambda_N,\beta}^{+}.
 \tag{RL10}
\]

For a finite polynomial in the replica spins, after Boolean reduction,
write

\[
 \Phi=\sum_{\boldsymbol A}c_{\boldsymbol A}
       \prod_{r=1}^k S_{A_r}^{(r)},\qquad
 a_{r,x}(\Phi)=\sum_{\boldsymbol A:\,x\in A_r}
                  |c_{\boldsymbol A}|.
 \tag{RL11}
\]

For any two feasible full mixed-DLR laws `pi_N,rho_N`, whose objective
support is contained in the interior,

\[
 \boxed{
 |E_{\pi_N}\Phi-E_{\rho_N}\Phi|
 \le2\sum_{r,x}a_{r,x}(\Phi)b_N(x).
 }
 \tag{RL12}
\]

**Proof.** Disintegrate both laws as in RL9. For each copy, use the
monotone finite-volume heat-bath coupling of its two boundary laws
between the all-minus and all-plus chains. The plus-minus disagreement
probability at `x` is
`(E sigma_x^+ - E sigma_x^-)/2=b_N(x)`. Separate random streams for
different copies preserve the conditional products in both laws, even
when each boundary tuple has arbitrary dependence between its entries.
If the extreme spins agree at a site, the two intermediate spins agree
there. A product spin monomial differs by at most two and can differ
only if at least one of its sites disagrees. The union bound for each
monomial and the triangle inequality prove RL12.

Consequently RL12 bounds the entire LP interval width, not merely the
distance between one candidate and a separately chosen finite box law.
It also bounds the error relative to the actual product state, which
is feasible. Additional valid LP rows can only narrow the interval.

For the explicit lifts above, the coefficient-weighted occurrence sums
obey

\[
 \sum_{r,x}a_{r,x}(\Phi_K)\le28,\qquad
 \sum_{r,x}a_{r,x}(\Phi_D)\le16,\qquad
 \sum_{r,x}a_{r,x}(\Phi_F(t))\le28+32t.
 \tag{RL13}
\]

Let `B_N=max_{x in {i,a,b,c}} b_N(x)`. It follows that the interval
widths are at most

\[
 56B_N\quad(K),\qquad32B_N\quad(D_4),\qquad
 (56+64t)B_N\le72B_N\quad(F_t,\ t\le1/4).
 \tag{RL14}
\]

At criticality, for a fixed set of sites, `B_N` tends to zero. Thus a
certified finite plus-boundary magnetization is a sufficient finite
error certificate for these nonlinear local observables. The decay
rate of `B_N` is an additional model estimate; RL14 does not create it.

For nonnegative finite source weights `w_i`, put `W=sum_i w_i`.
Summing the four-site lifts yields the safe source-level coefficient
bound `sum a(Phi_K(w))<=28W^4` and hence width at most `56W^4 B_N`,
where `B_N` is maximized over the source support. This cost explains
why fixed-support convergence alone does not close a growing-source
continuum estimate. A support-dependent norm or sharper boundary
influence estimate is still needed.

**Third-batch continuation.** For complete source moments and the
Binder ratio, [replica-collar-width.md](replica-collar-width.md) now
gives a different bound on this same full mixed-DLR feasible set.
Writing `u=<X>_Lambda^+/sqrt(<X^2>_Lambda^f)`, its normalized
degree-`p` width is at most `C_{p,k} u[1+log(1/u)]^((p-1)/2)` for
small `u`, with explicit constants and denominator margins for
`p=4`. The proof keeps arbitrary joint boundary laws, using their
conditional product structure, monotone coupling and the published
DSS concentration inequality. It does not supply a critical
scale-uniform estimate for `u`, and the source-only bound is not
silently assigned to the root-weighted pinned correction.

## 5. Normalized source objectives as exact linear-fractional problems

Let `X^(r)=sum_i w_i sigma_i^(r)` for fixed nonnegative finite weights
in the interior. At the product zero-field law, `v=E X^2` and

\[
 \begin{aligned}
 \Xi&=(X^{(1)})^2(X^{(2)})^2,
 &E\Xi&=v^2,\\
 \Psi_D&=3\Xi-(X^{(1)})^4,
 &E\Psi_D&=3v^2-E X^4,\\
 \Psi_K&=\Psi_D-
 2\sum_iw_i\prod_{r=1}^3(\sigma_i^{(r)}X^{(r)}),
 &E\Psi_K&=\mathcal K(w).
 \end{aligned}
 \tag{RL15}
\]

Copy symmetrization may be applied to every polynomial. In particular,
the Binder ratio and normalized pinned budget are the ratios of the
corresponding **linear** expectations of `Psi` and `Xi` in this lift.

### 5.1 A denominator floor valid throughout the relaxation

For a conditional one-copy Gibbs law in RL9, the field seen by a spin
after conditioning on all other spins has modulus at most `6 beta`.
Thus its variance is at least `q_beta=sech^2(6 beta)`. FKG in that finite
pair-interaction law, including its possibly signed boundary fields,
gives nonnegative covariances. Therefore

\[
 E_{\gamma^b}X^2\ge\operatorname{Var}_{\gamma^b}(X)
 \ge q_\beta\sum_iw_i^2.
\]

Conditional independence of the copies in RL9, followed by averaging
the joint boundary law, proves

\[
 \boxed{
 E_{\pi_N}\Xi\ge q_\beta^2\left(\sum_iw_i^2\right)^2
 \ge\frac1{36}\left(\sum_iw_i^2\right)^2>0
 }
 \tag{RL16}
\]

for a nonzero source and `t in [1/5,1/4]`. The last rational constant
uses the already certified `q_beta>=1/6` from FP11; it is not rechecked
here. This denominator floor holds for the full mixed-DLR relaxation,
not only at an independent product point. Nonnegative source weights
are used in the covariance step.

### 5.2 Exact normalization of the LP

In configuration coordinates write the feasible set as

\[
 p\ge0,\qquad \mathbf1^Tp=1,\qquad Ap=0,\qquad Cp\ge0,
 \tag{RL17}
\]

where `A,C` include the parameter-dependent Gibbs and valid lifted
rows. Let `d^Tp=E_p Xi` and `c^Tp=E_p Psi`. The change

\[
 z=\frac{p}{d^Tp}
 \tag{RL18}
\]

turns the exact lower-ratio problem into the LP

\[
 \boxed{
 \min_z c^Tz\quad\text{subject to}\quad
 z\ge0,\ Az=0,\ Cz\ge0,\ d^Tz=1.
 }
 \tag{RL19}
\]

Indeed `p=z/(1^Tz)` is the inverse map. The denominator floor implies
`1^Tz<=1/delta`, where `delta` is the lower bound in RL16. Thus the
normalization is well posed and bounded. Upper bounds use maximization.
This is the standard positive-denominator linear-fractional change of
variables, derived here to specify the exact Ising feasible set.

For certificates, an equivalent and often simpler approach is to prove
`E_p(Psi-L Xi)>=0` for a rational candidate `L`. An ordinary LP dual
identity suffices. No nonlinear division is performed by the checker.

## 6. Continuous-parameter certificate format

For example, a lower bound `E_p Phi>=L` has a certificate

\[
 \Phi-L\mathbf1=A(t)^Ty(t)+C(t)^T\lambda(t)+r(t),
 \qquad \lambda(t)\ge0,\quad r(t)\ge0.
 \tag{RL20}
\]

The equality is in finite configuration coordinates. Gibbs multipliers
`y` may have either sign. The nonnegative residual is paid by probability
positivity. All equalities and inequalities must hold at the same
parameter `t` throughout its stated interval. One may clear known
positive denominators and verify the remaining rational polynomials
by Bernstein coefficients on a finite interval partition.

For a ratio bound replace the left side by `Psi-L Xi`; the same
identity and RL16 establish the ratio certificate. This avoids claiming
that endpoint checks or a floating-point solve cover a continuous
critical-parameter bracket.

The replica lift multiplies the configuration count: the direct
probability table has `2^(3|S_N|)` entries before symmetries. It is a
validity architecture, not an assertion of computational efficiency.
There is, however, a small starting representation for the seven-site
star used in the first batch. Complete mixed central DLR eliminates the
three central spins conditional on the three shells. Independent cubic
and spin-flip symmetries in each copy leave the same six shell orbits
as in that experiment. Copy permutation symmetry then leaves an
arbitrary symmetric law on three six-valued orbit labels, with
`binomial(8,3)=56` mass variables. Its coefficients are products of the
known one-orbit conditional moments. This is a prospective lifted LP,
not a solve performed in this batch. It does not force the orbit law
to be a product, nor automatically transfer a nonlinear single-copy
certificate to a correlated finite replica candidate.
The companion affine field-removal cuts avoid that cost in the
specified small symmetric example. Neither method supplies the missing
critical scale-propagation theorem.

**Third-batch execution.** [replica-star-gap.md](replica-star-gap.md)
now implements this 56-mass representation. With the whole marginal
fixed to a specified auxiliary ferromagnet, the base LP has exact
minimum zero; valid additional global GKS1 and localized GKS2 rows
raise its certified minimum into `[9/10000,1/1000)`. An exact feasible
law still leaves a substantial gap from the independent-product value.
The note supplies rational primal and dual certificates, a known-
marginal linear repair, and the precise role of full global MTP2.
All values are at the declared rational parameter, without a physical
critical-marginal identification.

For conditional Hessian objectives,
[response-spectral-certificates.md](response-spectral-certificates.md)
uses replicas sharing one exterior record and a covariance-cycle
polynomial. Its physical marginal and auxiliary DLR rows have a
different conditioning convention from the independent full-state
replicas above; those distinctions are part of the certificate.

## 7. Sources and exact finite output

- The session-10 [field-removal note](field-removal-pin-certificate.md),
  FP2 and FP14, supplies the valid physical inequality. RL3 is its
  degree cancellation and RL4--6 its explicit three-copy encoding.
- Cho--Sun, [Bootstrap, Markov Chain Monte Carlo, and LP/SDP Hierarchy
  for the Lattice Ising Model](https://arxiv.org/html/2309.01016v2),
  Definition 6, Sections 3--4 and Theorem 5: the probability-positive
  Gibbs/bootstrap framework and its convergence distinction. The
  mixed-copy disintegration, finite boundary error and source-ratio
  formulation are derived explicitly above; no critical rate is
  attributed to that paper.
- Aizenman--Duminil-Copin--Sidoravicius, [Random Currents and Continuity
  of Ising Model's Spontaneous Magnetization](https://arxiv.org/abs/1311.1937v3),
  Corollaries 1.4--1.5 and Appendix B, Proposition B.1, supplies
  critical Gibbs uniqueness for the nearest-neighbor 3D model.
  The primary [author PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf)
  and these statements were consulted. Only that uniqueness input,
  not a quantitative critical mixing rate, is used here.
- Finite ferromagnetic heat-bath monotonicity, FKG and polynomial
  replica lifting are standard tools. Their needed uses and hypotheses
  are shown in RL9, RL12 and RL16; no literature-priority claim is made.

`replica-bootstrap-lift.py` compiles the sparse symmetrized Walsh rows
for `Phi_K`, `Phi_D` and the affine-in-`t` field-removal row. It verifies
the degree cancellation by exact symbolic arithmetic, then separately
checks the lifted expectations by enumerating all `8^3` triples of
spin-flip orbits with eight formal orbit masses. It also records the
coefficient occurrence budgets in RL13. Its report is a finite algebra
certificate and row specification. It does not verify critical
uniqueness, FKG, convergence, or any numerical optimum of RL19.
