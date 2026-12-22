# Two coalescing spin quadrupoles in the original state

The [single-insertion estimate](coalescing-curl.md) bounds the spherical spin-two moment divided by its relative radius on fixed smooth products of magnetic fields. Here two of the normalized quadrupoles may approach separate centers together. The bounds hold for the interacting lattice state, at unequal radii, without a continuum rotation hypothesis. They also give an Osterwalder–Schrader (OS) norm estimate when a whole time interval separates the insertion from a reflection plane.

Let a=1/R, d_R²=χ_R/R³, and q(L)=G(Le₁) on integers, with harmless integer roundings below. Write ρ for the physical separation of two lattice centers. For any real symmetric traceless three-by-three matrix A define
$$
 U_A^{b}(y)=\frac1{b d_R^2}\int_{S^2}
 (n^T A n)\,\sigma_{y-v_b(n)}\sigma_{y+v_b(n)}\,\frac{d\Omega}{4\pi},
 \qquad
 (v_b)_i=\operatorname{sgn}(n_i)\left\lfloor b|n_i|/(2a)+1/2\right\rfloor.
$$
A center y is in lattice coordinates. The expectation is exactly zero by cubic symmetry. The rounding and the insertion transform covariantly under every signed coordinate permutation, and spatial inversion about the center fixes the insertion. Use any fixed norm on the five-dimensional matrix space. There are absolute constants ε,c>0 for which, for a≤b,d≤ερ,
$$
 \left|\langle U_A^b(y)U_B^d(z)\rangle\right|
 \le C\|A\|\|B\|\,\frac1{\rho^2}
          \left(\frac{q(\lfloor c\rho R\rfloor)}{d_R^2}\right)^2,
 \qquad \rho=a|y-z|.                                           \tag{1}
$$
One can decrease ε or c in any of the estimates. In particular (1) is bounded on every fixed annulus, uniformly in both collapsing radii. On the [actual plane-trace sequence](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/actual-plane-trace.md) its ultraviolet upper bound is Cρ⁻⁵. The power before using the trace envelope is the square of the original annular magnetic covariance bound times ρ⁻².

## A fold inside an independent time reflection

For a coordinate or face-diagonal site reflection θ through y define its folded variables s_p=(σ_p+σ_{θp})/2 and t_p=(σ_p−σ_{θp})/2. Move a label to the closed plus half-space when necessary, retaining the sign of its t component. Let ψ be a *time* site reflection with coordinate or face-diagonal normal perpendicular to the normal of θ. Such a ψ preserves the θ-half-spaces and commutes with θ, including when its mirror is shifted away from y. Assume that y is at physical distance comparable to h from the ψ-plane and b≤εh. All labels of the insertion then lie in a single ψ-half-space. The squared OS norm of its elementary s_p t_q term is
$$
 0\le \langle s_p s_{\psi p}t_q t_{\psi q}\rangle
 \le \langle s_p s_{\psi p}\rangle\langle t_q t_{\psi q}\rangle .
                                                               \tag{2}
$$
Indeed given the θ-color set the two sign systems are independent. The conditional two-point function of the s signs, extended by zero at absent sites, increases with the s-occupied set. The corresponding t function decreases, and the set law is associated by the [folded partition-function argument](vacuum-response.md). The signs from changing the half-space of q cancel between a term and its ψ-reflection. A label of t on the θ-plane gives zero. These observations prove (2) even when the two local labels p,q are only one lattice spacing apart. One can fold first in a θ-symmetric finite free box and then pass to the original state. Reflection positivity for ψ applies to that state.

The first factor on the right is at most C q(chR). For the second, expand both odd differences. Their endpoints are at separation at least chR across ψ, and each difference has length at most C(bR+1) normal to θ. The mixed two-point difference estimate gives
$$
 0\le\langle t_q t_{\psi q}\rangle
       \le Cq(chR)(b+a)^2/h^2.
$$
For clarity this estimate in two transverse variables does not require that the displacement across ψ have a large projection on the θ-normal. At every point in the small difference rectangle a coordinate of the separation is maximal. That coordinate and its sums with the two other axes, with signs preserving the projection, give three good directions. The original positive coordinate and two-layer diagonal transfers give order-k *pure* differences at separation hR bounded by C_k q(chR)(hR)⁻ᵏ, by reserving a fixed fraction of the projected separation for the two one-spin reflection norms. On a slightly smaller cone a cutoff and discrete Sobolev interpolation in this unimodular basis give all mixed second differences with the same scale, as in the [separated derivative argument](shear-correlation.md). Telescope along lattice paths for the two short differences. This proves the stated rectangle estimate. Equivalently one can bound the transverse first-difference state norm at a gap h by its twice-differenced two-point function there. Thus (2) bounds the norm of s_p t_q by C q(chR)(b+a)/h.

Suppose θ sends A to −A under its action on symmetric matrices. Reflecting n in the spherical integral writes the insertion using half the difference between σ_pσ_q and σ_{θp}σ_{θq}. This half-difference is s_p t_q+t_p s_q for the *midpoint* pair p=y−v, q=y+v. The triangle inequality in the OS seminorm, (2), and b≥a now give
$$
 \|U_A^b(y)\|_{\psi}\le C\|A\|\,q(chR)/(h d_R^2).            \tag{3}
$$
It also holds on the span of components odd under possibly different θ with normals perpendicular to the same time normal. Only a fixed finite number of matrix basis elements will be used. A similar estimate holds about any other center on the opposite side of ψ under the same distance conditions. Cauchy–Schwarz then gives the product bound for components in this span at the two centers.

## All five components and two independent radii

First take equal radii b=d. At fixed displacement y−z the bilinear function
$$
 K(A,B)=\langle U_A^b(y)U_B^b(z)\rangle
$$
is symmetric in A,B. The lattice inversion w↦y+z−w exchanges the centers and preserves the even centered pattern. This step does not assume rotational symmetry of K.

Label the axes 0,1,2 with |(y−z)₀| largest. Use Dᵢⱼ=eᵢeᵢᵀ−eⱼeⱼᵀ and Xᵢⱼ=eᵢeⱼᵀ+eⱼeᵢᵀ. The following normals have a separation projection ≥cρ. In each of the last two rows choose the sign making the two projected coordinates add in absolute value.
 
| Time normal | Components admitting (3) |
|---|---|
| e₀ | D₁₂, X₀₁, X₀₂, X₁₂ |
| e₀±e₁ | D₀₁, X₀₂, X₁₂ |
| e₀±e₂ | D₀₂, X₀₁, X₁₂ |

For example D₀₁ is odd under the signed interchange of axes 0,1 which fixes e₀±e₁. Both X₀₂ and X₁₂ in that row are odd under the sign change of axis 2. In the first row use the interchange of 1,2 for D₁₂ and a transverse sign change for each off-diagonal. Choose ψ near the middle of each projected gap, at an admissible site level. All reflected norms in the corresponding row have a gap comparable to ρ.

The first row bounds every pair of off-diagonals. For X₀₁ the first and third rows give its pairings with two independent diagonals; for X₀₂ use the first and second rows; for X₁₂ all three are available. The squares K(Dᵢⱼ,Dᵢⱼ) of the three diagonal differences are bounded from the corresponding rows. Since D₀₂=D₀₁+D₁₂ and K is symmetric, polarization controls the mixed diagonal entry as well. This proves (1) at equal radii, including components even under the available transverse folds of a particular time cut.

Now fix any coordinate or face-diagonal time reflection ψ with a center at distance h. For every A its squared OS norm is an equal-radius correlation of two matrix components at separation 2h, because ψ just transforms A as a symmetric tensor. The equal-radius conclusion therefore gives (3) for **all** A and **all** these time normals. Use this result again at a time cut separating y,z, once with radius b and once with radius d. OS Cauchy–Schwarz proves (1) without an equality constraint on the radii. The same norm estimate tests a single quadrupole against any opposite-side OS state of bounded norm. Its bound is C‖A‖q(chR)/(h d_R²) times the norm of that state. This includes uniformly bounded OS preparations depending on the mesh or on the shrinking split.

## Smooth separated limits

On any cone about a nonzero center displacement choose the three good directions described above, shrinking the cone to keep all three projected gaps comparable to ρ. Reserve a positive fraction of each gap on both sides for (3). Translating the *whole* left insertion along a good direction changes only the remaining positive transfer between the states. For the full diagonal step one uses the positive two-layer repeat. The spectral inequality for (1−P)ᵏPᴺ then multiplies (1) by C_k(ρR)⁻ᵏ for each order-k pure lattice difference. All radii in the two groups remain fixed in this translation. The cutoff and discrete Sobolev argument in the good basis yields bounds for every mixed difference on a smaller cone, allowing a smaller absolute c. In particular, if Δ denotes physical differences (lattice differences divided by a), for each fixed multiindex α the bound on Δ^α of the correlation is
$$
 C_\alpha\|A\|\|B\|\rho^{-2-|\alpha|}
       [q(c_\alpha\rho R)/d_R^2]^2.
$$

Along any magnetic moment subsequence, for any chosen collapsing radii b_R,d_R≥a, the two-insertion kernels therefore have further subsequences converging smoothly in the relative center position off zero (equivalently, all orders of lattice differences converge there after interpolation). A single extraction includes every component, the mixed kernels for any prescribed countable family of radii sequences, and the earlier single-insertion mixed magnetic limits. Equal-radius sequences retain OS positivity on reflected tests supported strictly away from the reflection plane; joint tests of a finite sum of the chosen components follow by linearity. No two-center contact extension, product tightness at the diagonal, unique limit, or nonzero quadrupole follows from (1). The bounds control the normalization Q(b)/b. They do not by themselves show Q(b)=o(b) at one radius.

## Several normal–tangential components on one plane

There is a higher-order application of a *single common fold*. Fix a coordinate or face-diagonal site plane Π, let all centers lie on it, and require Aⱼ to be odd under reflection in Π. These are the normal–tangential components. Take any fixed finite magnetic product F with smooth compact test profiles. For m centers in a compact region, assume their projections on each of three independent allowed lattice directions are mutually separated by a fixed physical gap δ>0. One may use a unimodular triple. This condition holds on an open dense class of planar configurations: choose a triple for which none of the three directions is normal to Π, then avoid finitely many projected equalities. For centers in this class and a≤bⱼ≤cₘδ,
$$
 \left|\left\langle\prod_{j=1}^m U_{A_j}^{b_j}(y_j)\, F\right\rangle\right|
       \le C_{m,\delta,K,F}\prod_j\|A_j\|.                        \tag{4}
$$
The radii can coalesce independently. The smooth magnetic sources can cross the plane or meet the centers. A complement to (1) is that (4) concerns any number of these insertions, including in the presence of magnetic fields. Unlike (1) it uses a common plane, a component condition and a projection gap. If F is absent and m is odd, reflection makes the correlation zero exactly.

In each term of the common-fold expansion there is one s mark and one t mark within O(bⱼ+a) of every center. The smooth magnetic factors split into s and t tests. On the positive half-space, bound the absolute values of all their weights before taking conditional sign moments. The s tests can be majorized by compact smooth nonnegative even profiles. For the t tests a smooth odd majorant on the *positive side* is available: take C times the signed distance to Π times an even smooth cutoff equal to one on a ball containing the original and reflected supports. Lipschitz continuity of the original test bounds its odd difference by this majorant. Take the cutoff nonnegative and C uniformly large for the fixed support and Lipschitz norms. Its smooth odd extension, with zero on the plane, has bounded derivatives of all required orders. No derivatives of an absolute value are involved.

By conditional sign independence and association of the color set the nonnegative joint majorant is at most the product of the two unconditioned color moments. The s moment is O(d_Rᵐ): expand s into original spins, use the ordinary pairing bound, and note that any two fixed s marks come from distinct centers at separation ≥cδ, costing O(d_R²), while pairing a fixed spin to a smooth magnetic test costs O(d_R). Reflection of any mark through Π changes its distance to its own center by at most O(bⱼ+a). The t moment is an ordinary magnetic correlation with m fixed labels, smooth odd source profiles, and one signed difference between a mark and its mirror at each fixed label. Factors of 2 are harmless. The following separated difference bound makes it O(d_Rᵐ∏ⱼ(bⱼ+a)).

For this last bound normalize the m ordinary fixed spins by d_R⁻¹ each. On a small product neighborhood of the given marks, order their projections along one of the three specified directions w. Moving the entire prefix ending at the k-th projected mark by one w-step differentiates the transfer across the gap to the next mark. A prefix consisting of every mark can be moved by stationarity onto the smooth source profiles. In a proper prefix gap place more disjoint candidate cuts than the number of smooth source factors, and partition each profile into pieces with sufficiently small projected diameter that each can meet at most one of the candidate cut neighborhoods. In every product of pieces at least one cut is free. Move the source pieces on the prefix side with the marks for the transfer differences. Undo their translations by finite differences of the smooth weights. The two reflection norms are bounded uniformly in R: fixed marks on each side are mutually separated, their reflected images lie across a fixed buffer, and every remaining contraction involves smooth smears. Reserved gap and the positive coordinate or diagonal repeat transfer give every order-k pure prefix difference O(R⁻ᵏ), including the terms undoing smooth translations. The constants depend on the fixed projected gaps and orders. The prefix-translation vectors for a fixed w successively differ by the translation of a single mark along w. Taking all prefixes for the three directions gives a basis in the 3m position variables; for a unimodular triple this is again a unimodular basis. A product-neighborhood cutoff and the discrete Sobolev estimate therefore bound arbitrary mixed differences, each unit difference costing R⁻¹. Telescope the m signed differences in the t moment. This recovers a factor bⱼ+a for *each* center without requiring decorrelation of two different color deficits. Applying the normalization of the m insertions proves (4). Only bounds on the sup and first derivatives of the original magnetic profiles on fixed supports are needed to choose the smooth majorants; higher derivative costs concern these fixed-shape majorants.

On a fully Euclidean magnetic tangent, the corresponding iterated continuum bound for separated smooth Schwinger functions holds for every configuration of distinct centers on the continuum plane. Rotate all the centers and sources together in the plane before applying the generic estimate. A rotation can put every pair difference a fixed positive projection away from zero in each of the three chosen directions, since their projections onto the plane have nonzero length and there are only finitely many excluded angles. At fixed positive splits the common folded inequality is already obtained at this rotated geometry. Angular integrations may discard the zero-measure exceptional directions at which ordinary distinct pinned marks have a projected equality; for fixed small splits the distinct-center groups stay apart. The ordinary separated continuum spin correlations and the tensor masks transform together under the inverse rotation. This continuum step requires rotation covariance of the full magnetic law; the simultaneous lattice limit at a nongeneric fixed array of centers is covered only where the native estimates above apply.

There is an explicit majorant for the limiting equal-plane moments without spectator sources. Write ν for the unit plane normal, and let Sₘ denote the ordinary m-point magnetic Schwinger function at distinct plane centers x₁,…,xₘ in the projected-gap geometry. Take the mesh limit first at fixed positive radii, and then let the radii go to zero. For even m,
$$
 \limsup_{b_1,\ldots,b_m\downarrow0}
 \left|\left\langle\prod_j U_{A_j}^{b_j}(x_j)\right\rangle\right|
 \le \left(\prod_j I(A_j)\right)
 S_m(x_1,\ldots,x_m)\,
 \partial_{\nu,1}\cdots\partial_{\nu,m}S_m(x_1,\ldots,x_m),
 \quad I(A)=\int_{S^2}|(n^TA n)(n\cdot\nu)|\,\frac{d\Omega}{4\pi}.    \tag{5}
$$
It is enough to read the left side as a limsup of native correlations at fixed radii if its first limit has not been selected. Indeed in the product majorant used above, the one s mark per center tends after normalization to the ordinary m-point function. For a t mark at xⱼ±bⱼ nⱼ/2 first fold its label to the positive side. The endpoints of its signed spin difference then have positive normal displacement bⱼ|nⱼ·ν|, and t has the prefactor 1/2. Smooth separated convergence of the ordinary m-marked correlation therefore makes the product of normalized t marks divided by ∏bⱼ tend to the indicated mixed normal derivative times ∏|nⱼ·ν|/2. This derivative is nonnegative, since the original same-side folded t sign moment is nonnegative; one can use all nⱼ=ν to see the sign. Each of the 2ᵐ choices of assigning s and t to the two legs has the same limiting majorant, canceling the 2⁻ᵐ. Uniform difference bounds justify angular integration. For A=ντᵀ+τνᵀ with τ a unit tangent, I(A)=1/4, since the mean of |n·τ|(n·ν)² on the two-sphere is 1/8. In particular, for a Euclidean covariance K and two distinct equal-plane centers at distance r, the right side for two such unit shears is K(r)[−K'(r)/r]/16. Formula (5) retains the full ordinary magnetic m-point functions for m>2.

One can use (4) for a product as a single OS state. Place any finite cluster of these plane-odd quadrupoles on one side of a time cut ψ with normal tangent to Π, all centers a positive distance from the cut and from one another. Its reflected centers again lie on Π, and its reflected matrix components are still odd there. If the doubled array satisfies the projected-gap hypothesis, (4) with 2m insertions bounds the OS norm of the entire cluster uniformly in its coalescing radii. The same statement permits fixed smooth magnetic words on the preparation side by using their products with the reflected words in (4). OS Schwarz then bounds this cluster against an arbitrary opposite-side state of bounded OS norm. In particular the opposite side may contain an additional freely oriented shrinking quadrupole by (3), or a second such shear cluster on a different plane also preserved by the time cut. In a fully Euclidean iterated limit one can use the preceding rotation of each doubled array in its own plane for the norm bounds.
