# Research status — Phase 2, session 4

Updated: 2026-10-29 (UTC). Task: exploration.
Direction: magnetic pressure, finite scale, and ordinary FK boundary screening.
Current mathematical baseline: main 0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12.
Previous unit publication: 0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12.
Concurrent publications were preserved; exact publication parent is recorded
by the commit containing this status.

The complete [ENTRY.md](../ENTRY.md), [problem](../input/problem.md),
input README and direction were read; ENTRY was reread in full for this
continuation. This batch develops a normalized thermal-surplus
certificate for one original current component, an original-graph
bound for repeated FK contacts, and a screening transport potential
with an exact posterior budget. It also localizes the full-box thermal
cost and develops response-weighted record comparisons, while adopting
the concurrently completed ordinary scalar response profile.
This record describes exploratory author derivations, not independent
review, formal verification, or literature novelty.

## 1. Strongest conclusion

**The full Physics Atlas #13 proposition remains open.** The present
frontier is still a uniformly positive nonlinear response at fixed
normalized source time. The earlier potentially vanishing onset bound is
now strengthened to a Binder-proportional response by the adopted
session-3 RP/FP results. The Binder amplitude itself can still vanish.

### Current continuation

[Physical star decimation](../work/current-star-decimation.md),
CDS4--CDS16, integrates two retained original cut edges at each chosen
deleted vertex. The resulting pair interaction has strength
\(\lambda_\beta=\operatorname{arctanh}(\tanh^2\beta)\), and its entire
normalized interpolation is the marginal of a physical subgraph.
The published occurrence-wise mixed-fourth monotonicity of
Camia--Jiang--Newman, including repeated spin slots, then gives
CDS25--CDS28. For the actual free complement \(D=H\setminus C\), put
\[
 \mathfrak S_T(C)=\sum_{x\in C\cap T}
 \max\!\left(\{0\}\cup
 \{2c_u^Dc_v^D-d^H_{uv}:
        u\ne v,\ u,v\in N(x)\cap D\}\right),
 \qquad d^H_{uv}=-\kappa_{4,H}(X,X,\sigma_u,\sigma_v).
\]
Then
\[
 \lambda_\beta\mathfrak S_T(C)
 \le\Delta_C^{\rm sur}\le v-v_D,\qquad
 E_Q\mathfrak S_T\le\frac{K}{2v\lambda_\beta}.
\]
A lower bound for this original-current surplus average transfers to
the original fixed-time magnetic response. It retains the full thermal
covariance after actual complement-row loss, and requires no separate
distinct-cluster or contact-overlap estimate. Its average floor is
still open.

CDS29--CDS33 also settle a limitation of the earlier coarse route:
the original adjacent fourth budget satisfies
\(\mathcal L_T\ge(2/5)\tanh^4\beta\,E_QR_T\). Combining CE's present
coarse exposure constant with the coarse row and path-budget bounds
therefore always gives a nonpositive gain certificate. This is a
failure of that composition of estimates, not of the actual star gain.
The next target retains the thermal cancellation inside
\(\mathfrak S_T\), rather than requiring that unavoidable local
fourth contribution to disappear.

[Contact overlap diagrams](../work/contact-overlap-diagram.md),
OD4--OD22, provides a separate route within KC's distinct-cluster
experiment. Revealing one complete free FK cluster bounds the
two-distinct-cluster product by original weighted three-point
kernels. CE's exact joint-visit formula then pays the actual overlap
budget without factoring it from the random complement:
\[
 E_Q\mathcal O_T\le2\Delta^4\mathcal D_T,\qquad
 K\ge\frac{2v\,a_T^2}{a_T+2\Delta^4\mathcal D_T},
 \quad
 a_T=\frac{\tanh^2\beta}{9}E_QS_T,\quad\Delta=6 .
\]
The explicit \(\mathcal D_T\) uses only original spin correlations,
including their mixed fourth deficits. On a critical positive source
core, \(\mathcal D_{T_R}\le C_f\chi_R(1+\log R)\).
A retained first-contact fraction would consequently give only
\(B_R\ge c_f\chi_R^3/[R^6(1+\log R)]\) from this estimate.
The first-contact fraction is not paid here, and even at
\(\chi_R\asymp R^2\) this bound is not a uniform Binder floor.
OD27--OD30 isolate a stronger weighted three-point premise that
would improve the diagram. The corresponding FK triangle inequality
is not imported from its Bernoulli counterpart.

[Screening transport potential](../work/screening-transport-potential.md),
ST3--ST11, keeps the nonnegative difference between the actual
screened wired mean and the calibrated physical mean as a potential.
Its increments telescope, so arbitrary further screens pay only an
initial formation cost. Along the actual fixed-terminal avoidance
posterior, the bias itself is a nonnegative supermartingale, with
an exact nonnegative response integral paid by its initial value.
The spatial and entropy estimates retain the actual shrinking free
covariance reference and hold at bounded revealed-mark stopping times.
A two-site physical example in ST12 shows why the same bias need not
be monotone along a deterministic soft-screen line.

ST13--ST15 sharpen the thermal conclusion over **all internal edges**
of the ordinary \(B_{2R}\) box. For \(f=\mathbf1_{B_R}\), unchanged
exterior coupling \(\beta_c\), internal \(0\le J_e\le\beta_c\), and
\(0\le r_e\le1\),
\[
 0\le\Lambda_{J,r}^{f}(t)-\sum_e r_e\mathcal R_{J,e}(t)
 \le CtV_R\left[
   \langle\sigma_0\rangle_{B_\ell,\beta_c}^{+}
       +\frac{\ell+1}{R^{1/3}}\right].
\]
Taking \(\ell=\lfloor R^{1/6}\rfloor\) makes the direct bridge term
\(o(tV_R)\), uniformly through those cooling profiles and all \(t\ge0\).
The boundary strip uses the already adopted reflected variance lower
bound and pointwise infrared/MMS upper bound. The remaining possible
volume-order cost is TF's nonnegative alternative-connection sum
\(\sum r_e\mathcal R_e\). No comparison of that sum with the paid
posterior bias drift, and no ordinary starting-mean bound, is proved.

[Ordinary pin asymptotics](https://github.com/ACACIA0047/ising-model-cache/blob/d114c32127d690f96d907e514caf86b5c4925922/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/ordinary-pin-asymptotics.md)
was published concurrently by session 6. Its full proof is adopted:
OA3--OA4 compare the ordinary independent Poisson and iid nonlinear
profiles with the actual magnetic profile, with error
\(o(B_Rt)\) for rates and \(o(B_Rt^2)\) for cumulative mass,
uniformly on each fixed normalized window and down to time zero.
This holds for the full critical family. On a branch \(B_R\to0\),
OA5 gives \(r_R(t)\sim B_Rt\) and
\(\mathscr I_R^0(t)\sim B_Rt^2/2\). No additional
positive-density premise is needed for these scalar statements.

[Response-weighted profile](../work/response-weighted-profile.md)
retains a stronger object in WP34/WP44: time, the full ordinary or
actual count history through the selected time, and the common
terminal pinned three-mark kernel.
A two-layer ferromagnetic calculation bounds the full record
likelihood in \(L^2\). A residual-current identity gives a one-pin
third-cumulant modulus without a logarithm. Together they pay
absolute response-weighted variation whenever
\(M_Rb_{s,R}/B_R\to0\), in addition to the already paid
\(M_R\to0\) and \(M_R^2/B_R\to0\).
The critical source bounds pay that extra criterion on each
fixed-threshold MD good set; for every prescribed lower dyadic
density below \(2/3\), one such set is available.
This retained-record comparison does not require \(B_R\to0\).
That additional assumption is used only for the linear scalar
profile and the rescaled selected-time density \(2u\,du\).
The entrywise posterior generator WP35--WP39 separately pays
projection from the actual terminal record to the magnetic
three-mark law. Its integrated leakage is at most
\(M_RB_Rt^3+M_R^2t^2\); divided by \(B_Rt^2\), it vanishes
on every scale without the extra overlap condition or Binder
vanishing. The ordinary-record comparison still needs its stated
criterion. Neither step identifies IC's zero-field four-mark tensor
over a fixed window.

### Retained results and their updated scope

For **one unchanged original sourced-plus-vacuum current component**,
[current exposure](../work/current-exposure-budget.md) proves that a fixed
local current modification leaves two specified neighboring vertices in
the actual free complement while retaining the central current visit.
Its cost is a strictly positive model constant, and the marked-endpoint
exception has weighted cost \(O(M_R^2)\). The exposed original-row
reference therefore retains a fixed fraction of \(\chi_R^2/R^3\).
A new joint-visit identity gives a second-moment bound and hence a fixed
positive probability at that scale, for every large \(R\). On the
previously paid dyadic sets of any lower density below \(2/3\), the
exposed reference has a fixed positive threshold. Thus the **exposure
premise is paid**. CE11--CE28 separately charge free-row loss to an
original adjacent fourth-deficit budget. CDS now identifies the
unavoidable local part of that budget and supplies the sharper
thermal-surplus target. OD bounds repeated contacts by an original
diagram; the retained first-contact fraction remains open.
Current exposure alone is not FK contact.

[Screening concentration and cancellation](../work/screening-concentration-and-cancellation.md)
pays a **positive adjacent complementary-energy fraction** at every
screening and avoidance base. If \(a_e=I_xI_y\),
\(b_e=\mathbf1_{\{x,y\notin C\}}G_{D\setminus C}(x,y)\), and
\(\Delta a_e\) is its loss under further nonnegative screening, then
\[
 E_{\rm new}b_e-E_{\rm base}b_e
 \ge\tanh(J_e)\,
 \frac{P_{\rm base}(I_x=I_y=0)}{1-E_{\rm base}a_e}
 \,\Delta a_e .
\]
Physical edge closing pays a uniform conditional-vacancy floor. In an
ordinary critical \(B_{2R}\) box, the fraction for edges in \(B_R\)
approaches \(\tanh\beta_c\), uniformly through added screening and
avoidance. CC10 improves the actual thermal upper-bound constant.
ST15 now pays the direct bridge term at a smaller spatial order;
the alternative-connection remainder and bounded coherent boundary
mean remain missing.

The same note proves a centered convex-order comparison of the physical
plus-cluster mass with its spin source, including arbitrary negative
fields and hard minus pins. Its sub-Gaussian consequence transfers to
the genuine screened wired-set law with entropy cost
\(\kappa\le\min\{\ell,\ell^2/8\}\), where
\(\ell=\log\mathcal R_D(p)\). In particular its variance cost is
\(1+2\sqrt\kappa+2\kappa=O(1+\ell)\), replacing SC's exponential
formation cost when the latter is large. Under the actual
terminal-avoidance posterior, CC22--CC24 give simultaneous conditional
bounds and stopped centered tails and moments, with expected quadratic
cost at most \(V_f(1+\sqrt2T\sqrt{V_w}+T^2V_w)\).
No division by the avoidance probability or visited-site count occurs.
These are fluctuation bounds about physical or posterior means.

[Early marked current](../work/early-marked-current.md) removes regression
only at direct-hit stops in an exact observed-pair current lift. It
retains the full original current, complete iid input, selected index,
three source marks, times and exponential coordinate. The difference
from terminal-avoiding complement feedback is negligible **relative to
the possibly vanishing early nonlinear mass** throughout
\(b_RT_R^2\le c^2\), \(0<c\le1/2\), including
\(T_R=c/\sqrt{b_R}\). This construction and full relative comparison
are shared with the directly overlapping concurrent session-3
marked-pin-lift at 48c9ff93; its sharper production estimate is credited
in EM. Consequences include a matching \(B_RT_R^2/2\) upper bound,
quadratic selected-time bounds, tightness of \(s_C/M_R\), and an L1
approximation to the retained exponential coordinate. That coordinate
is biased by early selection. In the smaller window \(b_RT_R^2\to0\),
the selected current and the original deletion-loss-weighted current
law mutually dominate each other up to constants and vanishing measure
errors. Its pair marginal is the original fourth-deficit pair law.
Neither a fresh product record law nor a uniform Binder floor follows.

[Initial response clocks](../work/initial-response-clocks.md) distinguishes
these clocks at their earliest times. For every \(W_Rt_R\to0\), the
formation-curvature CDF is asymptotic to **three times** the total
covariance-drop CDF; the pure nonlinear and magnetic CDFs are smaller
at this order. Nevertheless the exact nonlinear initial curvature is
asymptotic to \(B_R\), and its second-visit four-mark law tends in total
variation to the original normalized fourth-deficit tensor. Session 6's
new UP upper rate now pays the relative remainder on every microscopic
window \(W_Rt_R\to0\): pure nonlinear mass is asymptotic to
\(B_Rt_R^2/2\), and essentially all of it has exactly one prior visit.
The complete four-mark law and rescaled selected time approach in TV
the fourth-deficit law at the same scale times \(2u\,du\) on \([0,1]\).
Repeated
positions are retained. This is a shrinking-window result, not an
identification over growing horizons.

IC21 also identifies the initial derivatives in session 6's exact
formation-clock reverse-entropy bridge. The adopted RC and new UP
theorems give two-sided bounded-window comparisons between ordinary
pure nonlinear and magnetic response densities. The formation-clock
density still has only the lower comparison near zero: its nonzero
initial regression slope precludes the analogous magnetic upper bound.

The preceding whole-time results remain in force at their stated scopes.

For both the actual magnetic response and the independent nonlinear
response, the conditional source variance selected by response tends
to Uniform[0,1]. Each selected pair's conditional covariance divided
by its original two-point function has the same limit, jointly with
the original source-weighted pair law. An uncontracted ghost inequality
pays squared relative jumps even when that original covariance is small;
monotone covariance potentials pay the actual selection term. In the
independent experiment, the level is close in an explicit coupling to
FC's uniform threshold, retaining the complete iid input history and
pair. This is convergence of levels, not total variation from an atomic
level law to a continuous uniform law, or a bound on the selected time.
See [response-covariance-level](../work/response-covariance-level.md),
CL10--CL28.

An exact stopping construction now samples one original sourced-plus-
vacuum current component, the entire ordinary iid list, and an
exponential threshold independently. The unchanged complement
likelihood determines the selected visit; averaging the original
component gives the total conditional-covariance-drop law. Literal
positive thinning gives compensated nonlinear response. The cumulative
complement magnetization deficit and its predictable source-weighted
version approach that same exponential threshold in an explicit
whole-time L1 coupling. The clock rate has an exact positive physical
cut-edge representation. These are [current-survival-clock](../work/current-survival-clock.md),
CS5--CS25, and retain the actual random complement and source weights.

The stopping count has a more specific late-tail structure. With
\(Y=W_Rs_C/v\) and \(Z=vJ/W_R^2\), its exact identity is
\(E(YZ)=p_{\rm direct}\), where \(p_{\rm direct}\to0\), whereas
\(1\le EZ\le2\). The finite old weighted-clock theorem makes \(Y\)
near zero rare under the original component law. Such rare small-source
components nevertheless carry essentially the whole count mean;
inverse source mass is not uniformly integrable at zero. For every
\(0<q<1\), \(E[(J/W_R^2)^q]\to0\), with an explicit rate. Domination
transfers these fractional bounds to independent nonlinear response
and FC, without transferring a first-moment lower bound by total
variation. No \(O(W_R)\) count capture follows. See CS26--CS40.

For an ordinary physical FK box, the exact calibration
\(p_x=1-e^{-h_x}\), \(u_x=\operatorname{arctanh}p_x\) compares negative
screening to a physical negative spin field. Its remaining density
factor is the free formation polynomial
\(\mathcal R_D(p)=\mu_D\prod_x(1+p_x\sigma_x)\), bounded by
\(\exp(\sum_{x<y}p_xp_yG_D(x,y))\). This pays variances at nonzero
screening bases and after actual hard avoidance. Under independent
Poisson marks conditioned on terminal avoidance, the corresponding
conditional formation cost is a nonnegative supermartingale. It pays
the covariance cost throughout every fixed normalized time window and
at bounded revelation stopping times, without dividing by the
avoidance probability. CC now improves the cost logarithmically and
pays a positive complementary-energy fraction; an ordinary wired-mean
bound and scale-improving thermal saving remain open. See
[screened-cluster-susceptibility](../work/screened-cluster-susceptibility.md),
SC4--SC35.

For deletion of one unchanged original current component \(C\), a
normalized FK comparison retains actual cut-edge merging of distinct
free clusters in \(D=H\setminus C\). Even singleton connectors in \(C\)
give a sufficient certificate, so this route needs no lower bound on
\(C\)'s internal susceptibility. The missing first-contact mass splits
exactly into exposure, free-row, and cluster-separation deficits;
repeated contacts have a separate quadratic budget. The original row
reference is comparable to \(\chi_R^2/R^3\). Session 6's newly read
MD2/MD23 pays a fixed positive reference on dyadic sets of every
prescribed lower density below \(2/3\). CE now pays exposure; retained
free rows, distinct-cluster separation and overlap remain unpaid. See
[fk-cut-contact](../work/fk-cut-contact.md), KC8--KC35.

The preceding batch adopted session-3 PO29's finite-scale lower bound
\[
 \mathscr I_R(\lceil W_R\rceil)
 \ge c_f\min\{B_R^{5/4},B_R^{5/2}/M_R^2\}
\]
for the pure compensated nonlinear iid response. This transfers to
the current stopping lift by literal thinning. The new elementary
comparison FC35 proves \(\Delta\psi_{ij}\ge\frac14\Delta C_{ij}\)
pointwise, since the frozen denominator plus covariance is
\(4\mu_A(\sigma_i=\sigma_j=+)\le4\). Thus FC36 preserves PO's
small early signal as well, without an absolute-error subtraction.
The new RP/FP adoption strengthens that onset to \(cB_R\), including
pure nonlinear response, and extends to the nearest-zero window.
FC36 transfers the stronger signal without subtracting an absolute TV
error. Its possible decay with \(R\) remains the amplitude gap.

The previous whole-time birth-compensator removal, separated pin-free
response neighborhoods, critical local backgrounds, and physical
thermal upper bound remain in force. The FC stopping law's exact
mean and its rare late tail also remain unchanged. None is asserted
to identify the complete actual and independent record laws or to
bound the coherent ordinary boundary load.

Previously adopted concurrency: session 3's complete
[independent-pin-flow at c2dee357](https://github.com/ACACIA0047/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/independent-pin-flow.md)
was read in full when it reached main during an earlier publication.
The independent generator, whole-time budget, stochastic sandwich,
growing horizon, observed-pair marginal, Gamma clock and uniform DSS
kernel bound are **shared concurrent results**. Its sharper all-time
regression bound `e_R=(2A_f+1)eta_R` is adopted. Its complete iid-history
TV estimate and finite-prefix theorem are stronger additional scopes.
This unit further pays the Schur-slack consequence, the Hellinger
improvement of the marked-response window, the birth-compensator error,
and the physical-boundary regression, geometry and thermal statements.

For the real exterior neighbor layer, critical continuity makes the
sum of squared mean increments vanish in **every complete pin ordering**.
Thus the already proved ordinary-plus variance deficit on the stated
positive-density scales is exhausted, up to a vanishing error, by the
compensated third-cumulant terms. This sequential regression statement
does not make the full-boundary Gaussian predictor energy vanish. A
sparse actual exterior face also realizes a fixed variance decrease at
normalized source cost `sqrt(R^3/chi_R)`, improving the previous annular
cost but still diverging. No positive Binder floor or upper boundary
mean bound follows.

In an earlier publication, session 3's concurrent
[pin-poissonization at 15b515e7](https://github.com/ACACIA0047/ising-model-cache/blob/15b515e7baef229dc48c925aa722bb5cb84227ca/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-poissonization.md)
was read in full. It proves the stronger complete-record entropy and
full-spin total-variation realization for an explicit independent pin
law, and a scalar conditional distribution flow on compact time intervals.
Independent-pin realizability is therefore a shared concurrent result.
The own-unit note credits and transfers that theorem to its probability
convention; its direct field-norm costs and geometric response split
remain separately derived.

At every bounded normalized magnetic time, independent plus pins with
probabilities \(\tanh(tw_i)\) reproduce the actual tilted field law with
a paid error \(O(t^2\rho_R)\) in a fixed negative Hermite Wasserstein norm,
where \(\rho_R=\sqrt{\chi_R/R^3}\le CR^{-1/2}\).
A common independent pin process reproduces the full field distribution
flow in Wasserstein distance, uniformly on compact time intervals in
probability. Both their Gaussian regression loss and their
direct interception of the original sourced current component vanish.
Any surviving fixed-time variance loss is therefore carried by the
collective conditional feedback terms isolated below.

The physical wired-cluster law's former averaged energy-sign gap is
closed: conditional energy is the projection of an increasing full-FK
connection event. An exact Russo remainder is nonnegative. A
near-critical criterion valid for every random complement and a bounded
local surgery now permit internal-bond cooling with physical exterior
couplings fixed. The certified interval has width of order `1/chi_(4R)`;
its displayed normalized response budget tends to zero. The new upper
response is paid in TU2--TU5 and CC10 now improves it by a positive
adjacent cancellation fraction. A scale-improving saving or a smaller
cooling region remains unpaid.

For original sourced current components, the independent pin likelihood
now self-averages jointly with the retained component on compact time
intervals. The direct source-removal part of its deletion pressure has
expected cost at most `t^2 M_R^2`. The surviving fixed-time variance
deficit is therefore the positive physical interaction-cut pressure,
up to that paid error. DG gives a sufficient two-point certificate;
the newer KC certificate replaces its internal-susceptibility premise
by actual distinct-cluster contact and overlap conditions. A positive
original-current average of either certificate remains open.
No non-Gaussian tangent, nonzero pressure tangent, fixed pure-power
normalization, full-sequence limit, or complete Möbius covariance is
claimed unconditionally.

Earlier selection and pressure results remain in force. Session 3's
concurrent posterior-martingale theorem already exhausts the full
integrated nonlinear response and pays selection over all time; this
unit's pointwise generator comparison and exterior pressure window are
separate interfaces. The source-time localization and coherent boundary
load remain the central missing estimates.

Keep the original normalization throughout:

\[
V_R=\operatorname{Var}_{\mu}(S_{B_R}),\qquad
m_R=\mathbb E_{B_{2R},+}S_{B_R},\qquad
u_R=m_R/\sqrt{V_R}.
\]

Here `mu` is the infinite-volume critical free state. The plus measure
is the ordinary box law; there is no extra fixed-plus inner shell.

### Current batch

| Result | Status and exact scope | Derivation |
| --- | --- | --- |
| Positive thermal-surplus compression | Integrating one physical two-edge star per chosen deleted vertex gives a normalized simultaneous pair path. Occurrence-wise fourth-deficit order bounds its entire cancellation by the original graph. A positive surplus after actual free-row loss can be summed without a separate overlap denominator. Its original-current average floor remains open. The coarse adjacent-budget composition is proved nonpositive. | [current-star-decimation.md](../work/current-star-decimation.md), CDS25--CDS33 |
| Original-graph contact-overlap bound | Reveal a complete free FK cluster before bounding the second cluster; combine with CE's exact joint visit law. This pays the actual quadratic contact budget by an explicit original spin diagram. The critical diagram is at most \(C\chi_R(1+\log R)\); a retained first-contact premise is still needed, and this bound gives no uniform Binder floor. | [contact-overlap-diagram.md](../work/contact-overlap-diagram.md), OD4--OD30 |
| Screening transport and posterior bias budget | Mean increments telescope through the calibrated physical bias, giving long-screen entropy with an initial formation cost. In the actual fixed-terminal avoidance posterior, the bias is a nonnegative supermartingale and pays an explicit positive response integral at revealed stopping times. | [screening-transport-potential.md](../work/screening-transport-potential.md), ST3--ST12 |
| Full-box direct bridge term is smaller than the variance budget | With exterior couplings fixed, all internal cooling profiles in the stated range satisfy direct bridge cost \(o(tV_R)\), uniformly for \(t\ge0\). The remaining possible volume-order term is exactly the nonnegative alternative-connection sum. No ordinary mean or remainder bound follows. | screening-transport-potential, ST13--ST15 |
| Response-weighted full-record comparison | A full-record likelihood \(L^2\) estimate and a one-pin third-cumulant modulus pay absolute response-weighted variation with the terminal three-mark kernel when \(M_Rb_{s,R}/B_R\to0\). This criterion is paid on each fixed-threshold MD good set without assuming \(B_R\to0\). The actual terminal-record to magnetic three-mark projection is separately paid on every scale. | [response-weighted-profile.md](../work/response-weighted-profile.md), WP11--WP18, WP34--WP49 |
| Adopted all-scale ordinary scalar profile | Session 6's OA3--OA5 identifies ordinary Poisson/iid nonlinear response with the actual magnetic profile on every bounded normalized window, relatively to the Binder mass. On a vanishing-Binder branch the rate is \((1+o(1))B_Rt\). This concurrent result supersedes the weaker scalar criterion explored here. | [ordinary-pin-asymptotics.md](https://github.com/ACACIA0047/ising-model-cache/blob/d114c32127d690f96d907e514caf86b5c4925922/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/ordinary-pin-asymptotics.md), OA3--OA5 |

### Retained exposure, concentration and early marked batch

| Result | Status and exact scope | Derivation |
| --- | --- | --- |
| Fixed-probability exposed contact reference | Local modification of the original two full currents pays simultaneous central visitation and two surviving neighbors, with an \(O(M_R^2)\) endpoint cost. A joint-visit identity and second moment give a fixed positive probability of exposed original-row mass of order \(\chi_R^2/R^3\). Exposure is paid; induced free-row retention, distinct free-FK-cluster separation and overlap remain open. | [current-exposure-budget.md](../work/current-exposure-budget.md), CE8--CE28 |
| Adjacent complementary-energy fraction | Every screening/avoidance base retains at least \(\tanh(J_e)\gamma_e\) of the adjacent wired-pair loss as complementary free-energy gain. Physical edge closing bounds \(\gamma_e>0\); in ordinary critical bulk boxes \(\gamma_e\to1\). The resulting thermal improvement changes a constant, not the spatial volume cost. | [screening-concentration-and-cancellation.md](../work/screening-concentration-and-cancellation.md), CC4--CC10 |
| Logarithmic formation cost and stopped concentration | Physical centered convex order gives a sub-Gaussian wired mass. Exact formation-density entropy costs at most \(\min\{\ell,\ell^2/8\}\); screened variance, tails, further-screening entropy and revealed-history stopped fluctuations have cost \(O(1+\ell)\). The posterior expected variance and squared calibration-mean error grow at most quadratically in the terminal horizon. | screening-concentration-and-cancellation, CC11--CC24 |
| Relative full marked-current early law | A pair-retaining direct-hit lift projects exactly to compensated nonlinear response. Relative distance to terminal-avoiding complement feedback vanishes through \(b_RT_R^2\le c^2\), even when the Binder amplitude vanishes. This theorem is concurrent with session 3's ML, whose sharper estimate is credited. Matching upper mass, selected-time bounds, source-occupation tightness and the retained clock are proved; smaller-root windows compare to the original deletion-loss-weighted current. | [early-marked-current.md](../work/early-marked-current.md), EM4--EM43; concurrent ML/PM at 48c9ff93 |
| Distinct microscopic clocks and complete marked microscopic response | At \(W_Rt_R\to0\), formation probability is asymptotic to three times total covariance-drop probability. Pure nonlinear mass is asymptotic to \(B_Rt_R^2/2\); the complete four-mark law and rescaled response time approach in TV the original fourth-deficit law at the same scale times \(2u\,du\). The new adopted UP upper rate pays the remainder beyond exactly one prior visit. Whole-time TV alone would not pay that relative comparison. | [initial-response-clocks.md](../work/initial-response-clocks.md), IC7--IC25; concurrent RC/UP inputs |

### Retained covariance-level, current-clock and contact batch

| Result | Status and exact scope | Derivation |
| --- | --- | --- |
| Uniform response-selected covariance levels | Conditional source variance and every pair ratio \(C_{ij}^A/G_{ij}\) tend to Uniform[0,1] under both actual magnetic and independent nonlinear response. Pair tests retain the original weighted two-point law. Relative squared jumps and actual selection are paid. In the independent experiment the level couples to FC's uniform threshold with the full iid history retained. No total variation to a continuous level or independence among the three levels is claimed. | [response-covariance-level.md](../work/response-covariance-level.md), CL10--CL28 |
| Original-current stopping lift and an exponential interaction clock | One original current component, the entire iid list, and an exponential threshold have an exact initial product law. The unchanged complement likelihood gives the total covariance-drop stopping law; nonlinear response is literal thinning. Accumulated actual complement magnetization deficits, including the predictable version, approach the threshold in L1. The rate has a positive physical cut-edge formula. | [current-survival-clock.md](../work/current-survival-clock.md), CS5--CS25 |
| Rare components carry the count mean; fractional moments vanish | For \(Y=Ws_C/v\) and \(Z=vJ/W^2\), \(E(YZ)=p_{\rm direct}\to0\) and \(1\le EZ\le2\). The finite old WC bound \(Q(Y\le\epsilon)\le e\epsilon\) makes the count-carrying component event rare. Every \(0<q<1\) fractional count moment at scale \(W_R^2\) vanishes; transfer uses domination and exact tails. No first-moment lower bound is transferred to thinned laws. | current-survival-clock, CS26--CS40; finite old WC1--WC9 explicitly adopted |
| Conditional FK fluctuations paid by formation cost | \(\operatorname{Var}_{\psi_{A,h}}W_f\le\mathcal R_D(p^{A,h})C_{D\setminus A}(f,f)\), with \(\mathcal R_D(p)\le\exp(\sum_{x<y}p_xp_yG_D(x,y))\). Physical one-site bases retain the sharper spatial mixed kernel. Under terminal-avoidance conditioning, the revealed formation cost is a nonnegative supermartingale, paying all bounded revelation stopping times on a fixed horizon. | [screened-cluster-susceptibility.md](../work/screened-cluster-susceptibility.md), SC4--SC35 |
| Local cut contacts and a paid positive-density reference | Normalized FK cut domination gives a sufficient singleton-contact certificate without an internal-C susceptibility requirement. Three nonnegative deficits isolate the first-contact loss; a quadratic budget pays repeated contacts. The original reference is comparable to \(\chi_R^2/R^3\) and is bounded below on dyadic lower density any \(\delta<2/3\) by adopted MD2/MD23. CE now pays exposure; free-row retention, cluster separation and overlap remain premises. | [fk-cut-contact.md](../work/fk-cut-contact.md), KC8--KC35 |
| Exact transfer of the new finite-scale early signal | Pointwise \(\Delta\psi_{ij}\ge\Delta C_{ij}/4\), so \(\Pr_{\widehat{\mathcal C}}(J\le n)\ge\mathscr I(n)/(4\kappa_*)\). This retains the newly adopted PO29 lower bound \(c_f\min\{B_R^{5/4},B_R^{5/2}/M_R^2\}\) within \(\lceil W_R\rceil\) visits without subtracting a TV error. The current lift inherits it directly by thinning. The new RP/FP adoption improves the transferred bound to \(cB_R\); uniform positive amplitude remains open. | [iid-formation-curvature.md](../work/iid-formation-curvature.md), FC35--FC36; concurrent PO29 at f76b3397 |

### Retained whole-time compensator and formation batch

| Result | Status and exact scope | Derivation |
| --- | --- | --- |
| Whole-time independent compensator removal | Weighted single-pin continuity and the actual pin probabilities pay a bad response mass `eta_R+20 card(B_r) W_R^2 max(w_R) sqrt(log(eW_R))`. For `r=R^alpha`, `0<alpha<1/6`, this vanishes by the adopted `chi_R>=cR^(4/3)`. Pin-free DLR then removes `1/(1+m_i^A)` with error at most that mass plus the ordinary plus-box magnetization. The uncompensated integrated response tends to one. | [response-site-isolation.md](../work/response-site-isolation.md), RI11--RI27 |
| Three response pairs and isolated local backgrounds | All three normalized pair marginals recover `w_iw_j G_ij`. Under both independent and actual magnetic responses the marks have separated growing pin-free neighborhoods. For each fixed finite spin set, their conditional Gibbs backgrounds converge in TV to three independent critical local laws. No full actual/independent record comparison or unbounded insertion transfer is claimed. | response-site-isolation, RI28--RI31 |
| Exact iid-history curvature stopping experiment | The positive drops of `log(1+C_ij^A/[(1+m_i^A)(1+m_j^A)])` define a genuine quantile stopping time. The complete iid history and observed pair are exactly independent; the selected index and arriving mark retain their dependence. Full marked variation from compensated independent response is at most `b_R/2+(10A_f+3)eta_R`; RI extends this to the uncompensated response. | [iid-formation-curvature.md](../work/iid-formation-curvature.md), FC11--FC24; response-site-isolation Section 7 |
| Exact formation-energy count moments and their limitation | `EJ=W_R^2 log(2)/kappa_*` and `E[J(J+1)]=-2W_R^2 log mu(sigma_S=+)/kappa_*`. Almost all probability lies before the known `o(W_R^2)` prefix, while a vanishing tail carries the leading first moment and has probability at least `c/chi_R`. These unbounded moments do not transfer merely by TV and cannot pay `O(W_R)`-visit capture. | iid-formation-curvature, FC25--FC34 |
| Actual upper thermal response, including complete internal cuts | BHK conditional-cluster association plus a proved negative-vertex-tilt induction gives `m_g-E_t W_g <=t Cov_free(F,G)`. The exact Russo identity then gives `-D_r log Q <=2t sum_e r_e[b_f(x)+b_f(y)]`, without inverse couplings. Physical exterior bonds remain fixed. Full internal cooling in `B_(2R)` has upper cost `96 delta t V_R`; CC pays a positive adjacent fraction; scale-improving cancellation and the boundary-load bound remain open. | [thermal-source-comparison.md](../work/thermal-source-comparison.md), TU2--TU5, TU6--TU19, TU24--TU27 |
| Two-channel certificate for free interaction deletion | With `K=T^T G_C T`, `b=tr(KG_D)`, `a=Cov_D(U,sigma)`, `d=Cov_D(V,sigma)`, `q=Cov_D(U,V)`, the certificate is `[a^T Kd-qb]_+/(1+2b)`. Its maximum is at most `1/4`, lower-bounds the true free-deletion variance by a factor `1/sqrt2`, and gives `J_C(t)>=log(1+k_t certificate)`. A positive original-current average implies fixed-time response; that premise and the required internal-susceptibility scale remain unpaid. | [two-channel-deletion.md](../work/two-channel-deletion.md), DG4--DG30 |

### Retained independent-flow and thermal-sign batch

| Result | Status and exact scope | Derivation |
| --- | --- | --- |
| Shared concurrent independent evolution and near-complete response | Independent rates `w_i` give `-d E_nu v_A/dt=E_nu(K_A^0+a_A^0)` with `K_A^0=sum_i w_i[-kappa_3(X,X,sigma_i)]/(1+m_i^A)`. The all-time sandwich `nu_t <= pi_t <= nu_(2t)` pays a critical horizon `T_R=2W_R sqrt(m_c(W_R max w_R))` carrying `1-o(1)` nonlinear mass. Concurrent session 3 proves the same result and the sharper regression error `e_R=O_f(eta_R)`, adopted as IB20a. | [independent-birth-response.md](../work/independent-birth-response.md), IB3--IB21; concurrent session-3 IP8--IP29 |
| Independent nonlinear Schur slack tends to one | At that same horizon, `E v_A ->0` and `E L_A <=c_beta^(-1) T_R M_R ->0`; the inherited nonnegative slack `1-v_A-L_A` tends to one in probability. The horizon diverges and is not assumed to satisfy the complete-record entropy window. | independent-birth-response, IB22--IB25 |
| Full marked-response comparison with a paid response bias | The shared DSS bound makes the total positive conditional third-response kernel at most 4. The adopted full-path entropy then gives Hellinger squared at most `M T^4/2+b T^3/3`, improving concurrent direct-TV integration's sufficient `M T^5+b T^4` window. Response `L^1` error is at most `(1+sqrt2)` times its square root. Independent compensation costs at most `T^2 b+(2/3)T^3 M`; normalized TV retains its response-mass denominator. Observed-pair and Gamma-count identities are shared with the concurrent unit. | independent-birth-response, IB26--IB30 and RT1--RT14 |
| Physical boundary's sequential regression vanishes | For every complete ordering of actual exterior neighbors, `sum (Delta m)^2 <=M_F u_R <=C m^+_(B_R)(0) ->0`. Independent rate-one births capture the hard-boundary conditional variance by site clock `4 log(R+2)` with `O(R^(-2))` endpoint error. The nonlinear mass is at least the paid boundary deficit minus `o(1)`. This is distinct from the full-boundary Gaussian Schur energy. | independent-birth-response, IBB1--IBB10 |
| A sparse physical face reduces the exterior source cost | At a positive lower density of susceptibility-record radii, `k_R asymp R^3/chi_R` pins on one actual exterior face have uniformly bounded covariance rows. A fixed small field `h` gives a fixed fractional variance loss and normalized source cost `h sqrt(R^3/chi_R)`, with selection parameter at most `h B_*`. Its supplied Gaussian certificate is absorbed by the regression subtraction; method-specific lower costs match its orders. | [sparse-boundary-pins.md](../work/sparse-boundary-pins.md), SBP11--SBP40; inverse-covariance comparison credited to Phase 1 |
| Quenched complement likelihood becomes pure interaction-cut pressure | The adopted PP formation estimate is uniform over induced free complements with original restricted coefficients. It gives joint compact-time control of pin path and original current component. Direct source removal costs at most `T^2 M^2`; the remaining exact cut-edge interpolation is positive and matches the fixed-time variance loss up to `2t^2 M^2`. Response normalization explicitly pays its mass. | [quenched-deletion-pressure.md](../work/quenched-deletion-pressure.md), QD4--QD26 |
| Averaged FK energy sign is closed; physical internal cooling is paid | `q_e(C)=E[1_(x connected y) conditional on C]` gives the averaged sign by original-law FKG. Edge conditioning yields `-partial_(J_e) log Q=(1+tanh J_e)Xi_e+R_e`, `R_e>=0`. Every complement satisfies a near-critical criterion on width `1/(12 chi_(4R))`; local surgery transfers exterior flux into internal bonds while keeping the physical exterior fixed. The certified normalized integral lies between constants times `R^(-3/2)` and `R^(-1/2)`. | [thermal-screening-flow.md](../work/thermal-screening-flow.md), TF5--TF25; the bound is on the certified expression, not an upper bound on actual response |

### Retained independent-pin and boundary batch

| Result | Status and exact scope | Derivation |
| --- | --- | --- |
| Ordinary physical boundary removes a fixed variance fraction | The inherited all-pattern covariance minimum and DLR give \(V(F)-\operatorname{Var}_{\Lambda,+}F\ge \operatorname{Var}(E[F\mid\sigma_{\partial^{\rm ext}\Lambda}])\ge\operatorname{Cov}(F,G_{\rm ext})^2/\operatorname{Var}G_{\rm ext}\). The paid annular covariance gives a fixed fractional loss on a positive lower-density grid. | [ordinary-boundary-variance.md](../work/ordinary-boundary-variance.md), OB8--OB15; universal field-envelope theorem explicitly credited to Phase 1 |
| Finite exterior realization with its full source cost | A field \(3\log(R+2)\) on the actual exterior neighbor layer approximates the hard-plus variance with relative \(O(R^{-1})\) error. A separate credited inverse-covariance construction uses a vanishing per-site field in the exterior annulus. Both have diverging normalized source time; the annular selection parameter also diverges. | ordinary-boundary-variance, OB20--OB31 |
| Independent plus pins approximate the true magnetic field, with concurrent credit | The exact record law dominates independent pins \(q_i=\tanh(tw_i)\); an ordered coupling adds at most \(t^2v\) pins in expectation. Its observable error is at most \(t^2Mv\). In the critical field this gives \(W_{1,\mathcal H}\le Ct^2\rho_R\), every fixed mixed-moment transfer, and a full-field conditional distribution flow uniformly at bounded times. Concurrent session 3 supplies the stronger full-record entropy and full-spin TV theorem, explicitly adopted. | [independent-pins.md](../work/independent-pins.md), IP3--IP29a, IP37--IP40 |
| The surviving pin response is collective | Product concentration and a finite-parity covariance lower bound make the Gaussian Schur loss negligible. The exact current split separately makes direct pin/component interception negligible; the remaining nonnegative complement-likelihood damage matches the actual fixed-time variance loss up to a vanishing error. No lower bound for that damage is assumed. | independent-pins, IP30--IP33; [pin-component-feedback.md](../work/pin-component-feedback.md) |
| Exterior pressure experiment retains its normalization | For \(F=hY_R\), pins of density \(\tanh h\) in radius \(L=\ell R/\sqrt{z_R}\) approximate the actual finite-source field at cost \(C\ell^2m_c(h)\). This is paid when \(\ell^2P(h)/h\to0\); it does not assert pressure capture or permit silently dividing by \(\sqrt{z_R}\). | independent-pins, IP34--IP36; pin-component-feedback for the sharper direct-hit budget |
| Original FK geometry supplies an adjacent thermal score | A weighted bridge/cut pairing identifies the conditional wired-cluster score and its coalescence flux. Lebowitz and size-biased Jensen pay a nonlinear bound on every actual random complement. With all original edges, the critical finite-size criterion gives a score shift at least \(c\sqrt R\) and variance at least \(cR\). Its old averaged-energy gap is now closed by TF5--TF11. | [wired-cluster-score.md](../work/wired-cluster-score.md), WC3--WC19; the all-edge lower bound is not asserted for arbitrary partial cooling |

### Retained selection and spatial-pressure batch

| Result | Status and exact scope | Derivation |
| --- | --- | --- |
| Actual record-selection bound | For `X=sum w_i sigma_i`, `M=max_i Cov(X,sigma_i)` and `tM<1`, the exact reweighted pin law has conditional influence `d_ij<=t w_i G(i,j)`. Its selection term obeys `J_t<=tM[-d E_pi(v_A)/dt]`. | [pin-selection.md](../work/pin-selection.md), PS10--PS24 |
| Growing-time consequence and a more general pointwise interface | The heatbath bound recovers conditional nonlinear response at least `3/4-o(1)` at the old critical times. This consequence overlaps with session 3's stronger new all-time result. The own-unit note also controls a different observed positive source, compares the actual correlated record law to pure births, and pays the exterior-source pressure window. | pin-selection, PS3--PS4, PS26--PS35; concurrent session-3 manuscript explicitly credited |
| Spatially weighted source budget | `Cov(Y_R,sigma_y)<=C_f(V_R/R^3)/(1+abs(y)/R)` retains the actual susceptibility at the observation radius. A source bounded by `Ah` needs physical radius at least `c z_R^(-1/2)` and at least `cR^3 z_R^(-3/2)` sites to capture a fixed homogeneous-response fraction. Arbitrary placements are allowed. | [spatial-pressure-response.md](../work/spatial-pressure-response.md), SP7--SP16 |
| Genuine free-box capture interval | `P_L^free(h)/P(h)<=min(1,C z_R max(1,L/R)^2)`. The first box capturing fraction `eta` has `L_eta>=cR B_R^(-(2-p)/(2p))` on Gaussianizing records, while the already proved LP6 gives `L_eta<=C_eta M(h)^2/P(h)`. | spatial-pressure-response, SP18--SP23; LP6 is credited as prior work |
| Integrated spatial response and an explicit method limit | A finite-volume covariance-response probability has near-pair mass at most `C z_R max(1,L/R)^2/(1-delta_(N,h))`, with its denominator paid by LP6. For `p<8/5`, every capturing radius is outside the sufficient source window of the existing volume-envelope Gaussian estimate. | spatial-pressure-response, SP24--SP31; no assertion that the actual observation is non-Gaussian outside that window |
| Thermal cancellation remains a localized problem | An exact zero-field ghost identity retains `Omega_r=sum_(x~y) r_xy[-kappa_3(F,sigma_x,sigma_y)]`. Broad annular mixed-deficit lower bounds do not control this adjacent-pair sum. Recent FK connection inequalities do not supply a wired-to-free comparison. | [thermal-compensation.md](../work/thermal-compensation.md), TC20--TC23 |

### Retained second-batch results

| Result | Status and exact scope | Derivation |
| --- | --- | --- |
| Mixed-source response lower bound, with prior attribution | For finite nonnegative coefficient sources, `C=Cov(F,G)>0`, `D=-kappa(F,G,G,G)`, the original zero-field response obeys `m_F(t)>=Ct/(1+Dt^2/(6C))` for every `t>0`. This exact analytic theorem already appears in old unit 3.3.6's B41, MC3 and MC11--MC13. | [mixed-source-response.md](../work/mixed-source-response.md), now with the complete fixed-commit prior reference |
| Boundary cap forces an interaction deficit | If `F` is inside a box and `G` outside, `M=E_plus F` gives `D>=3 C^3/(2M^2)`. The full fourth deficit of `F+G` is at least `6 C^3/M^2`, or `12 C^3/M^2` for the symmetric translated-block experiment. | mixed-source-response; [boundary-cumulant.md](../work/boundary-cumulant.md) retains an elementary scalar Lee--Yang route with coefficient `32/9` |
| Annular covariance is large at a positive density of radii | On the specified factor-64 grid, an actual finite exterior annulus has `Cov(S_R,G_R)>V_R` on lower index density at least `0.2236`, with an explicit finite-prefix error. It uses `V_R>=cR^(13/3)` and a block tiling. | [annular-variance.md](../work/annular-variance.md), AV9--AV15 |
| Direct boundary-to-Binder transfer | On those same radii one fixed smooth bump has Binder deficit at least `c/(1+u_R)^2`. A bounded prefix-liminf average of `log(1+u_R)` supplies a positive Binder floor on an unbounded set and a non-Gaussian variance-normalized field tangent. The average is still a premise. | AV19--AV24; session-3 FI2--FI9 for the adopted field interface |
| Finite pressure--Binder comparison | At any `p`-pressure record, `1<p<2`, `z_R=h^2 Var(M_R(f)) <= C B_R^((2-p)/p)`. Repeated source marks pay the growing source used in the proof. It gives whole-field collapse rates and the same-scale separated-current estimate. | [pressure-binder.md](../work/pressure-binder.md), PB7--PB24 |
| Actual finite-source and free-box localization obstruction | Capturing a fixed homogeneous-response fraction requires source charge at least `c B_R^(-(2-p)/p)`. PB's weaker physical-radius exponent `(2-p)/(3p)` is now improved to `(2-p)/(2p)` in SP13/SP22. These remain necessary bounds on a Gaussianizing record family, not a proof that it occurs. | PB30--PB38; spatial-pressure-response |

### Retained first-batch results

| Result | Status and exact scope | Derivation |
| --- | --- | --- |
| Full concentration of ordinary wired mass | For every radius and every real source, `log E exp(lambda(W_R-m_R))<=V_R lambda^2/2`. Applies also to finite nonnegative weighted observations. | [wired-mass.md](../work/wired-mass.md), WM2--WM9 |
| One sparse detection probability determines the mean | For `Q_R(t)=E exp(-tW_R/sqrt(V_R))`, the cost `c_R(t)=-log Q_R(t)/t` lies between `max(0,u_R-t/2)` and `u_R`. It is an independent-mark avoidance probability in the unchanged original FK law. | WM3--WM4, WM11--WM16 |
| Projected Fisher criterion has a converse after fixed smoothing | For noise variance `4V_R`, both a finite boundary-field path and the actual hard exterior-source path have length `u_R/sqrt(5)<=L_R<=10(1+u_R)`. | [boundary-response.md](../work/boundary-response.md), BR1--BR22 |
| Exact plus-pin variance budget | In any ordering of the real outer-layer pins, the sum of squared block-mean increments plus a nonnegative third-cumulant remainder equals the block variance loss. | BR23--BR25 |
| Discrete pressure-record matching | Finite-prefix record counts are explicit on magnetic and spatial grids. Upper density of bounded-`u` scales greater than `1/3` on the magnetic grid, or `1/2` on the spatial grid, suffices for a nonzero non-Gaussian pressure tangent. The boundary-density premise is open. | [pressure-scale.md](../work/pressure-scale.md), PS7--PS22 |
| Averaged boundary criterion | A finite prefix-liminf average of `log(1+u_R)` on the exact spatial dyadic grid suffices; no pointwise bound is required. The average remains unpaid. | PS23--PS30; WM14--WM16 |
| Thermal comparison with the full source cost | A prescribed subcritical cutset gives `m_(2R)(h)<=q m_R(h')+M(h')+chi_R[6 delta m_R(h')-(h'-h)]_+`. The exact mixed energy-spin quotient can replace this coarse error. | [thermal-compensation.md](../work/thermal-compensation.md), TC4--TC15 |
| A specific complete-cut algorithm is too expensive | Universal local GHS compensation of any full separating cut costs at least `cR` in total field. With the adopted reflected-current variance lower bound, its bulk-fluctuation charge is at least `cR^(1/6)`. This excludes that algorithm, not all deformations. | [cut-compensation.md](../work/cut-compensation.md), NC12 onward |
| Original positive-source profile optimization has only a constant gain | `Cov_mu(S_(B_R),sigma_x)<=8V_R/card(B_R)` for every lattice site. Optimizing an interior nonnegative `ell^p` profile improves linear efficiency over uniform source by at most `8^(1/p)`. | NC1--NC9 |

The first batch's pressure-record density result extends an existing
mechanism. Session 2's
[magnetic-scale.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/magnetic-scale.md),
MS7--MS19, already established continuous record occupation and an
intersection with a lower-density noncollapse set. The additions here are
the prescribed discrete grids, finite-prefix certificates, upper-density
boundary matching, endpoint exponent selection, and averaged boundary cost.
Continuous record occupation is not claimed as a new result of this unit.

## 2. The reduced geometric target

Fix a sufficiently large starting index `j_0` and set

\[
r_j=\left\lfloor\frac{2^{j+j_0}}3\right\rfloor.
\]

A sufficient next estimate is

\[
\boxed{
\liminf_{N\to\infty}\frac1N
\sum_{j=1}^N\log(1+u_{r_j})<\infty.
}
\tag{S4-1}
\]

This permits arbitrarily bad individual radii. More generally any
increasing unbounded cost can replace the logarithm if its displayed
average is finite. Markov's inequality supplies sufficiently many
bounded-`u` indices, and the proved record count matches those same
indices to pressure scales. Mere existence of an unrelated good
subsequence is still insufficient.

The first batch's FK result gives two exact alternatives to the same missing bound:
replace each summand by
`E_FK log(1+W_(r_j)/sqrt(V_(r_j)))`, at an additive error at most `1/2`,
or by `log(1-log Q_(r_j)(1))`, at an additive error at most `log(3/2)`.
The probability `Q_R(1)` marks each interior vertex independently with
probability `1-exp(-1/sqrt(V_R))` and asks that no mark belong to an
exterior-connected cluster. These reformulations preserve the original
FK law and the original free-state variance.

If bounded `u` has upper spatial index density `theta>1/2`, the selected
tangent has the explicit source envelope

\[
\log\mathbb E e^{tX(f)}
\le |t|\|f\|_1+8|t|^{p_*}\|f\|_{p_*}^{p_*},\qquad
p_*=\frac{4\theta}{4\theta-1}<2.
\tag{S4-2}
\]

One fixed nonnegative compact smooth bump has an explicit positive
variance, and the adopted finite-mesh Lee--Yang inequality gives a strictly
negative fourth cumulant. All mixed Schwartz moments converge along the
same field subsequence. Removing a covariance contact term additionally
uses the separately identified frozen covariance decomposition. No new
OS, rotation, full-law uniqueness, or special-conformal theorem is supplied
by this conditional statement.

There is now a second route from S4-1 that does not use pressure records.
Let `R_j=r_(6j)` and use the explicit annulus in AV5. The new finite tiling
certificate gives a fixed positive lower density of indices with
`Cov_mu(S_(R_j),G_(R_j))>V_(R_j)`. On them the boundary cumulant theorem
gives a Binder lower bound of order `(1+u_(R_j))^(-2)` for one fixed smooth
source. Nonnegativity of the costs transfers S4-1 to this subgrid; it
does not require taking a liminf along an arbitrary subsequence.

If a prefix average on the subgrid is at most `C`, AV22 bounds the average
Binder deficit below by `c_phi(theta/2)exp(-4C/theta)`, where `theta` is
the proved annular density. This supplies a fixed positive Binder floor
on an unbounded set. The adopted session-3 variance-normalized compactness
then gives a nonzero non-Gaussian field tangent with every mixed Schwartz
moment. Its normalization is adaptive. This argument does not identify
that variance scale with the pressure scale or a fixed pure power.

## 3. Response route and a useful exclusion

Fixed Gaussian smoothing now has a complete quantitative role. The
projected Fisher length with noise `4V_R` has the same boundedness problem
as `u_R`; it introduces no additional path-complexity requirement.
The original `V_R`-noise converse remains unproved. The failure of the
particular Gaussian denominator estimate at that endpoint is not a
counterexample.

The mixed-response theorem acts directly on the original zero-field model.
For an interior nonnegative coefficient source `F` and a finite exterior
one `G`, write `m_F(t)=mu(F exp(tG))/mu(exp(tG))`. Multivariate Lee--Yang
makes this an analytic function with nonnegative real part in the right
half-plane. Its positive representing measure yields

\[
 m_F(t)\ge
 \frac{t\operatorname{Cov}_\mu(F,G)}
 {1+t^2[-\kappa_\mu(F,G,G,G)]/
       [6\operatorname{Cov}_\mu(F,G)]}.
 \tag{S4-3}
\]

Ordinary exterior DLR domination supplies `m_F(t)<=E_plus F` for all
positive `t`; optimizing S4-3 forces the mixed fourth deficit in the
current table. All cumulants and covariances are in the unchanged free
state. The argument does not assume a sign for a positive-field fourth
cumulant or identify a hard-conditioned response record with an Ising law.

For thermal screening, the useful remaining object is

\[
\alpha_R(t)=
\frac{\operatorname{Cov}_{\rho_t}(\sigma_0,E_{B_R})}
     {\operatorname{Cov}_{\rho_t}(\sigma_0,S_{B_{2R}})},
\]

along the precisely specified cooling/source interpolation. Its numerator
is a linear magnetization-covariance term minus a nonnegative summed
third cumulant. The upper GHS estimate discards that cancellation.
The exact weighted error in TC10, or a target-specific positive-source
compensation based on NC10, remains a possible route.

In contrast, the universal prescription
`dot H_x=sum_y(-dot J_xy)m_y` makes every site mean nondecreasing.
Any complete separator has order `R^2` edges, each retaining an endpoint
mean at least order `1/R`. It therefore forces total generated source
at least order `R`. Session 2's boundary-load BL5--BL11, derived from the
published reflected-current inequality, gives `V_R>=cR^(13/3)`. The
normalized charge is consequently at least `cR^(1/6)`.
Changing cut shape, cooling order, or the undeformed positive-source
profile cannot repair this particular loss. Partial cooling and
target-specific compensation are not excluded.

### Actual pin selection is controlled on the critical response window

For a finite nonnegative source `X=sum_i w_i sigma_i`, the exact record
law is `pi_t(A) proportional to B_t(A) mu(sigma_A=+)`, with
`p_i(t)=1-exp(-2tw_i)`. Its spin marginal is precisely the magnetic
tilt by `tX`. Given `A`, the spin law is the actual plus-pin conditional
law `mu_A`; absent records do not assert minus spins.

Session 3 proved the exact positive evolution

\[
-\frac d{dt}\mathbb E_{\pi_t}v_A
=\mathbb E_{\pi_t}K_A+\mathbb E_{\pi_t}a_A+J_t,
\]

where `v_A=Var_(mu_A)X`, `K_A=-kappa_(3,mu_A)(X)`, `a_A` is the
single-pin regression rate, and `J_t=-Cov_(pi_t)(mu_A X,v_A)`.
The new conditional influence bound has column sum at most
`tM`, where `M=max_i Cov_mu(X,sigma_i)`. Rate-one record heatbath
contraction and its reversible covariance identity now prove

\[
J_t\le tM\left(-\frac d{dt}\mathbb E_{\pi_t}v_A\right),
\qquad tM<1.
\tag{S4-4}
\]

Thus both selection and regression integrate to at most `TM Var_mu X`.
For the original variance-normalized profile, session 3's critical
continuity argument supplies `T_R=4W_R eta_R`, `eta_R->0`,
`T_R M_R<=4A_f eta_R`, and actual tilted variance at most `1/4`.
It follows that

\[
\int_0^{T_R}\mathbb E_{\pi_t}
  [-\kappa_{3,\mu_A}(X_R)]\,dt\ge\frac34-8A_f\eta_R.
\tag{S4-5}
\]

This resolves the record-selection alternative in that specific budget.
It leaves the time localization open: the integral need not have a
positive fraction on any fixed bounded interval. The different-observed-
source estimate in PS26 permits external pins, but still needs a genuine
interior variance loss. No plus-boundary mean estimate is implicit.

Before publication, concurrent session 3's
[pin-selection at 51f508d6](https://github.com/ACACIA0047/ising-model-cache/blob/51f508d6adac2c2e2b56461c02457646da5acf4b/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-selection.md)
was read in full. Its PS25--PS35 prove
`r_T+2 integral J <= M F'(T)` for every `T`, without `TM<1`, by a
fixed-terminal posterior martingale and a one-sided record third-moment
bound. Its PS41--PS46 then give complete nonlinear response tending to
one and vanishing full-time regression plus selection cost. This is the
stronger current integrated frontier. Our pointwise bound S4-4 and
correlated pure-birth comparison remain separately proved interfaces;
S4-5 is retained as their scoped consequence, not a new integrated frontier.
The new IB19 below gives the separate independent-birth response law;
its factor `1/(1+m_i^A)` is retained rather than identifying the two
full-time responses.

Combining the two new notes also controls selection for the actual tilt
`X=h S_D`, with `D` any subset of a box of radius
`L=ceil(ell R/sqrt(z_R))>=R`. The error is at most
`epsilon_h=C_f ell^2 P(h)/h`, for both selection and the normalized
regression budget of the original observed profile. Since `P(h)/h->0`,
this allows `ell->infinity` sufficiently slowly. PS31--PS35 prove this
even for an exterior `D`; they do not assert that such a source produces
the missing fixed variance loss or captures a fixed pressure fraction.

### Paid exterior endpoint and independent-pin geometry

The new ordinary boundary result changes the endpoint question. With
the exact annulus from AV5, put \(C_R=\operatorname{Cov}(S_R,G_R)\).
At its paid good radii \(C_R>V_R\), the original-state DLR projection
and the inherited all-plus covariance minimum give
\[
 V_R-\operatorname{Var}_{B_{2R},+}S_R
 \ge\frac{C_R^2}{\operatorname{Var}_\mu G_R}
 \ge\delta_K V_R,\qquad \delta_K>0.
 \tag{S4-6}
\]
The old annular theorem supplies a lower index density greater than
0.22 for these radii. This is a physical boundary endpoint, with no
inner shell and no change in the denominator. The inherited comparison
tests arbitrary signed linear observables; it was adopted only after
the complete Phase-1 Hessian/Schur and posterior proofs were read.

The explicit finite-layer source realizes half of S4-6, but its
normalized time is at least \(cR\log R\). The finite-annulus inverse-
covariance realization has vanishing per-site field and normalized
time of order \(R^{3/2}\); its sufficient selection parameter diverges.
Thus a loss inside the already controlled fixed-time or pressure
window remains an additional geometric estimate.

There is now a paid independent spatial experiment for that estimate.
For \(X_R=\Psi_R(f)\), choose independent
\(q_{R,x}=\tanh(t b_R f(x/R))\), and then condition the original free
state to plus on the chosen sites. The averaged conditional field law
and the actual tilt by \(tX_R\) have Wasserstein distance at most
\(Ct^2\rho_R\) in a common fixed negative Hermite space. Product
tensorization makes the random conditional law concentrate about the
actual tilted law at every bounded source time.

This approximation retains the exact conditional laws and pays their
record weighting. It leads to two nonnegative response decompositions.
For Gaussian regression, let
\(L_A=c_A^{\mathsf T}G_A^{-1}c_A\) and
\(\mathcal S_A=1-\operatorname{Var}_{\mu_A}X_R-L_A\ge0\).
Then, uniformly on bounded time intervals,
\[
 \mathbb E_\nu L_A=O_T(\rho_R),\qquad
 \mathbb E_\nu\mathcal S_A
 =1-\operatorname{Var}_{\mu_{R,t}}X_R
   +O_T\!\left(\rho_R\sqrt{\log(e/\rho_R)}\right).
 \tag{S4-7}
\]
The Schur comparison is inherited. Independent-pin realizability overlaps
with the stronger concurrent full-record result; this note retains its
direct full-field norm, conditional distribution flow and critical errors.

The new independent generator now also supplies its own near-complete
response. With `eta_R=m_c(W_R max_i w_(R,i))`,
`widehat eta_R=m_c(2W_R max_i w_(R,i))`, and
`T_R=2W_R sqrt(eta_R)`, the all-time factor-two stochastic comparison
with the actual magnetic record gives

\[
 E_{\nu_{T_R}}v_A\le\sqrt{\eta_R},\qquad
 \int_0^\infty E_{\nu_t}a_A^0\,dt
 \le e_R=(2A_f+1)\eta_R\longrightarrow0,
 \qquad \int_0^{T_R}E_{\nu_t}K_A^0\,dt\longrightarrow1.
 \tag{S4-9}
\]

Also `T_R M_R ->0`, so `E L_A ->0` and the nonnegative independent
Schur slack tends to one in probability. The full response preserves
the original observed-pair law up to its vanishing regression remainder,
and its count-conditioned time is exactly Gamma with shape `N+1` and
rate `W_R`. Neither statement makes normalized time tight. The DSS
conditional kernel bound `K_A<=4` additionally pays full marked-response
transfer on `M_R T^4+b_R T^3 ->0`; the near-complete horizon is not
shown to lie in that window. Here `b_R=sum_ij w_iw_j G_ij^2`.

The new RI spatial argument has a different scope. Put
`zeta_R=W_R^2 max_i(w_i) sqrt(log(eW_R))`. The weighted single-pin
modulus gives `zeta_R<=C R^(-1/2)sqrt(log(R+2))`, and response-weighted
pin-free balls of radius `R^alpha`, `0<alpha<1/6`, give

\[
 \mathcal E_R:={\int_0^\infty E_{\nu_t}
   \sum_i\frac{w_i m_i^A[-\kappa_{3,\mu_A}(X_R,X_R,\sigma_i)]}
                    {1+m_i^A}\,dt}
 \le\gamma_{\lfloor R^\alpha\rfloor}+\eta_R
       +C_fR^{3\alpha-1/2}\sqrt{\log(R+2)}\longrightarrow0.
 \tag{S4-13}
\]

Hence the uncompensated independent total response is `1-a_R+E_R ->1`.
Its full marked variation from the compensated law is exactly `E_R`.
This does not enlarge the actual/independent entropy window. FC's
positive formation-curvature law is within an additional
`b_R/2+(10A_f+3)eta_R` of the compensated law, on the complete iid
history, selected visit, observed pair, arriving mark and independent
waiting times. Its history-pair marginal is exactly a product.

FC28 gives `EJ=W_R^2 log(2)/kappa_*` and the exact second factorial
moment from `-log mu(sigma_S=+)`. The existing capturing prefix is
`o(W_R^2)`, so the late vanishing tail carries the first moment. Thus
count-moment control is not a route to bounded-time capture without
new distributional information. RI also proves asymptotic symmetry,
all three two-point pair marginals, and the fixed finite-neighborhood
background factorization; no continuum insertion law is inferred.

For the actual physical exterior layer, a simpler telescope gives
the stronger ordering-independent statement

\[
 \sum_{\text{successive boundary pins}}(\Delta m_A)^2
 \le M_R^F u_R\le C E_{B_R,+}\sigma_0\longrightarrow0.
 \tag{S4-10}
\]

Thus the hard-boundary conditional variance deficit is carried by
positive compensated third-cumulant terms up to a vanishing error in
every ordering. Rate-one independent births reach its average conditional
variance within `O(R^(-2))` by site clock `4 log(R+2)`. This is not a
fixed variance-normalized source time and is not the Gaussian Schur
energy of the complete boundary record. The latter is bounded below
on the sparse-face record scales, consistently with S4-10.

The sparse-face construction uses a distinct positive-density set of
backward records of `chi_(64^n)/(64^n)^(7/6)`. It proves the actual
two-dimensional packing needed for `k_R asymp R^3/chi_R` exterior pins
with bounded covariance rows. A fixed small field gives a fixed variance
loss at source cost `sqrt(R^3/chi_R)` and bounded selection parameter.
The full Gaussian covariance certificate is no larger than the
regression subtraction in PS26, so that certificate alone cannot pay
a nonlinear surplus. Its method-specific site and source lower bounds
match the construction; they are not lower bounds on every Ising response.

For the original sourced-plus-vacuum current component, switching gives
a direct-hit loss at most \(tM_R\), with \(M_R=O(\rho_R)\).
The rest of the conditional variance loss is the nonnegative change
in all-plus probabilities on the free complement of the component.
The companion note keeps the exact squared likelihood ratio and uses
finite outer-volume limits; it does not assume that an infinite-volume
complete component is finite. A direct encounter with independent pins
therefore cannot supply a leading fixed-time response. The collective
complement feedback is now resolved into a sharper pressure target.

The adopted PP formation estimate remains uniform in every induced
free complement with the original restricted weights. For an original
source-current component `C`, this gives a joint compact-time comparison
of the actual hard-pin likelihood with `exp(-2 Delta_C(t))`, where
`Delta_C=F_H(tX)-F_(H\C)(tX_(H\C))`. The direct source omission has
expected cost at most `t^2 M_R^2`. If `J_C(t)` instead cools only the
physical edges across the cut of `C`, with source restricted to its
complement and held fixed, the exact positive interpolation gives

\[
 0\le1-\operatorname{Var}_{\mu_t}X_R
       -E_Q[1-e^{-2J_C(t)}]\le2t^2M_R^2.
 \tag{S4-11}
\]

The bounded fixed-time feedback-weighted pin-path law can therefore
be compared with a measure that weights only `C` by this interaction
pressure, leaving the births independent. Normalizing that comparison
still divides by the actual response mass. The open estimate is an
order-one lower interaction-cut pressure at fixed normalized time,
not a direct source-removal or direct pin-hit budget.

The new DG certificate makes one sufficient route explicit. For the
actual induced free graphs `C,D`, split `X_D=U+V+W` with nonnegative
coefficients and retain any original cut matrix `0<=T<=J_(C,D)`.
With `a=Cov_D(U,sigma)`, `d=Cov_D(V,sigma)`, `q=Cov_D(U,V)`,
`K=T^T G_C T`, and `b=tr(KG_D)`, maximize
`[a^T Kd-qb]_+/(1+2b)` to obtain `C_H(C;X)` in `[0,1/4]`.
The cut Wick determinant and positive-source partition function are
both paid, giving `J_C(t)>=log(1+k_t C_H(C;X))`. Therefore

\[
 1-\frac{\operatorname{Var}_{\mu_{tX}}X}{v}
 \ge c_t E_Q\mathfrak C_H(C;X),\qquad
 k_t=\frac{t^2e^{-t^2/2}}{2\sqrt2},\quad
 c_t=4[1-(1+k_t/4)^{-2}]>0.
 \tag{S4-14}
\]

This lower bound needs no source-removal error subtraction. Its
positive-average premise remains open. Moreover the certificate is
at most `min(1/4,C_f rho_R^2 chi_C^max)` on the original lattice;
this particular route needs induced internal susceptibility of order
`R^3/chi_R`. This restricts the certificate, not the actual cut pressure.

For physical FK screening, a separate exact identity pairs opening a
closed edge from the wired cluster into a free cluster with closing the
resulting bridge. Its \(q=2\) weight produces an adjacent coalescence
score \(H_r\). At the original critical couplings and with every physical
edge included,
\[
 -E_tH_1\ge
 \frac{t(N_R-E_tW_R)}
 {\tanh\beta_c(1+\sqrt3\,t\sqrt{V_R})}.
 \tag{S4-8}
\]
The free-complement cluster moment bound making this nonlinear estimate
uniform is proved in the actual random domain. The remaining identity
\(\partial_s\log Q_{J+sr}(t)
 =E_tq_r-Eq_r+E_tH_r\) still contains the conditional energy change.
That energy is not pointwise monotone even for positive-probability
wired sets in the actual critical box, but its averaged sign is now
paid by projecting the full increasing connection event before applying
original-law FKG. Edge conditioning further proves a nonnegative Russo
remainder. With physical exterior couplings held at `beta_c`,

\[
 -\partial_\beta\log Q^{\rm int}_{\beta,R}(t)
 \ge c\frac{tN_R}{1+\sqrt3\,t\sqrt{V_R}},\qquad
 \beta_c-\delta_R\le\beta\le\beta_c,
 \quad \delta_R=\min\{\beta_c/2,(12\chi_{4R})^{-1}\}.
 \tag{S4-12}
\]

The interval criterion is uniform over every possible free complement.
A bounded local surgery transfers each physical exterior cut flux to
an internal cut flux with a favorable screening weight. At
`t=1/sqrt(V_R)`, the full certified interval produces the expression
`N_R/(chi_(4R) sqrt(V_R))`, which tends to zero under the already
adopted variance bounds. This bounds the certificate, not the actual
response. The lower result pays internal cooling of the full box,
not the smaller cooling region in TC4.

The new TU theorem now also bounds the actual upper response. Its
conditional-cluster association argument gives
`m_g-E_t W_g<=t Cov_(D,free,J)(F,G)` for any two nonnegative sources.
Combined with the exact cut flux and conditional-energy decomposition,
this pays every internal edge down to zero coupling:

\[
 0\le\log\frac{Q_{J^-}^f(t)}{Q_{J^+}^f(t)}
 \le2t\sum_{e=xy}(J_e^+-J_e^-)
          [b_f^{J^+}(x)+b_f^{J^+}(y)],\qquad
 b_f^J(x)=\sum_z f_zG_{D,J}^{\rm free}(z,x).
 \tag{S4-15}
\]

The physical exterior is fixed. For full internal box cooling this
is at most `96 delta t V_R`; at `t=lambda/sqrt(V_R)` the upper cost
is `96 delta lambda sqrt(V_R)`. Thus an upper response is now proved,
but a scale-improving adjacent cancellation and a bounded normalized
boundary load remain missing. CC4--CC10 now pays a positive fraction of
TU27's complementary-energy term and improves the upper constant. The
summed spatial volume cost in this display is not removed by CC.
ST15 now improves its direct bridge part to \(o(tV_R)\) over the
full box; the alternative-connection sum retains the unclosed cost.

## 4. Failure record

The present continuation resolves or sharpens five specific limitations:

- CDS31 identifies an unavoidable adjacent hard-spin fourth
  contribution. With CE's explicit coarse exposure constant,
  the composed lower certificate CDS32 is always nonpositive.
  The original thermal surplus CDS27 retains the cancellation
  that this coarse estimate lost; its average lower bound remains
  a viable separate target.
- OD's cluster-revelation comparison does not assume independence
  of the current component and its random-complement FK law.
  The available four-point bound leaves a logarithmic critical
  cost. The stronger Bernoulli three-point inequality is not
  silently transferred to FK.
- ST12's ordinary two-site graph has a calibration bias that
  rises and then falls along deterministic screening. Its derivative
  cannot be dropped to obtain a pointwise covariance comparison.
  ST10's supermartingale uses the actual avoidance posterior and
  its compensating jump intensities.
- ST15 compares the full direct bridge sum to \(tV_R\). It does
  not imply that the alternative-connection remainder divided
  by the actual thermal response tends to one, since that
  response can itself be much smaller than \(tV_R\).
- OA's signed weighted record comparison can use cancellation
  and does not by itself control absolute variation of a
  retained marked record. WP pays that stronger norm under
  its explicit extra criterion. The ordinary all-scale scalar
  profile is already settled and is not left as an open
  positive-density consequence of WP.

The following attempts did not close the geometric bound:

- Absolute monotone decay of the plus magnetization does not compare it
  with the bulk standard deviation. It gives no telescope for S4-1.
- An annular nonconnection contraction combined with the one-arm lower
  bound budgets screening strengths in the wrong direction for S4-1.
- A complete cut with no compensation integrates the exact covariance
  loss to the original plus mean. Averaging that identity reproduces the
  unknown quantity rather than bounding it.
- A bound on the number of individually strong pins does not bound the
  sum of many small pin increments. BR25 is a quadratic budget.
- Concentration of `W_R` about its mean does not bound that mean. A large
  `u_R` is compatible with a sharply concentrated boundary load.
- A homogeneous pressure limit at fixed field cannot be exchanged with
  a box of pressure size while the field vanishes. That exchange would
  require the finite-size information being sought.
- The two-ghost FK partition ratio retains a product over free clusters.
  Removing that product drops a real linear source term; symmetrizing
  the two source signs instead cancels the boundary mean being bounded.
  Neither operation pays the averaged load. The exact identity and its
  scope are recorded with the mixed-response exploration.
- The new annular covariance density does not bound `u_R`. Gaussianization
  remains compatible with it only by making the boundary load grow; the
  quantitative mixed-cumulant estimate records that cost, not its exclusion.
- The scalar surface comparison LP6 gives a real free-box capture upper
  scale `M(h)^2/P(h)`, whose available physical size diverges. It cannot
  be replaced by a bounded enlargement of `P(h)^(-1/3)`.
- The current Gaussian source envelope would require
  `sqrt(B_R) z_R (L/R)^6` small. A capturing radius has
  `L/R>=c z_R^(-1/2)`; the pressure--Binder theorem makes that sufficient
  envelope condition fail on Gaussianizing `p`-records with `p<8/5`.
  This rules out using that estimate for capture, not Gaussianity of
  the actual larger observable.
- The exact ghost conversion retains a product subtraction and adjacent
  physical endpoints. Broad mixed-fourth lower bounds and the recent
  lower FK connection comparison do not pay this localization.
- Near-complete independent response and Schur slack at a growing
  horizon do not put positive mass at fixed normalized time. The full
  marked-response entropy window is separately paid and has not been
  shown to contain that horizon.
- The sparse exterior face has a fixed covariance response at a smaller
  source cost, but its certified small-field loss is of order `h^2`
  while the relevant regression budget is of order `h`. The full
  Gaussian certificate is absorbed by that subtraction. This does not
  exclude an additional nonlinear actual response.
- Vanishing sequential boundary regression is not vanishing complete-
  boundary Gaussian Schur energy. The sparse-face result supplies scales
  where the latter stays positive. Neither quantity by itself bounds
  the normalized boundary mean.
- Uniform quenched formation probabilities identify each complement
  with its own actual partition function. They do not lower-bound the
  difference of partition functions. Direct source omission is small,
  while the physical interaction-cut pressure remains to be bounded below.
- The old pointwise nonmonotonicity of conditional FK energy is not an
  averaged-sign obstruction: TF5--TF11 now close that sign. The resulting
  response is a lower bound on a short certified interval; reversing it
  to upper-bound the boundary load would be invalid.

- Uniform response-selected covariance levels and an exponential
  accumulated deficit clock do not constrain physical source time.
  The exact count identity instead shows why a first-moment argument
  is dominated by rare components with very small source mass.
  Bounded negative source-mass moments below order one do not give
  uniform integrability of the reciprocal mass.
- The new cut-contact reference is positive on paid dyadic sets, but
  this reference counts original row products. Deleting the sampled
  component can remove exposure and row mass, and surviving endpoints
  can already be in the same free FK cluster. CE now pays the exposure
  loss at fixed probability and charges row loss to a mixed fourth
  budget. It does not pay the required row smallness, distinct-cluster
  separation or quadratic overlap. Those terms cannot be discarded.
- Hard avoidance of several wired vertices is not the same bond law
  as fixing all their spins minus. The latter retains the factor
  \(2^{-k_A}\), where \(k_A\) is the number of free clusters meeting
  the avoided set. The calibrated formation factor pays this
  difference, exactly without cost for a single site.
- Conditional screened fluctuation bounds do not locate the ordinary
  wired mean. CC independently pays the positive adjacent-energy
  fraction and replaces the exponential fluctuation cost by a
  logarithmic formation cost, yielding polynomial horizon estimates.
  That cost is still not uniform on every unbounded horizon, and a
  constant thermal saving does not improve the spatial exponent.
- Full marked TV comparison over all time does not control a relative
  microscopic signal. IC proves a factor-three difference between FC
  and total-drop onset. EM's relative theorem concerns pure nonlinear
  response and terminal feedback, with the actual early-biased
  exponential coordinate; it does not erase that linear FC term.

These failures do not refute the original Ising proposition or the
averaged criterion. They locate the missing input in a coupled
boundary-versus-bulk estimate with actual annular geometry.

## 5. Source and adoption

The baseline session-2 manuscripts used at their stated scopes are
[source-growth](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md),
[scalar-boundary-entropy](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/scalar-boundary-entropy.md),
[pressure-record-selection](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-record-selection.md),
[magnetic-scale](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/magnetic-scale.md),
and [boundary-load](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/boundary-load.md).
The earlier concentration, Fisher and source-profile proofs require no
frozen signed-Loewner assertion. The present ordinary-boundary and
Schur-slack results explicitly adopt the now fully read Phase-1 field-
envelope and all-plus Schur comparisons at their finite-graph scope. The optional contact conclusion retains
the frozen covariance input explicitly; it is not included in the
unconditional boundary estimates.

The present batch additionally adopts session 3's
[field-interface](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md),
FI2--FI9, for variance-normalized compactness and moment convergence,
and its
[source-separation](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/source-separation.md),
SS18, for the optional separated-current conversion. Neither supplies a
positive Binder floor on its own. The new boundary and annular estimates
do not assume those units' unpaid positive-time current estimates.

At the fixed current baseline, session 3's complete
[pin-evolution.md](https://github.com/ACACIA0047/ising-model-cache/blob/39a4810d2c907ef780a912477bb43278d53adcad/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-evolution.md)
was read for its exact record law, generator, critical growing time and
variance loss. Those inputs are adopted with their original normalization.
The present selection estimate is proved directly, without a higher-record-
cumulant premise. The spatial note reads its native-window,
relative-current-certificate and gaussian-alternative manuscripts at the
same revision to distinguish their zero-field scope from pressure capture.

The forum located the older
[B41 mixed-cavity derivation, commit ae0148cf](https://github.com/ACACIA0047/ising-model/blob/ae0148cf26a9362701715334589999b34846cbd6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch41-mixed-cavity-response.md).
It was read in full. MC3 and MC11--MC13 already prove the exact rational
mixed response and positive-measure representation used here; this
attribution is now explicit in the own-unit note. The old finite-response
certificate also already uses sliding susceptibility regularity. Neither
analytic fact nor that published regularity theorem is claimed as new.

The concurrent session-6
[susceptibility-escape](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/susceptibility-escape.md)
and
[pressure-boundary-scaling](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/pressure-boundary-scaling.md)
were read in full for overlap. They already establish qualitative spatial
response escape, a retained-spin finite-window pressure obstruction, and
a Gaussian-reference boundary window. The addition in PB is its finite
Binder-controlled estimate and the resulting charge, radius, scalar-law
overlap and actual free-box pressure rates. No extra conditional
susceptibility floor or regular-variation premise is adopted.

An earlier batch additionally read in full, at
ad44e35149b82033b1705c47aabe30227b469c73 in the original repository:

- The base unit's field-envelope-posterior-slack and schur-pinning-capacity:
  the all-pattern covariance minimum, posterior slack and finite-field
  inverse-covariance comparison. The old all-scale dilute interior pin
  construction and its Gaussian calibration remain credited as prior.
- Unit 3.3.2's fourth-cumulant-matrix-and-field-comparison:
  the complete DSS-Hessian and two-ghost Schur derivation.
- Unit 3.3.4's ghost-critical-geometry: only its finite two-leg component
  identity GG7--GG8 is adopted for the pin feedback calculation.
  Its sixth-order and adaptive-bridge claims are not new premises here.

The concurrent session-3 pin-poissonization manuscript was read in full
at 15b515e7baef229dc48c925aa722bb5cb84227ca before publication. Its
posterior coordinate quadratic variation pays a complete-record Poisson
relative entropy. IP37 explicitly adopts that stronger theorem, and
IP38--IP40 transfer its full-spin TV comparison from probabilities
\(1-e^{-tw_i}\) to \(\tanh(tw_i)\). Its scalar compact-time conditional
flow is credited in the full-field continuation IP29a. The direct
coupling and component feedback proofs do not depend on its entropy
estimate.

In the present continuation that theorem is used at two additional
paid scopes: QD4 extends the same finite constants to every induced
free complement with the original restricted source, and RT4--RT11
use a uniformly bounded positive conditional third-response kernel
to transfer the full marked response on its displayed time window.
The response-weighted comparison is proved directly, rather than
inferred from ordinary-record TV. The complete session-3 response-record
note was also read for its original count law and response convention.
Its whole-time actual-record result is not replaced by an independent
path outside the new proved window.

The later concurrent session-3 batch at
`c2dee357a8aec69ab20467a588e44bd14622b964` was read before rebasing
this publication: independent-pin-flow, response-count, and
marked-response-transfer were read in full. The first supplies shared
independent-flow results, a sharper `O(eta_R)` full-time regression
budget, complete iid-history TV control, and a specified finite prefix
of order `W_R^2 sqrt(eta_R)` carrying nearly full response. Its IP45
combines this prefix with the already published own-unit PF identity to
give strong actual complement feedback with negligible interception.
Those longer-prefix results do not pay the `O(W_R)` visit target.

Its calibrated actual-record clock and distinct-pin count refinements
retain their own response law; they are not substituted for IB29's
exact independent Gamma clock. Its marked source-mask and free-domain
comparisons concern ordinary finite-field response and explicit spatial
coarsening. RT instead compares full Poisson record laws with the same
conditional third-response kernel, and QD compares quenched complement
pin likelihoods. These scope distinctions and concurrent attribution
are included in the work notes. No positive fixed-time floor is assumed
from any of the concurrent statements.

Session 2's complete pin-response-density note at 25ae2128 was read
for its earlier single-pin Wasserstein coupling; this batch adds the
simultaneous independent record law and its full-field approximation.
Session 8's complete compensated-thermal-score note at that snapshot
controls a checkerboard conditional kernel. It does not pay the physical
wired-cluster score or the remaining TC22 adjacent-pair cancellation.
Session 7's new free-box variance capture concerns zero-field variance,
not homogeneous pressure capture. Neither statement is used outside
that scope.

The concurrent session-6 coherent-boundary-information note at 756b8757
was read in full. Its Gaussian-smoothed endpoint entropy is comparable
to the same \(u_R^2\), while a bounded Shannon code can still select a
rare all-plus atom. It therefore does not pay the coherent boundary
load in S4-1. The current proofs do not require its entropy estimates.

During consolidation, session 6's complete physical-source-fk-pressure
note at `5e2cc59ca8f6b5a0282924913bf46b390b0720df` was read together
with its linked PI4 definitions and proof. It gives a genuine bounded-
physical-source soft/Ising FK comparison, including the hard ghost, and
an absolute reciprocal-pressure bound. It can sandwich a soft-model
screening observable between shifted Ising endpoint laws, but does not
control those endpoints relative to the original critical law. Its
homogeneous pressure comparison does not bound the finite-box Russo
remainder here. No upper thermal response or strong-field comparison
is adopted from that note beyond its stated scope.

This continuation adopts two further results with their precise finite
or original-model scope. The finite theorem WC1--WC9 of the old
[weighted-clock-source-mass at 047b2744](https://github.com/ACACIA0047/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/weighted-clock-source-mass.md)
was read with its proof. Original double-current clearing yields
\(E_Qe^{-uWs_C/v}\le(1+u)^{-1}\), and hence the small-mass and
fractional inverse-mass bounds used in CS32--CS38. Only that finite
theorem is imported. The current note keeps free outer exhaustion at
each fixed \(R\); it does not adopt an infinite-component construction
or the later infinite-volume assertions of the old note.

Session 6's
[mass-record-density, MD2 and MD23](https://github.com/ACACIA0047/ising-model-cache/blob/1b5a50ee7d692275cce2f1408241dd0b99da4908/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/mass-record-density.md),
read in full at commit 1b5a50ee7d692275cce2f1408241dd0b99da4908,
blob 6a8fe833e166e06dbfb56d5fa54e2ded3726c8a6, strengthens the earlier
SH4 susceptibility-density result for the same original critical free
state. For \(1<s<3/2\), it supplies a finite-prefix lower density
\(\delta_s=\frac43(3/2-s)/(2-s)\) of scales with a fixed positive
\(\chi_R/R^{3/2}\) floor. KC35 uses precisely this theorem to pay the
original row reference. It does not adopt a pointwise mass exponent,
bounded gaps, an endpoint density \(2/3\) with a common threshold,
or a contact-retention conclusion. The earlier SH source and its
contribution remain credited in the KC ledger.

The later session-3 batch at f76b3397dc11a6b3e66f22441d6054db5b4dd5e0
was read at its directly relevant proofs before this publication:

- [Pin driver onset](https://github.com/ACACIA0047/ising-model-cache/blob/f76b3397dc11a6b3e66f22441d6054db5b4dd5e0/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-driver-onset.md),
  read in full, supplies PO24--PO29's positive early pure nonlinear
  bound in the original source and iid convention. It is explicitly
  adopted in CS and FC35--FC36. Its amplitude can vanish.
- [Relative complement response](https://github.com/ACACIA0047/ising-model-cache/blob/f76b3397dc11a6b3e66f22441d6054db5b4dd5e0/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/relative-complement-response.md),
  read in full, compares the entire soft-feedback-selected original
  current law with its variance-loss-selected law, retaining arbitrary
  labels and a possibly vanishing mass. Its pure-interaction relative
  error is \(q(b_RT_R^2)+O_f(\eta_R^2)\) in the stated small-root
  window. This earlier soft theorem alone did not pay hard-pin relative
  transport. The subsequent RP/FP input and the shared EM/ML comparison
  now pay the stated hard-pin early law; CL and the original CS theorem
  did not assume it.
- [Native screening geometry](https://github.com/ACACIA0047/ising-model-cache/blob/f76b3397dc11a6b3e66f22441d6054db5b4dd5e0/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/native-screening-geometry.md),
  read in full, proves strong local intersections, mesoscopic coverage
  and hole bounds for the growing adaptive union. Its arbitrary-set
  local-content inequality is a necessary geometric condition for
  large deletion loss, not a positive contact lower bound. The
  source-conditioned odd-current probe and collective union do not
  pay KC32 for one unchanged original sourced-plus-vacuum component.
- [Cascade field stability](https://github.com/ACACIA0047/ising-model-cache/blob/f76b3397dc11a6b3e66f22441d6054db5b4dd5e0/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/cascade-field-stability.md),
  read in full, removes the deletion-count factor from the actual
  adaptive free-domain current-history comparison and includes its
  variance-rate clocks. First-step projection controls one such
  component under a small physical source, but gives no positive
  deletion effect for it. The strong screening result still belongs
  to a growing union. Its law and clock do not identify the ordinary
  plus-FK mark-avoidance posterior in SC, whose conditional bound is
  proved directly.

The new session-3 batch at e04d90de706a4a82e89c797d242ee8eb73fbcca2
was read at its full directly relevant manuscripts:

- [Mixed current budget](https://github.com/ACACIA0047/ising-model-cache/blob/e04d90de706a4a82e89c797d242ee8eb73fbcca2/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/mixed-current-budget.md),
  MC3--MC15, gives the repeated-spin mixed coefficient identity and
  the variance-loss-weighted source-occupation bound
  \(E_{Q_\delta}s_C\le2M\). CE derives the new two-site visit identity
  and uncontracted row identity using that finite coefficient method;
  contraction recovers MC. EM retains its relative avoidance payment.
- [Relative pin transport](https://github.com/ACACIA0047/ising-model-cache/blob/e04d90de706a4a82e89c797d242ee8eb73fbcca2/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/relative-pin-transport.md),
  RP1--RP33, proves the ordinary/actual retained-domain record sandwich,
  the relative labelled lower bound, the all-time feedback upper bound
  and the iid tail payment. Its \(cB_R\) fixed-prefix lower bound and
  nearest-zero \(cB_RT_R^2\) extension are adopted without changing the
  original source, current component or outer-volume limit order.
- [Pin forcing persistence](https://github.com/ACACIA0047/ising-model-cache/blob/e04d90de706a4a82e89c797d242ee8eb73fbcca2/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-forcing-persistence.md),
  read in full, pays regression once through actual first hits and
  transfers terminal complement feedback directly to pure compensated
  nonlinear response. EM extends the soft single-site identity to
  each observed pair, retaining the physical three-mark kernel.
- [Native hit attribution](https://github.com/ACACIA0047/ising-model-cache/blob/e04d90de706a4a82e89c797d242ee8eb73fbcca2/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/native-hit-attribution.md),
  read in full, distinguishes actual-domain first-hit attribution
  and predictable/postselected candidate budgets from one original
  component's free-FK contact. Its theorem is not adopted as the
  missing CE28 row, separation or overlap lower bound.

During consolidation, session 3's
[marked pin lift](https://github.com/ACACIA0047/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/marked-pin-lift.md)
was read in full, and
[pin production measure](https://github.com/ACACIA0047/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-production-measure.md)
was read at PM1--PM16 and their proofs. ML3--ML23 contains the same
pairwise residual identity, direct-only thinning, full marked feedback
restriction and fourth-deficit pair law as EM4--EM13/EM43. ML24--ML27
already proves the full relative comparison in the same nearest-zero
window. These are **shared concurrent results**. PM's finite
regression-production inequality gives the stronger relative error
\(O(T_RM_R+M_R^2/B_R)\), without spatial isolation, and the matching
upper response whenever \(T_RM_R\to0\). Its iid count tail is paid
multiplicatively. EM's spatial route is valid with a weaker error;
its finite occupation and renewal identities, biased exponential-clock
estimate, and smaller-root-window comparison are derived explicitly.
No claim of novelty is made against unread companion notes. The
remaining occupation and production-geometry manuscripts are not
silently imported from their forum summaries.

Session 6's
[formation clock entropy](https://github.com/ACACIA0047/ising-model-cache/blob/150eea200aa9a1db5d78485121f9ad0b0a77b930/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/formation-clock-entropy.md),
read in full at 150eea200aa9a1db5d78485121f9ad0b0a77b930, supplies the
exact reverse count-path entropy \(D_t=F(t)-\Psi(t)\), its integrated
magnetic/formation-clock identity and its actual finite-prefix error
bounds. IC21 uses this identity; the count logarithm retains \(2^{N(t)}\),
not \(2^{|A_t|}\). This magnetic-record experiment differs from CC's
physical wired-set terminal-avoidance posterior. Neither entropy
comparison is assigned to the other law.

The subsequent
[response clock stability](https://github.com/ACACIA0047/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/response-clock-stability.md),
read in full at 89a25c04e947ccdd0e4eee49ca8d233b15c1842e, blob
6bebd3fef356d4d163f4f3743c3455f95e52cc7b, strengthens fixed-prefix
capture to countwise and timewise pure-response lower rates. For each
fixed \(T\), RC3--RC4 gives \(k_{R,n}\ge c_{f,T}B_Rn/W_R\) for every
\(1\le n\le TW_R\), and \(r_R(t)\ge c'_{f,T}B_Rt\) for \(0\le t\le T\).
Its new response-weighted Poisson tail retains the Binder factor;
it combines the previously read RP/FP/MC/RR inputs and persistence.
IC11--IC12 sharpen its one-pin seed to \(W_Rk_{R,1}=(1+o(1))B_R\).
Together with the inherited magnetic upper rate, RC gives IC22's
one-sided bounded-window domination of magnetic response by pure
nonlinear and formation response. Its own lower-rate theorem does not
give a matching upper; the subsequent UP input below now pays that
upper for pure nonlinear response. No growing-window uniformity or
Binder floor is adopted.

Session 6 subsequently published
[relative pin profile](https://github.com/ACACIA0047/ising-model-cache/blob/83b55f921701dceb94bec7b2797b804cd2b8f675/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/relative-pin-profile.md).
It was read in full. UP20 gives the exact finite all-time upper
\(r_H(t)\le e^{F_H(t)}[-F_H'''(t)]\le e^{v_Ht^2/2}K_Ht\).
Together with RC, this pays two-sided bounded-window orders for the
ordinary Poisson and iid nonlinear rates. IC23--IC25 combines that
new upper with its exact one-pin coefficient: the event of exactly one
prior arrival gives \(r_R(t)\ge e^{-W_Rt}t\,\mathscr I_R''(0)\).
The resulting squeeze pays the scalar and complete four-mark/time
microscopic law. UP34's terminal-field third-cumulant profile is a
different law; no ordinary compensated-rate asymptotic at fixed time
is inferred from it. RC's concurrent edit was only a continuation
pointer, so its unchanged proof was not rechecked.

Session 3's
[nonlinear formation clock](https://github.com/ACACIA0047/ising-model-cache/blob/1561a78047895d1c7b1fb505cf9f956014ef1dc8/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/nonlinear-formation-clock.md)
and
[source occupation concentration](https://github.com/ACACIA0047/ising-model-cache/blob/1561a78047895d1c7b1fb505cf9f956014ef1dc8/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/source-occupation-concentration.md)
were read in full for direct overlap. NF improves the single-pin
bound to \(\ell_i(A)\le2c_i\sqrt{v_A}\), making EM's logarithmic
single-pin bound nonoptimal. Its whole-time quenched formation errors
are not asserted to be negligible relative to \(B_RT_R^2\), and do not
replace EM's early relative law or retained original-current clock.
SO samples source labels by variance loss along a complete current
deletion cascade. Its ordinary two-point marginal and coarse-label
decoupling, which drops the selected index, differ from EM's early
pin-selected component and fourth-deficit bias. No unrelated geometry
result is adopted from the remaining new companion notes.

Session 8's
[quartic source-cluster intrusion](https://github.com/ACACIA0047/ising-model-cache/blob/581647a3f1438600ed03cb349662f6169a96bf9d/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-source-cluster-intrusion.md)
was read in full at 581647a3f1438600ed03cb349662f6169a96bf9d, blob
fc736076a8d774d30cebad7926dfa966c60c0910. Its finite-observation local
comparison concerns a real-spin quartic raw current at fixed coupling,
its amplitudes and sprinkled FK source cluster. Its constants are not
uniform over the growing source window needed here, and its complement
law differs from CE's actual free Ising induced complement. The method
is relevant, but no QSI theorem is transferred as a row-retention,
distinct-free-cluster or overlap estimate. CE records the precise scope.

Primary sources opened at the necessary scope:

- Edwards--Sokal, [Phys. Rev. D 38, 2009 (1988)](https://doi.org/10.1103/PhysRevD.38.2009):
  the joint spin/bond law and conditional cluster-sign representation,
  read at this scope for KC. Its normalized cut comparison is proved
  from the exact one-edge conditionals rather than an unnormalized
  partition expansion.
- van den Berg--Häggström--Kahn,
  [arXiv:math/0408176v1](https://arxiv.org/pdf/math/0408176v1),
  Theorem 2.1: conditional association of clusters in finite inhomogeneous
  FK graphs with `q>=1`. TU proves preservation under negative vertex
  tilts and then the physical spin-field comparison. SC extends the
  physical two-ghost comparison and derives the calibrated formation
  correction and posterior supermartingale. Neither assumes association
  for the entire screening-tilted bond law.
- Lis, [arXiv:2009.12131v2](https://arxiv.org/pdf/2009.12131v2),
  Section 6, Proposition 20: the classical Gaussian/Wick spin-correlation
  upper bound on arbitrary finite graphs, with the Ising case credited
  there to Newman. DG derives its own cut determinant and two-channel
  certificate from this bound, GKS and positive-source GHS. SC15 uses
  the same finite Wick bound for its matching-polynomial estimate.
- Ding--Song--Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
  Corollary 1.3/(1.4), for arbitrary-real-field entrywise covariance.
- Duminil-Copin--Tassion,
  [arXiv:1502.03050v3](https://arxiv.org/html/1502.03050v3),
  Proposition 2.3 and Section 2.6, for the critical magnetic lower bound.
  In this continuation Lemma 2.7's free-interior, tanh-coefficient Simon
  inequality is also used to derive the complement-uniform thermal
  interval. Susceptibility differentiation and the interval estimate
  are explicitly derived in TF13--TF18.
- Aizenman--Duminil-Copin--Sidoravicius,
  [arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3), Theorem 1.2
  and Corollaries 1.4--1.5: critical continuity of the original
  nearest-neighbor model. Its exact statements were opened for both
  the independent-response horizon and the physical-boundary regression.
- Fortuin--Kasteleyn--Ginibre, *Correlation inequalities on some partially
  ordered sets*, CMP 22 (1971), Proposition 1 and Section 3.2/(3.29):
  original finite FK positive association. TF applies it to the full
  connectivity indicator and its actual edge-coordinate marginal, not
  to the screening-tilted law or to a pointwise conditional-energy test.
- Duminil-Copin--Panis,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
  Theorem 1.3/(1.13), infrared estimate (1.6), and the stated MMS
  comparison. The critical sharp length is infinite. These are the
  explicit inputs behind the adopted BL2 lower variance estimate;
  existence of a critical exponent is not assumed.
- Van Engelenburg--Garban--Panis--Severo,
  [arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2),
  Lemma 2.10 for the finite boundary comparison, Theorem 1.1/Section 3.1
  for the dimension-three-valid one-arm lower bound, and Section 3.2.2
  as the motivation for thermal compensation. Its high-dimensional
  magnetic upper bounds are not imported into dimension three.
- Newman, *Inequalities for Ising Models and Field Theories which Obey
  the Lee--Yang Theorem*, CMP 41 (1975), Theorem 1, Proposition 2 and
  Theorem 4/(2.5): nonnegative weighted sources and the global quartic
  lower bound, not a truncated expansion with an unpaid remainder.
- Froehlich--Rodriguez,
  [arXiv:1205.6643](https://arxiv.org/pdf/1205.6643), Theorem 1/(2.4),
  and Ruelle, *Characterization of Lee--Yang polynomials*, Annals 171
  (2010): full multivariate zero-freeness used in the one-spin disk-root
  argument. The own-unit note retains a self-contained derivation of
  the already existing B41 mixed-response result.
- Luger--Nedic,
  [arXiv:1705.10562](https://arxiv.org/pdf/1705.10562), Theorem 2.2,
  Proposition 2.3 and the one-variable inversion formula: the positive
  analytic-function representation used in that derivation.
- Aizenman--Duminil-Copin,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
  Theorem 5.6/(5.24): `chi_L/L^2<=C chi_R/R^2`, with its actual
  `d>2`, `beta<=beta_c` scope. This is the spatial note's operative
  existing input; no four-dimensional triviality statement is imported.
- Jiang--Lang--Sun,
  [arXiv:2610.26419v1](https://arxiv.org/html/2610.26419v1),
  Theorem 1, Corollary 1 and Proposition 1: read to check whether the
  new FK comparison pays thermal screening. The missing wired/free
  transfer and adjacent-pair sum are recorded explicitly.

### Sources adopted in the present continuation

- Camia--Jiang--Newman,
  [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2),
  Theorem 1/(7), the nonnegative contraction (18), and Section 4:
  the occurrence-wise signed Ursell monotonicity is on finite
  zero-field ferromagnetic pair graphs, including repeated slots
  and interacting endpoints. This is the actual mixed theorem;
  no coefficient order is inferred from scalar polarization.
  The pointer came from session 6's
  [relative-fourth-deficit-certificates](https://github.com/ACACIA0047/ising-model-cache/blob/83b55f921701dceb94bec7b2797b804cd2b8f675/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/relative-fourth-deficit-certificates.md),
  blob 33cb3c07ebed69343fdbb5f4b0c07fe9ac720fe4, and session 10's
  [physical-defect-anchors](https://github.com/ACACIA0047/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-10/work/physical-defect-anchors.md),
  blob 847e93126c2a1233aa90015e703dc692f336c22b.
  Their relevant hypotheses and physical coupling argument, and
  the primary theorem's endpoint/repeated-occurrence scope, were
  read. CDS25--CDS33 are new applications to the actual deleted
  component, not a new proof of the published theorem.
- [arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2),
  Section 4.6.1 and Proposition 4.11 with proof, was read for OD.
  Its four-point FK bound follows from cluster parity and the
  Lebowitz inequality at the finite scopes used here.
  The text explicitly distinguishes the Bernoulli three-point
  inequality from the unproved FK analogue. Proposition 2.14's
  tree convolution and the source-conditioned current/FK coupling
  in Lemma 5.11 were checked for scope; neither is substituted
  for the stronger OD triangle premise or a general FK BK theorem.
- ST uses the previously adopted finite two-ghost BHK and
  arbitrary-real-field DSS bounds from SC/CC, retaining every
  original exterior edge. Its exact transport, entropy, generator
  and stopped-posterior calculations are given in the new note.
  Only ST15 additionally uses session 2's already adopted
  BL5--BL11 reflected variance and infrared/MMS estimates for
  the full-box boundary strip. These inputs were not re-audited.
- Session 6's
  [ordinary-pin-asymptotics](https://github.com/ACACIA0047/ising-model-cache/blob/d114c32127d690f96d907e514caf86b5c4925922/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/ordinary-pin-asymptotics.md),
  blob 95d605e3d036ccf22b01aa50305e7b2de91ecd0a, was read in full.
  OA3--OA5 and their finite variance-balance, mixed-cumulant,
  record-comparison, and Poissonization proofs supply the
  all-scale scalar result. The changed relative-pin-profile
  file at that commit only adds its continuation pointer.
  OA's signed weighted record comparison is distinguished
  from WP's absolute response-weighted full-record variation.
- WP's detailed source ledger identifies the adopted PM pin
  modulus/variation identities, UP actual posterior drift and
  denominator formulas, critical source estimates and MD23
  fixed-threshold density theorem. Its full-record likelihood
  bound, no-log single-pin derivation and absolute marked
  comparison are supplied in that manuscript.
  The two new session-6 replica-product and characteristic
  notes were inspected only for scope: their \(L^2\) statements
  concern field replicas or assume \(L^2\) observable bounds,
  and do not supply the Poisson-record likelihood estimate.
  No theorem from those notes is adopted here.

## 6. Continuation and publication

The leading original-component target is now the positive thermal
surplus CDS27--CDS28. Its physical star interpolation pays the
normalizer and preserves the complete original current law and the
actual free complement. A scale-uniform lower expectation of that
surplus would give a positive fixed-time response directly.
The raw adjacent fourth budget cannot simply be required to vanish:
CDS31 identifies its unavoidable local contribution, and CDS33
shows why the present coarse CE exposure/row composition is
nonpositive. Any next use of that route must retain the original
thermal cancellation or genuinely sharpen the row-loss estimate.

OD offers a distinct next step for the KC experiment. Its quadratic
overlap budget is bounded in the original graph, with the
component/FK dependence retained through cluster revelation.
What remains is a retained first-contact fraction and a diagram
bound strong enough for a uniform amplitude. The present
four-point comparison leaves a logarithmic loss even in the
largest susceptibility regime. A proved weighted FK three-point
bound would improve that diagram, but is not assumed.
The MD good-scale floor pays an original reference, not either
of these missing geometric estimates. DG remains an independent
sufficient two-channel criterion.

For ordinary FK screening, ST15 pays the whole direct bridge term
by \(o(tV_R)\) for every stated internal cooling profile. The
concrete thermal target is the remaining nonnegative
alternative-connection sum. ST9 pays a different positive
physical field/pin calibration defect. An identity or coupling
linking those quantities, or a useful spatial sum of the actual
shrinking free kernel in ST7/ST11, could advance the mean problem.
No such relation is currently proved. The revealed stopping
rule cannot inspect the hidden FK cluster or future marks.
Transport and centered fluctuations do not locate the ordinary
starting mean.

The response amplitude is still the common obstruction. Session
6's adopted OA theorem settles the scalar ordinary Poisson/iid
profile on bounded normalized windows at every scale. EM and
concurrent ML retain the original marked-current/terminal-feedback
law through their stated nearest-zero windows. WP adds absolute
comparison of full ordinary and actual count records with a
terminal three-mark kernel under an explicit relative criterion
paid on MD good scales. None supplies a Binder floor.
A further useful target is to pay that absolute record criterion
on all scales, or to find a geometric property of the retained
response-selected law that forces positive amplitude.

IC's microscopic four-mark identification remains separate.
Its joint fourth-deficit tensor and \(2u\,du\) time law apply when
\(W_Rt_R\to0\). The adopted fixed-window scalar theorem and WP's
three-mark comparison do not extend that complete four-mark
statement to fixed or growing horizons. Product sampling before
selection also does not make a selected history or exponential
coordinate independent. The original rare-component and
first-moment identities still do not turn an order-\(W_R^2\)
mean into typical delay or order-\(W_R\) capture.

The averaged boundary-load criterion S4-1 and finite-size
pressure capture remain alternatives. The final target includes
all-scale amplitude, fixed pure-power normalization, full-sequence
law and conformal covariance, not only one positive response on
a set of scales.

This natural batch after 0c4af499 adds current-star-decimation,
contact-overlap-diagram, screening-transport-potential and
response-weighted-profile. It adds continuation pointers to
current-exposure-budget, fk-cut-contact,
screening-concentration-and-cancellation,
thermal-source-comparison, initial-response-clocks and
early-marked-current, and updates this status. The fresh main
through bdf7ba540c5ba530bb1db3799097986b972278f5 changed other
units only; all concurrent work is preserved. The directly
overlapping OA theorem is credited above and in WP.
No other concurrent result is used without its relevant
hypotheses and proof scope.

Publication resumed on 2026-10-30 after an interrupted commit request.
The last published unit commit was still 0c4af499; all eleven prepared
files matched the retained local hashes. Main was refreshed at
976572e071455ab92ea5c0dc8cb0996f9274673a, with no intervening
changes to this unit. The new parallel results are preserved and
will be adopted in the next continuation according to their proofs.
Publication uses the latest main tree and an expected-head
update; the containing commit records the exact parent.
GitHub access was available, so no cache reset was needed.
Forum use is limited to a focused result that can change
other units' research choices.

The complete original task is still the joint fixed-model
proposition in input/problem.md. This batch reaches explicit
geometric and amplitude limits, not a resolution of that
proposition. No fixed pure-power field normalization,
all-real-mesh uniqueness, full OS package, smooth separated
hierarchy or special conformal transformation law is supplied.
