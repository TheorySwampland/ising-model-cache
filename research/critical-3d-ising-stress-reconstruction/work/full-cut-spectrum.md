# Spectral cost of a full transverse cut in the original vacuum

Work on a finite free transverse section of the original critical cubic Ising cylinder. Use the row transfers of [the normal-plane construction](slab-generator.md). Let Ω₁ be the positive unit Perron vector of the glued, Perron-normalized transfer P₁. Delete N bonds along a transverse cut separating the two patches A and B on every row. Write P₀=P_A⊗P_B for the separately Perron-normalized cut transfer and H₀=−log P₀, H₁=−log P₁. These are nonnegative finite-section Hamiltonians in lattice units. Constants below are independent of the section shape, the cut, and N. The original-state lower bound is obtained in the same row Hilbert space, with no change of vacuum.

## A seam test visible in a fixed number of rows

Write b=tanh β_c>0. For every deleted bond xy, the glued stationary row measure π₁=Ω₁² has E₁[σ_xσ_y]≥b by GKS: it dominates the correlation with only the bond xy kept. The stationary row law follows from free cylinders by Perron convergence.

Use m₊(r) for the central magnetization of the full cube of radius r with its vertex boundary fixed plus at β_c. It tends to zero as r→∞ by [critical continuity of the spontaneous magnetization](https://arxiv.org/abs/1311.1937). The following bounds apply to patches with free lateral sides, including spins next to the cut. Around the midpoint of a seam bond in the middle row take a lattice cube centered at one endpoint and of radius r+3, intersected with the cylinder graph under consideration. Condition on the existing sites on its cubical boundary. The couplings through missing lateral neighbors are zero. Every inner conditional law is between the laws with plus and minus spins on the cubical boundary, in stochastic order. For either endpoint, its magnetization in the plus extremum is at most m₊(r). Indeed in that extremum all induced boundary fields are nonnegative. Filling missing sites and bonds of the full cube, and imposing plus on its entire cubical boundary, increases the magnetization by GKS. In the filled cube a radius-r cube about either endpoint is interior; conditioning on its boundary and monotonicity give the claimed bound. These comparisons use no plus condition at a nearby free lateral side.

Choose a fixed r large enough that 4m₊(r)≤b/4 and m₊(r)²≤b/4. Choose a fixed integer k>r+4. Select K seam bonds in the middle row whose endpoints on distinct bonds have mutual transverse distances greater than 3(r+4) in the sup norm. Greedy packing gives K≥c_r N, since on a cubic lattice one chosen bond excludes at most C(r+4)² other transverse bonds. Reveal the spins of these pairs successively.

* In the glued stationary row law and given any history of earlier pairs, the conditional mean of the next bond spin product is at least 3b/4. To see this, all earlier sites lie outside its cube. Conditional on the cubical boundary, the two-spin law is trapped by the two extremal laws. Coupling the boundary conditions by common monotone heat-bath random variables, at either endpoint the probability that the plus and minus extremal configurations disagree is at most m₊(r), by spin symmetry. Thus any two boundary conditions give product expectations differing by at most 4m₊(r), also for any mixtures of the boundary conditions. Compare the history-conditioned law with the unconditioned π₁, whose product expectation is at least b. The coupling uses only a finite spatial box and extends to the stationary cylinder by its Gibbs specification.
* In any cut bridge of time length 2k, with *arbitrary fixed endpoint rows*, the conditional mean of the next product after any history is at most b/4 in absolute value. The two patch laws factor at fixed endpoints, and pinning any previously revealed values preserves that factorization. The above local box around either endpoint misses the time endpoints and all previous pins. Hence in each patch the absolute one-spin conditional mean is at most m₊(r), uniformly over the fixed bridge ends and earlier pairs. Multiplication gives the claim.

Let E be the middle-row event that the mean of the K selected spin products is at least b/2. Each product lies in [−1,1]. Conditional on the previous pairs, subtract its predictable mean to produce martingale differences of absolute value at most 2. Azuma's inequality and the two drifts give constants c,C>0 such that
$$
 \pi_1(E^c)\le e^{-cN},\qquad
 \sup_{\xi,\zeta}\Pr_{0,\xi,\zeta}^{(2k)}(E)\le e^{-cN}.
$$
No independence of distinct pairs in the glued model, or decay rate for m₊, is needed.

## Original spectral measure for the cut logarithm

The bridge probability is exactly the entrywise ratio of P₀^k 1_E P₀^k to P₀^{2k}. Nonnegative entries give
$$
 \|P_0^k {\bf1}_E P_0^k\|\le e^{-cN}\|P_0^{2k}\|=e^{-cN}
$$
by testing absolute vectors. In particular ‖P₀^k 1_E‖≤exp(−cN/2), since the norm squared equals that of P₀^k 1_E P₀^k. The glued vacuum outside E has norm squared π₁(Eᶜ). Splitting that vacuum at E gives
$$
 \|P_0^k\Omega_1\|\le 2e^{-cN/2},\qquad
 \langle\Omega_1,e^{-2kH_0}\Omega_1\rangle\le 4e^{-cN}.
$$
For γ=c/(4k), spectral Markov bounds imply
$$
 \|{\bf1}_{[0,\gamma N]}(H_0)\Omega_1\|^2\le 4e^{-cN/2}.
$$
Thus the cut energy under the *original* vacuum exceeds γN apart from exponentially small spectral mass. Jensen also directly gives ⟨Ω₁,H₀Ω₁⟩≥(cN−log 4)/(2k). The perimeter upper bound ‖H₁−H₀‖≤C_βN in the normal-plane note gives the matching upper bound on the energy expectation since H₁Ω₁=0. These estimates yield order N as N→∞, including for every original buffer P₁^m at either end. A fixed macroscopic seam with N of order ℓ/a therefore costs order ℓ/a² in the unsubtracted Ward normalization, even after each row transfer has been normalized at its own Perron eigenvalue.

The spectral exclusion extends to magnetic endpoint vectors without assuming a gap. Let Ψ=FΩ₁, where F is the conditional prediction on the row of a product of genuinely buffered original magnetic sources. For any fixed p>2, conditional Jensen, Hölder and the original magnetic moment envelope give ‖F‖_{Lᵖ(π₁)}≤C for a uniformly bounded prepared family (in finite sections it suffices to impose this same moment bound). Consequently
$$
 \|{\bf1}_{E^c}\Psi\|\le
 \|F\|_{L^p(\pi_1)}\,\pi_1(E^c)^{1/2-1/p}.
$$
The same splitting at E gives ‖P₀^kΨ‖≤C_p exp(−c_p N) and, with a smaller γ_p>0, exponentially small norm of the spectral projection of Ψ onto H₀≤γ_p N. This is absolute norm control for all such endpoint vectors. A relative statement follows whenever their ordinary row Hilbert norm is bounded below. The argument also applies to fixed linear combinations, including magnetically centered endpoints. Subtracting a scalar from a tested magnetic source and shifting the Hamiltonian's energy origin are distinct operations.

## What the vacuum test determines

Adding a scalar to H₀ shifts its spectral window and can cancel its original vacuum expectation. The results above fix an extensive mismatch relative to the *cut ground energy* and rule out transferring a cut-ground low-energy bound directly to the original buffered vacuum. They do not bound the fluctuations after original-state centering, or the connected error after a localized seam counterterm. An independent statement immune to scalar shifts concerns the product structure itself.

For any normalized vectors u,v in the two patch Hilbert spaces,
$$
 |\langle\Omega_1,u\otimes v\rangle|\le(1-\delta_\beta)^{K'},\qquad K'\ge cN.
$$
Here K' is an ordinary matching of deleted bonds with disjoint endpoints (spacing is unnecessary). To prove this, use disjoint pairs in any fixed order. Under π₁, condition on any values of all earlier pairs. The next pair has positive conditional probabilities uniformly bounded below by a constant, by single-site finite energy in degree at most six. Its conditional odds ratio is at least exp(4β_c): removing just its direct full-cylinder bond leaves a ferromagnetic marginal with nonnegative covariance by FKG under pinning. Restoring the edge multiplies weights by exp(β_cσ_xσ_y). These facts pass from finite free cylinders to the stationary measure. Under q=|u|²⊗|v|² each next two-spin distribution is a product even after the previous pairs are revealed, on any history of positive q mass. The compact set defined by the lower probability and odds-ratio bounds is disjoint from all product two-spin distributions. Their maximal Hellinger affinity is at most 1−δ_β<1. Marginalizing the affinity of π₁ and q onto all selected pairs increases it by Cauchy–Schwarz. Summing sequential conditional factors from last to first bounds the full affinity by (1−δ_β)^{K'}, as claimed. The absolute overlap is bounded by that affinity even for complex patch vectors. In particular the best single product state has exponentially small overlap and any d-dimensional span of Schmidt modes captures at most d(1−δ_β)^{2K'} of the glued squared norm. This bound is independent of vacuum-energy conventions.
