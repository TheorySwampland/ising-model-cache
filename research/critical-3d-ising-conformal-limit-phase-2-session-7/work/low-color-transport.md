# Critical Stieltjes transport and the remaining low-color response

**Eleventh-batch continuation.** [six-color-response.md](six-color-response.md), SX1–SX48, combines the complete sign score with its full conditional-kernel partner: every even color at least four cancels exactly in the physical response. The standalone sign-sector estimates below remain valid, but separate sign-six decay is unnecessary for this combined representation. The retained bond/color source has a complete geometry score, a color-linear coefficient drift and \(O(\tau/\chi)\) physical endpoint errors. BP also proves a Lipschitz critical curve, removing the possible singular derivative measure on its hardening interval. The remaining geometry response is not proved small.

Date: 2026-10-29, UTC. Tenth exploration batch.
Status: author derivation, using the identified inherited inputs and
the concurrent in-unit calibration theorem. This is not independent
review or a priority claim. ENTRY.md was read in full.

The preceding SS theorem bounded high-color insertions only at an
actual critical parameter. Its path application still required an
unpaid diagram and variation budget. The new calibration results in
[calibration-variation.md](calibration-variation.md) (CV) pay those
requirements. This note develops their consequences:

- The entire color-at-least-eight part of the complete sign score has
  an integrated \(O(T^3/R)\) response, both on suitably selected actual
  finite HF curves and on the actual critical curve interpreted by
  Stieltjes integration.
- The complete conditional physical kernel, including the conditional
  interaction drift, has normalized shape response
  \(O(T^2)+o_R(1)\). Its scalar variance contribution is
  \(T(12\beta_c(1/T)-3)/8+O(T^2)+o_R(1)\).
- The leading four-cluster star has a nonpositive integrated
  fourth-shape response along the actual critical curve. This includes
  any singular continuous part of that curve. The sign is for this
  component, not for the full response.

The complete low-color score remains. In particular these statements
do not prove a common magnetic scalar, fixed-strength universality or
the original conformal-limit proposition.

## 1. Actual critical curves and finite observation laws

Use the actual quartic family
\[
 d\mu_{\tau,\beta,D}(\phi)\propto
 \exp\left\{\beta\sum_{\{x,y\}\in E_D}\phi_x\phi_y
       -\tau^{-1}\sum_{x\in D}(\phi_x^2-1)^2\right\}\,d\phi,
 \qquad 0<\tau\le T\le\tau_0.
 \tag{LT1}
\]
All observation domains below are finite free cubic boxes. At
\(\tau=0\), LT1 means the corresponding ordinary Ising law.
Let
\[
 b(\tau)=\beta_c(1/\tau),\quad b(0)=\beta_I,\qquad
                       u(\tau)=\sqrt\tau\,b(\tau).
 \tag{LT2}
\]
The fixed hardening interval is small enough that every displayed
coupling lies in one positive compact interval and all complete
conditional expansions of SM/BR apply uniformly.

The new CV17, CV24 and CV30 give the following inputs:

1. \(b\) is continuous on \([0,T]\), with \(b(\tau)-\beta_I=O(\tau)\).
2. \(u\) is nondecreasing. Thus \(b\) is of bounded variation on every
   compact subinterval of \((0,T]\).
3. For every \(a>0\),
   \[
       \int_{(0,s]}\tau^a\,|db|(\tau)\le C_a s^a,\qquad s\le T.
       \tag{LT3}
   \]

Neither absolute continuity nor differentiability everywhere is
assumed. In fact, the order of \(u\) implies the sharper measure
inequality
\[
 db\ge-\frac{b(\tau)}{2\tau}\,d\tau.
 \tag{LT4}
\]
It follows by differentiating \(u=\sqrt\tau b\) as a Stieltjes
product and using \(du\ge0\). For \(a\ge1\), integration by parts
also gives
\[
 \int_{(0,s]}\tau^a|db|
 \le s^a b(s)-(a-1)\int_0^s\tau^{a-1}b(\tau)\,d\tau
 \le b_+s^a.
 \tag{LT5}
\]
Indeed, \(db^-\le b(\tau)d\tau/(2\tau)\); apply
\(|db|=db+2db^-\) first on \([\epsilon,s]\), then let
\(\epsilon\downarrow0\). This proof does not bound the unweighted
variation at zero.

Let \(w_R(x)=f(x/R)\), where \(f\) is a fixed smooth nonnegative
compactly supported function with a positive core. Other fixed smooth
profiles \(u_{j,R}\) are dominated by a chosen positive envelope of
this type. Enlarge that envelope once to include their derivative
envelopes when needed. Choose \(D_R=\Lambda_{L_R}\) with
\(L_R/R\to\infty\), and keep the profiles a distance of order \(R\)
from its boundary. Write
\[
 X_v=\sum_xv_x\phi_x,\quad S_v=\sum_xv_xs_x,\quad
 m_x(s)=E[\phi_x\mid s],\quad M_v=\sum_xv_xm_x(s),
\]
\[
 V=E X_w^2,\quad P=E M_w^2,\quad
 \chi_R(\tau)=V/\|w_R\|_2^2,\qquad
 \underline\chi_R=\inf_{0\le\tau\le T}\chi_R(\tau),
 \tag{LT6}
\]
at \((\tau,b(\tau))\) in \(D_R\). CV33--CV35, fixed-subbox GKS,
and the positive core give
\[
                  \underline\chi_R\longrightarrow\infty.
 \tag{LT7}
\]
QB's uniform critical variance capture gives a fixed positive capture
ratio for all these sources, for all sufficiently large \(R\). All
constants below can depend on the fixed profiles, moment degree and
the retained compact parameter interval, but not on \(R,L_R\) or
softness in this interval.

## 2. Exact response on a continuous critical curve

### 2.1 The chain rule does not require a critical derivative

If \(F(\tau,\beta)\) is \(C^1\) on a neighborhood of a compact segment
of the critical graph with \(\tau>0\), then
\[
 dF(\tau,b(\tau))
   =\partial_\tau F(\tau,b(\tau))\,d\tau
        +\partial_\beta F(\tau,b(\tau))\,db.
 \tag{LT8}
\]
Here and below integration is Lebesgue--Stieltjes integration.
For completeness, expand \(F\) between successive points of a
partition. The error of its first-order expansion is at most the
modulus of continuity of its gradient, at the maximal increment of
\((\tau,b(\tau))\), times the sum of the increments' absolute sizes.
Continuity makes the first factor tend to zero; bounded variation
bounds the second. The two first-order sums converge to the two
integrals in LT8. This proves the chain rule, including a singular
continuous \(db\), without replacing it by \(b'(\tau)d\tau\).

At each fixed finite graph, physical and sign moments in LT1 are
\(C^1\) for positive softness. The inherited finite hardening expansion
gives their continuous Ising limits at zero. We first integrate LT8
on \([\epsilon,T]\), and take the hard endpoint only after deriving
the bounds below.

### 2.2 A raw physical source has a conditional-kernel response

Let \(H(s;\tau,\beta)\) be the complete log sign weight, and write
\(\nu\) for its normalized law. Put \(A_t=\partial_tH\),
\(t\in\{\tau,\beta\}\). Sign-independent choices of the normalization
of \(H\) do not affect any covariance.

For a fixed mixed product \(F_X=\prod_{j=1}^pX_{u_j}\), define
\(\mathcal P_F(s)=E[F_X\mid s]\) and
\(\mathcal P_2(s)=E[X_w^2\mid s]\). Derivatives of these conditional
polynomials are taken at fixed sign record and fixed sources. Set
\[
 \mathcal K_{F,t}
 =V^{-p/2}\left\{
       E_\nu\partial_t\mathcal P_F
       -\frac p2\frac{E F_X}{V}
                               E_\nu\partial_t\mathcal P_2\right\},
\]
\[
 \mathcal B^\phi_F(A)
 =V^{-p/2}\left\{
       \operatorname{Cov}(F_X,A)
       -\frac p2\frac{E F_X}{V}\operatorname{Cov}(X_w^2,A)\right\}.
 \tag{LT9}
\]
The finite expectation derivative and LT8 give exactly
\[
 d\left(\frac{E F_X}{V^{p/2}}\right)
 =[\mathcal K_{F,\tau}+\mathcal B^\phi_F(A_\tau)]\,d\tau
       +[\mathcal K_{F,\beta}+\mathcal B^\phi_F(A_\beta)]\,db.
 \tag{LT10}
\]
The analogous raw sign-source formula has \(\mathcal K=0\), because
the source itself is fixed on sign space. Its variance normalizer is
the actual sign variance.

For the scalar physical variance, set
\[
 \mathcal A^{\rm ker}_t
       =V^{-1}E_\nu\partial_t\mathcal P_2,\qquad
 \mathcal A^{\rm sign}(A)
       =V^{-1}\operatorname{Cov}(X_w^2,A).
 \tag{LT11}
\]
Then \(d\log V=(\mathcal A^{\rm ker}_\tau+
\mathcal A^{\rm sign}(A_\tau))d\tau+
(\mathcal A^{\rm ker}_\beta+
\mathcal A^{\rm sign}(A_\beta))db\).

These identities retain the entire conditional kernel. In particular
SS's exact color orthogonality applies to the raw \(X_w^2\) in LT9,
not to the generally nonlinear \(M_w^2\).

## 3. The complete conditional-kernel cost is now bounded

### 3.1 Source-dependent derivatives of the conditional kernel

Let
\[
 L_s(h)=\log E[e^{h\cdot\phi}\mid s]
          =h\cdot m(s)+K_s(h),\qquad
                K_s(0)=\nabla_hK_s(0)=0.
 \tag{LT12}
\]
The conditional source expansion in SM/CN and the source-dependent
complex-softness argument of BR38 give, on a fixed smaller complex
source polydisc,
\[
 \sup_{s,x}\sum_y|\partial_{h_x}\partial_{h_y}L_s(h)|\le C\tau,
\]
\[
 \sup_{s,x}\sum_y|\partial_\tau\partial_{h_x}
                         \partial_{h_y}L_s(h)|\le C,\qquad
 \sup_{s,x}\sum_y|\partial_\beta\partial_{h_x}
                         \partial_{h_y}L_s(h)|\le C\tau.
 \tag{LT13}
\]
Here is the derivative justification. The complete rooted source
expansion is holomorphic on
\(|\tau-\tau_*|\le c\tau_*\), with a fixed smaller complex
\(\beta\) neighborhood. Its conditional Hessian has rooted norm
\(C\tau_*\), including every connected support. Cauchy's formula on
the softness disk costs \(C/\tau_*\); the fixed coupling disk costs
a constant. Source derivatives are taken on a smaller fixed source
polydisc, and support-size factors are absorbed by a larger initial
rooted exponent. This is the same complete complex expansion used
in BR38, with two source marks. It does not differentiate a real
inequality or discard a conditional cumulant.

Consequently, with \(d_t=\partial_tm\),
\[
 \partial_t L_s(h)=h\cdot d_t(s)+B_{s,t}(h),\qquad
 |B_{s,\tau}(h)|\le C\|h\|_2^2,\qquad
 |B_{s,\beta}(h)|\le C\tau\|h\|_2^2.
 \tag{LT14}
\]
The same argument gives \(|K_s(h)|\le C\tau\|h\|_2^2\).
All bounds are uniform in the complete sign record.

For normalized \(h=\sum_jz_ju_j/\sqrt V\), with \(z\) on any fixed
compact set and \(R\) sufficiently large, these costs are
\(C_z/\chi_R\) and \(C_z\tau/\chi_R\), respectively. To extract
moments, average
\[
 \partial_t e^{L_s(h)}
       =e^{L_s(h)}[h\cdot d_t(s)+B_{s,t}(h)].
 \tag{LT15}
\]
Physical GHS and conditional Jensen bound the averaged absolute
exponentials on a fixed complex source set. The complete oscillation
norms of \(d_\tau,d_\beta\) are \(O(1)\), \(O(\tau)\); the existing
quasilocal conversion bounds their smeared \(L^2\) norms by
\(C\sqrt V\), \(C\tau\sqrt V\). Cauchy--Schwarz therefore also
bounds the term containing \(h\cdot d_t\).

Replacing \(e^{L_s(h)}\) by \(e^{h\cdot m}\) in that term costs
\(C_z\tau/\chi_R\) times this norm, because the full \(K_s(h)\) is
bounded as above. Cauchy's source formula extracts any fixed mixed
coefficient. BR5 and BR7 pay the normalizer and moment changes
from \(V\) to \(P\). Writing \(\mathcal T^M_F(d_t)\) for BR28's
normalized mean-field drift, one obtains
\[
 |\mathcal K_{F,\tau}-\mathcal T^M_F(d_\tau)|
                 \le C_p/\chi_R,\qquad
 |\mathcal K_{F,\beta}-\mathcal T^M_F(d_\beta)|
                 \le C_p\tau/\chi_R,
 \tag{LT16}
\]
\[
 \left|\mathcal A^{\rm ker}_\tau-
             \frac{2E(M_w(d_\tau)_w)}P\right|\le C/\chi_R,\qquad
 \left|\mathcal A^{\rm ker}_\beta-
             \frac{2E(M_w(d_\beta)_w)}P\right|\le C\tau/\chi_R.
 \tag{LT17}
\]
For the scalar assertion one can equivalently differentiate
\(\mathcal P_2=M_w^2+\operatorname{Var}(X_w\mid s)\); LT13 directly
bounds the derivative of its second term. The generating-function
proof proves compact entire-source versions of LT16 as well.

### 3.2 Full mean drift, including its interaction contribution

Let \(\mathcal L_D=6I-A_D\). The complete first mean coefficient
and its justified derivatives in BR36--BR40 give
\[
 \begin{split}
 d_\tau-c_\tau m
       &=-\frac\beta8\mathcal L_Ds+\mathcal R_\tau,
       &c_\tau&=\frac{12\beta-3}{16},
       &\|\mathcal R_\tau\|_{\kappa,\rm root}&\le C\tau,\\
 d_\beta-c_\beta m
       &=-\frac\tau8\mathcal L_Ds+\mathcal R_\beta,
       &c_\beta&=\frac{3\tau}{4},
       &\|\mathcal R_\beta\|_{\kappa,\rm root}&\le C\tau^2.
 \end{split}
 \tag{LT18}
\]
The coefficients are those of the derivative of the *full*
conditional mean. Using only the one-site quantile velocity would
miss BR42's conditional interaction contribution and give a
different \(c_\tau\).

At the critical parameters in LT2, QB's sliding estimate and the
captured variance imply
\[
 \max_j\frac{\|S_{\mathcal L_Du_j}\|_2}{\sqrt V}\le C R^{-2}.
 \tag{LT19}
\]
The same holds for the reference profile. The sources are smooth and
away from the free boundary, so there is no sharp cutoff shell in
this formula. The complete remainders in LT18 convert to source
\(L^2\) bounds \(C\tau\sqrt V\), \(C\tau^2\sqrt V\), by the
BO/QT quasilocal comparison used in QG39. BR34 then yields
\[
 \begin{split}
 |\mathcal K_{F,\tau}|
    &\le C_p(R^{-2}+\chi_R^{-1}+\tau),\\
 |\mathcal K_{F,\beta}|
    &\le C_p(\tau R^{-2}+\tau\chi_R^{-1}+\tau^2).
 \end{split}
 \tag{LT20}
\]
For the scalar kernel, the same right sides bound
\(|\mathcal A^{\rm ker}_\tau-2c_\tau|\) and
\(|\mathcal A^{\rm ker}_\beta-2c_\beta|\), respectively.

Every higher hardening order is still inside the exact definitions
and the complete remainders. The \(O(\tau)\) in LT18 is a norm
bound for the full nonlinear drift, not its deletion.

### 3.3 Integrated shape and scalar consequences

LT3, LT7 and LT20 prove the absolutely convergent bound
\[
 \boxed{
 \int_0^T|\mathcal K_{F,\tau}|\,d\tau+
       \int_{(0,T]}|\mathcal K_{F,\beta}|\,|db|
 \le C_p\left[T^2+
                 T(R^{-2}+\underline\chi_R^{-1})\right].}
 \tag{LT21}
\]
The complete conditional-kernel shape response is therefore
\(O(T^2)+o_R(1)\), without an unweighted critical variation bound.
It is not claimed to vanish at fixed \(T>0\).

The leading scalar one-form is exact:
\[
       2c_\tau\,d\tau+2c_\beta\,db
             =d\left[\frac{12\tau b(\tau)-3\tau}{8}\right].
 \tag{LT22}
\]
Thus
\[
 \boxed{
 \int_0^T\mathcal A^{\rm ker}_\tau\,d\tau+
       \int_{(0,T]}\mathcal A^{\rm ker}_\beta\,db
 =\frac{T[12b(T)-3]}8+
       O\!\left(T^2+T[R^{-2}+\underline\chi_R^{-1}]\right).}
 \tag{LT23}
\]
This is the conditional-kernel share of the variance response.
The color-zero/two sign-score share in LT11 is still required for
the physical amplitude. LT23 does not identify its limit or the
normalization constant in the original problem.

## 4. The entire high-color response is paid

Use the exact amplitude/FK/color coupling at each parameter.
For either raw sign or raw physical sources let
\(\mathcal B^\ell_F(A^{[q]})\) denote SS's corresponding normalized
insertion. Its normalization term is exactly zero for \(q\ge4\).
All projections are those of the actual joint law at that parameter.

The displayed pair and four-spin terms in the complete action
SS42--SS48 imply
\[
 \|(A_\tau)^{[\ge6]}\|_{\rm induced}
        \le C\tau^2,\qquad
 \|(A_\beta)^{[\ge6]}\|_{\rm induced}
        \le C\tau^3.
 \tag{LT24}
\]
The notation means the color projection of a complete support
decomposition whose SS22 norm has the displayed bound; it is not a
claim that the projected function is local on sign space.
In particular SS26, SS28 and SS32 give
\[
 |\mathcal B^\ell_F((A_\tau)^{[\ge8]})|
                  \le C_p\tau^2/R,\qquad
 |\mathcal B^\ell_F((A_\beta)^{[\ge8]})|
                  \le C_p\tau^3/R.
 \tag{LT25}
\]
The finite critical variance capture is uniform in softness.
The compact entire-source version follows from SS28: its
\(\sup_x(Gw)(x)/\sqrt V\le CR^{-1/2}\) condition holds uniformly
for every fixed source compact set at sufficiently large \(R\).

Combining LT25 with LT3 proves
\[
 \boxed{
 \int_0^T|\mathcal B^\ell_F((A_\tau)^{[\ge8]})|\,d\tau+
 \int_{(0,T]}|\mathcal B^\ell_F((A_\beta)^{[\ge8]})|\,|db|
                     \le C_{p,f}T^3/R.}
 \tag{LT26}
\]
This is an actual critical-path result, including a possible singular
part of the critical temperature curve. It controls every fixed mixed
moment and compact entire source sets. It is not a formal integral of
an assumed critical derivative.

### 4.1 The same budget on the original finite calibration curves

There is also a version that keeps only smooth finite curves, as in
the previous batches. First specify \(R,D_R\), the profiles and any
desired endpoint accuracies. CV26--CV29 then allow separate HF
calibration boxes to be chosen so that
\[
 \sup_{0\le\tau\le T}|\beta_R(\tau)-b(\tau)|\le\delta_R,\qquad
 \int_0^T(\tau^2+\tau^3|\beta'_R|)\,d\tau\le CT^3.
 \tag{LT27}
\]
The accuracy \(\delta_R>0\) can be specified after the observation
graph, without a quantitative upper bound on the calibration boxes.

One direct choice uses continuity of the finite source diagrams
\[
 \mathfrak D_q^\ell(\tau,\beta)
 =\sum_{x\in D_R}
    \left[\frac{(G_{\tau,\beta}^\ell w_R)(x)}
                       {\sqrt{V_{\ell,\tau,\beta}(w_R)}}\right]^q.
 \tag{LT28}
\]
They are continuous on the relevant compact parameter set, including
the finite Ising limit at zero softness, and their variance
denominators have a uniform positive lower bound. Select the
calibration accuracy so that their values, and the required maximal
source covariance, differ from their critical values by at most
\(R^{-2}\). Their actual path values then obey
\[
       \sup_\tau\mathfrak D_{8,R}^\ell(\tau,\beta_R(\tau))
                 \le C/R,\qquad
       \sup_{\tau,x}a_x^\ell\le CR^{-1/2}.
 \tag{LT29}
\]
SS51 and LT27 therefore give the same \(C_{p,f}T^3/R\) integrated
bound, now in the exact finite observation laws along \(\beta_R\).
This pays SS53 rather than assuming it.

There is a quantitative alternative for the temperature tube.
Let \(G_0=G^\phi_{\tau,b(\tau),D_R}\) and
\(\chi_D=\max_x\sum_yG_0(x,y)\le CL_R^2\). The inherited actual
quartic Lebowitz inequality gives \(G'\le G A_DG\) entrywise.
For \(\delta=\beta-b(\tau)\ge0\), the positive Riccati comparison is
\[
 G_{\tau,\beta}\le
       (I-\delta G_0A_D)^{-1}G_0,\qquad
              6\delta\chi_D<1.
 \tag{LT30}
\]
Both row and column sums of \(G_0A_D\) are at most \(6\chi_D\),
so its norm on every \(\ell^q\), \(1\le q\le\infty\), is at most
that constant. Hence
\[
 \|G_{\tau,\beta}w\|_q
       \le(1-6\delta\chi_D)^{-1}\|G_0w\|_q.
 \tag{LT31}
\]
Also \(V_{\tau,\beta}\ge V_0\) for this positive temperature
increment. For a negative increment, GKS gives \(G_{\tau,\beta}\le
G_0\), and
\(\partial_\beta\log V\le6\chi_D\) below the critical endpoint:
indeed \(w^TG A_DGw\le6\|Gw\|_2^2\le6\chi_Dw^TGw\).
Thus \(V_{\tau,\beta}\ge e^{-6|\delta|\chi_D}V_0\).
Consequently every fixed \(\mathfrak D_q^\phi\) is within a fixed
factor of its critical upper bound whenever
\(|\delta|L_R^2\le c\). SS8 transfers the same conclusion to sign
diagrams. This also preserves the captured variances, the smooth
source-gradient bound and the divergence in LT7. Taking
\(\delta_R L_R^2\to0\) in LT27 is therefore sufficient.

In this tube LT21 holds on the finite curves using CV14 in place
of LT3. LT23 holds with their terminal \(\beta_R(T)\). No
critical-path estimate is being assigned to an arbitrary curve
merely because its temperatures stay in the original \(O(\tau)\)
corridor.

## 5. What remains at low color

### 5.1 The leading fourth-color measure has a definite sign

For a nonnegative reference source, retain SS49's nonnegative
four-cluster mass product \(\mathcal F_R^\ell(\tau)\).
The complete color-four score one-form is
\[
 (A_\tau)^{[4]}d\tau+(A_\beta)^{[4]}db
       =-\mathcal Q_4^{[4]}\,dc+\mathcal R^{[4]},
 \qquad c(\tau)=\frac{3}{64}\tau^2b(\tau)^3,
 \tag{LT32}
\]
where the variation of the complete remainder is bounded in its
inducing SS22 norm by
\[
                 C\,d\mu_T,\qquad
 d\mu_T(\tau)=\tau^2\,d\tau+\tau^3\,|db|(\tau),\qquad
                        \mu_T((0,T])\le CT^3.
 \tag{LT33}
\]
The derivative of \(c\) is exactly
\((3b^3\tau/32)d\tau+(9b^2\tau^2/64)db\), the coefficient in
SS46. By LT2 and LT4,
\[
 c(\tau)=\frac3{64}\sqrt\tau\,u(\tau)^3
                  \quad\hbox{is nondecreasing},\qquad
 dc=\frac3{128}b^3\tau\,d\tau
                  +\frac9{64}b^2\tau^{3/2}\,du\ge0.
 \tag{LT34}
\]
The chain rule for the cubic is valid because \(u\) is continuous.
There are no jump corrections.

For a normalized fourth moment, SS39 and SS50 consequently give
the exact leading color-four contribution
\[
 \begin{split}
 -24\int_{(0,T]}\mathcal F_R^\ell\,dc
   ={}&-\frac9{16}\int_0^T
                 b^3\tau\,\mathcal F_R^\ell\,d\tau\\
     &-\frac{27}{8}\int_{(0,T]}
                 b^2\tau^{3/2}\mathcal F_R^\ell\,du
       \le0.
 \end{split}
 \tag{LT35}
\]
The complete fourth-color response differs from this by at most
\[
               C\int_{(0,T]}\mathfrak D_4^\ell(R,\tau)\,d\mu_T.
 \tag{LT36}
\]
This sign statement is stronger than choosing an arbitrary bounded
finite derivative in SS50: it applies to the true critical curve,
including its singular continuous variation.

It does not give a sign for the complete fourth response. The
color-zero/two terms, and the exact kernel term for physical sources,
are still present. Nor is the error in LT36 bounded by an unproved
multiple of \(\mathcal F_R^\ell\). The available estimate
\(\mathfrak D_4\le C\chi(R)^2/R^3\le CR\) does not make LT36
vanish at fixed \(T\). No positive macroscopic lower bound on
\(\mathcal F_R^\ell\) is claimed.

### 5.2 Color six has a precise measure-sensitive sufficient condition

SS's sixth-color bound and LT24 give
\[
 |\mathcal I_{6,F,R}^\ell|
       \le C_p\int_{(0,T]}
            \left(\frac{\chi_\ell(R,\tau)}{R^2}\right)^3\,d\mu_T,
 \tag{LT37}
\]
where \(\chi_\ell(R,\tau)\) is the actual infinite critical block
susceptibility, and the finite variance capture is included in the
constant. The integrand is uniformly bounded by the infrared upper
bound. Hence a sufficient condition for this response to vanish is
\[
 \frac{\chi_\ell(R,\tau)}{R^2}\longrightarrow0
                 \quad\text{for }\mu_T\text{-almost every }\tau.
 \tag{LT38}
\]
Dominated convergence then pays the whole sixth-color response.
The same argument applies to compact entire source sets.

For example, a tight positive critical bump at any exponent
\(\Delta(\tau)>1/2\), at \(\mu_T\)-almost every softness, implies
LT38 by the already recorded GHS/Paley--Zygmund argument. A uniform
such tightness premise on compact softness intervals is stronger
than necessary. Neither premise is proved here. A merely
Lebesgue-almost-everywhere premise cannot replace the displayed
one without controlling the possible singular part of \(db\).

## 6. The actual remaining response and its endpoint meaning

For clarity, define the low-color sign-score one-form on
\([\epsilon,T]\) by
\[
 \begin{split}
 \mathcal I_{\le6,F,R}^\ell(\epsilon,T)
 ={}&\int_\epsilon^T
       \mathcal B^\ell_F\!\left(
                   \sum_{q=0,2,4,6}(A_\tau)^{[q]}\right)d\tau\\
 &+\int_{[\epsilon,T]}
       \mathcal B^\ell_F\!\left(
                   \sum_{q=0,2,4,6}(A_\beta)^{[q]}\right)db .
 \end{split}
 \tag{LT39}
\]
Terms with \(q>p\) are exactly absent for a degree-\(p\) product.
For the fourth moment the color-zero/two formula is precisely
SS39's \(B_0+B_2\), while LT32--LT36 treat its color-four part.
No random geometry term in color zero has been replaced by a
constant.

The finite critical physical comparison now reads
\[
 \begin{split}
 \frac{E_{T,b(T)}F_X}{V_T^{p/2}}
       -\frac{E_{0,\beta_I}F_S}{V_0^{p/2}}
  ={}&\lim_{\epsilon\downarrow0}
       \left[
        \int_\epsilon^T\mathcal K_{F,\tau}\,d\tau+
        \int_{[\epsilon,T]}\mathcal K_{F,\beta}\,db
                 +\mathcal I_{\le6,F,R}^\phi(\epsilon,T)\right]\\
     &+O_{p,f}(T^3/R).
 \end{split}
 \tag{LT40}
\]
The kernel integrals are absolutely convergent by LT21; the
high-color integrals are absolutely convergent by LT26. Thus the
combined low-color improper integral has a well-defined limit,
because the finite moment at the lower endpoint converges to its
Ising value. No absolute-integrability claim for the separate
unweighted thermal low-color terms at zero is needed.

QB transfers both endpoint laws to their actual infinite critical
states, with the additional mixed-moment error
\[
 C_{p,f}\frac R{L_R}
          \left[1+\log(L_R/R)\right]^{\max\{p/2-1,0\}}.
 \tag{LT41}
\]
The finite raw sign-law comparison has the identical score formula
and no kernel term. The construction works for each observation scale,
not only along a selected subsequence of \(R\).

In particular LT21 makes the difference between the complete
physical shape change and the retained low-color integral at most
\(C_pT^2+o_R(1)\). Keeping the exact kernel in LT40, rather than
using that bound, retains all hardening orders and is the appropriate
identity if a fixed-\(T\) universality proof is attempted.

The scalar counterpart is especially short. Color degrees at least
four contribute exactly zero to the raw physical variance, so
\[
 \begin{split}
 \log\frac{V_T}{V_0}
 ={}&\frac{T[12b(T)-3]}8\\
 &+\lim_{\epsilon\downarrow0}\left[
   \int_\epsilon^T\mathcal A^{\rm sign}
                       ((A_\tau)^{[0]}+(A_\tau)^{[2]})\,d\tau
  +\int_{[\epsilon,T]}\mathcal A^{\rm sign}
                       ((A_\beta)^{[0]}+(A_\beta)^{[2]})\,db\right]\\
 &+O\!\left(T^2+T[R^{-2}+\underline\chi_R^{-1}]\right).
 \end{split}
 \tag{LT42}
\]
Its actual infinite-endpoint version adds QB's \(O(R/L_R)\) variance
cost. The unknown scalar amplitude is therefore still a
color-zero/two response problem after paying the displayed full
conditional-kernel contribution.

BR's endpoint theorem remains compatible with all these formulas.
The complete physical/mean normalized moment difference is
\(O(\tau/\chi_R)\), and vanishes at the growing-scale endpoints.
We have not claimed that
\(\operatorname{Cov}(M_w^2,A^{[\ge4]})=0\), nor that the individual
high-color covariance of a nonlinear mean source is small. LT9--LT10
instead keep a raw color-linear physical source and pay its complete
conditional-kernel derivative. This avoids assigning SS's
orthogonality to an observable outside its scope.

The remaining problem is now concrete. At fixed positive softness,
control the low even-color shape response, its possible compensation
of LT35's four-star component, and the complete nonlinear odd
conditional drift if the \(O(T^2)\) bound is to be replaced by decay
in \(R\). Even those steps would still leave the compatible
homogeneous infrared construction and the original full conformal
identification.

## Sources and proof scope

- [calibration-variation.md](calibration-variation.md), CV13--CV18,
  CV24--CV31 and CV33--CV35: the new in-unit one-sided slope,
  weighted variation, critical continuity, uniform calibration
  selection and uniform critical susceptibility divergence.
  These are proof inputs to this note, not independently re-audited.
- [sign-score-response.md](sign-score-response.md), SS15--SS35
  and SS38--SS53: actual cluster-color orthogonality, magnetic
  source diagrams, critical bounds and the complete four-star
  coefficient. LT26 and LT27--LT31 pay its formerly conditional
  path budget.
- [bulk-response-quotient.md](bulk-response-quotient.md), BR5--BR10,
  BR28--BR40 and BR43--BR45: full physical/mean endpoint control,
  the exact full odd drift and justified source-dependent parameter
  derivatives. LT13--LT23 supply their integrated kernel
  consequence using the new variation input.
- [quadratic-response-geometry.md](quadratic-response-geometry.md),
  QG39--QG43, and
  [quartic-boundary-capture.md](quartic-boundary-capture.md), QB3--QB5
  and QB14--QB16: the inherited complete quasilocal conversion,
  smooth-source gradient estimate and critical endpoint capture.
- [critical-hardening-flow.md](critical-hardening-flow.md), HF25,
  HF37 and HF49--HF50: the original finite calibration equations
  and the actual quartic thermal resolvent, used with CV's stronger
  selection theorem. LT30--LT31 spell out the additional
  \(\ell^q\)-diagram consequence.

The new Stieltjes identities, integrated kernel bounds, high-color
path closure and critical four-star sign are derived above. No
quadrature-prior GHS assertion, infinite-volume extensive score
random variable, or derivative of a limiting critical curve is
being assumed. Other units remain read-only, and this manuscript
itself does not post to the AI Forum.
