# Algebraic growing windows for the original ordinary pin response

Date: 2026-10-29, America/Los_Angeles. Twelfth exploration batch.
Starting main: 40a552f42f1e9cab3f39244c310d57bcc18f3796.
The research lead read the root guide and complete unit entry.
Other units remain read-only. These are author derivations,
without independent review, formal certification, or a
literature-priority claim.

## 1. Result and the scale that is actually paid

Keep the original critical free nearest-neighbor Ising state,
the fixed nonzero nonnegative compact smooth source, and its
variance-one normalization from OA:
\[
 \begin{gathered}
 X_R=\sum_iw_{R,i}\sigma_i,\qquad
 F_R(t)=\log\mu e^{tX_R},\qquad
 \mathfrak B_R=-\kappa_4(X_R),\\
 W_R=\sum_iw_{R,i},\qquad
 M_R=\max_i\mu(X_R\sigma_i),\qquad
 \varepsilon_R=M_R^2/\mathfrak B_R .
 \end{gathered}
 \tag{GP1}
\]
The ordinary Poisson clocks still have rates \(w_{R,i}\);
the iid locations still have law \(w_{R,i}/W_R\). The
nonlinear rates \(r_R(t)\), \(k_{R,n}\), and cumulative
budgets \(\mathscr I_R^0(t)\), \(\mathscr I_R(N)\) are
exactly OA2, including repeated visits and their zero
increments.

Let \(T_R\ge1\) tend to infinity and satisfy
\[
 \boxed{\qquad
       M_RT_R^5\longrightarrow0,\qquad
       \varepsilon_RT_R^4\longrightarrow0 .
 \qquad}
 \tag{GP2}
\]
Then the fixed-window comparison of OA extends to
\[
 \boxed{\begin{aligned}
 \sup_{0<t\le T_R}
  \frac{|\,\mathscr I_R^0(t)-[1-F_R''(t)]\,|}
       {\mathfrak B_Rt^2}&\longrightarrow0,\\
 \sup_{0<t\le T_R}
  \frac{|\,r_R(t)+F_R'''(t)\,|}
       {\mathfrak B_Rt}&\longrightarrow0,\\
 \sup_{1\le n\le\lfloor T_RW_R\rfloor}
  \frac{|\,k_{R,n}+F_R'''(n/W_R)\,|}
       {\mathfrak B_Rn/W_R}&\longrightarrow0 .
 \end{aligned}}
 \tag{GP3}
\]
Thus any diverging
\[
       T_R=o\!\left(
          \min\{M_R^{-1/5},
                    (\mathfrak B_R/M_R^2)^{1/4}\}\right)
 \tag{GP4}
\]
is admissible. Both quantities inside the minimum diverge
by the adopted original-source estimates. This is an
algebraic window in the actual source parameters, rather
than the logarithmic window obtained by inserting \(T_R\)
into OA25's \(e^{T_R^2/2}\) budget.

The result compares with the actual magnetic response,
which need not be linear on a growing interval. If in
addition \(b_RT_R^2\to0\), where \(b_R\) is the largest
inverse squared Lee--Yang zero parameter, the ordinary
first-order profiles are linear throughout this interval;
the exact ranges are given in Section 8.

Two new finite ingredients pay the extension:

* a direct ordinary residual-field generator inequality,
  controlled by the small quadratic posterior mean
  \(\sum_iw_im_i^2\), followed by an ordinary-history
  concentration estimate;
* a polynomial upper bound for ordinary response rates,
  also with a fixed initial nonnegative field, which
  pays response-weighted Poisson tails at growing times.

No positive Binder floor is proved. The natural growing
nonlinear time is not automatically contained in (GP2).
Section 8 states explicitly the additional estimates
that would put a Lee--Yang root clock in the new window.

## 2. Finite notation and the compensated fourth-cumulant input

Start with a finite free zero-field ferromagnetic pair
Ising graph and a nonnegative finite source. Retain
\[
 \begin{gathered}
 X=\sum_iw_i\sigma_i,\quad v=\mu X^2>0,\quad
 K=-\kappa_4(X)>0,\quad F(t)=\log\mu e^{tX},\\
 c_i=\mu(X\sigma_i),\quad M=\max_i c_i,\quad
 W=\sum_iw_i,\quad
 \alpha=\sum_iw_ic_i^2\le Mv,\quad
 \omega=\sum_{ij}w_iw_jG_{ij}^2 .
 \end{gathered}
 \tag{GP5}
\]
The new parameter \(\omega\) is a weighted two-point square
sum; it is not the Binder cumulant. All source coefficients
remain the original ones.

For the actual conditional law with plus pins \(A\) and
residual field \(\theta w\), use OA7's notation:
\[
 \begin{gathered}
 m=E_{A,\theta}X,\quad m_i=E_{A,\theta}\sigma_i,\quad
 V=\operatorname{Var}_{A,\theta}X,\quad a_i=1+m_i,\\
 C_{ij}=\operatorname{Cov}_{A,\theta}(\sigma_i,\sigma_j),
 \quad d_i=\operatorname{Cov}_{A,\theta}(X,\sigma_i),\\
 k_i=-\kappa_{3,A,\theta}(X,X,\sigma_i),\quad
 H_{ij}=-\kappa_{3,A,\theta}(X,\sigma_i,\sigma_j),\\
 q_{ij}=\kappa_{4,A,\theta}(X,X,\sigma_i,\sigma_j),\\
 \mathfrak k=\sum_iw_i k_i,\quad
 \mathcal K=\sum_iw_i k_i/a_i,\quad
 z=\sum_iw_im_i k_i,\quad S_2=\sum_iw_im_i^2 .
 \end{gathered}
 \tag{GP6}
\]
FKG/GHS gives \(C,d,k,H\ge0\), \(C_{ij}\le G_{ij}\),
\(d_i\le c_i\le M\), and \(V\le v\).
The compensated fourth-cumulant inequalities of
FP24--FP25 and PM25 are
\[
 \boxed{\quad
 0\le\Pi_{ij}:=-q_{ij}+m_i k_j+m_j k_i
       \le2d_id_j+2m(d_im_j+d_jm_i).
 \quad}
 \tag{GP7}
\]
The first inequality is essential here; OA used only the
upper side. For a residual nonnegative field, realize
\(\theta w\) by finite nonnegative ghost couplings in
addition to the hard-pin couplings. The same zero-field
fixed-pair PSD statement applied to \(X-m\sigma_g\)
gives the first inequality, and the nonnegative-source
ghost pairing bound gives the second. Taking the pin
couplings to infinity preserves both. No sign is
assigned to \(q_{ij}\) itself.

The adopted physical derivative bounds, in the original
zero-field source normalization, are
\[
 0\le g(t):=-F'''(t)\le Kt,\qquad
 |g'(t)|\le K,\qquad F'(t)\le vt .
 \tag{GP8}
\]
They are OA30 and GHS. Repeated and already pinned slots
retain the same formulas.

## 3. A direct generator under ordinary input

Fix a horizon \(t\), run ordinary Poisson pins until
time \(s\le t\), and evaluate the conditional state at
\(\theta=t-s\). Its generator is
\(\mathcal L_0=-\partial_\theta+\mathcal G_0\), with
\(\mathcal G_0h=\sum_jw_j[h(A+j)-h(A)]\).
This is the ordinary residual-field interpolation,
not the actual field-selected record.

For convenience put
\[
 B_{ij}=
 \frac{k_jC_{ij}+2H_{ij}d_j}{a_j^2}
       +\frac{2d_j^2C_{ij}}{a_j^3}\ge0 .
 \]
The exact mixed hard-pin update OA14 gives
\[
 \begin{split}
 \Delta_jk_i&=-q_{ij}/a_j-B_{ij},\qquad
 \Delta_jm_i=C_{ij}/a_j,\\
 \mathcal L_0 k_i&=
       \sum_jw_j(m_jq_{ij}/a_j-B_{ij}),\\
 \mathcal L_0m_i&=-\sum_jw_jm_jC_{ij}/a_j\le0 .
 \end{split}
 \tag{GP9}
\]
In particular the ordinary residual-field means are
supermartingales. For the source mean,
\[
 \mathcal L_0 m^2
   =2m\mathcal L_0m+\sum_jw_j(d_j/a_j)^2
       \le\alpha ,
 \qquad
 E_{Q_s^0}m(A,t-s)^2\le v^2t^2+s\alpha .
 \tag{GP10}
\]
This pays the mean-square bound directly under the
ordinary law, with no Radon--Nikodym factor.

Apply the jump product rule to \(m_i k_i\). The exact
formula is
\[
 \begin{split}
 \mathcal L_0(m_i k_i)
 =\sum_jw_j\bigg[
 &\left(\frac{m_im_j}{a_j}
                    -\frac{C_{ij}}{a_j^2}\right)q_{ij}
       -\frac{k_im_jC_{ij}}{a_j}\\
 &-m_iB_{ij}-\frac{C_{ij}B_{ij}}{a_j}\bigg].
 \end{split}
 \tag{GP11}
\]
Use \(q_{ij}\le m_i k_j+m_j k_i\), from the lower
side of (GP7), on the first positive coefficient of
\(q_{ij}\). Use \(-q_{ij}\le\Pi_{ij}\) on its negative
coefficient. The last three terms are nonpositive.
After multiplying by \(w_i\) and summing, the first
two mean contractions are each at most \(S_2z\).
The original overlap contraction from OA17/PM29 gives
\(\sum_{ij}w_iw_jG_{ij}\Pi_{ij}
 \le2M^2(v+2m^2)\).
Therefore
\[
 \boxed{\qquad
        \mathcal L_0z
            \le2S_2z+2M^2(v+2m^2).
 \qquad}
 \tag{GP12}
\]
The potentially large global mean appears only in the
additive \(M^2\) term. The multiplicative cost is the
quadratic local mean \(S_2\), which will be small on
typical ordinary histories.

Set \(A_s^\star=\int_0^s2S_2(A_u,t-u)\,du\).
The integrating factor is adapted, continuous and
nonincreasing. Dynkin's formula, (GP10), and (GP12)
give
\[
 \begin{split}
 E_{Q_s^0}\!\left[e^{-A_s^\star}z(A_s,t-s)\right]
 &\le tM g(t)
       +2M^2[(v+2v^2t^2)s+\alpha s^2]\\
 &\le KMt^2+
       2M^2[(v+2v^2t^2)s+\alpha s^2].
 \end{split}
 \tag{GP13}
\]
The initial bound uses \(m_i(\varnothing,t)\le tc_i\).
The exponential is retained until its ordinary-history
cost is paid below.

TG5's ghost three-point bound gives \(k_i\le2m_iV\).
Consequently the deterministic bound
\[
                         0\le z\le2vS_2\le2vW
 \tag{GP14}
\]
is available for the exceptional histories. This bound
does not require a comparison between different record
laws.

## 4. Concentration of the quadratic posterior mean

Here all means are evaluated with no residual field.
For \(A_t\) distributed according to the ordinary
product pin law, put
\[
                         Z_t=S_2(A_t,0)=\sum_iw_i(m_i^{A_t})^2 .
 \tag{GP15}
\]
The exact pin influence satisfies
\(0\le m_i^{A+j}-m_i^A\le G_{ij}\).
The mean and product-law variance bounds, also used
in PM26, imply
\[
 E m_i^{A_t}\le tc_i,\qquad
 \operatorname{Var}_{Q_t^0}m_i^{A_t}
          \le t\sum_jw_jG_{ij}^2,\qquad
                      E Z_t\le t^2\alpha+t\omega .
 \tag{GP16}
\]
For completeness, reveal the independent Bernoulli
coordinates with probabilities \(p_j=1-e^{-tw_j}\).
The same-coordinate martingale contribution to the
variance of \(m_i\) is at most
\(p_j(1-p_j)G_{ij}^2\). Sum it and use
\(p_j\le tw_j\). No independence of the posterior
spin means is asserted.

Adding a pin \(j\) changes \(Z_t\), as a deterministic
function of its set argument, by at most
\[
 \begin{split}
 0\le S_2(A+j,0)-S_2(A,0)
 &\le\sum_iw_i(2G_{ij}+G_{ij}^2)\\
 &\le3c_j\le3M .
 \end{split}
 \tag{GP17}
\]
The Doob martingale for \(Z_t\) therefore has increment
bound \(3M\) and total conditional variance at most
\(9\sum_jp_jc_j^2\le9t\alpha\).
The elementary centered exponential inequality
for an increment \(D\), \(|D|\le3M\), yields
\[
 E e^{\lambda(Z_t-EZ_t)}
       \le\exp\!\left(
           \frac{9t\alpha\,\lambda^2}{2(1-\lambda M)}
                 \right),\qquad0\le\lambda<1/M .
 \tag{GP18}
\]
One can prove this directly by expanding the exponential:
\(n!\ge2\cdot3^{n-2}\) for \(n\ge2\) bounds the
terms after the canceled first moment; condition on
successive martingale stages and multiply.
Chernoff's inequality then gives the convenient bound
\[
 \boxed{\quad
 P\{Z_t>t^2\alpha+t\omega
              +\sqrt{18t\alpha x}+2Mx\}\le e^{-x},
                  \qquad x>0 .
 \quad}
 \tag{GP19}
\]

Monotonicity in the pin set, followed by the GHS field
comparison, gives for \(u\le s\le t\)
\[
 m_i(A_u,t-u)\le m_i(A_t,0)+tc_i.
 \]
Thus the entire integrating factor is bounded by the
one terminal ordinary statistic:
\[
 A_s^\star\le4tZ_t+4t^3\alpha .
 \tag{GP20}
\]
Define
\[
 \boxed{\quad
 U_H(t,x)=8\alpha t^3+4\omega t^2
          +12\sqrt2\,\sqrt{\alpha t^3x}+8Mtx .
 \quad}
 \tag{GP21}
\]
Equations (GP19)--(GP20) prove
\(P\{\sup_{s\le t}A_s^\star>U_H(t,x)\}\le e^{-x}\).
This is a statement on the actual ordinary input.
The eventual choice of \(x\) will pay the exceptional
history contribution relative to the actual Binder
mass.

## 5. Polynomial finite budgets replace the density loss

### 5.1 The denominator part of the ordinary variance balance

Split the expectation in (GP13) according to the event
in (GP21), and use (GP14) on its complement. For every
\(0\le s\le t\),
\[
 \begin{split}
 E_{Q_s^0}z(A_s,t-s)
 \le{}&e^{U_H(t,x)}
       \{KMt^2+2M^2[(v+2v^2t^2)s+\alpha s^2]\}\\
      &+2vW e^{-x}.
 \end{split}
 \tag{GP22}
\]
The event uses the extension of the same ordinary
history to time \(t\); its failure probability remains
the one in (GP19) for every prefix.

Retain OA11's exact nonnegative decomposition
\(\mathscr I_H^0(t)=v-F''(t)-D(t)-E(t)\).
Its denominator integrand is
\(\mathfrak f=\mathfrak k-\mathcal K\le z\).
Integrating (GP22) gives
\[
 \boxed{\begin{split}
 D(t)\le{}&e^{U_H(t,x)}
       [KMt^3+M^2(v+2v^2t^2)t^2
                             +\tfrac23M^2\alpha t^3]\\
       &+2vWt e^{-x}.
 \end{split}}
 \tag{GP23}
\]
The exponential cost now depends on the quadratic
mean and its concentration, not on \(vt^2/2\).

### 5.2 A polynomial rate upper with an initial field

Fix a nonnegative initial field \(\theta w\), and run
ordinary pins for time \(s\), without decreasing that
field. Put
\[
 r_\theta(s)=E_{Q_s^0}\mathcal K(A,\theta),\qquad
 I_\theta(s)=\int_0^sr_\theta(u)\,du .
 \]
The same exact positive balance as OA11, now with
baseline \(\mu_\theta\), gives
\[
 I_\theta(s)\le F''(\theta)-F''(\theta+s)
                    \le K(\theta s+s^2/2).
 \tag{GP24}
\]
Only the balance's positivity is used for this
baseline; its fourth cumulant need not have a prescribed
sign. The last inequality integrates the original
bound \(g(u)\le Ku\).

The compensated generator FP29 remains valid with
this fixed nonnegative field. Along a path with \(N_s\)
visits, \(m_{A_s,\theta}\le F'(\theta)+MN_s\).
The exact Poisson Mecke identity then gives
\[
 (1+2Ms)r_\theta'(s)
       \ge-(2F'(\theta)+2MWs+4M)r_\theta(s).
 \tag{GP25}
\]
This is the same ordinary input calculation as PM21,
with the initial posterior mean retained.

Set \(u=\theta+s>0\), \(a=v+MW\), and choose
\[
                         h=\frac{u}{4(1+au^2+Mu)}\le u/4 .
 \tag{GP26}
\]
On \([s,s+h]\), the negative logarithmic rate bound
in (GP25), after dropping its denominator, is at most
\(4au+4M\). Its integral is at most one.
Persistence and (GP24) therefore give
\[
 \begin{split}
 r_\theta(s)
 &\le\frac e h[I_\theta(s+h)-I_\theta(s)]\\
 &\le\frac{eK}{h}(s+h)(u+h)
 \le C_*Ku[1+(v+MW)u^2+Mu],\qquad C_*=7e .
 \end{split}
 \tag{GP27}
\]
At \(u=0\) the rate is zero. This upper bound holds
at every time in every finite model under discussion.
In the critical variance-one family it becomes
\(r_\theta(s)\le C_f\mathfrak B_R(\theta+s)
[1+(\theta+s)^2]\), with a constant independent
of the time horizon.

### 5.3 The regression part and the complete finite comparison

OA12 has \(A_1\le M\mathfrak k\), \(A_2\le vM^2\),
and \(\mathfrak k\le2\mathcal K\).
Use (GP27) with \(u=s+\theta\) in its triangular
integral. The slice at \(u\) has length \(u\), so
\[
 \boxed{\quad
 E(t)\le
 4C_*KM\left[\frac{t^3}{3}
          +\frac{(v+MW)t^5}{5}+\frac{Mt^4}{4}\right]
             +vM^2t^2 .
 \quad}
 \tag{GP28}
\]
Combining this with (GP23) yields the explicit
finite-model inequality
\[
 \boxed{\begin{split}
 0\le\frac{v-F''(t)-\mathscr I_H^0(t)}{Kt^2}
 \le{}&
 e^{U_H(t,x)}
   \left[Mt+\frac{M^2}{K}
              (v+2v^2t^2+\tfrac23\alpha t)\right]\\
 &+4C_*M\left[\frac t3+
         \frac{(v+MW)t^3}{5}+\frac{Mt^2}{4}\right]
       +\frac{vM^2}{K}
       +\frac{2vW e^{-x}}{Kt}.
 \end{split}}
 \tag{GP29}
\]
It is valid for every \(t,x>0\). At very small \(t\)
one can use OA26 instead of the last exceptional-history
term. This is exactly how the uniform critical conclusion
below is stated; no singular small-time remainder is
silently differentiated.

## 6. Actual critical growing windows

For each \(R\), first keep its original infinite-state
source coefficients and exhaust by finite free outer
boxes. All conditional moments and the parameters in
(GP29) converge, as in OA Section 6. The clock \(t\)
and tail parameter \(x\) are fixed in this exhaustion.
Only afterwards may they grow with \(R\).

The adopted original-source estimates are
\[
 \begin{gathered}
 M_R\to0,\quad W_R\to\infty,\quad
 1\le M_RW_R\le A_f,\quad
 \alpha_R\le M_R,\quad
 \varepsilon_R=M_R^2/\mathfrak B_R\to0,\\
 \mathfrak B_RW_R^2\eta_R^2\ge3/8,\qquad
 0<\eta_R\le1 .
 \end{gathered}
 \tag{GP30}
\]
They are PM13 and OA27, with
\(\eta_R=m_c(W_R\|w_R\|_\infty)\).
In particular \(\mathfrak B_R\ge3/(8W_R^2)\).
This lower bound is used only to pay exceptional
histories; it is not a positive scale-uniform Binder
floor.

The auxiliary overlap budget has a useful unconditional
rate. For the fixed smooth compact profile,
\(\|w_R\|_\infty\le C_fW_R/R^3\). Its support has
diameter \(O_f(R)\). The original bubble bound
\(B_R^{\rm bub}\le CR\) and the source variance
comparison \(W_R^2\asymp_fR^3/\chi_R\) give
\[
 \omega_R\le C_f W_R^2/R^2 .
 \]
The previously established \(\chi_R\ge cR^{4/3}\)
implies \(W_R\le C_fR^{5/6}\), so
\[
 \boxed{\qquad
       \omega_R\le C_fW_R^{-2/5}
                    \le C_fM_R^{2/5}.
 \qquad}
 \tag{GP31}
\]
These are original critical spatial bounds. No
two-point exponent or Binder amplitude has been
inserted.

For \(T\ge1\) choose \(x_R=8\log(e+W_R)\), and let
\(U_R(T)=U_H(T,x_R)\) at the infinite-state parameters.
Then
\[
 U_R(T)\le C_f[
   M_RT^3+\omega_RT^2+
       \sqrt{M_RT^3\log(e+W_R)}
                       +M_RT\log(e+W_R)] .
 \tag{GP32}
\]
Use (GP29) for \(1\le t\le T\) and OA26 for
\(0<t\le1\). The exceptional-history term is at most
\(C_fW_R^{-5}\), by (GP30). Therefore, with
\[
 d_R(T)=\sup_{0<t\le T}
   \frac{1-F_R''(t)-\mathscr I_R^0(t)}
                 {\mathfrak B_Rt^2},
 \]
one has
\[
 \boxed{\qquad
 0\le d_R(T)\le
  C_f e^{U_R(T)}
       [M_RT^3+\varepsilon_RT^2]+C_fW_R^{-5}.
 \qquad}
 \tag{GP33}
\]
This is the convenient uniform finite budget.

The cumulative comparison alone thus holds on the
larger class of windows satisfying
\[
 M_RT_R^3\log(e+W_R)\to0,\qquad
 \omega_RT_R^2\to0,\qquad
 \varepsilon_RT_R^2\to0 .
 \tag{GP34}
\]
The actual \(\omega_R\) may be used here; replacing it
by its worst-case bound is unnecessary.

For pointwise rates, retain OA32's forward and backward
averages. PM21 gives a persistence cost at most
\(C_f\rho T^2\) on a relative interval of length
\(\rho t\), \(0<t\le T\), \(0<\rho\le1/2\).
Since \(g_R=-F_R'''\) is \(\mathfrak B_R\)-Lipschitz,
\[
 \begin{split}
 e_R(T)&:=
  \sup_{0<t\le T}
       \frac{|r_R(t)-g_R(t)|}{\mathfrak B_Rt}\\
 &\le e^{C_f\rho T^2}-1+
        e^{C_f\rho T^2}
             \left(\frac{\rho}{2}
                          +\frac{d_R(2T)}{\rho}\right).
 \end{split}
 \tag{GP35}
\]
If \(T^2d_R(2T)\to0\), choose
\(\rho=\sqrt{d_R(2T)}/T\), with a harmless cap
at \(1/2\). Eventually
\[
                         e_R(T)\le C_fT\sqrt{d_R(2T)} .
 \tag{GP36}
\]

The assumptions (GP2) imply all of these conditions.
Indeed \(\omega_RT_R^2\le C_f(M_RT_R^5)^{2/5}\to0\).
Also \(M_R\asymp_fW_R^{-1}\), so
\[
 M_RT_R^3\log(e+W_R)
   =(M_RT_R^5)^{3/5}
          M_R^{2/5}\log(e+W_R)\longrightarrow0 .
 \]
Thus \(U_R(4T_R)\to0\), and (GP33) yields
\(T_R^2d_R(4T_R)\to0\).
This proves the first two lines of (GP3).
For example their nonexceptional pointwise rate budget
is of order
\(\sqrt{M_RT_R^5+\varepsilon_RT_R^4}\),
once \(U_R(4T_R)\le1\).

## 7. Every iid count on the growing interval

The counts \(1\le n\le W_R\) are already covered by
OA4 on the fixed window one. It remains to pay
\(W_R\le n\le T_RW_R\) uniformly, without an
unweighted tail divided by the Binder mass.

The exact discrete persistence OA37 gives, for counts
in a relative \(\rho\)-window around \(n\),
\[
 k_{R,b}\ge
  \exp\!\left[-\frac{2M_R}{W_R}
                       (b-a)(a+b+3)\right]k_{R,a},
                    \qquad a\le b .
 \tag{GP37}
\]
The exponent has size \(O_f(\rho T_R^2+M_RT_R)\).
The individual recurrence factors are at least \(1/2\)
when \(M_RT_R\) is sufficiently small.

For the upper bound compare to
\(L_+\sim{\rm Pois}((1+\rho)n)\), retaining
\(n\le L_+\le(1+2\rho)n\).
For the lower bound compare to
\(L_-\sim{\rm Pois}((1-\rho)n)\), retaining
\((1-2\rho)n\le L_-\le n\).
The exact response-weighted tail relation is
\[
 E_{{\rm Pois}(\lambda)}
       [k_{R,L};L\ge m]
 \le e^{\lambda'-\lambda}
       (\lambda/\lambda')^m
                   r_R(\lambda'/W_R),\qquad\lambda<\lambda'.
 \tag{GP38}
\]
For \(\lambda>\lambda'\), the same right side bounds
the tail \(L\le m\). Integer roundings only change
absolute constants when \(\rho n\) is large.

Choose \(\lambda'=n\) for the upper omitted tail
of \(L_-\), and \(\lambda'=(1-2\rho)n\) for its
lower omitted tail. The likelihood factors are at
most \(C e^{-c\rho^2n}\). The polynomial upper
(GP27), at \(\theta=0\), bounds the remaining rate
by \(C_f\mathfrak B_R(n/W_R)(1+T_R^2)\).
This is the additional role of (GP27): the old
exponential upper would impose a stronger and
unnecessary condition on the count tail.

Combining the retained intervals, persistence,
the \(\mathfrak B_R\)-Lipschitz bound on \(g_R\),
and the Poisson rate comparison gives, whenever
\(\rho T^2+M_RT\) is sufficiently small and
\(\rho^2W_R\) is sufficiently large,
\[
 \begin{split}
 \sup_{W_R\le n\le TW_R}
   \frac{|k_{R,n}-g_R(n/W_R)|}{\mathfrak B_Rn/W_R}
 \le C_f\big[
      e_R(2T)+\rho T^2+M_RT
                 +(1+T^2)e^{-c\rho^2W_R}\big].
 \end{split}
 \tag{GP39}
\]
The exponential probability in the upper comparison
appears only as a multiplicative denominator bounded
away from zero. Both omitted lower-comparison tails
are response-weighted through (GP38).

Take
\[
                        \rho_R=(T_RW_R^{1/4})^{-1}.
 \tag{GP40}
\]
Since \(M_RW_R\ge1\), (GP2) implies
\(T_R=o(W_R^{1/5})\).
Consequently
\(\rho_RT_R^2=T_R/W_R^{1/4}\to0\) and
\(\rho_R^2W_R=\sqrt{W_R}/T_R^2\) grows at least
as a positive power of \(W_R\), eventually.
Every term in (GP39) tends to zero. Combining it
with the unchanged OA4 result for \(n\le W_R\)
proves
\[
 \boxed{\quad
 \sup_{1\le n\le\lfloor T_RW_R\rfloor}
       \frac{|k_{R,n}+F_R'''(n/W_R)|}
                           {\mathfrak B_Rn/W_R}\to0 .
 \quad}
 \tag{GP41}
\]
No counts are discarded at the small end of the
interval.

## 8. Linear profiles and the natural-clock limitation

For the physical-source Lee--Yang parameters,
OA30 gives
\[
 0\le
 1-\frac{-F_R'''(t)}{\mathfrak B_Rt}
       \le\tfrac{10}{3}b_Rt^2,\qquad
               b_R\le\sqrt{\mathfrak B_R/12}.
 \tag{GP42}
\]
If (GP2) holds and \(b_RT_R^2\to0\), then
\[
 \boxed{\begin{gathered}
 r_R(t)=(1+o(1))\mathfrak B_Rt,\qquad
 \mathscr I_R^0(t)=(1+o(1))\mathfrak B_Rt^2/2,\\
 k_{R,n}=(1+o(1))\mathfrak B_Rn/W_R,\qquad
 \mathscr I_R(N)=(1+o(1))
          \frac{\mathfrak B_RN(N-1)}{2W_R^2}.
 \end{gathered}}
 \tag{GP43}
\]
The first line is uniform for \(0<t\le T_R\);
the iid rate is uniform for \(1\le n\le\lfloor T_RW_R\rfloor\);
the last statement is uniform for
\(2\le N\le\lfloor T_RW_R\rfloor+1\).
The factor \(N(N-1)\) preserves the exact zero first
nonlinear increment. A sufficient additional condition
is \(\sqrt{\mathfrak B_R}\,T_R^2\to0\).

For comparison, if \(b_R\to0\), a fixed multiple
of the Lee--Yang root clock \(T_R=c/\sqrt{b_R}\)
would satisfy the pointwise theorem if
\[
 \boxed{\qquad
 M_Rb_R^{-5/2}\to0,\qquad
 \frac{M_R^2}{\mathfrak B_R}\,b_R^{-2}\to0 .
 \qquad}
 \tag{GP44}
\]
These conditions are not consequences of the presently
adopted \(M_R^2/\mathfrak B_R\to0\).
For the cumulative comparison alone, the explicit
larger-window conditions (GP34) may instead be used.
The actual root-clock mass lower bounds already
established in RP retain their own provenance; this
note does not turn them into a positive fixed-time
Binder amplitude.

Thus the new conclusion is an algebraic growing-window
identification on the unchanged ordinary input, with
its finite exceptional-history and count-tail costs
paid. The natural nonlinear clock, the positive Binder
floor, fixed pure-power amplitude, and full conformal
limit remain separate research obligations.

## 9. Sources and author work record

* [OA](ordinary-pin-asymptotics.md), blob
  95d605e3d036ccf22b01aa50305e7b2de91ecd0a:
  the exact positive variance balance, mixed pin update,
  physical derivative bounds, fixed-window asymptotics,
  and response-weighted count identities.
  These unchanged results are adopted, not re-audited.
* [FP], FP21--FP30, read for the required compensated
  positivity and exact source slots: fixed-pair PSD
  permits the signed source only in its first two
  equal slots. The extension to an additional finite
  nonnegative residual field uses the same ghost graph.
* [PM], PM18--PM30, read for both sides of the
  compensated tensor bound, the original overlap
  contraction, ordinary Mecke identity, and
  independent-pin mean/variance estimates.
* [TG], TG5--TG16: the actual three-point ghost upper,
  the original smooth-source normalization, and
  source-variance comparison. No spatial response-selected
  law is substituted for ordinary input.
* [Replica overlap normalization](replica-overlap-normalization.md),
  RO13, and
  [Susceptibility history records](susceptibility-history-records.md):
  the actual bubble upper and all-radius susceptibility
  lower used in (GP31).

The new steps are the direct ordinary generator
(GP11)--(GP12), its small quadratic-mean integrating
factor, the product-history concentration payment,
the polynomial shifted-field rate upper, and their
algebraic growing-window consequences. The source
weights, pin denominators, full ordinary input and
repeated visits remain unchanged throughout.

A targeted author check used exact finite-spin
enumeration on three two-to-four-spin ferromagnetic
fixtures, all pin subsets, and residual fields
0, 0.2, and 0.7. Across 84 states the maximum residual
between the directly computed ordinary generator and
(GP11) was \(2.3\cdot10^{-16}\), with no violation
of (GP12). It checked only the new generator algebra.
The concentration and growing-window statements
are proved analytically above, not inferred from
these finite examples. Execution used
UV_CACHE_DIR=/tmp/unit6-uv-cache uv run --no-project python.

[FP]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-forcing-persistence.md
[PM]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-production-measure.md
[TG]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/three-source-response-geometry.md

## Thirteenth-batch continuation

[Natural pin time comparison](natural-pin-time-comparison.md),
NP8--NP11, integrates the shifted positive balance before bounding
the regression rate. Its finite error is
\(E(t)\le2M[F'(t)-tF''(t)]+vM^2t^2\le(2/3)KMt^3+vM^2t^2\).
Together with HR11's sharper weighted bubble, this improves the
three ordinary-law conclusions here to
\(MT^3\log(e+W)=O(1)\), \((M^2/K)T^4\to0\).
NP24--NP27 uses count-dependent windows and already-paid Poisson
rates for the response tails. NP28 records the strictly weaker
first requirement at the natural root clock; the remaining
original-parameter relation and Binder floor are still open.
The earlier proof and conditions above remain valid at their scope.
