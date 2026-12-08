# Finite compressible transport on the original spin algebra

Fix a compact smooth velocity \(v\) on \(\mathbb R^3\), with flow \(\phi_t\), and put \(d=\operatorname{div}v\). For any real \(\gamma\) put
\[
 U_t^\gamma f=(f\circ\phi_t^{-1})|\det D\phi_t^{-1}|^\gamma,\qquad
 D^\gamma f=-v\cdot\nabla f-\gamma d f .
\]
On each mesh there is one linear generator \(G_a^\gamma\) on the finite active spin algebra, assembled from signed combinations of spin bijections within lattice intervals of length at most \(1+\lceil\log(2+1/a)\rceil\). It preserves each Walsh degree. With the [actual magnetic normalization](../input/foundation.md) it satisfies for every fixed finite word and finite \(p\ge1\)
\[
 \left\|\exp(tG_a^\gamma)\prod_i X_a(f_i)
             -\prod_i X_a(U_t^\gamma f_i)\right\|_{L^p(\mu)}
     \le C_{v,f,t,p,\gamma}\,(a+\chi_{1/a}^{-1}) ,\qquad t\ge0 .        \tag{1}
\]
The constant is uniform on bounded time intervals. All sources may overlap. The same original-law strong estimate applies to the infinitesimal generator in (1), replacing the second product by the Leibniz sum with \(D^\gamma f_i\) in one slot. In particular \(\gamma=1\) gives the full compressible Ward action and \(\gamma=1/2\) gives transport preserving the ordinary \(L^2(dx)\) inner product on profiles. The difference between these two native generators is a single on-site scalar depending linearly on the trace of the strain.

The finite deformation by [random spin copies](finite-deformation.md) gives positive probabilities; [true regional interchanges](regional-spin-stirring.md) conserve the total spin. Here a continuous-time semigroup acts directly on the original spin polynomial algebra and preserves its individual degrees even for compressible velocities. Positivity used below is in the evolution of its coefficients. The generator itself is signed on spin observables.

## A local operation on each consecutive occupied interval

On a finite working box write a spin function in the basis \(\sigma_A=\prod_{i\in A}\sigma_i\). The box can contain the inputs, all the velocity support and a margin, with identity evolution elsewhere. Let \(F_j\) flip \(\sigma_j\), and \(N_j=(I-F_j)/2\). On the coefficient indexed by \(A\), \(N_j\) multiplies by \(1_{j\in A}\). Transposing two spins \(i,j\) by \(S_{ij}\) changes that coefficient from \(u(A)\) to \(u(S_{ij}A)\).

For each signed coordinate unit vector \(e\), set \(w_e=(-v\cdot e)_+\). For each possible start \(z\) and length \(1\le k\le K_a=\lceil\log(2+1/a)\rceil\), use the operator
\[
 \frac{w_e(az)}a\, (I-N_{z-e})(I-N_{z+ke})
        \prod_{l=0}^{k-1}N_{z+le}\ (S_{z,z+ke}-I).
\]
Composition acts rightmost first on observables. Sum these terms and add
\(-\gamma\sum_j d(aj)N_j\). This is \(G_a^\gamma\). Evolving coefficients on the subsets \(A\), the projected term is enabled precisely when the indicated sites form a maximal consecutive run. Transposing its two end sites shifts the occupied run one step in direction \(e\). Its rate is nonnegative. The occupied labels remain distinct even if the new run meets another one. At degree \(n\) there are at most \(6n\) such moves at any configuration, and when \(K_a\ge n\) every run is included. The zero-order potential is bounded by \(n|\gamma|\|d\|_\infty\). The coefficient semigroup consequently has sup norm at most \(\exp(t n|\gamma|\|d\|_\infty)\) by the finite-state maximum principle. The same rule works for every fixed degree without choosing it in advance.

Let \(u\) be a smooth symmetric coefficient on \(n\) physical positions and restrict it to distinct mesh sites. Shifting a run sends each of its \(k\) points one step in direction \(e\), up to label permutation. Its increment divided by \(a\) is the sum of the \(k\) directional derivatives there plus \(O_n(a\|u\|_{C^2})\). Using \(w_e\) at the start instead of at each of its points costs \(O_n(a\|\nabla v\|_\infty\|u\|_{C^1})\). Every particle in every direction occurs in exactly one run. This proves uniform consistency with \(\sum_{i=1}^n D_i^\gamma\), including on all nearly coincident arrays; blocking individual jumps at occupied neighbors would leave a first-order error on these arrays. Duhamel's formula, the maximum principle and the ordinary smooth finite-time transport of \(u\) give \(O_n(a)\) coefficient error uniformly on all distinct arrays. Compact supports can be kept in a common box: on degree \(n\) a coordinate outside the fixed velocity region enlarged by \(O(na)\) cannot move until reached from that region. A larger box containing the input supports covers every nonzero coefficient. Unlabeled configurations suffice, since the continuum coefficients are symmetric.

## Transfer to normalized magnetic words

For a smooth coefficient on \(n\) distinct ordered sites use the normalization \(b(a)^n\), summing against their spin product (or symmetrize and sum on subsets with the fixed factorial). Any error bounded by \(\delta\) in sup norm on a common box has native \(L^p\) norm at most \(C_{p,n}\delta\). Indeed expand an even power larger than \(p\), use positivity of all even spin moments on the actual ferromagnet and bound by the magnetic moment of a nonnegative smooth cutoff equal to one on the box. This estimate does not require a uniform bound for pinned magnetic densities.

The degree-\(n\) coefficient of the unmodified word on distinct sites is just its symmetrized product of profiles. All lower-degree parts of this word remain \(O(\chi_{1/a}^{-1})\) under the semigroup. To see it, partition repeated positions according to equality of their labels. With \(k\) odd blocks and \(l\) even blocks only the \(k\) odd ones remain in the spin monomial; all sites of the blocks are distinct. After the \(b^k\) normalization of this coefficient, the \(l\) additional site sums cost at most \(C a^{-3l}\), against \(b^{n-k}\). Here \(2l\le n-k\) and \(n-k\ge2\). The original bound \(b^2a^{-3}\le C/\chi_{1/a}\) gives the claim by sup stability and the native moment estimate. The same bound holds for the lower parts of the transported word. This proves (1).

For the infinitesimal assertion one must also control the generator on these lower parts. Sum out the even-block sites by inclusion-exclusion for their coincidences with the other blocks, keeping odd sites distinct. This expresses their coefficients as finite sums of products of smooth factors of the odd site positions times ordinary unconstrained site sums of products of the other profiles. On a fixed support box all derivatives through order two obey the same \(O(\chi_{1/a}^{-1})\) bound after normalization as before. The coefficient consistency estimate therefore applies to each lower part as well. On the highest part use it on the smooth symmetrized product. This proves the strong derivative statement on every ordinary word. Taking expectations, each local generator term is equally a signed combination of original finite Gibbs likelihoods for interchanges and sign flips. Their conditional change of variables uses only the affected sites and their nearest neighbors, as in [the single-bond calculation](spin-permutation-contact.md). This gives the unit one-variation Ward pairing on every actual magnetic tangent without a bound on the ordinary variance of the likelihood.

For finitely many successive time intervals with different velocities the sup stability and consistency estimates compose on the coefficients, followed by the same native moment bound. In particular the experiments for \(v\) and \(-v\) compose to the identity on magnetic words in the limit. The first-order coefficient multiplies the local velocity in a translating region. Expressing that action by a single tensor supported at the strain of every such region still requires transmission through its boundary.
