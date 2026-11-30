# Replacing a plane in the evolving three-dimensional heat bath

2026-11-30. Eliminating one horizontal plane from the rate-one critical heat bath gives an exponentially decaying memory kernel in the actual three-dimensional generator. The decay rate is independent of the area, the outer volume, and the bulk relaxation time. The same assertion holds on eliminating all even horizontal planes simultaneously. Its time integral subtracts a fixed fraction of the Dirichlet energy of a sparse adjacent-plane spin probe. This also happens for the nonlinear conditional mean after projecting out all linear neighboring-plane readouts. In the original flip process that nonlinear part has a separate Brownian innovation.

## Dynamic elimination with the neighbors moving

Write \(H=\sum_x(I-E_x)\) and \(\mathcal E(f)=\langle f,Hf\rangle\) for the positive heat-bath generator and its form. Work first in a finite free box. Let \(U\) be one horizontal plane, or any union of nonadjacent horizontal planes, including all even planes. Put \(P f=\mu(f\mid\sigma_{U^c})\), \(Q=I-P\), and \(D=QHQ\) on \(QL^2\). Given the exterior \(\eta\), the spins in \(U\) have a product of planar Ising laws \(\pi_\eta\) with deterministic vertical fields. Put \(q=\tanh\beta_c\) and \(\kappa=1-4q>0\). Qiu's preprint gives \(\beta_c<0.229392\), sufficient for this inequality. A synchronous single-site coupling in each plane contracts expected Hamming distance at rate \(\kappa\), since each horizontal neighbor changes the update probability by at most \(q\). Applying Lipschitz contraction to finite-state eigenfunctions gives the conditional spectral gap \(\kappa\), uniformly in the fields. Tensorization and conditioning yield \(\kappa Q\preceq \sum_{x\in U}(I-E_x)\preceq H\), in particular \(D\succeq\kappa I\). [Qiu, Theorem 1.1](https://arxiv.org/html/2611.31872v1#S1.SS3)

Define \(A=PHP\) on exterior functions, \(B=QHP\), and \(S=A-B^*D^{-1}B\). Then
\[
 c\, A\preceq S\preceq A,\qquad
 \frac{(z+S)^{-1}}{1+Cz}\preceq P(z+H)^{-1}P
                              \preceq (z+S)^{-1},\qquad z>0 .          \tag{1}
\]
The constants depend only on the critical coupling. All exterior probes and all spatial wavelengths are allowed. The operator \(A\) uses the original exterior flip rates averaged over the current conditional plane law.

For the first comparison it suffices to prove \(\mathcal E(PF)\le C\mathcal E(F)\). Flip one exterior spin \(j\). The two conditional laws on \(U\) differ by the likelihood ratio \(r_{j,\eta}=d\pi_{\eta^j}/d\pi_\eta\). It depends only on the at most two vertical neighbors of \(j\) in \(U\) and is bounded above and below by constants. Write \(\partial_j\) for the half-difference between the two spin values. Subtraction of the two conditional means gives
\[
 |\partial_j PF|\le C\,\pi_\eta|\partial_jF|
                       +\tfrac12|\operatorname{Cov}_{\pi_\eta}(F,r_{j,\eta})|.
\]
For fixed \(\eta\) the covariance matrix of all the \(r_{j,\eta}\) has uniformly bounded operator norm. Indeed, the conditional Poincaré inequality bounds the variance of \(\sum c_j r_{j,\eta}\) by \(C\sum c_j^2\) because each spin in \(U\) belongs to at most two of the supports. By duality the sum of squared covariances with \(F\) is at most \(C\operatorname{Var}_{\pi_\eta}F\). Integrate, use the conditional gap once more and the uniform finite-energy lower bound on each heat-bath conditional spin variance, and obtain the desired form comparison. Minimizing \(\mathcal E(F)\) subject to \(PF=f\) gives \(\langle f,Sf\rangle\) by completing the square. This proves the first part of (1).

The exact Schur inverse is \([z+A-B^*(z+D)^{-1}B]^{-1}\). Relative to \(S\), its denominator gains the positive form \(B^*[D^{-1}-(z+D)^{-1}]B\preceq (z/\kappa)(A-S)\preceq CzS\). This gives (1). In the projected heat equation the memory operator is \(B^*e^{-tD}B\), entering with a plus sign after the instantaneous negative drift \(-A\). Its tail integral from \(t\) is at most \(e^{-\kappa t}(A-S)\) in quadratic-form order. Thus the full process admits a relative \(O(z)\) replacement at small Laplace frequency by its zero-frequency corrected form. These statements use finite-volume identities with constants uniform in the exhaustion.

On the original time clock the corresponding volume-uniform estimates are
\[
 \|Pe^{-tH}P-e^{-tS}\|_{2\to2}\le C/t,\qquad
 \|Qe^{-tH}P\|_{2\to2}\le C/\sqrt t\qquad(t\ge1).                  \tag{1a}
\]
For complex \(z\) on the rays \(\arg z=\pm3\pi/4\), let \(r=|z|\). When \(r\le\kappa/2\), the additional Schur form \(E(z)=zB^*D^{-1}(D+z)^{-1}B\) obeys \(|\langle f,E(z)g\rangle|\le Cr\langle f,Sf\rangle^{1/2}\langle g,Sg\rangle^{1/2}\). This follows by factoring \(D^{-1/2}B\) on both sides and using \(A-S\preceq CS\). Normalize both denominators by \((r+S)^{-1/2}\). The normalized \(z+S\) has bounded inverse on these rays and the normalized correction has norm at most \(Cr\). For \(r\) below a fixed threshold, the inverse difference in normalized variables is \(O(r)\) by a Neumann series. Undoing the normalization gives an \(O(1)\) resolvent difference in operator norm. At larger \(r\) the two unnormalized resolvents are individually bounded by \(C/r\) by self-adjoint positivity. Hence their difference on both rays is bounded by \(C\min(1,r^{-1})\), enlarging constants on the fixed intermediate interval. The same small-radius bound holds in the sector between the rays containing the positive real axis. The heat contour can therefore approach zero with vanishing small-arc contribution in the difference, and integrating \(C e^{-rt/\sqrt2}\min(1,r^{-1})\,dr\) proves the first estimate. Equivalently one can apply the finite-matrix Cauchy formula in each box before bounding the contour. The second estimate follows directly from \(\kappa Q\preceq H\) and \(\|H^{1/2}e^{-tH}\|\le C/\sqrt t\).

For any fixed number of bounded exterior observations at times separated by at least \(T\ge1\), their stationary joint correlation is approximated, with absolute error \(C_k T^{-1}\prod_i\|f_i\|_\infty\), by inserting \(e^{-t_i S}\) between their multiplication operators on the exterior space for each successive time gap \(t_i\). Indeed each multiplication by an exterior function commutes with \(P,Q\). Expand at the intermediate times with \(I=P+Q\); each term visiting \(Q\) has at least two transitions between \(P,Q\), and hence costs \(O(1/T)\) by (1a). On the remaining term telescope the first bound of (1a). This assertion uses the bounded self-adjoint contractions on the exterior Hilbert space and does not require a separate Markov realization of \(S\).

For a single plane \(U=\{x_3=0\}\), there is a direct expression for the input to this memory. Denote by \(g_x(\eta)=\pi_\eta\sigma_x\) the conditional spin at \(x\in U\), and by \(j=x^\pm=x\pm e_3\) its exterior neighbors. With \(m_j=E_j\sigma_j\) and \(d_j=\partial_x m_j\), one has \(0<c_\beta\le d_j\le q\) and for any exterior function \(f\),
\[
 B f=-\sum_{x\in U}(\sigma_x-g_x(\eta))
                   \sum_{j=x^\pm}d_j(\eta)\partial_j f(\eta).        \tag{2}
\]
Only these neighboring-plane flips depend on \(U\) in \(Hf\). For the sparse linear readout \(f=\sum b_x\sigma_{x^+}\), \(b_x\ge0\), one has \(\|Bf\|_2^2\asymp\sum b_x^2\) and \(\mathcal E(Bf)\le C\sum b_x^2\). The conditional covariance matrix of the planar spins obeys \(cI\preceq\operatorname{Cov}_{\pi_\eta}(\sigma_U)\preceq C I\): its upper bound follows from the conditional gap, and for the lower bound condition on either horizontal checkerboard class, where the unfixed spins are independent with uniformly positive single-site variance, and take the better of the two bounds. The energy upper bound follows from the exponential influence estimate below. Spectral Cauchy–Schwarz in the \(Q\)-space gives
\[
 \langle f,(A-S)f\rangle\ge\|Bf\|_2^4/\mathcal E(Bf)
                     \ge c\sum b_x^2 .                                \tag{3}
\]
Consequently the signed subtraction in (1) has the same order as the bare neighboring-plane flip energy, even when the probing frequency tends to zero.

The correction also acts on the question's original smooth bulk probe when eliminating all even planes. For every positive linear odd-plane readout \(f=\sum_{j\in U^c} b_j\sigma_j\), (3) still holds. Here \(Bf=-\sum_j b_j(m_j-\pi_\eta m_j)\). Conditional on the exterior, the \(m_j\)'s are increasing functions of the remaining spins, giving nonnegative pair covariances. For each \(j\) with a vertical neighbor in \(U\), its own conditional variance is uniformly positive: retain the variance over just one vertical-neighbor spin, whose finite-energy variance and influence on \(m_j\) are bounded below. This gives \(\|Bf\|^2\ge c\sum b_j^2\) for bulk-supported sources. The conditional mean \(\pi_\eta m_j\) uses two independent planar laws above and below \(j\). Its dependence on each exterior spin has exponentially decreasing horizontal influence by the same planar discrepancy estimate, and uses only the odd planes at heights \(j_3,j_3\pm2\). Convolution again gives \(\mathcal E(Bf)\le C\sum b_j^2\), proving the assertion.

Specifically, if \(X_R=\sum_x a_x\sigma_x\) is the variance-normalized fixed smooth bulk probe, put \(X_R^{\rm odd}=2\sum_{x_3\ {\rm odd}}a_x\sigma_x\). Then \(\|X_R-X_R^{\rm odd}\|_2=O(\chi_R^{-1/2})\). The difference's coefficients are \((-1)^{x_3}a_x\). In the Fourier infrared bound the multiplier is bounded for \(|k_3|\ge\pi/2\), costing \(C\sum a_x^2=O(1/\chi_R)\). For \(|k_3|<\pi/2\), arbitrarily many differences of the smooth input give an arbitrarily large inverse power of \(R\) in its modulated Fourier coefficient, and the remaining \(|k|^{-2}\) is integrable. Thus the subtraction in the odd-plane probe's energy is at least \(c/\chi_R\). For a fixed number of bounded Lipschitz tests of the bulk field, at times separated by \(T\ge1\), replace each probe by its odd-plane version at cost \(O(\chi_R^{-1/2})\) by stationarity. The exterior correlation formula following (1a) then uses the actual time gaps and costs \(O(T^{-1})\). The constants may depend on the fixed tests and smooth shapes. [Fourier infrared bound, equation (5.9)](https://arxiv.org/html/1912.07973v4#S5.SS2)

## A nonlinear innovation in the original local flips

For the remaining statements take the infinite critical free state, or its free-box exhaustion before scaling. For the single plane, choose the unit's prescribed sparse grid \(I_R\subset U\) with spacing tending to infinity and the nonnegative weights of its [normalized physical plane source](spatial-field-screen.md). Write \(Y=\sum b_x\sigma_x\), \(b_x=0\) outside \(I_R\), \(s_R^2=\sum b_x^2\). The proof uses \(\max b_x/s_R\to0\) and \(\operatorname{Var}Y\le C s_R^2\), the latter on the stated surface-row-sum scales. Let \(M=PY=\sum b_xg_x\). At any neighboring-plane location \(j\), use \(v_j=1-m_j^2\), \(\nu=\mu v_0>0\) and set
\[
 k_j=\nu^{-1}\mu[v_j\partial_jg_0],\qquad
 L=\sum_{j\in\partial U}\left(\sum_{x\in I_R} b_x k_{j-x}\right)\sigma_j,
 \qquad N=M-L.
\]
Then \(L\) is the Dirichlet-orthogonal projection of \(M\) onto all deterministic linear spin probes (only the two neighboring planes have nonzero coefficients). The kernel \(k\) is nonnegative and decays exponentially along the planes. In fact \(|\partial_jg_x|\le Ce^{-c|x-j|}\) for \(j\in\partial U\). To see this, couple two conditional planar baths whose vertical boundary spins differ at \(j\). The stationary vector of discrepancies is bounded by the planar influence series \(C\sum_{n\ge0}(q\mathsf A)^n\delta_{x(j)}\), where \(\mathsf A\) is the horizontal adjacency matrix and \(x(j)\) the vertical neighbor in \(U\). Summing walks gives the claimed exponential bound. In particular these conditional means and their fixed-site differences are uniformly approximable by bounded local functions with exponential error.

For any \(T_R\to\infty\), let \(\mathscr M^F_t=F(\sigma_t)-F(\sigma_0)+\int_0^t HF(\sigma_s)\,ds\) be the compensated martingale of the **full three-dimensional** local heat bath. Jointly on bounded time intervals,
\[
 \frac{(\mathscr M^Y,\mathscr M^L,\mathscr M^N)_{T_R t}}
              {s_R\sqrt{T_R}}
 \ \Longrightarrow\ (\sqrt{2a_0}W^0_t,\sqrt{2a_1}W^1_t,
                                          \sqrt{2a_2}W^2_t),          \tag{4}
\]
where the three Brownian motions are independent and
\[
 a_0=\nu,\qquad a_1=\nu\sum_{j\in\partial U}k_j^2,\qquad
 a_2=\sum_{j\in\partial U}\mu[v_j(\partial_jg_0-k_j)^2]>0.          \tag{5}
\]
Each martingale in (4) can simultaneously be replaced by its signed restoring integral \(\int HF\), with a vanishing rescaled path error.

Here is the strict positivity in (5). With all boundary spins fixed except \(\eta_{0^+},\eta_{0^-}\), the planar marginal has the exact form
\[
 g_0=\tanh[D_0+\beta_c(\eta_{0^+}+\eta_{0^-})],\qquad |D_0|\le4\beta_c .
\]
The effective field \(D_0\) obtained by removing these two vertical fields is independent of their values. Force all other vertical boundary spins in a fixed disc around the origin to be positive. The disc can be taken of a fixed radius such that \(D_0\ge d_*>0\) uniformly over the rest. In the all-positive exterior with the two indicated fields removed, retaining one in-plane edge and the positive field on its neighbor gives \(\tanh D_0\ge\tanh\beta_c\tanh(2\beta_c)>0\) by ferromagnetic monotonicity. The exponential influence estimate controls a remote change of the boundary even with the two fields removed. Now \(\partial_{0^+}g_0=d(D_0+\beta_c\eta_{0^-})\), where \(d(h)=[\tanh(h+\beta_c)-\tanh(h-\beta_c)]/2\) is even and strictly decreasing in \(|h|>0\). The two values differ by a fixed amount on this event; the derivative is smaller for \(\eta_{0^-}=+1\). Both signs and the disc event have uniformly positive probability by finite energy. As \(v_{0^+}\) is bounded below, even the best constant \(k_{0^+}\) leaves positive squared error. The same local derivative is positive, giving \(a_1>0\).

For (4), the bracket density for any two readouts \(F,G\) is \(2\sum_j(1-\sigma_jm_j)\partial_jF\,\partial_jG\), with mean \(2\sum_j\mu[v_j\partial_jF\,\partial_jG]\). The martingale of \(Y\) has no common jumps with either of the others. For \(L,N\) their mean cross bracket is zero by the definition of \(k\). Truncating every exponential influence to distance \(K\) costs \(O(e^{-cK}s_R^2)\) uniformly in the instantaneous brackets, by convolution on the planes. Truncating the remaining dependence on boundary data in a larger fixed ball has vanishing uniform error as that ball grows. The resulting bracket divided by \(s_R^2\) is a weighted spatial average of translates of a bounded local function centered at the separated grid points, with weights \(b_x^2/s_R^2\) and maximum weight tending to zero. Its variance vanishes: covariance of two fixed local functions on separated balls tends to zero by FKG and \(G(x)\to0\). For example, add and subtract the corresponding linear sums of spins weighted by absolute single-site oscillations to bound the absolute covariance by a finite sum of spin two-point functions. Letting the cutoffs grow gives the constants (5). Stationarity controls the time integral of the absolute bracket-density error on any rescaled compact interval, independently of \(T_R\). Jumps after normalization tend uniformly to zero, so the martingale central limit theorem gives (4), stably with respect to bounded initial labels. [True flip bracket and martingale convergence](time-slice-noise.md) · [Rebolledo's martingale limit theorem](https://doi.org/10.1007/BF00587353)

For the path-error assertion, \(Y/s_R\) is sub-Gaussian by the positive-source Ising bound. The same tail bound with fixed constants holds for \(M/s_R\) by conditional Jensen and for \(L/s_R\) since \(L\) is an absolutely summable positive combination of translates of \(Y\). Thus \(N/s_R\) has a uniform sub-Gaussian tail as well. At integer times stationarity and a union bound make their maxima \(o_{\mathbb P}(\sqrt{T_R})\) in these units. Within each unit interval the reversible forward/backward martingale decomposition bounds increments by the two martingale maxima. Their normalized jump sizes before division by \(\sqrt{T_R}\) are bounded and their bracket rates are bounded by a constant. The exponential martingale bound and another union bound give the same conclusion between integer times. This proves the simultaneous replacement uniformly on rescaled compacts. The infinite-support neighboring-plane functions are limits of local truncations with summable single-spin oscillations.

## The cost of replacing the nonlinear drift

Replacing the force \(HY\) by \(HM\) in the long-time martingale units leaves all three terms of (4), with the last two subtracted. For the time average of the spin readout itself the replacement error satisfies, for every \(T\ge1\),
\[
 c s_R^2/T\ \le \operatorname{Var}\!\left[T^{-1}\int_0^T(Y-M)(\sigma_t)dt\right]
 \ \le C s_R^2/T .                                                     \tag{6}
\]
Indeed \(Y-M\) belongs to the range of \(Q\), whose dual inverse-form norm is bounded by \(\kappa^{-1/2}\|Y-M\|\). Its ordinary squared norm is between \(c s_R^2\) and \(Cs_R^2\) by the two conditional planar covariance bounds. Its Dirichlet energy is \(O(s_R^2)\), as follows from the exponential influences. The spectral formula for an integrated stationary observable yields the upper bound using \(H^{-1}\), and the lower bound by Jensen since \(\int_0^T(1-s/T)e^{-s\lambda}ds\ge c(T^{-1}+\lambda)^{-1}\). [Integrated time form (1)](local-replacement.md)

The same bulk memory subtraction in (3) also acts on the genuinely nonlinear neighboring-plane readout \(N\):
\[
 \langle N,(A-S)N\rangle\ge c_B s_R^2 .                              \tag{7}
\]
To check its coupling into the removed plane, use (2) and the conditional covariance lower bound there. At the column of each anchor \(x\), the two on-column derivatives of its translate of \(g_0\) coincide when both vertical exterior signs equal \(+1\) or both equal \(-1\). On the positive-disc event the two choices yield values separated by a fixed constant. By reflection symmetry their linear subtraction at that column is the same constant \(k_{0^+}=k_{0^-}\). For at least one of the two choices, both residual derivatives therefore have the same sign and absolute value bounded below. Both weights \(d_{x^\pm}\) in (2) are positive and bounded below. Conditional finite energy gives this event uniformly positive probability even when its choice depends on \(D_x\). In \(\ell^2\) over the anchors the other translates' derivative contributions to those columns are at most \(Ce^{-c\,\operatorname{spacing}(I_R)}s_R\) by the exponential convolution bound. Hence \(\|BN\|_2^2\ge c s_R^2\) for large \(R\). Also \(\mathcal E(BN)\le Cs_R^2\). In detail, \(BN\) is a sum with coefficients \(b_x\) of translated bounded functions whose spin oscillations decay exponentially around the anchor. In differentiating (2), the only second differences of a conditional mean satisfy \(|\partial_k\partial_jg_x|\le C\min(e^{-c|k-x|},e^{-c|j-x|})\le Ce^{-c(|k-x|+|j-x|)/2}\); all remaining factors are local or have the first-difference bound above. Summing the convolution proves the energy estimate. Spectral Cauchy–Schwarz gives (7).

## Signed Hermite weight on the remote nonlinear drift

Translate the entire sparse-plane experiment so that the two neighboring planes are macroscopically separated from the support of the question's variance-one bulk magnetization \(X=Y_R\). The plane source retains its zero-field law under this translation. Use the prescribed equal sparse weights, put \(u_R=\sqrt{\chi_R/R^3}\asymp \max b_x/s_R\), and set \(g=X^2-1\), \(d_R=3-\mu X^4\). For all sufficiently large \(T\),
\[
 \frac{\mathbb E\big[ (\int_0^T g(\sigma_t) HN(\sigma_t)\,dt)^2\big]}
      {\mathbb E\big[ (\int_0^T HN(\sigma_t)\,dt)^2\big]}
       =2-d_R+O_\varphi(u_R+\chi_R^{-1/2}+T^{-1}).                  \tag{8}
\]
For the genuine martingale integrals the ratio
\[
 \frac{\mathbb E[(\int_0^T g(\sigma_{t-})\,d\mathscr M^N_t)^2]}
      {\mathbb E[(\mathscr M^N_T)^2]}
       =2-d_R+O_\varphi(u_R)                                         \tag{9}
\]
holds for every \(T>0\). No time-scale relation between the two processes enters (8); the weight is evaluated in the evolving configuration.

Write \(\Gamma_N=2\sum_j(1-\sigma_jm_j)(\partial_jN)^2\). Its fluctuations satisfy \(\|\Gamma_N-\mu\Gamma_N\|_2\le C(\max b_x)s_R\). Indeed, differentiating this expression and using the first and second influence bounds from (7) yields
\[
 \|\partial_y\Gamma_N\|_\infty
       \le C(\max b_x)\sum_x b_x e^{-c|x-y|}.
\]
For a bounded spin function \(F\), both \(\sum_y\|\partial_y F\|_\infty\sigma_y\pm F\) are increasing. FKG bounds \(\operatorname{Var}F\) by the variance of that positive linear majorant. In the present case its standard deviation is at most \(C(\max b_x)s_R\) by positive covariance and the triangle inequality for translated plane sources. Since \(\mu\Gamma_N=2\mathcal E(N)\asymp s_R^2\) and the bulk readout has uniformly bounded eighth moment, replacing \(\Gamma_N\) by its mean in \(\mu[g^2\Gamma_N]\) costs \(O(u_R s_R^2)\). The Itô isometry and \(\mu g^2=2-d_R\) give (9).

For (8), \(N\) and \(g\) have disjoint spin supports, so \(H(Ng)=gHN+NHg\) and \(2\mathcal E(Ng)=\mu[g^2\Gamma_N+N^2\Gamma_g]\). The bulk coefficients have squared sum \(O(\chi_R^{-1})\). A single-spin difference therefore gives \(\Gamma_g\le C\chi_R^{-1}(1+X^2)\), and \(\mu[N^2\Gamma_g]\le C s_R^2/\chi_R\) by the uniform moments of \(N/s_R\). In the reversible stationary process, twice \(\int_0^T NHg\) equals the sum of the forward martingale integral of \(N\) against the flips of \(g\) and its reverse-time counterpart. The two sums of uncorrected increments cancel pathwise because \(N\) is unchanged at every jump of \(g\). Itô isometry therefore bounds the squared norm of \(\int_0^T NHg\) by \(T\mu[N^2\Gamma_g]\). Finally for centered \(F\),
\[
 (2T)^{-1}\mathbb E\big[(\int_0^T HF\,dt)^2\big]
        =\mathcal E(F)-T^{-1}\langle F,(I-e^{-TH})F\rangle .
\]
Both \(F=Ng\) and \(F=N\) have variance at most \(Cs_R^2\). The denominator in (8) is at least \(cT s_R^2\) for large \(T\). Replacing \(H(Ng)\) by \(gHN\) in the squared norm costs \(O(Ts_R^2/\sqrt{\chi_R})\) by Cauchy–Schwarz. Substitution gives (8).

On clocks \(1\ll T_R\ll\chi_R\), the random amplitude can also be observed in law. Along any subsequence \(X(\sigma_0)\Rightarrow X_*\), both the weighted innovation and the weighted signed drift in (9) and (8), divided by \(s_R\sqrt{T_R}\), converge jointly on compact rescaled intervals to \((X_*^2-1)\sqrt{2a_2}W^2\), with the same Brownian path in the two limits and \(W^2\) independent of \(X_*\). In fact the forward/backward martingale inequality and bulk energy bound give \(\sup_{t\le CT_R}|X(\sigma_t)-X(\sigma_0)|\to0\) in probability. The weight in the innovation integral can be replaced by its initial value using stopped martingale isometry and the bounded bracket density of \(\mathscr M^N/s_R\). In the drift, Dynkin's formula for \(Ng\) gives the same weighted innovation plus the integral of \(N\) against \(\mathscr M^g\), minus the endpoint change of \(Ng\) and \(\int NHg\). The forward and reverse martingale maximal inequalities bound the two integral errors in uniform norm by \(O_{L^2}(s_R\sqrt{T_R/\chi_R})\); for the reverse term use the difference of its values at the two reverse times. The endpoint error is \(o_{\mathbb P}(s_R\sqrt{T_R})\) by bulk freezing and the uniform maxima estimate following (5). Stable convergence in (4) then gives the claim.

In particular, on the unit's unbounded scales with \(d_R\ge c R^{-2/5}[\log(2+R)]^{-7/5}\) and \(\chi_R\ge cR^{3/2}\), both ratios are below two by \(d_R[1+o(1)]\) when \(T d_R\to\infty\), since \(u_R\le C R^{-1/2}\). A fixed shortfall of the same signed planar drift ratio on an unbounded sequence would establish the Binder criterion. The dynamical replacement proves the relative accuracy of this measurement, while its known amplitude still comes from the original fourth cumulant. [Existing physical-scale lower bound](langevin-response.md)
