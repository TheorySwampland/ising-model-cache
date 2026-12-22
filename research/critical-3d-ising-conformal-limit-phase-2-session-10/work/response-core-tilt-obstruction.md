# A microscopic strong mode in the actual cubic shell tilt class

Date: 2026-10-29 (UTC). Fifth exploration batch, from frozen main
`c2dee357a8aec69ab20467a588e44bd14622b964`. The root guide and the
complete unit `ENTRY.md` were reread. Other units are read-only.
This note gives a constructive scope obstruction, not an independent
audit or a claim about priority.

**Sixth-batch continuation.**
[original-core-mode-selection.md](original-core-mode-selection.md)
returns to the unchanged physical core law. It gives a rank-sensitive
information bound and an encoder-to-spectrum criterion, with a
four-replica covariance-residual certificate under one common
exterior record. The actual covariance norm and orientation-code
costs are explicit. These results do not extend the original-law
bounds to the arbitrary core tilts constructed below, or prove the
missing strong weighted regularity above a half derivative.

## 1. What is established, and what remains a physical-law question

The shell theorem SH7--SH18 holds after arbitrary nonlinear
reweighting of the core and exterior, because it uses the unchanged
conditional Gibbs kernel on the outer vertex shell. Can the weighted
strong-mode bound be proved on this same class, after adding a
scale-independent scalar covariance bound? The answer is **no**.

For every sufficiently large dyadic cube this note constructs a
full-spin law `nu_n` with the following properties:

* Its exterior marginal is exactly the original critical Ising
  exterior marginal. It changes no cubic bonds, and its conditional
  shell kernel given the core and exterior is the original one.
* Its normalized conditional boundary covariance is bounded by
  `C_* I`, for one constant independent of the cube side and record.
* A deterministic microscopic source, orthogonal to the prescribed
  fixed-degree polynomial frame at a fixed microscopic tile size,
  has conditional variance bounded below by a positive constant
  under **every** exterior record.
* Consequently its SP source-weighted covariance moment grows at
  least as `n^(2s)`, and the maximum source norm of its strong spectral
  subspace grows at least as `n^s`. The same statements hold for the
  true local nonlinear core predictors of radius `O(log n)`.
* The full relative entropy is `Theta(n)`. The conditional relative
  entropy at every exterior record is also `Theta(n)`. Separately,
  the original neutral-source Laplace bound proves that a persistent
  response in this fixed microscopic direction necessarily costs
  order `n` in full-law entropy.

The construction is inside the **actual cubic shell class**, unlike
the noncubic latent-star example SP37--SP42. It is outside the original
critical Gibbs law on the whole cube: its core law is deliberately
changed. Thus it does not disprove SP34 for the physical law. It shows
why an estimate of the true core marginal cannot be replaced by local
predictor formulas, unchanged shell DLR equations, the correct exterior
marginal, and a scalar spectral bound alone.

In fact, the same fixed microscopic source has an exponentially small
probability of strong conditional response under the **original** law;
see CT26b below. The distinction between the original law and the
allowed nonlinear core laws is quantitative, not just terminological.

## 2. Geometry, normalization and the two inherited inputs

Use SH1 and SH5:

\[
 I_n=\{1,\ldots,n\}^3,\qquad
 J_n=\{2,\ldots,n-1\}^3,\qquad
 \Gamma_n=I_n\setminus J_n,
 \qquad n=2^N.
 \tag{CT1}
\]

Write `mu` for the adopted original zero-field critical state, `G`
for the complete exterior-spin record, `eta` for its actual marginal,
and `K_G` for the ordinary finite critical pair kernel in `I_n`.
There are `6n^2` face coordinates, with repeated edge/corner spin
indices as in SH5:

\[
 B_u=\beta_c\sigma_{x(u)},\qquad Z=n^{-1/2}B,
 \qquad C_G=\operatorname{Cov}_{K_G}(Z).
 \tag{CT2}
\]

The original-kernel input BM37--BM38, inherited from RI28, is

\[
 0\preceq C_G\preceq C_0I
 \tag{CT3}
\]

uniformly in the ordinary real exterior/background fields. This is
a Schur operator bound, not a Loewner comparison with the zero-field
matrix. It is used only for `K_G`, before the new core reweighting.

The separate shell input SH4--SH7 is

\[
 \operatorname{Cov}(Z\mid\sigma_{J_n},G)
 \preceq \frac{\kappa_{\rm sh}}n I,
 \qquad \kappa_{\rm sh}=15\beta_c^2<1.
 \tag{CT4}
\]

It uses the shell's maximum hidden degree four and the unchanged
certified bound `tanh beta_c<1/4`; see FL10 and SH2. It holds for
every core and exterior configuration. No new numerical critical
temperature estimate or unchanged certificate is needed here.

There are no additional fields in the construction. Every single-site
conditional local field therefore has absolute value at most
`6 beta_c`. Set

\[
 p_*=(1+e^{12\beta_c})^{-1},\qquad
 v=\operatorname{sech}^2(6\beta_c)>0.
 \tag{CT5}
\]

Both constants are independent of `n` and `G`.

## 3. Two genuine core-boundary pin events

Let `T_n` be the inner boundary of the core, namely its vertices
adjacent to the outer shell. For `n>=4`,

\[
 T_n=J_n\setminus\{3,\ldots,n-2\}^3,
 \qquad b_n:=|T_n|=(n-2)^3-(n-4)^3\le6n^2.
 \tag{CT6}
\]

Only these `O(n^2)` spins will be pinned. Conditional on all of
`T_n`, the shell is independent of the deeper core, given `G`.
Its law is precisely the original shell pair kernel with the fields
from these pins and the exterior. In particular CT4 applies to the
boundary covariance of a pin-conditioned law even though the deeper
core spins are still integrated.

### A simple microscopic pattern, and the fixed-degree extension

For piecewise-constant source spaces, use alternating signs along
one coordinate on aligned `2 by 2` face tiles. This is already an
actual lattice high-frequency example. To cover exactly the fixed
polynomial degree `p` in BM13/SP8, use the following finite extension.

Fix `p>=0`, independently of `n`, and put

\[
 L=2^{p+1},\qquad
 \epsilon_r=(-1)^{\text{number of ones in the binary expansion of }r},
 \quad 0\le r<L.
 \tag{CT7}
\]

The elementary identity

\[
 \sum_{r=0}^{L-1}\epsilon_r z^r
       =\prod_{a=0}^{p}(1-z^{2^a})
 \quad\Longrightarrow\quad
 \sum_{r=0}^{L-1}\epsilon_r r^k=0\quad(0\le k\le p)
 \tag{CT8}
\]

follows because the product has a zero of order `p+1` at `z=1`.
Derivatives first give the falling-factorial moments, which span
ordinary powers of those degrees. Thus no unproved source-regularity
statement is used to construct the pattern.

Assume `n>=4L`. On the outer face `x=1`, retain the union of aligned
full `L by L` tiles

\[
 A=\{(1,y,z):L+1\le y,z\le n-L\},\qquad
 M=|A|=(n-2L)^2\ge n^2/4.
 \tag{CT9}
\]

On every selected tile put the signs `epsilon_r` along its `y`
coordinate, constant along its `z` coordinate. Denote the resulting
sign by `epsilon_u`. The corresponding inner-core vertices are
`A'={(2,y,z):(1,y,z) in A}`. They lie away from core edges, so each
has exactly one neighbor in the shell, namely its selected face
vertex.

Choose two assignments `chi^+` and `chi^-` of **all** `T_n`:
they equal `+1` on `T_n\A'`, and equal respectively `epsilon_u`
and `-epsilon_u` on `A'`. Let

\[
 E_\pm=\{\sigma_{T_n}=\chi^\pm\},\qquad
 K_G^\pm=K_G(\,\cdot\mid E_\pm),\qquad
 z_\pm(G)=K_G^\pm Z.
 \tag{CT10}
\]

These are positive-probability pin events in the actual finite cubic
kernel. Their shell fields differ **only** on `A`, by
`h^+-h^-=2 beta_c epsilon`. This exact locality is why the rest of
the core boundary was fixed identically in the two events.

Define the deterministic unit face-coordinate source

\[
 q_u=\begin{cases}\epsilon_u/\sqrt M,&u\in A,\\0,&u\notin A.
       \end{cases}
 \qquad \|q\|_2=1.
 \tag{CT11}
\]

Let `J_*=N-log_2 L`. On every selected tile the sum of `q` times
any polynomial of total degree at most `p` is zero: sum first in
the `y` coordinate and use CT8. It is zero on all other tiles.
Consequently the actual evaluation-space convention at small tiles
causes no rank assumption:

\[
 q\in\ker P_{J_*},\qquad
 W_s^2\succeq(n/L)^{2s}Q_{J_*},\qquad Q_{J_*}=I-P_{J_*}.
 \tag{CT12}
\]

Here `P_j,W_s` are exactly BM13 and SP8--SP9. The tile size depends
only on the fixed degree. No number of pattern types grows with `n`.

## 4. Uniform mean separation in the true shell kernel

The induced shell graph is bipartite. In any of the shell fields
on the line segment between `h^-` and `h^+`, condition on the spins
of one parity. Spins of the other parity are then independent, and
each has conditional variance at least `v`. Every field on this
segment is generated by original exterior pins and inner pins in
`[-1,1]`, so the total local field bound in CT5 applies.

For any real vector `a` on distinct shell vertices, total variance
therefore gives both inequalities

\[
 \operatorname{Var}(a\cdot\sigma)\ge v\sum_{x\ {m even}}a_x^2,
 \qquad
 \operatorname{Var}(a\cdot\sigma)\ge v\sum_{x\ {m odd}}a_x^2.
\]

Adding them proves the uniform signed matrix lower bound

\[
 \operatorname{Cov}_{\Gamma_n,h}(\sigma)\succeq(v/2)I.
 \tag{CT13}
\]

This is a finite-energy and bipartiteness argument. It does not
assert any signed zero-field domination. Integrate the derivative
of the shell mean along `h^-+t(h^+-h^-)`. If `m_+-m_-` denotes
the vector of its mean differences, CT13 gives

\[
 \epsilon^{\mathsf T}(m_+-m_-)
 =2\beta_c\int_0^1
      \epsilon^{\mathsf T}\operatorname{Cov}_{\Gamma_n,h_t}
                 (\sigma)\epsilon\,dt
 \ge\beta_c vM.
 \tag{CT14}
\]

The selected coordinates are face-interior vertices and have no
duplication. In the normalization CT2 this becomes

\[
 \boxed{\quad
 q^{\mathsf T}(z_+(G)-z_-(G))
       \ge\beta_c^2v\sqrt{M/n}.
 \quad}
 \tag{CT15}
\]

Every exterior record is covered. In particular no spin-flip symmetry
of an individual exterior record, or smallness of its fields, was
assumed.

## 5. The rare core mixture and its complete covariance bounds

Fix `k>0`, independently of `n`, and take sufficiently large dyadic
`n` that `n>=max(4L,2k)`. Put `a_n=k/n` and define

\[
 \nu_G=(1-a_n)K_G+\frac{a_n}{2}K_G^+
                           +\frac{a_n}{2}K_G^-,
 \qquad \nu(dG,d\sigma)=\eta(dG)\nu_G(d\sigma).
 \tag{CT16}
\]

This is a fully specified full-spin tilt of the original law:

\[
 \frac{d\nu}{d\mu}
   =(1-a_n)+\frac{a_n}{2}
       \left\{\frac{\mathbf1_{E_+}}{K_G(E_+)}
                    +\frac{\mathbf1_{E_-}}{K_G(E_-)}\right\}.
 \tag{CT17}
\]

The conditional expectation of this density given `G` is exactly
one. Thus its exterior marginal is precisely `eta`. The density is
measurable with respect to the core and exterior and is positive;
the shell conditional law given them is unchanged. The denominators
in CT17 are retained, not canceled or replaced by unconditional
probabilities. By nearest-neighbor DLR they depend only on the
cube-adjacent exterior record.

Write `C_G^nu=Cov_(nu_G)(Z)`. Resolve variance first according to
whether the rare branch was chosen and then according to its two
equally likely pins. The covariance of the branch means gives

\[
 C_G^\nu\succeq\frac{a_n}{4}
       (z_+-z_-)(z_+-z_-)^{\mathsf T},\qquad
 q^{\mathsf T}C_G^\nu q\ge
       \frac{k\beta_c^4v^2M}{4n^2}
       \ge\tau_k:=\frac{k\beta_c^4v^2}{16}>0.
 \tag{CT18}
\]

For the upper bound, `||Z||^2=6 beta_c^2 n` deterministically.
All three component mean vectors therefore have norm at most
`U_n=beta_c sqrt(6n)`. The covariance of the three means is bounded
by their mean squared displacement from the baseline mean, at most
`4a_n U_n^2 I=24 beta_c^2 k I`. CT3 and CT4 bound the covariances
inside the three components. Thus

\[
 \boxed{\quad
 0\preceq C_G^\nu\preceq
    \left(C_0+24\beta_c^2k+\frac1n\right)I
    \preceq C_*I,
 \qquad C_*:=C_0+24\beta_c^2k+1.
 \quad}
 \tag{CT19}
\]

This scalar bound was proved for the new law. It was not imported
from BM37, whose ordinary-pair scope need not survive CT17.

### Weighted moments and the actual strong spectral subspace

For every integer `r>=1` and `s>1/2`, CT12 and spectral Jensen give

\[
 \boxed{\quad
 \Phi_{r,s}^\nu(G)
   :=\operatorname{tr}\{W_s^2(C_G^\nu)^r\}
   \ge(n/L)^{2s}q^{\mathsf T}(C_G^\nu)^r q
   \ge(n/L)^{2s}\tau_k^r.
 \quad}
 \tag{CT20}
\]

Indeed `Q_(J_*)>=q q^T` and `x -> x^r` is convex on the positive
spectrum. In particular both the averaged moment and every positive
moment of it diverge at the corresponding rate under the unchanged
exterior marginal. There is no all-size SP34 bound for this class.

Put `E_G=1_[tau_k/2,infinity)(C_G^nu)`. From CT18--CT19,

\[
 \tau_k\le q^{\mathsf T}C_G^\nu q
       \le\tau_k/2+C_*\|E_Gq\|_2^2.
\]

Since `q in ran Q_(J_*)`, this yields

\[
 \boxed{\quad
 \|W_sE_G\|_{\rm op}
    \ge(n/L)^s\|Q_{J_*}E_G\|_{\rm op}
    \ge(n/L)^s\sqrt{\tau_k/(2C_*)}.
 \quad}
 \tag{CT21}
\]

The claim concerns the maximum source norm over unit vectors in the
strong spectral subspace. It does not choose a unique eigenvector
inside a possibly repeated eigenvalue. Together with SP9's universal
upper bound `||W_s||<=sqrt(2)n^s`, its growth order is exact.

## 6. The true local nonlinear predictors have the same obstruction

Let `rho_G^nu` be the core marginal of CT16. The shell predictor
`M_G(chi)=E[Z|chi,G]` is the original function from SH5; only its
distribution has changed. SH7 and SH15 hold on this full tilt class:

\[
 \begin{split}
 &0\preceq C_G^\nu-\operatorname{Cov}_{\rho_G^\nu}(M_G)
                                    \preceq I/n,\\
 &\|C_G^\nu-\operatorname{Cov}_{\rho_G^\nu}
                          (M_G^{(R_n)})\|\le4/n,\\
 &R_n=1+\left\lceil\frac{\log(4n^2)}{\log(4/3)}\right\rceil.
 \end{split}
 \tag{CT22}
\]

Each coordinate of `M_G^(R_n)`
is the explicit finite free-shell patch predictor, with its original
local fields and at most `6(2R_n+1)^2` shell sites. It reads only
adjacent core/exterior spins. Its physical range tends to zero.

Write `C_(G,loc)^nu=Cov_(rho_G^nu)(M_G^(R_n))`. For
`n>=max(8/tau_k,4)`, CT18--CT22 imply

\[
 \begin{split}
 &q^{\mathsf T}C_{G,\mathrm{loc}}^\nu q\ge\tau_k/2,
       \qquad 0\preceq C_{G,\mathrm{loc}}^\nu\preceq(C_*+1)I,\\
 &\operatorname{tr}\{W_s^2(C_{G,\mathrm{loc}}^\nu)^r\}
              \ge(n/L)^{2s}(\tau_k/2)^r,\\
 &\left\|W_s\mathbf1_{[\tau_k/4,\infty)}
                         (C_{G,\mathrm{loc}}^\nu)\right\|_{\rm op}
              \ge(n/L)^s\sqrt{\tau_k/[4(C_*+1)]}.
 \end{split}
 \tag{CT23}
\]

The last two proofs are exactly the elementary inequalities in
CT20--CT21 with the new constants. Thus the problem is not a residual
from truncating the shell calculation or an error growing with the
number of coordinates. The finite local predictors themselves have
the rough strong covariance under the stated altered core laws.
Their coordinate locality does not provide source regularity of
their joint distribution.

## 7. The information cost, with conditional and full-law scopes separated

### 7.1 Uniform conditional entropy bounds from finite energy

Under `K_G`, each original cubic spin has conditional probability in
`[p_*,1-p_*]` for either value, conditional on all other spins.
The same interval holds after conditioning on only a subset of
those spins, by the tower property. Sequentially exposing the
`b_n` pins therefore gives, for every `G`,

\[
 p_*^{b_n}\le K_G(E_\pm)\le(1-p_*)^{b_n}.
 \tag{CT24}
\]

Convexity of relative entropy proves
`D(nu_G||K_G)<=a_n b_n log(1/p_*)`. There is also a direct lower
bound. Put `rho_G=(K_G^++K_G^-)/2`; the two pin events are disjoint,
so

\[
 D(\rho_G\Vert K_G)
    =\tfrac12\log\frac1{K_G(E_+)}
       +\tfrac12\log\frac1{K_G(E_-)}-\log2.
\]

For the binary mixture `(1-a_n)K_G+a_n rho_G`, the exact joint-law
chain rule is
`a_n D(rho_G||K_G)=D(nu_G||K_G)+I(branch;spins)`.
The last term is at most the binary entropy `h_2(a_n)`. Consequently

\[
 \boxed{\quad
 \frac{k}{n}\left[b_n\log\frac1{1-p_*}-\log2\right]
          -h_2(k/n)
 \le D(\nu_G\Vert K_G)
 \le\frac{k b_n}{n}\log\frac1{p_*}
 \le6kn\log\frac1{p_*}.
 \quad}
 \tag{CT25}
\]

For `n>=8`, `b_n=6n^2-36n+56>=2n^2`; also
`h_2(k/n)<= (k/n)log(en/k)`. The lower side of CT25 is therefore
`2kn log(1/(1-p_*))-(k/n)log(2en/k)`, which is positive of order
`n` for all sufficiently large `n`. These are uniform **conditional**
entropy statements. No conditional Gaussian-domination theorem has
been used.

The actual exterior marginal is unchanged, so the full-law chain
rule is exactly

\[
 D(\nu\Vert\mu)=\int D(\nu_G\Vert K_G)\,\eta(dG)=\Theta(n).
\]

The small entropy of the auxiliary mixture label does not contradict
this: the rare branch has probability `k/n` but forces a pin event
with probability exponentially small in `n^2`. A small finite label
alphabet is not a bound on its relative-entropy cost against the
original core law.

### 7.2 The original neutral-source input gives a response-dependent cost

There is a separate, more general reason why this persistent fixed
microscopic response must pay order `n`. For `Y=q dot B`, the source
has zero sum on every selected `L by L` tile. **BM10**, from the
original-state flow bound **BM5/CF13**, gives

\[
 E_\mu e^{tY}\le e^{t^2d_L^2/2},\qquad
 d_L^2=c_\beta L,\qquad c_\beta=5\beta_c/4.
\]

This proxy is independent of `n`. Equivalently the proxy for
`q dot Z` is `c_beta L/n`. The all-record scalar bound CT3 alone
would give only an order-one proxy for `q dot Z` and would not imply
the following order-`n` information cost.

Gaussian integration and entropy variation, as in BM19 and
ES16--ES17, give

\[
 E_\mu e^{Y^2/(4d_L^2)}\le\sqrt2,
 \qquad
 E_\nu Y^2\le4d_L^2\left[D(\nu\Vert\mu)+\frac{\log2}{2}\right].
\]

But CT18 implies
`E_nu Y^2>=E_nu Var_nu(Y|G)>=n tau_k`. Hence

\[
 \boxed{\quad
 D(\nu\Vert\mu)\ge
        \frac{n\tau_k}{4c_\beta L}-\frac{\log2}{2}.
 \quad}
 \tag{CT26a}
\]

This argument is about full-law entropy and uses the **original**
unconditioned Laplace estimate. It is not a conditional-MGF claim
for `K_G`, and it does not assert CT26a for each individual
`D(nu_G||K_G)`. Those conditional lower bounds were instead obtained
by the explicit pin-event calculation CT25.

For comparison, conditional Jensen under the original law gives
the explicit fixed-probe record estimate

\[
 \boxed{\quad
 \eta\{G:q^{\mathsf T}C_Gq\ge t\}
 \le\sqrt2\exp\{-nt/(4c_\beta L)\},\qquad t>0.
 \quad}
 \tag{CT26b}
\]

Indeed `n q^T C_G q=Var_mu(Y|G)<=E_mu[Y^2|G]`. The new law keeps
this very same `eta` but changes the conditional core/interior law,
so CT18 and CT26b refer to different covariance matrices.

The earlier selector-information inequality ES24b gives the larger
scope: for a unit microscopic source `Q` chosen from `G`,

\[
 E_\nu[Q^{\mathsf T}C_G^\nu Q]
 \le\frac{4c_\beta L}{n}
       \left[D(\nu\Vert\mu)+I(Q;G)+\frac{\log2}{2}\right]
 \tag{CT27}
\]

when its source is tile-neutral at side `L` and the stated information
is finite. Our `q` is deterministic, so its information cost is zero;
the order-`n` budget is entirely in the changed full law. This attains
the **order of scale** needed by CT27 for a fixed microscopic probe.
It is not an optimal-constant claim. Conversely, `D+I=o(n/L)` forces
the displayed averaged response to vanish. This still does not give
a weighted spectral moment for the complete unrestricted source space.

## 8. Consequences for the next finite certificate

A finite relaxation which retains only the original shell conditional
equations, the correct physical exterior marginal, and a bound of
the form CT19 necessarily permits the construction. Such a relaxation
cannot prove a uniform SP34 weighted moment on that enlarged class.
The local predictor replacement SH15 is valid on this class, but its
small error is not a contraction and cannot remove the obstruction.

The all-interior mixed-DLR construction in SP16--SP20 keeps the
original conditional **core** law as well; CT17 generally violates
those core DLR equations and is therefore excluded. There is no
contradiction with that finite certificate target. A useful reduction
must either keep enough of these original core identities, or add a
quantitative law/information restriction that excludes CT17. The
correct exterior distribution by itself is insufficient.

Spin-flip symmetry alone does not repair this example. If desired,
replace the two rare pins by the four pins `chi^+,chi^-,-chi^+,-chi^-`
with weights `a_n/4` each. The set of pins is closed under reversal,
so with the original symmetric exterior marginal the full law is
spin-flip symmetric. Each pair has CT15's same absolute separation;
their two contributions preserve CT18--CT23. CT25 changes only
`log 2` to `log 4` in its lower bound. The entropy scale and all
conclusions are unchanged. This additional symmetry still does not
make the altered law the original critical Gibbs state.

The remaining physical question is whether the **unchanged** core
marginal supplies a weighted spectral moment or a useful
information-controlled selection bound. CT26b controls every one
of the present fixed probes under that law, but the original target
permits record-selected strong directions in a growing source space.
No union over that whole space, all-size predictor regularity, or
non-Gaussian scaling conclusion is supplied by this note.

## 9. Source scope and concurrent work

The mathematical inputs adopted here are specific:

* [response-spectral-shell.md](response-spectral-shell.md),
  SH1--SH7, SH10--SH15 and SH18: actual cube shell geometry,
  arbitrary core/exterior reweighting scope, exact predictor,
  finite-patch and strong-projector transfer. CT23 identifies a
  limitation of that unchanged broad scope; it does not revise its
  proved error estimates.
* [response-spectral-certificates.md](response-spectral-certificates.md),
  SP8--SP12 and SP34: the exact source weight and actual-law moment
  target. The earlier SP37--SP42 example was a noncubic latent
  family. CT10--CT17 instead use the original cubic kernel and its
  actual pin events, while explicitly changing the core law.
* Session 2,
  [balaban-boundary-mode.md](https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-boundary-mode.md),
  blob `6b97d4ab3af8edade378ac925538d4fcf13a4053`, BM5/BM10,
  BM13--BM19 and BM37--BM38: original neutral-flow Laplace bound,
  deterministic polynomial frame, exponential-square estimate and
  original ordinary-pair scalar bound. These are distinct scopes.
  BM5 identifies its Gaussian-domination source as CF13 of
  `conditional-fluctuation.md`.
* [entropy-controlled-boundary-stencils.md](entropy-controlled-boundary-stencils.md),
  ES16--ES20 and ES24a--ES24c: full-law entropy transfer and record
  selector information. CT26a--CT27 apply these inherited estimates,
  rather than claiming a new entropy-transfer theorem.
  The distinction in
  [response-code-hessian.md](response-code-hessian.md) between an
  original zero-source response table and the Hessian of a changed
  interior law also applies: CT17 preserves the exterior marginal,
  not the conditional Hessian. No previously constructed response
  code is asserted to decode the new matrix without a new scope
  justification.
* Session 1, `interface-boundary-02.md`, FL10--FL16: the unchanged
  certified critical coupling and arbitrary-field covariance input
  already adopted in SH2--SH4. No old certificate was rerun.

The fifth-batch source check read the relevant projection and scope
sections of two concurrent notes at the stated frozen main:

* Session 7,
  [observable-projection-energy.md](https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/observable-projection-energy.md),
  blob `24f36ca3dd163208c0e62f71b49653acf4e43ecc`, OP35--OP46
  and OP49--OP57. It gives a finite conditional-block/halo scalar
  projection test and a Poisson-energy Gram test under its actual
  quartic sign marginal, with explicit growing-block errors. It does
  not assert a vanishing nonlinear projection defect. OP48 and
  OP53--OP56 already explain why local block or generator nullity
  cannot erase the surviving spin mode. Those criteria are not
  transferred to an altered Ising core law here. The present
  contribution is a fixed-cubic-kernel counterexample to uniform
  **source regularity across the SH core tilt class**, including its
  exact entropy scale and full covariance control.
* Session 1,
  [retained-response-17.md](https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-17.md),
  blob `c7b491588e5f2406ada1c680a68c3504d8388031`, NR29--NR31
  and Section 8. Its paid articulation-class example allows a
  collective growing covariance mode, but its star degree grows
  and its couplings vary. That note explicitly excludes an inference
  to fixed critical cubic observations. It supplies no hidden
  predictor-law premise used in the construction above.

All new inequalities in this note have the finite analytic
derivations displayed above. No new numerical scan or separate
checker is needed for them. The complete original non-Gaussian
conformal scaling-limit question remains open.

### Publication-time scope update

A bounded source synchronization at main
`2b4400ed76ca5dc281ce0b6d05c7d4be92691549` read the new session-8
and session-5 status summaries and directly relevant scope sections.
Session 8's
[changing-law-odd-projection.md](https://github.com/TheorySwampland/ising-model-cache/blob/2b4400ed76ca5dc281ce0b6d05c7d4be92691549/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/changing-law-odd-projection.md),
CP2--CP10, transports original-law odd projection under an all-record
small conditional half-log-odds defect and its magnetic-response
window. Its observable family is precompact in summed oscillations;
the supremum is outside the moment norm, and an expected supremum
requires additional entropy control. These are substantial paid
law-change results, but their defect hypothesis is not supplied by
CT17, and they are not a source-weighted strong-projector estimate
for the growing exterior-conditioned boundary covariance. Its
[block-contact-source-flow.md](https://github.com/TheorySwampland/ising-model-cache/blob/2b4400ed76ca5dc281ce0b6d05c7d4be92691549/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/block-contact-source-flow.md),
BC21 and Section 8, upgrades OP's finite predictor certificate to
whole nonlinear sources while retaining the unproved convergence
of its predictor defect. The same status distinguishes the resolvent
pair reference of SO from the original NN law, and EC's selected-free
even-law comparison from arbitrary core reweightings; EC retains
thermal and phase costs.

Session 5's
[analytic-emission-compression.md](https://github.com/TheorySwampland/ising-model-cache/blob/2b4400ed76ca5dc281ce0b6d05c7d4be92691549/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/analytic-emission-compression.md),
AE30--AE31 and Section 9, controls complete specified scalar Gaussian
source kernels with polylogarithmic expected record information,
preserving the correlated prior and its natural-source reweighting.
It explicitly leaves that prior's interaction and response
uncontrolled. Its
[quantitative-action-localization.md](https://github.com/TheorySwampland/ising-model-cache/blob/2b4400ed76ca5dc281ce0b6d05c7d4be92691549/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/quantitative-action-localization.md),
QL30 and Section 11, supplies a quantitative growing-window source
comparison, rather than just compactness, with paid finite-boundary,
magnetization and source costs. The required action range may greatly
exceed the target, and no uniform critical-core norm or source-weighted
conditional strong-mode bound is claimed. None of these updates
changes CT's construction or closes its stated original-law gap.
This paragraph records scope and attribution only; no previous
proof or certificate was retested.
