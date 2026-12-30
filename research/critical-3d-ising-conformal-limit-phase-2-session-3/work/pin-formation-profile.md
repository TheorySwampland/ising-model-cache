# Ordinary-pin formation profiles from a positive residual-field budget

Date: 2026-10-29 (UTC). Eleventh exploration batch. The unit ENTRY was
read in full. The starting snapshot is
`main@0b0279a3e709174b94e363dde490f7096df736fb`; the unit itself is unchanged
from the tenth-batch publication `1561a78047895d1c7b1fb505cf9f956014ef1dc8`.
This is a new derivation, not an independent review. No Binder floor or
conformal-limit theorem is claimed.

## 1. Outcome and the records being compared

Keep the original nonnegative source and the **ordinary independent pin
births of rates $w_i$**. Write

$$
X=\sum_iw_i\sigma_i,\quad
v=\mu X^2,\quad K=-\kappa_4(X),\quad
c_i=\mu(X\sigma_i),\quad M=\max_{w_i>0}c_i,
\quad F(t)=\log\mu e^{tX}.
$$

Let $\mathscr I(T)$ be the expected accumulated pure nonlinear pin
response by time $T$, with the exact binary-conditioning denominator.
The principal finite-graph comparison is

$$
\boxed{
0\le v-F''(T)-\mathscr I(T)
\le \frac53 MKT^3+3vM^2T^2,
\qquad MT<1.
}
\tag{PFp1}
$$

The first inequality is exact for **every** $T\ge0$, without $MT<1$.
Its proof identifies the difference as a sum of nonnegative integrals
over pin time and residual positive field. A characteristic argument
pays those integrals without an $e^{T^2/2}$ loss.

For the prescribed variance-one critical source this has three distinct
consequences.

- On the growing Lee--Yang quadratic window $b_RT_R^2\to0$,
  $\mathscr I_R(T_R)\sim B_RT_R^2/2$. Here $b_R$ is the largest inverse
  squared Lee--Yang zero, and $B_R=-\kappa_4(X_R)$.
- At the actual Binder time $T=S/\sqrt{B_R}$, the ordinary-pin cumulative
  response and the actual magnetic response CDF differ by $o(1)$,
  uniformly for bounded $S$. No assumption $b_R=O(B_R)$ is used.
- The normalized ordinary pure-response time law and the actual magnetic
  response time law have whole-time Kolmogorov distance
  $O_f(\sqrt{\eta_R})$. This removes the fixed factor in the earlier
  [IP](independent-pin-flow.md) CDF time comparison.

A further use of the already-paid one-sided persistence in
[PM20](pin-production-measure.md) gives a genuinely **ordinary** rate
comparison on fixed windows:

$$
E_{Q_t^0}K_0(A)-[-F_R'''(t)]=o(B_Rt),
\qquad 0<t\le T,
\tag{PFp2}
$$

uniformly for each fixed $T$. If also $B_R\to0$, this becomes
$E_{Q_t^0}K_0(A)\sim B_Rt$. Its growing-window conditions are stronger
than those for PFp1 and are stated explicitly in Section 7.

These assertions concern cumulative response and, in PFp2, the scalar
rate. They do not identify the entire ordinary response-biased record
with the actual-field record. Section 9 separately pays the binary
denominator under the latter record law.

Publication refresh: session 6's concurrent [OA][OA] establishes the
same positive finite-graph triangle and fixed-window ordinary Poisson
rate comparison, additionally paying every fixed-window iid count and
the two individual UP35 weighted errors. Its fixed-horizon proof uses
the actual-posterior product bridge. The characteristic bound PFp1,
Binder-time comparison, whole-time CDF and logarithmic Wasserstein
consequences below retain their separate growing-time content.

## 2. Finite definitions and a negative-fourth-cumulant bound

Begin with a finite free zero-field ferromagnetic pair Ising graph.
All source coefficients are nonnegative and their support is finite.
At a set of hard plus pins $A$ and a residual source field $h\ge0$, use
the actual law

$$
\mu_{A,h}(d\sigma)
=\frac{\mathbf1_{\{\sigma_A=+\}}e^{hX(\sigma)}\mu(d\sigma)}
       {\mu(\mathbf1_{\{\sigma_A=+\}}e^{hX})}.
$$

The field has the original coefficients, including on pinned sites;
those sites simply contribute a constant. Set

$$
\begin{gathered}
m_i=\mu_{A,h}\sigma_i,\quad r_i=1+m_i,\quad
C_{ij}=\operatorname{Cov}_{A,h}(\sigma_i,\sigma_j),\\
d_i=\operatorname{Cov}_{A,h}(X,\sigma_i),\quad
v_A(h)=\operatorname{Var}_{A,h}X,\\
k_i=-\kappa_{3,A,h}(X,X,\sigma_i),\quad
H_{ij}=-\kappa_{3,A,h}(X,\sigma_i,\sigma_j),\\
q_{ij}=\kappa_{4,A,h}(X,X,\sigma_i,\sigma_j),\quad
\mathfrak k_A(h)=\sum_iw_i k_i=-\kappa_{3,A,h}(X).
\end{gathered}
\tag{PFp3}
$$

FKG and positive-field GHS give $C_{ij},d_i,k_i,H_{ij}\ge0$ and
$C_{ij}\le G_{ij}$, $d_i\le c_i$, $v_A(h)\le v$. Hard pins are
limits of positive fields. No sign is assigned to $q_{ij}$.

The additional useful inequality is

$$
\boxed{\qquad q_{ij}\ge-4d_id_j.\qquad}
\tag{PFp4}
$$

Here and below all repeated marks are included. PFp4 follows from a
part of Lebowitz's duplicate-spin theorem not used in the preceding
ghost compensation estimate. Let $\sigma'$ be an independent copy
under the same nonnegative fields and write $q_x^{\rm dup}=(\sigma_x-
\sigma'_x)/2$. [Lebowitz (1974), equation (2.5b), p. 89][Leb] gives

$$
\left\langle q^{\rm dup}_{C}q^{\rm dup}_{D}\right\rangle
\ge
\left\langle q^{\rm dup}_{C}\right\rangle
\left\langle q^{\rm dup}_{D}\right\rangle.
$$

In particular, the two pair products are positively correlated.
For any four marked spins the elementary duplicate expansion is

$$
8\left\langle q_a^{\rm dup}q_b^{\rm dup}
                    q_c^{\rm dup}q_d^{\rm dup}\right\rangle
=\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)
 +2(C_{ab}C_{cd}+C_{ac}C_{bd}+C_{ad}C_{bc}).
$$

Since $\langle q_a^{\rm dup}q_b^{\rm dup}\rangle=C_{ab}/2$,
the positive correlation of the $(a,b)$ and $(c,d)$ products gives

$$
\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)
\ge-2(C_{ac}C_{bd}+C_{ad}C_{bc}).
\tag{PFp5}
$$

One can retain coincidences directly in the proof on p. 90: conditional
on the duplicate disagreement set, a monomial with repetitions is its
support indicator times a zero-field Ising spin monomial with the odd
multiplicities retained. GKS gives the same monotonicity and product
inequality used in (2.11). Alternatively, replace each occurrence by
a distinct leaf attached to the original vertex with a ferromagnetic
coupling $J$, apply the distinct-mark statement, and let $J\to\infty$.
Integrating each zero-field leaf multiplies the original partition
function by $2\cosh J$, so the original spin law is unchanged. Thus
this limiting argument also proves PFp5 with arbitrary coincidences.

Contract $a,b$ against the original positive source and put $c=i,d=j$.
This proves PFp4. Only nonnegative fields and nonnegative source
coefficients have been used. In particular this is not an application
of zero-field CJN monotonicity in a positive-field background.

## 3. Paying the denominator under the ordinary product record

Let $Q_s^0$ be the independent visited-set law with probabilities
$1-e^{-sw_i}$. The set includes repeated visits only once; retaining
all Poisson visits gives the same state and generator. Put

$$
\begin{gathered}
\delta_i=d_i/r_i,\qquad \zeta_i=k_i/r_i,\qquad
K_0(A,h)=\sum_iw_i\zeta_i,\\
a(A,h)=\sum_iw_i\delta_i^2,\qquad
D_A(h)=\mathfrak k_A(h)-K_0(A,h)
       =\sum_iw_i\frac{m_i k_i}{r_i},\\
U(s,h)=E_{Q_s^0}\mathfrak k_A(h),\quad
D(s,h)=E_{Q_s^0}D_A(h),\quad
\alpha=\sum_iw_ic_i^2\le Mv.
\end{gathered}
\tag{PFp6}
$$

Every quantity in PFp6 is nonnegative. The exact mixed hard-pin update,
obtained by differentiating $\log(1+m_j)$ twice in the $X$ direction
and once in the $i$ direction, is

$$
k_i(A+j,h)-k_i(A,h)
=-\frac{q_{ij}}{r_j}
 -\frac{2d_jH_{ij}+C_{ij}k_j}{r_j^2}
 -\frac{2d_j^2C_{ij}}{r_j^3}.
\tag{PFp7}
$$

PFp4 consequently bounds the positive increment by $4c_ic_j$.
GHS also gives, for each deterministic pin set,

$$
m_i^{A,h}\le h c_i+\sum_{j\in A}G_{ij}.
$$

For a product set, with $p_j=1-e^{-sw_j}$,
$E[\mathbf1_{\{j\in A\}}k_i(A,h)]=p_jE[k_i(A+j,h)]$.
Use PFp7 and $p_j\le sw_j$ to obtain

$$
\begin{aligned}
E[m_i k_i]
&\le (h+s)c_iE k_i
       +4s c_i\sum_jw_jG_{ij}c_j,\\
D(s,h)
&\le (s+h)M U(s,h)+4sM\alpha.
\end{aligned}
$$

Thus the required finite product-record bound is

$$
\boxed{
0\le D(s,h)\le(s+h)M U(s,h)+4s vM^2.
}
\tag{PFp8}
$$

This bound retains the correlation between the pin-induced mean and
the nonlinear response. The $M^2$ term is paid by the negative-fourth
bound, not by an assertion that a response-selected record is typical
under the unweighted product law. In particular there is no $s h^2$
or $s^3$ additive error.

## 4. The exact positive triangular budget

For the same ordinary product record define

$$
\begin{gathered}
V(s,h)=E_{Q_s^0}v_A(h),\qquad
J(s,h)=\int_0^sE_{Q_u^0}K_0(A,h)\,du,\qquad
R(s,h)=\int_0^sE_{Q_u^0}a(A,h)\,du,\\
\mathcal A(s,h)=E_{Q_s^0}\sum_iw_i\frac{d_i k_i}{r_i^2},
\qquad
\mathcal C(s,h)=E_{Q_s^0}\sum_iw_i\frac{d_i^3}{r_i^3},\\
v(h)=F''(h),\qquad \psi(h)=-F'''(h)\ge0.
\end{gathered}
\tag{PFp9}
$$

Here $J(T,0)=\mathscr I(T)$, and the $R$ in PFp9 is a regression
integral, not the spatial scaling parameter. The exact one-pin
variance loss and the field derivative give

$$
\partial_s V=-E K_0-Ea=-U+D-Ea,\qquad
\partial_h V=-U,\qquad
V(s,h)=v(h)-J(s,h)-R(s,h).
$$

There is also a useful elementary derivative:

$$
\partial_h\delta_i
=-\frac{k_i}{r_i}-\frac{d_i^2}{r_i^2}
=-\zeta_i-\delta_i^2,
\qquad
\partial_h E a=-2(\mathcal A+\mathcal C).
\tag{PFp10}
$$

Differentiate $\partial_s V$ in $h$ and use
$\partial_hV=-U$. All terms are finite smooth functions at finite
graph and source support. The result is the exact transport equation

$$
(\partial_s-\partial_h)U(s,h)
=-\partial_h D(s,h)-2[\mathcal A(s,h)+\mathcal C(s,h)].
\tag{PFp11}
$$

Integrate first along $h=t-s$ and then over $0\le t\le T$.
The boundary $D(s,0)$ cancels the difference between $U$ and $K_0$.
This proves

$$
\boxed{
\begin{aligned}
v-F''(T)-\mathscr I(T)
={}&\int_0^T D(s,T-s)\,ds\\
&+2\int_{\substack{s\ge0,\ h\ge0\\s+h\le T}}
          [\mathcal A(s,h)+\mathcal C(s,h)]\,ds\,dh
\ge0.
\end{aligned}
}
\tag{PFp12}
$$

More generally, starting with any fixed residual field $h_0\ge0$
and replacing $h$ by $h_0+h$ proves

$$
0\le J(s,h_0)\le v(h_0)-v(h_0+s).
\tag{PFp13}
$$

The interpolation in PFp12 is only an analytic device: at each point
$(s,h)$ the pins still have the unchanged ordinary law $Q_s^0$.
There is no terminal-field reweighting and no replacement of the
original source. Positivity uses GHS in the actual nonnegative-field
background throughout the triangle.

## 5. Paying the triangle by a slower characteristic

The inherited Lee--Yang product can be written

$$
F(t)=\sum_\ell\log(1+\lambda_\ell t^2),\qquad
2\sum_\ell\lambda_\ell=v,\qquad
12\sum_\ell\lambda_\ell^2=K.
$$

In addition to $0\le\psi(t)\le Kt$, two convenient global bounds are

$$
\boxed{\qquad |\psi'(t)|\le K,\qquad t\psi(t)\le\frac32v.\qquad}
\tag{PFp14}
$$

For the first, differentiate a single factor and use
$|1-6u+u^2|\le(1+u)^2$ for $u\ge0$.
For the second, that factor contributes
$4\lambda u(3-u)/(1+u)^3$ to $t\psi(t)$; its absolute value is at
most $3\lambda$, since $|3-u|\le3(1+u)$ and
$u/(1+u)^2\le1/4$. Sum the absolute bounds. These estimates do not
require $t$ to be inside the nearest-zero disk.

Fix $T$ with $MT<1$ and put $a_T=1-MT$. To avoid confusing this
constant with the regression rate $a(A,h)$, it always has a subscript.
Define

$$
C(s,h)=-\partial_hR(s,h)
       =2\int_0^s[\mathcal A(u,h)+\mathcal C(u,h)]\,du.
$$

Since $\delta_i\le M$ and $Ea\le\alpha$, PFp10 and PFp13 give

$$
\begin{aligned}
0\le C(s,h)
&\le2M[J(s,h)+R(s,h)]\\
&\le2M[v(h)-v(h+s)]+2M\alpha s.
\end{aligned}
\tag{PFp15}
$$

Differentiating $V=v(h)-J-R$ gives
$\partial_hJ=U-\psi(h)+C$. On the characteristic
$h=a_T(T-s)$ one has $s+h\le T$. Therefore PFp8 implies

$$
\begin{aligned}
\frac d{ds}J(s,a_T(T-s))
&=\partial_sJ-a_T\partial_hJ\\
&\ge a_T\psi(h)-a_TC(s,h)-4sM\alpha.
\end{aligned}
$$

The initial value is $J(0,a_TT)=0$. Integration and PFp15 prove

$$
\begin{aligned}
\mathscr I(T)\ge{}&v-v(a_TT)
 -2a_TM\int_0^T[v(h)-v(h+s)]\,ds\\
&-(a_T+2)M\alpha T^2,
\qquad h=a_T(T-s).
\end{aligned}
\tag{PFp16}
$$

Use $\psi(u)\le Ku$. Then

$$
\begin{gathered}
v(a_TT)-v(T)\le\frac K2(1-a_T^2)T^2,\\
\int_0^T[v(h)-v(h+s)]\,ds
\le K\int_0^T(sh+s^2/2)\,ds
=\frac{a_T+1}{6}KT^3.
\end{gathered}
$$

The coefficient of $MKT^3$ is
$(a_T+1)(1/2+a_T/3)\le5/3$, and $a_T+2\le3$.
Together with PFp12 this proves the sharper version of PFp1,

$$
\boxed{
0\le v-F''(T)-\mathscr I(T)
\le\frac53 MKT^3+3M\alpha T^2
\le\frac53 MKT^3+3vM^2T^2.
}
\tag{PFp17}
$$

There is also an absolute comparison that does not grow like $KT^2$.
Use PFp14 for the first time shift in PFp16 and
$v(h)-v(h+s)\le v$ for the second term. Then

$$
\boxed{
\begin{aligned}
0\le v-F''(T)-\mathscr I(T)
&\le\frac{3v}{2}\log\frac1{1-MT}
       +2vMT+3v(MT)^2\\
&\le7vMT,\qquad MT\le\frac12.
\end{aligned}
}
\tag{PFp18}
$$

PFp17 and PFp18 are complementary payments of the same positive
triangle, rather than two different record comparisons.

## 6. Critical growing windows and the whole-time CDF

Keep the prescribed fixed smooth nonnegative $f$ and its original
infinite-volume variance normalization. First take finite free outer
exhaustion at each fixed spatial scale. The finite $v$ tends to one,
and the source coefficients remain unchanged. The inherited bounds
needed here are

$$
MW\le A_f,\quad M\to0,\quad
\eta_R=m_c(H_R)\to0,\quad H_R=W_R\|w_R\|_\infty,
\qquad
\frac{M_R^2}{B_R}\le C_f\eta_R^2\to0.
\tag{PFp19}
$$

These are [PE](pin-evolution.md), [CR](crossover-response.md), and the
source estimates already used in PM/NF. Let

$$
P_R(t)=1-F_R''(t),\quad
k_R(t)=E_{Q_t^0}K_0(A),\quad
\mathscr I_R(t)=\int_0^t k_R(s)\,ds.
$$

PFp17 gives, whenever $M_RT<1$,

$$
0\le P_R(T)-\mathscr I_R(T)
\le B_RT^2 e_R(T),\qquad
e_R(T)=\frac53M_RT+3\frac{M_R^2}{B_R}.
\tag{PFp20}
$$

### The growing quadratic window

The already-paid Lee--Yang bound [UP31][UP] is

$$
0\le B_Rt-\psi_R(t)\le\frac{10}{3}B_Rb_Rt^3.
$$

Integrating it and applying PFp20 gives the fully ordinary estimate

$$
\boxed{
0\le1-\frac{2\mathscr I_R(T)}{B_RT^2}
\le\frac53 b_RT^2+\frac{10}{3}M_RT
              +6\frac{M_R^2}{B_R}.
}
\tag{PFp21}
$$

In particular $b_RT_R^2\to0$ suffices for the ratio to tend to one.
Indeed $B_R\le6b_R$ and PFp19 imply
$M_R/\sqrt{b_R}\le\sqrt6M_R/\sqrt{B_R}\to0$.
The conservative sufficient window $T_R=o(B_R^{-1/4})$ follows from
$b_R\le\sqrt{B_R/12}$. This improves the microscopic
$W_RT_R\to0$ scope in [IC23--IC25][IC], while making no claim that
one-prior-arrival histories carry this growing-window response.

### The Binder time itself

For each fixed $S<\infty$, PFp19 ensures
$SM_R/\sqrt{B_R}\to0$. PFp20 gives

$$
\boxed{
\sup_{0\le s\le S}
\left|\mathscr I_R\!\left(\frac s{\sqrt{B_R}}\right)
       -P_R\!\left(\frac s{\sqrt{B_R}}\right)\right|
\le\frac53S^3\frac{M_R}{\sqrt{B_R}}
          +3S^2\frac{M_R^2}{B_R}\longrightarrow0.
}
\tag{PFp22}
$$

The magnetic CDF on this scale still depends on the variance-weighted
Lee--Yang spectrum in CR. PFp22 supplies no positive lower bound for
$P_R(S/\sqrt{B_R})$ independent of $R$, and does not assume
$b_R/B_R$ is bounded. It is an exact asymptotic comparison of the two
actual formation clocks, not an upper-capture theorem inferred from
the Binder scalar alone.

### All times

Put $T_R^*=W_R\sqrt{\eta_R}$. The already-paid CR19--CR20 bound is
$F_R''(T_R^*)\le\sqrt{\eta_R}$, and
$M_RT_R^*\le A_f\sqrt{\eta_R}$. Use PFp18 below $T_R^*$ and the
monotonicity of both cumulative responses above it. For sufficiently
large $R$,

$$
\boxed{
0\le P_R(t)-\mathscr I_R(t),\qquad
\sup_{t\ge0}[P_R(t)-\mathscr I_R(t)]
\le(1+7A_f)\sqrt{\eta_R}.
}
\tag{PFp23}
$$

Let $a_R^{\rm reg}=1-\mathscr I_R(\infty)$ and
$\widehat I_R(t)=\mathscr I_R(t)/(1-a_R^{\rm reg})$.
[IP](independent-pin-flow.md) proves
$a_R^{\rm reg}\le(2A_f+1)\eta_R$. Consequently

$$
\sup_{t\ge0}|\widehat I_R(t)-P_R(t)|
\le(1+7A_f)\sqrt{\eta_R}
       +\frac{a_R^{\rm reg}}{1-a_R^{\rm reg}}
=O_f(\sqrt{\eta_R}).
\tag{PFp24}
$$

This is Kolmogorov distance on the entire time axis. It is not a
whole-time total-variation claim about densities or marked records.

## 7. Ordinary instantaneous profiles from cumulative control

This section uses the already-proved ordinary persistence [PM20].
For each fixed finite graph,

$$
(1+2Mt)k'(t)\ge-(2MWt+4M)k(t),
\qquad k(t)=E_{Q_t^0}K_0(A).
\tag{PFp25}
$$

It follows in particular that $k'\ge-(2MWt+4M)k$. We give the
one-sided averaging argument explicitly, because cumulative control
alone does not bound an arbitrary response density.

Fix $T$ with $3MT/2<1$ and $0<\varepsilon\le1/2$. For $0<t\le T$
put $t_\pm=(1\pm\varepsilon)t$ and

$$
\Lambda_T=3MWT+4M,\qquad
E_T=\frac53MT+3v\frac{M^2}{K},\qquad
A_T=1+\Lambda_TT.
$$

On $[t_-,t_+]$ the logarithmic decay rate in PFp25 is at most
$\Lambda_T$. Persistence forward from $t$ bounds the future average
below by $e^{-\Lambda_T\varepsilon t}k(t)$; persistence forward from
a past time bounds the past average above by
$e^{\Lambda_T\varepsilon t}k(t)$. Hence

$$
\begin{aligned}
k(t)&\le e^{\Lambda_T\varepsilon t}
 \frac{\mathscr I(t_+)-\mathscr I(t)}{\varepsilon t},\\
k(t)&\ge e^{-\Lambda_T\varepsilon t}
 \frac{\mathscr I(t)-\mathscr I(t_-)}{\varepsilon t}.
\end{aligned}
\tag{PFp26}
$$

Write $P(t)=v-F''(t)$. PFp17 and positivity give

$$
\begin{aligned}
\mathscr I(t_+)-\mathscr I(t)
&\le P(t_+)-P(t)+Kt^2E_T,\\
\mathscr I(t)-\mathscr I(t_-)
&\ge P(t)-P(t_-)-Kt^2E_T.
\end{aligned}
$$

The defect at $t_+$ or at $t_-$ need not be bounded here: its sign is
favorable. PFp14 bounds either average of $\psi=P'$ away from
$\psi(t)$ by $K\varepsilon t/2$, while $0\le\psi(t)\le Kt$.
Substitute these facts in PFp26. An explicit sufficient bound is

$$
\boxed{
\sup_{0<t\le T}\frac{|k(t)-\psi(t)|}{Kt}
\le 2e^{\Lambda_TT\varepsilon}
       \left(A_T\varepsilon+\frac{E_T}{\varepsilon}\right).
}
\tag{PFp27}
$$

For example, when $A_TE_T\to0$, choose
$\varepsilon=\sqrt{E_T/A_T}$ (eventually at most $1/2$).
The right side is $O(\sqrt{A_TE_T})$. In the original critical
family $MW\le A_f$, so the useful growing-window condition is

$$
\boxed{
(1+T_R^2)\left(M_RT_R+\frac{M_R^2}{B_R}\right)\longrightarrow0.
}
\tag{PFp28}
$$

Under PFp28,
$\sup_{0<t\le T_R}|k_R(t)-\psi_R(t)|/(B_Rt)\to0$.
It holds on every fixed window, on any critical branch. If in addition
$b_RT_R^2\to0$, then $k_R(t)/(B_Rt)\to1$ uniformly on that window.
In particular $B_R\to0$ suffices for this last conclusion on fixed
windows. For growing density windows the conditions PFp28 are
additional; the cumulative result PFp21 does not require them.

Thus the sum of the scalar denominator and record-law costs left in
UP35 is paid for the ordinary rate on these windows. This deduction
alone does not estimate the two UP35 terms separately. The concurrent
OA43--OA44 does pay each weighted term on fixed windows; combining
PFp27 with the posterior estimates in Section 9 below gives that same
individual closure. Neither result asserts that the response-weighted
full records converge in total variation.

## 8. Quantiles, iid prefixes, and the remaining upper-capture gap

Let $\tau_R^{\rm mag}(q)$ and $\tau_R^{\rm pure}(q)$ be the quantiles
of $P_R$ and $\widehat I_R$. If $d_R$ denotes the right side of PFp24,
the standard CDF comparison gives, for $d_R<q<1-d_R$,

$$
\tau_R^{\rm mag}(q-d_R)
\le\tau_R^{\rm pure}(q)
\le\tau_R^{\rm mag}(q+d_R).
\tag{PFp29}
$$

The inequalities retain the $q\pm d_R$ shift. No uniform lower bound
on the magnetic density near a selected quantile is assumed.

The tighter pre-existing fixed-quantile upper scale should also be
recorded correctly. CR19--CR22 already imply, for each fixed
$\delta>0$ and sufficiently large $R$,

$$
P_R(W_R\eta_R/\delta)\ge1-\delta.
$$

The old IP factor-two CDF comparison therefore already yielded a
$C_qW_R\eta_R$ upper bound for each fixed pure-response quantile.
The coarser $W_R\sqrt{\eta_R}$ scale was a convenient almost-full-mass
horizon. PFp18 sharpens the comparison at the fixed-quantile scale:

$$
\mathscr I_R(W_R\eta_R/\delta)
\ge1-\delta-7A_f\eta_R/\delta
\tag{PFp30}
$$

for sufficiently large $R$. This removes the old constant time dilation;
it still leaves a gap between $B_R^{-1/2}$ and $W_R\eta_R$.

The iid formulation keeps the same original labels $w_i/W$. If
$I_N$ is the expected pure response through $N$ iid visits, then
$\mathscr I(t)=E I_{\operatorname{Pois}(Wt)}$ exactly. For
$0<\varepsilon\le1/2$, Chernoff's inequality and $0\le I_n\le v$
give, with a universal $c>0$,

$$
\begin{aligned}
I_N&\le
 \frac{\mathscr I((1+\varepsilon)N/W)}
      {1-e^{-c\varepsilon^2N}},\\
I_N&\ge\mathscr I((1-\varepsilon)N/W)
                 -v e^{-c\varepsilon^2N}.
\end{aligned}
\tag{PFp31}
$$

For example PFp18, PFp14, and PFp31 show that whenever
$t_R=N_R/W_R$, $N_R\to\infty$, and $M_Rt_R\to0$,

$$
I_{R,N_R}-P_R(t_R)\longrightarrow0.
\tag{PFp32}
$$

Choose $\varepsilon_R=N_R^{-1/4}$; the magnetic CDF shift is at most
$(3/2)|\log(1\pm\varepsilon_R)|$ and the Poisson tail vanishes.
In particular this applies to positive fixed multiples of the Binder
time and to the fixed-quantile upper scale. A relative comparison of
very small masses requires dividing the displayed Poisson error by
that mass; PFp32 is only an absolute statement. For fixed normalized
windows, the concurrent OA34--OA40 pays relative iid rates, including
bounded counts, using positive Poisson coefficients and response-weighted
tails. That separate argument avoids the absolute-tail division here.

Finally, [NF20--NF21](nonlinear-formation-clock.md) already compares
the complete quenched pure time law to $\widehat I_R$ in log-Lévy
distance. Combining that result with PFp24 replaces its annealed
reference by $P_R$: its horizontal factor $e^{\pm3\varepsilon_R}$
is unchanged and its vertical error increases from $3\varepsilon_R$
to $3\varepsilon_R+d_R$. This gives a quenched comparison to the
actual magnetic clock, with the same explicitly paid exceptional
probability as NF. It does not assume regularity of a fixed magnetic
quantile.

## 9. A separate actual-field-record denominator estimate

This section uses the **actual terminal-field posterior bridge** of
[UP9--UP16][UP], not the ordinary product record. Fix a terminal $t$.
At bridge time $s$ the posterior is $\mu_{A_s,t-s}$ and the predictable
arrival intensity is $w_jr_j$. Its generator is

$$
\mathcal L=-\partial_h+\sum_jw_jr_j\Delta_j.
$$

Each $m_i$ is a martingale. PFp7 and
$-\partial_h k_i=\sum_jw_jq_{ij}$ cancel the signed fourth term and
give

$$
\mathcal L k_i
=-\sum_jw_j\left[
 \frac{2d_jH_{ij}+C_{ij}k_j}{r_j}
 +\frac{2d_j^2C_{ij}}{r_j^2}\right]\le0.
\tag{PFp33}
$$

Thus every mixed third response $k_i$ is a positive supermartingale,
not only its fully contracted version in UP15. The product rule,
$\Delta_jm_i=C_{ij}/r_j$, and PFp4 imply

$$
\mathcal L(m_i k_i)
=m_i\mathcal L k_i+\sum_jw_jC_{ij}\Delta_jk_i
\le4\sum_jw_jC_{ij}d_id_j/r_j.
$$

Contract with $w_i$. Since $C_{ij}\le G_{ij}$ and $d_i,d_j\le M$,
the result is at most $4M^2v$. Initially
$m_i^{\mu_t}\le tc_i$ and $\sum_iw_ik_i^{\mu_t}=\psi(t)$.
At terminal time, with the exact actual record law denoted by $P_t$,

$$
\boxed{
E_{P_t}\sum_iw_i\frac{m_i k_i}{1+m_i}
\le tM\psi(t)+4vM^2t.
}
\tag{PFp34}
$$

Combining PFp34 with the already-proved leakage [UP30][UP] yields

$$
\boxed{
0\le\psi(t)-E_{P_t}K_0(A,0)
\le4Mt\psi(t)+6vM^2t.
}
\tag{PFp35}
$$

The bound has no $M^2t^3$ term. In any root window
$b_RT_R^2\le c<3/10$, UP31 bounds
$\psi_R(t)\ge(1-10c/3)B_Rt$. PFp35 therefore gives a relative
$O_c(M_RT_R+M_R^2/B_R)$ error throughout that window. This statement
concerns $P_t$ and its binary-conditioned response. Ordinary relative
rates follow instead from PFp27 under its displayed stronger window.

In particular, both individual UP35 errors are now paid on fixed
windows. For $L_t=dP_t/dQ_t^0$, its signed weighted law error is exactly
$\Delta_{\rm law}(t)=E_{Q_t^0}[(L_t-1)K_0]
=E_{P_t}K_0-k(t)$. Thus PFp27 and PFp35 give
$|\Delta_{\rm law}(t)|\le4Mt\psi(t)+6vM^2t+|k(t)-\psi(t)|
=o(B_Rt)$ uniformly for $0<t\le T$ after critical exhaustion.
PFp34 separately gives $\Delta_{\rm den}(t)=o(B_Rt)$.
This is the same fixed-window interface explicitly closed by concurrent
OA43--OA44, obtained here with the lower-fourth bound and the
characteristic argument. It still controls specified weighted scalar
expectations rather than the total variation of the complete records.

The same cancellation in PFp33 holds before contracting the three
observed source labels: the drift of
$-\kappa_{3,A,h}(\sigma_x,\sigma_y,\sigma_z)$ is a sum of negative
products of positive covariances and GHS third responses. Explicitly,
write $k_{abc}=-\kappa_{3,A,h}(\sigma_a,\sigma_b,\sigma_c)$. Then

$$
\mathcal L k_{abc}
=-\sum_jw_j\left[
 \frac{C_{aj}k_{bcj}+C_{bj}k_{acj}+C_{cj}k_{abj}}{r_j}
 +\frac{2C_{aj}C_{bj}C_{cj}}{r_j^2}
 \right]\le0.
$$

Consequently
the expected terminal conditional third-response tensor under $P_t$
is entrywise dominated by the initial actual-field tensor. Dividing
the terminal tensor by $1+m_z$ preserves this domination. PFp35 is
the total missing mass after contraction by $w_xw_yw_z$.
It therefore also pays the variation distance of these **source
projections**, or of their time-integrated source projections.
There is no canonical full-record lift of the initial magnetic tensor
in this argument, so no full-record domination or total-variation
claim is inferred.

## 10. Identifying the whole quenched clock in logarithmic Wasserstein distance

There is a stronger whole-time consequence for the total variance-loss
clock. This paragraph combines PFp18 with the already-paid tail and
quenched estimates; it does not strengthen a small response mass by
dividing an absolute error by that mass.

Work at variance one. Let $\bar\nu_R^v$ be the annealed total
variance-loss time probability from NF, with CDF
$L_R(t)=1-V_R^0(t)$, where $V_R^0(t)=E_{Q_t^0}v_A$.
Let $\Theta_R$ have the actual magnetic response CDF $P_R$.
The exact variance split gives

$$
L_R(t)=\mathscr I_R(t)+R_R^{\rm reg}(t),\qquad
0\le R_R^{\rm reg}(t)\le M_Rt.
$$

Consequently PFp18 implies

$$
|L_R(t)-P_R(t)|\le8M_Rt,\qquad M_Rt\le1/2.
\tag{PFp36}
$$

Put $T_R=W_R\sqrt{\eta_R}$. For large $R$, integrate PFp36 on
$(0,T_R]$ with $dt/t$ to obtain $8M_RT_R\le8A_f\sqrt{\eta_R}$.
For the remaining times, the inherited IP stochastic record comparison
gives $V_R^0(t)\le F_R''(t/2)$, so

$$
|L_R(t)-P_R(t)|
\le V_R^0(t)+F_R''(t)\le2F_R''(t/2).
$$

On $T_R\le t\le2W_R$, the physical field at $t/2$ is at most
$H_R$, hence CR19 gives $F_R''(t/2)\le2W_R\eta_R/t$.
On $t\ge2W_R$, monotonicity and the trivial bound
$F_R'(u)\le W_R$ give
$F_R''(t/2)\le\min\{\eta_R,2W_R/t\}$. The resulting tail integrals
are respectively at most $4\sqrt{\eta_R}$ and
$2\eta_R[\log(1/\eta_R)+1]$. The one-dimensional CDF formula for
$W_1$ on log time therefore proves

$$
\boxed{
\begin{aligned}
&W_1\!\left(\log_*\bar\nu_R^v,\,
                   \mathcal L(\log\Theta_R)\right)
 =\int_0^\infty |L_R(t)-P_R(t)|\,\frac{dt}{t}\\
&\hspace{12mm}\le(8A_f+4)\sqrt{\eta_R}
       +2\eta_R[\log(1/\eta_R)+1]
 =O_f(\sqrt{\eta_R}).
\end{aligned}
}
\tag{PFp37}
$$

The displayed bounds also verify the logarithmic integrability needed
for this formula. From the already-proved NF15, with
$\rho_R=\sqrt{M_R\log(e/M_R)}$ and the ordinary quenched total
variance-loss probability $\nu_{R,\omega}^v$, the triangle inequality
now identifies its deterministic reference:

$$
\boxed{
E_\omega W_1\!\left(\log_*\nu_{R,\omega}^v,\,
                         \mathcal L(\log\Theta_R)\right)
\le C_f[\rho_R+\sqrt{\eta_R}]\longrightarrow0.
}
\tag{PFp38}
$$

The same holds for the explicitly completed pure probability used in
NF27. Namely, if $N_{R,\omega}$ is the raw pure response time measure
and $r_{R,\omega}$ is the omitted regression mass, set
$\widetilde\nu_{R,\omega}=N_{R,\omega}+r_{R,\omega}\delta_{W_R}$.
Moving just the regression time measure to $W_R$ costs
$\int|\log(t/W_R)|\,R_{R,\omega}^{\rm reg}(dt)$.
NF26 bounds its expectation by
$C_f e_R^{\rm reg}\log(e/e_R^{\rm reg})$, where
$e_R^{\rm reg}=(2A_f+1)\eta_R$. Thus

$$
E_\omega W_1\!\left(\log_*\widetilde\nu_{R,\omega},\,
                         \mathcal L(\log\Theta_R)\right)
\le C_f\!\left[
 \rho_R+\sqrt{\eta_R}
 +e_R^{\rm reg}\log(e/e_R^{\rm reg})\right]\longrightarrow0.
\tag{PFp39}
$$

This completion is stated explicitly. It is not the random
normalization $N_{R,\omega}/N_{R,\omega}(1)$; its logarithmic
Wasserstein cost would require paying the time distribution of the
renormalized mass. For the latter law, the log-Lévy and quantile
comparison in Section 8 is what has been proved.

## 11. Provenance and limits of the advance

- [Lebowitz, *GHS and other Inequalities*, Commun. Math. Phys. 35
  (1974), 87--92][Leb], equation (2.5b), printed p. 89, and its
  duplicate-support proof (2.11)--(2.13), printed p. 90, are the
  primary input for PFp4--PFp5. The PDF page containing (2.5b) was
  inspected directly. The theorem's nonnegative-field scope and the
  extension to repeated marks are retained above. Equations (2.3)
  and (2.5a), used previously for the upper fourth-cumulant side,
  are not substituted for this lower bound.
- [SY](pin-synergy-scale.md), [FP](pin-forcing-persistence.md), and
  [PM](pin-production-measure.md) supply the exact binary pin
  calculus, the original ordinary response definition, and PM20's
  already-paid persistence. PFp7 is its mixed uncontracted derivative;
  PFp8--PFp18 are the new denominator and positive-triangle argument.
- [UP][UP] was read in full at
  `83b55f921701dceb94bec7b2797b804cd2b8f675`, blob
  `75a327cbda4c6e8bb0407df9a2817df176158f40`.
  Its UP13--UP17 posterior response supermartingale, UP20 ordinary
  rate upper bound, and UP30--UP35 relative-profile scope are credited.
  PFp33--PFp35 extend its denominator payment; the ordinary scalar
  rate closure PFp27 uses a different, cumulative comparison.
- [OA][OA] was read in full during publication refresh at
  `d114c32127d690f96d907e514caf86b5c4925922`, blob
  `95d605e3d036ccf22b01aa50305e7b2de91ecd0a`.
  OA11--OA12 is the same positive ordinary variance triangle as PFp12;
  OA4 and PFp28 overlap on fixed-window Poisson rates. OA34--OA40
  additionally pays all fixed-window iid counts, and OA43--OA44 pays
  the two individual UP35 weighted errors. These concurrent results
  are credited, rather than kept as open fixed-window gaps. OA25's
  horizon cost includes $e^{vT^2/2}$; PFp17--PFp24 and PFp36--PFp39
  add the polynomial characteristic, Binder-time, whole-time and
  quenched logarithmic-clock comparisons. None is a full-record TV
  comparison or a positive-amplitude theorem.
- [IC][IC] was read in full at
  `0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12`, blob
  `bc66502308ed2e17df9e221a6c7f584b46122054`.
  IC11--IC12 identify the exact initial nonlinear slope, and
  IC23--IC25 pay the microscopic $Wt\to0$ scalar and four-mark
  profiles. The present growing-time statements do not replace the
  microscopic four-mark law by a one-arrival law at later times.
- [PE](pin-evolution.md), [CR](crossover-response.md),
  [IP](independent-pin-flow.md), and
  [NF](nonlinear-formation-clock.md) supply PFp19, the magnetic-tail
  estimate, the global regression budget, and the already-paid
  quenched formation-law comparison. No numerical example or extra
  validation of those unchanged results was needed.

The ordinary formation curve is now tied to the actual magnetic curve
without a fixed time dilation, including the Binder time itself.
What remains is an upper-capture input for that magnetic curve at
$C/\sqrt{B_R}$, or a positive Binder amplitude. The variance-weighted
zero spectrum in CR remains relevant; neither PFp22 nor PFp24 collapses
it to its Binder moment. The original conformal-limit proposition
therefore remains open.

[Leb]: https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf
[UP]: https://github.com/TheorySwampland/ising-model-cache/blob/83b55f921701dceb94bec7b2797b804cd2b8f675/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/relative-pin-profile.md
[IC]: https://github.com/TheorySwampland/ising-model-cache/blob/0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/initial-response-clocks.md
[OA]: https://github.com/TheorySwampland/ising-model-cache/blob/d114c32127d690f96d907e514caf86b5c4925922/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/ordinary-pin-asymptotics.md
