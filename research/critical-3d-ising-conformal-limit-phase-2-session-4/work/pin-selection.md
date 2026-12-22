# Pointwise selection control for the actual plus-pin law

Date: 2026-10-29 (UTC). Continuation baseline:
`39a4810d2c907ef780a912477bb43278d53adcad`. The complete unit ENTRY
was reread. This is an author derivation, with no literature-novelty claim.
The model and normalization remain the specified critical nearest-neighbor
Ising free state. Other units were read only.

**Concurrent result identified before publication.** Session 3 published
[its pin-selection manuscript at 51f508d6](https://github.com/TheorySwampland/ising-model-cache/blob/51f508d6adac2c2e2b56461c02457646da5acf4b/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-selection.md)
while this batch was being committed. Its complete proof was read. A
different, fixed-terminal posterior-martingale argument gives the stronger
all-time bound `r_T+2 integral_0^T J_t dt <= M F'(T)` and exhausts the full
unit variance by conditional nonlinear response in the critical limit.
Thus the integrated selection-payment conclusion is a shared concurrent
result, and the `3/4-o(1)` consequence below is not the strongest current
repository statement. This note retains its distinct pointwise
covariance-to-generator estimate for every increasing record observable,
its pure-birth stochastic comparison, and its explicit exterior-source
pressure window. Its proof does not require the concurrent martingale
bound. Reading that manuscript does not assign independent-review status.

## 1. Result and its scope

Session 3's [pin-evolution.md at the fixed baseline][PE] constructs an
exactly reweighted plus-pin law `pi_t` whose spin marginal is the actual
finite-source magnetic tilt. It proves a positive variance evolution with
three terms: conditional third-cumulant response, single-pin regression,
and selection of records. Its growing-time estimate left open whether the
selection term could account for most of the variance decrease.

This note bounds that selection term by a small fraction of the complete
variance decrease. For a nonnegative finite spin source `X`, let

\[
v=\operatorname{Var}_{\mu}X,\qquad
c_i=\operatorname{Cov}_{\mu}(X,\sigma_i),\qquad
M=\max_{i\in\operatorname{supp}X}c_i.
\tag{PS1}
\]

For `tM<1`, the actual record law satisfies the quantitative estimate

\[
\boxed{
J_t\le\frac{tM}{1-tM}
 \left(\mathbb E_{\pi_t}K_A+\mathbb E_{\pi_t}a_A\right),
\qquad
J_t\le tM\left(-\frac d{dt}\mathbb E_{\pi_t}v_A\right).
}
\tag{PS2}
\]

Here `v_A=Var_(mu_A)X`, `K_A=-kappa_(3,mu_A)(X)>=0`, `a_A` is
the single-pin regression rate, and
`J_t=-Cov_(pi_t)(m_A,v_A)>=0`, with `m_A=mu_A X`.
All definitions and generator normalizations are given below.

In particular, for every `T` with `TM<1`,

\[
\boxed{
\int_0^T\mathbb E_{\pi_t}K_A\,dt
\ge v-\operatorname{Var}_{\mu_T}X-2TMv,
\qquad
\mu_T=\frac{e^{TX}}{\mu e^{TX}}\mu.
}
\tag{PS3}
\]

At the actual critical growing times `T_R` of [PE, PE10--PE14][PE],
`v=1`, `Var_(mu_(T_R))X_R<=1/4`, and `T_R M_R<=4A_f eta_R->0`.
Consequently

\[
\boxed{
\int_0^{T_R}\mathbb E_{\pi_t}
 [-\kappa_{3,\mu_A}(X_R)]\,dt
\ge\frac34-8A_f\eta_R
=\frac34-o(1).
}
\tag{PS4}
\]

Thus the integrated response is paid by the genuine conditional nonlinear
term. Neither the regression term nor record selection can pay a fixed
fraction at these times. The interval `T_R` may still diverge, so this does
not prove a fixed-time deficit, a positive Binder limit, or the required
averaged bound on the ordinary boundary load `u_R`.

The new mechanism is an explicit spatial influence estimate for the record
law: its conditional influence from record `j` to record `i` is at most
`t w_i G(i,j)`. Its column sums are at most `tM`. No independent-record
substitution is made.

## 2. Exact original-source record law

First take a finite zero-field ferromagnetic Ising graph, and write

\[
X=\sum_{i\in S}w_i\sigma_i,\qquad w_i>0,\qquad
W=\sum_{i\in S}w_i,\qquad G(i,j)=\mu(\sigma_i\sigma_j).
\]

All source sites are in the finite set `S`. For a record `A subset S`, set

\[
a(A)=\mu(\sigma_A=+),\qquad
\mu_A=\mu(\cdot\mid\sigma_A=+),\qquad
m_i^A=\mu_A\sigma_i,
\qquad m_A=\mu_A X.
\tag{PS5}
\]

Let `B_t` be the independent Bernoulli set law with parameters
`p_i(t)=1-exp(-2tw_i)`. The law used throughout is

\[
\pi_t(A)=\frac{\mathsf B_t(A)a(A)}{e^{-tW}\mu e^{tX}}.
\tag{PS6}
\]

The joint law proportional to
`mu(sigma) B_t(A) 1_{sigma_A=+}` has spin marginal `mu_t` and conditional
spin law `mu_A`. In the reverse direction, given `sigma` under `mu_t`,
each plus spin is independently recorded with probability `p_i`; minus
spins are never recorded. These are [PE25--PE28][PE]. In particular, a
record `i notin A` does **not** assert that `sigma_i` is minus.

The actual birth generator is

\[
(\mathcal L f)(A)=\sum_{i\in S}w_i(1+m_i^A)
 [f(A\cup\{i\})-f(A)].
\tag{PS7}
\]

Its coefficients have no extra factor two. Indeed the Poisson record
construction in [PE41--PE42][PE] has attempt intensity `2w_i` and accepts
with the original conditional probability `(1+m_i^A)/2`. For a fixed
record observable `f`, the exact normalized evolution is

\[
\frac d{dt}\mathbb E_{\pi_t}f
=\mathbb E_{\pi_t}\mathcal Lf
 +\operatorname{Cov}_{\pi_t}(f,m_A).
\tag{PS8}
\]

The operator `L` alone does not give the exact evolution of `pi_t`.
Sections 3--5 control its additional selection term. Section 6 separately
proves a stochastic comparison with the pure-birth process.

Ordinary nonnegative-field GHS and the plus-pin limit give

\[
0\le m_i^A\le1,\qquad
0\le\operatorname{Cov}_{\mu_A}(\sigma_i,\sigma_j)\le G(i,j),
\qquad
0\le m_{A\cup\{i\}}-m_A
=\frac{\operatorname{Cov}_{\mu_A}(X,\sigma_i)}{1+m_i^A}
\le c_i\le M.
\tag{PS9}
\]

These facts are used only in the actual nonnegative-field pin models.

## 3. Conditional record influences and the correct contraction norm

For `A subset S\{i}`, the exact conditional recording probability is

\[
q_i^t(A):=\pi_t(i\in A_{\rm full}\mid A_{\rm full}\setminus\{i\}=A)
=\frac{p_i(1+m_i^A)}{2-p_i+p_i m_i^A}.
\tag{PS10}
\]

This follows by taking the two weights in PS6 and using
`a(A+i)/a(A)=(1+m_i^A)/2`. For `m in [0,1]`,

\[
\frac d{dm}\frac{p_i(1+m)}{2-p_i+p_i m}
=\frac{2p_i(1-p_i)}{(2-p_i+p_i m)^2}
\le\frac{p_i}{2}.
\tag{PS11}
\]

Adding a different pin `j` changes `m_i^A` by
`Cov_(mu_A)(sigma_i,sigma_j)/(1+m_j^A)<=G(i,j)`. Therefore the conditional
influence matrix, with row `i` the updated coordinate and column `j` the
changed conditioning coordinate, obeys

\[
\begin{split}
d_{ij}(t)&:=\sup_{A\subset S\setminus\{i,j\}}
 |q_i^t(A\cup\{j\})-q_i^t(A)|
\le\frac{p_i(t)}2G(i,j)\le t w_iG(i,j),\qquad i\ne j,\\
d_{ii}(t)&=0,\qquad
\boxed{\ \max_j\sum_i d_{ij}(t)\le tM.\ }
\end{split}
\tag{PS12}
\]

The last norm is a **column** sum. The column indexed by `j` sums the
possible new disagreements caused by one disagreement at `j`.

Here is the required contraction proof, including its time normalization.
Fix `t>0`, and let `P_s^t` be heatbath dynamics for the fixed law `pi_t`,
with each record coordinate refreshed at rate one. Its generator is

\[
\mathcal H_t=\sum_{i\in S}(\mathbb E_i^t-I),
\tag{PS13}
\]

where `E_i^t` averages only record coordinate `i`, conditionally on all
others. Couple two copies by the same rate-one clocks and uniform
variables. If their disagreement set is `D`, updating `i` leaves a
disagreement with probability at most `sum_(j in D) d_ij(t)`.
The infinitesimal drift of their Hamming distance is therefore at most

\[
-|D|+\sum_{j\in D}\sum_i d_{ij}(t)
\le-(1-tM)|D|.
\tag{PS14}
\]

The telescoping bound used here permits the copies to differ at many
coordinates. Gronwall gives exponential contraction with rate `1-tM`.
For any Hamming-Lipschitz `h` with constant `L_h`,

\[
\sup_A |P_s^t h(A\cup\{i\})-P_s^t h(A)|
\le L_h e^{-(1-tM)s}.
\tag{PS15}
\]

In particular `L_(m_A)<=M` by PS9. The fixed-time record heatbath in
PS13 is only a tool for proving a covariance estimate; its parameter `s`
is not the source amplitude `t` and it is not the actual birth generator.

## 4. The covariance-to-birth estimate

The finite heatbath chain is reversible for `pi_t` and irreducible when
`t>0`. For every increasing record observable `f`, differentiating
`Cov_(pi_t)(P_s^t m,f)` in `s` and integrating to equilibrium gives

\[
\operatorname{Cov}_{\pi_t}(m,f)
=\int_0^\infty\sum_i
 \mathbb E_{\pi_t}\operatorname{Cov}_i^t(P_s^t m,f)\,ds.
\tag{PS16}
\]

For a two-point conditional distribution the integrand is exactly

\[
\operatorname{Cov}_i^t(P_s^t m,f)
=q_i^t(1-q_i^t)\,
 \Delta_i(P_s^t m)\,\Delta_i f,
\qquad \Delta_i f(A)=f(A\cup\{i\})-f(A),\quad i\notin A.
\]

There is no factor two in this identity or in PS16. Since `Delta_i f>=0`,
PS15 yields

\[
\operatorname{Cov}_{\pi_t}(m,f)
\le\frac{M}{1-tM}\sum_i
 \mathbb E_{\pi_t}\left[q_i^t(1-q_i^t)\Delta_i f\right].
\tag{PS17}
\]

To pay this conditional-variance expression by the actual birth rate,
observe from PS10 that

\[
q_i^t(A)
\le\frac{p_i}{2-p_i}(1+m_i^A)
=\tanh(tw_i)(1+m_i^A)
\le t w_i(1+m_i^A).
\tag{PS18}
\]

Also, conditioning on all coordinates except `i`,

\[
\mathbb E_{\pi_t}[q_i^t(1-q_i^t)\Delta_i f]
=\mathbb E_{\pi_t}[\mathbf1_{\{i\notin A\}}q_i^t(A)\Delta_i f(A)].
\]

Thus the sum in PS17 is at most `t E_(pi_t)Lf`. Finally `pi_t` is
associated: in the reverse construction after PS6, the record indicators
are increasing functions of associated Ising spins and independent
Bernoulli variables. Both `m_A` and `f` are increasing. We have proved

\[
\boxed{
0\le\operatorname{Cov}_{\pi_t}(m_A,f)
\le\frac{tM}{1-tM}\mathbb E_{\pi_t}\mathcal Lf,
\qquad tM<1,\quad f\text{ increasing}.
}
\tag{PS19}
\]

At `t=0` this holds by continuity. No bound on a higher cumulant of the
record mean and no replacement of `pi_t` by a product law is required.

## 5. Paying the variance selection term

For the source `X`, define

\[
\begin{split}
v_A&=\operatorname{Var}_{\mu_A}X,\qquad
K_A=-\kappa_{3,\mu_A}(X)\ge0,\\
a_A&=\sum_i\frac{w_i\operatorname{Cov}_{\mu_A}(X,\sigma_i)^2}{1+m_i^A},
\qquad J_t=-\operatorname{Cov}_{\pi_t}(m_A,v_A).
\end{split}
\tag{PS20}
\]

The exact one-pin variance identity [PE43][PE] and GHS give

\[
\begin{split}
v_{A\cup\{i\}}-v_A
&=\frac{\kappa_{3,\mu_A}(X,X,\sigma_i)}{1+m_i^A}
 -\frac{\operatorname{Cov}_{\mu_A}(X,\sigma_i)^2}{(1+m_i^A)^2}
\le0,\\
\mathcal L(-v)(A)&=K_A+a_A,\qquad
0\le a_A\le Mv_A\le Mv.
\end{split}
\tag{PS21}
\]

The last inequality uses `Cov_(mu_A)(X,sigma_i)<=c_i<=M` and
`sum_i w_i Cov_(mu_A)(X,sigma_i)=v_A`. Applying PS19 to the increasing
function `-v_A` proves

\[
0\le J_t\le\frac{tM}{1-tM}
 \mathbb E_{\pi_t}(K_A+a_A).
\tag{PS22}
\]

The exact evolution PS8 gives

\[
\ell_t:=-\frac d{dt}\mathbb E_{\pi_t}v_A
=\mathbb E_{\pi_t}(K_A+a_A)+J_t\ge0.
\tag{PS23}
\]

Solving PS22 for the fraction of this complete loss gives `J_t<=tM ell_t`,
which is PS2. Consequently, if `TM<1`,

\[
\begin{split}
\int_0^T J_t\,dt
&\le TM\left(v-\mathbb E_{\pi_T}v_A\right)\le TMv,\\
\int_0^T\mathbb E_{\pi_t}a_A\,dt&\le TMv,\\
\int_0^T\mathbb E_{\pi_t}K_A\,dt
&\ge(1-TM)\left(v-\mathbb E_{\pi_T}v_A\right)-TMv.
\end{split}
\tag{PS24}
\]

The exact mixture identity gives
`Var_(mu_T)X=E_(pi_T)v_A+Var_(pi_T)m_A`. Substituting this and weakening
the last line of PS24 proves PS3.

### A different observed positive source

The same estimate can be used with an observed source
`F=sum f_x sigma_x`, `f_x>=0`, while records are still generated by `X`.
Put

\[
v_F=\operatorname{Var}_\mu F,\qquad
C=\operatorname{Cov}_\mu(F,X),\qquad
M_F=\max_{i\in S}\operatorname{Cov}_\mu(F,\sigma_i).
\]

With `v_A^F=Var_(mu_A)F`, GHS makes `-v_A^F` increasing, and

\[
\mathcal L(-v^F)
=-\kappa_{3,\mu_A}(F,F,X)
 +\sum_i\frac{w_i\operatorname{Cov}_{\mu_A}(F,\sigma_i)^2}{1+m_i^A}.
\tag{PS25}
\]

The second term is at most `M_F C`. Repeating PS22--PS24 yields

\[
\boxed{
\int_0^T\mathbb E_{\pi_t}[-\kappa_{3,\mu_A}(F,F,X)]\,dt
\ge(1-TM)\left[v_F-\operatorname{Var}_{\mu_T}F\right]
 -T M_F C,
\qquad TM<1.
}
\tag{PS26}
\]

In particular the pins may all be outside the support of `F`. This
controls the genuine record-selection cost for such an exterior-source
experiment. It does not assert that the exterior source actually reduces
the observed variance by a fixed amount; that is a separate spatial input.

## 6. A separate stochastic comparison with pure births

This section is not needed for PS2--PS4. Let `nu_s` be the law of the
pure-birth process with the exact generator `L` in PS7, started from the
empty record, and let `Q_s` denote its semigroup. FKG makes `m_i^A`
nondecreasing in the record. Hence its birth rates are attractive:
for `A subset B` and `i notin B`, the rate of adding `i` in `A` is at most
its rate in `B`. A common-clock coupling at maximum rate `2w_i` proves
that `Q_s` preserves increasing functions.

For `TM<1`, set

\[
b(t)=\frac1{1-tM},\qquad
\tau(T)=\int_0^T b(t)\,dt
=-\frac1M\log(1-TM).
\tag{PS27}
\]

For increasing `f`, use the increasing, time-dependent observable
`q_t=Q_(integral_t^T b(r)dr) f`. Its derivative is
`partial_t q_t=-b(t)Lq_t`. Applying PS8 and PS19 gives

\[
\frac d{dt}\mathbb E_{\pi_t}q_t
=(1-b(t))\mathbb E_{\pi_t}\mathcal Lq_t
 +\operatorname{Cov}_{\pi_t}(q_t,m_A)\le0.
\]

At time zero `pi_0` is the empty record; at time `T`, `q_T=f`. Thus
`E_(pi_T)f<=E_(nu_(tau(T)))f`. Repeating the same argument with `b=1`
and the nonnegative lower covariance bound gives the other inequality:

\[
\boxed{\qquad
\nu_T\preceq_{\rm st}\pi_T\preceq_{\rm st}\nu_{\tau(T)},
\qquad TM<1.
\qquad}
\tag{PS28}
\]

This is a comparison of actual correlated laws, not an equality of
evolutions. When `TM->0`, `tau(T)/T->1`, but the absolute difference
`tau(T)-T` can grow. No total-variation approximation or replacement of
the full record law is inferred from this relative time comparison.

## 7. Application to the original critical profile

Adopt the fixed nonzero nonnegative compact smooth profile and actual
variance normalization of [PE2--PE5][PE]:

\[
X_R=\sum_i w_{R,i}\sigma_i,\quad
\operatorname{Var}_\mu X_R=1,\quad
W_R=\sum_i w_{R,i},\quad
M_R=\max_i\mu(X_R\sigma_i),\quad
1\le M_RW_R\le A_f.
\]

As in [PE10][PE], define the actual homogeneous critical magnetization
`m_c(h)` and

\[
H_R=W_R\|w_R\|_\infty,\qquad
\eta_R=m_c(H_R)\longrightarrow0,\qquad
T_R=4W_R\eta_R.
\tag{PS29}
\]

The already proved critical continuity and ferromagnetic comparison in
[PE9--PE14][PE] give

\[
\operatorname{Var}_{\mu_{T_R}}X_R\le\frac14,
\qquad T_RM_R\le4A_f\eta_R\longrightarrow0.
\tag{PS30}
\]

PS3 immediately yields PS4 for all sufficiently large real source scales.
The sharper last line of PS24 also gives
`integral E K_A >=3/4-7A_f eta_R`; the simpler constant in PS4 is retained
so its two small payments are separately visible.

All arguments above pass to the prescribed infinite free state at each
fixed `R`: the source and record set are finite, all joint pin events
have positive probability, and finite free exhaustion gives the stated
conditional moments, GHS bounds, and record generators. One then lets
`R` grow. No conditional signed-field comparison is assumed.

The result removes one concrete alternative in the earlier integrated
budget. It still permits the conditional third response to be spread over
an increasing interval. It gives no bound for that integral restricted to
a fixed `T`, no fixed-time interior variance loss from exterior pins,
and no new estimate on `u_R` or on its averaged logarithm. The original
full conformal scaling-limit problem remains open.

### 7.1. Negligible selection throughout the pressure escape window

There is a useful joint consequence of the proved sliding-scale
susceptibility and covariance-row estimates in
[spatial-pressure-response.md](spatial-pressure-response.md), SP2,
SP6--SP7. Use that note's original fixed profile and notation

\[
R=P(h)^{-1/3},\qquad F_R=\sum_x f(x/R)\sigma_x,\qquad
V_R=\operatorname{Var}_{\mu}F_R,\qquad z_R=h^2V_R.
\tag{PS31}
\]

Choose `ell>=1` and `L=ceil(ell R/sqrt(z_R))` with `L>=R`.
The latter condition is automatic on the collapsing branch `z_R<=1`.
Let `D` be any nonempty subset of the physical cube `Lambda_L`, and
generate the exact record law with the **unnormalized original source**
`X=X_(h,D)=h S_D`. In particular `D=Lambda_L` is the original finite
uniform-field tilt. Directly, for each `i in D`,

\[
\operatorname{Cov}_{\mu}(X,\sigma_i)
\le h\chi_{2L},\qquad
M_X\le C_f h(L/R)^2\chi_R
\le C_f\ell^2\frac{P(h)}h.
\tag{PS32}
\]

The last step uses `V_R asymp_f R^3 chi_R`, `h^2V_R=z_R`, and
`R^(-3)=P(h)`; integer rounding changes only the constant. Thus
`t M_X` is uniformly small for every source time `0<=t<=1` whenever

\[
\varepsilon_h:=C_f\ell^2P(h)/h\longrightarrow0.
\tag{PS33}
\]

The same parameter pays regression for the fixed observed source `F_R`,
including when `D` lies entirely outside its support. Indeed SP7 and
the sum of its inverse-distance weight over `Lambda_L` give

\[
M_F:=\max_{i\in D}\operatorname{Cov}_{\mu}(F_R,\sigma_i)
\le C_f V_R/R^3,\qquad
C:=\operatorname{Cov}_{\mu}(F_R,X)
\le C_f h V_R(L/R)^2.
\]

Enlarging the fixed constant in PS33 if necessary, these imply both
`M_X<=epsilon_h` and `M_F C/V_R<=epsilon_h`. Let
`v_A^F=Var_(mu_A)F_R`,
`Delta V=V_R-E_(pi_1)v_A^F`, and
`J_t^F=-Cov_(pi_t)(mu_A X,v_A^F)`. When `epsilon_h<1`, PS22--PS26 give the actual
relative-loss bounds

\[
\int_0^1 J_t^F\,dt\le\varepsilon_h\Delta V,
\qquad
\int_0^1\mathbb E_{\pi_t}a_A^F\,dt\le\varepsilon_h V_R,
\tag{PS34}
\]

and, writing `mu_(h,D)=e^X mu/(mu e^X)`,

\[
\boxed{
\frac1{V_R}\int_0^1\mathbb E_{\pi_t}
 [-\kappa_{3,\mu_A}(F_R,F_R,X)]\,dt
\ge(1-\varepsilon_h)
 \left(1-\frac{\operatorname{Var}_{\mu_{h,D}}F_R}{V_R}\right)
 -\varepsilon_h.
}
\tag{PS35}
\]

The condition is nonvacuous on a growing spatial window:
`P(h)/h<=m_c(h)->0`, so one may choose `ell->infinity` while
`ell^2 P(h)/h->0`. These radii are at and above the necessary escape
scale `R/sqrt(z_R)` identified by SP3 and the associated response
bounds. Nevertheless actual record selection is negligible relative
to any variance loss throughout this window. If an exterior source
in this window were shown to reduce the observed variance by a fixed
fraction, PS35 would assign that loss to its genuine conditional
mixed third response up to a vanishing error. Neither such a loss
nor capture of a fixed fraction of homogeneous pressure is asserted
here. The state defining `V_R`, all source covariances, and the pin
conditionals remains the original infinite free state; no finite-box
pressure marginal is substituted for it.

## Sources and derivation record

- [Session-3 pin-evolution.md, fixed commit 39a4810d][PE], PE25--PE48:
  exact original-source pin law, generator, positive variance evolution,
  and the critical growing time. The relevant complete derivations were
  read; their unchanged parts are adopted, not labeled a new review.
- The same note's PE2--PE14 supplies the original critical source
  estimates and its primary critical-continuity and GHS sources. Only
  its proved `T_R M_R->0` and `Var_(mu_(T_R))X_R<=1/4` are used in
  Section 7, not any fixed-time or positive-Binder premise.
- PS10--PS19 derive the record conditional probabilities, spatial
  influence kernel, rate-one heatbath contraction, and covariance
  comparison explicitly. The different-observable estimate PS26,
  stochastic sandwich PS28, and pressure-scale consequences PS31--PS35
  retain this pointwise mechanism. The integrated consequence PS3--PS4
  overlaps with the stronger concurrent session-3 result credited above.
- The mixed-response theorem in
  [mixed-source-response.md](mixed-source-response.md) motivated looking
  for a spatially faithful response mechanism. It is not an assumption
  of the selection estimate. A direct ball-removal application of that
  theorem was not recorded as new: the earlier finite-response and
  magnetic-scale work already establishes the corresponding boundary
  amplification.

[PE]: https://github.com/TheorySwampland/ising-model-cache/blob/39a4810d2c907ef780a912477bb43278d53adcad/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-evolution.md
