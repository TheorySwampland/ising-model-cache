# Spatial fluctuation at the critical scalar tilt

Author derivation, 2026-11-30. The model is the original [critical free state](../input/problem.md), with its fixed positive compact probe. Assume along a sequence that its standardized fourth deficit \(D_R\to0\), and put \(\epsilon_R=(D_R/3)^{1/4}\). This note determines the order-one spatial fluctuations at the ordinary fields \(h=x/\epsilon_R\) visited by the [auxiliary diffusion](ordinary-field-chain.md). An exterior probe then gives a quantified necessary condition on the mass attached to a pinned source. A scale-independent violation of this condition remains open.

The [vector moderate-deviation theorem](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-defect/work/vector-moderate-deviation.md) concerns the two-component straight-defect **contact** field, with a different spatial dimension and normalization. The [finite-patch comparison PR31](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/patch-response.md) compares scalar pressure, mean and susceptibility of two ordered models on a field window set by their variance loss. For the present bulk vector a key prior input is the signed positive-envelope variance estimate UC7–UC11. The additional steps below are the mixed-field envelope for multiple spatial probes, disintegration at the critical auxiliary scale, and a separated readout at stronger fields. [Real-tilt variance control](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/uniform-real-tilt-cumulant-control.md)

## A covariance bound for changing the shape of the field

Let \(X_R(f)=M_R(f)/\sqrt{V_R}\), \(Y=X_R(\varphi)\), and \(X=(Y,X_R(f_1),\ldots,X_R(f_k))\) for fixed real Schwartz tests, including tests with support disjoint from \(\varphi\). Write \(C_R=\operatorname{Cov}_0 X\), \(c_{R,j}=(C_R)_{j0}\), and \(r_j\) for the lattice coefficient vector defining \(X_j\), with \(r_0=a\) defining \(Y\). The field parameter \(v\) means the Gibbs tilt \(e^{v\cdot X}\). Constants below can depend on the tests. Suppress \(R\) in \(D=D_R,\epsilon=\epsilon_R\).

For \(u\ge0\), put \(Q(u)=(-\kappa_4(u\cdot\sigma))^{1/4}\). There is a nonnegative summable envelope \(u\ge\sum_j|r_j|\) with \(Q(u)\le C D^{1/4}\) and \(\operatorname{Var}_0(u\cdot\sigma)\le C\). Indeed tile the lattice by translates of a cube of side comparable to \(R\) inside a positive plateau of \(\varphi(\cdot/R)\). On each tile the maximum of \(\sum_j|f_j(x/R)|+\varphi(x/R)\), divided by the positive lower value on that plateau, gives a coefficient for a translate of \(a\). The sum of these coefficients is bounded by a fixed multiple of the weighted supremum seminorm with weight \((1+|x|)^N\), \(N>3\). The sum of translated probes with those coefficients works by positivity, translation invariance and the positive-cone triangle inequality for \(Q\); the same argument applies to the covariance norm. [Fourth-root triangle inequality, §7](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md) · [Compact-probe tiling](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

Let \(G\) denote the zero-field spin covariance matrix, and \(C_\eta^{\rm spin}\) the spin covariance under the possibly signed lattice field \(\eta=\sum v_jr_j\). The entrywise DSS bound gives \(G-C_\eta^{\rm spin}\ge0\) entrywise. The repository's absolute-field Loewner comparison gives \(C_\eta^{\rm spin}\succeq C_{s u}^{\rm spin}\) when \(s=\max_j|v_j|\), since \(s u\ge|\eta|\). Thus for each pair
\[
 \left|r_i^\top(G-C_\eta^{\rm spin})r_j\right|
 \le u^\top(G-C_\eta^{\rm spin})u
 \le u^\top(G-C_{s u}^{\rm spin})u
 \le \tfrac12 s^2 Q(u)^4 .
\]
The last inequality follows by twice differentiating the scalar Lee–Yang product at the nonnegative source \(u\), as in UC10. The proof also gives centered sub-Gaussian estimates for all real \(v\), since \(0\le C_\eta^{\rm spin}\le G\) entrywise by FKG and DSS, and hence \(r^\top C_\eta^{\rm spin}r\le |r|^\top G|r|\) for any signed \(r\). Integrate this scalar Hessian bound along a line starting from \(v\). No Loewner upper bound by \(G\) at a mixed-sign field is used. The finite-free-graph comparisons pass first to the infinite free state at each fixed \(R\) by source truncation and the bounded exponent. [Absolute-field Loewner comparison, §3](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md)

Consequently, with \(m_R(h)=\mathbb E_{\mu_h}X\), \(\mu_h=e^{hY}\mu/\mu(e^{hY})\), and \(e_0\) the first coordinate vector,
\[
 \|\operatorname{Cov}_{v} X-C_R\|\le C D|v|^2,\qquad
 |m_R(h)-hC_Re_0|\le C D|h|^3 .
 \tag{1}
\]
The mean bound follows by integrating the first along the physical scalar field segment. Integrating the same Hessian estimate twice from \(h e_0\) to \(h e_0+t\) yields
\[
 \left|\log\mathbb E_{\mu_h}e^{t\cdot(X-m_R(h))}
            -\tfrac12 t^\top C_Rt\right|
 \le C D (|h|+|t|)^2|t|^2 .
 \tag{2}
\]
For bounded \(t,x\) and \(h=x/\epsilon\), the right side is \(O(\epsilon^2)\), and replacing \(m_R(h)\) by the zero-field linear regression \(h C_Re_0\) costs \(O(\epsilon |t|)\). The same formulas apply to larger fields when their displayed errors vanish. In particular, conditional centering at the *actual* mean works up to any \(h=o(D^{-1/2})\). A Gaussian approximation of the zero-field scalar moment generating function at fixed \(h\) alone would not justify (2).

## Transverse field in the spin marginal

Take any subsequence along which \(C_R\to C\) for the chosen tests. Equation (2) implies weak convergence, uniformly over bounded \(\epsilon h\), of \(X-hC_Re_0\) under \(\mu_h\) to \(N(0,C)\). Uniformity follows by testing arbitrary sequences in this compact rescaled window and applying the moment-generating-function convergence theorem. The centered sub-Gaussian bounds give convergence of all fixed mixed moments there. Both signs of \(h\) and arbitrary signs of the test directions are included.

Write \(H\) for the stationary auxiliary variable with density \(\pi_R(h)=\pi_R(0)e^{-h^2/2}\mu(e^{hY})\). The spin marginal of the joint law is \(\nu_R\propto e^{Y^2/2}\mu\). The density bounds from [the scalar tilt](path-entropy.md) give \(\pi_R(0)\asymp\epsilon\), tightness and bounded moments of all orders for \(\epsilon H\). Select any subsequence with \(\epsilon H\Rightarrow U\). By conditioning on \(H\), truncating \(|\epsilon H|\) at a constant and then increasing the constant,
\[
 (\epsilon H,X-H C_Re_0)\ \Longrightarrow\ (U,G_C),
 \qquad G_C\sim N(0,C),\qquad U\ \text{independent of }G_C .
 \tag{3}
\]
Moment convergence follows from the uniform centered bounds and \(|m_R(H)-H C_Re_0|\le C\epsilon|\epsilon H|^3\). In the spin marginal set \(Z_j=X_j-c_{R,j}Y\). Since \(C_{00}=1\), (3) implies
\[
  (\epsilon Y,Z_1,\ldots,Z_k)\ \Longrightarrow\
  (U,G_\perp),\qquad
  G_\perp\sim N(0,(C_{ij}-C_{i0}C_{j0})_{i,j\ge1}),
 \quad U\ \text{independent of }G_\perp .
 \tag{4}
\]
The physical spatial modes orthogonal to the reference probe thus retain their Gaussian conditional covariance, even under the critical quadratic tilt of the original spins.

This also gives a statement in \(\mathcal S'\). Along a further subsequence the zero-field covariances converge on all Schwartz tests by the [compact field interface](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md). For the transverse field \(Z_R(f)=X_R(f)-\operatorname{Cov}_0(X_R(f),Y)Y\), the conditional variance is at most \(C p_N(f)^2\), where \(p_N(f)=\sup (1+|x|)^N |f(x)|\). The conditional mean has magnitude at most \(C p_N(f)D|H|^3\) by applying the preceding envelope construction to \(f/p_N(f)\). Integrating gives \(\mathbb E_{\nu_R}|Z_R(f)|^2\le C p_N(f)^2\). Equicontinuity of the characteristic functionals on the nuclear Schwartz space gives tightness, and the finite-dimensional limits identify the Gaussian distribution-valued residual in (4).

## Exterior trace of the auxiliary diffusion

The order-\(\epsilon\) conditional mean error in (1) can accumulate over \(\epsilon^{-2}\) refresh steps. For \(v=(x,y_1,\ldots,y_k)\) define the spatial pressure correction
\[
 \mathcal V_R(v)=\frac{v^\top C_R v}{2\epsilon^2}
                     -\log\mathbb E_\mu e^{v\cdot X/\epsilon}.
\]
Equation (1) bounds its Hessian by \(C|v|^2\) on fixed compact sets. Its value and gradient vanish at zero. Thus one may further extract \(\mathcal V_R\to\mathcal V\) in \(C^1_{\rm loc}\), with locally Lipschitz gradient. Exactly,
\[
 \mathbb E_{\mu_{x/\epsilon}}Z_j
  =-\epsilon(\partial_j-c_{R,j}\partial_0)\mathcal V_R(x,0).
 \tag{5}
\]
Use the ordinary-field chain started at zero, and record the fresh spin observables \(Z_j^{(l)}\) at step \(l\). On bounded time intervals, the process consisting of \(\epsilon H_{\lfloor t/\epsilon^2\rfloor}\) and the cumulative marks \(J_j(t)=\epsilon\sum_{l\le t/\epsilon^2}Z_j^{(l)}\) converges along this extraction to
\[
 \begin{aligned}
  dA_t&=-\partial_0\mathcal V(A_t,0)\,dt+\sqrt2\,dB_t,\\
  dJ_j(t)&=-(\partial_j-c_j\partial_0)\mathcal V(A_t,0)\,dt
                   +dB^\perp_j(t).
 \end{aligned}
 \tag{6}
\]
Here \(c_j=C_{j0}\), \(B^\perp\) is independent of \(B\) and has covariance rate \((C_{ij}-c_ic_j)_{i,j\ge1}\). All coordinates start at zero.

To see this, the scalar conditional shift is \(-\epsilon\partial_0\mathcal V_R(x,0)\) in the unscaled chain, and (5) gives the full mark drift. On stopping \(|\epsilon H|\le K\), (1) gives the uniform \(O_K(\epsilon^2)\) error in the one-step centered covariance of the spin vector. The scalar increment also contains the independent unit Gaussian added by the chain; its limiting variance is two and its covariance with each centered \(Z_j\) vanishes. Uniform centered fourth moments give Lindeberg and the stopped tightness of all martingales. Convergence of the drifts and deterministic limiting quadratic covariations identify (6). The first coordinate has the unique nonexplosive limit and the stopping estimate in the [original diffusion proof](ordinary-field-chain.md). The remaining drifts depend only on that coordinate, so uniqueness and removal of the stopping follow.

A calibrated Gaussianizing spin example shows why a surviving transverse drift in (6) cannot by itself refute the null. Take \(n\) independent fair Ising spins, \(n\) even. Give a coefficient proportional to 1 on the first half and 2 on the second half in \(Y\), using the common denominator \(\sqrt{5n/2}\); give the second probe \(X_1\) coefficient 1 on the first half and 0 on the second with that same denominator. If \(a_i,b_i\) denote those coefficients for \(Y,X_1\), then \(c_1=1/5\), \(D=2\sum a_i^4\), and \(\sum a_i^3 b_i/\sum a_i^4=1/17\). Taylor expansion of \(\log\cosh z=z^2/2-z^4/12+O(z^6)\) gives \(\mathcal V_R(x,y)=\sum_i(xa_i+yb_i)^4/(12\epsilon^4)+o(1)\) locally in \(C^1\), since each argument of \(\log\cosh\) is \(O(n^{-1/4})\). Thus the transverse drift equals \(-x^3(1/17-1/5)/2\) in the limit. The two original probes have jointly Gaussian central limits. This example calibrates the conditional shape term; it supplies no exterior geometry of the three-dimensional model.

## A fixed readout outside the source

There is a compact nonnegative \(g\) with positive macroscopic distance from \(\operatorname{supp}\varphi\) and \(c_R=\operatorname{Cov}_0(X_R(g),Y)\ge c_*>0\) on the selected native integer scales used in [the slow-force bound](slow-force-response.md). To verify this geometric input, PC23 gives \(\chi_{\lfloor\delta R\rfloor}\le\chi_R/2\) for small fixed \(\delta\). Some displacement in the annulus between \(\delta R\) and \(R\) has \(G(z)\ge c\chi_R/R^3\) by counting. The nearest-neighbor MMS comparison \(G(y)\ge G(z)\) when \(3|y|_\infty\le|z|_\infty\) extends the same lower bound to \(|y|_\infty\le\delta R/4\) for large \(R\). Take a point with \(\varphi>0\) sufficiently close to a supporting coordinate plane of its compact support. Choose two small plateau cubes, the first inside \(\{\varphi>0\}\) and the second strictly beyond that plane, such that all pairwise distances between them are below \(\delta/4\). Choose \(g\) supported strictly beyond the plane and positive on the second cube. Summing over the two cubes, and using \(V_R\le C_\varphi R^3\chi_R\), proves the assertion. [Annular mass PC23](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-capacity-progress.md) · [MMS comparison, §3](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/cubic-amplitude.md)

For this \(g\), or on any other sequence with \(c_R\ge c_*\), put \(X_g=X_R(g)\), \(s_R^2=\operatorname{Var}_0 X_g\). On a null sequence passing through such scales, extract \(c_R\to c>0,\ s_R\to s>0\). Then for every fixed \(K>0\),
\[
 \frac{\nu_R(|X_g|\le K)}{\pi_R(0)}\ \longrightarrow\ \frac{2K}{c},
 \qquad
 \frac{\mathbb P_{\rm joint}(H X_g\le0)}{\pi_R(0)}
      \ \longrightarrow\ \sqrt{\frac{2}{\pi}}\,\frac{s}{c}.
 \tag{7}
\]
The second formula includes possible ties; their limiting contribution at the stated normalization is zero.

For the required tail justification, (1) gives \(\mathbb E_{\mu_h}X_g\ge c_* h-C_g D h^3\) for \(h\ge0\). For \(0\le h\le h_*=\eta/\sqrt D\) with fixed small \(\eta>0\), this is at least \(c_* h/2\). For larger \(h\) it is at least \(c_* h_*/2\) by FKG monotonicity. At all \(h\) the exact conditional centered \(X_g\) has sub-Gaussian proxy \(s_R^2\), by the arbitrary-field entrywise bound along the \(g\)-direction. Thus for large \(h\le h_*\) the two error events in (7), conditioned on that \(h\), have probability at most \(C_K e^{-c_g h^2}\); beyond \(h_*\) it is at most \(C_K e^{-c_g/D}\). Spin flip treats the negative half-line. Since \(\pi_R(h)/\pi_R(0)\le1\) and \(1/\pi_R(0)=O(1/\epsilon)\), the two tails are integrably controlled for the limits (7). For finite \(h\) the ratio of the two densities tends to one by scalar Gaussian convergence. Equation (2) gives the conditional limit \(N(hc,s^2)\). Integrate its central-window probability over \(dh\) to obtain \(2K/c\); integrating its wrong-sign probability gives \(2\int_0^\infty\Phi(-hc/s)\,dh=\sqrt{2/\pi}\,s/c\). This argument uses tightness at the broad auxiliary scale as well as local convergence near zero; typical bounded rescaled \(x=\epsilon h\) in (3) alone would not determine the small central probabilities in (7).

## The source-wired exterior

At the larger field \(h_*\) the same estimate gives constants \(b_0,b_1>0\) depending only on the fixed probes and the cross-covariance lower bound, with
\[
   \mathbb P_{\mu_{h_*}}\{X_g\le b_0/\sqrt D\}
           \le e^{-b_1/D}.
 \tag{8}
\]
This estimate can be tested on an ordinary FK geometry with a pinned source. Let \(A_R=\{x:\varphi(x/R)>0\}\), and in a finite free box containing both probes condition every spin in \(A_R\) to be plus. Use the induced ordinary FK law with \(A_R\) wired and plus; write \(W_R\) for the total \(g/\sqrt{V_R}\)-mass connected to those pins. All other FK clusters retain independent fair signs. Conditional on the FK bonds the exterior magnetization is \(W_R\) plus a symmetric variable. Therefore
\[
  \limsup_{\Lambda\uparrow\mathbb Z^3}
      \mathbb P_{\Lambda,A_R}^{\rm wired}\{W_R\le b_0/\sqrt D\}
      \ \le\ 2 e^{-b_1/D}.
 \tag{9}
\]
Indeed in the pinned model the same event for \(X_g\) has probability at least one half that for \(W_R\). Increasing the field on \(A_R\) to plus pins can only reduce this decreasing spin event. At each fixed \(R,h_*\), the finite free ordinary-field spin marginal converges to \(\mu_{h_*}\), with the original infinite-volume variance normalization held fixed. This proves (9) without interchanging the two limits or assigning an infinite-volume connectivity identity to a finite box. Pinning the support is distinct from wiring the outer boundary of the observation box in the earlier [positive boundary mass criterion](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/scalar-boundary-entropy.md).

In particular, positive lower probability for a fixed bounded amount of this attached mass along an unbounded subset of the native scales would contradict \(D_R\to0\) there. The contradiction requires a **lower** probability estimate in the source-wired exterior. A finite-energy test closing a fixed macroscopic separating surface of \(O(R^2)\) edges only gives order \(e^{-C R^2}\) for the probability of isolation. In combination with (9) that yields at best order \(R^{-2}\) for \(D_R\), weaker than the adopted native estimate. No uniform three-dimensional lower quantile of \(W_R\) has been proved here.
