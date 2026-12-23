# A summable reflection norm for every local spin Laplacian

2026-11-30. Let \(L=-\Delta_{\rm lat}\) be the positive nearest-neighbour lattice Laplacian and \(\mu_c\) the original three-dimensional zero-field critical Ising state. Take a coordinate or face-diagonal site reflection \(\Theta\) through the origin, and \(g\in C_c^\infty\) with support strictly in its positive half-space. Write \(g_R(x)=g(x/R)\) and
\[
 X_R(g)=R^{-5/2}\sum_x R^2(Lg_R)(x)\sigma_x,\qquad
 e_R(g)=\langle(\Theta X_R(g))X_R(g)\rangle_c .
\]
Then
\[
 \boxed{\displaystyle
 \sum_{j\ge j_0}\sup_{2^j\le R\le 2^{j+1}} e_R(g)<\infty .}           \tag{1}
\]
The bound is uniform for test functions in a bounded smooth family supported in the same compact positive-half-space set. Translation handles lattice translates of each mirror, including those approximating a fixed macroscopic plane. The proof below uses the spatial infrared bound \(0\le G(x)=\langle\sigma_0\sigma_x\rangle_c\le C/(1+|x|)\), cubic symmetry, and the exact coordinate and diagonal site reflections of the physical spin measure. It applies whichever value the classical Coulomb amplitude takes. [Infrared and MMS bounds](https://arxiv.org/html/2404.05700v2#S1.SS1) · [Native site-mirror construction, §3](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/axial-cone-tangent-rotation.md)

## Positive transverse weights on nine mirrors

Let \(b=(\delta_{-1}+2\delta_0+\delta_1)/4\) on \(\mathbb Z\), and take \(P=b^{*2}\otimes b^{*2}\otimes b^{*2}\) on \(\mathbb Z^3\). Set \(U=P*L\sigma\) and \(K(x)=\langle U_0U_x\rangle_c\). This finitely supported averaging commutes with each cubic reflection. It gives \(K=P^{*2}*L^2G\) and \(|K(x)|\le C/(1+|x|)\). It will remove a lattice parity term in the sum.

Use the nine unoriented primitive vectors
\[
 \mathcal V=\{e_i\}_{i=1}^3\ \cup\ \{e_i+e_j,e_i-e_j\}_{1\le i<j\le3}.
\]
For \(v\in\mathcal V\) put \(n=v/|v|\), \(\Lambda_v=\mathbb Z^3\cap v^\perp\). Given \(k\in2\mathbb Z\), let \(t=k/|v|\). Then \(tn=kv/|v|^2\) is a lattice vector, and the whole layer \(\{x:v\cdot x=k\}\) is \(tn+\Lambda_v\). Whenever \(t\ge t_0\) for a fixed \(t_0\) greater than twice the radius of the support of \(U_0\), the function \(z\mapsto K(tn+z)\) is positive definite on \(\Lambda_v\). In fact choose \(a\in\mathbb Z^3\) with \(v\cdot a=k/2\); \(a-\Theta a=tn\). Reflection of the finite sum of the \(U_{a+z}\) with arbitrary coefficients gives precisely its positive quadratic form. The diagonal site plane is a genuine Ising mirror because no nearest-neighbour edge connects its two open sides and its lattice reflection preserves the edge set. The finite symmetric free-volume identity passes to the critical state. Negative \(t\) gives the same assertion by cubic inversion.

For such \(t\) define the absolutely convergent pairing
\[
 B_v(t)=\sum_{z\in\Lambda_v}\frac{t^2}{t^2+|z|^2}\,K(tn+z)\ge0 .      \tag{2}
\]
The weight on the transverse plane is positive definite. More explicitly it is \(\int_0^\infty e^{-s}\exp(-s|z|^2/t^2)\,ds\). For each \(s>0\) the lattice Gaussian has nonnegative Fourier transform by Poisson summation, and the positive-definite \(K(tn+\cdot)\) has a finite positive spectral measure. Absolute convergence against \(|K|\) before integrating \(s\) follows from \(O_t((1+|z|)^{-3})\). This gives (2) and permits spectral pairing even though the weight alone need not be summable.

The central lattice estimate is
\[
             \sum_{\substack{k\in2\mathbb Z\\ t=k/|v|\ge t_0}}
                       t^2 B_v(t)<\infty \qquad (v\in\mathcal V).       \tag{3}
\]
Take a smooth even cutoff \(0\le\eta\le1\) equal to one on \([-1,1]\) and zero outside \([-2,2]\). Give each axis coefficient \(c_v=1\) and each face diagonal \(c_v=2\). The elementary identity
\[
             \sum_{v\in\mathcal V} c_v(n\cdot x)^4=3|x|^4             \tag{4}
\]
follows by adding \((x_i+x_j)^4\) and \((x_i-x_j)^4\). For \(T\ge2t_0\) put
\[
 f_{v,T}(x)=\frac{(n\cdot x)^4}{|x|^2}\eta((n\cdot x)/T),\quad
 F_T(x)=\sum_{v\in\mathcal V} c_v
             \frac{1+(-1)^{v\cdot x}}2 f_{v,T}(x),\quad f_{v,T}(0)=0 .
\]
Then \(\sum_x K(x)F_T(x)\) is exactly the sum of \(c_v t^2\eta(t/T) B_v(t)\) over the signed aligned layers. Set the zero layer term to zero. The total absolute contribution of the finitely many layers with \(0<|t|<t_0\) is bounded independently of \(T\), by \(|K(x)|\le C/(1+|x|)\). For every fixed \(T\), summation by parts is legitimate and gives
\[
 \sum_x K(x)F_T(x)=\sum_x G(x)\,(P^{*2}*L^2 F_T)(x).                  \tag{5}
\]
In fact the individual weights and their fixed shifts decay like \(O_T(|x|^{-2})\) on slabs of bounded width at infinity, sufficient for absolute convergence with the bound on \(G\).

The right side of (5) is bounded independently of \(T\). For the nonoscillating half of \(F_T\), (4) gives exactly \(3|x|^2/2\) on \(|x|\le T\), and \(L^2|x|^2=0\) on the lattice. At \(|x|\ge T-O(1)\) the fourth differences of each \(f_{v,T}\) are \(O(|x|^{-2})\), supported in \(|n\cdot x|\le2T+O(1)\). To see this, differentiate \(s^4\eta(s/T)\) up to four times, getting \(O(T^{4-i})\) after \(i\) derivatives, and differentiate \(|x|^{-2}\) the remaining \(4-i\) times. Finite differences follow by integration, allowing the fixed enlargement. In an annulus of radius \(r\ge T/2\) and outer radius \(2r\) this slab has at most \(C T r^2\) sites, so its total contribution with \(G\) is at most \(CT/r\). Summing over dyadic annuli costs a constant.

For the oscillating term select a coordinate \(i\) with \(v_i\) odd. Modulating the \(i\)-coordinate filter \(b^{*4}\) of \(P^{*2}\) by \((-1)^{x_i}\) turns it into an eighth finite difference up to a shift and a constant, since the symbol is \(\cos^8(k_i/2)\). All other filters and \(L^2\) are finite sums of fixed translations. Thus on \(1\ll |x|\le T/2\) its contribution before multiplication by \(G(x)\) is \(O(|x|^{-6})\), using homogeneity of \(s^4/|x|^2\) under eight derivatives. The finitely many smaller sites cost a constant. On \(|x|\ge T/2\) the same bound is \(O(T^{-4}|x|^{-2})\) inside the enlarged slab, from \(\|\partial_s^i(s^4\eta(s/T))\|_\infty\le C_iT^{4-i}\), \(0\le i\le8\). The two regions are summable against \(G\) with a uniform total. This proves the asserted bound on (5). By (2) each large-layer term on the left is nonnegative. Exhausting \(T\) or using Fatou gives (3) for each of the nine directions.

## From a plane sum to every compact test

Here the Fourier frequency on \(\Lambda_v\) is represented in its dual torus and \(|p|\) means distance to zero there. In (2) the Fourier multiplier for the positive transverse weight obeys
\[
 \widehat h_t(p)\ge c_v t^2\qquad(|p|\le1/t,\quad t\ge t_0).          \tag{6}
\]
Indeed restrict its Gaussian mixture to \(1\le s\le2\) and keep the central reciprocal-lattice term in Poisson summation. All omitted terms are nonnegative. This proof applies directly inside the spectral pairing above. It also covers \(p=0\) even if the full multiplier is infinite there.

We give the transfer argument including the two alternating layers for a face diagonal. Let \(q=|v|^2\in\{1,2\}\), and for each \(d=0,\dots,q-1\) choose a representative \(a_d\) with \(v\cdot a_d=d\). Every site in this class has the unique form \(a_d+lv+z\), \(l\in\mathbb Z,\ z\in\Lambda_v\). Take a fixed integer \(s_0\) so \(U_{a_d+s_0v}\) lies strictly in the positive half-space. In the reflection Hilbert space of the actual spin field, the forward translation by \(v\) is a self-adjoint contraction and tangential shifts are commuting unitaries. Symmetry of the forward shift follows by reflection and translation. For its contraction property, reflected Cauchy–Schwarz gives log convexity under integer shifts of a squared norm, while ordinary stationarity bounds every such norm by the same ordinary second moment. Dyadic iteration proves contraction and descent through null vectors. The joint spectral measure \(\mu_d(dr,dp)\) of the vector \(U_{a_d+s_0v}\) has finite mass and \(-1\le r\le1\). Its matrix coefficients give, for \(h\ge0\),
\[
 K\big((2s_0+2d/q+h)v+z\big)=\int r^h e^{ip\cdot z}\,\mu_d(dr,dp).
                                                                         \tag{7}
\]
The coefficient \(2d/q\) is an integer. For nonnegative even \(h\), the layer in (7) is one of the aligned layers in (3). Define \(E=-\log |r|\), with \(E=\infty\) at \(r=0\). Equations (2), (3), (6) and positive integration give
\[
           \int_{E+|p|\le1}(E+|p|)^{-5}\,\mu_d(dr,dp)<\infty .        \tag{8}
\]
For \(a=E+|p|\) sufficiently small, keep even \(h\) between a fixed large constant and \(c_v/a\). Then \(r^h\ge c\), the layer distance \(t=(2s_0+2d/q+h)|v|\) has \(t|p|\le1\), and the per-layer weight \(t^2\widehat h_t(p)\) is at least \(c_v t^4\). The sum of these weights is at least \(c'_v a^{-5}\); the case \(a=0\) gives an infinite lower weight. For \(a\) bounded away from zero the finite total mass of \(\mu_d\) suffices. The fifth power here accounts for the two transverse directions as well as the two Laplacian insertions.

Replace \(X_R\) temporarily by \(X_R^P=R^{-1/2}\sum_xg_R(x)U_x\). For a single class \(d\) its squared reflection norm is exactly
\[
 R^{-1}\int\left|\sum_{l,z}
       g((a_d+lv+z)/R)\,r^{\,l-s_0}e^{ip\cdot z}\right|^2\mu_d(dr,dp).
                                                                         \tag{9}
\]
At large \(R\) the support implies \(c_gR\le l-s_0\le C_gR\). Discrete summation by parts in the transverse lattice, or Poisson summation in its two-dimensional slices, bounds the inner absolute value by \(C_{g,M}R^3 e^{-c_gR E}(1+R|p|)^{-M}\) for each fixed \(M\). The bound is uniform in the class and in the compact family specified in (1). The squared norm of the sum of all classes is at most \(q\) times the sum of their squared norms by Hilbert-space Cauchy–Schwarz. For dyadic \(R_j=2^j\) the resulting majorant, already valid up to fixed factors for the supremum over \(R_j\le R\le2R_j\), has sum bounded by
\[
 C_g\sum_d\int\sum_j R_j^5 e^{-c_gR_j E}(1+R_j|p|)^{-2M}\,\mu_d(dr,dp)
 \le C'_g\sum_d\int\big[1+(E+|p|)^{-5}\big]\,\mu_d(dr,dp)<\infty .
\]
For the elementary dyadic sum split at \(R_j(E+|p|)=1\) and use \(2M>5\). This proves (1) for \(X_R^P\). Finally \(L(I-P)g_R=O_g(R^{-4})\) on a fixed enlarged rescaled compact set, by smoothness, symmetry, and unit mass of \(P\). The difference \(X_R-X_R^P\) thus has ordinary second moment \(O_g(R^{-4})\), since two-point summation in that set is \(O_g(R^5)\). Its reflection norm squared is bounded by that ordinary second moment. The triangle inequality proves (1) for the original local probe.

Equation (1) pays the linear leg in the one-versus-three geometry of the [four-point vertex](coulomb-vertex.md). It also applies to a smoothly varying collection of reflected tests whose support margins and derivatives are uniform. At fixed transverse aspect the preceding [two-layer first normal difference](coulomb-cost.md) could retain a positive free propagation norm. Here the full lattice Laplacian cancels that propagation. The individual mirror sums become summable because the fourth polynomial identity (4) pays their positive costs jointly. Fourth-order information in configurations with two legs on each side still requires a separate estimate.
