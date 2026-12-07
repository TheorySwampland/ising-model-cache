# The Ward contact of a shrinking magnetic pair and the reflected test of the averaged screened tensor

Take the actual window-normalized Euclidean magnetic tangent with nonzero regular covariance
\[
 K(r)=\frac1{4\pi r}\int_{[0,\infty)}e^{-sr}\,d\eta(s),\qquad r>0.
\]
The force calculation uses separated volume probes. For the norm test take the actual selected contact-free Ising tangent, with its ordinary magnetic moments, reflected Hilbert space and Lebowitz inequality. Neither a gap nor Gaussian factorization is needed.

Fix nonnegative smooth radial profiles of integral one, \(f\) in a ball and \(g\) in a disjoint concentric shell. Shrink both about the same center \(c\) by \(\epsilon\), preserving their integrals, and call the resulting centered magnetic product \(F_{\epsilon,c}\). Throughout, the two magnetic probes remain distinct inside each word. Write \(L\epsilon\) for the outer radius and \(d\epsilon\le |p-q|\le D\epsilon\) for their relative distances, with \(d>0\).

## A divergent internal measurement with bounded exterior readings

In coordinates centered at \(c\), write \(f_\epsilon,g_\epsilon\) for the profiles. The [two-source force](coulomb-vacuum-obstruction.md) is \(j_\epsilon=f_\epsilon\nabla(K*g_\epsilon)+g_\epsilon\nabla(K*f_\epsilon)=\nabla h_\epsilon\), with \(h_\epsilon\) smooth radial and zero outside the enclosing ball. Its measured moment is
\[
 M_\epsilon=\int h_\epsilon=-\frac13\int y\cdot j_\epsilon(y)dy
 =\frac13\iint f_\epsilon(p)g_\epsilon(q)[-rK'(r)]dpdq,
 \qquad r=|p-q|.                                             \tag{1}
\]
There is a constant \(b>0\) such that \(M_\epsilon\ge b/\epsilon\) for small \(\epsilon\). Indeed \(-rK'(r)=(4\pi r)^{-1}\int(1+sr)e^{-sr}d\eta(s)\); restrict to a bounded interval of finite positive measure. This bound uses separated-distance covariance alone.

For every smooth compact velocity \(v\), writing \(e(v)\) for its symmetric gradient, the [native translation response](compact-velocity-ward.md) on the pair is
\[
 G_{F_{\epsilon,c}}(v)=-M_\epsilon\operatorname{div}v(c)
        +O(L\epsilon M_\epsilon\|D^2v\|_\infty).                \tag{2}
\]
Use \(\nabla K(p-q)\cdot[v(c+p)-v(c+q)]\) under the pair integral in (1). The term linear in \(p-q\) has matrix integral \(-I M_\epsilon\) by rotation symmetry. The remainder in the velocity difference is bounded by \(L\epsilon r\|D^2v\|_\infty\). A compact cutoff dilation equal to \(x-c\) on the small ball reads exactly \(-3M_\epsilon\). There is also an explicit mixed tensor measure on this family realizing (2). Integrate the matrix \((p-q)\otimes\nabla K(p-q)\) against unit parameter measure on the segment from \(c+q\) to \(c+p\), and against the two profiles. The fundamental theorem of calculus gives the exact finite-\(\epsilon\) Ward reading. This negative semidefinite measure has integrated trace \(-3M_\epsilon\), support inside the shrinking ball and normalized weak limit \(-I\delta_c\). This last construction describes a mixed kernel for these tests.

Now put the magnetic ball in one open half-space at fixed distance at least \(s>0\) from its reflecting plane. The genuine centered magnetic state satisfies
\[
 \|F_{\epsilon,c}\|_{\rm OS}^2
 \le K(\theta f_\epsilon,f_\epsilon)K(\theta g_\epsilon,g_\epsilon)
        +K(\theta f_\epsilon,g_\epsilon)K(\theta g_\epsilon,f_\epsilon)
 \le 2K(2s)^2.                                               \tag{3}
\]
Here the translated profiles were abbreviated and \(K(u,v)\) denotes their covariance. Lebowitz cancels the internal pairing; each remaining kernel connects opposite sides at distance at least \(2s\). Consequently the exterior reading of a fixed reflected tensor vector \(U\) on *every* such pair is bounded by \(\sqrt2 K(2s)\|U\|\), uniformly also for any nonnegative unit-integral profiles in that half-space with this buffer. Dividing by the divergent (1) gives zero. The fixed-\(\epsilon\) tests are ordinary smooth tests already measured on the native subsequence. A common uniform bound for native tensor norms on the fixed mask would give the same inequality on the countable family \(\epsilon\downarrow0\), by first passing the native magnetic Gram and mixed readings to their limit at each fixed \(\epsilon\). No assumption on convergence at lattice-scale collisions enters the argument.

In particular, suppose a local candidate supplies such finite reflected vacuum vectors for each compact mask strictly separated from \(c\) by a coordinate mirror, and (2) on compact velocities. Every distributional subsequential limit of the mixed tensors divided by \(M_\epsilon\) is then \(-I\delta_c\) plus a divergence-free distribution supported at \(c\). A finite partition into strictly separated patches proves support at \(c\), and (2) determines the divergence. If the limit has order zero the additional distribution vanishes, since a matrix times \(\delta_c\) has zero divergence only for the zero matrix. Existence of a limit on all masks is an extra condition. This isolates the part of the contact fixed by the original model and gives a fixed-buffer constraint on the response carrying it.

## A fixed exterior mask rules out the rotation-averaged screen, also at zero gap

Fix once and for all an ordinary nonnegative nonzero radial trace mask \(I\phi\) about the origin. Average the full [screened representative](scalar-region-response.md) over spatial frames, and allow linear mixtures of rates \(\mu\) by a real finite signed measure \(\tau\) compactly supported in \([a,b]\subset(0,\infty)\). A Ward-preserving mixture has total mass one. The exclusion below applies to every nonzero \(\tau\).

The [exterior formula for each rate](spherical-screen-spectrum.md), at separation \(R=|c|\) greater than the sum of the mask and source radii, gives the mixture reading
\[
 T^\tau_{F_{\epsilon,c}}(I\phi)=
  \frac1{4\pi R}\int_0^{2b}e^{-Rm} H_{0,\epsilon}(im) w_\tau(m)\,dm,
 \qquad
 w_\tau(m)=\int_{[m/2,b]}V(m,\mu)d\tau(\mu),                    \tag{4}
\]
where \(H_{0,\epsilon}(im)=\int e^{-m u\cdot y}h_\epsilon(y)dy\) for any unit \(u\), and on \(0\le m\le2\mu\)
\[
 V(m,\mu)=-\frac{3m^2}{4\mu^4}\left(\mu-\frac{m^2}{2\mu}\right)^2
             \overline P_\mu(im,m/(2\mu)).
\]
Here \(\overline P_\mu(im,t)\) is the angular average at \(u_1=t\) of
\[
 \sum_{l=1}^3[(3-\delta_{l1})\mu+m\,u_l]
          \int e^{\mu(x_l-x_1)+m\,u\cdot x}\phi(x)dx .
\]
The average is smooth through \(t=1\), since the azimuthal power series contains only even transverse powers. It is positive on the indicated curve, in particular at the moving endpoint. All integrations in (4) are finite for fixed \(\epsilon\).

Uniformly for \(0\le m\le 2b\), one has
\[
 e^{-2bL\epsilon}\le H_{0,\epsilon}(im)/M_\epsilon
                    \le e^{2bL\epsilon}.                        \tag{5}
\]
For \(m>0\), integrate \(u\cdot j_\epsilon\) against \(e^{-m u\cdot y}\) and divide by \(m\). The result is the integral over the two profiles of
\[
 \frac{-K'(r)}r [u\cdot(p-q)]^2
                  \int_0^1 e^{-m u\cdot(q+t(p-q))}dt .
\]
Its nonnegative weight without the exponential integrates to \(M_\epsilon\) by rotation symmetry. All segments lie in the ball of radius \(L\epsilon\). At \(m=0\) (1) gives equality.

For every nonzero \(\tau\), \(w_\tau\) is nonzero in \(L^1(0,2b)\). For a positive measure this follows directly from the sign of \(V\); to cover cancellations, put \(x=m/2\), \(A(x,s)=V(2x,s)\). Its diagonal is strictly negative:
\[
 A(s,s)=-3\overline P_s(2is,1)<0.
\]
Both \(A\) and its first \(x\)-derivative are bounded on the compact triangle with \(a/2\le x\le s\le b\), \(a\le s\). If \(w_\tau\) vanished almost everywhere, the distributional derivative of \(\int_{s\ge x}A(x,s)d\tau(s)\) on \((a/2,2b)\) would give
\[
 A(x,x)\,d\tau(x)=
         \left(\int_{s\ge x}\partial_x A(x,s)d\tau(s)\right)dx .
\]
This identity also detects an endpoint atom at \(a\) or \(b\), by testing across that point. It follows that \(\tau\) has an integrable density \(q\) satisfying \(|q(x)|\le C\int_x^b |q(s)|ds\) almost everywhere on \([a,b]\). Backward Grönwall gives \(q=0\), a contradiction.

Consequently uniqueness of the Laplace transform on compactly supported densities gives some fixed \(R\) beyond any prescribed buffer with \(\int e^{-Rm}w_\tau(m)dm\ne0\). For a single rate, or any nonzero positive mixture, every such \(R\) works. Place the magnetic center at \(Re_1\), and fix a coordinate mirror strictly between the mask and all sufficiently small magnetic balls. By (4) and (5),
\[
 \frac{T^\tau_{F_{\epsilon,c}}(I\phi)}{M_\epsilon}\longrightarrow
     \frac1{4\pi R}\int_0^{2b} e^{-Rm}w_\tau(m)dm\ne0 .          \tag{6}
\]
The same fixed mask would therefore read at least a constant times \(1/\epsilon\) in magnitude on a bounded family of actual reflected magnetic states, contrary to (3). This excludes a finite reflected tensor vector for every such mixture on the gapless interacting selector as well as on the positive-edge and Coulomb branches. No identification of the individual pairs' full mass spectra is required. A completion with a different divergence-free response must remove the entire leading exterior contribution (6) while preserving (2).

## The same-mass Yukawa tensor passes the full contact test

For the mass-diagonal kernel chosen in [the two-ball construction](two-ball-flux.md), the normalized mixed tensors actually converge on *all* compact smooth masks to the contact in (2), with an unnormalized finite exterior limit. This verifies the contact test for a specific candidate selected using the measured covariance. The earlier native identification applies on its original two-ball and chronological test families.

Write \(Y_m(z)=e^{-m|z|}/(4\pi |z|)\), \(u=Y_m(x-p)\), \(v=Y_m(x-q)\), \(r=|p-q|>0\). The tensor at mass \(m\) is
\[
 D_{ij}^{m}=\partial_i u\partial_j v+\partial_j u\partial_i v
                -\delta_{ij}(\nabla u\cdot\nabla v+m^2uv).
\]
It has the uniform global estimate
\[
 \int_{\mathbb R^3}\bigl(|\nabla u||\nabla v|+m^2uv\bigr)dx
       \le C\, e^{-mr}(1+mr)/r .                                  \tag{7}
\]
Indeed, for \(m>0\), \(\int uv\,dx=e^{-mr}/(8\pi m)\), by differentiating the Yukawa resolvent in \(m^2\). Set \(s=|x-p|\), \(t=|x-q|\) and expand \(|\nabla u||\nabla v|=(m+1/s)(m+1/t)uv\). On \(s<r/2\), the integral of \(uv/s\) is at most \(C e^{-mr}r^{-1}\int_{s<r/2}s^{-2}dx\), since \(t\ge r/2\) and \(s+t\ge r\). On \(s\ge r/2\), use \(1/s\le2/r\) and the resolvent integral. Multiplication by \(m\) bounds this mixed term by \(C(m+1/r)e^{-mr}\); the other mixed term has the same estimate by symmetry. Finally \(\int uv/(st)dx\le C e^{-mr}\int s^{-2}t^{-2}dx=C' e^{-mr}/r\) by scaling and integrability at both poles and at infinity. This last estimate also proves (7) at \(m=0\).

Smear \(D^m\) in the two positions against the shrinking profiles at \(c\) and integrate in the original \(d\eta(m)\) to form \(D_\epsilon\). Equation (7) bounds its total variation by \(C M_\epsilon\) via (1). Its Ward reading is exactly the pair force: differentiating in the first tensor index gives \(-\delta_p\partial_jY_m(p-q)-\delta_q\partial_jY_m(q-p)\). This product identity holds distributionally since the two poles are separated and locally integrable derivatives multiply smooth factors near either pole. On compact sets of \(x\) away from \(c\), the unnormalized \(D_\epsilon\) converges uniformly to the mass integral of \(D^m(x;c,c)\). All factors there, including their first spatial derivatives, admit polynomial-in-mass bounds with fixed exponential damping, integrable against \(\eta\). Thus every local weak measure limit of \(D_\epsilon/M_\epsilon\) is supported at \(c\); compactness from (7) and the unique order-zero conclusion after (3) give convergence of the entire family to \(-I\delta_c\). This is a two-magnetic-slot contact result. Bounded reflected tensor vectors on the full interacting magnetic Hilbert space require further Gram bounds.
