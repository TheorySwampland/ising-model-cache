# Collective magnetic response as a conditional covariance budget

Date: 2026-10-27, America/Los_Angeles. Continuation from main 5e7de51cf399f88fe37e7fe1cbe8df2a60bc04ef. This unit's complete ENTRY.md was read on continuation. This is forward exploration, with no independent audit or novelty claim.

The one-coordinate conditional identity below is inherited from session 1, magnetic-inverse-01.md, and its sign adopts the previously identified Phase 1 signed absolute-field covariance comparison. The development here is an infinite-volume integrated representation of the collective remainder, together with a quantitative reduction for a finite continuum source. All conditional quantities use the actual Ising probability law at the specified field.

## 1. Main result for a continuum source

Write b(a)=P^(-1)(a^3). Fix a nonnegative real Schwartz source psi and an arbitrary real Schwartz test f. Put

\[
w_i=b(a)\psi(ai),\qquad
X_{a,\psi}=\sum_iw_i\sigma_i,\qquad
Z_{a,f}=b(a)\sum_i f(ai)\sigma_i.
\tag{CR1}
\]

At each fixed a these are bounded random variables, since their lattice coefficients are absolutely summable. The measure

\[
d\mu_{a,t,\psi}
=\frac{e^{tX_{a,\psi}}}{E_\mu e^{tX_{a,\psi}}}\,d\mu,
\qquad t\ge0,
\tag{CR2}
\]

is a finite-source tilt of the original prescribed infinite-volume critical free state. It is not the homogeneous thermodynamic field experiment.

Let m_i(t)=E_t sigma_i, v_i(t)=1-m_i(t)^2, and
c_i^f(t)=Cov_t(Z_(a,f),sigma_i). Define the actual single-pin conditional covariance difference

\[
\Delta_i^{f,g}(t)=
\operatorname{Cov}_t(Z_{a,f},Z_{a,g}\mid\sigma_i=-1)
-\operatorname{Cov}_t(Z_{a,f},Z_{a,g}\mid\sigma_i=+1).
\tag{CR3}
\]

Each pin event has positive probability. A coefficient of sigma_i in either Z is constant under the conditioning and therefore causes no ambiguity in (CR3).

Define two bilinear forms on the tests:

\[
\begin{aligned}
\mathcal A_{a,\psi}(t;f,g)
&=\sum_iw_i\,\frac{2m_i(t)}{v_i(t)}
 c_i^f(t)c_i^g(t),\\
\mathcal Q_{a,\psi}(t;f,g)
&=\sum_iw_i\,\frac{v_i(t)}2
 \Delta_i^{f,g}(t).
\end{aligned}
\tag{CR4}
\]

They are positive semidefinite in f,g. The sign of mathcal Q uses the adopted signed conditional comparison; entrywise GHS alone is not substituted for that result.

The exact response identity is

\[
\boxed{
-\frac{d}{dt}\operatorname{Cov}_t(Z_{a,f},Z_{a,g})
=\mathcal A_{a,\psi}(t;f,g)
{}+\mathcal Q_{a,\psi}(t;f,g).
}
\tag{CR5}
\]

Its integrated conditional budget is

\[
\mathcal J_{a,\psi}(T;f,g)
=\int_0^T\mathcal Q_{a,\psi}(t;f,g)\,dt.
\tag{CR6}
\]

For every fixed finite T and every s>3 there is a constant depending on T,psi,s and beta_c, but not on small a or f, such that

\[
\boxed{
\begin{aligned}
0&\le
\operatorname{Var}_0 Z_{a,f}
-\operatorname{Var}_{a,T,\psi} Z_{a,f}
-\mathcal J_{a,\psi}(T;f,f)\\
&=\int_0^T\mathcal A_{a,\psi}(t;f,f)\,dt\\
&\le C_{T,\psi,s}\,q_s(f)^2 b(a)^2a^{-4}
\le C_{T,\psi,s}\,q_s(f)^2a^{1/2},
\end{aligned}
}
\qquad
q_s(f)=\sup_x(1+|x|)^s|f(x)|.
\tag{CR7}
\]

Consequently the covariance response to a fixed continuum source is, up to an O(a^(1/2)) error, exactly the source-weighted integrated single-pin covariance asymmetry. The estimate holds at all small real meshes and assumes no exponent or noncollapse input. If psi has compact support, only pins inside that physical support occur in the budget.

The first term in (CR4) is also

\[
\mathcal A_{a,\psi}(t;f,f)
=2\sum_i w_i m_i(t)\,
\operatorname{Var}_t\!\left(E_t[Z_{a,f}\mid\sigma_i]\right).
\tag{CR8}
\]

Thus the integrated sum of the one-spin linear-predictor contributions vanishes. The remaining contribution measures how the conditional covariance of the other spins differs under the two pin signs. This is a nonlinear conditional statistic.

## 2. The inherited single-coordinate identity and its exact state

On a finite pairwise ferromagnetic graph with nonnegative fields, let C be the covariance matrix. Conditional on sigma_i=+1 or -1, let Sigma_i^+ and Sigma_i^- be the covariance matrices on the other sites. Write a tilde for extension by a zero row and column at i.

The identity in session 1, magnetic-inverse-01.md, (I11), is

\[
-\partial_{h_i}C
=\frac{2m_i}{1-m_i^2}
 Ce_i e_i^{\mathsf T}C
{}+\frac{1-m_i^2}{2}
\widetilde{(\Sigma_i^--\Sigma_i^+)}.
\tag{CR9}
\]

It is a binary conditional-expectation calculation. If the other-spin conditional means differ by twice a vector a_i, then C e_i has other components v_i a_i. Differentiating the law of total covariance in h_i gives (CR9), including both conditional means. There is no replacement by an uncentered moment.

The two conditional graphs have fields h_(not i)+J_(i,not i) and h_(not i)-J_(i,not i). The first is nonnegative and dominates the absolute value of the second. The adopted Phase 1 signed covariance comparison therefore gives

\[
\widetilde{(\Sigma_i^--\Sigma_i^+)}\succeq0.
\tag{CR10}
\]

The conditional minus graph can contain fields of both signs. Ordinary nonnegative-field GHS would not, by itself, justify (CR10).

The same identity and comparison hold for bounded summable sources in the prescribed infinite critical state. First use finite free boxes and finite sources; local spin expectations and conditional expectations pass because both pin events have positive limiting probability. Then truncate the summable sources. At each fixed a and bounded t interval the spin sums have deterministic finite bounds. The weighted sums over i in (CR4) converge absolutely: sum_i w_i is finite, the conditional variances are bounded by the squared deterministic source bounds, and v_i has a positive lower bound from finite energy.

The actual density (CR2) is obtained by this same deterministic source limit. Applying the chain rule to the field h_i(t)=t w_i in (CR9) proves (CR5). The first term is positive because m_i>=0 and w_i>=0; the second is positive by (CR10).

## 3. Paying the small predictor contribution without a critical exponent

Fix T>0 and suppose psi is not identically zero. Increasing its source field to the uniform field

\[
H_a=T b(a)\|\psi\|_\infty
\]

gives, by ferromagnetic monotonicity,

\[
0\le m_i(t)\le M(H_a)\qquad(0\le t\le T).
\tag{CR11}
\]

Critical continuity implies that M(H_a) tends to zero. In particular v_i(t)>=1/2 for all sufficiently small a, uniformly in i and t in this interval.

The actual pressure inequalities give hM(h)<=2P(h) and
P(sb)/P(b)<=max(s,s^2) for s>=0. Since P(b(a))=a^3,

\[
M(H_a)\le C_{T,\psi}\frac{a^3}{b(a)}.
\tag{CR12}
\]

No power behavior for M is used. The constant is harmless for fixed T and nonzero psi; the zero source makes every budget identically zero.

Next, every covariance under the nonnegative profile t w is nonnegative and, entrywise, at most its zero-field value G. Thus

\[
|c_i^f(t)|
\le b(a)\sum_x |f(ax)|G(x-i).
\tag{CR13}
\]

The actual lattice infrared bound G(z)<=C/(1+|z|) yields

\[
\boxed{
\sup_i\sum_x\frac{|f(ax)|}{1+|x-i|}
\le C_s q_s(f)a^{-2},\qquad s>3.
}
\tag{CR14}
\]

For an elementary proof, split at |x-i|=a^(-1). In the inner ball use ||f||_infinity and sum the inverse-distance kernel, giving O(a^(-2)). In the complement bound the kernel by a and use sum_x |f(ax)|<=C_s q_s(f)a^(-3). The argument is uniform in the center i.

Combining (CR11)--(CR14), the lower bound on v_i, and
sum_i w_i<=C_psi b(a)a^(-3), gives the pointwise bound

\[
\begin{aligned}
0\le\mathcal A_{a,\psi}(t;f,f)
&\le
C_{T,\psi,s}
\left(\frac{a^3}{b(a)}\right)
\left(b(a)a^{-3}\right)
\left(b(a)^2a^{-4}q_s(f)^2\right)\\
&\le C_{T,\psi,s}q_s(f)^2b(a)^2a^{-4}.
\end{aligned}
\tag{CR15}
\]

This is uniform for 0<=t<=T. Integrate it and use the classical critical lower pressure bound P(h)>=A h^(4/3), which implies b(a)<=C a^(9/4), to obtain (CR7).

Positive semidefiniteness and Cauchy--Schwarz give the mixed-test version:

\[
\left|
\int_0^T\mathcal A_{a,\psi}(t;f,g)\,dt
\right|
\le C_{T,\psi,s}q_s(f)q_s(g)a^{1/2}.
\tag{CR16}
\]

These bounds concern the actual integrated predictor term, not a surrogate Gaussian covariance or a fitted scaling ansatz.

## 4. Exact comparison with the collective homogeneous remainder

Keep the notation from magnetic-scale.md:

\[
d(h)=\int_0^h\frac{2M(u)}{1-M(u)^2}\,du,\quad
R_h=(G^{-1}+d(h)I)^{-1},\quad
B_h=R_h-C_h\succeq0,\quad
D_h=G-R_h\succeq0.
\tag{CR17}
\]

Here R_h denotes the pressure-dependent resolvent at homogeneous field h, not a box radius. Let

\[
\mathfrak B_a(f,g)=
\left\langle b(a)f(a\cdot),B_{b(a)}\,b(a)g(a\cdot)\right\rangle,
\quad
\mathfrak D_a(f,g)=
\left\langle b(a)f(a\cdot),D_{b(a)}\,b(a)g(a\cdot)\right\rangle.
\tag{CR18}
\]

If T||psi||_infinity<=1, the uniform field b(a) dominates the entire profile T b(a)psi. The adopted signed covariance order gives C_(b(a))<=C_(a,T,psi). Consequently

\[
\boxed{
0\le\mathcal J_{a,\psi}(T;f,f)
\le
\operatorname{Var}_0Z_{a,f}
-\operatorname{Var}_{a,T,\psi}Z_{a,f}
\le\mathfrak B_a(f,f)+\mathfrak D_a(f,f).
}
\tag{CR19}
\]

The already proved full-test result MS37, with its explicitly adopted frozen tangent clustering input, sends mathfrak D_a(f,f) to zero along all meshes. Thus any positive limiting local-source budget supplies a positive lower bound for the homogeneous collective remainder on that same observable.

This implication needs no identification of a homogeneous-field scaling limit with a local continuum tilt. Only the finite-mesh field order in (CR19) is used. The corresponding continuum non-Gaussian budget and its scalar zero-source refinement are developed separately in conditional-nonlinearity.md. Their noncollapse premises retain their own status.

## 5. The homogeneous collective remainder also has an unweighted pin budget

For a fixed homogeneous h>0, put

\[
v(h)=1-M(h)^2,\qquad
\alpha(h)=\frac{2M(h)}{v(h)}.
\tag{CR20}
\]

For a finitely supported lattice coefficient vector z, write W_z=sum_x z_x sigma_x and let

\[
Q_i^h[z,z]
=\frac{v(h)}2
\left\{
\operatorname{Var}_h(W_z\mid\sigma_i=-1)
-\operatorname{Var}_h(W_z\mid\sigma_i=+1)
\right\}\ge0.
\tag{CR21}
\]

Polarization defines Q_i^h[z,z']. Unlike the continuum-source budget, (CR21) has no profile weight at the pin: all sites respond to a homogeneous change of field.

The sum Q_h=sum_i Q_i^h converges on finite tests. To see this and justify global differentiation, set

\[
N_i^h=-\partial_{h_i}C_h\succeq0.
\]

Binary differentiation gives N_i^h(x,x)=2M(h)C_h(x-i). Positive-semidefinite Cauchy--Schwarz therefore implies

\[
0\le Q_i^h[z,z]\le N_i^h[z,z]
\le2M(h)\left(\sum_x|z_x|\sqrt{C_h(x-i)}\right)^2.
\tag{CR22}
\]

Since chi(h)=sum_x C_h(x)<infinity by MS26,

\[
\sum_i N_i^h[z,z]
\le2M(h)\chi(h)\|z\|_1^2<\infty.
\tag{CR23}
\]

### Paying the homogeneous derivative

This argument does not require a near-critical uniform correlation-length estimate. Around a fixed h>0, change the field by s on a finite set Lambda, with |s|<=h/2. All intermediate fields are at least h/2. Entrywise GHS bounds their covariance by C_(h/2), while the adopted signed comparison gives positive matrices N_i. The analogue of (CR22), with M replaced by 1, is

\[
N_i[z,z]\le
2\left(\sum_x|z_x|\sqrt{C_{h/2}(x-i)}\right)^2.
\tag{CR24}
\]

The right side is summable in i, uniformly in Lambda and s. For finite z its spatial tails tend to zero. Mixed tests are bounded by the associated Cauchy--Schwarz inequality.

Differentiate the finite-set field change, integrate over s, and then let Lambda increase to Z^3. Positive-field Gibbs-state uniqueness identifies the local limit with the homogeneous state at h+s. The uniform summable bound (CR24) pays the exchange with the sum over pin sites and the s integral. Continuity of the local correlations, together with the same domination, then gives the derivative at h. This proves the exact identity

\[
\boxed{
-\frac{d}{dh}C_h
=\alpha(h)C_h^2+Q_h
}
\tag{CR25}
\]

on finite tests. Summable tests follow by their deterministic coefficient truncation. The product C_h^2 is legitimate because C_h is a bounded convolution operator at h>0.

Define the two integrated forms

\[
A_h=\int_0^h\alpha(u)C_u^2\,du,
\qquad J_h=\int_0^h Q_u\,du.
\tag{CR26}
\]

For the lower endpoint first integrate (CR25) from epsilon to h. Critical continuity gives C_epsilon->G on finite tests as epsilon decreases to zero. Both integrands are positive. Thus their limits exist and

\[
\boxed{G-C_h=A_h+J_h.}
\tag{CR27}
\]

The endpoint finiteness does not presume finite zero-field susceptibility.

All homogeneous operators commute, since they are translation-invariant scalar covariance operators. The earlier resolvent comparison C_u<=R_u therefore implies C_u^2<=R_u^2. Since R_u'=-alpha(u)R_u^2,

\[
0\preceq A_h
\preceq\int_0^h\alpha(u)R_u^2\,du
=G-R_h=D_h.
\tag{CR28}
\]

Subtract (CR17) from (CR27) to obtain the precise comparison

\[
\boxed{
0\preceq J_h-B_h=D_h-A_h\preceq D_h.
}
\tag{CR29}
\]

Thus J_h is an unweighted integrated single-pin conditional-covariance budget for B_h, with an explicitly controlled positive error. At the pressure scale, MS37 sends that error to zero on every Schwartz test:

\[
\boxed{
\left\langle b(a)f(a\cdot),J_{b(a)}\,b(a)g(a\cdot)\right\rangle
=\mathfrak B_a(f,g)+o(1)
=\left\langle b(a)f(a\cdot),(G-C_{b(a)})\,b(a)g(a\cdot)\right\rangle+o(1).
}
\tag{CR30}
\]

The error statement uses precisely the earlier adopted tangent clustering package. The exact representations (CR25)--(CR29) use the actual-model conditional comparison and positive-field susceptibility bound, but not that continuum package.

## 6. A spatial tail at fixed positive field, and what it does not pay

Suppose z is supported in a finite set K. For pin sites i at distance greater than R from K, (CR22) and weighted Cauchy--Schwarz yield

\[
\begin{aligned}
\sum_{\operatorname{dist}(i,K)>R}Q_i^h[z,z]
&\le
2M(h)\|z\|_1
\sum_x|z_x|
\sum_{\operatorname{dist}(i,K)>R}C_h(x-i)\\
&\le
2M(h)\|z\|_1^2
\sum_{|y|>R}C_h(y).
\end{aligned}
\tag{CR31}
\]

For every fixed h>0, the right side tends to zero because chi(h) is finite. This is a genuine spatial localization statement for the conditional response at that field.

It is not uniform as h decreases to zero. In the target joint regime h=b(a), R comparable to a^(-1), no sufficiently small bound for the susceptibility tail on the right has been established. Substituting a fixed-h decay assertion into that joint regime would be an unpaid exchange of scales.

For a compact source psi, the local budget (CR6) avoids this particular spatial tail because its pin weights vanish outside the source support. That exact localization concerns which spin is pinned. It does not say that the conditional laws of the remaining spins depend only on a bounded neighborhood, nor that an iterated effective density has become local.

## 7. Source strength has an actual uniform endpoint budget

At fixed a the tilted source covariance in (CR5) is a smooth function of t. The pressure-family exponential bounds control all mixed tilted moments uniformly on every fixed real strength interval. Spin flip at t=0 gives

\[
\left.\frac{d}{dt}
\operatorname{Cov}_{a,t,\psi}(Z_{a,f},Z_{a,g})
\right|_{t=0}=0.
\tag{CR32}
\]

For f=g, the derivative is nonpositive by (CR5). A second derivative is a fourth joint cumulant under the actual tilt; its absolute value on 0<=t<=T is bounded by the uniform mixed exponential-moment estimates. Hence, for fixed psi,f,T,

\[
0\le
\operatorname{Var}_0 Z_{a,f}
-\operatorname{Var}_{a,t,\psi}Z_{a,f}
\le C_{\psi,f,T}t^2,
\qquad 0\le t\le T.
\tag{CR33}
\]

The constants are uniform over all sufficiently small meshes. By (CR7),

\[
0\le\mathcal J_{a,\psi}(t;f,f)
\le C_{\psi,f,T}t^2,\qquad
\mathcal J_{a,\psi}(T;f,f)\le\operatorname{Var}_0 Z_{a,f}.
\tag{CR34}
\]

Thus the source-weighted positive pin-response measures have uniformly bounded total mass on finite strength intervals, and cannot concentrate a nonzero atom at zero strength. This does not supply a lower bound for that mass.

The scalar fourth-cumulant identity and its stronger public-GHS provenance at zero source are kept in conditional-nonlinearity.md. The present note retains the signed tests and positive finite-strength field needed for a complete covariance-response form.

## 8. Provenance and remaining estimate

- The single-coordinate identity (CR9), including its conditional means, is inherited from [session 1, magnetic-inverse-01.md, (I11)](https://github.com/TheorySwampland/ising-model-cache/blob/5e7de51cf399f88fe37e7fe1cbe8df2a60bc04ef/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/magnetic-inverse-01.md). No new attribution is made for that identity or its inverse-covariance version.
- The signed absolute-field comparison is the explicitly adopted [frozen Phase 1 unit 3.3.2 result](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), Sections 2--3. It is not identified with entrywise GHS.
- magnetic-scale.md supplies the thermodynamic resolvent, positive-field susceptibility bound, and disappearance of D_h on pressure-scale tests. The last statement keeps its inherited frozen tangent-clustering inputs.
- source-growth.md supplies the original-source pressure envelope, pressure normalization, and uniform mixed exponential-moment bounds. conditional-fluctuation.md gives the exact scope and primary trail of the actual lattice infrared bound and critical-state uniqueness.
- Positive-field analyticity and clustering were consulted in Froehlich--Rodriguez, [arXiv:1205.6643](https://arxiv.org/pdf/1205.6643), Proposition 7 and Section 4, and [arXiv:1512.05707](https://arxiv.org/pdf/1512.05707), Theorem 1 and Section 4. No quantitative near-critical estimate from these papers is used. The summable domination (CR24), based on the already obtained chi(h/2)<infinity, pays the homogeneous response passage directly.
- conditional-nonlinearity.md develops the scalar continuum diagnostic and the positive conditional third-cumulant representation at zero source. Its public-GHS scalar argument is distinct from the adopted signed finite-strength comparison used here.

The new usable statistic is the actual conditional covariance asymmetry (CR3), integrated with the source weight in (CR6), or without that weight for a homogeneous field in (CR26). The one-spin predictor part is quantitatively negligible in the former experiment and is dominated by the already negligible resolvent defect in the latter. A positive or scale-stable lower bound for the collective budget remains to be proved. Neither the exact decomposition nor its positivity supplies noncollapse, a fixed pure-power normalization, full higher-moment convergence, or special conformal covariance.
