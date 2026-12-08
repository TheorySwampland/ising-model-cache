# The native conditional force has an irreducible volume fluctuation

Use the [actual single-site translation force](three-probe-force.md). Write \(m_p=\tanh(\beta_c\sum_{u\sim p}\sigma_u)\), \(s_p=(\sigma_p-m_p)/(1-m_p^2)\), and \(B_{p,i}=(\sigma_{p+e_i}-\sigma_{p-e_i})s_p\). Its Ward reading on velocity \(w\) uses \(G_a(w)=(2a)^{-1}\sum_{p,i}w_i(ap)B_{p,i}\). Write \(H_p=(1-\rho_p)/2\) for [the Jacobian contact](jacobian-spin-contact.md). There are constants \(0<c<C<\infty\), depending only on the original critical coupling, for which **every finite array**, with arbitrary signs and mesh dependence, satisfies
\[
 c\sum_p (|u_p|^2+t_p^2)\ \le\
 \operatorname{Var}_\mu\left(\sum_p u_p\cdot B_p+t_p H_p\right)
 \ \le\ C\sum_p (|u_p|^2+t_p^2).                                      \tag{1}
\]
In particular no oscillating choice of neighboring coefficients or simultaneous scalar mixing cancels this noise. On every magnetic tangent the three fields \(a^{3/2}\sum_p k(ap) B_{p,i}\) converge jointly to three independent Gaussian white noises of one common strictly positive intensity \(s_B\). They are independent of the entire magnetic tangent and of the scalar white noise of the Jacobian contact.

## Six local coefficients determine the lower bound

Set \(c_\beta=\cosh(2\beta_c)\), \(d_\beta=\sinh(2\beta_c)>0\). One has \(s_p=\sigma_p(1+\rho_p)/2\), and \(\rho_p=\prod_{u\sim p}(c_\beta-d_\beta\sigma_p\sigma_u)\). Multiplying the two longitudinal factors by \(r-l\), where \(r=\sigma_{p+e_i}, l=\sigma_{p-e_i}\), leaves \(r-l\): the middle term contains \((r-l)(r+l)=0\), and \((r-l)rl=-(r-l)\). Thus the degree-six part of \(B_{p,i}\) in the spin monomials is
\[
 (d_\beta^4/2)\,\sigma_p(\sigma_{p+e_i}-\sigma_{p-e_i})
             \prod_{u\sim p,\ u-p\perp e_i}\sigma_u .
\]
Each term is a star with center \(p\) and five of the six neighbors. The center is determined uniquely by its five nearest-neighbor incidences in the shape. The omitted direction determines the axis and the sign. The coefficient of each such star in \(H_p\) is \(d_\beta^5c_\beta/2\), independent of orientation. The other degree-six shape in \(H_p\) consists of all six tips without the center and has no nearest-neighbor incidence. No translate from another center contributes to any of these six stars.

For \(S=\sum_p(u_p\cdot B_p+t_pH_p)\) let \(\partial_p S\) be half the change between \(\sigma_p=+1\) and \(-1\), keeping the other spins fixed. This is a function of a fixed two-step neighborhood. Its coefficients on the six sets of five tips are \(\pm d_\beta^4u_{p,i}/2+d_\beta^5c_\beta t_p/2\), by the preceding shape calculation. The finite-energy bound at this coupling gives a uniform positive lower bound on the probability of *each* configuration in that fixed neighborhood. Comparing with uniform independent signs and using Walsh orthogonality therefore gives \(\mathbb E|\partial_pS|^2\ge c'(|u_p|^2+t_p^2)\).

Color the sites by their coordinate residues modulo five. A single color has mutually nonadjacent sites, and no summand in \(S\) involves two of them. Condition on all spins outside that color, or just use its finite subset within the footprint. The remaining spins are independent by the nearest-neighbor Gibbs law, with conditional variances bounded below. The dependence on them is affine separately with no cross terms. Conditional variance bounds \(\operatorname{Var}(S)\) below by a fixed multiple of the sum of \(\mathbb E|\partial_pS|^2\) on that color. Average these finitely many lower bounds to obtain (1). For the upper bound, each summand is conditionally centered at its own site. In particular all pair covariances at nonneighboring distinct sites vanish. Boundedness and the finite covariance sum give the other inequality.

## The joint white limit and the optimal cost of a prescribed velocity

More generally a finite linear combination of these scores at one site has the form \(L_p s_p\), with \(L_p\) depending only on the neighbors; for \(H_p\) take \(L_p=m_p\). In a product involving many scored sites, an isolated site differentiates the magnetic word by the exact identity \(\mathbb E[L_p s_p F]=\mathbb E[L_p\partial_p F]\). Distinct isolated sites leave each other's \(L_p\) unchanged. Their conditional readings cost \(O(b(a))\) per mark in each magnetic moment. The cluster count and pair-mean convergence in [the Jacobian noise proof](jacobian-spin-contact.md) thus apply to every joint score and magnetic moment. The intensity matrix of the four Gaussian limits is the sum over lattice offsets of their covariances, supported at zero and the six neighbors. Cubic symmetry gives zero scalar-vector and off-diagonal vector entries and identical three vector diagonals. Inequality (1) on smooth masks makes the common value \(s_B=\sum_z\langle B_{0,1}B_{z,1}\rangle\) strictly positive. The same argument establishes independence from the limiting original magnetic field. All covariance and higher-moment statements use its unmodified window normalization.

For smooth velocities \(w\), the exact finite covariance sum gives
\[
   a^5\operatorname{Var}G_a(w)\ \longrightarrow\
                             (s_B/4)\int |w(x)|^2dx .                    \tag{2}
\]
This is also the least asymptotic ordinary variance for a prescribed effective velocity within this class. More precisely, suppose \(a^3\sum_p w_{a,p}\delta_{ap}\to W\) distributionally with supports in a common compact. If the liminf of \(a^5\operatorname{Var}G_a(w_a)\) is finite, (1) gives a subsequence of bounded \(a^3\sum|w_{a,p}|^2\) attaining that liminf, so \(W\) is an \(L^2\) density. Against a fixed smooth compact test velocity \(g\), the scaled cross covariance tends on that subsequence to \((s_B/4)\int W\cdot g\). Indeed use the finite neighbor covariance sum, shift the arguments of \(g\) by one mesh, and bound the \(O_g(a)\) errors by the discrete \(L^2\) bound. Positivity of the variance of the difference with \(G_a(g)\) and optimization over such \(g\) give
\[
 \liminf a^5\operatorname{Var}G_a(w_a)\ge (s_B/4)\|W\|_2^2 .
\]
Cell averages attain this bound for compact \(L^2\) velocities by smooth density and the upper estimate in (1). If the distributional limit of the velocities is singular the scaled variance diverges.

Even without assuming a velocity limit, a nonvanishing ordinary magnetic reading on one fixed smooth word gives the lower bound \(\operatorname{Var}G_a(w_a)\gtrsim_F a^{-5}\) for compactly supported arrays at every mesh where the reading is bounded away from zero. Indeed \(\langle B_{p,i}F_a\rangle=O_F(a^4)\) uniformly there by [smooth pinned-moment convergence](three-probe-force.md). Summing by Schwarz over \(O(a^{-3})\) sites and applying (1) gives \(|\langle G_a(w_a) F_a\rangle|\le C_F a^{5/2}\sqrt{\operatorname{Var}G_a(w_a)}\). These are ordinary-norm statements about this class of native force representatives. In reflection geometry their buffered vacuum readouts can vanish exactly.

## Criterion for another finite-range conditional score

For a general fixed real local function \(D_0\) centered conditionally at its marked site, and all its translates \(D_p\), zero white intensity has a simple exact characterization. It occurs precisely when \(D_0\) is a finite sum of spatial differences of finite spin polynomials. Expand \(D_0\) in the spin monomial basis and group its nonempty support shapes into translation classes. If all class coefficient sums are zero, each group is a finite sum of translated monomial differences, which telescope along coordinate paths. The constant coefficient then vanishes by stationarity and mean zero. For a spatial divergence, the marked site condition makes its covariance with a translated local primitive zero whenever the translated footprint misses that site. Thus \(\sum_z\langle D_0D_z\rangle\) is the sum of a finite spatial difference of a finitely supported covariance array, hence zero.

If some nonempty shape class has nonzero coefficient sum, a single-site sign derivative of the full translate sum is a nonzero local polynomial: for a translate of that shape through the origin, its coefficient after removing the origin is exactly the class sum. For sites deep inside a large box the derivative of its box sum agrees with this fixed translated polynomial. The same sparse-color conditional variance argument (enlarging the coloring for the fixed footprint) and finite energy then give variance at least \(c_D R^3\) for the box sum. Its variance per site tends to the finite covariance sum. This proves positive intensity. Every such family has the Gaussian limit and magnetic independence above since the one-site condition writes \(D_p=L_p s_p\) with bounded local \(L_p\) omitting the marked spin. This criterion concerns white intensity at zero momentum; the uniform bound (1) at all coefficient frequencies uses the six specific star shapes.
