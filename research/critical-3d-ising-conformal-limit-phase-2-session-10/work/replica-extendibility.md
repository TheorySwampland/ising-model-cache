# Gibbs-preserving finite replica completion and the shared-boundary obstruction

Date: 2026-10-29 (UTC). Session-10 fourth exploration batch, from
`TheorySwampland/ising-model-cache@15b515e7baef229dc48c925aa722bb5cb84227ca`.
The complete unit `ENTRY.md` was reread. This develops the actual mixed-DLR
hierarchy beyond the fixed-marginal seven-site benchmark. Other units are
read-only; no previous checker was rerun.

## 1. Results and their different roles

Three distinct operations must be separated:

1. **Adding replicas** gives an explicit approximation by mixtures of
   independent one-copy laws while preserving the finite Gibbs equations.
2. **Localizing valid moment inequalities** makes most of those one-copy
   components approximately admissible, with a finite quantitative error.
3. **Controlling a physical collar or a physical moment interval** narrows
   the range of their moments. That is what supplies factorization relative
   to a common marginal or an objective-specific physical enclosure.

The finite approximation below has total-variation error at most

\[
 \rho_{N,k}=1-\frac{(N)_k}{N^k}
 \le\frac{k(k-1)}{2N},
 \tag{EX1}
\]

independent of the number of boundary configurations. Here
`(N)_k=N(N-1)...(N-k+1)` and total variation means the supremum over events.
The approximating components are genuine mixtures of the **known finite
Gibbs boundary kernels**, not empirical point masses on spin configurations.
Consequently their one-copy DLR equations hold exactly.

For a polynomial inequality `g>=0` of moment degree `d`, a specified single
nonnegative localizer on the other `N-d` copies yields

\[
 E\,[g(m(\mu_{\rm emp}))_-^2]
 \le\frac{C_g^2(3d^2-d)}N,
 \qquad C_g=\sum|\text{coefficients of }g|.
 \tag{EX2}
\]

This gives an explicit finite completion theorem for any finite collection
of one-copy GKS, EM, or other target-valid moment inequalities.

Neither statement forces the directing mixture to be a point mass. An
exact counterexample below uses two **induced nearest-neighbor `Z^3`
volumes with the same coupling**, with all seven star spins interior and
all six neighbors of each represented. A common choice of outer volume
produces extensions to every number of copies, satisfies all the universal
nonnegative lifted GKS/EM inequalities and disjoint-copy nonnegative
localizers, and even satisfies full joint monomial GKS1/GKS2. Its pair
moment and source-variance factorization defects remain strictly positive.
It does not satisfy genuine global GHS/Lebowitz or full global MTP2.

For an actual finite repair, the companion
[replica-factorization.md](replica-factorization.md) proves quadratic
collar bounds relative to the common marginal, and gives two inexpensive
affine square-envelope rows using the **physical source variance interval**.
Those rows control the Binder dependence correction by `3 zeta^2/4` when
`zeta>=u^2` is certified. They do not require a large replica extension or
a known value of the physical marginal.

## 2. Complete mixed DLR and a boundary-alphabet completion

Fix a finite interior `Lambda` and its full external nearest-neighbor
boundary. Let `P_N` be a probability-positive, copy-exchangeable law on
`N` copies, satisfying every mixed DLR equation at each interior spin.
For a full boundary record `b`, write

\[
 K_b(d\sigma,db')=\gamma_\Lambda^b(d\sigma)\delta_b(db').
\]

The conditional-product theorem RL9 gives

\[
 P_N(d\boldsymbol\sigma\mid B_1,\ldots,B_N)
 =\bigotimes_{r=1}^N\gamma_\Lambda^{B_r}(d\sigma^{(r)}).
 \tag{EX3}
\]

Its boundary law is exchangeable and otherwise arbitrary. Conditional on
its empirical measure

\[
 \nu_N=\frac1N\sum_{r=1}^N\delta_{B_r},
\]

the first `k` records are sampled without replacement from that empirical
population. Define the one-copy law

\[
 \mu_{\nu_N}=\sum_b\nu_N(b)K_b,
 \qquad
 M_N^{(k)}=E[\mu_{\nu_N}^{\otimes k}].
 \tag{EX4}
\]

Every `mu_nu` satisfies the complete **one-copy** DLR equations on `Lambda`,
because each `K_b` does and those equations are linear. The one-copy marginal
of `M_N` is exactly that of `P_N`.

### An explicit coupling

Given the empirical population of `N` labeled records, sample `k` independent
uniform indices. Their records give the boundary law of `mu_nu^{tensor k}`.
The indices are all distinct with probability `(N)_k/N^k`; conditional on
that event they are a uniform ordered sample without replacement. Couple
the without-replacement sample to these indices on that event. Then use
independent Gibbs random streams for the `k` outputs, sharing a stream
between the two coupled laws when their boundary records agree.

This coupling proves

\[
 \boxed{\|P_N^{(k)}-M_N^{(k)}\|_{\rm TV}\le\rho_{N,k}.}
 \tag{EX5}
\]

The collision union bound proves (EX1). Repeated choices of the same index
on the with-replacement side still use independent Gibbs streams, as
required for the product in (EX4).

For a bounded observable `Phi`, the expectation error is at most
`2||Phi||_infty rho_{N,k}`. For a product of possibly large source
observables, one may instead integrate the kernels first: if
`sup_b|gamma^b(f_j)|<=M_j`, its error is at most
`2 rho_{N,k} product_j M_j`. This avoids introducing the total microscopic
source weight into an already controlled conditional moment.

This is the usual finite sampling-with/without-replacement mechanism behind
finite de Finetti bounds. The Gibbs-preserving choice of the boundary
alphabet is the relevant interface here. Applying the empirical-measure
construction directly to full spin configurations would produce components
that need not themselves obey DLR.

### Preserving independent spin flips and spatial symmetries

Suppose the hierarchy also imposes, independently in each copy, a finite
group `G` of symmetries commuting with its Gibbs kernels. Global spin flip
is one example; supported cubic symmetries may be included when the volume
has them. Work with the boundary-orbit alphabet instead of raw records.
Given its orbit labels, independent group invariance makes the records
uniform and independent within their individual orbits. Replace `K_b` by
the uniform orbit-averaged kernel `K_o` in (EX3)--(EX4).

The same proof then gives (EX5) with every directing component `mu_nu`
itself `G`-invariant. This is needed if a one-copy inequality below assumes
zero-field spin-flip symmetry. Without this orbit step, a finite empirical
sample of a symmetric law need not itself have symmetric frequencies.

## 3. A finite localizer that controls component violations

Consider a target-valid moment polynomial

\[
 g(m)=\sum_\alpha c_\alpha\prod_{j=1}^{d_\alpha}m_{A_{\alpha j}},
 \qquad d_\alpha\le d,
\]

and define

\[
 C=\sum_\alpha|c_\alpha|,\qquad
 D=\sum_\alpha d_\alpha|c_\alpha|\le dC.
 \tag{EX6}
\]

Use spin monomials, or other moment coordinates bounded in absolute value
by one. Let `Phi_g` be the usual lift on the first `d` copies, with constants
padding terms of smaller degree. Then `|Phi_g|<=C`, and
`E_mu^tensor d Phi_g=g(m(mu))`.

For `N>d`, form the empirical boundary-orbit measure `nu_-` from copies
`d+1,...,N`, and let

\[
 h_g(\nu_-)=\bigl[-g(m(\mu_{\nu_-}))\bigr]_+.
\]

Add the single row

\[
 \boxed{E_{P_N}[\Phi_g\,h_g(\nu_-)]\ge0.}
 \tag{EX7}
\]

This is a **linear row in the full `N`-copy probability table**. Its
coefficient at a configuration is a known number: the boundary records
determine `nu_-`, and the finite kernels determine `mu_nu_-`. There is no
unknown physical marginal in the coefficient. At a rational coupling all
finite partition ratios and these coefficients are rational. A continuous-
parameter certificate must additionally handle the positive part's changes
of sign; rational-point exactness alone is not an interval certificate.

The row is valid for the actual product state because its first `d` copies
are independent of the remaining copies. Thus its expectation factors as
`g(m(mu_phys)) E h_g`, which is nonnegative. It is equally valid after
averaging it over all copy permutations. The nonnegative localizer is not
being multiplied against a sign-indefinite random variable using an assumed
pointwise sign; independence of the true target is the justification.

### Quantitative consequence

Use the full empirical measure `nu_N` in (EX4), and abbreviate
`g_N=g(m(mu_nu_N))`, `h_N=(-g_N)_+`. Removing the first `d` records changes
the empirical measure by total variation at most `d/N`. Every moment changes
by at most `2d/N`, so product telescoping gives

\[
 |h_g(\nu_-)-h_N|\le2dD/N.
 \tag{EX8}
\]

Conditional on the full empirical measure, the expected lifted row is its
without-replacement polynomial `U_g(nu_N)`. The sampling bound gives

\[
 |U_g(\nu_N)-g_N|\le2C\rho_{N,d}.
 \tag{EX9}
\]

Since `0<=h_N<=C` and `g_Nh_N=-(g_N)_-^2`, (EX7)--(EX9) imply

\[
\begin{aligned}
 0&\le E[\Phi_g h_g(\nu_-)]\\
  &\le-E[(g_N)_-^2]+2dCD/N+2C^2\rho_{N,d}.
\end{aligned}
\]

Therefore

\[
 \boxed{
 E[(g_N)_-^2]
 \le\frac{2dCD}{N}+2C^2\rho_{N,d}
 \le\frac{C^2(3d^2-d)}N.
 }
 \tag{EX10}
\]

For a degree-at-most-three inequality normalized by its coefficient sum,
the coarse right side is at most `24/N`. The bound is not advertised as
numerically sharp. It states an explicit finite price for transferring
localized replica positivity to positivity of directing components.

### A completion theorem for finitely many constraints

Let `g_1,...,g_J` be a finite collection, each with (EX7) imposed. Let
`C_epsilon` be the one-copy Gibbs-boundary mixtures, with the prescribed
symmetries, satisfying `g_j>=-epsilon_j` for all `j`. Suppose this set is
nonempty, as it is when the true one-copy target supplies a feasible law.
Markov's inequality and a union bound show that the canonical directing
measure assigns at most

\[
 q_N=\sum_{j=1}^J
 \frac{C_j^2(3d_j^2-d_j)}{N\varepsilon_j^2}
 \tag{EX11}
\]

to its complement. Replace that exceptional mass by any member of
`C_epsilon`. Combining this with (EX5) yields

\[
 \boxed{
 \operatorname{dist}_{\rm TV}\!left(
 P_N^{(k)},\operatorname{conv}\{\mu^{\otimes k}:\mu\in C_\varepsilon\}
 \right)
 \le\rho_{N,k}+q_N.
 }
 \tag{EX12}
\]

The upper bound may of course be capped at one. This is a finite hierarchy
completion/error statement; it completes to a **convex hull of products**,
not to one product.

This is still useful for optimizing a linear lifted objective. If a
one-copy certificate gives `P(m(mu))>=L` throughout `C_epsilon`, and its
`k`-copy lift has modulus at most `C_P`, then (EX12) gives

\[
 E_{P_N}\Phi_P\ge L-2C_P(\rho_{N,k}+q_N).
 \tag{EX13}
\]

The infimum of a linear objective over a convex hull equals its infimum
over its generating set. Therefore concentration at a single marginal is
not necessary for this uniform lower-bound use. It is necessary when one
wants to replace the lifted polynomial by the nonlinear polynomial of a
specified average marginal. A constraint known only for that average must
not silently be promoted to a constraint on every directing component.

The new rows are finite and have explicit coefficients, but their tables
can be large. No large-`N` solve is claimed here. Replica count, spatial
support, and the cost of evaluating finite Gibbs kernels remain separate
computational parameters.

## 4. Moment interval anchors as a simpler concentration row

There is a low-degree alternative when a physical one-copy moment has a
certified interval. Suppose `m_phys=mu_phys(f)` lies in `[l,u]`, set
`c=(l+u)/2`, `w=(u-l)/2`, and let
`M=sup_b|gamma^b(f)|`. The polynomial
`(m_phys-l)(u-m_phys)>=0` gives the valid affine replica row

\[
 E_{P_N}[(f^{(1)}-c)(f^{(2)}-c)]\le w^2.
 \tag{EX14}
\]

Put `A_r=gamma^{B_r}(f)`, or the corresponding boundary-orbit conditional
mean. Under full mixed DLR the cross expectation in (EX14) is unchanged
by replacing `f^(r)` with `A_r`. Exchangeability gives

\[
 E[(m(\mu_{\nu_N})-c)^2]
 =\frac1N E(A_1-c)^2
  +\frac{N-1}{N}E(A_1-c)(A_2-c).
\]

Hence

\[
 \boxed{
 E[(m(\mu_{\nu_N})-c)^2]
 \le\frac{(M+|c|)^2}{N}+\frac{N-1}{N}w^2.
 }
 \tag{EX15}
\]

A mean interval alone has no such consequence. The additional degree-two
row controls the variance of the directing moment. Its coefficients use
known enclosure endpoints, not an assumed known physical marginal.

For a particular squared-moment objective, a tangent row can avoid even
the replica-count cost. The physical source variance construction
(QF10a)--(QF10f) in
[replica-factorization.md](replica-factorization.md) uses its actual
free-state interval and two affine square envelopes. It directly forces
`|d-a^2|<=zeta^2/4` and the Binder correction `<=3zeta^2/4` on the
strengthened finite LP. This is a concrete alternative to asking generic
extendibility to concentrate every aspect of the unknown marginal.

## 5. An exact obstruction on physically complete cubic supports

### 5.1 Two actual nearest-neighbor volumes

Let the interior be the seven-site star

\[
 \Lambda=\{0,\pm e_1,\pm e_2,\pm e_3\}.
\]

Its full external neighbor support is

\[
 S=\{x\in\mathbb Z^3:|x|_1\le2\},\qquad |S|=25.
\]

Define two induced subgraphs with free boundary:

\[
 \Gamma_0=S,\qquad
 \Gamma_1=S\cup\{(\pm1,\pm1,\pm1)\},\qquad |\Gamma_1|=33.
 \tag{EX16}
\]

They have respectively 36 and 60 nearest-neighbor edges, all with the same
coupling `beta`. Every one of the seven interior spins has all six actual
lattice neighbors in `S`. This is not the old central-only model, and it
does not add auxiliary nonlattice leaf couplings.

Let `mu_0,mu_1` be their free Ising laws restricted to `S`. For every `N`,
define the compatible family

\[
 \boxed{P_N=\tfrac12\mu_0^{\otimes N}
               +\tfrac12\mu_1^{\otimes N}.}
 \tag{EX17}
\]

The same hidden volume choice is shared by all copies. Each law is strictly
positive, copy-exchangeable, invariant under independent whole-copy flips
and cubic symmetries, and extendible to every larger replica count. It
satisfies **complete mixed DLR at all seven interior sites**. To see the
last statement directly, both component laws have exactly the same local
conditional Hamiltonian there, including all six neighbors. Multiplication
by any test function in all copies and then averaging over the volume
choice preserves every mixed Gibbs equation.

### 5.2 What inequalities the mixture preserves

If a moment polynomial `g>=0` is valid for every finite zero-field
ferromagnetic graph, it is valid for both `mu_0` and `mu_1`. Consequently,
for its lift on any fixed number of distinct copies,

\[
 E_{P_N}\Phi_g
 =\tfrac12g(m(\mu_0))+\tfrac12g(m(\mu_1))\ge0.
 \tag{EX18}
\]

If `h>=0` is any function of additional disjoint copies, conditioning on
the common volume choice factors its expectation from `Phi_g`, so
`E Phi_g h>=0` as well. Thus (EX17) passes **all** such nonnegative
disjoint-copy localizers, including (EX7), not just a fixed low-degree list.
This covers the universal one-copy GKS, GHS, field-removal, and directional
EM polynomials at their stated hypotheses.

It also satisfies full **joint monomial GKS1 and GKS2** across any number
of copies. For any monomial on the joint spin space, its conditional mean
given the volume choice is either zero, if one copy contributes an odd
monomial, or a product of nonnegative even moments. Every such even moment
is nondecreasing from `Gamma_0` to `Gamma_1` by GKS domain monotonicity.
These conditional means are therefore comonotone functions of the common
two-valued volume variable. For two joint monomials, total covariance is
the sum of their nonnegative componentwise GKS2 covariance and the
nonnegative covariance of those two comonotone conditional means.

This does not imply arbitrary increasing-function association, full MTP2,
or global GHS for the joint law. Nor does it establish every model-specific
outer-volume inequality: a certified comparison with a larger physical
volume can exclude one of the components. Such a comparison is additional
spatial information, which is exactly what fixed-support extendibility
alone lacks.

### 5.3 Exact nonfactorization, and a source objective

Set `F=sigma_0 sigma_e1` and `r_z=mu_z(F)`. Under (EX17),

\[
 \boxed{
 E_{P_N}F^{(1)}F^{(2)}-(E_{P_N}F^{(1)})^2
 =\frac{(r_1-r_0)^2}{4}.
 }
 \tag{EX19}
\]

At the exact rational value `t=tanh(beta)=1/5`, the new partition calculation
gives

\[
 r_0=\frac{610268149}{2604543605},\qquad
 r_1=\frac{8853779415638574833}{36338472110574899761},
\]

and

\[
 r_1-r_0
 =\frac{883842444673419669598080576}
 {94645135151068708046028578405}>0.
 \tag{EX20}
\]

The defect in (EX19) is approximately `2.18018388e-5`, independently of
`N`. These decimals are only display values; all saved quantities are
rational.

For the nonnegative source `X=sigma_0+sigma_e1`, put
`v=E_{P_N}X^2=2+2(r_0+r_1)/2`. Since `X^4=4X^2`,

\[
\begin{aligned}
 E_{P_N}X_1^2X_2^2-v^2&=(r_1-r_0)^2,\\
 \mathcal B_{\rm rep}-\mathcal B_{\rm marg}
 &=\frac{4(r_1-r_0)^2}
 {v[v^2+(r_1-r_0)^2]}>0.
\end{aligned}
 \tag{EX21}
\]

Thus a genuine variance denominator and Binder expression retain a
dependence error at arbitrarily large replica count. The exact report also
records strictly positive type-A and type-B pinned-lift discrepancies,
about `5.4485e-5` and `6.7948e-5` respectively. For example, if
`Delta r=r_1-r_0`, `Delta q_o=q_{o,1}-q_{o,0}`,
`Delta q_p=q_{p,1}-q_{p,0}`, and `r_bar=(r_0+r_1)/2`, then

\[
 \widehat K_A-K_A(\mu_{\rm bar})
 =\frac{\Delta r}{4}
 (\Delta q_o+2\Delta q_p-6r_{\rm bar}\Delta r).
 \tag{EX22}
\]

The four-point term cancels in this comparison; the new checker verifies
the exact moment identity at these physical volumes.

### 5.4 The omitted global GHS/Lebowitz constraint

Take the four individual spins `0,e_1` in copy 1 and `0,e_1` in copy 2.
Independent whole-copy flips make every cross-copy two-point function zero.
The ordinary global fourth Ursell function of `P_N` is therefore exactly

\[
 U_{4,P_N}(0^{(1)},e_1^{(1)},0^{(2)},e_1^{(2)})
 =\frac{(r_1-r_0)^2}{4}>0.
 \tag{EX23}
\]

This violates the genuine global zero-field Lebowitz sign for `P_N`
treated as one spin law. Equivalently, pin `0` in copy 1 and use sources
`e_1` in copy 1 and `0,e_1` in copy 2. Its conditional third cumulant is
the same positive quantity, violating global one-pin GHS.

The distinction from (EX18) is essential. Genuine global GHS here involves
the **square of the joint law's marginal moment**. Replacing that square by
a product in more exchangeable copies gives a mean of conditional squares
instead, and loses the condition one wanted to impose. The genuine
inequality is nonlinear in the joint probability table. Combined with
global GKS2 it would force pair-moment factorization, but it is not a
free-coefficient affine cut in the unknown-marginal LP.

The preceding note's strictly-positive MTP2 plus independent-flips lemma
also excludes (EX17) from full global MTP2. The mixture preserves joint
GKS1/GKS2, not global GHS or MTP2.

### 5.5 Strictness at every positive finite coupling

The inequality `r_1>r_0` also follows without a numerical critical
substitution. First add every new edge of `Gamma_1` except

\[
 e_* =\{(1,1,0),(1,1,1)\}.
\]

Then increase that edge's coupling from zero to `beta`. In the free FK
representation, consider the event `{0 connected to e_1}`. The other-edge
record with only

\[
 0\longrightarrow e_2\longrightarrow(0,1,1)
 \longrightarrow(1,1,1)
 \quad\hbox{and}\quad (1,1,0)\longrightarrow e_1
\]

open makes `e_*` pivotal; all other edges, including `{0,e_1}`, are closed.
Every specified open edge has positive coupling, and this finite record
has positive probability for every positive finite `beta`.

For a positive edge parameter, its conditional Bernoulli covariance with
the connection event is strictly positive on that pivotal record and
nonnegative on every record. The second term in total covariance is
nonnegative by FK association: both the conditional edge-opening
probability and the conditional expectation of the increasing event are
increasing functions of the other edges. Hence the derivative of the
connection probability with respect to that edge parameter is strictly
positive. Adding the earlier edges was nondecreasing. Edwards--Sokal
identifies the connection probability with the spin correlation, proving
`r_1>r_0` for every `0<t<1`.

In particular the qualitative obstruction is present at the exact finite
critical coupling as well. The rational calculation (EX20) is a separate
explicit finite witness, not an estimate of the critical parameter.

## 6. Exact computation and what remains necessary

The six axial boundary sites `+/-2e_j` are pendant in both volumes and
integrate to constants. For the smaller graph, the twelve sites
`+/-e_i+/-e_j` each connect two leaves; integrating them gives the factors
`1+t^2 eta_i eta_j` for perpendicular leaf pairs.

For the larger graph, retain those twelve spins `zeta` and first integrate
the eight new cube corners. Each contributes

\[
 1+t^2(\zeta_1\zeta_2+\zeta_1\zeta_3+\zeta_2\zeta_3),
\]

up to a common positive constant. There are only `2^12` remaining boundary
records for each of the six shell-orbit representatives. Integer
high-temperature weights therefore give the exact central-star marginal
without enumerating `2^33` spin configurations. The script verifies the
actual graph sizes, edges, and complete neighbor sets before computing
these partition ratios.

Run the new standard-library calculation with:

```bash
UV_CACHE_DIR=/tmp/session10-uv-cache uv run --no-project python replica-extendibility-certificate.py --output replica-extendibility-certificate.json
```

The [script](replica-extendibility-certificate.py) and
[exact output](replica-extendibility-certificate.json) contain both shell
marginals, their relevant moments, the factorization defects, and the
rational arithmetic for QF10 in the companion note. The finite de Finetti
coupling, localization bound, strict FK argument, and Gibbs-model
identifications are analytic proofs above, not claims made by the checker.

At fixed spatial support, taking the replica count to infinity removes
finite-sampling errors but leaves a common boundary mixture. At exact
criticality, increasing the physical collar and using uniqueness controls
that mixture's local moment ranges. A scale-uniform radius remains an
additional physical input. The new source-specific affine interval repair
is useful when the required physical variance enclosure is available; it
does not provide that enclosure's growing-scale smallness.

There is no counterexample here to uniqueness of the infinite-volume
critical state or to the original conformal-limit proposition. Each
component has only a **finite** common DLR interior. The task of growing
that interior, controlling its collar, and retaining the correct critical
normalization has not been bypassed by extra copies.

## Sources and attribution

* Diaconis--Freedman, *Finite Exchangeable Sequences*, Annals of Probability
  **8** (4) (1980), 745--764,
  [DOI / primary publisher](https://doi.org/10.1214/aop/1176994663): classical
  finite exchangeability background. The sampling bound needed here is
  proved explicitly in Section 2; no unread theorem number or sharper
  alphabet-dependent bound is imported.
* [replica-bootstrap-lift.md](replica-bootstrap-lift.md), RL8--RL9:
  full mixed-DLR disintegration. The finite boundary kernel, rather than
  a fitted physical marginal, is the starting object in this note.
* [cubic-terminal-sign.md](cubic-terminal-sign.md), CS9--CS15:
  the degree-three directional EM rows and their zero-field scope.
  The convex-mixture obstruction applies to these valid rows without
  rerunning their coefficient checker or performing another local LP solve.
* [replica-factorization.md](replica-factorization.md): quadratic collar
  factorization, the exchangeable covariance block bounds, and the physical
  source-variance affine repair. The actual variance enclosure it uses is
  credited there to CW7 of [replica-collar-width.md](replica-collar-width.md).
* Finite GKS domain monotonicity, FK association, and Edwards--Sokal are
  standard ferromagnetic inputs. The new strictness use is the explicit
  finite pivotal event in Section 5.5. No general strict-monotonicity
  assertion is used without that argument.

The Gibbs-preserving completion, explicit localizer error, physical
two-volume example, and their interface are author derivations at the
stated scopes. No independent review or literature-priority claim is made.
