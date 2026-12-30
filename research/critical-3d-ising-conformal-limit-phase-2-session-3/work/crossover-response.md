# The positive magnetic-response time law and its Lee--Yang spectrum

Date: 2026-10-29 UTC. Baseline:
ising-model-cache/main@39a4810d2c907ef780a912477bb43278d53adcad.
Status: author derivation, without independent review or a publication-novelty
claim. Only this new file is written in this task.

## 1. Result in the original model

Use the prescribed critical nearest-neighbor zero-field free state on
\(\mathbb Z^3\). Fix the same nonzero nonnegative compact smooth \(f\)
as in [pin-evolution.md](pin-evolution.md), and retain

\[
 w_{R,i}=b_Rf(i/R),\quad
 b_R=\left[E\left(\sum_i f(i/R)\sigma_i\right)^2\right]^{-1/2},
 \quad X_R=\sum_iw_{R,i}\sigma_i,\quad
 W_R=\sum_iw_{R,i},\quad B_R=-\kappa_4(X_R).
 \tag{CR1}
\]

Thus \(EX_R^2=1\), and all external fields below are the
dimensionless coefficients in \(e^{tX_R}\). Put
\(F_R(t)=\log E e^{tX_R}\),
\(m_R(t)=F_R'(t)\), and \(v_R(t)=F_R''(t)\).

The nonnegative response density
\(-F_R'''(t)\,dt\), \(t>0\), has total mass one. Denote its
random time by \(\Theta_R\). If \(\alpha_{R,j}\) are the positive
Lee--Yang zero heights of \(E e^{zX_R}\), counted with multiplicity,
define another probability law by

\[
 \Pr(A_R=\alpha_{R,j})=\frac{2}{\alpha_{R,j}^2}.
 \tag{CR2}
\]

The notation means the sum of these masses at repeated zero heights.
These are **variance weights**, not uniform weights on zeros and
not fourth-cumulant weights.

The principal comparison is exact:

\[
 \boxed{\quad
 \Theta_R\le_{\mathrm{st}} A_R,\qquad
 W_1\big(\mathcal L(\log\Theta_R),\mathcal L(\log A_R)\big)=1.
 \quad}
 \tag{CR3}
\]

There is a monotone quantile coupling with
\(\Theta_R\le A_R\) and \(E\log(A_R/\Theta_R)=1\).
Thus the full variance-weighted root distribution localizes the
positive response on logarithmic time with a universal, exactly
known transport cost. The single Binder moment does not by itself
give an upper crossover-time bound.

For the actual critical model let
\[
 H_R=W_R\|w_R\|_\infty,\qquad \eta_R=m_c(H_R)\longrightarrow0,
 \qquad
 L_R=\frac{\eta_R^{1/4}}{\sqrt{B_R}},\qquad
 U_R=W_R\sqrt{\eta_R},
\]
where \(m_c\) is the homogeneous-field magnetization, as in PE9--PE12.
On every sufficiently large real scale,

\[
 \boxed{\quad
 \Pr\{L_R\le\Theta_R\le U_R\}
       \ge1-\frac32\sqrt{\eta_R}.
 \quad}
 \tag{CR4}
\]

This is an almost-full positive-response window, strengthening the
one fixed quantile in PE14. It may still move to infinity. Throughout
\(t\le U_R\), one has
\(tM_R\le A_f\sqrt{\eta_R}\to0\) for the source-support row bound
\(M_RW_R\le A_f\) in PE4.

An important distinction is that the mean time is exactly the hard
support:

\[
 \boxed{\quad E\Theta_R=W_R,\qquad
 \Theta_R/W_R\longrightarrow0\ \hbox{in probability}.\quad}
 \tag{CR5}
\]

Almost all probability and almost all first moment therefore occupy
different ranges of time. Section 5 makes this non-uniform-integrability
statement quantitative. In particular a total-variation transfer of
the time law pays bounded time observables, but does not alone
transfer the mean-time identity.

The scalar Lee--Yang product, the first-zero/Binder criterion and the
rational magnetic saturation estimate are inherited from [O1--O3].
The pressure-weighted Mellin calculation is also already present in
[O4]. The contribution here is the positive **variance-loss time
law**, its exact ordered logarithmic transport to the variance-weighted
zero law, and the resulting original-model time window and escaping
first moment. No positive Binder floor or new generic Gaussian
converse is claimed.

## 2. Construction of the two probability laws

For the next two sections fix a single \(R\) and suppress it.
The source has finite support. At fixed support, first take the
free-volume limit. Boundedness gives locally uniform convergence
of the entire generating functions, and the usual nonnegative-source
Lee--Yang theorem and Hurwitz preserve the zero location. The
canonical product [P1], with boundedness excluding its Gaussian
factor, is

\[
 E e^{zX}=\prod_j(1+a_jz^2),\qquad
 a_j=\alpha_j^{-2}>0,\qquad
 2\sum_ja_j=1,\qquad B=12\sum_ja_j^2.
 \tag{CR6}
\]

This is the same fixed-source product as PE8. No continuum zero
limit or interchange with \(R\to\infty\) is used.

GHS [P2] gives \(K(t):=-F'''(t)\ge0\) for \(t\ge0\).
All source spins can be plus with positive probability, by finite
energy. Since \(X\) takes only finitely many values, its real tilt
concentrates at the maximum \(W\) as \(t\to\infty\). Thus
\(m(t)\to W\) and \(v(t)\to0\), exponentially at each fixed source.
Since \(v(0)=1\),
\[
 \int_0^\infty K(t)\,dt=1,\qquad
 \Pr(\Theta\le t)=1-v(t),\qquad
 \Pr(\Theta>t)=v(t).
 \tag{CR7}
\]

Differentiating CR6, with locally uniform convergence, gives

\[
 \begin{split}
 \frac{m(t)}t
   &= E\frac{A^2}{A^2+t^2},\\
 1-v(t)
   &=E\,\psi(t^2/A^2),\qquad
     \psi(u)=\frac{u(3+u)}{(1+u)^2},\\
 K(t)&=4t\sum_ja_j^2
                 \frac{3-a_jt^2}{(1+a_jt^2)^3}.
 \end{split}
 \tag{CR8}
\]

The \(K\)-summands need not be positive individually; positivity of
the complete density comes from GHS. In contrast, every summand in
the variance-loss formula is nonnegative.

The last line and GHS prove the global estimate

\[
 \boxed{\quad
 0\le K(t)\le Bt,\qquad
 \Pr(\Theta\le t)\le\frac{Bt^2}{2}.
 \quad}
 \tag{CR9}
\]

Indeed \((3-u)/(1+u)^3\le3\) for \(u\ge0\). Consequently the first
time at which a fixed fraction \(q\in(0,1)\) of the variance has
been lost is at least \(\sqrt{2q/B}\). This lower scale has order
\(B^{-1/2}\); the estimate supplies no matching upper bound.

### Exact logarithmic transport

For every \(u>0\),
\[
 \psi(u)\ge\mathbf1_{\{u\ge1\}},
 \qquad
 \psi(u)-1=\frac{u-1}{(1+u)^2}\quad(u\ge1).
 \tag{CR10}
\]
Thus CR8 gives
\(\Pr(\Theta\le t)\ge\Pr(A\le t)\). This proves the stochastic
order in CR3.

The excess has an exact logarithmic integral:

\[
 \begin{split}
 &\int_0^\infty
 \left[\Pr(\Theta\le t)-\Pr(A\le t)\right]\frac{dt}{t}\\
 &\quad=
 \frac12\int_0^1\frac{3+u}{(1+u)^2}\,du
 +\frac12\int_1^\infty\frac{u-1}{u(1+u)^2}\,du\\
 &\quad=\frac{\log2+1}{2}
             +\frac{1-\log2}{2}=1.
 \end{split}
 \tag{CR11}
\]

All integrands before the split are nonnegative, so Tonelli justifies
interchanging the zero sum and the time integral. The substitution
is \(u=t^2/A^2\), so the inner integral is independent of the root.

Couple the two variables by the same uniform quantile. The stochastic
order makes \(\log A-\log\Theta\ge0\), and the standard integrated-CDF
identity, or Tonelli applied to this ordered difference, makes its
expectation the first line of CR11. The ordered coupling is optimal
for one-dimensional absolute-distance transport. The log moments
are finite; this also follows from the fractional moments established
below. This proves CR3 including its exact cost.

For example this coupling implies
\[
 \Pr\{\Theta\le A\le e^{1/\delta}\Theta\}\ge1-\delta,
 \qquad 0<\delta<1.
 \tag{CR12}
\]
The comparison locates corresponding probability mass in the two
laws. It does not identify a particular zero with a particular
current or pin configuration.

## 3. A positive intermediate law and exact fractional moments

There is a useful second way to relate the laws which also checks
the logarithmic constant. Set
\[
 \ell(t)=\frac{m(t)}t-v(t)
       =\frac1t\int_0^t sK(s)\,ds
       =2E\frac{(t/A)^2}{[1+(t/A)^2]^2}.
 \tag{CR13}
\]
The middle expression follows by integrating
\(v(s)-v(t)=\int_s^tK(u)\,du\). Every expression is nonnegative,
and \(\ell(t)\,dt/t\) is a probability measure.

Let \(\widehat\Theta\) have this law. For independent uniform
variables on \((0,1)\), each independent of the indicated original
variable, one has two distributional representations:
\[
 \boxed{\quad
 \widehat\Theta\ \stackrel d=\ \Theta/U,\qquad
 \widehat\Theta\ \stackrel d=\ A\sqrt{V/(1-V)}.
 \quad}
 \tag{CR14}
\]

Conditionally on \(\Theta=s\), the first law has density
\(s\,t^{-2}\mathbf1_{\{t>s\}}\). Its mixture is the middle expression
of CR13 divided by \(t\). Conditionally on \(A=a\), the second has
density \(2ta^2/(a^2+t^2)^2\), giving the last expression divided
by \(t\). These are two representations of the same marginal law;
no common independent factor from \(A\) directly to \(\Theta\)
is asserted.

For \(-2<q<1\), the beta integral now gives
\[
 \boxed{\quad
 E\Theta^q
 =(1-q)\frac{\pi q/2}{\sin(\pi q/2)}\,EA^q.
 \quad}
 \tag{CR15}
\]
At \(q=0\) the factor is defined by continuity. To justify finiteness,
CR9 pays the negative moment of \(\Theta\) at zero for \(q>-2\);
at infinity the fixed-source exponential decay pays all its positive
moments. The first representation in CR14 has finite \(q\)-moment
for \(q<1\). Tonelli and the second representation then show that
the root moment is finite as well, because
\[
 E\left[\left(\frac{V}{1-V}\right)^{q/2}\right]
 =\Gamma(1+q/2)\Gamma(1-q/2)
 =\frac{\pi q/2}{\sin(\pi q/2)}
\]
is positive and finite on this interval.

For instance \(E\Theta^{-1}=\pi EA^{-1}\), while
\(EA^{-2}=B/6\). More generally, for \(0<p<2\), concavity applied
under the root probability gives
\[
 E\Theta^{-p}
 \le (1+p)\frac{\pi p/2}{\sin(\pi p/2)}
                       (B/6)^{p/2}.
 \tag{CR16}
\]
The endpoint \(p=2\) is excluded: since \(K(t)=Bt+O(t^3)\) at zero,
that inverse second moment diverges. No endpoint moment is silently
substituted for the Binder moment.

The beta-integral mechanism is related to the inherited
pressure-weighted root formula PL15 [O4]. Here it applies to the
probability law of actual positive variance loss, with the extra
factor \(1-q\) dictated by the first representation in CR14.

## 4. An almost-full response window in the critical lattice model

Return to \(R\). The original-model inputs from PE4--PE10 are
\[
 H_R\asymp_f\chi_R^{-1}\to0,\quad
 W_R\to\infty,\quad M_RW_R\le A_f,\quad
 \eta_R=m_c(H_R)\to0.
 \tag{CR17}
\]
The last limit uses critical magnetization continuity [P3].
The field comparison, proved first in finite free boxes, is
\[
 m_R(t)\le W_R m_c(t\|w_R\|_\infty),\qquad t>0.
 \tag{CR18}
\]
GHS makes \(v_R\) nonincreasing, and hence
\(v_R(t)\le t^{-1}\int_0^t v_R(s)\,ds=m_R(t)/t\).
Using CR7--CR8 gives
\[
 \boxed{\quad
 \begin{split}
 \Pr(\Theta_R>t)
   &\le \min\!\left\{1,\frac{W_Rm_c(t\|w_R\|_\infty)}t\right\},\\
 \Pr(A_R>t)
   &\le \min\!\left\{1,\frac{2W_Rm_c(t\|w_R\|_\infty)}t\right\}.
 \end{split}
 \quad}
 \tag{CR19}
\]
For the second inequality, on \(A_R>t\) the integrand
\(A_R^2/(A_R^2+t^2)\) is at least \(1/2\).

For sufficiently large \(R\), \(\eta_R\le1\). With
\(U_R=W_R\sqrt{\eta_R}\le W_R\), the physical field everywhere is
at most \(H_R\sqrt{\eta_R}\le H_R\). Therefore
\[
 \Pr(\Theta_R>U_R)\le\sqrt{\eta_R},\qquad
 \Pr(A_R>U_R)\le2\sqrt{\eta_R}.
 \tag{CR20}
\]
At \(L_R=\eta_R^{1/4}/\sqrt{B_R}\), CR9 gives
\(\Pr(\Theta_R<L_R)\le\sqrt{\eta_R}/2\). Consequently
\[
 \boxed{\quad
 \int_{L_R}^{U_R}[-F_R'''(t)]\,dt
 \ge1-\frac32\sqrt{\eta_R},\qquad
 \sup_{0\le t\le U_R}tM_R\le A_f\sqrt{\eta_R}\to0.
 \quad}
 \tag{CR21}
\]
This is the detailed version of CR4. The interval is nonempty for
all large \(R\): PE12 gives
\[
 \frac{L_R}{U_R}
 =\frac{\eta_R^{-1/4}}{W_R\sqrt{B_R}}
 \le\sqrt{8/3}\,\eta_R^{3/4}\to0.
\]

For a fixed \(\delta\in(0,1/2)\), another useful form is
\[
 \Pr\left\{
 \sqrt{\frac{2\delta}{B_R}}\le\Theta_R
       \le\frac{W_R\eta_R}{\delta}\right\}\ge1-2\delta
 \tag{CR22}
\]
for all large \(R\) with \(\eta_R\le\delta\).
Both endpoints follow from the same two inequalities. Thus the
response is bounded away from times much smaller than \(B_R^{-1/2}\),
and almost all of it occurs at times \(o(W_R)\). Neither endpoint is
proved uniformly bounded.

### Interface to a companion total-variation transfer

The time law in CR7 is the marginal of the positive field-response
measure
\[
 w_iw_jw_k[-\kappa_{3,\mu_t}(\sigma_i,\sigma_j,\sigma_k)]
                  \,dt
\]
after summing its three source labels. This identification is just
multilinearity; the spatial and hard-pin transfer is left to the
companion work.

If a companion theorem bounds by \(\varepsilon_R\) the
total-variation distance between \(\mathcal L(\Theta_R)\) and a
normalized hard-pin nonlinear response-time law, then that law gives
\([L_R,U_R]\) probability at least
\[
 1-\frac32\sqrt{\eta_R}-\varepsilon_R.
 \tag{CR23}
\]
Here total-variation distance means the supremum of event
probability differences. It also bounds the error for any bounded
time observable by \(2\varepsilon_R\) times its supremum norm.
The window may depend on \(R\); total variation still applies.
No proof of the companion transfer is claimed in this note. The completed
companion [nonlinear-response-measure.md](nonlinear-response-measure.md),
NM1 and NM22, proves the full time-and-three-source transfer with
\(\varepsilon_R\le(2+\tfrac52A_f)\eta_R\); its NM33 applies CR23.

## 5. The mean-time obstruction and the precise remaining gap

Since \(v_R=m_R'\), CR7 and monotone convergence give
\[
 \boxed{\quad
 E\Theta_R=\int_0^\infty v_R(t)\,dt
       =m_R(\infty)-m_R(0)=W_R.
 \quad}
 \tag{CR24}
\]
This uses the actual attainable upper value \(W_R\), not merely a
loose support estimate.

The mean is carried almost entirely beyond \(W_R\), despite the
vanishing probability there. Indeed CR19 at \(t=W_R\) gives
\(\Pr(\Theta_R>W_R)\le\eta_R\). Splitting at \(U_R\) yields
\[
 \begin{gathered}
 E[\Theta_R\mathbf1_{\{\Theta_R\le W_R\}}]
 \le U_R+W_R\Pr(\Theta_R>U_R)
 \le2W_R\sqrt{\eta_R},\\
 \boxed{\quad
 E[\Theta_R\mathbf1_{\{\Theta_R>W_R\}}]
 \ge W_R(1-2\sqrt{\eta_R}),\qquad
 \Pr(\Theta_R>W_R)\le\eta_R.
 \quad}
 \end{gathered}
 \tag{CR25}
\]

For any fixed \(a>0\), CR19 at \(t=aW_R\) also gives
\(\Pr(\Theta_R/W_R>a)\le m_c(aH_R)/a\to0\).
This proves CR5. The variables \(\Theta_R/W_R\) are not uniformly
integrable: their means equal one while they converge to zero in
probability. CR25 is a quantitative form of this obstruction.
Consequently the total-variation interface CR23 alone cannot
transfer CR24, positive moments, or unbounded logarithmic
observables to a different response law. Such transfers need their
own tail control.

The root formula answers the crossover question at the level
actually supported by the estimates. Binder fixes the single
inverse-square moment
\[
 B_R=6E A_R^{-2},
\]
while CR3 links the **whole** root probability distribution to the
whole positive response-time distribution. CR9 supplies the
\(B_R^{-1/2}\) lower time scale. It supplies no upper quantile at
that scale, and no such upper quantile has been established here
using the original model's stronger global row bounds.

The scalar first-zero criterion, rational magnetization lower bound
and its optimization already occur in [O1--O3]. Repeating that
optimization, or improving its constant, would not turn CR21 into
a fixed-time response floor. A spatial/current estimate is still
needed to place a positive amount of this actual response at some
fixed \(t\), or equivalently to prove a positive original-source
Binder amplitude by another route. The current result instead
specifies the positive time measure to which such an estimate must
apply, gives its exact spectral comparison, and excludes a
mean-time argument based only on unweighted total variation.

## Sources and inherited scope

The repository historical sources are pinned to
ising-model@ad44e35149b82033b1705c47aabe30227b469c73. Relevant proofs
were read; no old file is modified.

- **[O1]** [lee-yang-route.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/lee-yang-route.md),
  blob a0bc902f8d873a57e828254676ca3b4edf3f3c60.
  The scalar product, fixed-response/first-zero/Binder criterion and
  homogeneous-field comparison are preexisting.
- **[O2]** [magnetic-saturation-mesoscopic-defect.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/magnetic-saturation-mesoscopic-defect.md),
  blob b84f5e26273e79c259537f97cc5d2a623e756882.
  Its all-root Cauchy--Schwarz magnetization bound and hard-support
  saturation estimate are inherited.
- **[O3]** [magnetic-root-measure-batch-07.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/magnetic-root-measure-batch-07.md),
  blob c7bd273ae8ea70851906ae75f338b375192505ce.
  MR9--MR19 already give saturation, higher-cumulant lower bounds
  and the rational magnetic-envelope optimization.
- **[O4]** [pressure-mellin-flow-batch-06.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/pressure-mellin-flow-batch-06.md),
  blob 77c831bb8a33bcf4a4d6a37f3a83c39eb78daa0e.
  PL13--PL19 contain the product and positive pressure-weighted
  Mellin root budget; CR14--CR16 concern the different response-time
  probability measure.
- **[P1]** Charles M. Newman, *Inequalities for Ising Models and
  Field Theories which Obey the Lee--Yang Theorem*, Communications
  in Mathematical Physics 41 (1975), 1--9,
  [primary paper](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf),
  Theorem 1 and Proposition 2.
- **[P2]** Joel L. Lebowitz, *GHS and other Inequalities*,
  Communications in Mathematical Physics 35 (1974), 87--92,
  [primary paper](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf),
  equation (1.8). Only ordinary nonnegative-field GHS is used.
- **[P3]** Michael Aizenman, Hugo Duminil-Copin and Vladas Sidoravicius,
  *Random Currents and Continuity of Ising Model's Spontaneous
  Magnetization*, Communications in Mathematical Physics 334 (2015),
  719--742, [arXiv:1311.1937v3](https://arxiv.org/abs/1311.1937v3).
  Critical magnetization continuity, already applied in PE9--PE12,
  pays \(\eta_R\to0\); no magnetic exponent is used.
