# Local even sector and scale transfer

Status: two restricted obstructions, and a quantitative estimate in the original critical state. No fixed-ratio OPE deficit or non-Gaussianity theorem is proved. The first obstruction uses an auxiliary spin law; the second uses the actual critical measure on the hypothetical positive Coulomb branch.

## 1. A strict microscopic deficit can coexist with Gaussian self-similarity

Let \(Z\) be the stationary unit-variance massless lattice GFF in dimension three, \(g(x)=\mathbb E Z_0Z_x\), with \(g(x)\sim c/|x|\) uniformly as \(|x|\to\infty\). Consider \(S_x=\zeta_x\operatorname{sgn} Z_x\), with independent signs \(\zeta_x\) of mean \(m\in(0,1]\), independent of \(Z\). At \(m<1\), both single-spin conditional probabilities are at least \((1-m)/2\), even after observing every other spin. The sign-field GKS, pairing bound, and reflection positivity follow from the inverse-\(M\) precision and threshold arguments of the [existing binary-sign construction](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/normalization-cycle-obstruction.md#binary-realization), applied to the single massless resolvent (or its decreasing-mass limit). Reflection positivity also passes to the independent sign noise and pointwise product. At zero field, adding independent sign noise preserves the even Wick upper bounds (multiply by \(m^k\) for \(k\) distinct spins, then reinsert repetitions); for two monomials indexed by sets \(A,B\), their covariance is
\[
m^{|A\triangle B|}\operatorname{Cov}(\operatorname{sgn}Z_A,\operatorname{sgn}Z_B)
+(m^{|A\triangle B|}-m^{|A|+|B|})\mathbb E\operatorname{sgn}Z_A\,\mathbb E\operatorname{sgn}Z_B\ge0.
\]
Here \(\operatorname{sgn}Z_A\) denotes the product over \(A\), not the sign of a product at repeated indices. This auxiliary law need not satisfy the exact nearest-neighbor Ising specification or stronger inequalities of that specification.

The first-chaos projection of \(S_x\) is \(m\sqrt{2/\pi}Z_x\), and the orthogonal residual covariance off the origin is \(O(g(x)^3)\). The unnormalized row sum to distance \(R\) is \(O(\log R)\) in this massless case; no \(\ell^1\) claim at exponent one is needed. On a compactly supported source, the residual variance under \(R^{-5/2}\) normalization is \(O(R^{-2}\log R)\). The leading linear Gaussian field has the nonzero Coulomb scaling limit, by the usual Riemann sum with the locally integrable \(|x|^{-1}\) singularity. The pairing bound gives uniform higher moments, hence convergence of mixed moments for smooth compactly supported sources. This is an actual scale-invariant Gaussian limit, not just a second-moment calculation.

For four distinct marked sites, write the latent Gaussian covariance in blocks corresponding to close pairs, with within-pair correlations \(\rho,\nu\) and cross-covariance matrix \(B\). Define \(C\) as the covariance of the two sign products and \(W\) as the sum of the two crossed spin Wick products. For \(|\rho|,|\nu|\le\rho_*<1\) and \(\|B\|\) small, density differentiation at \(B=0\) gives, uniformly on that compact range,
\[
\begin{aligned}
 C/m^4&=\tfrac12\operatorname{tr}(H_\rho B H_\nu B^{\mathsf T})
             +O_{\rho_*}(\|B\|^4),\\
 W/m^4&=(2/\pi)^2(B_{11}B_{22}+B_{12}B_{21})+O(\|B\|^4),\\
 H_s&=\frac{2}{\pi\sqrt{1-s^2}}\begin{pmatrix}-s&1\\1&-s\end{pmatrix}.
\end{aligned}
\tag{1}
\]
Indeed interpolation over \(tB\) preserves positive definiteness for small \(B\), and the uniformly bounded first four density derivatives are justified by a uniformly elliptic Gaussian majorant times a polynomial. The pair function \(F(x,y)=\operatorname{sgn}x\operatorname{sgn}y\) is even under simultaneous flip, so only even powers of \(t\) occur. Covariance differentiation differentiates once in each of the two blocks per cross entry. The mean distributional derivatives of \(F\) in the within-pair Gaussian law are the entries of \(H_s\). The off-diagonal entry is \(4p_s(0,0)\) and the diagonal entry is \(-2\int\operatorname{sgn}y\,\partial_xp_s(0,y)\,dy=-s\,4p_s(0,0)\). Equivalently, smooth the sign first and then use the density-derivative form to pass to the limit. The formula for \(W\) is the arcsine identity. The positive independent-noise prefactor cancels in the ratio.

For parallel equal fixed displacements and separation tending to infinity, \(B=(c/R)(\mathbf 1\mathbf 1^{\mathsf T}+o(1))\) and \(\rho=\nu=g(r e_i)>0\), so
\[
 \lim_{R\to\infty} C/W = (1-\rho)/(1+\rho)<1.
\tag{2}
\]
For comparable cross distances of order \(R\), the sums of products defining \(W\) are bounded below by \(c_{\rm geom} R^{-2}\) at fixed \(m\). The first line of (1) at \(\rho=\nu=0\) agrees with the leading term of \(W\) for **any** \(B\), not just a rank-one \(B\). It follows that
\[
 0\le 1-C/W\le C_{\rm geom}(\rho+\nu+R^{-2}).
\tag{3}
\]
More precisely, with \(J=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\), the leading deficit numerator after dividing out \(m^4(2/\pi)^2/2\) is
\[
 \rho\,\operatorname{tr}(BJB^{\mathsf T})
 +\nu\,\operatorname{tr}(JBB^{\mathsf T})
 +O\big((\rho+\nu)^2\|B\|^2+\|B\|^4\big).
\]
All entries of \(B\) are comparable to \(R^{-1}\), so the two traces have matching positive lower and upper bounds of order \(R^{-2}\). If both close-pair lengths are comparable to \(r\) with \(r\to\infty\) and \(r\le c_{\rm geom}'R\), then \(\rho+\nu\asymp 1/r\) dominates the normalized error \(O(r^{-2}+R^{-2})\). The deficit is therefore of order \(1/r\), including at any fixed small ratio \(r/R\). The gain (2) at each fixed \(r\) is therefore not propagated by even reflection positivity, bounded spin finite energy, correlation inequalities, and scale-stable Coulomb covariance plus a self-similar limit alone. This auxiliary example does **not** have the stronger actual \(o(R^{-2})\) fixed-pair covariance: (2) has a positive right hand side.

## 2. On the actual state, any bounded local-coefficient scheme loses the Coulomb Wick-square mode

Use the critical infinite-volume free Ising measure, fix a site reflection \(\theta\) and \(a>0\), and consider centered pair combinations
\[
 F_R=\sum_{x,y}c_R(x,y)\big(\sigma_x\sigma_y-\mu(\sigma_x\sigma_y)\big),\qquad x_0,y_0\ge aR
\]
with finite support and real deterministic coefficients. The assertion also holds for absolutely summable arrays at each \(R\). Put \(M_R=\sum_{x,y}|c_R(x,y)|\), \(T_R(L)=\sum_{|x-y|_\infty>L}|c_R(x,y)|\), and use the native norm \(\|F\|_\theta^2=\mu(F\theta F)\) of the centered variables. For a tangential nearest-neighbor energy bond \(e_x=\{x,x+e_1\}\), set
\[
 \varepsilon_a(R)=\sup_{|z|_\infty\ge aR}(1+|z|_\infty)^2
        \operatorname{Cov}_\mu(\sigma_{e_0},\sigma_{e_z}).
\]
The [actual pointwise energy theorem](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-critical-rate.md#pointwise-native-energy-covariance) proves \(\varepsilon_a(R)\to 0\), with no branch assumption. The [actual thin-region comparison](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/quantitative-fusion-response.md#a-deterministic-thin-region-for-a-pair-response), eq. (10), applies to every near-stencil pair against every reflected near-stencil pair. The anchor separation is at least \(2aR\), and the deterministic pad size is \(O(L+1)\). Therefore for \(1\le L\le c_a R\), with \(c_a>0\) small fixed, the entrywise covariance is bounded by \(CR^{-2}e^{C L}\varepsilon_a(R)\). In the unrestricted stencil case all crossed distances are still at least \(2aR\), so the ordinary Lebowitz inequality and the critical Coulomb *upper bound* give \(CR^{-2}\), irrespective of \(x-y\) and the directions of the stencils. Split the signed sum at \(L\). Reflection positivity gives the triangle inequality between these two pieces, and taking absolute values entrywise within them gives
\[
 \boxed{\ R\|F_R\|_\theta\le C_aM_R\big(e^{C_a L}\varepsilon_a(R)\big)^{1/2}
                                  +C_a T_R(L).\ }
\tag{4}
\]
No average over the positions, orientation, or signs of the coefficients is assumed. One can choose \(L_R\to\infty\) with \(L_R\le\sqrt R\) and \(e^{C_a L_R}\varepsilon_a(R)\to0\); e.g. take the integer part of the minimum of \(\sqrt R\) and \((2C_a)^{-1}\log(1/\varepsilon_a(R))\), eventually, with the obvious convention at zero. In particular uniform tightness of the coefficient mass in the microscopic displacement variable, with \(M_R\) bounded, forces \(R\|F_R\|_\theta\to0\).

Compare with \(Q_{\rho,R}=m_{\rho R}(z_R)^2-\mu(m_{\rho R}(z_R)^2)\), where \(m_\ell(z)=\ell^{-3}\sum_x\eta((x-z)/\ell)\sigma_x\), \(\eta\ge0\) smooth and compact with integral one, \(z_R/R\to z\), and the whole smoothing ball lies at depth at least \(aR\). On the positive Coulomb branch \(A_c>0\), the [classical field theorem as used in the local-even result](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/local-even-fusion.md#a-fixed-macroscopic-smoothing-width) gives convergence of fourth moments of the smooth magnetic probes at each fixed \(\rho>0\). Wick's rule hence gives
\[
 \lim_{R\to\infty}R\|Q_{\rho,R}\|_\theta
  =\sqrt2\,A_c
    \iint\frac{\eta_{\rho,z}(u)\eta_{\rho,\theta z}(v)}{|u-v|}\,du\,dv>0.
\tag{5}
\]
Here \(\eta_{\rho,\theta z}\) is the reflected profile, not an assumed mirror-symmetric bump. The integral tends to \(1/|z-\theta z|\) as \(\rho\downarrow0\) at a fixed positive depth. If \(R\|Q_{\rho,R}-F_R\|_\theta\to0\) with \(M_R\) bounded, (4) and the reverse triangle inequality force
\(\liminf_{R\to\infty}T_R(L_R)\ge C_a^{-1}\lim_{R\to\infty}R\|Q_{\rho,R}\|_\theta>0\).
Thus even **signed** coarse quadratic approximants with bounded coefficient mass must retain a nonvanishing amount at growing lattice displacement (or abandon the coefficient budget). If an approximant is supported entirely at displacements at most \(L\) instead, its absolute coefficient mass must obey \(M_R\gtrsim [e^{C_a L}\varepsilon_a(R)]^{-1/2}\). Smearing across translated microscopic stencils at macroscopic center positions does not change this conclusion. Existing thin-vs-wide limits concern a particular centered square; (4) gives a uniform coefficient-class estimate and the required escape budget for approximating that square in the matched reflection norm.

For each fixed \(R\), native reflection still gives a positive transfer for each pair vector. It does not compare vectors with different *internal* separations. Shifting the support forwards by order \(R\) suppresses the fixed-stencil spectral weights but cannot replace a spectral estimate uniform in the size of the vector being shifted. On the positive Coulomb branch, (4) and (5) exhibit the actual noncommutation: \(\rho\downarrow0\) **after** the macroscopic limit gives a positive norm, while \(\rho_R=L_R/R\downarrow0\) along the sufficiently thin lattice diagonal gives zero. To use the stronger bond little-o to exclude the Coulomb branch still requires a true scale-transfer input on actual growing stencils, e.g. a fixed-\(\rho\) upper bound to the reflected pair covariance with limiting crossed-Wick ratio \(<1\). Neither an abstract positive transfer nor the qualitative locality of one exact periodic elimination pays it.

## 3. The coefficient obstruction applies to the genuine low transfer energies

Let \(T=e^{-H}\) be one-step lattice normal translation in the native OS Hilbert space (the positive contraction in [main repo 3.3.3, ES1–ES2](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/even-sector-spectral-certificate.md#1-the-genuine-spin-flip-constraint)). Put \(P_R(K)=\mathbf1_{\{H\le K/R\}}\) for a fixed \(K>0\). For any even pair sum with endpoints at positive lattice depth, the translated sum \(T^{\lceil aR\rceil}F_R\) is at depth \(aR\), with exactly the same coefficient arrays up to translation. By the spectral theorem and (4),
\[
 R\|P_R(K)F_R\|_\theta
 \le e^{K\lceil aR\rceil/R}\, C_a
       \left[M_R\big(e^{C_a L}\varepsilon_a(R)\big)^{1/2}+T_R(L)\right].
\tag{6}
\]
Thus the disappearing component is already the true low-energy spectral projection, not a formal comparison of different state spaces or the cancellation of high-energy terms.

For the fixed-relative-width square \(Q_{\rho,R}\), its total OS norm is \(O(R^{-1})\) by (4) with only the unrestricted bound, or by its probability-space variance from the pairing inequality. In the first argument, take the support at fixed positive relative depth; the second also works with the bottom of the smoothing support at positive lattice depth only. On \(A_c>0\), (5) for the translated square gives a limit \(R\|T^{\lceil aR\rceil}Q_{\rho,R}\|_\theta=b>0\). Since
\[
 \|P_R(K)Q_{\rho,R}\|_\theta^2
 \ge \|T^{\lceil aR\rceil}Q_{\rho,R}\|_\theta^2
       -e^{-2K\lceil aR\rceil/R}\|Q_{\rho,R}\|_\theta^2,
\tag{7}
\]
choosing a fixed \(K\) sufficiently large gives
\(\liminf_R R\|P_R(K)Q_{\rho,R}\|_\theta>0\).
Consequently a finite-\(K\) low-energy sector already forces the coefficient escape budget, even if approximation is required only after applying \(P_R(K)\) and even if the microscopic trial sum starts next to the mirror. This does not prove that those low energies exist in the original field with the predicted *non-Coulomb* normalization, or that the shrinking-spectrum target lies in a closed native subspace generated by bounded local rules.

## 4. The actual periodic trace transports the OPE quotient through logarithmic pair lengths

Use the retained set \(S=\{x:x_1+2x_2+3x_3=0\bmod 7\}\) and the actual critical trace \(\nu\) from [periodic decimation, PD1–PD12](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/periodic-decimation.md#1-the-periodic-set-its-boundary-and-inherited-inputs). Here \(m_x=\mathbb E[\sigma_x\mid\sigma_S]\), including \(m_x=\sigma_x\) for retained \(x\). Write \(A_{ab}=\mathbb E[\sigma_a\sigma_b\mid\sigma_S]\). All expectations of trace functions below are in \(\nu\). Conditional on a retained record, the unretained ferromagnet has degree at most five, and PD6 bounds all its one-spin covariances by \(C e^{-c|x-y|_1}\), **uniformly over the retained record**. In particular,
\[
 |A_{ab}-m_am_b|\le C e^{-c|a-b|_1},\qquad
 |G(a,c)-\mathbb E_\nu m_am_c|\le C e^{-c|a-c|_1}.
\tag{8}
\]

The same conditional bound controls the covariance of bounded spin products on two separated finite supports. To verify it, for a function \(F\) depending on spins in a set \(U\), put \(p_x=\tfrac12\sup|F(\sigma^x)-F(\sigma)|\) for \(x\in U\). The functions \((\sum_{x\in U}p_x\sigma_x\pm F)/2\) are increasing. For a second function \(J\) on \(V\) construct its two increasing parts using \(q_y\). The sum of the absolute values of the four covariance contributions is bounded by the sum of the four nonnegative FKG covariances, which is \(\sum_{x\in U,y\in V}p_xq_y\operatorname{Cov}(\sigma_x,\sigma_y)\). The same argument holds under any fixed pin assignment, with pinned coordinates contributing zero. Applied to the two pair products it gives
\[
 \big|\operatorname{Cov}_{\mu}(\sigma_a\sigma_b,\sigma_c\sigma_d)
          -\operatorname{Cov}_{\nu}(A_{ab},A_{cd})\big|
 \le C e^{-c d},
\tag{9}
\]
where \(d=\min_{x\in\{a,b\},y\in\{c,d\}}|x-y|_1\). This is the law of total covariance with a controlled residual, not an independence assumption about the trace. Work first in finite free graphs using the uniform PD6 bound; the actual pinned conditional kernels converge by the same PD12 locality argument (extended to finite spin functions by the increasing-parts bound), then outer volumes exhaust at fixed marked sites.

Define \(W_{\rm tr}\) from the two crossed products of \(\mathbb E_\nu m_xm_y\). Suppose all four crossed distances fall in \([c_-R,c_+R]\). The adopted lower bound \(G(x)\ge c(1+|x|_\infty)^{-2}\) is recorded for the critical full-space state in [colored-cluster domain control](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-defect/work/colored-cluster-domain-control.md), citing Duminil-Copin–Panis (1.7). Thus \(W\gtrsim R^{-4}\), and (8) gives \(|W-W_{\rm tr}|\le Ce^{-c'R}\), so \(W_{\rm tr}\ge W/2\) eventually. By \(0\le C\le W\), (8)–(9), and boundedness of the products,
\[
\begin{aligned}
\left|\frac C W-\frac{\operatorname{Cov}_\nu(A_{ab},A_{cd})}{W_{\rm tr}}\right|
   &\le C R^4 e^{-c'R},\\
\left|\frac C W-\frac{\operatorname{Cov}_\nu(m_am_b,m_cm_d)}{W_{\rm tr}}\right|
   &\le C R^4\big(e^{-c'R}+e^{-c |a-b|_1}+e^{-c |c-d|_1}\big).
\end{aligned}
\tag{10}
\]
The first line preserves the original close-pair conditional covariance at **every** internal separation, including a fixed bond. The second permits the pure bilocal product with a vanishing error as soon as both internal lengths exceed \(A\log R\) for sufficiently large fixed \(A\), not just at a fixed positive ratio. The same conclusions hold after replacing each \(m_x\) by its actual radius-\(L\) reconstruction and adding \(CR^4 e^{-cL}\) to the error, using PD12 and boundedness. For \(A_{xy}\), a reconstruction in the union of the radius-\(L\) hidden neighborhoods of \(x,y\) has the same error: interpolate the exterior-induced fields on the union's internal boundary and apply the conditional increasing-parts covariance bound; the two marked sites are both at distance at least \(L\) from that boundary. Hence each effective magnetic factor can really be taken local at logarithmic radius, with the actual trace law unchanged. For a mesoscopic pair with \(r/\log R\to\infty\), the two logarithmic neighborhoods are asymptotically disjoint, and each still carries one of the two spin factors. This gives a factorization at the level of the **observable**, not independent factors under \(\nu\).

The older periodic result pays the source/pressure and effective-action transfer. Formula (10) pays the separated pointwise fourth normalization and retains the two distinct close-pair separations. It is not a scale recurrence for the trace, and in particular a single-site even channel in that trace cannot be substituted for the growing bilocal operator using this proof.

## 5. Exact nested boundary blocking is isometric in the relevant reflection sector

In the actual nearest-neighbor Gibbs state, let \(D\) be a finite region entirely in the positive half-space, with external nearest-neighbor vertex boundary \(\partial D\) also in that half-space. For an observable \(F\) supported in \(D\), define
\[
 B_D F=\mathbb E\big[F\mid\sigma_{\partial D}\big].
\]
The conditional state on \(D\) is exactly the original finite Ising Gibbs kernel with the indicated boundary fields. By the Markov property, \(B_DF=\mathbb E[F\mid\sigma_{D^c}]\). Hence for **every** positive-half-space cylinder function \(J\) the reflected function \(\theta J\) is measurable off \(D\), and
\[
 \mathbb E[(F-B_DF)\theta J]=0.
\tag{11}
\]
It follows that \(F\) and \(B_DF\) are the **same vector** in the native reflection Hilbert space. In particular their \(P_R(K)\) vectors and all normal spectral measures agree exactly, not just to \(o(1)\). If \(D_1\cup\partial D_1\subset D_2\), the reverse-martingale tower property of the corresponding exterior kernels gives \(B_{D_2}B_{D_1}F=B_{D_2}F\). For a close pair one can start with \(D_1\) a box of side \(O(r)\), then take many nested dyadic boxes increasing toward \(O(R)\), keeping every boundary on the same side of the mirror. The actual dependence becomes surface-only at each such step; the reflected Wick comparison is unchanged upon projecting the individual spin legs by the same operation, by (11). Consequently the exact boundary-only version of blocking has **no strict contraction at any iteration** in either the reflected norm or its physical \(K/R\) spectral window, whenever that norm is nonzero. This is an equality in the original state, not an assertion about subsequential laws. On \(A_c>0\), (5)–(7) explicitly supply positive vectors with this behavior.

The existing [surface-fiber coarse action](../../critical-3d-ising-conformal-limit-phase-2-session-5/work/surface-fiber-renormalization.md) shows that the full boundary (and optional bulk magnetization) can be retained as an exact coarse alphabet, with exact nesting and controlled distant action. At zero perturbation the pure boundary expectation above is simpler and does not need tail estimates. It demonstrates why locality of the action and ordinary conditional-variance contraction do not control the replicated even channel: the escaping mode can transfer unchanged into exact boundary data. The remaining useful step must control the size of this mode under a **non-isometric** channel, e.g. a comparison of the true internal pair at dimensions \(r\) and \(2r\) with fixed distant readout, or a proved compression of the growing interacting boundary observable with a uniform coefficient cost. Neither (10) nor (11) supplies such an estimate.

## 6. Non-isometric harmonic compression: a crossed fourth-moment error that retains the two scales

Work in the actual critical model. Write \(X_i=S(a_i)=\sum_xa_i(x)\sigma_x\), \(i=1,2,3,4\), with nonnegative finite sources; labels \(1,2\) are the close pair. Let \(X_i'=S(\mathcal R_b a_i)\), where \(\mathcal R_b\) is the positive, mass-preserving harmonic reconstruction onto the union \(\Sigma_{b,\tau}\) of coordinate grid planes of spacing \(b\) (not one variable per cell). All spins keep their actual joint law. The [original harmonic grid theorem, HG6–HG12 and HG17–HG21](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/harmonic-grid-response-batch-07.md) bounds the **signed** difference \(D_i=X_i'-X_i\) in \(L^4\) by \(e_i=C b\|a_i\|_2\). This bound follows from the subGaussian Laplace estimate for an actual source of the form \(S(\mathscr L u)\); no assumption that an arbitrary signed source's fourth moment is dominated by its variance is used. One can use the exact bound \(e_i=C\sqrt{\mathcal D(u_{i,b},u_{i,b})}\) instead. Write \(v_i=\|X_i\|_4\), \(g_{ij}=\mathbb E X_iX_j>0\) for crossed indices, \(W=g_{13}g_{24}+g_{14}g_{23}\), and \(\Delta=-\kappa_4(X_1,X_2,X_3,X_4)/W\). Primes indicate the same definitions with all \(X_i'\). Distinct supports are not needed for this algebra.

For any two nonnegative spin sources \(Z,V\), the [actual DSS kernel used in the original Gram response](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/gram-response.md#original-source-and-gram-representation) is \(Q^{Z,V}(U,Y)=-\kappa_4(U,Y,Z,V)\), positive semidefinite also for signed \(U,Y\) by the original matrix theorem and the nonnegative sum over the two marked readout labels. The exact identity is
\[
 Q^{Z,V}(U,U)=2\mathbb E(UZ)\mathbb E(UV)-\operatorname{Cov}(U^2,ZV).
\]
For a nonnegative source \(Y\), the covariance on the right is nonnegative by GKS, so \(Q(Y,Y)\le2\mathbb E(YZ)\mathbb E(YV)\). For an arbitrary signed \(U\), Hölder bounds \(Q(U,U)\le 4\|U\|_4^2\|Z\|_4\|V\|_4\). The \(2\) is essential in the first bound: these are the sum of both Wick terms after identifying the two slots. The kernel Cauchy–Schwarz inequality then bounds each changed fourth-cumulant slot using the *other member of its pair* through its distant two-point response rather than its larger same-scale norm.

More precisely, for a crossed pair define
\[
 \alpha_{ij}=(e_i v_j+e_j v_i+e_i e_j)/g_{ij}.
\]
If \(\alpha=\max_{i,j\ {\rm crossed}}\alpha_{ij}\le 1/10\), all mixed primed/unprimed crossed entries lie in \((1\pm\alpha)g_{ij}\). Telescope the four slots, replacing one at a time and applying the preceding PSD estimate with the opposite pair as fixed nonnegative sources. The arithmetic–geometric mean bound \(W\ge2\sqrt{g_{13}g_{14}g_{23}g_{24}}\) cancels the unchanged same-pair leg's two crossed factors. Since \(0\le \Delta,\Delta'\le1\), the change of denominator costs at most \(C\alpha\), giving
\[
 \boxed{\
 |\Delta'-\Delta|\le C\alpha+
 C\sum_i e_i
 \sqrt{\frac{(v_j+e_j)(v_k+e_k)}{g_{ij}g_{ik}}},
 \qquad\{j,k\}=\text{the opposite pair to }i .
 \ }
\tag{12}
\]
This controls the actual normalized fourth defect, rather than bounding an unnormalized fourth moment and forgetting that its crossed normalization can be much smaller. It is also valid for one step \(b_0\mid b_1\) between nested grids. In that case use \(X_i\) measured on \(b_0\) throughout the formula and take \(e_i=C\sqrt{E_{b_1}(a_i)-E_{b_0}(a_i)}\) from the original signed increment Laplace estimate HG21 on the original source \(a_i\). Absolute comparison across many stages is better paid once at the terminal energy, using exact HG17 composition, than by summing the stepwise square roots. The construction changes the observable and is not the isometric conditional expectation of §5.

Here is a concrete geometry. Let the two close probes be nonnegative smooth unit-mass lattice averages of width comparable to \(r\), with centers separated by a constant times \(r\); the two opposite probes have width comparable to \(R\), and all crossed distances are between \(cR\) and \(CR\). Use shapes in a bounded region with crossed \(\ell^1\) lengths \(<16R\) for the first case (or multiply the working length by a fixed constant). For technical simplicity take \(b=o(r)\); if comparing at fixed \(b/r\) small the same support count and estimates hold.

* **Unconditionally at the original SQ radii.** The actual [SQ9–SQ15 record-radius envelope](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md) gives \(g_{ij}\asymp h_R\), \(h_R\gtrsim R^{-3/2}\) at those radii, and \(G(z)\lesssim h_R(R/(1+|z|))^{3/2}\) for the distances needed. Pairing and shell counting give \(v_{\rm close}\lesssim \sqrt{h_R}(R/r)^{3/4}\), \(v_{\rm far}\lesssim\sqrt{h_R}\). Here the close-leg error in (12) is \(C b/(r^{3/2}\sqrt{h_R})\); the far-leg one is at most that value times \((r/R)^{3/4}\). The \(\alpha\) term obeys the same bound when the displayed bound is small, since \(e_{\rm far}\lesssim b R^{-3/2}\) and \(e_{\rm close}\lesssim b r^{-3/2}\). Thus \(|\Delta'-\Delta|\lesssim b R^{3/4}/r^{3/2}\). At \(r=\rho R\) with fixed \(\rho>0\), spacing \(b=o(R^{3/4})\) is paid; for a mesoscopic close pair \(r\gg R^{1/2}\), some diverging \(b\) is still paid. No Gaussian tangent or exponent is assumed on these selected radii.
* **Hypothetical positive Coulomb branch, all radii.** Now \(g_{ij}\asymp R^{-1}\), \(v_{\rm close}\lesssim r^{-1/2}\), \(v_{\rm far}\lesssim R^{-1/2}\). The bound becomes \(C b\sqrt R/r^{3/2}\), with the far-leg contribution smaller by \(r/R\). Direct Hölder applied only to the two product errors in the original pair covariance would instead give \(C bR/r^2\) for the close-leg contribution. Thus \(b\to\infty\) is paid for \(r\gg R^{1/3}\), and at a fixed ratio \(\rho\), choosing \(b=\lfloor\epsilon R\rfloor\) gives an additive bound \(C\epsilon/\rho^{3/2}\), small at fixed \(\rho\) by choice of \(\epsilon\). This only preserves a deficit if one already has a quantitative one, and does not prove \(A_c>0\) or a defect.

The grid retains **planes**. A probe of radius \(s\in\{r,R\}\) is transported no further than \(Cb\) from its original support. For \(b\le s\), the reconstruction depends on at most \(O(s^3/b+s^2)\) original spin variables there, since only \(O(s/b+1)\) planes of each orientation intersect the support, each with \(O(s^2)\) sites. Only four linear combinations are ultimately read out, but obtaining them from the retained microscopic record still uses those grid sites. In particular, at \(b=\epsilon R\) the far source uses \(O_\epsilon(R^2)\) sites, not a uniformly bounded state dimension for a coarse cell.

For comparison the [actual one-point-per-cell method, SP6–SP9, SP16](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/sparse-point-reconstruction-batch-07.md) has \(e_i\lesssim b^{3/2}\|a_i\|_2\) by its own signed Laplace bound, so (12) holds with \(b^{3/2}\) in place of \(b\) and now at most \(O((1+s/b)^3)\) sites per probe. Conversely this *specific* map cannot have fixed physical block factor \(b=\lfloor\epsilon R\rfloor\) at macroscopic probe width \(R\): for a fixed nonzero smooth positive average, SP's original finite-energy lower bound on the signed coefficient difference gives \(\operatorname{Var}(X-X')\gtrsim_{f,\epsilon}1\) (already a single cell inside the positive plateau supplies this for sufficiently small fixed \(\epsilon>0\)), whereas \(\operatorname{Var}(X)\lesssim R^{-1}\). By the reverse \(L^2\) triangle inequality, \(\|X'\|_2/\|X\|_2\to\infty\). There is therefore no same-normalization OPE preservation via this finest-to-fixed-number raw point transform even at the two-point level. This failure is for that concrete point statistic and does not exclude other nonlinear coarse variables.

The historical HG and SP papers pay linear probes, common-scale mixed moments and nested source composition; neither supplies the two-scale normalized crossed-kernel estimate (12). The paid new compression still follows a conserved fourth ratio under small error; it gives no directed attenuation of the even channel as a function of \(r/R\).

### Predictable raw point records also erase an even readout

The linear obstruction is historical and stronger than the specific point-statistic failure above. [Capacity of adaptive spin observations, CR sections 3–5](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/capacity-record-batch-08.md) already handles actual raw spins at predictably chosen locations, an independent random seed, and arbitrary stopping with finite expected query count. For a compact smooth nonnegative probe \(M_i=S(a_i)\) of width \(s_i\) and bounded mass, \(\gamma_i=\chi_{\lfloor s_i\rfloor}/s_i^3\) satisfies the uniform absolute response bound \(\sup_y \sum_x a_i(x)G(x-y)\lesssim \gamma_i\) (CR22, including translated probes). For nonzero fixed shapes positive on a cube, \(\operatorname{Var}M_i\asymp\gamma_i\). The best nonlinear predictor of \(M_i\) from such a record of \(k\) expected queries explains at most \(O(k\gamma_i)\) of its variance. In particular \(k=o(s_i)\) is insufficient by the infrared upper bound; this point concerns arbitrary nonlinear predictors of the actual magnetic probe, not only the linear map SP6.

For the even product \(U_{ij}=M_iM_j/\sqrt{\gamma_i\gamma_j}\), the same observation experiment gives
\[
 \operatorname{Var}\big(\mathbb E[U_{ij}\mid\mathscr F]\big)
 \le C\,\eta_{ij}\log(e/\eta_{ij}),\qquad
 \eta_{ij}=k(\gamma_i+\gamma_j)\le1/2.
\tag{13}
\]
Here \(\mathscr F\) is the entire transcript, including any external independent query seed. To see this, use a scaled coordinatewise-Lipschitz test as in [the deterministic boundary reveal proof](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/boundary-reveal-bound.md#nonlinear-observable), now successively conditional on each realized history. That history pins only its recorded spins; the next queried location is already determined by the history, so selecting it supplies no additional conditioning. For a test Lipschitz with constants \(L_i,L_j\) in the coordinates \(M_i/\sqrt{\gamma_i},M_j/\sqrt{\gamma_j}\), couple the two actual pin extensions monotonically. The DSS one-pin influence comparison and CR22 bound the half-difference of the two conditional means by \(C(L_i\sqrt{\gamma_i}+L_j\sqrt{\gamma_j})\). The increment is this slope times the centered new spin, just as in the deterministic reveal argument. Its conditional variance is at most the squared slope. Summing the orthogonal stopped Doob increments, including the zero increments after stopping, gives an upper bound \(Ck(L_i^2\gamma_i+L_j^2\gamma_j)\); convergence follows by square integrability, conditioning first on the independent seed. This argument never divides by the probability of a whole transcript.

Clip each normalized coordinate to \([-L,L]\) and multiply to approximate \(U_{ij}\). The clipped product has both Lipschitz coefficients \(L\). Uniform subGaussian tails of the normalized magnetic sources follow from the original pairing bound for the nonnegative sources and \(\operatorname{Var}M_i\lesssim\gamma_i\). Thus the squared \(L^2\) error from clipping is \(O(e^{-c L^2})\), by Cauchy–Schwarz with a uniform higher moment and the union tail. Conditional expectation contracts \(L^2\), and choosing \(L^2\asymp \log(1/\eta_{ij})\) proves (13).

At fixed positive OPE ratio on the unconditional SQ subsequence, \(\gamma_i\lesssim_\rho h_R\) and \(W\asymp h_R^2\). Therefore replacing both centered pair products by their conditional expectations on one such raw record with \(k h_R\to0\) leaves their predicted covariance \(o(W)\), by (13) and Cauchy–Schwarz in the transcript. This is **erasure**, not a preserved deficit: it also prevents such a record from preserving a nonzero Wick-sized even response on the positive Coulomb branch. It is a restriction on reconstructing the two actual even variables from predictable raw point records, not on predicting a known deterministic covariance or on recording coarse real-valued block magnetizations.

## 7. Face-tile compression of the same two-scale OPE readout

There is a many-spin compression between the full microscopic harmonic-grid record and raw point queries. Retain the actual unweighted magnetization of each square tile on the grid planes. The comparison is for deterministic smooth probes; no claim is made that this record specifies the whole coarse action or its conditional kernel. The neutral face-flow estimate behind the construction already occurs in [the boundary-mode theorem, BM5–BM10](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-boundary-mode.md) for a single cube's faces. The additions here are the incoming harmonic-flux envelope on the union of planes, a joint flow realization across the complete grid, and its two-scale crossed application.

Let the harmonic plane spacing be \(b\), and tile each plane of each orientation into squares of integer side \(1\le\ell\le b\). For a nonnegative finitely supported coefficient array \(a\), split \(\mathcal R_b a=\sum_{i=1}^3 w^{(i)}\), with \(w^{(i)}\) on planes normal to \(e_i\). Assign any original coefficient on a union-of-planes intersection to one of the incident plane orientations, once. The harmonic flux from interior sites can hit only the relative interior of one plane face at its first nearest-neighbor step to the grid: starting in the open cell, a single step changes only one coordinate. Equivalently, inside each cell \(u\) solves \(\mathscr Lu=a\) with Dirichlet grid value zero, and the outgoing boundary flux is a sum of at most two adjacent \(u\) values per orientation. The one-coordinate barrier
\[
 u(x)\le \|a\|_\infty x_i(b-x_i)/2
\]
in cell coordinates (the discrete Laplacian of the quadratic factor is one and its boundary values are nonnegative) gives \(u(x)\le Cb\|a\|_\infty\) next to an \(i\)-face. Positivity and preservation of total mass therefore imply
\[
 \sum_i\|w^{(i)}\|_2^2\le
 \big(\max_i\|w^{(i)}\|_\infty\big)
 \sum_i\|w^{(i)}\|_1
 \le Cb\|a\|_\infty\|a\|_1 .
\tag{14}
\]
For the tile average projection \(P_\ell^{(i)}\) in each two-dimensional plane, replace \(w^{(i)}\) by \(P_\ell^{(i)}w^{(i)}\). Overlapping orientation tiles may now use the same intersection spin in two or three separate summaries; these are occurrences of the **same actual spin**, not independent replicas. The sum of projected arrays remains nonnegative and mass-preserving.

Here is a direct check of the signed error budget, including all intersections. For a residual \(\delta\) with zero sum on a single \(\ell\times\ell\) tile, start at its own plane and take a prism of thickness \(\ell\) in the \(+e_i\) direction. Along each disjoint column send the mass \(\delta\) into \(\ell\) equal masses \(\delta/\ell\), keeping the first share on the plane. The column flux at any step is at most the modulus of its original mass; total energy is at most \(\ell\|\delta\|_2^2\). On each of the \(\ell\) parallel layers, solve the two-dimensional tile Neumann Laplacian with zero-mean source \(\delta/\ell\). Its first positive eigenvalue is at least \(c\ell^{-2}\), by the product cosine modes; thus the sum of their energies is at most \(C\ell\|\delta\|_2^2\). Their divergence restores the mass removed by the columns (with signs fixed so the total divergence is precisely \(\delta\) on the plane). The prism uses no edges leaving a tangential tile, and prisms from different planes of the same orientation have disjoint edge sets because \(\ell\le b\) and the last layer is at distance \(\ell-1\). Thus orientation-by-orientation the energies sum. Edge overlap between different orientations costs at most a factor three by \((F_1+F_2+F_3)^2\le 3\sum_iF_i^2\); no separate corner or codimension-two source is omitted. For \(\ell=1\) the residual is zero.

Apply the original-state signed gradient-flow Gaussian domination SP2 to the sum of these finite edge flows. The film is just a deterministic construction of the flow; no finite-volume Ising law or artificial boundary field is introduced. For actual spins, if \(\widetilde X(a)=S(\sum_i P_\ell^{(i)}w^{(i)})\),
\[
 \|S(\mathcal R_ba)-\widetilde X(a)\|_4
 \le C\left(\ell\sum_i\|(I-P_\ell^{(i)})w^{(i)}\|_2^2\right)^{1/2}
 \le C\sqrt{b\ell\,\|a\|_\infty\|a\|_1}.
\tag{15}
\]
The first term is a joint Laplace estimate before taking its fourth moment; one must not sum absolute per-tile fourth-root errors. Combining it with HG12, for a source of radius \(s\), mass \(O(1)\) and \(\|a\|_\infty=O(s^{-3})\), gives
\[
 \|S(a)-\widetilde X(a)\|_4
 \le C(b+\sqrt{b\ell})s^{-3/2}.
\tag{16}
\]
The formula covers the signed difference even though both endpoint coefficient arrays in the crossed comparison are nonnegative.

Now apply (12) with (16), using the original variance and crossed-covariance envelopes and leaving the four positions and the far readout fixed. On SQ radii the error in the normalized deficit is at most \(C(b+\sqrt{b\ell})/(r^{3/2}\sqrt{h_R})\) when this bound is small: the far-leg terms are smaller by \((r/R)^{3/4}\). In particular the rate is bounded by \(C(b+\sqrt{b\ell})R^{3/4}/r^{3/2}\). On the positive Coulomb branch the error is at most \(C(b+\sqrt{b\ell})\sqrt R/r^{3/2}\), with the far-leg terms smaller by \(r/R\). The estimates are uniform in a bounded set of source translations and regular smooth shapes, including both close scales \(r,2r\) at the **same** far readout. Thus their OPE deficits' difference is preserved to the sum of the two displayed errors, by the very same score law on a common set of grid tile variables. No comparison between the resulting two different quadratic coefficient tensors, or sign for the difference, follows.

A probe originally supported on a radius-\(s\) ball uses at most
\[
 O\!\left((1+s/b)(1+s/\ell)^2\right)
\]
actual tile averages, because harmonic transport moves only across a cell and subsequent coefficient averaging only inside its tile. For all probes in a compact \(O(R)\) observation window the common record has this count with \(s=R\). With \(r=\rho R\), \(b=\ell=\lfloor\epsilon R\rfloor\) in the Coulomb case, this is \(O(\epsilon^{-3})\) real summaries independent of \(R\), and the normalized error is \(O(\epsilon/\rho^{3/2})\). Each summary still averages \(O((\epsilon R)^2)\) original, correlated spins; the summaries' complete joint law may depend on \(R\) and is not a fixed-alphabet or independent-cell RG law. On the unconditional SQ sequence, for a fixed positive ratio and target accuracy \(\epsilon\), one may instead take \(b=\ell\) of order a sufficiently small constant times \(\epsilon r^{3/2}\sqrt{h_R}\) and no larger than \(r\); the resulting number of real summaries is \(O_\rho(\epsilon^{-3}(Rh_R)^{-3/2})\), allowing \(O_\rho(\epsilon^{-3}R^{3/4})\) by SQ's lower envelope. A bounded number at this accuracy is not paid unconditionally when \(Rh_R\to0\). This is a finite family of scale-sensitive measurements on one actual surface record, not attenuation or a proof of an interacting fixed point.

## 8. A signed sibling comparison and where its scale energy escapes

Here the far readout is **one fixed nonnegative magnetic source \(M_R\), used twice**. This applies, for example, to an actual far face-block average or a smooth bulk probe. It is not asserted for two distinct far sources with a summed crossed normalization: for that case the two crossed gains of a near block need not be proportional, so the unit-response normalization below no longer makes both mixed Wick terms identical.

For a nonnegative near source \(X\), let \(F_X=\mu(XM_R)>0\), and let \(U_X=X/F_X\), so \(\mu(U_XM_R)=1\). In the real DSS Hilbert space with form \(Q(U,V)=-\kappa_4(U,V,M_R,M_R)\), write \(w_X\) for the class of \(U_X\) with inner product \(Q/2\), and put \(D_X=\|w_X\|^2\). For positive sources the entries obey \(0\le \langle w_X,w_Y\rangle\le1\), because GKS, Lebowitz, and the exact common crossed Wick normalization give
\[
 C(X,Y):=\frac{\operatorname{Cov}(U_XU_Y,M_R^2)}2
       =1-\langle w_X,w_Y\rangle\in[0,1].
\tag{17}
\]
For two children \(X_i,X_j\) of a larger source the signed comparison is exactly
\[
 C(X_i,X_j)-\frac{C(X_i,X_i)+C(X_j,X_j)}2
     =\frac12\|w_{X_i}-w_{X_j}\|^2
     =\frac14 Q(U_{X_i}-U_{X_j},U_{X_i}-U_{X_j})\ge0.
\tag{18}
\]
Thus switching from same-child square to cross-sibling pair has a sign for these normalized tests with the **same far readout**. This is not a comparison between arbitrary centered four-point configurations at prescribed distances \(r,2r\). Even in adjacent sibling tiles, individual sites can be close to their common boundary.

For a parent that is a sum \(X_{\rm p}=\sum_i X_i\) of disjoint occurrences of nonnegative coefficients, set \(\omega_i=F_{X_i}/F_{X_{\rm p}}\). When a coarse face record uses occurrence weights, sum them with their multiplicity in the physical array, without identifying them as distinct spins. The form is linear in the sources, so \(w_{\rm p}=\sum_i\omega_iw_i\) and
\[
 E_{\rm p}:=\sum_i\omega_iD_i-D_{\rm p}
            =\frac12\sum_{i,j}\omega_i\omega_j\|w_i-w_j\|^2\ge0 .
\tag{19}
\]
The normalized **parent averaged pair** is \(C(X_{\rm p},X_{\rm p})=\sum_{i,j}\omega_i\omega_j C(X_i,X_j)\); it includes the cases \(i=j\). Only the distinct terms form a cross-sibling average. Eq. (18) compares that cross average to the same-child responses with the corresponding induced marginals; it does not identify it with the parent average. The exact identity (19) is a within-parent signed Haar energy, not a statement that every refinement-local diagonal loss contributes at fixed physical scale.

For a quantitative test of its usefulness, take a full dyadic lattice cube \(A_R\) of side \(L_R^{\rm box}\asymp R\) in one strict half-space, at normal depth at least \(aR\), and a fixed smooth nonnegative far source \(M_R\) supported in the other strict half-space, also at depth at least \(aR\). Both supports have bounded diameter after \(R^{-1}\) rescaling, all crossed distances are comparable to \(R\), and \(M_R\) has total mass bounded above and below by positive constants. Let \(X_{\rm root}\) be the uniform unit-mass near average on \(A_R\). A child source inherits the **actual parent coefficients** in its dyadic subcell, rather than rescaling the coefficient mass before defining the parent. Put
\[
 p_x=\frac{a_{\rm root}(x)\mu(\sigma_xM_R)}{F_{X_{\rm root}}},
 \qquad p(\tau)=\sum_{x\in\tau}p_x,\qquad
 \overline D_s=\sum_{\tau:\,\mathrm{side}(\tau)=s}p(\tau)D_{X_\tau}.
\]
A positive plateau would give the same argument only if the partitioned source has weights between fixed multiples of \(R^{-3}\) throughout the partitioned cube; mere positivity somewhere without that cell-mass condition is insufficient. Suppose the crossed spin responses \(\mu(\sigma_x M_R)\) are uniformly comparable across \(A_R\), as on SQ radii for the indicated bounded separation geometry, or on the positive Coulomb branch at all large radii. Then \(p_x\asymp R^{-3}\) and \(p(\tau)\asymp(s/R)^3\) uniformly across full cells. Writing \(K_{xy}=Q(\sigma_x,\sigma_y)/(2\mu(\sigma_xM_R)\mu(\sigma_yM_R))\in[0,1]\), the true hierarchy obeys
\[
 \begin{split}
 \overline D_s-\overline D_{2s}
   &=\sum_{\tau:\,\mathrm{side}(\tau)=2s}p(\tau)E_\tau,\qquad
      \overline D_1=1,\\
 \overline D_s
   &=\sum_{\tau:\,\mathrm{side}(\tau)=s}
       \frac1{p(\tau)}\sum_{x,y\in\tau}p_xp_yK_{xy}
       \le C(R/s)^3D_{\rm root},
 \qquad D_{\rm root}=\sum_{x,y\in A_R}p_xp_yK_{xy}.
 \end{split}
\tag{20}
\]
The upper bound uses all entries nonnegative. The exact singleton identity is the repeated-site cumulant formula \(Q(\sigma_x,\sigma_x)=2\mu(\sigma_xM_R)^2\). In particular \(D_{\rm root}\ge\sum_xp_x^2\gtrsim R^{-3}\). Total accumulated Haar energy is \(1-D_{\rm root}\).

Two conclusions identify the remaining scale condition.

1. A positive lower bound on one averaged Haar term at fixed \(s/R>0\), or on any fixed finite collection of relative-scale terms, forces \(D_{\rm root}\gtrsim1\) by (20). It would be enough to bound the total unresolved fine-scale energy \(\sum_{s<s_0}(\overline D_s-\overline D_{2s})=1-\overline D_{s_0}\) away from one at some fixed relative \(s_0/R\). Merely showing that the terms are nonnegative does not do so. Also, at fixed ratio, a positive \(\overline D_s\) cannot be a zero-separation artifact: within every subcell its points at distance \(<\delta s\) have total pair weight \(O(\delta^3)+O(s^{-3})\), since \(K\le1\) and the cell-conditioned weights are \(O(s^{-3})\). Removing that near diagonal and using \(K\ge0\) retains a positive deficit for separated near pairs. For ordinary bulk smears, \(D_{\rm root}\gtrsim1\) at SQ radii already gives the original Binder floor by putting the near and far supports under one smooth nonnegative macroscopic envelope. Nonnegative \(-U_4\) compares the mixed numerator to that envelope's fourth defect, and both crossed gains and its variance are comparable to \(h_R\) at those radii.
2. On the hypothetical branch \(A_c>0\), \(D_{\rm root}\to0\) by the actual classical Gaussian field theorem, so every fixed-relative-scale term goes to zero by (20), although total energy tends to one. The use of a box indicator is permitted by smooth approximation: on a boundary layer of relative width \(\delta\), the scaled Coulomb upper bound controls the \(L^2\) error by \(C\delta\) in squared norm, and the positive-source moment envelope upgrades approximation to each needed moment. At small scales, §2 and reflected Cauchy–Schwarz give a stronger actual constraint: for a unit-mass child \(Y_\tau\) of side \(s\), the squared source has absolute quadratic coefficient mass \(O(1)\) and displacements at most \(Cs\). The \(\theta\)-norms of its centered square and the reflected far centered square are at most \(CR^{-1}(e^{Cs}\varepsilon_a(R))^{1/2}\) and \(CR^{-1}\), respectively, so by (17)
\[
 1-\overline D_s\le C(e^{Cs}\varepsilon_a(R))^{1/2}.
\tag{21}
\]
Here \(\mu(Y_\tau M_R)\gtrsim1/R\) uniformly is where the positive Coulomb branch is used. Pick a dyadic \(s_-\to\infty\) small enough for \(e^{Cs_-}\varepsilon_a(R)\to0\), and pick a dyadic \(s_+\asymp R D_{\rm root}^{\alpha}\), \(0<\alpha<1/3\). The repeated-site lower bound ensures \(s_+\to\infty\); it is \(o(R)\) and \(\overline D_{s_+}\lesssim D_{\rm root}^{1-3\alpha}\to0\). We can also impose \(s_-\le s_+/4\) by reducing its growth. Thus on this branch the complete signed transition energy is concentrated, up to \(o(1)\), in the mesoscopic interval between \(s_-\) and \(s_+\), with both boundaries diverging and the upper boundary's relative size going to zero. This is a precise obstruction to obtaining an order-one scale gap from the sign (18) alone, not a proof that this branch actually occurs.

The same comparison (18)–(19) holds for nested actual face-tile readouts at finite lattice size. On the positive Coulomb branch their fixed-ratio term also goes to zero: the [known plane-trace approximation](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/coulomb-plane-trace.md#trace-passage) applies with \(G(x)\lesssim (1+|x|)^{-1}\), \(\chi_R\asymp R^2\), and the classical Gaussian law. For a finite set of macroscopic tiles or orientations, thicken each plane in its own normal direction at fixed small relative width and then send that width to zero. The variance estimates are individual plane-versus-slab comparisons; mixed moments follow by \(L^2\) approximation and uniform higher moments. Tile indicators are approximated by smooth tangential sources using the integrable two-dimensional kernel \(|z-w|^{-1}\); the same diagonal bound handles planes at converging normal offsets. No independence of tiles is needed. Thus actual coarse many-spin readouts and the exact sibling sign are compatible with a vanishing fixed-ratio gap. To obtain strict attenuation one needs a new upper bound on the unresolved near-diagonal energy in conclusion 1, not just better representation of the same far-normalized pair.

## 9. Averaging translations gives an exact signed spectrum, but no fixed-ratio mass

Keep the physical near cube \(A_R\) of side \(L\asymp R\), opposite probe \(M_R\), and crossed geometry of §8. For each physical \(x\in A_R\), let \(v_x\) be the DSS vector of the single normalized spin \(\sigma_x/F_x\), \(F_x=\mu(\sigma_xM_R)>0\), in the Hilbert form \(Q/2\). Then \(\|v_x\|=1\), and \(K_{xy}:=\langle v_x,v_y\rangle\in[0,1]\) as in (20). The following construction is in the original infinite-volume measure; the finite discrete torus is merely a labeling of these vectors.

On each coordinate extend the indices \(0,\ldots,L-1\) by even folding into \(0,\ldots,2L-1\), with \(\pi(j)=j\) for \(j<L\) and \(\pi(j)=2L-1-j\) otherwise, periodically. In three dimensions use the coordinate product and write \(u_z=v_{\pi(z)}\), \(z\in\mathbb T=(\mathbb Z/(2L)\mathbb Z)^3\), translated to the actual cube. Every physical vector appears exactly eight times; any cyclic nearest-neighbor step maps to an actual physical internal edge or to the same physical site, including across both folding seams. In particular no physical long jump was glued in. Let \(N=|\mathbb T|\), use frequencies \(\xi\in (2\pi/(2L))\mathbb Z^3\) represented in \([-\pi,\pi)^3\), and define the probability weights
\[
 \widehat u(\xi)=N^{-1}\sum_z u_z e^{-i\xi\cdot z},\qquad
 p(\xi)=\|\widehat u(\xi)\|^2,\qquad
 D_*=\left\|L^{-3}\sum_{x\in A_R}v_x\right\|^2 .
\]
Parseval for the complexified Hilbert space gives \(\sum_\xi p(\xi)=1\). The nonnegative entries \(K_{xy}\) imply \(0\le p(\xi)\le p(0)=D_*\), by expanding the squared norm and taking absolute values. Thus \(p\) is a spectrum of the signed actual fourth-cumulant test, not the physical spin structure factor. \(D_*\) uses the uniform weights in this folded cube; under \(F_x\) comparability it agrees with \(D_{\rm root}\) of §8 up to fixed multiplicative constants by entrywise nonnegativity.

Let \(\mathcal A_s\) be the average over every starting point \(z\) of the squared DSS norm of the normalized window with vertices \(z+[0,s-1]^3\), folded into \(A_R\):
\[
 \mathcal A_s=N^{-1}\sum_z
      \left\|s^{-3}\sum_{y\in[0,s-1]^3}u_{z+y}\right\|^2
      =\sum_\xi p(\xi)|B_s(\xi)|^2,\qquad
 B_s(\xi)=\prod_{j=1}^3 s^{-1}\sum_{a=0}^{s-1}e^{ia\xi_j}.
\tag{22}
\]
Each summand corresponds precisely to the actual near linear source \(s^{-3}\sum_y\sigma_{\pi(z+y)}/F_{\pi(z+y)}\), with crossed response one to the *same* \(M_R\), and keeps repetitions as coefficients. If \(s\) divides \(2L\), this is also the average over translations of the block-square intensity for the partition into cubes of side \(s\). In particular for dyadic \(L\) these are genuine nested averaged partitions from singletons to the whole folded cube. Cubic lattice rotations and reflections preserve the multiplier's squared modulus, so averaging over those allowed rotations gives no additional frequency factor. Arbitrary continuous rotations are not operations on the specified lattice cells.

For \(2s\le2L\), the sign and its whole scale dependence are exact:
\[
 \mathcal A_s-\mathcal A_{2s}
   =\sum_\xi p(\xi)|B_s(\xi)|^2
                \left[1-\prod_{j=1}^3\cos^2(s\xi_j/2)\right]\ge0,
 \qquad \mathcal A_1=1,\quad \mathcal A_{2L}=D_* .
\tag{23}
\]
The \(|B_s|^2\) term is a product of the usual one-dimensional squared Dirichlet averages, not a heat-kernel approximation. To control its unresolved tail, put
\[
 \mathcal E=L^{-3}\sum_{\substack{\{x,y\}\subset A_R\\x\sim y}}
                      \|v_x-v_y\|^2
   =\sum_\xi p(\xi)\left(4\sum_{j=1}^3\sin^2(\xi_j/2)\right).
\tag{24}
\]
For the equality, count the \(+e_j\) oriented edges of the folded torus; every internal physical unoriented edge appears exactly eight times in the sum over its normal coordinate direction and the other two coordinates. The seams contribute zero. For distinct neighboring spins the integrand satisfies the exact far-readout identity
\[
 \|v_x-v_y\|^2=
 \frac{\operatorname{Cov}(\sigma_x\sigma_y,M_R^2)}{F_xF_y}.
\]
Use reflection Cauchy–Schwarz across the plane between the supports as in (21). The centered bond's reflected norm is at most \(CR^{-1}\sqrt{\varepsilon_a(R)}\) by the actual pointwise energy decay, while the reflected far square has norm at most \(C h_R\) whenever its self-reflected crossed two-point functions and the near-to-far functions are comparable to \(h_R\). This holds on the stated SQ geometry if its bounded support diameters are chosen inside the SQ record envelope; it holds on the positive Coulomb branch with \(h_R\asymp R^{-1}\). Thus
\[
 \mathcal E\le C\min\{1,\sqrt{\varepsilon_a(R)}/(Rh_R)\}.
\tag{25}
\]
In particular \(\mathcal E=o(1)\) on \(A_c>0\), with the quantitative bound \(C\sqrt{\varepsilon_a(R)}\). It is **not** inferred to tend to zero on all unconditional SQ sequences, where \(Rh_R\) can be small. The finite-cube heat-kernel tradeoff in [the earlier Gram response](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/gram-response.md#finite-cube-estimate) is an antecedent for pointwise-energy arguments; (22)–(24) identify the exact different physical-size averaged partition and its signed bandpass.

For \(0<t\le\pi\), counting torus frequencies and applying (24) give the complementary bounds
\[
 \sum_{|\xi|_\infty\le t}p(\xi)\le C D_*(1+Lt)^3,\qquad
 \sum_{|\xi|_\infty>t}p(\xi)\le C\mathcal E/t^2 .
\tag{26}
\]
Choosing \(t\) a sufficiently large multiple of \(\sqrt{\mathcal E}\) when this is small recovers the order \(D_*\gtrsim(1+L\sqrt{\mathcal E})^{-3}\) of the earlier heat-kernel uncertainty estimate; this optimization does not give a positive constant. Also
\[
 1-\mathcal A_s\le C s^2\mathcal E,\qquad
 \mathcal A_s\le D_*(2L/s)^3\quad(1\le s\le2L).
\tag{27}
\]
The lower-retention estimate uses \(1-|B_s|^2\le Cs^2\sum_j\sin^2(\xi_j/2)\), by writing each one-dimensional squared average as the mean of \(\cos((a-b)\xi_j)\) and using the telescoping bound for \(|1-e^{i(a-b)\xi_j}|\); the upper bound uses \(p(\xi)\le D_*\) and the exact squared window Parseval sum \(\sum_\xi|B_s(\xi)|^2=N/s^3\). On the positive Coulomb branch (27) permits averaged thin widths with \(s^2\sqrt{\varepsilon_a(R)}\to0\), a power of the actual decay modulus instead of the logarithmic construction in (21). This is an averaged rather than a uniform-in-cell statement.

On the hypothetical positive Coulomb branch \(D_*\to0\) by the same actual Gaussian theorem as in §8: \(F_x\asymp R^{-1}\) uniformly and hence \(D_*\lesssim D_{\rm root}\). Then (26) excludes any positive mass at \(O(R^{-1})\) frequencies; (25)–(26) also exclude any mass at fixed nonzero lattice frequencies. For example \(t_-=(L D_*^\alpha)^{-1}\), \(0<\alpha<1/3\), and \(t_+=\mathcal E^\zeta\), \(0<\zeta<1/2\), leave \(1-o(1)\) mass in \(t_-<|\xi|_\infty\le t_+\); here \(Lt_-\to\infty\), \(t_+\to0\), and \(D_*\gtrsim L^{-3}\) by the diagonal. Both errors in (26) vanish. Thus (23) at every fixed \(s/R>0\) still tends to zero by (27), even after all translations and cubic rotations, while its telescoped total tends to one. A genuinely new signed spectral lower bound putting mass at \(O(1/R)\), or ruling out concentration at intermediate frequencies, would be needed to turn this averaging step into attenuation. No auxiliary spin countermodel is used in this test.

## 10. What the remote DSS anchor controls in the signed band

Keep the folded near cube of §9 and write the common far readout \(M_R=\sum_a w_a\sigma_a\), \(w_a\ge0\), finite. Set \(Q(a,b,x,y)=-\kappa_4(\sigma_a,\sigma_b,\sigma_x,\sigma_y)\) and \(F_x=\sum_a w_aG(a-x)\). Before summing the far marks, put \(g_{ab}(x)=\sqrt{G(a-x)G(b-x)}\) and let \(v_x^{ab}\) be the unit vector of the fixed-\((a,b)\) DSS matrix, with inner product \(K_{ab}(x,y)=Q(a,b,x,y)/(2g_{ab}(x)g_{ab}(y))\). Positivity of all entries and positive semidefiniteness apply to this original slice, including repeated labels. A direct-sum realization of exactly the shared-\(M_R^2\) Gram of §9 is
\[
 v_x=\bigoplus_{a,b}\sqrt{w_aw_b}\frac{g_{ab}(x)}{F_x}v_x^{ab}.
\]
Indeed \(\sum_{a,b}w_aw_b g_{ab}(x)^2=F_x^2\), and the mixed inner product is the normalized contraction in (20). The direct sum is important: one cannot insert a common anchor *after* summing far marks and still use separately chosen \(z(a,b)\).

For each pair \((a,b)\) choose one \(z=z(a,b)\) common to all near points, and define the nonnegative anchor profile
\[
 H_{ab,z}(x)=\frac{Q(a,b,x,z)}{2F_xg_{ab}(z)}
        =\frac{g_{ab}(x)}{F_x}\langle v_x^{ab},v_z^{ab}\rangle.
\]
Fourier hats here use precisely the fold and the average \(N^{-1}\sum\) of (22). Projecting the complexified Fourier vector of each slice onto the unit real direction \(v_z^{ab}\) proves the genuine signed inequality
\[
 p(\xi)\ \ge\ \sum_{a,b}w_aw_b\,|\widehat H_{ab,z}(\xi)|^2 .
\tag{28}
\]
At zero frequency this is the fixed far-mark square of the [original remote-anchor argument](ope-heat.md#多源对称性的检验), now with uniform near weights and an explicit \(F_x^{-1}\) factor. If \(F_x\asymp h_R\) across the near cube it has the same positivity and fixed-relative geometry as the mixed near-window test with unit mass near source. The exact switch representation is
\[
 H_{ab,z}(x)=\frac{G(a-x)}{F_x}
 \sqrt{\frac{G(b-z)}{G(a-z)}}\
 \mathbb P^{ax,bz}(\text{\(a,b\) connect in the native union})
\]
for distinct source positions. For fixed \(R\), the source sets are finite. One can choose a common far sequence for each \((a,b)\), use the fixed-window IIC transfer and covariance ratio from the earlier argument, and then increase the finite window. The finite native-to-augmented meeting/capacity estimate is still only a **pointwise nonnegative lower bound** at the level of this profile. It may be summed at \(\xi=0\); inserting it under a signed Fourier sum at \(\xi\ne0\) need not give a lower bound for the modulus.

There is a sharp limitation of the **one-anchor certificate** on any fixed macroscopic band. Since \(H_{ab,z}\ge0\), \(|\widehat H_{ab,z}(\xi)|\le\widehat H_{ab,z}(0)\). Even if \(z(a,b,\xi)\) is selected anew for each frequency, the total right side of (28) over \(|\xi|\le C/R\) is at most a constant depending on \(C\) times
\[
 \mathcal B_0:=\sum_{a,b}w_aw_b\sup_z \widehat H_{ab,z}(0)^2\le D_*.
\tag{29}
\]
The last inequality follows from (28) at \(\xi=0\), optimizing \(z\) separately in each of the finitely many far-mark summands; the lattice supremum can be approached. Conversely a band including zero admits \(\mathcal B_0\) as its zero-mode lower certificate. Thus for this specific projection method a low-band lower bound containing zero is equivalent, up to the finite frequency count, to the old positive anchor test; restricting the band to nonzero modes can only lose that lower guarantee. This is not an equivalence between the actual spectrum and the capacity of a particular random-current subcomponent.

The actual local regularity of the normalized hit direction falls short of a fixed-relative comparison. On the positive Coulomb branch take near sites \(x,y\) adjacent on one side of the mirror and both far marks \(a,b\) strictly on the other, with the same positive-depth, comparable distance geometry as §8. Cross arithmetic–geometric mean gives
\[
 \|v_x^{ab}-v_y^{ab}\|^2
 \le \frac{\operatorname{Cov}(\sigma_x\sigma_y,\sigma_a\sigma_b)}
                 {g_{ab}(x)g_{ab}(y)}
 \le C\sqrt{\varepsilon_a(R)} .
\tag{30}
\]
In the first inequality the excess of the crossed Wick sum over its geometric two-term bound is subtracted, not added. In the second use reflected Cauchy–Schwarz: the near bond has reflected norm \(O(R^{-1}\sqrt{\varepsilon_a(R)})\), while the far actual pair (even when its internal length is bounded) has reflected norm \(O(R^{-1})\) by Lebowitz and the geometry. The denominator is comparable to \(R^{-2}\). In particular the unit-profile variation across \(r\) near lattice steps is at most \(C r\,\varepsilon_a(R)^{1/4}\), uniformly in the anchor \(z\), by Hilbert-space Cauchy–Schwarz and the triangle inequality. The prefactor \(g_{ab}(x)/F_x\) in \(H\) is bounded and, by the uniform Coulomb asymptotic and fixed separation geometry, varies by at most \(C r/R+o(1)\) there. So this gives a genuine conditional comparison over \(r=o(\varepsilon_a(R)^{-1/4})\) (and \(r=o(R)\)), not an order-one signed contrast or a small error at fixed \(r/R\). It makes no upper estimate on the Fourier modulus of a *difference of two independently chosen random currents*. Only comparisons of actual anchored Gram profiles are involved.

Several anchors replace the scalar projection in (28) by \(b(\xi)^*K_Z^\dagger b(\xi)\) on each far-mark slice, where \(K_Z\) is their unit Gram matrix and \(b(\xi)\) is the vector of their anchor Fourier coefficients. There is no uniformly conditioned multiple-anchor inversion in the simplest genuine remote geometry. For fixed \(R,a,b\), let two anchors \(z,z'\) tend to infinity at comparable distances \(T\) in the same axial half-cone with depths comparable to \(T\). Place a coordinate mirror between the finite pair and both anchors at distance comparable to \(T\) from each side. The fixed-local-even little-o from [the actual fusion theorem](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/local-even-fusion.md#decay-for-every-fixed-local-even-observable) gives \(o(T^{-1})\) for the near pair's reflected norm; Lebowitz gives \(O(T^{-1})\) for the far pair's, even if \(z,z'\) have a fixed relative separation. The comparison uses reflection of whole support for each pair. On \(A_c>0\) their crossed Wick sum is \(2g_{ab}(z)g_{ab}(z')(1+o(1))\), since \(a,b\) are held fixed before the remote limit. Hence \(K_{ab}(z,z')\to1\). Their contrast direction has Gram eigenvalue \(1-K_{ab}(z,z')\to0\), so a multi-anchor gain would have to control the Fourier projection of contrasts at exactly this vanishing normalization, not just collect many ordinary positive hit bounds. This proof makes no claim for anchors at unrelated remote scales or for a whole remote shell after taking \(R\) large.

In particular, on the actual hypothetical Coulomb branch (29) gives \(\mathcal B_0\to0\). Fixed-window finite-native–IIC lower bounds can therefore not put order-one mass into this one-anchor band without a contradiction to that branch. No fixed-relative native capacity lower bound has been added. The precise new alternative would be a normalized signed contrast among several remote anchors or a direct positive mass estimate not passing through one anchor; local comparison (30) does not pay either.

## 11. Adjacent axial anchors: a signed numerator gain, with a separate thermal denominator

Continued in [Adjacent axial anchors: a signed numerator gain, with a separate thermal denominator](remote-anchor-contrast.md).
