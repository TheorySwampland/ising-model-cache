# Response-site isolation and the whole-time birth compensator

Date: 2026-10-28 (America/Los_Angeles). Baseline: `main@03379889`.
The complete ENTRY was reread. These are exploratory author derivations,
not independent review or a literature-priority claim.

## 1. Result and the new scope

The preceding independent-flow theorem retained the factor
`1/(1+m_i^A)` at the arriving pin. Its complete nonlinear mass tends to
one, but the integral of the uncompensated third cumulant was only
bounded between that mass and twice that mass. The previous quantitative
comparison between the two kernels was limited by a time-polynomial
error.

This note removes that compensator over the **entire time axis** in the
original critical three-dimensional model. A response-selected site is,
with probability tending to one, far from every previously revealed
pin. A growing pin-free neighborhood makes its conditional magnetization
small by ordinary critical continuity. The cost of the exceptional sites
is paid by the single-pin variance modulus and the actual dilute record
probabilities, including response weighting.

Consequently the uncompensated independent response has mass tending
to one and is close in full-measure variation to the compensated
independent response. The latter becomes asymptotically symmetric in
all three marks; all three pair marginals recover the original
source-weighted two-point law. The same local isolation holds for the
actual reweighted magnetic response, without comparing its whole record
law to independent records.

For every fixed finite local spin neighborhood, the conditional Gibbs
background around the three response marks converges to three independent
copies of the original critical local law. This is a statement about
those conditional background laws under the explicitly defined positive
response measure. It is not a claim about a spin Palm law obtained by
inserting a signed third-cumulant integrand.

The proof does not make response time tight. In particular, removing
the local birth compensator does not remove the global partition-function
factor or calibrated clock in the actual magnetic record.

### Continuation — 2026-10-29 (UTC)

[current-survival-clock.md](current-survival-clock.md) now realizes the
covariance-drop response using an original marked current component,
the complete ordinary iid history and an independent exponential
threshold. The accumulated true complement magnetization deficit has
that exponential clock, with a paid error; nonlinear response is a
thinning with vanishing cost. For this covariance-drop stopping law,
rare components with small original source mass carry the count's
order-\(W_R^2\) mean. [response-covariance-level.md](response-covariance-level.md)
also proves Uniform\([0,1]\) limits for the conditional variance and
relative observed-pair covariance under both independent and actual
magnetic-record nonlinear response, retaining the original pair law.
These whole-time conclusions do not establish a fixed positive response
fraction uniformly in R at bounded normalized time.

## 2. Original objects and inherited budgets

Use the prescribed infinite critical zero-field free state `mu` on
`Z^3`. Fix a nonzero nonnegative compact smooth profile and put

\[
 X_R=\sum_{i\in S_R}w_i\sigma_i,\quad w_i>0,
 \qquad\operatorname{Var}_\mu X_R=1,
 \quad W=\sum_iw_i,\quad
 c_i=\mu(X_R\sigma_i),\quad M=\max_i c_i.
 \tag{RI1}
\]

The weights are precisely `f(i/R)/sqrt(V_R(f))`, with zero weights
omitted. Write `G_ij=mu(sigma_i sigma_j)` and

\[
 H=W\|w\|_\infty,\qquad
 \eta=m_c(H),\qquad
 \mathfrak b=\sum_{i,j}w_iw_jG_{ij}^2.
 \tag{RI2}
\]

Here `m_c(h)` is homogeneous critical magnetization with field strength
`h` in the exponent. The already adopted original-model estimates are

\[
 W\asymp_f\sqrt{R^3/\chi_R},\quad
 \|w\|_\infty\asymp_f(R^3\chi_R)^{-1/2},\quad
 MW\le A_f,\quad H\asymp_f\chi_R^{-1},
 \tag{RI3}
\]

\[
 cR^{4/3}\le\chi_R\le CR^2,\qquad
 \eta\longrightarrow0,\qquad \mathfrak b\longrightarrow0.
 \tag{RI4}
\]

The susceptibility lower bound is the reflected-current consequence
already adopted in AV3 and SBP8, not an assumed exponent equality.
The new small spatial budget is

\[
 \zeta_R:=W^2\|w\|_\infty\sqrt{\log(eW)}
 \le C_f(R/\chi_R)^{3/2}\sqrt{\log(R+2)}
 \le C_fR^{-1/2}\sqrt{\log(R+2)}\longrightarrow0.
 \tag{RI5}
\]

The occurrence of this quantity is important: the weaker bound
`chi_R>=cR` alone would not pay the displayed growing-neighborhood
estimate. The proof uses the stronger already established input in RI4.

For a plus-pin record `A subset S_R`, retain the original conditional
law `mu_A=mu(.|sigma_A=+)` and write

\[
 m_A=\mu_AX_R,\quad v_A=\operatorname{Var}_{\mu_A}X_R,\quad
 m_i^A=\mu_A\sigma_i,\quad
 d_i^A=\operatorname{Cov}_{\mu_A}(X_R,\sigma_i),\quad
 k_i^A=-\kappa_{3,\mu_A}(X_R,X_R,\sigma_i).
 \tag{RI6}
\]

All these means, covariances and `k_i^A` are nonnegative. With
`ell_i(A)=v_A-v_(A+i)` and `delta_i(A)=m_(A+i)-m_A`, the exact binary
identity is

\[
 \delta_i(A)=\frac{d_i^A}{1+m_i^A},\qquad
 \ell_i(A)=\frac{k_i^A}{1+m_i^A}+\delta_i(A)^2,
 \quad 0\le\delta_i(A)\le c_i.
 \tag{RI7}
\]

Independent rates `w_i` give `nu_t=Bern(1-exp(-tw_i))`. The actual
magnetic record is `pi_t` from IB9, with tilted spin marginal
`mu_t=exp(tX_R-F(t))mu`, `F(t)=log mu exp(tX_R)`. The shared concurrent
independent-flow theorem gives

\[
 \nu_t\preceq\pi_t\preceq\nu_{2t},\qquad
 E_{\nu_{2W}}v_A\le F''(W)\le\eta,
 \tag{RI8}
\]

\[
 K_A^0=\sum_i\frac{w_i k_i^A}{1+m_i^A},\quad
 K_A=\sum_iw_i k_i^A,\qquad
 \int_0^\infty E_{\nu_t}K_A^0\,dt=1-a_R,
 \quad 0\le a_R\le e_R:=(2A_f+1)\eta.
 \tag{RI9}
\]

The actual pure nonlinear response has mass
`p_R=integral_0^infinity E_(pi_t)K_A dt`, with `p_R<=1` and `p_R->1`
by session 3's all-time selection theorem. Its positive evolution also
pays the tail

\[
 \int_W^\infty E_{\pi_t}K_A\,dt
 \le E_{\pi_W}v_A\le F''(W)\le\eta.
 \tag{RI10}
\]

These are credited inputs; no new all-time actual/independent TV theorem
is inferred from them.

## 3. A source-weighted single-pin modulus

DSS arbitrary-real-field covariance domination gives, for every record,

\[
 \mu_A e^{z(X_R-m_A)}\le e^{z^2/2}\qquad(z\in\mathbb R).
 \tag{RI11}
\]

The finite real-field contraction is legitimate because the source
coefficients are nonnegative. Its hard-pin limit and free outer-volume
passage were already paid in IB/RT and concurrent S3IP18. The resulting
single-pin modulus is S3IP19--IP20 with the individual `c_i` retained;
the short derivation is included to expose the weighted budget needed here.

FKG supplies a coupling `X' >= X` of `mu_(A+i)` and `mu_A`, with
mean difference `delta=delta_i(A)`. For their centered versions `Y',Y`,
`E|Y'-Y|<=2delta`. The function `min(y^2,L^2)` is `2L`-Lipschitz.
RI11 bounds each truncated second-moment tail by `4exp(-L^2/2)`, hence

\[
 0\le\ell_i(A)\le4L\delta+8e^{-L^2/2}.
 \tag{RI12}
\]

If `delta=0`, the ordered coupling is equal almost surely. Otherwise
choose `L=sqrt(2log(e/delta))` and use monotonicity of
`x sqrt(log(e/x))` on `(0,1]`. Since `c_i<=1` by Cauchy--Schwarz,

\[
 \ell_i(A)\le\omega_i:=
       \min\{1,10c_i\sqrt{\log(e/c_i)}\},\qquad
 \frac{k_i^A}{1+m_i^A}\le\omega_i,
 \quad k_i^A\le2\omega_i.
 \tag{RI13}
\]

Now `sum_i w_i c_i=1`, so `w_i c_i` is a probability distribution.
Cauchy--Schwarz followed by Jensen for the logarithm gives the new
source-weighted form

\[
 \begin{split}
 \sum_iw_i\omega_i
 &\le10\sum_iw_ic_i\sqrt{\log(e/c_i)}\\
 &\le10\sqrt{\sum_iw_ic_i\log(e/c_i)}
 \le10\sqrt{\log(eW)}.
 \end{split}
 \tag{RI14}
\]

Thus the response weight cannot charge a rare nearby-pin event by the
crude total source size `W`. Its weighted cost is only the square root
of a logarithm. No lower bound on the smallest profile coefficient is
needed; smooth profiles may vanish arbitrarily rapidly at their support
boundary.

## 4. Response-weighted isolation from the previous pins

Let `B_r(i)` be the lattice cube of radius `r` about `i`, and let

\[
 \mathcal B_r(A,i)=\{A\cap B_r(i)\ne\varnothing\},\qquad
 \gamma_r=E_{B_r,+}\sigma_0\downarrow0.
 \tag{RI15}
\]

If the bad event does not occur, all prescribed pins are outside
`B_r(i)`. DLR and ordinary plus-boundary domination give

\[
 0\le m_i^A\le\gamma_r
       \quad\hbox{on }\mathcal B_r(A,i)^c.
 \tag{RI16}
\]

This statement uses the actual conditional Ising law and the actual
physical boundary of that cube. There is no extra inner plus shell in
the original experiment. The bound is a comparison valid for every
outside configuration, and therefore remains valid after any response
weighting of the record.

Ordinary independent occupancy and RI8 give

\[
 \nu_t(\mathcal B_r(A,i))
       \le t\|w\|_\infty|B_r|,\qquad
 \pi_t(\mathcal B_r(A,i))
       \le2t\|w\|_\infty|B_r|.
 \tag{RI17}
\]

An already pinned `i` contributes zero to every response kernel. Thus
including `i` itself in this union bound causes no problem.

For the independent compensated response, RI13--RI14 imply, for any
`T>0`,

\[
 \begin{split}
 &\int_0^T E_{\nu_t}
       \sum_i\frac{w_i k_i^A}{1+m_i^A}
                       \mathbf1_{\mathcal B_r(A,i)}\,dt\\
 &\qquad\le\frac{T^2}{2}\|w\|_\infty|B_r|
                    \sum_iw_i\omega_i
 \le5T^2\|w\|_\infty|B_r|\sqrt{\log(eW)}.
 \end{split}
 \tag{RI18}
\]

For the actual uncompensated response, use `k_i<=2omega_i` and the
second bound in RI17 instead. Its corresponding expression up to `T`
is at most `20T^2 ||w||_infinity |B_r| sqrt(log(eW))`.
Use `T=2W` in RI18 and its positive independent tail budget RI8--RI9;
use `T=W` and RI10 for the actual response. Both bad masses are then
bounded by the same quantity

\[
 \boxed{\delta_R(r):=\eta+20|B_r|\zeta_R.}
 \tag{RI19}
\]

These are unnormalized full-response bounds, including time, record
and the distinguished response mark. They require neither a fixed-time
response floor nor ordinary-record independence after response selection.

For any fixed `0<alpha<1/6`, choose `r_R=floor(R^alpha)`. Then

\[
 \delta_R(r_R)\le\eta+C_fR^{3\alpha-1/2}
                         \sqrt{\log(R+2)}\longrightarrow0,
 \qquad \gamma_{r_R}\longrightarrow0.
 \tag{RI20}
\]

The convenient explicit choice `alpha=1/12` gives the algebraic error
`C_f R^(-1/4)sqrt(log(R+2))`, in addition to the qualitative critical
magnetization errors. No rate for `gamma_r` or `eta_R` is assumed.

## 5. Removing the independent compensator on the full marked space

With `D_A(i,j,k)=-kappa_(3,mu_A)(sigma_i,sigma_j,sigma_k)>=0`, define
on all nonnegative times, records and ordered triples

\[
 \begin{split}
 d\mathsf I_R&=dt\,\nu_t(A)
       \frac{w_iw_jw_kD_A(i,j,k)}{1+m_i^A},\\
 d\mathsf U_R&=dt\,\nu_t(A)w_iw_jw_kD_A(i,j,k),\\
 d\mathsf N_R&=dt\,\pi_t(A)w_iw_jw_kD_A(i,j,k).
 \end{split}
 \tag{RI21}
\]

The first mark is the arriving pin in `I_R`. Repeated marks are kept.
The same measures can retain full Poisson counts and the complete
preterminal path, using the original conditional kernel of the visited
set. `U_R` and `N_R` are exactly symmetric in their three marks on
that space. No symmetry involving a distinguished future visit in an
infinite iid history is asserted.

The positive difference between the first two measures has mass

\[
 \mathcal E_R:=\|\mathsf U_R-\mathsf I_R\|_1
 =\int_0^\infty E_{\nu_t}
       \sum_i\frac{w_i m_i^A k_i^A}{1+m_i^A}\,dt.
 \tag{RI22}
\]

On the good event, RI16 bounds `m_i^A` by `gamma_r`. On its complement
use RI19. Since `I_R(1)<=1`, this proves

\[
 \boxed{0\le\mathcal E_R\le\gamma_r+\delta_R(r).}
 \tag{RI23}
\]

It follows, with `r=r_R` as in RI20, that

\[
 \boxed{
 \int_0^\infty E_{\nu_t}[-\kappa_{3,\mu_A}(X_R)]\,dt
       =1-a_R+\mathcal E_R\longrightarrow1.}
 \tag{RI24}
\]

This improves the preceding whole-time upper bound of two. It does not
extend the ordinary-record entropy window: it compares two positive
kernels under the same independent record law by a spatial argument.

Because `U_R-I_R` is positive, normalizing gives

\[
 d_{\rm TV}\left(\frac{\mathsf U_R}{\mathsf U_R(1)},
                  \frac{\mathsf I_R}{1-a_R}\right)
 \le\frac{\mathcal E_R}{\mathsf U_R(1)}\longrightarrow0.
 \tag{RI25}
\]

Here `||.||_1` is the finite-measure variation norm, while probability
TV is half that norm. The denominator is paid since
`U_R(1)>=1-e_R->1`. This comparison retains the full record, time,
and all three marks. It can also retain the ordinary infinite iid
location history in the atomic birth representation: the difference
of jump weights is positive, and its expectation is exactly RI22 by
Poisson compensation. The waiting times can be appended with their
unchanged conditional law.

For any permutation `p` of the three marks, exact symmetry of `U_R`
and RI23 give

\[
 d_{\rm TV}\left(\frac{\mathsf I_R}{1-a_R},
                  p_*\frac{\mathsf I_R}{1-a_R}\right)
 \le\frac{\mathcal E_R}{1-a_R}\longrightarrow0
 \tag{RI26}
\]

on the time/preterminal-record/three-mark space. The qualification about
the distinguished next visit in a retained full iid history still applies.

The identical good/bad split under `N_R` proves

\[
 \int m_i^A\,d\mathsf N_R\le\gamma_r+\delta_R(r).
 \tag{RI27}
\]

Thus an individual factor `1/(1+m_i^A)` can also be inserted or removed
in the full actual marked response at vanishing variation cost. This
does not compare `N_R` with `U_R`: their underlying record laws remain
different.

## 6. All three source pairs and three separated neighborhoods

Let

\[
 \rho_R(i,j)=w_iw_jG_{ij},\qquad \sum_{i,j}\rho_R(i,j)=1.
 \tag{RI28}
\]

IB27 and concurrent S3IP31 prove that the observed-pair marginal of
`I_R` is `rho_R` minus a positive remainder of mass `a_R`. Since
`U_R-I_R` has mass `E_R` and `U_R` is symmetric, every pair marginal
of the normalized uncompensated response is within

\[
 \frac{a_R+\mathcal E_R}{\mathsf U_R(1)}
 \tag{RI29}
\]

in TV of `rho_R`. Combining with RI25 proves convergence for every
pair of the normalized compensated response as well. The preceding
factor-two domination for the two pairs involving the arriving pin is
therefore sharpened to the same asymptotic two-point law.

For reference, the actual pure response has the positive pair domination
`N_R^(jk)<=rho_R`. One can either use the existing marked-response
identity or see it directly from the actual record evolution. For
`C_jk(A)=Cov_(mu_A)(sigma_j,sigma_k)`, its generator term is the negative
third response minus the nonnegative regression term. Its selection
term is `Cov_(pi_t)(m_A,C_jk(A))<=0`: the exact all-plus record law is
FKG. Indeed its one-site conditional inclusion probability is
`p_i(1+m_i^A)/(2-p_i+p_i m_i^A)`, with `p_i=1-exp(-2tw_i)`;
it increases with the other pins by FKG for the conditional spin law,
which proves the positive lattice condition for the finite mask law.
Now `m_A` is increasing and `C_jk` is decreasing by GHS. Integrating
from the original covariance to zero after all source sites are pinned
proves the domination, including repeated marks. The all-time mass
`p_R->1` then gives its normalized pair convergence. No signed mixed
source contraction is needed for this argument.

The actual pair law has an elementary mesoscopic separation estimate:

\[
 \rho_R\{|i-j|_\infty\le4r\}
 \le W\|w\|_\infty\chi_{4r}
 \le C_f r^2/\chi_R.
 \tag{RI30}
\]

The last inequality uses the already adopted infrared upper bound,
not a backward susceptibility-record hypothesis. At `r=r_R` from RI20,
this tends to zero. All three pairs therefore have separation greater
than `4r_R` with probability tending to one under any of the three
normalized response measures.

At the same time, RI19 gives pin-free neighborhoods around all three
marks. For `I_R` the distinguished mark has bad mass at most `delta_R`;
`U_R<=2I_R` gives bad mass at most `2delta_R` there. Symmetry of `U_R`
transfers this bound to the other marks, and `I_R<=U_R` transfers it
back. For `N_R`, symmetry applies directly. Thus the union of the
three bad events has probability tending to zero after normalization.

Fix a finite spin set `K subset B_L`. On the event of three disjoint
pin-free `B_(r_R)` neighborhoods, condition the Gibbs law `mu_A` on
all spins outside their union. Nearest-neighbor DLR makes the three
inside systems conditionally independent. Each inside boundary condition
may have either sign; monotone plus/minus couplings show that its
restriction to the translated `K` has TV distance at most
`2|K| gamma_(r_R-L)` from the original critical `K`-marginal. Couple
each of the two laws separately to the plus-box law and use the TV
triangle inequality. For either coupling, the site disagreement is
bounded by the plus/minus disagreement, namely the plus-box
magnetization, at most `gamma_(r_R-L)` by domain comparison.

Tensorizing these three finite conditional comparisons, then averaging
the exterior, proves

\[
 \boxed{
 E_{\widehat{\mathsf R}_R}
 d_{\rm TV}\left(
   \mathcal L_{\mu_A}
       (\sigma_{i+K},\sigma_{j+K},\sigma_{k+K}),
   (\mu|_K)^{\otimes3}\right)\longrightarrow0,
 \quad \mathsf R_R\in\{\mathsf I_R,\mathsf U_R,\mathsf N_R\}.}
 \tag{RI31}
\]

The hat denotes normalization by the actual positive response mass.
The expectation includes the error-one bad event. Overlapping sites
or repeated marks lie in the vanishing separation exception. RI31 is
uniform for each fixed finite `K`, and can be used for bounded local
background observables. It is not an assertion about renormalized
continuum insertions or an unbounded local operator family.

## 7. Relation to the exact iid curvature stopping law

The companion [iid-formation-curvature.md](iid-formation-curvature.md)
constructs a positive curvature-drop law from
`log(1+C_ij^A/[(1+m_i^A)(1+m_j^A)])`. Under its normalized law the
entire iid location history and the observed pair are exactly independent;
the selected arrival is a genuine quantile stopping time. Its full marked
variation comparison to the compensated independent response has error
`b_R/2+(10A_f+3)eta_R`.

Combining that theorem with RI23--RI25 gives a whole-time comparison
of the **uncompensated** independent nonlinear response to the same
exact unbiased-history stopping experiment. The comparison retains
the complete iid history, selected index, observed pair, arriving pin
and appended waiting times. RI31 also transfers to the curvature law,
because it tests a bounded function of those same retained variables.
The selected stopping index remains correlated with the history and
pair; it is not sampled independently of the Ising response.

The companion's exact first and second count moments have a vanishing
late tail carrying their leading contribution. Variation convergence
therefore does not transport those unbounded moments without a separate
uniform-integrability estimate. No such estimate is supplied here.

## 8. Limits, failure boundary and sources

All inputs have the original-model scope. At each fixed `R`, the source
and all possible pin sets are finite. First exhaust by free outer boxes
with the original infinite-state normalization. The DSS tails, GHS,
FKG, conditional finite-source moments and fixed finite record formulas
pass to the limit. For RI16, enlarge the outer box to contain all the
translated `B_r(i)` under consideration before taking this limit.
All-time statements then follow from positive finite-state record
budgets and the explicitly bounded tails. Only afterwards does `R`
increase. No infinite current-component finiteness assumption or
infinite covariance inverse is used.

The isolated sites do not imply a short response clock. Their pin-free
balls have radius `R^alpha` with `alpha<1/6`, which is microscopic
relative to the source radius. All record interactions at larger
distances remain present. Likewise, small individual `m_i^A` does not
make the cumulative formation energy or the actual clock calibration
negligible. The global factor `exp(-F(t))` in the actual count law is
not removed by RI27. Whole-time actual/independent record TV, positive
response at `O(W_R)` iid visits, a positive Binder floor and the full
fixed-model conformal-limit proposition remain open.

Sources and attribution:

- [independent-birth-response.md](independent-birth-response.md),
  IB4--IB13, IB20a, IB27 and RT3--RT14: binary pin identity, record
  sandwich, positive budgets and the earlier bounded-window compensator.
- Session 3 [independent-pin-flow][S3IP] at `c2dee357`, read in full:
  IP15 gives `e_R`; IP18--IP20 gives the arbitrary-record sub-Gaussian
  modulus; IP30--IP35 gives the compensated marked response and iid
  representation. RI14 retains the individual modulus to pay the new
  spatial exceptional-event bound. The shared independent-flow and
  DSS inputs are not relabeled as new.
- Session 3 [pin-selection][S3PS]: the actual pure response has mass
  tending to one and positive full-time tails. [Response-count][S3CT]
  retains its calibrated actual-record clock. Those source and clock
  conventions are unchanged here.
- [sparse-boundary-pins.md](sparse-boundary-pins.md), SBP7--SBP8,
  and [annular-variance.md](annular-variance.md), AV3: the explicitly
  adopted `V_R(f) asymp R^3 chi_R` and reflected-current consequence
  `chi_R>=cR^(4/3)`. Their primary source is
  [Duminil-Copin--Panis, arXiv:2404.05700v2][DCP], at the scopes
  already documented there. RI5 is the new use of that lower bound.
- [Ding--Song--Sun, arXiv:2107.09243v3][DSS], Corollary 1.3/(1.4):
  arbitrary-real-field entrywise covariance domination, contracted
  only against positive source coefficients.
- [Aizenman--Duminil-Copin--Sidoravicius, arXiv:1311.1937v3][CONT],
  Theorem 1.2 and Corollaries 1.4--1.5: critical continuity in the
  original three-dimensional nearest-neighbor model. It pays both
  `eta_R->0` and `gamma_r->0`, with no rate assumption.
- The companion curvature-stopping theorem is a separate derivation
  in this batch; its exact unbiased history and its count-moment
  limitations are retained in Section 7.

[S3IP]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/independent-pin-flow.md
[S3PS]: https://github.com/TheorySwampland/ising-model-cache/blob/03379889abc8a43153f23263f4d49e7928d4ee2e/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-selection.md
[S3CT]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/response-count.md
[DCP]: https://arxiv.org/html/2404.05700v2
[DSS]: https://arxiv.org/html/2107.09243v3
[CONT]: https://arxiv.org/html/1311.1937v3
