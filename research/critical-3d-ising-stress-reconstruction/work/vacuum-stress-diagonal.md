# Renormalizing the vacuum two-stress diagonal

Fix the contact-free unitary conformal radial magnetic branch with \(A|x|^{-2\Delta}\), \(1/2<\Delta<3/2\), and a positive coupled spin-two primary atom in [the four-magnet test](axial-quadrupole-atom.md). Choose the scalar-subtracted quadratic with the unit two-magnet translation normalization. Write \(C_T=\|J(L)\|^2\) for \(L:L=1\), in the radial polarization convention of that test. There is a native two-stress vacuum distribution on *all* compact smooth joint tests after subtracting two translation-invariant local moment counterterms. Its Fourier symbol in the difference variable (forward transform \(e^{-ik\cdot z}\)) is
\[
 \widehat{\mathcal C}_{ij,kl}(k)=\frac{\pi^2 C_T}{24}|k|^3
 \left[\frac{P_{ik}P_{jl}+P_{il}P_{jk}}2-\frac12P_{ij}P_{kl}\right],
 \qquad P_{ij}=\delta_{ij}-k_i k_j/|k|^2 .                              \tag{1}
\]
The symbol vanishes continuously at \(k=0\). The same normalization gives \(C_T=b_\Delta^2\lambda^2/p_0\) from the magnetic four-point endpoint. This resolves the stress–stress collision in the vacuum. Inserting magnetic spectators through this diagonal can require operator-valued contact terms.

## A bound on the original magnetic regularization

At split resolution \(r\), average the normalized traceless estimator \(V_{ur}\) of [the native quadratic formula](scalar-subtracted-quadrupole.md) over \(u\) against a nonnegative smooth probability density supported in \((1,2)\); call this \(W_r\). This small variation of the splitting scale preserves its primary limit and its one-insertion Ward readings by uniformity over sufficiently small positive splits. Each member has zero vacuum expectation. For its vacuum covariance \(C_r(z)\), stationary, real and even under \(z\mapsto-z\), we have componentwise
\[
                        |C_r(z)|\le C(r+|z|)^{-6}.                       \tag{2}
\]
For \(|z|\gg r\), use a separating reflection plane with positive distance comparable to \(|z|\) from each insertion. The physical state on a concentric observing sphere of radius a small fixed multiple of \(|z|\) costs \(C|z|^{-3}\), by the dilation bound of the quadratic formula. Nesting into the enclosing half-space is contractive by the conformal nesting argument in [the buffered estimate](buffered-point-stress.md). Schwarz gives the far bound uniformly in both split parameters. It also gives convergence at fixed \(z\ne0\) to
\[
 C(z)= C_T |z|^{-6}\left[
 (I_{ik} I_{jl}+I_{il} I_{jk})/2-\delta_{ij}\delta_{kl}/3\right],\qquad
                I_{ij}=\delta_{ij}-2\hat z_i\hat z_j .
\]
A tensor component rotated or reflected by the observing geometry obeys the same finite-dimensional norm bound.

For \(|z|=O(r)\), scale to \(r=1\). In midpoint and half-separation variables \(a,b\) the absolute quadratic kernel, after center convolution and the scale average, is bounded by
\[
              C\,1_{\{|a|+|b|\le C\}}\,[1+|b|^{2\Delta-2}] .
\]
For the angular term the scale average fills a smooth annulus of \(b\). For the scalar subtraction the uniform integral in the inner radius contributes the radial Jacobian \(|b|^{-2}\) and its compensated magnetic prefactor contributes \(|b|^{2\Delta}\). The derivatives act on the smooth center bump. The kernel is in \(L^2\) on this compact set. Its internal-pair integral against \(K(2b)\) is finite, since at the origin its radial integrand is bounded by \(C(1+|b|^{2-2\Delta})\). To bound each crossed pairing of two copies, \(|K|\) defines a bounded integral operator on the bounded box by local integrability. Its tensor square and the \(L^2\) kernel bound suffice by Schwarz. The four-spin pairing inequality now bounds the absolute integrated moment uniformly for all such displacements. This proves (2) by the primary dimension of the magnets and the exact normalization \(W_r\sim r^{-3}\) under joint dilation of positions and split. Fixed-scale smooth approximations follow by truncating the displayed absolute kernel and approximating in both its \(L^2\) norm and its internal-pair integral norm. They can be chosen translation covariant and even.

## The contact subtraction and its normalization

For a test \(H(y,y+z)\) in a tensor component, let \(h_y(z)=H(y,y+z)\) and \(h_y^+(z)=(h_y(z)+h_y(-z))/2\). Test \(C_r(z)\) against
\[
       h_y^+(z)-h_y(0)-\tfrac12 z_a z_b\partial_a\partial_b h_y(0)        \tag{3}
\]
and integrate \(dy\,dz\). This subtracts exactly the zeroth moment and half the second moment multiplying the corresponding diagonal delta and its second derivatives in the relative coordinate. The two absolute moments exist by (2); for the quadratic regulator they scale as \(r^{-3}\) and \(r^{-1}\). Near the origin (3) is \(O_H(|z|^4)\); at infinity it grows at most quadratically. These bounds are integrable against \(|z|^{-6}\) in three dimensions. Dominated convergence gives (3) with the separated primary covariance \(C(z)\), for arbitrary joint masks including the diagonal. The answer is homogeneous of degree \(-6\) in \(z\), even and rotation covariant. The difference between two such homogeneous extensions would be a sum of order-three derivatives of delta, which have odd parity. Trace and divergence vanish: the trace vanishes already in (3); the divergence has diagonal support by conservation, degree \(-7\) and odd parity, whereas derivatives of delta of order four are even.

To compute (1), take \(k\) on the third axis and use the \(12,12\) component. The azimuthal average of the dimensionless tensor is \(v^4/2\), with \(v=\hat z_3\). The radial subtraction uses
\[
 \int_0^\infty [\cos t-1+t^2/2]\,dt/t^4=\pi/12 ,
\]
by two integrations by parts. The angular integral then gives \(\pi^2 C_T|k|^3/48\) in this component. Transversality, tracelessness, rotations and parity fix the remaining components, yielding (1). This prescription therefore produces the positive transverse two-point quadratic form with the radial normalization of the measured primary.

## Including the native trace contact

For the full translated magnetic Ward tensor one must also account for its microscopic scalar contact, even though the separated vacuum two-point function is traceless. Use the average over opposite neighbors in the centered conditional-spin formula for this trace in [the collision proof](radial-magnetic-collision.md#what-the-original-spins-already-realize-at-coincidence). Two such contact sites have zero covariance when their neighborhoods are disjoint: one conditional sum then gives zero. Each state's nearest-neighbor conditional probability is bounded below at the fixed finite critical coupling. On a compact center box the absolute sum of the contact–contact covariance is consequently \(O(a^{-3})\), supported at separations \(O(a)\). Testing by (3) reduces this to \(O_H(a)\) for lattice spacing \(a\).

In a mixed trace–quadratic covariance the conditional site must equal one of the two magnet sites of the quadratic. In the fixed smooth-stage limit the surviving term is the original magnetic two-point reading of the neighbor-shifted pin and the other magnet, with the stress coordinate identified with the hit pin. This is the same conditional identity as for a trace with two uncut magnets; two hits at the conditional site give zero. At each fixed \(r\) its absolute mass per unit center volume is bounded by \(C r^{-3}\), by the finite internal-pair integral of the absolute kernel after scaling. Its support has separation \(O(r)\). Hence its subtracted integral is \(O_H(r)\); both orders of the two factors satisfy the estimate. The contact–contact zeroth or second subtraction can depend on the lattice spacing even at fixed \(r\).

For an entirely local distributional counterterm on the lattice, choose translation covariant, inversion-symmetric fixed-stage smears for the quadratic, evaluating midpoint convolutions by relative lattice sums. Use the measured lattice vacuum zeroth and second moments with a smooth even relative cutoff equal to one on \(|z|\le L\) and zero on \(|z|>2L\). Multiply them by the corresponding diagonal jet of the joint test. At fixed \(L,r\) the smooth quadratic lattice pair converges by ordinary magnetic moment convergence, and the finite-range trace rules just proved give the mixed limits and vanishing subtracted trace–trace error. After the smooth approximations at fixed \(r\), the removed large-\(|z|\) tails of the continuum quadratic subtraction cost \(O_H(L^{-1})\) by (2), uniformly for small \(r\). The mixed and pure trace covariances have only short range here. A slow common diagonal \(L\uparrow\infty,\ r\downarrow0,\ a\downarrow0\) and finite test nets on bounded boxes give the uncut limit (1) along the original subsequence. The same diagonal retains earlier separated-stress and single-stress tests. The counterterms renormalize the *product* distribution and are applied to its joint mask; the point operators used in the one-stress Ward experiment are preserved.


## A mixed trace at the collision, at every magnetic order

On the full one-stress Ward branch there are also **operator-valued** local subtractions which extend the two-stress product through coincidence with any number of magnetic spectators when at least one stress polarization is a trace. These prescribe a particular contact convention. In it the conditional trace acts only on the original external magnetic slots, and two conditional traces hit distinct slots. Write \(T(h)=J_{\rm pv}(h)-(\Delta/3)C(\operatorname{tr}h)\), where a single \(C(b)\) in a magnetic word \(F=\prod\Phi(f_i)\) has reading \(\sum_i\langle F^{i}_b\rangle\) with \(f_i\) replaced by \(b f_i\). For one scalar mask \(bI\) and any symmetric \(h\), of arbitrarily overlapping compact support, the renormalized answer is
\[
 -\Delta\sum_i \langle J_{\rm pv}(h) F^{i}_b\rangle
 +\frac{\Delta^2}{3}\sum_{i\ne j}
             \langle F^{i,j}_{b,\operatorname{tr}h}\rangle .              \tag{4}
\]
Here the last word replaces \(f_i,f_j\) separately. The same formula on joint tests is read by setting each trace coordinate equal to its assigned pin. In particular the mixed trace product has zero vacuum reading, consistent with (1). Both possible assignments of the two polarizations agree by exchange.

There are explicit microscopic contact subtractions for (4). On a fixed smooth quadratic stage let its uncentered value at cell \(y\) have terms \(k_y(u,v)\sigma_u\sigma_v\) with distinct sites \(u,v\), absorbing component and mesh weights into the coefficients. Use separated endpoint bumps at fixed split cutoff, and symmetrize under lattice inversions. In the product of \(C_i\) at \(i\) with this quadratic subtract the two-constituent hit observable
\[
 \sum_{u,v} k_y(u,v)\left[
   1_{\{i=u\}}\sigma_{i+e}\sigma_v+
   1_{\{i=v\}}\sigma_u\sigma_{i+e}\right] .                              \tag{5}
\]
Use the same average of neighbor directions as in \(C_i\). Formula (5) is paired against the product mask with the trace coordinate at \(ai\); it is supported only when the trace and quadratic centers are within the native quadratic range. The vacuum expectation subtracted from the quadratic to center it is a constant and contributes no constituent hit. Use (5) with the scalar prefactors of each actual tensor. For a pair \(C_i C_j\) subtract the entire local product at center separations at most three lattice steps (graph distance). These prescriptions do not change any separated-center distribution.

For (5), hold the smooth stage fixed and sum the conditional spin at \(i\) against the word consisting of its two ordinary magnetic constituents and the external smears. The [single-contact identity](radial-magnetic-collision.md#what-the-original-spins-already-realize-at-coincidence) assigns one term to each magnetic slot in the continuum limit, including for an arbitrary smooth joint test of those slots. The two terms assigned to the constituents are exactly the limits of (5); at this fixed stage the neighbor shift moves a smooth joint kernel by \(O(a)\). The other hits are precisely the centered quadratic reading with the corresponding external slot marked. This argument controls coincidences of constituent and spectator sites by the original contact-free magnetic moment bounds in the single-contact proof. It does not require any uniform estimate on the absolute size of (5) as the stage changes. After the cancellation, the remaining fixed-stage continuum expressions converge by the one-stress uncut principal-value theorem.

For \(C_i C_j\) at the retained separations, the two conditional summations commute and neither conditional factor involves the other's site. Each site must hit an odd number of external slots; multiple hits at either site cost an extra positive power of the window normalization by the same argument as for a single site. For the two single hits replace the two selected spins by their respective neighbors, and restore the unrestricted ordinary magnetic moment with the two trace coordinates identified with those pins. The error from requiring the two sites (or the remaining slots) to be separated at the mesh scale tends to zero: the relevant ordinary magnetic moment measures on a fixed box have no pair-diagonal mass, and their positive lattice majorants control shrinking neighborhoods. The finite shifts converge on smooth tests. Two hits of the same slot cannot occur with separated conditional sites. This proves (4), including magnetic coincidences, along a slow diagonal through the fixed stages. A contact convention which counts one magnetic slot twice would add a new explicit distribution supported on the stress–stress diagonal. For two traceless insertions, the [joint diagonal estimate](joint-stress-diagonal.md) bounds the remaining ambiguity by third normal derivatives of delta at every fixed magnetic order.
