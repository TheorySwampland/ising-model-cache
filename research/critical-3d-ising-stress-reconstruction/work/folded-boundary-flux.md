# An original signed flux on the closed boundary from folded spin clusters

Take a bounded ball D, a coordinate translation e and the zero-field critical free cubic Ising state, with a=R⁻¹, d_R²=χ_R/R³, A_R=R³d_R. The construction below assigns a single original spin function to each bounded boundary mask k, linearly in k. The total recovers the regional translation on every fixed magnetic product. On two separated magnetic probes the boundary measures have uniformly bounded total variation. On suitable fixed positive probes their entire nonzero limit lies in any prescribed open cap about the pole e. The same method bounds the signed measures at arbitrary fixed magnetic order, including overlaps. This region-dependent assignment admits a quantitative test of the remaining gluing requirement.

## A cluster exit with no dependence on the center spin

Take lattice sites y with ay inside D and at distance greater than η_R from its boundary, where η_R→0 and η_R/a→∞. Write this set as I_R. Reflect about the coordinate plane through y perpendicular to e, calling the reflection θ_y. At each strict-plus representative v use s_v=(σ_v+σ_{θ_y v})/2 and t_v=(σ_v−σ_{θ_y v})/2. Plane spins are purely s. At fixed color set the two signs are independent zero-field ferromagnets, with coupling 2β on adjacent t vertices. Use their ordinary Ising FK representation, opening an edge with probability 1−exp(−4β) when its two nonzero t signs agree. Conditional on the original spins the additional edge draws are independent. At a fixed y all the t spins and those draws are independent of the *value* of σ_y when the rest of the spins is fixed. Different choices of y can use separate auxiliary draws.

Let L_y be the lattice sites whose physical locations lie in D∩θ_yD, restricted to the strict-plus side. If y+e carries a t sign, explore its open t cluster in L_y and all its open edges from this component leaving the lens on the strict-plus side. Only the induced graph and these outgoing edges need to be sampled. An edge exiting the lens crosses the physical boundary of D either in its original position or after reflection by θ_y. Attach it to the actual exit point on ∂D, using the original position if it crosses there, and otherwise its reflected position. For a ball there is a unique outward crossing on the chosen segment, including the case where an endpoint is on the boundary. Divide a unit of mass uniformly among these exits, counting edges with multiplicity. If there is no exit, choose any predetermined probability on ∂D, for instance the point mass at the north pole. When the start is not a t vertex its coefficient below vanishes, so the same convention suffices. Denote the resulting probability by w_y. The construction also works for a spherical shell used below by using the first exit along the edge from its inside endpoint.

The expression integrated over the independent bonds defines an ordinary spin observable,
$$
 J_R^D(k)=\frac1a\sum_{y\in I_R}
  \frac{\sigma_y-m_y}{1-m_y^2}\,t_{y+e}\,
    \mathbb E_{\rm bond}[w_y(k)\mid\sigma],
 \qquad m_y=\tanh\!\left(\beta\sum_{x\sim y}\sigma_x\right).            \tag{1}
$$
For each plane this bond average is a function of spins away from that plane. All inspected spins lie in D plus one lattice layer: reflecting the lens into itself preserves this property, including endpoints just beyond the lens. The construction needs no unbounded cluster exploration. The local residual preceding t is denoted by E_y. Exactly
$$
 \mathbb E[E_y\mid \sigma_{\ne y}]=0,\qquad
 \mathbb E[E_y\sigma_y\mid \sigma_{\ne y}]=1.
$$
In particular the bond average and t are legitimate multipliers for both identities. The spin function (1) is independent of the magnetic preparations.

## The signed two-point measure

First take point sources u∈I_R and az strictly outside D. Write z* for the folded plus representative when z is off the plane through u. Terms y≠u in (1) vanish by conditioning on σ_{≠y}. In the remaining term expand σ_z=s_{z*}+ε_z t_{z*}, with ε_z=sign((z−u)·e). Given color sets and full FK bonds, sign averaging kills the s term and leaves the event that u+e and z* belong to the same t cluster. For a plane source z the answer is zero. Consequently
$$
 \langle J_R^D(k)\sigma_u\sigma_z\rangle
 =\frac{\epsilon_z}{a}\,
   \mathbb E\big[\mathbf1_{\{u+e\leftrightarrow_t z^*\}}w_u(k)\big].
                                                                    \tag{2}
$$
The cluster in this connection can use the *full* half-space; w_u only uses its interior exploration. In (2) one can define the right side by symmetric finite free box exhaustion. At each finite volume the sign identity is exact, and its limit is the unique expectation on the left of a bounded local spin function at fixed R. This formulation requires no uniqueness theorem for infinite clusters of the folded, diluted sign model. On the connection event z* lies outside the symmetric lens because z itself is outside D, so the explored component has an exit. The fallback prescription makes no contribution to (2).

For k=1 the response is exactly
$$
 \frac{G(u+e-z)-G(u-e-z)}{2a}.
$$
Thus the total variation of this *point-pair* signed measure is the absolute value of this centered difference. Taking a smooth inside source f and outside source g at positive separation, the variation of the smeared measure is bounded by the double sum of the absolute difference times |f(au)g(az)|/A_R². Annular two-point differences bound this uniformly. On any magnetic subsequence with smooth annular kernel K the total converges to
$$
 \int_{D\times D^c} f(x)g(z)\,\partial_{x,e}K(x-z)\,dx\,dz.           \tag{3}
$$
For two exterior sources each patch has zero response by the local residual. With two buffered inside sources the total is zero already before the limit when considered as point spins: the two centered differences cancel by translation invariance. Their individual boundary pieces are signed. The fallback prescription ensures the exact total also in this case.

Fix D=B(0,L), and take any open boundary cap about Le. Choose 0<t₀<t₁<L so that the cap contains the closed north cap of height ≥t₀. Choose nonzero smooth f≥0 compactly supported inside D at heights above t₁, and g≥0 compactly supported outside at heights above L. In the strict-plus half-space of a contributing u, membership in D implies membership in θ_uD. Indeed for a height s>au·e>0 one has s²>(2au·e−s)². Hence the plus-side lens agrees with D and every exit of the t cluster crosses the physical north cap above t₁. For every smooth mask k equal to one there and supported in the prescribed open cap, (2) gives J_R^D(k) and J_R^D(1) **identical responses** on these fixed sources at every sufficiently fine mesh. With nonzero radial Yukawa covariance K, (3) is strictly positive since K′(r)<0 and all external heights exceed all internal ones. Every complementary mask outside that cap has zero response on this pair. No lower estimate on the probability of an individual FK path is needed.

## Uniform total variation for overlapping magnetic products

Fix compact sets for n smooth profiles and write X_i=X_a(f_i). There is a constant depending on these sets, D and n such that the signed boundary measure
$$
 k\longmapsto\left\langle J_R^D(k)\prod_{i=1}^n X_i\right\rangle
$$
has total variation at most C∏ᵢ‖fᵢ‖_{C¹}, uniformly in sufficiently fine R. Here the magnetic supports can overlap the boundary and one another.

To see this, at each y split X_i=X_i^{\ne y}+A_R⁻¹f_i(ay)σ_y. Upon integrating E_y only subsets S with an odd number of chosen σ_y factors remain, and the residual average is then one. For each remaining smear unfold its s and t coefficients about θ_y. Take the absolute values of the coefficients on the plus side. Conditioned on the color sets and both FK bond systems, every surviving product of sign variables has expectation one, and every other one has expectation zero; the factors on absent vertices are zero. Thus |k|≤1 and w_y a probability allow us to drop w_y from the resulting nonnegative bound. This argument also holds for a signed sum of disjoint patch indicators and hence bounds variation.

Majorize each absolute s test by a fixed smooth even bump about the fold, nonnegative on both sides. Majorize each absolute t test on the plus side by C times signed physical distance to the plane times a nonnegative even compact cutoff equal to one on all the original and reflected supports. The unsigned odd difference of a smooth magnetic test vanishes on the plane and is bounded by this quantity on the plus side. All majorants can be chosen proportional to the corresponding C¹ norm, with compact supports and derivative bounds uniform in y∈I_R. The omitted y coefficients need not be restored before domination. Coefficient factors of two for orbit sizes can be included in C. The resulting pure s and t smears are ordinary original magnetic smears with smooth even or odd profiles. The unconditioned bound at a chosen assignment is a single t_{y+e} with a product of these smears. It is half the original difference between a marked σ_{y+e} and σ_{y−e}. By stationarity put the translation by 2e onto the smooth profiles and telescope. Each term has one profile of sup norm O(a), and a single pinned spin costs O(d_R) by the original pairing inequality and susceptibility row bound. This gives O(a d_R) uniformly, with the stated multilinear seminorm. If no remaining smear is present the t expectation vanishes. The number of assignments is bounded at fixed n. The prefactor for subset S after summing all y is at most C R³d_R/A_R^{|S|}=C A_R^{1−|S|}; |S|≥1. This proves the variation bound. All conditional sign arguments can be made in finite θ_y-invariant boxes and passed to the free limit for the local expressions before using stationarity.

Since w_y(1)=1, the full surface has the regional Ward response on the original magnetic moment subsequence. In detail its expectation differs by at most O(R/χ_R) from
$$
 \frac1{aA_R}\sum_{j,y\in I_R} f_j(ay)
        \left\langle t_{y+e}\prod_{i\ne j}X_i\right\rangle.
$$
Indeed the terms with exactly one chosen local label match after deleting that site from every other smear. Every mismatch involves at least two coefficients A_R⁻¹ at y. Uniform absolute moments of the other smears and finite energy bound the error by C R³/(a A_R²). In the leading expression the centered spin difference differentiates its marked position. Translate the other smooth profiles together to control difference quotients to any fixed order. The normalized one-mark function is uniquely identified by the original magnetic moments against a further smooth test, and is locally smooth by the same transfer of derivatives to the profiles. Riemann summation over I_R converges to integration on D since the eroded layer shrinks and the boundary has zero volume. The limiting total is the sum over j of the integral over D of f_j(x) times the e derivative of the magnetic moment with its j-th spin at x and all other legs smeared. This fixes the positive-translation sign used in (3).

On the compact physical boundary, the uniform variation bound gives a further subsequence of finite signed measures, common to all fixed magnetic products by a dense countable family and the product seminorm. This can be done jointly for a specified countable family of balls. For one nonnegative interior source above the cap threshold and any odd number of nonnegative exterior sources above the top of the ball, every nonzero folded sign term is positive. The t cluster of the near mark has to contain an odd number of marked exterior t legs; otherwise its sign averages to zero. It must therefore exit through the same north cap. This gives the cap support and positivity also for these higher orders.

## Conditional projection and regional gluing

Let the observed collar avoid I_R, for example take a collar of half-width η_R/2. Term by term its full sigma-field is contained in σ(σ_{≠y}), hence
$$
 \mathbb E[J_R^D(k)\mid\text{collar spins}]=0
$$
for every mask, at every mesh. For the open cap and the fixed pair yielding (3)>0, the L² distance of the original insertion to the entire collar subspace stays bounded below: orthogonality gives distance ‖J_R^D(k)‖₂ and Schwarz controls it from below by the response divided by ‖X_a(f)X_a(g)‖₂, whose denominator stays bounded by the magnetic moment inequalities. The two-source response survives the averaging of the auxiliary bonds even though direct conditional projection of the spin function onto this collar erases it.

There is also an open-patch gluing test involving only mixed moments. Remove a closed concentric inner ball containing all of supp f in its interior, leaving a spherical shell D′ with the same outer cap and its orientation. The supports of f and g both lie strictly outside D′. The residual in (1) then gives zero on that identical cap for D′ at every sufficiently fine mesh. For D the same cap has the strictly positive limit (3). Thus the discrepancy between these two patch representatives on coincident surface elements is fixed by the actual magnetic covariance. Their full closed-boundary responses remain correctly normalized. Obtaining an assignment determined by the local surface element requires an additional construction.

## A compatible two-source assignment along the segment joining the spins

There is a complementary original-lattice construction with exact gluing and an explicit range cost. For distinct potential endpoints u,v let p_{uv} be their conditional joint probability for the observed two signs given all other spins, and put
$$
 E_{uv}=\frac{\sigma_u\sigma_v}{4p_{uv}}.
$$
Conditional summation over the four sign patterns shows that ⟨E_{uv}σ_wσ_z⟩ is one for {w,z}={u,v} and zero otherwise, including w=z. At nonadjacent endpoints E_{uv}=E_uE_v by the nearest-neighbor specification. The joint formula treats adjacent endpoints as well and finite energy bounds the multiplier uniformly. Define F_ν(u,v)=[G(u+e_ν−v)−G(u−e_ν−v)]/(2a). It changes sign on exchanging u and v. On a smooth compact tensor test h set
$$
 J_R^{\rm seg}(h)=\sum_{\{u,v\}} E_{uv} F_\nu(u,v)(av-au)_\mu
                \int_0^1 h_{\mu\nu}(au+t(av-au))\,dt .               \tag{4}
$$
The unordered pairs can be confined to any finite box whose physical size tends to infinity with R. This gives a single ordinary spin function, independent of the eventual magnetic probes, with coefficients determined by the original covariance. On a fixed compact pair of source supports the cutoff has no effect once the box contains both. The line integral times the displacement is the oriented segment current. Its divergence in the insertion location is δ_{au}−δ_{av}. Consequently the outward flux through a closed domain, tested against σ_uσ_v with the endpoints off the boundary, is exactly [1_D(au)−1_D(av)]F_ν(u,v). At the level of each segment, crossings on every shared oriented patch cancel upon gluing. For a sphere and a shell sharing an outer cap the cap readout is identical; a segment from the hole to the exterior crosses the two boundary components with opposite orientation. Multiplying J by −1 gives the sign convention of the stress Ward identity.

After testing by X_a(f)X_a(g), the expression is a double Riemann sum of the physical centered u derivative of G(u−v)/d_R² against the smooth test f(au)g(av)(av−au) times the segment average of h. The diagonal can be included with zero displacement. Discrete summation by parts transfers that derivative to the test, whose differences converge smoothly on a common compact. The ordinary covariance measure has bounded mass on that compact, by positivity and a smooth product majorant. Hence on *every* magnetic moment subsequence (4) converges on all such smooth tests, including overlaps, to this same expression with the distributional derivative of the limiting covariance K. It gives both translation contacts for two magnetic probes. If the covariance contains κδ(u−v), that part contributes +κ times the scalar identity matrix on the joined diagonal of J. Away from it, for radial K the tensor coefficient of the segment is
$$
 -\frac{K'(|u-v|)}{|u-v|}(u-v)_\mu(u-v)_\nu ,
$$
a positive semidefinite rank-one matrix for a nonzero Yukawa mixture, with the positive-translation convention of J.

Restriction of (4) to segments of physical length at most ℓ makes every test depend only on spins within distance ℓ+O(a) of its support. But whenever the two magnetic supports are farther apart than ℓ their *entire* mixed readout is zero by the exact two-residual identity. In particular this truncation strictly loses the nonzero closed cap response (3) once ℓ shrinks below the fixed separation. The two-source Ward distribution in (4) consequently exhibits a compatible regional flux and the precise loss under this way of localizing it. No higher magnetic Ward identity is asserted for (4).

## A single cap patch has a positive-buffer obstruction

The FK allocation also admits a test on one ball alone. In the cap example put f in a sufficiently small ball about (0,0,t_f), strictly inside D, and g in a small ball on the same axis above the north pole. The compact cap carrying the response can be covered by finitely many smaller patches with the following property. For each patch there is a coordinate or face-diagonal time direction m in which the entire patch *and* supp g lie to the future of supp f with a fixed positive gap. Indeed for points sufficiently far above t_f use e. At heights close to t_f, a point of the sphere has a fixed nonzero transverse separation from the axis. Use e plus the signed transverse coordinate direction with maximal positive projection toward that point. The gap persists in a neighborhood; take the f and g balls sufficiently narrow and a finite cover. The cap need only extend down to the lower endpoint of the f height interval.

Take a nonnegative smooth partition on this cover summing to one on the contributing cap. By the positive total (3), on a further subsequence some **fixed** subpatch k has response bounded below by δ>0. Fix its time direction m. Starting from the same f and g, translate f further into the past along −m, with g fixed. For every sufficiently large shift, both magnetic supports are outside D and the response for k is exactly zero at every fine mesh. This contradicts the moment structure of a local positive-buffer preparation on this patch. At a fixed mesh, if an ordinary future half-space observable together with g gave these responses, they would be ⟨v,P^{j+j₀}w⟩ for all integer shifts j≥0, with a positive contraction P and j₀≥1 paid by the original gap (use the full positive repeat for a diagonal). The associated finite signed spectral measure has all sufficiently high moments zero. Polynomials are dense on [0,1], hence that measure vanishes on (0,1]; the factor P^{j₀} removes its possible atom at zero. Its initial moment must therefore be zero. Already at each mesh with positive initial readout no such future half-space L² observable exists that reproduces the whole family of translated two-source tests.

There is a quantitative version for approximate preparations. Reserve a fixed physical gap h>0, smaller than the initial gap, and parameterize s by physical time distance along m. The original semigroup gives a holomorphic interpolation F(s) of the hypothetical matrix elements in Re s>−h with |F|≤M, where M is bounded by the product of the two state norms after leaving this gap. One may use the spectral powers of P, with a full transfer repeat of physical length O(a). Suppose the initial response is at least δ/2 in absolute value and the approximating values at every physical mesh shift s≥S have absolute value ≤ε, where S is fixed beyond the point at which f has left D. Cauchy's derivative bound on this tail gives a bound ε+CaM also between mesh values (increase S by a fixed small amount if necessary). In the half-plane slit along [S,∞), the harmonic measure at zero of the two sides of this slit is
$$
 \omega=\frac2\pi\arcsin\!\left(\frac h{S+h}\right).
$$
Indeed the corresponding bounded harmonic function is the real part of (2/π)arcsin((s+h)/(S+h)), zero on the vertical boundary and one on the slit. The two-constants inequality consequently gives δ/2≤M^{1−ω}(ε+CaM)^ω and hence
$$
 M\ \ge\ c_\delta\min\{\epsilon^{-\omega/(1-\omega)},\ a^{-\omega}\}.
$$
In the continuum, exact vanishing on the tail and nonzero initial response equally exclude any finite buffered OS state on the preparation side, by analyticity. This test concerns this particular cap allocation and uses a fixed pair of magnetic profiles and its time translates. The closed-boundary Ward response itself obeys the correct regional law.
