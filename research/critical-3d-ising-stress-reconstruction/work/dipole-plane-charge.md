# Spherical force and torque from original crossing planes

Fix an origin in the [window-normalized critical free Ising limit](../input/foundation.md). The spin-one obstruction to the [angular stress construction](chamber-bulk-response.md) consists of the translation force and the torque inside the test sphere. Both are determined by six oriented **coordinate** plane readings of the original spins as functions of height. For an elementary spin-one experiment with generic polarization one stack of parallel planes suffices. The probes can be arbitrary products of ordinary smooth volume fields before projection onto their simultaneous angular momentum. All slots may cross the planes and the sphere. The result holds on every magnetically convergent sequence, including those with a magnetic contact.

## The vector charge on a crossing plane

Write \(g=\sum_i f_i\nabla m_i\) in the sign convention \(\langle T(e(v)) F\rangle=\int g\cdot v\), with the full other magnetic slots in the pinned moment \(m_i\). For an oriented unit coordinate axis \(e\) use
\[
                     Q_e(t)=\int_{e\cdot x>t}g(x)\,dx .
\]
Its component in direction \(e\) is minus the unbuffered \(PH_a\) reading of [the row Hamiltonian](crossing-plane-hamiltonian.md), \(H_a=-a^{-1}\log P\). For a tangential coordinate direction \(j\), insert \(P(U_j-I)/a\) instead, where the convention on the row shift \(U_j\) is that every future spin read moves by \(+e_j\). The reading tends to \(e_j\cdot Q_e(t)\). More explicitly on a periodic transverse section these insertions are centered even functions of the two original rows, given by entrywise division of the indicated kernels by \(P(s,s')>0\). In infinite transverse area the shift reading is equivalently the difference of the two ordinary spin experiments below. For fixed mesh their finite sets of spin positions have the original infinite-volume law in transverse exhaustion by critical Gibbs uniqueness. The unbuffered normal reading has the infinite-section definition in the linked calculation.

Indeed, with the cut between rows closest to \(t\), let
\[
  X_i=X_a(f_i),\qquad
  Y_i=b(a)\sum_{e\cdot ap>t_a}f_i(ap)(\sigma_{p+e_j}-\sigma_p).
\]
The shift reading equals \(a^{-1}\mathbb E[\prod_i(X_i+Y_i)-\prod_iX_i]\) exactly, by transverse invariance of every transfer and the vacuum. Tangential summation by parts without moving the half-space boundary gives \(\|Y_i\|_q=O_{q,f_i}(a)\): the divided tangential profile difference is uniformly bounded on a fixed compact, and its sharp clipping is dominated in all even moments by a positive smooth envelope using absolute magnetic pairings. All nonlinear terms therefore cost \(O_F(a)\). In the linear terms stationarity and [smooth pinned-moment convergence](time-analytic-force.md#local-force-before-taking-a-primitive) give Riemann sums of \(f_i\partial_jm_i\) over the future. Both normal and tangential convergence hold uniformly over cuts in compact height intervals, also after averaging \(F\) against a fixed smooth weight on simultaneous proper rotations of all the continuously rotated profiles sampled on the original lattice. Uniformity in that average follows from the bounded families of smooth seminorms of the profiles and the pinned estimates. With signs defined through future half-spaces, the same argument applies to either orientation of a coordinate plane.

## Cap inversion and finite angular measurement

Use continuum rotated half-spaces to derive the inversion. Set
\[
 \overline Q(t)=\int_{S^2} Q_e(t)\frac{d\Omega_e}{4\pi},\qquad
 \overline K(t)=\int_{S^2} e\times Q_e(t)\frac{d\Omega_e}{4\pi},
\quad a(s)=\int_{S^2}g(sn)d\Omega_n,\quad b(s)=\int_{S^2}n\times g(sn)d\Omega_n .
\]
For \(t\ge0\), the probability of the cap \(e\cdot n>t/s\), \(s>t\), is \((1-t/s)/2\), and the first vector moment of that cap is \(n(1-t^2/s^2)/4\). Fubini gives
\[
  2\overline Q(t)=\int_t^\infty (s^2-ts)a(s)\,ds,\qquad
  4\overline K(t)=\int_t^\infty(s^2-t^2)b(s)\,ds .
\]
The total force and torque of \(g\) vanish by translation and rotation invariance. Consequently the corresponding *enclosed* charges at \(r>0\) equal
\[
 \begin{split}
 F_{\rm in}(r)&=-2[\overline Q(r)-r\overline Q'(r)],\\
 M_{\rm in}(r)&=-6r\overline K(r)+2r^2\overline K'(r)
                           -6\int_r^\infty\overline K(t)\,dt .
 \end{split}                                                       \tag{1}
\]
In fact \(4\overline K(t)-2t\overline K'(t)=\int_t^\infty s^2b(s)\,ds\); integration by parts recovers the exterior third moment. Derivatives in (1) are of the limiting smooth readings. Tested in radius they can equivalently be moved onto the radial mask before taking the native limit. The plane readings vanish past a common radius containing the magnetic supports.

Both charges transform as vectors under simultaneous proper rotations, so their values on any word equal their values on its spin-one projection. Resolve this projection into elementary polarized experiments
\[
       F_{c,d}=3\int_{SO(3)}(c\cdot R d)\,R F\,dR ,
\]
with Haar probability. For example summing \(F_{e_i,e_i}\) gives the spin-one isotypic projection. Keeping \(d,F\) fixed and varying \(c\) gives a vector representation since \(S F_{c,d}=F_{Sc,d}\). Covariance then implies
\[
 Q_e(t)[F_{c,d}]=u(t)c+v(t)(c\cdot e)e+w(t)c\times e .             \tag{2}
\]
The stabilizer of \(e\) acts by planar rotations on \(e^\perp\); its commuting maps there are a scalar and a quarter-turn, with a separate scalar on its axial line. This proves (2) including multiplicities. The coefficients may depend on \(d,F\). Consequently \(Q_e\) and \(e\times Q_e\) are polynomials in \(e\) of degree at most three. The six signed coordinate directions, each with weight \(1/6\), exactly integrate these polynomials: constants and second moments agree, and all odd-degree monomials average to zero. They therefore give both bars in (1) using solely the coordinate cuts above, without changing lattice orientation. For unprojected words first perform the spin-one projection on the external magnetic test; six cuts applied directly to a general word could retain higher angular momenta.

Alternatively for one \(F_{c,d}\) take any coordinate axis \(e\) making an angle strictly between zero and a right angle with the line of \(c\). Measuring the three components on this one stack determines \(u,v,w\) because the three vectors in (2) are linearly independent. Angular averaging then gives
\[
              \overline Q=(u+v/3)c,\qquad \overline K=(2w/3)c.
\]
For a coordinate-aligned polarization one can alternatively measure the same family with generic polarization at fixed \(d,F\), infer its three scalar coefficients, and evaluate (2) for the desired polarization. This includes possible nonzero radial traction and moment for separated positive source pairs after projection, as in the [explicit spherical experiment](chamber-bulk-response.md#what-is-carried-by-the-dipole). Substitution in the radial correction there reconstructs the complete dipole response as a linear combination of magnetic measurements using extended plane charges. Identity (1) identifies the enclosed data on unrestricted radial profiles. The two-row operators extend across whole transverse planes, so this identification by itself does not place a native stress at a point of the sphere.
