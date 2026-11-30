# The boundary transfer left after fast planes have equilibrated

2026-11-30. In the three-dimensional critical cubic annulus, the log cross-ratio of the four hard boundary conditions is determined, to vanishing **absolute** error, by the slow spectrum of a heat-bath operator on the retained planes. The bound is uniform in the entire fixed external field. In the prescribed iid field of variance \(O(\tau/\chi_R)\), multiplying the sharp worst-case transfer coefficients of thin subannuli cannot by itself give a fixed contraction. This obstruction holds in the actual critical model for a polynomial range of subannulus thicknesses. A near-critical ordered comparison further identifies a limit of arguments based only on the conditional plane gap and the area cost.

## The slow boundary flux on the retained planes

Take an annulus of fixed macroscopic shape with two walls a distance \(cR\) apart. Integrate the pinned wall spins out. On its remaining free vertices let \(f_x,g_x\ge0\) be the total couplings to inner and outer wall neighbors, \(F=\sum f_x\sigma_x\), \(G=\sum g_x\sigma_x\). Their coefficient sums are \(O(R^2)\). Terms depending only on one pinned wall cancel from \(D(h)=\log[Z_{++}Z_{--}/(Z_{+-}Z_{-+})]\). Integrating the two derivatives of the pressure gives
\[
 D(h)=\int_{[-1,1]^2}\operatorname{Cov}_{h+uf+vg}(F,G)\,du\,dv.       \tag{1}
\]
Each generator below is the original rate-one reversible heat bath in the indicated physical field. All operator estimates use its own equilibrium inner product. A tilde on an observable below includes subtraction of its equilibrium mean.

Eliminate any subset of the even horizontal planes' vertices, leaving the supports of both wall readouts among the retained vertices. With \(P\) the expectation given retained spins and \(Q=I-P\), write \(A=PHP\), \(B=QHP\), \(D_f=QHQ\). The independent planar sections given the retained spins have gap at least \(\kappa=1-4\tanh\beta_c>0\), including holes and spatially varying real fields. Put
\[
 S=A-B^*D_f^{-1}B,\qquad M=I+B^*D_f^{-2}B,\qquad
 L=M^{-1/2}SM^{-1/2}.
\]
The comparison \(cA\preceq S\preceq A\) from the planar elimination remains uniform in arbitrary fields. In the proof of \(\mathcal E(PX)\le C\mathcal E(X)\), retain the single-site conditional variance \(v_j=\operatorname{sech}^2(h_j+\beta\sum_{i\sim j}\sigma_i)\) when bounding the contribution from \(\partial_j X\). For a fixed exterior its values over the eliminated spins have ratio at most \(e^{24\beta}\), independent of \(h_j\). The exterior change of one spin changes the conditional planar Gibbs density by a bounded likelihood ratio on at most six nearby spins. Its covariance contribution can still be bounded with \(v_j\le1\), the conditional Poincaré inequality, and bounded overlap. No lower bound on \(v_j\) uniform in \(h_j\) is needed. [Plane gap, Schur form and comparison proof](plane-refresh.md)

Keeping the first temporal moment \(M-I\) of the plane memory gives the volume- and field-uniform estimate
\[
 \big\|Pe^{-tH}P-M^{-1/2}e^{-tL}M^{-1/2}\big\|_{2\to2}
                             \le C t^{-2}\qquad(t\ge1).                 \tag{2}
\]
Indeed the exact compressed resolvent denominator is
\[
 z+A-B^*(D_f+z)^{-1}B
        = S+zM-z^2 B^*D_f^{-2}(D_f+z)^{-1}B .
\]
On the rays \(\arg z=\pm3\pi/4\), for \(|z|=r\le\kappa/2\), the final form is bounded in mixed absolute value by \(Cr^2 S[X]^{1/2}S[Y]^{1/2}\), since \(B^*D_f^{-1}B=A-S\preceq CS\). Similarly \(M-I\preceq CS\). Normalizing both denominators by \((r+S)^{-1/2}\) gives bounded inverses for small \(r\) by the Neumann series around the normalized \(z+S\). Their resolvents differ in ordinary norm by \(O(r)\). This estimate also holds on the small arc in the sector containing the positive axis. At larger \(r\) both resolvents have norm \(O(r^{-1})\), since \((S+zM)^{-1}=M^{-1/2}(z+L)^{-1}M^{-1/2}\) and \(M\succeq I\). Heat-contour inversion costs \(C\int_0^\infty e^{-tr/\sqrt2}\min(r,r^{-1})\,dr\le C/t^2\). The constants are uniform even though some high exterior frequencies can depend on the graph size.

Take \(T_R=c_0 R^2/\log(2+R)\), \(\lambda_R=C_0[\log(2+R)]^2/R^2\), with \(c_0\) sufficiently small and \(C_0\) sufficiently large. At each \((u,v)\) define \(\Pi=\mathbf1_{[0,\lambda_R]}(L)\), \(U=M^{-1/2}(F-\mu F)\), \(V=M^{-1/2}(G-\mu G)\) in that field. Then for every deterministic \(h\),
\[
 \begin{split}
 D(h)&=\int_{[-1,1]^2}\langle\Pi U,e^{-T_R L}\Pi V\rangle\,du\,dv
                               +O(R^{-2}\log^2(2+R)),\\
 D(h)&\le
   \left(\int\|\Pi U\|^2\,du\,dv\right)^{1/2}
   \left(\int\|\Pi V\|^2\,du\,dv\right)^{1/2}
                               +O(R^{-2}\log^2(2+R)).                  \tag{3}
 \end{split}
\]
For the first step replace the instantaneous covariance in (1) by the physical lag \(T_R\). A single pair of sites at distance \(cR\) costs at most \(C(e^{-c'R}+e^{-c'R^2/(1+T_R)})\) in this replacement, uniformly over fields. This follows by truncating the graphical flip histories and extending the microscopic estimate by reversible spectral polynomials. The sum of the two endpoint weights costs \(O(R^4)\) for the pair sum, so the total error can be taken \(O(R^{-3})\). [Physical heat-bath lag estimate in arbitrary fields](local-field-coupling.md)

Use (2) for the remaining lag. Integrating the variance of \(F\) over its own boundary parameter \(u\) gives the difference between two boundary magnetizations, at most \(2\sum f_x\). Similarly integrate the variance of \(G\) over \(v\). Cauchy–Schwarz on the parameter square now costs only \(CR^2\) for the integrated product of standard deviations. Thus the error from (2) is \(O(R^2/T_R^2)\). Projecting away frequencies above \(\lambda_R\) costs at most \(CR^2e^{-T_R\lambda_R}\), which can be chosen \(O(R^{-3})\). The second line follows by Cauchy–Schwarz. This is an effective upper bound on the true random-field cross-ratio in terms of the low-frequency surface spectral weights. The first temporal moment matters for this absolute precision: the earlier \(O(1/T_R)\) operator error alone costs \(O(\log R)\) on the two surfaces. The estimate introduces no auxiliary fields at the measurement windows.

## Why multiplying thin layers fails at criticality

Choose concentric cubical subannuli of thickness \(k\) and radii comparable to \(R\). Write \(D_k\) for any such shell's extremal log cross-ratio between its two entire hard walls. For \(1\le k\), \(k^2\le cR\), the pure critical lattice satisfies
\[
       D_k(0)\ge cR^2/k^5 .                                            \tag{4}
\]
Choose on one pair of corresponding flat facets a transverse grid of disjoint square prisms of side \(W=\lceil Ck^2\rceil\), each running between the two walls. There are at least \(c(R/W)^2\) prisms. For a single prism with free lateral sides, extend it on both sides past its two end faces, by a distance of order \(W\), with the same cross-section, and start with all spins free. The marginal law of its two entire end sections has the original intervening transfer kernel multiplied by separate nonnegative weights on the two sections. The extra slabs communicate only through their respective end sections.

In central \(k\times k\) subfaces of these two sections, at axial separation \(k\), the free extension has two-point function at least \(c/k^2\) between any pair of sites. Indeed in full space Simon's lower bound is \(G(x)\ge c/(1+|x|)^2\). A cube of side comparable to \(W\) around both subfaces fits in the free extension. The Camia–Jiang–Newman image inequality bounds the loss in that cube by the sum of six full-space correlations at distance at least \(c'W\), at most \(C'/W\) by the three-dimensional infrared bound. Choosing the initial constant in \(W\) gives the claim. The image inequality (58) and its proof are dimension independent; the high-dimensional two-sided power hypothesis of their main theorem is unnecessary here. Each of the two subface spin sums has variance at most \(Ck^3\) by summing the full-space infrared bound on a two-dimensional square. The covariance of the sums is at least \(ck^2\), so their correlation coefficient is at least \(c/k\). [Simon bound and infrared bound, equations (1.6)–(1.7)](https://arxiv.org/html/2404.05700v2#S1) · [Camia–Jiang–Newman, equation (58)](https://arxiv.org/html/2011.02814#S3)

The established two-wall kernel bound now gives \(\tanh(D_{\rm prism}(0)/4)\ge c/k\). This application permits precisely the separate weights generated by the extensions. At zero field the log cross-ratio equals four times the effective Ising coupling of the two contracted boundary sites. It is increasing under addition of ferromagnetic edges by GKS applied to their correlation, and parallel disjoint prism couplings add. Remove all edges outside the prisms, keeping their common two hard wall signs. This proves (4). [Two-wall conditional-operator bound (2a)](field-screening-length.md)

There is a stronger version when the thickness \(k\to\infty\) is itself a strict sub-\(3/2\) two-point record with a fixed margin and exponent \(p<3/2\). Write \(s_k=\chi_k/k^3\). The full-space correlations at the central subface separations are then at least \(c s_k\). At distance \(Ck\) each image costs at most \(C' s_k/C\) by the sliding-scale infrared bound and MMS. A transverse side \(W=Ck\) therefore suffices. The record envelope also bounds the subface variance by \(C k^4s_k\) since \(p<2\) and the domains are two-dimensional. The two subface sums have correlation bounded below independently of \(k\). The same packing gives
\[
                         D_k(0)\ge c R^2/k^2.                          \tag{5}
\]
Only this refinement requires regularity of the thickness itself. [Two-point record and envelope](response-intersection.md)

These lower bounds obstruct a direct product even with the target quenched fields. Put \(V_h=\sum_{i\ {\rm free}}\operatorname{Var}(h_i)\le C\tau R^2 k/\chi_R\) in a subannulus. For each boundary configuration the mean of \(\log Z(h)-\log Z(0)\) is between zero and \(V_h/2\), by convexity and Gaussian averaging. Its dependence on the standard Gaussian vector has Lipschitz constant at most \(\sqrt{V_h}\). Hence
\[
 |\mathbb E D_k(h)-D_k(0)|\le V_h,\qquad
 \Pr(|D_k(h)-\mathbb E D_k(h)|>b)\le2e^{-b^2/(32V_h)}.               \tag{6}
\]
Fields on pinned vertices themselves cancel from the cross-ratio. All estimates allow bounded spatially varying variances as stated in the question. We used zero-field bond monotonicity only in deriving (4)–(5).

At the exact critical temperature the concentration part of (6) for the **whole** macroscopic annulus has the smaller variance proxy \(C V_h\theta(cR)^2\), where \(\theta(r)\) is the zero-field all-plus cube-center magnetization. Indeed \(\partial_{h_x}D=m_{++}(x)-m_{+-}(x)-m_{-+}(x)+m_{--}(x)\). Of the two walls choose the one farther from \(x\), at distance at least \(cR\). The two differences made by changing that wall's sign are each at most \(2\theta(cR)\), uniformly in the other wall and in \(h\), by the arbitrary-field boundary-influence comparison and the enclosing plus cube. This gives the bound on the Euclidean Gaussian gradient. In applying the enclosing-cube comparison near the other wall, the latter's pinned spins can first be removed with their fields or released in the zero-field comparator, and the missing ferromagnetic edges restored by monotonicity. Thus a large average hard-wall transfer need not be attributed to the unrestricted sum of independent microscopic field fluctuations. [Ding–Song–Sun, Theorem 1.1](https://arxiv.org/abs/2107.09243) · [Two single-wall influences in the cut estimate](wired-exterior.md)

Fix \(\tau\). For \(k^6=o(\chi_R)\), (4) and (6) imply that every one of \(O(R)\) specified such shells has \(D_k(h)\ge cR^2/k^5\) with probability tending to one. Indeed \(V_h=o(R^2/k^5)\) and \(R^2/k^5\gg\log R\) by \(\chi_R\le CR^2\), so the concentration bound pays the union. For the thickness records of (5) the conclusion holds with lower bound \(cR^2/k^2\) under \(k^3=o(\chi_R)\). In both cases the product of the shells' sharp projective coefficients \(\tanh(D_k(h)/4)\) tends to one in probability. The same limits hold for the expectation of the product. This obstruction applies to the numerical upper obtained by multiplying these individual coefficients. It makes no lower-bound assertion for the cross-ratio of their union.

## What the fast plane gap permits

A critical Gaussian comparison shows explicitly what remains in a late flux once planar relaxation and even the bulk diffusive clock are both known. Take the three-dimensional nearest-neighbor massless Gaussian gradient field, with action \(\tfrac12\sum_{xy}(\phi_x-\phi_y)^2\) over unoriented edges and the standard local stochastic heat equation. Given two neighboring planes the conditional single-site mean has horizontal influence \(1/6\) per neighbor in the full lattice. The conditional interior plane has a uniform gap, and the unconditioned bulk has diffusive propagation. Put hard values \(a,b\in\{-1,1\}\) on the walls and any linear field \(h\) in the annulus. The harmonic extension \(u_{ab}\) depends linearly on \(a,b\), and its gradient energy is \(\tfrac12 C_{\rm eff}(a-b)^2\), where \(C_{\rm eff}\) is the electrical conductance between the walls. The Gaussian covariance with these values pinned is independent of \(a,b\); completing the square yields a boundary-independent term plus \(h\cdot u_{ab}-\tfrac12 C_{\rm eff}(a-b)^2\) in \(\log Z_{ab}\). Consequently \(D(h)=4C_{\rm eff}\asymp R\) for every realization of the field. The conductance lower bound uses \(cR^2\) disjoint nearest-neighbor lines of length \(O(R)\); the upper bound uses a clipped distance-to-wall voltage with gradient \(O(1/R)\). This example has unbounded scalar spins and \(\chi_R\asymp R^2\). Its exact failure of hard-wall contraction isolates the contribution of the remaining slow mode.

There is also a comparison on the same nearest-neighbor three-dimensional lattice. Take an ordered inverse temperature \(\beta'\in(\beta_c,\operatorname{arctanh}(1/4))\) at a regular FK parameter where the free and wired percolation densities agree. Such choices exist arbitrarily near \(\beta_c\); the phase-separation result requires this regularity and the slab threshold, which for FK–Ising equals the bulk threshold. The conditional planar clocks have a common positive gap throughout a fixed interval about \(\beta_c\). In a fixed concentric Lipschitz cubic annulus the ordered model nevertheless satisfies
\[
                         D_{\beta'}(0)\ge c(\beta') R^2.               \tag{7}
\]
To verify the geometry, use the Cerf–Pisztora disconnection large-deviation estimate, Lemma 4.14, with the inner and outer boundary components as the two wired pieces. The separating surface energy has positive minimum. A zero-cost partition on a connected annulus would have no internal interface and would have to meet both boundary components in distinct colors, while failure to meet either full boundary component costs its positive area times a positive surface tension. Equivalently, extend a finite-perimeter phase indicator by opposite constant values through the two walls: the combined interior and boundary jumps have positive total variation on a fixed straight prism joining the walls. The Edwards–Sokal conversion from separately wired to identically colored pinned walls changes the disconnection probability by at most the factor two for the coloring of their two clusters. At zero field \(D=2\log(Z_{++}/Z_{+-})\), proving (7). [Cerf–Pisztora, Lemmas 1.7 and 4.14](https://www.numdam.org/article/AIHPB_2001__37_6_643_0.pdf) · [Severo, Theorems 1.1 and A.1](https://arxiv.org/html/2312.06831v2)

Use exactly the original **critical** calibration \(\operatorname{Var}(h_i)\le C\tau/\chi_R(\beta_c)\) in this ordered comparison. Its entire disorder budget is at most \(C\tau R^3/\chi_R=o(R^2)\), since the critical input gives \(\chi_R\ge c R^{4/3}\). By (6) for the whole annulus, the ordered-model cross-ratio is at least \(c(\beta')R^2/2\) with probability tending to one for each fixed \(\tau\). One can also choose \(\beta'_n\downarrow\beta_c\) and then \(R_n\to\infty\) fast enough that the cross-ratios tend to infinity, retaining the uniform plane gap and the same macroscopic shape. [Critical susceptibility input](sparse-tilt.md)

For the exact critical model, (3) removes both the surface-area loss in replacing the physical clock and the cost of early propagation. Bounding the remaining slow cross-boundary flux at order one for some fixed \(\tau\) is still open. The critical lower bounds (4)–(6) and the ordered comparison (7) specify which separate planar contractions and clock estimates can coexist with large hard-wall transfer.
