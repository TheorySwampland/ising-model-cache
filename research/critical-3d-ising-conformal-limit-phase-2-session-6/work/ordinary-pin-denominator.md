# An exponential-free cumulative ordinary pin comparison

Date: 2026-10-29, America/Los_Angeles. Fourteenth exploration batch.
Starting main: 72fac8dfd3ce22046613bbb7708529c565556f4f.
The complete unit entry was read. Other units remain read-only.
These are exploratory author derivations from the stated unchanged
inputs, without independent certification or a priority claim.

## 1. The larger window is a cumulative statement

Retain the original critical free Ising state, the nonzero
nonnegative compact smooth source, and its variance-one weights
from OA, GP and NP. Write
\[
 X_R=\sum_iw_{R,i}\sigma_i,\quad F_R(t)=\log\mu e^{tX_R},
 \quad K_R=-\kappa_4(X_R),\quad
 c_{R,i}=\mu(X_R\sigma_i),\quad
 M_R=\max_i c_{R,i},\quad W_R=\sum_iw_{R,i}.
 \tag{OD1}
\]

All pin laws are the ordinary ones: independent Poisson visits
with rates \(w_{R,i}\), or iid locations with probabilities
\(w_{R,i}/W_R\). Let
\[
 r_R(t)=E_{Q_t^0}\mathcal K_R(A),\quad
 k_{R,n}=E_{\rm iid}\mathcal K_R(A_n),\quad
 \mathscr I_R^0(t)=\int_0^t r_R(s)\,ds,\quad
 g_R(t)=-F_R'''(t).
 \tag{OD2}
\]
The nonlinear state function \(\mathcal K\) includes the exact
pin denominator \(1+m_i\), as in OA7. Already pinned sites and
repeated visits are retained.

**New cumulative theorem.** Let \(T_R\ge1\), \(T_R\to\infty\).
The single additional window condition
\[
 \boxed{\qquad
          \frac{M_R^2}{K_R}T_R^2\longrightarrow0
 \qquad}
 \tag{OD3}
\]
implies
\[
 \boxed{\quad
 \sup_{0<t\le T_R}
 \frac{1-F_R''(t)-\mathscr I_R^0(t)}{K_Rt^2}
                         \longrightarrow0.
 \quad}
 \tag{OD4}
\]
The numerator is nonnegative. In particular every diverging
\(T_R=o(\sqrt{K_R}/M_R)\) is admitted. The unchanged
original-source result \(M_R^2/K_R\to0\) makes such windows
available without a new spatial premise.

There is an every-count cumulative version. Set
\[
 S_{R,n}=\frac1{W_R}\sum_{j=0}^{n-1}k_{R,j},\qquad
 J_{R,n}=\frac1{W_R}\sum_{j=0}^{n-1}g_R(j/W_R).
 \tag{OD5}
\]
Then
\[
 \boxed{\quad
 \sup_{2\le n\le\lfloor T_RW_R\rfloor}
 \frac{|S_{R,n}-J_{R,n}|}{K_Rn(n-1)/W_R^2}
                         \longrightarrow0.
 \quad}
 \tag{OD6}
\]
Both sequences are exactly zero at \(n=0,1\). Keeping the
discrete physical sum \(J_{R,n}\) preserves this fact and
the \(n(n-1)\) behavior at small counts.

This improves the cumulative part of NP's cube-time/logarithmic
window. It does not improve its pointwise Poisson production
or every-count production-rate theorem. The new proof avoids
the concentration/integrating-factor route by first integrating
the denominator error in the terminal horizon. Nonnegativity
and monotonicity then recover the cumulative comparison.
Differentiating that error is not allowed.

## 2. Finite states and the adopted positive balance

Start on a finite free zero-field ferromagnetic pair Ising graph
with finite nonnegative source \(X=\sum_iw_i\sigma_i\).
Drop \(R\), and put
\[
 \begin{gathered}
 v=\mu X^2>0,\quad K=-\kappa_4(X)>0,\quad
 F(t)=\log\mu e^{tX},\quad g(t)=-F'''(t),\\
 c_i=\mu(X\sigma_i),\quad M=\max_i c_i,\quad
 w_*=\max_iw_i\le M,\quad W=\sum_iw_i,\quad
 \alpha=\sum_iw_ic_i^2\le Mv.
 \end{gathered}
 \tag{OD7}
\]
For plus pins \(A\) and nonnegative residual field \(\theta w\),
use the actual conditional state \(\mu_{A,\theta}\) and define
\[
 \begin{gathered}
 m=E_{A,\theta}X,\quad m_i=E_{A,\theta}\sigma_i,\quad a_i=1+m_i,\\
 C_{ij}=\operatorname{Cov}_{A,\theta}(\sigma_i,\sigma_j),\quad
 d_i=\operatorname{Cov}_{A,\theta}(X,\sigma_i),\\
 k_i=-\kappa_{3,A,\theta}(X,X,\sigma_i),\quad
 q_{ij}=\kappa_{4,A,\theta}(X,X,\sigma_i,\sigma_j),\\
 \mathfrak k=\sum_iw_i k_i,\quad
 \mathcal K=\sum_iw_i k_i/a_i,\quad
 z=\sum_iw_i m_i k_i,\quad
 \mathfrak f=\mathfrak k-\mathcal K
                     =\sum_iw_i m_i k_i/a_i\le z .
 \end{gathered}
 \tag{OD8}
\]
The unchanged FKG/GHS bounds give
\(m,m_i,C_{ij},d_i,k_i\ge0\),
\(C_{ij}\le G_{ij}\), \(d_i\le c_i\), \(a_i\ge1\),
and \(\operatorname{Var}_{A,\theta}X\le v\).

We adopt OA11--OA12 and NP10--NP11:
\[
 \begin{split}
 A(t)&:=v-F''(t)-\mathscr I^0(t)=D(t)+E(t)\ge0,\\
 D(t)&=\int_0^tE_{Q_s^0}\mathfrak f(A,t-s)\,ds,\\
 0\le E(t)&\le2M J(t)+vM^2t^2,\qquad
 J(t):=F'(t)-tF''(t)=\int_0^t u\,g(u)\,du .
 \end{split}
 \tag{OD9}
\]
The original physical inequalities are
\[
 0\le g(t)\le Kt,\qquad |g'(t)|\le K,\qquad F'(t)\le vt.
 \tag{OD10}
\]
For a fixed initial field \(\theta w\), the ordinary cumulative
balance also gives
\[
 I_\theta(s):=\int_0^s E_{Q_u^0}\mathcal K(A,\theta)\,du
                  \le F''(\theta)-F''(\theta+s).
 \tag{OD11}
\]
This uses only the positive balance at that initial field,
not a sign for its fourth cumulant.

The compensated tensor and exact mixed pin update from
GP7--GP9 imply the following upper for an individual pin:
\[
 \begin{split}
 k_i(A+j,\theta)-k_i(A,\theta)
 &=-q_{ij}/a_j-B_{ij}\\
 &\le \Pi_{ij}\\
 &\le2d_id_j+2m(d_im_j+d_jm_i),
 \end{split}
 \tag{OD12}
\]
where \(B_{ij}\ge0\) and
\(\Pi_{ij}=-q_{ij}+m_i k_j+m_j k_i\ge0\).
Every quantity on the right is evaluated before the new pin.
This is the sole fourth-cumulant input used below.

## 3. A leave-one-pin bound for the denominator

At fixed \(s,\theta\), the ordinary pin set has independent
Bernoulli indicators, with \(p_j=1-e^{-sw_j}\). Let
\(A^{(-j)}=A\setminus\{j\}\), using the same remaining
coordinates. Successive pin influences and GHS give the
deterministic inequality
\[
 m_i(A,\theta)\le \theta c_i+\sum_{j\in A}G_{ij}.
 \tag{OD13}
\]
Multiplying by \(w_i k_i(A,\theta)\), summing, and averaging
therefore yields
\[
 Ez\le\theta M E\mathfrak k
      +\sum_{ij}w_iG_{ij}p_j
                    E k_i(A^{(-j)}+j,\theta).
 \tag{OD14}
\]
The absence of the \(j\)-th pin has an exact cost:
\[
 E k_i(A,\theta)
 =(1-p_j)E k_i(A^{(-j)},\theta)
       +p_jE k_i(A^{(-j)}+j,\theta)
 \ge(1-p_j)E k_i(A^{(-j)},\theta).
 \tag{OD15}
\]
Only nonnegativity of \(k_i\) was used; no monotonicity of
the mixed third cumulant in the pin set is asserted.

Insert (OD12) in (OD14), use \(p_j\le sw_j\), and use
(OD15) on its first term. Since
\(\sum_jw_jG_{ij}=c_i\), that first term is at most
\(sMe^{sw_*}E\mathfrak k\).
For the two-leg term,
\[
 \sum_{ij}w_iw_jG_{ij}c_ic_j\le M^2v .
 \tag{OD16}
\]
For the terms with means, all the omitted-pin means are
bounded by the corresponding full-set means. This is a
valid common coupling because \(A^{(-j)}\subset A\)
coordinatewise. For example,
\[
 \begin{split}
 &\sum_{ij}w_iw_jG_{ij}
  E[m(A^{(-j)},\theta)d_i(A^{(-j)},\theta)
                              m_j(A^{(-j)},\theta)]\\
 &\qquad\le
 M\sum_jw_jc_j E[m(A,\theta)m_j(A,\theta)]
 \le M^2E m(A,\theta)^2.
 \end{split}
 \tag{OD17}
\]
The other mean term has the same bound. We have proved
the finite inequality
\[
 \boxed{\quad
 Ez(A_s,\theta)
 \le M(\theta+se^{sw_*})E\mathfrak k(A_s,\theta)
           +2sM^2[v+2E m(A_s,\theta)^2].
 \quad}
 \tag{OD18}
\]
No exceptional histories, density change, or exponential
integrating factor occurs in this inequality.

Let \(T\ge s+\theta\), and define
\[
 a(T)=MT e^{Tw_*}.
 \tag{OD19}
\]
Since \(\mathfrak k=\mathcal K+\mathfrak f\le\mathcal K+z\),
if \(a(T)<1\), (OD18) can be absorbed algebraically:
\[
 \boxed{\quad
 E\mathfrak f(A_s,\theta)\le Ez(A_s,\theta)
 \le \frac{a(T)}{1-a(T)}r_\theta(s)
       +\frac{2sM^2}{1-a(T)}
                    [v+2E m(A_s,\theta)^2],
 \quad}
 \tag{OD20}
\]
where \(r_\theta(s)=E_{Q_s^0}\mathcal K(A,\theta)\).
The only exponential is \(e^{Tw_*}\), the literal
single-site absence factor. It is harmless when \(MT\to0\),
since \(w_*\le M\).

## 4. Integrating the horizon pays the response term exactly

Put
\[
 L_D(T)=\int_0^T D(t)\,dt,\qquad
 L_A(T)=\int_0^T A(t)\,dt,\qquad
 H(T)=\int_0^T J(u)\,du.
 \tag{OD21}
\]
Tonelli on the nonnegative denominator gives
\[
 L_D(T)=\int_{\substack{s,\theta\ge0\\s+\theta\le T}}
                  E\mathfrak f(A_s,\theta)\,ds\,d\theta .
 \tag{OD22}
\]
The response term in (OD20) is now a cumulative quantity:
\[
 \begin{split}
 \int_{\substack{s,\theta\ge0\\s+\theta\le T}}
                    r_\theta(s)\,ds\,d\theta
 &=\int_0^T I_\theta(T-\theta)\,d\theta\\
 &\le\int_0^T[F''(\theta)-F''(T)]\,d\theta
 =J(T).
 \end{split}
 \tag{OD23}
\]
This is the step which avoids the pointwise polynomial
rate upper used in GP27.

For the additive term, the unchanged ordinary
residual-field generator GP10, with its initial mean
retained, gives at \(u=s+\theta\)
\[
                   E m(A_s,\theta)^2\le F'(u)^2+s\alpha .
 \tag{OD24}
\]
Integrating first in \(s\in[0,u]\), the mean-square
remainder contributes
\(4\alpha\int_0^T\int_0^u s^2\,ds\,du=\alpha T^4/3\)
inside the factor \(M^2/(1-a(T))\). This proves the finite,
response-retaining bounds
\[
 \boxed{\begin{split}
 L_D(T)\le{}&
 \frac{a(T)}{1-a(T)}J(T)\\
 &+\frac{M^2}{1-a(T)}
   \left[\frac{vT^3}{3}
       +2\int_0^T u^2F'(u)^2\,du+\frac{\alpha T^4}{3}\right],
 \qquad a(T)<1,
 \end{split}}
 \tag{OD25}
\]
\[
 \boxed{\qquad
 L_A(T)\le L_D(T)+2M H(T)+\frac{vM^2T^3}{3}.
 \qquad}
 \tag{OD26}
\]
The actual \(F'\) and the integrals \(J,H\) are kept in
(OD25)--(OD26). A claim at a larger physical capture time
must pay these displayed terms; \(MT\to0\) alone does
not make them small.

For a simple polynomial consequence, (OD10) gives
\[
 J(T)\le KT^3/3,\quad H(T)\le KT^4/12,\quad
 \int_0^T u^2F'(u)^2\,du\le v^2T^5/5.
 \tag{OD27}
\]
Thus, with \(\varepsilon=M^2/K\),
\[
 \boxed{\begin{split}
 \frac{L_A(T)}{KT^3}\le{}&
 \frac{a(T)}{3(1-a(T))}
 +\frac{\varepsilon}{1-a(T)}
       \left[\frac v3+\frac{2v^2T^2}{5}
                                      +\frac{\alpha T}{3}\right]\\
 &+\frac{MT}{6}+\frac{v\varepsilon}{3}.
 \end{split}}
 \tag{OD28}
\]

## 5. Recovering the cumulative curve without differentiating the error

Let \(C(t)=v-F''(t)\). Both \(C\) and \(\mathscr I^0\)
are nondecreasing, \(A=C-\mathscr I^0\ge0\), and
\(0\le C'(t)=g(t)\le Kt\).
For \(0\le u\le t\),
\[
 A(u)\ge A(t)-[C(t)-C(u)]
                         \ge A(t)-Kt(t-u).
 \tag{OD29}
\]
Also \(A(t)\le C(t)\le Kt^2/2\), so the last positive
triangle fits in \([t/2,t]\). Integrating it gives
\[
 L_A(t)\ge\frac{A(t)^2}{2Kt},\qquad
 \boxed{\quad
       \frac{A(t)}{Kt^2}
           \le\sqrt{\frac{2L_A(t)}{Kt^3}} .
 \quad}
 \tag{OD30}
\]
This is a recovery of the cumulative deficit, not its
derivative. It uses no production-rate persistence.

Return to \(v=1\). Then \(K\le2\), since
\(\mu X^4\ge(\mu X^2)^2=1\), and \(\alpha\le M\).
For \(T\ge1\) and \(a(T)\le1/2\), (OD28)--(OD30) yield
\[
 \boxed{\quad
 d(T):=\sup_{0<t\le T}\frac{A(t)}{Kt^2}
             \le C\sqrt{MT+\varepsilon(1+T^2)} .
 \quad}
 \tag{OD31}
\]
The same finite bound covers arbitrarily small positive
\(t\); no exceptional-history term is divided by \(t\).

For the actual critical source, \(\varepsilon_R\to0\)
and \(W_R\to\infty\) are the paid OA/GP inputs. Under (OD3),
\[
 (M_RT_R)^2=K_R\varepsilon_RT_R^2
                  \le2\varepsilon_RT_R^2\longrightarrow0.
 \tag{OD32}
\]
Hence \(a_R(T_R)\to0\), and (OD31) proves (OD4).
Neither the concentration parameter \(\omega_R\) nor
a logarithmic rare-event payment is needed.

All preceding arguments were finite-graph arguments.
At each fixed \(R,s,\theta,T\), exhaust by finite free
outer boxes using the original infinite-state source
coefficients. The source has finite support, so its
conditional moments, pin-set expectations and integrals
converge by the same fixed-\(R\) passage as OA/NP.
Only after that passage are \(T=T_R\) and the window
condition imposed.

## 6. Every iid cumulative count on the same window

The exact discrete variance telescope shows
\(0\le S_n\le v\) and \(S_{n+1}\ge S_n\).
Poisson differentiation gives the identity
\[
             \mathscr I^0(t)
               =E_{\operatorname{Pois}(Wt)}S_N .
 \tag{OD33}
\]
Indeed \(W(S_{n+1}-S_n)=k_n\), so the derivative of
the right side is \(r(t)\), and both sides vanish at zero.

Take \(n\ge W\), \(t=n/W\), and \(0<\delta\le1/4\).
For \(N_+\sim\operatorname{Pois}((1+\delta)n)\),
monotonicity gives
\[
 S_n P(N_+\ge n)\le \mathscr I^0((1+\delta)t)
                                      \le C((1+\delta)t).
 \tag{OD34}
\]
The omitted probability is at most
\(C_0e^{-c_0\delta^2n}\). The relative upper error costs
only \(O(\delta+e^{-c_0\delta^2n})Kt^2\), since
\(C((1+\delta)t)\le K(1+\delta)^2t^2/2\).

For \(N_-\sim\operatorname{Pois}((1-\delta)n)\),
the lower comparison must pay the omitted response,
not just its probability. The exact Poisson likelihood
ratio, with reference mean \(n\), gives
\[
 \begin{split}
 E[S_{N_-};N_->n]
 &\le e^{\delta n}(1-\delta)^n
                        E_{\operatorname{Pois}(n)}S_N\\
 &\le e^{-\delta^2n/2}\mathscr I^0(t)
 \le\tfrac12Kt^2 e^{-\delta^2n/2}.
 \end{split}
 \tag{OD35}
\]
Consequently
\[
 S_n\ge \mathscr I^0((1-\delta)t)
                  -\tfrac12Kt^2e^{-\delta^2n/2}.
 \tag{OD36}
\]
Together with \(C'(u)\le Ku\), (OD34)--(OD36) imply,
uniformly for \(W\le n\le TW\), once
\(C_0e^{-c_0\delta^2W}\le1/2\),
\[
 \frac{|S_n-C(n/W)|}{K(n/W)^2}
 \le C\left[d(2T)+\delta+e^{-c\delta^2W}\right].
 \tag{OD37}
\]
No small Binder mass is lost in the tail estimate.
Choose \(\delta=W^{-1/4}\), which tends to zero while
\(\delta^2W=\sqrt W\to\infty\).
The window condition also applies to \(2T_R\), so
(OD31) pays \(d_R(2T_R)\).

For the physical Riemann sum in (OD5), (OD10) gives
\[
       |J_n-C(n/W)|\le\frac{Kn}{2W^2}.
 \tag{OD38}
\]
This is \(O(1/n)\) relative to \(K(n/W)^2\).
For \(2\le n\le W\), adopt OA4's unchanged every-count
rate comparison on the fixed window one. Summing that
comparison gives an error
\(o(1)K n(n-1)/W^2\) between \(S_n\) and \(J_n\).
Combining the two count ranges proves (OD6).
The factor \(n(n-1)\) is retained rather than replacing
the first few counts by a continuous-time quadratic.

## 7. Actual root-clock cumulative response and averaged production

Let \(b_R\) be the largest inverse squared Lee--Yang zero
parameter in OA30/NP28. Along a branch with \(b_R\to0\),
the new root-clock requirement is just
\[
 \boxed{\qquad
                 \frac{M_R^2}{K_Rb_R}\longrightarrow0 .
 \qquad}
 \tag{OD39}
\]
For each fixed \(c>0\), this puts \(T_R=c/\sqrt{b_R}\)
inside (OD3). It is weaker than the two requirements
in NP28, but it is not implied by the paid
\(M_R^2/K_R\to0\) alone.

If \(0<c<\sqrt3\), NP29's Lee--Yang factor estimate gives
\[
 \gamma_cK_Rt\le g_R(t)\le K_Rt,\quad
 \gamma_c=\frac{1-c^2/3}{(1+c^2)^3}>0,\qquad
                 0<t\le c/\sqrt{b_R}.
 \tag{OD40}
\]
Therefore (OD4) and (OD6) compare actual cumulative
physical response on this interval:
\[
 \sup_{0<t\le c/\sqrt{b_R}}
   \left|\frac{\mathscr I_R^0(t)}{1-F_R''(t)}-1\right|\to0,
 \qquad
 \sup_{2\le n\le cW_R/\sqrt{b_R}}
   \left|\frac{S_{R,n}}{J_{R,n}}-1\right|\to0 .
 \tag{OD41}
\]
At a root multiple its physical mass is of order
\(K_R/b_R\), which may still vanish. No Binder or
variance-capture floor is asserted.

There is also a direct averaged-production consequence
which avoids the pointwise persistence cost. For
\(0<\delta\le1/2\), define the ordinary rate averaged
over \([t,(1+\delta)t]\):
\[
 \overline r(t,\delta)
  =\frac{\mathscr I^0((1+\delta)t)-\mathscr I^0(t)}
                                            {\delta t}.
 \tag{OD42}
\]
The bound \(0\le A(u)\le d(2T)Ku^2\), together with
the \(K\)-Lipschitz property of \(g\), gives
\[
 \sup_{0<t\le T}
 \frac{|\overline r(t,\delta)-g(t)|}{Kt}
                  \le C\left[\delta+\frac{d(2T)}{\delta}\right].
 \tag{OD43}
\]
Under (OD3), choose a deterministic
\(\delta_R\downarrow0\) with \(d_R(2T_R)/\delta_R\to0\).
Thus physical production is also recovered after this
relative-time averaging on the larger window.
This does not bound the unaveraged \(r_R(t)\) or \(k_{R,n}\).

## 8. Scope and source record

The new mechanisms are (OD13)--(OD20)'s independent-pin
leave-one-out estimate, the horizon integration in
(OD22)--(OD26), monotone cumulative recovery, and the
response-weighted cumulative count comparison.
Their finite inequalities retain \(F'\), \(J\), and \(H\).
In particular, a putative order-one capture theorem
at \(t\) of order \(W\eta\) cannot be deduced by
retaining only \(Mt\to0\): the term
\(M^2\int_0^t u^2F'(u)^2\,du\) must also be paid.
No such additional original-model estimate is supplied here.

The unchanged dependencies at the stated starting main are:

* [Ordinary pin asymptotics](ordinary-pin-asymptotics.md),
  OA6--OA12, OA30, and OA4: exact ordinary variance balance,
  positivity, original physical derivatives, and the fixed-window
  every-count theorem used only at \(n\le W_R\).
* [Growing pin response](growing-pin-response.md),
  GP5--GP10 and GP24: the complete compensated tensor,
  exact mixed pin update, original covariance bounds,
  ordinary residual mean-square estimate, and positive
  shifted cumulative balance. Its concentration theorem
  is not required for the new bound.
* [Natural pin time comparison](natural-pin-time-comparison.md),
  NP10--NP11 and NP29: the integrated regression estimate
  and the actual Lee--Yang response lower at a small root multiple.

No new external theorem, record-law substitution, numerical
inference, independent review, or assumed critical exponent is
used. The pointwise natural-clock production problem, a positive
Binder amplitude, intrinsic magnetic normalization and the full
conformal-limit target remain open.

## Fifteenth-batch continuation: the root budget is not a necessary scalar law

[Pin root-clock budget](pin-root-clock-budget.md) derives exact
independent-block transformations and gives a finite ferromagnetic
Curie--Weiss construction where root-clock comparison holds although
\(M^2/(Kb)\to\infty\), while \(M^2/K\to0\). All sites are included
in the maximum influence. This diagnoses a sufficient proof budget;
it does not change OD39's sufficiency or provide an original-lattice
root comparison. Known session-3 capture and lower-root results are
credited. A new original denominator cancellation remains needed.

## Sixteenth-batch continuation: the original cumulative root clock is paid

[Ordinary pin centered production](ordinary-pin-centered-production.md)
uses the classical centered two-replica inequality on the actual pin
increment, giving \(p_{ij}\le4d_id_j\). Poisson insertion replaces
the mean-square denominator cost and proves cumulative comparison
on every original window \(M_RT_R\to0\), including every iid
cumulative count. The first Lee--Yang clock therefore needs no
additional OD39 budget. A separate additive estimate identifies the
ordinary and physical response at \(4W_R\eta_R\). The unaveraged
natural-clock rate and positive Binder floor remain open.
