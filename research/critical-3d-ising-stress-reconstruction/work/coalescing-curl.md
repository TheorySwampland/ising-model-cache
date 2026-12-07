# A single-sphere test of the interacting curl as the marked spins coalesce

Fix the original magnetic normalization d_R=χ_R/A_R and any actual magnetic moment tangent. Let F be any fixed finite product of compact smooth original bulk magnetic smearings, with supports separated from the region of insertion. Write B(x,u) for the **midpoint** parameterization of the dimensionless centered mixed moment of the [common-split tensor](split-conservation.md): its two marked positions are p=x−u/2 and q=x+u/2. At nonzero split this smooth function and its derivatives have the native approximation in that note and the [higher difference analysis](shear-correlation.md). The coefficient of the common tensor is denoted by c. We average over relative displacement u in three Euclidean dimensions. Every tensor derivative with respect to the center continues to act on the entire marked pair.

Define the symmetric traceless angular moment
$$
 Q_{ij}(x,b)=\int_{S^2}(n_i n_j-\delta_{ij}/3)\, B(x,bn)\frac{d\Omega(n)}{4\pi}.
$$
For all multiindices α and small b the original interacting model gives
$$
 |\partial_x^\alpha Q_{ij}(x,b)|\le C_{F,\alpha}\, b .                 \tag{1}
$$
This holds in every fixed magnetic order. In particular it retains both the crossed pairings and the connected remainder for two exterior sources. The order-one bound without angular cancellation would lose a full power in the smoothed curl below.

## A directional estimate from the original spin law

Before taking the tangent, center derivatives can be taken by translating all smooth external profiles together while keeping the lattice displacements fixed. At any fixed derivative order this introduces only a finite sum of smooth magnetic source products. The dimensionless centered moment is bounded uniformly even at small mutual split: the two-crossing current estimate for Cov(σ_pσ_q,F) uses both local spin labels on lines to bulk magnetic legs, at cost O_F(d_R²). This follows from the same switching and pairing proof as [the even factor bound](tangential-face.md); here the two-spin monomial consumes its entire local footprint on the two crossings, so there is no constant proportional to the separation of p and q. Odd total parity gives zero. The same bound holds for center derivatives. At coincident lattice marks the centered expression vanishes identically.

Keep an anchor y fixed and let θ be a coordinate-site or face-diagonal lattice reflection through it. We claim
$$
 |\langle\sigma_y(\sigma_v-\sigma_{\theta v})F\rangle|
 \le C_F d_R^2\,a|v-\theta v|
$$
for bounded physical displacements of the marks and supports. The vacuum subtraction is zero in this difference by reflection symmetry of G. For two smooth sources the assertion also follows directly from the [one-reflection inequality](vacuum-response.md) and the native first difference of G in the annulus of the distant sources. For general order it is helpful to preserve the smoothness of the magnetic tests in the folded representation.

Fold in the plane through y as in that inequality. On each strict-plus half orbit put s_z=(σ_z+σ_{θz})/2, t_z=(σ_z−σ_{θz})/2, and on the plane put s_z=σ_z. Given the s-occupied sites, the s and t signs are independent ferromagnets on their respective induced graphs, at zero external field. Their occupied-set law is associated as proved in the cited one-reflection calculation. Work in symmetric finite boxes then exhaust; constants below concern the original infinite zero-field correlations. In a source X_a(f), the s coefficients on bulk orbits are f(az)+f(aθz) and the t coefficients are f(az)−f(aθz). On plane sites only the original s weight occurs. Expand every test into its two parts. To bound absolute values, take absolute values of each weight before forming the conditional sign expectations. If v is not on the selected plus side, exchange it with its reflection and retain the absolute value. In each surviving term there are an odd number of s tests accompanying σ_y and an odd number of t tests accompanying t_v. The corresponding conditional moments P and Q are nonnegative: they are positive sums of even spin moments. By GKS and the zero convention at absent sites, P increases with the s-occupied subset and Q decreases. Thus E[PQ]≤E[P]E[Q]. Expand finite spin sums before applying this argument; no monotonicity of signed source profiles is required.

E[P] is bounded by C_F d_R by the original even-moment pairing bound: each absolute folded s test is an original smear of bounded compact weights, and the one fixed spin pairs with such a smear. For E[Q], an absolute folded t test is exactly an original magnetic smear whose weights on each strict-plus orbit are |f(az)−f(aθz)|/2 and their negatives on the reflected sites, with zero on the plane. This odd extension is uniformly Lipschitz in physical coordinates, since the unsigned difference vanishes at the mirror and the original profile is smooth. Its support is compact uniformly over the anchors under consideration. Thus E[Q] is half the difference between a product of these smears tested with σ_v and with σ_{θv}. By stationarity move the entire difference onto the translated smooth/Lipschitz weights, telescoping one profile at a time. The absolute Wick bound for one pinned spin, with the changed profile bounded by C a|v−θv|, gives |E[Q]|≤C_F d_R a|v−θv|. This proves the claim. The conditional terms and their absolute extensions can be passed from finite boxes to the translation-invariant free state before using stationarity in this last step. Fixed finite magnetic order keeps the number of terms bounded independently of scale.

Each signed coordinate permutation is a product of a bounded number of these site reflections. Consequently changing the direction of a split by any element of the cubic group changes the *anchored* normalized moment by at most C_F b. Replacing an anchored by a midpoint comparison shifts the anchor by O(b); the uniform center derivative bound proved above pays that change. The same reasoning applies after differentiating the center by translating the source profiles. These estimates pass to every fixed nonzero continuum split. Cubic group averaging sends n_i n_j−δ_{ij}/3 to zero, for every n: the signed reflections remove off-diagonals and the coordinate permutations equalize the three diagonals. Subtract the cubic average of B in the spherical integral to obtain (1). This uses only lattice symmetries, not continuum rotation invariance of the magnetic higher moments. It can also be implemented before the limit by rounding the components of bn/(2a) symmetrically and using the two opposite lattice offsets about a common center. The directional estimate then costs C_F(b+a), with the center derivatives understood through the test profiles.

## Exact curl and a positive average over true splits

In midpoint coordinates the curl of the tensor divergence for relative displacement u is
$$
 C_{\rho\nu}(x,u)=-c\sum_\kappa
 (\partial_{x^\rho}\partial_{x^\kappa}\partial_{u^\nu}\partial_{u^\kappa}
 -\partial_{x^\nu}\partial_{x^\kappa}\partial_{u^\rho}\partial_{u^\kappa})B(x,u).
$$
Indeed ∂_p=(1/2)∂_x−∂_u and ∂_q=(1/2)∂_x+∂_u in the exact curl formula for the common split. Only the traceless relative Hessian remains; an isotropic Hessian drops out after the two center derivatives. All allowed scalar additions to the tensor also have zero curl.

For an angularly uniform shell of radius b put L=∂_b²+5b^{-1}∂_b+3b^{-2}. The traceless part of the averaged relative Hessian is exactly L Q_{ij}(x,b). To check it, test against any compact smooth radial density η(|u|) on an annulus. Integrating by parts twice in u moves the Hessian onto η, giving the spherical moment tested against b²(η''−η'/b). The radial adjoint after division by b² is L. Since B is smooth at b>0 this is an equality there.

There is a simple positive, compact split average with no relative derivative of B to estimate. Take a probability density on the entire relative ball,
$$
 \eta_b(u)=\frac{15}{8\pi b^3}(1-|u|^2/b^2)_+ .
$$
The interior Hessian of this radial parabola is scalar. The jump of its radial derivative contributes only at the outer sphere to its traceless Hessian. Therefore
$$
 \boxed{\displaystyle
 \int\eta_b(u) C_{\rho\nu}(x,u)\,d^3u
 =-\frac{15c}{b^2}\sum_\kappa
 \big[\partial_{x^\rho}\partial_{x^\kappa}Q_{\nu\kappa}(x,b)
      -\partial_{x^\nu}\partial_{x^\kappa}Q_{\rho\kappa}(x,b)\big].}    \tag{2}
$$
The coefficient follows from 4πb² times the radial jump 2/b times 15/(8πb³). The right side uses the undifferentiated native spin-pair response on a *single sphere*. Center derivatives are equivalent to derivatives of the smooth external sources or, after center smearing, derivatives of the mask. Thus (2) is a signed original-weight estimator even at higher magnetic order. In particular |∫η_b C|≤C_F/b by (1).

To justify the ball average as an integral of actual shell averages, including small nonzero splits, one may first omit an inner ball then remove the cutoff. For a fixed number of center derivatives the same high relative difference bounds as in [the separated transfer analysis](shear-correlation.md) give |∂_b^m Q|≤C_m b^{−m−3}. Cover the sphere by good-direction cones: choose a coordinate w of largest projection, and add or subtract each other axis to w with the sign preserving that projection. These three good vectors form a unimodular basis. Center derivatives act only on the smooth external profiles. On a dyadic annulus scale its radius to one, use (1) as the amplitude bound, and the preceding m-th derivative bound. The elementary interpolation inequality for derivatives of order j=1,2 on an interior interval gives
$$
 |\partial_b^j Q|\le C_m b^{1-j-4j/m};
$$
for example estimate the j-th derivative by an m-th order finite-difference formula of step b^{4/m} in the rescaled variable and its Taylor remainder. It follows that the **angularly averaged** curl is O_{F,ε}(b^{-1−ε}) at shell radius b for every ε>0. In particular it is integrable with the radial volume density near zero, and the radial boundary terms vanish by the same bounds. This proves (2) also in the iterated angular-then-radial sense. It makes no absolute angular bound on a pointwise fourth derivative of the original magnetic moments at the collision.

The outstanding scalar-independent estimate for this averaged conservation test now has a specific size: the signed center-derivative combination in (2) must be o(b²) in the tested distributions to give vanishing curl. Its full original bound here is O(b). The two crossed pairings, when their exterior convolutions are smooth, have Q=O(b²) by midpoint exchange and Taylor expansion. Any term between these two scales therefore belongs to the connected four-spin response in that case. Neither (1) nor (2) supplies the missing power or proves the flux normalization on a closed surface.

## A native local compactness consequence, including coincident smooth sources

The directional and angular estimates above also hold when a smooth magnetic probe meets the marked center or either marked spin. For clarity, the direct pointwise four-spin argument using a distant two-point derivative is not needed here. In the all-order folded proof, every s or t smear is bounded by an original compact profile and every odd extension of the absolute difference is Lipschitz. These properties are uniform for centers in a compact set and use no positive distance between the source and the marked points. Repeated sites in the finite source sums are allowed in conditional Griffiths and original Wick pairings. In the separate undifferentiated bound for Cov(σ_pσ_q,F), if a local and a bulk label coincide in the switching bound one may choose the equal endpoint as a crossed pair with G(0)=1. The remaining original labelled product still has odd group sizes after removing the two chosen labels, enforcing a second crossing in every Wick pairing. If p=q the covariance vanishes. Thus the uniform O(d_R²) bound for the centered moment and all center derivatives persists at crossings. Its constants need only the absolute source row bounds. This gives (1) also for arbitrary fixed smooth bulk source products.

Here is an explicit single-mesh realization without a continuum-rotation assumption or an implicit choice of angular lattice directions. For a center at the integer site y and n∈S² let
$$
 v_i(n)=\operatorname{sgn}(n_i)\left\lfloor b|n_i|/(2a)+1/2\right\rfloor .
$$
This rule commutes with every signed coordinate permutation, including at ties. Put W_{ij}(n)=n_i n_j−δ_{ij}/3, and define the genuine scalar spin observable
$$
 B^{a,b}_{ij}(y)=\frac1{b d_R^2}
   \int_{S^2} W_{ij}(n)
     [\sigma_{y-v(n)}\sigma_{y+v(n)}-G(2v(n))]\,\frac{d\Omega(n)}{4\pi}.
$$
The integral is a finite weighted sum at each mesh, supported in a physical ball of radius b/2+O(a). Its scalar subtraction integrates to zero exactly by cubic invariance, though writing it exposes the centered bounds. In comparing the orientations v and gv, first use the common anchor y−v and compare displacements 2v and 2gv by a sequence of site reflections through that anchor. Then translate the whole second pair by v−gv to return its midpoint to y. Moving this translation onto the smooth sources in the centered bound costs O_F(a|v−gv|) after division by d_R². These two steps cost at most C_F(b+a) for the undivided spherical moment, uniformly in the direction. At fixed b the rounding therefore converges to the stated tangent spherical moment by off-diagonal two-mark convergence; for b shrinking jointly with a this proof establishes the bound directly, without any rate for that convergence.

More quantitatively fix compact supports for all magnetic tests and restrict y to a fixed physical compact set. For each multiindex α there is a uniform estimate
$$
 \left|\partial_x^\alpha
   \left\langle B^{a,b}_{ij}(x)\prod_{j'=1}^n X_a(f_{j'})\right\rangle
 \right|\le C_{\alpha,n,K}(1+a/b)
       \prod_{j'=1}^n\|f_{j'}\|_{C^{|\alpha|+1}} .
$$
Here x runs over the smooth extension obtained by fixing the integer-centered pattern and translating all external profiles simultaneously; it agrees with the lattice expectation at x=ay. In a center derivative the original smooth source profiles are differentiated *before* folding, so no high derivative of an absolute-value extension is being estimated. The one extra derivative in the seminorm pays its Lipschitz cost. The same proof gives multilinear continuity when one source is replaced by its difference from a comparator.

Take any magnetic moment-convergent sequence and, for example, any chosen physical radii b_R→0 with b_R≥a (one may impose b_R/a→∞ to resolve the sphere). These original local rank-two observables are precompact in the topology of mixed distributions having **one** such insertion and any fixed smooth magnetic order, even with all source supports overlapping. Explicitly pair the center against a compact test h by a³∑_y h(ay). The displayed estimate with α=0 gives a bound C‖h‖∞∏‖f_j‖_{C¹} on compact support classes. By diagonal extraction on countable dense smooth tests and then this multilinear estimate, there is one further subsequence common to every component, finite magnetic order and compact test. The same extraction with the center derivative estimates (or integration by parts and uniform equicontinuity) gives local smooth convergence in the center for fixed smeared exterior legs. The resulting mixed distributions also act on arbitrary joint smooth compact tests: on a slightly larger product box, use the rapidly decaying Fourier expansion of the joint test times fixed smooth coordinate cutoffs, with the displayed product seminorm bounds. No original magnetic moments are altered by the further extraction. A nonzero field, its identification with stress, uniqueness on the full input subsequence, and tightness for products of two such insertions are not consequences of this compactness. Identifying a native simultaneous limit with a separately chosen continuum lim_{b→0}Q/b, when such a limit is selected, requires taking b down sufficiently slowly to pay the fixed-b approximation after division by b.

Finally (2) also has a direct distributional justification at u=0 on these overlapping magnetic tests. Treat the uniformly bounded centered B as a locally integrable function of u, with the same property after center derivatives. Cut the radial test smoothly to zero in |u|<ε and restore it outside 2ε. In the integration by parts with two relative derivatives, terms differentiating this inner cutoff have integral O_b(ε) or smaller by the O(ε³) volume of its support and its O(ε^{-2}) second-derivative cost. Thus no collision-supported addition appears from that cutoff for this prescribed bounded-function extension. Smoothing the outer corner of the radial parabola gives its ordinary surface distribution at |u|=b, where the full mixed functions are smooth. This confirms the single-sphere estimator at crossings without assuming uniform pointwise convergence of unsmeared magnetic correlations on the relative diagonal.
