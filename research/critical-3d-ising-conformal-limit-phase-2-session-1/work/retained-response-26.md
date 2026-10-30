# The complete overlap channel at the Curie–Weiss quartic point

Twenty-seventh exploration batch for phase-2-session-1. Date: 2026-10-31 (Asia/Shanghai). The repository guide and complete unit ENTRY.md were read. This is a self-contained author exploration derivation, without an independent audit or a literature-priority claim.

## Outcome and model boundary

There is a complete-response mechanism outside the previously paid forest classes. For the original Curie–Weiss ferromagnet with pair couplings \(J_{ij}=1/N\), retain the source equal to the sum of **all** original spins and observe **all** original overlaps through independent coordinate Gaussian channels. The optimal uniform diagonal allocation has a positive limiting signal, each individual source factor tends to zero, and the spin covariance operator diverges.

The entire two-source prediction experiment has a limit described by two independent quartic amplitudes \(a,b\) and one Gaussian observation of their product. Its even source response is nonzero and of order \(t^2\), while its odd response starts at order \(t\). An explicit positive physical window follows from quartic exponential moments. No distinct-support cumulant series or pointwise posterior covariance estimate is used.

The transfer concerns complete conditional expectations. Weak convergence of a statistic alone would not establish it. The proof below pays this transfer by compact-parameter \(L^1\) likelihood approximation, a bounded-loss variational estimate, and uniform source-moment truncation.

This is a theorem for the stated sequence of complete graphs, not a reduction or an approximation theorem for the critical cubic lattice. Its use here is to isolate a mechanism in which collective amplitudes can be resummed before applying a source-relative response bound.

## 1. Original source, exact mixture, and admissible signal

On \(N\) vertices use the original zero-field probability
\[
\mu_N(\sigma)=Z_N^{-1}
 \exp\left\{\frac1{2N}\left(\sum_{i=1}^N\sigma_i\right)^2\right\},
\qquad \sigma_i\in\{-1,1\}.
\]
The diagonal part of the displayed square is constant; the original pair coupling is \(1/N\). Let \(\sigma,\tau\) be independent replicas and retain
\[
X_N=\sum_i\sigma_i,\quad X'_N=\sum_i\tau_i,\quad
C_N=EX_N^2,\quad F_N=X_N^2/C_N,\quad R_N=X_NX'_N/C_N,
\quad q_i=\sigma_i\tau_i.
\tag{CQ1}
\]

Completing a Gaussian square gives an exact auxiliary variable \(x\) with density proportional to

\[
\exp\{N(\log\cosh x-x^2/2)\}\,dx.
\]

Conditional on \(x\), all original spins are independent with mean \(\tanh x\). Put \(a=N^{1/4}x\), and let \(\pi_N\) denote its density:
\[
\pi_N(a)=\mathcal Z_N^{-1}
\exp\left\{N\left[\log\cosh(N^{-1/4}a)
                    -\frac{a^2}{2\sqrt N}\right]\right\}.
\tag{CQ2}
\]
Use an independent variable \(b\) with the same density for the second replica.

For every fixed real \(a\), the exponent in CQ2 tends to \(-a^4/12\). This convergence holds with all polynomial moments. Here is a direct tail payment. The function

\[
h(x)=x^2/2-\log\cosh x
\]

has \(h''(x)=\tanh^2x\), so for a numerical \(c_0>0\),

\[
h(x)\ge c_0x^4\quad (|x|\le1),\qquad
h(x)\ge c_0x^2\quad (|x|\ge1).
\]

The first inequality follows by integrating the lower bound \(\tanh^2x\ge c x^2\) on \([-1,1]\); the second follows from positivity and continuity of \(h(x)/x^2\) away from zero and its limit \(1/2\) at infinity. The normalizers in CQ2 have a uniform positive lower bound by integration over \([-1,1]\). The resulting densities are bounded by a fixed integrable multiple of \(\exp[-c_0\min(a^4,a^2)]\). Dominated convergence proves the asserted moment convergence and convergence of densities in \(L^1\).

The tails at finite \(N\) eventually have Gaussian, rather than quartic, decay in the rescaled variable. In particular no finite-\(N\) positive quartic exponential moment is asserted. Uniform polynomial moments suffice for all truncations below; quartic exponential moments are used only after passage to the limiting density.

Write
\[
\pi(a)=\mathcal Z^{-1}e^{-a^4/12},\qquad
c=E_\pi a^2=\sqrt{12}\,\frac{\Gamma(3/4)}{\Gamma(1/4)},\qquad
E_\pi a^4=3,\qquad E_\pi a^6=9c.
\tag{CQ3}
\]
The moments follow by substitution in the defining integrals, or by integration by parts \(E a^{k+4}=3(k+1)E a^k\) for nonnegative even \(k\).

Conditional independence also gives, for every fixed finite moment order,

\[
\frac{X_N}{N^{3/4}}-a\longrightarrow0
\quad\hbox{in }L^p.
\]

Indeed the conditional mean differs from \(a\) by at most \(N^{-1/2}|a|^3/3\), using \(|x-\tanh x|\le |x|^3/3\). A centered \(2k\)-th moment of the sum of independent bounded spins is at most a constant depending on \(k\) times \(N^k\): expand the sum and observe that every nonzero term has each index appearing at least twice. After division by \(N^{3k/2}\), this tends to zero. CQ2 pays all moments of the mean error. Consequently
\[
\frac{C_N}{N^{3/2}}\longrightarrow c,\qquad
\left\|F_N-\frac{a^2}{c}\right\|_2\longrightarrow0,
\qquad
\left\|R_N-\frac{ab}{c}\right\|_2\longrightarrow0.
\tag{CQ4}
\]
The same facts give \(EX_N^4/N^3\to3\). All these assertions concern the original source; \(a,b\) have not replaced its finite-\(N\) definition.

For distinct \(i,j\), exchangeability gives

\[
g_N=G_{ij}=\frac{C_N-N}{N(N-1)},\qquad
K_{ii}=1,\quad K_{ij}=g_N^2.
\]

Let \(\lambda_N=1+(N-1)g_N^2\) and observe every site with \(u_N^2=1/\lambda_N\). This is admissible because \(\lambda_N\) is the largest eigenvalue of \(K\). It is also the optimal diagonal allocation for this source: the feasibility constraint is convex in squared strengths, permutation averaging preserves the objective and feasibility, and a uniform squared strength cannot exceed \(1/\lambda_N\). The convexity follows from the equivalent constraint \(K^{1/2}\operatorname{diag}(u_i^2)K^{1/2}\preceq I\): the two corresponding positive matrices have the same nonzero eigenvalues. Since \(EX_N\sigma_i=C_N/N\),
\[
\begin{aligned}
h_{i,N}&=C_N/N^2\sim cN^{-1/2},&
u_N^2&\longrightarrow\frac1{1+c^2},\\
A_N&=Nu_N^2h_{i,N}^2
     \longrightarrow A_\infty:=\frac{c^2}{1+c^2}>0,&
\|G_N\|_{\rm op}&=C_N/N\sim c\sqrt N\longrightarrow\infty.
\end{aligned}
\tag{CQ5}
\]
Thus this mechanism has genuinely diffuse source factors and a growing collective spin mode.

## 2. The full original Gaussian likelihood

At fixed \(t>0\), let

\[
Y_i=\sqrt{s_N}\,q_i+Z_i,\qquad s_N=tu_N^2\longrightarrow s=\frac{t}{1+c^2},
\]

with independent standard Gaussian noises. Conditional on \(a,b\), the \(q_i\)'s are independent, with common mean

\[
d_N(a,b)=\tanh(N^{-1/4}a)\tanh(N^{-1/4}b).
\]

For \(s>0\), define the one-coordinate unbiased Gaussian-mixture measure

\[
\nu_s(dy)=\tfrac12[\varphi(y-\sqrt s)+\varphi(y+\sqrt s)]\,dy,
\quad r_s(y)=\tanh(\sqrt s\,y),\quad
\eta(s)=\int r_s(y)^2\nu_s(dy).
\]

Relative to \(\nu_{s_N}^{\otimes N}\), the **entire** original conditional output likelihood is exactly
\[
L_N(a,b;Y)=\prod_{i=1}^N[1+d_N(a,b)r_{s_N}(Y_i)].
\tag{CQ6}
\]
The reference measure is used only for this likelihood calculation. The actual source and output law are its mixture with \(\pi_N(a)\pi_N(b)\).

Set

\[
S_N=N^{-1/2}\sum_i r_{s_N}(Y_i),\qquad
Q_N=N^{-1}\sum_i r_{s_N}(Y_i)^2,\qquad \alpha=\eta(s).
\]

Under the reference measure, \(S_N\Rightarrow N(0,\alpha)\), \(Q_N\to\alpha\) in \(L^2\), and \(E_0e^{zS_N}\le e^{z^2/2}\) for every real \(z\). The last bound follows from the centered, independent, bounded summands; the central limit theorem applies to this bounded triangular array, with variances converging to \(\alpha\).

On every box \(|a|,|b|\le M\),

\[
\sqrt N d_N=ab+O_M(N^{-1/2}),\qquad
Nd_N^2=a^2b^2+O_M(N^{-1/2}),\qquad
N|d_N|^3=O_M(N^{-1/2}).
\]

Taylor expansion of \(\log(1+d_Nr_i)\), with its remainder uniformly bounded on this box, therefore gives
\[
\log L_N(a,b;Y)
=abS_N-\tfrac12\alpha a^2b^2+o_{P_0}(1),
\]
uniformly on the box. More strongly,
\[
E_0\sup_{|a|,|b|\le M}
\left|L_N(a,b;Y)
-\exp\{abS_N-\tfrac12\alpha a^2b^2\}\right|\longrightarrow0.
\tag{CQ7}
\]
For the last assertion, the uniform log error is bounded by a constant depending on \(M\) times \(N^{-1/2}(1+|S_N|)+|Q_N-\alpha|\). Both the likelihood and its approximation are bounded on the box by a fixed multiple of \(\exp(C_M|S_N|)\); the displayed exponential-moment bound gives uniform integrability. Uniform convergence in probability followed by this bound proves CQ7.

The score \(S_N\) need not be an exactly sufficient statistic at finite \(N\). CQ7 is the payment for its use in the limiting experiment.

## 3. Why the complete predictors converge

The following elementary stability fact is useful. If a target \(H\) obeys \(|H|\le B\), then for any joint law of \((H,Y)\),
\[
E[E(H\mid Y)^2]
=\sup_{|v|\le B}E[2Hv(Y)-v(Y)^2].
\tag{CQ8}
\]
The optimizer is \(v(Y)=E[H\mid Y]\). The absolute value of the integrand is at most \(3B^2\), so this prediction norm changes by at most \(6B^2\operatorname{TV}(P,Q)\) when the joint law changes from \(P\) to \(Q\), with total variation defined as the supremum over events.

First condition the latent prior on \(|a|,|b|\le M\), and take a bounded target continuous in \(a,b\). CQ7, together with the \(L^1\) convergence of \(\pi_N\), replaces the whole output experiment by the likelihood

\[
\ell(a,b;z)=\exp(abz-\alpha a^2b^2/2)
\]

evaluated at \(z=S_N\), at vanishing total-variation cost. If necessary, normalize the approximating joint measure: its total mass tends to one by CQ7. CQ8 controls the resulting change in the prediction norm.

For this approximating experiment, write \(p_M(z)=\int\ell(a,b;z)\pi^{M}(da)\pi^{M}(db)\) and \(n_M(z)=\int H(a,b)\ell(a,b;z)\pi^{M}(da)\pi^{M}(db)\). Its prediction norm is the reference expectation of \(n_M(S_N)^2/p_M(S_N)\), up to the normalizing mass tending to one. The ratio is continuous, since \(p_M>0\); if \(|H|\le B\), it is bounded by \(B^2p_M(z)\le B^2e^{M^2|z|}\). The reference central limit theorem and the uniform exponential moments hence give the prediction norm for the limiting Gaussian reference \(z\sim N(0,\alpha)\).

Next remove the compact prior restriction. Its total-variation cost is the prior probability outside the box, which tends to zero uniformly in \(N\) by CQ2. For bounded targets, CQ8 pays this step. Finally clip the targets \(a^2/c-1\) and \(ab/c\) at level \(B\). The inequality

\[
\|E[H-H_B\mid Y]\|_2\le\|H-H_B\|_2
\]

and the uniform polynomial moments in CQ2 allow \(B\to\infty\), uniformly in \(N\). CQ4 transfers this conclusion to \(F_N-1,R_N\). This establishes complete-predictor convergence, not merely convergence of their correlations with one chosen statistic.

In the final limit let \(a,b\) be independent with density \(\pi\), let \(Z\sim N(0,1)\) be independent, and put \(T=ab\). The limiting observation is \(W_\alpha=\sqrt\alpha T+Z\). For each fixed \(t>0\),
\[
\boxed{\begin{aligned}
\operatorname{Var}(E[F_N\mid Y_1,\ldots,Y_N])
&\longrightarrow I_{\rm e}(\alpha)
:=E\left[E\left[\frac{a^2}{c}-1\,\middle|\,W_\alpha\right]^2\right],\\
E[E[R_N\mid Y_1,\ldots,Y_N]^2]
&\longrightarrow I_{\rm o}(\alpha)
:=E\left[E\left[\frac{ab}{c}\,\middle|\,W_\alpha\right]^2\right],\\
\alpha&=\eta\left(\frac{t}{1+c^2}\right).
\end{aligned}}
\tag{CQ9}
\]

The exact coordinate-channel physical comparison remains present before taking the limit. Therefore, writing \(\Delta_N\) for its odd-minus-even contrast,
\[
\Delta_N(t)\longrightarrow
\Delta_\infty(t):=I_{\rm o}(\alpha)-I_{\rm e}(\alpha)
\le\delta_\infty
=\frac32\left(1-\frac1{c^2}\right).
\tag{CQ10}
\]
Here the physical deficit limit follows from CQ3–CQ4. CQ10 is obtained from the full original coordinate observations, not by assuming that an arbitrary positive compression preserves the physical upper comparison. This distinction is required by PX5–PX20 in [overlap-compression-24.md](overlap-compression-24.md).

## 4. Paying the complete limiting even response

Since \(ET^2=c^2\), projection onto the linear function of \(W_\alpha\) gives, for every \(\alpha\ge0\),
\[
I_{\rm o}(\alpha)\ge\frac{\alpha c^2}{1+\alpha c^2}.
\tag{CQ11}
\]
The even source \(f=a^2/c-1\) has \(Ef=0\) and \(EfT=0\). Relative to standard Gaussian measure, define the actual output density and source numerator
\[
D_\alpha(w)=E e^{\sqrt\alpha wT-\alpha T^2/2},\qquad
N_\alpha(w)=E f e^{\sqrt\alpha wT-\alpha T^2/2}.
\]
Jensen pays the complete denominator:
\[
D_\alpha(w)\ge e^{-\alpha c^2/2},\qquad
I_{\rm e}(\alpha)=\int\varphi(w)\frac{N_\alpha(w)^2}{D_\alpha(w)}\,dw.
\tag{CQ12}
\]
No dimension enters this lower bound because the collective amplitudes were retained and integrated before applying it.

Let \((f',T')\) be an independent copy. Gaussian integration gives

\[
\int\varphi N_\alpha^2=E[ff'e^{\alpha TT'}].
\]

For \(0\le\alpha<1/3\), all absolute integrals used here are finite by the bound below. Since the constant and linear terms have zero expectation, and \(|e^x-1-x|\le x^2e^{|x|}/2\),
\[
\boxed{\quad
I_{\rm e}(\alpha)
\le\frac{\alpha^2}{2}e^{\alpha c^2/2}
\left(E[|f|T^2e^{\alpha T^2/2}]\right)^2.
\quad}
\tag{CQ13}
\]
In this estimate \(|TT'|\le(T^2+T'^2)/2\) separates the two copies. It is a bound on the complete predictor under its actual output density.

Use \(a^2b^2\le(a^4+b^4)/2\) and \(|f|\le a^2/c+1\). If \(r=1-3\alpha>0\), the explicit quartic integrals give

\[
E[a^{2k}e^{\alpha a^4/4}]=r^{-(2k+1)/4}E a^{2k}.
\]

It follows that
\[
\boxed{\quad
E[|f|T^2e^{\alpha T^2/2}]
\le 3(1-3\alpha)^{-2}
   +c^2(1-3\alpha)^{-3/2}.
\quad}
\tag{CQ14}
\]
Thus the complete even response is paid at fixed positive time without a sum over distinct observed supports.

For an explicit window, set
\[
L=\frac12e^{c^2/24}
 \left[3(4/3)^2+c^2(4/3)^{3/2}\right]^2,\qquad
\alpha_*=
\min\left\{\frac1{12},\frac1{c^2},\frac{c^2}{4L}\right\}>0.
\tag{CQ15}
\]
For \(0<\alpha\le\alpha_*\), CQ13–CQ14 give \(I_{\rm e}\le L\alpha^2\le c^2\alpha/4\), while CQ11 gives \(I_{\rm o}\ge c^2\alpha/2\).

The elementary one-bit channel bounds are \(s/(1+s)\le\eta(s)\le s\): the first is its linear prediction bound, and the second follows, for example, from the paid scalar filtering calculation ER7 in [retained-response-13.md](retained-response-13.md). Therefore
\[
\boxed{\quad
0<t\le(1+c^2)\alpha_*\quad\Longrightarrow\quad
\Delta_\infty(t)
\ge\frac{c^2\alpha}{4}
\ge\frac{c^2t}{4(1+c^2+t)}
\ge\frac18tA_\infty>0.
\quad}
\tag{CQ16}
\]
At each such fixed \(t\), CQ9 yields the same strict positivity for all sufficiently large finite \(N\), with any smaller fixed constant. This statement does not claim a finite-\(N\) error uniform down to \(t=0\).

The even response in this example is genuinely present. Since \(E[fT^2]=3-c^2>0\), its projection onto \(W_\alpha^2\) gives
\[
I_{\rm e}(\alpha)\ge
\frac{\alpha^2(3-c^2)^2}
 {2+4\alpha c^2+\alpha^2(9-c^4)}>0
\qquad (\alpha>0).
\tag{CQ17}
\]
Here \(ET^4=9\), and \(c^2<3\) follows from the strict positivity of \(\operatorname{Var}(a^2)\). CQ13–CQ14 and Gaussian polynomial expansion near zero also give the exact leading terms
\[
I_{\rm e}(\alpha)=\frac12(3-c^2)^2\alpha^2+o(\alpha^2),
\qquad I_{\rm o}(\alpha)=c^2\alpha+o(\alpha),
\qquad \Delta_\infty(t)=A_\infty t+o(t).
\tag{CQ18}
\]
For clarity, the first expansion follows by \(L^2(\varphi)\) expansion of \(N_\alpha/\alpha\) to \((3-c^2)(w^2-1)/2\). The absolute exponential moments paid in CQ14 control the remainder on a smaller fixed interval, while \(D_\alpha^{-1}\le e^{\alpha c^2/2}\) and pointwise \(D_\alpha\to1\) transfer it to the actual predictor norm. For the odd source the corresponding first term is \(c\sqrt\alpha w\). Finally \(\eta(s)/s\to1\) follows directly from \(\tanh(\sqrt sY)/\sqrt s\to Z\) and \(\tanh^2(\sqrt sY)/s\le Y^2\) with \(Y=\sqrt sQ+Z\).

## 5. The actual four-distinct source tensor stays nonzero

The same model makes it possible to locate the distinct-support sectors without bounding their infinite hierarchy. For a fixed set \(S\) of \(m\) distinct sites, put

\[
\mu_{m,N}=E\prod_{i\in S}\sigma_i
=E_{\pi_N}\tanh(N^{-1/4}a)^m.
\]

For fixed even \(m\), \(N^{m/4}\mu_{m,N}\to M_m:=E_\pi a^m\). Exact expansion of \(X_N^2\) according to whether its two indices are inside or outside \(S\) gives
\[
\begin{aligned}
E\left[X_N^2\prod_{i\in S}\sigma_i\right]
={}&[N+2m(N-m)]\mu_{m,N}
   +m(m-1)\mu_{m-2,N}\\
 &+(N-m)(N-m-1)\mu_{m+2,N}.
\end{aligned}
\tag{CQ19}
\]
For \(m=0\), the term with \(\mu_{-2,N}\) is absent. Odd spin moments vanish. Independence of the two replicas then implies

\[
N^{m/2}E[(F_N-1)q_S]
\longrightarrow \frac{M_{m+2}M_m}{c}-M_m^2
=E[fT^m],
\qquad N^{m/2}E q_S\longrightarrow E T^m.
\]

The same estimates hold for all sublists of a fixed \(S\). Every product appearing in the finite cumulant partition formula has total site degree \(m\). Therefore
\[
N^{m/2}\operatorname{cum}(F_N-1,(q_i)_{i\in S})
\longrightarrow\kappa_m:=\operatorname{cum}(f,\underbrace{T,\ldots,T}_{m}).
\tag{CQ20}
\]
This is a fixed-order limit; no exchange with a sum over growing orders is made.

Using CQ3 gives

\[
\kappa_2=3-c^2,\qquad
\kappa_4=18-18c^2+6c^4=6(c^4-3c^2+3)>0.
\]

For the original admissible allocation and the RS12 distinct-support budgets,
\[
\boxed{\quad
\mathcal J_{2,N}\longrightarrow
\frac{(3-c^2)^2}{2(1+c^2)^2},\qquad
\mathcal J_{4,N}\longrightarrow
\frac{[18-18c^2+6c^4]^2}{24(1+c^2)^4}>0.
\quad}
\tag{CQ21}
\]
The factor \(m!\) arises from \(\binom Nm\sim N^m/m!\), not from repeated observed coordinates. Thus the full limiting even response was not obtained by making the four-distinct coefficient disappear. It was obtained by retaining the actual collective amplitudes and paying their complete channel denominator.

## Scope and next use

The original graph has \(N(N-1)/2\) interacting edges and an unbounded total interaction weight. The proof does not use a forest reduction, a bounded number of cyclic defects, independent unconditioned overlaps, or a worst-output covariance bound. It keeps all original spins in the source and all original overlap coordinates in the observation. The asymptotic scalar experiment is justified for the stated Bayesian source laws by CQ7–CQ9; it is not an unqualified finite-\(N\) physical compression.

The general complete-channel theorem RS11 in [retained-response-25.md](retained-response-25.md) remains valid, and CQ21 identifies two of its actual coefficients in this model. No uniform RS15 radius is inferred from fixed-order convergence. The new mechanism instead resums the latent product \(ab\) before bounding the response. The companion [support obstruction](overlap-support-26.md) explains why a general uniform radius is too strong even on some forests; [overlap-score-26.md](overlap-score-26.md) gives the complementary hidden-binary-sign limit. Here the quartic amplitudes retain a nonzero even response and all original vertex source factors vanish.

For the original critical cubic lattice, no exact two-amplitude mixture or corresponding source-sensitive likelihood approximation has been proved. Establishing such a retained collective description, or paying the distinct-source/current geometry directly, remains necessary. The all-scale signal floor, fixed pure-power normalization, full real-spacing limit, Schwartz mixed moments, complete OS property and Möbius/SCT covariance are not advanced by simply identifying this complete-graph model theorem.
