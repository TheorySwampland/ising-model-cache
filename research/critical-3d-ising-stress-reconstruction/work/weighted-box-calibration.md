# A single weighted box calibration with three derivatives of the center test

Use the original critical Ising state and the positive Ward-force convention of the [sharp-cube criterion](finite-cube-ward.md). One fixed closed-region magnetic experiment suffices for the full strain identity of a cubic-covariant candidate. At a corner \(y\), draw three independent extents on \([0,L]\) from the law
\[
       \kappa e^{-\kappa u}du\ \ (0<u<L),\qquad
       \Pr(U=L)=e^{-\kappa L},\qquad L,\kappa>0 .
\]
Take the original signed copy score for translating the resulting box by one step in the first axis and average over its extents. At any fixed mesh and corner the average is a finite linear combination of genuine spin functions on the same configuration: there are only finitely many distinct rounded boxes. The result is a centered ordinary spin observable. The corresponding velocity weight is
\[
                 B(x)=e^{-\kappa(x_1+x_2+x_3)}1_{[0,L]^3}(x).
\]
Indeed the probability that the box reaches a point in its octant is the product of the three survival functions. Endpoint conventions for the continuous corner test have no effect. The [regional estimate](rough-collar-shape.md) controls all the boxes uniformly even when some extents approach zero.

For a compact smooth corner weight \(w\), compare this averaged original response, integrated against \(w(y)dy\), with the proposed single-tensor reading \(T_a(e(e_1(B*w)))\) on the same unchanged magnetic word. The former tends to \(G_F(e_1(B*w))\) by integration of the exact native shape estimate. Suppose their difference tends to zero for all such \(w\) and every ordinary magnetic word, on the magnetic subsequence under consideration. If the tensor is covariant under the signed coordinate permutations on the lattice, this **one** comparison implies the single-insertion strain identity for all compact smooth velocities and arbitrary compact smooth magnetic profiles, through all their contacts. Spatial translation covariance of the tensor is unnecessary if the corner variable is tested over the entire space. Without the finite group covariance the same statement uses the reflected shapes and the three force directions separately.

## Finite differential inversion

Take \(b_+(t)=e^{-\kappa t}1_{[0,L]}(t)\), \(b_-(t)=e^{\kappa t}1_{[0,L]}(t)\), and set \(q_+=e^{-\kappa L},q_-=e^{\kappa L}\). With \(D=d/dt\),
\[
 (D+\kappa)b_+=\delta_0-q_+\delta_L,\qquad
 (D-\kappa)b_-=\delta_0-q_-\delta_L.
\]
Let \(P_+=q_-(D+\kappa)/(q_--q_+)\) and \(P_-=-q_+(D-\kappa)/(q_--q_+)\). Then \(P_+b_++P_-b_-=\delta_0\). Tensorize in the three coordinate axes. For \(\sigma\in\{+,-\}^3\) write \(B_\sigma=\bigotimes_i b_{\sigma_i}\) and \(P_\sigma=\prod_i P_{\sigma_i}(\partial_i)\), with the notation meaning the corresponding constant-coefficient operator on axis \(i\). Every scalar compact velocity component satisfies
\[
                  v_j=\sum_{\sigma} B_\sigma*(P_\sigma v_j).
\]
The eight corner weights have support contained in \(\operatorname{supp}v_j\), with \(C^k\) seminorms bounded by \(C_{\kappa,L}\|v_j\|_{C^{k+3}}\). Reflecting an interval changes \(b_+\) into \(q_+ b_-\) after a shift of its endpoint by \(L\). Consequently every \(B_\sigma\) is a positive constant multiple of a translated, reflected copy of \(B\). The shift is absorbed in the compact corner weight. A signed coordinate permutation brings any chosen displacement component to the first one, up to its sign. Simultaneously transforming the magnetic tests and the tensor makes the reduction exact. If a shape transformation moves its corner by a nonlattice physical shift, it is still implemented in the continuous integration variable before sampling, and the physical reflection about the lattice origin itself is exact. Thus summing the calibrated readings gives the whole strain identity, already with an exact mask identity at finite mesh. Smooth joint velocity and magnetic tests inherit the same three-derivative estimate in the velocity variable.

This identity also gives a finite compactness test for open tensor readings, if such convergence is sought. For every one of the six components, convergence of \(T_a((B_\sigma*w)E_{ij})\) as corner distributions for the indicated shapes suffices for convergence on arbitrary compact smooth symmetric masks. Here \(E_{ij}\) is a constant symmetric matrix basis element. Apply the same inversion to each mask component. Cubic symmetry reduces the tests to the shape \(B\) with a single diagonal and a single off-diagonal type, with their induced signs on reflection. These are open tensor measurements and need not be fixed by the closed translation calibration.

## A quantitative test on a separated magnetic pair

On a tangent with nonzero regular covariance choose two positive compact smooth magnetic bumps in disjoint balls and a compact smooth velocity \(v\) equal to a constant translation near one and zero near the other. Choose the translation in their separation direction, and take the balls small enough. The true two-source variation \(g=G_F(v)\) has strict sign because the radial Yukawa mixture has strictly negative radial derivative away from zero. The white contact gives no contribution. For any tensor assembled solely from shrinking-neighborhood linear mask evaluations transposed onto the original one-site conditional magnetic forces, the insertion tested on \(e(v)\) reads exactly zero on the pair at all sufficiently fine meshes. Its mask vanishes in a neighborhood of both sources, and any contributing force site there would require a nonzero sampled strain in its shrinking neighborhood.

Form the 24 weighted-box differences, one per \((j,\sigma)\), using the explicit smooth weights \(P_\sigma v_j\) above and the physically scaled reflected box observables. Their sum converges to \(-g\) for every such force-only tensor. Its native tensor terms sum to zero at finite mesh, and the genuine regional terms tend to \(g\). In particular the liminf of the maximum absolute comparison error is at least \(|g|/24\). This is a fixed family of ordinary measurements with the original Gibbs weights and both original sources present. It quantifies the exterior contribution the full stress candidate must transmit. The criterion does not establish that a local tensor passes the comparison.
