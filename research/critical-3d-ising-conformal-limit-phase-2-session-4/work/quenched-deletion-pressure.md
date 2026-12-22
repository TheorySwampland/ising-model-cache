# Quenched pin likelihoods on original current complements

Date: 2026-10-29 (UTC). Continuation from `main@97a289a2`.
The complete own ENTRY was reread. This is an exploratory author
derivation, with no literature-priority or independent-review claim.
Other research units were read only.

Continuation after `03379889` (2026-10-28 America/Los_Angeles):
[two-channel-deletion.md](two-channel-deletion.md), DG4--DG30, now
supplies a sufficient two-point transmission-minus-bypass certificate
for this physical cut pressure. It pays both partition functions and
gives a fixed-time response floor conditional on a positive average
certificate under the unchanged source-current law. That geometric
average remains unpaid; a hard-pin Schur capacity is not substituted
for free interaction deletion.

Concurrent continuation at `d544628b`: session 3's
[pin-complement-scale](https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-complement-scale.md)
was read in full. PC20 and PC26--PC32 strengthen the formation-likelihood
comparison below to polynomial growing windows with error budget
`T^3 M+T^2 b`, retaining the original complement and the actual iid
prefix. Its logarithmic Doob compensator differs from RI's arriving-pin
factor. That stronger comparison is credited; it does not cover the
known near-complete response horizon or prove fixed-time capture.

## 1. Outcome

The published [pin-component-feedback.md][PF] separates the variance
loss under independent plus pins into direct interception of an original
source-current component and a collective likelihood change in its
complement. At fixed variance-normalized time the interception term
vanishes. The remaining likelihood was still a function of both the
current component and the random pin record.

This note pays that additional random-record dependence. Session 3's
[pin-poissonization.md][PP] proves self-averaging of the all-plus pin
probability. Its finite estimates are uniform on **every induced free
complement** when the restricted source keeps its original coefficients.
Applying those estimates to the same independent pin birth process in
the full graph and its current complement gives a coupled, compact-time
likelihood theorem. The random hard-pin likelihood becomes the actual
finite-source deletion-pressure factor, with a quantitative error.

There is a further small-cost statement. Under the original
source-weighted current law, deleting the source coefficients on the
component changes the log partition function by at most `t^2 M^2` in
expectation. Thus the surviving pressure cost comes from removing the
component's physical interactions, with the source on its complement
held fixed. This removes a direct-source explanation of any order-one
fixed-time variance decrease; it does not prove a lower bound for the
remaining interaction cost.

No current law is replaced, no independently sampled components are
inserted, and no complete infinite-volume component is assumed finite.
The critical statements use finite free exhaustion at each fixed source
scale before taking that scale to infinity.

## 2. Finite setting and the uniform inherited estimate

Let `H` be a finite zero-field free ferromagnetic Ising graph, with

\[
 X=\sum_{i\in S}w_i\sigma_i,\quad w_i>0,\qquad
 0<v=\mu_H X^2\le1,\qquad
 G(i,j)=\mu_H(\sigma_i\sigma_j),\qquad
 c_i=\mu_H(X\sigma_i),\quad M=\max_{i\in S}c_i,
 \quad \mathfrak b=\sum_{i,j}w_iw_jG(i,j)^2.
 \tag{QD1}
\]

The square-correlation budget `mathfrak b` is not a Binder deficit.
Let `A_t` be one independent birth process: site `i` has an exponential
arrival time of rate `w_i` and is retained after its first arrival.
Thus its fixed-time parameters are

\[
 q_i^0(t)=1-e^{-tw_i}.
 \tag{QD2}
\]

These are the explicit-rate probabilities of [PP3][PP], not the
`tanh(tw_i)` convention of the earlier direct coupling. The PF finite
component identities hold for arbitrary independent pin probabilities.

For any vertex subset `D subset H`, use its induced **free** Ising graph
and the unrenormalized restricted source

\[
 X_D=\sum_{i\in D\cap S}w_i\sigma_i,\quad
 F_D(t)=\log\mu_D e^{tX_D},\quad
 a_D(B)=\mu_D(\sigma_B=+),\quad
 L_D(t)=\log[2^{|A_t\cap D|}a_D(A_t\cap D)].
 \tag{QD3}
\]

Set `F_empty=L_empty=0`. All-plus probabilities are positive. GKS gives
`a_D(B)>=2^(-|B|)`, so `L_D>=0`.

The full finite derivation [PP8--PP19, PP26--PP28][PP] was read. Its
restriction to `D` has the same bounds, without dividing the restricted
source by its new variance. In detail,

\[
 \begin{gathered}
 0\le v_D=\mu_D X_D^2\le v\le1,\qquad
 0\le c_i^D=\mu_D(X_D\sigma_i)\le c_i\quad(i\in D\cap S),\\
 M_D\le M,\qquad
 \mathfrak b_D
 =\sum_{i,j\in D}w_iw_jG_D(i,j)^2\le\mathfrak b,\qquad
 \sum_{i\in D}w_i(c_i^D)^2\le M_Dv_D\le M.
 \end{gathered}
 \tag{QD4}
\]

Only zero-field GKS domain comparison is used here. The finite PP
martingale proof uses its source normalization in the last displayed
inequality; `v_D<=1` gives exactly the same upper bound. Its diagonal
term also satisfies `sum_(i in D) w_i^2 <= mathfrak b_D <= mathfrak b`.

For `T>0`, define the full-graph error budget

\[
 \epsilon_T=
 \sqrt{T^3M/4+T^2\mathfrak b/8},\qquad
 \alpha_T=2\epsilon_T+T^2\mathfrak b.
 \tag{QD5}
\]

The adopted PP28 estimate consequently gives, uniformly over all `D`
and all `0<=t<=T`,

\[
 E_{\mathrm{birth}}
 \left|e^{-F_D(t)}2^{|A_t\cap D|}a_D(A_t\cap D)-1\right|
 \le\alpha_T.
 \tag{QD6}
\]

This uniformity is over deterministic subsets of the finite graph, so
it remains valid after averaging any independent random choice of `D`.
No union bound over all subsets is taken or needed.

## 3. A common birth path and a current-complement likelihood

GHS gives `0<=F_D'(t)<=t v_D<=t`, and hence `0<=F_D(t)<=t^2/2`.
The random quantity inside QD6 before subtracting one is at least
`exp(-T^2/2)`. The logarithm is Lipschitz on that half-line, so

\[
 \sup_D\sup_{0\le t\le T}
 E_{\mathrm{birth}}|L_D(t)-F_D(t)|
 \le e^{T^2/2}\alpha_T.
 \tag{QD7}
\]

Both `L_D(t)` and `F_D(t)` are nondecreasing. For `L_D`, adding a pin
multiplies its exponentiated expression by `1+mu_(D,A) sigma_i>=1`.
On a grid `t_k=kT/N`, monotone interpolation and the bound on `F_D'`
give the deterministic inequality

\[
 \sup_{t\le T}|L_D(t)-F_D(t)|
 \le \max_{0\le k\le N}|L_D(t_k)-F_D(t_k)|+T^2/N.
 \tag{QD8}
\]

Therefore, uniformly over `D`,

\[
 E_{\mathrm{birth}}\sup_{t\le T}|L_D(t)-F_D(t)|
 \le (N+1)e^{T^2/2}\alpha_T+T^2/N.
 \tag{QD9}
\]

For `0<alpha_T<=1`, take `N=ceil(alpha_T^(-1/2))`. This proves

\[
 \sup_D E_{\mathrm{birth}}
       \sup_{t\le T}|L_D(t)-F_D(t)|
 \le C_T\sqrt{\alpha_T}.
 \tag{QD10}
\]

The bound is a uniform-in-time `L^1` estimate, not just convergence
in probability at finitely many times. All restricted processes use
the same births `A_t`, intersected with their respective vertex sets.

Now draw `C` from the original source-weighted marked-current law
`Q_(H,X)` of [PF3][PF], independently of that birth path. Keep the full
component, including repeated source marks. Set `D=H minus C` and

\[
 \Delta_C(t)=F_H(t)-F_D(t)\ge0.
 \tag{QD11}
\]

Nonnegativity follows by restoring the deleted vertices, edges and
nonnegative source weights. On the event `A_t cap C=empty`, define

\[
 r_C(t,A_t)=\left[\frac{a_D(A_t)}{a_H(A_t)}\right]^2,\qquad
 K_C^{\rm pin}(t,A_t)=-\tfrac12\log r_C(t,A_t)
                         =L_H(t)-L_D(t)\ge0.
 \tag{QD12}
\]

The equality of the logarithms uses that exactly the same pin set
appears in both graphs. These are the actual pin probabilities of
PF4--PF8, not probabilities under a reweighted complement law.

Since `A_t` increases with time, `A_T cap C=empty` ensures avoidance
throughout `[0,T]`. QD7 and QD10 give respectively

\[
 \begin{split}
 E\big[\mathbf1_{\{A_t\cap C=\varnothing\}}
   |K_C^{\rm pin}(t,A_t)-\Delta_C(t)|\big]
   &\le 2e^{T^2/2}\alpha_T,\\
 E\big[\mathbf1_{\{A_T\cap C=\varnothing\}}
   \sup_{t\le T}|K_C^{\rm pin}(t,A_t)-\Delta_C(t)|\big]
   &\le C_T\sqrt{\alpha_T}.
 \end{split}
 \tag{QD13}
\]

The second line is stated for `alpha_T<=1`; it is the critical regime
used below. In fact the bounds before averaging `C` are the same for
every deterministic complement. The only component-dependent cost
below will be the probability of a direct hit.

The switching identity [PF12][PF] gives

\[
 E_{Q_{H,X}}\sum_{i\in C}w_i
 =\frac1v\sum_iw_ic_i^2\le M,
 \qquad
 P_{Q\otimes\mathrm{birth}}(A_T\cap C\ne\varnothing)\le TM.
 \tag{QD14}
\]

Define the bounded hard-pin survival and feedback factors for all
records by

\[
 \begin{split}
 S_C^{\rm pin}(t,A_t)&=
   \mathbf1_{\{A_t\cap C=\varnothing\}}r_C(t,A_t),\\
 B_C^{\rm pin}(t,A_t)&=
   \mathbf1_{\{A_t\cap C=\varnothing\}}[1-r_C(t,A_t)].
 \end{split}
 \tag{QD15}
\]

The function `x -> exp(-2x)` is 2-Lipschitz on `[0,infinity)`.
On the no-hit event apply this to QD13; on its complement all the
factors lie in `[0,1]`. When `alpha_T<=1`, we obtain the coupled
likelihood theorem

\[
 \boxed{
 \begin{split}
 E\sup_{t\le T}|S_C^{\rm pin}(t,A_t)-e^{-2\Delta_C(t)}|
   &\le TM+C_T\sqrt{\alpha_T},\\
 E\sup_{t\le T}|B_C^{\rm pin}(t,A_t)-(1-e^{-2\Delta_C(t)})|
   &\le TM+C_T\sqrt{\alpha_T}.
 \end{split}}
 \tag{QD16}
\]

At a single fixed time, the same proof replaces `C_T sqrt(alpha_T)`
by `C_T alpha_T`. The exact finite-field identity of old [GG7--GG8][GG]
already identifies the average of the soft survival factor with
`Var_(mu_t)X/v`. QD16 adds joint control of the actual pin path and
the retained current component; it is not a new derivation of that
old averaged identity.

## 4. Direct source removal has a smaller pressure cost

The soft deletion cost in QD11 removes both physical vertices and
the source weights on them. These two effects can be separated at
a paid cost. Keep the full graph `H` when defining

\[
 F_H^D(t)=\log\mu_H e^{tX_D},\qquad
 A_C(t)=F_H(t)-F_H^D(t),\qquad
 J_C(t)=F_H^D(t)-F_D(t).
 \tag{QD17}
\]

Both terms are nonnegative, and `Delta_C=A_C+J_C` exactly. The term
`A_C` removes only source coefficients. For each fixed `C`, interpolate
the source `tX_D+sX_C`, `0<=s<=t`, where `X_C=X-X_D`. Positive-field
GHS and the zero-field starting mean give

\[
 \mu_{tX_D+sX_C}\sigma_i
 \le\mu_{tX}\sigma_i\le t c_i.
\]

Integrating the derivative with respect to `s` proves

\[
 0\le A_C(t)\le t^2\sum_{i\in C}w_i c_i.
 \tag{QD18}
\]

Average the exact source-component hit identity PF12 once more:

\[
 E_Q\sum_{i\in C}w_i c_i
 =\frac1v\sum_iw_ic_i^3\le M^2,
 \qquad
 \boxed{E_Q\sup_{t\le T}A_C(t)\le T^2M^2.}
 \tag{QD19}
\]

There is also a direct zero-field source estimate. For every fixed
`C`, nonnegative correlations give `mu_H X_C^2 <= mu_H(X_C X)`.
Thus

\[
 E_Q\|X-X_D\|_{L^2(\mu_H)}^2\le M^2.
 \tag{QD20}
\]

Here the `L^2` norm is in the original spin law for the deterministic
source obtained after fixing `C`. It does not condition that spin law
on a current event.

The remaining term `J_C` is a **pure interaction-removal cost**.
Let all couplings across the physical cut `partial_E C` be multiplied
by `lambda in [0,1]`, keeping the source `tX_D` fixed. Internal couplings
on both sides are unchanged. At `lambda=0` the zero-field factor on
`C` cancels from the normalized partition function, leaving `F_D`.
Ordinary differentiation therefore gives the exact representation

\[
 \boxed{
 J_C(t)=\int_0^1\sum_{\{x,y\}\in\partial_EC}J_{xy}
  [\mu_{\lambda,tX_D}(\sigma_x\sigma_y)
      -\mu_{\lambda,0}(\sigma_x\sigma_y)]\,d\lambda\ge0.}
 \tag{QD21}
\]

Every integrand is nonnegative by GKS when the nonnegative magnetic
field is turned on. This is the usual finite pressure interpolation,
now on the cut of the retained original current component. It does
not postulate a sign for a difference of arbitrary-field covariance
matrices.

Equations QD18--QD19 imply

\[
 E_Q\sup_{t\le T}|e^{-2\Delta_C(t)}-e^{-2J_C(t)}|
 \le2T^2M^2.
 \tag{QD22}
\]

Consequently either likelihood in QD16 can instead use `J_C`, at an
additional error at most `2T^2M^2`. In particular the old exact soft
current identity gives the paid finite comparison

\[
 \boxed{
 0\le
 1-\frac{\operatorname{Var}_{\mu_t}X}{v}
    -E_Q[1-e^{-2J_C(t)}]
 \le2t^2M^2.}
 \tag{QD23}
\]

This estimate pays the direct source effect rather than assuming
that deletion of a small amount of source mass is deletion of a
small amount of interaction.

## 5. Response-weighted records: what can be normalized

Fix `t<=T` and retain the whole birth path on `[0,T]`. On the common
space `Q_(H,X) tensor P_birth`, consider the two positive finite measures
with densities

\[
 B_C^{\rm pin}(t,A_t)\quad\hbox{and}\quad
 b_C(t):=1-e^{-2J_C(t)}.
 \tag{QD24}
\]

The second density depends only on the current component. Under that
measure the birth path has its original independent law, independently
of the component weighted by `b_C(t)`. Equations QD16 and QD22 give
the total-variation **norm** bound, meaning the integral of the absolute
density difference,

\[
 \boxed{
 \|\mathsf B_t^{\rm pin}-\mathsf B_t^{\rm int}\|_{\rm TV,norm}
 \le \delta_T:=TM+C_T\sqrt{\alpha_T}+2T^2M^2.}
 \tag{QD25}
\]

It holds uniformly in `t<=T`; at one time the square root of `alpha_T`
may again be replaced by `alpha_T`. No positive lower response mass
is needed for this unnormalized statement.

Let `beta_t=E_Q b_C(t)`. If `beta_t>delta_T`, the hard-pin measure also
has positive mass, and normalizing both measures gives

\[
 d_{\rm TV}\left(
 \frac{\mathsf B_t^{\rm pin}}{\mathsf B_t^{\rm pin}(1)},
 \frac{\mathsf B_t^{\rm int}}{\beta_t}\right)
 \le\delta_T/\beta_t.
 \tag{QD26}
\]

Here probability TV is the supremum of event probability differences.
Indeed the normalized `L^1` distance is at most
`2 delta_T/beta_t`, using the same bound on the difference of the total
masses. Thus a response-biased probability statement is paid whenever
the actual response mass dominates the displayed error. No floor for
that mass is supplied by the theorem.

The weight QD24 is the bounded **fixed-time component-complement
feedback** from PF. It is different from the full time-integrated
conditional third-cumulant record law of session 3
[response-record.md][RR], which was read in full. Nothing here transfers
ordinary-record independence to that different law or its unbounded
time interval. Its own count, source-profile and coverage theorems
retain their separate proofs and bias costs.

## 6. Original critical limit and proof boundary

For the prescribed infinite critical free state, fix the original
compact nonnegative profile `f` and set

\[
 X_R=\frac{\sum_i f(i/R)\sigma_i}{\sqrt{V_R}},\qquad
 V_R=\operatorname{Var}_\mu\sum_i f(i/R)\sigma_i,\qquad
 \rho_R=\sqrt{\chi_R/R^3}.
 \tag{QD27}
\]

The existing original-state row and square-correlation estimates give

\[
 M_R\le C_f\rho_R\longrightarrow0,\qquad
 \mathfrak b_R\le C_f\chi_R^{-1/2}\longrightarrow0.
 \tag{QD28}
\]

These are [IP18--IP19][IP] and [PP21--PP22][PP], respectively. At
each fixed `T`, `alpha_(R,T)->0`, so every error in QD16, QD19, QD22
and QD25 tends to zero. In particular QD16 is a compact-time joint
quenched likelihood approximation in the original model, and QD23
shows that the direct-source part of its soft deletion pressure is
negligible at the stronger rate `O_T(rho_R^2)`.

The already adopted coarse bounds `cR<=chi_R<=CR^2` give explicit
rates without a critical-exponent assumption: `M_R+mathfrak b_R<=C_f
R^(-1/2)`. Hence the compact-time error in QD16 and QD25 is at most
`C_(f,T) R^(-1/8)`, and its single-time version is at most
`C_(f,T) R^(-1/4)`. The averaged direct-source pressure cost QD19 is
at most `C_(f,T) R^(-1)`. These are absolute errors, not errors divided
by a possibly vanishing response mass.

To specify the order, hold `R`, all source coefficients, and `T` fixed
while exhausting by finite free graphs `H_n`. Use the infinite-state
normalizer `V_R` in every graph. Their source variances are positive
and at most one; all row and square-correlation budgets are bounded
by the infinite-state ones by GKS. Hence the estimates above are
uniform in `n`. Finite-source spin MGFs and their fixed derivatives
converge under free exhaustion, as do the finite pin conditionals.
The statements about a complete current component are retained as
these uniform finite-graph estimates and their ordered limsup/liminf
consequences. They do not assert that a single limiting component
law or a finite limiting component has been constructed. Only after
this exhaustion is `R` increased.

The lower-bound attempt stops at a specific place. The self-averaging
estimate identifies each all-plus probability with **its own actual
finite-source partition function**. It gives no lower bound for the
difference of the two partition functions after a component is removed.
QD18--QD23 pay source deletion but leave the positive cut-edge response
in QD21. Ordinary GHS supplies upper controls for that response, while
an order-one lower interaction-removal cost for typical original
components is still unproved. No positive Binder floor, fixed-time
capture, bounded physical pressure-capture scale, pure power, or full
conformal scaling limit follows.

### Provenance

Prepublication concurrency: session 3's
[marked-response-transfer at c2dee357][MT] was read in full. It proves
marked stability under deterministic source masking and a paid finite-
window comparison through actual free-domain deletion. Its ordinary
finite-field response measures differ from the conditional record-weighted
response and quenched pin likelihood considered here. In the unit-variance
finite setup, QD19 gives `E_Q Cov(X_C,X)<=M^2`; applying its MT6 and MT19
therefore pays, at cost at most `3M^2`, the respective averaged pair-marked
cumulative source-mask error and whole-time occurrence-mask variation
on the unchanged full graph. The former compares fields `tX` and `tX_D`
at each cutoff; only the latter keeps the original background field
`tX` fixed while masking the occurrence weights. These are additional
credited source-only interfaces, not a lower bound for QD21.
If the remaining source is zero, define its response measure to be zero;
the original total mass is one and `q_C=1`, so the same bounds hold
trivially. No normalized zero-source law or time rescaling is used.

Its concurrent [independent-pin-flow][NEWIP], also read in full,
combines the earlier PF identity with its independent growing-prefix
variance suppression. IP43--IP45 prove strong complement feedback with
negligible direct interception at that longer prefix. This is consistent
with QD16: the latter is a compact-time quantitative likelihood theorem,
and neither result pays the missing fixed-time interaction-pressure floor.

- [Session 3 pin-poissonization][PP], read completely at `97a289a2`:
  PP8--PP19 supplies the finite path-entropy proof; PP26--PP28 supplies
  the exact all-plus density and self-averaging estimate. QD4 explains
  its unrenormalized induced-complement extension. The original
  entropy and self-averaging theorem is credited to that work.
- [Pin-component-feedback][PF], PF3, PF6--PF14: exact original
  source-current law, pin likelihood and switching visit identity.
  Those published identities are inputs, not re-proved as new here.
- Old [ghost-critical-geometry, GG7--GG8][GG]: exact finite positive-field
  current deletion factor. Only this finite identity is used.
- [Independent-pins][IP]: the original critical row bounds and
  distinction between independent probability conventions. Its
  record-law comparisons do not replace the complement estimates.
- [Session 3 response-record][RR], read completely at `97a289a2`, is
  used only to distinguish its full integrated response law from the
  bounded fixed-time feedback weight in QD24.

[PP]: https://github.com/TheorySwampland/ising-model-cache/blob/97a289a2/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-poissonization.md
[RR]: https://github.com/TheorySwampland/ising-model-cache/blob/97a289a2/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/response-record.md
[PF]: pin-component-feedback.md
[IP]: independent-pins.md
[GG]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md
[MT]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/marked-response-transfer.md
[NEWIP]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/independent-pin-flow.md
