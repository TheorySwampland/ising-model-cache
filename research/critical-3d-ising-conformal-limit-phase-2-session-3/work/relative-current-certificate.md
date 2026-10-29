# A finite native-current certificate retaining the full deficit relatively

Second exploration batch, continuing `c8e02bdec28fc3c0a28e93a297e6a25a897f552f`;
remote baseline `56d8b6748f6528c962bb6f63b45124b61c485f04`.
Author derivation, without an independent review or a literature-priority claim.
The model, state, source, and order of limits are those of this unit's
[entry](../ENTRY.md) and [problem](../input/problem.md).

## 1. Outcome and its exact limitation

There is an explicit, finite experiment using two **original** sourced parity
graphs in a free box, together with their exact independent even-edge
completion, whose connection probability is asymptotic to half the original
infinite-volume Binder deficit. This holds along **all** sufficiently large
real source scales, even if that deficit tends to zero.

A universal choice is:

* source-pair sampling uses the original compact profile at scale `R`;
* the free box has radius `ceil(R^3)`;
* the four marked sources are separated by more than `floor(R^(1/3))`;
* every retained pure completion cluster has at most
  `ceil(2200 log(R+2))` vertices;
* **all** edges of both parity graphs, including their unmarked components,
  remain present.

The absolute error is `O_f(R^(-2))`. A new critical-magnetization estimate in
[pin-evolution.md](pin-evolution.md) makes this error `o(B_R)`, rather than
merely a decaying error that might dominate the interaction being retained.
The more economical model-dependent choices in Section 6 have absolute error
`O_f(chi_R/R^3)` and relative error controlled by a vanishing homogeneous
critical magnetization.

This is an approximation theorem for the actual interaction. It supplies no
positive limiting connection probability. The retained source separation is
mesoscopic, with physical distance tending to zero. Section 7 separately
states the comparison for any fixed macroscopic separation, without claiming
that the corresponding probability is positive.

## 2. Fixed objects and the strengthened lower bound

Let `mu` be the prescribed critical infinite-volume free state. Fix a nonzero
nonnegative `f` in `C_c^infinity(R^3)` and put

\[
 f_R(x)=f(x/R),\quad Y_R=\sum_x f_R(x)\sigma_x,\quad
 V_R=\mu(Y_R^2),\quad w_R(x)=f_R(x)/\sqrt{V_R},
 \quad X_R=\sum_xw_R(x)\sigma_x,
 \quad B_R=-\kappa_4(X_R).
 \tag{RC1}
\]

Here `Var X_R=1`. Define

\[
 \chi_R=\sum_{\|z\|_\infty\le R}G(0,z),\quad
 s_R=\frac{\chi_R}{R^3},\quad
 W_R=\sum_xw_R(x),\quad
 h_R=W_R\|w_R\|_\infty.
 \tag{RC2}
\]

The first-batch block comparison and the standard critical two-point bounds
give, with constants depending on `f`,

\[
 V_R\asymp_f R^3\chi_R,\qquad
 W_R^2\asymp_f s_R^{-1},\qquad
 h_R\asymp_f\chi_R^{-1},\qquad
 cR\le\chi_R\le CR^2.
 \tag{RC3}
\]

These are [SS12–SS13](source-separation.md) and
[PB22–PB28](pin-budget.md), with the public Simon lower and infrared upper
bounds cited there. No critical power-law exponent is assumed.

Write `m_c(h)` for the homogeneous plus-state magnetization at `beta_c` and
positive field `h`. Critical continuity gives `m_c(h) -> 0` as `h downarrow 0`.
Set

\[
 \rho_R=m_c(h_R)^2\longrightarrow0.
 \tag{RC4}
\]

The magnetization argument in [pin-evolution.md](pin-evolution.md) yields

\[
 \boxed{\quad B_R\ge\frac{3}{8W_R^2\rho_R}
                 \ge c_f\frac{s_R}{\rho_R}.\quad}
 \tag{RC5}
\]

For completeness, its short scalar step is as follows. For
`F_R(t)=log mu exp(tX_R)`, the Lee–Yang product gives, for every `t>=0`,

\[
 F_R(t)\ge\frac{t^2}{2}-\frac{B_Rt^4}{24}.
 \tag{RC6}
\]

For large `R`, let `T_R=4m_c(h_R)W_R<=W_R`. The inhomogeneous field
`T_R w_R(x)` is bounded by the homogeneous field `h_R`. Ferromagnetic
comparison, followed by convexity, therefore gives

\[
 F_R'(T_R)\le W_Rm_c(h_R)=T_R/4,\qquad
 F_R(T_R)\le T_RF_R'(T_R)\le T_R^2/4.
 \tag{RC7}
\]

Combining RC6 and RC7 proves `B_R>=6/T_R^2`, which is RC5. The comparison
is first made in finite free volumes at each fixed `R`, and then exhausted;
the homogeneous plus state is only an upper comparison state. The observable
and the Binder quantity remain in the prescribed free state. Full analytic
and source provenance for RC6 is in the companion pin note.

In particular,

\[
 \frac{s_R}{B_R}\le C_f\rho_R\longrightarrow0,
 \qquad R^2B_R\longrightarrow\infty.
 \tag{RC8}
\]

This improves a lower bound that vanishes; it is not a positive Binder floor.
It also explains why the three errors below can be paid at their former
endpoint scales.

## 3. The finite experiment, with its exact source law

Let `D=Lambda_L=[-L,L]^3 cap Z^3` be a free box containing the source support.
Put

\[
 V_{R,D}=\langle Y_R^2\rangle_D,\qquad
 u=\tanh\beta_c,\qquad
 \mathcal Z_D^A=\sum_{\substack{\zeta\subset E(D)\\\partial\zeta=A}}
                    u^{|\zeta|}.
 \tag{RC9}
\]

Draw a pair of marked vertices and a parity graph jointly by

\[
 \mathsf P_{R,D}(a,b,\zeta)
 =\frac{f_R(a)f_R(b)u^{|\zeta|}
        \mathbf1_{\{\partial\zeta=\{a\}\triangle\{b\}\}}}
        {V_{R,D}\mathcal Z_D^\varnothing}.
 \tag{RC10}
\]

This is a probability distribution: summing over `zeta` gives exactly

\[
 \nu_{R,D}(a,b)=\frac{f_R(a)f_R(b)G_D(a,b)}{V_{R,D}}.
 \tag{RC11}
\]

The conditional law of `zeta` is the parity of the original current with
the stated source set. The two occurrences `a,b` are recorded even when
they coincide; only their boundary set uses symmetric difference.

Draw two independent copies `(a,b,zeta_1)` and `(c,d,zeta_2)`. Independently
sample Bernoulli edges `mathcal B` on `E(D)` with

\[
 p=u^2=\tanh^2\beta_c.
 \tag{RC12}
\]

The union `zeta_1 cup zeta_2 cup mathcal B` has exactly the support law of
the two original currents. This is the parity-conditioned completion from
[NG1–NG5](native-geometry.md); it introduces no additional vacuum current.

For an integer `k>=1`, keep only those Bernoulli edges whose entire
`mathcal B` component in `D` has at most `k` vertices. Denote this retained
edge set by `mathcal B^[k]` and let

\[
 \Omega_D^{[k]}=\zeta_1\cup\zeta_2\cup\mathcal B^{[k]}.
 \tag{RC13}
\]

Every parity edge remains, including all unmarked components. The retained
completion is independent of the parity graphs, but its edges are not
independent of one another.

For a separation threshold `r>=0`, define the finite scalar certificate

\[
 \widehat B(R;L,r,k)
 =2\mathsf P_{R,D}^{\otimes2}\otimes\mathsf P_p
 \left(\min_{i<j}\|x_i-x_j\|_\infty>r,
             \ a\leftrightarrow c\text{ in }\Omega_D^{[k]}\right),
 \quad(x_1,x_2,x_3,x_4)=(a,b,c,d).
 \tag{RC14}
\]

Its source normalization is the actual finite-box variance `V_(R,D)`.
There is no guessed exponent, new reference source law, or assumption that
currents behave as random walks.

## 4. A three-error estimate

There are `C_f,L_f<infinity` such that, for large real `R`, `L>=L_f R`,
`r>=0` and integer `k>=1`,

\[
 \boxed{
 \left|B_R-\widehat B(R;L,r,k)\right|
 \le C_f\left\{\frac{(r+1)^3}{R^3}+\frac RL
                   +(2L+1)^3e^{-k/200}\right\}.
 }
 \tag{RC15}
\]

Only the separation error is charged to the deficit's two-coordinate
projection. The exterior error is charged to the **complete marked
component record**, and the final error is a coupling of the exact parity
completion. The three probability spaces are therefore matched.

**Proof.** Let `Q_R(r)` be the connection probability under the infinite
original pair-source law, restricted to four marks separated by more than
`r`. The first-batch source-separation estimate, including repeated-source
terms before their removal, gives

\[
 0\le B_R-2Q_R(r)\le C_f\frac{(r+1)^3}{R^3}.
 \tag{RC16}
\]

The complete-record theorem of [native-window.md](native-window.md)
compares the source-weighted infinite-current experiment with its actual
finite-free-box version. The total-variation error is the original marked
component escape probability, and its bound is

\[
 d_{\rm TV}(\mathsf L_R,\mathsf L_{R,D})\le C_f R/L.
 \tag{RC17}
\]

The record includes the marks and every edge of every union component
containing a mark. Consequently it decides both the source-separation event
and the connection event, and RC17 changes `Q_R(r)` by at most `C_f R/L`.
This step also changes the normalization from `V_R` to its correct
finite-volume value `V_(R,D)` as part of the law comparison; it does not
silently retain the old denominator.

In the finite box, condition on the marks and both entire parity graphs.
By NG7–NG11,

\[
 \mathsf P\{\zeta_1\cup\zeta_2\cup\mathcal B
                \ne\Omega_D^{[k]}\mid a,b,c,d,\zeta_1,\zeta_2\}
 \le e^{43/200}(2L+1)^3e^{-k/200}.
 \tag{RC18}
\]

The same bound holds after averaging with RC10. It bounds the change of
any event of the marked support, in particular the event in RC14. Combining
RC16–RC18, including the factor two in RC14, proves RC15. All constants are
uniform in the outer free exhaustion used to construct the infinite law.
That exhaustion is performed at fixed `R,L,r,k` before taking `R` large.

## 5. Universal endpoint scales

For all sufficiently large real `R`, set

\[
 L_R=\lceil R^3\rceil,\qquad
 r_R=\lfloor R^{1/3}\rfloor,\qquad
 k_R=\lceil2200\log(R+2)\rceil,
 \qquad \widehat B_R=\widehat B(R;L_R,r_R,k_R).
 \tag{RC19}
\]

Then `L_R>=L_f R` eventually. The three terms in RC15 are all at most
`C_f R^(-2)`: the first because `(r_R+1)^3=O(R)`, the second because
`R/L_R<=R^(-2)`, and the third because the box has `O(R^9)` vertices while
`exp(-k_R/200)<=(R+2)^(-11)`. Hence

\[
 \boxed{\quad
 |B_R-\widehat B_R|\le C_fR^{-2},\qquad
 \left|\frac{\widehat B_R}{B_R}-1\right|
       \le C_f\frac R{\chi_R}\rho_R
       \le C_f'\rho_R\longrightarrow0.
 \quad}
 \tag{RC20}
\]

The positive denominator follows already from RC5. No positive `liminf B_R`
is used. The coefficient 2200 is a convenient explicit consequence of the
previous exponential cluster bound; no optimality is claimed.

This improves the previous need to take a strictly smaller power than
`R^(1/3)` for source separation and a strictly larger power than `R^3` for
relative exterior localization. It does so by controlling the actual
deficit relative to its regression scale, not by assuming that it survives.

## 6. Susceptibility-adapted scales

The universal choice is not needed for the sharper absolute statement. Set

\[
 L_R=\left\lceil\frac{R^4}{\chi_R}\right\rceil,\qquad
 r_R=\lfloor\chi_R^{1/3}\rfloor,\qquad
 k_R=\left\lceil200\log\left[(2L_R+1)^3\frac{R^3}{\chi_R}\right]\right\rceil.
 \tag{RC21}
\]

These are admissible eventually by RC3. In particular the box radius lies
between constants times `R^2` and `R^3`, the source separation tends to
infinity and is `o(R)`, and `k_R=O_f(log R)`. Each error in RC15 is now at
most `C_f s_R`. Writing `widehat B_R^ad` for the resulting experiment,

\[
 \boxed{\quad
 |B_R-\widehat B_R^{\rm ad}|\le C_fs_R,\qquad
 \left|\frac{\widehat B_R^{\rm ad}}{B_R}-1\right|
       \le C_f\rho_R\longrightarrow0.
 \quad}
 \tag{RC22}
\]

More generally, RC5 and RC15 imply

\[
 \frac{|B_R-\widehat B(R;L,r,k)|}{B_R}
 \le C_f\rho_R\left\{
 \frac{(r+1)^3}{\chi_R}
 +\frac{R^4}{L\chi_R}
 +\frac{R^3(2L+1)^3}{\chi_R}e^{-k/200}\right\}.
 \tag{RC23}
\]

This form records exactly which error is paid if another window or cutoff
is chosen. It gives no bound relative to an arbitrarily smaller local
connection event or to each fixed parity fiber.

### The actual collision-conditioned geometry also transfers

Let `J_R` be the infinite original law of the ordered marks and the entire
marked union support `K`, conditioned on `a connected to c`. Under this
condition all four marks belong to one component, including all of its
unmarked relays. Let `Jhat_R` be the law of the same support record produced
by RC14, conditioned on both the connection and the stated mesoscopic
source separation. These are laws on the same countable space of marked
finite subsets and occupied edges of the original lattice. They are not
laws on current integer counts after those counts have been integrated out.

For either RC19 or RC21, one has

\[
 \boxed{\quad
 d_{\rm TV}(\mathsf J_R,\widehat{\mathsf J}_R)
       \le C_f\rho_R\longrightarrow0.
 \quad}
 \tag{RC24}
\]

Here is the conditional-probability justification, which is essential when
`B_R` tends to zero. Let `P` be the original unconditioned support-record
law and `Q` the finite truncated support-record law. RC17–RC18 give
`d_TV(P,Q)<=delta_R`, where
`delta_R<=C_f[R/L+(2L+1)^3 exp(-k/200)]`. Write `C` for connection and
`S` for source separation. Then `alpha_R=P(C)=B_R/2` and, by RC16,
`a_R=P(C cap S^c)<=C_f(r+1)^3/R^3`.

In a maximal coupling of `P,Q`, matching records that satisfy `C cap S`
have mass at least `alpha_R-a_R-delta_R`. Moreover
`Q(C cap S)<=alpha_R+delta_R`. Renormalizing this common part gives

\[
 d_{\rm TV}\big(P(\cdot\mid C),Q(\cdot\mid C\cap S)\big)
 \le\frac{a_R+2\delta_R}{\alpha_R}.
 \tag{RC25}
\]

The conditioning event for `Q` has positive probability eventually because
`a_R+delta_R=o(alpha_R)`. RC5 and the parameter choices bound RC25 by
`C_f rho_R`. The parity representation only needs to preserve the support
projection of the full record; the explicit completion coupling supplies
that projection exactly before truncation.

Thus the finite experiment approximates every bounded observable of the
**actual collision-conditioned component**, not only its total probability.
The conditioning remains on the original collision event; the proof uses
no enlarged-cluster intersection law. It does not imply tightness of that
component at radius proportional to `R` or create a positive unconditioned
collision probability.

## 7. Fixed macroscopic separation and the remaining amplitude

Fix `epsilon>0`. Use exactly the same four-source event
`min distance > epsilon R` in both the infinite and finite experiments.
If `widehat Q_R(epsilon)` is the finite probability with RC19's box and
completion cutoff, but with this macroscopic separation, RC17–RC18 alone
give

\[
 |Q_R(\varepsilon)-\widehat Q_R(\varepsilon)|
       \le C_fR^{-2}=o(B_R).
 \tag{RC26}
\]

The additive comparison is uniform in the chosen separation event. Its
constants do not require a positive macroscopic mass. In particular any
positive `liminf` for one of these two actual experiments transfers to the
other on the **same** scale family. Neither positive lower bound is proved.

RC20 and RC22 retain nearly all of `B_R` after a mesoscopic source cut.
RC26 compares a fixed macroscopic source cut but does not say that it
retains nearly all of `B_R` when `B_R` tends to zero. The first-batch bound
`B_R-2Q_R(epsilon)<=C_f epsilon^3+o(1)` remains the applicable macroscopic
mass estimate.

The retained parity graphs can still have large components and complicated
long connections. The completion has finite-range dependence after the
cutoff, but its union with those graphs need not be subcritical or have
finite-range dependence. The construction therefore does not provide a
local independent-block proof of a positive interaction.

## 8. Sources and exact increment

* [source-separation.md](source-separation.md), SS6–SS18: the original
  four-point deficit's two-coordinate domination and the all-scale source
  cut. These first-batch inputs are reused without a new review.
* [pin-budget.md](pin-budget.md), PB22–PB28: `V_R`, `W_R`, `chi_R` and the
  old regression-order lower bound.
* [pin-evolution.md](pin-evolution.md): the present batch's homogeneous
  critical-magnetization amplification RC5. Its critical continuity and
  Lee–Yang inputs have their primary sources listed there.
* [native-window.md](native-window.md): exact total variation of the whole
  marked-component record under free-domain restriction. Its escape
  estimate retains the Phase 1 reflected-screen and collision-component
  provenance; this note does not claim that old screen bound as new.
* [native-geometry.md](native-geometry.md), NG1–NG11: the exact original
  parity completion and its explicit subcritical cluster tail. That note
  credits the earlier parity representation and branching argument.

The increment here is their combined relative approximation under a fully
specified finite native law, including the actual change of source
normalization, the endpoint choices RC19 and RC21, and the separate
collision-conditioned law RC24 and macroscopic-event statement RC26.
The original non-Gaussian/conformal
scaling-limit problem remains open.
