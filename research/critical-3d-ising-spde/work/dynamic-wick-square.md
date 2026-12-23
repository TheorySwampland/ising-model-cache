# From a native bond to a heat-smoothed magnetic square

Author derivation, 2026-11-30. On strict \(p_*<3/2\) records the actual critical bond-energy variance, normalized by \(R^3\sum_{|z|\le R}G(z)^2\), is at most \(C D_R^\alpha\) for an explicit \(\alpha>0\). Comparison with a macroscopic magnetic source controls the full \(L^2\) norm of the variance-normalized, centered magnetic square in the infinite free state. Under Gaussianization it disappears at every lattice width \(r=o(D_R^{-1/4})\), but tends to the nonzero continuum Wick square at \(r=R D_R^\gamma\) for \(0<\gamma<1/6\). In a finite free box an individual observable gives a stronger narrow-width result against a specified pair of far magnetic sources. The spatial heat semigroup used for this measurement changes the test function only.

The earlier thin-tube estimate compares arbitrary pairs in separated regions, with exponential cost in their internal diameter. The same-far-source OPE construction identifies a positive band decomposition and a gradient bound involving the absolute rate of bond-energy decay. The marked-edge dispersion identity already retains a scalar correction to the Gram distance. Here its two-source version, applied twice, controls the covariance of unweighted squares by the covariance of genuine bonds. The strict record envelope makes the energy bound quantitative in the physical normalization even when the classical amplitude vanishes. [Local even fusion](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/local-even-fusion.md) · [Quantitative fusion, equations (4) and (10)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/quantitative-fusion-response.md) · [OPE Gram and folded band, Sections 8–10](../../critical-3d-ising-non-gaussian-tangent/work/ope-even-flow.md) · [Marked-edge dispersion, equations (9)–(15)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-energy-curvature.md)

## The same response at every width

Use the tetrahedral bulk-source version of the established thermal experiment. At an eligible strict record, put \(h_R\asymp\chi_R/R^3\). Work in its actual free box \(\Gamma=Q_{MR}\). Give the two designated far sources \(M_A,M_B\) unit total coefficient mass, which leaves the dimensionless ratios used below unchanged. Write \(X=M_A M_B\), \(C=\langle X\rangle_\Gamma\asymp h_R\). Choose a lattice cube \(Q\) of side \(L\asymp R\) inside the middle region \(V\), at macroscopic distance from both sources and the outer boundary. For \(i\in Q\) put
\[
 a_i=\langle M_A\sigma_i\rangle_\Gamma,\qquad b_i=\langle M_B\sigma_i\rangle_\Gamma,\qquad
 F_i=\sqrt{a_i b_i},\qquad \ell_i=\tfrac12\log(a_i/b_i).
\]
All \(a_i,b_i,F_i\) are comparable to \(h_R\), and \(\operatorname{osc}_Q\ell\le C_0\). The lower bounds here are the interior **free-box** leg estimates. For neighboring or arbitrary sites in \(Q\) denote \(T_{ij}=\operatorname{Cov}_\Gamma(X,\sigma_i\sigma_j)\). The established intact-screen thermal response is \(\tau_R=\sum_{e\in F(V)}T_e/(|F(V)|C h_R)\). On the strict records,
\[
 D_R\ \ge\ c\,\frac{\tau_R}{[1+\log_+(1/\tau_R)]^2}.                 \tag{1}
\]
Here \(D_R\) is the original infinite-volume Binder deficit of the fixed positive bulk probe. The cited inequality first gives the separated four-source loss; its numerator is dominated by that of a fixed positive envelope, and all relevant variance scales are comparable. Use the four bulk sources to make this passage. [Free-box legs and actual thermal response](../../critical-3d-ising-lorentzian/work/intact-thermal-bound.md) · [Thermal current survival, equation (1)](../../critical-3d-ising-lorentzian/work/thermal-current-survival.md) · [Tetrahedral bulk normalization](../../critical-3d-ising-lorentzian/work/tetrahedron-occupation.md)

The matrix \(K_{ij}=-\kappa_{4,\Gamma}(M_A,M_B,\sigma_i,\sigma_j)\) is positive semidefinite by arbitrary-field two-point domination differentiated at zero, after positively averaging the two far marks. All entries are nonnegative, and the repeated-root identity is \(K_{ii}=2F_i^2\). Hence there are unit vectors \(v_i\) with \(K_{ij}=2F_i F_j\langle v_i,v_j\rangle\). The exact identity for the physical pair response is
\[
 \frac{T_{ij}}{F_iF_j}
    =\|v_i-v_j\|^2+2\big[\cosh(\ell_i-\ell_j)-1\big].                \tag{2}
\]
Indeed the two crossed Wick terms are \(a_i b_j+a_j b_i\). Keeping their arithmetic-to-geometric difference in (2) pays the variation of the far sources' relative strengths with precisely the same measured bond. [Fourth matrix and repeated marks](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md)

Give the cube \(Q\) the uniform probability \(\pi\) and the continuous-time reflecting nearest-neighbor semigroup \(P_t=e^{-tH}\), with one rate per present unoriented edge. Define the genuine near-square observable and its measured far response by
\[
 Z_t=|Q|^{-1}\sum_{x\in Q}
       \left[\sum_{i\in Q}P_{t/2}(x,i)\,\sigma_i/F_i\right]^2,\qquad
 T_R(t)=\operatorname{Cov}_\Gamma(X,Z_t).
\]
Uniform reversibility and the semigroup property show \(T_R(t)=|Q|^{-1}\sum_{ij}P_t(i,j)T_{ij}/(F_i F_j)\). At \(t=0\) the square is deterministic since \(\sigma_i^2=1\). Its right derivative uses only true nearest-neighbor spin bonds,
\[
 s_R^{\rm bond}:=T_R'(0)=\frac2{|Q|}\sum_{\{i,j\}\subset Q:\,i\sim j}\frac{T_{ij}}{F_iF_j}
                 \le C\tau_R .                                       \tag{3}
\]
Let \(E(t)=\langle v,(I-P_t)v\rangle_\pi+\langle\ell,(I-P_t)\ell\rangle_\pi\), with the usual Hilbert-valued inner product in the first summand. On \(|x|\le C_0\), \(2(\cosh x-1)\asymp x^2\). Thus (2) gives \(T_R(t)\asymp E(t)\), with constants uniform in \(R,t\). The spectral representation for \(E\) is a positive integral of \(1-e^{-t\lambda}\). The same comparison holds between the right derivatives at zero. In particular
\[
 cT_R(s)\le T_R(t)\le C(t/s)T_R(s)\quad(0<s\le t),\qquad
 T_R(t)\le C t\,s_R^{\rm bond}
          \le C't D_R[1+\log_+(1/D_R)]^2.                            \tag{4}
\]
For the final inversion of (1), if \(\tau_R>D_R\) then \(\log_+(1/\tau_R)\le\log_+(1/D_R)\), and otherwise the bound is immediate. The first inequality in (4) need only hold up to constants; the positive spectral integral itself is monotone.

## Restoring the crossed Wick value

Write \(u_r^2=\chi_r/r^3\), so \(u_R^2\asymp h_R\). The two crossed terms of the same response are
\[
 W_R(t)=\frac{2}{|Q|}\sum_{ij}P_t(i,j)\cosh(\ell_i-\ell_j),\qquad
       2\le W_R(t)\le C,\qquad W_R(t)-T_R(t)=2\langle v,P_t v\rangle_\pi .
\]
For \(1\le r=\sqrt t\le L\), using the nearest integer for \(D_r,u_r\), one has
\[
 0\le W_R(t)-T_R(t)
     \le C\min\!\left\{(R/r)^3D_R,\
           \frac{u_r^2}{u_R^2}\sqrt{D_rD_R}\right\}.                 \tag{5}
\]
For the first bound \(P_t(i,j)\le C/r^3\), all entries of the Gram matrix are nonnegative, and its average over two uniform points of \(Q\) is \(O(D_R)\). For the latter claim insert the unit-mass cube average divided by \(F_i\) in the last two legs of the mixed fourth kernel and dominate its numerator by a fixed positive macroscopic envelope. The factor \(1/F_i\asymp1/h_R\) cancels the two powers \(h_R\) in the unit-mass envelope's fourth deficit. Upper estimates of the finite-box fourth kernel by the infinite free kernel here and below use monotonicity of the absolute fourth Ursell function on enlarging a zero-field ferromagnet. [Domain monotonicity used in the thermal argument](../../critical-3d-ising-lorentzian/work/intact-thermal-bound.md)

For the second bound the reflecting kernel in this time range satisfies \(P_{t/2}(x,i)\le C r^{-3}e^{-c|i-x|/r}\). On the full lattice the supremum estimate \(Cr^{-3}\) follows from Fourier inversion; splitting the semigroup in half and using the exponential Markov bound on the displacement at parameter \(1/r\) supplies the spatial factor. Even folding at the exterior half-integer faces gives the cube estimate, since the exponentially decaying image sum at spacing \(2L\) is bounded by a constant times the nearest-image exponential. Partition space into cubes of side comparable to \(r\). On each cube the heat readout at \(x\) is bounded coefficientwise by a positive unit-mass scale-\(r\) envelope times \(C e^{-c\,{\rm dist}(x,{\rm cube})/r}/h_R\). Translation, fixed-shape comparison, and the positive-cone triangle inequality for the fourth-deficit fourth root bound the pure deficit of this heat readout by \(C D_r(u_r^2/h_R^2)^2\), uniformly in \(x\). Each far unit-mass source has pure deficit at most \(C D_Rh_R^2\). The mixed fourth form on four nonnegative sources is at most a fixed constant times the product of their four pure-deficit fourth roots, by positivity and expansion of the normalized sum. Applying this to \(M_A,M_B\) and two copies of the heat readout proves (5). [Positive-cone fourth-deficit and fixed-shape comparison](spatial-field-screen.md)

On the strict records with exponent \(p'\), summing the two-point envelope gives \(u_r^2/u_R^2\le C_{p'}(R/r)^{p'}\). Suppose the full Gaussianizing alternative \(D_n\to0\) holds. For \(r=o(D_R^{-1/2}/[1+\log(1/D_R)])\), (4) gives \(T_R(r^2)\to0\). At \(r\asymp R D_R^{1/(2p')}\), (5) gives \(W_R(r^2)-T_R(r^2)\le C\sqrt{D_r}\to0\). This width tends to infinity, since the tetrahedral estimate on these same SQ records gives \(D_R\ge c R^{-1/3}[\log(2+R)]^{-2}\). For a Gaussian limit on just a selected subsequence, the two-scale estimate (5) still holds, but a conclusion using \(D_r\to0\) requires this additional limit for the smaller widths. [Strict-record envelope](../../critical-3d-ising-lorentzian/work/intact-thermal-bound.md) · [Same-record tetrahedral floor](../../critical-3d-ising-lorentzian/work/tetrahedron-occupation.md)

## Two native bond energies in the physical normalization

In the infinite free state write \(\mathcal E_R=\sum_{e\in{\cal B}_R}\sigma_e\), where \({\cal B}_R\) is the set of nearest-neighbor bonds in a fixed multiple of the scale-\(R\) box. Fixed enlargements only change constants. On each strict record put
\[
 d=3-2p'>0,\qquad J_R=R^3 h_R^2,\qquad \alpha=\frac{d}{2(3-p')}.
\]
The square-kernel sum on a fixed macroscopic window is comparable to \(J_R\), and the fraction inside radius \(\delta R\) is at most \(C(\delta+1/R)^d\). The following estimate uses the native energy response,
\[
       \frac{\operatorname{Var}_\mu\mathcal E_R}{R^3J_R}
                         \le C_{p'}D_R^\alpha .                       \tag{6}
\]
For its proof choose the variance-one positive bulk envelope \(Y_{\rm env}=\sum c_i\sigma_i\) with \(c_i\ge c/\sqrt{V_R}\) on the energy endpoints; here \(V_R\asymp R^6 h_R\) is the raw fixed-probe variance. The existing arbitrary-observer and original thermal-response comparison give
\[
 {\cal A}:=\operatorname{Cov}(Y_{\rm env}^2,\mathcal E_R)
   \le C\sqrt{D_R}\left[\sum_{u,v\in V({\cal B}_R)}G(u-v)^2\right]^{1/2}
   \le C\sqrt{D_R}R^3h_R.                                            \tag{6a}
\]
To make the scale refinement explicit, fix one energy edge \(e=ab\) and put \(H_i=\sqrt{G(i-a)G(i-b)}\). The positive nearest-neighbor correlation bounds the ratio of the two factors above and below by constants by GKS. The marked-edge form of (2), or the direct sum of its unit Gram vector and \(\sqrt{G(i-a)/G(i-b)}\), gives vectors \(z_i\) for which \(T^e_{ij}:=\operatorname{Cov}(\sigma_e,\sigma_i\sigma_j)\asymp H_iH_j\|z_i-z_j\|^2\). With \(W_e=\sum c_iH_i\), their \(c_iH_i\)-weighted mean \(\bar z\) satisfies \(W_e\sum_i c_iH_i\|z_i-\bar z\|^2\le C\operatorname{Cov}(Y_{\rm env}^2,\sigma_e)\). The envelope plateau and susceptibility doubling give \(\sqrt{V_R}/W_e\le C R^3\). For bonds with both endpoints at distance \(>\delta R\) from \(a\), \(\sup H_i\le C h_R\delta^{-p'}\). The squared triangle inequality through \(\bar z\) and bounded lattice degree bound their total covariance with \(\sigma_e\) by \(C R^3 h_R\delta^{-p'}\operatorname{Cov}(Y_{\rm env}^2,\sigma_e)\). For the remaining bonds Lebowitz gives a row sum at most \(C J_R(\delta+1/R)^d\), including repeated endpoints. Summing the near and far bounds over \(e\) and using (6a) gives
\[
 (R^3 J_R)^{-1}\operatorname{Var}\mathcal E_R
        \le C\big[(\delta+1/R)^d+\delta^{-p'}\sqrt{D_R}\big].
\]
Taking \(\delta\asymp D_R^{1/[2(3-p')]}\) proves (6); the elementary floor \(D_R\gtrsim R^{-3}\) pays \(R^{-d}\) because \(p'<3/2\). Constants absorb the case where \(D_R\) is bounded below. The earlier homogeneous bound used the absolute Coulomb row majorant at this step. A different result comparing heat to the overlap also applies when the axial susceptibility diverges. Equation (6) uses a strict record and \(D_R\), with no axial-sum condition. [Envelope and arbitrary-observer estimate U7–U8](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-energy-spectrum.md) · [Marked-edge variance comparison](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-energy-curvature.md) · [Heat-to-overlap comparison under the axial-sum hypothesis](../../critical-3d-ising-lorentzian/work/thermal-overlap-scale.md)

For two macroscopically separated cubes \(Q,Q'\), on which all crossed spin covariances lie between \(c h_R\) and \(C h_R\), let \(Z^0_{Q,t}\) be the heat square without the factors \(1/F_i\). Put \(E_Q=|Q|^{-1}\sum_{e\subset Q}\sigma_e\). Applying (2)–(4) first to the two fixed far sites \(u,v\in Q'\) and then, in reverse, to each fixed edge in \(Q\), gives
\[
 0\le\operatorname{Cov}(Z^0_{Q,t},Z^0_{Q',s})
             \le C ts\,\operatorname{Cov}(E_Q,E_{Q'}).                \tag{7}
\]
Indeed each application first bounds the normalized heat response by \(t\) times its in-cube edge derivative, then removes the \(F_i\)'s by comparability and nonnegativity. The canceled factors of \(h_R^2\) are the same on both sides. This also holds in the infinite free state on the strict records.

For \(D_R\) sufficiently small this implies a lower bound on separated native bonds in either setting,
\[
 \frac{\operatorname{Cov}(E_Q,E_{Q'})}{h_R^2}
                   \ge c R^{-4}D_R^{-2/3}.                            \tag{7a}
\]
Indeed the Wick contribution to \(\operatorname{Cov}(Z^0_{Q,t},Z^0_{Q',t})\) is at least \(2c^2 h_R^2\) for all \(t\), since the crossed legs are bounded below and the heat weights have mass one. For \(1\le r=\sqrt t\le\min(L,L')\), the fourth correction is at most \(C h_R^2(R/r)^6D_R\) by \(P_t(i,j)/|Q|\le C/(R^3r^3)\) and the four-point sum in a macroscopic envelope. Select \(r=K R D_R^{1/6}\), with \(K\) fixed large. The repeated-root floor ensures \(r\ge1\); taking \(D_R\) small ensures it fits in both cubes. Substitution in (7) gives (7a).

The infinite-state upper bound for two such separated cubes is \(C\sqrt{D_R}\) in the normalization of (7a), by keeping only the far term in the proof of (6) at fixed \(\delta\). In the actual thermal free box one can do better when \(Q'\) lies in a positive plateau of \(M_A\). For a marked edge \(e\subset Q\), apply its Gram distance formula to the far site \(i\) in \(M_A\) and \(j\) in \(M_B\). Their two legs to \(e\) are uniformly comparable to \(h_R\). With \(\bar z_B\) the \(M_B\)-weighted mean of these Gram vectors including their scalar correction, Jensen and the lower bound on the \(M_A\) weights on \(Q'\) give
\[
 \operatorname{Cov}_\Gamma(\sigma_e,M_A M_B)
      \ge c\, h_R^2|Q'|^{-1}\sum_{i\in Q'}\|z_i-\bar z_B\|^2
      \ge c'\operatorname{Cov}_\Gamma(\sigma_e,E_{Q'}).
\]
The last inequality uses bounded degree and the squared triangle inequality on every edge of \(Q'\). Averaging the marked edge over \(Q\) and using (1), (3) gives the finite-box upper bound \(C\tau_R\le C'D_R[1+\log_+(1/D_R)]^2\) for the ratio in (7a). This comparison uses the finite-box covariance on both sides.

For a fixed near path \(\gamma:i\to j\) the underlying pointwise argument is the squared triangle inequality along \(\gamma\), both in the Hilbert vectors and in \(\ell\). If all crossed point distances between two paths \(\gamma,\gamma':u\to v\) are in \([\delta R,CR]\), the infinite-state strict-record bounds give uniformly
\[
 T_{ij;uv}:=\operatorname{Cov}(\sigma_i\sigma_j,\sigma_u\sigma_v)
 \le C\delta^{-6p'}|\gamma|\,|\gamma'|
              \sum_{e\in\gamma,\ e'\in\gamma'}\operatorname{Cov}(\sigma_e,\sigma_{e'}).
                                                                         \tag{8}
\]
All crossed legs lie in \([c h_R,C h_R\delta^{-p'}]\) for \(1/R\le\delta\le1\). In a single application the ratio of \(F_iF_j\) to any path-edge product costs at most \(C\delta^{-2p'}\); \(\exp(\operatorname{osc}\ell)\le C\delta^{-p'}\) bounds \(2(\cosh x-1)/x^2\) over that range. The pointwise edge form pays both squared increments from below. Interchange the near and far pairs and apply the same estimate a second time. For fixed proportional separation, summing along two paths of lengths \(r_1,r_2\) costs at most \(C r_1^2r_2^2\) times the largest bond covariance. [Strict-record lower bounds at fixed multiples of \(R\)](../../critical-3d-ising-lorentzian/work/tetrahedron-occupation.md)

## Full variance of one centered magnetic square

Let \(k_r(a)\) be a compact smooth nonnegative unit-integral mollifier at lattice width \(r\ge1\), normalized to have discrete sum one (choose it positive at the origin). Put \(m_r(x)=\sum_a k_r(a)\sigma_{x+a}\) and, for a fixed nonzero nonnegative smooth compact \(f\),
\[
 {\cal W}_{R,r}(f)=\frac{\lambda_R^2}{R^3}\sum_x f(x/R)
                         [m_r(x)^2-\mathbb E m_r(x)^2],\qquad
 \lambda_R=R^3/\sqrt{V_R},\qquad \lambda_R^2\asymp h_R^{-1}.
\]
For \(C_\rho r/R\le\delta\le\delta_0\) and the same strict records, the following holds in the original infinite free state,
\[
 \operatorname{Var}{\cal W}_{R,r}(f)
       \le C_f\big[\delta^d+\delta^{-6p'}r^4D_R^\alpha\big].         \tag{9}
\]
Indeed for centers within \(2\delta R\) of each other, Lebowitz and Jensen bound the pair covariance by \(2\sum_{a,b}k_r(a)k_r(b)G(x+a-y-b)^2\). The integrated contribution at the displayed normalization is at most \(C\delta^d\) by the restricted square-kernel sum. For the other centers, choose the coordinate path for every pair of offsets in each mollifier, and translate it with its center. The two paths stay at least \(\delta R\) apart when \(C_\rho\) is large enough. In (8) their length prefactor is \(O(r^2)\). For each chosen step from either path, sum the two centers: the translated edge covariance sum is bounded by \(\operatorname{Var}\mathcal E_{CR}\) for a fixed enlarged box, by positivity. The path step counts, after averaging over the four offsets with their probability weights, contribute at most \(C r^2\) more. Equation (6) gives (9).

An estimate that uses the full sum over the second center saves the second path cost:
\[
 \operatorname{Var}{\cal W}_{R,r}(f)
       \le C_f\big[\delta^d+\delta^{-2p'}r^2\sqrt{D_R}\big],
                 \qquad C_\rho r/R\le\delta\le\delta_0 .              \tag{9a}
\]
Choose a fixed macroscopic auxiliary cube \(Q_0\) at distance comparable to \(R\) from all source sites and their offset paths. Enlarge the positive normalized envelope \(Y_{\rm env}\) so its plateau contains both these sites and \(Q_0\). Write \(A_{ij}=\operatorname{Cov}_\mu(Y_{\rm env}^2,\sigma_i\sigma_j)\). Fix first offsets \(i,j\) near \(x\). With these as marked spins use \(H_u=\sqrt{G(u-i)G(u-j)}\), and write \(z_u\) for the direct sum of the unit Gram vector and \(\frac12\log[G(u-i)/G(u-j)]\). On all sites the lower bound \(T_{ij;uv}\ge H_uH_v\|z_u-z_v\|^2\) follows from (2). If \(u,v\) lie in the remaining region at distance at least \(\delta R\) from \(i,j\), it also gives \(T_{ij;uv}\le C\delta^{-p'} H_uH_v\|z_u-z_v\|^2\), since all crossed legs there lie in \([ch_R,C\delta^{-p'}h_R]\).

Let \({\cal L}\) contain all offsets of the permitted far centers \(y\). In \(A_{ij}\), keep the two positive envelope marks \(u\in{\cal L}\), \(b\in Q_0\). Their coefficients are at least \(c/(R^3\sqrt{h_R})\), and \(H_b\ge ch_R\) throughout the auxiliary cube. Jensen with \(\bar z\) the uniform mean of \(z_b\) on \(Q_0\) gives \(\sum_{u\in{\cal L}}H_u\|z_u-\bar z\|^2\le C R^3 A_{ij}\). For the two offsets \(u,v\) of the same far center, use the squared triangle inequality through \(\bar z\) and \(\sup_{\cal L}H_u\le C h_R\delta^{-p'}\). Each translated mollifier has total center weight at most one at any given site. Consequently
\[
 \sum_{y\ {\rm far}}\ \sum_{u,v}k_r(u-y)k_r(v-y) T_{ij;uv}
                   \le C R^3 h_R\delta^{-2p'} A_{ij}.
\]
For the remaining sum of \(A_{ij}\), take both marks in (2) to be \(Y_{\rm env}\). Their ratio is identically one, and their common leg at every point on the near paths is comparable to \(\sqrt{h_R}\) by the plateau and susceptibility bounds. The path inequality now gives \(A_{ij}\le Cr\sum_{e\in\gamma_{ij}} A_e\) for the coordinate path of length \(O(r)\). Summing \(x\) and both near offsets costs at most \(C r^2\operatorname{Cov}(Y_{\rm env}^2,\mathcal E_{CR})\). Equation (6a) completes (9a) after normalization; the near centers were paid for in (9).

It follows that every \(r=o(D_R^{-1/4})\) gives \({\cal W}_{R,r}\to0\) in original \(L^2\) along records with \(D_R\to0\). Indeed \(r/R\to0\) by the repeated-root floor, so \(\delta\downarrow0\) can be chosen with \(C_\rho r/R\le\delta\) and \(\delta^{-2p'}r^2\sqrt{D_R}\to0\). In contrast, let \(0<\gamma<1/6\) and \(r_R\asymp R D_R^\gamma\). If the single-spin variance-normalized field has a Gaussian limit \(\Phi\) along these records, then
\[
 {\cal W}_{R,r_R}(f)\Longrightarrow :\!\Phi^2\!:(f),\qquad
 \operatorname{Var}{\cal W}_{R,r_R}(f)
       \longrightarrow 2\iint f(x)f(y)C(x,y)^2\,dx\,dy>0.            \tag{10}
\]
Here \(C\) is its covariance. To check the moving width, compare the \(L^2\) difference of the two centered squares at \(r_R\) and \(\lfloor\epsilon R\rfloor\) with that of a centered Gaussian spin field of exactly the same lattice covariance. The Wick pairings agree. The absolute remaining fourth cumulant in this squared difference is bounded by \(C(R/r_R)^6D_R=o(1)\) for every fixed \(\epsilon>0\) and large \(R\). In fact the coefficient for two sites in either square is at most \(C\lambda_R^2/(R^3r_R^3)\); all four sites lie in a fixed enlarged macroscopic box. The sum of the positive fourth kernel there is bounded by \(CV_R^2D_R\). The Gaussian squared difference is at most \(C(\epsilon+1/R)^d\), by the strict-record covariance-square approximation: for a Gaussian the variance of a difference of centered squares is twice the second moment of the corresponding difference of independent-replica products. This estimate uses the same spatial covariance and tolerates cell sampling, or follows by the near–far two-point difference proof for the lattice kernels. At fixed \(\epsilon\), convergence in law and second moment of the original smeared square comes from the magnetization limit, the uniform finite moment bounds for the smooth smearing and Riemann approximation. Taking \(\epsilon\downarrow0\) proves (10). Positivity follows from the nonzero near-region covariance and the choice of \(f\). Thus the narrow and wide conclusions hold for the **same original single-replica field**, with its physical variance normalization. [Strong square-kernel convergence and strict-record Wick construction](../../critical-3d-ising-lorentzian/work/overlap-square-screen.md) · [Earlier fixed-smoothing moment justification](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/local-even-fusion.md)

## Cost across starting scales

In each dyadic octave containing strict records choose any one such \(R_j\in[2^j,2^{j+1})\). For each record choose any \(t_j>0\) and set \(z_j=T_{R_j}(t_j)/t_j\). Equations (1), (3) and (4) give \(D_{R_j}\ge c z_j/[1+\log_+(1/z_j)]^2\), with the right side taken to be zero at \(z_j=0\). Thus the new fourth-deficit tail, with \(S_j=\chi_{2^j}/2^{2j}\), yields at every sufficiently large starting octave
\[
 \sum_{\substack{j\ge n\\\text{chosen record}}}
    (S_j/S_n)^2\,\frac{z_j}{[1+\log_+(1/z_j)]^2}\le C .              \tag{11}
\]
Indeed \(D_{R_j}\asymp D_{2^j}\) by fixed-ratio positive-envelope and variance comparisons. This is a budget on the **same signed response at chosen heat times**, including choices made from its deterministic measured curve. At a fixed positive time, a positive lower bound for this response on an unbounded sequence of strict records would yield a positive physical Binder subsequence. At times tending to infinity the explicit \(1/t_j\) cost remains. [Any-start tail, equation (5)](quartic-window.md)

The same tail and (6) give \(\sum_{j\ge n}(S_j/S_n)^2[\operatorname{Var}\mathcal E_{R_j}/(R_j^3J_{R_j})]^{1/\alpha}\le C\) on the chosen octaves. It also bounds the actual single-replica width at which a Wick-sized variance can persist. For any \(b>0\), choose \(\delta_b>0\) small enough that the first term of (9a) is below \(b/2\). For chosen widths with \(C_\rho r_j/R_j\le\delta_b\),
\[
 \sum_{\substack{j\ge n\ {\rm chosen}\\
            \operatorname{Var}{\cal W}_{R_j,r_j}(f)\ge b}}
                 (S_j/S_n)^2 r_j^{-4}\le C_{b,f}.                    \tag{12}
\]
Indeed each such observation implies \(D_{R_j}\ge c_{b,f}r_j^{-4}\) by (9a). For \(1<p<3/2\) the scale profile \(S_j=2^{-(p-1)j}\) makes these weights summable for every start, even with a bounded constant in every summand. Thus the tail inequality alone supplies no uniform descent from a Wick signal at a growing heat time to one at bounded time on this profile. The open physical alternatives include a scale-independent normalized bond variance or a nonvanishing response \(T_R(t)\) at bounded \(t\); either lower bound would force a positive Binder subsequence by (6) or (4).
