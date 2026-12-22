# One-step translation through a sharp cubical boundary

Let μ be the infinite-volume free critical nearest-neighbor Ising state on the cubic lattice. Write a=1/R, G(x)=⟨σ₀σₓ⟩, and use the input normalization A_R²=R³χ_R. Take D to be a bounded finite union of axis-aligned half-open boxes, with a fixed convention on common faces, and D_a={x: ax∈D}. Fix a coordinate unit vector e=e_ν. The construction applies to every fixed finite collection of smooth compactly supported magnetic tests, including tests crossing, meeting on, or lying on opposite sides of the boundary.

## A spin copy with a one-step collar

Set τ(x)=x+e on D_a and τ(x)=x elsewhere, and let ηₓ=σ_{τ(x)}. A spin may be copied twice or left unused. Write μ_D for the law of η and put

$$
J_{a,ν}(D)=a^{-1}(dμ_D/dμ-1).
$$

This is a centered even spin observable supported within a bounded number of lattice steps of the boundary of D_a. Here is a finite-volume derivation uniform in the enclosing volume. Work in a free box containing the deformation with a margin. For each used old site y choose one preimage r(y). The pushforward weight of η vanishes unless all outputs with a common old site agree. The indicators imposing those equalities live next to the cut. On the constraint set, substitute σ_y=η_{r(y)} at all used sites, and sum over the unused old spins in the original Boltzmann weight. Divide by the original Boltzmann weight at η. Away from the cut, r is a rigid translation or the identity. The contributions from bonds there pair bijectively with identical bonds in the denominator: an output bond with both endpoints more than three steps from a change of the mask has a unique old bond, and conversely for old bonds away from this strip. Every unused spin lies within one step of the cut. Its neighboring used spins have chosen preimages at most one step away from their old locations. The equality constraints, unmatched bond factors and the finite spin sum therefore involve only collar outputs (a fixed enlargement by, for example, six steps suffices). All other factors cancel with the same partition function. The resulting ratio is independent of the box once the collar and its neighborhood lie inside. Free exhaustion proves the claim for μ, first on cylinder tests and hence on their generated sigma-field. No direction-dependent coefficient has been fitted. Reversing e gives the opposite first-order response, so a centered difference is available as well.

## An ordinary moment estimate after the copy

For X_i=X_a(f_i)=A_R^{-1}∑_x f_i(ax)σ_x write

$$
Y_i=X_a(f_i)(η)-X_i
   =A_R^{-1}\sum_{x\in D_a}f_i(ax)(σ_{x+e}-σ_x).
$$

Upon shifting the first term, the absolute coefficient at site z, before division by A_R, is bounded by C_f a on a box of side O(R), plus C_f on a set S of O(R²) sites in finitely many flat one-step layers. All constants can depend on D. The support estimate for Y_i refers to its coefficients after this summation by parts. The score itself is supported in the collar.

We recall the covariance inputs. The sum of G over any box of diameter O(R) is bounded by Cχ_R uniformly in its center, and the infrared/MMS estimate gives G(w)≤C/(1+|w|). For example the latter follows from G(w)≤Cq(c|w|), q(t)=G(⌊t⌋e₁), and the axial infrared bound, as recorded in the [original exterior-variance derivation](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/critical-exterior-variance-power.md). For completeness the lower comparison G(w)≥q(|w|₁) follows by coordinate symmetries and diagonal site reflection. For nonnegative coordinates u,v, reflect (u,v) to (u+v,0) across the plane x₁−x₂=u. The origin and the unreflected point lie in the same half. Conditional independence of the halves given the plane, reflection symmetry and conditional FKG imply the same-half correlation dominates the reflected one. Iterate with the third coordinate. This gives ∑_{r≤R}r²q(r)≤Cχ_R for the box susceptibility (also for the block-averaged susceptibility by using inner radii and monotonicity). Together with the upper comparison and monotonicity it gives the stated row bound by rescaling. The same proof gives the bound at any fixed multiple of R.

Within a ball of radius r≥1 each of the finitely many layers contains O(r²) sites, uniformly in the center. Dyadic shells and the infrared estimate thus give sup_z ∑_{y∈S}G(y−z)≤CR. By the original zero-field Wick upper bound for even spin moments applied to the absolute coefficients (and increasing the even moment for any fixed p), we get

$$
 \|Y_i\|_p \le C_{p,f,D}(a+χ_R^{-1/2}).
$$

Indeed the bulk majorant has variance O(a²). The layer majorant has variance O(R²·R/A_R²)=O(χ_R⁻¹). The undeformed X_i have bounded moments of every fixed order. Expand ∏(X_i+Y_i) and keep the terms with one Y_i. For fixed n, Hölder applied in L² bounds the *entire remaining random variable* on the original spin probability space by

$$
 \left\|a^{-1}\!\left[\prod_i(X_i+Y_i)-\prod_i X_i
   -\sum_i Y_i\!\prod_{j\ne i}X_j\right]\right\|_2
 \le C_{n,D,f}\left(a+R/χ_R\right).
$$

Here and below constants are uniform along the magnetic sequence. With the three-dimensional lower susceptibility bound χ_R≳R^{4/3}, this is O(R^{-1/3}). The estimate is for pulled-back source products. It gives no ordinary L² estimate on the Radon–Nikodym score.

Qualitative decay also follows directly when χ_R merely diverges. Split the dyadic shells of the layer row at radius M. The short part is O(M) by infrared. Above M its bound is C∑_{r dyadic≥M}r²q(cr)≤Cχ_R/M, using the weighted axial sum above, dyadic monotonicity and the box comparison. Taking M comparable to √χ_R (or truncating at the box diameter) bounds the row by C√χ_R. This gives layer variance O(a/√χ_R), and bounds the displayed remainder by $C(a+\chi_R^{-1/2})$. Under the stated power bound this improves the rate to $O(R^{-2/3})$.

The power input can also be recovered at all large R directly from the preceding split. In dimension three Theorem 1.3, equation (1.13), of [Duminil-Copin and Panis, arXiv v2](https://arxiv.org/html/2404.05700v2#S1.SS1) at criticality and mesh distance of order R/4 gives
$$
 1\le C q(\lfloor R/4\rfloor)
   \left(\chi_R+R\sum_{0\le k\le R} (k+2) q(k)\right).
$$
Here the box susceptibilities in that inequality and the current normalization are comparable by the row estimates. The axial lower comparison yields $q(\lfloor R/4\rfloor)\le C\chi_R/R^3$, and the same split at $M=\sqrt{\chi_R}$ gives $\sum k q(k)\le C\sqrt{\chi_R}$. Infrared gives $\chi_R\le CR^2$. Substitution yields $1\le C\chi_R^{3/2}/R^2$, as used above, without assuming existence of a critical exponent.

## The contact with crossing and overlapping magnetic tests

For each slot i, pin one spin and extend its mixed correlation smoothly in its macroscopic position:

$$
 m_{a,i}(z)=\frac{R^3}{A_R}
   \left\langle σ_0\prod_{j\ne i}X_a(f_j(\cdot+z))\right\rangle.
$$

At a lattice point z=ax, stationarity gives exactly R³ A_R⁻¹⟨σₓ∏_{j≠i}X_j⟩. These functions and all fixed-order derivatives are uniformly bounded on compact sets. In a Wick pairing of the absolute test functions one normalized leg pairs with σ₀, contributing at most Cχ_R/A_R. Every other pair contributes O(1); the outside prefactor cancels with the first factor. An odd total number of spins gives zero. Derivatives fall on the fixed smooth tests. These arguments also cover the trivial source orders.

Use any subsequence on which the original magnetic moments converge, and denote its limiting multilinear forms by M_n. For fixed smooth h, a³∑_x h(ax)m_{a,i}(ax) converges to M_n(f₁,…,h,…,f_n) with h in slot i. The derivative bounds give uniform compactness in every fixed C^k on compact sets. Every limit therefore has the same distributional pairing with h, hence is the same smooth function m_i. This proves C^k_loc convergence on the chosen subsequence without thinning it.

The singleton terms now have the exact expression

$$
 a^{-1}\left\langle Y_i\prod_{j\ne i}X_j\right\rangle
   =a^3\sum_{x\in D_a}f_i(ax)
     \frac{m_{a,i}(ax+ae)-m_{a,i}(ax)}a .
$$

The difference quotient converges uniformly on the relevant compact set to ∂_νm_i. The cubical boundary has zero volume. Change of law, the remainder estimate, and Riemann convergence yield

$$
 \boxed{\displaystyle
 \lim_{a\to0}\left\langle J_{a,ν}(D)\prod_i X_a(f_i)\right\rangle
 =\sum_i\int_D f_i(z)\,∂_νm_i(z)\,dz .}
$$

In the Ward sign convention of the unit, this is the pairing expected of T_{μν}(∂_μ1_D). Indeed integration by parts at a smooth cutoff u gives −∫div(u e_ν f_i)m_i=∫u f_i∂_νm_i; approximating 1_D gives the displayed expression. No trace of a fluctuating magnetic field on ∂D is required. When all tests are buffered, this reduces to translation of the interior sources. When they cross the cut, the derivative in this formula still acts on the pinned correlation and includes the boundary contact after integration by parts.

The ordinary likelihood norm has a concrete obstruction. For a nondegenerate single cube, the outgoing face normal to e contains cR² disjoint pairs (x,x+e) with the first site in D_a and the second outside. Every copied configuration has identical spins on both sites of each pair. Under μ, uniform single-site finite energy gives probability at most (1−p)^{cR²} for this entire event, with p>0 independent of R. Condition on all but one chosen endpoint per pair, then expose the chosen endpoints successively; the uniform bound persists under partial conditioning. Cauchy–Schwarz on the event gives ⟨(dμ_D/dμ)²⟩≥(1−p)^{-cR²}. In particular the improvement in the source estimate coexists with an exponential lower bound for the one-sided score variance.

## Gluing and the remaining reconstruction

For disjoint interiors of adjacent boxes D,E, choose the half-open masks to partition the union exactly. Each single-source increment satisfies Y_i(D∪E)=Y_i(D)+Y_i(E) on the same configuration. Thus in the difference of the three pulled-back full product increments all linear terms cancel *at finite mesh*. By the remainder bound the difference, after division by a, tends to zero in ordinary L². In particular the score defect J(D∪E)−J(D)−J(E) has vanishing limiting pairing with every fixed smooth magnetic product, including products whose supports meet the shared face. The pushed-forward density is nonlinear, so an L² estimate on the score defect itself does not follow from this calculation. Finite cubical subdivisions obey the same result by additivity of the masks.

In fact the gluing defect dressed with the smooth sources is small after projection onto the *entire exterior spin algebra*. Write ΔJ=J(D∪E)−J(D)−J(E), and let $\mathcal E$ be the sigma-field of spins outside the union mask. Each copy fixes every $H\in L^2(\mathcal E)$ pointwise. Therefore $\langle H\,\Delta J\,\prod_i X_i\rangle$ is the pairing of H with the difference of the three pulled-back full product increments divided by a. Dualizing their L² bound yields
$$
 \left\|\mathbb E[\Delta J\,\prod_i X_i\mid\mathcal E]\right\|_2
 \le C_{n,D,E,f}(a+\chi_R^{-1/2}).
$$
This controls arbitrary exterior microscopic tests uniformly and allows the smooth factors to cross any of the faces.

This gives a single microscopic-thickness closed-boundary construction for all source orders and all three translation directions on the same magnetic subsequence. A closed flux on a cubical boundary determines its divergence data. Extracting local flux on an individual oriented face, controlling the resulting insertion under refinement, and identifying the symmetric tensor with its mixing and improvement freedom remain open.

## Uniform gluing down to one-site cells

There is a uniform version for fine partitions. Let a lattice cube (or a fixed finite union as above) be partitioned exactly into disjoint lattice cubes B of integer side r_B between 1 and CR. Compare its score with the sum of the scores of the cells, always using the same direction e and the same underlying configuration. Each singleton slot increment is exactly additive, without a normalization depending on r_B. For a cell of side r the layer supporting the O(1) coefficients contains O(r²) sites, with infrared covariance row O(r). The O(a) coefficients in the cell have a row O(r²). Consequently at any fixed finite moment order p,
$$
 \|Y_i(B)\|_p^2\le C_{p,f}\frac{r^3+a^2r^5}{A_R^2}
 \le C_{p,f,D}\frac{r^3}{A_R^2}.
$$
All extra unchanged or increment factors in the moment-product expansion have bounded fixed moments. Hence the L² norm of the nonlinear terms in a single cell, before division by a, is at most C r³/A_R² by Hölder. The same estimate with r=O(R) bounds the nonlinear remainder for the outer region by the original finite-sheet calculation. Summing the cell estimates costs precisely their total volume: ∑_B r_B³=O(R³). After division by a the L² difference of the pulled-back increments for the parent and the entire cell sum is at most C R/χ_R, uniformly over all such *deterministic* partitions. The preceding exterior conditional L² estimate for the dressed score difference holds with the same bound. This permits an increasing number of common faces, including the partition into singletons. In the singleton case it equates a bulk sum of local spin updates and a boundary-supported likelihood in the stated gluing topology. Localization of the individual oriented-face traction remains a separate problem.

For a single site x, the conditional flip calculation identifies the local bulk operator explicitly. Set m_x=tanh(β_c∑_{y∼x}σ_y). Conditional on the other spins the output is deterministically σ_{x+e}, while the original conditional probability of σ_x is (1+σ_x m_x)/2. Therefore
$$
 J_{a,+}(\{x\})=\frac{(σ_x-m_x)(σ_{x+e}-m_x)}{a(1-m_x^2)} .
$$
Antisymmetrizing the forward and backward copies gives the single-site score
$$
  \frac{σ_x-m_x}{1-m_x^2}\,\frac{σ_{x+e}-σ_{x-e}}{2a}.
$$
With the orientation used here this is exactly −L_x/(2a) in the [exact spin Ward derivation](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/exact-spin-ward-contact.md). The uniform one-site partition result connects its centered spatial sum to the centered closed-boundary copy with the same bound.
