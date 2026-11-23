# Local even sector and scale transfer

Status: two restricted obstructions, and a quantitative estimate in the original critical state. No fixed-ratio OPE deficit or non-Gaussianity theorem is proved. The first obstruction uses an auxiliary spin law; the second uses the actual critical measure on the hypothetical positive Coulomb branch.

## 1. A strict microscopic deficit can coexist with Gaussian self-similarity

Let \(Z\) be the stationary unit-variance massless lattice GFF in dimension three, \(g(x)=\mathbb E Z_0Z_x\), with \(g(x)\sim c/|x|\) uniformly as \(|x|\to\infty\). Consider \(S_x=\zeta_x\operatorname{sgn} Z_x\), with independent signs \(\zeta_x\) of mean \(m\in(0,1]\), independent of \(Z\). At \(m<1\), both single-spin conditional probabilities are at least \((1-m)/2\), even after observing every other spin. The sign-field GKS, pairing bound, and reflection positivity follow from the inverse-\(M\) precision and threshold arguments of the [existing binary-sign construction](https://github.com/ACACIA0047/ising-model/blob/4883f0d3/research/critical-3d-ising-conformal-limit/work/normalization-cycle-obstruction.md#binary-realization), applied to the single massless resolvent (or its decreasing-mass limit). Reflection positivity also passes to the independent sign noise and pointwise product. At zero field, adding independent sign noise preserves the even Wick upper bounds (multiply by \(m^k\) for \(k\) distinct spins, then reinsert repetitions); for two monomials indexed by sets \(A,B\), their covariance is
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
The [actual pointwise energy theorem](https://github.com/ACACIA0047/ising-model/blob/4883f0d3/research/critical-3d-ising-conformal-limit-3/work/native-critical-rate.md#pointwise-native-energy-covariance) proves \(\varepsilon_a(R)\to 0\), with no branch assumption. The [actual thin-region comparison](https://github.com/ACACIA0047/ising-model/blob/4883f0d3/research/critical-3d-ising-conformal-limit-3/work/quantitative-fusion-response.md#a-deterministic-thin-region-for-a-pair-response), eq. (10), applies to every near-stencil pair against every reflected near-stencil pair. The anchor separation is at least \(2aR\), and the deterministic pad size is \(O(L+1)\). Therefore for \(1\le L\le c_a R\), with \(c_a>0\) small fixed, the entrywise covariance is bounded by \(CR^{-2}e^{C L}\varepsilon_a(R)\). In the unrestricted stencil case all crossed distances are still at least \(2aR\), so the ordinary Lebowitz inequality and the critical Coulomb *upper bound* give \(CR^{-2}\), irrespective of \(x-y\) and the directions of the stencils. Split the signed sum at \(L\). Reflection positivity gives the triangle inequality between these two pieces, and taking absolute values entrywise within them gives
\[
 \boxed{\ R\|F_R\|_\theta\le C_aM_R\big(e^{C_a L}\varepsilon_a(R)\big)^{1/2}
                                  +C_a T_R(L).\ }
\tag{4}
\]
No average over the positions, orientation, or signs of the coefficients is assumed. One can choose \(L_R\to\infty\) with \(L_R\le\sqrt R\) and \(e^{C_a L_R}\varepsilon_a(R)\to0\); e.g. take the integer part of the minimum of \(\sqrt R\) and \((2C_a)^{-1}\log(1/\varepsilon_a(R))\), eventually, with the obvious convention at zero. In particular uniform tightness of the coefficient mass in the microscopic displacement variable, with \(M_R\) bounded, forces \(R\|F_R\|_\theta\to0\).

Compare with \(Q_{\rho,R}=m_{\rho R}(z_R)^2-\mu(m_{\rho R}(z_R)^2)\), where \(m_\ell(z)=\ell^{-3}\sum_x\eta((x-z)/\ell)\sigma_x\), \(\eta\ge0\) smooth and compact with integral one, \(z_R/R\to z\), and the whole smoothing ball lies at depth at least \(aR\). On the positive Coulomb branch \(A_c>0\), the [classical field theorem as used in the local-even result](https://github.com/ACACIA0047/ising-model/blob/4883f0d3/research/critical-3d-ising-conformal-limit-3/work/local-even-fusion.md#a-fixed-macroscopic-smoothing-width) gives convergence of fourth moments of the smooth magnetic probes at each fixed \(\rho>0\). Wick's rule hence gives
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

Let \(T=e^{-H}\) be one-step lattice normal translation in the native OS Hilbert space (the positive contraction in [main repo 3.3.3, ES1–ES2](https://github.com/ACACIA0047/ising-model/blob/4883f0d3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/even-sector-spectral-certificate.md#1-the-genuine-spin-flip-constraint)). Put \(P_R(K)=\mathbf1_{\{H\le K/R\}}\) for a fixed \(K>0\). For any even pair sum with endpoints at positive lattice depth, the translated sum \(T^{\lceil aR\rceil}F_R\) is at depth \(aR\), with exactly the same coefficient arrays up to translation. By the spectral theorem and (4),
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

Use the retained set \(S=\{x:x_1+2x_2+3x_3=0\bmod 7\}\) and the actual critical trace \(\nu\) from [periodic decimation, PD1–PD12](https://github.com/ACACIA0047/ising-model/blob/4883f0d3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/periodic-decimation.md#1-the-periodic-set-its-boundary-and-inherited-inputs). Here \(m_x=\mathbb E[\sigma_x\mid\sigma_S]\), including \(m_x=\sigma_x\) for retained \(x\). Write \(A_{ab}=\mathbb E[\sigma_a\sigma_b\mid\sigma_S]\). All expectations of trace functions below are in \(\nu\). Conditional on a retained record, the unretained ferromagnet has degree at most five, and PD6 bounds all its one-spin covariances by \(C e^{-c|x-y|_1}\), **uniformly over the retained record**. In particular,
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

Define \(W_{\rm tr}\) from the two crossed products of \(\mathbb E_\nu m_xm_y\). Suppose all four crossed distances fall in \([c_-R,c_+R]\). The adopted lower bound \(G(x)\ge c(1+|x|_\infty)^{-2}\) is recorded for the critical full-space state in [colored-cluster domain control](https://github.com/ACACIA0047/ising-model/blob/4883f0d3/research/critical-3d-ising-conformal-limit-defect/work/colored-cluster-domain-control.md), citing Duminil-Copin–Panis (1.7). Thus \(W\gtrsim R^{-4}\), and (8) gives \(|W-W_{\rm tr}|\le Ce^{-c'R}\), so \(W_{\rm tr}\ge W/2\) eventually. By \(0\le C\le W\), (8)–(9), and boundedness of the products,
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
