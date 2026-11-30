# The time of a four-leg magnetic contact

Author derivation, 2026-11-30. At a marked flip of the activated chain all four magnetic legs can meet at the same site and the same exterior spin configuration. On the exterior windows of the [spatial intersection estimate](response-intersection.md), the [signed massive Langevin vertex](activated-mark.md) retains order \(\chi_R^2/R^3\) even when all four legs have age at least \(cR^2\) and each pair of ages differs by at least \(c'\chi_R\). These ages are in units of the activated clock. There is also an exact identity in physical spin normalization when the four ages are equal. Its two terms have uniformly bounded absolute integrals. The remaining sign concerns the correlation of squared magnetization with the local flip noise on a single stationary trajectory.

## A contact measured at equal ages

Use a finite free box in zero field, with its Ising law \(\mu\), and \(Y=\sum_i a_i\sigma_i\) with the fixed positive probe and the infinite-volume normalization. Write \(V=\mu Y^2\le1\) and \(D=3V^2-\mu Y^4\). Let \(A\) be the positive [activated spin generator](activated-spin-clock.md), \(P_t=e^{-tA}\), \(f_t=P_tY\), and \(v_t=\mu f_t^2\). A flip edge \(e=(i,\tau)\) fixes the exterior spins \(\tau=\sigma_{\ne i}\) and joins its two completions. Give it the unoriented conductance \(c_e=\mu(\tau,+)q_i(\tau,+)=\mu(\tau,-)q_i(\tau,-)\). Put
\[
 d_e(t)=f_t(\tau,+)-f_t(\tau,-),\qquad
 \Gamma_t(\sigma)=\tfrac12\sum_i q_i(\sigma)
                  [f_t(\sigma^i)-f_t(\sigma)]^2,\qquad
 Q_4=\int_0^\infty\sum_e c_e d_e(t)^4\,dt .
\]
The rates \(q_i\) are attractive, so \(d_e(t)\ge0\). Each factor refers to the same flip edge at the same age. Let \(X_t\) be one stationary spin chain and put \(W=2\int_0^\infty\Gamma_t(X_t)\,dt\). Then
\[
 \begin{aligned}
 D&=2Q_4-12\int_0^\infty\operatorname{Cov}_\mu(f_t^2,\Gamma_t)\,dt,\\
  &=2Q_4+3\operatorname{Var}(W)-6\operatorname{Cov}(Y(X_0)^2,W),
 \qquad \mathbb E W=V .                                               \tag{1}
 \end{aligned}
\]
Both identities hold at each finite volume without a resolvent mass. In particular,
\[
 Q_4\le\mu Y^4,\qquad
 \int_0^\infty|\operatorname{Cov}_\mu(f_t^2,\Gamma_t)|\,dt
       \le(\mu Y^4+V^2)/4 .                                           \tag{2}
\]
Thus a bounded gain in the right side of (1) would transfer directly to the physical Binder deficit.

For the proof, write \(x,y\) for the two values of \(f_t\) at an edge. The identity
\[
 (x-y)(x^3-y^3)
   =\tfrac32(x^2+y^2)(x-y)^2-\tfrac12(x-y)^4
   \ge \tfrac14(x-y)^4
\]
and reversibility give
\[
 -\partial_t\mu f_t^4
     =12\mu(f_t^2\Gamma_t)-2\sum_e c_e d_e(t)^4,\qquad
 -\partial_t v_t=2\mu\Gamma_t .
\]
Integration gives the first line of (1), \(Q_4\le\mu Y^4\), \(\int\mu(f_t^2\Gamma_t)\,dt=\mu Y^4/12+Q_4/6\), and \(\int v_t\mu\Gamma_t\,dt=V^2/4\). These imply (2). Since \(\mu Y^4\le3V^2\), Schwarz in the second line of (1) also bounds \(\operatorname{Var}W\) by an absolute constant.

To obtain that second line, use the pointwise conditional-variance identity
\[
  P_t Y^2-f_t^2=2\int_0^t P_{t-s}\Gamma_s\,ds .
\]
Pair it with \(\Gamma_t-\mu\Gamma_t\). Stationarity and reversibility identify \(\int\operatorname{Cov}(P_tY^2,\Gamma_t)\,dt\) with \(\tfrac12\operatorname{Cov}(Y(X_0)^2,W)\). The ordered two-time integral \(2\int_{s<t}\operatorname{Cov}(P_{t-s}\Gamma_s,\Gamma_t)\,ds\,dt\) equals \(\operatorname{Var}(W)/4\). These integrals exist by the finite-box gap. The bound from (1) is uniform after this calculation. The two times in \(W\) see the actual intervening spin trajectory.

At age zero the integrand in (1) has a favorable sign. The law proportional to \(\mu(\sigma)q_i(\sigma)\) makes spin \(i\) an independent fair sign and leaves its complement with the Ising law on \(\Lambda\setminus i\). Indeed the factor \(q_i\) cancels every interaction incident to \(i\). Therefore \(\mu[Y^2q_i]\le V\mu q_i\) by the zero-field Griffiths inequalities, since all \(a_i\) are nonnegative. Summing with coefficients \(2a_i^2\) gives \(\operatorname{Cov}(Y^2,\Gamma_0)\le0\). At positive age the edge weight acquires the factor \(d_e(t)^2\).

The initial clock interval can be removed at quantitative cost. For every \(T\ge0\),
\[
 \int_0^T\left[\sum_e c_e d_e(t)^4+
               |\operatorname{Cov}_\mu(f_t^2,\Gamma_t)|\right]dt
           \le C_\varphi T/\chi_R .                                    \tag{3}
\]
In fact Jensen and convexity of the fourth power give \(0\le\mu Y^4-\mu f_T^4\le4\langle Y^3,(I-P_T)Y\rangle\le4T\sqrt{\mathcal E(Y^3)\mathcal E(Y)}\). Both spin energies are \(O(1/\chi_R)\) from the flip difference, the bounded rates and the fourth moment. Also \(V-v_T\le2T\mathcal E(Y)\). The proof of (2) now applies on \([0,T]\). On the native scales with \(D\gtrsim R^{-2/5}\log(2+R)^{-7/5}\) after the free-box limit, truncation to \(t\ge R\) preserves (1) to relative \(o(1)\), since \(\chi_R\gtrsim R^{3/2}\) there. This truncation controls each integrand in absolute mass. [Current lower bound and normalization](langevin-response.md)

## Four ages at a shared flip

Let \(m>0\), \(h_e(t)=e^{-mt}d_e(t)\) for \(t\ge0\) and zero otherwise, and \(g_e=\int h_e(t)\,dt=\Delta_i(m+A)^{-1}Y(\tau)\). For any set of flip edges \(E\) put \(M_E=\sum_{e\in E}c_e g_e^4\). The positive spin measure corresponding to the signed massive vertex has joint density
\[
                  c_e\prod_{j=1}^4h_e(t_j)\,dt_1\cdots dt_4 .
\]
Thus under its normalized law on \(E\), the shared flip has mass \(c_e g_e^4/M_E\). Given this one edge, the four ages have independent draws from \(p_e=h_e/g_e\). Zero-weight edges are ignored. The shared spin configuration remains in every leg. The independent draws are conditional on that configuration.

For \(2\le k\le4\) and a measurable \(B\subset\mathbb R^{k-1}\),
\[
 \mathbb P_E\!\left((t_2-t_1,\ldots,t_k-t_1)\in B\right)
       \le |B|\left(\frac{\mu Y^4}{M_E}\right)^{(k-1)/3}.            \tag{4}
\]
Indeed the conditional lag density is bounded by \(\int p_e^k\) by translation and Hölder. Interpolating with \(\int p_e=1\) gives \(\int p_e^k\le(\int p_e^4)^{(k-1)/3}\). Under the normalized flip law the mean of \(\int p_e^4\) is bounded by \(Q_4/M_E\). Apply Jensen and (2). The same bound holds if the set of lags is allowed to depend on the entire shared edge with a uniform bound on its volume. Whenever \(M_E\gtrsim J_R=\chi_R^2/R^3\), a prescribed pair-lag interval of length \(L\) therefore has probability \(O(L/J_R^{1/3})\) in the full sector.

The proved \(J_R\) scale can also be carried by an explicit portion with a longer time separation. Put \(u_R=\sqrt{\chi_R/R^3}\). Suppose that \(|Q|\asymp R^3\) and for each \(i\) in a positive-density subset \(Q'\) one has
\[
              \sum_{\tau}c_{i,\tau}\bar g_{i,\tau}\ge c_0u_R,\qquad
 \bar g_e=\int_T^\infty h_e(t)\,dt .                                  \tag{5}
\]
For \(T=0\) this is precisely the mean-gradient input in the [massive vertex estimate (9)](activated-mark.md). Restrict the four ages to \([T,\infty)\) and multiply the density by
\[
 b_e=\min(1,u_R^2/\bar g_e^2)
\]
on \(Q'\), setting \(b_e=0\) where \(\bar g_e=0\). The mass \(H_i=\sum_\tau c_e b_e\bar g_e^4\) is at least \(c_1 u_R^4\) at every such site. To see this, \(\sum_\tau c_{i,\tau}\le C_\beta\). The edges with \(\bar g_e\ge c_0u_R/(2C_\beta)\) carry at least \(c_0u_R/2\) of the first moment in (5). On them \(b_e\bar g_e^4\ge c u_R^2\bar g_e^2\), and Schwarz proves the lower bound. Use an additional factor \(c_1u_R^4/H_i\le1\) to give every site the same total mass. Write \(\widehat\Pi\) for the normalized resulting measure. Its mass before normalization is \(c_1|Q'|u_R^4\asymp J_R\). For \(\bar p_e=\mathbf1_{t\ge T}h_e/\bar g_e\),
\[
 \mathbb E_{\widehat\Pi}\int\bar p_e^2
   \le \frac{C u_R^2}{J_R}\sum_e c_e\int_0^\infty d_e(t)^2\,dt
   \le C/\chi_R .                                                      \tag{6}
\]
Here \(b_e\bar g_e^2\le u_R^2\), and integrated spin energy is \(V/2\). Consequently every pair-lag interval of length \(L\) has probability at most \(CL/\chi_R\) by the conditional autocorrelation bound. An interval for one age whose location can depend on the entire edge and all three other ages costs at most \((CL/\chi_R)^{1/2}\), by conditional Schwarz. In particular, after choosing a small fixed \(\epsilon>0\), at least half the calibrated mass has all six pairwise age gaps larger than \(\epsilon\chi_R\).

## A remote contact after diffusion time

On the SQ scales with the exterior cube from the [spatial construction](response-intersection.md), take \(Q\) at distance at least \(\delta R\) from the support of \(Y\), with \((G_\Lambda a)_i\asymp u_R\) throughout \(Q\) in sufficiently large free boxes. Choose \(m_R\) by the local-magnetization bound in [the massive estimate](activated-mark.md), decreasing its fixed prefactor if needed for the covariance lower bound of this cube. Then (5) holds on a positive-density \(Q'\) for \(T=cR^2\) with \(c>0\) fixed independently of \(R\).

For the proof let \(B=(|Q|u_R)^{-1}\sum_{i\in Q}\sigma_i\). The susceptibility row sum gives \(\|B\|_2=O(1)\). The resolvent choice gives \(2\sum_\tau c_{i,\tau}g_{i,\tau}\ge c_2u_R\) throughout \(Q\). On the other hand,
\[
 \frac{2}{|Q|u_R}\sum_{i\in Q,\tau}c_{i,\tau}\int_0^T h_{i,\tau}(t)\,dt
     \le\langle B,(I-P_T)Y\rangle
     \le C_\varphi R^{3/2}e^{-c_\beta\delta R}
          +C_\varphi e^{-c_\beta\delta^2R^2/(1+T)} .                 \tag{7}
\]
The first bound uses positivity and \(\langle\sigma_i,AP_tY\rangle=2\sum_\tau c_{i,\tau}d_{i,\tau}(t)\). For the last bound the [short-time propagation and Chebyshev extension](low-frequency-response.md) apply to these spin rates. In detail, dominate attempted updates by clocks of a fixed rate \(K_\beta\ge\sup q_i\) and accept using the current spin and its neighbors. Disagreement with the process frozen outside the radius-\((d-1)\) source neighborhood requires a time-ordered nearest-neighbor path of length \(d\), for \(d\) the separation. Its per-source probability at time \(v\) is at most \((6eK_\beta v/d)^d\). The frozen process leaves \(B\) fixed and remains reversible. Use \(P_{T/\lceil T\rceil}\) for \(T>0\) in the Chebyshev proof, cutting the polynomial degree at \(\lfloor c_\beta d\rfloor\) small enough to pay its \(7^k\) coefficient bound. The remaining random-walk tail gives (7), with \(T=0\) immediate.

Take \(T=cR^2\) small enough in (7) to spend at most half of the known mean summed over \(Q\). Monotonicity gives \(2\sum_\tau c_{i,\tau}\bar g_{i,\tau}\le(G_\Lambda a)_i\le Cu_R\) at each site, by integrating the unweighted gradient. The lower mean therefore yields (5) on at least \(c_3|Q|\) sites. Inserting it into (6) gives order \(J_R\) of shared-exterior-edge mass with all four ages beyond \(cR^2\) and all six age gaps beyond \(\epsilon\chi_R\). Only the aggregate remote response in (7) needs the diffusion-time scale. The finite-box estimates use the prescribed order of limits.

## Reading the clock in the original Langevin environment

Let \(B_s=T_sH_s\), \(Z_i(t)=s^{-2}\ell_i\cdot\nabla e^{-tB_s}C_a\), \(p_i=\ell_i\cdot z\), \(U(p)=6\operatorname{sech}^4p-4\operatorname{sech}^2p\), and \(k_4=3/(8\pi^2)\). Use the original joint equilibrium of the spins and \(z\), permitting \(\tau=\sigma_{\ne i}\) to be sampled from the posterior at the common insertion. With \(K_a=1+\|a\|_1\) the signed age measure in that environment satisfies
\[
 \begin{split}
 &\left|s^2T_s\sum_i\int_{\mathbb R_+^4}
   e^{-m\sum_jt_j}\mathbb E\!\left[
       U(p_i)\,b(i,\tau,\boldsymbol t)\prod_{j=1}^4 Z_i(t_j)\right]d\boldsymbol t
       -k_4\sum_e c_e\int_{\mathbb R_+^4}b(e,\boldsymbol t)
                                      \prod_{j=1}^4h_e(t_j)d\boldsymbol t\right|\\
 &\hspace{46mm}\le C K_a^2 m^{-3}s^{-1/128}
                       \qquad (|b|\le1).                               \tag{8}
 \end{split}
\]
In particular this controls the total variation error after projection to the shared edge and the ages. The projected measure includes both signs of the local force. The unprojected local-field measure still has both signs.

For the equal-age density, replace the four time integrals by one and remove the mass. Uniformly in measurable \(|b(e,t)|\le1\),
\[
 \left|s^2T_s\sum_i\int_0^\infty
  \mathbb E[U(p_i)b(i,\tau,t)Z_i(t)^4]\,dt
        -k_4\int_0^\infty\sum_e c_e b(e,t)d_e(t)^4\,dt\right|
        \le C K_a^2 s^{-1/128}.                                      \tag{9}
\]
Thus the first term in the physical identity (1) can be measured by four derivatives at exactly the same age and in the same Langevin state, with conversion factor \(2/k_4\). Equation (9) is a density statement with a single time integration.

For both estimates use the volume-uniform [integrated derivative comparison (1) and the pointwise bounds in (8)](activated-mark.md). Replace each \(Z_i(t)\) with \(\pi^{-1}\operatorname{sech}(p_i)d_e(t)\). Since \(|U|\le4\operatorname{sech}^2p\), one error leg and one retained leg are controlled in the weighted \(L^2\) norm there, while each of two other legs has supremum \(C K_a\). This gives the error in (9) directly over the shared age. For (8) the two bounded legs cost \(m^{-2}\) in time integration and each of the \(L^2\) legs costs \(O(m^{-1/2})\) by Schwarz before pairing over the common state. This argument permits a joint mask \(b\) of arbitrary sign. After replacement the conditional local-field integral equals \(c_e(k_4+O(s^{-2}))\) pointwise in the exterior spins, by the one-site density in the same comparison. Its total error is controlled by (2) for (9) and the massive spin product bound of order \(K_a^2m^{-3}\) for (8).

With the stated \(m_R\) and \(s_R\) diagonal in the massive estimate, (8) incurs \(O(J_R/R)\). Further increasing the auxiliary \(s_R\) can make the error in (9) smaller than any prescribed power of \(R^{-1}\). Neither operation changes the spin marginal. Applied to the remote calibrated portion and its six gap restrictions, (8) retains a strictly positive signed mass of order \(J_R\) in the original lift. Applied to fully synchronized ages, (9) and (2) give order at most one in the same vertex normalization. The scalar \(D\) in (1) contains the additional physical noise covariance. At present the punctured-site sign at time zero supplies no scale-uniform lower bound on its integrated contribution at the long ages in (3).

## The part of the gate clock visible to the spins

The actual stationary Langevin trajectory gives a second interpretation of both vertices. On a fixed finite graph let \(L_i\) denote the activated limit of the local gate time \(s^2\int_0^{T_st}\operatorname{sech}^2(p_i(v))\,dv\). Use the [successful-flip and return mark law (5)](activated-spin-clock.md). For an unoriented edge weight \(b_e(t)\) of bounded time support, define
\[
 \begin{aligned}
 \mathcal L(b)&=\frac2{\pi^2}\sum_i\int b_{i,X_{t,\ne i}}(t)\,dL_i(t),\\
 W(b)&=\int\sum_i q_i(X_t)b_{i,X_{t,\ne i}}(t)\,dt,\qquad
 J(b)=\sum_{\text{flips }(i,t)} b_{i,X_{t,\ne i}}(t).
 \end{aligned}
\]
Exterior spins take identical values just before and after the flip. In the marked process let \(\mathcal H\) be the closed linear span of the \(L^2\) observables \(F(X_r)\) at deterministic spin times \(r\ge0\). Then
\[
 \begin{aligned}
 \operatorname{Proj}_{\mathcal H}\mathcal L(b)&=W(b),\\
 \mathbb E\big[(\mathcal L(b)-W(b))(\mathcal L(k)-W(k))\big]
     &=\frac23\int\sum_e c_e b_e(t)k_e(t)\,dt .                       \tag{10}
 \end{aligned}
\]
In particular the residuals for disjoint sites or disjoint clock intervals are orthogonal, although the spins in those regions or intervals can be correlated.

Here is the computation. Conditional on the whole spin trajectory the normalized gate mark at a successful flip has mean \(1/3\) and variance \(2/45\). The independent return process has mean \(2/3\) and variance \(8/45\) per unit of the integrated \(q_i\) clock. These numbers follow from the independent exponentials of rates \(n^2\) for a flip, the rate-two compound Poisson processes with the same exponential summands for returns, and \(\sum_{n\ge1}n^{-4}=\pi^4/90\). Consequently
\[
 \mathbb E[\mathcal L(b)\mid X]=W(b)+\tfrac13N(b),\qquad N(b)=J(b)-W(b).
\]
The centered count \(N(b)\) is a compensated jump martingale at the right end of the integration interval. Its covariance with \(N(k)\) is \(2\int\sum c_e b_e k_e\,dt\). Also \(N(b)\perp\mathcal H\). The forward martingale gives orthogonality of an infinitesimal increment to earlier readouts. For a later readout at \(r>t\), use detailed balance at the marked edge,
\[
 \sum_{\sigma,i}\mu(\sigma)q_i(\sigma)b_{i,\sigma_{\ne i}}(t)
       P_{r-t}F(\sigma^i)
 =\sum_{\sigma,i}\mu(\sigma)q_i(\sigma)b_{i,\sigma_{\ne i}}(t)
       P_{r-t}F(\sigma).
\]
This is exactly the equality of the flip and compensator pairings with \(F(X_r)\). The conditional gate noise is orthogonal to the whole spin trajectory. Its covariance averaged over that trajectory is \((4/9)\int\sum c_e b_e k_e\,dt\), using the two conditional variances and \(\mathbb E J(bk)=\mathbb E W(bk)=2\int\sum c_e b_e k_e\,dt\). The centered-count part supplies another \((2/9)\int\sum c_e b_e k_e\,dt\). Finally \(W(b)\in\mathcal H\) by integration of one-time state functions. This proves (10), first for bounded step weights and then by approximation for bounded measurable weights on a finite interval. The residual extends isometrically up to the displayed factor to the edge space \(L^2(c_e\,dt)\).

Choose a bounded deterministic time profile \(\eta\) of compact support with \(\int\eta^2=1\). For \(b_e(t)=\eta(t)\mathbf1_{\{i\in Q\}}g_e^2\), (10) makes the residual clock variance exactly \(2M_Q/3\). Thus even the signed massive vertex of order \(J_R\), after its explicit conversion \(k_4\), is the variance of a part of one shared gate clock orthogonal to every single-time spin readout. For \(b_e(t)=d_e(t)^2\), let \(\widetilde W=\mathcal L(b)\). Finite-graph exponential relaxation permits the full time integral, \(W(b)=W\), and
\[
 \operatorname{Var}(\widetilde W-W)=2Q_4/3,\quad
 \operatorname{Cov}(Y(X_0)^2,\widetilde W)=\operatorname{Cov}(Y(X_0)^2,W),
 \quad
 D=3\operatorname{Var}(\widetilde W)-6\operatorname{Cov}(Y(X_0)^2,\widetilde W).
                                                                         \tag{11}
\]
The variance of the clock beyond its projection supplies exactly the \(2Q_4\) in (1). The term containing \(Y(X_0)^2\) depends entirely on the state-dependent spin rate.

For clarity, \(\widetilde W\) is the fixed-box limit in law and second moment of the actual diffusion bracket
\[
 W_s=2\int_0^\infty T_s|\nabla e^{-tB_s} C_a|^2(z_{T_s t})\,dt .
\]
At each \(s\) the diffusion chain rule and the same two-time variance calculation as in (1) give \(D=3\operatorname{Var}(W_s)-6\operatorname{Cov}_{\rho_s}(C_a(z_0)^2,W_s)\) exactly. Indeed \(-\partial_t\rho_s[(F_t^s)^4]=12\rho_s[(F_t^s)^2T_s|\nabla F_t^s|^2]\), and the independent Gaussian readout in \(C_a\) preserves its fourth cumulant. Combining this identity with (1) gives the following all-volume comparison at every \(s\),
\[
  3[\operatorname{Var}(W_s)-\operatorname{Var}(W)]
  -6[\operatorname{Cov}(C_a(z_0)^2,W_s)-\operatorname{Cov}(Y(X_0)^2,W)]
  =2Q_4 .
\]
Equation (9) measures its right side in the original Langevin environment. Equation (11) identifies each difference separately in the fixed-graph limit.

One step of this transfer is uniform in free-box size. With \(F_t^s=e^{-tB_s}C_a\) and \(v_i=\operatorname{sech}^2p_i\),
\[
 \int_0^\infty\mathbb E_{\rho_s}\left|
 T_s|\nabla F_t^s|^2-
 \frac{s^2T_s}{\pi^2}\sum_i v_i\,\mathbb E[d_{i,\sigma_{\ne i}}(t)^2\mid z]
 \right|dt \le C s^{-1/128}.                                         \tag{12}
\]
To see this, the full unweighted gradient comparison (4) of the [marked leg proof](activated-mark.md) applies to \(Y\). In that proof the local coefficient \(b_i^s=a_\lambda/(s^2 R_i\rho_{\lambda,H})\) also approximates \(\operatorname{sech}p/\pi\) in the unweighted \(s^2T_s\) norm. Indeed at a fixed exterior the first squared norm multiplied by \(\mu(\tau)\) is \(\mu(\tau)T_s\lambda/(s^2R_i)=(1+O(s^{-2}))c_e\). The other one has the same value to this order by the conditional \(v_i\) integral, and the mixed term is \(\mu(\tau)T_s(\pi R_i)^{-1}\int a_\lambda(p)\operatorname{sech}p\,dp=(1+O(s^{-2}))c_e\). The last estimate follows since the two Gaussian distribution functions determining \(a_\lambda\) differ from their limiting values by exponentially little on \(|p|\le\lambda/2\), and the secant has exponential tails. These bounds are uniform at bounded physical field. Integrating the squared-error estimate against the spin energy and using (4) there gives the same comparison for \(Z_i(t)\) without a \(v_i\) multiplier. The Gram matrix \(QQ^{\mathsf T}/s^2\) differs from the projection onto \({\rm ran}(Q)\) by \(O(s^{-2})\) in operator norm. The perpendicular part has total integrated gradient energy \(\|\operatorname{Proj}_\perp c_a\|^2/2=O(\|a\|_2^2/s^2)\) by its independent OU evolution. Schwarz for the two squared gradients and conditional expectation given \(z\) give (12). Stationarity then bounds the \(L^1\) error of the corresponding additive functionals on a single diffusion trajectory by twice its right side.

Here are the fixed-graph details needed to take the gate-clock limit with the exterior-spin weight in (12). For a bounded nonnegative spin weight \(k_{i,\tau}\), use \(\mathbb E[k_{i,\sigma_{\ne i}}\mid z]\) in the local gate potential. On the transverse well tube of exterior sign \(\tau\) in the [activated form proof (3)](activated-spin-clock.md), this conditional expectation tends uniformly to \(k_{i,\tau}\), since the other spins are conditionally independent with means \(\tanh p_j\). The same one-dimensional lower bound therefore applies edge by edge with the constant potential \(k_{i,\tau}\). For recovery, prescribe the corresponding minimizing profiles on the edges of \([0,1]^{|\Lambda|}\). They agree at all corners and form a Lipschitz function on the finite one-skeleton. Extend it to a bounded Lipschitz function on the cube, then compose with the scalar resistance coordinates of the form proof. On the part of the \(i\)-interface where every transverse coordinate lies in its well, these transverse resistance coordinates are exactly zero or one, so the \(i\)-derivative of the recovery is the prescribed edge derivative. The transverse complement has vanishing interface measure, while the extension has bounded derivatives in the resistance coordinates. This proves the matching upper bound with the same interface tail majorants. Strong convergence of the tilted semigroups gives the joint Laplace transforms with bounded spin readouts. On each edge the constant-potential formula is the successful-flip and return law with Laplace argument multiplied by \(k_{i,\tau}\).

Apply this first to deterministic time-step weights. On a fixed finite interval and graph, \(d_e(t)^2\) is uniformly continuous over the finitely many edges. Approximating in the uniform norm costs its error times the sum of mean gate times, which stays bounded at fixed graph and horizon. In (12) this proves joint weak convergence with the initial spin readout and the truncated bracket. The mean remaining diffusion bracket beyond \(T\) is \(\operatorname{Var}_{\rho_s}(F_T^s)\), which converges to \(v_T\) at each fixed \(T>0\) and then tends to zero. Finally the truncated \(W_s\) is, in law, the quadratic variation of the backward martingale \(F^s_{T-u}(z_{T_su})\) on \([0,T]\), by reversibility. The martingale bracket inequality and Doob's inequality give \(\mathbb E W_s^3\le C\,\mathbb E_{\rho_s}|C_a|^6\) after increasing \(T\) to infinity. These sixth moments are uniformly bounded. This supplies the second-moment passage and the mixed moment with the initial squared readout. The weighted gate-law convergence here takes \(s\to\infty\) at each fixed graph, while (8), (9), and (12) carry their displayed volume-uniform errors. [Martingale quadratic-variation inequality](https://arxiv.org/abs/1308.2418)

## A pair of spin times on opposite sides of the contact

The residual clock \(\mathcal R(b)=\mathcal L(b)-W(b)\) has an exact signed response to two observations on one trajectory. Extend the stationary marked chain to the whole real line. For \(r<s\) and square-integrable spin functions on the fixed finite graph,
\[
 -3\operatorname{Cov}\big(\mathcal R(b),F(X_r)G(X_s)\big)
    =\int_r^s\sum_e c_e b_e(t)
       \Delta_e P_{t-r}F\,\Delta_e P_{s-t}G\,dt .                    \tag{13}
\]
Given the spin path, the only residual with nonzero conditional mean is \(N(b)/3\). Increments of \(N(b)\) after \(s\) pair to zero by their forward compensation. Before \(r\), detailed balance moves a marked arrival at \(t\) to a marked departure with the same exterior, giving zero against the conditional future product. For \(r<t<s\), the earlier observation has conditional mean \(P_{t-r}F(\sigma)\) just before a possible flip by reversibility. The later one has mean \(P_{s-t}G(\sigma^i)\) after an \(i\)-flip, and \(P_{s-t}G(\sigma)\) in the compensator. Summing the two orientations with common conductance gives minus the product of the two displayed differences. This proves (13). The one-time pairing in (10) is recovered at \(r=s\).

In fact (10) makes the orthogonal projection of \(F(X_r)G(X_s)\) onto the closed space of residual gate integrals equal to \(-\mathcal R(k)/2\), where \(k_e(t)=\mathbf1_{[r,s]}(t)\Delta_eP_{t-r}F\,\Delta_eP_{s-t}G\). Its squared norm is \(\tfrac16\int_r^s\sum c_e k_e(t)^2\,dt\). A residual supported in \([0,T]\) is orthogonal to any bounded spin observation from the entire past up to 0 or from the entire future after \(T\), by the same forward and reversed compensation.

For two unfiltered magnetic readouts this projection gives a short-interval bound in physical units. Taking \(r=0,s=T,F=G=Y\), the projection of \((Y(X_T)-Y(X_0))^2\) is \(\mathcal R(k)\). Thus
\[
 \frac23\int_0^T\sum_e c_e d_e(t)^2d_e(T-t)^2\,dt
 \le \operatorname{Var}[(Y(X_T)-Y(X_0))^2]
 \le C_\beta\left[T^2\Big(\sum_i a_i^2\Big)^2+T\sum_i a_i^4\right].
\]
For the last bound, twice the spin increment is the difference of its forward and reversed martingale increments, since the identical drift integrals cancel under time reversal. Each martingale has jumps of size \(2a_i\) at \(i\), and predictable bracket bounded by \(C_\beta T\sum_i a_i^2\). Its optional quadratic variation differs from that predictable bracket by a compensated jump sum of squared norm at most \(C_\beta T\sum_i a_i^4\). Apply the fourth-moment martingale inequality to both directions. In particular a bounded interval of unfiltered spin times carries only \(O_\varphi(\chi_R^{-2}+\sum_i a_i^4)\) of this four-leg measurement.

Let \(u=(m+A)^{-1}Y\), \(g_e=\Delta_e u\) as above, and use the actual magnetic observations
\[
 B_m^-=\int_0^\infty e^{-ma}Y(X_{-a})\,da,\qquad
 B_m^+(T)=\int_0^\infty e^{-ma}Y(X_{T+a})\,da .
\]
For any nonnegative \(\eta\) supported in \([0,T]\) with integral one and finite \(L^2\) norm, (13) gives
\[
 -3\operatorname{Cov}\big(\mathcal R(\eta b),B_m^-B_m^+(T)\big)
   =\int_0^T\eta(t)\sum_e c_e b_e\,
                     \Delta_e P_tu\,\Delta_e P_{T-t}u\,dt .           \tag{14}
\]
At fixed graph \(m>0\) justifies Fubini by the boundedness of \(Y\) and the second moment in (10). On the exterior cube use \(T_0=cR^2\) from (7), \(\bar g_e=\int_{T_0}^\infty e^{-mv}d_e(v)\,dv\), and write \(w_e\le1\) for the complete site and edge thinning in (6), extended by zero off its selected edges. Take \(b_e=w_e\bar g_e^2\). For \(0\le t\le T\le T_0\), positivity gives \(\Delta_e P_tu=e^{mt}\int_t^\infty e^{-mv}d_e(v)\,dv\ge e^{mt}\bar g_e\). Consequently
\[
 -\operatorname{Cov}\big(\mathcal R(\eta b),B_m^-B_m^+(T)\big)
       \ge \tfrac13 e^{mT}\sum_e c_e w_e\bar g_e^4
       \ge c_\varphi J_R .                                            \tag{15}
\]
This detects the full proved scale of the same-environment vertex by a signed, two-time magnetic experiment across an interval as long as \(cR^2\). For the flat average \(\eta=T^{-1}\mathbf1_{[0,T]}\), (10) gives \(\operatorname{Var}\mathcal R(\eta b)\le CJ_R/T\). In particular the lower bound in (15) is for the specified time integrals of magnetization in their unnormalized mass convention. Replacing their product by any one-time squared magnetization gives identically zero by (10). The remaining contribution to the equal-time Binder test is the spin projection in (1) and (11).

The left side of (15) can also be approached on a single diffusion trajectory at each fixed box. For the flat average use its gate term \((2s^2T_s/\pi^2)\int_0^T\eta(t)\sum_i v_i\,\mathbb E[b_{i,\sigma_{\ne i}}\mid z_{T_st}]\,dt\). Subtract the integral of \(\eta(t)\sum_iq_i b_{i,\sigma_{\ne i}}\) evaluated on the well signs at time \(T_st\). At the two magnetic times read the bounded conditional spin mean \(\sum_i a_i\tanh p_i\). The joint Laplace-transform convergence just proved for this exterior weight also gives first-moment convergence with bounded spin readouts. Indeed the positive gate term has convergent mean by the one-site \(v_i\) integral conditional on the exterior spins. Its weak convergence with converging first moment gives uniform integrability. The well-state compensator is bounded at fixed graph. Apply this at each pair of magnetic times and average against the integrable exponential kernels in (14), using the fixed-graph supremum \(\|a\|_1\) of each readout. This last transfer allows \(s\) large after fixing the box. Equations (8) and (9) give the uniform-in-box derivative measurements separately.
