# Translation of a cluster of magnetic points, including simultaneous surface collisions

Work on the contact-free selected magnetic tangent of the [foundation](../input/foundation.md), with nonzero radial Yukawa covariance \(K\), \(K(r)\le C r^{-3/2}\) at short distances. Let \(s_n\) be the actual regular moments. Consider distinct positions in a fixed compact box, and a smooth velocity \(v\). The full force
\[
 D_v s_n(\mathbf p)=\sum_i v(p_i)\cdot\nabla_i s_n(\mathbf p)
\]
admits an integrable majorant on products of two-dimensional source surfaces, including surfaces that meet or coincide. This estimate uses cancellation in the translation of nearby fields and is independent of a power law or a scaling dimension. It also holds for products of compact positive measures with upper ball growth \(Cr^d\) for any common \(d>3/2\). It applies to arbitrarily many repeated source measures.

## A separated cut with internal collisions

The following details keep the singularity of the estimate tied to actual magnetic pairs. At a finite configuration choose three well-conditioned coordinate directions \(w\) with
\[
        |w\cdot(p_i-p_j)|\ge c_n|p_i-p_j|\quad(i\ne j).
\]
For each of the three, exclude narrow equatorial belts for the finitely many differences and choose a direction near each member of a fixed orthonormal frame, with constants depending only on \(n\). In a chosen direction order all heights. A cut midway between adjacent heights splits the points into \(L,R\), with nearest cut endpoints \(l\in L, r\in R\) and gap \(d_c\). The translation derivative of the whole suffix along \(w\) is a derivative of an empty transfer interval. Reserve a fixed fraction of its gap for the positive Hamiltonian semigroup. Spectral calculus bounds the derivative by \(C/d_c\) times the reflected norms on the two sides, using parallel reflection planes displaced from the midpoint by at most \(d_c/4\). This is the ordinary OS cut argument used for the magnetic [analytic hierarchy](../input/foundation.md).

If \(i,j\) are on the left, a pairing between \(p_i\) and the reflection of \(p_j\) in its norm has length at least \(c_n\max(|p_i-p_r|,|p_j-p_r|)\). This follows by adding their normal distances to the cut and using the projection condition, including the reserved gap. The right norm uses endpoint \(l\). For each internal pair retain its actual covariance, with no cost for the buffer. Pairing domination in the reflected norm and the monotonicity of \(K\) therefore bound the left norm by a constant times the sum over left partial matchings \(M\) of
\[
       \prod_{ij\in M} k(p_i-p_j)
       \prod_{i\ \mathrm{unmatched}} k(p_i-p_r)^{1/2},
       \qquad k(z)=1+K(c_n|z|).
\]
Indeed each cross-reflected covariance is bounded by the geometric mean of the two corresponding anchor covariances. The remaining products in the two reflected copies give at most the square of the displayed sum. The right bound uses \(p_l\) in place of \(p_r\). This proof applies to point vectors by separated-point mollification before the reflected norm is evaluated.

After multiplying the two bounds, every ordinary pair is a single edge and the unmatched legs form stars attached to the two cut endpoints. The only doubled edge possible is \(lr\) when both endpoints are unmatched. Its two half-powers give one power. Every other undirected graph so obtained is a forest: a non-anchor singleton is a leaf, an internally matched non-anchor occurs in just that pair, and the only possible connection between the two anchors is their own edge. On a compact domain the result is dominated by a finite sum \(H_n(\mathbf p)\) over forests on the labels, of products of \(k(p_i-p_j)\), with at most one power on any edge. One can take the sum over all forests and decrease \(c_n\) once, independently of which direction and cut were selected.

For a proper group \(C\) with minimum distance \(d_C\) to its complement, write its indicator as a sum of signed suffixes and a constant in each of the three orders. The only cut derivatives used are between different groups, so each has \(d_c\ge c_n d_C\). The constant is a global translation. Resolving the three directional derivatives proves
\[
         \left|\sum_{i\in C}\nabla_i s_n\right|
                     \le C_n H_n(\mathbf p)/d_C.                    \tag{1}
\]
Fixed compact and order constants are understood. Treat odd order and the vacuum by parity.

## Cancellation along a tree of clusters

Starting with singletons merge nearest clusters by the smallest distance between their points, breaking ties arbitrarily. When a cluster \(C\) first merges, its distance to its complement equals the merger length \(d_C\). Its new parent has diameter at most \((n-1)d_C\), since the earlier links in the connecting tree have length at most this one. Give every cluster one of its points as a representative. Subtract the common root velocity and telescope each leaf velocity along its parent path. The coefficient of the collective derivative of \(C\) is the difference between the velocities at its own and its parent's representatives. It costs at most \((n-1)d_C\operatorname{Lip}(v)\). Combining with (1) gives
\[
              |D_v s_n|\le C_n\operatorname{Lip}(v) H_n.             \tag{2}
\]
In particular cutoff deformations may be tested directly on multiply occupied surfaces even where an isolated force derivative would require a prescription. The proof uses actual magnetic reflected moment bounds. Independent absolute values for individual forces would lose the merger length.

Let each source measure have uniformly bounded mass on the box and \(\lambda_i(B(x,r))\le C r^d\) for \(r\le1\), \(d>3/2\). Choose \(p>1\) with \(3p/2<d\). Every row integral of \(k^p\) is uniformly bounded by shell summation. Successively integrate leaves of each forest to get a common \(L^p(\otimes\lambda_i)\) bound for \(H_n\). A tube \(|p_i-p_j|<\delta\) has product mass \(O(\delta^d)\). Hölder thus controls every such tube uniformly, whether or not the pair is an edge in the particular estimate. The same holds for smooth mollifications of the measures, since their ball bounds are uniform (at scales below the mollifier use the bounded rescaled density or average translated measures). Consequently the ordinary *volume* Ward force on smooth approximations converges to the integral of \(D_vs_n\) on these measures, by separated continuity and uniform integrability. With velocities and joint test weights evaluated at the actual positions there is no surface normal derivative convention to choose. In this statement the same velocity acts at every point. At a separated configuration each individual local contact has coefficient one.

For a symmetric tensor test \(h\) and fixed base point \(z\), use the straight path formula from [column transport](column-transport.md),
\[
 V^h_\nu(p)=\int_{z\to p}\big[h_{k\nu}(w)+(p-w)_i
                    (\partial_i h_{k\nu}-\partial_\nu h_{ki})(w)\big]dw_k .
\]
On any compact of positions this map has Lipschitz norm at most \(C\|h\|_{C^2}\). For \(h=e(v)\) it equals \(v(p)\) up to a common rigid motion; Euclidean invariance gives the same collective magnetic force. Equation (2) therefore defines a symmetric continuum tensor response \(D_{V^h}s_n\) of finite order, jointly measurable and integrable even through the surface collisions. Its open part depends on the chosen paths. For two sources the symmetric central segment with coefficient \(K'(|p-q|)/|p-q|\) is another choice, of total variation \(|p-q||K'(|p-q|)|\le C K(|p-q|/2)\). For both choices the force is the limit just proved. [The surface construction](overlapping-surface-ward.md) realizes these responses by original local spins on the specified families of surfaces.
