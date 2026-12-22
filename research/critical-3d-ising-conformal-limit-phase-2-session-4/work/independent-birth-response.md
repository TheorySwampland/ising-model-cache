# Nonlinear response under independent pin births

Date: 2026-10-29 (UTC). Continuation baseline: `main@97a289a2`.
The complete ENTRY was reread. These are exploratory author derivations,
not an independent review or a literature-priority claim.

Continuation after `03379889` (2026-10-28 America/Los_Angeles):
[response-site-isolation.md](response-site-isolation.md), RI19--RI31,
now removes this independent birth compensator over the whole time axis,
proves that the uncompensated mass tends to one, and identifies all three
pair marginals and separated local backgrounds. The complete actual and
independent record laws are still different. The companion
[iid-formation-curvature.md](iid-formation-curvature.md), FC11--FC34,
gives an exact unbiased-history stopping law, a full marked comparison,
and the rare late-tail obstruction to using count moments for fixed-time
capture. The finite-time estimates below remain valid.

## 1. Outcome and distinction between the response laws

Independent exponential pin births have an exact positive variance
evolution, with no record-selection covariance. Its third-cumulant
kernel contains the factor `1/(1+m_i^A)` at the arriving site. This
factor is retained throughout; the kernel is not identified with the
uncompensated third cumulant under the actual magnetic record.

For the original variance-one critical source, an explicit growing time
`T_R` captures `1-o(1)` of this independent-birth nonlinear response.
At that same time the expected conditional variance and the Gaussian
Schur predictor energy both tend to zero. Consequently the independent
pin record has nonlinear Schur slack tending to one in probability.
The pin density tends to zero. This conclusion uses a stochastic time
comparison valid for every time, rather than extending a bounded-time
entropy approximation beyond its proved window.

The full positive response also has an exact observed-pair marginal
and an exact Gamma posterior for time conditional on its Poisson counts.
A separate bounded-kernel estimate transfers the complete marked
response from the actual record to independent records on a specified
growing window. That window is not asserted to contain the near-complete
response time.

For the ordinary physical exterior layer, the same binary identity has
an additional consequence: critical continuity makes the accumulated
single-pin regression cost vanish **in every complete ordering** of
the actual boundary sites. On the already proved good radii, a fixed
fraction of variance is therefore removed by the positive nonlinear
terms. Independent rate-one births capture that boundary endpoint by
site clock `4 log(R+2)`. This does not put the endpoint at a fixed
variance-normalized source time.

Session 3's [pin-selection][S3PS] already proves near-complete integrated
nonlinear response for the actual reweighted magnetic record. Its
[pin-poissonization][PP] proves complete-record entropy and compact-time
independent realizability. During publication, its concurrent
[independent-pin-flow at c2dee357][S3IP] was read in full. IP8--IP17,
IP29--IP35 obtain the same independent generator, whole-time nonlinear
budget, factor-two comparison, growing horizon, observed-pair marginal
and Gamma clock. Those are **shared concurrent results**, not a priority
claim here. Its full-time regression estimate is sharper, of order
`eta_R`, and is adopted in IB20a below. Its iid-history and finite-prefix
theorems are additionally credited in Section 6.

The further own-unit consequences are the near-complete nonlinear Schur
slack, the stronger Hellinger window and paid birth compensator for full
marked-response transfer, and the physical-boundary regression estimate.
The uniform DSS response kernel used in the transfer is also a shared
concurrent input, appearing in that note's IP18--IP24. None supplies a
positive fixed-time response floor.

## 2. The independent generator and its exact positive budget

Initially let `mu` be a finite zero-field free ferromagnetic Ising law.
Take a finite source with positive coefficients on its support `S`:

\[
 X=\sum_{i\in S}w_i\sigma_i,\quad
 v=\mu X^2>0,\quad W=\sum_iw_i,\quad
 G_{ij}=\mu(\sigma_i\sigma_j),\quad
 c_i=\mu(X\sigma_i),\quad M=\max_{i\in S}c_i.
 \tag{IB1}
\]

For `A subset S`, let `mu_A=mu(.|sigma_A=+)` and write

\[
 m_i^A=\mu_A\sigma_i,\quad m_A=\mu_A X,\quad
 v_A=\operatorname{Var}_{\mu_A}X,\quad
 d_i^A=\operatorname{Cov}_{\mu_A}(X,\sigma_i),\quad
 k_i(A)=-\kappa_{3,\mu_A}(X,X,\sigma_i).
 \tag{IB2}
\]

All-plus conditioning is the limit of positive local fields. GKS and
GHS give `0<=m_i^A<=1`, `0<=d_i^A<=c_i`, and `k_i(A)>=0`.
Already pinned coordinates have `d_i^A=k_i(A)=0`.

Let independent Poisson clocks of rates `w_i` run from time zero, and
let `A_t` contain the sites whose clocks have rung. Repeated rings do
not change the set. Its law and generator are

\[
 \nu_t=\bigotimes_{i\in S}\operatorname{Bernoulli}(1-e^{-tw_i}),
 \qquad
 (L_0f)(A)=\sum_iw_i[f(A\cup\{i\})-f(A)].
 \tag{IB3}
\]

This is the explicit-rate convention of PP, not the earlier
`tanh(tw_i)` product convention. Binary conditioning gives exactly

\[
 m_{A+i}-m_A=\frac{d_i^A}{1+m_i^A},\qquad
 v_A-v_{A+i}
 =\frac{k_i(A)}{1+m_i^A}
       +\frac{(d_i^A)^2}{(1+m_i^A)^2}.
 \tag{IB4}
\]

For example, substitute
`mu_(A+i)Y=mu_A Y+Cov_A(Y,sigma_i)/(1+m_i^A)` first for `Y=X`
and then for `Y=X^2`; subtracting the squared new mean gives IB4.
No assertion about a higher cumulant of the record law enters it.

Define the compensated nonlinear rate and the regression rate by

\[
 K_A^0=\sum_i\frac{w_i k_i(A)}{1+m_i^A},\qquad
 a_A^0=\sum_i\frac{w_i(d_i^A)^2}{(1+m_i^A)^2}.
 \tag{IB5}
\]

Both are nonnegative. The ordinary Markov generator gives

\[
 \boxed{
 -\frac d{dt}E_{\nu_t}v_A
       =E_{\nu_t}(K_A^0+a_A^0),\qquad
 a_A^0\le M L_0m_A.}
 \tag{IB6}
\]

The last inequality follows term by term from
`0<=d_i^A/(1+m_i^A)<=c_i<=M`. In particular, with
`R_0(T)=integral_0^T E_nu a_A^0 dt`,

\[
 R_0(T)\le M E_{\nu_T}m_A,\qquad
 \int_0^T E_{\nu_t}K_A^0\,dt
       =v-E_{\nu_T}v_A-R_0(T).
 \tag{IB7}
\]

All source sites are eventually pinned almost surely, so `v_(A_t)->0`.
Monotone convergence in this finite-state process yields

\[
 \int_0^\infty E_{\nu_t}(K_A^0+a_A^0)\,dt=v.
 \tag{IB8}
\]

The identities also hold for a different positive observed source `F`
and births on a different finite set, replacing `k_i` by
`-kappa_3(F,F,sigma_i)`, `d_i` by `Cov(F,sigma_i)`, and `M` by the
maximum original observed covariance over the birth sites. The endpoint
variance need not then be zero. Section 8 uses precisely this extension.

## 3. An all-time factor-two comparison with the actual record

Write `F(t)=log mu exp(tX)` and `mu_t=exp(tX-F(t))mu`. The actual
magnetic pin record has the previously derived law

\[
 \pi_t(A)=\frac{\prod_{i\in A}p_i\prod_{i\notin A}(1-p_i)
                    \,\mu(\sigma_A=+)}
                    {e^{-tW}\mu e^{tX}},\qquad
 p_i=1-e^{-2tw_i}.
 \tag{IB9}
\]

Its conditional spin law is the original `mu_A` and its spin marginal
is `mu_t`. Given the other coordinates of the record, its conditional
inclusion probability at `i` is

\[
 \frac{p_i(1+m_i^A)}{2-p_i+p_i m_i^A}
 \in\left[\tanh(tw_i),\,p_i\right].
 \tag{IB10}
\]

For `x>=0`, `tanh x>=1-e^{-x}`; multiplying by `1+e^{-2x}` reduces
this to `e^{-x}(1-e^{-x})^2>=0`. Coupling finite-coordinate heatbath
refreshes with common uniforms therefore proves, for every `t>=0`,

\[
 \boxed{\nu_t\preceq\pi_t\preceq\nu_{2t}.}
 \tag{IB11}
\]

Indeed the product-chain thresholds bound every conditional threshold
in IB10, and stationary couplings preserve the order. This statement
compares fixed-time set laws. It does not identify the time-dependent
actual record process with independent clocks.

The functions `m_A` and `-v_A` increase when plus pins are added.
The total-variance identity in the actual record and IB11 consequently
give, with `s_nu(t)=E_(nu_t)v_A`,

\[
 s_\nu(2t)\le E_{\pi_t}v_A\le s_\nu(t),\qquad
 E_{\nu_t}m_A\le F'(t),\qquad
 E_{\pi_t}v_A\le F''(t).
 \tag{IB12}
\]

Thus the independent regression satisfies the useful all-time bound

\[
 \boxed{R_0(T)\le M F'(T),\qquad
             s_\nu(2T)\le F''(T).}
 \tag{IB13}
\]

These order bounds require no small entropy, total variation, or
`TM<1` premise. The compensator in IB5 is what permits an exact
independent evolution without a selection term.

## 4. Near-complete critical response before a paid growing time

Now use the prescribed infinite critical free state on `Z^3`. Fix a
nonzero nonnegative compact smooth profile `f`, positive on some open
set, and retain its original variance normalization:

\[
 X_R=\frac{\sum_i f(i/R)\sigma_i}{\sqrt{V_R(f)}},\qquad
 w_{R,i}=\frac{f(i/R)}{\sqrt{V_R(f)}},\qquad
 \operatorname{Var}_\mu X_R=1.
 \tag{IB14}
\]

Zero weights are omitted. The existing original-state row and
susceptibility comparisons, with constants depending only on `f`, give

\[
 \rho_R=\sqrt{\chi_R/R^3},\quad
 W_R\asymp\rho_R^{-1},\quad M_R\le C_f\rho_R,\quad
 M_RW_R\le A_f,\quad
 H_R:=W_R\|w_R\|_\infty\asymp\chi_R^{-1}\longrightarrow0.
 \tag{IB15}
\]

Here `chi_R=sum_(x in B_R)G(0,x)`; rescaling a fixed profile support
changes only constants. In particular `W_R` tends to infinity. Let
`m_c(h)` denote the infinite critical magnetization with a homogeneous
field of strength `h` in the exponent, and put

\[
 \eta_R=m_c(H_R),\quad \widehat\eta_R=m_c(2H_R),\quad
 s_R=W_R\sqrt{\eta_R},\qquad T_R=2s_R.
 \tag{IB16}
\]

Critical continuity gives `eta_R,widehat eta_R ->0`. GHS and domination
by a homogeneous field give, for each `s>0`,

\[
 F_R''(s)\le F_R'(s)/s
       \le \frac{W_R}{s}\,m_c(s\|w_R\|_\infty).
 \tag{IB17}
\]

The first inequality integrates the decreasing nonnegative function
`F_R''` from zero, since `F_R'(0)=0`. Since `eta_R<=1`, IB16--IB17
give `F_R''(s_R)<=sqrt(eta_R)`. Similarly
`F_R'(T_R)<=W_R widehat eta_R`. Applying IB13 yields

\[
 \boxed{
 E_{\nu_{T_R}}v_A\le\sqrt{\eta_R},\qquad
 R_0(T_R)\le A_f\widehat\eta_R.}
 \tag{IB18}
\]

The entire remaining response after `T_R` has mass at most
`s_nu(T_R)`. Combining this observation with IB7--IB8 proves

\[
 \boxed{
 1-\sqrt{\eta_R}-A_f\widehat\eta_R
 \le\int_0^{T_R}E_{\nu_t}K_A^0\,dt
 \le\int_0^\infty E_{\nu_t}K_A^0\,dt\le1,}
 \tag{IB19}
\]

\[
 \boxed{
 \int_0^\infty E_{\nu_t}a_A^0\,dt
 \le A_f\widehat\eta_R+\sqrt{\eta_R}\longrightarrow0.}
 \tag{IB20}
\]

The concurrent [S3IP, IP14--IP15][S3IP] gives a sharper full-time error.
It follows here by splitting IB8 at `2W_R` instead: IB13 gives
`s_nu(2W_R)<=F_R''(W_R)<=eta_R`, while GHS concavity and critical
continuity give `m_c(2H_R)<=2m_c(H_R)`. Therefore

\[
 \boxed{
 R_0(\infty)\le M_RF_R'(2W_R)+s_\nu(2W_R)
       \le(2A_f+1)\eta_R=:e_R\longrightarrow0.}
 \tag{IB20a}
\]

This stronger error is adopted with concurrent credit. It does not
alter the separately paid earlier capture horizon in IB19.

The density and regression parameters at that horizon obey

\[
 T_RM_R\le2A_f\sqrt{\eta_R}\longrightarrow0,
 \qquad
 \max_i T_Rw_{R,i}=2H_R\sqrt{\eta_R}\longrightarrow0.
 \tag{IB21}
\]

These are genuinely independent dilute pins. No complete-record KL
estimate is invoked at `T_R`. Its usual sufficient budget `T_R^3 M_R`
has not been shown small.

The horizon itself is not bounded. The already adopted small-field
critical lower estimate `m_c(h)>=c h^(1/3)` and `chi_R<=CR^2` imply
`T_R>=c_f R^(3/2) chi_R^(-2/3)>=c_f R^(1/6)`. Only this explicit
divergence statement needs that magnetic lower estimate; IB18--IB21
need continuity alone. A near-complete response before a diverging
horizon does not imply any positive response on a fixed bounded interval.

For completeness, the finite-volume passage has a fixed order. First
fix `R`, all coefficients in IB14, and the indicated finite times.
Exhaust by free outer graphs while retaining the infinite-state
normalizer, so their source variances are at most one. GKS bounds all
finite rows by the infinite rows, and the homogeneous upper estimate
in IB17 holds uniformly. Each finite all-plus conditional has a positive
denominator and converges. Pass the finite formulas to the limit at
these times. The independent process has only finitely many relevant
sites even in the infinite state, so its full-time telescoping is still
IB8. Only afterwards let `R` increase.

## 5. Almost full nonlinear Schur slack for independent records

The adopted Phase-1 all-plus Schur comparison says, for each finite
pin set `A subset S_R`,

\[
 L_A=c_A^{\mathsf T}G_A^{-1}c_A\le1-v_A,\qquad
 \mathcal S_A:=1-v_A-L_A\ge0.
 \tag{IB22}
\]

It is a covariance comparison, not a Gaussian identification of the
conditional spin law. As already proved in IP31, the original cubic
nearest-neighbor covariance on any finite set satisfies

\[
 G_A\succeq c_\beta\mathrm{Id}_A,\qquad
 c_\beta=\tfrac12\operatorname{sech}^2(6\beta_c)>0.
 \tag{IB23}
\]

The finite-set parity proof conditions on all other spins in the DLR
equation and retains the parity carrying at least half the squared
probe coefficients. Its conditional fields have magnitude at most
`6 beta_c`. This gives IB23 for arbitrary real probe coefficients.

For the product law in IB3, use `1-exp(-tw_i)<=tw_i` and
`sum_i w_i c_i^2<=M sum_iw_ic_i=M` to obtain

\[
 E_{\nu_t}L_A
 \le c_\beta^{-1}\sum_i(1-e^{-tw_i})c_i^2
 \le c_\beta^{-1}tM_R.
 \tag{IB24}
\]

Together with IB18 and IB21 this proves

\[
 \boxed{
 E_{\nu_{T_R}}\mathcal S_A
 \ge1-\sqrt{\eta_R}-2c_\beta^{-1}A_f\sqrt{\eta_R}
 \longrightarrow1.}
 \tag{IB25}
\]

Since `0<=mathcal S_A<=1`, its convergence to one also holds in
probability and in every finite `L^p` over the independent records.
Both `v_A` and `L_A` tend to zero in probability. This extends the
earlier fixed-time identity IP33 to a near-complete independent response
at the specific growing horizon, without an unproved full-law transfer
there. It does not force non-Gaussianity of a fixed-time field tangent.

## 6. Positive marked measure, observed pairs, and the count clock

Return to a finite source. On time, pin set, and ordered triples of
source marks define the positive measure

\[
 d\mathcal N^0(t,A;i,j,k)=
 \nu_t(A)\,\frac{w_iw_jw_k}{1+m_i^A}
 [-\kappa_{3,\mu_A}(\sigma_i,\sigma_j,\sigma_k)]\,dt.
 \tag{IB26}
\]

Repeated marks are included. The mark `i` is the arriving pin, while
`j,k` are the two observed marks. GHS gives positivity even with
repetitions. Its mass is `integral E_nu K_A^0<=v`; at the original
critical normalization it tends to one by IB19. The compensator
distinguishes `i` and prevents declaring all three pair marginals equal.

Apply binary conditioning to the pair covariance itself. Since every
source spin is eventually pinned,

\[
 \begin{split}
 (\mathcal N^0)^{jk}
 &=w_jw_kG_{jk}-\mathcal R^0_{jk},\\
 \mathcal R^0_{jk}
 &=w_jw_k\int_0^\infty E_{\nu_t}
   \sum_i\frac{w_i
        \operatorname{Cov}_{\mu_A}(\sigma_j,\sigma_i)
        \operatorname{Cov}_{\mu_A}(\sigma_k,\sigma_i)}
        {(1+m_i^A)^2}\,dt\ge0,\\
 \sum_{j,k}\mathcal R^0_{jk}
 &=\int_0^\infty E_{\nu_t}a_A^0\,dt.
 \end{split}
 \tag{IB27}
\]

Thus the observed-pair marginal is dominated by the actual source-pair
mass `w_jw_kG_jk`; there is no replacement covariance. In the critical
variance-one case, the latter is a probability law and the removed
mass is at most `e_R` by IB20a. After normalizing the nonlinear response,
its observed-pair law is within that removed mass in probability total
variation of the original source-pair law. This follows by writing the
original law as the sum of the subprobability marginal and its positive
remainder.

There is also an exact time posterior. Retain all Poisson counts
`n=(n_l)_(l in S)` at the observation time and put `N=sum_l n_l`.
Their ordinary independent probability is

\[
 Q_t(n)=e^{-tW}t^N\prod_l\frac{w_l^{n_l}}{n_l!}.
 \tag{IB28}
\]

Lift IB26 using `A=A(n)={l:n_l>0}`. Conditional on a count vector and
a triple carrying positive response mass, its kernel depends on the
counts through `A` and has no further dependence on time. Consequently

\[
 \boxed{\mathcal L(T\mid n,i,j,k;
            \mathcal N^0/\mathcal N^0(1))
        =\operatorname{Gamma}(N+1,\text{rate }W).}
 \tag{IB29}
\]

In particular the conditional time depends only on `N`, not on the
spatial arrangement once that count is fixed. Session 3's actual-record
response has an additional partition-function factor in this posterior;
its count-clock theorem is credited in [response-record][RR]. IB29 is
the exact independent-process counterpart. The response-weighted count
law itself is **not** the ordinary independent Poisson law.
Concurrent [response-count at c2dee357][S3CT], also read in full, gives
a calibrated Gamma approximation, joint clock-noise estimates and a
distinct-pin refinement for that actual reweighted law. Its calibrated
rate contains the magnetic mean and cannot replace the exact rate `W`
in this independent experiment. Its stronger time/count interfaces do
not establish positive response mass at `N=O(W)` either.

Here is a direct small-count consequence, using the kernel estimate
proved in Section 7. For `v=1`, it gives
`E_nu K_A^0<=E_nu[-kappa_3(X)]<=2 E_nu m_A<=2t`, so
`mathcal N^0([0,t])<=t^2`. Conditional IB29 gives
`P(T>t|N<=k)<=2^(k+1) exp(-Wt/2)`. If the total response mass is at
least `1/2`, choosing
`t=2[(k+1)log2+p log W]/W` proves, for `W>1` and any fixed `p>0`,

\[
 P_{\mathcal N^0/\mathcal N^0(1)}(N\le k)
 \le\frac{8[(k+1)\log2+p\log W]^2}{W^2}+W^{-p}.
 \tag{IB30}
\]

Thus `o(W_R)` counts carry vanishing normalized response. Concurrent
[S3IP, IP33--IP39][S3IP] gives a stronger history statement, which was
read in full: after selecting a nonlinear response, the **entire iid
source-location list** remains within `e_R` in TV of the ordinary iid
law with weights `w_i/W`. Its selected pre-birth count has pointwise
mass at most `4/(W(1-e_R))`, so every count set of cardinality `o(W)`
has vanishing mass, not just the initial intervals considered in IB30.
Its explicit prefix of length `ceil(4W_R^2 sqrt(eta_R))` carries
nonlinear mass tending to one under the ordinary iid history.

These stronger history results are credited to that concurrent note;
the present IB29 agrees with its IP35. The remaining fixed-time target
can thus be stated as a positive variance decrease after `O(W_R)`
ordinary iid visits. Neither a bound on small counts nor the longer
proved prefix establishes that target or tightness of `N/W_R`.


## 7. Bounded positive response transfer on the full record space

This finite-source comparison uses the original zero-field ferromagnetic
Ising law and a nonnegative source
\[
X=\sum_{i\in S}w_i\sigma_i,\qquad
v=\operatorname{Var}_\mu X=1,\qquad
c_i=\mu(X\sigma_i),\quad M=\max_{i\in S}c_i,\quad
\mathfrak b=\sum_{i,j\in S}w_iw_jG(i,j)^2.
\tag{RT1}
\]
All records pin spins plus in the original model. Write
\(\mu_A=\mu(\,\cdot\mid\sigma_A=+)\),
\(m_i^A=\mu_A\sigma_i\), \(v_A=\operatorname{Var}_{\mu_A}X\), and
\[
D_A(i,j,k)=-\kappa_{3,\mu_A}(\sigma_i,\sigma_j,\sigma_k)\ge0,
\qquad K_A=\sum_{ijk}w_iw_jw_kD_A(i,j,k).
\tag{RT2}
\]
Repeated formal marks are included. A pinned mark contributes zero.
Ordinary nonnegative-field GHS gives the displayed positivity.

### 7.1. A uniform conditional response bound

Ding--Song--Sun's arbitrary-real-field entrywise covariance domination
(Corollary 1.3, linked below) applies on the unpinned graph after adding the
source \(\lambda X\), for either sign of \(\lambda\). Summing against
the nonnegative coefficients and then using zero-field domain comparison
gives \(\operatorname{Var}_{\mu_{A,\lambda}}X\le1\). Pinned source
terms are constants and do not contribute. Integrating the log-MGF's
second derivative therefore yields
\[
\mu_A e^{\lambda(X-\mu_AX)}\le e^{\lambda^2/2}
\qquad(\lambda\in\mathbb R).
\tag{RT3}
\]
For \(Y=X-\mu_AX\), the resulting two-sided tail bound gives
\(\mu_A Y^4\le8\int_0^\infty r^3e^{-r^2/2}\,dr=16\).
Since \(\mu_A Y^2=v_A\le1\), Cauchy--Schwarz proves
\[
\boxed{0\le K_A=-\mu_A Y^3\le4.}
\tag{RT4}
\]
Thus the positive response kernel has a source-size-independent total
mass bound. This uses DSS for arbitrary real fields; ordinary GHS alone
is not being extended to a possibly signed added field.
The same bound is established in concurrent S3IP, IP18--IP24. Its
IP32 integrates ordinary-record TV to pay the full marked response on
`M T^5+mathfrak b T^4 ->0`. RT8--RT11 below improve the sufficient
window to `M T^4+mathfrak b T^3 ->0` by retaining Hellinger distance
until the positive total response masses have been paid.

### 7.2. Full counts, full paths, and the weighted Hellinger estimate

For each fixed terminal time \(t\), let \(P^{[t]}\) be the actual
Poisson record path: sample \(\sigma\sim\mu_t\propto e^{tX}\mu\),
then use independent conditional rates
\(2w_i\mathbf1_{\{\sigma_i=+\}}\) on \([0,t]\).
Let \(Q^{[t]}\) have independent constant rates \(w_i\).
The PP path-entropy theorem, PP18--PP19, gives
\[
D(P^{[t]}\Vert Q^{[t]})
\le \tfrac12t^3M+\tfrac14t^2\mathfrak b.
\tag{RT5}
\]
Its count marginal is the actual law
\[
\pi_t^{\rm P}(\mathbf n)
=a(A(\mathbf n))e^{-tW-F(t)}
 \prod_i\frac{(2tw_i)^{n_i}}{n_i!},
\quad W=\sum_iw_i,\quad F(t)=\log\mu e^{tX}.
\tag{RT6}
\]
The comparison count law is \(\bigotimes_i\mathrm{Poisson}(tw_i)\),
and its visited-set law is
\(\nu_t=\bigotimes_i\mathrm{Bernoulli}(1-e^{-tw_i})\).
Data processing gives RT5 for these full count laws as well.
The actual \(P^{[t]}\) are separate fixed-terminal posterior
experiments; their intermediate marginals are not asserted to be
\(\pi_s\). Integrating in terminal time does not stitch them into
one actual \(\pi_t\) Markov process.

On the common space of terminal time, full record path and three ordered
marks, define positive measures
\[
\begin{split}
\mathsf N_T(dt,d\omega,i,j,k)
 &=\mathbf1_{[0,T]}(t)\,dt\,P^{[t]}(d\omega)
       w_iw_jw_kD_{A_t(\omega)}(i,j,k),\\
\mathsf U_T(dt,d\omega,i,j,k)
 &=\mathbf1_{[0,T]}(t)\,dt\,Q^{[t]}(d\omega)
       w_iw_jw_kD_{A_t(\omega)}(i,j,k).
\end{split}
\tag{RT7}
\]
The shared mark kernel is not normalized: its total is exactly \(K_A\).
Define squared Hellinger distance for finite positive measures by
\(H^2(\alpha,\beta)=\int(\sqrt{d\alpha}-\sqrt{d\beta})^2\), with no
factor \(1/2\). Summing the common kernel before applying RT4 gives
\[
\begin{split}
H^2(\mathsf N_T,\mathsf U_T)
&=\int_0^T\!\int K_{A_t}
       (\sqrt{dP^{[t]}}-\sqrt{dQ^{[t]}})^2\,dt\\
&\le4\int_0^T H^2(P^{[t]},Q^{[t]})\,dt
 \le4\int_0^T D(P^{[t]}\Vert Q^{[t]})\,dt\\
&\le \boxed{\tfrac12MT^4+\tfrac13\mathfrak bT^3=:\varepsilon_T^2.}
\end{split}
\tag{RT8}
\]
The probability inequality \(H^2(P,Q)\le D(P\Vert Q)\) uses this
same convention. RT8 holds before forgetting timestamps, multiplicities
or response marks, and therefore also for all those marginals.

### 7.3. Paying the masses, including the independent compensation

The exact actual-record variance evolution gives
\(\mathsf N_T(1)\le1\): its pure third-response term is one of the
nonnegative terms exhausting the initial unit variance (see
[pin-selection.md](pin-selection.md), PS21--PS23).
For the independent process set
\[
d_i^A=\operatorname{Cov}_{\mu_A}(X,\sigma_i),\quad
k_i^A=-\kappa_{3,\mu_A}(X,X,\sigma_i),\quad
K_A^0=\sum_i\frac{w_i k_i^A}{1+m_i^A},\quad
a_A^0=\sum_i\frac{w_i(d_i^A)^2}{(1+m_i^A)^2}.
\tag{RT9}
\]
Its birth generator is \(L_0f(A)=\sum_iw_i[f(A+i)-f(A)]\); an already
present pin contributes zero. The exact one-pin variance identity yields
\[
-\frac d{dt}E_{\nu_t}v_A=E_{\nu_t}(K_A^0+a_A^0),
\qquad \int_0^\infty E_{\nu_t}K_A^0\,dt\le1.
\tag{RT10}
\]
Because \(0\le m_i^A\le1\), \(K_A\le2K_A^0\), so
\(\mathsf U_T(1)\le2\). Cauchy--Schwarz now gives the full weighted
response comparison
\[
\boxed{
\|\mathsf N_T-\mathsf U_T\|_1
\le H(\mathsf N_T,\mathsf U_T)
 [\sqrt{\mathsf N_T(1)}+\sqrt{\mathsf U_T(1)}]
\le(1+\sqrt2)\varepsilon_T.}
\tag{RT11}
\]
Here \(\|\cdot\|_1\) is total-variation norm, the integral of the
absolute density difference. Response bias is explicitly included in
RT7--RT11; it is not inferred from ordinary-record TV alone.

There is also a paid difference between the uncompensated and compensated
independent response. The ghost form of the zero-field Lebowitz pairing
bound gives
\[
0\le k_i^A\le2m_i^A v_A.
\tag{RT12}
\]
To check the constant, remove pinned constants from \(X\), represent
the remaining nonnegative fields by one ghost \(g\), and apply
\(D_4(X,X,\sigma_i,\sigma_g)\le2m_i^A\mu_AX^2\).
The exact conditional identity is
\(k_i^A=D_4(X,X,\sigma_i,\sigma_g)-2m_i^A(\mu_AX)^2\), proving RT12.
If \(i\) is already pinned, \(k_i^A=0\).

Product Efron--Stein and the one-pin covariance bound give
\[
\operatorname{Var}_{\nu_t}(m_i^A)
\le t\sum_jw_jG(i,j)^2.
\]
Also \(\nu_t\preceq\pi_t\): every actual record conditional is at
least \(\tanh(tw_i)\ge1-e^{-tw_i}\). Monotonicity of \(A\mapsto m_i^A\)
therefore gives \(E_{\nu_t}m_i^A\le\mu_t\sigma_i\le tc_i\).
Consequently
\[
\sum_iw_iE_{\nu_t}(m_i^A)^2
\le t\mathfrak b+t^2\sum_iw_ic_i^2
\le t\mathfrak b+t^2M.
\tag{RT13}
\]
From RT12 and \(v_A\le1\),
\(0\le K_A-K_A^0\le2\sum_iw_i(m_i^A)^2\). Integrating proves
\[
\boxed{
\int_0^T E_{\nu_t}(K_A-K_A^0)\,dt
\le T^2\mathfrak b+\tfrac23MT^3.}
\tag{RT14}
\]
On the full marked space the compensated kernel is
\(w_iw_jw_kD_A(i,j,k)/(1+m_i^A)\), with the first mark designated as
the birth coordinate. Its difference from RT7's independent kernel is
nonnegative. Thus RT14 is also their exact \(L^1\)-distance bound, and
the triangle inequality transfers the actual response to this
compensated independent response with error at most
\((1+\sqrt2)\varepsilon_T+T^2\mathfrak b+(2/3)MT^3\).

If two such positive measures have \(L^1\)-distance at most \(\delta\),
and the chosen reference response mass \(a_T>\delta\), both can be
normalized and their probability TV distance is at most \(\delta/a_T\).
No positive lower bound for \(a_T\) is implicit. For the critical
variance-normalized source, the uncompensated transfer is therefore
paid on horizons satisfying \(M_RT_R^4+\mathfrak b_RT_R^3\to0\).
This does **not** assert that a horizon carrying almost all response
lies in that window. The whole-horizon compensated independent mass
argument and this bounded-window comparison have separate scopes.

All finite-source statements pass to the prescribed infinite free state
by first fixing the source, pins and terminal horizon and exhausting
free boxes. Conditional MGFs and moments converge; the finite bounds
use covariance budgets no larger than the original unit-variance
ones. No signed Loewner comparison or independent-spin replacement
is used.

Sources: [DSS, Corollary 1.3](https://arxiv.org/html/2107.09243v3);
[session 3 pin-poissonization, PP18--PP19](https://github.com/TheorySwampland/ising-model-cache/blob/97a289a2/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-poissonization.md)
for the full fixed-terminal path entropy;
[session 4 pin-selection, PS21--PS23](https://github.com/TheorySwampland/ising-model-cache/blob/97a289a2/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/pin-selection.md)
for the exact actual variance evolution;
[session 3 response-record, RR4--RR6](https://github.com/TheorySwampland/ising-model-cache/blob/97a289a2/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/response-record.md)
for full counts and the ordered triple-mark response convention.

## 8. The ordinary physical boundary has vanishing sequential regression

Use the original critical free state on `Z^3`, and put

\[
\mathcal T_R=\partial^{\rm ext}B_{2R},\qquad
F_R=S_{B_R}/\sqrt{V_R},\qquad
V_R=\operatorname{Var}_\mu S_{B_R},\qquad N_R=|B_R|.
\tag{IBB1}
\]

The pin set is the actual exterior neighbor layer, of size
`|\mathcal T_R|=6(4R+1)^2`. For `A subset \mathcal T_R`, write `mu_A=mu(.|sigma_A=+)`,
`m_A=mu_A F_R`, and `v_A=Var_(mu_A)F_R`. For an unpinned `i`, let
`m_i^A=mu_A sigma_i` and `d_i^A=Cov_(mu_A)(F_R,sigma_i)`. The exact
one-spin formulas are

\[
\Delta_i m_A=\frac{d_i^A}{1+m_i^A},\qquad
v_A-v_{A+i}
=\frac{-\kappa_{3,\mu_A}(F_R,F_R,\sigma_i)}{1+m_i^A}
 +\left(\frac{d_i^A}{1+m_i^A}\right)^2.
\tag{IBB2}
\]

All terms on the right are nonnegative: plus conditioning leaves
nonnegative fields, so GHS applies, and FKG gives `d_i^A>=0`.
Moreover GHS field monotonicity gives

\[
0\le\Delta_i m_A\le d_i^A
\le\operatorname{Cov}_\mu(F_R,\sigma_i)\le M_R^F,
\quad
M_R^F:=\max_{i\in \mathcal T_R}\operatorname{Cov}_\mu(F_R,\sigma_i).
\tag{IBB3}
\]

For any ordering of all sites of `\mathcal T_R`, telescoping the mean proves
the **pathwise**, ordering-independent bound

\[
\sum_{\text{successive pins}}(\Delta_i m_A)^2
\le M_R^F\sum_{\text{successive pins}}\Delta_i m_A
=M_R^F\,\mu_{\mathcal T_R+}F_R.
\tag{IBB4}
\]

Here `m_empty=0` by spin flip, and the final conditional inside law is
exactly the ordinary plus law on `B_(2R)` by DLR.

The existing susceptibility comparison gives
`V_R asymp R^3 chi_R`. Also, for `i in \mathcal T_R`, summing displacements in
`B_(4R)` and using sliding susceptibility regularity gives

\[
M_R^F\le C\frac{\chi_R}{\sqrt{V_R}}
\le C\rho_R,
\qquad \rho_R=\sqrt{\chi_R/R^3},\qquad
\frac{\rho_R N_R}{\sqrt{V_R}}\le C.
\tag{IBB5}
\]

These bounds hold at every radius; no susceptibility record is needed.
For each `x in B_R`, the translated box `x+B_R` lies inside `B_(2R)`.
Plus-boundary domain monotonicity and translation invariance imply

\[
E_{B_{2R},+}\sigma_x\le E_{x+B_R,+}\sigma_x
=E_{B_R,+}\sigma_0=:\mathfrak m_R.
\]

Consequently

\[
\mu_{\mathcal T_R+}F_R\le\frac{N_R\mathfrak m_R}{\sqrt{V_R}},
\qquad
M_R^F\mu_{\mathcal T_R+}F_R\le C\mathfrak m_R=:\varepsilon_R
\longrightarrow0.
\tag{IBB6}
\]

The final limit is the known critical continuity theorem:
`mathfrak m_R` decreases to `mu_(beta_c)^+(sigma_0)=0`. The primary
statement is Aizenman--Duminil-Copin--Sidoravicius,
[arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3), Theorem 1.2
and Corollaries 1.4--1.5; the nearest-neighbor three-dimensional model
is explicitly included. The source statement was opened for this
derivation. No rate for `mathfrak m_R -> 0` is assumed.

Now let each site in `\mathcal T_R` have an independent rate-one birth clock,
and write `A_s` for the born sites. Define

\[
K_R^0(A)=\sum_{i\in \mathcal T_R\setminus A}
\frac{-\kappa_{3,\mu_A}(F_R,F_R,\sigma_i)}{1+m_i^A},
\quad
a_R^0(A)=\sum_{i\in \mathcal T_R\setminus A}
\left(\frac{d_i^A}{1+m_i^A}\right)^2.
\tag{IBB7}
\]

The rate-one generator and IBB2 give
`-d_s E v_(A_s)=E(K_R^0+a_R^0)`. Equivalently, the integral of
`E a_R^0` is the expected sum of the squared increments in IBB4.
Thus

\[
0\le\int_0^\infty E a_R^0(A_s)\,ds\le\varepsilon_R,
\]
\[
\boxed{
0\le
1-\frac{\operatorname{Var}_{B_{2R},+}S_{B_R}}{V_R}
-\int_0^\infty E K_R^0(A_s)\,ds
\le\varepsilon_R\longrightarrow0.}
\tag{IBB8}
\]

In fact IBB2, IBB4 and IBB6 give the analogous full nonlinear sum for
every deterministic complete ordering, with the same error. The birth
process is useful for assigning a common explicit clock.

Since `v_(\mathcal T_R)<=v_A<=v_empty=1`, independent clocks give

\[
0\le E v_{A_s}-v_{\mathcal T_R}
\le\mathbb P(A_s\ne \mathcal T_R)\le |\mathcal T_R|e^{-s}.
\tag{IBB9}
\]

At `s_R=4 log(R+2)`, therefore,

\[
\boxed{
\int_0^{s_R}E K_R^0(A_s)\,ds
\ge1-\frac{\operatorname{Var}_{B_{2R},+}S_{B_R}}{V_R}
 -\varepsilon_R-\frac{6(4R+1)^2}{(R+2)^4}.}
\tag{IBB10}
\]

On the OB15 good radii, the right side is
`delta_K-o(1)`. The same conclusion holds with the corresponding
`delta(h)` on the sparse-face record radii of SBP26a. This pays an
integrated compensated conditional third-response budget for the
ordinary physical boundary.

The endpoint error in IBB9 is an error for the **average conditional
variance**. It does not replace the variance of the averaged spin law,
which also contains the variance of `m_(A_s)`. The clock `s` controls
independent pin probabilities `1-e^(-s)`; it is not a fixed
variance-normalized magnetic source time. Locating a positive fraction
of IBB10 in the previously controlled magnetic window remains an
additional problem.

The vanishing quantity in IBB8 is sequential squared mean increments.
It is not the full-boundary Gaussian Schur energy
`c_T^T G_T^(-1)c_T`, with `c_T(i)=Cov_mu(F_R,sigma_i)`.
Indeed SBP25--SBP26, divided by `V_R`, give a fixed positive Gaussian
certificate on their record scales; monotonicity of linear projection
under enlarging the observed set implies that the full boundary's
Gaussian Schur energy is at least that certificate. This is consistent
with IBB8 because the two regression quantities are different.

All identities first hold for fixed `R` and finite free outer boxes
containing `B_(2R)` and `\mathcal T_R`. At fixed pins, finite-energy positivity
passes the conditional moments and GHS inequalities to the specified
infinite free state. There are finitely many masks at each fixed `R`,
so the finite-state birth generator then applies directly to their
conditional moments. Integrate first over a finite clock interval;
nonnegativity and `A_s -> \mathcal T_R` justify the infinite-clock limit.
Only afterward is `R` increased. No new boundary is imposed before all
actual exterior neighbors are pinned, and no scale-dependent exchange
with an infinite covariance inverse is used.

## 9. Remaining estimate and provenance

There are now three different paid statements. IB19 and IB25 produce
near-complete compensated nonlinear response and Schur slack under
independent pins by a specified growing horizon. RT8--RT14 transport
the actual full marked response to independent records only while
`M T^4 + mathfrak b T^3` tends to zero, with the separate compensation
cost displayed. IBB8--IBB10 exhaust the ordinary physical boundary's
conditional variance deficit with vanishing sequential regression.
The latter boundary experiment uses a different source and clock.
None of these statements licenses identifying those three horizons.

For the original smooth source, the operative missing estimate is a
positive response mass on some fixed bounded interval, or another
quantitative mechanism that prevents the marked response escaping to
large normalized times. The exact observed-pair marginal IB27 preserves
original spatial information, but does not make the time coordinate
tight. The exact Gamma clock IB29 likewise does not bound `N/W_R` from
above. A Gaussian fixed-time tangent is therefore not excluded.

For the physical boundary, vanishing sequential regression does not
bound the ordinary normalized mean `u_R`. The product
`M_R^F u_R` tends to zero because the first factor has its own vanishing
scale; `u_R` itself may still diverge. Neither the full conformal-limit
proposition nor its fixed pure-power normalization is resolved here.

Inputs and exact scopes:

- [independent-pins.md](independent-pins.md), IP5--IP7 and IP18--IP19:
  actual record conditionals and the original critical row estimates.
  IP31 supplies the finite-parity covariance lower bound. The new
  all-time order comparison IB11 and its consequences are derived above.
- Session 3 [pin-selection][S3PS]: its posterior-martingale theorem
  already proves almost full integrated actual-record response with
  vanishing all-time regression and selection. It does not identify
  that entire response with the new independent process.
- Session 3 [pin-poissonization][PP], read in full: the complete
  fixed-terminal path/count entropy used in RT5. The relative entropy
  theorem, its square-correlation budget, and its compact-time record
  realization remain credited to that work. The uniform response
  kernel RT4 pays the response weighting in RT8--RT14.
- Session 3 [response-record][RR], read in full in this continuation:
  the actual ordered triple response and its count-time law. IB26--IB30
  retain the different independent compensator and Gamma posterior.
- Concurrent session 3 [independent-pin-flow][S3IP], read in full at
  `c2dee357a8aec69ab20467a588e44bd14622b964` before the final branch
  update: the independent generator, stochastic sandwich, near-complete
  budget and growing horizon, uniform conditional tails, positive
  observed-pair marginal and Gamma clock were obtained concurrently.
  IP15's sharper regression cost is adopted as IB20a; IP33--IP39's
  complete iid-history bias and finite-prefix results are credited in
  Section 6. Its IP43--IP45 combines that longer prefix with this unit's
  earlier PF identity to prove strong complement feedback despite
  negligible interception. It does not give fixed-time feedback.
- Concurrent [response-count][S3CT] and [marked-response-transfer][S3MT]
  were read in full at the same commit. The former concerns calibrated
  clocks under the actual reweighted response. The latter retains
  exact source pairs under source masking and compares actual free-domain
  interactions on finite windows after a specified spatial coarsening.
  Those ordinary finite-field response measures differ from the
  conditional-record measures in RT7. No whole-time interaction-change
  estimate or fixed-time response floor is imported.
- The Phase-1 [Schur pinning theorem][SCH], previously read in full,
  proves IB22 and already constructs a dilute interior response with
  its stated source cost. The present IB25 is the near-complete
  independent-record consequence at the new paid horizon.
- Ding--Song--Sun, [arXiv:2107.09243v3][DSS], Corollary 1.3/(1.4):
  arbitrary-real-field **entrywise** covariance domination, applied
  only to positive-coefficient contractions in RT3. No signed matrix
  domination is inferred from it.
- The zero-field Lebowitz pairing bound, in
  [Aizenman--Duminil-Copin, arXiv:1912.07973v4][ADC], Section 3.1,
  finite current identity (3.7) and (3.11), pays RT12 after the displayed
  ghost conversion. It is used at its finite-graph scope with repeated
  formal marks included, not as a positive-field fourth-cumulant sign.
- Aizenman--Duminil-Copin--Sidoravicius,
  [arXiv:1311.1937v3][CONT], Theorem 1.2 and Corollaries 1.4--1.5:
  critical continuity for the original nearest-neighbor three-dimensional
  model. Its statements were opened in this continuation. GKS and DLR
  give the two uses `m_c(h)->0` and `m_R^+->0` in IB16 and IBB6.
- Duminil-Copin--Tassion, [arXiv:1502.03050v3][DCT], Proposition 2.3
  and Section 2.6: the small-field magnetic lower bound used only to
  document divergence of `T_R`. No exponent equality is assumed.
- [ordinary-boundary-variance.md](ordinary-boundary-variance.md), OB15,
  and [sparse-boundary-pins.md](sparse-boundary-pins.md), SBP26a:
  the two explicit positive-density radius sets used for IBB10. Their
  scale-selection conditions are not identified with one another.

No other unit was modified. The manuscript records exploratory proofs
and the exact remaining localization problem; it does not claim an
independent audit or a solution of Physics Atlas #13.

[PP]: https://github.com/TheorySwampland/ising-model-cache/blob/97a289a29b8558ba4271c1944680026f6a962950/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-poissonization.md
[S3PS]: https://github.com/TheorySwampland/ising-model-cache/blob/97a289a29b8558ba4271c1944680026f6a962950/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-selection.md
[S3IP]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/independent-pin-flow.md
[S3CT]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/response-count.md
[S3MT]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/marked-response-transfer.md
[RR]: https://github.com/TheorySwampland/ising-model-cache/blob/97a289a29b8558ba4271c1944680026f6a962950/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/response-record.md
[SCH]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/schur-pinning-capacity.md
[DSS]: https://arxiv.org/html/2107.09243v3
[ADC]: https://arxiv.org/html/1912.07973v4
[CONT]: https://arxiv.org/html/1311.1937v3
[DCT]: https://arxiv.org/html/1502.03050v3
