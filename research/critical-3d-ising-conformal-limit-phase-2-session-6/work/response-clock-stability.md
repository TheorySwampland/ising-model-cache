# A lower response-rate profile on the unchanged iid pin clock

Date: 2026-10-28, America/Los_Angeles. Ninth exploration batch,
starting from main cda7b232ea2e2dd6aaf430f2127e4e5f292209d8.
The root guide and complete unit ENTRY.md were read by the research
lead. Other units remain read-only. These are author derivations,
not an independent review or a literature-priority claim.

## 1. Result and the advance beyond fixed-prefix capture

Keep the original critical Ising free state and a fixed nonzero
nonnegative compact smooth profile, normalized by its actual variance.
Write
\[
 X_R=\sum_iw_{R,i}\sigma_i,\qquad
 EX_R^2=1,\qquad
 W_R=\sum_iw_{R,i},\qquad
 \mathfrak B_R=-\kappa_4(X_R).
 \tag{RC1}
\]
Visit sites by the unchanged iid law \(w_{R,i}/W_R\), keeping
repeated visits in the list. Let \(A_n\) be the visited set and
\(\mu_A=\mu(\,\cdot\mid\sigma_A=+)\). Define the actual pure
nonlinear response rate
\[
 \mathcal K_R(A)=
 \sum_iw_{R,i}
 \frac{-\kappa_{3,\mu_A}(X_R,X_R,\sigma_i)}
      {1+\mu_A\sigma_i},
 \qquad k_{R,n}=E_{\rm iid}\mathcal K_R(A_n).
 \tag{RC2}
\]
The source weights and single-pin denominators are not changed.

The new conclusion is a lower bound at every count in a bounded
normalized time window. For every fixed \(T>0\), there are
\(c_{f,T}>0\) and \(R_0(f,T)\) such that
\[
 \boxed{
 k_{R,n}\ge c_{f,T}\mathfrak B_R\,\frac n{W_R},
 \qquad
 1\le n\le\lfloor T W_R\rfloor,\quad R\ge R_0.}
 \tag{RC3}
\]
Thus the expected nonlinear loss at the next iid visit is at least
\(c_{f,T}\mathfrak B_R n/W_R^2\).
For ordinary independent Poisson visits with rates \(w_{R,i}\),
let \(A_t^0\) be the current pin set. A companion bound is
\[
 \boxed{
 E\mathcal K_R(A_t^0)\ge c'_{f,T}\mathfrak B_R\,t,
 \qquad 0\le t\le T,\quad R\ge R'_0.}
 \tag{RC4}
\]
These are lower rate bounds, not merely a lower cumulative mass
at time one. They allow \(\mathfrak B_R\to0\).

Session 3's new FP20/RP33 already proves
\(\mathscr I_R(\lceil W_R\rceil)\ge\mathfrak B_R/128\) and
\(\mathscr I_R^0(1)\ge\mathfrak B_R/32\) eventually.
Those fixed-prefix results, the current-feedback bridge, and the
compensated generator are credited inputs.
The new steps here pay the Poisson upper tail by its own
response mass, obtain a quadratic lower bound from a fixed
number of visits onward, and combine it with multiplicative
persistence and the exact one-pin seed to prove (RC3)--(RC4).

The same argument gives local lower bounds for the exact
formation-curvature stopping law from the preceding note.
It does not prove a positive Binder floor, an upper rate estimate
of the same order, or a universal limiting response profile.

## 2. Finite setup and the adopted physical inputs

First work in a finite free zero-field ferromagnetic pair Ising graph
\(H\), with a nonnegative finite source. Write
\[
 X=\sum_iw_i\sigma_i,\quad
 0<v=EX^2\le1,\quad
 K=-\kappa_4(X)>0,\quad
 W=\sum_iw_i,\quad
 c_i=E(X\sigma_i),\quad M=\max_{w_i>0}c_i.
 \tag{RC5}
\]
The support contains only positive-weight sites.
Every conditional expectation uses the original plus-pin law.
Set
\[
 \begin{split}
 d_i(A)&=\operatorname{Cov}_{\mu_A}(X,\sigma_i),\\
 \zeta_i(A)&=
 \frac{-\kappa_{3,\mu_A}(X,X,\sigma_i)}
      {1+\mu_A\sigma_i},\\
 \mathcal K(A)&=\sum_iw_i\zeta_i(A),\\
 \mathscr I_H(N)&=E_{\rm iid}\sum_{j=0}^{N-1}
                      \zeta_{I_{j+1}}(A_j)
                =\frac1W\sum_{j=0}^{N-1}k_j .
 \end{split}
 \tag{RC6}
\]
GHS gives \(\zeta_i\ge0\). Repeated visits have zero increment.
The exact variance decrement is
\(\zeta_i+[d_i/(1+\mu_A\sigma_i)]^2\).

Use the actual source-weighted sourced-plus-vacuum complete-component
law \(Q\) of FP2/RP2. Let its marked component be \(C\),
its induced free complement be \(D=H\setminus C\), and put
\[
 \begin{split}
 s_C&=\sum_{i\in C}w_i,\qquad p_C=1-s_C/W,\\
 \delta_C&=v-\mu_DX_D^2,\qquad
 \bar\delta=E_Q\delta_C=\frac K{2v},\\
 R_C(A)&=\frac{\mu_D(\sigma_A=+)}{\mu_H(\sigma_A=+)},
 \qquad g_C(A)=1-R_C(A)^2,\qquad A\subset D .
 \end{split}
 \tag{RC7}
\]
All source restrictions remain unrenormalized. The current law is
drawn independently of the full iid list and is not refreshed after
a pin. The complement ratio is used only on avoidance of \(C\).

Let \(g_{C,n}\) be the expectation of \(g_C(A_n)\) for \(n\)
iid visits inside \(D\), with weights \(w_i/(Wp_C)\).
For \(p_C=0\) its contribution below is zero; define
\(g_{C,n}=0\) in that case. The adopted monotonicity RP6 gives
\(0\le g_{C,n}\le1\) and \(g_{C,n}\) nondecreasing in \(n\).
Define the ordinary full-source feedback masses
\[
 \mathcal F_N=E_Q[p_C^N g_{C,N}],\qquad
 \mathcal F_{\rm P}(t)
 =E_Q\left[e^{-t s_C}
       E_{L\sim{\rm Pois}(tWp_C)}g_{C,L}\right].
 \tag{RC8}
\]
These are exactly RP3's original-component feedback, for the
ordinary iid and Poisson inputs. In particular
\[
 \mathcal F_{\rm P}(t)
 =E_{L\sim{\rm Pois}(tW)}\mathcal F_L .
 \tag{RC9}
\]
This identity follows by expanding the Poisson sum, including
repeated visits. It does not assert monotonicity of \(\mathcal F_N\):
an added full-source visit can hit the component.

The adopted finite inputs, with their proofs read at the pinned
snapshot, are:

* FP14--FP17's first-hit payment:
  \(\mathscr I_H(N)\ge v\mathcal F_N\).
* RP1's monotone ratio transport on the fixed retained domain:
  \[
  E_{{\rm Pois}(tWp_C)}g_{C,L}
       \ge1-e^{-J_C(t/2)} ,
  \]
  where \(J_C(s)\) compares the pressure of the same retained source
  on \(H\) and on \(D\).
* RR26 and MC15, written as
  \[
  \begin{split}
  E_Q\left|
     \frac{1-e^{-2J_C(s)}}{s^2}-\delta_C\right|
     &\le\bar\delta[\,q(bs^2)+\xi\,],\\
  E_Q[\delta_C(1-p_C^N)]&\le 2NM\bar\delta/W,\qquad
  \xi=\frac{4vM^2}{K}.
  \end{split}
  \tag{RC10}
  \]
  Here \(b\) is the largest inverse squared Lee--Yang zero,
  \(bs^2<1\), and
  \[
  q(r)=\frac13\left[
       \frac{5r-3r^2}{(1-r)^2}+5r\right],
  \qquad q(r)\le4r\quad(0\le r\le1/8).
  \]
* RP20's all-time positive upper bound
  \[
                  0\le\mathcal F_{\rm P}(t)\le t^2\bar\delta .
  \tag{RC11}
  \]
  This follows from the original field-current identity and the
  physical Lee--Yang variance-loss kernel; it is not a bound for a
  changed current or pin law.

## 3. The response itself pays the Poisson tail

Fix an integer \(N\ge1\), \(0<\gamma<1\), and write
\[
 u=N/W,\qquad t=\gamma u,\qquad
 \lambda=tW=\gamma N,\qquad
 a_\gamma=\log(1/\gamma)-1+\gamma>0.
 \tag{RC12}
\]
Monotonicity inside the retained domain gives
\[
 \mathcal F_N\ge
 E_Q\left[p_C^N E_{L\sim{\rm Pois}(\lambda p_C)}g_{C,L}\right]
 -\mathcal T_N,
 \quad
 \mathcal T_N=
 E_Q\left[p_C^N
 E_{{\rm Pois}(\lambda p_C)}
       (g_{C,L}\mathbf1_{\{L>N\}})\right].
 \tag{RC13}
\]
The usual estimate replaces \(g_{C,L}\) by one and leaves an
absolute exponentially small tail. Instead retain its positive
response weight. Since
\[
 p^Ne^{\lambda(1-p)}
 \le e^{-(N-\lambda)(1-p)}\le1
 \qquad(0\le p\le1),
 \tag{RC14}
\]
expanding the Poisson series and using (RC9) yields
\[
 \begin{split}
 \mathcal T_N
 &\le e^{-\lambda}\sum_{\ell>N}
              \frac{\lambda^\ell}{\ell!}\mathcal F_\ell\\
 &\le e^{N-\lambda}\gamma^N
       \left[e^{-N}\sum_{\ell\ge0}
                   \frac{N^\ell}{\ell!}\mathcal F_\ell\right]\\
 &= e^{-a_\gamma N}\mathcal F_{\rm P}(u)
 \le e^{-a_\gamma N}u^2\bar\delta .
 \end{split}
 \tag{RC15}
\]
For \(p=0\), the left side of (RC14) is zero since \(N\ge1\).
All coefficients in the sums are nonnegative. No independence
between \(p_C\), the feedback, and the component geometry is used.

The essential improvement is the factor \(u^2\bar\delta\).
It makes the discarded tail small relative to the same Binder
response, even if \(K\) is much smaller than the unweighted
Poisson tail. It also works for a fixed number of visits.

For the first term in (RC13), apply RP1, then
\(1-e^{-J}\ge(1-e^{-2J})/2\), and (RC10) at \(s=t/2\).
Multiplication by \(p_C^N\le1\) cannot increase its absolute
approximation error. Consequently
\[
 \boxed{
 \begin{split}
 \mathcal F_N\ge u^2\bar\delta
 \left[
 \frac{\gamma^2}{8}
    \{1-2uM-q(b\gamma^2u^2/4)-\xi\}
            -e^{-a_\gamma N}\right].
 \end{split}}
 \tag{RC16}
\]
The condition is \(b\gamma^2u^2/4<1\). This is a finite
original-law inequality. It improves the tail payment in RP23;
the soft comparison, relative avoidance cost, and nonlinear
first-hit bridge are inherited.

## 4. Uniform quadratic capture from a fixed number of visits

For the critical source family, the already proved original-model
inputs are
\[
 W_R\longrightarrow\infty,\qquad
 M_R\longrightarrow0,\qquad
 M_RW_R\le A_f,\qquad
 \frac{M_R^2}{\mathfrak B_R}\longrightarrow0 .
 \tag{RC17}
\]
The last statement is PE12's consequence of critical magnetization
continuity. It does not supply a positive fourth-deficit amplitude.
Also the physical source product gives
\(b_R\le\sqrt{\mathfrak B_R/12}\le1/\sqrt6\).

Fix \(T>0\), and choose
\[
 \gamma_T=\min\{1/2,1/(2T)\},\qquad
 N_0(T)=
 \max\left\{2,
   \left\lceil\frac{\log(32/\gamma_T^2)}
                        {a_{\gamma_T}}\right\rceil\right\}.
 \tag{RC18}
\]
For \(u=N/W_R\le T\), one has \(\gamma_Tu\le1/2\), so
\[
 q(b_R\gamma_T^2u^2/4)
       \le1/(4\sqrt6)<1/2.
 \]
By (RC17), the brace in (RC16) is at least \(1/2\) for all
these \(N\), once \(R\) is large enough. For \(N\ge N_0(T)\),
the last term is at most \(\gamma_T^2/32\).
FP's first-hit bridge therefore gives
\[
 \boxed{
 \mathscr I_R(N)\ge
   \frac{\gamma_T^2}{64}\,
      \mathfrak B_R\left(\frac N{W_R}\right)^2,\qquad
 N_0(T)\le N\le\lfloor T W_R\rfloor .}
 \tag{RC19}
\]
The threshold \(N_0(T)\) is independent of the critical scale
and Binder amplitude. In particular, no condition of the form
\(N\gg\log W_R\) or absolute tail divided by
\(\mathfrak B_R\) is needed.

To justify the use of the infinite critical state, fix \(R\)
first and exhaust finite free outer boxes, keeping the infinite-state
source coefficients. Then \(v_H\le1\), \(v_H\to1\),
\(K_H\to\mathfrak B_R>0\), and \(M_H\le M_R\).
The bounds above hold in those graphs, with the same eventual
constants. There are only finitely many pin sets at fixed \(R,N\),
so the spin-side nonlinear budgets converge. No infinite-volume
complete-current component or simultaneous current/scale limit
is required. Only after that exhaustion is \(R\to\infty\).

## 5. Multiplicative persistence converts capture into a rate

The compensated generator inequality FP29, for the actual ordinary
birth generator \(\mathcal G_0\), is
\[
 \mathcal G_0\mathcal K(A)
       \ge-(2m_A+4M)\mathcal K(A),
 \qquad m_A=\mu_AX .
 \tag{RC20}
\]
Its proof uses the signed compensated source only in the first
two slots of the zero-field ghost fixed-pair matrix. No
positive-field fourth-cumulant sign is being added here.

Each single pin changes \(m_A\) by at most \(M\), so
\(m_{A_n}\le nM\). Since the iid transition is
\(I+\mathcal G_0/W\), (RC20) gives the inherited persistence
estimate
\[
 k_{n+1}\ge
 \left(1-\frac{(2n+4)M}{W}\right)k_n .
 \tag{RC21}
\]
In the critical family, all factors up to \(\lfloor TW_R\rfloor\)
are at least \(1/2\) eventually. The logarithmic bound
\(\log(1-x)\ge-2x\), together with \(M_RW_R\le A_f\), gives
for \(0\le j\le n\le\lfloor TW_R\rfloor\)
\[
 k_{R,n}\ge \Gamma_{f,T}k_{R,j},
 \qquad \Gamma_{f,T}=\exp[-4A_f(T+1)^2],
 \tag{RC22}
\]
after increasing the scale threshold if necessary.
Indeed the accumulated exponent is at most
\(2M_R(n^2+3n)/W_R\).
The same induction works conditionally on the past:
future expected \(\mathcal K\), with the iid input unchanged,
dominates its present value times the displayed product.
It is not a lower bound on every individual future history.

For \(n\ge N_0(T)\), average (RC22) over \(0\le j<n\)
and use (RC19):
\[
 k_{R,n}\ge
 \Gamma_{f,T}\frac{W_R}{n}\mathscr I_R(n)
 \ge\frac{\Gamma_{f,T}\gamma_T^2}{64}
                     \mathfrak B_R\,\frac n{W_R}.
 \tag{RC23}
\]
Thus the cumulative response cannot be carried only by an
isolated spike that has disappeared at count \(n\).

### 5.1 The exact one-pin seed covers the remaining small counts

At zero field put \(u_i=-\kappa_4(X,X,X,\sigma_i)\).
Under a single pin \(\sigma_i=+\),
\[
 \mu_{\{i\}}X=c_i,\qquad
 \mu_{\{i\}}X^2=v,\qquad
 -\kappa_{3,\mu_{\{i\}}}(X)
                         =u_i-2c_i^3 .
 \tag{RC24}
\]
The last identity follows by expanding the centered third moment;
the even second moment is unchanged by one plus pin.
Because all mixed third deficits are nonnegative and
\(1+\mu_{\{i\}}\sigma_j\le2\),
\[
 \begin{split}
 k_1
 &\ge\frac1{2W}\sum_iw_i(u_i-2c_i^3)\\
 &=\frac{K-2\sum_iw_ic_i^3}{2W}
 \ge\frac{K-2vM^2}{2W}.
 \end{split}
 \tag{RC25}
\]
This is the exact finite one-pin budget already underlying PE1;
its use here is to connect the bounded-count seed to (RC23).
In the critical family (RC17) implies
\(k_{R,1}\ge\mathfrak B_R/(4W_R)\) eventually.
For \(1\le n<N_0(T)\), (RC22) then gives
\[
 k_{R,n}\ge
 \frac{\Gamma_{f,T}}{4N_0(T)}
                   \mathfrak B_R\,\frac n{W_R}.
 \]
Combining the two count ranges proves (RC3), for example with
\[
 c_{f,T}=\Gamma_{f,T}
       \min\{\gamma_T^2/64,\,[4N_0(T)]^{-1}\}.
 \tag{RC26}
\]
No optimization of this constant is claimed.

## 6. Consequences for intervals and continuous response clocks

For integers \(0\le m<n\le\lfloor TW_R\rfloor\), (RC3)
and the exact sum (RC6) imply
\[
 \boxed{
 \mathscr I_R(n)-\mathscr I_R(m)
 \ge\frac{c_{f,T}\mathfrak B_R}{2W_R^2}
       [\,n(n-1)-m(m-1)\,].}
 \tag{RC27}
\]
In particular, every fixed interval of positive normalized length
inside \((0,T)\) carries a positive multiple of
\(\mathfrak B_R\). Rounding its endpoints contributes only a
relative \(O(W_R^{-1})\) error.
For the first two visits the \(n(n-1)\) factor retains the
fact that there is no pure nonlinear response at the very first
visit.

The Poisson clock is independent of the full iid list. Consequently
\[
 r_R(t):=E\mathcal K_R(A_t^0)
       =E_{L\sim{\rm Pois}(tW_R)}k_{R,L},\qquad
 \mathscr I_R^0(t)=\int_0^t r_R(s)\,ds .
 \tag{RC28}
\]
Apply (RC3) with horizon \(3T\), and set
\(L_*=\lfloor3TW_R\rfloor\). For large \(R\),
\(L_*\ge2TW_R\). If \(L\sim{\rm Pois}(\lambda)\) with
 \(\lambda=tW_R\le TW_R\), then
\[
 E[L\mathbf1_{\{L\le L_*\}}]
 =\lambda\,\Pr\{{\rm Pois}(\lambda)\le L_*-1\}
 \ge\lambda/2 .
 \tag{RC29}
\]
The last estimate is Markov's inequality for the complementary
tail at \(L_*\); it holds uniformly even when \(\lambda\) is small.
Using only the nonnegative terms \(1\le L\le L_*\) proves
(RC4), with \(c'_{f,T}=c_{f,3T}/2\). It also gives
\[
 \mathscr I_R^0(t)-\mathscr I_R^0(s)
 \ge\frac{c_{f,3T}}4\mathfrak B_R(t^2-s^2),
 \qquad 0\le s<t\le T .
 \tag{RC30}
\]
This is an ordinary Poisson input throughout, not a family of
terminal-field posterior bridges.

### 6.1 The exact formation stopping law has a local lower density

Retain the exact \(J_R\), \(\kappa_{*,R}\), and independent
Gamma arrival clock \(T_R^{\rm FC}=S_{J_R}\) from
[formation-clock-entropy.md](formation-clock-entropy.md).
Session 4's pointwise FC35 gives, at every count,
\[
 \Pr(J_R=n+1)
 \ge\frac{k_{R,n}}{4\kappa_{*,R}W_R},
 \qquad n\ge0.
 \tag{RC31}
\]
Indeed the actual curvature decrement dominates one quarter
of the total conditional-variance decrement, which dominates
the pure nonlinear decrement. This is a stepwise use of the
already proved domination, not a transfer of an unsigned
total-variation error.

Equations (RC3) and (RC31) give local stopping masses
\[
 \Pr(J_R=n+1)\ge
 \frac{c_{f,T}}{4\kappa_{*,R}}\,
                 \mathfrak B_R\frac n{W_R^2}
 \quad(1\le n\le\lfloor TW_R\rfloor).
 \tag{RC32}
\]
The Gamma-mixture density satisfies the exact identity
\[
 f_{T_R^{\rm FC}}(t)
 =W_R E_{L\sim{\rm Pois}(tW_R)}\Pr(J_R=L+1)
 \ge\frac{r_R(t)}{4\kappa_{*,R}} .
 \tag{RC33}
\]
Since \(\kappa_{*,R}\le1\), (RC4) makes this density at least
\(c_{f,3T}\mathfrak B_R t/8\) for \(0\le t\le T\), eventually.
This strengthens cumulative formation capture to a local
count and time statement. It makes no claim of a relative
pointwise-density comparison with the magnetic clock \(\Theta_R\).

## 7. What remains open and source ledger

The new estimates localize a fixed fraction of the **existing**
Binder mass through every bounded normalized clock interval.
They do not lower-bound that mass independently of \(R\).
The constants depend on the chosen finite horizon; there is no
uniform growing-time assertion. There is also no upper bound
\(k_{R,n}\le C\mathfrak B_R n/W_R\) here, so division by
\(\mathfrak B_R\) does not yet select a finite universal profile.
No adaptive pin law, feedback-conditioned history, or independent
conditional Ising kernel has been substituted for the original
iid experiment.

The finite formulas in Sections 2--3 are useful before any scale
limit. Their new contribution is the response-weighted Poisson
tail (RC15), whose cost is proportional to \(K\) rather than an
absolute probability. The rate proof then uses exact positive
budgets and the inherited multiplicative generator bound.

Adopted inputs at the starting snapshot, with their relevant
proofs read:

* Session 3,
  [relative-pin-transport.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/relative-pin-transport.md),
  blob 0a01230ea1766eef2bfb6fdf1ddae630dc8a819e:
  RP1--RP20's actual retained-domain monotonicity, countwise
  field-record comparison, and finite feedback bounds. RP23's
  original absolute tail is the part strengthened in (RC15).
  Its RP29/RP33 fixed-time \(c\mathfrak B_R\) conclusion is
  credited explicitly above.
* Session 3,
  [pin-forcing-persistence.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-forcing-persistence.md),
  blob 5053c5e261140fbfa38368d1267b9303d30e3f28:
  FP3--FP17's exact residual current identity and first-hit
  payment; FP24--FP30's compensated fixed-pair matrix and
  multiplicative generator estimate. No stronger lower bound
  on its compensated production term is assumed.
* Session 3,
  [mixed-current-budget.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/mixed-current-budget.md),
  blob d24c1c9f0dea1c8f44e537f83c8ed39f482915c4:
  MC3--MC15's exact mixed row/visit coefficients and
  variance-loss-weighted avoidance cost.
* Session 3,
  [relative-complement-response.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/relative-complement-response.md),
  blob 2c6c0e6d039dfe40814d63030136a3627b60c0f9:
  RR9--RR26's actual Lee--Yang product, cumulant-decrement
  series, and relative soft-interaction error. Its nearest-zero
  radius is kept in (RC16).
* Session 3,
  [pin-evolution.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-evolution.md),
  blob e0d0c6fe416cf3ea50f5406c7d81cb69ce9c858a:
  PE4, PE8 and PE12 give the source-row bounds, the physical
  zero product, and \(M_R^2/\mathfrak B_R\to0\). The
  non-regression one-pin budget is already part of PE1.
* Session 4,
  [iid-formation-curvature.md](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/iid-formation-curvature.md),
  blob 7c170e5834362da46543c4f515d76749e4ad20f5:
  FC35--FC36's exact raw curvature domination. The stopping
  construction and the independent Gamma clock are inherited,
  with their count conventions retained in (RC31)--(RC33).

The fixed-power normalization, non-Gaussian magnetic limit, and
full conformal-limit problem remain open.

## Tenth-batch continuation

[Relative pin profile](relative-pin-profile.md) adds an exact
third-cumulant supermartingale along the actual terminal-field
posterior bridge. It proves the finite-model pointwise upper
\(r_H(t)\le e^{vt^2/2}Kt\), then uses this note's persistence
to obtain matching iid upper bounds. Together with RC3--RC4,
ordinary rates are comparable to the existing Binder mass
times normalized time on every fixed window. A sharper
first-order profile is paid for the actual field record;
UP35 retains the ordinary-law/denominator comparison.
The continuation credits session 3's concurrent PM upper
production and relative feedback results.
