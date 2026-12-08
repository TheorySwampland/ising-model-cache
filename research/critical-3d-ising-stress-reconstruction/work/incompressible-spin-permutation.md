# A single finite Gibbs permutation for every volume-preserving transport

Let \(\phi\) be a smooth volume-preserving diffeomorphism of \(\mathbb R^3\) equal to the identity outside a compact set. At every sufficiently fine mesh there is a **deterministic permutation** \(P_a\) of the original spins, equal to the identity outside a common compact, whose reading satisfies, for every smooth compact magnetic source and \(1\le p<\infty\),
\[
 \|X_a(f;(\sigma_{P_a(q)})_q)-X_a(f\circ\phi^{-1};\sigma)\|_{L^p}
                                    \le C_{f,\phi,p}\sqrt a .            \tag{1}
\]
The permutation is independent of the sources and of the magnetic subsequence. Its [positive Gibbs likelihood](spin-permutation-contact.md) needs only the spins within \(O_\phi(\sqrt a)\) of the following closed set \(K\) in the site coordinates of the rearranged configuration. Remove every open set on which \(\phi\) agrees locally with a Euclidean rigid motion whose rotation preserves the cubic lattice. The remaining set is \(K\). Different connected components of the open complement may undergo different translations and cubic rotations. Magnetic profiles can cross all their boundaries. The exact inverse permutation implements \(\phi^{-1}\) with the same order of error and its likelihood lies near \(\phi(K)\).

This strengthens the [finite deformation by random copies](finite-deformation.md) for the volume-preserving class. Conversely if a compactly supported smooth deformation has its volume-density pushforward on every smooth magnetic test approximated in native \(L^2\) by compact permutations in a common bounded region, then it preserves volume. Thus the restriction in (1) is exact. The [regional bond commutator](regional-spin-stirring.md) gives a separate infinitesimal realization using only exchanges of adjacent spins.

## Rounding the rigid motions without changing volume

On each component \(U\) of \(K^c\), write \(\phi(x)=R_U x+d_U\). The rigid motion is constant on the component by local equality. Put \(\Omega=\phi(U)\) and \(\delta_U=a\,\mathrm{round}(d_U/a)-d_U\), so \(|\delta_U|\le C a\). The unbounded exterior component has \(\delta_U=0\). All nontrivial corrections have support in a common bounded box. For \(w=\sqrt a\) choose \(0\le\theta_\Omega\le1\), supported at depth at least \(w\) in \(\Omega\), identically one at depth at least \(2w\), with \(\|\partial^j\theta_\Omega\|_\infty\le C_j w^{-j}\). Convolve the indicator of the component eroded by \(3w/2\) with a unit smooth mollifier of radius \(w/4\). This works for arbitrary open components, including those without a point of depth \(2w\).

In the image coordinates use the vector field
\[
 Z(y)=\sum_U \nabla\times
       \left(\tfrac12\theta_{\phi(U)}(y)(\delta_U\times y)\right).
\]
It is smooth, compact and divergence-free. The active supports are disjoint and each nonzero term requires a component containing a ball of radius \(w\), so at a fixed mesh only finitely many bounded components can contribute. The compact bound on \(|y|\) gives \(\|Z\|_\infty\le C a/w\), \(\|DZ\|_\infty\le C a/w^2\). Its time-one flow \(\Psi\) preserves volume, is uniformly bi-Lipschitz, and differs from the identity by \(O(a/w)\). Deeper than \(3w\) in each image component the entire time-one trajectory is translation by \(\delta_U\), since the constant trajectory segment stays where the cutoff is one. Thus \(\phi_a=\Psi\circ\phi\) preserves volume, is uniformly bi-Lipschitz, and both it and its inverse are \(O(\sqrt a)\) from the respective original maps. Outside an \(O_\phi(w)\) neighborhood of \(K\), it is exactly \(x\mapsto R_U x+a\,\mathrm{round}(d_U/a)\). Indeed \(\phi\) and its inverse are Lipschitz, taking the component boundaries to the image boundaries. This procedure also handles \(K=\varnothing\), when \(\phi\) is the identity.

## Matching mesh cells and locating the density

Use half-open mesh cubes \(Q_p\) centered at \(ap\). In a finite box of cubes containing the support of \(\phi_a-\mathrm{id}\) and an exterior margin, set
\[
 B_{pq}=a^{-3}|Q_p\cap\phi_a^{-1}(Q_q)|.
\]
The rows and columns sum to one by finite additivity and preservation of volume. Every set of rows has at least as many neighboring columns with \(B_{pq}>0\), since each such column has mass at most one. Hall's theorem gives a bijection \(q=P_a(p)\) using only positive entries. Set it to the identity outside the box. Uniform Lipschitz continuity implies \(|aP_a(p)-\phi_a(ap)|\le C a\) for every \(p\), and the inverse bound follows from inverse Lipschitz continuity. Where a mesh cube is entirely in one of the deep rigid regions, its image is a mesh cube up to boundaries, since \(R_U\) preserves coordinate cubes. Its matching edge is forced, including the exact cubic rotation and the rounded translation.

A site \(p\) at physical distance more than \(C_\phi(w+a)\) from \(K\) and all its nearest neighbors therefore use the same lattice isometry. The images of all six neighbors are *exactly* the six neighbors of \(P_a(p)\). In the pullback bond graph the six incidences at \(p\) are unchanged. Applying this observation at each deep site shows that every surviving bond energy in the likelihood difference has both endpoints in the claimed collar. A bond in the changed graph may join two distant sites in that collar. The same argument for the inverse uses \(\phi(K)\), by the inverse position approximation and the forced isometries.

The coefficient at an original spin \(q\) in the rearranged source is \(f(aP_a^{-1}(q))\). Its difference from \(f(\phi^{-1}(aq))\) is \(O(\sqrt a)\), and all differences have common compact support. The original even-moment pairing bound with a smooth compact envelope equal to one on this support proves (1). Hölder gives joint convergence on every magnetic word with arbitrary overlaps, including unchanged probes. For any fixed finite composition use the same actual permutations, with the product approximating the composed diffeomorphisms in both directions by the individual position estimates and Lipschitz bounds. If no collar localization is required, the same matching on the original \(\phi\) directly gives \(O(a)\) in (1).

For the converse take \(f=1\) on a neighborhood containing the permutation region, the support of \(\phi-\mathrm{id}\) and its image, with compact smooth cutoff outside. Every such permutation fixes the original magnetic sum exactly. The proposed test pushforward differs from \(f\) by \(g=|\det D\phi^{-1}|-1\) on the deformed region and by zero elsewhere. If \(g\not\equiv0\) then \(X(g)\) has strictly positive variance on every normalized magnetic tangent, since its white or regular Yukawa covariance has positive Fourier multiplier away from zero momentum. The required \(L^2\) convergence is impossible. Recovering a single local stress from these finite regional likelihoods requires further control.
