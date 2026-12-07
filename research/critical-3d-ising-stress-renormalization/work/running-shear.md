# A running traceless shear with the same magnetic contact

Use the notation and finite-lattice fluxes of the [all-scale insertion](all-scale-insertion.md). Use the cubical-reflection estimate for the centered pair response to a product $\mathcal F$ of any fixed number of smooth magnetic probes
$$
\sup_{|v|\asymp b,x}\left|\langle P_v(x) \mathcal F\rangle-
                  \langle P_{Ov}(x) \mathcal F\rangle\right|
       \le C u_R^2 b/R                                                     \tag{1}
$$
for cubic signed permutations $O$, with $x$ in a fixed macroscopic compact. Only (1) below pertains to angular cancellation. The contact and remainder bounds through the anchored-kernel formula hold at every fixed magnetic order.

Fix $b=\lfloor R^{3/4}\rfloor$, $q_R=q Rb/\chi_R$, $\alpha_R=(q_R-q)/\lambda_D$ and $S_R=P_*+\alpha_R\Delta D$. Normalize by the same $\bar w_*$ throughout. Both $(1+|\alpha_R|)\chi_R/b^3=O(\chi_R/b^3+R/b^2)=o(1)$ and $(1+|\alpha_R|)\chi_R/b^4=o(1)$. Thus all short-range fluxes and the entire $\Delta^2$ flux still vanish in arbitrary smooth mixed tests. The main prefactor now equals $q_R\chi_R/b^2=qR/b$.

## Control the running term at the true contact

Exactly shift $\Delta$ onto $h d_b$ before integrating $D_x$ conditionally. Each summand after the lattice product rule has a kernel $\Delta k_b$, $\nabla k_b$ times a first difference of $h$, or $k_b$ times a second difference of $h$, with harmless fixed site shifts. None uses $\sigma_x$. Kernel sup and $\ell^1$ bounds gain $b^{-2}$, $b^{-1}/R$, or $1/R^2$, respectively, compared with $k_b$. All the covariance and collision bounds in the two-cross contact calculation therefore acquire a common factor $O(b^{-2})$. The constant part of this conditional weight gives the exact mean-weight singleton
$$
(R/A_R)\sum_{i,x}f_i(ax)\mathbb E[\Delta(h d_b)_x\prod_{j\ne i}F_j].
$$
Move $\Delta$ onto $f_i$; then shift the odd kernel onto $h\Delta f_i$. This is $O(R^{-2})$, with the same bound for the smooth first derivative of the difference profile. Since $(1+|\alpha_R|)/b^2=o(1)$ and $|\alpha_R|/R^2=o(1)$, the complete magnetic contact remains the unit-normalized one at all fixed orders, even for overlapping probes.

## Midpoint estimate for the amplified kernel

Write all flux test functions in microscopic coordinates, so their gradients of order $j$ are $O(R^{-j})$. For $U_i$, symmetrize its exact anchored expression under $(x,v)\leftrightarrow(x+v,-v)$, using $P_v(x)=P_{-v}(x+v)$. The two kernel weights $k_b(v+e_i), -k_b(v-e_i)$ are multiplied, respectively, by the averages of $g(x-e_i),g(x+v)$ and of $g(x),g(x+v-e_i)$. Both averages are centered at $X=x+(v-e_i)/2$. Each differs from $g(X)$ by $O((b/R)^2)$, and their difference is $O(b/R^2)$ by the Hessian bound because the two symmetric segments have radii differing by a unit vector. Subtracting yields total absolute coefficient error $O(R^{-2})$ per lattice site: use $\sum|k(v+e_i)-k(v-e_i)|=O(b^{-2})$ and $\sum|k|=O(b^{-1})$. Moving the center one microscopic half-step onto the true pair midpoint costs $O(1/(R b^2))$. After multiplication by $|q_R|\chi_R=O(Rb)$ both errors vanish.

For $V_i$, average each coordinate path with its image under midpoint reversal and traverse the reflected path in the original orientation. The two path multisets of bonds have the same direction weights; their bond midpoints are paired about the endpoint midpoint. Replacing site-anchored tests by bond-midpoint tests costs $O(1/R)$ times $\sum |v||\Delta k|=O(b^{-2})$. The mean of the pair of tests differs from the test at the midpoint by $O((b/R)^2)$, again producing $O(b/R+1/b)$ after amplification. This chooses the same state-independent paths for all magnetic tests. Finally the two anchored main kernels are even in $v$, so the response weighted by the endpoint-averaged test equals the test anchored at $x$ on summation. Changing the midpoint test back to the endpoint average costs $O((b/R)^2)$ times $O(R/b)$.

Radial smoothness, centered differences and the compactly supported sampled kernel (whose mass error is superpolynomial by Poisson summation) give a uniform $O(b^{-2})$ error for the rescaled main kernel $b^5[k(v+e_i)-k(v-e_i)+v_i\Delta k(v)/2]$ relative to $K_{i\nu}(v/b)$. Thus the amplified tensor representation with the original anchor has an $o(1)$ additive error for all magnetic products:
$$
\sum_{x,i,\nu} g_{i\nu}(ax)\langle T_{i\nu,R}(x)\mathcal F\rangle
    =\frac{qR}{\bar w_* b}\sum_{i,\nu}\int g_{i\nu}(x)K_{i\nu}(t)
        M_R(dx\,dt;\mathcal F)+o(1).
$$
No boundedness of the trace of the right side is asserted. Symmetrize the lattice tensor and remove its exact algebraic trace at each site. The resulting compactly supported microscopic insertion has a uniformly bounded mixed response in every fixed magnetic order by (1): the radial traceless kernel sums to zero on every cubic orbit, including the lattice samples, and the noninvariant part of $M_R$ is $O(b/R)$. The cross pairings in its two-probe response in fact contribute $o(1)$ even after amplification. At the pair midpoint their two assignments of $F,G$ have opposite first-order offset variations, so replacing both by their zero-offset values costs $O((b/R)^2)$ in units $u_R^2$. To implement the cancellation without split-site notation, use the smooth covariance profiles at the continuous midpoint (translate the external test); midpoint test anchoring and returning to the endpoint averaging cause the error already estimated. The common-midpoint term independent of $v$ still has a half-lattice-shifted $x$-sum for odd $v$; shifting this smooth Riemann sum onto the ordinary lattice costs at most $O(1/R)$ before multiplication by $R/b$.

For solenoidal displacement tests the continuum-level trace vanishes and changing the discrete gradient from $R\nabla h$ to its smooth value costs $O(1/b)$ even using the unprojected $O(R/b)$ bound. For general tests the exact score decomposition after projection includes the divergence of the removed scalar and antisymmetric pieces along with the quartic Wick residual. The antisymmetric piece is $o(1)$ against fixed smooth tests because $K$ is symmetric. This running coefficient permits a finite anisotropic response after (1); (1) alone gives no lower bound or identification with the translation contact.

## The remaining signed quantity

The [folded comparison](reflected-shear.md) gives (1), also at every fixed magnetic order. For two magnetic probes define
$$
 D_R(x,v;F,G)=\frac{R}{b\,u_R^2}\left[
   \kappa_4(\sigma_x,\sigma_{x+v},F,G)-
   \frac1{|\mathcal C|}\sum_{O\in\mathcal C}
      \kappa_4(\sigma_x,\sigma_{x+Ov},F,G)\right],
$$
where $\mathcal C$ is the signed permutation group. This is uniformly bounded for $|v|\le Cb$; the subtraction is taken under the original Gibbs measure with the unchanged probes. For a smooth compactly supported solenoidal $h$ put $H_{i\nu}=(\partial_i h_\nu+\partial_\nu h_i)/2$. Write $K^0=K-I\operatorname{tr}(K)/3$. With the same normalization and the same candidate as above, the two-source solenoidal Ward test is exactly the limiting assertion
$$
 -\frac{q}{\bar w_*}\frac1{R^3 b^3}
 \sum_{x,v,i,\nu} H_{i\nu}(ax) K^0_{i\nu}(v/b)D_R(x,v;F,G)
 \ \longrightarrow\
 \sum_\nu\big[\langle\Phi(\partial_\nu(h_\nu f))\Phi(g)\rangle+
               \langle\Phi(f)\Phi(\partial_\nu(h_\nu g))\rangle\big].
$$
The transfer from the finite flux to the left side has additive error $o(1)$. Cubic averaging drops out because $K^0$ sums to zero on every orbit. At zero momentum the unamplified angular result fixes only the leading orbit-independent value. Here it is the first *difference* with the direction average, in units $b/R$, that must be identified. Pointwise sign of the unprojected Ursell function and bounds on the total connection probability do not fix that difference. A nonzero right side for the separated relative-translation test would fix an actual shear normalization. On general displacement fields one must also control the removed scalar trace or supply another scalar candidate with its joint Ward normalization.
