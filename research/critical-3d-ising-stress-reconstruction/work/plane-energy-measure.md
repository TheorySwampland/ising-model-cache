# A positive additive decomposition of the full-plane energy

Use a finite free transverse section of the original critical cylinder. Under the stationary Gibbs law let A,B be adjacent rows and π their common distribution. Set P f(A)=E[f(B) | A]. This is the reversible Markov realization on L²(π) of the original symmetric Perron-normalized transfer P₁, unitarily equivalent to that transfer by multiplication by its positive Perron vector. Thus P is a positive self-adjoint contraction and H₁=−log P. A constant row function represents the vacuum. The mesh is a.

## Positive forms indexed by transverse sites

Order the sites of the B row. Write ℱ₀=σ(A); as each site x is reached, enlarge the previous sigma-field ℱ by B_x and let D_x be the difference of the two conditional expectation projections on L²(A,B). These are mutually orthogonal projections for each order. The embedding Jf=f(B) is isometric. For a transverse subset S, define
$$
 K_a(S)=\frac1{2a}\,\mathbb E_{\rm order}
          \sum_{x\in S}J^*D_xJ ,
$$
where the auxiliary order is uniform over all permutations, independently of the rows. This operator is positive, finitely additive for disjoint sets, and respects every lattice symmetry of the section. Each K_a(S) annihilates the vacuum. Writing V for the full section, telescoping the projections gives
$$
 K_a(V)=\frac{I-P^2}{2a}.
$$
Indeed the terminal conditional expectation fixes Jf and the initial one maps it to P f(A); projection back to B gives P² f(B) by reversibility. No patch transfer is substituted for P.

More explicitly, at the step corresponding to x put m=E[B_x | ℱ] and c_x(f)=E[(B_x−m)f(B) | ℱ]. Given ℱ, adding one binary variable introduces a single mean-zero direction. Hence D_x Jf=(B_x−m)c_x(f)/(1−m²). The denominator is positive; original one-site finite energy in degree at most six bounds it away from zero, also after partial conditioning. In particular,
$$
 \langle f,K_a(S)g\rangle_\pi
 =\frac1{2a}\,\mathbb E_{\rm order}
     \sum_{x\in S}\mathbb E\!
     \left[\frac{\overline{c_x(f)}c_x(g)}{1-m^2}\right].
$$
The conditioning incorporates the whole previous row and the already revealed sites. It can mediate responses outside S. Order averaging removes dependence on a privileged ordering and preserves the full-plane sum.

For integer m₀ with am₀≥h>0 and eigenvalue exp(−t) of P, the scalar inequality
$$
 0\le t-(1-e^{-2t})/2\le t^2 \qquad(t\ge0)
$$
gives the original-state operator bound
$$
 \|P^{m_0}(H_1/a-K_a(V))P^{m_0}\|\le C a/h^2.
$$
Also 0≤K_a(S)≤K_a(V), so that ‖P^{m₀}K_a(S)P^{m₀}‖≤C/h for every S. The exact additive sum therefore approximates the full normal generator on two-sided original buffered states, uniformly in the section size. The estimate on a patch is a bound, not a Ward identification for that patch.

## Test of a multiplier on a single vertical bond

For a multiplier h(A_x,B_x), its one-step row operator is (H_h f)(A)=E[h(A_x,B_x) f(B) | A]. Write h=u(A_x)+v(A_x)B_x with complex u,v. Its action on the vacuum is
$$
 H_h1=u(A_x)+v(A_x)m_x(A),\qquad m_x(A)=\mathbb E[B_x\mid A].
$$
If x has any lateral neighbor z in the original section, there is a section-independent c_β>0 such that
$$
 \|H_h1\|_{L^2(\pi)}\ge c_\beta\|h\|_{L^2(A,B)} .
$$

To prove it, condition the future cylinder on A. Flipping A_z from − to + changes the field at B_z from −β to β, leaving all other future couplings and fields fixed. The derivative of the future expectation of B_x with respect to this field is its covariance with B_z. This covariance is bounded below uniformly even with mixed signs on the lower wall. Delete the single edge between B_x and B_z. The resulting marginal on this pair has nonnegative covariance by ferromagnetic FKG. Restoring the edge multiplies its odds ratio by exp(4β), so the restored odds ratio is at least exp(4β). All four pair outcomes have probability at least d_β>0 by local finite energy, uniformly during the field interpolation. For binary signs their covariance is four times the determinant of the two-by-two probability table, hence is at least 4(exp(4β)−1)d_β². This argument can be run in a finite future cylinder with a free end, integrating the field derivative there. Perron convergence gives the same positive finite-difference bound in the stationary future; it does not require interchanging differentiation and infinite volume.

Thus the two conditional values of m_x(A) at fixed A outside z differ by at least a constant. The conditional chance of either sign of A_z given the rest of A is bounded below by finite energy inherited by the row marginal. The tower rule for variance then gives Var(m_x(A) | A_x)≥v_β>0. Conditioning on A_x in |H_h1|² implies ‖H_h1‖²≥v_β E|v(A_x)|². Finally,
$$
 \|h\|_2^2=\|H_h1\|_2^2+
        \mathbb E\big[|v(A_x)|^2(1-m_x(A)^2)\big]
 \le (1+v_\beta^{-1})\|H_h1\|_2^2 .
$$
In particular a nonzero K_a({x}) cannot be given by a multiplier on just (A_x,B_x): the latter has nonzero vacuum action for every nonzero multiplier. Nonvanishing of K_a({x}) itself is seen by testing f=B_x in the covariance quotient, which yields a strictly positive mean conditional variance.

## Finite-mesh transverse support

The averaged positive piece at x also has a direct test against a distant row spin. For any y in the same laterally connected component, select a simple lattice path from x to y. In a uniformly averaged order there is positive probability that x is first among the vertices of this path. Just before x is revealed none of its vertices has then been pinned. Conditional on A and the revealed spins, the endpoints on the free path have strictly positive covariance. To verify this, condition further on the spins outside an induced shortest path in row B and on the future neighbors of the path. The resulting measure on the path is a ferromagnetic one-dimensional chain with strictly positive edge couplings and bounded fields. Its endpoint covariance is positive: the conditional expectation of each next spin given the preceding spin is a strictly increasing affine function of that preceding binary spin (sum the remaining suffix first). The product of their positive slopes times the first variance gives the endpoint covariance. In removing the further conditioning, the covariance of the conditional endpoint means is nonnegative by FKG because both means are increasing in the additional fixed spins. Finite energy and the finite set of neighbor configurations give a positive bound at any *fixed lattice path length*. This derivation passes from finite cylinders to the stationary law.

The covariance quotient for f=B_y therefore gives ⟨B_y,K_a({x})B_y⟩_π>0. If K_a({x}) commuted with multiplication by B_y it would kill B_y1, since it kills 1. The strict inequality excludes exact transverse operator support confined to a finite neighborhood of x uniformly over growing sections. The argument gives no lower bound at a fixed positive physical distance in the scaling limit. Controlling the conditional-covariance tails in physical units and identifying a local oriented face are still required to turn these additive plane forms into tensor insertions.

## Leakage on separated row spins

The strict finite-mesh signal just found admits an upper bound in physical units. Fix x,y in the transverse plane and put r=|x−y|≥1. For an order history ℱ=σ(A,B_H) write c=Cov(B_x,B_y|ℱ), taking c=0 if y was already revealed. FKG gives c≥0. On the free sites the pinning induces arbitrary fields. The [Ding–Song–Sun covariance bound](https://arxiv.org/abs/2107.09243) followed by GKS gives c≤G(x−y,0) in the full lattice as a majorant, uniformly in the free section and history. The inequality follows first on finite cylinders and then by exhaustion at fixed section.

Conditionally on A, the conditional means of B_x and B_y given the revealed spins are increasing functions of those spins, whose joint law is associated. Total covariance therefore gives E[c]≤E Cov(B_x,B_y|A). The latter equals the difference of the same-row and reflected-row correlations: using an independent reflected future given A realizes a spin at normal coordinate −1 versus +1. In the full-lattice limit of free sections the difference is G(z,0)−G(z,2), z=x−y. Keeping one factor c with its sign and bounding the other by the arbitrary-field majorant yields
$$
 2a\limsup_{\rm section}\langle B_y,K_a(\{x\})B_y\rangle_\pi
 \le C G(z,0)[G(z,0)-G(z,2)]
 \le C\frac{q(cr)^2}{r^2}\le\frac C{r^4}.
$$
Here q(s) is the axial two-point function. The penultimate estimate is the coordinate-sheet reflection difference bound (2) of [the original exterior-variance calculation](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/critical-exterior-variance-power.md), followed by infrared. This uses the two-point difference only *after* exhausting the transverse section at fixed x,y; no monotonicity of a difference in the finite section is needed. Summing over any finite S at lattice distance at least L from y and using additivity gives
$$
 \limsup_{\rm section}\langle B_y,K_a(S)B_y\rangle_\pi
 \le C/(aL^2).
$$
Thus for a microscopic row spin the positive form carried by patches a fixed physical distance h away is at most Ca/h². The statement holds uniformly in the choice of the finite remote set, with section exhaustion taken first at each mesh.

For a single transversely smeared row probe let F=(R/A_R)∑_y f(y/R)B_y with smooth compactly supported f. Take a patch of at most C R² sites at a fixed positive macroscopic distance from this support. For each x the triangle inequality in the seminorm defined by K_a({x}) bounds its value on F by the sum of the absolute coefficients times the square roots of the individual-spin diagonal bounds. On these separations q(cr)≤Cχ_R/R³ by axial comparison and monotonicity. With O(R²) test sites this yields
$$
 \limsup_{\rm section}\langle F,K_a(S)F\rangle_\pi
 \le C_f\,\chi_R/R^2 .
$$
This is an absolute bound on the indicated row-smearing at the specified magnetic normalization. It implies vanishing on any magnetic sequence where χ_R/R² tends to zero. The estimate for a single microscopic spin uses no additional scale assumption. These estimates concern one-spin and linear row probes; they do not identify the patch insertion on arbitrary original buffered magnetic products.
