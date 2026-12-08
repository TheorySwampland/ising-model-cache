# A linearly growing discrete mass spectrum in the connected response forces Wick's law

Fix any magnetic tangent of the [original critical free state](../input/foundation.md). Choose any one of the four-ball geometries of [the connected mass test](connected-mass-response.md). Let \(S\subset[0,\infty)\) be the closed union of the supports of its signed one-leg fourth-cumulant mass measures as the four smooth probes vary. Suppose \(S\) is locally finite, possibly includes zero, and
\[
              \sup_{M\ge1}\frac{\#(S\cap[0,M])}{M}<\infty.                \tag{1}
\]
Then the full magnetic tangent is Gaussian. In particular the [original-spin stress](native-contact-stress.md) on this same subsequence has the unit translation Ward contact at every order, with arbitrary smooth overlapping magnetic sources. The covariance itself may have a continuous component in this test. The statement applies in particular if its entire regular mass spectrum satisfies (1), including a massless atom accompanied by a linearly spaced massive tower with arbitrary tempered weights. No temporal tail integrability is required. The [earlier multipole proof](sparse-mass-conservation.md) treated sublinear counting and used tail integrability to bound the interior insertions.

## Transport of a bounded mass projection

Write \(U\) for the fourth magnetic cumulant. On a separating mirror, the single-field space has its measured Källén–Lehmann mass projections \(E(J)\). For a point \(y\) strictly across the mirror, let \(u_y\) denote the reflected one-field vector. For distinct points \(z_1,z_2,z_3\) on the other side use the point vector
\[
 v_z=[\Phi(z_1)\Phi(z_2)\Phi(z_3)]-
      \sum_{i<j} K(z_i-z_j)[\Phi(z_{\{1,2,3\}\setminus\{i,j\}})] .
\]
In the subscript the singleton denotes its unique element. These are vectors at strictly buffered, mutually distinct points. Their Gram kernels are separated regular magnetic moments. They are real analytic in Hilbert norm locally, by the Gram-kernel argument in [local magnetic completeness](preparation-budget.md#completeness-for-every-fixed-open-cylinder). Work on the regular OS realization there, which accounts for the independent white pair contractions in the original Hilbert space. In the initial four balls the signed mass measure of the earlier test is precisely the smearing of \(\langle E(dm)u_y,v_z\rangle\). This follows by polynomial mass moments and determinacy with the positive reflection buffer. Thus \(\langle E(J)u_y,v_z\rangle=0\) there for each Borel \(J\subset S^c\), first weakly in the point variables and then pointwise.

The domain of one point on the negative side and three distinct points on the positive side is connected. The projection is bounded, so analyticity of the vectors propagates the equality to the entire domain, for each such \(J\). Euclidean covariance transports it to every affine separating mirror. Equivalently the mass measure of this connected one-leg matrix element is supported on \(S\) whenever that one leg is strictly exterior to the other three. This argument uses a three-point vector on one side, whose norm is a separated six-point function. It needs no bound on a middle point acting on the whole Hilbert space.

## A finite exponential type equation in a deep Wightman tube

In the metric \(k^2=k_0^2-|\boldsymbol k|^2\), form
\[
 A(s)=s^e\prod_{m\in S,\ m>0}(1-s/m^2),\qquad e=1_{\{0\in S\}} .
\]
Let \(A_N\) retain only the first \(N\) positive factors. The product converges on complex compacts. The positive majorizing product satisfies
\[
 \log\prod_{m>0}(1+r^2/m^2)
 =\int_0^\infty\frac{2r^2 N_+(u)}{u(u^2+r^2)}du\le C(1+r).
\]
Here \(N_+\) counts the positive members, with a first positive mass if any. This follows from (1) by integration by parts. The optional zero factor can be absorbed by enlarging the type. Consequently the absolute Taylor coefficients of every \(A_N(s)\) and of \(A(s)\) are bounded by \(C L^{2l}/(2l)!\) in degree \(l\), for some **finite** \(L\). Apply the positive product bound at radius \(r^2\) and optimize \(r\) at a constant times \(l\); increasing \(L\) absorbs the Stirling prefactor.

The [native OS reconstruction](analytic-mass-ward.md#wightman-reconstruction-from-the-native-hierarchy) gives tempered scalar Wightman functions in \(2+1\) dimensions, a unique vacuum, and equality on ordered Euclidean points. Subtract the three Wick products to get the ordered connected four-point function \(W^T\) and its holomorphic tube function \(\mathcal W^T\). Fix an ordering of the slots. Take a connected ordered tube where every successive imaginary difference lies far inside the forward cone, for instance with time component exceeding the spatial magnitude by \(D\) (use the consistent sign for the tube). The constant \(D\) may be taken arbitrarily large. The Fourier–Laplace representation from the spectral condition gives a polynomial bound in all real coordinates locally uniformly in the imaginary parts. Indeed the partial-sum momentum support lies in a product of forward cones; a fixed imaginary triple in the interior gives exponential damping there, and a tempered-distribution seminorm costs at most a polynomial in real translations. Wick products satisfy the same estimates. A complex coordinate polydisc of radius comparable to \(D\) about each such point still lies in the ordinary ordered tube. On its compact imaginary subranges Cauchy's estimate and the multinomial formula therefore bound
\[
 |(-\Box_i)^l\mathcal W^T|\le C(1+|\operatorname{Re}z|)^b
                      (2l)! (C_0/D)^{2l}.
\]
The geometric \(C_0\) is independent of \(D,l\); \(C,b\) can depend on the chosen imaginary part and its polydisc. Choose \(D\) large relative to \(L\). For each slot the sequence \(A_N(-\Box_i)\mathcal W^T\) converges locally holomorphically there and in tempered distributions of the real translations at each such imaginary displacement. This last conclusion uses the common polynomial majorant and the summable geometric bound. Finite exponential type works here because the imaginary time spacings can be chosen large.

The limit is zero. To see it, fix slot \(i\) and choose a real Euclidean tetrahedron of the prescribed chronological order with vertex \(i\) strictly separable from the other three. Dilate the entire tetrahedron until its chronological gaps exceed \(D\) and its reflected distance from a separating plane is larger than the exponential growth constant of \(A_N(m^2)\), with margin. These properties persist on an open Euclidean set. At these points, under Wick rotation \(-\Box_i=\Delta_i\). The value of \(A_N(\Delta_i)U\) is the integral of \(A_N(m^2)\) against the connected mass measure just resolved, using that separating plane. The measure is supported on \(S\); the truncated polynomials converge pointwise to zero there. The buffered one-field norm has measure \(G_m(2h)d\eta(m)\) at distance \(h\) from the mirror. Schwarz with the fixed three-field vector and this exponential buffer justifies convergence to zero by dominated convergence on \(S\), including the optional zero atom. The deep tube limit vanishes on an open totally real Wick slice and hence on the connected deep tube. This uses a separate tetrahedron for each slot; the resulting equation holds on the same ordered function.

At a fixed deep imaginary displacement \(b\), Fourier transformation on the real slice gives \(\widehat{\mathcal W^T_b}=e^{-b\cdot k}\widehat W^T\) locally in momentum (with the ordering sign). For compact momentum tests, the smooth multipliers \(A_N(k_i^2)\) and all derivatives converge uniformly to \(A(k_i^2)\). The preceding tempered convergence gives
\[
                      A(k_i^2)\widehat W^T=0\quad\text{locally},\qquad
                         i=1,2,3,4 .
\]
The damping factor is smooth and nonzero on each momentum compact. In particular each individual momentum transfer in the truncated four-point function is causal. A constraint on a *vacuum* one-field mass measure alone would not justify this statement about an interior transfer.

## The vacuum commutator sees only this truncated function

For the reconstructed Hermitian scalar field put
\[
      C(x,y)=(1-|\Omega\rangle\langle\Omega|)[\Phi(x),\Phi(y)]\Omega .
\]
This vector-valued distribution lies in the closed span of the vacuum and two-field vectors. Against any two-field bra it is the difference of the corresponding two truncated four-point functions with the last two fields interchanged. Indeed the vacuum subtraction removes the internal pairing, and the two cross pairings cancel in the commutator. Thus the Fourier distribution in \(x,y\) vanishes if either transferred momentum is spacelike. Density extends this support assertion to all Hilbert bras. This avoids imposing any condition on the momentum transfer of the full field at this step.

Apply the vacuum-commutator support argument of Nakanishi and Ojima, §2 of [Remarks on the Robinson–Greenberg theorem](https://academic.oup.com/ptp/article-pdf/59/1/242/5469398/59-1-242.pdf). Specifically, locality makes the commutator vanish for spacelike relative position. Its total spectral momentum \(p\) lies in the forward cone by translation covariance and the spectral condition. In the relative momentum \(q\) the two individual support restrictions give \((p+q)^2\ge0\), \((p-q)^2\ge0\), up to the immaterial factor of two. These are exactly the inputs to their support-uniqueness argument (2.2)–(2.4) for the vacuum matrix element, prior to its promotion to an operator identity. The argument eliminates every total momentum other than zero, including lightlike nonzero momentum in spacetime dimension at least three. The subtracted term has zero total momentum and causal transfers and leaves locality intact. By the uniqueness of the vacuum and the projection in the definition of \(C\), one gets \(C=0\).

The commutator with its scalar vacuum value removed now annihilates the vacuum. For compactly smeared fields it commutes with all field polynomials in a spacelike-separated open set. Their vacuum vectors are dense by Reeh–Schlieder; matrix elements against this dense set, applied also to the adjoint on the common polynomial domain, give the scalar commutator there. A local scalar field with such a commutator and the unique clustering cyclic vacuum is generalized free, as in the [Robinson–Greenberg argument](https://www.e-periodica.ch/cntmng?pid=hpa-001%3A1962%3A35%3A%3A803). Hence the truncated four-point function vanishes, and so does its Euclidean continuation at distinct points. No magnetic pair diagonal carries any original fourth cumulant, by the two crossed covariance bounds for each diagonal. The [corrected native fourth-deficit argument](finite-spectrum-rigidity.md#higher-moments-and-stress) gives Wick moments of every order with the full covariance, including any independent white component. This supplies precisely the hypothesis for the native Ward construction.

Thus on an interacting magnetic tangent, in *every* initial four-ball experiment, the closed connected mass support has a finite accumulation point or its counting function divided by the mass is unbounded. The [single-quadruple Baire selection](connected-mass-response.md#one-fixed-quadruple-sees-infinitely-many-masses) gives one choice of four nonnegative probes seeing this closed support, with a signed mass measure. This excludes a merely linear-density discrete tower as the entire connected response. It supplies no individual mass weight or nonzero connected response for the original model without the non-Gaussian hypothesis.
