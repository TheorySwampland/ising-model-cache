# A spherical reflection test for translation charge

Suppose an actual [window-normalized magnetic tangent](../input/foundation.md) has homogeneous noncontact covariance \(K(r)=A r^{-2\Delta}\), \(A>0\), \(1/2<\Delta<3/2\), and no white contact. The upper limit ensures local volume integrability. The result is conditional on this covariance; neither a homogeneous tangent in this interval nor conformal covariance of its higher moments is assumed to have been selected. At a fixed physical resolution a single translation charge distinguishes a Gaussian field with this covariance from a field with finite spherical reflection norms for its stress. The test leaves the trace and the choice of transverse improvement free.

Let \(T\) have translation Ward readings with ordinary volume pairs. Assume that these readings transform as a symmetric Cartesian tensor under translations and the signed permutations of the three axes. Take a fixed smooth radial unit-integral bump \(w\) supported in the ball of radius \(1/2\) about zero. Write \(T_M(z)=T(w(\cdot-z)M)\) for traceless symmetric \(M\) of Frobenius norm one. Reflect magnetic insertions exterior to the unit sphere centered at \(z\) by
\[
 I_z p=z+\frac{p-z}{|p-z|^2},\qquad
 \Theta_z\Phi(p)=|p-z|^{-2\Delta}\Phi(I_z p).
\]
For smeared words use change of variables, so these are ordinary smooth compact volume tests. Center products by their measured covariance. Its inversion identity ensures that \(\Theta_z\) carries the centering constant to exactly the mean of the reflected product. A spherical norm bound \(B\) on the tests used below means
\[
 |\langle T_M(z)Y\rangle|^2\le B^2\langle(\Theta_zY)Y\rangle.             \tag{1}
\]
Only centered magnetic quadratics appear in (1). This bound would follow from reflection positivity of a joint field under inversion with a uniformly bounded reflected stress at this resolution; it can also be tested directly on magnetic pairs. The input gives plane reflection positivity. A sphere bound is an additional condition. For a homogeneous Gaussian field the magnetic quadratic norm on the right is positive, by Gaussian sphere reflection or by expanding the inverted covariance in the unit ball. In the argument it suffices to use the explicit reflected fourth moments on the specified tests.

On the **Gaussian** branch, if the unit translation charge holds out to distance \(R\), (1) on the corresponding tests costs at least \(b R^{2\Delta-1}\) for large \(R\), with fixed \(b>0\). Thus one fixed buffered, spherically tested resolution of a cubic-covariant stress cannot have bounded magnetic norm on all these experiments, for any choice of improvement. No dilation transformation of the inserted tensor enters the proof. This differs from the [flat-reflection mass count for the canonical tensor](reflected-gaussian-shear.md), which fixes its transverse response. The familiar conformal-primary interpretation uses the Gaussian double-trace spin-two threshold \(2\Delta+2\); the following estimate uses ordinary spin-pair Ward data and the reflected four-spin measurement directly. [El-Showk and Papadodimas, *Emergent spacetime and holographic CFTs*, §4.4](https://arxiv.org/abs/1101.4163)

## A compact solenoidal displacement and a finite magnetic projection

Take two nonnegative smooth bumps \(f,g\) of unit mass supported in small disjoint balls whose centers differ in the first coordinate, so \(\partial_1 K(p-q)\) has a fixed strict sign on their product. Choose a smooth compact divergence-free \(v\) equal to \(e_1\) near the first closed ball and zero near the second one; take the curl of a cut-off linear vector potential. Arrange a positive gap from the support of \(e(v)=\operatorname{sym}\nabla v\) to both balls. Set \(v_R(x)=v(x/R)\), \(f_R(x)=R^{-3}f(x/R)\), likewise for \(g_R\), and \(F_R=:X(f_R)X(g_R):\). Then \(w*v_R\) gives exactly these same constant velocities on the scaled sources for large \(R\). Its Ward charge has absolute magnitude
\[
 |\langle T(e(w*v_R))F_R\rangle|
   =\left|\int f_R(p)g_R(q)\,\partial_1 K(p-q)\,dp\,dq\right|
   =a_0 R^{-2\Delta-1},\qquad a_0>0.                                      \tag{2}
\]
The left side integrates the reading of \(w(\cdot-z)e(v_R)(z)\) over \(z\), with \(\int |e(v_R)|\,dz=R^2\int|e(v)|\). The strain is traceless pointwise. Thus at some \(z\) in its support and some traceless unit \(M\) the absolute local reading is at least \(b_0 R^{-2\Delta-3}\) (decrease \(b_0\) if using a supremum). Every distance from this \(z\) to either source support is between \(c_1R\) and \(c_2R\).

Use the finite cubic group \(G\) including central inversion. On the sources let \(U_D\) rotate or reflect the pair together about \(z\). Form the real projection
\[
 \Pi_z=\tfrac12(I+U_{-I})-|G|^{-1}\sum_{D\in G}U_D.
\]
For every \(M\) above, the reading is unchanged by replacing \(F_R\) by \(Y=\Pi_z F_R\). Inversion fixes \(M\), and averaging a traceless symmetric matrix over the signed permutations gives zero. This uses only the assumed covariance of the mixed readings. Alternatively resolve the local mask into five fixed traceless polarizations in (2); after translating the source configuration about the origin, at least one fixed polarization incurs the growing cost along a subsequence. Ordinary stresses obtained as distributions may first be tested against \(w\) as above. If full rotation covariance is available, the spin-two Haar projection may instead be used; orthogonality of spins zero and one gives the same estimates.

## The two crossed magnetic contractions

For an exterior pair of single insertions at \(p,q\), put \(P=p-z,\ Q=q-z\). The Kelvin-reflected covariance is exactly
\[
 L_z(p,q)=A (|P|\,|Q|)^{-2\Delta}
   \left[1-2t\,\widehat P\cdot\widehat Q+t^2\right]^{-\Delta},
 \qquad t=(|P|\,|Q|)^{-1}.                                                \tag{3}
\]
All four radii in the reflected quadratic test have order \(R\) before inversion. Its crossed Wick contribution is the sum of the two products of kernels (3), integrated against the original unit bumps and the group coefficients on each pair. The product of the radial prefactors is \(O(R^{-8\Delta})\). Expand each bracket to first order as \(1+2\Delta t\,\widehat P\cdot\widehat Q+O(R^{-4})\), uniformly over the configurations and group elements. Constant terms vanish under \(\Pi_z\), and linear terms in the relative rotations vanish by parity. The remaining angular factor is \(O(R^{-4})\). Hence
\[
    \left|\langle(\Theta_zY)Y\rangle_{\rm crossed\ Wick}\right|
                                   \le C R^{-8\Delta-4}.                  \tag{4}
\]
The subtracted internal contraction is exact on both sides. In a Gaussian law (4) is the entire norm squared. Combining (2)–(4) proves the claimed cost, up to a constant independent of \(R\). If the Gaussian norm vanishes on a test of nonzero charge, (1) already fails at that \(R\). Everything is tested at positive magnetic clearance from the local stress patch and its mirror sphere. The strict inequality \(\Delta>1/2\) is used exactly when the lower bound grows.

## A connected four-spin signal if the spherical cost is bounded

Return to a possibly interacting magnetic tangent with the same two-point covariance. Suppose that (1) holds with a common finite \(B>0\) at the fixed unit resolution. Equations (1), (2) and (4) give, on a projected test at every sufficiently large \(R\),
\[
  \langle(\Theta_zY)Y\rangle_{\rm connected}
      \ \ge\ b B^{-2} R^{-4\Delta-6}-C R^{-8\Delta-4}
      \ \ge\ \tfrac12 b B^{-2} R^{-4\Delta-6}.                           \tag{5}
\]
The constants in the first inequality depend only on the chosen geometry and covariance normalization. This measures an angular component of the actual magnetic fourth cumulant. Spherical reflection positivity for the entire interacting theory or an operator product expansion need not be assumed independently if the comparison (1) is established on these particular probes.

In particular one term in the finite signed sum has an absolute fourth cumulant at least a fixed multiple of the last bound. All four probes in that term are positive. The two Kelvin weights together have integral comparable to \(R^{-4\Delta}\). Normalizing the reflected smears to unit integral gives an absolute connected reading at least \(b' B^{-2}R^{-6}\) for a quartet with an inner pair of separation and width of order \(R^{-1}\) and an outer pair of separation and width of order \(R\). The ratios of the widths to the within-pair distances can be fixed small by the original choice of bumps. The Ising fourth-cumulant inequality fixes the sign for these four positive smears, so this lower bound is a Wick deficit. Euclidean invariance identifies different choices of the center by translation. If the *full* magnetic tangent is also exactly scale covariant at dimension \(\Delta\), rescaling the outer separation to order one gives an inner separation \(s=R^{-2}\) and a unit-integral-smear Wick deficit at least \(b' B^{-2}s^{3-2\Delta}\). This last rescaling uses more than a homogeneous covariance. For each fixed \(R\), the four smears, all group-summed preparatory tests and their Kelvin images have their original window-normalized lattice moment limits by the foundation. The sphere estimate (1) for a candidate remains the dynamical input.

For a finite regularization made only of magnetic polynomials in the interior ball one can form its own Kelvin image from the individual magnetic legs. On the Gaussian branch the sphere Schwarz inequality then gives (1) with \(B\) the reflected norm of that regularization. This can first be done for finitely many marks away from the inversion center, or smooth words of that type. The Wick sphere form on them is positive; for the one-particle statement the homogeneous scalar kernel at \(\Delta>1/2\) is plane-reflection positive by its positive Yukawa representation, and mapping a plane to the sphere by a conformal transformation transports this scalar inner product exactly. Wick gives positivity on all magnetic polynomials. Consequently a sequence of such interior magnetic regularizations realizing the stated Ward readings must have unbounded spherical reflected cost if \(\Delta>1/2\). At each fixed outer scale and for each fixed regularization these readings can be evaluated with the ordinary magnetic lattice moments before the diagonal limits. This interpretation applies to a Kelvin operation on magnetic variables and does not assign an inversion transformation law to an unknown bulk stress.
