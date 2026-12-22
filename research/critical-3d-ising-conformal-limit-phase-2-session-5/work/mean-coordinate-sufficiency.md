# Conditional mean codes are sufficient for weak magnetic source experiments

Date: 2026-10-29 (UTC). Session-5 batch 7, starting from
`main@9d328408537c028a3687382f527a8eb20de97dbd`.
The complete unit ENTRY and root guide were reread. This is a forward
author derivation using the previously adopted original-model inputs;
it is not an independent review of the earlier manuscripts.

## 1. Result and the change in the reconstruction target

One scalar, a rounded conditional magnetization mean, can be retained
per physical block. Its exact correlated prior is asymptotically
sufficient for the **complete original spin experiment** with bounded
macroscopic magnetic sources. Both directions have explicit,
source-independent comparison kernels. The reconstruction kernel is
the original zero-source conditional law given the entire code vector.
It generally resamples hidden boundaries jointly and is not a product
of one-block decoders.

This target is weaker than reconstructing the complete conditional
Gaussian emission experiment for every raw boundary and every fixed
block-source interval in [AE] and [RC]. Here the source coefficients
have small squared sum, even though the variance of the physical
source need not be small. Consequently the decoder-kernel accuracy
parameter from RC does not enter this theorem.

There is also a simple benchmark: the actual block magnetizations
are already exactly sufficient for piecewise-constant magnetic
sources. Their observation would make the corresponding source
exponent measurable without approximation. The present result has a
different input: a boundary record or an already constructed decoder
code, before any new interior spin sample is drawn. It identifies
when the conditional mean of that experiment can replace the sample.

For a block source vector h, let `A=||h||_2^2/2` and let E bound the
error in its exponent after rounding the means. The code-source
relative entropy is at most `(A+2E)^2/8` in either direction. The
complete spin-source relative entropy after zero-source reconstruction
is at most

\[
 A+\frac{(A+2E)^2}{8}.
 \tag{MS1}
\]

The nonvanishing spatial correlations are entirely retained: before
rounding, every off-diagonal block covariance agrees exactly with the
original block magnetization covariance. The coarse susceptibility
therefore remains infinite. None of the information or experiment
bounds below gives a local sampler or a controlled action for the
scalar prior. The explicit spatial obstruction in [MP] makes this
distinction concrete.

## 2. Original conditional means and a uniform source Hessian

Let mu be the prescribed critical, zero-field, nearest-neighbor free
Ising state on `Z^3`. Use the disjoint physical L-cubes of [SC], with
`L>=2`, and a finite set I of N such cubes. The block sum includes
its inner boundary:

\[
 M_i=\sum_{x\in B_i}\sigma_x,\qquad
 s_L^2=V(L)=\mu(M_i^2),\qquad X_i=M_i/s_L,
 \qquad K_L=L^3/s_L.
 \tag{MS2}
\]

Let xi_i be the inner boundary spins of B_i, let xi collect all the
chosen records, and define

\[
 m_i(\xi_i)=\mu(X_i\mid\xi_i),\qquad
 \zeta_i=X_i-m_i(\xi_i),\qquad |m_i|\le K_L.
 \tag{MS3}
\]

Given xi, the chosen interiors are independent and their laws depend
only on their own boundaries. The exterior of their union can remain
arbitrarily correlated with xi; it is not changed by conditioning on
an interior source. This is the same exact disintegration as SC5--SC8.

For every xi_i and every real u, set

\[
 r_i(u;\xi_i)=\log\mu(e^{u\zeta_i}\mid\xi_i).
 \tag{MS4}
\]

The finite interior has its original nonnegative pair couplings.
Its boundary is an arbitrary signed external field, as is a further
linear magnetic source. Ding--Song--Sun, Corollary 1.3, bounds every
two-point covariance under these fields by the free zero-field
covariance on this interior. The latter is at most the original
infinite-volume zero-field covariance, by ferromagnetic graph
monotonicity. Summing over the interior gives

\[
 0\le r_i''(u;\xi_i)\le
 \frac1{V(L)}\sum_{x,y\in B_i}G(x-y)=1,
 \qquad u\in\mathbb R.
 \tag{MS5}
\]

The lower bound is variance. The fixed boundary contribution to X_i
has no variance. Also `r_i(0)=r_i'(0)=0`, so

\[
 0\le r_i(u;\xi_i)\le u^2/2.
 \tag{MS6}
\]

This is a field-uniform statement on the original ferromagnetic
conditional graph. No assertion about a Gaussian observation
posterior, an energy-conditioned fiber, or an arbitrary decoder law
is used. The primary input and its precise scope were already read
for [SL]; the additional steps MS5--MS6 are the indicated summations
and integrations.

For h in `R^I`, write

\[
 F_h=\sum_i h_iX_i,
 \qquad g_h^0(\xi)=\sum_i h_i m_i(\xi_i),
 \qquad r_h(\xi)=\sum_i r_i(h_i;\xi_i),
 \qquad A_h=\frac12\sum_i h_i^2.
 \tag{MS7}
\]

Exact conditional independence gives

\[
 \mu(e^{F_h}\mid\xi)=e^{g_h^0(\xi)+r_h(\xi)},
 \qquad 0\le r_h(\xi)\le A_h.
 \tag{MS8}
\]

For each fixed xi, the relative entropies between the source-tilted
interior law and the zero-source interior law are both at most A_h.
Indeed put `r(t)=sum_i r_i(t h_i;xi_i)`. Then
`0<=r''(t)<=||h||_2^2`, and the two relative entropies are
`int_0^1 t r''(t)dt` and `int_0^1(1-t)r''(t)dt`. The exterior
conditional law is the same in both experiments.

## 3. A bounded-potential comparison used below

If two probability laws differ by a density proportional to `exp(D)`
and D takes values in an interval of length a, then

\[
 D_{\rm KL}(P\Vert Q),\ D_{\rm KL}(Q\Vert P)
       \le a^2/8,
 \qquad \|P-Q\|_{\rm TV}\le a/4.
 \tag{MS9}
\]

Here total variation is one half the L1 distance. To prove the
entropy bound, interpolate by `exp(tD)`. The second derivative of
the log normalizer is the tilted variance of D, at most `a^2/4`:
subtract the midpoint of its range and bound its squared distance
by `a^2/4`. Integrating with either weight t or `1-t` proves the
claim. Pinsker's inequality gives the stated total variation bound.
The bound can always be replaced by one when it exceeds one.

This elementary bound concerns the oscillation of a *log density*.
It is not a continuity assertion for unbounded exponential tilts
under an arbitrary total variation approximation.

## 4. Finite scalar codes and complete source reconstruction

Choose an odd, nondecreasing nearest-grid rounding map Q_d with
`|Q_d(x)-x|<=d`, and put

\[
 C_i=Q_d(m_i(\xi_i)),\qquad C=(C_i)_{i\in I},
 \qquad \Gamma=\mathcal L_\mu(C).
 \tag{MS10}
\]

The map is chosen once for the complete source family. Its per-block
alphabet has cardinality at most `3+2 ceil(K_L/d)`. No good/bad
record split is needed. Define the genuine linear-source code law
and its zero-source reconstruction by

\[
 \begin{split}
 g_h(C)&=\sum_i h_iC_i,
 &Z_C(h)&=E_\Gamma e^{g_h(C)},
 &\Gamma_h(dC)&=Z_C(h)^{-1}e^{g_h(C)}\Gamma(dC),\\
 K(C,d\sigma)&=\mu(d\sigma\mid C),
 &\widehat\mu_h(d\sigma)&=K\Gamma_h(d\sigma)
          =Z_C(h)^{-1}e^{g_h(C(\sigma))}\mu(d\sigma),\\
 Z(h)&=E_\mu e^{F_h},
 &\mu_h(d\sigma)&=Z(h)^{-1}e^{F_h}\mu(d\sigma).
 \end{split}
 \tag{MS11}
\]

The kernel K is independent of h. Since C is finite valued, its
definition is simply the original joint law conditioned on each
positive-probability code value. Neither its existence nor the
statistical result supplies an efficient way of sampling that law.

Let

\[
 e_h(\xi)=g_h(C(\xi))-g_h^0(\xi),\qquad
 E_h=d\|h\|_1,
 \qquad |e_h|\le E_h,
 \qquad a_h=A_h+2E_h.
 \tag{MS12}
\]

The actual source boundary law is proportional to
`exp(g_h^0+r_h) mu_xi`, whereas the reconstructed boundary law is
proportional to `exp(g_h^0+e_h) mu_xi`. Their unnormalized log
density difference `r_h-e_h` lies in `[-E_h,A_h+E_h]`. Hence

\[
 -E_h\le\log\frac{Z(h)}{Z_C(h)}\le A_h+E_h,
 \qquad
 D_{\rm KL}(\mu_h^\xi\Vert\widehat\mu_h^\xi),\
 D_{\rm KL}(\widehat\mu_h^\xi\Vert\mu_h^\xi)
       \le a_h^2/8.
 \tag{MS13}
\]

Pushing forward from xi to C proves

\[
 \begin{split}
 D_{\rm KL}(C_\#\mu_h\Vert\Gamma_h),\
 D_{\rm KL}(\Gamma_h\Vert C_\#\mu_h)&\le a_h^2/8,\\
 \|C_\#\mu_h-\Gamma_h\|_{\rm TV}&\le a_h/4.
 \end{split}
 \tag{MS14}
\]

The chain rule for entropy at the *raw boundary*, followed by the
conditional entropy bound after MS8, yields the complete-spin result

\[
 \begin{split}
 D_{\rm KL}(\mu_h\Vert\widehat\mu_h),\
 D_{\rm KL}(\widehat\mu_h\Vert\mu_h)&\le A_h+a_h^2/8,\\
 \|\mu_h-K\Gamma_h\|_{\rm TV}
       &\le \sqrt{A_h/2+a_h^2/16}.
 \end{split}
 \tag{MS15}
\]

More generally, the proof needs only a record `C=f(xi)` and a
source potential g(C) with `|g(C)-h dot m(xi)|<=E_h`. It therefore
applies to the grouped terminal scalar statistics in RM27--RM32,
using the pulled-back fine source and its accumulated rounding
budget. The new code need not retain the individual fine means.

This proof never adds relative entropies along a triangle. Conditional
entropy and boundary-prior entropy are the two terms in one exact
chain rule. At `d=0`, the reverse complete-spin entropy has the
sharper identity

\[
 D_{\rm KL}(\widehat\mu_h\Vert\mu_h)
   =\log[Z(h)/Z_C(h)]\le A_h,
 \tag{MS16}
\]

because the zero-source residual has conditional mean zero even
under a tilt measurable in xi.

The two Markov kernels in MS14--MS15 are respectively the deterministic
code map and K. Thus they prove both directions of asymptotic
equivalence of the source experiments whenever `sup_h A_h->0` and
`sup_h E_h->0`. This statement concerns all measurable observations
of the reconstructed spin configuration, not just a finite list of
moments. Total variation alone is not used to infer convergence of
unbounded moments; those are paid separately in [RM].

## 5. True smooth sources and the cost of freezing a profile

The comparison also covers the original, unrounded spatial source

\[
 F_R(f)=\frac1{s_R}\sum_{x\in\mathbb Z^3}f(x/R)\sigma_x,
 \qquad R\in\mathbb N,
 \tag{MS17}
\]

for f in a fixed bounded set of Schwartz tests. A fixed finite
collection with bounded real source parameters is a special case.
Take a smooth cutoff equal to one on the cube of radius A and zero
outside the cube of radius `2A`. Let c_i be the physical block
centers, and let `f_{A,i}` be the cutoff test at `c_i/R`. Include
every block intersecting its support and set

\[
 h_i(f)=\frac{s_L}{s_R}f_{A,i},\qquad
 F_{R,L,A}(f)=\sum_i h_i(f)X_i.
 \tag{MS18}
\]

All these codes use the same finite window, independent of f.
For every fixed q, the profile error delta, expressed in original
spin coefficients, has the absolute covariance budget

\[
 \mathcal A(\delta)
 =\sum_{x,y}|\delta_x\delta_y|G(x-y)
 \le C_q\left(\frac LR+A^{-q}\right)^2,
 \qquad L\le R.
 \tag{MS19}
\]

Here and below constants are uniform on the chosen bounded test set.
For a direct proof, the mean-value theorem and Schwartz tails bound
the coefficient error by
`C_q (L/R+A^(-q)) s_R^(-1) (1+|x/R|)^(-4)`.
Partition the lattice into R-cubes. The covariance of any two
R-block sums is at most V(R) by Cauchy--Schwarz, and the sum of
the displayed envelope's suprema over these cubes is bounded.
Expanding the resulting positive block sum proves MS19. In
particular, it uses actual V(R), not a proposed power exponent.

For any two original magnetic coefficient vectors u,v, DSS gives
the following useful full-spin estimate:

\[
 D_{\rm KL}(\mu^u\Vert\mu^v),\
 D_{\rm KL}(\mu^v\Vert\mu^u)
       \le\tfrac12\mathcal A(u-v),\qquad
 \|\mu^u-\mu^v\|_{\rm TV}
       \le\tfrac12\sqrt{\mathcal A(u-v)}.
 \tag{MS20}
\]

Indeed interpolate along the original linear field `v+t(u-v)`.
Its log-partition second derivative is the variance of the
difference source, bounded by `mathcal A(u-v)` uniformly in t.
The same two weighted integrations as after MS8 prove MS20.
Finite sources and finite free graphs establish the formula first;
the original signed-source exponential envelope pays the limits to
mu and to Schwartz sources. No modified multispin measure is
asserted to satisfy DSS.

The squared block-coefficient sum satisfies

\[
 A_{h(f)}\le C\lambda_{R,L},\qquad
 \lambda_{R,L}=\left(\frac RL\right)^3\frac{V(L)}{V(R)}
       \le C\frac{L^2}{R^{4/3}}.
 \tag{MS21}
\]

The first inequality is the uniformly bounded discrete L2 sampling
of the tests. The second uses the inherited original-model bounds
`c R^(13/3)<=V(R)` and `V(L)<=C L^5` from [GF]. No critical power
law or scaling-limit assumption is substituted.

Combining MS14--MS15 with MS19--MS20 gives explicit kernels in both
directions for the actual smooth-source family. With
`eta=L/R+A^(-q)` and `a_h=A_h+2E_h`, their errors are at most

\[
 \begin{split}
 \|C_\#\mu^{F_R(f)}-\Gamma_{h(f)}\|_{\rm TV}
       &\le C_q\eta+a_h/4,\\
 \|K\Gamma_{h(f)}-\mu^{F_R(f)}\|_{\rm TV}
       &\le C_q\eta+\sqrt{A_h/2+a_h^2/16}.
 \end{split}
 \tag{MS22}
\]

The logarithms of the true and code partition functions differ by
at most `C_q eta+A_h+E_h`. For the extra profile term, integrate
the source mean along the interpolation. Its absolute derivative
is bounded by `sqrt(mathcal A(delta))` times the square root of a
uniform source covariance budget. This follows from DSS applied
to the mixed covariance and Cauchy--Schwarz for the original
positive covariance kernel. It is also the direct source-envelope
argument used in [FE].

Thus `L=o(R^(2/3))`, `A->infinity`, and `E_h->0` suffice for this
uniform comparison. A larger terminal block produced by the
mean-preserving hierarchy in [RM] need not satisfy that small-block
condition anew: its residual and rounding costs are paid at the
initial level.

## 6. A concrete information budget with no exceptional records

The worst-case code alphabet, and therefore its entropy under every
probability law, obeys

\[
 \log|\mathcal C_I|
 \le N\log\bigl(3+2\lceil K_L/d\rceil\bigr),\qquad
 K_L\le C L^{5/6}.
 \tag{MS23}
\]

For example take integer `L` comparable to `R^(2/3)/log R`,
`A=log R`, `W=e+R+N`, and `d=W^(-3)`. Then

\[
 \begin{gathered}
 N=O(R\log^6R),\qquad
 \lambda_{R,L}=O(\log^{-2}R),\qquad
 E_h\le C N W^{-3}=O(W^{-2}),\\
 \log|\mathcal C_I|=O(R\log^7R),\qquad
 \sup_f\|K\Gamma_{h(f)}-\mu^{F_R(f)}\|_{\rm TV}
         =O(1/\log R).
 \end{gathered}
 \tag{MS24}
\]

In the bound for E_h we used `s_L<=s_R` for `L<=R` and the
bounded test sup norm. The variance inequality follows by embedding
an L-cube in an R-cube and retaining its nonnegative correlations.
Choose q at least two for the stated tail error. These are all-integer
R estimates. The volume of the cutoff window and its logarithmic
factors are paid explicitly.

This budget is not an efficient description of the conditional kernel
K or of the correlated probability table Gamma. In particular, a
small number of bits in a statistic is distinct from a small
description of its probability law. It is also distinct from the
area-scale lower bound for reconstructing the entire microscopic
conditional law while keeping each prescribed raw boundary fixed
in [BI]. K resamples that hidden boundary under its true joint
conditional law; the BI reconstruction task does not allow this.

## 7. Exact covariance and information retained before rounding

Let `m=(m_i)` denote the exact, finite-valued mean vector. Tower
conditioning gives

\[
 E(X_i\mid m)=m_i,\qquad
 \operatorname{Cov}(X_i,X_j\mid m)=0\quad(i\ne j).
 \tag{MS25}
\]

For the second identity, first condition on xi. The cross conditional
covariance is zero and the product of means is `m_i m_j`, already
measurable in m. This is not conditional independence given m:
the conditional variance and higher moments can depend on hidden
boundary details and can remain jointly correlated after those
details are integrated out.

Let

\[
 q_L=E\operatorname{Var}(X_i\mid\xi_i),\qquad 0\le q_L\le1.
\]

Translation invariance and total covariance imply, on the complete
coarse lattice,

\[
 \operatorname{Cov}(m_0,m_z)
       =\operatorname{Cov}(X_0,X_z)-q_L\mathbf1_{\{z=0\}}.
 \tag{MS26}
\]

For a finite p-parameter magnetic source with coefficient columns
`h^alpha`, the zero-source Fisher information matrices of the full
spin and exact-mean experiments therefore satisfy the exact identity

\[
 I_{\rm spin}-I_{\rm mean}
       =q_L H^{\mathsf T}H,
 \qquad H_{i\alpha}=h_i^\alpha.
 \tag{MS27}
\]

The full-spin score is `sum_i h_i^alpha X_i`; its projection onto
the observed mean vector is `sum_i h_i^alpha m_i`. Both have mean
zero. Their covariance decomposition proves MS27. Thus the small
Euclidean source budget measures an exact contact information loss,
while the order-one critical source information is carried by the
correlated mean prior. MS27 is stated for exact means; rounding
requires the already paid estimates, not an unchanged identity.

## 8. The mean prior still has critical susceptibility

For fixed L, sum the original coarse covariance over the cube
`|z|_infinity<=n`. The union of its physical blocks contains, about
every x in B_0, a lattice cube of radius comparable to nL for
`n>=2`. The original critical susceptibility lower bound
`chi(r)>=c r^(4/3)`, inherited in [GF], and MS26 give

\[
 \begin{split}
 \sum_{|z|_\infty\le n}\operatorname{Cov}(m_0,m_z)
 &\ge \frac{cL^3}{V(L)}(nL)^{4/3}-q_L\\
 &\ge c\frac{L^{13/3}}{V(L)}n^{4/3}-1.
 \end{split}
 \tag{MS28}
\]

In particular the covariance sum diverges for each fixed L.
All off-diagonal summands are nonnegative because they are the
original block covariances. Removing the conditionally independent
interior fluctuations cannot turn this retained field into a law
with a summable covariance bound. This excludes a proposed uniformly
mixing closure whenever that closure actually implies such a bound.
It does not exclude a critical finite-range Gibbs action: the
original nearest-neighbor Ising law itself is an example with
divergent susceptibility.

For a fixed positive rounding mesh, a pointwise covariance error
bound would accumulate over the n-cube and does not prove MS28
for the rounded process. The triangular experiment approximation
in MS24 has a different order of limits and remains valid. No
fixed-mesh susceptibility conclusion is silently imported from it.

The separate [MP] argument uses actual mean blocks at every `L>=2` to show
loss of the Gibbs lattice condition and propagation of conditional
dependence to arbitrarily remote blocks. Thus the exact retained mean
prior has no finite interaction-range Markov property. This does not
exclude an infinite-range quasilocal Gibbs representation, or prove
non-Gibbsianness in the usual continuity sense.

## 9. Dependencies, failure records, and remaining target

- [SC], SC3--SC8: disjoint blocks, raw inner boundaries, and the
  exact conditional product. Boundary records remain correlated.
- Ding--Song--Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
  Corollary 1.3: covariance domination under arbitrary signed
  fields on the original pair-ferromagnetic graph. The same
  primary input was read for [SL]. MS5 and MS20 explain every
  new use here.
- [GF], GF4 and GF6, with its session-2 boundary-load provenance:
  actual block variance bounds and critical susceptibility growth.
  [FE] supplies the established full-field normalization context;
  MS19 includes the profile estimate actually needed here.
- [RM] extends the current RC code means through growing depth,
  pays all fixed moments, and identifies the full field with the
  retained mean field. The present note supplies the different,
  source-independent complete-spin reconstruction kernel.
- At publication synchronization, session 9's
  [growing contact replacement](https://github.com/TheorySwampland/ising-model-cache/blob/ee7b1254488cc5b0127ad6350232ca9352404b52/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/growing-contact-replacement.md),
  GR11--GR21, was read at its precise scope. It already proves
  conditional boundary replacement in the distribution topology
  with a susceptibility budget, for general fixed local records
  and overlapping translated blocks. Its complete nonlinear-source
  comparison pays a separate, narrower radius window. The present
  specialized linear-magnetization result uses disjoint conditional
  blocks, the field-uniform DSS Hessian, and explicit comparison
  kernels for the complete spin experiment. No priority is claimed
  for conditional projection preserving a macroscopic field.
- That unit's [nonlinear contact actions](https://github.com/TheorySwampland/ising-model-cache/blob/ee7b1254488cc5b0127ad6350232ca9352404b52/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/nonlinear-contact-actions.md),
  NA18--NA24, retains an even action and possible scalar source
  translation at its larger contact strength. The weak-source
  estimates here do not authorize deleting a vanishing zero-source
  contact from an arbitrary finite action.
- Session 9's [contact Gaussian sector](../../critical-3d-ising-conformal-limit-phase-2-session-9/work/contact-gaussian-sector.md)
  already treats fixed bounded block contacts and their own-scale
  white-noise limit. No fixed-contact Gaussian limit is claimed as
  a new result here. The present bounds track growing block size
  directly and compare entire physical source experiments.

Failed shortcuts are explicit. Small code entropy does not give a
small interaction norm. A zero-source scalar code does not preserve
conditional independence. Small total variation does not alone
give moment control. Nor can a scalar quantization error be summed
over an infinite susceptibility without another estimate.

The remaining research target is the spatial law of the retained
means and a scale-consistent complete action for it. The original
non-Gaussian conformal-limit proposition remains unresolved.

[AE]: analytic-emission-compression.md
[RC]: iterated-analytic-recoding.md
[SC]: conditional-emission-compression.md
[SL]: source-adapted-action-localization.md
[GF]: gaussian-block-renormalization.md
[FE]: gaussian-field-equivalence.md
[BI]: boundary-information-barrier.md
[RM]: retained-mean-field-renormalization.md
[MP]: mean-prior-spatial-obstruction.md
