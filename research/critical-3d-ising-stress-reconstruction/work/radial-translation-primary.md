# Isolating a conserved primary from a spherical translation measurement

Take an actual window-normalized tangent with contact-free covariance \(A|p-q|^{-2\Delta}\), \(A>0\), \(1/2<\Delta<3/2\). Suppose its magnetic correlators admit unitary three-dimensional conformal radial quantization with \(\Phi\) a scalar primary: inside the closed span of centered two-magnet states use the positive-energy decomposition into primary families and their translation descendants, with the usual scalar–scalar–primary matrix elements. A direct integral of families and multiplicities is allowed. These are extra magnetic hypotheses. Only the magnetic field is assumed conformally covariant. The candidate stress can initially be any translation-covariant symmetric insertion giving the unit two-magnet Ward response.

At unit resolution smooth it with a radial unit bump \(w\) supported inside radius \(1/2\). Assume the spherical bound in the [quadratic charge test](spherical-quadratic-charge.md) with constant \(B<\infty\) for all normalized traceless polarizations and all finite linear combinations of centered magnetic pairs exterior to the unit sphere. The bound applies after every translation of the measuring ball. This is a bounded functional on a magnetic radial Hilbert space and does not prescribe an inversion law for the stress. Then the magnetic pair spectrum has a **dimension-three spin-two primary atom with nonzero coupling to \(\Phi\Phi\)**. Its divergence is null. The charge gives a quantitative lower bound on its observable spectral weight. The conclusion permits arbitrarily light even scalar primaries and continuous spectrum immediately above dimension three.

## Removing the scalar descendants exactly

Average the mixed insertion over spatial rotations, rotating the whole tensor and both magnetic positions together. Translation Ward and the spherical bound persist by rotational invariance of the magnetic inner product and the triangle inequality. Translation covariance makes the rotated prescription uniform in the center. For the rotational average, the Riesz vectors \(t_M\) of the unit-ball readings depend linearly and equivariantly on the traceless matrix \(M\), have norm at most \(B|M|\), and belong to the spin-two subspace of the centered magnetic pair Hilbert space. The test against an exterior pair is their inner product with its Kelvin image in the unit ball.

Use nonnegative, normalized, disjoint smooth volume bumps \(f,g\) and the compact solenoidal relative translation \(v\) in the [finite charge construction](spherical-quadratic-charge.md#a-compact-solenoidal-displacement-and-a-finite-magnetic-projection). Rescale the fixed geometry once so \(\operatorname{supp}e(v)\) stays at distance greater than two from both magnetic supports. Write \(v_R(x)=v(x/R)\), \(f_R=R^{-3}f(\cdot/R)\), similarly for \(g\). At the translated stress center \(z=Ru\), the exterior centered word has interior radial vector
\[
          R^{-2\Delta}R^{-D}\psi_u,\qquad u\in\operatorname{supp}e(v),
\]
where \(D\) is the nonnegative radial dilation generator. Indeed each Kelvin weight contributes \(R^{-2\Delta}\), while shrinking both interior magnetic positions by \(1/R\) acts on the product state by \(R^{2\Delta}R^{-D}\). Centering obeys the same identity. The configurations defining \(\psi_u\) are the inverted unit-scale pair relative to \(u\); their smooth profiles are inside a common strict subball and depend continuously on \(u\). Hence the vectors form a compact set. Substituting in the measured Ward charge and changing variable \(z=Ru\) gives, at every large \(R\),
\[
   a=\int du\,\langle t_{e(v)(u)},R^{3-D}\psi_u\rangle,\qquad
   a=\iint f(p)g(q)\,\partial_{p^1}K(p-q)\,dp\,dq\ne0.                \tag{1}
\]
The power three comes from the volume, the strain derivative, and the scale of the measured two-magnet force. The deformation is constant on the first source and zero on the second even after smoothing by \(w\).

In the pair space only even-spin primaries couple: the unique scalar–scalar–spin tensor structure gains a factor \((-1)^\ell\) on exchange. For a nonidentity scalar primary unitarity gives dimension \(\delta\ge1/2\); for spin \(\ell\ge1\) it gives \(\delta\ge\ell+1\), and descendants add a nonnegative integer to the dimension. These kinematical properties and the null divergence at spin-two saturation use the conformal algebra and positivity. [Simmons-Duffin, *TASI Lectures on the Conformal Bootstrap*, arXiv:1602.07982](https://arxiv.org/abs/1602.07982)

The only possible spin-two contributions of \(D\le3\) besides genuine primaries at three are thus the level-two traceless Hessians of scalar primaries with \(1/2\le\delta\le1\). Let \(P_{\rm sc}\) project onto these descendants. Their contribution to (1) vanishes identically at every \(R\). In each scalar family the spin-two multiplicity at level two is one. Rotation equivariance therefore makes the projected pairing a scalar coefficient times
\[
     e(v_R)_{ij}(z)\,\partial_i\partial_j
         \langle O_\delta(z)\,\Phi(f_R)\Phi(g_R)\rangle .
\]
The trace correction drops. Integrate in \(z\): the double divergence of \(e(v_R)\) is \(\Delta_{\rm Lap}\operatorname{div} v_R=0\). In this integration one may extend the scalar three-point function across the magnetic supports as a distribution, because the strain and all its derivatives vanish in their neighborhoods. Equivalently the scalar three-point function is proportional to the smearing of \(|p-q|^{\delta-2\Delta}|z-p|^{-\delta}|z-q|^{-\delta}\); for these separated smears and \(\delta\le1\) it is locally integrable itself. The argument also holds under the primary direct integral. For each fixed \(R\) the pairing of the \(L^2\) primary-fiber coefficients is absolutely integrable jointly in \(u\) and the spectral label by Schwarz, boundedness of \(R^{3-D}\) at that \(R\), and the compact \(\psi_u\) family. The traceless Hessian state norm relative to its scalar is positive on \(1/2\le\delta\le1\): the spin-two level-two norm is proportional to \(\delta(\delta+1)\); a scalar shortened at \(1/2\) loses its Laplacian. Thus the scalar family interpretation survives endpoint atoms and multiplicities.

Keep just spin two and remove \(P_{\rm sc}\). The remaining generator has spectrum in \([3,\infty)\); its projection \(P_*\) at three now consists entirely of primaries. By the spectral theorem \(R^{3-D}\) on this complement is a contraction converging strongly to \(P_*\), uniformly on compact vector sets. Therefore (1) gives the nonzero identity
\[
        a=\int du\,\langle P_*t_{e(v)(u)},P_*\psi_u\rangle .
\]
In particular \(\sup_u\|P_*\psi_u\|\ge |a|/(B\int |e(v)|\,du)\). This is a fixed-scale lower bound on the magnetic pair projection; an accumulation of distinct dimensions tending down to three with zero spectral atom cannot supply it. The equivariant family \(P_*t_M\) defines a single linear combination of the dimension-three primaries in case of degeneracy. It has the original relative translation charge. A spin-two primary saturating the unitarity bound is conserved in separated correlators.

## Normalization and the distribution at two external magnets

Use the convention \(T(e(v))=\sum v(p)\cdot\nabla_p K\) on a pair. For the primary combination just isolated the separated tensor is fixed by scalar conformal covariance:
\[
 J_{ij}(x;p,q)=
 \lambda\,\frac{|p-q|^{3-2\Delta}}{|x-p|^3|x-q|^3}
       \left(\widehat X_i\widehat X_j-\delta_{ij}/3\right),\qquad
 X=\frac{x-p}{|x-p|^2}-\frac{x-q}{|x-q|^2}.
\]
Put \(d=p-q,\ h=d/|d|^2,\ x=p+\rho n\). The first two orders of the outward traction on the small sphere are
\[
 n_i J_{ij}=\lambda |d|^{-2\Delta}\rho^{-3}
     \left[\tfrac23 n_j-\rho\{h_j+(h\cdot n)n_j\}
                         +O(\rho^2/|d|^2)\right].
\]
The integrated flux is \(-16\pi\lambda |d|^{-2\Delta}h/3\). Integrating the stress over the punctured region reverses this boundary normal. Matching (1) on the separated smooth relative-translation experiment thus fixes \(\lambda=-3\Delta A/(8\pi)\). Conversely a coupled conserved primary alone can be normalized this way.

At \(p\ne q\) take the spherical principal value at both endpoints. Testing against a general smooth velocity, the linear term of \(v\) paired with \(2n/3\) leaves \(+(\Delta/3)K(|d|)\operatorname{div}v\) at each end after this normalization. Thus the full scalar translation contact is represented by
\[
 \operatorname{pv}J_{ij}(x;p,q)
  -(\Delta/3)\delta_{ij}K(|p-q|)\,[\delta(x-p)+\delta(x-q)] .          \tag{2}
\]
For the triple collision rescale \(x=p+|d|u\). The principal-value integral against a compact smooth tensor mask is bounded by \(C|d|^{-2\Delta}(\|H\|_\infty+|d|\|\nabla_x H\|_\infty)\) uniformly in \(\hat d\), also for a joint mask in all variables. At either rescaled endpoint subtract the constant mask against the mean-zero leading quadrupole, leaving an integrable inverse-square remainder. At large rescaled radius the kernel decays as \(|u|^{-6}\). Since \(2\Delta<3\), the bound and the explicit contact term are locally integrable in \(d\). This constructs (2) on all smooth joint tests. The Ward divergence agrees through the triple diagonal: the two distributional derivatives of \(K\) on the right combine when tested into a derivative against the difference of the two restricted test values, of order \(|d|\). Boundary contributions at \(|d|=\epsilon\) are then \(O(\epsilon^{3-2\Delta})\). This gives their extension tested in the same joint variables. The divergence follows by integrating the fixed-pair identity and using this bound. For tests \(\varphi_j(x,p,q)\) of the divergence, it is the difference \(\varphi_j(p,p,q)-\varphi_j(q,p,q)\) that supplies the factor \(|d|\).

There is an original-spin realization of the *buffered* primary. In the magnetic radial Hilbert space it lies in the closed centered two-field span by construction. For any fixed \(0<s<1\), the dilates by \(s\) of that span are still dense: their closure contains the range of the injective positive self-adjoint \(s^D\), a dense range. Thus smooth centered quadratics from an arbitrarily small ball approximate this primary state at any fixed observing sphere. To cover shrinking observation spheres of radii \(b_j\), first make the approximation inside the unit ball and dilate it by \(b_j\) with the primary normalization \(b_j^{-3}\); choose its unit-ball error smaller than \(b_j^3/j\). At the \(b_j\) reflection the resulting error is \(O(1/j)\). Exterior smooth magnetic tests in fixed compact separated configurations have bounded reflected norms for these shrinking spheres: identify every radius with the unit sphere by the magnetic scaling law. Relative to a fixed observing radius \(b_0\) smaller than the clearance, the exterior vector at \(b_j\le b_0\) is \((b_j/b_0)^D\) times its vector at \(b_0\). The factors from rescaling the physical fields cancel the factors from Kelvin reflection and interior dilation, leaving a contraction. This applies to smooth exterior words in the magnetic radial domain, in particular every fixed buffered pair. Fixed-stage magnetic moment convergence transfers these finite quadratic readings to the actual original spins, and a slow diagonal retains the buffered readings on finite tests or compact buffered test families. The continuum prescription (2) identifies the exact normalization and contact sought in this branch. A uniform native lift through collisions and radial conformal quantization of the actual Ising tangent remain distinct proof obligations.

## Action of the charge on an odd scalar below dimension one

Suppose also \(1/2<\Delta<1\) and the separated radial product \(J(x)\Phi(p)\) defines the ordinary state inside a sphere containing both insertions, continuously for \(x\) on compact spheres away from \(p\). This is the usual local product domain for these fields. Use the spin-flip-even primary \(J\) obtained above; the whole two-magnet subspace is even. Its translation charge on the magnetic field at the origin is the odd vector state
\[
              Q_\nu\Phi(0)=-\int_{|x|=r} n_i J_{i\nu}(x)\Phi(0)\,dS_x .
\]
At any fixed observing sphere larger than \(r\), conservation makes this state independent of \(r\): test on exterior radial states, apply the divergence theorem in the empty annulus, and use density. Under a dilation by \(s\) the two fields have dimensions \(3,\Delta\), and the surface area has degree two. The radius independence therefore gives \(D(Q_\nu\Phi)=(\Delta+1)Q_\nu\Phi\). Rotation covariance makes it spin one. At this dimension strictly below two there is no unitary spin-one primary. The only spin-one states available are first derivatives of odd scalar primaries of dimension exactly \(\Delta\): higher-spin families start too high and scalar descendants of level two or higher exceed the bound. A genuine eigenstate of \(D\) here requires an atom, including under the direct-integral convention. Thus \(Q_\nu\Phi=\partial_\nu\Psi\) for a scalar primary combination in that eigenspace. The integrated two-source traction determines its component along \(\Phi\) to be exactly one; explicitly the charge paired with \(\Phi(q)\) equals \(\partial_{p^\nu}K(p-q)\). Hence \(\Psi=\Phi+\Psi_\perp\) with \(\langle\Psi_\perp(p)\Phi(q)\rangle=0\).

In particular if the dimension-\(\Delta\) odd scalar primary space in this magnetic theory is one-dimensional, the extracted primary generates the correct independent translations on magnetic words of **all finite orders at distinct pins**. For a velocity constant on neighborhoods of the pins, integrate its strain against the primary in their complement and contract the boundary integrals with those constants. On each small sphere the state equality just proved replaces its enclosed magnetic leg by its derivative; all other legs are unchanged exterior tests. There is no factorization assumption on these remaining magnetic moments. With degeneracy they instead measure the indicated \(\partial\Psi_\perp\) insertions. The statement concerns relative-translation charges; controls for general simultaneous collisions of several external magnetic fields require further estimates.
