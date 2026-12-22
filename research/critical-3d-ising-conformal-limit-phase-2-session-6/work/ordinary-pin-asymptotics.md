# Ordinary pin response follows the physical magnetic response

Date: 2026-10-29 UTC. Eleventh exploration batch, starting from
main `1561a78047895d1c7b1fb505cf9f956014ef1dc8`.
The research lead reread the root guide and the complete unit
ENTRY.md. Other units are read-only. This is an author derivation,
not an independent review or a literature-priority claim.

## 1. Result: the ordinary-record comparison is now paid

Keep the original critical free Ising state, a fixed nonzero
nonnegative compact smooth source profile, and its actual
variance-one normalization. Write
\[
 X_R=\sum_iw_{R,i}\sigma_i,\quad
 \mathfrak B_R=-\kappa_4(X_R),\quad
 W_R=\sum_iw_{R,i},\quad
 M_R=\max_i\mu(X_R\sigma_i),\quad
 F_R(t)=\log\mu e^{tX_R}.
 \tag{OA1}
\]
The ordinary iid marks still have law \(w_{R,i}/W_R\); the
ordinary independent Poisson clocks still have rates \(w_{R,i}\).
Use the unchanged nonlinear rate, single-pin denominators, and
cumulative budgets from [UP2][UP]:
\[
 \begin{gathered}
 \mathcal K_R(A)=\sum_iw_{R,i}
       \frac{-\kappa_{3,\mu_A}(X_R,X_R,\sigma_i)}
            {1+\mu_A\sigma_i},\\
 r_R(t)=E_{Q_t^0}\mathcal K_R(A),\qquad
 k_{R,n}=E_{\rm iid}\mathcal K_R(A_n),\\
 \mathscr I_R^0(t)=\int_0^t r_R(s)\,ds,\qquad
 \mathscr I_R(N)=\frac1{W_R}\sum_{n<N}k_{R,n}.
 \end{gathered}
 \tag{OA2}
\]

The first new conclusion is an exact finite-graph comparison,
which passes to this source normalization:
\[
 \boxed{
 0\le\mathscr I_R^0(t)\le1-F_R''(t)
       \le\frac{\mathfrak B_Rt^2}{2}
 \quad(t\ge0).
 }
 \tag{OA3}
\]
This has no \(M_Rt<1\) restriction. More strongly, for every
fixed \(T<\infty\), the full critical family satisfies
\[
 \boxed{
 \begin{aligned}
 \sup_{0<t\le T}
 \frac{|\,\mathscr I_R^0(t)-[1-F_R''(t)]\,|}
      {\mathfrak B_Rt^2}&\longrightarrow0,\\
 \sup_{0<t\le T}
 \frac{|\,r_R(t)+F_R'''(t)\,|}
      {\mathfrak B_Rt}&\longrightarrow0,\\
 \sup_{1\le n\le\lfloor TW_R\rfloor}
 \frac{|\,k_{R,n}+F_R'''(n/W_R)\,|}
      {\mathfrak B_Rn/W_R}&\longrightarrow0.
 \end{aligned}}
 \tag{OA4}
\]
In particular, on any branch \(\mathfrak B_R\to0\),
\[
 \boxed{
 \begin{gathered}
 r_R(t)=(1+o(1))\mathfrak B_Rt,\qquad
 \mathscr I_R^0(t)=(1+o(1))\mathfrak B_Rt^2/2,\\
 k_{R,n}=(1+o(1))\mathfrak B_Rn/W_R,\qquad
 \mathscr I_R(N)=(1+o(1))
           \frac{\mathfrak B_RN(N-1)}{2W_R^2}.
 \end{gathered}}
 \tag{OA5}
\]
The first line is uniform for \(0<t\le T\); the rate in the
second line is uniform for \(1\le n\le\lfloor TW_R\rfloor\).
The last comparison is uniform for
\(2\le N\le\lfloor TW_R\rfloor+1\). The zero nonlinear budget
of the first visit is preserved.

[UP35][UP] left two weighted errors between an actual field
record and the ordinary record unpaid. The argument below pays
them through an exact ordinary variance balance and a mixed
third-cumulant bridge, rather than through an absolute distance
between the record laws. Section 9 then returns to UP35 and
shows that its two individual weighted errors vanish at the
required relative scale.

The original Binder floor is not proved. If
\(\mathfrak B_R\to0\), every fixed-window mass in OA5 still
vanishes before division by \(\mathfrak B_R\). No natural
growing-time capture theorem, pure power normalization, or
conformal scaling limit is asserted.

## 2. Finite graph and state functions

Fix a finite free zero-field ferromagnetic pair Ising graph
with a nonnegative finite source, retaining its original weights
under all conditioning:
\[
 X=\sum_iw_i\sigma_i,\quad
 v=\mu X^2>0,\quad K=-\kappa_4(X)>0,\quad
 W=\sum_iw_i,\quad
 c_i=\mu(X\sigma_i),\quad
 M=\max_i c_i,\quad
 \alpha=\sum_iw_ic_i^2\le Mv.
 \tag{OA6}
\]
Write \(F(t)=\log\mu e^{tX}\). For a positive pin set \(A\)
and a residual nonnegative field \(\theta w\), put
\(\mu_{A,\theta}\propto\mathbf1_{\{\sigma_A=+\}}
e^{\theta X}\mu\). All quantities in the following display
refer to that actual conditional spin law:
\[
 \begin{gathered}
 m=\mu_{A,\theta}X,\qquad
 V=\operatorname{Var}_{A,\theta}X,\qquad
 m_i=\mu_{A,\theta}\sigma_i,\qquad a_i=1+m_i,\\
 C_{ij}=\operatorname{Cov}_{A,\theta}(\sigma_i,\sigma_j),
 \qquad d_i=\operatorname{Cov}_{A,\theta}(X,\sigma_i),\\
 k_i=-\kappa_{3,A,\theta}(X,X,\sigma_i),\qquad
 H_{ij}=-\kappa_{3,A,\theta}(X,\sigma_i,\sigma_j),\\
 \mathfrak k=-\kappa_{3,A,\theta}(X)=\sum_iw_i k_i,\qquad
 \mathcal K=\sum_iw_i k_i/a_i,\\
 a_0=\sum_iw_i(d_i/a_i)^2,\qquad
 \mathfrak f=\mathfrak k-\mathcal K
       =\sum_iw_i m_i k_i/a_i\ge0,\qquad
 \mathfrak z=\sum_iw_i m_i k_i\ge\mathfrak f.
 \end{gathered}
 \tag{OA7}
\]
FKG, GHS, and the hard-pin limit give
\[
 C_{ij},d_i,k_i,H_{ij}\ge0,\quad
 C_{ij}\le G_{ij},\quad d_i\le c_i\le M,\quad
 1\le a_i\le2,\quad V\le v.
 \tag{OA8}
\]
Here \(G_{ij}=\mu(\sigma_i\sigma_j)\) is always the original
zero-field correlation. An already pinned slot has zero
covariance and zero mixed cumulants, so all formulas keep
repeated visits.

Let \(\mathcal G_0\) be the ordinary Poisson birth generator,
\(\mathcal G_0h(A)=\sum_iw_i[h(A+i)-h(A)]\).
The exact variance jump from FP6 is
\[
 V(A,\theta)-V(A+i,\theta)
       =k_i/a_i+(d_i/a_i)^2.
 \tag{OA9}
\]
In particular \(\mathcal G_0V=-\mathcal K-a_0\), whereas
\(\partial_\theta V=-\mathfrak k\).

## 3. An exact positive ordinary variance balance

Fix a horizon \(t\). Run the ordinary input up to time \(s\),
and evaluate the spin state with residual field
\(\theta=t-s\). This is an interpolation of state functions
under the ordinary input, not an assertion that this law is
the actual field posterior.
Its state generator is
\(\mathcal L_0=-\partial_\theta+\mathcal G_0\).
OA9 gives the exact identity
\[
 \mathcal L_0V=\mathfrak f-a_0.
 \tag{OA10}
\]
Integrating in \(s\) yields
\[
 E_{Q_t^0}V(A,0)
 =F''(t)+\int_0^tE_{Q_s^0}
       [\mathfrak f(A,t-s)-a_0(A,t-s)]\,ds.
\]
On the ordinary hard-pin path alone, the variance telescope is
\[
 \mathscr I_H^0(t)+\int_0^tE_{Q_s^0}a_0(A,0)\,ds
       =v-E_{Q_t^0}V(A,0).
\]
Combining these two exact identities proves
\[
 \boxed{
 \begin{aligned}
 \mathscr I_H^0(t)
 &=v-F''(t)-D(t)-E(t),\\
 D(t)&=\int_0^tE_{Q_s^0}\mathfrak f(A,t-s)\,ds\ge0,\\
 E(t)&=\int_0^tE_{Q_s^0}
       [a_0(A,0)-a_0(A,t-s)]\,ds\ge0.
 \end{aligned}}
 \tag{OA11}
\]
For the second nonnegativity, use
\(\partial_\theta d_i=-k_i\) and
\(\partial_\theta m_i=d_i\). More precisely, define
\[
 A_1=\sum_iw_i\frac{d_i k_i}{a_i^2},\qquad
 A_2=\sum_iw_i\frac{d_i^3}{a_i^3}.
\]
Then
\[
 -\partial_\theta a_0=2(A_1+A_2)\ge0,\qquad
 E(t)=2\int_{\substack{s,\theta\ge0\\s+\theta\le t}}
          E_{Q_s^0}(A_1+A_2)(A,\theta)\,d\theta\,ds.
 \tag{OA12}
\]
There are no differentiated record densities in this balance.
Every subtraction on the right side of OA11 is a specified
nonnegative quantity. The physical-source Lee--Yang bound
\(v-F''(t)\le Kt^2/2\), inherited from RP20, already proves
the finite-graph version of OA3 for every \(t\ge0\).

It remains essential to pay \(D\) and \(E\) relative to \(K\).
Their positivity alone would not establish the asymptotics.

## 4. A mixed third-cumulant bridge pays the denominator term

### 4.1 Actual field posterior, distinct from the interpolation

Fix another terminal horizon \(u\). The actual field-record
law \(P_u\) first samples a spin from \(\mu_u\propto e^{uX}\mu\),
and then records events at rate
\(2w_j\mathbf1_{\{\sigma_j=+\}}\).
At time \(s\le u\) its posterior is
\(\mu_{A_s,u-s}\) and its next-event intensity is \(w_j a_j\),
as established in RP7--RP10. Its generator is
\[
 \mathcal L_{\rm fld}h
 =-\partial_\theta h+
      \sum_jw_j a_j[h(A+j,\theta)-h(A,\theta)],
 \qquad \theta=u-s.
 \tag{OA13}
\]
Every posterior mean \(m_i\), and their source contraction \(m\),
is a martingale under this bridge.

### 4.2 The mixed third cumulants are supermartingales too

Put \(q_{ij}=\kappa_{4,A,\theta}(X,X,\sigma_i,\sigma_j)\).
The exact mixed analogue of UP13 is
\[
 \begin{split}
 k_i(A+j,\theta)-k_i(A,\theta)
 ={}&-\frac{q_{ij}}{a_j}
    -\frac{k_jC_{ij}+2H_{ij}d_j}{a_j^2}
    -\frac{2d_j^2C_{ij}}{a_j^3}.
 \end{split}
 \tag{OA14}
\]
To derive it, condition on \(\sigma_j=+\) after tilting by
\(e^{zX+y\sigma_i}\), and differentiate
\(\log(1+m_j(z,y))\) twice in \(z\) and once in \(y\).
The first derivatives are \(d_j,C_{ij}\), the relevant
second derivatives are \(-k_j,-H_{ij}\), and the third
derivative is \(q_{ij}\). Thus all coefficients in OA14,
including the factor two in its last two terms, are exact.

Since \(-\partial_\theta k_i=\sum_jw_jq_{ij}\),
the fourth cumulants cancel under the actual field intensity:
\[
 \boxed{
 \mathcal L_{\rm fld}k_i
 =-\sum_jw_j\left[
       \frac{k_jC_{ij}+2H_{ij}d_j}{a_j}
        +\frac{2d_j^2C_{ij}}{a_j^2}
             \right]\le0.
 }
 \tag{OA15}
\]
This assigns no sign to \(q_{ij}\). It extends the scalar
bridge UP15 to the specific mixed quantities needed here.

### 4.3 The product drift keeps the original overlap weights

The upper half of PM25, valid in a nonnegative field or a
positive pin background, is
\[
 \begin{split}
 -q_{ij}
 &\le \Pi_{ij}:=-q_{ij}+m_i k_j+m_j k_i\\
 &\le2d_id_j+2m(d_im_j+d_jm_i).
 \end{split}
 \tag{OA16}
\]
For completeness, its original ghost calculation starts with
the zero-field Lebowitz pairing upper bound
\[
 -\kappa_4^g(X,X,\sigma_i,\sigma_j)
       \le2(d_i+mm_i)(d_j+mm_j).
\]
The exact expansion of the left side is
\(\Pi_{ij}+2mH_{ij}+2m^2m_im_j\).
The rank-one terms cancel, and dropping \(2mH_{ij}\ge0\)
gives OA16. This uses the nonnegative source \(X\) in the
pairing bound; no signed-source upper comparison is used.
The same argument permits the residual field \(\theta w\)
through finite nonnegative ghost couplings, followed by the
hard-pin limit.

Use the jump product rule on \(m_i k_i\).
The \(m_i\mathcal L_{\rm fld}k_i\) term is nonpositive,
\(\mathcal L_{\rm fld}m_i=0\), and the cross-jump term is
\(\sum_jw_j C_{ij}[k_i(A+j)-k_i(A)]\).
OA14 and OA16 therefore imply
\[
 \begin{split}
 \mathcal L_{\rm fld}\mathfrak z
 &\le\sum_{ij}w_iw_j\frac{C_{ij}}{a_j}(-q_{ij})\\
 &\le\sum_{ij}w_iw_jG_{ij}
          [2d_id_j+2m(d_im_j+d_jm_i)]\\
 &\le2M^2(v+2m^2).
 \end{split}
 \tag{OA17}
\]
This is the original PM29 overlap payment, with all the
original weights \(w_iw_jG_{ij}\) still present. Indeed its
first contraction is at most \(2M^2v\). Each of
\(\sum_{ij}w_iw_jG_{ij}d_im_j\) and its transpose is at most
\(M^2m\), since \(d_i\le M\) and
\(\sum_iw_iG_{ij}=c_j\le M\). No independence of the
conditional source slots is introduced.

The posterior-mean martingale has bracket rate
\(\sum_jw_jd_j^2/a_j\le\alpha\), so
\[
 E_{P_u}m(A_s,u-s)^2
 \le F'(u)^2+s\alpha\le u^2v^2+s\alpha.
 \tag{OA18}
\]
At the start of the bridge,
\(m_i(\varnothing,u)\le uc_i\le uM\).
Write \(g(u)=-F'''(u)\). Integrating OA17 gives the useful
prefix bound
\[
 \boxed{
 E_{P_u}\mathfrak z(A_s,u-s)
 \le uM g(u)+
      2M^2[(v+2u^2v^2)s+\alpha s^2],
 \qquad 0\le s\le u.
 }
 \tag{OA19}
\]
This is the additional response-weighted estimate missing in
UP35. Its error is quadratic in \(M\), not linear in \(M\)
without a response factor.

## 5. Transfer the paid quantities to ordinary prefixes

For a prefix of the actual bridge with total horizon \(u\),
write \(\theta=u-s\). The density relative to the ordinary
full-count prefix is
\[
 \frac{dP_{u;s}}{dQ_s^0}
 =2^{N_s}\,
   \frac{\mu[e^{\theta X}\mathbf1_{\{\sigma_{A_s}=+\}}]}
        {e^{F(u)}}
 \ge e^{F(\theta)-F(u)}.
 \tag{OA20}
\]
The last inequality uses
\(\mu_\theta(\sigma_A=+)\ge2^{-|A|}\) and
\(N_s\ge|A_s|\). Thus for a nonnegative state function \(Y\),
\[
 E_{Q_s^0}Y(A,\theta)
 \le e^{F(u)-F(\theta)}E_{P_u}Y(A_s,\theta)
 \le e^{vu^2/2}E_{P_u}Y(A_s,\theta).
 \tag{OA21}
\]
This retains both distinct laws. The finite factor is used
only on quantities whose small relative size has already
been proved.

The scalar bridge UP16 gives
\(E_{P_u}\mathfrak k(A_s,u-s)\le g(u)\le Ku\).
Combine it and OA19 with OA21 and
\(\mathfrak f\le\mathfrak z\):
\[
 \begin{aligned}
 E_{Q_s^0}\mathfrak k(A,u-s)
 &\le e^{vu^2/2}Ku,\\
 E_{Q_s^0}\mathfrak f(A,u-s)
 &\le e^{vu^2/2}
   \{KM u^2+2M^2[(v+2u^2v^2)s+\alpha s^2]\}.
 \end{aligned}
 \tag{OA22}
\]
Let \(L(t)=e^{vt^2/2}\). In \(D(t)\) the horizon \(u=t\)
is fixed, so integration gives
\[
 D(t)\le L(t)
   \left[KMt^3+M^2(v+2v^2t^2)t^2
                        +\frac23M^2\alpha t^3\right].
 \tag{OA23}
\]
For \(E(t)\), use
\(A_1\le M\mathfrak k\), \(A_2\le vM^2\).
The triangle in OA12 has slices of length \(u=s+\theta\).
Hence
\[
 \begin{split}
 E(t)
 &\le2KM\int_0^t u^2e^{vu^2/2}\,du+vM^2t^2\\
 &\le\frac23 L(t)KMt^3+vM^2t^2.
 \end{split}
 \tag{OA24}
\]
The two relative errors are now fully paid.
Define the explicit nondecreasing budget
\[
 \varepsilon_H(t)
 =\frac53 L(t)Mt
  +\frac{vM^2}{K}
     \left\{1+L(t)
       \left[1+2vt^2+\frac{2\alpha t}{3v}\right]\right\}.
 \tag{OA25}
\]
Then the finite-graph conclusion is
\[
 \boxed{
 0\le v-F''(t)-\mathscr I_H^0(t)
       \le Kt^2\varepsilon_H(t),\qquad t\ge0.
 }
 \tag{OA26}
\]
The upper bound may be large at growing times; no smallness
is presumed outside the stated budget.

As a check at the first nonzero count, the \(t\downarrow0\)
coefficient in OA26 gives
\[
 0\le K-Wk_1\le4vM^2.
\]
Here \(k_1\) is the rate after one pin; the nonlinear loss of
the first pin itself is still zero.

## 6. Fixed-source exhaustion and the physical response

First fix \(R\), keep its infinite-state source coefficients,
and exhaust by finite free outer boxes. The source support is
finite. All the pin-conditioned and residual-field moments
converge, with plus-event denominators bounded below by
\(2^{-|A|}\). On any fixed field interval they are dominated
by finite-source moment bounds. Thus OA11 and OA26 pass to
the original infinite free state, with
\(v_H\to1\), \(K_H\to\mathfrak B_R\),
\(M_H\to M_R\), and \(\alpha_H\to\alpha_R\).
No infinite-volume current component is constructed or
assumed in this passage.

The adopted critical inputs are
\[
 M_R\to0,\qquad M_RW_R\le A_f,\qquad
 \frac{M_R^2}{\mathfrak B_R}\to0,\qquad
 \alpha_R\le M_R,\qquad W_R\to\infty.
 \tag{OA27}
\]
Their derivations are those of PE12/PM13 and RC, with no
positive lower bound on \(\mathfrak B_R\).
For a fixed \(T\), a convenient upper budget is
\[
 \epsilon_R(T)=
 \frac53e^{T^2/2}M_RT+
 \frac{M_R^2}{\mathfrak B_R}
 \left\{1+e^{T^2/2}
       \left[1+2T^2+\frac23M_RT\right]\right\}
 \longrightarrow0.
 \tag{OA28}
\]
Consequently, with \(G_R(t)=1-F_R''(t)\),
\[
 0\le G_R(t)-\mathscr I_R^0(t)
       \le\epsilon_R(T)\mathfrak B_Rt^2,
       \qquad 0<t\le T.
 \tag{OA29}
\]

The following elementary magnetic derivative bounds will be
used for the rate, rather than differentiating the error in
OA29. In the physical-source Lee--Yang product
\[
 F(t)=\sum_\ell\log(1+\lambda_\ell t^2),\qquad
 12\sum_\ell\lambda_\ell^2=K,\qquad
 b=\max_\ell\lambda_\ell,
\]
one has
\[
 \boxed{
 0\le g(t)=-F'''(t)\le Kt,\qquad |g'(t)|\le K,\qquad
 0\le Kt-g(t)\le\frac{10}{3}Kb\,t^3.
 }
 \tag{OA30}
\]
The first and third estimates are UP19/UP31. For the middle
one, direct differentiation gives
\[
 F''''(t)=-12\sum_\ell\lambda_\ell^2
    \frac{1-6x_\ell+x_\ell^2}{(1+x_\ell)^4},
 \qquad x_\ell=\lambda_\ell t^2.
\]
The numerator has absolute value at most
\((1+x_\ell)^2\), since the two corresponding differences
are \(8x_\ell\) and \(2(x_\ell-1)^2\). This proves
\(|F''''(t)|\le K\) on the whole positive real axis.

## 7. A quantified passage from cumulative response to rate

The ordinary Mecke/persistence inequality PM21 is
\[
 (1+2M_Rt)r_R'(t)
       \ge-(2M_RW_Rt+4M_R)r_R(t).
 \tag{OA31}
\]
It is important that this is a bound on the actual ordinary
rate with no additive error. On \([0,2T]\) it implies
\[
 r_R(b)\ge e^{-\Lambda_R(b-a)}r_R(a),\qquad
 \Lambda_R=4M_RW_RT+4M_R,\qquad 0\le a\le b\le2T.
\]
The constants are uniformly bounded for fixed \(T\).

Fix \(0<\rho\le1/2\), \(0<t\le T\), and put \(h=\rho t\).
Forward and backward averages, respectively, give
\[
 \begin{split}
 r_R(t)
 &\le e^{\Lambda_Rh}
       \frac{\mathscr I_R^0(t+h)-\mathscr I_R^0(t)}h,\\
 r_R(t)
 &\ge e^{-\Lambda_Rh}
       \frac{\mathscr I_R^0(t)-\mathscr I_R^0(t-h)}h.
 \end{split}
 \tag{OA32}
\]
Thus one-sided persistence suffices in both comparisons:
the first retains a present rate in the future, and the
second controls past rates by the present one.

Use OA29 with horizon \(2T\). Its error is one-sided, so
in each difference above only the error at \(t\) need be
subtracted in the adverse direction. Since \(g_R=G_R'\)
is \(\mathfrak B_R\)-Lipschitz,
\[
 \boxed{
 \sup_{0<t\le T}
 \frac{|r_R(t)-g_R(t)|}{\mathfrak B_Rt}
 \le e^{\Lambda_R\rho T}-1+
       e^{\Lambda_R\rho T}
       \left(\frac\rho2+\frac{\epsilon_R(2T)}\rho\right).
 }
 \tag{OA33}
\]
For example the forward average of \(g_R\) differs from
\(g_R(t)\) by at most \(\mathfrak B_Rh/2\), and the
cumulative error divided by \(h\) is at most
\(\epsilon_R(2T)\mathfrak B_Rt/\rho\). The backward
estimate is analogous and is dominated by the displayed
upper side.

Choose
\(\rho_R=\min\{1/2,\sqrt{\epsilon_R(2T)}\}\).
OA28 and the bound on \(\Lambda_R\) prove the second line
of OA4, uniformly even when \(t\downarrow0\) with \(R\).
This is a controlled local averaging argument; no
differentiation of a generic \(o(1)\) remainder is used.

## 8. Every original iid count, including fixed counts

The exact ordinary Poisson relation is
\[
 r_R(t)=E_{L\sim\operatorname{Pois}(tW_R)}k_{R,L}.
 \tag{OA34}
\]
The proof below uses positive coefficients and
response-weighted tails. It never divides an unweighted
Poisson-tail error by \(\mathfrak B_R\).

### 8.1 Bounded counts

Set \(a_{R,n}=W_Rk_{R,n}/\mathfrak B_R\ge0\).
At a fixed \(\lambda>0\), OA33 and OA30, with
\(t=\lambda/W_R\), give
\[
 \sum_{n\ge0}a_{R,n}\frac{\lambda^n}{n!}
 =\frac{W_R}{\mathfrak B_R}e^\lambda
       r_R(\lambda/W_R)
 \longrightarrow\lambda e^\lambda.
 \tag{OA35}
\]
Here \(b_R\le1/2\), from
\(\sum_\ell\lambda_{R,\ell}=1/2\), suffices for the
small-time use of OA30. No small-Binder assumption is
needed. The inherited UP20 upper also gives, for every
fixed radius \(L>0\),
\[
 \sum_{n\ge0}a_{R,n}\frac{L^n}{n!}
       \le Le^L e^{L^2/(2W_R^2)}.
\]
These positive-series bounds justify coefficient convergence.
Explicitly, each coefficient is uniformly bounded, and
for \(0<\lambda<L\) the tail after degree \(N\) is at most
\((\lambda/L)^{N+1}\) times the displayed \(L\)-bound.
Any coefficientwise subsequential limit therefore has
the power series \(\lambda e^\lambda\). Uniqueness of
power-series coefficients gives
\[
 a_{R,n}\longrightarrow n\qquad
 \text{for every fixed }n\ge1.
 \tag{OA36}
\]
This covers the small counts without discarding them in
an asymptotic concentration argument.

### 8.2 Counts tending to infinity

The original discrete persistence FP30/RC21 gives, when
all its factors lie in \([1/2,1]\),
\[
 k_{R,b}\ge
 \exp\!\left[
  -\frac{2M_R}{W_R}(b-a)(a+b+3)\right]k_{R,a},
 \qquad a\le b.
 \tag{OA37}
\]
For \(n\to\infty\), \(n\le TW_R\), and fixed
\(0<\rho<1/4\), compare count \(n\) with a count in
\([(1-2\rho)n,(1+2\rho)n]\), rounded to integers.
In the forward direction each such comparison loses
at most a factor \(e^{C_{f,T}\rho}\).
For example \(C_{f,T}=24A_fT^2\) works for large \(n,R\):
each comparison interval has length at most \(4\rho n\),
and the sum of its two endpoint counts plus three is
at most \(3n\). The recurrence factors are at least
\(1/2\) eventually because \(M_R\to0\).

For the upper bound on \(k_{R,n}\), use
\(L_+\sim\operatorname{Pois}((1+\rho)n)\). Its probability
of lying between \(n\) and \((1+2\rho)n\) tends to one.
Persistence inside that interval gives
\[
 r_R((1+\rho)n/W_R)
       \ge e^{-C_{f,T}\rho}(1-o(1))k_{R,n}.
 \tag{OA38}
\]
Only a multiplicative probability is used here.

For the lower bound use
\(L_-\sim\operatorname{Pois}((1-\rho)n)\), retaining counts
between \((1-2\rho)n\) and \(n\).
The omitted *response* is negligible. The exact tilting
inequality behind this statement is, for \(\lambda<\lambda'\),
\[
 E_{\operatorname{Pois}(\lambda)}
      [k_{R,L};L\ge m]
 \le e^{\lambda'-\lambda}
       (\lambda/\lambda')^m r_R(\lambda'/W_R).
 \tag{OA39}
\]
For \(\lambda>\lambda'\) the same expression bounds the
tail \(L\le m\). It follows by taking the ratio of the two
Poisson probabilities before summing the nonnegative
response. Take \(\lambda=(1-\rho)n\), with
\(\lambda'=n\) for the upper tail and
\(\lambda'=(1-2\rho)n\) for the lower tail. The factors are
\(O_\rho(e^{-c_\rho n})\), including integer roundings,
where \(c_\rho>0\). UP20 bounds the remaining rate by
\(e^{T^2/2}\mathfrak B_R\lambda'/W_R\). Thus
\[
 r_R((1-\rho)n/W_R)
 \le e^{C_{f,T}\rho}k_{R,n}
       +o(\mathfrak B_Rn/W_R).
 \tag{OA40}
\]

Use OA33 in OA38--OA40 and the
\(\mathfrak B_R\)-Lipschitz bound on \(g_R\).
Changing \(n/W_R\) by a factor \(1\pm\rho\) changes
\(g_R\) by at most \(\rho\mathfrak B_Rn/W_R\).
Consequently the upper and lower discrepancies of
\(k_{R,n}\) from \(g_R(n/W_R)\), divided by
\(\mathfrak B_Rn/W_R\), are bounded in the limit by
quantities tending to zero as \(\rho\downarrow0\).
This proves the third line of OA4 along every sequence
of counts tending to infinity. OA36 covers every bounded
count subsequence. These two alternatives prove the
claimed uniformity over the entire range
\(1\le n\le\lfloor TW_R\rfloor\).

### 8.3 The small-Binder branch

For the variance-one physical source,
\(b_R\le\sqrt{\mathfrak B_R/12}\).
If \(\mathfrak B_R\to0\), OA30 gives uniformly on
\(0<t\le T\)
\[
 \frac{-F_R'''(t)}{\mathfrak B_Rt}\longrightarrow1,
 \qquad
 \frac{1-F_R''(t)}{\mathfrak B_Rt^2/2}
       \longrightarrow1.
 \tag{OA41}
\]
Combine with OA4 for the ordinary Poisson and iid rates.
Summing the uniform iid rate comparison retains
\(\sum_{n<N}n=N(N-1)/2\) exactly and proves the last
statement of OA5. These are the desired first-order
profiles on the original clocks, not profiles under a
field-selected replacement record.

## 9. Returning to the two weighted errors in UP35

Let \(P_t\) now denote the actual *terminal* field-record
law, \(Q_t^0\) the ordinary law, and
\(L_t=dP_t/dQ_t^0\) on their full count histories.
Use exactly UP35's errors:
\[
 \Delta_{\rm den}(t)=E_{P_t}\mathfrak f(A,0),\qquad
 \Delta_{\rm law}(t)
      =E_{Q_t^0}[(L_t-1)\mathcal K(A,0)].
 \tag{OA42}
\]
OA19 at \(s=u=t\), without any density factor, proves
\[
 \boxed{
 0\le\frac{\Delta_{\rm den}(t)}{Kt}
 \le Mt+\frac{2vM^2}{K}
        \left(1+2vt^2+\frac{\alpha t}{v}\right).
 }
 \tag{OA43}
\]
The exact UP35 identity is
\[
 \Delta_{\rm law}(t)
 =E_{P_t}\mathfrak k(A,0)
       -\Delta_{\rm den}(t)-r_H(t).
\]
UP30 bounds the difference between its first term and
\(g(t)\) by \(3Mt\,g(t)+2vM^2t\).
Therefore
\[
 \frac{|\Delta_{\rm law}(t)|}{Kt}
 \le \frac{|r_H(t)-g(t)|}{Kt}
      +4Mt+\frac{2vM^2}{K}
          \left(2+2vt^2+\frac{\alpha t}{v}\right).
 \tag{OA44}
\]
After fixed-source exhaustion, OA27, OA33, and OA43--OA44
show that both individual errors are
\(o(\mathfrak B_Rt)\), uniformly for \(0<t\le T\).
This pays the response-weighted record comparison itself.
It makes no assertion that the full record density is
uniformly close to one, nor does it use an unweighted
total-variation error divided by \(\mathfrak B_R\).

## 10. Provenance, author checks, and remaining scope

The main preceding inputs are retained at the stated snapshot.

* [relative-pin-profile.md][UP], blob
  `75a327cbda4c6e8bb0407df9a2817df176158f40`:
  the scalar actual-field supermartingale UP15--UP17,
  its exact ordinary rate upper UP20, physical derivative
  bounds UP19/UP31, and the unpaid interface UP35.
  Those are credited preceding results. The new mixed
  product estimate OA17--OA19 supplies the missing payment.
* [response-clock-stability.md][RC], blob
  `6adaed300c3f5e3fec95f6fa4b04cee81d57f2f6`:
  the original critical source inputs and the discrete
  rate persistence RC21--RC22. The first-order profile
  above is stronger than its lower profile, but uses
  that unchanged persistence mechanism.
* [Session 3 pin-production-measure.md][PM], blob
  `6e145e66db52c39fab45df2c9d81a34486cec904`:
  PM20--PM21's ordinary Mecke/persistence inequality;
  PM25--PM29's ghost upper bound, its original overlap
  weights, and their full Section 8 proofs were read for
  the new use in OA17. PM8--PM15 already proves a
  cumulative upper and relative terminal-current-feedback
  closure. The exact physical magnetic comparison OA11
  and its paid ordinary first-order consequence are
  different statements.
* [Session 3 relative-pin-transport.md][RP], unchanged blob
  `0a01230ea1766eef2bfb6fdf1ddae630dc8a819e`:
  the complete-count field record, posterior bridge,
  physical Lee--Yang normalization, and fixed-source
  conventions. OA20 writes its prefix density explicitly.
* [Session 3 pin-forcing-persistence.md][FP], unchanged blob
  `5053c5e261140fbfa38368d1267b9303d30e3f28`:
  the exact variance jump FP6 and compensated generator
  persistence FP29--FP30, used with their original
  nonnegative-field and hard-pin hypotheses.
* The refreshed session-3 [three-source-response-geometry.md][TG],
  blob `defef5712e4cb060ca32be03e55226cfb68bb43e`,
  was read through its TG1--TG13 proofs; its ghost
  pairing calculation is compatible with OA16.
  The new nonlinear-formation, source-occupation, and
  terminal-native notes were inspected for relevant
  statements. None of their spatial or quenched
  conclusions is assumed in this proof.

Author checks used exact finite-spin enumeration on four
two-to-four-spin ferromagnetic fixtures. Across 108
mixed-bridge states the maximum generator residual was
\(4.5\cdot10^{-16}\), with no violation of OA17.
Twelve ordinary-clock checks used exact finite-set
integration for \(\mathscr I_H^0\) and a 256-panel Simpson
integral for the two nonnegative balance terms; the
maximum OA11 residual was \(1.2\cdot10^{-11}\), with
no violation of OA23--OA24. Computation used
`UV_CACHE_DIR=/tmp/unit6-uv-cache uv run python`.
These check algebra and normalizations; they do not
replace the analytic proof or infer a critical result
from finite examples.

The new work is the positive ordinary balance OA11,
the mixed-product response payment OA15--OA19, the
relative cumulative estimate OA26, and the uniform
ordinary Poisson and iid first-order conclusions OA4--OA5.
The field/current weights, actual pin denominators,
original source coefficients, and all repeated visits
are preserved throughout.

The budget OA25 is explicit but grows exponentially
with the field horizon. It is not small at a general
natural nonlinear time of order \(\mathfrak B_R^{-1/2}\).
The present first-order assertions are on fixed
normalized time windows. They do not yield positive
unrenormalized response when \(\mathfrak B_R\to0\),
a positive Binder amplitude, pure power scaling,
or the required non-Gaussian conformal limit.

Publication refresh: session 4's
[initial-response-clocks.md](https://github.com/TheorySwampland/ising-model-cache/blob/0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/initial-response-clocks.md),
blob bc66502308ed2e17df9e221a6c7f584b46122054, was consulted
through its opening statements and finite conventions.
It independently gives the scalar nonlinear onset and a
complete four-mark/time law when \(W_Rt_R\to0\), using
the preceding UP upper bound. OA4--OA5 extend the scalar
comparison to fixed normalized windows. They do not claim
a corresponding extension of that complete marked law.

[UP]: relative-pin-profile.md
[RC]: response-clock-stability.md
[PM]: https://github.com/TheorySwampland/ising-model-cache/blob/1561a78047895d1c7b1fb505cf9f956014ef1dc8/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-production-measure.md
[RP]: https://github.com/TheorySwampland/ising-model-cache/blob/1561a78047895d1c7b1fb505cf9f956014ef1dc8/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/relative-pin-transport.md
[FP]: https://github.com/TheorySwampland/ising-model-cache/blob/1561a78047895d1c7b1fb505cf9f956014ef1dc8/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-forcing-persistence.md
[TG]: https://github.com/TheorySwampland/ising-model-cache/blob/1561a78047895d1c7b1fb505cf9f956014ef1dc8/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/three-source-response-geometry.md

## Twelfth-batch continuation: algebraic growing windows

[Growing pin response](growing-pin-response.md), GP1--GP44,
extends the comparisons here to \(T_R\to\infty\) with
\(M_RT_R^5\to0\) and
\((M_R^2/\mathfrak B_R)T_R^4\to0\).
Its direct ordinary residual-field generator and quadratic-mean
concentration replace the exponential density cost; a polynomial
shifted-field rate upper pays every response-weighted count tail.
The natural nonlinear clock still needs GP44, and no positive
Binder floor is proved. The fixed-window derivation above is
unchanged and remains an adopted input.
