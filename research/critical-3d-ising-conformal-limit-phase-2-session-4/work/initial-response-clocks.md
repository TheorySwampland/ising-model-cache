# Initial slopes of formation, covariance-drop, and nonlinear clocks

Date: 2026-10-28 (America/Los_Angeles). Baseline: main@532eb5b8.
The unit ENTRY was reread in full. These are finite original-model
derivations followed by ordered free exhaustion; no independence of
response selection is assumed.

**Continuation, 2026-10-29 (UTC), baseline 0c4af499.**
The concurrent session-6
[ordinary-pin-asymptotics.md](https://github.com/TheorySwampland/ising-model-cache/blob/d114c32127d690f96d907e514caf86b5c4925922/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/ordinary-pin-asymptotics.md),
OA3--OA5, now pays the ordinary Poisson and iid scalar response
profile on every fixed normalized window. Its full proof was read.
The comparison with the actual magnetic profile holds for the
full critical family; on a branch \(B_R\to0\), this yields
\(r_R(t)\sim B_Rt\) and \(\mathscr I_R^0(t)\sim B_Rt^2/2\),
uniformly down to positive times approaching zero.
[Response-weighted profile](response-weighted-profile.md)
separately develops absolute response-weighted comparison retaining
the complete record and its terminal three-mark kernel. It does not
extend this note's complete four-mark identification to fixed horizons.

## 1. Outcome and why the distinction matters

The FC curvature stopping law, the CS total covariance-drop law,
and the pure nonlinear response agree only at their proved scopes.
Their very early behavior is different. For the original critical
smooth source, put \(Q_2=\sum_iw_ic_i^2\), where
\(c_i=\mu(X_R\sigma_i)\). The initial Poisson-time slopes are

\[
 \Pr_{\rm FC}(T\le t)'_{t=0}
       =(3+o(1))Q_2,\qquad
 \Pr_{\rm drop}(T\le t)'_{t=0}=Q_2,
 \qquad
 \mathscr I'(0)=0,\quad
 \mathscr I''(0)=(1+o(1))B_R.
 \tag{IC1}
\]

Here \(B_R=-\kappa_4(X_R)\), while \(\mathscr I(t)\) is the raw
accumulated compensated nonlinear response. The magnetic response
CDF also has initial second derivative \(B_R\). Thus the factor
three belongs to the formation potential and the one-pin regression;
it is not an enhancement of the original nonlinear Binder response.

The complete four-mark nonlinear onset law also recovers the original
normalized fourth-deficit tensor in total variation. The slopes admit
uniform remainders. On every sequence
\(t_R>0\) with \(W_Rt_R\to0\), the formation and total-drop CDFs
have ratio tending to three, whereas pure nonlinear and magnetic
response masses are negligible relative to either linear mass.
This is a vanishing microscopic time window. It does not weaken the
concurrent positive \(cB_R\) response theorem at a fixed normalized
time, or prove that a fixed fraction is captured there.

The concurrent UP upper bound now also pays the relative pure-response
remainder throughout this microscopic window. IC23--IC25 identify its
scalar mass and its complete four-mark projection, jointly with a
selected time of limiting density \(2u\,du\). This projection does not
retain or factor the full selected pin history.

The same initial formation slope is the exact cubic derivative of
the reverse record entropy in session 6's formation-clock bridge.
The calculation explains which initial terms an attempted relative
clock comparison would have to retain.

## 2. Finite conventions

Begin in a finite zero-field free ferromagnetic pair Ising graph.
Keep a nonzero source with nonnegative coefficients; zero weights
are omitted:

\[
 X=\sum_iw_i\sigma_i,\quad v=\mu X^2,\quad W=\sum_iw_i,\quad
 c_i=\mu(X\sigma_i),\quad M=\max_{w_i>0}c_i,\quad
 Q_2=\sum_iw_ic_i^2,\quad
 \mathfrak b=\sum_{i,j}w_iw_jG_{ij}^2,\quad K=-\kappa_4(X).
 \tag{IC2}
\]

The finite variance need not be one. In particular

\[
 \sum_iw_ic_i=v,\qquad
 \frac{v^2}{W}\le Q_2\le Mv .
 \tag{IC3}
\]

Let \(A_t\) be ordinary independent Poisson visits of rates \(w_i\),
pinning their support plus, with repetitions retained in the record.
Use the same \(m_i^A,C_{ij}^A,v_A\) and \(\psi_{ij}(A)\) as CL/FC.
Write \(m_A=\mu_AX\), \(c_i^A=\operatorname{Cov}_{\mu_A}(X,\sigma_i)\),
and

\[
 k_i(A)=-\kappa_{3,\mu_A}(X,X,\sigma_i),\quad
 K_0(A)=\sum_i\frac{w_i k_i(A)}{1+m_i^A},\quad
 a(A)=\sum_iw_i\left(\frac{c_i^A}{1+m_i^A}\right)^2 .
 \tag{IC4}
\]

The one-pin identity gives the total drop rate
\(\ell(A)=K_0(A)+a(A)\).
Define \(\mathscr I(t)=\int_0^tE K_0(A_s)\,ds\).
The normalized total-drop stopping CDF is

\[
 P_{\rm drop}(t)=1-Ev_{A_t}/v
               =\frac1v\int_0^t E\ell(A_s)\,ds .
 \tag{IC5}
\]

The FC initial mass and instantaneous raw curvature-drop rate are

\[
 \kappa_*=\sum_{j,k}w_jw_k\log(1+G_{jk}),\qquad
 \mathcal A(A)=\sum_{i,j,k}w_iw_jw_k
                  [\psi_{jk}(A)-\psi_{jk}(A+i)].
 \tag{IC6}
\]

Thus
\(P_{\rm FC}(t)=\kappa_*^{-1}\int_0^tE\mathcal A(A_s)\,ds\).
These are the genuine Gamma-arrival clocks already constructed in
FC and CS, with the original source coefficients.

## 3. An exact one-pin formation calculation

At the empty record, pinning \(i\) gives
\(m_j^{\{i\}}=G_{ij}\) and
\(C_{jk}^{\{i\}}=G_{jk}-G_{ij}G_{ik}\), including repeated marks.
Put \(a=G_{ij}\), \(b=G_{ik}\), \(c=G_{jk}\). Direct substitution
into the formation potential gives

\[
 \psi_{jk}(\varnothing)-\psi_{jk}(\{i\})
 =\log\frac{(1+a)(1+b)(1+c)}{1+a+b+c}.
 \tag{IC7}
\]

Write \(s_1=a+b+c\), \(s_2=ab+ac+bc\), \(s_3=abc\).
For \(0\le a,b,c\le1\), the logarithm in IC7 obeys

\[
 \frac{s_2}{8}\le
 \log\frac{1+s_1+s_2+s_3}{1+s_1}
 \le\frac43s_2,\qquad
 \left|\log\frac{1+s_1+s_2+s_3}{1+s_1}-s_2\right|
 \le s_3+2s_1s_2 .
 \tag{IC8}
\]

For the lower bound use
\(\log N-\log D\ge(N-D)/N\), \(N\le8\).
For the upper bound use \(\log(1+x)\le x\) and \(s_3\le s_2/3\).
For the error use
\(\left|\log(1+x)-x\right|\le x^2/2\),
\(x=(s_2+s_3)/(1+s_1)\), and \(s_2\le s_1\).
This is a bounded finite algebraic estimate, not an expansion
assuming that each correlation is small.

Each of the three weighted \(ab,ac,bc\) sums equals \(Q_2\).
A repeated-edge term satisfies

\[
 \sum_{i,j,k}w_iw_jw_kG_{ij}^2G_{ik}
 =\sum_iw_ic_i\sum_jw_jG_{ij}^2\le M\mathfrak b .
\]

The correlation matrix is positive semidefinite. For
\(L_{ij}=\sqrt{w_i}G_{ij}\sqrt{w_j}\), therefore,

\[
 \sum_{i,j,k}w_iw_jw_kG_{ij}G_{jk}G_{ki}
 =\operatorname{tr}L^3
 \le(\operatorname{tr}L^2)^{3/2}=\mathfrak b^{3/2}.
\]

There are six repeated-edge terms and three triangle terms in
\(s_1s_2\). With \(\mathcal A_*=\mathcal A(\varnothing)\), IC8 proves

\[
 \boxed{
 \frac38Q_2\le\mathcal A_*\le4Q_2,\qquad
 |\mathcal A_*-3Q_2|
       \le12M\mathfrak b+7\mathfrak b^{3/2}.}
 \tag{IC9}
\]

All diagonal and repeated indices are included.

## 4. The true nonlinear onset retains the fourth deficit

Put \(d_{ij}=-\kappa_4(X,X,\sigma_i,\sigma_j)\).
The binary one-pin conditional law gives

\[
 -\kappa_{3,\mu_{\{i\}}}(X,X,\sigma_j)
       =d_{ij}-2c_i^2G_{ij}.
 \tag{IC10}
\]

Indeed \(\mu_{\{i\}}X=c_i\),
\(\mu_{\{i\}}X^2=v\),
\(\mu_{\{i\}}(X\sigma_j)=c_j\), and
\(\mu_{\{i\}}(X^2\sigma_j)=\mu(X^2\sigma_i\sigma_j)\);
substitution in the third-cumulant formula gives IC10.
GHS makes its right side nonnegative. At \(i=j\) it vanishes.

At the empty record \(K_0=0\). Applying the ordinary birth
generator once consequently gives the exact initial derivative

\[
 \boxed{
 \mathscr I''(0)=
 \sum_{i,j}w_iw_j
       \frac{d_{ij}-2c_i^2G_{ij}}{1+G_{ij}} .}
 \tag{IC11}
\]

The zero-field Lebowitz pairing bound gives
\(0\le d_{ij}\le2c_ic_j\). Hence

\[
 \begin{aligned}
 0\le K-\mathscr I''(0)
 &=\sum_{i,j}w_iw_j
       \frac{G_{ij}d_{ij}+2c_i^2G_{ij}}{1+G_{ij}}\\
 &\le 2M^2v+2\sum_iw_ic_i^3
 \le4M^2v .
 \end{aligned}
 \tag{IC12}
\]

This improves the statement of a merely positive initial forcing
to an asymptotically exact coefficient in the critical family.
This identity alone does not control a uniform higher Taylor
remainder. The concurrent upper estimate pays the relative
microscopic remainder in IC23--IC25 when \(W_Rt_R\to0\).
The magnetic CDF \(P_{\rm mag}(t)=1-F''(t)/v\),
\(F(t)=\log\mu e^{tX}\), satisfies
\(P_{\rm mag}'(0)=0\) and \(P_{\rm mag}''(0)=K/v\).

### The complete four-mark onset law

The same calculation can retain both observed sites. Let
\(d_{xyij}=-\kappa_4(\sigma_x,\sigma_y,\sigma_i,\sigma_j)\).
Under the single plus pin at \(i\),

\[
 -\kappa_{3,\mu_{\{i\}}}(\sigma_x,\sigma_y,\sigma_j)
   =d_{xyij}-2G_{xi}G_{yi}G_{ji}.
 \tag{IC12a}
\]

All four positions, including coincidences, are retained. The
normalized marks of the pure nonlinear response at its second
ordinary iid visit have raw density
\[
 \mathcal K(i,j,x,y)
 =w_iw_jw_xw_y\,
       \frac{d_{xyij}-2G_{xi}G_{yi}G_{ji}}{1+G_{ij}} .
\]
The omitted common count factor is \(W^{-2}\); its presence does
not change the normalized mark law. GHS makes this density
nonnegative, and the zero-field four-point deficit gives the
pointwise domination
\[
 0\le\mathcal K(i,j,x,y)
       \le w_iw_jw_xw_y d_{xyij}.
\]
The masses are respectively \(\mathscr I''(0)\) and \(K\).
Therefore, whenever \(\mathscr I''(0)>0\),

\[
 \boxed{
 d_{\rm TV}\!\left(
   \frac{\mathcal K}{\mathscr I''(0)},
   \frac{w_iw_jw_xw_y d_{xyij}}K
             \right)
 \le1-\frac{\mathscr I''(0)}K
 \le\frac{4M^2v}{K}.}
 \tag{IC12b}
\]

In the critical family this tends to zero. Thus the complete
four-mark nonlinear onset law recovers the original normalized
fourth-deficit tensor, with its exact first-pin denominator paid.
Its observed-pair marginal recovers \(\rho_4\) from EM43.
This concerns response at the second visit, or its initial
time derivative. IC23--IC25 below pay the replacement of all response
by one-prior-arrival histories in the microscopic range \(W_Rt_R\to0\).
Such a replacement outside that range, including growing windows,
still requires a separate relative estimate.

## 5. Uniform bounds on the microscopic time window

The CL10 ghost bound, contracted with the positive source, gives

\[
 0\le K_0(A)\le2m_Av_A,\qquad
 a(A)\le Mv_A,\qquad
 \frac d{dt}Em_{A_t}\le Ev_{A_t}\le v .
 \tag{IC13}
\]

Therefore \(Em_{A_t}\le vt\) and
\(\mathscr I(t)\le v^2t^2\) for every \(t\ge0\).
No sign for a positive-field fourth cumulant is used.

We also need a bound on the formation rate away from the empty
record. For \(C=C_{jk}^A\), \(C'=C_{jk}^{A+i}\), set
\(d=(1+m_j^A)(1+m_k^A)\) and \(d'\) analogously.
Splitting covariance decrease from denominator increase gives

\[
 0\le\Delta_i\psi_{jk}
 \le(C-C')+C\left(\Delta_i m_j+\Delta_i m_k+
                              \Delta_i m_j\Delta_i m_k\right).
 \tag{IC14}
\]

For the denominator part, integrate
\(C'/[s(s+C')]\le C'\) from \(d\) to \(d'\), retaining
\(d'-d=(1+m_k)\Delta m_j+(1+m_j)\Delta m_k+
\Delta m_j\Delta m_k\). Dividing by the initial \(d\ge1\)
more precisely gives
\((d'-d)/d\le\Delta m_j+\Delta m_k+
\Delta m_j\Delta m_k\); integration of
\(C'/[s(s+C')]\le C'/s^2\) then proves IC14.

Summing the two linear mean terms costs at most \(2Mv_A\).
The quadratic term costs at most \(a(A)\), since
\(C_{jk}^A\le1\) and
\(\sum_jw_j\Delta_i m_j=c_i^A/(1+m_i^A)\).
The covariance term sums to \(K_0+a\). Thus

\[
 0\le\mathcal A(A)\le K_0(A)+2a(A)+2Mv_A
                     \le2v m_A+4Mv .
 \tag{IC15}
\]

The probability of a nonempty record by time \(t\) is at most
\(Wt\). Separate the empty record in the expected rates, and use
IC13--IC15. Integration gives the explicit finite estimates

\[
 \boxed{
 \left|vP_{\rm drop}(t)-Q_2t\right|
       \le(MvW+v^2)t^2,\qquad
 \left|\kappa_*P_{\rm FC}(t)-\mathcal A_*t\right|
       \le(4MvW+v^2)t^2.}
 \tag{IC16}
\]

For example
\(\left|E\ell(A_t)-Q_2\right|
\le2MvWt+2v^2t\).
The formation version follows in the same way with \(4Mv\)
in place of \(Mv\). These remainder bounds hold for every
\(t\ge0\); their useful relative scope is stated next.

## 6. Original critical specialization and the entropy bridge

Keep the prescribed smooth compact source normalized by its
infinite critical free variance. At each fixed \(R\), first exhaust
finite free outer graphs with the weights unchanged. The finite
\(v_H\) tends to one; all derivatives and rates above involve
finitely many spin moments or pin masks and pass to that limit.
The adopted original-model estimates are

\[
 MW\le A_f,\quad Q_2\ge W^{-1},\quad
 \mathfrak b\le C_f\chi_R^{-1/2},\quad
 W\le C_f(R^3/\chi_R)^{1/2},\quad
 \chi_R\ge cR^{4/3},\quad M^2/B_R\longrightarrow0 .
 \tag{IC17}
\]

The last estimate is the already paid magnetic/variance bound,
also used in the concurrent MC/RP source-avoidance theorem.
Since
\(W\mathfrak b^{3/2}\le C_fR^{3/2}\chi_R^{-5/4}
\le C_fR^{-1/6}\), IC9 and IC12 imply

\[
 \mathcal A_*=(3+o(1))Q_2,\qquad
 \kappa_*\to1,\qquad
 \mathscr I''(0)/B_R\longrightarrow1 .
 \tag{IC18}
\]

Together with IC16 this proves, for every \(t_R>0\) with
\(W_Rt_R\to0\),

\[
 \boxed{
 P_{\rm drop}(t_R)\sim Q_2t_R,\qquad
 P_{\rm FC}(t_R)\sim3Q_2t_R,\qquad
 \frac{P_{\rm FC}(t_R)}{P_{\rm drop}(t_R)}\longrightarrow3 .}
 \tag{IC19}
\]

Moreover
\[
 \frac{\mathscr I(t_R)}{P_{\rm drop}(t_R)}\longrightarrow0,
 \qquad
 \frac{P_{\rm mag}(t_R)}{P_{\rm drop}(t_R)}\longrightarrow0 .
 \tag{IC20}
\]
For the first use \(\mathscr I(t)\le t^2\) and \(Q_2\ge1/W\).
For the second the positive-source Lee--Yang bound gives
\(P_{\rm mag}(t)\le B_Rt^2/2\le t^2\).
The same conclusions hold with \(P_{\rm FC}\) in the denominator.
These are ratios of small raw response masses, not a claim that
the entire normalized stopping laws remain far apart.

Finally let \(Q^{[t]}\) be the ordinary Poisson record law and
\(P^{[t]}\) its actual terminal magnetic-record law. The exact
count convention and density in session 6's [formation-clock
entropy][FE], FCB10--FCB19, give
\[
 D_t=D(Q^{[t]}\Vert P^{[t]})
       =F(t)-\Psi(t),\qquad
 \Psi''(t)=\kappa_*\Pr_{\rm FC}(T>t).
\]
Consequently
\[
 \boxed{
 D_t''|_{t=0}=v-\kappa_*,
 \qquad D_t'''|_{t=0}=\mathcal A_* .}
 \tag{IC21}
\]
At each fixed finite graph,
\(D_t=(v-\kappa_*)t^2/2+\mathcal A_*t^3/6+O(t^4)\).
The remainder is not asserted uniform in \(R\).
FCB's exact entropy identity and its finite-prefix Binder bounds
are credited; IC7--IC20 identify the initial coefficients and
their critical microscopic comparison.

### Continuation: one-sided lower domination on fixed windows

Session 6's [response-clock-stability][RC] was read in full at
89a25c04e947ccdd0e4eee49ca8d233b15c1842e, blob
6bebd3fef356d4d163f4f3743c3455f95e52cc7b. Its RC3--RC4 prove
Binder-proportional lower rates on the unchanged iid and independent
Poisson inputs throughout every fixed normalized window. Its RC33
transfers that lower rate to the exact FC Gamma-arrival density.
These finite-time results and their source dependencies are adopted;
the initial-clock calculations above do not replace their proof.

In RC's notation, \(k_{R,1}\) is the expected pure nonlinear rate
after one iid pin. IC11 gives the exact seed
\(W_Rk_{R,1}=\mathscr I_R''(0)\), and IC12/IC18 yield
\(W_Rk_{R,1}=(1+o(1))B_R\). This sharpens the coarse one-pin lower
bound in RC25, while the extension to later counts still uses RC's
response-weighted Poisson tail and multiplicative persistence.

Keep the variance-one convention and write
\(F_R(t)=\log\mu e^{tX_R}\),
\(r_R(t)=E K_0(A_t)=\mathscr I_R'(t)\), and
\(f_{{\rm FC},R}\) for the genuine FC Gamma-arrival density.
The already-read FE/FCB24 and positive-source GHS give
\(0\le-F_R'''(t)\le B_Rt\); the magnetic response CDF is
\(P_{{\rm mag},R}(t)=1-F_R''(t)\).
Combining this upper bound with RC4 and RC33 proves that, for each
fixed \(T>0\), some \(c_{f,T}>0\) satisfies, eventually in \(R\),

\[
 \boxed{
 \begin{aligned}
 r_R(t)&\ge c_{f,T}\bigl[-F_R'''(t)\bigr],\\
 f_{{\rm FC},R}(t)
   &\ge\frac{c_{f,T}}{4\kappa_{*,R}}
                         \bigl[-F_R'''(t)\bigr],
 \qquad 0\le t\le T .
 \end{aligned}}
 \tag{IC22}
\]

Equivalently, these are one-sided lower dominations of the magnetic
response measure on Borel subsets of \([0,T]\). These lower bounds alone give no
two-sided rate equivalence, growing-window uniformity, or positive
Binder floor. The extension of the complete marked onset law below
uses the new upper estimate as well. The distinct linear FC and
covariance-drop contributions in IC19--IC20 remain.

**Concurrent adoption, 2026-10-29 (UTC).** Session 6's
[relative-pin-profile][UP] was read in full at
83b55f921701dceb94bec7b2797b804cd2b8f675, blob
75a327cbda4c6e8bb0407df9a2817df176158f40. Its UP13--UP20 prove an
exact third-cumulant supermartingale for the actual terminal-field
record and the finite-graph, all-time upper
\(r_H(t)\le e^{F(t)}[-F'''(t)]\), with no additive error.
Consequently, at variance one, the pure nonlinear comparison IC22
now has the matching upper
\(c_{f,T}[-F_R'''(t)]\le r_R(t)
\le e^{T^2/2}[-F_R'''(t)]\) on each fixed \([0,T]\), eventually
in \(R\). UP24--UP26 also pay the matching iid upper
\(k_{R,n}\le C_{f,T}B_Rn/W_R\) through the unchanged persistence
bound. These are two-sided orders for the ordinary pure nonlinear
response. The FC density comparison remains one-sided: its initial
regression density in IC1 precludes a matching magnetic-density
upper near zero. UP34's first-order profile on a vanishing-Binder
branch concerns the fully contracted third cumulant under the
actual terminal-field record. UP35 retains the weighted law and
single-pin-denominator costs needed to identify an ordinary
fixed-window first-order profile. No growing-window comparison,
Binder floor, or change to the microscopic factor-three result
IC19 is inferred.

### The paid scalar and complete marked microscopic remainder

Work at variance one, write \(B=K>0\), and retain the ordinary
Poisson record with total rate \(W\). Its count at time \(t\) is
Poisson with mean \(Wt\), and
\(r(t)=E K_0(A_t)=\mathscr I'(t)\). Put
\(k_n=E_{\rm iid}K_0(A_n)\). Zero-field symmetry gives
\(k_0=0\). Conditional on exactly one prior arrival, the expected
rate is \(k_1=\mathscr I''(0)/W\). All other rate contributions
are nonnegative. The exact one-pin term and UP20 therefore imply

\[
 \boxed{
 \begin{gathered}
 e^{-Wt}t\,\mathscr I''(0)
       \le r(t)\le e^{t^2/2}Bt,\qquad t>0,\\
 \sup_{0<t\le T}
 \left|\frac{r(t)}{Bt}-1\right|
 \le WT+\frac{4M^2}{B}+e^{T^2/2}-1 .
 \end{gathered}}
 \tag{IC23}
\]

For the second line use IC12, namely
\(0\le B-\mathscr I''(0)\le4M^2\), and
\(1-e^{-Wt}\le Wt\). Consequently, for every critical sequence
\(t_R>0\) with \(W_Rt_R\to0\), the first ratio in IC23 tends to
one uniformly on \(0<t\le t_R\). Integration gives
\(\mathscr I_R(t_R)\sim B_Rt_R^2/2\).
UP31 gives
\(P_{{\rm mag},R}(t_R)
  =(B_Rt_R^2/2)[1+O(b_Rt_R^2)]\), where
\(b_R\le\sqrt{B_R/12}\le1/\sqrt6\).
Thus
\(\mathscr I_R(t_R)\sim B_Rt_R^2/2
                     \sim P_{{\rm mag},R}(t_R)\).
This uses a positive-measure squeeze, not an unproved uniform Taylor
remainder for the ordinary pin law.

To retain the marks, define the positive raw response measure on
times \(0<s\le T\), prior ordinary Poisson histories \(H_{s-}\),
the arriving site \(j\), and observed sites \(x,y\), by the density

\[
 ds\,Q^0(dH_{s-})\,
 \frac{w_jw_xw_y
       [-\kappa_{3,\mu_{A(H_{s-})}}(\sigma_x,\sigma_y,\sigma_j)]}
      {1+\mu_{A(H_{s-})}\sigma_j}.
\]

Its total mass is \(\mathscr I(T)\). This is equivalently the
compensator form of the expected response at actual ordinary Poisson
arrivals. The count \(N_{s-}\) records arrivals, including repetitions,
before the selected response event. GHS makes every marked density
nonnegative; the part with \(N_{s-}=0\) is zero.

When \(N_{s-}=1\), retain its unique prior site \(i\). The density
of that prior arrival at any time in \((0,s)\) is
\(e^{-Ws}w_i\) times Lebesgue measure. Integrating that time yields
the exact factor \(s e^{-Ws}\), multiplying IC12b's kernel
\(\mathcal K(i,j,x,y)\). Put
\[
 a(T)=\int_0^T s e^{-Ws}\,ds,\qquad
 I_1(T)=a(T)\mathscr I''(0).
\]
Then

\[
 \boxed{
 \begin{gathered}
 \mathcal M_T(ds,i,j,x,y;\ N_{s-}=1)
       =s e^{-Ws}\,ds\,\mathcal K(i,j,x,y),\\
 \varepsilon_T:=
     1-\frac{I_1(T)}{\mathscr I(T)}
     \le\min\!\left\{1,\,
            WT+\frac{T^2}{2}+\frac{4M^2}{B}\right\}.
 \end{gathered}}
 \tag{IC24}
\]

Here normalization is used when \(\mathscr I''(0)>0\), as holds
eventually in the critical family. Indeed
\[
 I_1(T)\ge (B-4M^2)_+e^{-WT}T^2/2,\qquad
 \mathscr I(T)\le B(e^{T^2/2}-1)
                    \le BT^2e^{T^2/2}/2 .
\]
Their ratio proves IC24. The omitted response from two or more
prior arrivals is a nonnegative measure, so this is a relative
mass bound for all those histories, not an absolute Poisson-tail
estimate divided by \(B\).

For a precise complete-mark statement, normalize \(\mathcal M_T\)
by \(\mathscr I(T)\), record \(U=s/T\), and project the marks to
\((i,j,x,y)\) if \(N_{s-}=1\). For every other history replace the
entire mark tuple by a cemetery symbol \(\dagger\), while retaining
\(U\). Denote this probability law by \(\widehat\nu_T\).
Define the original fourth-deficit probability on ordered marks,
including coincidences, by
\[
 \nu_4(i,j,x,y)
       =\frac{w_iw_jw_xw_y d_{xyij}}{B}.
\]
The target law below assigns no mass to \(\dagger\).

Conditional on \(N_{s-}=1\) under the response measure, time and
marks factor exactly. Their laws are respectively
\[
 \gamma_{WT}(du)=
   \frac{u e^{-WTu}}
        {\int_0^1 v e^{-WTv}\,dv}\,du,\qquad
 \nu_{\rm on}(i,j,x,y)
      =\frac{\mathcal K(i,j,x,y)}{\mathscr I''(0)}.
\]
IC12b gives \(d_{\rm TV}(\nu_{\rm on},\nu_4)\le4M^2/B\).
Also \(d_{\rm TV}(\gamma_a,2u\,du)\le a\): the former is the
latter tilted by \(e^{-au}\), and the overlap of these two
probabilities is at least \(\int_0^1 2u e^{-au}\,du\ge1-a\).
The mixture decomposition with bad mass \(\varepsilon_T\) proves

\[
 \boxed{
 d_{\rm TV}\!\left(
   \widehat\nu_T,\ (2u\,du)\otimes\nu_4
             \right)
 \le\min\!\left\{1,\,
       2WT+\frac{T^2}{2}+\frac{8M^2}{B}\right\}.
 }
 \tag{IC25}
\]

In particular, for \(W_Rt_R\to0\), this total-variation distance
tends to zero. The normalized complete four-mark projection
recovers the original fourth-deficit tensor, jointly with a
selected time of density \(2u\,du\) independent of those projected
marks in the comparison law. The tensor itself may vary with
\(R\); no unique spatial limiting tensor is asserted.
This does not retain or factor the full response-selected history.
The proof of this four-mark statement does not extend to
\(W_Rt_R\not\to0\), to a fixed nonzero normalized horizon, or to a
growing horizon. The later OA adoption above settles the ordinary
scalar fixed-window profile. The Binder floor remains open.

## 7. Sources and retained limits

- [FC](iid-formation-curvature.md), FC4--FC14 and FC35--FC36:
  the genuine formation law, its full iid input and exact lower
  domination of the covariance-drop law.
- [CS](current-survival-clock.md): the unchanged original-current
  realization of total drops, with its independent Poisson clock.
- [CL](response-covariance-level.md), CL10:
  the uncontracted ghost bound used in IC13. The zero-field
  Lebowitz pairing inequality is used in IC12 at its already
  adopted finite-graph scope.
- [FE][FE], read in full at
  150eea200aa9a1db5d78485121f9ad0b0a77b930, blob
  5fec4e1484e643f1f47e35a09847d8395974b6f1:
  its exact count-path entropy and integrated magnetic-clock
  bridge are inherited, including their count/set distinction.
- Session 3 [MC][MC] and [RP][RP], read in full at
  e04d90de706a4a82e89c797d242ee8eb73fbcca2:
  the original critical source bounds and the now-paid positive
  Binder-proportional response at fixed normalized time.
  IC18 concerns an initial derivative; it is not a replacement
  proof of their finite-time lower bound.

The remaining scale-uniform Binder amplitude and full fixed-model
conformal-limit proposition are unchanged. In particular a
whole-time total-variation error cannot be divided by the
vanishing microscopic masses in IC19 without a separate relative
estimate. The new marked-current relative comparison is for pure
nonlinear response and its specified early window; it does not
make the FC linear contribution disappear.

[FE]: https://github.com/TheorySwampland/ising-model-cache/blob/150eea200aa9a1db5d78485121f9ad0b0a77b930/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/formation-clock-entropy.md
[MC]: https://github.com/TheorySwampland/ising-model-cache/blob/e04d90de706a4a82e89c797d242ee8eb73fbcca2/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/mixed-current-budget.md
[RP]: https://github.com/TheorySwampland/ising-model-cache/blob/e04d90de706a4a82e89c797d242ee8eb73fbcca2/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/relative-pin-transport.md
[RC]: https://github.com/TheorySwampland/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/response-clock-stability.md
[UP]: https://github.com/TheorySwampland/ising-model-cache/blob/83b55f921701dceb94bec7b2797b804cd2b8f675/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/relative-pin-profile.md
