# Uniform covariance levels under the actual nonlinear response

Date: 2026-10-29 (UTC). Continuation baseline: `main@9d328408`.
The complete ENTRY was reread. These are exploratory author derivations,
not independent verification or a literature-priority claim.

## 1. Result and the scale information it retains

The preceding response-site isolation theorem removes the arriving-pin
denominator over the whole time axis. It also makes the conditional
magnetization at a response-selected birth site small. This note uses
that information to identify another observable of the selected record:
the fraction of an original covariance that remains just before the
response jump.

For the prescribed original variance-one positive critical source, under
either the independent nonlinear response or the actual reweighted
magnetic-record nonlinear response:

* the conditional source variance has limiting law uniform on `[0,1]`;
* the relative conditional covariance at the two observed response marks
  has limiting law uniform on `[0,1]`, jointly with their original
  source-weighted two-point law;
* by the already proved mark symmetry, this assertion holds for any of
  the three pairs of response marks.

The second statement allows arbitrary bounded tests of the microscopic
pair, uniformly over the tests. Convergence in the level coordinate is
weak, with an explicit uniform distribution-function bound. It is not
total variation to a continuous law: at each fixed source scale the
conditional covariance levels have finite support.

For the independent history there is a stronger coupling. The relative
covariance level is close to the independent uniform threshold in FC's
exact stopping construction, while retaining the entire iid location
history and the observed pair. The selected index remains a function of
that history, pair and threshold. None of these assertions makes its
physical time bounded.

## 2. Original source, records, and positive budgets

Use the infinite critical free state on the prescribed cubic lattice.
Let

\[
 X=\sum_{i\in S}w_i\sigma_i,\quad w_i>0,\quad
 \mu X^2=1,\quad W=\sum_iw_i,\quad
 g_{jk}=\mu(\sigma_j\sigma_k),\quad
 \rho(j,k)=w_jw_kg_{jk},\quad\sum_{j,k}\rho(j,k)=1.
 \tag{CL1}
\]

The original smooth compact profile and its original infinite-state
variance define the weights; no pinned or restricted source is
renormalized. For `A subset S`, write

\[
 \mu_A=\mu(\,\cdot\mid\sigma_A=+),\quad
 m_i^A=\mu_A\sigma_i,\quad m_A=\mu_AX,\quad
 C_{jk}(A)=\operatorname{Cov}_{\mu_A}(\sigma_j,\sigma_k),\quad
 v_A=\sum_{j,k}w_jw_k C_{jk}(A),\quad
 D_{ijk}(A)=-\kappa_{3,\mu_A}(\sigma_i,\sigma_j,\sigma_k).
 \tag{CL2}
\]

GHS and FKG give nonnegative means, `D>=0`, and
`0<=C_jk(A)<=g_jk`, with covariance decreasing under plus pins.
Pinned coordinates and repeated marks are retained. Pairs of zero
original covariance have zero weight and may be omitted.

Let `nu_t` be independent births with rates `w_i`. Let `pi_t` be the
actual all-plus record law whose spin mixture is the physical tilt
`mu_t=exp(tX-F(t))mu`. The exact finite-state evolutions are

\[
 \frac d{dt}E_{\nu_t}H=E_{\nu_t}L_0H,\qquad
 L_0H(A)=\sum_iw_i[H(A+i)-H(A)],
 \tag{CL3}
\]

\[
 \frac d{dt}E_{\pi_t}H
 =E_{\pi_t}LH+\operatorname{Cov}_{\pi_t}(m_A,H),\qquad
 LH(A)=\sum_iw_i(1+m_i^A)[H(A+i)-H(A)].
 \tag{CL4}
\]

CL4 is an evolution identity for the actual marginal records, with its
selection term retained; it does not identify these marginals with an
unweighted Markov birth process. The record law is FKG: its one-site
conditional inclusion probability is
`p_i(1+m_i^A)/(2-p_i+p_i m_i^A)`, `p_i=1-exp(-2tw_i)`, increasing in
the other pins.

The two nonlinear measures used first are

\[
 \begin{split}
 d\mathsf I&=dt\,\nu_t(A)
       \frac{w_iw_jw_kD_{ijk}(A)}{1+m_i^A},\\
 d\mathsf N&=dt\,\pi_t(A)w_iw_jw_kD_{ijk}(A).
 \end{split}
 \tag{CL5}
\]

The first mark is the birth mark. For a common treatment let
`P_t=nu_t` or `pi_t`, set respectively
`lambda_i(A)=w_i` or `w_i(1+m_i^A)`, and define

\[
 n_i^{jk}(A)=\frac{D_{ijk}(A)}{1+m_i^A},\qquad
 r_i^{jk}(A)=\frac{C_{ji}(A)C_{ki}(A)}{(1+m_i^A)^2},\qquad
 \Delta_i C_{jk}=C_{jk}(A)-C_{jk}(A+i)
                  =n_i^{jk}+r_i^{jk}.
 \tag{CL6}
\]

Then `dt P_t lambda_i w_j w_k n_i^(jk)` is respectively `I` or `N`.
Denote this common measure by `R`, and put

\[
 \begin{split}
 a&=\int_0^\infty E_{P_t}
       \sum_{i,j,k}\lambda_i w_jw_k r_i^{jk}\,dt,\\
 s&=0\quad(P=\nu),\qquad
 s=\int_0^\infty-\operatorname{Cov}_{\pi_t}(m_A,v_A)\,dt
       \quad(P=\pi),\\
 p&=\mathsf R(1)=1-a-s,\qquad
 B=\int m_i^A\,d\mathsf R.
 \end{split}
 \tag{CL7}
\]

All `a,s,B` are nonnegative. The first two are the regression and
selection terms in the exact variance budget. The previously paid
original-model results give

\[
 a_\nu\le(2A_f+1)\eta_R\longrightarrow0,\qquad
 a_\pi+s_\pi=1-p_\pi\longrightarrow0,
 \tag{CL8}
\]

and response-site isolation gives, for both choices,

\[
 B\le\beta_R:=\gamma_{\lfloor R^{1/12}\rfloor}+\eta_R
       +C_fR^{-1/4}\sqrt{\log(R+2)}\longrightarrow0.
 \tag{CL9}
\]

Here `eta_R=m_c(W_R max w_R)` and `gamma_r` is the ordinary plus-box
center magnetization. CL8 is adopted from the shared independent-flow
and actual all-time selection theorems. CL9 is RI19--RI27. No
quantitative rate for the actual selection remainder is added here.

## 3. A relative jump estimate without a lower covariance bound

The positive-field ghost form of the Lebowitz pairing inequality gives
the useful pointwise bound

\[
 0\le D_{ijk}(A)\le2m_i^A C_{jk}(A).
 \tag{CL10}
\]

For completeness, represent all nonnegative conditional fields by one
ghost spin. In that zero-field extension, the fourth-deficit pairing
bound with the pair `(i,ghost)` gives
`D4(i,j,k,ghost)<=2 m_i^A mu_A(sigma_j sigma_k)`.
The exact relation is
`D_ijk=D4(i,j,k,ghost)-2m_i^A m_j^A m_k^A`.
Subtracting gives CL10. Hard plus limits and repeated indices are
allowed; if a coordinate is pinned, the relevant cumulant is zero.
This is the uncontracted version of IB/RT12.

Fix `j,k`, write `g=g_jk`, `C=C_jk(A)`, and `delta=Delta_i C_jk`.
Since `0<=delta<=C<=g`, CL6 and CL10 imply

\[
 \frac{\delta^2}{g}
 \le2m_i^A\delta+r_i^{jk}.
 \tag{CL11}
\]

Indeed `n_i^(jk)<=2m_i^A C`, so multiply
`delta<=2m_i^A C+r_i^(jk)` by `delta/g`; use `C/g<=1` and
`delta/g<=1`. Multiplying CL11 by the actual rate and the observed-pair
weights, then integrating, gives

\[
 \boxed{
 \int_0^\infty E_{P_t}\sum_{i,j,k}
   \lambda_iw_jw_k\frac{(\Delta_iC_{jk})^2}{g_{jk}}\,dt
 \le2B+3a.}
 \tag{CL12}
\]

The denominator is the actual pair covariance, however small. It
cancels against a positive jump budget; no pointwise lower correlation
estimate or exclusion of distant pairs is used. This is the estimate
that allows a relative covariance level to be followed over all time.

## 4. Nonlinear potentials of an observed covariance

For each ordered pair choose a function `h_jk:[0,1] -> R` with
`sup|h_jk|<=b` and Lipschitz constant at most `l`, uniformly in the
pair. Define

\[
 H_{jk}(A)=g_{jk}\int_0^{C_{jk}(A)/g_{jk}}h_{jk}(u)\,du.
 \tag{CL13}
\]

The exact one-step estimate is

\[
 \left|H_{jk}(A)-H_{jk}(A+i)
       -h_{jk}(C_{jk}(A)/g_{jk})\Delta_iC_{jk}\right|
 \le\frac l{2g_{jk}}(\Delta_iC_{jk})^2.
 \tag{CL14}
\]

For the actual magnetic record, the selection term is also paid without
forgetting the pair. Both `b C_jk+H_jk` and `b C_jk-H_jk` increase
as functions of `C_jk`, hence decrease when plus pins are added.
Since `m_A` increases and `pi_t` is FKG,

\[
 |\operatorname{Cov}_{\pi_t}(m_A,H_{jk})|
 \le b[-\operatorname{Cov}_{\pi_t}(m_A,C_{jk})].
 \tag{CL15}
\]

The weighted sum of the right side integrates to `b s`. This argument
allows signed `h_jk`; it does not require a sign for a fourth cumulant
or for a second pin-variance difference.

Initially `C_jk=g_jk`; at complete source pinning it is zero. Integrate
CL3 or CL4 for CL13, insert CL6, and use CL12--CL15. The result is the
finite-measure identity with its full error budget:

\[
 \boxed{
 \left|\int h_{jk}\!\left(\frac{C_{jk}(A)}{g_{jk}}\right)d\mathsf R
       -\sum_{j,k}\rho(j,k)\int_0^1h_{jk}(u)\,du\right|
 \le b(a+s)+l(B+\tfrac32a).}
 \tag{CL16}
\]

For `p>0`, normalization is explicit:

\[
 \boxed{
 \left|E_{\widehat{\mathsf R}}
       h_{jk}\!\left(\frac{C_{jk}(A)}{g_{jk}}\right)
       -\sum_{j,k}\rho(j,k)\int_0^1h_{jk}(u)\,du\right|
 \le\frac{2b(a+s)+l(B+\tfrac32a)}p.}
 \tag{CL17}
\]

Here the hat means division by the actual response mass `p`. CL8--CL9
pay every term as `R` grows. In particular the level becomes uniform
and asymptotically independent of the observed pair in this test class,
even when the pair test changes with `R`.

Approximate `1_[0,z]` from above and below with slopes at most
`1/epsilon`, and take `h_jk` to be this approximation times the
indicator of any set `E` of ordered pairs. CL17 yields, uniformly in
`z in [0,1]` and `E`, for sufficiently large `R`,

\[
 \left|\widehat{\mathsf R}
   \{(j,k)\in E,\ C_{jk}(A)/g_{jk}\le z\}-z\rho(E)\right|
 \le C\sqrt{B+a+s}.
 \tag{CL18}
\]

Constants can be enlarged to cover vanishing error exactly by a limit
in `epsilon`. For every fixed nonnegative integer `q`, CL17 also gives

\[
 E_{\widehat{\mathsf R}}
   h(j,k)\left(\frac{C_{jk}(A)}{g_{jk}}\right)^q
 -\frac1{q+1}\sum_{j,k}\rho(j,k)h(j,k)\longrightarrow0
 \quad\text{uniformly for }|h|\le1.
 \tag{CL19}
\]

These bounded moments are not count moments. No uniform integrability
of the selected count is needed or inferred.

## 5. Source-variance level and all three pairs

The same proof applies directly to `v_A` with original value one.
Its jump is
`ell_i=k_i/(1+m_i)+delta_i^2`, where
`k_i=-kappa_3(X,X,sigma_i)` and `delta_i=Cov_A(X,sigma_i)/(1+m_i)`.
The contracted CL10 gives `k_i<=2m_i v_A`. Thus CL11--CL12 and the
selection comparison hold with `C/g` replaced by `v_A`, using exactly
the same `a,s,B`. In particular

\[
 \boxed{\mathcal L_{\widehat{\mathsf R}}(v_A)
          \Longrightarrow\operatorname{Unif}[0,1],
 \qquad E_{\widehat{\mathsf R}}v_A^q\longrightarrow\frac1{q+1}.}
 \tag{CL20}
\]

In the actual magnetic case the variable here is the random conditional
record variance, and CL15 explicitly pays its selection. It is not
being replaced by the deterministic tilted variance `F''(t)`.

Let `U` be the independent uncompensated measure from RI21. Its
positive difference from `I` has mass `B_nu`, and
`U(1)=1-a_nu+B_nu ->1`. RI25 therefore transfers CL17--CL20 to its
normalized law, with additional bounded-test error at most
`2b B_nu/U(1)`.

`U` and the actual `N` are exactly symmetric in their three marks on
the time/preterminal-record/mark space. Hence CL17--CL19 hold for each
of their three observed pairs. The vanishing normalized variation
between `I` and `U` transfers the same conclusion to the other two
pairs of the compensated measure. This does not assert independence
between the three levels, or between a pair level and `v_A`.

## 6. Identifying FC's independent threshold with the covariance level

Retain FC's complete iid history `omega=(I_1,I_2,...)` and an observed
pair `(j,k)`, and put

\[
 \psi_{jk}(A)=\log\left(1+
   \frac{C_{jk}(A)}{(1+m_j^A)(1+m_k^A)}\right),\quad
 \psi_{jk}^*=\log(1+g_{jk}),\quad
 \kappa_*=\sum_{j,k}w_jw_k\psi_{jk}^*.
 \tag{CL21}
\]

FC's normalized curvature-drop law `C_hat` is obtained by drawing the
entire ordinary iid history, an independent pair of law
`nu_log(j,k)=w_jw_k psi_jk^*/kappa_*`, and an independent uniform
`U_0` on `(0,1)`. Stop at the first `J` with
`psi_jk(A_J)<=U_0 psi_jk^*`. In this section `C_hat` names that
probability law; it is different from the covariance matrix.

For a selected jump let `Delta psi=psi(A_(J-1))-psi(A_J)` and
`n=D_(I_J,j,k)(A_(J-1))/(1+m_(I_J))`. FC23 gives the full atomic
finite-measure bound

\[
 \|\mathsf C-\mathsf I\|_1\le
 \varepsilon_R:=\tfrac12\mathfrak b_R+(10A_f+3)\eta_R,
 \qquad \mathfrak b_R=\sum_{j,k}w_jw_kg_{jk}^2,
 \quad \kappa_*\ge\log2.
 \tag{CL22}
\]

This retains the selected index, history and all marks. By CL10 and
`psi^* >=(log2)g`,

\[
 \frac{(\Delta\psi)^2}{\psi^*}
 \le\frac{2}{\log2}m_{I_J}\Delta\psi
           +|\Delta\psi-n|.
 \tag{CL23}
\]

To verify it, use `0<=Delta psi<=psi^*`, split one factor as
`n+(Delta psi-n)`, and bound `n/psi^*` by `2m_(I_J)/log2`.
Summing the actual positive jump weights gives

\[
 E_{\widehat{\mathsf C}}
 \frac{\Delta\psi}{\psi^*}
 \le\frac{(2/\log2)B_\nu+
                 (1+2/\log2)\varepsilon_R}{\kappa_*}
 \longrightarrow0.
 \tag{CL24}
\]

Since `U_0` lies between the pre-jump and post-jump potential levels,
CL24 is a paid mean overshoot estimate. It retains the complete iid
history and observed pair with which `U_0` was sampled independently.

It remains to replace logarithmic potential by the covariance itself.
For `0<=C<=g<=1` and `m_j,m_k in [0,1]`, elementary logarithm bounds give

\[
 \left|\frac{\log(1+C/[(1+m_j)(1+m_k)])}{\log(1+g)}
                  -\frac Cg\right|
 \le g+m_j+m_k.
 \tag{CL25}
\]

Indeed set `q=C/[g(1+m_j)(1+m_k)]`. The logarithmic ratio is between
`q` and `q+g`, while `|q-C/g|<=m_j+m_k`.
The exact pair marginal of `C_hat` bounds `E g` by
`mathfrak b_R/kappa_*`. Moreover `I<=U<=2I` and symmetry of `U`
on the projected preterminal-record/three-mark space show that each
observed-mark magnetization has unnormalized `I` mean
at most `2B_nu`. CL22 transfers these bounded tests. Therefore

\[
 \boxed{
 E_{\widehat{\mathsf C}}
 \left|\frac{C_{jk}(A_{J-1})}{g_{jk}}-U_0\right|
 \le\frac{(4+2/\log2)B_\nu+
       (3+2/\log2)\varepsilon_R+\mathfrak b_R}{\kappa_*}
 \longrightarrow0.}
 \tag{CL26}
\]

The post-jump covariance has the same conclusion. In fact CL12 and
`n<=Delta C` imply the additional bound

\[
 E_{\widehat{\mathsf C}}
 \frac{C_{jk}(A_{J-1})-C_{jk}(A_J)}{g_{jk}}
 \le\frac{2B_\nu+3a_\nu+\varepsilon_R}{\kappa_*}
 \longrightarrow0.
 \tag{CL27}
\]

FC23 and RI25 transfer this coupling statement to compensated and
uncompensated independent response by maximal coupling of their full
marked laws. Also `d_TV(nu_log,rho)<=1-kappa_*<=mathfrak b_R/2`.
Consequently one may couple the response's complete history, observed
pair and covariance level to

\[
 Q_{\rm iid}\otimes\rho\otimes\operatorname{Unif}[0,1]
 \tag{CL28}
\]

so that the history and pair agree except on an event of probability
tending to zero, and the mean difference of the level from the uniform
coordinate tends to zero. Independent waiting times may be appended
unchanged. The selected index is retained in the comparison to the
actual quantile construction; it is not an independent coordinate in
CL28. No analogous full-history product assertion is made for `pi_t`.

## 7. Limits, remaining estimate and sources

At fixed `R` there are finitely many source sites and pin masks. The
algebra first holds in a finite free graph, with raw initial variance
`v` replacing one and raw pair mass `v`. Keep the original infinite-state
source coefficients while exhausting by free outer graphs. All
conditional finite-source moments converge; the original variance tends
to one. GHS, the ghost pairing bound and FKG pass at fixed source and
pin mask. The independent cover time has an exponential tail depending
only on these fixed positive weights. For the actual marginals the
stochastic sandwich and positive variance evolution give the endpoint
and tail budgets. The nonlinear selection bound CL15 is dominated by
that same positive budget. This justifies the whole-time identities
before taking `R` to infinity. No infinite-current-component law is
needed in this note.

The result determines levels visited by nonlinear response, not the
rate at which they are reached. In particular it does not turn the
independent threshold into a bounded-time stopping rule. Nor does it
prove scalar shrinkage of the entire covariance matrix: different pair
levels may remain correlated in an unrestricted way. A fixed positive
response fraction uniformly in R at bounded normalized time, the
original Binder floor, and the full conformal-limit proposition
remain open.

During consolidation, session 3's
[pin-driver-onset, PO29](https://github.com/TheorySwampland/ising-model-cache/blob/f76b3397dc11a6b3e66f22441d6054db5b4dd5e0/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-driver-onset.md)
was read in full. It pays a positive finite-scale pure nonlinear
response within \(\lceil W_R\rceil\) ordinary iid visits, bounded
below by \(c_f\min\{B_R^{5/4},B_R^{5/2}/M_R^2\}\), where
\(B_R=-\kappa_4(X_R)\). The new exact domination FC35--FC36
preserves this small signal for the FC stopping law; the current
lift inherits it by positive thinning. The lower bound may vanish.
The absolute whole-time errors in CL16--CL28 do not give a conditional
uniform-level limit inside that early window without an additional
relative error estimate.

Sources and adopted scopes:

* [response-site-isolation.md](response-site-isolation.md), RI19--RI31:
  response-weighted magnetization bound, entire-time compensator removal,
  symmetry and pair laws. Those conclusions are inputs to CL9 and CL25.
* [iid-formation-curvature.md](iid-formation-curvature.md), FC11--FC24:
  exact iid history/pair/threshold construction and its full marked
  comparison. CL24--CL28 identify its threshold with a conditional
  covariance level; they do not re-claim the construction.
* [independent-birth-response.md](independent-birth-response.md), IB and
  RT9--RT14, and [pin-selection.md](pin-selection.md), PS21--PS23:
  exact positive variance budgets and their physical record conventions.
* Concurrent session 3's
  [independent-pin-flow at c2dee357](https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/independent-pin-flow.md)
  and [pin-selection](https://github.com/TheorySwampland/ising-model-cache/blob/97a289a29b8558ba4271c1944680026f6a962950/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-selection.md):
  the sharper independent regression estimate and the actual nearly
  complete all-time nonlinear mass, already read and adopted in RI.
* The zero-field Lebowitz pairing inequality and positive-field GHS,
  at the finite-graph scopes already retained in RT12. CL10 supplies
  the uncontracted ghost calculation, including repeated marks.

Only this unit's work note was created. No other unit was modified.
