# A critical OPE test and its high-temperature cutoff

The [same-far-readout comparison](ope-even-flow.md#8-a-signed-sibling-comparison-and-where-its-scale-energy-escapes) has reflection/DSS signs at every temperature. This note distinguishes its **physical normalized weight** at the actual critical point from the cutoff once a fixed disordered temperature is observed beyond its spin correlation length. The critical contraction itself remains open. No claim is made for uncentered ordered states or for a near-critical scaling law.

## 1. The same two inner widths and the same far probe

For \(0<\beta\le\beta_c\), use the prescribed zero-field free state. Take one nonnegative unit-mass broad spin source \(M_R\) with coefficients at most \(CR^{-3}\) and support in a fixed rescaled window at positive normal depth at least \(aR\). Choose near positive spin probes \(P_{r,R},P_{2r,R}\) in the other half-space at normal depth at least \(aR\), with unit mass and supports in bounded rescaled windows. They may be coupled by the actual parent/child or translation-average constructions; the **far** probe is unchanged as \(r\) doubles. The corresponding source-square response and crossed Wick normalization are
\[
 \eta_\beta(r,R)=\frac{\operatorname{Cov}_\beta(P_{r,R}^2,M_R^2)}{W_\beta(r,R)},
 \qquad W_\beta(r,R)=2\langle P_{r,R}M_R\rangle_\beta^2 .
\]
For two distinct near profiles in place of the square, use their product and the denominator \(2\langle P^{(1)}_{r,R}M_R\rangle_\beta\langle P^{(2)}_{r,R}M_R\rangle_\beta\); the statements below are unchanged. Both ratios lie in \([0,1]\) by the actual GKS and Lebowitz inequalities. The actual mixed fourth deficit is
\[
 -\kappa_{4,\beta}(P_{r,R},P_{r,R},M_R,M_R)
   = W_\beta(r,R)[1-\eta_\beta(r,R)] .
\tag{1}
\]
If the DSS construction defines a near probe with unit crossed gain via coefficients proportional to \(1/F_x\), \(F_x=\langle\sigma_xM_R\rangle_\beta\), divide by its coefficient mass first. The ratio \(\eta_\beta\) is unchanged by this rescaling, but the physical \(W_\beta\) in (1) is restored. Dropping that factor would hide exactly the high-temperature suppression below.

Use one fixed smooth nonnegative outer envelope \(g\) with a positive plateau covering the relevant rescaled source window, and put
\[
 X_R=\sum_x R^{-3}g(x/R)\sigma_x,\qquad
 V_\beta(R)=\operatorname{Var}_\beta X_R .
\]
We compare \(W_\beta/V_\beta(R)^2\), not a Binder ratio divided by a new, source-dependent far normalization. A positive contribution can be inserted in the original outer fourth sum only if the near and far coefficients (or the averaged quadratic arrays) are dominated by the corresponding fixed outer coefficients up to fixed factors. This holds for ordinary smooth unit-mass near tests at \(r/R=\rho>0\) fixed; it is not implied by the unit mass of a microscopic point probe.

## 2. Exact native cutoff in the disordered phase

Fix \(\beta<\beta_c\) and let \(q_\beta(n)=G_\beta(ne_0)\), \(m_\beta=-\lim n^{-1}\log q_\beta(n)>0\) and \(\xi_\beta=m_\beta^{-1}\). The subcritical susceptibility \(\chi_\beta=\sum_xG_\beta(x)\) is finite. These are the actual magnetic mass and susceptibility at that parameter, not a chosen correlation-length exponent.

First take a finite **layer** spin probe \(S_v=\sum_zv_z\sigma_{(0,z)}\) in a tangential plane. Positive normal transfer gives a positive normal-energy measure for \(c_v(n)=\langle S_v\mathcal T^n S_v\rangle_\theta\). At fixed \(v\), the original reflection/MMS comparison gives
\[
 0\le c_v(n)\le \|v\|_1^2 q_\beta(n).
\]
Any mass below \(m_\beta\) would contradict this upper bound at large \(n\) by positivity, so the measure is supported at normal energies \(\lambda\ge m_\beta\). This is the spin version of the support argument for [the native axis measure](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md#critical-axis-measure). Next take \(v=|D|^{-1/2}{\bf1}_{D}\) for increasing tangential boxes: the overlap coefficient for each lateral displacement is in \([0,1]\) and tends to one. At this **fixed subcritical** parameter, dominated convergence by summable \(G_\beta\) gives the normal moments of
\[
 A_\beta(n)=\sum_{z\in\mathbb Z^2}G_\beta(ne_0+z).
\]
The total masses \(c_v(0)\) are uniformly bounded by \(A_\beta(0)\). Weak compactness on the transfer parameter interval \([0,1]\) retains support in \([0,e^{-m_\beta}]\), so \(A_\beta(n+L)\le e^{-m_\beta L}A_\beta(n)\) for integers \(L\ge0\). The same argument for the single spin gives \(q_\beta(2L)\le e^{-m_\beta L}q_\beta(L)\). Summing the slab tails and using cubic symmetry yields, for integers \(L\ge1\),
\[
 \sum_{|x_0|\ge L}G_\beta(x)
 \le 2 e^{-m_\beta L}\chi_\beta,\qquad
 \sum_{|x|_\infty\ge L}G_\beta(x)
 \le 6 e^{-m_\beta L}\chi_\beta .
\tag{2}
\]
No bound involving a \(\beta\)-dependent prefactor of exponential decay is used in (2).

For any unit-mass near probe in §1, and the fixed broad far \(M_R\), its crossed gain is at most
\[
 \langle P_{r,R}M_R\rangle_\beta
 \le C R^{-3}\!\!\sum_{|x_0|\ge cR}G_\beta(x)
 \le C R^{-3}\chi_\beta e^{-c'R/\xi_\beta}.
\tag{3}
\]
The penultimate bound follows at each near site from the far coefficient bound and the true normal separation. The lower outer variance from a smaller cube inside the plateau is
\[
 V_\beta(R)\ge c R^{-3}\sum_{|z|_\infty\le cR}G_\beta(z);
\]
one simply counts \(\gtrsim R^3\) source sites in the cube for which all those partners also lie in the plateau. By (2) this is \(\gtrsim R^{-3}\chi_\beta\) once \(R\ge C_0\xi_\beta\) and \(R\) is large enough for the fixed geometry and integer rounding. All those constants can be chosen independently of \(\beta\). Thus the *physical weight* of either inner width in the original scale is exponentially cut off:
\[
 \boxed{
 0\le \frac{W_\beta(r,R)[1-\eta_\beta(r,R)]}{V_\beta(R)^2}
 \le \frac{W_\beta(r,R)}{V_\beta(R)^2}
 \le C e^{-cR/\xi_\beta},\qquad R\ge C_0\xi_\beta .
 }
\tag{4}
\]
This does not assert that \(\eta_\beta\) itself is exponentially small; its numerator and denominator can both have the same exponential factors. Nor does it rule out OPE behavior when \(R\lesssim\xi_\beta\) in a varying-temperature experiment. Fixed temperature away from criticality and \(R\to\infty\) is the cutoff regime.

For example, even the unweighted ratio can tend to zero at fixed subcritical \(\beta\). Keep the same far \(M_R=\sigma_{Re_0}+\sigma_{Re_0+e_\perp}\) and use near products \(\sigma_0\sigma_{r e_\perp}\) and \(\sigma_0\sigma_{2r e_\perp}\) with **fixed** positive integer \(r\). The far square contaminating constants cancel from its covariance, leaving twice the far bond. [Ott–Velenik, Theorem 1.2](https://www.unige.ch/~velenik/papers/OV18.pdf) gives even covariance of order \((R\log R)^{-2}e^{-2m_\beta R}\) in three dimensions for each fixed near product. The [subcritical spin Ornstein–Zernike theorem](https://www.unige.ch/~velenik/papers/CIV01.pdf) gives \(q_\beta(R)\asymp_\beta R^{-1}e^{-m_\beta R}\); fixed lateral translates are comparable by MMS above and the two-point GKS product lower below. The ratio is therefore \(\asymp_{\beta,r}(\log R)^{-2}\) at each inner width. This illustration uses a different far shape than (3) and a microscopic \(r/R\to0\), so it is not a fixed-relative-scale assertion or a uniform near-critical estimate. It shows why a suppression of the ratio by itself does not diagnose a scale-free interacting regime.

## 3. The critical input paid so far, and the one that is still missing

At \(\beta_c\), use the actual [SQ record radii and \(h_R\), SQ9–SQ15](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md). They give an unbounded sequence \(R_j\), with \(h_R=q_c(n_j)>0\), \(n_j\ge16R\), such that for bounded separated geometry with \(cR\le |x-y|_\infty\) and \(|x-y|_1\le n_j\),
\[
 G_c(x-y)\asymp h_R,\qquad \chi_{\beta_c}(R)\asymp R^3h_R .
\]
The lower pointwise comparison uses MMS and \(q_c\) decreasing; the upper is the actual past-scale SQ envelope. Choose the fixed test window within those geometric margins and fix a small positive \(\rho\), so both \(r=\rho R\) and \(2r\) fit with the far readout unchanged. Then
\[
 \langle P_{r,R}M_R\rangle_{\beta_c},
 \ \langle P_{2r,R}M_R\rangle_{\beta_c}\asymp h_R,\qquad
 V_{\beta_c}(R)\asymp h_R .
\tag{5}
\]
For the variance, the same plateau count and the original fixed-factor susceptibility comparison give the lower; the bounded test support and coefficient envelope give the upper. Thus \(W_{\beta_c}/V_{\beta_c}^2\gtrsim1\) at **both** fixed inner ratios on unbounded physical scales, without a CFT exponent or the Coulomb branch. Even for inverse-\(F_x\)-weighted near windows, the coefficient-mass rescaling only changes positive weights by bounded comparative factors because \(F_x\asymp h_R\) uniformly in this geometry. This pays the leverage that is absent in (4), not the contraction of \(\eta_{\beta_c}\) itself.

In particular a critical-only recurrence such as
\[
 \eta_{\beta_c}(\rho R,R)\le q\,\eta_{\beta_c}(2\rho R,R)+o(1),
 \qquad q<1,
\tag{6}
\]
for the same outer readout and coefficient-dominated near geometry on a subsequence of those scales would give a positive original Binder floor directly, since \(\eta_{\beta_c}(2\rho R,R)\le1\) and (1), (5) give its crossed weight. In the actual averaged DSS/Haar presentation this requires a strict lower on the same \(E_r=\eta(2r)-\eta(r)\) relative to \(\eta(r)\); nonnegativity alone is common to both phase regimes. An example of genuinely critical information that might enter this step is the [finite-set sharpness flux criterion](https://arxiv.org/abs/1502.03050): the actual \(\varphi_{\beta_c}(S)\) is at least one for every finite set containing the root, whereas below criticality a finite \(S\) has \(\varphi_\beta(S)<1\). This is a **one-spin** flux fact. It is not a bound on two-color renewal or on the signed even Haar energy with fixed far normalization; the needed comparison to those objects remains open.

Only the disordered and critical zero-field free states were used in (1)–(6). In an ordered phase, any analogous claim would first require a specified pure state and centered spins so that a constant spontaneous-magnetization mode does not contaminate \(W_\beta\); no ordered-phase \(\eta\) comparison is asserted here.

## 4. Local thermal perturbation at both OPE widths

There is a uniform original-measure comparison for a **spatially localized** thermal perturbation. It includes order-one perturbations in the elementary \(\delta L^2\) scale and keeps the actual test weight, but is not comparison to the homogeneous crossover state.

Let \(\mathcal B_L\) be the bonds internal to a cube of side \(L\ge R\) covering the probes and \(E_L=\sum_{e\in\mathcal B_L}\sigma_e\), with \(\sigma_e=\sigma_u\sigma_v\) for \(e=\{u,v\}\). In the original critical infinite-volume free state, lower just these couplings to \(\beta_c-\delta\), keeping the exterior critical. Its finite-support tilted law is
\[
 \mathrm d\mu_{\delta,L}
  = e^{-\delta(E_L-\mu_c E_L)}
        \big/\mu_c[e^{-\delta(E_L-\mu_c E_L)}]\;\mathrm d\mu_c .
\tag{8}
\]
It is the actual free exhaustion with these inhomogeneous couplings, by bounded finite-support reweighting at fixed \(L\).

For any \(0\le u\le 2\delta\) in the ferromagnetic range, GKS increases two-point functions when the weakened bonds are restored; Lebowitz bounds the bond covariance in \(\mu_{u,L}\) by the two crossed spin products. The native bound \(G_c(z)\le C/(1+|z|)\) and summing over shells at distance \(\le CL\) give
\[
 \operatorname{Var}_{u,L} E_L\le C L^4.
\]
In the actual critical law there is a strict improvement:
\[
 \operatorname{Var}_c E_L=o(L^4).
\tag{9}
\]
Indeed the [native local-even fusion estimate](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/local-even-fusion.md#decay-for-every-fixed-local-even-observable) gives covariance \(o(|z|^{-2})\) for each pair of fixed bond orientations, unconditionally at \(\beta_c\). Its shell sum up to \(CL\) is \(o(L)\) for each first bond, including bounded adjacent contributions. No spatially homogeneous subcritical even decay estimate is needed.

Suppose \(L\to\infty\) and \(\delta L^2\) is bounded. The exponent in (8) tends to zero in \(L^2(\mu_c)\) by (9). If \(K(u)=\log\mu_c e^{-u(E_L-\mu_c E_L)}\), then \(K(0)=K'(0)=0\) and \(K''(u)=\operatorname{Var}_{u,L} E_L\le C L^4\). Accordingly the unnormalized density in (8) has uniformly bounded second moment, also for \(\delta L^2\) bounded away from zero. It converges to \(1\) in probability, hence in \(L^p(\mu_c)\) for every fixed \(1\le p<2\). Its normalization tends to one. This uses the little-\(o\) at the critical **reference**, not an assumed uniform little-\(o\) for the tilted law.

Now take the same positive, unit-mass near profiles at \(r/R=\rho\) and \(2r/R=2\rho\), and the identical broad far \(M_R\) and outer \(X_R\) of §1. Along critical SQ radii, the critical variances are \(O_\rho(h_R)\) and \(F_c(r,R),F_c(2r,R),V_c(R)\asymp_\rho h_R\). Positive-source Gaussian pairing upper bounds give \(\|P_{r,R}\|_{16},\|P_{2r,R}\|_{16},\|M_R\|_{16},\|X_R\|_{16}=O_\rho(\sqrt{h_R})\) under \(\mu_c\) (apply the zero-field Ising even-moment pairing inequality to each moment and sum the nonnegative coefficients). In particular all products of degree two used here have \(L^4(\mu_c)\) norm \(O_\rho(h_R)\), and \(P_{r,R}^2M_R^2,P_{2r,R}^2M_R^2\) have \(L^4(\mu_c)\) norm \(O_\rho(h_R^2)\). Hölder with the density error in \(L^{4/3}\) gives, at both widths, changes \(o(h_R)\) in the two-point functions and \(o(h_R^2)\) in the even covariances. Therefore
\[
 \eta_{\delta,L}(s,R)-\eta_c(s,R)=o(1),\qquad
 \frac{W_{\delta,L}(s,R)}{V_{\delta,L}(R)^2}
   -\frac{W_c(s,R)}{V_c(R)^2}=o(1),
 \quad s\in\{r,2r\}.
\tag{10}
\]
The mixed Binder contribution \(W(1-\eta)/V^2\) has the same \(o(1)\) comparison. This is stability of the physical signed comparison, not a proof that it is strictly positive.

To locate the difference from **homogeneous** near-criticality, the two-point differential inequality \(\chi'_\beta\le 2d\chi_\beta^2\) follows by summing the two crossed products in the bond derivative over space; one may first use the Dini/integral upper inequality from finite-volume differentiation and monotone exhaustion on compact subcritical intervals. Since \(\chi_{\beta_c}=\infty\), integration yields \(\chi_\beta\ge [2d(\beta_c-\beta)]^{-1}\). Conversely layer transfer and the native critical upper bound give
\[
 q_\beta(n)\le e^{-m_\beta\lfloor n/2\rfloor}q_c(\lceil n/2\rceil)
       \le C(1+n)^{-1} e^{-m_\beta\lfloor n/2\rfloor}.
\]
The coordinate comparison and shell summation imply \(\chi_\beta\le C \xi_\beta^2\) for \(\xi_\beta\ge1\). Thus if a homogeneous \(\beta_R\) has \(m_{\beta_R}R\asymp1\), necessarily \((\beta_c-\beta_R)R^2\gtrsim1\); the estimates do not give an upper bound of this order. The stronger localized stability (10) applies if that quantity happens to be bounded and \(L\asymp R\), but still leaves critical couplings outside the box. It gives no control of replacing those couplings by homogeneous \(\beta_R\); taking \(L/R\to\infty\) is not allowed at this bounded tilt scale in the positive-crossover geometry. The specific missing comparison is the response of these same even tests and the variance to the **exterior** thermal change, or an absolutely summable signed thermal derivative after normalization along the whole homogeneous path. Neither follows from retaining positive critical mixed weight or from the subcritical upper cutoff.
