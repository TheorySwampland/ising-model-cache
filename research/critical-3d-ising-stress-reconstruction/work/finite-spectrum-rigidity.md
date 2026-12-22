# Finitely many covariance masses force the actual tangent to be Gaussian

Let a magnetic moment subsequence of the original zero-field critical free nearest-neighbor Ising field have covariance
\[
 C=c\delta_0+K(x)\,dx,\qquad K(x)=\sum_{j=1}^{k} w_j G_{m_j}(x),\qquad c\ge0,
 w_j>0,\quad 0\le m_1<\cdots<m_k,\quad
 G_m(x)=e^{-m|x|}/(4\pi|x|).
\]
There is no hypothesis of Gaussian higher moments, of higher-point rotation symmetry, or of Wightman reconstruction. The whole magnetic tangent on this same subsequence has Wick moments. A single half-space probe detects this branch by a finite reflected covariance determinant. The [native contact construction](native-contact-stress.md) then realizes the one-insertion stress Ward distributions for this finite family. Conversely every non-Gaussian Ising tangent must have infinitely many noncontact covariance masses. An empty mass family is allowed. This result does not establish that any finite-support subsequence exists. A compact interval carrying infinitely many masses is outside this finite-order argument.

For \(k=1,m_1=0\) the conclusion is the earlier [Ising Coulomb rigidity theorem](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md). The new difficulty is that a bounded solution of a higher-order elliptic equation can have nonremovable point sources: for two masses even the difference of their Yukawa kernels is bounded at its pole. The proof below eliminates these sources by exchange of two external legs and decay of the Ising fourth cumulant.

## A differential equation for the fourth cumulant

Write \(L=\prod_{j=1}^k(m_j^2-\Delta)\) and \(U=S_4-\sum_{\rm pairings} CC\). On a strict reflected half-space \(Lg\), for a compact test \(g\) there, has zero one-field OS norm, since \(L C\) has point support and the reflected test supports are disjoint. By OS Schwarz against three fields on the opposite side, \(L_{x_1}S_4=0\) in an open set of strictly separated configurations. The inherited [finite-mirror analyticity of separated moments](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md) and connectedness of the configuration space of four distinct points in three dimensions give \(L_{x_i}U=0\) there for each leg. The Wick products satisfy these equations separately away from collisions.

Native Ising pairing domination, Griffiths positivity and the Lebowitz fourth-cumulant inequality give domination of the nonnegative measure \(-U\) by each of the three indicated positive measures, which can be written pointwise off the pair diagonals as
\[
 0\le -U(x_1,x_2,x_3,x_4)
 \le \min_{(ij)(lm)}
       \big[K(x_i-x_l)K(x_j-x_m)+K(x_i-x_m)K(x_j-x_l)\big].
 \tag{1}
\]
Indeed subtract the nonnegative covariance of the two spin products in the selected pairing. In the underlying measure inequality each two-leg kernel is the full covariance \(C\). Pass the measure inequality to the limit by positive product tests and local weak convergence. For the diagonal \(x_i=x_j\), choose the displayed partition \((ij)|(lm)\). In each of its two bounding products the coordinates \(x_i,x_j\) are independent Lebesgue centers of two translation-invariant covariance measures. Their equality has zero mass, even when both relative coordinates carry contact atoms. Thus \(U\) charges no pair diagonal, although \(S_4\) can charge them. This also proves \(U=0\) immediately for a pure contact covariance. The more general native [contact moment decomposition](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-moment-decomposition.md) gives consistent higher-order splits. In particular, fixing distinct \(y,z,w\), \(u(x)=U(x,y,z,w)\) is bounded near each puncture and tends to zero at infinity. If \(y\) is moved to infinity while \(x\) stays a bounded distance from \(y\) and \(z,w\) stay fixed, use the partition \((x,y)|(z,w)\) in (1); the supremum of \(|u|\) on that moving bounded ball tends to zero, even at the apparent \(x=y\) singularity in the essential-supremum sense.

## Local multipoles and their dependence on the three other legs

For fixed distinct \(y,z,w\), \(L_x u\) is supported at these three points. Its distributional order there is at most \(s=2k-3\). Indeed for a compact test of the form \(\varphi((x-y)/\epsilon)\), local boundedness of \(u\) gives \(|\langle Lu,\varphi((\cdot-y)/\epsilon)\rangle|=O_\varphi(\epsilon^{3-2k})\); isolate each derivative in the finite expansion of a point-supported distribution by prescribing its test jet at zero. For \(k=1\) this already gives no point sources. A tempered entire solution of \(Lv=0\) tending to zero at infinity vanishes: its Fourier transform is supported at most at zero (only possible when a mass is zero), so it is a polynomial. This proves \(U=0\) directly for either a single massive or a single massless pole.

For \(k\ge2\) define the decaying fundamental solution \(H=\sum_j c_jG_{m_j}\) from the partial fractions of \(\prod_j(t+m_j^2)^{-1}\). At infinity all its fixed spatial derivatives tend to zero. Therefore
\[
 U(x,y,z,w)=\sum_{p\in\{y,z,w\}}\sum_{|\alpha|\le s}
       c_{p,\alpha}(y,z,w)\,\partial_x^\alpha H(x-p)
 \tag{2}
\]
as distributions in \(x\): apply \(L\) and subtract, then use the preceding Fourier argument for the entire remainder. Each derivative on the right is a locally bounded function through its center for \(|\alpha|\le 2k-3\). For instance Taylor-expand the explicit partial-fraction Yukawas about \(r=0\): \(\sum c_jm_j^{2b}=0\) for \(0\le b\le k-2\), by the large-\(t\) expansion of the rational multiplier, so aside from analytic powers of \(r^2\) the first surviving power is \(r^{2k-3}\). Distributional derivatives through order \(2k-3\) are the corresponding bounded functions, with no delta. In particular these translated multipoles are linearly independent as functions away from the three centers: a combination zero there would vanish as a distribution everywhere, and applying \(L\) then separates the point-supported jets.

The coefficients in (2) depend real analytically on the triple where it is distinct. At any fixed triple choose as many fixed evaluation points away from its centers as there are multipoles, with invertible matrix of evaluations; such points exist by the just-proved independence. This matrix stays invertible locally. Solve for the coefficients from the analytic separated fourth cumulant at those points. This also justifies using (2) as a kernel distribution in two legs near a pair collision with the other legs fixed.

## Exchange forces a differential intertwiner

Fix \(z,w\) and put \(O=\mathbb R^3\setminus\{z,w\}\). In \(O\times O\) the kernel \(L_x U(x,y,z,w)\) defines a differential operator \(A\) of order at most \(s\) supported on the diagonal. Explicitly its action is
\[
 Af(x)=\sum_{|\alpha|\le s}\partial_x^\alpha
               [c_{y,\alpha}(x,z,w)f(x)] .
\]
The notation \(c_{y,\alpha}(x,z,w)\) means the coefficient for the *first location of the triple*, evaluated at \(x\). Its formal transpose \(D=A^{\mathsf t}\) consequently has ordinary left coefficients \((-1)^{|\alpha|}c_{y,\alpha}\). The kernel of \(L_y U\) is \(A^{\mathsf t}\) by symmetry in \(x,y\). Commuting the two differential operators on the original distribution gives the local differential identity
\[
                       A L=L D .
\]
It follows that \(D\) maps local solutions of \(Lf=0\) on \(O\) to solutions of the same equation. The low order \(s<2k\) is essential; multiples of \(L\) with arbitrary coefficient functions would otherwise have this property.

### Finite-order intertwiners of Helmholtz equations

A differential operator of bounded order on a connected open subset of \(\mathbb R^3\) mapping solutions of \((\Delta-\lambda)f=0\) to those of \((\Delta-\mu)f=0\) has **polynomial coefficients in trace-free normal form**, for any fixed \(\lambda,\mu\ge0\). For the normal form write its ordinary symbol (using \(\partial\) rather than \(i\partial\)) as a sum of harmonic homogeneous polynomials in \(\zeta\) times powers of \(q(\zeta)=\sum\zeta_i^2\), and replace \(q\) by \(\lambda\). This amounts to taking the remainder modulo a right factor \(\Delta-\lambda\), so its action on the solutions is identical. The trace-free remainder is unique: an operator vanishing on all the exponentials \(e^{\zeta\cdot x}\) with \(q(\zeta)=\lambda\) has symbol pointwise divisible by \(q-\lambda\), since that complex quadric is irreducible and reduced, also for \(\lambda=0\) in dimension three. The harmonic decomposition gives zero remainder. Real assumptions may be complexified in this argument.

Write \(b=\sum_{j=0}^d b_j(x,\zeta)\) for the normal form, trace-free of degree \(j\) in each term. Applying \(\Delta-\mu\) to \(e^{\zeta\cdot x} b(x,\zeta)\) on the quadric shows that
\[
              2\zeta\cdot\partial_x b+(\Delta_x+\lambda-\mu)b
\]
has zero trace-free remainder modulo \(q-\lambda\). In degree \(d+1\) this says that the trace-free part of \(\zeta\cdot\partial_x b_d\) vanishes. In descending degree \(j+1\), the equation has the same left side for \(b_j\), and all other terms involve only the already treated higher coefficients, their spatial derivatives and the constants \(\lambda,\mu\). Indeed the trace of the term from degree \(j\) has degree \(j-1\) after reduction and lower coefficients cannot contribute at degree \(j+1\).

For completeness this constant-coefficient overdetermined system has only polynomial solutions even when its right side is polynomial. On trace-free homogeneous degree-\(j\) polynomials its symbol \(M_j(\xi)\) takes \(p(\zeta)\) to the highest harmonic part of \((\xi\cdot\zeta)p(\zeta)\). For every complex \(\xi\ne0\) it is injective: if \(q\) divides that product, irreducibility of \(q\) and the nonzero linear factor imply \(q\mid p\), impossible for a nonzero harmonic homogeneous polynomial by harmonic decomposition. Thus the common zero set of the maximal minors of \(M_j\) is just the origin. By the polynomial Nullstellensatz for each coordinate \(i\) a power \(\xi_i^N\) belongs to the ideal of those minors. The adjugate of every selected square submatrix expresses that minor times the identity as a matrix left multiple of \(M_j\); combining gives \(B_i(\xi)M_j(\xi)=\xi_i^N I\). Hence if \(M_j(\partial_x)b_j\) is polynomial, sufficiently many pure derivatives in each coordinate of \(b_j\) vanish identically. All sufficiently high total derivatives vanish as well, so on the connected domain each coefficient is a single polynomial. Descending induction proves the assertion. This uses ordinary three-dimensional polynomial algebra, without a rotational or conformal symmetry assumption on \(U\).

### Returning to the finite mass family

Take the Lagrange polynomials \(E_i(t)=\prod_{j\ne i}(t-m_j^2)/(m_i^2-m_j^2)\). Their sum is one. For a local solution with \(\Delta f=m_j^2f\), \(LDf=0\), hence \(E_i(\Delta)D f\) solves \((\Delta-m_i^2)E_i(\Delta)Df=0\). The preceding lemma makes the normal form of \(E_i(\Delta)D\) modulo \(\Delta-m_j^2\) polynomial in the spatial variable, for every \(i,j\). Summing over \(i\) yields the same assertion for the remainder of \(D\) for each input mass. In the original harmonic decomposition of the full symbol of \(D\), a given homogeneous harmonic degree has coefficients polynomial in \(q\) of degree at most \(\lfloor s/2\rfloor<k\) with initially analytic spatial coefficients. Its evaluations at the \(k\) distinct \(m_j^2\) have just been shown polynomial in space. Vandermonde inversion makes every original spatial coefficient polynomial on \(O\). This includes each \(c_{y,\alpha}(y,z,w)\) with \(z,w\) fixed.

For large \(|y|\), isolate \(c_{y,\alpha}\) by testing \(L_x U\) against a unit ball bump translated to \(y\) with the specified jet there and avoiding \(z,w\). This costs at most a constant times the essential supremum of \(|U|\) on that ball, which tends to zero by (1). A polynomial on \(O\) with this decay vanishes. Apply the same result to the other two punctures by permuting the arguments. Formula (2) now gives \(U=0\) everywhere off collisions and as a distribution, by the diagonal-null cumulant domination in (1).

## Higher moments and stress

The [corrected Lee–Yang fourth-deficit criterion](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md) applies to this very tangent. On each nonnegative magnetic smear the scalar higher-moment estimate uses Gaussian spectator moments and vanishes when the fourth deficit vanishes. Polarization on positive tests, positive envelopes for signed tests, and moment determinacy identify the entire centered Gaussian law. This uses only the already established distributional identity for the fourth cumulant. The earlier upper bound with an actual lower Ising spectator moment was withdrawn in that source.

For the stress with a single insertion at \(z\), use the same-mass kernel \(B^m_{\mu\nu}\) in the [spectral-face construction](spectral-face.md). For every choice of two attached external legs \(i,j\), the full tensor is the sum over these pairs of
\[
 \left[\sum_{r=1}^k w_r B^{m_r}_{\mu\nu}(z;i,j)
     -c\delta_{\mu\nu}\delta(z-y_i)\delta(z-y_j)\right]
       M_{I\setminus\{i,j\}},
\]
where the spectator moment \(M\) uses the full measure \(C\) on each magnetic pair. Each term is a locally finite measure by the integrability of the two attached Yukawa-derivative legs in independent variables and local finiteness of the other pairs. The total-diagonal term has exactly the white-noise Ward divergence. In fact, in the variables \(y_i,y_j,z\), the identity
\[
 \partial_{z^\nu}[\delta(z-y_i)\delta(z-y_j)]
 =\delta(z-y_i)\partial_{y_i^\nu}\delta(y_i-y_j)
   +\delta(z-y_j)\partial_{y_j^\nu}\delta(y_j-y_i)
\]
follows by restricting a test separately at the two marked legs and integrating its total derivative on the common diagonal. For the original spin representatives, centering, products on crossing tests, and coincident-source estimates, see the [native contact construction](native-contact-stress.md). The [contact exclusion criterion](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-white-noise-criterion.md) distinguishes absence of white noise on all subsequences from the present classification on a specified subsequence.

## A single native reflected covariance test

Fix a smooth nonzero compactly supported \(g\ge0\) strictly on one side of a coordinate time reflection \(\theta\). Denote by \(\eta\) the noncontact mass measure of an arbitrary tangent, now allowing any support with \(\int(1+m^2)^{-1}d\eta<\infty\). Along the given original magnetic subsequence form the \((k+1)\)-by-\((k+1)\) matrices with entries, for \(0\le p,q\le k\),
\[
 H_{pq}^{a}=\langle X_a(\theta\Delta^p g)X_a(\Delta^q g)\rangle_a,
 \qquad H_{pq}=\lim_a H_{pq}^a
     =\int m^{2(p+q)}c_g(m)\,\eta(dm),\qquad
 c_g(m)=\iint(\theta g)(x)G_m(x-y)g(y)\,dx\,dy .
\]
Here \(\theta g=g\circ\theta\) and all differential operators act on smooth test functions before sampling. The two supports have a fixed separation. No contact distribution contributes, and repeated integration by parts there is valid because all mass powers times the exponential decay are integrable. The function \(c_g(m)\) is strictly positive at every finite mass because the integrand is positive on a product of open sets. Consequently \(H\) is the Gram matrix of \(1,m^2,\ldots,m^{2k}\) in \(L^2(c_g\,d\eta)\). Its determinant vanishes exactly when some nonzero polynomial of degree at most \(k\) vanishes on the support of the mass measure, equivalently that support has at most \(k\) points. This includes \(k=0\), when vanishing means pure contact. Thus \(\det H^a\to0\) for any one chosen probe and any one fixed finite order suffices for the Wick and Ward conclusions on this very subsequence. On a non-Gaussian tangent every such limiting determinant is strictly positive, at every finite order and for every such probe. There is a qualitative stability statement with no explicit rate. Fix the probe and order, and fix a finite list of smooth compact magnetic moment tests. On the compact family of normalized magnetic tangent laws, the determinant and each tested Wick deficit are continuous by uniform moment domination. Hence for every positive tolerance there is a strictly positive determinant threshold below which every listed deficit is smaller than that tolerance: otherwise pass to a convergent sequence of violating tangent laws, obtaining a zero determinant and a nonzero deficit. The same implication holds for all sufficiently fine original meshes after reducing the threshold and allowing the prescribed tolerance: any violating sequence of finer meshes has a magnetic moment subsequential limit. Equivalently an observable Wick deficit bounded away from zero imposes a strictly positive asymptotic determinant bound at every fixed finite order.

The [connected mass response](connected-mass-response.md) strengthens the converse to the fourth cumulant itself, including when the full covariance has infinite support.

For context, Dütsch–Rehren describe a relativistic generalized-free-field conclusion for bounded mass intervals and cite O. W. Greenberg's local Heisenberg-field result. The latter concerns vanishing on domains of **field momentum transfer**, and it is not a lattice criterion supplied here. We use neither that implication nor a prior verification of relativistic Wightman reconstruction for all candidate tangents. Our native sufficient test is finite covariance support, with a proof using Ising inequalities, polynomial OS positivity, analyticity off collisions and an elliptic argument. [Dütsch–Rehren, introduction](https://arxiv.org/abs/math-ph/0209035) · [Greenberg, 1962](https://inspirehep.net/literature/1110716)
