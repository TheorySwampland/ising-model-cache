# Monotone transport from soft deletion pressure to ordinary pin feedback

Date: 2026-10-29. Eighth exploration batch, baseline
`main@32083393201365103a4f30769edec0cf21c25e83`.
The unit ENTRY was read in full. This note gives author derivations
with the inherited inputs and exact scopes identified below.

## 1. The actual single-component result

Fix the prescribed compact nonnegative critical source, normalized by
its original infinite-volume free variance. Let `B_R` be its fourth
deficit, `W_R` its total source coefficient, and `Q` the original
source-weighted sourced-plus-vacuum complete-component law. Sample pins
independently of this entire current experiment.

This note proves that the **pure complement pin-agreement contribution**
is at least a fixed positive multiple of `B_R`, both for ordinary
Poisson pins at normalized time one and for exactly `ceil(W_R)`
ordinary iid visits with site probabilities `w_i/W_R`. Repeated visits
are retained in the record and pin their support. The conclusion holds
along the whole prescribed critical scale family; it does not assume
`B_R->0`.

The comparison is based on a deterministic monotone-record inequality.
For a fixed actual free complement `D`, use the same restricted source
on `H` and `D`. If `J_D(t)` is their pure interaction pressure difference,
then

\[
 \boxed{
 1-e^{-J_D(t/2)}
 \le E_{Q_t^D}\left[1-
     \left(\frac{a_D(A)}{a_H(A)}\right)^2\right]
 \le1-e^{-2J_D(t)}.}
 \tag{RP1}
\]

Here `Q_t^D` is the ordinary independent Poisson record on the
restricted source. Both inequalities are exact, for every finite
graph and every `t>=0`. They do not use a small-deficit approximation.

The original full-source pin experiment also needs to avoid the
removed component. The new companion [mixed current budget][MC]
pays that avoidance relative to the actual variance-loss mass.
Together with the published [relative complement response][RR], this
closes the `c B_R` lower bound without a square-root fluctuation error.
It is a positive lower comparison of labelled response measures;
no full labelled `o(B_R)` total-variation approximation is claimed.
The separately proved pathwise bridge in [pin forcing persistence][FP]
also transfers these bounds to the accumulated nonlinear response of
the same ordinary pin input; that consequence is recorded in Section 9.

## 2. Finite setup and the observable being bounded

Let `H` be a finite free zero-field ferromagnetic pair Ising graph.
Fix `w_i>=0`, not all zero, and write

\[
 X=\sum_iw_i\sigma_i,\quad
 0<v=\mu_HX^2\le1,\quad K=-\kappa_{4,H}(X)>0,\quad
 W=\sum_iw_i,\quad c_i=\mu_H(X\sigma_i),\quad
 M=\max_{w_i>0}c_i.
 \tag{RP2}
\]

The original law `Q` samples ordered source marks with probability
`w_a w_b G_H(a,b)/v`, then independent original currents with boundaries
`a triangle b` and `emptyset`. Let `C` be the complete union component
of the marked vertex and `D=H minus C`. A repeated source pair keeps
its marked vertex. Every remaining graph has its original internal
couplings and its original restricted source.

For a finite set `A`, write `a_H(A)=mu_H(sigma_A=+)`. Define

\[
 \mathcal H(C,A)
 =\mathbf1_{\{A\cap C=\varnothing\}}
       \left[1-\left(\frac{a_D(A)}{a_H(A)}\right)^2\right].
 \tag{RP3}
\]

The ratio is evaluated only on avoidance. This function lies in
`[0,1]`. Let `mathcal F_P(t)` be its expectation when the pins are
ordinary independent Poisson visits with rates `w_i` up to time `t`.
Let `mathcal F_iid(N)` be its expectation for `N` iid visits with law
`w_i/W`. Both expectations include the independent original current
experiment.

The exact inherited hard-pin current identity, [PF8--PF10][PF], gives

\[
 v-E_A\operatorname{Var}_{\mu_H(\cdot\mid\sigma_A=+)}X
 =v\,P_{Q\otimes A}(A\cap C\ne\varnothing)
       +v\,E_{Q\otimes A}\mathcal H(C,A).
 \tag{RP4}
\]

Thus `v mathcal F` is an actual positive contribution to the hard-pin
variance decrease, with direct component interception separated
exactly. The iid law in RP4 need not be a product set law: the
pointwise identity is averaged over that law afterward.

## 3. The agreement ratio is monotone in the pin record

Temporarily fix any deterministic `D subset H` and put `u=w 1_D`.
All pins in this section lie in `D`. Set

\[
 \begin{gathered}
 X_u=\sum_{i\in D}w_i\sigma_i,\qquad
 F_H^u(t)=\log\mu_He^{tX_u},\qquad
 F_D^u(t)=\log\mu_De^{tX_u},\\
 J_D(t)=F_H^u(t)-F_D^u(t)\ge0,\qquad
 R_D(A)=\frac{a_D(A)}{a_H(A)},\qquad
 L_D(A)=-\log R_D(A).
 \end{gathered}
 \tag{RP5}
\]

GKS gives `0<R_D(A)<=1`. If `i` is a new pin, the exact increment is

\[
 \frac{R_D(A+i)}{R_D(A)}
 =\frac{1+m_i^D(A)}{1+m_i^H(A)}\le1,
 \qquad
 m_i^G(A)=\mu_G(\sigma_i\mid\sigma_A=+).
 \tag{RP6}
\]

Indeed, represent the plus pins by nonnegative fields tending to
infinity. Turning on the original missing ferromagnetic couplings
increases each magnetization by positive-field GKS. The isolated
removed vertices have no source or pin field. This proves
`m_i^D(A)<=m_i^H(A)` with the actual induced free convention.

Consequently `L_D(A)` and `g_D(A)=1-R_D(A)^2` increase as pins are
added. Repeated visits leave the pin set and these two functions
unchanged. This monotonicity is asserted on the restricted domain.
The full-source function RP3 can decrease when an additional pin
hits `C`; that issue is paid separately below.

## 4. The exact field-record law and a countwise coupling

Let `Q_t^u` denote independent counts `N_i~Poisson(tu_i)` and their
arrival record. Put `n=sum_i N_i` and `A={i:N_i>0}`.
For a fixed terminal time `t`, define `P_(H,t)^u` as follows:
sample a spin configuration from the actual tilt by `exp(tX_u)`,
then, conditional on it, run independent Poisson clocks of rates
`2u_i 1_(sigma_i=+)` on `[0,t]`.

The inherited exact density [PP18a][PP] is

\[
 \frac{dP_{H,t}^u}{dQ_t^u}(N)
 =2^n a_H(A)e^{-F_H^u(t)}.
 \tag{RP7}
\]

Conditional on counts, the arrival times have the same uniform
order-statistic law under both measures, so this is also the density
of the full marked arrival record. In particular multiplicities are
not silently discarded in the comparison.

For clarity, the following coupling also proves the needed stochastic
order directly. At time `r<t`, conditional on the actual record so
far, the posterior spin law is

\[
 \mu_H(d\sigma\mid\text{record through }r)
 \ \propto\
 \mathbf1_{\{\sigma_{A_r}=+\}}
             e^{(t-r)X_u(\sigma)}\mu_H(d\sigma).
 \tag{RP8}
\]

The recorded sites are pinned plus, and all remaining external fields
are nonnegative. Thus the conditional arrival intensity at `i` is

\[
 \lambda_i(r)
 =u_i[1+m_i^H(A_{r-},(t-r)u)]\in[u_i,2u_i].
 \tag{RP9}
\]

Generate candidate clocks of rate `2u_i` with independent uniform
marks. The actual record accepts a candidate when its mark is at
most `(1+m_i)/2`. The subrecord with marks at most `1/2` is an ordinary
rate-`u_i` Poisson record and is included in the actual record. The
actual record is included in the full candidate record. The
intensities are bounded and the source support is finite, so this
construction has finitely many events almost surely and reproduces
the conditional hazards in RP9. At an already pinned site `m_i=1`,
so all later candidate visits are retained, as RP7 requires.

At the terminal time, in countwise and hence setwise stochastic order,

\[
 \boxed{Q_t^u\preceq P_{H,t}^u\preceq Q_{2t}^u.}
 \tag{RP10}
\]

This reconstructs the set-order input already proved in IP8 of
[independent pin flow][IP], with explicit multiplicity bookkeeping.
For different terminal times, the middle posterior bridges are
different processes. No claim of a single common actual-field path
over all terminal times is made or needed.

The same source `u` on `D` gives the normalization identity
`E_(Q_t^u)[2^n a_D(A)]=exp(F_D^u(t))`. Therefore RP7 cancels exactly
against one power of the agreement ratio:

\[
 \boxed{
 E_{P_{H,t}^u}R_D(A)=e^{-J_D(t)}.}
 \tag{RP11}
\]

For example, the normalization identity follows by averaging
`product_i(1+sigma_i)^(N_i)` over the independent Poisson counts and
then over `mu_D`. This includes repeated visits and the empty record.

## 5. Deterministic monotone transport of pure feedback

Since `g_D=1-R_D^2` is increasing, the lower stochastic comparison
in RP10 and Jensen's inequality imply

\[
 E_{Q_t^u}g_D
 \le E_{P_{H,t}^u}g_D
 \le1-(E_{P_{H,t}^u}R_D)^2
 =1-e^{-2J_D(t)}.
\]

For the lower bound apply the upper stochastic comparison at time
`t/2`, and use `R_D^2<=R_D`:

\[
 E_{Q_t^u}g_D
 \ge E_{P_{H,t/2}^u}g_D
 \ge1-E_{P_{H,t/2}^u}R_D
 =1-e^{-J_D(t/2)}.
\]

These are precisely RP1. The new step is the application of the
record order to the **ratio of the same pin event in the two actual
graphs**, whose first moment is RP11. There is no approximation of
the two log likelihoods separately, and no assumption that their
fluctuations are smaller than the fourth amplitude.

Return now to the original random component. Put `s_C=sum_(i in C)w_i`.
Conditional on `C`, the full-source ordinary Poisson record avoids it
with probability `exp(-t s_C)`. Its record on `D` is independent of
that avoidance and has law `Q_t^(w 1_D)`. Therefore the feedback
density on the original current experiment obeys the pointwise bounds

\[
 \boxed{
 e^{-t s_C}[1-e^{-J_C(t/2)}]
 \le E_{Q_t^w}\mathcal H(C,A)
 \le e^{-t s_C}[1-e^{-2J_C(t)}].}
 \tag{RP12}
\]

Any measurable current label can multiply this inequality before
averaging. The marks, internal integer counts, complete component,
and unused exterior currents all retain their original law.

## 6. A relative labelled lower bound at fixed Poisson time

Use the original full-source decrement and its exact mean,

\[
 \delta_C=v-\mu_DX_D^2,\qquad
 \bar\delta=E_Q\delta_C=\frac{K}{2v}.
 \tag{RP13}
\]

Let `b` be the largest inverse squared Lee--Yang zero of `X` in `H`.
Set

\[
 q(r)=\frac13\left[\frac{5r-3r^2}{(1-r)^2}+5r\right],
 \qquad \zeta=\frac{2M^2}{\bar\delta}=\frac{4vM^2}{K}.
 \tag{RP14}
\]

The published RR26, applied to the pure interaction pressure, is

\[
 E_Q\left|\frac{1-e^{-2J_C(s)}}{s^2}-\delta_C\right|
 \le\bar\delta[\,q(bs^2)+\zeta\,],
 \qquad bs^2<1.
 \tag{RP15}
\]

It retains the direct-source term in `zeta`. The companion MC4 and
MC13--MC15, read with their full two-field coefficient proof, give

\[
 \boxed{
 E_Q[\delta_C s_C]\le2M\bar\delta,
 \quad E_Q[\delta_C(1-e^{-t s_C})]\le2tM\bar\delta,
 \quad
 E_Q\left[\delta_C\{1-(1-s_C/W)^N\}\right]
       \le\frac{2NM}{W}\bar\delta.}
 \tag{RP16}
\]

These are loss-weighted estimates. Using only the unweighted bound
on `E_Q s_C` would leave an absolute error that can exceed `K`.

For fixed `t>0`, put `s=t/2` and assume `bt^2/4<1`. The elementary
inequality `1-e^(-J)>=(1-e^(-2J))/2`, RP12, and RP15 imply a
one-sided labelled transport bound. In precise density form,

\[
 \boxed{
 E_Q\left[
   \frac{t^2\delta_C}{8}
      -E_{Q_t^w}\mathcal H(C,A)\right]_+
 \le\frac{t^2\bar\delta}{8}
       [\,2tM+q(bt^2/4)+\zeta\,].}
 \tag{RP17}
\]

To see all factors, write `k_C=exp(-t s_C)` and
`f_C=1-exp(-2J_C(s))`. The lower bound in RP12 is at least
`k_C f_C/2`. Hence the positive difference from `s^2 delta_C/2`
is at most
`(s^2/2) delta_C(1-k_C)+(1/2)|s^2 delta_C-f_C|`.
RP15--RP16 give RP17.

For every original-current label `0<=h<=1`, it follows that

\[
 \boxed{
 E_{Q\otimes Q_t^w}[h\mathcal H]
 \ge\frac{t^2}{8}
 \left\{E_Q[h\delta_C]
   -\bar\delta[2tM+q(bt^2/4)+\zeta]\right\}.}
 \tag{RP18}
\]

This is a lower comparison relative to the actual loss-selected
component measure, with a controlled missing mass. It is not a
total-variation identification of the two measures.

For `h=1` we obtain the finite lower bound

\[
 \boxed{
 \mathcal F_{\rm P}(t)
 \ge\frac{t^2\bar\delta}{8}
          [1-2tM-q(bt^2/4)-\zeta].}
 \tag{RP19}
\]

There is also a useful all-time upper bound. Since `J_C<=Delta_C`,
RP12 and the original field-current identity give

\[
 \mathcal F_{\rm P}(t)
 \le E_Q(1-e^{-2\Delta_C(t)})
 =1-\frac{F_H''(t)}v
 \le\frac{Kt^2}{2v}=t^2\bar\delta.
 \tag{RP20}
\]

For the last inequality use the inherited zero product
`F_H(t)=sum_l log(1+lambda_l t^2)`: the variance-loss kernel is
`2 lambda_l (3 lambda_l t^2+lambda_l^2 t^4)/(1+lambda_l t^2)^2`,
bounded above by `6 lambda_l^2 t^2`. Summing uses
`K=12 sum_l lambda_l^2`.

## 7. Exactly N ordinary iid visits

Take `N>=1` iid sites with probabilities `w_i/W`. Conditional on `C`,
all visits avoid it with probability

\[
 p_C^N=(1-s_C/W)^N.
 \tag{RP21}
\]

Given avoidance and `W_D=W-s_C>0`, the visits are ordinary iid sites
in `D` with probabilities `w_i/W_D`. This statement includes repeats.
If `W_D=0`, the pure feedback is zero and the conditional experiment
need not be defined.

Fix `0<theta<1` and assume `N>=W`. Couple an infinite iid sequence
in `D` to an independent `L~Poisson(theta W_D)`. Its first `L` visits
form the ordinary Poisson record `Q_theta^D`. Monotonicity of `g_D`
on `D` gives

\[
 E_{\mathrm{iid},D,N}g_D
 \ge E_{Q_\theta^D}g_D-P(L>N).
\]

The tail is uniform in the actual complement:

\[
 P(L>N)\le\tau_\theta(W)
 :=\exp\{-W[\log(1/\theta)-1+\theta]\}.
 \tag{RP22}
\]

Indeed exponential Markov with parameter `log(1/theta)` gives
`exp[-N log(1/theta)+(1-theta)W_D]`, which is at most RP22.
No independence of the component and its retained source mass is
used in this bound.

Combining this coupling with RP1, multiplying by `p_C^N`, and using
RP15--RP16 as before proves

\[
 \boxed{
 \mathcal F_{\rm iid}(N)
 \ge\frac{\theta^2\bar\delta}{8}
     [1-2NM/W-q(b\theta^2/4)-\zeta]
       -\tau_\theta(W).}
 \tag{RP23}
\]

More precisely the missing labelled mass satisfies

\[
 E_Q\left[
    \frac{\theta^2\delta_C}{8}
      -E_{\mathrm{iid},N}\mathcal H(C,A)\right]_+
 \le\frac{\theta^2\bar\delta}{8}
       [2NM/W+q(b\theta^2/4)+\zeta]+\tau_\theta(W).
 \tag{RP24}
\]

Thus arbitrary current labels survive the iid passage too, subject
to the displayed error relative to the total loss budget. The full
observable RP3 was not assumed monotone along an iid prefix: the
avoidance probability was factored first, and only the agreement
feedback inside `D` used prefix monotonicity.

## 8. Original critical cB bounds and the relative Poisson tail

Use the original critical infinite free normalization and a fixed
nonzero compact nonnegative smooth profile. The already paid source
estimates and magnetic continuity give

\[
 M_R\longrightarrow0,\quad M_RW_R\le A_f,\quad
 \eta_R\longrightarrow0,\quad
 B_RW_R^2\eta_R^2\ge3/8.
 \tag{RP25}
\]

In particular `W_R->infinity` because `1=sum_i w_i c_i<=M_RW_R`.
The relative direct-source cost is

\[
 \frac{4M_R^2}{B_R}\le\frac{32A_f^2}{3}\eta_R^2\longrightarrow0.
 \tag{RP26}
\]

The iid tail is also negligible relative to the actual fourth
amplitude, including a hypothetical vanishing-amplitude branch:

\[
 \frac{\tau_\theta(W_R)}{B_R}
 \le\frac83 W_R^2\eta_R^2
       e^{-W_R[\log(1/\theta)-1+\theta]}
 \longrightarrow0.
 \tag{RP27}
\]

First work in each finite free outer graph containing the source
support, keeping the infinite-state coefficients unchanged. Then
`v_H<=1`, `v_H->1`, `K_H->B_R`, and finite source rows are bounded
by the original ones. Also

\[
 K_H\le2v_H^2,\qquad
 b_H\le\sqrt{K_H/12}\le\frac1{\sqrt6}.
 \tag{RP28}
\]

The first inequality follows from `mu_H X^4>=v_H^2`. In RR notation,
`q(r)<=4r` for `r<=1/8`. At Poisson time `t=1`,
`b_H/4<=1/(4sqrt6)<1/8`, so
`q(b_H/4)<=1/sqrt6`. With `N_R=ceil(W_R)` and `theta=1/2`,
`q(b_H/16)<=1/(4sqrt6)`.

RP19 and RP23, followed by the free exhaustion at fixed `R`, now give

\[
 \boxed{
 \begin{aligned}
 \liminf_{R\to\infty}\liminf_{H\uparrow\mathbb Z^3}
     \frac{\mathcal F_{{\rm P},H,R}(1)}{B_R}
 &\ge\frac{1-1/\sqrt6}{16}>\frac1{32},\\
 \liminf_{R\to\infty}\liminf_{H\uparrow\mathbb Z^3}
     \frac{\mathcal F_{{\rm iid},H,R}(\lceil W_R\rceil)}{B_R}
 &\ge\frac{1-1/(4\sqrt6)}{64}>\frac1{128}.
 \end{aligned}}
 \tag{RP29}
\]

For the iid line, `N_R/W_R->1` and RP27 pays
`exp[-(log2-1/2)W_R]` after division by `B_R`. All constants displayed
in RP29 are deliberately nonoptimal. The literal eventual lower
bounds `B_R/32` and `B_R/128` therefore hold for the respective
ordered finite-experiment lower limits. The actual variance-unit
contributions are `v_H mathcal F`, with the same limiting constants.
RP20 additionally gives the Poisson upper limit `B_R/2` at time one.

There is no assertion that a unique infinite-volume complete component
has been constructed. For each fixed `R`, its source and `N_R` are
finite, and all inequalities were proved before taking the outer
free limit. Only then is `R` sent to infinity.

For a current label carrying a fixed positive fraction of
`E_Q delta_C`, RP18 or RP24 gives a corresponding positive multiple
of `B_R` after choosing a sufficiently small fixed comparison time.
The time can depend on that fraction; it does not depend on the
critical scale. Along `B_R->0`, fixed-time `q(b_Rt^2/4)` itself
vanishes, giving the one-sided labelled statement directly with
relative error `O(tM_R)+O(b_Rt^2)+O_f(eta_R^2)` and, for iid visits,
the additional paid tail in RP27.

### A longer clock set by the nearest zero

Retain the actual bounded-source nearest-zero parameter `b_R`, and
fix `0<c<=1/2`. Set `T_R=c/sqrt(b_R)` and
`N_R=ceil(W_R T_R)`. At fixed `R`, finite support gives locally
uniform convergence of the source MGFs under free exhaustion; Hurwitz
at the nearest zero gives `b_H->b_R`. The prescribed `T_R` is therefore
held fixed throughout that outer-volume limit. The zero product gives
`B_R<=6b_R`, so

\[
 T_RM_R\le\sqrt6 c\,\frac{M_R}{\sqrt{B_R}}
 \longrightarrow0,\qquad
 b_RT_R^2=c^2.
 \tag{RP30}
\]

Thus RP19 still pays avoidance at this clock, while
`q(b_RT_R^2/4)<=c^2`. For the iid version, couple the retained-domain
prefix to `Poisson(T_R W_D/2)` instead. The proof of RP22 now bounds
its upper tail by `exp[-(log2-1/2)W_R T_R]`. Since `b_R<=1/sqrt6`,
`T_R` is bounded below by a positive constant depending on `c`;
RP25 pays this tail relative to `B_R/b_R` as well. RP23 consequently
gives, with the same ordered free-exhaustion convention,

\[
 \boxed{
 \begin{aligned}
 \liminf_R\liminf_H
    \frac{\mathcal F_{{\rm P},H,R}(T_R)}{B_R/b_R}
 &\ge\frac{c^2(1-c^2)}{16},\\
 \liminf_R\liminf_H
    \frac{\mathcal F_{{\rm iid},H,R}(\lceil W_RT_R\rceil)}{B_R/b_R}
 &\ge\frac{c^2(1-c^2/4)}{64}.
 \end{aligned}}
 \tag{RP31}
\]

Here the iid comparison uses the general prefix proof of Section 7
with Poisson time `T_R/2`, not the restriction `theta<1` in RP22
as a bound on absolute time. Its mean is at most half the prefix
length. If additionally `b_R` is comparable to `B_R`, RP31 gives
order-one pure feedback after `O(W_R/sqrt(B_R))` ordinary visits.
That comparability is not proved. The resulting normalized time may
diverge; this does not give a fixed-time Binder floor.

## 9. Scope, provenance, and the remaining amplitude problem

The new result is an actual relative lower bridge from soft
interaction pressure to ordinary pins on the original single-component
experiment. Its essential steps are the monotone ratio RP6, its exact
first moment RP11, the deterministic sandwich RP1, and the relative
avoidance payment RP16. The existing square-root error in a proposed
full labelled L1 approximation is not assumed away; this lower
comparison does not require that stronger approximation.

The result is proportional to the original `B_R`, which may still
vanish. It establishes neither a positive Binder floor nor an
order-one fixed-time response. It does not compress a growing deletion
cascade to a bounded number of components, and it does not prove the
fixed pure-power or conformal-limit obligations.

### Consequence for the actual nonlinear pin budget

The companion [pin forcing persistence][FP], FP3--FP17, supplies the
separate pathwise bridge, with its full proof and scope read before
adoption here. For a deterministic list `i_1,...,i_N`, put
`A_j={i_1,...,i_j}` and
`zeta_i(A)=-kappa_(3,mu_(H,A))(X,X,sigma_i)/(1+mu_(H,A)sigma_i)`.
Then its FP14 states

\[
 \boxed{
 \sum_{j=0}^{N-1}\zeta_{i_{j+1}}(A_j)
 \ge vE_Q\mathcal H(C,A_N).}
 \tag{RP32}
\]

Repeated visits have zero increment. The bridge uses a soft single-site
field in the residual current measure: FP10 identifies its next-site
visit mass as the conditional covariance squared plus a nonnegative
magnetization-difference square. First hits of each original component
then pay all sequential regression losses once, leaving RP32.
This is an exact finite-graph statement for every deterministic pin
order, independent of the transport proof above.

Let `mathscr I_R(N)` be the expected sum on the left for ordinary iid
visits, and `mathscr I_R^0(t)` its analogue up to ordinary Poisson
time `t`, as defined in FP16. Its fixed-source exhaustion argument
allows both spin-side quantities to converge before the scale limit.
Combining its FP17 with RP29 gives the joint consequence

\[
 \boxed{
 \begin{aligned}
 \liminf_{R\to\infty}
    \frac{\mathscr I_R(\lceil W_R\rceil)}{B_R}
 &\ge\frac{1-1/(4\sqrt6)}{64}>\frac1{128},\\
 \liminf_{R\to\infty}
    \frac{\mathscr I_R^0(1)}{B_R}
 &\ge\frac{1-1/\sqrt6}{16}>\frac1{32}.
 \end{aligned}}
 \tag{RP33}
\]

This is also the companion's FP20 conclusion. The actual accumulated
nonlinear budget is bounded below using the explicit first-hit bridge,
not by subtracting an absolute regression error from the variance loss.
The same pathwise inequality transfers RP31 at its longer clock.
All of these bounds still scale with `B_R`; they supply no positive
lower bound for that amplitude.

The source ledger is:

- [PP18a][PP] and [IP8][IP]: the exact field-record density and the
  existing stochastic record order. RP7--RP10 reconstruct the required
  full-count and repeated-visit conventions. Their combination with
  the cross-domain agreement ratio is the new use here.
- [PF][PF], read in full at the present baseline, blob
  `0aef095dc8ff875ab2e77bc10085250ece094987`: PF4--PF10 supplies the
  exact hard-pin current identity and its positive interception/
  complement split. Its previous absolute approximation is not used
  as a relative error estimate.
- [RR][RR], published at
  `f76b3397dc11a6b3e66f22441d6054db5b4dd5e0`: RR26 and RR33 supply
  the original-law relative soft-feedback error and the relative
  direct-source cost. The zero product and its scope are inherited
  from the sources recorded there.
- [MC][MC], written in this batch and read in full: MC3--MC4 prove
  the exact mixed row/visit identity by the two-variable original
  component formula; MC13--MC15 pay avoidance under the loss-selected
  law. Only those stated consequences are imported, with no extra
  independence assumption.
- [FP][FP], written in this batch and read in full: FP3--FP17 prove
  the residual single-site identity, its first-hit payment, and the
  exact nonlinear-budget bridge used only in RP32--RP33.
- [Pin evolution](pin-evolution.md), PE12, and the existing critical
  source-row estimates give RP25. No critical exponent or Binder
  floor is added.

[PP]: pin-poissonization.md
[IP]: independent-pin-flow.md
[RR]: relative-complement-response.md
[MC]: mixed-current-budget.md
[FP]: pin-forcing-persistence.md
[PF]: https://github.com/TheorySwampland/ising-model-cache/blob/32083393201365103a4f30769edec0cf21c25e83/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/pin-component-feedback.md
