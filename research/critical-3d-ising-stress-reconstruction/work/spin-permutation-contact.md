# A bond interchange measures the white contact, and a triangle measures the curl of the Ward force

Use the [original window normalization](../input/foundation.md) on any magnetically convergent mesh sequence. Put \(F_a=\prod_i X_a(f_i)\) for arbitrary compact smooth profiles, including overlaps. In the positive translation convention the force of the word is \(G_F=\sum_i f_i\nabla m_i\), where \(m_i(x)\) is its smooth magnetic moment with leg \(i\) pinned at \(x\). All the operations below are finite permutations of the original spins. If \(P\) acts on site labels, write \(\rho_P\) for the likelihood with
\[
 \mathbb E[\rho_P F_a]=\mathbb E F_a((\sigma_{P(p)})_p).
\]
Only bonds with an endpoint in the moved set enter the exponent
\(\beta_c\sum_{\langle u,v\rangle}(\sigma_{P^{-1}(u)}\sigma_{P^{-1}(v)}-\sigma_u\sigma_v)\). Changing variables in the conditional Gibbs law on the finite moved set proves the identity in infinite volume. Each likelihood is positive and even with mean one.

## Two sites and three sites

At \(p\), take the swap \(B=(p,p+e)\) for a coordinate direction \(e\). For two distinct coordinate vectors \(e,d\), take the oriented cycle \(C=(p,p+e,p+d)\) in the indicated order. Then, uniformly for \(ap\) in compacts, at every fixed magnetic order,
\[
\begin{aligned}
 a^{-5}\mathbb E[(1-\rho_B)F_a]
    &\longrightarrow \sum_i (\partial_e f_i)(\partial_e m_i),\\
 a^{-5}\mathbb E[(\rho_C-\rho_{C^{-1}})F_a]
    &\longrightarrow \partial_e(G_F)_d-\partial_d(G_F)_e .
\end{aligned}                                                     \tag{1}
\]
The right sides are evaluated at \(ap\). The first identity also holds for any fixed integer displacement \(e\), with \(\partial_e=e\cdot\nabla\). Polarization therefore reads the full symmetric form \(\sum_i\partial_{(e}f_i\,\partial_{d)}m_i\) from two-site interchanges.

Indeed the increment in slot \(i\) is
\[
 Y_i=b(a)\sum_{v\in\operatorname{mov} P}
        [f_i(aP^{-1}v)-f_i(av)]\sigma_v.
\]
For these bounded stencils \(|Y_i|\le C_f b(a)a\). Terms with at least two increments in the product cost \(O_F(b(a)^2 a^2)\), using the native moment bounds for the other slots. After the normalization in (1) this is \(O_F(1/\chi_R)=o(1)\), where \(R=1/a\) and \(b(a)^2R^3\lesssim1/\chi_R\). The singleton expectation is exactly
\[
 a^3\sum_{v\in\operatorname{mov}P}f_i(av)
             [m_{a,i}(aPv)-m_{a,i}(av)].
\]
The native pinned functions converge in every local smooth norm by the [pinned-moment estimate](time-analytic-force.md#local-force-before-taking-a-primitive). For \(1-\rho_B\) the last expression with the reversed sign factors into two forward differences. For the skew cycle subtract the respective constant values of \(f_i,m_{a,i}\) at \(ap\) in the antisymmetric sum. Its two terms at \(p+e,p+d\) give the determinant of the two forward differences, with the sign in (1). These calculations retain the entire interacting moment.

In particular a single original nearest-neighbor bond reads the entire white coefficient \(c\). Fix \(x\), take \(ap\to x\), \(f_\epsilon(y)=f((y-x)/\epsilon)\), and choose \(\partial_e f(0)=1\). Then
\[
 \lim_{\epsilon\downarrow0}\epsilon^2
 \lim_{a\to0}a^{-5}\mathbb E[(1-\rho_B)X_a(f_\epsilon)^2]=2c .     \tag{2}
\]
For two identical profiles \(m_i=c f_\epsilon+K*f_\epsilon\). The regular covariance \(K\) is locally integrable, so \(\epsilon|\partial_e(K*f_\epsilon)(x)|\le C\int_{|u|\le C\epsilon}K(u)\,du\to0\). In (2) both endpoints of the bond tend to the same point before the magnetic profiles narrow. The triangle in (1) detects the pointwise circulation of the true force with a fixed microscopic stencil and arbitrary unconstrained magnetic sources. Recovering a symmetric stress against ordinary strains still requires transmitting the force through regions where the sources vanish.

## Finite arclength transport in one lattice layer

Let \(Q\) be an axis-parallel rectangle in \(x,y\) with positive side lengths, and \(I\) a bounded interval in \(z\). In each lattice slice with \(az\in I\), use a rectangular perimeter tending to \(\partial Q\). In integer coordinates with lower left corner the origin and upper right \((N_x,N_y)\), omit the lower left vertex and cycle through all remaining perimeter sites clockwise. This is exactly a commutator of two strip shears. With
\[
 S(x,y)=(x+1_{\{1\le y\le N_y\}},y),\qquad
 T(x,y)=(x,y+1_{\{1\le x\le N_x\}}),
\]
one has \(P=T^{-1}S^{-1}TS\). Substitution gives the oriented route up the left side, right on the top, down the right side and left on the bottom, with the final step \((1,0)\mapsto(0,1)\). All other sites are fixed. Outside \(I\) use the identity. For every integer \(k\), the likelihood \(\rho_{P^k}\) thus uses only spins within one lattice step of this finite lateral surface, even if its action carries a spin a macroscopic distance.

Write \(\Sigma=\partial Q\times I\), \(s\) for clockwise arclength modulo the perimeter, \(dS=ds\,dz\), and \(D_h f(s,z)=f(s-h,z)-f(s,z)\) for the difference of the traces. Whenever \(ak\to h\in\mathbb R\),
\[
 N_h(F):=\lim_a a^{-1}\mathbb E[(\rho_{P^k}-1)F_a]
      =\sum_i\int_\Sigma (D_h f_i)m_i\,dS.                         \tag{3}
\]
At each moved site the sum of the native spin two-point function over the moved set is \(O_Q(R)\), uniformly there, by summing the [infrared bound](sharp-region-translation.md) on four planar faces. There are \(O_{Q,I}(R^2)\) sites. Hence the pairing bound on the unchanged critical model gives
\(\|Y_i\|_{L^t}\le C_{t,F}/\sqrt{\chi_R}\) for every finite \(t\), uniformly in \(k\). Products with at least two increments cost \(O_F(R/\chi_R)=o(1)\) after division by \(a\). The singleton sum converges by the pinned estimate and the surface Riemann sum. The omitted corner changes the discrete arclength by \(O(a)\) per circuit, so a bounded physical shift converges uniformly on the limiting perimeter. For \(k=1\), the coefficient increment is itself \(O(a)\). The same proof with normalization \(a^{-2}\) gives \(\sum_i\int_\Sigma f_i\partial_s m_i\,dS=N'_0(F)\), using one-sided tangents on the open faces. This is a complete finite collar of a bounded rectangle.

## The discrepancy with a thin continuum shell

For \(0<u<\epsilon\) use the concentric inner rectangles at inward distance \(u\) from each side of \(Q\). On their perimeters in \(z\in I\) apply the arclength shift \(h\), leaving the rest of space fixed. Choose \(\epsilon\) smaller than half the shorter side. Away from the bisectors separating nearest sides, the area element is \(du\,ds\), so the resulting measurable map preserves volume. Write \(A_{\epsilon,h}(F)\) for the tangent magnetic moment with the profiles pushed forward by this map. Bounded measurable profiles on a compact have the usual reading by the [magnetic decomposition](gibbs-contact-flux.md) and its moment bounds. Then \(L_h(F)=\lim_{\epsilon\downarrow0}\epsilon^{-1}(A_{\epsilon,h}(F)-M_X(F))\) exists and
\[
 N_h(F)-L_h(F)=
 -c\sum_{i<j} M_X(F_{\widehat{ij}})
                 \int_\Sigma (D_h f_i)(D_h f_j)\,dS .                \tag{4}
\]
Here \(F_{\widehat{ij}}\) omits the indicated slots. In particular at order two with equal profiles the extra native term is nonpositive. A finite transport permits a white contribution even though the macroscopic transport preserves every white inner product.

To prove (4), split \(X=Y+W_c\) with independent white Gaussian field. In the continuum experiment all white contractions stay fixed. For the regular field \(Y\), each profile increment has bounded amplitude on a shell of volume \(O(\epsilon)\). Its variance with the absolute envelope is \(o(\epsilon)\), since for any center the integral of the locally integrable \(K\) over a translated shell is \(o(1)\) uniformly by absolute continuity on a fixed compact box. Regular pairing bounds then suppress every term with two or more increments after division by \(\epsilon\). The singleton gives the indicated surface integral with its regular pinned moment by \(du\,ds\,dz\) integration. These pinned functions are smooth when the other profiles are smooth, either by subtracting the white contractions inductively from the full pinned moments or by translating the other tests. The rectangle traces and shifts converge as \(u\downarrow0\). Summing spectator contractions gives exactly the part of (3) for which the pinned slot belongs to \(Y\). When that slot belongs to a white pair \(i,j\), its two possible marked ends in (3) give the sum of \(c(D_h f_i) f_j\) and \(c f_i(D_h f_j)\), times the full remaining moment. Invariance of \(ds\) under the periodic shift turns their integral into the right side of (4). Thus the discrepancy has zero first derivative at \(h=0\) and a measurable finite-displacement contribution on the original one-layer experiment.
