# The optimal magnetic measurement of a translation across a thin collar

Take an [actual window-normalized tangent](../input/foundation.md) with intrinsic white contact \(c>0\), nonzero regular Yukawa covariance \(K\), and finite short-distance bubble \(\int_0^1r^2K(r)^2dr<\infty\). Write \(X=Y+W_c\) for its independent regular and white fields. Let \(\Sigma\) be a compact smooth closed embedded surface, and \(U_\epsilon\) its open signed-distance collar of total width \(\epsilon\). Let \(F,F'\) be centered finite even magnetic words in smooth volume smears whose supports stay strictly away from \(\Sigma\). Different exterior slots may overlap and repeat. “Exterior” below means outside the collar; the sources may be on either side of the surface. Define \(P_\epsilon F=\mathbb E[F\mid X|_{U_\epsilon}]\). Then
\[
 \lim_{\epsilon\downarrow0}\epsilon^{-2}\langle P_\epsilon F,P_\epsilon F'\rangle
 =\frac1{2c^2}\int_{\Sigma^2}A_F(x,y)A_{F'}(x,y)\,dS_xdS_y,
 \qquad A_F(x,y)=\operatorname{Cov}(Y(x)Y(y),F).                    \tag{1}
\]
The right side uses the regular pair at distinct points, with any external white spectator contractions kept. The surface diagonal has zero area-product measure. This is a statement about prediction from the entire limiting magnetic field in the collar. A native spin construction attaining the asymptotic cost is given below. Extra microscopic observables of bounded norm need not be measurable in this limiting magnetic algebra.

For a single pair \(F=:X(f)X(g):\) with nonzero nonnegative smooth sources of disjoint support, the diagonal entry in (1) is strictly positive. In particular place a positive bump on the inside and another on the outside so that their relative rigid translation by \(b\) has nonzero Ward reading
\[
 q=\iint f(p)g(z)\, b\cdot\nabla K(p-z)\,dp\,dz .
\]
One may take small balls whose separation has a strict projection on \(b\). The least ordinary variance of any centered magnetic observation of the collar with this prescribed reading is
\[
 \frac{2c^2 q^2}{\epsilon^2\int_{\Sigma^2} A_F(x,y)^2\,dS_xdS_y}
     [1+o(1)].                                                        \tag{2}
\]
The displacement can be chosen constant near the entire inner source and zero near the outer source with its strain confined to the collar. Equation (2) concerns the total flux of this region on a fixed smooth uncut bulk pair. It also applies when the regular magnetic field is interacting.

## Two cross connections in every even reading

We use a finite-graph zero-field inequality on the original spins. For two even sets of distinct labels \(B,E\) with no shared labels,
\[
 0\le \langle\sigma_B\sigma_E\rangle-\langle\sigma_B\rangle\langle\sigma_E\rangle
 \le\sum_{i\in B,j\in E}\langle\sigma_i\sigma_j\rangle
                         \langle\sigma_{(B\cup E)\setminus\{i,j\}}\rangle .       \tag{3}
\]
In the double current with sources \(B\cup E,\varnothing\), switching represents the product on the left by the indicator that each connected component contains an even number of \(E\) labels, with the common positive normalization. Failure gives a component containing an odd number from each group; sum the indicators of the possible connected cross pairs \(i,j\). Switching \(i,j\) in each term and discarding the remaining connection restriction gives the displayed upper bound. The usual pairing upper bound on its residual moment produces a sum of pairings with at least two cross edges, since each group is even and the first displayed edge crosses. These arguments are the same native switching and pairing identities used in the [contact estimates](https://github.com/TheorySwampland/ising-model-cache/blob/cdf46f24a42dd2b33e5d319dd04f4bd92310770a/research/critical-3d-ising-stress-scale-path/work/wick-magnetic-contact.md). Taking the infinite-volume limit and the original magnetic subsequence at distinct points gives (3) for the regular densities. Smearing external variables is legitimate by the regular pairing majorants. Independent white spectator pairs among these external slots reduce them to a finite linear combination of regular even words; a scalar gives zero covariance.

For a small collar \(U=U_\epsilon\), put \(\rho_U=\|K(x-y)\|_{L^2(U^2)}+|U|\). It is \(O(\sqrt{|U|})\), by the finite bubble on the enclosing bounded box. For even \(k\ge2\), let \(A_k^F(\mathbf x)=\mathbb E[F\prod_{i=1}^kY(x_i)]\) on \(U^k\), with \(F\) centered. Estimate (3) gives, for a fixed word of degree \(n\),
\[
 \|A_k^F\|_2 \le C_F(1+k)^{n+2}(k-1)!!\, |U|\,\rho_U^{(k-2)/2}.       \tag{4}
\]
Indeed all cross edges cost a fixed constant because all external supports have clearance from \(U\). Every external–external edge is integrable against the bounded compact probes. For \(\ell\ge2\) cross edges in a pairing the inside norm costs
\(|U|^{\ell/2}\|K\|_{L^2(U^2)}^{(k-\ell)/2}\) on disjoint variables. At most \(n\) internal choices are matched outside; their placements and the initial distinguished edge cost at most a fixed polynomial in \(k\) as in (4), and the remaining pairing count is at most \((k-1)!!\). For \(k=2\) the same reasoning gives a pointwise bound independent of the two collar positions, also when they approach each other. \(A_2^F=A_F\) is continuous at distinct collar positions: external regular variables can first be kept off their pair diagonals, then the integrable pairing bounds on their disjoint pair factors and the internal–external clearance give dominated convergence. This uses no sharp trace of \(Y\) itself on the surface.

## Conditional prediction from the noisy magnetic observation

Use standard unit white noise \(\gamma\) on \(U\) as reference for \(Z=X|_U/\sqrt c\). Denote its law density by \(d\) and the signed density obtained by weighting the original law by \(F\) by \(h\). For all sufficiently small \(U\) they have the expansions
\[
 d=1+\sum_{k=2,4,\ldots}\frac{c^{-k/2}}{k!}I_k(s_k^Y),\qquad
 h=\sum_{k=2,4,\ldots}\frac{c^{-k/2}}{k!}I_k(A_k^F),
\]
where \(I_k\) is the symmetric multiple Wiener integral in the unit white reference space. To verify the coefficients, test against each finite-dimensional Hermite polynomial of \(Z\): its internal white contractions cancel by independence, leaving the indicated regular moments. The external white slots never intersect \(U\). Pair domination gives \(\|s_k^Y\|_{L^2(U^k)}\le(k-1)!!\|K\|_{L^2(U^2)}^{k/2}\). Together with (4) and \((k-1)!!/\sqrt{k!}\le1\) this gives convergent reference \(L^2\) series at small \(U\). They identify the two measures, for example by testing against finite-dimensional complex exponentials and expanding their Hermite generating functions; all smooth magnetic linear measurements have exponential moments and the external polynomial preserves this integrability. The same construction of the first density appears in the [small-box white comparison](https://github.com/TheorySwampland/ising-model-cache/blob/ca89f6650ad158b0610cae357dca73d272d00e58/research/critical-3d-ising-stress-renormalization/work/white-contact-shear.md).

For every fixed \(p\ge2\), the Gaussian chaos norm bound \(\|I_k(A)\|_p\le(p-1)^{k/2}\sqrt{k!}\|A\|_2\) and the shrinking \(\rho_U\) give
\[
 \|d-1\|_{L^p(\gamma)}=O_{p,c}(\rho_U),\qquad
 \|h-(2c)^{-1}I_2(A_F)\|_{L^p(\gamma)}
                      =O_{p,F,c}(|U|\rho_U).
\]
In particular \(\|h\|_4=O(|U|)\). Under the observed law the conditional predictor is \(h/d\) where \(d>0\). On \(\{d\ge1/2\}\) replacing \(1/d\) by one in the integral of \(h^2/d\) costs at most \(2\|h\|_4^2\|d-1\|_2\). The complement has reference probability \(O_{p,c}(\rho_U^p)\) and observed probability at most half that bound. There the integral of the squared conditional predictor under the observed law is bounded by \(\|F\|_4^2\Pr_{\rm obs}(d<1/2)^{1/2}\) by conditional Jensen and Schwarz. Choosing \(p>8\) makes this \(o(|U|^2)\), since \(\rho_U=O(|U|^{1/2})\). The reference \(h^2\) integral on the same exceptional set is negligible by its fourth moment. Consequently
\[
 \|P_\epsilon F\|_2^2=\frac1{2c^2}\int_{U^2}|A_F(x,y)|^2\,dx\,dy
                           +o(|U|^2).                                    \tag{5}
\]
Polarization gives the bilinear version. Normal coordinates of the smooth two-sided collar and bounded convergence off the surface diagonal yield (1).

## Strict signal and attainment by ordinary magnetic quadratics

For fixed distinct \(x,y\in\Sigma\), the regular four-point covariance as a function of the other two distinct labels \(p,z\) is nonnegative by GKS and real analytic off all coincidences. Its domain is connected. It cannot vanish identically: as \(p\to x,\ z\to y\), GKS bounds the four-point moment below by \(K(p-x)K(z-y)\), whereas the subtracted \(K(x-y)K(p-z)\) stays bounded. Each nonzero Yukawa mixture diverges at zero. Thus its integral against nonzero positive smooth \(f,g\) on any two disjoint open support interiors is strictly positive at this \(x,y\). The external white covariance contributes no term for these disjoint probes. This proves strict positivity in (2).

The orthogonal projection formula in the observed \(L^2\) gives the exact minimum variance \(q^2/\|P_\epsilon F\|_2^2\). The leading value can already be attained using centered ordinary magnetic quadratics. Form \(Q_X(H)\) on \(U^2\) with \(H=A_F|_{U^2}\). Its covariance with \(F\) is \(\int_{U^2}|A_F|^2\). The internal white delta cancels by centering and there are no white cross pairs. By the [magnetic quadratic bounds](quadratic-bulk-force.md),
\[
 2c^2\|H\|_2^2\le \operatorname{Var}Q_X(H)
             \le 2(c+\|K_U\|_{\rm op})^2\|H\|_2^2,\qquad
 \|K_U\|_{\rm op}\le \|K\|_{L^2(U^2)}\longrightarrow0 .
\]
Rescale to the desired \(q\). At each fixed collar width approximate \(H\) in \(L^2(U^2)\) by finite smooth symmetric product kernels compactly supported there, with an arbitrarily small relative error. Use the corresponding centered products of the original lattice magnetizations. Their variances and their readings against the unchanged bulk probes converge on the same tangent; a slow mesh diagonal followed by decreasing collar widths attains (2). These quadratics can use both endpoints anywhere in the collar.

For several even words \(F_i\), let \(G^\Sigma_{ij}=\int_{\Sigma^2}A_{F_i}A_{F_j}\). If this finite matrix is positive definite, the minimum variance for a prescribed response vector \(q\) is asymptotic to \(2c^2\epsilon^{-2}q^t(G^\Sigma)^{-1}q\). This follows by inverting the finite predictor Gram matrix in (1). A linear combination of the same ordinary collar quadratic kernels attains this leading value simultaneously, by the finite Gram system using their exact pairings with each \(F_i\). A null vector of \(G^\Sigma\) with nonzero pairing against \(q\) instead forces \(\epsilon^2\operatorname{Var}\to\infty\) for any such magnetic representative. The criterion retains true interacting four- and higher-point moments in the surface matrix.

There is an additional cost when the two spin positions in each ordinary quadratic must themselves stay close. If \(H\) is supported where \(|x-y|<\delta\) inside \(U_\epsilon^2\), Cauchy–Schwarz and the white lower variance bound give
\[
 |\operatorname{Cov}(Q_X(H),F)|^2\le
 \frac{\operatorname{Var} Q_X(H)}{2c^2}
 \int_{U_\epsilon^2\cap\{|x-y|<\delta\}} |A_F(x,y)|^2\,dx\,dy .
\]
The last integral is \(O(\epsilon\delta^2\min\{\epsilon,\delta\})\) for small \(\delta,\epsilon\). Indeed \(A_F\) is bounded, \(|U_\epsilon|=O(\epsilon)\) and \(\sup_x |B(x,\delta)\cap U_\epsilon|=O(\delta^2\min\{\delta,\epsilon\})\) by a finite tubular atlas. Thus a quadratic with a prescribed nonzero reading must have variance at least of order \(\epsilon^{-2}\delta^{-2}\) for \(\delta\ge\epsilon\), and \(\epsilon^{-1}\delta^{-3}\) for \(\delta\le\epsilon\). This extra cost concerns magnetic \(L^2\) kernels and their sequential native lifts. A microscopic operator without such a magnetic limit is outside this estimate.
