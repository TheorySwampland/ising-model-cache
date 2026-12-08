# A signed current measurement of the spin-two atom

Take the contact-free conformal magnetic tangent of the [axial four-point test](axial-quadrupole-atom.md), with \(K(x)=A|x|^{-2\Delta}\), \(1/2<\Delta<3/2\). The test's endpoint weight \(p\) is determined by a **fixed finite set of relative orientations** in the original Ising double current. Write \(r=2^{-k}r_0,\ r_0<1/4,\ h=r_0r\). There are two explicit positive probability-weighted averages \(P_-(h),P_+(h)\) of connections between the two source pairs, and a constant \(B>0\) independent of \(k\), such that
\[
                  \lim_{k\to\infty} h^{-4} B\,[P_-(h)-P_+(h)]
                          = 2^{4\Delta-1}p/A^2.                         \tag{1}
\]
The averages have exactly the same total weight. Thus any orientation-independent part of the connection probability cancels, regardless of its order at small \(h\). A positive atom forces a signed difference of order \(h^4\) on every sufficiently small dyadic scale. The formula by itself does not determine the sign of the limiting coefficient in the critical model beyond nonnegativity.

## Fixed orientations with a spectral error estimate

Use the polarizations \(a=e_3,\ n=e_1,\ M=\operatorname{sym}[(a\times n)\otimes n]\) and \(w(R)=M:RMR^\mathsf T\) from the axial test. Replace Haar probability in both copies of that test by the following 108 positive weights \(q_j\). For Euler rotations \(R=R_z(\alpha)R_y(\beta)R_z(\gamma)\), take \(\alpha,\gamma\) independently uniform on the six angles \(2\pi l/6\) and \(\cos\beta\) at the three Gauss–Legendre nodes for uniform probability on \([-1,1]\) (nodes \(0,\pm\sqrt{3/5}\), weights \(4/9,5/18,5/18\)). The two cyclic sums remove every nonzero left or right azimuthal magnetic number in a rotation matrix element of spin at most five. The remaining zonal element is a Legendre polynomial of degree at most five, integrated exactly by the three nodes. Since \(w\) is a spin-two matrix element, the quadrature agrees with its Haar-weighted action on all spin \(j\le3\) sectors by the tensor-product rule. Retain the central-inversion difference of the pair separately.

Denote the resulting dyadic reflected four-point reading by \(\widetilde m_k\), and the original Haar reading by \(m_k\). The extra component \(e\) of the unit-sphere state at \(r_0\) has only spins \(j\ge4\), all of odd spatial parity. Its radial energy is at least \(11/2\). Indeed in a scalar family odd levels have odd spins, so any remaining spin comes from at least level five of a scalar of dimension at least \(1/2\). The vacuum has no such descendants. For a coupled spin-two primary a remaining odd level is at least three, giving energy at least six; for higher even-spin primaries it is at least one, again giving at least six. Only natural-parity even-spin primaries enter this two-magnet state. Orthogonality and the positive radial semigroup give
\[
        0\le\widetilde m_k-m_k
        =\langle e,2^{-k(D-4)}e\rangle\le 2^{-3k/2}\|e\|^2 .
\]
In particular \(\widetilde m_k\downarrow p\) even in the absence of a gap above the dimension-three primary.

## Wick contribution at the first nonzero order

Let \(m^{\rm W}(h)\) denote the identical finite measurement with the true two-point function and the three Wick pairings. With no change of weights,
\[
 m^{\rm W}(h)=\frac{64 A^2}{75}\Delta^2(\Delta+1)h^{2\Delta-1}
                      +O_{\Delta,A}(h^{2\Delta+1}).                    \tag{2}
\]
Here are the angular factors. Put \(b_\pm=(a\pm n)/\sqrt2\). Before inversion signs and the two orientation averages, the two crossed pairings have overall prefactor \(A^2 h^{2\Delta-4}\). Each cross edge carries \(k_z(c)=(1-2zc+z^2)^{-\Delta}\), with \(z=2h\) and \(c=b_i\cdot U b_j\) for relative rotation \(U\). The internal pairing cancels identically. Odd subtraction kills all even orders and multiplies an odd order by four. At orders one and three the quadrature is exact at each end. Single-edge linear and cubic powers have spins one and three only. In the cubic coefficient the surviving mixed terms therefore equal \(4\Delta^2(\Delta+1)\langle L,U L\rangle\) under the spin-two projection, with
\[
 L=b_+\otimes b_-^{\otimes2}+b_-\otimes b_+^{\otimes2}.
\]
The spin-two part of \(L\) identifies isometrically with \(2M/\sqrt3\): apply \(\sqrt{2/3}\,C\), where \(C(u\otimes v^{\otimes2})=\operatorname{sym}[(u\times v)\otimes v]\), as in the [level-one normalization](axial-quadrupole-atom.md#norm-of-the-normalized-primary-from-the-even-quadrupole). The two Haar weights acting on \(\langle M,U M\rangle\) give \(|M|^6/25\), with \(|M|^2=1/2\). Together with \(z^3\) and the four from odd subtraction this gives (2). The Taylor remainder after odd projection is \(O(z^5)\) uniformly over both orientations because \(|c|\le1\) and \(z\le2r_0^2<1\). In particular the protected limit comes entirely from the connected four-point function. At the Gaussian free-scalar endpoint \(\Delta=1/2\), the same calculation gives a nonzero Wick limit \(8A^2/25\); the strict lower endpoint in (1) matters.

## The original double-current weights

For \(\alpha=(j,\sigma)\), \(\sigma=\pm1\), put \(d_\alpha=\sigma q_j w(R_j)\). Take the outer pair at \(\sigma R_j(a\pm n)/(2r_0)\), its two Kelvin weights included in \(\widetilde m_k\). For a second index \(\beta=(l,\tau)\) take the inner pair at \(\tau r R_l(a\pm n)\). Let \(P_{\alpha\beta}(h)\) be the double-current connection probability with the outer two labels as the sources of the first current and the inner two as the sources of the second. Precisely, on the tangent it is the limit of **pair-weighted** original experiments. For distinct lattice marks the switching identity is
\[
        U_4(1,2,3,4)=-2\langle\sigma_1\sigma_2\rangle
                          \langle\sigma_3\sigma_4\rangle\,
                         {\mathbb P}^{12,34}(1\longleftrightarrow3).
\]
It follows by switching the two cross pairings into the \(12,34\) source partition; equivalently in the four-source-plus-empty representation each of the three pairing events occurs once in a two-component source partition, and all three occur in the all-connected partition. The all-connected weight is invariant when the sources are switched to \(12,34\). The pair-source identity with the labels permuted is also recorded in [Duminil-Copin, *Random currents expansion of the Ising model*, Eq. (24)](https://www.unige.ch/~duminil/publi/2016EMS_proceedings.pdf#page=15). For the finite geometry first take disjoint normalized nonnegative smears about each point, with the same physical weights as the magnetizations. Sum the current probabilities with the product of the two measured pair functions and the four smears, then divide by the summed pair weight. The numerator is exactly minus half the smeared ordinary fourth cumulant. Take the original magnetic subsequence and then shrink the smears at fixed \(k\). Distinct-point magnetic continuity and the nonzero pair denominator give a number in \([0,1]\). This construction avoids any assertion about convergence of the unsmeared current geometry or a prescribed bare lattice pin.

The inner and outer within-pair distances are \(2r\) and \(1/r_0\). Combining their covariances, the two outer Kelvin weights and the two scale prefactors gives \(A^2 2^{-4\Delta}h^{-4}\), independent of the orientations. As a result
\[
 \widetilde m_k=m^{\rm W}(h)
          -2A^2\,2^{-4\Delta}h^{-4}\sum_{\alpha,\beta}
                                            d_\alpha d_\beta P_{\alpha\beta}(h).
\]
Since \(\sum d_\alpha=0\), the positive and negative parts of the product weights each have mass \(B=(\sum_\alpha |d_\alpha|)^2/2>0\). Normalize each part to obtain \(P_+(h)\) and \(P_-(h)\), respectively. The last identity and (2) prove (1). More quantitatively the negative-minus-positive weighted difference is at least \(2^{4\Delta-1}A^{-2}h^4[p-m^{\rm W}(h)]\), since \(\widetilde m_k\ge p\); here “weighted difference” includes \(B\). Conversely even if both classes have large connection probabilities, a difference \(o(h^4)\) along any sequence of these dyadic scales forces \(p=0\). These statements use the full switching weight on each of the finitely many actual experiments.

## Resolving the next spin-two spectral weight

The same finite configurations resolve more than the protected endpoint. Let \(d\rho_2(\delta)\) be the squared coupling measure of spin-two primary families in the centered antipodal expansion, with the convention that the leading term of \(r^{2\Delta}\Phi(rn)\Phi(-rn)\) in an isometric primary fiber is \(r^\delta c_\delta N(n)\), \(N(n)=nn^\mathsf T-I/3\). Include multiplicities in the squared norm. On the energy range \(4\le E<11/2\), the positive radial spectral measure of the finite orientation state is exactly the pushforward under \(E=\delta+1\) of
\[
                  \frac{2(\delta-1)}{75}\,
                     r_0^{2(\delta-3)}\,d\rho_2(\delta).                 \tag{3}
\]
A scalar family is absent from the axial spin-two channel and the first omitted rotational sector starts at \(11/2\), as proved above. The level after the first odd level of an even spin-two primary has odd level at least three and hence energy at least six. A higher coupled primary is even and has primary dimension at least five, so cannot contribute at \(E<11/2\) in odd parity. Thus only the first descendant of the displayed spin-two fiber remains. Its level-one spin-two Gram factor is \(2(\delta-1)\). The shift of the antipodal pair, odd subtraction and polarization weights are exactly those in the [endpoint computation](axial-quadrupole-atom.md#norm-of-the-normalized-primary-from-the-even-quadrupole); at \(\delta=3\) the factor was \(4\) and the squared angular coefficient was \(4/75\). Replacing the Gram factor and retaining the radial power gives (3), also for a direct integral on compact dimension intervals.

Indeed \(\widetilde m_k\) are the Hausdorff moments of \(x=2^{-(E-4)}\in[0,1]\); polynomial density determines this positive measure. For any particular \(3\le\delta_*<9/2\), its atomic weight in (3) is the decreasing limit of the finite-data minima
\[
 \min_{\deg P\le N,\ P(2^{-(\delta_*-3)})=1}
                \sum_{i,j} P_iP_j\,\widetilde m_{i+j}.
\]
The mass of the indicated atom bounds every trial norm below. Powers of \(1-(x-2^{-(\delta_*-3)})^2\) converge pointwise to its indicator and are bounded by one, proving sharpness. In particular a coupled spin-two primary at \(7/2\) has an isolated test at \(x=2^{-1/2}\), even in the presence of a stress atom or continuous spectrum at nearby dimensions. Zero weight excludes a magnetic coupling there; it cannot exclude an uncoupled primary in the ambient theory. To cover all \(3\le\delta<5\), use eight equidistant azimuths and four Gauss–Legendre nodes. Exactness through spin seven now removes rotational errors through spin five, and omitted spins \(j\ge6\) have energy at least \(j+1/2\); the same proof then gives (3) throughout \(4\le E<6\). All these moment inputs can equivalently be obtained from the full switched contrasts and the explicitly known Wick four-point function above.
