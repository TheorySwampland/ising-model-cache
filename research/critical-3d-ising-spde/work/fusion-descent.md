# Temperature response and descent of the Wick-square width

2026-11-30. In the stationary local Langevin dynamics of the original Ising lift, every square considered below with spatial width \(r=o(R)\) has vanishing mean-square change up to physical times \(o(R^2)\). Its even-sector spectral mass is tight on frequencies of order \(R^{-2}\), uniformly on the strict records. Under Gaussianization the wide square retains positive two-time covariance at each fixed multiple of \(R^2\); the narrow square vanishes even before any frequency cutoff. The single-time inputs improve both ends of the fusion interval. For \(\max(1,p_*)<p'<3/2\), put \(D=D_R\), \(h=\chi_R/R^3\), \(d=3-2p'\), \(J=R^3h^2\), and \(L(x)=1+\log_+(1/x)\). The true local temperature derivative is \(O(\chi_R D L(D)^2)\). At \(r=o(D^{-1/2}/L(D))\) the centered square tends to zero, while at \(r=R D^\gamma,\ 0<\gamma<1/(2p')\) it tends to the nonzero Wick square. Both estimates leave an intermediate interval. [Original centered square](dynamic-wick-square.md) · [Local Langevin equilibrium and generator](lattice-langevin.md)

## Local cooling of one actual magnetic variance

For a fixed macroscopic cube \(Q\) of side comparable to \(R\), choose a fixed smooth nonnegative envelope \(Y=\sum a_i\sigma_i\), of variance one in the infinite critical free state, with a positive plateau on an enlarged copy of \(Q\). For a fixed finite union of such cubes enlarge the plateau once. On \(Q\) and its nearest neighbors \(F(i)=\mu(Y\sigma_i)\asymp\sqrt h\); fixed-shape deficit comparison gives \(-\kappa_4(Y)\le C D\). Let \(F(Q)\) denote the native bonds having an endpoint in \(Q\), and \(E_Q=\sum_{e\in F(Q)}\sigma_e\). Then
\[
       0\le\operatorname{Cov}_c(Y^2,E_Q)
                  \le C_{p',Q,Y}\,\chi_R D L(D)^2.                    \tag{1}
\]
The left side is exactly the derivative of the magnetic variance when the indicated bond couplings increase at unit rate. The previous near-to-far fusion argument used the arbitrary-observer bound \(C\chi_R\sqrt D\). To obtain (1), apply the thermal current survival estimate with the **same positive envelope in both red legs**, including the possibility that the observed bond meets its support. The details below account for the endpoint terms and the outer boundary. [Original thermal survival argument](../../critical-3d-ising-lorentzian/work/thermal-current-survival.md) · [Previous energy input, equation (6a)](dynamic-wick-square.md)

Work first in a finite free box \(\Lambda\) and put \(b=\mu_\Lambda(Y^2)\). At fixed \(R\), for all sufficiently large \(\Lambda\), \(b\asymp1\) and \(F_\Lambda(i)\asymp\sqrt h\) throughout the fixed observation region. All ensuing constants are uniform once these inequalities hold. Use the original covariance tree in a cube of dyadic side comparable to \(R\) containing \(Q\), and retain its open leaves \(W\) in \(Q\); their individual inclusion probability is \(\pi\asymp h\). Given a nonempty finite \(T\subset Q\), write \({\cal C}(T)=[\inf_{\nu\in{\cal P}(T)}\sum_{u,v}\nu_u G_c(u-v)\nu_v]^{-1}\) for its capacity, and set \({\cal C}(\varnothing)=0\). The tree obeys \(\mathbb P(W\cap T\ne\varnothing)\le C h{\cal C}(T)\). [Native covariance tree, equations (1)–(4)](../../critical-3d-ising-lorentzian/work/native-tree-charge.md)

Sample the two ordered red endpoints with mass \(a_i a_j G_\Lambda(i,j)/b\) and their native marked odd component \(S\). Independently sample two blue endpoints with the same law and their augmented component \(K\) with one additional sourceless current. On the observation cube the blue first-visit probability is \(F_\Lambda(u)^2/b\asymp h\); the double-visit probability is at most \(C h G_c(u-v)\). These statements include repeated source labels. Paley–Zygmund on the capacity-minimizing unit charge conditional on \(S\) therefore gives
\[
 \mathbb P(W\cap S\ne\varnothing)\le C\mathbb P(K\cap S\ne\varnothing)
                   \le C[-\kappa_{4,\Lambda}(Y)]/b^2\le C D .         \tag{2}
\]
The second inequality is the one-sided native-to-augmented comparison for fixed labels followed by their independent source average. The last bound uses monotonicity of the absolute fourth kernel on exhausting free graphs and fixed-shape comparison. No permutation symmetry of the endpoint geometry is needed. [Fixed-label comparison and visit estimates, equations (9)–(13)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-endpoint-path-defect.md)

For each \(W\) multiply the couplings of \(F(W)\) by \(1-s,\ 0\le s\le1\). Put \(B(s)=\mathbb E_W[1-\mu_s(Y^2)/b]\). Then \(B(1)\le\mathbb P(W\cap S\ne\varnothing)\). Indeed complete removal of the vertices gives this upper bound by the exact native-record deletion comparison. Cutting only their incident bonds leaves the variance \(\mu_{\Lambda\setminus W}((\sum_{i\notin W}a_i\sigma_i)^2)+\sum_{i\in W}a_i^2\), so its loss is smaller. This direction is important for the overlapping source and observer. [Normalized native deletion comparison, equation (5)](../../critical-3d-ising-lorentzian/work/native-tree-charge.md)

Write \(\tau=\operatorname{Cov}_\Lambda(Y^2,E_Q)/(|F(Q)| b h)\), bounded uniformly by the two crossed terms. At \(s=0\) switching expands each bond covariance as the sum of the two crossed endpoint weights times the probability that the corresponding two sourced currents have disjoint marked components. Draw an oriented adjacent pair by taking one end uniform in \(Q\) and averaging its six neighbors, bias by the crossed weights, and sample the two currents. The normalizing weight is \(\asymp b h\) and the probability of the disjointness event \({\cal A}\) is \(\asymp\tau\); bonds with both ends in \(Q\) have multiplicity two. Condition the tree to include the chosen end, with the ordinary rooted-leaf distribution. On \({\cal A}\) let \(N\) be the total integer multiplicity of bonds in \(F(W)\) on the two original marked components. The component factorization gives, for all \(s<1\),
\[
 B'(s)\ge c |Q|\pi h\,\tau\,\mathbb E[(1-s)^N\mid{\cal A}],\qquad
           \mathbb E[N\mid{\cal A}]\le C J L(\tau)^2 .                \tag{3}
\]
For the first bound the internal current weight keeps the factor \((1-s)^N\), and the exterior-to-full partition ratio increases when couplings are weakened. The proof of the occupation bound uses the rooted-leaf inclusion kernel \(k_v(z)\le C q(\lfloor|v-z|_\infty/2\rfloor)\), \(q(n)=G_c(ne_1)\), and \(\sup_x\sum_{z\in Q}G_\Lambda(x,z)k_v(z)\le C J\) for \(x\in Q\) and its neighboring layer by the strict square-kernel bound. For either of the disjoint components the unnormalized remaining-leg factor is at most its uncut value, including when a mark is repeated. The one-source-plus-vacuum occupation bound then gives \(\|\mathbf1_{\cal A}\sum_{z\in K_i\cap Q} k_v(z)\|_m\le C m^2J\) for \(m\ge2\). In that bound the ratio of the source potential on \(Q\) to its value at the root is bounded, since both lie between constants times \(\sqrt h\). Integer multiplicities conditional on their zero, even-positive and odd classes have bounded means. Hölder with \(m=\max(2,\lceil\log(1/\mathbb P({\cal A}))\rceil)\) yields (3). These are the occupation estimates from the cited thermal proof; their inputs concern \(Q\) and the two finite source potentials. They do not require that the source supports avoid \(Q\). [Disjoint-component factorization and all-moment bound, equations (2)–(5)](../../critical-3d-ising-lorentzian/work/thermal-current-survival.md)

Integrate (3) using Jensen and \(\int_0^1(1-s)^u\,ds=(1+u)^{-1}\). Since \(|Q|\pi h\asymp J\) and \(J\gtrsim1\), one gets \(B(1)\gtrsim \tau/L(\tau)^2\). Equation (2) gives \(\tau\le C D L(D)^2\), by separating \(\tau\le D\) and \(\tau>D\). The finitely many spin moments defining \(b,F_\Lambda\), and the bond derivative converge under free exhaustion at fixed \(R\). This proves (1) for the infinite critical state, with no assumption that energy covariances increase under exhaustion.

## Which part of the homogeneous temperature derivative is small

There is a finite-distance counterpart of (1) with a single genuine bond at the origin. Write \(\chi_{\beta,R}=\sum_{|x|_\infty\le R}G_\beta(x)\), \(\rho=\chi_{\beta,R}/\chi_R\), and allow \(\beta_c/2\le\beta\le\beta_c\). For a fixed orientation \(e=(0,e_1)\),
\[
 0\le
 \frac{\sum_{a,b\in[-R,R]^3}\operatorname{Cov}_\beta(\sigma_e,\sigma_a\sigma_b)}
      {\chi_{\beta,R}^2}
 \le C\min\{1,\rho^{-4} D L(D)^2\}.                                  \tag{3a}
\]
In particular this is a bound on the actual average avoidance of two sourced currents emerging from a nearest-neighbor pair into a scale-\(R\) magnetic observer. It requires no conditioning on an abstract spatial heat profile.

For a proof choose the envelope to contain a full plateau on the observation cube plus all its translates of \([-R,R]^3\). At homogeneous inverse temperature \(\beta\), normalize the same positive envelope to have variance one at this \(\beta\). Its variance before normalization is comparable to \(R^3\chi_{\beta,R}\), and throughout the observation cube its one-leg potential is comparable to \(\sqrt{\rho h}\). These bounds use the finite-ratio susceptibility comparison and translation in the infinite homogeneous state; they pass simultaneously to sufficiently large free boxes at each fixed \(R,\beta\). The fourth deficit in the new normalization is at most \(C D/\rho^2\) by raw Ursell monotonicity. Keep the leaf tree built from the **critical** covariance. Its hitting upper bound uses \(h{\cal C}\), while the blue visits now give a lower bound \(c\rho h{\cal C}\), since \(G_\beta\le G_c\) in the double-visit energy. Thus the upper bound on \(B(1)\) in (2) becomes \(C D/\rho^3\). In (3) its prefactor becomes \(|Q|\pi\rho h\) with \(\tau_\beta=\operatorname{Cov}_\beta(Y_\beta^2,E_Q)/(|F(Q)|\rho h)\); occupation costs are still \(CJ L(\tau_\beta)^2\) because all potential ratios on the counting window remain bounded. The lower estimate becomes \(c\rho\,\tau_\beta/L(\tau_\beta)^2\). Hence \(\tau_\beta\le C\min\{1,\rho^{-4}DL(D)^2\}\), with constants uniform in \(\beta\) in the displayed range.

To obtain (3a), average its numerator over all translations of \(e\) inside a fixed scale-\(R\) cube, translating its endpoint box with it. The average equals the original numerator by translation invariance. Each translated site pair is inside the plateau, and all bond-to-pair covariances are nonnegative. Therefore this average is at most \(C(R^3\chi_{\beta,R})R^{-3}\operatorname{Cov}_\beta(Y_\beta^2,E_Q)\). The preceding bound on \(\tau_\beta\) proves (3a). The trivial alternative comes from the two crossed products. [Homogeneous envelope and susceptibility comparisons](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/native-energy-spectrum.md)

For \(\beta<\beta_c\) put \(\chi_\beta=\sum_xG_\beta(x)\). The exact homogeneous temperature derivative and the crossed product bound give
\[
 \begin{split}
 -\partial_\beta\chi_\beta^{-1}
   &=\frac{3}{\chi_\beta^2}\sum_{a,b\in\mathbb Z^3}
                   \operatorname{Cov}_\beta(\sigma_e,\sigma_a\sigma_b)\\
   &\le C\left[
        \left(\frac{\chi_{\beta,R}}{\chi_\beta}\right)^2
               \min\{1,\rho^{-4}D L(D)^2\}
                   +1-\frac{\chi_{\beta,R-1}}{\chi_\beta}\right].     \tag{3b}
 \end{split}
\]
Translation of the three positive bond orientations and cubic symmetry give the factor three; exponential clustering justifies the susceptibility differentiation in the subcritical state. In the tail at least one endpoint is outside the box, and summing the two Wick upper products costs at most \(C\chi_\beta(\chi_\beta-\chi_{\beta,R-1})\). Thus when a positive fraction of the critical local susceptibility survives cooling and the inverse-susceptibility derivative remains bounded below, Gaussianization forces a positive fraction of the actual cold susceptibility to lie beyond this fusion scale. Controlling that mass is a separate requirement for replacing (3a) by a bound of the same order on the complete derivative. [Panis, exact inverse-susceptibility current identity, Section 4.1](https://arxiv.org/html/2406.15243v2#S4.SS1)

## Smaller error on both ends of the fusion interval

Use the exact single-replica observable \(\mathcal W_{R,r}(f)\) and positive compact smooth weights from the earlier note. Write \(a_R=D L(D)^2\). For \(C_\rho r/R\le\delta\le\delta_0\) the preceding bound gives
\[
 \operatorname{Var}\mathcal W_{R,r}(f)
       \le C_f[\delta^{3-2p'}+\delta^{-2p'}r^2 a_R],\qquad
 \frac{\operatorname{Var}E_Q}{R^3J}
       \le C_{p'} a_R^{(3-2p')/(3-p')}.                              \tag{4}
\]
In the proof of the earlier (9a) the sole thermal input is the derivative for the envelope covering the observation sites and an auxiliary plateau; choose the same envelope here and apply (1). In the marked-edge dispersion proof of the earlier (6), the zero-field estimate becomes \(C[(\delta+1/R)^{3-2p'}+\delta^{-p'}a_R]\). Taking \(\delta\asymp a_R^{1/(3-p')}\) gives the second bound whenever \(R^{-1}\lesssim a_R^{1/(3-p')}\), as holds on every sufficiently large strict record by the tetrahedral lower bound \(D_R\gtrsim R^{-1/3}[\log(2+R)]^{-2}\). Constants absorb \(D\) bounded below. In particular \(r=o(D^{-1/2}/L(D))\) implies convergence of the actual square to zero in \(L^2\). The same lower floor ensures that \(r/R\to0\), so \(\delta\downarrow0\) may be chosen sufficiently slowly. [Far-center dispersion and path estimates, equations (6), (9a)](dynamic-wick-square.md) · [Same-record tetrahedral floor](../../critical-3d-ising-lorentzian/work/tetrahedron-occupation.md)

For the other end put \(s=\lfloor\epsilon R\rfloor\) for fixed \(\epsilon>0\), and let \(\mathcal W^G_{R,r}\) be the same centered quadratic observable of a Gaussian field of exactly the original lattice covariance. Define \(K_{r,s}\) by contracting the positive kernel \(-\kappa_{4,c}\) against the two nonnegative pair-coefficient arrays in \(\mathcal W_{R,r},\mathcal W_{R,s}\). Then
\[
 \begin{aligned}
 \mathbb E(\mathcal W_{R,r}-\mathcal W_{R,s})^2
   &=\mathbb E(\mathcal W^G_{R,r}-\mathcal W^G_{R,s})^2
                -K_{r,r}-K_{s,s}+2K_{r,s}\\
   &\le C_f(\epsilon+1/R)^{3-2p'}+
       C_{\epsilon,f}\min\big\{(R/r)^3D,\ (R/r)^{p'}\sqrt{D_rD}\big\},
                \qquad 1\le r\le s .                                 \tag{5}
 \end{aligned}
\]
The first term uses the strong square-kernel estimate on the strict records. Only the mixed-width fourth contraction needs an upper bound because the two same-width contractions enter negatively. The coarse pair array has coefficients \(O_{\epsilon,f}(\lambda_R^2/R^6)\), the fine one \(O_f(\lambda_R^2/(R^3r^3))\), and the full envelope fourth-kernel sum is \(O(V_R^2D)\), where \(\lambda_R^2=R^6/V_R\). This gives the first mixed bound. For the second, at any fixed coarse center the pure deficit of its positive unit-mass smear is \(O_{\epsilon,f}(h^2D)\) by macroscopic envelope comparison. At a fine center it is at most \(C u_r^4D_r\), with \(u_r^2=\chi_r/r^3\). Apply the positive-cone mixed fourth comparison to these two smears, integrate their centers, and multiply by \(\lambda_R^4\asymp h^{-2}\). Summing the strict two-point envelope gives \(u_r^2/h\le C(R/r)^{p'}\). [Fourth-root inequality and moving-width convention](dynamic-wick-square.md) · [Strong square-kernel approximation](../../critical-3d-ising-lorentzian/work/overlap-square-screen.md)

Consequently on **any** strict-record subsequence with a Gaussian magnetization limit \(\Phi\),
\[
   \mathcal W_{R,r_R}(f)\ \Rightarrow\ :\!\Phi^2\!:(f),\quad
   \operatorname{Var}\mathcal W_{R,r_R}(f)\to
     2\iint f(x)f(y)\operatorname{Cov}(\Phi(x),\Phi(y))^2\,dx\,dy>0,\quad
   r_R\asymp R D_R^\gamma,\quad 0<\gamma<1/(2p').                    \tag{6}
\]
Here the covariance in the integral denotes its locally square-integrable kernel. At these widths \(D_r\le2\) suffices in (5). At fixed \(\epsilon\) the original coarse square converges jointly with the smooth magnetic probes and in second moment. Then send \(\epsilon\downarrow0\) in (5). If \(D_n\to0\) on all large scales, the endpoint \(\gamma=1/(2p')\) is included because \(r_R\to\infty\). More generally (5) states the criterion using the measured \(D_{r_R}\) and the actual ratio \(u_{r_R}^2/h\).

## Time and frequency of the measured square in the native Langevin dynamics

Keep the finite-graph site/edge diffusion at fixed auxiliary parameter \(s>1\) and \(\beta_c\). Denote its positive generator by \(A\), its semigroup by \(P_t^\mathrm{dyn}\), and the actual site-row observations by \(C_i=z_i/s\). At stationarity \(C=\sigma+s^{-1}\xi\) with independent standard site Gaussians \(\xi_i\) under the joint equilibrium. For the smooth nonnegative \(f,k_r\) in (4)–(6) define the positive symmetric array
\[
 B_{ij}=\lambda_R^2R^{-3}\sum_x f(x/R) k_r(i-x)k_r(j-x),\qquad
 H_{R,r}(z)=C^\mathsf T B C-\rho(C^\mathsf T BC).
\]
All static normalizations are the original infinite-state ones. If \(\mathcal W^\Lambda\) denotes the spin square centered in the same finite box, exact conditional Gaussian calculation gives
\[
 \begin{split}
 \mathbb E|H_{R,r}-\mathcal W^\Lambda|^2
      &=4s^{-2}\operatorname{tr}(B G_\Lambda B)+2s^{-4}\operatorname{tr}(B^2),\\
 \langle H_{R,r},AH_{R,r}\rangle_\rho
      &=4s^{-2}\operatorname{tr}(B G_\Lambda B)+4s^{-4}\operatorname{tr}(B^2)
         \le C_{s,f}\frac{u_r^2+r^{-3}}{J},\qquad u_r^2=\chi_r/r^3.  \tag{7}
 \end{split}
\]
The second line follows by differentiating in the site rows. Each \(B_{ij}\) is at most \(C\lambda_R^2 R^{-3}r^{-3}\) and vanishes for \(|i-j|>C r\). Summing the spin covariance in one such neighborhood gives \(O(\chi_r)\), which proves the bound. Here \(J\to\infty\) on the strict records. Thus the signal can be observed directly on a stationary diffusion trajectory at a single time, including along the narrowing sequence in (6).

In fact for every \(r_R=o(R)\) and \(T_R=o(R^2)\),
\[
 \lim_{R\ {\rm strict}}\limsup_{\Lambda\uparrow\mathbb Z^3}
 \sup_{0\le t\le T_R}\mathbb E_\rho
            |H_{R,r_R}(z_t)-H_{R,r_R}(z_0)|^2=0.                     \tag{8}
\]
Only the strict-record covariance envelope is required in this estimate. Its clock is that of the site/edge Langevin equation. Spatial heat smoothing of the coefficients, if used, is a different operation.

To see (8), split the support of \(f\) into \(O_f(\delta^{-3})\) disjoint cubes of side \(\delta R\), keeping the exact weights in each subobservable \(H_B\). At fixed \(\delta>0\) and sufficiently large \(R\), \(r_R\ll\delta R\). Gaussian or Lebowitz pairing and Jensen bound the variance of each \(H_B\) by the covariance-square sum on an enlarged \(\delta R\) cube:
\[
 \|H_B\|_2^2\le C_{s,f}\delta^3\big[(\delta+R^{-1})^{3-2p'}+J^{-1}\big]. \tag{9}
\]
Indeed the site covariance is \(G_\Lambda+s^{-2}I\), and the added independent Gaussian leaves the nonpositive spin fourth-cumulant entries unchanged. For each pair of centers in the cube the two crossed terms are bounded by twice the mollifier average of the squared site covariance. The centers give at most \(C(\delta R)^3\) choices for one position at a fixed displacement. The strict record pays the squared kernel out to \(C\delta R\); the added diagonal costs \(C_s\). Cauchy–Schwarz and stationarity therefore make the total contribution of all touching and immediately neighboring cube pairs to the difference of the two-time and equal-time covariances at most \(C\delta^{3-2p'}+o_\delta(1)\). Each cube has only a bounded number of such neighbors.

For the other cube pairs their gradient supports in the local lift have separation \(b\ge c\delta R\). For centered \(F=H_B,G=H_{B'}\), an extension of the two-linear-probe estimate gives
\[
 |\langle F,(I-P_t^\mathrm{dyn})G\rangle_\rho|
 \le C\big(\|\nabla F\|_2\|\nabla G\|_2+\|F\|_2\|G\|_2\big)
       [e^{-c b}+e^{-c b^2/(1+t)}].                                  \tag{10}
\]
For the early times integrate \(\langle\nabla F,e^{-u A_1}\nabla G\rangle\), where the one-form generator is \(A_1=A\otimes I+I-\sum_i v_i\ell_i\ell_i^\mathsf T\). In the Duhamel series the scalar semigroup is a contraction on each row; the summed insertion has operator norm at most a constant \(b_s\). An insertion connects only site/edge rows sharing a site. Hence all terms of degree less than \(c_0 b\) are exactly zero between the two gradient supports, regardless of the signs or state dependence of those gradients. Up to time \(\eta b\), with \(\eta>0\) small, the remaining integrated Poisson tail is at most \(C e^{-c_1b}\|\nabla F\|_2\|\nabla G\|_2\); shrinking \(\eta\) allows any needed fixed \(c_1\). For arbitrary \(t\), apply the Chebyshev expansion of the \(n\)th power of the self-adjoint contraction \(P_{t/n}^\mathrm{dyn}\), \(n=\max(1,\lceil t\rceil)\). Degrees up to \(\lfloor c_2 b\rfloor\) have coefficient cost at most \(7^{c_2b}\) against the early-time estimate, and the remaining total random-walk weight is at most \(2e^{-c b^2/(1+t)}\). Each remaining polynomial is bounded by one on the spectrum. This proves (10) with constants independent of the finite volume. Polynomial tests follow by approximation in the gradient form. [Native gradient intertwining](lattice-langevin.md) · [Chebyshev extension in the same Langevin clock, equation (3)](crossed-noise.md)

For fixed \(\delta\), (7) and (9) give uniformly bounded norms in (10). The \(O_f(\delta^{-6})\) far pairs then cost \(o_\delta(1)\) uniformly for \(t\le T_R\). Let \(\delta\downarrow0\) and use stationarity to conclude (8). More quantitatively, for \(0<b\le1\) and \(K\ge1\),
\[
 \begin{split}
 \limsup_{R\ {\rm strict}}\limsup_\Lambda
       \sup_{0\le t\le bR^2}\mathbb E_\rho|H_{R,r_R}(z_t)-H_{R,r_R}(z_0)|^2
                  &\le C_f b^{(3-2p')/2},\\
 \limsup_{R\ {\rm strict}}\limsup_\Lambda
       \|\mathbf 1_{(K/R^2,\infty)}(A) H_{R,r_R}\|_2^2
                  &\le C_f K^{-(3-2p')/2}.                            \tag{11}
 \end{split}
\]
Take \(\delta=\sqrt b\). At fixed \(\delta\), by (7) all gradients have vanishing norm as \(R\to\infty\), and by (9) each product of two block norms has upper limit at most \(C\delta^{3+d}\). Each block has \(O(j^2)\) partners \(j\) blocks away. For \(j\ge3\), their second exponential in (10) is at most \(C e^{-c j^2}\) in that limit. The first exponential vanishes. Multiplication by \(O(\delta^{-3})\) blocks and summation in \(j\) give \(C\delta^d\), including the finitely many adjacent layers paid by (9). For \(b\) bounded away from zero the full static variance bound suffices. At \(t=R^2/K\), the squared high-frequency mass is at most \((1-e^{-1})^{-1}\langle H_{R,r_R},(I-P_t^\mathrm{dyn})H_{R,r_R}\rangle\), giving the second line.

Combining (6)–(11), at any fixed finite collection of times in \(0\le t\le T_R=o(R^2)\) the joint limit of the directly measured wide squares is the *same* nonzero Gaussian Wick-square observable at all the times. For each fixed \(a>0\) the stationary autocovariance at \(t=aR^2\) also has a positive lower limit: choose \(K<\infty\) in (11) so that the mass retained below \(K/R^2\) is at least half the positive limiting variance, and use the factor \(e^{-aK}\) there. The rescaled positive spectral measures have convergent subsequences with this full limiting mass and tail \(O(K^{-d/2})\), so the limiting autocorrelations are their Laplace transforms. The estimates permit an atom at zero.

The stationary paths \(a\mapsto H_{R,r_R}(z_{aR^2})\) are tight in \(L^2([0,T],da)\) for every fixed \(T\), in the iterated box and scale limit. Indeed their piecewise time averages on a mesh of size \(b\) have bounded second moments in a fixed finite-dimensional space. The expected squared \(L^2\) distance from that average has upper limit \(C T b^{d/2}\) by (11) and stationarity; the usual finite-dimensional approximation criterion gives tightness. Any two restored widths or smooth mollifiers satisfying (5) produce a difference tending to zero in stationary \(L^2\): first compare both to the same fixed coarse mollifier at \(\epsilon R\), then let \(\epsilon\downarrow0\). The covariance-square bound applies to two different mollifiers, by the same displacement estimate. Stationarity transfers that equivalence to \(L^2([0,T]\times\mathbb P)\) on the **same** physical trajectory. The narrow squares in (4) have vanishing norm, hence also vanishing correlation with any bounded-\(L^2\) readout at every lag. This places the separation of widths in an actual slow spectral sector of the nonlinear dynamics. A positive lower bound for the norm of a bounded-width square in that sector would force a positive Binder subsequence.

## Actual equilibrium trajectory after homogeneous cooling

There is also a finite-volume version whose equilibrium and Langevin dynamics **both** use the lower physical coupling. Let \(\Gamma_R\) be a free cube of side \(R\), \(N=|\Gamma_R|\), \(M=(N\chi_R)^{-1/2}\sum_{i\in\Gamma_R}\sigma_i\), \(b_\beta=\operatorname{Var}_{\Gamma_R,\beta}M\), and \(a_R=D_R L(D_R)^2\). For all sufficiently large strict records the following equilibrium window holds:
\[
 b_\beta\ge c>0
 \quad\text{for}\quad
 0\le \beta_c-\beta\le c_1/(\chi_R a_R^{5/9}).                      \tag{12}
\]
This lower bound will be used to measure a squared field on the cooled stationary process. Here is the estimate including the free boundary. In the range \(\beta_c/2\le\beta\le\beta_c\) and \(b_\beta\ge c_0>0\), let \(F_i=\mu_{\Gamma_R,\beta}(M\sigma_i)\), and put \(s_i=1+\operatorname{dist}(i,\partial\Gamma_R)\). Then
\[
       c(s_i/R)^2\sqrt h\le F_i\le C\sqrt h .
\]
Indeed \(b_\beta\ge c_0\) and the full-space upper bound imply \(\chi_{\beta,R}\gtrsim\chi_R\). In a free cube of radius \(s\asymp s_i\) centered at \(i\), sum over the central cube of radius \(\epsilon s\), with \(\epsilon>0\) small and fixed. Removing its six exterior faces costs at most \(C(\epsilon s+1)^3 q_\beta(c s)\) from the infinite-state sum, by the free-box reflected-correlation bound. The MMS comparison gives \(q_\beta(c s)\lesssim\chi_{\beta,s}/s^3\), whereas the sliding infrared bound gives \(\chi_{\beta,\epsilon s}\gtrsim\epsilon^2\chi_{\beta,s}\). Choosing \(\epsilon\) small retains \(c\chi_{\beta,s}\) for large \(s\); bounded \(s\) use the site itself. Domain monotonicity and sliding once more give the claim. The same proof on the whole interior at criticality gives \(b_{\beta_c}\ge c_*>0\). These estimates apply to a uniform top-hat source despite its boundary discontinuity. [Finite free-box reflected comparison](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md) · [Sliding-scale infrared bound at every subcritical temperature, equation (5.24)](https://arxiv.org/html/1912.07973v4#S5.SS3)

Divide the sites into dyadic classes \(S_w=\{w/2<F_i/(C\sqrt h)\le w\}\) for \(w=1,1/2,\ldots\); write \(\eta_w=|S_w|/N\). The depth bound gives \(\eta_w\le C(\sqrt w+1/R)\). Adjacent source potentials are comparable by GKS and the positive single-bond lower bound on its two-point function. Apply the proof of (2)–(3) with the same box source \(M\) in both colors and restrict the tree leaves to \(S_w\). On these sites the blue visit probabilities are comparable to \(w^2h\), with double visits bounded by \(Cw^2h G_c(u-v)\). Hence \(B(1)\le C D/w^2\); the raw deficit of \(M\) at \(\Gamma_R,\beta\) is at most \(CD\) by positive-envelope comparison. In the survival bound the orbital weight at the root is now comparable to \(w^2h\), the number of possible roots to \(\eta_w N\), and \(b_\beta\asymp1\). The occupation potential ratios remain bounded because the counted sites belong to \(S_w\) and the roots are there or one step away. The critical tree and \(G_c\) still bound their cost by \(CJ\). Therefore (3) gives \(B(1)\gtrsim \eta_w w^2\tau_w/L(\tau_w)^2\), where \(\tau_w\) is the thermal response of bonds incident to this class divided by \(|S_w|w^2h\). Empty classes contribute zero. GKS and the crossed Wick bound give \(0\le\tau_w\le C\). Combining the estimates, and using \(L(\tau_w)\le L(D)\) when \(\tau_w>D\), gives the normalized contribution of this class to the derivative at most \(C\min\{\eta_w w^2,a_R/w^2\}\). Splitting the dyadic sum at \(w=a_R^{2/9}\) yields
\[
 0\le \partial_\beta b_\beta\le C\chi_R a_R^{5/9},\qquad b_\beta\ge c_*/2 .
\]
For the smaller classes the sum of \(R^{-1}w^2\) is at most \(C R^{-1}a_R^{4/9}\le C a_R^{5/9}\) by \(D_R\gtrsim R^{-3}\). Integrating up to the first possible crossing of \(c_*/2\) proves (12). The temperature interval lies inside \([\beta_c/2,\beta_c]\) for large \(R\), by the strict-record floor and susceptibility growth.

At such a \(\beta\) take the stationary Langevin system with the same site lift \(s\), the *cooled* edge rows \(\sqrt\beta\), and the actual free box \(\Gamma_R\). Let \(C_i=z_i/s\), \(X=(N\chi_R)^{-1/2}\sum_i C_i\). Fold a nonnegative compact, coordinate-reflection-invariant mollifier at the exterior half-integer faces of the cube, obtaining a symmetric doubly stochastic matrix \(K_r(x,i)\) of range \(O(r)\) with entries at most \(Cr^{-3}\) for \(1\le r\le R\). Put \(Z_x=\sqrt{N/\chi_R}\sum_i K_r(x,i) C_i\) and
\[
 H_r^\beta=N^{-1}\sum_{x\in\Gamma_R}[Z_x^2-\rho_\beta Z_x^2].
\]
When \(D_R\to0\) and \(r\asymp R D_R^\gamma,\ 0<\gamma<1/(2p')\), one has, uniformly throughout (12),
\[
 \operatorname{Cov}_{\rho_\beta}(H_r^\beta,X^2)
   \ge 2(b_\beta+s^{-2}/\chi_R)^2-C(R/r)^{p'}\sqrt{D_R}>c,\qquad
 \inf_{\beta}\operatorname{Cov}_{\rho_\beta}
        (H_r^\beta(z_0),H_r^\beta(z_{aR^2}))\ge c_a>0                \tag{13}
\]
for every fixed \(a>0\) and all sufficiently large records. Indeed \(N^{-1}\sum_x Z_x=X\). Jensen gives the first displayed Wick term, while each mixed fourth loss is at most \(C(R/r)^{p'}\sqrt{D_R}\) by comparison with critical positive envelopes as in (5), using \(D_r\le2\). The independent Gaussian site noise contributes only to the covariance legs. The variance of \(X^2\) stays bounded, so (13)'s first estimate gives a strictly positive lower variance of \(H_r^\beta\). The proof of (9)–(11) applies uniformly on these cubes, also to boundary blocks: the folded kernels have bounded range and entries, each offset preimage has bounded multiplicity and their column sums are one. The uniform upper covariance used there is \(G_{\Gamma_R,\beta}\le G_c\), and the local one-form propagation speed in (10) is bounded above by its value at \(\beta_c\). The positive spectral mass below \(K/R^2\) gives the second assertion. This is a two-time measurement in the cooled equilibrium; it requires no identification of the cooled scaling field and makes no claim about relaxation after a temperature quench.

## The cost inherent in the spatial semigroup

The linear heat spectral comparison behind the fused response compares \(1-e^{-tH}\) at different times and allows a transition at an arbitrary mesoscopic time. This persists with entrywise nonnegative unit Gram vectors on exactly the reflecting \(R\)-cube. To see it, choose \(1\ll m\ll R\), take a fixed nonzero nonnegative smooth compact \(\psi\), and set \(v_i(z)=\psi((z-i)/m)/\|\psi(\cdot/m)\|_{\ell^2(\mathbb Z^3)}\), \(i\) in the cube, \(z\in\mathbb Z^3\). They have nonnegative overlaps supported on \(|i-j|\le C m\), and squared nearest-neighbor distances at most \(C/m^2\) by translation. For the same reflecting kernel \(P_t\) and uniform \(\pi\), put \(H_m(t)=\langle v,P_t v\rangle_\pi\). Its spectral measure is positive and \(H_m(0)=1\). The two explicit bounds
\[
  1-H_m(t)\le Ct/m^2,\qquad H_m(t)\le C m^3 t^{-3/2}
                   \quad(1\le t\le R^2)
\]
follow from the Dirichlet energy and the heat-kernel supremum, respectively. Hence the response \(2(1-H_m(t))\) tends to zero at every bounded time and is at least one at \(t=K m^2\) for fixed sufficiently large \(K\). It has the same positive-Gram heat form as the physical response with a constant leg ratio. This example concerns spatial heat calculus only; it supplies neither a spin law nor Ising temperature derivatives. Its scale is invisible to log-convexity or reverse heat bounds based only on that calculus.
