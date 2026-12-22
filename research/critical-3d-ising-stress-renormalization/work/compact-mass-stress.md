# Native magnetic and conditional fields on a compact-spectrum Gaussian tangent

Fix an actual magnetic moment subsequence of the nearest-neighbor critical free model. Suppose its limiting field is Gaussian, with covariance
$$
 C=\gamma I+\int_{[0,S]}G_s\,\rho(ds),\qquad G_s=(-\Delta+s)^{-1},\quad
 \gamma\ge0,\quad S<\infty ,
$$
where $s$ denotes mass squared and $\rho$ is a positive finite measure. $I$ is the delta covariance. On this branch one obtains a local one-stress mixed Schwinger insertion with every fixed number of magnetic fields, satisfying the full translation Ward identity including overlapping magnetic probes. The same construction handles continuous compact spectral support. No claim is made that the critical magnetization has a Gaussian subsequence of this type. The insertion is constructed as mixed distributions and is not a two-stress OS norm estimate.

The baseline [finite-mass buffered calculation](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/finite-mass-buffered-ward.md) separates finitely many masses by a polynomial, tests sources outside two fixed bands, and discards diagonal contact polynomials on that geometry. Here those polynomials are canceled by an observable in the native lattice law. The supports shrink, the projected tensor is a local density in the single-insertion sense, and overlapping tests remain admissible.

## A native dual and the two distinct slots

Let $m_z=\tanh(\beta_c\sum_{v\sim z}\sigma_v)$ and $e_z=(\sigma_z-m_z)/(1-m_z^2)$. The denominator is uniformly bounded away from zero. For a compact smooth test let
$$
 X_R(g)=A_R^{-1}\sum_z g(z/R)\sigma_z,\qquad E_R(g)=\frac{A_R}{R^3}\sum_z g(z/R)e_z .
$$
The exact conditional identity $\mathbb E[e_z(A+\sigma_z B)\mid \sigma_{\ne z}]=B$ holds when $A,B$ omit coordinate $z$. Consequently an $E_R(g)$ slot paired with a fixed product of magnetic probes has the limit obtained by removing one probe $f_i$, multiplying by $\int g f_i$, and summing over $i$. To see this, expand the product in its selected onsite spin. The leading terms have exactly one factor $f_i(z/R)/A_R$. Replacing omitted sites by full probes and bounding all terms of higher degree at that site costs $O(A_R^{-2})$ in expectation per site, by the usual uniform bounds on magnetic moments. After summation this is $O(A_R^{-1})$. The remaining Riemann sum converges.

Consider two slots with disjoint compact supports separated by fixed positive distance in physical coordinates. Each can be either magnetic or conditional, with any fixed smooth kernel. If both are conditional, their two lattice sites are nonneighbors at sufficiently large $R$. Condition jointly on the complement. Their two spin conditionals factorize. The leading term in the expansion of the remaining magnetic probes picks an ordered pair of **distinct** external indices to supply one spin to each conditional site. All terms with degree at least three in the two sites together and the site-omission replacements cost $O(A_R^{-3})$ per pair, hence $O(A_R^{-1})$ after multiplying by the two dual normalizations and summing. If only one slot is conditional it cannot differentiate the other slot, by disjointness. The two-slot mean is zero when a conditional slot occurs. For two magnetic slots subtract their exact lattice expectation. On a Gaussian magnetic tangent, Wick's formula then gives one external leg to each of the two slots and pairs the remaining probes in all ways. The conditional slot has kernel $I$ against a magnetic field. This supplies the same two-slot rule for **all** combinations. A conditional score need not have bounded bulk variance for this rule.

## Polynomial filtering including the contact

Take an orthonormal basis $e_j(s)$ of real orthogonal polynomials in $L^2(\rho)$, stopping at the actual dimension for finite spectral support. Such polynomials are complete on a compact subset of the real line. For zero $\rho$ skip this part. Set $p_j(z)=e_j(-z)$ and
$$
 L_j(z)=\gamma p_j(z)+\int\frac{p_j(z)-p_j(-s)}{z+s}\,\rho(ds).
$$
This is a finite polynomial, including its value at $z=-s$ by division. Let
$$
 Y_{j,R}(g)=X_R(p_j(-\Delta)g)-E_R(L_j(-\Delta)g).
$$
The operators here differentiate the continuum test before lattice sampling. The support stays within that of $g$ up to the microscopic score star. In a mixed pairing against $f$ the resulting leg is exactly the limiting distribution
$$
 C p_j(-\Delta)-L_j(-\Delta)=\int e_j(s)G_s\,\rho(ds).
$$
This equality holds also when $f$ meets the stress insertion. The probability law of the $Y_{j,R}$ as standalone fields is not required.

For each stress point $x$ take two smooth unit-mass bumps of radius $\delta/10$ centered at $x\pm\delta e$ along one fixed coordinate. Denote the translated bumps by $g^\pm_{\delta,x}$. Use derivatives with respect to $x$, so they act as derivatives of the corresponding convolutions; choose the base bump even. Form the usual quadratic canonical tensor with opposite slots, center each product in the **true lattice law**, and symmetrize its slots. More explicitly use
$$
\begin{split}
T_{i\nu}^{N,\delta}(x)
={}&\sum_{j\le N}:\partial_iY_j^+\partial_\nu Y_j^-:_{\rm sym}
-\frac{\delta_{i\nu}}2\left[
 \sum_{j\le N,k}:\partial_kY_j^+\partial_kY_j^-:_{\rm sym}
 +\sum_{j,l\le N}J_{jl}:Y_j^+Y_l^-:_{\rm sym}
 +\gamma:E^+E^-:_{\rm sym}\right],\\
 &J_{jl}=\int s\,e_j(s)e_l(s)\,\rho(ds).
\end{split}
$$
Here $Y_j^\pm=Y_{j,R}(g^\pm_{\delta,x})$, $E^\pm=E_R(g^\pm_{\delta,x})$ and colons just subtract the true product mean. The pure $E$ product implements the original white-noise contact mass. All terms are functions of the original spins within $O(\delta+1/R)$ physical distance from $x$.

## Continuum limit and Ward identity

Write $U_f(s,x)=(G_s*f)(x)$. At fixed $N,\delta$ the two-slot rule gives the Wick pairing expression where the two selected external legs are the bump convolutions of $\langle e_j,U_f\rangle_{L^2(\rho)}$ or its $x$ derivatives. Let the mollification shrink and $N$ increase. The orthogonal projection $\Pi_N$ tends strongly to the identity. The mass term uses $\langle\Pi_N U_f,s\Pi_N U_g\rangle$, where $s$ is a bounded multiplier. For each unordered pair of distinct external slots with tests $f,g$, the contribution is therefore
$$
\int \!\left(\partial_i U_f\partial_\nu U_g+\partial_i U_g\partial_\nu U_f
 -\delta_{i\nu}[\nabla U_f\cdot\nabla U_g+sU_f U_g]\right)\rho(ds)
 -\delta_{i\nu}\gamma f g,                                             \tag{1}
$$
times the Gaussian moment on the remaining slots. In (1), $i,\nu$ are tensor directions. Derivatives may be moved onto $f,g$. Uniform bounds on a compact follow from $0\le G_s(x)\le1/(4\pi|x|)$, compact test supports and $\rho([0,S])<\infty$. Projection norms are at most one. Thus convolution at the two nearby points causes an $O(\delta)$ error uniformly in $N$ for $C^2$-bounded magnetic tests. The material direction $e$ disappears in (1). Both the coefficient normalization and the subtraction of its scalar mass/contact terms have been specified.

The divergence of the kernel inside the integral is $-f\partial_\nu U_g-g\partial_\nu U_f$ by $(-\Delta+s)U_f=f$. The last term contributes $-\gamma\partial_\nu(fg)$, exactly the two differentiated delta-covariance contacts. Summing over the unordered external pairs with their remaining Gaussian moments gives the stated distributional Ward identity for arbitrary fixed magnetic order and arbitrary compact displacement field. One may leave the usual identically conserved improvements at zero.

## One microscopic choice for all tests

The parameters $N,\delta$ must be selected on the original magnetic moment sequence. For each fixed $N,\delta$, expand the finite sums in the stress formula. The two-slot expansions and the magnetic moment pairing inequality give a finite bound for the mixed linear functional by the product of the sup norms of the external tests and of the compact stress test; the constant can depend on $N,\delta$, order and compact supports. Magnetic slot test derivatives of arbitrary polynomial order are taken on the *internal* fixed bump. Pointwise convergence on smooth tests at fixed stress center extends to its integral by the same bound, uniformly enough for dominated convergence; one may tile or integrate the center in continuum coordinates throughout. For each fixed parameter pair the convergence is uniform on a unit $C^2$ ball of external and stress tests of fixed compact support: bounded first derivatives make this ball precompact in $C^0$, and the fixed-parameter, order-zero bound allows a finite-net argument. Use smooth nets drawn from the test ball.

For the continuum cutoff error the sets of $L^2(\rho)$-valued legs $U_f(\cdot,x)$ and $\partial U_f(\cdot,x)$ as the tests range over those balls and $x$ over a compact are precompact, by Arzelà–Ascoli in $C^1$ for $f$ on its fixed support and continuity of convolution. Strong convergence of bounded projections is uniform on these compact sets. Formula (1) and the derivative bounds therefore hold uniformly on the same balls. Take $N_j\uparrow\dim L^2(\rho)$ and $\delta_j\downarrow0$. Choose successive magnetic cutoffs along the given sequence beyond which the fixed $(N_j,\delta_j)$ lattice-to-continuum errors are at most $1/j$ simultaneously for orders at most $j$ and test supports in a box of radius $j$, on the indicated test balls. Enlarge each cutoff to ensure the opposite slots stay separated on the lattice. Use the $j$-th parameters until the next cutoff. For every fixed order and compact support this single native tensor has uniform finite-seminorm bounds along the sequence and converges on all smooth product tests to (1). Continuity and the distribution kernel theorem give the corresponding mixed distributions. The proof allows the moment sequence and limiting spectral law to determine these slow cutoffs. It supplies no effective rate.

The new sufficient branch is compact spectral support, including infinitely many masses. Infinite support is consistent with the earlier fixed-jet obstruction because the spectral cutoff degree can grow here, and the native dual score also participates. Outside a Gaussian tangent, the two magnetic slots have additional connected responses; their strong contribution under growing filters is not estimated by the conditional integrations.

## Reflected two-stress test

For two compact stress patches separated by a positive reflection-time gap, take the split displacements parallel to a spatial axis. For sufficiently small $\delta$ the two blobs within each insertion and every pair of blobs between insertions have disjoint supports. The two-site conditional argument extends to any fixed number of such dual sites: one distinct external spin factor is needed per selected site, all leading sums factor as the prescribed responses, and the other terms cost $O(A_R^{-1})$ at fixed parameters. In particular a dual term has zero correlation when no external magnetic source can supply its spin there. Centering each split product removes all internal Gaussian contractions. Between opposite patches the filtered magnetic covariance is
$$
\int e_j(s)e_l(s)G_s(x-y)\,\rho(ds)
$$
and its required spatial derivatives; the polynomial contact in $Cp_jp_l$ vanishes between these disjoint patches. If the spectrum comprises finitely many atoms of weights $w_j$, choose the orthonormal interpolation functions $e_j(s_k)=\delta_{jk}/\sqrt{w_j}$. Then the cross covariance is exactly $\delta_{jl}G_{s_j}$ and the resulting reflected two-stress kernel is the ordinary finite sum of the canonical free stresses of those masses. The contact-noise component has zero separated reflected norm. The one-tensor staircase may include all such separated tests on blocks with prescribed positive gaps. This gives finite reflected norms there as well as the all-order one-insertion Ward distribution.

For an infinite compact spectral support the same increasing polynomial cutoff has no uniform reflected norm for its $12$ component. Take positive test patches with reflection axis $x_3$ and sufficiently small diameter near $t e_3$, with $t>0$. At a vertical separation $r$ the two tangential derivative covariances for indices $1,2$ are the same positive multiplication kernel $h_r(s)=-\partial_rG_s(r)/r$ on the spectral space. Its minimum over $s\in[0,S]$ and a compact interval of positive $r$ is strictly positive; the mixed $12$ derivative vanishes on the axis. At nearby separations the $11$ and $22$ kernels stay above a common $c>0$ and the magnitude of the $12$ kernel is at most $\varepsilon<c/2$, uniformly in $s$. The same statements hold for sufficiently small opposite-blob convolutions. For the rank-$n$ projection each cross-patch derivative covariance matrix is the compression of that spectral multiplier. The direct Wick pairing contributes $\operatorname{tr}(A_{11}A_{22})\ge n c^2$, since both compressed matrices are at least $cI$. The exchanged pairing has absolute value at most $n\varepsilon^2$ by Hilbert–Schmidt Cauchy–Schwarz. Symmetrizing the slots retains these bounds. Integration against a fixed nonzero nonnegative reflected patch pair therefore leaves a lower bound proportional to $n$. Each fixed cutoff is inherited by the native lattice as above. This divergence concerns this mass-resolution construction with uniform two-stress control included in its limiting prescription. It quantifies the difference between its mixed one-insertion distribution and an OS vector. It does not rule out other microscopic tensors.
