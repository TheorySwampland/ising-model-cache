# Quantitative local bond transmission at every magnetic order

Use the [original window normalization](../input/foundation.md), \(X_a(f)=b(a)\sum_p f(ap)\sigma_p\), and put \(c_a=b(a)/a^3\), so the point field is \(\phi_a(ap)=c_a\sigma_p\). Fix any nearest-neighbor coordinate direction \(e\). On **every** Euclidean magnetic tangent with nonzero regular covariance \(K\), for every even \(n\ge2\) and all nonzero smooth compact profiles \(f_1,\ldots,f_n\ge0\), the actual two-site observable
\[
 E_a(ap)=c_a^2(\sigma_p\sigma_{p+e}-\langle\sigma_p\sigma_{p+e}\rangle),
 \qquad F_a=\prod_{i=1}^n X_a(f_i)
\]
satisfies, eventually on each compact set of centers,
\[
                         \langle E_a(ap) F_a\rangle\ge c_{F,\mathrm{compact}}\,a.       \tag{1}
\]
Equivalently the **bare** centered edge has lower bound \(c_{F,\mathrm{compact}}\,a(a^3/b(a))^2\) against the normalized word. This extends the [two-source estimate](calibrated-energy-channel.md) to all even orders, without requiring disjoint probe supports or an accessible exterior path from the bond. An empty patch completely surrounded by the supports, coincident profiles, and slots in different occupied laboratories all qualify. The edge and its direction are independent of the probes, and a covariance contact is allowed in addition to the nonzero \(K\).

## A switching determinant for two odd groups

On any finite ferromagnetic zero-field Ising graph, partition an arbitrary even list of spin labels into two odd lists \(B,C\), and write \(\sigma_B=\prod_{i\in B}\sigma_i\), reducing repeated labels by parity. At two sites \(u,v\),
\[
 \operatorname{Cov}(\sigma_u\sigma_v,\sigma_B\sigma_C)
 \ \ge\
 \left| \langle\sigma_u\sigma_B\rangle\langle\sigma_v\sigma_C\rangle
       -\langle\sigma_v\sigma_B\rangle\langle\sigma_u\sigma_C\rangle\right|.       \tag{2}
\]
In the random-current switching identity fix the common total source set \(S=B\triangle C\triangle\{u,v\}\), with lists interpreted modulo two. Relative to the positive total law of currents with ordered sources \((S,\varnothing)\), each product of expectations on the right equals \(\langle\sigma_S\rangle\) times the probability of the compatibility event for the second factor's sources. This event asks that each connected component of the sum of currents contain an even number of those sources. The two events differ by exchanging \(u\) and \(v\), so their indicators agree whenever \(u,v\) are connected. The left side equals \(\langle\sigma_S\rangle\) times the probability of disconnection, by switching the pair \(\{u,v\}\). This gives (2), with the usual convention when the total mass vanishes. Exhaustion gives the same inequality for the original free state. The singleton choices on the right are not required by the switching step.

Integrate (2) against arbitrary nonnegative external profiles in their given slots. Nonnegativity and the triangle inequality place the absolute value outside the spin sums. Each product on the right factors into the pinned smooth moments for the two groups. For the normalized edge these are \(H_{a,B}(x)=\langle\phi_a(x)\prod_{i\in B}X_a(f_i)\rangle\) and \(H_{a,C}\), sampled at \(x,x+ae\). The resulting lower bound after division by \(a\) tends to
\[
              |H_B(x)\partial_e H_C(x)-H_C(x)\partial_e H_B(x)|.          \tag{3}
\]
The [smooth pinned convergence](time-analytic-force.md#local-force-before-taking-a-primitive) is uniform with first differences on compact sets for fixed smeared slots on the same magnetic tangent. The undivided determinants have precisely the factors \(c_a^2\) already included in \(E_a\).

Choose a center \(x_0\) and set \(B=\{1\}\). For the odd group \(C\) choose positive smooth subbumps in the interiors \(\{f_i>0\}\), mutually separated and away from \(x_0\); the original profiles may coincide. Then \(H_C(x_0)>0\). Indeed repeated use of the second Griffiths inequality bounds its separated point-density integral below by a product of positive regular two-point functions in any matching of the pin and the odd group. For the singleton profile choose its small positive subbump away from these and \(x_0\). The logarithmic derivative \(\partial_e K(x_0-y)/K(x_0-y)\) as a function of \(y\ne x_0\) is real analytic and nonconstant, by the positive nonzero radial Yukawa representation and evaluation on opposite axial rays. It cannot equal the fixed \(\partial_e H_C(x_0)/H_C(x_0)\) on any open subset. Thus one can choose the first subbump so that (3) is strictly positive at \(x_0\). It remains bounded below on a neighborhood there. The covariance with the centered edge is nonnegative at every original tuple of spin labels by the second Griffiths inequality. Replacing any subbump by its original larger profile only increases the left side of (1). A finite neighborhood cover proves (1), without requiring a single set of subbumps to work everywhere. The constant can also be made uniform on a compact \(C^0\) family of nonzero nonnegative profiles of fixed order and support, because subbumps can be chosen with a strict margin on their supports before taking a finite parameter cover.

There is a macroscopic version without any moving subbumps in the local reading. In **any** nonempty open patch take any nonnegative nonzero \(h\in C_c^\infty\) supported there. The single centered observable \(X(h)^2-\langle X(h)^2\rangle\) has strictly positive covariance with every above word. To see this, condition only on distinct fixed external positions \(p_1,\ldots,p_n\) in positive open subsets and first work with the regular separated densities. For \(u,v\) away from these positions and each other,
\[
 C(u,v)=s_{n+2}(u,v,\mathbf p)-K(u-v)s_n(\mathbf p)\ge0 .
\]
This follows by smearing disjoint tiny balls before applying GKS. The separated hierarchy is real analytic on this connected ordered configuration space. It is not identically zero: with \(u\to p_1\), \(v\to p_2\) the first term is at least \(K(u-p_1)K(v-p_2)\) times the product of positive pair covariances for the remaining even list, by GKS. Every nonzero positive Yukawa mixture diverges at the origin, while \(K(u-v)s_n(\mathbf p)\) stays bounded. Therefore some distinct \(u,v\) in the open positivity set of \(h\) give a positive difference; the same holds on small open neighborhoods of all marks. Choose disjoint nonnegative subbumps there and use GKS monotonicity on the original connected reading to restore the full \(h,h,f_1,\ldots,f_n\). This proof allows a white covariance part since the small witnessing supports are disjoint. The macroscopic connected reading is an ordinary moment of the original limiting field.

## A calibrated strain measurement through empty space

For any **one fixed** positive even word above the same native edge can realize the exact unit translation Ward response on every compact smooth tensor mask, including inside empty cavities. Take its true smooth mixed force \(g=\sum_i f_i\nabla m_i\). For instance set \(G(x)=1/(4\pi|x|)\) and choose the smooth symmetric representative
\[
 B_{ij}=\partial_iG*g_j+\partial_jG*g_i-\delta_{ij}\sum_k\partial_kG*g_k,
 \qquad \operatorname{div} B=-g .
\]
Smoothness follows by transferring derivatives to the compact smooth \(g\) in convolution with the locally integrable kernel. Multiply \(E_a(x)\) componentwise by \(B_{ij}(x)/\langle E_a(x)F_a\rangle\), defining zero if the denominator is zero. On every fixed compact (1) eventually ensures a nonzero denominator at all sampled sites. The resulting original spin tensor is symmetric and centered, has footprint one bond, and its mixed ordinary Riemann sum against the prescribed word equals the Riemann sum of \(B\) there. The magnetic slots are unchanged. On variations \(\tilde f_i\) dominated pointwise by \(C_i f_i\) the same tensor has uniformly bounded total mixed variation on compact sets: the signed covariance kernel is nonnegative before the magnetic weights are applied, so its absolute mixed reading is bounded by \(|B_{ij}|\prod_i C_i\). Positivity likewise controls compact joint tests dominated by the product of the references. The calibration depends on the reference word. It does not establish the Ward value for all its variations or simultaneous Ward calibration at different orders.

For a genuine higher-order flux across empty space, place any two odd groups of positive ordinary volume smears in bounded regions and translate the second group by \(t\xi\). For large \(t\) the two regions are separated. The even magnetic moment is positive at every such finite \(t\) by a matching lower bound with one crossing pair. It tends to zero at infinity: pairing domination requires at least one crossing kernel decaying with separation, while all internal pair integrals are uniformly bounded (white pairs can occur only internally). The moment is smooth in \(t\), hence its translation derivative is nonzero at some separated placement. For those original profiles choose a compact velocity equal to \(\xi\) on the moving group and zero on the first, with strain supported a positive distance from all the sources. The calibrated original bond stress has exactly that nonzero reading, at any prescribed even total order, while the one-site conditional force has zero mixed density throughout the strain support. The uncalibrated bound (1) concerns the same native bond on all positive words, regardless of which word is used for this last experiment.
