# The Ward tensor for all flows preserving an anisotropic Gaussian volume

Fix the native critical Ising state and the [exact window normalization](../input/foundation.md). Choose a constant positive diagonal matrix \(A\) with three distinct eigenvalues, in Cartesian coordinates, and let \(\rho(x)=\exp(-x^TAx)\). This is a fixed test-space density; the magnetic law itself retains all its original Euclidean symmetries. There is one symmetric centered spin tensor of **bounded lattice range**, independent of the magnetic order and of the subsequence, with the true translation Ward reading at every fixed order for the full Lie algebra
\[
 {\cal V}_\rho=\{v\in C_c^\infty(\mathbb R^3;\mathbb R^3):
                    \operatorname{div}(\rho v)=0\}.
\]
Every magnetic profile is arbitrary smooth compact, with any overlaps, on every window-normalized magnetic tangent including white contacts. The value of these velocities at each point spans all three directions. For instance \(v=\rho^{-1}\operatorname{curl} H\) is allowed for every smooth compact vector potential \(H\). Taking \(H\) equal near a chosen point to a suitable linear potential gives an arbitrary value there. The bracket is the usual vector-field bracket since Lie derivatives preserving a volume form are closed under commutation.

The conclusion includes convergence in native reflected norm on every coordinate mirror for a prepared magnetic word and strain with positive same-side clearance. Any finite number of pairwise disjoint strains in this class, in arbitrary relative geometry, are represented by the genuine product of this same tensor. Its higher contact extension through **overlapping** tensor supports is given in [the ordered insertion construction](ordered-ward-contact.md).

## Extracting the velocity from the strain

Let \(h=e(v)\) be symmetric gradient, \(n=\nabla\log\rho=-2Ax\), and \(L_\rho v=\operatorname{tr} h+n\cdot v\). There are deterministic local differential operators \(D_\rho\) on symmetric masks and \(B\) on scalar functions, both of order at most two, with
\[
                       v=D_\rho e(v)+B L_\rho v .                         \tag{1}
\]
For a Euclidean rigid motion \(R(y)=a+\Omega y\), \(\Omega^T=-\Omega\), the polynomial \(n(y)\cdot R(y)\) determines \(a\) from its linear coefficients and \(\Omega_{ij}\) from its mixed quadratic coefficients, since \(A_i-A_j\ne0\). Extend the resulting left inverse to a linear map \(L\) from all scalar quadratics in global coordinates to rigid motions. At \(x\) use \(J_x^2\) for the quadratic Taylor polynomial written in those coordinates. Set \(Bb(x)=L(J_x^2 b)(x)\).

Subtract the rigid motion \(R_x\) with value \(v(x)\) and skew derivative equal to that of \(v\) at \(x\). The full two-jet of \(v-R_x\) is a known polynomial \(W_{x,h}\) with zero constant, first derivative \(h\), and second derivatives \(\partial_i h_{jk}+\partial_j h_{ik}-\partial_k h_{ij}\) in component \(k\). Set
\[
 D_\rho h(x)=-L\big(J_x^2[\operatorname{tr}h+n\cdot W_{x,h}]\big)(x).
\]
The remainder inside \(L\) when this expression is added to \(B L_\rho v\) is precisely \(n\cdot R_x\). This proves (1) and exhibits polynomial coefficients. It is the scalar *weighted divergence*, measurable through \(\operatorname{tr} h\) and the zero-order density term, that allows all three velocity components at a point. The [two pointwise horizontal components](horizontal-ward.md) used a zero-order constraint on the velocity.

Write \(G_F=\sum_i f_i\nabla m_i\) for the smooth pinned force of a magnetic word. The full error of the limiting tensor on an unrestricted compact velocity is \(\langle B^*G_F,L_\rho v\rangle\). As a vector distribution in the velocity variable the error is exactly
\[
               -\rho\nabla\big((B^*G_F)/\rho\big).                       \tag{2}
\]
A compact velocity rigid near one of two separated bumps and zero near the other can have a nonzero error: its strain vanishes on both bumps, and the actual relative derivative has strict sign for suitable positive bumps on a nonzero regular tangent. Equation (2) isolates the missing scalar response.

The same local test for a real analytic positive density on an open region is absence of a nonzero rigid motion preserving it on an open ball. If this holds, the finite-dimensional maps \(R\mapsto J_x^k(n\cdot R)\) are injective for some finite \(k\) at each \(x\) by analyticity, and remain injective in a neighborhood. Local inverses, Killing's jet identity and an output partition of unity give (1) with finite order on compacts. Conversely, if such a rigid \(R\) exists, \(\rho R\) is divergence-free on that ball. On an interior ball take a smooth vector potential, cut it off inside the original ball and divide its curl by \(\rho\). This yields an allowed compact velocity equal to \(R\) near a point where it is nonzero and zero near a distant bump. Its unit force contradicts a local differential strain primitive acting only on the site force, by the preceding two-bump test. The obstruction concerns that construction on a nonzero-regular tangent.

## A conditioning identity for arbitrary magnetic preparations

Put \(m_p=\tanh(\beta_c\sum_{q\sim p}\sigma_q)\), \(e_p=(\sigma_p-m_p)/(1-m_p^2)\), \(Y_{p,\nu}=\sigma_{p+e_\nu}-\sigma_{p-e_\nu}\). For compact \(w\) use the native insertion
\[
 G_a(w)=\sum_{p,\nu} w_\nu(ap)Y_{p,\nu}e_p/(2a).
\]
This is the positive-force convention of [the pinned estimate](time-analytic-force.md). Define \(T_a(h)=G_a(D_{\rho,a}h)\), using centered mesh differences in (1). Transposition gives an ordinary symmetric lattice spin tensor per site with fixed stencil. Its mixed limit on all smooth masks is \(G_F(D_\rho h)\).

More strongly let \(F_a=\prod_{i=1}^n X_a(f_i)\). In pairing against any observable independent of the spins in the support of \(w\) and its stencil, conditioning at each marked site replaces \(G_a(w)F_a\) by the ordinary spin polynomial
\[
 {\cal G}_{a,w} F_a=\sum_{p,\nu}w_\nu(ap)Y_{p,\nu}d_pF_a/(2a),
 \qquad d_pF=(F(\sigma)-F(\sigma^p))/(2\sigma_p).
\]
Here \(\sigma^p\) flips the spin at \(p\). Expanding the product gives one term for each nonempty set \(I\) of slots, times \(\prod_{j\notin I}X_a(f_j)\). For \(I=\{i\}\) the coefficient is exactly \(X_a(-\sum_\nu\nabla_{a,\nu}(w_\nu f_i))\), by centered summation by parts. For \(|I|\ge2\) it is
\[
 H_{w,I}=(-2)^{|I|-1} b(a)^{|I|}\sum_{p,\nu}
   w_\nu(ap) Y_{p,\nu}\sigma_p^{|I|-1}\prod_{i\in I}f_i(ap)/(2a).
\]
Its uniform absolute bound is \(C a^{-4}b(a)^2\lesssim R/\chi_R=o(1)\), with \(R=1/a\), by the original window and critical susceptibility estimates. Thus the conditioned expression converges in every native \(L^s\) to the mesh reading of the derivation \(\delta_w F\) with one factor at a time replaced by \(X(-\operatorname{div}(wf_i))\). Here and below a comparison of varying magnetic variables means their native difference tends to zero; the target law is the magnetic moment limit. For a same-side mirror preparation this conditioning is an exact equality of native reflected vectors since every test on the opposite side misses the mark. Ordinary \(L^2\) controls the reflected error by Schwarz. The same statement holds with \(w=D_{\rho,a}h\), which converges to \(D_\rho h\) in every fixed compact smooth norm.

For pairwise disjoint compact mask supports at positive distance condition all the marks simultaneously. Their site scores factor and no spin coefficient of one mark contains another. Expand the distinct site derivatives at the actual spins. The result is indexed by **disjoint nonempty** sets of hit slots, one per mark, with the coefficients \(H_{w,I}\) above and the singleton magnetic fields. Site sums factor because their ranges are disjoint. A term with a multiple hit vanishes in each fixed native \(L^s\); bounded moments control the other factors. The remaining terms assign distinct magnetic slots to the marks, giving precisely the product of commuting variations of the original word, including zero if there are too few slots. This proves the genuine disjoint-insertion and reflected-norm claims, including masks and magnetic supports extending across the same time slices.

## Transporting the remaining scalar response across a source-free gap

One can keep a genuine nonzero relative translation through an empty region on the same tensor as the new velocity algebra. Use as starting tensor \(A_a\) the [single radial flow](radial-flow-stress.md) with its specified balls, anchors, angular sectors and plane-integrability and separation hypotheses. For a single star use its corresponding all-tangent version. Form the different point-local tensor
\[
 \widetilde T_a(h)=G_a(D_{\rho,a}h)
            + A_a\big(h-e_a(D_{\rho,a}h)\big).                         \tag{3}
\]
Here \(e_a\) uses centered first differences; take the local lattice transpose in the mask. On \(h=e(v)\) the continuum mask fed to \(A\) is **exactly** \(e(Bb)\), \(b=L_\rho v\), by (1). Consequently one may choose afresh in each of the prescribed sectors either the original radial regularity of the magnetic sources, or the radial disk condition of that paper on the one scalar \(b\) and its Cartesian derivatives through order four. In the latter case all the source profiles in the sector are arbitrary smooth, and the entire weighted-divergence-free part of the velocity is arbitrary smooth. Indeed \(B\) has polynomial coefficients and order two, so the mask \(e(Bb)\) and its first Cartesian derivatives obey exactly the required radial bounds. In a source-controlled sector the mask is free. The exterior is unrestricted as in the original theorem. In this way (3) gives the full one-insertion Ward reading for all such words and velocities on the same candidate.

For the discretization, extend centered differences by translations on continuous tests. On fixed compacts the error of the mask sent to \(A_a\) from \(e(Bb)\) is \(O(a^2)\) in any necessary fixed smooth norm, bounded by finitely many additional velocity derivatives. At each fixed radial-flow stage the local interpolation and quadrature gains are finite. They multiply uniform absolute mixed site-force bounds; the exterior readings are fixed magnetic polynomials with uniform moment bounds. These facts give a fixed-stage bound for arbitrary smooth mask errors prior to imposing their radial condition. Absorb the gains in the slow stage thresholds. Applying the proved radial-flow limit on the exact target mask and the unconditional force limit to the first term of (3) now gives \(G_F(D_\rho e(v))+G_F(Bb)=G_F(v)\).

In particular take two disjoint balls of positive ordinary sources, and a velocity which on each ball is an independently chosen rigid motion plus an arbitrary field preserving \(\rho\,dx\). There \(b=n\cdot R\) is quadratic and \(Bb=R\); the contact includes the independently measurable translation of just one of the balls through an empty strain collar. It also includes the case of a scalar \(b\) radially analytic along each anchored chord with freely chosen smooth angular dependence, subject to the four derivative bounds above. These one-insertion, transmitted-load conclusions for (3) and the ordered contact theorem for the fixed-range tensor use their respective native representatives.
