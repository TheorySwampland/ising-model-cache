# An integrated ordinary pin comparison toward the natural clock

Date: 2026-10-29, America/Los_Angeles. Thirteenth exploration batch.
Starting main: `2b532354e5aa6f78bc9cc850e06634421e28062e`.
The research lead read the root guide and the complete unit entry;
the author read the complete entry and the dependency sections listed
below. Other units remain read-only. These are author derivations,
without independent review, formal certification, or a
literature-priority claim.

## 1. Result and the remaining natural-clock gap

Retain the original critical free nearest-neighbor Ising state and
the fixed nonzero nonnegative compact smooth source of OA and GP.
In its original variance-one normalization write
\[
 \begin{gathered}
 X_R=\sum_iw_{R,i}\sigma_i,\quad
 F_R(t)=\log\mu e^{tX_R},\quad
 K_R=\mathfrak B_R=-\kappa_4(X_R),\\
 W_R=\sum_iw_{R,i},\quad
 c_{R,i}=\mu(X_R\sigma_i),\quad
 M_R=\max_i c_{R,i},\quad
 \varepsilon_R=M_R^2/K_R .
 \end{gathered}
 \tag{NP1}
\]
The ordinary Poisson rates remain \(w_{R,i}\), and the iid
locations retain law \(w_{R,i}/W_R\). All nonlinear rates and
budgets are exactly OA2:
\[
 \begin{gathered}
 \mathcal K_R(A)=\sum_iw_{R,i}
   \frac{-\kappa_{3,\mu_A}(X_R,X_R,\sigma_i)}
        {1+\mu_A\sigma_i},\\
 r_R(t)=E_{Q_t^0}\mathcal K_R(A),\quad
 k_{R,n}=E_{\rm iid}\mathcal K_R(A_n),\quad
 \mathscr I_R^0(t)=\int_0^t r_R(s)\,ds .
 \end{gathered}
 \tag{NP2}
\]
Repeated visits, the pin denominators, and the zero nonlinear
increment before any pins are retained.

Let \(T_R\ge1\) tend to infinity. The new sufficient conditions are
\[
 \boxed{\qquad
 M_RT_R^3\log(e+W_R)=O(1),\qquad
 \varepsilon_RT_R^4\longrightarrow0 .
 \qquad}
 \tag{NP3}
\]
Then
\[
 \boxed{\begin{aligned}
 \sup_{0<t\le T_R}
  \frac{|\mathscr I_R^0(t)-[1-F_R''(t)]|}{K_Rt^2}
       &\longrightarrow0,\\
 \sup_{0<t\le T_R}
  \frac{|r_R(t)+F_R'''(t)|}{K_Rt}
       &\longrightarrow0,\\
 \sup_{1\le n\le\lfloor T_RW_R\rfloor}
  \frac{|k_{R,n}+F_R'''(n/W_R)|}{K_Rn/W_R}
       &\longrightarrow0 .
 \end{aligned}}
 \tag{NP4}
\]
In particular any diverging
\[
 T_R=o\!\left(
  \min\{[M_R\log(e+W_R)]^{-1/3},
                        (K_R/M_R^2)^{1/4}\}\right)
 \tag{NP5}
\]
is admissible. At the first scale, big-O is also allowed when
the second condition in (NP3) still holds. Both scales diverge
by the adopted original-source estimates. This improves GP's
\(M_RT_R^5\to0\) restriction to a cube-time budget with a
logarithmic concentration cost. The \(\varepsilon_RT_R^4\)
condition remains.

The new mechanism is an integrated estimate of the regression
error using the exact positive balance at each initial field.
It avoids GP27's pointwise polynomial rate upper inside the
time-field triangle. A sharper original bubble estimate prevents
the concentration cost from consuming the improved window.
Finally, an adaptive count comparison uses already obtained
Poisson rates to pay its response-weighted tails.

The comparison is with the actual physical magnetic response.
It is not a growing-time replacement of ordinary input by the
field-record law. Section 7 states explicitly which additional
relations would put the Lee--Yang root clock inside (NP3).
Those relations, a positive Binder floor, and the conformal
scaling-limit claim remain unproved.

## 2. A finite integrated regression estimate

Start on a finite free zero-field ferromagnetic pair Ising graph,
with a nonnegative finite source. Drop \(R\), put
\(v=\mu X^2>0\), \(K=-\kappa_4(X)>0\), and retain the same
weights after conditioning. For plus pins \(A\) and a
nonnegative field \(\theta w\), use
\[
 \begin{gathered}
 m=E_{A,\theta}X,\quad m_i=E_{A,\theta}\sigma_i,\quad
 a_i=1+m_i,\quad
 d_i=\operatorname{Cov}_{A,\theta}(X,\sigma_i),\\
 k_i=-\kappa_{3,A,\theta}(X,X,\sigma_i),\quad
 \mathcal K(A,\theta)=\sum_iw_i k_i/a_i,\\
 \alpha=\sum_iw_ic_i^2\le Mv,\quad
 \omega=\sum_{ij}w_iw_jG_{ij}^2 .
 \end{gathered}
 \tag{NP6}
\]
Here \(G_{ij}=\mu(\sigma_i\sigma_j)\) is the original
zero-field correlation. The adopted FKG/GHS bounds give
\(0\le d_i\le c_i\le M\), \(k_i\ge0\),
\(a_i\ge1\), and \(V=\operatorname{Var}_{A,\theta}X\le v\).
Already pinned slots have zero covariance and zero mixed
cumulants.

OA11--OA12 give the exact positive decomposition
\[
 \begin{aligned}
 \mathscr I_H^0(t)&=v-F''(t)-D(t)-E(t),\\
 D(t),E(t)&\ge0,\\
 E(t)&=2\int_{\substack{s,\theta\ge0\\s+\theta\le t}}
       E_{Q_s^0}(A_1+A_2)(A,\theta)\,d\theta\,ds,\\
 A_1&=\sum_iw_i\frac{d_i k_i}{a_i^2},\qquad
 A_2=\sum_iw_i\frac{d_i^3}{a_i^3}.
 \end{aligned}
 \tag{NP7}
\]
The first integrand has the direct bound
\[
 A_1\le M\mathcal K(A,\theta),\qquad
 A_2\le M^2\sum_iw_i d_i\le vM^2 .
 \tag{NP8}
\]
For each fixed initial field \(\theta w\), define
\[
 r_\theta(s)=E_{Q_s^0}\mathcal K(A,\theta),\qquad
 I_\theta(s)=\int_0^s r_\theta(u)\,du .
\]
The positive ordinary balance applied with baseline
\(\mu_\theta\) is GP24:
\[
 I_\theta(s)\le F''(\theta)-F''(\theta+s).
 \tag{NP9}
\]
Its proof uses nonnegative means, covariances and negative
third cumulants. It does not require the shifted baseline's
fourth cumulant to have a specified sign.

Integrate (NP9) before making any pointwise estimate of
\(r_\theta\). Tonelli applies because the integrands are
nonnegative. Switching the triangle in (NP7) gives
\[
 \begin{aligned}
 E(t)
 &\le2M\int_0^t I_\theta(t-\theta)\,d\theta+vM^2t^2\\
 &\le2M\int_0^t[F''(\theta)-F''(t)]\,d\theta+vM^2t^2\\
 &=2M[F'(t)-tF''(t)]+vM^2t^2\\
 &=2M\int_0^t u[-F'''(u)]\,du+vM^2t^2 .
 \end{aligned}
 \tag{NP10}
\]
Spin-flip symmetry gives \(F'(0)=0\). Using the physical
bound \(0\le-F'''(u)\le Ku\) from OA30, this proves the
finite inequality
\[
 \boxed{\qquad
 0\le E(t)\le\frac23 KMt^3+vM^2t^2,
                  \qquad t\ge0 .
 \qquad}
 \tag{NP11}
\]
The original response-weighted integral in (NP10) is stronger
than its polynomial consequence. In particular no exponential
density cost, nor the \(KMt^5\) term in GP28, occurs.

## 3. Retaining the actual response in the denominator budget

Adopt GP12--GP23's direct ordinary residual-field generator,
integrating factor and terminal-history concentration, without
re-proving them. Their parameters are those in (NP6), and
\[
 U_H(t,x)=8\alpha t^3+4\omega t^2
       +12\sqrt2\,\sqrt{\alpha t^3x}+8Mtx,
                   \qquad t,x>0 .
 \tag{NP12}
\]
There is a useful literal strengthening of GP23 when the
original physical quantities are retained. The initial source
mean is \(F'(t)\), and GP10's generator inequality gives
\[
 E_{Q_s^0}m(A,t-s)^2\le F'(t)^2+s\alpha .
\]
GP13's initial term before its last upper bound is
\(tM g(t)\), where \(g(t)=-F'''(t)\). In the same
integrating-factor argument, retain these two quantities
instead of replacing them by \(vt\) and \(Kt\).
The deterministic exceptional-history bound is still GP14,
and the same event with failure probability \(e^{-x}\) is
used. Integrating in \(s\) therefore gives
\[
 \boxed{\begin{aligned}
 D(t)\le{}&e^{U_H(t,x)}
  [Mt^2g(t)+M^2(v+2F'(t)^2)t^2
                               +\tfrac23M^2\alpha t^3]\\
          &+2vWt e^{-x} .
 \end{aligned}}
 \tag{NP13}
\]
Equations (NP10) and (NP13) are a finite comparison retaining
only ordinary histories and original-source magnetic
quantities. For an explicit uniform polynomial budget, use
\(F'(t)\le vt\), \(g(t)\le Kt\), and (NP11):
\[
 \boxed{\begin{aligned}
 0\le\frac{v-F''(t)-\mathscr I_H^0(t)}{Kt^2}
 \le{}&e^{U_H(t,x)}
   \left[Mt+\frac{M^2}{K}
          (v+2v^2t^2+\tfrac23\alpha t)\right]\\
      &+\tfrac23 Mt+\frac{vM^2}{K}
                    +\frac{2vWe^{-x}}{Kt} .
 \end{aligned}}
 \tag{NP14}
\]
This holds for every \(t,x>0\) in the finite model. OA26
is retained at small time to avoid the apparent singularity
of the exceptional-history term. No derivative of that error
will be taken.

For each fixed original source radius \(R\), keep its
infinite-state source coefficients and exhaust by finite free
outer boxes. Exactly as in OA Section 6 and GP Section 6,
the conditional moments and all parameters above converge.
First pass to this limit at fixed \(R,t,x\); only afterwards
allow \(t,x\) to depend on \(R\).

## 4. A sharper original weighted-bubble bound

In the critical variance-one family the unchanged inputs are
\[
 \begin{gathered}
 M_R\to0,\quad W_R\to\infty,\quad
 1\le M_RW_R\le A_f,\quad
 \alpha_R\le M_R,\quad
 \varepsilon_R\to0,\quad K_RW_R^2\ge3/8,\\
 W_R^2\asymp_f R^3/\chi_R,\quad
 \chi_R\ge cR^{4/3},\quad
 \|w_R\|_\infty\le C_fW_R/R^3 .
 \end{gathered}
 \tag{NP15}
\]
These are precisely the source and spatial bounds used in
GP30--GP31. The Binder lower in (NP15) is only a
source-dependent tail payment, not a scale-uniform floor.

Use additionally the already proved HR11 estimate
\(B_{2,L}^2\le C\chi_L\), where
\(B_{2,L}=\sum_{|z|_\infty\le L}G(z)^2\).
Since the source support has diameter \(O_f(R)\),
\[
 \begin{aligned}
 \omega_R
 &\le\|w_R\|_\infty W_R B_{2,C_fR}\\
 &\le C_f\frac{B_{2,C_fR}}{\chi_R}
 \le C_f\chi_R^{-1/2} .
 \end{aligned}
\]
The last step uses the fixed-scale susceptibility comparison
\(\chi_{C_fR}\le C_f\chi_R\), already present in HR7.
Furthermore \(\chi_R\ge cR^{4/3}\) and
\(W_R\le C_fR^{5/6}\) imply
\(\chi_R^{-1/2}\le C_fW_R^{-4/5}\). Since
\(1/W_R\le M_R\),
\[
 \boxed{\qquad
 \omega_R\le C_f\chi_R^{-1/2}
          \le C_fW_R^{-4/5}\le C_fM_R^{4/5} .
 \qquad}
 \tag{NP16}
\]
This improves GP31's exponent \(2/5\) to \(4/5\) using
an existing original-correlation inequality, with no power-law
ansatz for \(G\) or \(\chi\).

## 5. Cumulative and Poisson pointwise comparison

Set \(x_R=8\log(e+W_R)\), and let \(U_R(T)\) be (NP12)
with the original infinite-state parameters and \(x=x_R\).
For \(T\ge1\),
\[
 U_R(T)\le C_f[
 M_RT^3+\omega_RT^2+
 \sqrt{M_RT^3\log(e+W_R)}+M_RT\log(e+W_R)] .
 \tag{NP17}
\]
Define the actual relative cumulative error
\[
 d_R(T)=\sup_{0<t\le T}
   \frac{1-F_R''(t)-\mathscr I_R^0(t)}{K_Rt^2} .
\]
Use (NP14) on \(1\le t\le T\) and unchanged OA26 on
\(0<t\le1\). The tail term is at most
\(C_fW_R^{-5}\), by (NP15). The result is
\[
 \boxed{\qquad
 0\le d_R(T)\le C_fe^{U_R(T)}
              [M_RT+\varepsilon_RT^2]+C_fW_R^{-5} .
 \qquad}
 \tag{NP18}
\]
Compared with GP33, the first term inside the brackets
has decreased from \(M_RT^3\) to \(M_RT\).

For pointwise rates adopt the unchanged OA31--OA32 one-sided
persistence and forward/backward averaging. With
\(g_R=-F_R'''\) and
\[
 e_R(T)=\sup_{0<t\le T}
         \frac{|r_R(t)-g_R(t)|}{K_Rt},
\]
GP35 gives, for \(0<\rho\le1/2\),
\[
 e_R(T)\le e^{C_f\rho T^2}-1+
   e^{C_f\rho T^2}
       \left(\frac\rho2+\frac{d_R(2T)}\rho\right).
 \tag{NP19}
\]
Whenever \(T^2d_R(2T)\to0\), choosing
\(\rho=\sqrt{d_R(2T)}/T\) yields
\(e_R(T)\le C_fT\sqrt{d_R(2T)}\) eventually.
If \(d_R(2T)=0\), let \(\rho\downarrow0\) instead.
Thus a general sufficient finite-budget condition for the
Poisson conclusions, leaving the actual \(\omega_R\)
available in (NP12), is
\[
 e^{U_R(4T_R)}
   [M_RT_R^3+\varepsilon_RT_R^4]+T_R^2W_R^{-5}
                   \longrightarrow0 .
 \tag{NP20}
\]

We now verify the simpler original-parameter hypothesis
(NP3), rather than leaving a concentration payment implicit.
Write \(L_R=\log(e+W_R)\). If \(M_RT_R^3L_R\le A\),
then
\[
 \begin{gathered}
 M_RT_R^3=O(L_R^{-1})\to0,\qquad
 \sqrt{M_RT_R^3L_R}=O(1),\\
 M_RT_RL_R=O(T_R^{-2})\to0,\qquad
 \omega_RT_R^2
    \le C_fM_R^{4/5}T_R^2
    \le C_{f,A}M_R^{2/15}L_R^{-2/3}\to0 .
 \end{gathered}
 \tag{NP21}
\]
Consequently \(U_R(4T_R)=O_{f,A}(1)\). Also
\(T_R^3/W_R\le M_RT_R^3\to0\), so the final tail term
in (NP20) vanishes. Equations (NP18)--(NP21) prove the
first two lines of (NP4), with the useful pointwise budget
\[
 e_R(2T_R)\le C_{f,A}
   [\sqrt{M_RT_R^3+\varepsilon_RT_R^4}
                              +T_RW_R^{-5/2}]
                   \longrightarrow0 .
 \tag{NP22}
\]
Boundedness, rather than convergence to zero, of the
concentration exponent suffices. This is why big-O is
permitted in the first condition of (NP3).

## 6. Every iid count: adaptive windows and paid response tails

The counts \(1\le n\le W_R\) already satisfy the required
relative comparison by OA4 on the fixed window one. Adopt
that unchanged theorem. For the remaining counts set
\(t=n/W_R\in[1,T_R]\) and allow the relative window
\(\rho_n\) to depend on \(n\).

Use exact discrete persistence GP37. For counts in a
relative \(\rho_n\)-window around \(n\), it gives
\[
 k_{R,b}\ge
 \exp\!\left[-\frac{2M_R}{W_R}
                (b-a)(a+b+3)\right]k_{R,a},
                       \qquad a\le b .
 \tag{NP23}
\]
After rounding endpoints, its exponent is at most
\(C_f(\rho_n t^2+M_Rt)\). The recurrence factors used
in GP37 are at least \(1/2\) here once \(M_RT_R\)
is sufficiently small.

For the upper comparison take
\(L_+\sim\operatorname{Pois}((1+\rho_n)n)\) and retain
\(n\le L_+\le(1+2\rho_n)n\).
Persistence gives a lower bound for \(k_{R,L_+}\)
in terms of \(k_{R,n}\) on this event. Its probability
is at least \(1-Ce^{-c\rho_n^2n}\), and appears as a
multiplicative denominator only.

For the lower comparison take
\(L_-\sim\operatorname{Pois}((1-\rho_n)n)\) and retain
\((1-2\rho_n)n\le L_-\le n\).
Persistence gives an upper bound for its retained rates
in terms of \(k_{R,n}\). Each omitted tail is paid
by the exact response-weighted likelihood inequality
GP38:
\[
 E_{\operatorname{Pois}(\lambda)}[k_{R,L};L\ge m]
 \le e^{\lambda'-\lambda}
       (\lambda/\lambda')^m r_R(\lambda'/W_R),
                       \qquad \lambda<\lambda' .
 \tag{NP24}
\]
For \(\lambda>\lambda'\) the same expression bounds
\(L\le m\). Use \(\lambda'=n\) for the upper omitted
tail of \(L_-\), and \(\lambda'=(1-2\rho_n)n\) for
its lower omitted tail. The likelihood factors are
\(Ce^{-c\rho_n^2n}\), uniformly once
\(\rho_n n\to\infty\), with harmless endpoint rounding.

Here there is no need to return to GP27's coarse
polynomial upper. The Poisson comparison has already
been proved on \([0,2T_R]\), and all the reference
times above are in that interval. By (NP22) and
\(g_R(u)\le K_Ru\), eventually
\(r_R(u)\le2K_Ru\) there. The combined omitted
tails are therefore bounded by
\[
 C_f K_Rt\,e^{-c\rho_n^2n} .
\]
No unweighted probability is divided by the Binder
mass, and no extra factor \(1+T_R^2\) remains.

Combining these two comparisons with the
\(K_R\)-Lipschitz bound on \(g_R\) gives uniformly,
provided \(\rho_n\le1/4\),
\(\rho_n t^2+M_Rt=o(1)\), and
\(\rho_n^2n\to\infty\),
\[
 \frac{|k_{R,n}-g_R(t)|}{K_Rt}
 \le C_f[e_R(2T_R)+\rho_n t^2+M_Rt
                              +e^{-c\rho_n^2n}] .
 \tag{NP25}
\]
The \(O(\rho_n)\) displacement error in \(g_R\)
is absorbed by \(\rho_n t^2\), since \(t\ge1\).

For an explicit choice put
\[
 q_R=T_R^3/W_R\longrightarrow0,\qquad
 a_R=q_R^{-1/4},\qquad
 \rho_{R,n}=a_R/\sqrt n .
 \tag{NP26}
\]
Then, uniformly for \(W_R\le n\le T_RW_R\),
\[
 \begin{gathered}
 \rho_{R,n}^2n=a_R^2=q_R^{-1/2}\to\infty,\qquad
 \rho_{R,n}n\ge a_R\sqrt{W_R}\to\infty,\\
 \rho_{R,n}t^2\le a_RT_R^{3/2}/\sqrt{W_R}
                         =q_R^{1/4}\to0,\qquad
 \rho_{R,n}\le(W_RT_R^3)^{-1/4}\to0 .
 \end{gathered}
\]
Consequently
\[
 \boxed{\quad
 \sup_{W_R\le n\le T_RW_R}
  \frac{|k_{R,n}-g_R(n/W_R)|}{K_Rn/W_R}
 \le C_f[e_R(2T_R)+q_R^{1/4}+M_RT_R
                                      +e^{-cq_R^{-1/2}}]
 \longrightarrow0 .
 \quad}
 \tag{NP27}
\]
Combine with the unchanged small-count theorem to prove
the last line of (NP4). In particular, GP's single common
\(\rho\) does not impose an additional
\(T_R=o(W_R^{1/4})\) restriction on the new window.
The general budget (NP20) also implies \(q_R\to0\)
and therefore pays this adaptive iid passage.

## 7. The Lee--Yang root clock and what remains unpaid

Let \(b_R\) be the largest inverse squared Lee--Yang zero
parameter of the original physical source, as in OA30.
On a subsequence with \(b_R\to0\), a fixed multiple
\(T_R=c/\sqrt{b_R}\), \(c>0\), satisfies (NP3) if
\[
 \boxed{\qquad
 M_Rb_R^{-3/2}\log(e+W_R)=O(1),\qquad
 \frac{M_R^2}{K_R}b_R^{-2}\longrightarrow0 .
 \qquad}
 \tag{NP28}
\]
The first condition is materially weaker than GP44's
\(M_Rb_R^{-5/2}\to0\). The second has not been
improved. Neither condition is supplied by the adopted
\(M_R^2/K_R\to0\) alone. The present note therefore
proves a stronger finite budget and a conditional
root-clock comparison, not an unconditional theorem
at the natural nonlinear time.

The result on a fixed small root multiple really compares
relative actual response, not just an absolute error after
division by a possibly unrelated reference quantity.
Indeed, from the original Lee--Yang product,
\[
 g_R(t)=12t\sum_\ell\lambda_{R,\ell}^2
       \frac{1-\lambda_{R,\ell}t^2/3}
            {(1+\lambda_{R,\ell}t^2)^3},\qquad
 12\sum_\ell\lambda_{R,\ell}^2=K_R .
\]
For \(0<c<\sqrt3\) and \(0<t\le c/\sqrt{b_R}\),
each factor is at least
\(\gamma_c=(1-c^2/3)/(1+c^2)^3>0\). Thus
\[
 \gamma_cK_Rt\le g_R(t)\le K_Rt,\qquad
 \frac{\gamma_c K_Rt^2}{2}
        \le1-F_R''(t)\le\frac{K_Rt^2}{2} .
 \tag{NP29}
\]
Under (NP28), (NP4) therefore gives uniformly on this
root interval
\[
 \frac{r_R(t)}{g_R(t)}\to1,\qquad
 \frac{\mathscr I_R^0(t)}{1-F_R''(t)}\to1,\qquad
 \frac{k_{R,n}}{g_R(n/W_R)}\to1
 \quad(1\le n\le\lfloor cW_R/\sqrt{b_R}\rfloor).
 \tag{NP30}
\]
Its cumulative physical mass has order \(K_R/b_R\),
which may vanish. This statement does not assert a
positive Binder amplitude or a macroscopic mass floor.

On any window satisfying (NP3), linear profiles require
the separate condition \(b_RT_R^2\to0\). Then OA30
and (NP4) give the unchanged linear conclusions GP43,
including \(N(N-1)\) for the iid cumulative budget.
A fixed nonzero root multiple does not satisfy that
small-nonlinearity condition and is not declared linear.

The concrete remaining obstruction in this route is the
denominator term's \(M_R^2F_R'(t)^2\) cost in (NP13),
together with the persistence cost in (NP19). At a root
multiple, (NP28) specifies their unpaid original-parameter
requirements. A new cancellation or a relation among
\(M_R,K_R,b_R\) is needed to remove them. Replacing
ordinary histories by a field-selected law would not
pay this requirement.

## 8. Sources and author record

All dependencies were read at starting main
`2b532354e5aa6f78bc9cc850e06634421e28062e`; unchanged
proofs are adopted at their explicit scopes.

* [Ordinary pin asymptotics](ordinary-pin-asymptotics.md),
  OA2, OA7--OA12, OA26--OA32, and the fixed-count conclusion
  OA4: definitions, the exact positive ordinary balance,
  small-time relative budget, physical derivative bounds,
  one-sided persistence, and the unchanged small-count
  passage. The balance at a nonnegative initial field
  is used exactly as already recorded in GP24.
* [Growing pin response](growing-pin-response.md),
  GP9--GP24 and GP30--GP38: the direct ordinary generator,
  concentration exponent, original-source parameters,
  persistence averaging and response-weighted Poisson
  likelihood identities. The finite estimate (NP13)
  simply retains the initial \(F'(t)\) and \(g(t)\)
  before GP10 and GP13 replace them by polynomial uppers.
* [Higher replica normalization](higher-replica-normalization.md),
  HR6--HR11: original infrared and fixed-scale susceptibility
  bounds and the proved bubble inequality
  \(B_{2,R}^2\le C\chi_R\), used in the new weighted
  estimate (NP16).

The new author steps are the response-weighted triangle
integration (NP8)--(NP11), the retained-quantity finite
budget (NP13)--(NP14), the use of HR11 in (NP16), their
cube-time consequences (NP18)--(NP22), and the adaptive
every-count comparison (NP24)--(NP27). All are analytic
derivations on the original source and ordinary input.
No numerical inference, independent review, field-law
substitution, assumed critical exponent, or added
Binder floor is used.

## Fourteenth-batch continuation: a larger cumulative window

[Ordinary pin denominator](ordinary-pin-denominator.md) integrates an
independent-pin leave-one-out bound in the terminal horizon. The
cumulative comparison, every iid cumulative count and shrinking
relative-time averaged production now require only
\((M_R^2/K_R)T_R^2\to0\). At a fixed multiple of the Lee--Yang root
clock the additional condition is \(M_R^2/(K_Rb_R)\to0\).
The actual mean-square costs are retained. These improvements concern
cumulative response; NP's pointwise production theorem and its stronger
window remain in force. No Binder or physical-capture floor is added.
