# Four-point response of the conserved nearest-neighbor spin current

Author derivation, 2026-11-30. Run one copy of the zero-field critical free-state Ising model by exchanging spins across nearest-neighbor bonds. A signed reading at an actual exchange in one prescribed probe, multiplied by two distant magnetic readings and a later fourth reading, has integrated mean \(D_{abcd}/3\). Here \(D_{abcd}\) is the original single-layer fourth cumulant deficit for four separated fixed probes. A positive fraction of this integral requires true time lags at least \(cR^2\chi_R D_R\). On an unbounded sequence the entire signal survives to relative \(o(1)\) after removing the lags below \(R^{7-\sqrt{13}-\epsilon}\), for any fixed \(\epsilon>0\). The estimates below treat the conserved magnetization sectors and give a finite cutoff uniform in the outer free box. [Original target and normalization](../input/problem.md)

## Exchange dynamics and the conserved noise

Write \(\sigma^e\) for the configuration obtained by interchanging the spins across an undirected bond \(e=xy\), \(\Delta_e F=F(\sigma^e)-F(\sigma)\), and \(\mathscr H\) for the dimensionless nearest-neighbor Hamiltonian including \(\beta_c\). Use rate
\[
 k_e(\sigma)=\frac{1}{1+\exp\{\mathscr H(\sigma^e)-\mathscr H(\sigma)\}},
 \qquad -H F=\sum_e k_e\Delta_e F,\qquad P_t=e^{-tH}.
\]
On an opposite-spin pair this is heat-bath resampling of its order at fixed pair total and fixed exterior. An equal-spin pair has zero increment. The rates have a fixed positive lower bound, detailed balance holds, and the Dirichlet form is
\[
 \mathcal E(F,G)=\frac12\sum_e\mu[k_e\Delta_e F\,\Delta_e G].
                                                                    \tag{1}
\]
These formulas hold in finite free boxes and in the stationary infinite critical free state, using bounded-rate local proposal clocks. The empirical current at \(x\to y\) has jump \(\sigma_x-\sigma_y\) whenever that bond exchanges. Its conditional mean rate is \(j_{xy}=k_{xy}(\sigma_x-\sigma_y)\), and \(-H\sigma_x=-\sum_{y\sim x}j_{xy}\).

Set \(V_R=\mu M_R(\varphi)^2\), \(X_f=M_R(f)/\sqrt{V_R}\), \(f_R(x)=f(x/R)\), and \(T_R^{\rm B}=V_R/R\asymp_\varphi R^2\chi_R\). For a fixed smooth compact test,
\[
 \Delta_{xy}X_f=\frac{(f_R(y)-f_R(x))(\sigma_x-\sigma_y)}{\sqrt{V_R}},
 \qquad
 \mathcal E(X_f,X_g)
      =\frac{\zeta}{2V_R}\sum_{e}\nabla_e f_R\,\nabla_e g_R,
 \quad \zeta=\mu[k_{0,e_1}(\sigma_0-\sigma_{e_1})^2]>0.              \tag{2}
\]
The last equality uses translation and cubic symmetry of the infinite state. A uniform upper bound by \(C_f/T_R^{\rm B}\) for the self-energy also holds in free boxes. In the stationary trajectory at times \(T_R^{\rm B}s\), the compensated jump martingales for finitely many \(X_f\) converge to Brownian motions with covariance \(\zeta(s\wedge t)\int\nabla f\cdot\nabla g\). Indeed their predictable bracket replaces \(\zeta\) in (2) by the actual local rate factor, integrates in time, and has twice the Dirichlet prefactor. In rescaled time the spatial weights are \(R^{-1}\nabla_e f_R\nabla_e g_R\). The spatial ergodic theorem for the bounded rate factor and smoothness of the weights give \(L^1\) convergence at one time. Stationarity bounds the supremum of the integrated bracket error by the time horizon times that one-time \(L^1\) error. Jumps are at most \(C_f/(R\sqrt{V_R})\), giving the martingale limit. This identifies the divergence-form noise on the susceptibility times \(R^2\) clock. The field's drift and its equal-time fourth cumulant still have to be measured. [Martingale functional central limit theorem](https://doi.org/10.1007/BF00587353) · [Single-spin martingale for comparison](cubic-equation.md)

## Removing the equilibrium sector

In a connected finite free box the kernel of \(H\) consists of functions of the total number \(N\) of plus spins. Each fixed-\(N\) configuration can reach all others by neighboring transpositions. Thus integrating a response in finite volume yields the endpoint covariance minus the pairing with \(\Pi_N=\mathbb E[\cdot\mid N]\). Independent sampling of a grand-canonical initial configuration preserves this term.

In the infinite state the exchange kernel is constant. For completeness, if \(F\) has zero Dirichlet form, it is unchanged almost surely by every finite permutation, since nearest-neighbor swaps generate these permutations and finite swaps preserve null sets by finite energy. Condition on the odd sublattice. The even spins are independent Bernoulli variables with parameters in \([c,1-c]\) for a fixed \(c>0\). Realize each as a fair coin with an independent probability \(2c\), and otherwise with a residual Bernoulli law. Given the mask, the odd spins and all residual variables, there are infinitely many independent fair coins. The conditional \(F\) is invariant under finite permutations of these coins, hence constant in them by the i.i.d. permutation zero-one law. The preceding a.s. statements hold simultaneously for the countable family of finite permutations. Conditioning a particular coordinate to be a fair coin shows \(F\) is invariant under flipping it. Given the odd spins, the law under that conditioning has the original law of the other even sites and an equivalent one-site distribution at the marked site. Repeat for all even sites and then reverse parity. Thus \(F\) is unchanged by every finite spin modification. Finite energy gives tail measurability, and extremality of the unique critical state makes \(F\) constant. In particular \(P_t X_f\to0\) in \(L^2(\mu)\) as \(t\to\infty\). A quantitative finite alternative for the needed cylinders is given below. [Critical-state uniqueness](https://arxiv.org/abs/1311.1937)

## A signed mark on just one physical exchange

Take fixed nonnegative smooth probes \(a,b,c,d\) with mutually separated supports, and use \(A=X_a,\ B=X_b,\ C=X_c,\ D=X_d\) for their magnetic readings. Set
\[
 W=BCD-\mu(BC)D-\mu(BD)C-\mu(CD)B,\qquad
 D_{abcd}=-\kappa_\mu(A,B,C,D)=-\mu(AW).
\]
Use the separated records and the threefold spatial rotation construction from the Langevin transport argument. The four probes can be chosen such that the rotation fixes \(a\), cycles \(b,c,d\), and \(c_0 D_R\le D_{abcd}\le C_0D_R\) on these records. To recall the construction, take three disjoint rotated copies of an original separated quartet with positive relative deficit, sum the three copies of its first probe, and group the other three cyclically. Cubic symmetry preserves each original deficit, and every mixed-copy deficit term has the same sign. Fixed-shape comparison gives the upper bound. [Separated probe construction](separated-deficit.md) · [Threefold grouping before (15)](optimal-transport.md)

On a single stationary exchange trajectory write \(J_b(ds)\) for the signed point measure with jump weight \(\Delta_e B\) at each actual exchange with \(\nabla_e b_R\ne0\). It is the increment of the magnetic charge in probe \(b\). Define the mean record per unit initial time at lag \(t\ge0\) by
\[
 \ell_b(t)=-
 \mathbb E\int_{(0,1]}
        A(\sigma_{s+t})[CD-\mu(CD)](\sigma_{s-})\,J_b(ds).
\]
The later reading may be replaced by \(A(\sigma_{s+t})-A(\sigma_{s-})\) because its subtracted expectation against the jump is zero by detailed balance and separated supports. There is an exact identity
\[
\begin{split}
 \ell_b(t)&=-\frac12\sum_{e:\nabla_e b_R\ne0}
        \mu[k_e\,\Delta_e P_t A\,\Delta_e B\,(CD-\mu(CD))],\\
 3\ell_b(t)&=-\mathcal E(P_t A,W)
                 =\frac{d}{dt}\langle P_t A,W\rangle,\qquad
              \int_0^\infty\ell_b(t)\,dt=\frac{D_{abcd}}3.           \tag{3}
\end{split}
\]
Conditional on a jump from \(\sigma\) at \(e\), the expected future reading is \(P_tA(\sigma^e)\). The other factor \(CD-\mu(CD)\) is invariant under this exchange and \(\Delta_e B\) changes sign. Reversing the jump under \(\mu k_e\) gives the factor one half and the difference in (3). For large \(R\), one edge can affect at most one of \(B,C,D\). Hence the row sum of \(b,c,d\) equals \(-\mathcal E(P_t A,W)\). At each time the three rows have equal mean by rotation, giving the single-channel equality. The sector argument gives the infinite endpoint. The signed mean is absolutely integrable in age since
\[
 \int_0^\infty|\mathcal E(P_tA,W)|\,dt
 \le\int_0^\infty\|H^{1/2}P_{t/2}A\|_2\|H^{1/2}P_{t/2}W\|_2\,dt
 \le\|A\|_2\|W\|_2.
\]
The equality concerns the signed expectation of actual current. There is no assertion of a positive exchange velocity for each configuration or age.

## The physical time needed for the four-point signal

For all sufficiently large \(R\) on the selected records,
\[
 \frac12\sum_{e:\nabla_e b_R\ne0}
        \mu[k_e|\Delta_e P_t A\,\Delta_e B|\ |CD-\mu(CD)|]
                    \le C/T_R^{\rm B},\qquad t\ge0.                  \tag{4}
\]
Use Cauchy–Schwarz on the weighted edges. Its first factor is bounded by \(\sqrt{\mathcal E(P_t A,P_t A)}\le\sqrt{\mathcal E(A,A)}\). For the second squared factor, sum \(|\nabla_e b_R|^2/V_R\) and use bounded exchange rates, bounded spin differences and the uniform fourth moments of the two other magnetic readings. Both factors are \(O((T_R^{\rm B})^{-1/2})\). The same bound implies \(\mathcal E(W,W)\le C/T_R^{\rm B}\) using the three disjoint edge sets. Thus for any \(t_0\) the early response costs at most \(Ct_0/T_R^{\rm B}\), even with the conditional difference in the first line of (3) replaced by its absolute value inside the edge integral. In particular
\[
 \int_{\epsilon_0 T_R^{\rm B}D_R}^\infty \ell_b(t)\,dt\ge c D_R     \tag{5}
\]
for sufficiently small fixed \(\epsilon_0>0\). The low-frequency counterpart is
\[
 -\langle {\bf1}_{(0,K/(T_R^{\rm B}D_R))}(H) A,W\rangle\ge cD_R
\]
for sufficiently large fixed \(K\). Indeed the complement above the cutoff has pairing at most \(K^{-1}T_R^{\rm B}D_R\sqrt{\mathcal E(A,A)\mathcal E(W,W)}\); the zero eigenspace has already been removed.

Here is the power of the true exchange time on a common separated sequence. Denote \(p=\liminf[-\log G(ne_1)]/\log n\in[1,3/2]\) and \(\alpha(p)=\min\{p-1,p(3-2p)/(3-p)\}\). The existing initial record \(N\) has \(\chi_N\ge c_\delta N^{3-p-\delta}\), \(D_N\ge c_\delta N^{-\alpha(p)-\delta}\) and \(\chi_r/\chi_N\le C(r/N)^{3-p'}\) for \(r\le N\), with \(p'\le3/2\) as there. In the separated scale selection take \(\gamma=1\), and maximize \(H_r/r\) for \(r\le N\), where \(H_r\asymp\chi_r\sqrt{D_r}\). This gives unbounded \(R\), separation of the four fixed probes, and both
\[
 H_R\ge (R/N)H_N,\qquad \sqrt{D_R}\ge c\sqrt{D_N}(N/R)^{3-p'-1}.
\]
Multiplying yields \(\chi_RD_R\ge c\chi_ND_N(N/R)^{3-p'-2}\ge c_\delta R^{3-p-\alpha(p)-2\delta}\). In the last step the remaining power of \(N/R\) is \(4-p-p'-\alpha(p)-2\delta>0\) for small \(\delta\). The minimum of \(3-p-\alpha(p)\) over the allowed range is \(5-\sqrt{13}\). Therefore for every fixed \(\epsilon>0\) there is an unbounded sequence, with its fixed probes, on which
\[
  \int_{R^{7-\sqrt{13}-\epsilon}}^\infty\ell_b(t)\,dt
               =D_{abcd}/3+o(D_R).
                                                                    \tag{6}
\]
Take \(\delta\) strictly smaller than \(\epsilon/2\) in (4); a further subsequence fixes the relative-deficit probes. Keeping the branch gives exponent \(5-p-\alpha(p)-\epsilon\) in (6). The additional \(R^2\) in the time scale follows from the actual exchange increments in (2). [Record and previous-scale bounds (1)](interior-response.md) · [Selection and contact-free fourth-deficit measure](separated-deficit.md)

## A finite cutoff with the original canonical kernel

There is a deterministic upper age \(U_R\) for (6) obtainable from critical equilibrium data. It works uniformly through all sufficiently large finite free cubes, provided the cubes preserve the threefold rotation when one reads a single row. Put \(M=\|a_R/\sqrt{V_R}\|_1\); then \(|A|\le M\). Take a cube \(S\) that contains the support of \(a_R\) with buffer \(L\), where \(M m^+(L)\le R^{-6}\). Here \(m^+(L)\downarrow0\) is the critical center magnetization in a radius-\(L\) plus box. Let \(\Lambda_0\) be a larger connected cube containing \(k\) even reservoir sites outside \(S\) and its nearest neighbors. The kernel projection for running only exchanges inside \(\Lambda_0\) is \(\Pi_{\Lambda_0}^{\rm can}=\mathbb E[\cdot\mid \sigma_{\Lambda_0^c},N_{\Lambda_0}]\). Uniformly in the containing free box or infinite state,
\[
 \|\Pi_{\Lambda_0}^{\rm can} A\|_2
             \le M\left[m^+(L)+ C\, |S|/\sqrt{k+1}\right].          \tag{7}
\]
Condition first on all spins except in \(S\) and at the \(k\) reservoir sites. Under this extra conditioning \(\mathcal F\), the configuration \(Z\) in \(S\) is independent of the reservoir, whose count \(B_k\) is a sum of independent Bernoulli variables with parameters in \([c,1-c]\). The monitored count, up to a known integer, is \(N_S+B_k\). Monotone comparison with extremal boundary conditions gives \(|\mathbb E[A\mid\mathcal F]|\le M m^+(L)\). [Buffered boundary comparison](physical-refresh.md)

For the count comparison use \(h(P,Q)=\|\sqrt P-\sqrt Q\|_2\). A fair binomial count \(B_n^0\) satisfies \(h^2(B_n^0,B_n^0+1)\le2/(n+1)\). Indeed if its mass is \(p_j\), sum the upper bound \((p_j-p_{j-1})^2/(p_j+p_{j-1})\). The ratio of the difference to the sum is \((n+1-2j)/(n+1)\), and \(p_j+p_{j-1}\) is twice the \(\mathrm{Bin}(n+1,1/2)\) mass. By the triangle inequality the squared bound for \(l\) shifts is \(2l^2/(n+1)\). Use the independent fair-coin masks above and condition on them and the residual bits. Convexity of squared Hellinger distance under mixing and the binomial mean \(\mathbb E[(1+\mathrm{Bin}(k,2c))^{-1}]\le C/(1+k)\) give \(h^2(B_k,B_k+l)\le C l^2/(1+k)\).

Given \(\mathcal F\), compare the joint law of \(Z,N_S+B_k\) with the product of its two marginals by using a fresh independent \(N'_S\) in the second marginal. The squared Hellinger distance is at most \(C\,\mathbb E[(N_S-N'_S)^2\mid\mathcal F]/(k+1)\). With a common count marginal this squared distance is the mean squared Hellinger distance of the conditional \(Z\) law from its marginal. Since total variation is at most Hellinger distance in this convention, the additional conditional mean of \(A\) differs in \(L^2\) by at most \(CM|S|/\sqrt{k+1}\). Removing the extra fixed spins by conditional Jensen proves (7).

Choose \(k\) so the second term in (7) is at most \(R^{-6}\). At fixed exterior and count in \(\Lambda_0\) the gap of the internal exchange chain is at least \(\Gamma_R=c e^{-C|\Lambda_0|}\). A crude proof suffices. Each sector state has Gibbs probability at least \(e^{-C|\Lambda_0|}\), and all allowed edge rates are uniformly positive. A spanning-tree leaf algorithm moves a spin of the required sign to each leaf along the remaining tree, fixing that leaf thereafter. A path has length at most \(|\Lambda_0|^2\). Comparing all pairs by these paths gives the claimed lower bound after absorbing polynomial factors. Singleton sectors have only the constant mode. Freezing every exchange outside the internal edge set decreases the Dirichlet form, so the resolvent order gives
\[
 \|P_U A\|_2^2
 \le\langle A,(1+2UH)^{-1}A\rangle
 \le\|\Pi_{\Lambda_0}^{\rm can} A\|_2^2+(1+2U\Gamma_R)^{-1}\|A\|_2^2.
\]
The normalized variance is uniformly bounded. For example one can take \(U_R\ge R^{12}/\Gamma_R+R^5\). The signed integral omitted after this time in (6) is \(O(R^{-6})\) in the infinite-volume law by its endpoint pairing. In large finite free cubes, the integral over the finite window has the same error against the finite static deficit, using the same bound on \(P_{U_R}A\), without any claim that \(\Pi_N A\) vanishes there. At fixed \(R\) the finite-window process passes to the infinite law by the local proposal construction. This proves that the late exchange reading is a genuine finite experiment with a cutoff uniform in the exterior volume. The upper age obtained from the reservoir and the finite-sector gap can be very large.

## A failure of the local chemical-potential gradient

Even at microscopic scale the heat-bath exchange current \(j_i=j_{0,e_i}\) has a nonzero lattice circulation. Consider one horizontal plaquette with spins \(+,-,-,+\) in cyclic order at \(0,e_1,e_1+e_2,e_2\). Give all immediate exterior neighbors plus spins and then turn the one at \(-e_1\) negative. The opposite-spin horizontal edges initially have equal rates by reflection before the last change. That change reduces the exchange energy difference at the bottom edge by \(4\beta_c\) and leaves the top edge unchanged. The vertical currents vanish. Thus the oriented sum of the four currents on this final pattern has a fixed nonzero value. The pattern has positive probability by finite energy.

For any \(h\in L^2(\mu)\) the stationary spatial gradient \((h-\tau_{e_i}h)_i\) has zero circulation around every plaquette. Cauchy–Schwarz along the four edges and stationarity therefore give \(\inf_h\sum_i\|j_i-(h-\tau_{e_i}h)\|_2^2>0\). The part orthogonal to the closure of all such gradients has zero discrete divergence by adjunction. This microscopic circulation obstructs identifying the full instantaneous exchange current with the gradient of a scalar local cubic. The orthogonal part cancels out of the magnetic drift.

## Positive intensity of the instantaneous conserved force

There is a distinct local test whose signal does survive taking the divergence. The rate current \(j_{xy}\) has zero conditional expectation given all spins except \(x,y\). In fact one may also condition on their sum. Equal pairs give zero and the two opposite pairs cancel by detailed balance. The equal-time covariances between translated currents consequently have finite range. Their susceptibility matrix has the form
\[
     \sum_z\mu(j_i\,\tau_z j_k)=v_{\rm K}\,\delta_{ik},\qquad v_{\rm K}>0.       \tag{8}
\]
Cubic reflections and the lattice sum give the off-diagonal zeros and equality of the three diagonal entries, treating a reversed bond as the negative of a translated positively oriented one.

For strict positivity compare two deterministic local patterns. In an all-plus background, put minus spins at \(e_1,e_2\). Inversion about their midpoint preserves the pattern, so the total current over all positively oriented first-coordinate edges is zero. Now turn the spin at the origin negative. The four horizontal interfaces then have signed currents
\[
 2k(8\beta_c),\quad -2k(4\beta_c),\quad 2k(4\beta_c),\quad -2k(0),
 \qquad k(v)=(1+e^v)^{-1}.
\]
They lie respectively at the left and right ends of the two-minus row on the first axis and of the one-minus row through \(e_2\). Their sum is \(-\tanh(4\beta_c)\). Only a fixed neighborhood of the toggled spin affects the difference of the current sums.

In a large cube sum the first-coordinate current over edges whose lower endpoints are in the cube. Choose a positive-density sublattice of its interior with mutual distance at least ten. Conditional on the other spins the selected spins are independent with variances bounded below. Each term of the sum depends on at most one selected spin, so its conditional variance as a sum is the sum of the squared single-spin coefficients times these variances. At each selected site prescribe the translate of the preceding two-minus environment on a fixed neighborhood, omitting the site itself. This has fixed positive probability by finite energy, and the difference of the two possible sums is exactly \(-\tanh(4\beta_c)\). Thus the variance is at least a constant times the cube volume. Finite covariance range identifies the limit of its ratio to volume with \(v_{\rm K}\), proving (8).

The earlier Gaussian theorem for bounded finite-block conditional fluctuations applies to all three currents in (8). Discrete summation by parts in the continuity equation now gives, for a fixed smooth \(f\), up to an overall sign according to the bond orientation,
\[
 \sqrt{T_R^{\rm B}}\,H X_f
    =-R^{-1/2}\sum_{x,i}\nabla_i f_R(x)\,\tau_x j_i
       \ \Longrightarrow\ N\!\left(0,v_{\rm K}\int|\nabla f|^2\right).
                                                                    \tag{9}
\]
The forward difference replaces \(R^{-1}\partial_i f(x/R)\) with error \(O_f(R^{-2})\), whose total effect in (9) tends to zero in \(L^2\) by finite covariance range. The joint limit for several tests is the distributional divergence of vector spatial white noise with intensity \(v_{\rm K}\), independent of any subsequential equal-time magnetic cylinder. The block conditional centering above and the uniform magnetic exponential moment bounds give exactly the hypotheses of the cited result. Thus the instantaneous drift on the \(T_R^{\rm B}\) clock has root mean square of order \(\sqrt{T_R^{\rm B}}\). Its pairing at time zero with the separated cubic \(W\) is exactly zero by (1). The unequal-time signed jump measurement in (3)–(6) isolates the single-layer fourth amplitude in the same dynamics. Its scale-independent positive lower bound remains open. [Block contact Gaussian theorem (CN2)–(CN11), (CN22)](../../critical-3d-ising-conformal-limit-phase-2-session-9/work/contact-gaussian-sector.md)
