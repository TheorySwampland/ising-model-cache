# A cutoff-free local action for a small positive nonlinear amplitude

Date: 2026-10-28 (America/Los_Angeles). Forward derivation from main
`ab8d2bbfa87bde96c8da181ec60da16875abf0a5`, with this unit unchanged
after `0576d407b26890734014f58d8faff8e5e15fffc7`. The complete unit
ENTRY and the repository guide were read. This is an author derivation,
not an independent audit of the inherited mass estimate.

## 1. Conclusion and the amplitude restriction

The full positive insertion model, with **no bound on insertion-component
size**, has a uniformly local conditional kernel and a complete real local
retained action in an explicit small-amplitude regime. The regime here is
different from BER's fixed positive fugacity with a core-size cutoff.

Write `m=n+1`, and let `chi=105` be the inherited arbitrary-field
susceptibility bound on the ordinary separator. Set

\[
 b_0=8,\qquad
 L=\max\{m,\lceil24\beta_c\chi\rceil\},\qquad
 w=2L+1,\qquad V=w^3,\qquad
 U_*=\frac1{64b_0V}.
 \tag{BPL1}
\]

Every factor below has the form `exp(u_x b_x)`, with the original
zero-source Boolean flag `b_x` and `0<=u_x<=U_*`. In particular,
`z_x=exp(u_x)-1` is a positive fugacity of order at most `n^-3` as
`n` becomes large. No conclusion for an arbitrary fixed positive
fugacity follows from this theorem.

The proof uses overlapping raw-spin block heat baths. An ordinary pair
kernel supplies a coupling of two block laws. A positive reweighting
lemma transfers that coupling to the nonlinear block law. A sum over all
block centers then has a strict disagreement contraction. The mass
theorem is never applied to a nonlinear posterior.

Consequences include uniqueness of the nonlinear hidden-spin DLR kernel,
an explicit uniform boundary-locality estimate, and a radius telescope
for the **entire** nonlinear pressure. Every generated many-body term is
kept. The action norm weights support diameter; a complex zero-free
domain and an exponential-in-support-volume norm are not asserted.

## 2. Exact uncut object

Keep all original open-cell interior spins `tau`, with their actual
strong marginal `nu_int`. Conditional on this record, `K^tau` is the
unique ordinary separator pair kernel. Its arbitrary-field, deleted-graph
covariance envelope has row sum at most `chi`, as proved in BM and
recorded in ML1. Fields from `tau`, raw exterior spins, and real linear
sources are all permitted by that ordinary-pair input.

The original flag `b_x` is supported on `F_x=Gamma_x`, where

\[
 |F_x|\le6n^2,\qquad
 F_x\subset mx+[0,m]^3,\qquad
 \sup_i\#\{x:i\in F_x\}\le b_0=8.
 \tag{BPL2}
\]

The last bound simply counts the closed coarse cubes containing a raw
site. The actual face supports can only reduce that count.

For a finite insertion set `Lambda` and coefficients `u_x`, put

\[
 W_u(S)=\exp\!\left\{\sum_{x\in\Lambda}u_xb_x(S)\right\},\qquad
 P_\Lambda^\tau(u)=\log K^\tau(W_u),\qquad
 K_u^\tau(dS)=\frac{W_u(S)K^\tau(dS)}{K^\tau(W_u)}.
 \tag{BPL3}
\]

This is exactly the uncut correlated insertion gas. Indeed, with
`z_x=exp(u_x)-1`, its positive expansion is

\[
 K^\tau(W_u)
 =\sum_{I\subset\Lambda}z^I K^\tau(b_I).
 \tag{BPL4}
\]

Decomposing `I` into its 26-connected components gives precisely the
compatible polymer representation, with every component size allowed.
Equivalently, augment the law by activation bits `eta_x` with joint
unnormalized weight

\[
 K^\tau(dS)\prod_x[z_xb_x(S)]^{\eta_x},\qquad \eta_x\in\{0,1\}.
 \tag{BPL5}
\]

The conditional bits given `S` are independent, with probability
`z_x b_x/(1+z_x b_x)`. This identity explains the uncut object, but is
not used to assign a mixing theorem to its hard activation posterior.

The spin-locality theorem only needs (BPL2) and the amplitude bound;
it does not need the good-chart restriction or flag rarity. When rarity
is used for the action norm below, impose `u_x=0` off the fixed
retained-good set `G(tau)` from BPC/BIS.

## 3. Reweighting a finite block coupling

Let `mu,nu` be two probability laws on spins in a finite set `B`, and let
`pi` couple them. Write `H` for Hamming distance and `h=pi(H)`. Suppose
one positive weight `W` has

\[
 1\le W\le e^A,\qquad
 |\log W(\sigma)-\log W(\sigma')|\le\ell H(\sigma,\sigma').
 \tag{BPL6}
\]

Then the normalized reweighted laws have a coupling with

\[
 W_{1,H}(\mu_W,\nu_W)\le e^A(1+|B|\ell)h.
 \tag{BPL7}
\]

Here `W_(1,H)` denotes the least expected Hamming distance. To prove the
bound, retain under `pi` the subcoupling with density
`min{W(sigma)/mu(W),W(sigma')/nu(W)}`. Its transportation cost is at most
`e^A h`. Its missing mass is half the mean absolute difference of those
two densities, hence at most

\[
 \frac{\pi|W(\sigma)-W(\sigma')|}{\mu(W)}
 \le e^A\ell h.
 \tag{BPL8}
\]

The first inequality uses
`|mu(W)-nu(W)|<=pi|W(sigma)-W(sigma')|`. Couple the two residual masses
arbitrarily; their Hamming cost is at most `|B|` times that mass.
This proves (BPL7), including when either marginal has very small atoms.

For a block inside the separator, at most `b_0|B|` factors meet it, and a
single spin affects at most `b_0` factors. Thus the common conditional
weight has `A<=b_0U|B|` and `ell<=b_0U`. On every block of at most `V`
sites the multiplier in (BPL7) is bounded by

\[
 M=e^{b_0UV}(1+b_0UV)<2,
 \qquad 0\le U\le U_*.
 \tag{BPL9}
\]

Two exterior records differing at one raw spin `j` also change the
conditional weight itself. At most `b_0` factors are affected. The
oscillation of the logarithm of the ratio of the two weights is at most
`2b_0U`. Interpolating this logarithmic ratio shows that the TV distance
at a fixed base law is at most `b_0U`: the derivative is half the mean
absolute centered logarithmic derivative, bounded by its oscillation.
The resulting additional Hamming cost is at most `|B|b_0U`. It is zero
unless the block intersects a factor containing `j`.

This argument also works for arbitrary bounded local real log-potentials
with the same support and oscillation budgets, after dividing a common
weight by its positive infimum. The positive flag form is retained in
the rest of the note to identify the exact insertion pressure.

## 4. The ordinary-pair part of one exterior disagreement

Fix a finite raw domain `D` in the separator and arbitrary exterior raw
spins. For every `c in Z^3`, update

\[
 B_c=D\cap\{i:\|i-c\|_\infty\le L\}.
 \tag{BPL10}
\]

Empty blocks are ignored. Every site of `D` belongs to exactly `V`
blocks. All conditional laws remain strictly positive; no hard flag
constraint has been introduced.

First omit the nonlinear factors. Suppose the two exterior records of
a block differ only at `j notin B_c`. Let `d_c(j)` count the ordinary
separator edges from `j` into `B_c`. Changing this raw spin changes a
neighboring field by at most `2 beta_c`. The two ferromagnetic block laws
are ordered, even with arbitrary signed common fields. A monotone
coupling can be obtained by the usual common-uniform single-spin heat
baths. The expected Hamming distance in that coupling is one half the
sum of their mean differences. Interpolation of the changed fields and
the ordinary-pair covariance row bound therefore give

\[
 h_c^0(j)\le\beta_c\chi\,d_c(j).
 \tag{BPL11}
\]

Only this step uses the pair-model covariance input. Applying the common
reweighting comparison and then the changed-weight comparison from
Section 3 gives a coupling of the actual nonlinear block laws with

\[
 h_c(j)\le M\beta_c\chi\,d_c(j)
       +Vb_0U\,\mathbf1_{\{0<d_\infty(j,B_c)\le m\}}.
 \tag{BPL12}
\]

Using `V` in place of the actual block size only enlarges the bound.
The indicator is sufficient because every factor has raw diameter at
most `m`. No covariance comparison for the weighted block law occurs.

## 5. Summing the block drift

Give each block a continuous-time clock of rate `1/V`. If two full spin
configurations differ at just `j in D`, every block containing `j` sees
identical exterior records and can erase that disagreement exactly.
Those blocks contribute a total deletion rate one.

For each ordinary nearest neighbor `i` of `j`, precisely `w^2` cube
centers contain `i` and exclude `j`. Therefore

\[
 \sum_{c:j\notin B_c}d_c(j)\le6w^2.
 \tag{BPL13}
\]

A cube can meet the raw `m`-neighborhood of `j` while excluding `j` for
at most

\[
 N_h=(w+2m)^3-w^3\le7V
 \tag{BPL14}
\]

centers. The upper bound uses `m<=L`, and holds also for a deleted or
irregular finite domain. Summing (BPL12) thus bounds the disagreement
creation rate by

\[
 \gamma=\frac{6M\beta_c\chi}{w}+b_0UN_h
 \le\frac14+\frac7{64}=\frac{23}{64}<\frac38.
 \tag{BPL15}
\]

The first term uses `w>=48 beta_c chi` and `M<2`; the second uses
(BPL1). This is a strict finite-volume contraction independent of the
number of factors, their location, the fields, and the retained record.

For the spatial version put

\[
 R_*=2L+m,\qquad
 \alpha=\frac{\log(4/3)}{R_*},\qquad
 \kappa=e^{\alpha R_*}\gamma\le\frac{23}{48}<\frac12.
 \tag{BPL16}
\]

Every new disagreement created by an exterior disagreement at `j` lies
at distance at most `R_*` from `j`. Hence the same drift estimate in any
positive site weight satisfying
`v_i<=exp(alpha ||i-j||_infinity)v_j` has creation rate at most `kappa`
times the weight of the input disagreement.

Here is a finite proof that avoids a hidden product-state assumption.
Raw spin configurations do form a product state space. For a block and
two exterior spin records, change their disagreeing coordinates one at
a time and concatenate the finite couplings from (BPL12). Triangle
inequality for finite transportation gives an update coupling whose
expected new weighted disagreement is at most the sum of the
one-coordinate bounds. Use such couplings at all block clocks.
The two marginal chains are the actual strictly positive heat-bath
chains and have their actual Gibbs laws as unique invariant laws.
A stationary law of the finite coupled chain exists. Taking its drift
of weighted disagreement proves the comparison bounds below. Thus the
argument does not need an infinite-time convergence assumption.

## 6. Uniform boundary locality and the infinite kernel

Consider two nonlinear Gibbs laws on the same finite `D`, with the same
coefficients and fields, whose exterior raw records differ only at
`j notin D`. Couple their block chains as above and use
`v_i=exp(alpha ||i-j||_infinity)`. Here cubes containing `j` are truncated
by `D` and cannot erase the exterior disagreement. They must be counted
in its forcing. Each neighbor of `j` belongs to `V` blocks, and at most
`(w+2m)^3` cube centers can meet its raw `m`-neighborhood. Consequently
the external weighted forcing is at most
`exp(alpha R_*)[6M beta_c chi+b_0 U(w+2m)^3]`. Internal disagreements
still have drift at most minus `(1-kappa)` times their weighted number.
At a stationary coupling,

\[
 \boxed{
 \sum_{i\in D} e^{\alpha\|i-j\|_\infty}
       \mathbb P\{\sigma_i\ne\sigma'_i\}
 \le C_b:=\frac{e^{\alpha R_*}
               [6M\beta_c\chi+b_0U(w+2m)^3]}{1-\kappa}
 \le\frac83\left(12\beta_c\chi+\frac18\right).
 }
 \tag{BPL17}
\]

If a finite target support `F subset D` is at distance at least `R`
from all changed exterior sites, telescope the exterior records. Only
finitely many sites can affect a finite-domain specification. Extending
the resulting nonnegative sum to all lattice sites gives

\[
 \boxed{
 \|K_{D,u}^{\xi}|_F-K_{D,u}^{\xi'}|_F\|_{\rm TV}
 \le \min\{1,\ C_b|F|H_\alpha(R)\},\qquad
 H_\alpha(R)=\sum_{s\ge R}(24s^2+2)e^{-\alpha s}.
 }
 \tag{BPL18}
\]

The harmless overcount at `s=0` is deliberate. To see the support factor,
sum `exp(-alpha dist(j,F))` over the changed exterior sites, then bound
it by `sum_(i in F) exp(-alpha ||i-j||)` and count cubic shells. This
estimate compares the complete target marginal, not only one spin mean.

Any finite-volume subsequential limit satisfies the nonlinear finite-range
DLR equations. Conversely, applying (BPL18) on larger patches shows that
all such limits agree on every finite target. There is therefore one
infinite nonlinear kernel at every retained record and every infinite
coefficient field obeying (BPL1). Its fixed finite marginals converge
uniformly over raw exterior conditions. Uniform locality also passes to
arbitrary raw spin pins, since the block argument already allowed every
finite deleted graph and arbitrary remaining real fields.

For finite `Lambda`, the explicitly tilted law in (BPL3) satisfies the
same specification, and so is that unique kernel. For infinite
coefficients the uniqueness statement concerns this hidden conditional
law. It is not uniqueness of the original critical retained law.

## 7. The complete pressure as a local retained interaction

Assume now that `u_x(tau)` is a local retained function, measurable on
`N_ell^infinity(x)` for a fixed finite `ell`. Deterministic amplitudes
multiplied by the BPC good-chart indicator are included after choosing
`ell` to contain that chart's finite retained support. Keep the actual
finite insertion set `Lambda` by setting `u_x=0` outside it.

For `0<=t<=1`, let

\[
 q_x(\tau;t)=K_{tu}^\tau(b_x),\qquad
 P_\Lambda^\tau(u)=\sum_{x\in\Lambda}u_x(\tau)
                         \int_0^1q_x(\tau;t)\,dt.
 \tag{BPL19}
\]

This is exact finite differentiation of the actual partition function.
There is no independence replacement of the flags or of the retained
interior record.

For `k>=0`, take the finite raw patch

\[
 D_x(k)=\Sigma_m\cap
        \bigl(mx+[-mk,m(k+1)]^3\bigr).
 \tag{BPL20}
\]

Retain the actual fields from `tau`. Set every exterior separator spin
to `+1`, keep the original boundary bonds, and include every insertion
factor meeting the patch, evaluated with those exterior raw values.
This defines a finite positive kernel `K_(D_x(k),tu)^(tau,+)`.
Its factor coefficients are the actual ones; it is not a free-boundary
kernel from which crossing nonlinear factors have been silently dropped.
Write its `b_x` expectation as `q_(x,k)(tau;t)`.

Condition the global law on the exterior of this patch and use
(BPL18). The target face set is at distance at least `mk` from the
exterior. Consequently

\[
 |q_x-q_{x,k}|\le d_k,
 \qquad d_k=\min\{1,6C_bn^2H_\alpha(mk)\}.
 \tag{BPL21}
\]

All the local fields, factors and coefficients in this finite calculation
depend on retained cells inside

\[
 T_{x,k}=N_{R_k}^\infty(x),\qquad R_k=k+\ell+2.
 \tag{BPL22}
\]

This conservative support follows directly from the face boxes in
(BPL2), one neighboring interior layer for fields, and the stated
radius `ell` of each coefficient. No factor coefficient with a remote
retained dependence is assigned such a support.

The uncut action already follows by telescoping these `q_(x,k)`. There
is a useful smaller norm on the fixed good chart. BIS9/BIS24 give,
uniformly in `0<=t<=1` and at every site with nonzero amplitude,

\[
 0\le q_x(\tau;t)\le p_U,
 \qquad p_U=\min\{1,\delta e^{\eta_{n,r}+2\epsilon_n+27U}\}.
 \tag{BPL23}
\]

Clip `q_(x,k)` to `[0,p_U]`, and call the result `a_(x,k)`. Clipping
does not increase (BPL21) because its true target belongs to that
interval. At zero-amplitude sites the choice is immaterial. Define

\[
 \begin{split}
 \Phi_{x,0}(\tau)&=u_x(\tau)\int_0^1a_{x,0}(\tau;t)\,dt,\\
 \Phi_{x,k}(\tau)&=u_x(\tau)\int_0^1
                   [a_{x,k}(\tau;t)-a_{x,k-1}(\tau;t)]\,dt,
                   \quad k\ge1.
 \end{split}
 \tag{BPL24}
\]

Then

\[
 \boxed{
 P_\Lambda^\tau(u)=\sum_{x\in\Lambda}\sum_{k\ge0}\Phi_{x,k}(\tau),
 \quad
 \|\Phi_{x,0}\|_\infty\le Up_U,
 \quad
 \|\Phi_{x,k}\|_\infty\le U\min\{p_U,d_k+d_{k-1}\}.
 }
 \tag{BPL25}
\]

The support is contained in `T_(x,k)`. For amplitudes not restricted to
the good chart, the same construction holds with `p_U=1`. It is still
an exact local action, though it lacks the rare-flag amplitude gain.

## 8. A uniform diameter norm and a finite-radius error

For `a>0`, define the usual labelled interaction norm over retained
cells by summing `exp(a diam_infinity T) ||Phi||_infinity` over supports
containing a given cell. Equations (BPL22)--(BPL25) give the explicit
majorant

\[
 \begin{split}
 \|\Phi\|_a\le\mathcal N_a:={}&
  (2R_0+1)^3e^{2aR_0}Up_U\\
 &+U\sum_{k\ge1}(2R_k+1)^3e^{2aR_k}
                         \min\{p_U,d_k+d_{k-1}\}.
 \end{split}
 \tag{BPL26}
\]

This norm is finite whenever

\[
 2a<\alpha m.
 \tag{BPL27}
\]

Indeed, with `t_alpha=exp(-alpha)` and integer `N>=0`,

\[
 H_\alpha(N)=t_\alpha^N
 \left[
 \frac{24N^2+2}{1-t_\alpha}
 +\frac{48Nt_\alpha}{(1-t_\alpha)^2}
 +\frac{24t_\alpha(1+t_\alpha)}{(1-t_\alpha)^3}
 \right].
 \tag{BPL28}
\]

Thus the summand has only a polynomial prefactor times
`exp((2a-alpha m)k)`. The bound is independent of `Lambda`, `tau`,
and the actual strong retained law. Fixed finite terms stabilize as a
finite amplitude pattern exhausts any specified infinite local pattern.
This defines a consistent interaction. It does not claim uniqueness
for the retained Gibbs specification after adding that interaction.

Truncate at radius index `K`. The telescope, before summing its shell
majorants, gives the sharper actual action error

\[
 \left|P_\Lambda^\tau(u)-
              \sum_{x\in\Lambda}\sum_{k=0}^K\Phi_{x,k}(\tau)\right|
 \le U|\Lambda|\min\{p_U,d_K\}.
 \tag{BPL29}
\]

Hence the complete retained weights and their normalizers have the
usual deterministic relative bounds. In particular if the right side
is `e_K`, each normalized density ratio lies between `exp(-2e_K)` and
`exp(2e_K)`, for any actual retained base law. The same exact conditional
spin decoder preserves the resulting TV comparison. No mixing premise
on that retained base law is needed.

The smallness is explicit as the cell size grows. Once
`m>=ceil(24 beta_c chi)`, one has `L=m`,

\[
 \alpha m=\frac{\log(4/3)}3=:c_*,\qquad
 U_*=O(n^{-3}),\qquad
 d_k\le\min\{1,Cn^5(k+1)^2e^{-c_*k}\}.
 \tag{BPL30}
\]

For fixed `ell`, `2a<theta c_*`, and `0<theta<1`, interpolation of the
minimum in (BPL26) yields

\[
 \mathcal N_a\le C_{a,\theta,\ell}
        U\,[p_U+p_U^{1-\theta}n^{5\theta}].
 \tag{BPL31}
\]

For the balanced original threshold and `K_n=kappa_0 log n+O(1)`,
BPC3 gives `delta=n^(-kappa_0/1024+o(1))`; the massive errors tend
to zero. Thus the second term in (BPL31), at `U=U_*`, has size at most

\[
 n^{-3-\kappa_0(1-\theta)/1024+5\theta+o(1)}.
 \tag{BPL32}
\]

For example any fixed `theta<3/5` gives a decreasing norm even without
using the rare-flag exponent, provided the chosen diameter weight obeys
`2a<theta c_*`. Rarity improves the same bound. This is a complete
small-amplitude uncut action, rather than a small probability being
identified with an unproved activity expansion.

## 9. What this closes and what it leaves

The no-cutoff conclusion is for the actual normalized positive model
`K_u`, its complete finite target marginals, and its full pressure.
There is no auxiliary product gas in the argument. The resulting
retained law is exactly

\[
 \nu_{\rm int,u}(d\tau)\ \propto\
       e^{P_\Lambda^\tau(u)}\nu_{\rm int}(d\tau),
 \tag{BPL33}
\]

with the original strong retained interaction still present. All
finite-volume normalized weights, not merely a quadratic response, are
represented by (BPL25).

The cost is the amplitude condition `U<=U_*`. The present proof does not
replace that condition by rarity alone at a fixed order-one positive
fugacity. Large positive factors can no longer be treated as a small
perturbation of the block coupling, even if their unconditional flags
are rare. BER's fixed-amplitude, bounded-core theorem and this theorem
therefore cover different regions of parameter space.

Arbitrary real linear source fields do not change the contraction
constants, because the ordinary-pair input is uniform in those fields.
The unsourced good-chart estimate (BPL23) must then be replaced by a
separately proved sourced bound, or simply by one. The original bad
flags are never redefined under the source.

Nothing here proves that the strong retained law returns to this class
under a critical scale change, determines a nonzero four-point scaling
amplitude, or constructs the original non-Gaussian conformal limit.

## Derivation source

* [balaban-separator-mass.md](balaban-separator-mass.md), BM3 and
  BM12--BM16: the arbitrary-field covariance row estimate on every
  ordinary separator subgraph, including raw pins and weakened bonds.
* [balaban-marked-locality.md](balaban-marked-locality.md), ML1:
  the uniform ordinary-pair kernel and its scope. Its hard marked
  comparison is not needed for the new block contraction.
* [balaban-insertion-stability.md](balaban-insertion-stability.md),
  BIS3, BIS9 and BIS24: the exact positive nonlinear model and its
  fixed-good-chart rare first derivative.
* [balaban-posterior-chart.md](balaban-posterior-chart.md), BPC3--BPC6:
  the fixed local good record and the balanced threshold exponent.
* [balaban-exact-remainder.md](balaban-exact-remainder.md), BER1--BER16
  and Section 10: the previous bounded-core exact-action result and
  the distinct fixed-amplitude cutoff limitation.

The positive reweighting coupling, overlapping-block contraction,
uniform nonlinear boundary locality, and cutoff-free pressure telescope
are derived above. No new external correlation inequality is asserted
for the nonlinear model.
