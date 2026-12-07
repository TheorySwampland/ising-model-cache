# A scalar magnetic pair excludes the Coulomb representative in a fixed reflected norm

The symmetric Coulomb right inverse used in [local magnetic word interpolation](local-magnetic-word.md) produces the required translation contacts. On the actual selected nonzero contact-free Ising tangent this right inverse cannot be the complete response of a finite buffered OS vacuum vector, even at **one fixed compact tensor mask**. The obstruction uses two ordinary nonnegative bulk probes separated by a positive distance and their common translations. Neither a two-stress correlation nor Lorentz covariance of a putative stress is assumed. This tests the choice of the open tensor data; a divergence-free change of those data can affect the test.

## A measured magnetic state with no massless spectral projection

Choose nonnegative, nonzero, smooth radial profiles \(f,g\) centered at the origin, with supports in a ball and a disjoint concentric shell, respectively. Write \(F=X(f)X(g)-\langle X(f)X(g)\rangle\) and let \(L\) contain both supports in its radius. The word is invariant under rotations about its center and reflection across any plane through the center. Translate the entire centered word into positive Euclidean time by \(s>L\) to obtain the usual magnetic OS vector \(v_s\). Its projection on the whole shell \(E^2-|p|^2=0\), including the vacuum, is exactly zero.

Indeed at large Euclidean separation \(R\) the covariance of two translates of this word is bounded by \(C K(R-2L)^2=O(R^{-2})\). The Lebowitz upper bound cancels the internal pairing and leaves just the two crossed pair products. This holds in every direction after volume integration. The nonnegative lower bound also follows from GKS, though positive *spectral* weights come from OS positivity. The covariance after centering tends to zero. With a time separation greater than \(2L\) it is the Laplace–Fourier transform of a positive spectral measure on the forward cone, with the fixed buffer removed as in [the angular spectral proof](angular-spectrum.md#A-positive-spectral-measure-for-an-angular-moment). As the covariance is radial there, the scalar case of the rotation equations gives the representation of that measure by positive weights on the Lorentz shells, with invariant measure \(d^2p/E\) on each nontrivial orbit. Explicitly, put \(l=0\) in equations (5)–(6) of that proof: the two transport equations make the measure in coordinates \(u=E+p_1>0,v=p_2,m^2=E^2-|p|^2\) equal to \(du\,dv\,d\lambda(m^2)/u\). Spatial rotation invariance removes any exceptional nonzero null ray, and clustering removes the origin. No scalar field operator at a point is required. A positive massless atom of \(\lambda\) contributes a positive constant times \(\int_0^\infty e^{-Rk}\,dk=1/R\) to this very covariance on the time axis. Its actual \(O(R^{-2})\) bound excludes that atom. Reinstating the factor \(e^{-2sE}\) does not change the null-shell conclusion.

The same word has a definite lower mass threshold. Write \(m_*=\inf\operatorname{supp}\eta\) for the lower edge of the magnetic Yukawa measure, and \(C_F(R)\) for the centered autocovariance at positive time separation \(R\). The lower edge of the scalar spectral measure of the word is \(2m_*\), with no atom there. In particular when \(m_*=0\) the word sees arbitrarily small strictly positive masses. For all large \(R\),
\[
 c_F R^{-2}K(R+C_L)^2\le C_F(R)\le C'_F K(R-2L)^2.                 \tag{3}
\]
For the lower bound use the [four-spin determinant inequality](marginal-cap-transport.md) on the two source pairs, whose pointwise covariance is nonnegative. In the first radial word select two small positive-volume subregions where the profiles have positive lower bounds, with the relative displacement \(a\) having both a nonzero normal and a nonzero transverse component. Radial symmetry and the open positivity sets permit this. In the second word take their reflections in the plane normal to the time axis through its center. After narrowing the four subregions the two displacements \(a,b\) have transverse components with uniformly positive dot product and normal components of strictly opposite signs. The subregions have fixed sizes.

The logarithm of the quotient of the two crossed products is, up to sign, an integral of \(a^tD^2\log K(X)b\) over a unit square, with \(X=Re+O_L(1)\). For \(\ell(t)=\log K(t)\) one has \(\ell''\ge0\) by logarithmic convexity of the Laplace transform \(tK(t)\) and convexity of \(-\log t\); also \(\ell'(t)\le-1/t\). Set \(n=X/|X|\). The two terms in
\[
   (a\cdot n)(b\cdot n)\ell''(|X|)
   +[a\cdot b-(a\cdot n)(b\cdot n)]\,\ell'(|X|)/|X|
\]
are nonpositive, the second at most \(-c/R^2\) since \(n=e+O_L(R^{-1})\). Exponentiating and using the smaller crossed product gives an absolute determinant at least \(c R^{-2} K(R+C_L)^2\). Integration gives (3). The exponential rate of \(rK(r)\) is \(m_*\) by positivity of its Laplace measure. The scalar shell formula for \(C_F(R)\) is a positive constant times \(R^{-1}\int e^{-Rm}\,d\lambda_F(m)\), with \(\lambda_F\) exponentially dampable at \(R>2L\). Equation (3) fixes its lower support edge at \(2m_*\). Since \(K(R-2L)\le C e^{-m_*R}/R\) for large \(R\), an atom at this edge would violate the upper bound.

Consequently, for **any** finite-norm vector \(U\) in the magnetic OS space, the finite complex cross measure \(d\mu_{U,v_s}=\langle U,d\Pi(E,p)v_s\rangle\) has no massless part. For the translated matrix element
\[
 C_U(t,z)=\langle U,e^{-tH+i z\cdot P}v_s\rangle
\]
harmonicity in \((t,z)\) for every \(z\) and all sufficiently large \(t\) would multiply its spectral measure by \(E^2-|p|^2\) and give zero. Uniqueness follows by analytic continuation of \(t\) in a right half-plane and Fourier uniqueness after fixed positive damping. It would follow that \(C_U=0\) there and everywhere at positive gap. A quantitative version dispenses with harmonicity. For any smooth spatial frequency window \(w\) in an annulus \(0<p_-\le |p|\le p_+<\infty\),
\[
  \int w(p)e^{-t(E-|p|)}\,d\mu_{U,v_s}(E,p)\ \longrightarrow\ 0
            \qquad(t\to\infty).                                      \tag{1}
\]
This is dominated convergence on the forward cone, since the exponent vanishes only on the excluded shell. The left side measures the spatial Fourier transform of \(C_U(t,\cdot)\) with multiplier \(w(p)e^{t|p|}\), with consistent Fourier constants.

## The actual force selects a nonzero harmonic tail for the Coulomb choice

The vector force density for the two probes in their common centered frame is
\[
  j(y)=f(y)\nabla(K*g)(y)+g(y)\nabla(K*f)(y).
\]
It is a smooth compact radial vector field. Hence \(j=\nabla h\) for a smooth compact radial scalar \(h\), choosing its primitive zero outside the enclosing ball. The scalar's total mass is positive:
\[
 m_h=\int h=-\tfrac13\int y\cdot j(y)dy
    =-\tfrac13\int f(y)g(z)|y-z|K'(|y-z|)\,dy\,dz>0.
\]
Translation balance, the sign and coefficient use the actual covariance, positive Yukawa measure and the disjoint supports. With \(G(x)=1/(4\pi|x|)\) the Coulomb tensor paired with these smears is \(2\partial_i\partial_jG*h+\delta_{ij}h\). Newton's spherical integration formula gives, everywhere outside the enclosing ball,
\[
                    B^C_{ij}(x)=2m_h\partial_i\partial_jG(x).                \tag{2}
\]
The same holds for a centered word because the vacuum target is zero.

Let the time normal be \(e\), and put \(A=e\otimes e-I/3\). Fix one nonnegative smooth radial unit tensor-position bump times \(A\), translated to a center strictly on the positive side of the reflection plane, with a positive buffer. The source pair is placed on the negative side and allowed to translate farther into that side or spatially. At all sufficiently large normal separations the response of (2) to the tensor mask equals \(2m_h\partial_t^2G(t+t_0,z)\) with a fixed offset \(t_0>0\). Harmonic mean value removes the radial tensor-position smoothing, and the trace term is zero there. This is harmonic and nonzero throughout an open portion of the source-free half-space. Equivalently its spatial Fourier transform is \(m_h |p|e^{-(t+t_0)|p|}\), using \(\widehat G(T,p)=e^{-T|p|}/(2|p|)\). Its value in (1) is a strictly positive constant for any nonnegative nonzero annular \(w\), up to the fixed Fourier factor. Thus (2) cannot coincide with \(C_U\) for any finite-norm vector. This argument compares the actual measured magnetic spectrum with the *particular* right inverse, rather than inferring a mass gap in the even sector. Arbitrarily small positive masses are allowed.

## Consequence for native interpolants and improvements

Suppose native one-insertion approximants produced these Coulomb readings for all the indicated translated pairs and for linear combinations needed to define a vacuum functional on their closed span, with vacuum zero. Uniform boundedness of the native OS norms for the one fixed positive-side mask along even a subsequence would give a bounded functional on the limiting span: apply native OS Schwarz and pass its magnetic Gram matrices to the limit by ordinary magnetic moment convergence. Riesz gives precisely the vector \(U\) just excluded. The same argument works if the native readings are initially known only for a word family dense with support control on the opposite side: take the limit first on the family; the magnetic OS norm and the Coulomb pairing are continuous in the smooth smears on strictly buffered compact supports. In particular the dense-tuple construction can include smooth-test-dense lists on every rational ball in an open half-space, by its prescribed support and profile-neighborhood clauses. A smooth partition of unity then allows the approximation of each of the above translated pairs with support on that side. For this version the reflected norms of the Coulomb interpolants must tend to infinity on the fixed mask. The conclusion concerns reflected norms of the native insertions; distributional convergence of just one insertion can hold in weaker topologies.

If a finite buffered OS stress with the same Ward divergence is obtained by adding a divergence-free mixed response to the Coulomb choice, its correction against the radial probes must cancel the entire threshold value \(m_h\int w(p)|p|e^{-t_0|p|}d^2p/(2\pi)^2\) measured by (1). This is an explicit requirement on the change of representative, even for two separated ordinary bulk sources. The correction need not itself have a finite OS vacuum norm. Agreement on closed fluxes alone cannot enforce this threshold cancellation.

## An explicit divergence-free change of the native interpolation target

The forbidden harmonic contribution can be removed while leaving all translation charges intact. For a magnetic pair \(p,q\) put \(d=p-q\), \(c=(p+q)/2\), \(a=\nabla K(d)\), \(j=a(\delta_p-\delta_q)\), \(M_{i\nu}=d_i a_\nu\). The tensor \(M\) is symmetric by radiality. Choose any smooth compactly supported radial unit bump \(\rho\) and let \(\rho_c=\rho(\cdot-c)\); its radius is a choice of improvement. Form a smooth dipole force \(j_{{\rm d},\nu}=-\sum_i M_{i\nu}\partial_i\rho_c\) and use the open tensor
\[
 B^{(1)}(x;p,q)=B^C(j-j_{\rm d})(x)+M\rho_c(x).
\]
The change is identically divergence-free, since \(\nabla\cdot(M\rho_c)=-j_{\rm d}\). The dipole force has precisely the first moment of \(j\); both have total force zero. For a radial magnetic pair as above, the smeared difference \(j-j_{\rm d}\) is again a compact radial gradient, but its virial integral is zero. Its potential therefore has zero integral. Newton's formula now gives exactly zero exterior reading of \(B^{(1)}\) when the translated pair is sufficiently far from the mask. In particular the correction supplies the full threshold cancellation (1) for every such scalar magnetic pair and every annular frequency window.

For general compact separated magnetic positions the exterior dipole field is canceled in every direction. The two equal and opposite sources are symmetric about their midpoint, so there is also no even-order force moment about it. Outside the support of the translated bump, convolution of \(G\) with \(\rho_c\) gives exactly \(G(x-c)\). Taylor expansion of \(\nabla G(x-p)-\nabla G(x-q)\) about \(c\) leaves a remainder of order \(C |a|\,|d|^3 |x-c|^{-5}\) in the tensor after the dipole subtraction, when the center distance is large compared to the separation and the bump radius. This replaces the order-\(|x-c|^{-3}\) shear tail. The construction is translation and rotation covariant in the continuum labels.

This modified two-slot reading can be implemented by the same finite-table local spin interpolation and slow diagonal in [local magnetic words](local-magnetic-word.md). Use it for the two-slot target and retain the previous target for the other orders. The additional terms from \(M\) are bounded after smearing on compact source sets even when the sources overlap: \(|d|\,|K'(|d|)|\le C K(|d|/2)\) is locally integrable, while the convolution against the fixed bump and its derivatives is smooth in the tensor position. Thus the required finite smooth target tables and uniform estimates for each fixed basis word at the quadrature stage exist through these coincidences as before. This gives one genuine native sequence on the previously specified profile families for which this particular radial test is repaired. A fixed reflected-norm bound for the modified operators would additionally constrain their responses to the rest of the magnetic Hilbert space.
