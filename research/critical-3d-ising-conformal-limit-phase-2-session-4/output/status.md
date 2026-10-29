# Research status — Phase 2, session 4

Updated: 2026-10-29 (UTC). Task: exploration.
Direction: magnetic pressure, finite scale, and ordinary FK boundary screening.
Current mathematical baseline: main 25ae21286e9a5065ea943f6226ae63ccbe300daf.
Previous unit publication: 82d9df67e7ada7d8c56190158f78e12aea6f51d0.
Concurrent publications were preserved; exact publication parent is recorded
by the commit containing this status.

The complete [ENTRY.md](../ENTRY.md), [problem](../input/problem.md),
input README and direction were read; ENTRY was reread in full for this
continuation. This batch proves an ordinary physical boundary variance
deficit on the already paid positive-density annular scales, pays the
replacement of the correlated magnetic record by independent plus pins,
and identifies both an exact current-component feedback term and an
adjacent-edge FK thermal score. This record describes exploratory author
derivations, not independent review, formal verification, or literature
novelty.

## 1. Strongest conclusion

**The full Physics Atlas #13 proposition remains open.** The ordinary
plus boundary now has a proved fixed fractional variance deficit on a
positive lower density of the stated geometric scales. Its finite-source
realizations still have diverging normalized source strength. This does
not supply a fixed-time nonlinear response, a positive Binder floor,
or a bound on the ordinary boundary mean.

Before publication, session 3's concurrent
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

The physical wired-cluster law has an exact bridge/cut thermal score.
Its nonlinear screening shift is bounded below uniformly over the actual
random free complements. The remaining conditional energy term and the
localization to a useful partial cooling profile are still unpaid.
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
| Ordinary physical boundary removes a fixed variance fraction | The inherited all-pattern covariance minimum and DLR give \(V(F)-\operatorname{Var}_{\Lambda,+}F\ge \operatorname{Var}(E[F\mid\sigma_{\partial^{\rm ext}\Lambda}])\ge\operatorname{Cov}(F,G_{\rm ext})^2/\operatorname{Var}G_{\rm ext}\). The paid annular covariance gives a fixed fractional loss on a positive lower-density grid. | [ordinary-boundary-variance.md](../work/ordinary-boundary-variance.md), OB8--OB15; universal field-envelope theorem explicitly credited to Phase 1 |
| Finite exterior realization with its full source cost | A field \(3\log(R+2)\) on the actual exterior neighbor layer approximates the hard-plus variance with relative \(O(R^{-1})\) error. A separate credited inverse-covariance construction uses a vanishing per-site field in the exterior annulus. Both have diverging normalized source time; the annular selection parameter also diverges. | ordinary-boundary-variance, OB20--OB31 |
| Independent plus pins approximate the true magnetic field, with concurrent credit | The exact record law dominates independent pins \(q_i=\tanh(tw_i)\); an ordered coupling adds at most \(t^2v\) pins in expectation. Its observable error is at most \(t^2Mv\). In the critical field this gives \(W_{1,\mathcal H}\le Ct^2\rho_R\), every fixed mixed-moment transfer, and a full-field conditional distribution flow uniformly at bounded times. Concurrent session 3 supplies the stronger full-record entropy and full-spin TV theorem, explicitly adopted. | [independent-pins.md](../work/independent-pins.md), IP3--IP29a, IP37--IP40 |
| The surviving pin response is collective | Product concentration and a finite-parity covariance lower bound make the Gaussian Schur loss negligible. The exact current split separately makes direct pin/component interception negligible; the remaining nonnegative complement-likelihood damage matches the actual fixed-time variance loss up to a vanishing error. No lower bound for that damage is assumed. | independent-pins, IP30--IP33; [pin-component-feedback.md](../work/pin-component-feedback.md) |
| Exterior pressure experiment retains its normalization | For \(F=hY_R\), pins of density \(\tanh h\) in radius \(L=\ell R/\sqrt{z_R}\) approximate the actual finite-source field at cost \(C\ell^2m_c(h)\). This is paid when \(\ell^2P(h)/h\to0\); it does not assert pressure capture or permit silently dividing by \(\sqrt{z_R}\). | independent-pins, IP34--IP36; pin-component-feedback for the sharper direct-hit budget |
| Original FK geometry supplies an adjacent thermal score | A weighted bridge/cut pairing identifies the conditional wired-cluster score and its coalescence flux. Lebowitz and size-biased Jensen pay a nonlinear bound on every actual random complement. With all original edges, the critical finite-size criterion gives a score shift at least \(c\sqrt R\) and variance at least \(cR\). The conditional energy term remains. | [wired-cluster-score.md](../work/wired-cluster-score.md), WC3--WC19; the all-edge lower bound is not asserted for arbitrary partial cooling |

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
| Original positive-source profile optimization has only a constant gain | `Cov_mu(S_(B_R),sigma_x)<=8V_R/|B_R|` for every lattice site. Optimizing an interior nonnegative `ell^p` profile improves linear efficiency over uniform source by at most `8^(1/p)`. | NC1--NC9 |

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

For the original sourced-plus-vacuum current component, switching gives
a direct-hit loss at most \(tM_R\), with \(M_R=O(\rho_R)\).
The rest of the conditional variance loss is the nonnegative change
in all-plus probabilities on the free complement of the component.
The companion note keeps the exact squared likelihood ratio and uses
finite outer-volume limits; it does not assume that an infinite-volume
complete component is finite. A direct encounter with independent pins
therefore cannot supply a leading fixed-time response. The collective
complement feedback is an explicit remaining target.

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
uniform is proved in the actual random domain. But
\(\partial_s\log Q_{J+sr}(t)
 =E_tq_r-Eq_r+E_tH_r\) still contains the conditional energy change.
That energy is not pointwise monotone even for positive-probability
wired sets in the actual critical box. No averaged sign or useful
thermal-interval bound is inferred from the pointwise obstruction.

## 4. Failure record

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

The current batch additionally read in full, at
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

Primary sources opened at the necessary scope:

- Ding--Song--Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
  Corollary 1.3/(1.4), for arbitrary-real-field entrywise covariance.
- Duminil-Copin--Tassion,
  [arXiv:1502.03050v3](https://arxiv.org/html/1502.03050v3),
  Proposition 2.3 and Section 2.6, for the critical magnetic lower bound.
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

## 6. Continuation and publication

The next investigation should target a lower bound for the collective
component-complement feedback under the independent pins, or a positive
fraction of the ordinary exterior variance loss inside a source window
whose selection and observation costs are already paid. The new exact
product-pin approximation makes both questions experiments in the
original lattice model. Direct component interception and the Gaussian
regression part have vanishing budgets at fixed normalized time.

A second concrete target is the conditional free-energy change in
WC19 together with a localization of its bridge/cut flux to a useful
partial cooling profile. The exact free-complement moment estimate is
uniform in holes, so it need not be replaced by an unproved reflected
box estimate on a deleted domain. The positive all-edge flux alone does
not furnish the missing screening-probability lower bound.

The averaged ordinary boundary load S4-1 and a genuine finite-size
pressure-capture theorem remain alternative routes. Ordinary boundary
variance removal is now proved on the stated positive-density scales;
an upper mean bound, a nonlinear surplus at controlled time, and the
pressure amplitude are still missing. The earlier necessary pressure
capture radius and its Gaussian-source-envelope limitation remain
unchanged.

Only this unit's four new work notes and this status are part of this
natural publication batch after 82d9df67. Root instructions, input,
other units and frozen navigation remain unchanged. Concurrent main
publications through 15b515e7baef229dc48c925aa722bb5cb84227ca were observed.
Publication uses the current main tree and an expected-head update,
preserving any later parallel work as well. GitHub access was available;
no cache reset was needed.

The complete original task is still the joint fixed-model proposition
in input/problem.md. This batch reaches an explicit remaining geometric
limit, not a resolution of that proposition. No fixed pure-power field
normalization, all-real-mesh uniqueness, full OS package, smooth separated
hierarchy or special conformal transformation law is supplied.
