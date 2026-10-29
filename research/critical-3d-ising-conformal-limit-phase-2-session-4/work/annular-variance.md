# Annular covariance on a positive density of scales

Date: 2026-10-29 (UTC). Continuation from main
`56d8b6748f6528c962bb6f63b45124b61c485f04`. The complete unit ENTRY
was reread. This is an exploratory author derivation, with no claim of
independent review, formal verification, or literature novelty.

## 1. Result and the estimate that is still missing

Work in the exact infinite-volume critical free nearest-neighbor Ising
state `mu` on `Z^3`. Retain the original quantities

\[
 S_R=\sum_{x\in B_R}\sigma_x,\qquad
 V_R=\mu(S_R^2),\qquad
 M_R=E_{B_{2R},+}S_R,\qquad u_R=M_R/\sqrt{V_R}.
 \tag{AV1}
\]

The denominator is never replaced by a plus-state variance. The plus
state has only its ordinary physical exterior boundary.

This note pays an additional geometric premise in the boundary-to-fourth-
cumulant inequalities of [boundary-cumulant.md](boundary-cumulant.md) and
[mixed-source-response.md](mixed-source-response.md).
On a prescribed geometric grid, a positive lower density of radii has
an exterior annulus whose covariance with `S_R` is at least `V_R`.
The proof uses the actual lower variance `V_R >= c R^(13/3)`, stationarity,
nonnegative correlations, and a finite block tiling. It needs no pressure
record, assumed critical exponent, or annular independence.

On those same radii, the original boundary mean yields a quantitative
Binder lower bound

\[
 \mathcal B_R(\varphi)\ge \frac{c_\varphi}{u_R^2}
 \ge \frac{c_\varphi}{(1+u_R)^2}
 \tag{AV2}
\]

for one fixed nonnegative compact smooth bump `varphi`. Thus the existing
averaged boundary criterion supplies a nonzero non-Gaussian
**variance-normalized** field tangent by a route that does not use
pressure selection. It also supplies a quantitative positive upper
density of Binder-good radii on a geometric grid.

The averaged boundary bound itself remains unproved. Annular covariance
is obtained only on the stated positive-density set, not at every radius.
This does not settle the requested fixed-power full conformal limit.

## 2. The actual lower variance being adopted

Session 2's
[boundary-load.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/boundary-load.md),
BL5--BL11, derives

\[
 V_R\ge c_v R^{13/3},\qquad R\ge1,
 \tag{AV3}
\]

from the published Duminil-Copin--Panis reflected-current inequality,
the infrared upper bound, and the stated MMS comparison. These inputs
were already adopted in this unit's NC18. In particular AV3 is an
all-radius bound and does not assume the existence of an exponent.
Decrease `c_v` once so the displayed inequality holds at all radii used
below. Only AV3, rather than the conditional pressure conclusions of
boundary-load, is used here.

The argument works more generally with `V_R >= c R^s`, `s > 3`.
The value `s=13/3` gives the constants below. A lower growth exponent
strictly greater than the dimension is the reason a positive fraction
of scales must carry appreciable covariance outside a fixed near region.

## 3. A finite annulus and an exact covariance sum

Fix

\[
 k=64,\qquad K=k+3=67,\qquad \ell_R=2R+1.
 \tag{AV4}
\]

For `d in Z^3`, the cubes

\[
 A_d=B_R+\ell_R d
\]

partition the lattice. Define the finite exterior set and its spin sum by

\[
 D_R=\bigcup_{2\le |d|_\infty\le K-1}A_d,\qquad
 G_R=\sum_{x\in D_R}\sigma_x,\qquad
 C_R=\operatorname{Cov}_\mu(S_R,G_R),\qquad
 c_R=C_R/V_R.
 \tag{AV5}
\]

The excluded 27 central tiles form exactly `B_(3R+1)`. The full union
through offset `K-1` is `B_(Rhat)`, where

\[
 \widehat R=(2K-1)R+(K-1).
 \tag{AV6}
\]

In particular `D_R` is disjoint from `B_(2R)` and from its adjacent
exterior layer. Adding a source on `D_R` does not change the ordinary
conditional specification inside `B_(2R)`. It is only a finite source
experiment in the original state, not a pinned inner shell.

Let `R'` satisfy

\[
 kR\le R'\le kR+k,\qquad R\ge k.
 \tag{AV7}
\]

The `K^3` tiles with offsets
`i in {-(K-1)/2,...,(K-1)/2}^3` have union
`B_(KR+(K-1)/2)`, which contains `B_(R')` by AV7.
For an offset difference `d`, its multiplicity in the variance of
this tiled union is

\[
 n(d)=\prod_{a=1}^3(K-|d_a|)_+\le K^3.
\]

Every covariance is nonnegative. Translation invariance and
Cauchy--Schwarz also give

\[
 0\le \operatorname{Cov}_\mu(S_{A_0},S_{A_d})\le V_R.
 \tag{AV8}
\]

Expand the tiled variance, use the multiplicity bound, and separate
the 27 offsets `|d|_infinity <= 1`. This proves

\[
 \boxed{V_{R'}\le K^3(27V_R+C_R).}
 \tag{AV9}
\]

Applying the `L^2` triangle inequality directly to the same `K^3`
tiles gives the companion bound

\[
 V_{R'}\le K^6V_R.
 \tag{AV10}
\]

These are original-state estimates. AV9 uses a covariance with the
entire displayed annulus; it does not infer a uniform covariance with
one preselected distant cube.

## 4. A finite-prefix density certificate

Let `R_j`, `j >= 0`, be any integer grid with `R_0 >= k` and

\[
 kR_j\le R_{j+1}\le kR_j+k.
 \tag{AV11}
\]

Set

\[
 a=\log28,\quad b=3\log K,\quad
 \lambda=\frac{13}{3}\log k-3\log K,\quad
 \theta=\frac{\lambda-a}{b-a}>0,\quad
 D_0=\log\frac{V_{R_0}}{c_vR_0^{13/3}}\ge0.
 \tag{AV12}
\]

For the fixed numbers AV4, `theta` is greater than `0.22`.
Write

\[
 \mathcal G_N=\{0\le j<N:C_{R_j}>V_{R_j}\}.
\]

Then the explicit estimate is

\[
 \boxed{|\mathcal G_N|\ge
       \theta N-\frac{D_0}{b-a}.}
 \tag{AV13}
\]

Indeed, put `x_j=log(V_(R_(j+1))/(K^3V_(R_j)))`. The variance lower
bound and `R_N >= k^N R_0` give

\[
 \sum_{j=0}^{N-1}x_j
 =\log\frac{V_{R_N}}{V_{R_0}}-3N\log K
 \ge\lambda N-D_0.
 \tag{AV14}
\]

At an index outside `G_N`, AV9 gives `x_j <= log28 = a`.
At every index AV10 gives `x_j <= b`. Therefore the same sum is at
most `aN+(b-a)|G_N|`, proving AV13. No lower bound on each individual
`x_j` is required.

For another fixed threshold `c_*>0`, replace `a` by `log(27+c_*)`.
The formula is valid whenever `lambda > a`. One can also choose a
larger even `k` and `K=k+3`; as `k` tends to infinity the displayed
density approaches `4/9`. This limit is a property of the certificate,
not an optimality assertion about the Ising model.

The exact grid in the existing averaged-screening target is compatible
with this construction. If

\[
 r_n=\left\lfloor\frac{2^{n+j_0}}3\right\rfloor,
 \qquad R_j=r_{6j},
 \tag{AV15}
\]

then `R_(j+1)=64R_j+floor(64t_j)` for some `0 <= t_j < 1`.
Thus AV11 holds. Increase `j_0` if needed to ensure `R_0 >= k`.
A finite change of starting index does not alter a finite
prefix-liminf average of a nonnegative cost.

## 5. Transfer to a fixed bulk fourth cumulant

For any finite nonnegative coefficient sum `F` supported inside
`B_(2R)` and `G` supported outside it, MR4--MR5 in
[mixed-source-response.md](mixed-source-response.md) prove

\[
 -\kappa(F,G,G,G)\ge\frac32
 \frac{\operatorname{Cov}_\mu(F,G)^3}
      {(E_{B_{2R},+}F)^2},\qquad
 -\kappa_4(F+G)\ge6
 \frac{\operatorname{Cov}_\mu(F,G)^3}
      {(E_{B_{2R},+}F)^2}.
 \tag{AV16}
\]

The second inequality retains four copies of the first mixed deficit
in the expansion of `-kappa_4(F+G)`; all remaining terms are nonnegative.
The elementary scalar Lee--Yang finite-difference argument in
[boundary-cumulant.md](boundary-cumulant.md) separately proves the
second bound with the weaker coefficient `32/9`. Thus the finite tiling
route does not depend on the stronger analytic representation for its
qualitative conclusion.

Use `F=S_R` and the actual `G_R` in AV5. Choose once a nonnegative
`varphi in C_c^infinity(R^3)` which equals one on
`[-(2K+1),2K+1]^3`. This covers `B_(Rhat)/R` for all `R >= k`.
Write

\[
 F_R^\varphi=\sum_x\varphi(x/R)\sigma_x,\quad
 \mathcal V_R^\varphi=\mu((F_R^\varphi)^2),\quad
 \mathcal B_R(\varphi)=
 \frac{-\kappa_4(F_R^\varphi)}{(\mathcal V_R^\varphi)^2}.
 \tag{AV17}
\]

Fixed-support cube tiling, positivity and Cauchy--Schwarz give a finite
`A_varphi`, independent of `R`, with

\[
 V_R\le\mathcal V_R^\varphi\le A_\varphi V_R.
 \tag{AV18}
\]

The original zero-field kernel `-U_4(x_1,x_2,x_3,x_4)` is pointwise
nonnegative, including repeated labels. Since the coefficients of
`F_R^varphi` dominate those of `S_R+G_R`, AV16 yields

\[
 \mathcal B_R(\varphi)
 \ge\frac{6}{A_\varphi^2}\frac{c_R^3}{u_R^2}.
 \tag{AV19}
\]

Consequently AV2 holds at every radius in `G_N`, with
`c_varphi=6/A_varphi^2`. This is a genuine boundary-to-bulk
estimate. Neither a pressure normalization nor a positive-field
fourth-cumulant sign is assumed. Multivariate Lee--Yang and the positive
mixed-response representation pay AV16; the separate weaker route uses
the global scalar quartic bound and nonnegative-field GHS.

The mixed bound can also be retained with two fixed, separated smooth
profiles. Choose `f_in >= 0` equal to one on `[-1,1]^3` and supported
inside `(-2,2)^3`. Choose `g_out >= 0` which vanishes on `[-5/2,5/2]^3`,
equals one on `[-(2K+1),2K+1]^3` outside `(-3,3)^3`, and has compact
support. The two supports have a positive physical separation. Their
lattice coefficients dominate those of `S_R` and `G_R`, respectively.
The same pointwise nonnegative fourth-deficit kernel gives

\[
 \frac{-\kappa_\mu(M_R(f_{\rm in}),M_R(g_{\rm out}),
                     M_R(g_{\rm out}),M_R(g_{\rm out}))}{V_R^2}
 \ge\frac32\frac{c_R^3}{u_R^2},\qquad
 M_R(f)=\sum_x f(x/R)\sigma_x.
 \tag{AV19a}
\]

Thus the witness need not be supplied by a quartic term confined to a
single observed region. AV19a has one interior and three exterior
insertions; removing possible coincidences among all three exterior
entries is the separate source-separation interface described below.

For the sharp block one likewise obtains

\[
 \frac{-\kappa_4(S_{\widehat R})}{V_{\widehat R}^2}
 \ge\frac{6}{(2K-1)^{12}}\frac{c_R^3}{u_R^2},
 \tag{AV20}
\]

because `B_(Rhat)` is exactly `(2K-1)^3` translates of `B_R`.
The smooth version is used for the field interface.

## 6. An averaged boundary bound gives a Binder floor

Suppose, still as an unpaid premise, that along AV11

\[
 \liminf_{N\to\infty}\frac1N
    \sum_{j=0}^{N-1}\log(1+u_{R_j})<\infty.
 \tag{AV21}
\]

Choose a finite `C` and arbitrarily large prefixes for which the sum
is at most `CN`. For all sufficiently large such `N`, AV13 gives
`n_N=|G_N| >= theta N/2`. Let `q_N=n_N/N`. Jensen's inequality and
AV19 give

\[
 \begin{aligned}
 \frac1N\sum_{j=0}^{N-1}\mathcal B_{R_j}(\varphi)
 &\ge c_\varphi q_N
       \exp\left\{-\frac2{n_N}
          \sum_{j\in\mathcal G_N}\log(1+u_{R_j})\right\}\\
 &\ge c_\varphi\frac\theta2 e^{-4C/\theta}
       =:\delta>0.
 \end{aligned}
 \tag{AV22}
\]

For the last inequality use that `q exp(-2C/q)` increases for `q>0`.
The Binder quantities lie in `[0,2]`. Hence, on those prefixes, the
fraction of indices with `B_(R_j)(varphi) >= delta/2` is at least
`delta/4`. Thus a fixed positive Binder floor holds on an unbounded
set of positive upper index density.

The original S4-1 premise on all `r_n` implies AV21 on `R_j=r_(6j)`.
For any prefix length `N`, the subgrid sum through `floor(N/6)` is
bounded by the full nonnegative sum through `N`. Dividing by the
subgrid length increases a bounded-prefix average by at most a factor
tending to six. This argument requires no interchange of a liminf
with an arbitrary subsequence and no statistical independence.

More generally an averaged increasing unbounded cost of `u_R` suffices:
Markov bounds the fraction with `u_R > U`, and `U` may be chosen so
that this fraction is smaller than the fixed good-covariance density.
The logarithmic version has the explicit quantitative bound AV22.

## 7. Field consequence and precise remaining scope

Adopt Sections 2--3 of session 3's
[field-interface.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md),
at the baseline named above. Its positive-bump tiling, GKS/GHS source
bound, and Hermite compactness argument apply exactly to the fixed
`varphi` in AV17. The fields

\[
 \Psi_R(g)=(\mathcal V_R^\varphi)^{-1/2}
            \sum_xg(x/R)\sigma_x
 \tag{AV23}
\]

are tight in `S'(R^3)`, and every convergent subsequence has convergence
of every mixed Schwartz moment. They satisfy
`E Psi_R(varphi)^2=1`. On the Binder-good set just obtained, every
field tangent satisfies

\[
 -\kappa_4(\Psi(\varphi))\ge\delta/2>0.
 \tag{AV24}
\]

This proves a nonzero non-Gaussian field tangent under AV21. The
normalization in AV23 is adaptive. By AV18 one can alternatively
extract a subsequence at the original block normalization `V_R^(-1/2)`;
the ratio of the two normalizations has a finite positive subsequential
limit, so non-Gaussianity persists. Neither normalization is declared
to equal a fixed pure power.

The source-separation estimates of session 3 additionally remove pair
diagonals from the fourth-deficit measure and supply separated smooth
witnesses at this normalization. That optional conclusion uses their
explicit original-current estimate; the present variance-flux and
Binder-floor arguments do not need it.

The annular covariance certificate is unconditional in the prescribed
model. A bounded average of the boundary mean is not. Gaussianization
can therefore still coexist with the certificate by forcing `u_R`
to grow on its good-covariance scales, precisely as AV19 quantifies.
Nothing here proves the missing average, a fixed critical exponent,
full-sequence uniqueness, complete OS axioms, or Möbius covariance.

## Source and derivation record

- Duminil-Copin--Panis,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
  Theorem 1.3/(1.13), the infrared estimate (1.6), and its stated MMS
  facts: the published inputs to the explicitly adopted BL5--BL11
  lower variance, not a new external critical asymptotic.
- [mixed-source-response.md](mixed-source-response.md), MR4--MR5:
  the mixed and combined-source estimates AV16. The complete simpler
  proof in [boundary-cumulant.md](boundary-cumulant.md) gives the weaker
  combined coefficient `32/9` from scalar Lee--Yang and GHS alone.
  Both retain the original physical plus-boundary comparison.
- Session 3's field-interface, FI2--FI9: the adopted smooth-bump
  variance normalization, field tightness and mixed-moment passage.
- AV9--AV15 are the finite tiling and density derivations here;
  AV19--AV24 integrate them with the boundary cumulant bridge.
  They do not assert novelty relative to unsearched literature.
