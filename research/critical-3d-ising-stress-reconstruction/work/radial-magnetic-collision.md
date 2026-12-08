# Ward contact at simultaneous magnetic collisions

Suppose an actual contact-free magnetic tangent has covariance \(A|p-q|^{-2\Delta}\), \(1/2<\Delta<1\), and satisfies the conformal radial hypotheses and bounded spherical translation measurement of [Radial translation primary](radial-translation-primary.md). Use the conserved even spin-two primary \(J\) selected there with the indicated unit translation normalization. Assume the ordinary radial state of \(J(x)\Phi(p)\) on an enclosing sphere exists and varies continuously with the separated insertions, as in that note's last section. Use radial products of the original magnetic field for arbitrarily many distinct exterior pins and the corresponding reflection pairing. These conformal and norm assumptions are extra inputs on the magnetic tangent.

If its odd scalar primary space at dimension \(\Delta\) is simple, the same \(J\) admits a continuum stress insertion obeying the **full compressible translation Ward identity at every magnetic order**, including simultaneous collisions and arbitrary overlapping ordinary smooth magnetic smears. For \(m(\mathbf p)=\langle\prod_i\Phi(p_i)\rangle\), its distribution is
\[
 {\cal T}_{ab}(x;\mathbf p)=
 {\rm pv}_{x}\big\langle J_{ab}(x)\prod_i\Phi(p_i)\big\rangle
 -\frac{\Delta}{3}\delta_{ab}\sum_i\delta(x-p_i)m(\mathbf p).             \tag{1}
\]
The principal value removes spherical neighborhoods at each distinct \(p_i\); the resulting readings against smooth joint masks are locally integrable in all the pins. No further term on a multiple diagonal is needed for this extension. In particular on a compactly supported velocity its strain gives \(\sum_i v(p_i)\cdot\nabla_i m\) in the magnetic variables. The conclusion holds for the actual ordinary moments because their pair majorants with contact-free covariance give no magnetic moment mass to any diagonal. The argument uses the original Ising pairing bound to pass through the multiple collisions.

## The odd radial product

In the degenerate case let \(\Psi\) be the odd scalar of dimension \(\Delta\) defined by the unit translation charge around \(\Phi\), with \(Q_\nu\Phi=\partial_\nu\Psi\) and projection onto \(\Phi\) equal to \(\Phi\). If the space is simple, \(\Psi=\Phi\). Below write \(m_i^\Psi=\langle\Psi(p_i)\prod_{j\ne i}\Phi(p_j)\rangle\). The proof also gives (1) in the degenerate case with \(m_i^\Psi\) in the \(i\)-th delta term and \(\nabla_i m_i^\Psi\) in the corresponding force.

Conservation rules out all scalar primaries of dimension \(\delta\ne\Delta\) from the separated \(J\Phi\) radial product. To see this, place \(\Phi\) at zero and a scalar of dimension \(\delta\) at infinity. The tensor structure is \(c\,r^{-3-\Delta+\delta}(n_a n_b-\delta_{ab}/3)\), \(n=x/r\). Its divergence at \(r>0\) is \(2(\delta-\Delta)c\,r^{-4-\Delta+\delta}n_b/3\). This conclusion holds in a direct integral as well: test scalar-primary packets of compact dimension support, project the weak conservation identity onto these packets, and differentiate the bounded radial factors on that support. A scalar contribution is consequently supported on the atom at \(\Delta\). Its entire descendant family is fixed by that primary coefficient. Every other primary that can appear has positive integer spin and dimension at least two by unitarity. Thus, after the level-zero scalar and its first derivative, the radial product has no spectrum below two. Dilating from a fixed inner radius to a smaller one bounds the remainder by the corresponding power of the ratio of radii in the observing-sphere Hilbert norm. The fixed-radius norms are bounded uniformly in the direction by rotation covariance and continuity.

For clarity the scalar coefficient for arbitrary multiplicity is
\[
 J_{ab}(p+rn)\Phi(p)=a_0 r^{-3}
 (n_an_b-\delta_{ab}/3)\Psi(p)+\text{terms of higher radial dimension},
 \qquad a_0=-\frac{3\Delta}{8\pi}.                                      \tag{2}
\]
Indeed pair with a scalar \(S\) in the dimension-\(\Delta\) primary space, writing the two-point amplitude as \(A_{\Psi S}\). The separated \(J\Phi S\) structure has the same form used for \(J\Phi\Phi\) in the [two-pin flux normalization](radial-translation-primary.md#normalization-and-the-distribution-at-two-external-magnets). Integration of its traction against a constant translation gives \(\partial_p\langle\Psi(p)S(q)\rangle\); hence its three-point coefficient is \(a_0 A_{\Psi S}\). This determines the entire level-zero vector by its pairings in that eigenspace. At fixed outer radius \(b\), after subtracting (2), the norm of the remainder is bounded by
\[
 C r^{-3} b^{-\Delta}(r/b),\qquad r\le b/2 .                             \tag{3}
\]
Indeed under the unit-radius identification the product carries \(b^{-3-\Delta}\); dilation from radius \(1/2\) to \(r/b\) gives the factor for a state of dimension at least \(\Delta+1\). Here and below the choices \(1/2\) and other fixed radius fractions only affect constants.

For distinct pins integrate the conserved stress outside the small balls. The boundary flux of a constant test value yields \(\nabla_i m_i^\Psi\) by the charge-state identity. The linear part of the test velocity in the \(i\)-th ball pairs with (2). Its inward-normal contribution is
\[
 -a_0\,\frac23\int_{\mathbb S^2}n_b n_c\,d\omega\,\partial_c v_b(p_i)
       m_i^\Psi=\frac{\Delta}{3}\operatorname{div}v(p_i)m_i^\Psi.
\]
The remaining part of the velocity vanishes quadratically and the error in (3) vanishes in the affine flux limit. This proves the Ward identity for an arbitrary smooth velocity after including the contact in (1), with \(\Psi\) as above.

## A uniform estimate with arbitrarily many colliding pins

Fix all tests on bounded boxes and write \(d_i=\min(1,\min_{j\ne i}|p_i-p_j|)\). The vacuum and one-pin readings are zero by spin or flip symmetry. For \(n\ge2\), the reflected norm of any exterior magnetic word relative to a sphere centered at \(z\) of radius \(b\), with all its pins \(p_k\) at distances \(s_k=|p_k-z|\ge 2b\), is at most
\[
 C_n\prod_{k}\min(1,s_k,\min_{l\ne k}|p_k-p_l|)^{-\Delta}.            \tag{4}
\]
The minimum over neighbors here concerns the exterior word. To verify (4), reflect the word by conformal inversion and bound its squared norm by the actual magnetic pairing sum. Covariances on either copy are \(A|p_k-p_l|^{-2\Delta}\) after including the Kelvin weights. For a cross pair the weighted covariance is
\[
 A(s_k^2s_l^2/b^2-2(p_k-z)\cdot(p_l-z)+b^2)^{-\Delta}
 \ \le\ C b^{2\Delta}(s_ks_l)^{-2\Delta}.
\]
This includes the cross pair of the two copies of one pin. The factors in (4) bound each pairing endpoint separately, since \(s_k,s_l\ge2b\). This proof applies at arbitrarily small observing radii with the same constant. It uses only the original scalar magnetic words in the exterior, even when the interior state is \(J\Phi\), \(\Psi\) or its derivative.

For fixed distinct pins denote \(r=\min_i|x-p_i|\) and choose a nearest pin \(p_i\). On the region \(r\ge d_i/8\), take \(z=x\) and \(b=r/4\) in (4). The state \(J(x)\) has norm at most \(C r^{-3}\) at this radius. For \(k\ne i\), \(|x-p_k|\ge |p_k-p_i|/2\), and for the nearest pin the region gives \(r\ge d_i/8\). It follows that
\[
 \left|\big\langle J(x)\prod_k\Phi(p_k)\big\rangle\right|
 \le C_n r^{-3}\prod_k d_k^{-\Delta}.
\]
Integrating over this part of the bounded \(x\)-box costs at most \(C_n\prod_k d_k^{-\Delta}(1+\sum_k|\log d_k|)\), by polar integration at each nearest pin.

In the remaining disjoint balls \(r=|x-p_i|<d_i/8\), use the observing sphere of radius \(b=d_i/4\) centered at \(p_i\). Apply (4) to all the other magnetic pins to bound their norm by \(C_n\prod_{k\ne i}d_k^{-\Delta}\). The scalar state at this sphere has norm \(C b^{-\Delta}\), giving \(|m_i^\Psi|\le C_n\prod_k d_k^{-\Delta}\). The leading tensor (2) has zero spherical mean. For a joint mask subtract its value at \(x=p_i\) from that leading angular integral; this costs a bounded first \(x\) derivative times \(r\). The remainder (3) costs only \(\int_0^{b/2}(r/b)\,dr/r\). This proves the same bound, with the outer logarithm, for the full principal-value reading. The argument applies componentwise to all smooth joint masks with constants times their \(C^1_x\) norm. It also dominates a simultaneous common-radius removal of the pin balls: when the cutoff meets a second pin ball in the isolated region, its radius is already a fixed fraction of \(d_i\); for smaller cutoffs the central excluded sphere is radial, and for larger ones the entire inner ball is excluded.

Here are the elementary integrability estimates in \(\mathbf p\). For \(\beta<3/2\), \(\prod d_i^{-\beta}\) is locally integrable. Expand its bound into finitely many graphs by choosing one nearest-neighbor edge of exponent \(\beta\) or the constant one at each vertex. Integrate leaves of the resulting directed trees using the bounded single-edge integral on a box. Each surviving cycle of length at least two is bounded by the corresponding product of Hilbert–Schmidt norms of the compact-box kernel \(|p-q|^{-\beta}\); a two-cycle uses its squared norm directly. The logarithms above are absorbed by increasing \(\Delta\) slightly. This proves the claimed extension of (1) and its delta terms.

In fact each derivative in the force is separately integrable here, including with multiplicities at \(\Delta\). The derivative state at the same sphere has norm \(C b^{-\Delta-1}\), so
\[
     |\nabla_i m_i^\Psi|\le C_n d_i^{-1}\prod_k d_k^{-\Delta}.          \tag{5}
\]
The same graph estimate applies to this bound by assigning exponent \(\Delta+1\) to the distinguished outgoing edge of \(i\) when \(d_i<1\). A heavy edge on an attached tree integrates when that edge reaches a leaf. If it lies on a cycle, integrate its common endpoint with a neighboring edge: the integral of \(|x-z|^{-\Delta-1}|z-y|^{-\Delta}\) over a box is uniformly bounded because \(2\Delta+1<3\), by weighted arithmetic-geometric mean. The remaining path integrates by its leaves. This covers a two-cycle as well. Thus (5) is also the distributional derivative of \(m_i^\Psi\) in its \(i\)-th coordinate: excise pair distances below \(\epsilon\) by smooth cutoffs, and bound derivatives of the cutoffs involving \(p_i\) by \(C_n/d_i\) on shrinking collision sets. Their contribution tends to zero by the integrability just proved. The fixed-distinct-pin Ward identity can now be integrated on all joint tests; both sides have the integrable bounds above. For simple odd spectrum this gives (1) with the full original magnetic moments at every order.

The conclusion is a continuum distribution in the conformal branch. Approximating the separated radial reading by the original spins follows from the buffered construction for \(J\); convergence of their uncut mixed distributions at lattice collision scales still requires microscopic control.

## What the original spins already realize at coincidence

In the simple branch the delta term in (1) itself has an uncut point-local native tensor on every magnetic word. In the window convention \(X_a(f)=b(a)\sum_j f(aj)\sigma_j\), let \(e\) be one nearest-neighbor displacement in lattice units and set
\[
  C_a(h)=\sum_i h(ai)\,
    \frac{\sigma_i}{2\mu(\sigma_i\mid\sigma_{i^c})}\,\sigma_{i+e}.
\]
One may average the six choices of \(e\). The local observable is even and centered. Its mixed joint distribution with \(n\) magnetic insertions tends to \(\sum_j\delta(x-p_j)m(\mathbf p)\), with no pin cutoffs. It therefore suffices to multiply this scalar observable by \(-(\Delta/3)\delta_{ab}\) for the explicit trace term. This uses the native conditional-spin identity also underlying [Jacobian spin contact](jacobian-spin-contact.md).

Indeed sum over all assignments of the \(n\) magnetic sites with their original weights \(b(a)^n\). Conditional summation at \(i\) gives zero unless an odd number \(k\) of slots equal \(i\); when \(k\) is odd, those slots are deleted and the ordinary exterior word retains \(\sigma_{i+e}\). For \(k\ge3\) the sum, even with a bounded joint test on a fixed box, is \(O_n(b(a)^{k-1})\) times a bounded positive magnetic moment of order \(n-k+1\). To see this use an enlarged nonnegative smooth cutoff for the shifted pin and each surviving slot and drop the exclusions by positivity of even spin moments. Terms at odd total degree vanish by parity. For \(k=1\) remove the restriction that other slots avoid \(i\). Its error is bounded by the ordinary same-order magnetic moment measure on a pair distance at most \(a\), after shifting the distinguished site to \(i+e\). On fixed boxes these errors tend to zero: contact-free pair domination gives zero mass to each limiting pair diagonal, and weak convergence against an enclosing positive cutoff controls its shrinking neighborhoods. The shifted joint test differs uniformly by \(O(a)\) from its value with the stress at the distinguished pin. This gives the asserted delta distributions and also handles general smooth joint tests of the stress and all pins.

There is a native measurement of the principal value if one allows an explicit separation cutoff on the **joint experiment** before removing it. Multiply the joint mask by smooth cutoffs of all stress–pin and pin–pin distances, zero below \(\epsilon\), one beyond \(2\epsilon\), radial for each stress–pin pair. At fixed \(\epsilon\) all insertions are buffered. The quadratic radial spin approximants from [Radial translation primary](radial-translation-primary.md) then recover the separated reading: on each small product box in a finite partition, the radial error pairs against an exterior word bounded by (4). Fixed-stage smooth quadratics lift onto the magnetic subsequence by ordinary moment convergence, also for joint tests by smooth product approximation with bounded fixed-stage magnetic moment measures. Send \(\epsilon\) to zero. For fixed distinct pins the radial cutoffs give the stated principal value; the estimates above dominate the limit uniformly in \(\mathbf p\). The uncut native scalar contact can be added throughout. The outstanding microscopic estimate is convergence of the principal-value part with the original joint tests at arbitrarily small stress–pin separation on a single sequence of local tensors.
