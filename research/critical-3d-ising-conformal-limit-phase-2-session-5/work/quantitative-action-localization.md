# Quantitative growing-window localization from the original Ising boundary

Date: 2026-10-28 (America/Los_Angeles). Session-5 forward exploration
at `TheorySwampland/ising-model-cache@1f531937af2adc23b6327716f3c21a77b242da7f`.
The current unit entry was read in full. Published CA, TH, and GT
are used as established inputs; their unchanged proofs are not
independently audited or retested here. This is an author derivation,
not a claim of literature priority. The original conformal-limit
proposition remains open.

## 1. Outcome: the CA compactness step admits an explicit modulus

The CA finite-range Gibbs approximants have a quantitative
growing-window comparison with the actual Gaussian output. The new
ingredient is a finite-boundary conditional relative-entropy estimate
for a stationary law whose free energy is near the minimum of the
original spin-and-observation system.

For a coarse cube `B` of side `ell`, the estimate is

\[
 E_T D\big(T(d\sigma_B,dy_B\mid\sigma_{\partial B})
       \Vert\gamma_B^{\rm Ising}(d\sigma_B\mid\sigma_{\partial B})
                       K_t^B(dy_B\mid\sigma_B)\big)
 \le(\ell+1)^3\,[f(T)+p_{\rm Ising,L}].
\]

The conditioning is on the **finite original spin boundary**, not on
the full exterior observations. The proof uses separators, finite
relative-entropy chain rules, and the original nearest-neighbor
interaction. It makes no critical Poincare or logarithmic Sobolev
assumption and never substitutes a ferromagnetic model for the
Gaussian posterior.

Applied to CA, this gives a total-variation modulus on an arbitrary
finite output window. Original plus-boundary magnetization supplies
the boundary term. A second argument controls the full corrected GT
source metric with explicit constants. The resulting scale choices
allow prescribed windows, block sizes, and finite source families to
grow. They can be extremely expensive: this result does not supply
a useful fixed-range critical RG map or a polynomial convergence
rate in the physical scale.

## 2. Established inputs and notation

The original spin law `mu` is the critical zero-field nearest-neighbor
Ising state on the fine lattice. For integer block side `L`, use

\[
 B_z=Lz+\{0,\ldots,L-1\}^3,\qquad
 X_z=M_{B_z}/s_L,\qquad K_L=L^3/s_L,\qquad
 Y_z=X_z+\sqrt t\,Z_z,
 \qquad P_{L,t}=\mathcal L(Y).
 \tag{QL1}
\]

Here `E X_z^2=1`, `|X_z|<=K_L`, and the `Z_z` are independent
standard Gaussians. Noise variance is denoted by `t` throughout.
The CA interaction of range `n-1` is made from every translated
coarse `n`-cube marginal. Let `Q_{L,t,n}` be any translation-invariant
Gibbs state of that complete interaction. Finite-`n` uniqueness is
not required.

The original joint reference on one coarse site is
`varrho_(L,t)(d sigma,dy)=u_L(d sigma)K_t(dy|sigma)`, with `u_L`
uniform on the `2^(L^3)` original block-spin configurations. The
Gaussian channel is normalized and entirely retained. Relative to
this reference the only interaction is the bounded original Ising
spin interaction, of coarse range one. For a stationary joint law
`T`, write

\[
 r(T)=\sup_{N\ge1}\frac{D(T_{C_N}\Vert\varrho_{L,t}^{\otimes C_N})}{N^3},
 \qquad f(T)=r(T)-E_T\mathcal E_0,
 \qquad \delta(T)=f(T)+p_{\rm Ising,L}\ge0.
 \tag{QL2}
\]

The positive log-energy density `mathcal E_0` allocates each original
bond once, and `p_(Ising,L)` is the original pressure per coarse
site relative to the uniform spin reference. CA27 supplies the
specific-entropy formula; CA28--CA30 give the minimum free energy.

CA's posterior lift, independent cube tiling, and uniform origin
average yield a stationary joint law `bar T_n` such that

\[
 \delta(\bar T_n)\le c_*\frac{L^2}{n},
 \qquad c_*:=6\log2+18\beta_c,
 \qquad
 \|(\bar T_n)_{Y_A}-(Q_{L,t,n})_A\|_{\rm TV}
       \le\frac{s(A)}{n},
 \tag{QL3}
\]

where
`s(A)=sum_(j=1)^3 [max_(z in A) z_j-min_(z in A) z_j]`.
Total variation means the supremum over events. Bounds exceeding
one may always be capped at one. These are CA26 and CA31, with
their original constants and the actual finite posterior.

## 3. A quantitative finite-boundary conditional-entropy lemma

### 3.1 Finite relative entropy from the free-energy excess

Let `T` be any coarse-translation-invariant joint law with finite
`delta(T)`. Let `Pi_(C_N)^f` be the original joint law on a physical
cube of side `LN`, with free spin boundary and the true product
observation channel. Its density relative to `varrho^(C_N)` is
`exp(mathcal E_(C_N))/Z_(L,C_N)^f`. Consequently

\[
 \begin{split}
 D(T_{C_N}\Vert\Pi_{C_N}^{\rm f})
 &=D(T_{C_N}\Vert\varrho^{\otimes C_N})
      -E_T\mathcal E_{C_N}+\log Z_{L,C_N}^{\rm f}\\
 &\le N^3\delta(T)+6\beta_cL^2N^2.
 \end{split}
 \tag{QL4}
\]

Indeed, the first term is at most `N^3 r(T)` by (QL2). Allocating
the energy by positive bond directions misses `3(LN)^2` outgoing
bonds at the finite cube's positive faces, so
`|N^3 E_T mathcal E_0-E_T mathcal E_(C_N)|<=3 beta_c L^2N^2`.
The finite-pressure comparison in CA25 costs another
`3 beta_c L^2N^2`. No property of the signs of correlations under
`T` is used.

### 3.2 Separate interior cubes by one coarse layer

Fix a coarse cube `B` of side `ell`. Its physical spin region is
`V_B=union_(z in B) B_z`; let `partial B` denote the fine-lattice
external nearest-neighbor spin boundary of `V_B`. Define

\[
 \begin{split}
 \kappa_B(T):={}&E_{T_{\sigma_{\partial B}}}
 D\Big(
 T(d\sigma_B,dy_B\mid\sigma_{\partial B})\ \Big\Vert\\
 &\hspace{2.5cm}
 \gamma_B^{\sigma_{\partial B}}(d\sigma_B)
             K_t^B(dy_B\mid\sigma_B)\Big).
 \end{split}
 \tag{QL5}
\]

Here `gamma_B^eta` is the original finite-volume Ising kernel with
the specified fine spin boundary. The target variables include both
the inside spins and their outputs. The outputs inside `B` have not
been fixed as posterior data.

In a large coarse cube `C_N`, put translates `B_1,...,B_(M_N)` of
`B` on a grid of spacing `ell+1`, discarding cells next to the
outer boundary. Let `S` be the remaining coarse sites. Then

`M_N/N^3 -> (ell+1)^(-3)`.

Every physical external spin boundary of a selected cube lies in
`S`, and no original bond connects distinct selected cubes. Under
`Pi_(C_N)^f`, conditioning on all joint coordinates of `S` therefore
makes the selected inside joint laws a product:

\[
 \Pi^{\rm f}\big(d\sigma_{\cup B_j},dy_{\cup B_j}
                         \mid\sigma_S,y_S\big)
 =\bigotimes_{j=1}^{M_N}
       \gamma_{B_j}^{\sigma_{\partial B_j}}(d\sigma_{B_j})
       K_t^{B_j}(dy_{B_j}\mid\sigma_{B_j}).
 \tag{QL6}
\]

The Gaussian variables in the separator are harmless here because
its spins are also conditioned. This is an exact conditional law
of the original joint system, not a statement that a Gaussian
posterior remains ferromagnetic.

Apply the relative-entropy chain rule with `S` first. Discard its
nonnegative marginal entropy. Relative entropy to the conditional
product in (QL6) is at least the sum of its component marginal
relative entropies. Finally, average over all separator variables
except the local fine spin boundary. Convexity of relative entropy
can only decrease those terms, since the reference component depends
on the separator only through that boundary. Thus

\[
 D(T_{C_N}\Vert\Pi_{C_N}^{\rm f})
 \ge\sum_{j=1}^{M_N}\kappa_{B_j}(T)
 =M_N\kappa_B(T).
 \tag{QL7}
\]

The last equality uses stationarity. Combine (QL4) and (QL7), divide
by `N^3`, and take `N` to infinity. The surface term disappears:

\[
 \boxed{\qquad
 \kappa_B(T)\le(\ell+1)^3\delta(T).
 \qquad}
 \tag{QL8}
\]

This proof uses finite joint relative entropies, so no differential
entropy of a conditional continuous distribution has been subtracted
from an infinite quantity. It also applies to the nonergodic finite
origin mixture `bar T_n`.

The finite conditioning set and stationarity are essential. A small
free-energy density does not generally bound the one-site conditional
entropy given the entire exterior: a large finite cell can carry a
single parity constraint whose entropy cost per site is small while
all other spins in that cell determine the last spin. Nor can the
stationarity assumption be dropped for a finite localized change of
law. Neither stronger assertion is used in (QL8).

## 4. Turn the conditional defect into a boundary mixture

Let `R_B^T` be the joint law on `B` obtained by drawing its fine
spin boundary with law `T_(sigma_partial B)`, then drawing inside
spins with `gamma_B`, and finally applying the true product channel.
The joint relative entropy including that boundary is exactly
`kappa_B(T)`. For any output window `A subset B`, data processing,
Pinsker, and the ordinary Hellinger bound give

\[
 \begin{split}
 \|T_{Y_A}-(R_B^T)_{Y_A}\|_{\rm TV}
       &\le\sqrt{\kappa_B(T)/2},\\
 H^2(T_{Y_A},(R_B^T)_{Y_A})
       &\le\kappa_B(T),\qquad
 H^2(P,Q):=\int(\sqrt p-\sqrt q)^2.
 \end{split}
 \tag{QL9}
\]

The second line will avoid an unnecessary square-root loss when
passing to the GT source metric.

Define the original finite-volume plus-boundary magnetization

\[
 m_+(r):=\langle\sigma_0\rangle_{[-r,r]^3,\beta_c}^{+},
 \qquad r\ge1.
 \tag{QL10}
\]

It is a finite Ising partition-sum ratio. It decreases to zero by
ferromagnetic boundary monotonicity and uniqueness of the original
critical state. The latter is the established
Aizenman--Duminil-Copin--Sidoravicius result used in CA. No polynomial
or prescribed numerical decay rate for `m_+(r)` is assumed here.

Suppose every fine spin in the physical target
`V_A=union_(z in A) B_z` has its translated radius-`r` cube contained
in `V_B`. Original boundary monotonicity gives
`m_(V_B)^+(x)<=m_+(r)` for each such spin. A finite-volume monotone
grand coupling of all boundary conditions, together with an
independently drawn actual boundary, then gives

\[
 \|(R_B^T)_{Y_A}-(P_{L,t})_A\|_{\rm TV}
       \le\sum_{x\in V_A}m_{V_B}^+(x)
       \le L^3|A|m_+(r).
 \tag{QL11}
\]

For clarity, the grand coupling can be obtained with common
single-spin update uniforms: the Ising probability of a plus spin
is increasing in all neighboring and boundary spins. The finite
chains for every boundary are irreducible; a stationary joint
coupling keeps every inside sample between its all-plus and
all-minus counterparts. Their disagreement probability at `x` is
`m_(V_B)^+(x)`. If the two extremes agree on `V_A`, every middle
boundary sample agrees there. The union bound proves (QL11), and
using the same independent Gaussian noises preserves agreement of
the outputs. Thus the result holds for an arbitrary boundary
distribution induced by `T`.

## 5. An explicit growing-window total-variation modulus

Let the nonempty finite coarse window `A` fit in a translated coarse
cube of side `a`. For `r>=1`, choose a containing coarse cube `B`
with an added collar of `ceil(r/L)` sites on each face. Its side is

\[
 \ell=a+2\lceil r/L\rceil.
 \tag{QL12}
\]

Every fine target spin then has the required radius-`r` fine cube
inside `V_B`. Apply (QL8)--(QL11) to `T=bar T_n`, and add the
tiling correction (QL3):

\[
 \boxed{\quad
 \|(Q_{L,t,n})_A-(P_{L,t})_A\|_{\rm TV}
 \le\frac{s(A)}{n}
   +\sqrt{\frac{c_*L^2(\ell+1)^3}{2n}}
   +L^3|A|m_+(r).
 \quad}
 \tag{QL13}
\]

This estimate holds for every `L,n`, every `t>0`, and every
translation-invariant CA Gibbs choice. Its right side is independent
of noise variance. In particular, the total-variation convergence is
uniform in `t>0` at these fixed parameters; no almost-every-noise
qualification is needed for (QL13).

For any desired error `d in (0,1)`, a sufficient explicit selection is

\[
 \begin{split}
 &m_+(r)\le\frac{d}{3L^3|A|},\qquad
 \ell=a+2\lceil r/L\rceil,\\
 &n\ge\max\left\{
       \frac{3s(A)}d,
       \frac{9c_*L^2(\ell+1)^3}{2d^2}
                         \right\}.
 \end{split}
 \tag{QL14}
\]

The first step is a finite-volume criterion. Critical uniqueness
guarantees that some finite `r` satisfies it. Its value is defined by
the finite partition sum in (QL10), and any certified upper estimate
for that sum suffices. No efficient evaluation algorithm or numerical
certificate for a particular `r` is supplied here. Once it is met,
the second step is an explicit arithmetic bound on the complete
action range.

This treats the prescribed `beta_c` and its finite-volume
`m_+(r)` as original-model data. It does not assert an independent
algorithm for computing or certifying `beta_c`.

Formula (QL14) can be applied separately to every member of any
prescribed growing sequence `L_j,A_j,d_j`; it is not merely an
unspecified compactness subsequence. The necessary `r_j` and `n_j`
may nevertheless be very large.

## 6. A source budget from the assembled CA force

The all-record Gaussian envelopes in CA are enough to justify
finite exponential moments, but multiplying their normalization
constants over a large target window is needlessly costly. The
complete force gives a simpler directional bound.

For a finite coefficient vector `h` supported in `A`, let
`Z_Q(h)=E_Q exp(h dot Y)`. Write the CA full conditional score as
`S_i=-Y_i/t+b_i(Y)`, where `|b_i|<=K_L/t` by CA9. Integration by
parts against `exp(u h dot Y)` gives, for `0<=u<=1`,

\[
 \frac d{du}\log Z_Q(uh)
 =tu\|h\|_2^2+tE_{Q^{uh}}\sum_i h_i b_i(Y),\qquad
 \left|t\sum_i h_i b_i(Y)\right|\le K_L\|h\|_1.
 \tag{QL15}
\]

The integration is finite-dimensional, with the other variables
conditioned; CA's tails justify the boundary terms and differentiation.
No concentration or mixing inequality is used. Integrating from zero
proves

\[
 \boxed{\quad
 e^{t\|h\|_2^2/2-K_L\|h\|_1}
 \le Z_Q(h)\le
 e^{t\|h\|_2^2/2+K_L\|h\|_1}.
 \quad}
 \tag{QL16}
\]

The same upper bound holds for all laws in the comparison chain:
`P_A`, `(Q_n)_A`, `(bar T_n)_(Y_A)`, and `(R_B^(bar T_n))_(Y_A)`.
For the actual law and the boundary mixture it follows from bounded
latent `X` and the true Gaussian channel. For the tiled lift, at each
fixed origin the output law is a product of `Q_n` cube marginals.
Apply (QL16) to the source restricted to each tile: their `L^1`
norms and squared `L^2` norms add. Averaging the origins preserves
the bound.

Thus the source cost is paid only for the coefficient vector on the
target window. It does not include a separate product-envelope
normalization for every output in the collar or in an action cube.
It still depends on `K_L||h||_1`, and is not an unproved critical
sub-Gaussian estimate for the approximant.

## 7. Weighted Hellinger interpolation with paid constants

Use the variance form of the GT15 corrected source distance:

\[
 \mathfrak H_{t,h}(P,Q)^2
 :=e^{-t\|h\|_2^2/2}
    \int e^{h\cdot y}(\sqrt p-\sqrt q)^2\,dy.
 \tag{QL17}
\]

This is GT's `H_(tau,h)` with `tau=sqrt(t)`. It is the Hellinger
distance between the finite unnormalized positive source measures
`exp(h dot y-t||h||^2/2)P(dy)` and its `Q` counterpart, and satisfies
the triangle inequality for a fixed `t,h`.

Suppose two output laws obey the upper budget in (QL16). For any
`p>1`, put `eta=1-1/p` and

`B_(L,t,p)(h)=K_L||h||_1+(p-1)t||h||_2^2/2`.

Apply Hölder to the finite measure
`g(y)dy=(sqrt(p_1)-sqrt(p_2))^2 dy`, whose mass is the ordinary
Hellinger distance squared and whose density is at most `p_1+p_2`.
The result is

\[
 \boxed{\quad
 \mathfrak H_{t,h}(P_1,P_2)^2
 \le 2^{1/p}e^{B_{L,t,p}(h)}
                   [H^2(P_1,P_2)]^{\eta}.
 \quad}
 \tag{QL18}
\]

Indeed, the remaining moment is bounded by
`Z_(P_1)(p h)+Z_(P_2)(p h)` and then by (QL16). This proof does
not require either law to have a positive Gaussian deconvolution.

A related bound is useful if one starts directly from (QL13).
If `TV(P_1,P_2)<=d`, the same argument with the density difference
instead gives

\[
 V_{t,h}(P_1,P_2)
 :=e^{-t\|h\|_2^2/2}\int e^{h\cdot y}|p_1-p_2|\,dy
 \le2e^{B_{L,t,p}(h)}d^\eta.
 \tag{QL19}
\]

This controls the squared corrected Hellinger distance and the
difference of corrected source masses. When one law is the actual
centered `P`, its corrected mass is at least one, so it also bounds
the total variation of the normalized physical-source law and the
specified CA source surrogate. The next section uses (QL18) with
the conditional relative entropy directly, which avoids a Pinsker
loss before this interpolation.

## 8. A sharper boundary comparison after Gaussian observation

The boundary-mixture law and the actual law both retain the true
Gaussian channel. Their source-distance comparison can therefore
use a common latent coupling, without converting a spin
disagreement bound to total variation first.

For fixed latent vectors `x,x'` and the same variance `t`, completing
the Gaussian square in (QL17) gives the exact component distance

\[
 e^{h\cdot x}+e^{h\cdot x'}
 -2e^{h\cdot(x+x')/2}
             e^{-\|x-x'\|_2^2/(8t)}.
 \tag{QL20}
\]

Couple the two latent vectors using the grand coupling in Section 4.
Both have coordinates bounded by `K_L`. If `Delta X=X-X'`, the
magnetization bound gives, for every target block,

\[
 \begin{split}
 E|\Delta X_z|&\le2K_L m_+(r),\\
 E|\Delta X_z|^2&\le4K_L^2m_+(r),\\
 E\|\Delta X\|_2^2&\le4K_L^2|A|m_+(r),\\
 E|h\cdot\Delta X|^2&\le4K_L^2\|h\|_1^2m_+(r).
 \end{split}
 \tag{QL21}
\]

For the first line, sum the original spin disagreements in the
block and divide by `s_L`; the second uses
`|Delta X_z|<=2K_L`. Weighted Cauchy--Schwarz gives the last line.
No cross-coordinate correlation cancellation is assumed.

The expression in (QL20) is at most

`exp(K_L||h||_1)[ |h dot Delta X|^2/4
                              +||Delta X||_2^2/(4t) ]`.

It is also at most `2 exp(K_L||h||_1)` and vanishes when the target
spin configurations agree. Hellinger contraction after integrating
the common latent coupling, (QL21), and the spin union bound thus
prove both bounds in the following minimum:

\[
 \boxed{\quad
 \mathfrak H_{t,h}((R_B^T)_{Y_A},P_A)^2
 \le e^{K_L\|h\|_1}m_+(r)
     \min\left\{2L^3|A|,
               K_L^2\left(\|h\|_1^2+\frac{|A|}{t}\right)
          \right\}.
 \quad}
 \tag{QL22}
\]

This pays the original fine spin boundary, but the Gaussian option
can replace the factor `L^3` by `K_L^2/t` for small or zero sources.
The first option stays uniform as noise tends to zero. The argument
compares complete finite output densities, including the source
mass change, and not only their linear observables.

## 9. A quantitative bound for the full GT source metric

Let `Q_A=(Q_(L,t,n))_A`, `T_A=(bar T_n)_(Y_A)`, and
`R_A=(R_B^(bar T_n))_(Y_A)`. The three comparisons are

`Q_A -> T_A -> R_A -> P_A`.

The first has ordinary Hellinger distance squared at most
`2s(A)/n`, by (QL3). The second has ordinary Hellinger distance
squared at most `kappa=c_* L^2(ell+1)^3/n`, by (QL8)--(QL9).
Use (QL18) on these two comparisons, (QL22) on the last, and the
triangle inequality. With
`D_(L,t,p)(h)=2^(1/(2p)) exp(B_(L,t,p)(h)/2)`, one obtains

\[
 \boxed{\begin{split}
 \mathfrak H_{t,h}(Q_A,P_A)
 &\le D_{L,t,p}(h)
 \left[\left(\frac{2s(A)}n\right)^{\eta/2}
       +\left(\frac{c_*L^2(\ell+1)^3}{n}\right)^{\eta/2}\right]\\
 &\quad+e^{K_L\|h\|_1/2}\sqrt{m_+(r)}
    \min\left\{\sqrt{2L^3|A|},
          K_L\sqrt{\|h\|_1^2+|A|/t}\right\}.
 \end{split}}
 \tag{QL23}
\]

All parameters refer to the full target window. There is no division
by its volume in this metric. In particular, (QL23) addresses the
source topology singled out by GT, rather than inferring it from
small Fisher or entropy density alone.

At zero source one can skip Hölder entirely. The sharper direct
form is

\[
 H(Q_A,P_A)
 \le\sqrt{\frac{2s(A)}n}
    +\sqrt{\frac{c_*L^2(\ell+1)^3}{n}}
    +\sqrt{m_+(r)
             \min\{2L^3|A|,K_L^2|A|/t\}}.
 \tag{QL24}
\]

## 10. Explicit simultaneous source and force schedules

Fix a positive noise interval `I=[t_-,t_+]`. Let `mathscr H` be a
specified set of finite source vectors supported in `A`, with

`sup_(h in H)||h||_1<=H_1` and `sup_(h in H)||h||_2<=H_2`.

For example, coefficients of finitely many field probes in a
compact real source box give such budgets by summing the norms of
their coarse coefficient vectors. Define

\[
 \begin{split}
 B_p&:=K_LH_1+\tfrac12(p-1)t_+H_2^2,\qquad
 D_p:=2^{1/(2p)}e^{B_p/2},\\
 C_{\partial}&:=\min\{2L^3|A|,
               K_L^2(H_1^2+|A|/t_-)\}.
 \end{split}
 \tag{QL25}
\]

For any target metric error `epsilon in (0,1)`, the following finite
selection is sufficient:

\[
 \boxed{\begin{split}
 &m_+(r)\le
       \frac{\epsilon^2}{9e^{K_LH_1}C_{\partial}},\qquad
       \ell=a+2\lceil r/L\rceil,\\
 &n\ge\max\{2s(A),\ c_*L^2(\ell+1)^3\}
                  \left(\frac{3D_p}{\epsilon}\right)^{2/\eta},
       \qquad\eta=1-1/p,\\
 &\sup_{t\in I}\ \sup_{h\in\mathscr H}
       \mathfrak H_{t,h}((Q_{L,t,n})_A,(P_{L,t})_A)
       \le\epsilon.
 \end{split}}
 \tag{QL26}
\]

Choose integer radii and round `n` upward. Each of the three terms
in (QL23) is then at most `epsilon/3`. This is a bound for every
noise in the chosen interval and every translation-invariant CA
Gibbs choice.

The elementary choice `p=2` has the fully explicit second-line
sufficient condition

\[
 n\ge162\,e^{2K_LH_1+t_+H_2^2}\epsilon^{-4}
          \max\{2s(A),c_*L^2(\ell+1)^3\}.
 \tag{QL27}
\]

One can reduce this cost by optimizing the displayed one-parameter
bound. Put `A_0=2 log(3/epsilon)+K_L H_1` and
`v=t_+H_2^2/2`. If `v>0`, choosing
`p=1+sqrt((A_0+log 2)/v)` makes the multiplicative factor in the
second line of (QL26) equal to

\[
 \exp\{A_0+v+2\sqrt{v(A_0+\log2)}\}.
 \tag{QL28}
\]

This optimization does not alter the boundary criterion. For zero
source the direct estimate (QL24) is simpler and has the usual
inverse-square error cost.

Now allow a prescribed sequence of block sides `L_j`, target
windows `A_j`, finite source sets `mathscr H_j`, and tolerances
`epsilon_j`. Apply (QL25)--(QL26) separately at each index using
one common noise interval. The resulting `r_j,n_j` give the stated
source metric bound even while all of those parameters grow.
There is no requirement that the sequence remain in a single
fixed-window compactness problem.

If one also wants the CA actual-law force errors summable at one
common fixed noise, enlarge the action sizes so that

\[
 \sum_j\frac{L_j}{\sqrt{n_j}}<\infty;
 \quad\text{for example also require}\quad
 n_j\ge L_j^2(j+1)^{2+\zeta},\quad\zeta>0.
 \tag{QL29}
\]

CA15 then gives a full-measure set of single fixed `t in I` with
`sum_j sqrt(J_(L_j,n_j)(t))<infinity`. The source bounds (QL26)
already hold at every `t in I`, so they hold simultaneously at
that one noise. Rounding the selected `n_j` upward to dyadic
integers is allowed; the explicit right sides improve with `n`,
without requiring that the actual approximating laws be ordered
or monotone in `n`.

## 11. Source consequences and scope

Let
`G_P(h)=exp(-t||h||^2/2)E_P exp(h dot Y)` be the corrected source
mass. For the actual zero-field output it is the physical latent
source functional and satisfies `G_P(h)>=1`. The GT mass and
normalization inequalities applied to (QL26) give, uniformly on
the stated source family,

\[
 \begin{split}
 |\sqrt{G_Q(h)}-\sqrt{G_P(h)}|&\le\epsilon,\\
 G_Q(h)&\ge(1-\epsilon)^2,\\
 |\log G_Q(h)-\log G_P(h)|&\le\frac{2\epsilon}{1-\epsilon},\\
 \|\mathcal C_hQ_A-\mathcal C_hP_A\|_{\rm TV}&\le2\epsilon,
 \qquad
 \mathcal C_hQ:= (T_{-th})_\#
          \frac{e^{h\cdot Y}Q}{E_Qe^{h\cdot Y}}.
 \end{split}
 \tag{QL30}
\]

For the actual law, `mathcal C_hP` is the observation of the
original spins tilted by `exp(sum_z h_z X_z)`, with the same
centered Gaussian noise. For a CA approximant it is the positive
source surrogate of GT/CA, without an asserted positive latent
Gaussian deconvolution. If the requested observation set is smaller
than the source support, apply the bounds on their union first and
then marginalize.

GT's exact Gaussian RG contraction can transport these complete
source-distance bounds with its prescribed pullback source set.
The size of that set, its norm budgets, and the full parent window
must be entered into (QL25)--(QL26). No volume normalization or
unpaid source shift is introduced.

The new result supplies a genuine explicit sufficient schedule,
rather than only existence of a convergent subsequence. Its
limitations are also explicit. The boundary radius is determined
through a finite plus-boundary magnetization condition, with no
asserted power law. Even before this cost, the entropy term asks
for an action size large compared with `L^2(ell+1)^3`; source
budgets can increase it exponentially. In particular, the action
range may greatly exceed the target window. This does not give a
scale-efficient local RG step, a uniform interaction norm, or a
small critical core. It does not establish reflection positivity
of the approximants or any new critical exponent.

The substantive advance is the quantitative passage

`CA original-joint free-energy excess -> finite spin-boundary
conditional defect -> original-boundary coupling -> full source
metric on a growing target window`,

with every scale and source cost recorded. The full non-Gaussian
conformal scaling-limit proposition remains open.

## Sources and dependencies

1. Own-unit `work/complete-action-score-localization.md` (CA):
   CA9--CA10 for the complete score and its integrability; CA15
   for the common-noise force criterion; CA22--CA27 and CA31 for
   the exact posterior lift, original-joint free-energy excess,
   product-reference entropy rate, and tiling correction. These
   published results are inputs, not independently rechecked work.
2. Own-unit `work/two-sided-heat-localization.md` (TH): the
   actual-law simultaneous-noise Fisher integral underlying CA15.
3. Own-unit `work/gaussian-source-transport.md` (GT), especially
   GT12--GT19: the corrected source metric, positive source
   surrogate, normalization consequences, and exact contraction.
4. Michael Aizenman, Hugo Duminil-Copin, and Vladas Sidoravicius,
   *Random Currents and Continuity of Ising Model's Spontaneous
   Magnetization*,
   [arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3),
   Theorem 1.2, Corollary 1.5, and Proposition B.1: uniqueness of
   the original critical nearest-neighbor three-dimensional Ising
   state and the equivalence with vanishing plus magnetization.
   Only this qualitative termination input is used for (QL10).

All separator, interpolation, Gaussian-coupling, and scale-selection
estimates required for the new modulus are derived above. No
numerical experiment or unchanged proof was retested for this note.
