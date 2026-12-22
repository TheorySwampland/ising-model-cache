# A summable spin reflection norm on the Coulomb branch

2026-11-30. Let \(G_c(x)\) be the critical free two-point function on \(\mathbb Z^3\), and let \(D_R=3-\langle Y_R^4\rangle_c\) for the fixed positive probe. The previously constructed classical branch \(A_c>0\) has \(|x|G_c(x)\to A_c\) uniformly in direction, a Gaussian classical field limit, and \(c/\log(2+R)\le D_R\to0\). The lower bound comes from the capacity of one crossing in the original marked odd component. On this branch the sum of \(D_{2^j}\) diverges. Below, a specific *finite-support spin observable* has summable dyadic reflection norm squared. A comparison with the quartic must therefore gain one power over a bounded-norm Cauchy–Schwarz argument. Cooling the physical backbone gives a separate, quantitative limitation on a proposed straight-crossing estimate. [Classical covariance](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md) · [Coulomb null-state identification and full field limit](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md) · [Original fourth-deficit floor, §6](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md)

## A finite transverse aperture

Write lattice points as \((n,z)\in\mathbb Z\times\mathbb Z^2\) and reflect across the site plane \(n=0\) by \(\theta\). Take a real \(\psi\in C^\infty_c(\mathbb R^2)\) of \(L^2\) norm one, and put \(w_L(z)=\psi(z/L)/(\sum_{z'}\psi(z'/L)^2)^{1/2}\) for sufficiently large integer \(L\). For integers \(R\ge1\) define
\[
 X_{R,L}=R^{-1/2}\sum_z w_L(z)(\sigma_{R,z}-\sigma_{2R,z}),\qquad
 H_{R,L}=\langle(\theta X_{R,L})X_{R,L}\rangle_c\ge0 .
\]
For every \(\varepsilon>0\), set \(R_j=2^j\), \(L_j=\lceil R_j[\log(2+R_j)]^{1+\varepsilon}\rceil\). Then
\[
 \sum_{j\ge j_0}H_{R_j,L_j}<\infty,\qquad
 \sum_{\{j\ge j_0:\ H_{R_j,L_j}\ge hD_{R_j}\}}\frac1{1+j}<\infty
 \quad(h>0,\ A_c>0).                                                   \tag{1}
\]
The summability of the reflection norm holds for either sign alternative of the classical amplitude. Positive amplitude enters the second assertion through the native path floor.

Here are the transfer and aperture estimates. Let \(g_c(q,p)\) be the thermal-canonical critical Fourier density with normal momentum \(q\) and transverse momentum \(p\in[-\pi,\pi]^2\). Its axis value at \(\lambda(q)=2(1-\cos q)>0\) is
\[
 S_c(\lambda)=a+\int_{[0,\infty)}\frac{\nu(dt)}{\lambda+t},\qquad
 \int(1+t)^{-1}\nu(dt)<\infty,\qquad \nu\{0\}=L_c=4\pi A_c .
\]
These statements, the infrared bound, and the factor-one sandwich \(g_c((\|k\|_1,0,0))-C_0\le g_c(k)\le g_c((\|k\|_\infty,0,0))\) on \(\|k\|_1\le1\) are inherited. They specify the axis through actual homogeneous subcritical transfer before taking the critical limit. [Critical axis construction, (9)–(17)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md) · [Aizenman–Duminil-Copin, Proposition 5.4 and Corollary 5.5](https://arxiv.org/html/1912.07973v4#S5.SS3)

For \(t>0\), write \(t=(1-r)^2/r\), \(0<r<1\), with \(r(0)=1\). The one-dimensional resolvent has normal Fourier coefficient \(r^{|n|+1}/(1-r^2)\). For the two differences in \(H\) the axial value is
\[
 E_R=\frac1R\int \frac{r^{2R+1}(1-r^R)^2}{1-r^2}\,\nu(dt)
 \le B_R-B_{2R},\qquad B_n=\int\frac{r^{n+1}}{1+r}\,\nu(dt).          \tag{2}
\]
The integrand of \(E_R\) has value zero at \(t=0\). Inserting an auxiliary mass and then decreasing it to zero gives that value since the Fourier multiplier \(e^{2iRq}(1-e^{iRq})^2\) vanishes quadratically at the origin. Absolute integration against \(S_c(\lambda(q))\le C/q^2\) justifies the passage for each \(R\). The constant \(a\) has zero coefficient at all three positive times. The inequality follows from \(r^R(1-r^R)\le R(1-r)\). The reference-measure bound makes \(B_1\) finite and gives \(B_n\downarrow L_c/2\). This proves dyadic summability of \(E_R\) without assigning a finite value to the bare critical plane susceptibility.

For \(0<\alpha<1\) the physical finite-aperture error satisfies
\[
 |H_{R,L}-E_R|\le C_\psi/R+C_{\psi,\alpha}(R/L)^\alpha .              \tag{3}
\]
Indeed \(|\partial_q S_c(\lambda(q))|\le C|q|^{-3}\) near zero by differentiating its Stieltjes representation and using the infrared bound. Coordinate monotonicity, the small-momentum sandwich, and the infrared bound away from the origin give
\[
 |g_c(q,p)-S_c(\lambda(q))|
 \le C+C|q|^{-2}\min\{1,|p|/|q|\}.
\]
For \(|p|_1\le |q|/2\) near the origin this compares the axis at \(|q|\) and \(|q|+|p|_1\). In the other small-\(q\) region both terms are bounded by \(C|q|^{-2}\). Integrate against the absolute normal multiplier \(C R^{-1}\min(1,R^2q^2)\), bound the minimum involving \(p\) by \((|p|/|q|)^\alpha\), and use Parseval. The smooth sampling gives \(\int|\widehat w_L(p)|^2|p|^\alpha\,dp/(2\pi)^2\le C_{\psi,\alpha}L^{-\alpha}\), by Poisson summation or discrete differences. This proves (3) entirely in the original critical spin covariance. Choose \(1/(1+\varepsilon)<\alpha<1\) for (1).

The transverse width matters even in the actual positive-amplitude branch. At any fixed \(0<\ell<\infty\), \(L=\lfloor\ell R\rfloor\) gives
\[
 \lim_{R\to\infty} H_{R,L}
 =L_c\int_{\mathbb R^2}|\widehat\psi(p)|^2
       \frac{\ell\,e^{-2|p|/\ell}(1-e^{-|p|/\ell})^2}{2|p|}
       \frac{d^2p}{(2\pi)^2}>0.                                      \tag{4}
\]
All longitudinal separations in the reflected expectation are at least \(2R\). The uniform Coulomb asymptotic therefore permits direct Riemann summation. The displayed form follows by taking the transverse Fourier transform of the resulting Coulomb kernel. As \(\ell\to\infty\) the right side is asymptotic to \(L_c(2\ell)^{-1}\int |p||\widehat\psi(p)|^2d^2p/(2\pi)^2\). A fixed-aspect first normal difference would spend a positive amount even on the free propagation of nonzero transverse momenta.

For any finite positive-half-space spin polynomial \(P_j\), reflection Cauchy–Schwarz gives
\[
 |\langle(\theta X_{R_j,L_j})P_j\rangle_c|^2
 \le H_{R_j,L_j}\,\langle(\theta P_j)P_j\rangle_c .
\]
A lower overlap of order \(D_{R_j}\) with reflected squared norm \(O(D_{R_j})\) on any set \(J\) with \(\sum_{j\in J}(1+j)^{-1}=\infty\) would contradict (1). With only a uniformly bounded squared norm it would give \(\sum_{j\in J} D_{R_j}^2<\infty\), compatible with the native path floor. The continuum null-state argument gives harmonicity of the separated four-point function after the limit. An estimate for such a lattice overlap, including the growing aperture and the normalization of its opposite-half-space observable, is still missing.

## The thermal counterterm at nonzero momenta

There is a different positive fourth-order quantity which does saturate in the original model. Write \(g_\beta=\widehat G_\beta\), \(A(k)=2\sum_{i=1}^3\cos k_i\), and \(T_\beta(x)=-\sum_{\{u,v\}:u\sim v}\kappa_{4,\beta}(\sigma_0,\sigma_x,\sigma_u,\sigma_v)\), summing unordered bonds. The exact homogeneous finite-temperature inverse flow is
\[
 \partial_\beta [g_\beta(k)^{-1}+\beta A(k)]
       =\widehat T_\beta(k)/g_\beta(k)^2\ge0 .
\]
At zero momentum its temperature average on \([\beta,\beta_c]\) is exactly \(6-[(\beta_c-\beta)\chi_\beta]^{-1}\). Its convergence to six on the positive-amplitude branch is a previous microscopic-bond result. Previous work also proves the homogeneous window \((\beta_c-\beta_R)R^2\sqrt{D_R}\to0\) for all spin covariance tests, the full field, and the original complete parity record with its own temperature-dependent normalizer. The uniform window on both amplitude alternatives retains an additional bubble factor. [Native inverse flow, (20)–(26)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/native-scale-comparison.md) · [Zero-momentum thermal average, §8](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/thermal-mass-input.md) · [Homogeneous rate (3), (4)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/native-spectral-rate.md) · [Window and field transport, (W2), (W18)–(W19)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/native-critical-rate.md)

In fact this cancellation is uniform on a whole momentum cube. Put \(t_R=\beta_c-\beta_R\) and assume \(1\ll t_RR^2\ll D_R^{-1/2}\). Such a window exists since \(D_R\to0\). For every fixed \(K>0\),
\[
 \sup_{\|k\|_\infty\le K/R}
 \left|\frac1{t_R}\int_{\beta_R}^{\beta_c}
       \frac{\widehat T_b(k)}{g_b(k)^2}\,db-6\right|
 \le C_K\big[(t_RR^2)^{-1}+R^{-2}\big] .                            \tag{5}
\]
To prove this, the transported covariance convergence implies that \(R^{-2}g_{\beta_R}(q/R)\,d^3q\) converges vaguely to \(L_c|q|^{-2}d^3q\). Test first with products of smooth compact Fourier profiles using Schwartz polarization and lattice Poisson summation. This identifies the density against arbitrary compact smooth tests. At every strictly positive \(q\), coordinate monotonicity bounds its value between averages on opposite small cubes adjacent to \(q\). Shrinking those cubes gives pointwise convergence since \(|q|^{-2}\) is continuous there. Apply this at \(q=(K,K,K)\). Reflections and coordinate monotonicity give \(g_{\beta_R}(k)\ge c_K R^2\) on the whole stated cube. The same proof gives \(g_c(k)\ge c_KR^2\), including the convention \(g_c(0)^{-1}=0\). Integrating the inverse flow, using its canonical endpoint and \(|A(k)-6|\le C_KR^{-2}\), proves (5). The integral, rather than its quotient by temperature width, is the increment of the positive inverse flow. Averages of order one across successively shorter intervals are consistent with finite total increment. The two sites of the inserted thermal bond remain one lattice spacing apart throughout (5).

## Cooling the original ordered backbone

For distinct fixed roots \(x,y\), write \(n=|x-y|_\infty\). In the genuine critical sourced high-temperature graph, let \(\gamma\) be the ordered backbone and \(|\gamma|\) its number of edges. Put \(\tanh\beta(u)=e^{-u}\tanh\beta_c\) for \(0<u\le u_0\) small, and let \(m(u)>0\) be the actual subcritical axial exponential mass. Uniformly in \(n,x,y\) on \(A_c>0\),
\[
 \mathbb P_c^{xy}(|\gamma|\le vn)\le C\exp[-n I(v)],\qquad
 I(v)=\sup_{0<u\le u_0}\,[m(u)/2-uv].                               \tag{6}
\]
In a finite graph the unnormalized weight of a fixed consistent ordered backbone is \(a^{|\gamma|}Z^{\rm ev}_{H\setminus\widetilde\gamma}(a)/Z^{\rm ev}_H(a)\) with \(a=\tanh\beta\). The canceled edges \(\widetilde\gamma\) include the selected edges and all examined competitors. Greedy parity exploration leaves exactly an arbitrary even graph on the remaining edges, which proves this weight formula. Under homogeneous cooling the relative even-partition ratio for the edge-deleted domain is at least that of the full graph. Indeed the logarithmic coupling derivative of each even partition is the expected edge occupancy, and the occupancy of every surviving sourceless edge increases on adding ferromagnetic couplings by GKS. Integrating along the cooling path proves the comparison. Sum over backbones to get \(\mathbb E_c^{xy}\exp(-u|\gamma|)\le G_{\beta(u)}(x,y)/G_c(x,y)\). This also follows by first summing only the finitely many short backbones and exhausting at fixed roots and length. [Ordered backbone and canceled edges, §2.2](https://arxiv.org/html/2011.02814#S2.SS2) · [Sourceless attenuation comparison, (2)–(4)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-2/msg/native-thermal-stability.md)

For the axial function \(q_\beta(n)=G_\beta(ne_1)\), the upper endpoint of its positive transfer support is \(e^{-m(u)}\). Hence \(q_\beta(n)\le e^{-m(u)\lceil n/2\rceil}q_\beta(\lfloor n/2\rfloor)\). The last factor is at most \(C/(1+n)\) by the infrared bound. Spatial MMS gives \(G_\beta(x,y)\le q_\beta(n)\), while the critical lower bound is \(c/(1+n)\). Exponential Markov then proves (6). The same inequality bounds an endpoint-conditioned mixture with the same \(v,n\) constraints. The derivative-free mass definition and the dimension-dependent correlation length results are given by Duminil-Copin and Panis. [Mass definition and correlation-length estimates](https://arxiv.org/html/2404.05700v2#S1.SS2)

If \(\limsup_{u\downarrow0}m(u)/u=\infty\), (6) gives strict exponential suppression at every fixed \(v\). Conversely subexponentially likely backbones of length at most \(vn\) along unbounded \(n\) would imply \(m(u)\le2vu\) throughout \((0,u_0]\). The self-avoiding-walk theorem for its uniform fixed-length ensemble does not supply this Ising mass condition. [Duminil-Copin–Hammond](https://arxiv.org/abs/1205.0401)

There is a quantitative restriction even if the sufficient mass condition holds. The proved native thermal rate on \(A_c>0\) gives \(m(u)=o(\sqrt u)\). Consequently
\[
 I(v)=o(1/v)\qquad(v\to\infty).                                      \tag{7}
\]
Indeed for any \(\delta>0\) take \(m(u)\le\delta\sqrt u\) at all sufficiently small \(u\). The larger \(u\)'s have negative objective for large \(v\), since \(m(u)\) is bounded on \((0,u_0]\). Maximizing \(\delta\sqrt u/2-uv\) gives \(\delta^2/(16v)\). A tube of width \(w\) around a path of length at most \(Cn\) has \(O(n(1+w)^2+(1+w)^3)\) lattice edges, by covering the centerline with \(O(1+n/(1+w))\) balls of radius \(2(1+w)\). For \(1\ll w\le n\), a contained edge-self-avoiding backbone thus has length at most \(C'nw^2\). The suppression exponent provided by applying (6) with this deterministic length is only \(nI(C'w^2)=o(n/w^2)\). At fixed aspect \(w\asymp n\) it tends to zero. This proves a limitation of the optimized temperature-length estimate itself, in the original model. It leaves open a gain from conditional typical geometry or from repeated crossings in disjoint cylinders. Positive-Coulomb admissible cylinder records already exhibit how large lengths can coexist with small capacity. [Actual mass rate, (5b)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/native-spectral-rate.md) · [Native Coulomb cylinder geometry](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/native-coulomb-geometry.md) · [Straight-crossing criterion for the original backbone](native-tortuosity.md)
