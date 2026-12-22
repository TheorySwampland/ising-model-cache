# Angular decay of a pair of coalescing spins on a Euclidean magnetic tangent

Fix an actual Euclidean-invariant magnetic tangent with contact-free covariance $K(|x|)$, a nonzero Yukawa mixture. The [critical Ising selector](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md) provides such a subsequence with $K(r)\le C r^{-3/2}$ at small $r$. Full Euclidean invariance of the **magnetic moments** is used here. Let $B_F(x,bn)$ denote the centered two-marked-spin moment at $x\pm bn/2$ with a smooth external magnetic product $F$, as in [the sphere curl calculation](coalescing-curl.md). For this note suppose the center region is separated from the convex hull of the external supports by a plane with a fixed positive gap. Either half-space orientation works; by localization one can also use different separating planes on different test boxes. In particular two small smooth sources at fixed distances from $x$ in nonparallel directions are admissible. The probes remain fixed during coalescence.

On such test boxes, for all fixed center-derivative orders, the angular harmonics of **degree four and higher together** contribute at most
\[
 C_F b^{9/2}K(2b)=O_F(b^3)
 \tag{1}
\]
uniformly on the relative sphere. The quadrupole itself is bounded by $C_F b^{5/2}K(2b)$. Both assertions include every connected magnetic contribution. They follow from a positive spectral estimate at the *finite* split, without scale or conformal invariance or an OPE. The application to the original Ward-normalized curl is at the end.

## A positive spectral measure for an angular moment

Work first in the time direction of the separation. For even integer $l\ge2$, $N=(1,i,0)$ and the unit sphere with rotation-invariant probability measure, write
\[
 A_N(x)=\int_{S^2}(N\cdot n)^l\,\Phi(x-bn/2)\Phi(x+bn/2)\,dn.
\]
These are separated Euclidean moment insertions. For example, with the whole sphere in the strict positive half-space, mollify each marked spin on a much smaller ball, form the products and angular integral, then take the limit in the polynomial OS space. In the squared norm and cross norms all four sites are separated uniformly, including the two sites in each pair. Separated-moment continuity identifies the limit. The angular integrals themselves are limits of finite sums. Reflected conjugation sends $N$ to $-N$ and thus retains this even insertion. The vacuum mean vanishes by angular integration against the constant $K(b)$. No same-time norm of the unreflected product is needed.

For time difference $t>b$, let $G_N(t,z)$ be the two-insertion kernel ($z\in\mathbb R^2$). It is the Laplace–Fourier transform
\[
 G_N(t,z)=\int e^{-tE+i z\cdot p}\,d\mu_N(E,p)
 \tag{2}
\]
with a positive measure supported on $E\ge|p|$, finite after damping by $e^{-tE}$ for each $t>b$. Indeed the two insertions at positive and reflected times $\pm t_0/2$, $t_0>b$, give a single OS vector. Its translation spectral measure gives (2) after multiplication by $e^{t_0E}$; changing $t_0$ gives consistent measures by the semigroup law. The [polynomial spectral cone](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/polynomial-round-cone.md) applies to the limiting vectors as well. This is a separated Euclidean two-point measure, which need not be tempered without the damping.

For $X=(t,z)$, $|X|>b$, rotation invariance gives
\[
 G_N(X)=(N\cdot X)^{2l} H_b(|X|) .
 \tag{3}
\]
In fact before restricting to $N^2=0$ this is the contraction of a covariant tensor with $2l$ copies of the same vector. At a fixed real $X$, invariance under rotations around $X$ makes it a polynomial in $N\cdot X$ and $N^2$ (with radial coefficients); its degree is $2l$. All terms containing $N^2$ vanish. The identity uses only the exterior $|X|>b$ where the underlying four-point correlations are evaluated off their collision sets. The bound from the original ferromagnetic covariance inequality for two spin pairs and the Lebowitz inequality is
\[
 0\le G_N(3b,0)\le 2K(2b)^2 .                                      \tag{4}
\]
For each pair of directions first subtract the internal pairing $K(b)^2$, whose weighted integral is zero. The remainder before angular weights is nonnegative and at most the two crossed pairings; their distances are at least $2b$. Also $|N\cdot n|\le1$. The lower bound in (4) is reflection positivity after performing the angular integrals. This gives a constant independent of $l$.

Here is a derivation of the shell weights in (2) without applying point-field Lorentz covariance to the extended observable. Write $L_{ab}=X_a\partial_b-X_b\partial_a$. On $t>b$ equation (3) implies $L_{01}G_N=2li\,G_N$ and $(L_{02}+iL_{12})G_N=0$. Applying the generators to the exponential in (2) and using uniqueness of the transform yields the following weak equations for compact smooth momentum tests $f$:
\[
 \int (p_1\partial_E+E\partial_{p_1})f\,d\mu_N=-2l\int f\,d\mu_N,
 \qquad
 \int [p_2(\partial_E-\partial_{p_1})+(E+p_1)\partial_{p_2}]f\,d\mu_N=0 .
 \tag{5}
\]
For uniqueness, the difference of the two sides is a first derivative of polynomially weighted exponentially dampable measures. Its transform vanishes for real $t>b$ and every real $z$; continuing $t$ to a complex right half-plane and taking the ordinary Fourier transform after fixed exponential damping gives a zero distribution. All differentiations can be made at a strict time margin.

Put $u=E+p_1$, $v=p_2$, and $s=E^2-|p|^2$. Where $u>0$, (5) becomes the equations for $u\partial_u$ and $u\partial_v$ at fixed $s$. In these coordinates $u^{1-2l}\,d\mu_N$ has vanishing distributional derivatives in $u,v$: substitute $u^{-2l}f$ in the first equation and use the second for the $v$ derivative. It therefore equals $du\,dv\,d\lambda_b(s)$ for a positive locally finite measure on $s\ge0$. This includes $s=0$ as a possible atom. There is no separate measure on the exceptional ray $u=0$. To see this, take the whole finite angular multiplet at fixed $l$, use an orthonormal basis of degree-$l$ weights, and take the trace of its positive OS spectral matrix after fixed time damping. Spatial rotations about the time axis preserve that finite measure. A single nonzero null ray has zero trace measure, hence zero $\mu_N$ measure there. The possible atom at $E=p=0$ also vanishes, since $G_N(t,0)\le2K(t-b)^2\to0$ as $t\to\infty$. Thus the coordinates above suffice for the whole norm.

Changing back at fixed $s$, $du/u=dp_1/E$ off the exceptional ray. In particular
\[
 G_N(t,0)=\int d\lambda_b(s)\int_{\mathbb R^2}
       e^{-tE}(E+p_1)^{2l}\frac{d^2p}{E},\qquad E=\sqrt{s+|p|^2}.
 \tag{6}
\]
For each mass shell, after angular integration and rescaling $z=tE$ the inner integral times $t^{2l+1}$ is an integral over $z\ge t\sqrt s$ of $e^{-z}$ times the angular average of $(z+\sqrt{z^2-t^2s}\cos\varphi)^{2l}$. In its binomial expansion only even powers of the cosine survive and all coefficients are nonnegative. The integrand and the domain both decrease when $t$ increases. Hence
\[
  G_N(T,0)\le(t/T)^{2l+1}G_N(t,0),\qquad b<t\le T.                \tag{7}
\]
In particular an OS buffer of size $T/2$ gives $\|[A_N]\|\le\sqrt2(3b/T)^{l+1/2} K(2b)$ when $T\ge3b$. Rotating $N$ about the time axis gives the same estimate. The mass measure can depend on $b,l$ and the tangent. This proof does not require the spectral weights of different split radii to be comparable.

## From the norm to a full directional error

All the normalized spherical harmonics $Y_{lm}$ (orthonormal for $d\Omega$) can be obtained from the spatial angular Fourier coefficients of $(N_\varphi\cdot n)^l$, where $N_\varphi=(1,i\cos\varphi,i\sin\varphi)$. The coefficient in front of $Y_{lm}$ has magnitude
\[
 |c_{lm}|=\sqrt{4\pi/(2l+1)}\,\frac{l!}{\sqrt{(l-m)!(l+m)!}}
 \ \ge\sqrt{4\pi/(2l+1)}\,2^{-l} .
\]
Indeed $N_\varphi^2=0$ makes the homogeneous polynomial harmonic; fixing its azimuthal angular momentum fixes the harmonic up to a constant. Comparing the order $|m|$ Taylor coefficient at the north pole of the binomial and associated Legendre polynomial gives the formula. Thus (4)–(7), the triangle inequality, and OS Schwarz against an arbitrary fixed buffered magnetic word bound each degree-$l$ coefficient of $B_F$ by $C_F\sqrt{2l+1}\,2^l(3b/T)^{l+1/2}K(2b)$; the choice of normalized angular measure costs only an absolute factor. Each $|Y_{lm}|\le\sqrt{(2l+1)/(4\pi)}$. Summing the resulting geometric series with polynomial prefactors for $l\ge4$ proves (1) uniformly for $b<T/12$ (or any smaller fixed fraction). The function of $n$ is continuous at fixed nonzero $b$, so its uniformly convergent harmonic reconstruction agrees at every direction, not merely almost everywhere. Midpoint exchange kills odd degrees exactly. Center derivatives on the exterior response can be moved onto all smooth external profiles by stationarity. Their norms and the separation margin remain bounded on the fixed test boxes. The estimates are therefore valid after taking the center derivatives in the curl as well.

More generally the angular tail starting at any fixed even $L\ge2$ costs $C_{F,L,T} b^{L+1/2}K(2b)$. In particular the degree-two angular response is $O_F(b^{5/2}K(2b))$ on every such Euclidean tangent. In terms of the upper susceptibility growth exponent $\rho=\limsup\log\chi_R/\log R$, when $3/2\le\rho<2$ choose $\alpha_* =\rho$ and $\rho<\beta<2$ in (10)–(17) of the linked selector. Its small-distance covariance is $O(r^{\rho-3})$, and its integrable radial tail supplies full Euclidean invariance. If needed for the point-insertion lemma choose a slightly larger exponent than $3-\rho$ in its upper bound, still below 2. On this actual subsequence degree two is $O_F(b^{\rho-1/2})$, strictly $o(b)$ if $\rho>3/2$. At $\rho=3/2$ the assertion is $O(b)$, now also a buffered OS norm bound. At $\rho=2$ the existing selector already gives a Coulomb Gaussian tangent, on which the Wick calculation directly gives the stronger $O_F(b^2)$ degree-two result. The unconditional $O_F(b^3)$ tail in (1) holds on an actual Euclidean subsequence in either case. No value of the unknown Ising exponent is used to claim it.

## A finite directional measurement at Ward precision

Let $B(n)=B_F(x,bn)$ and write its degree-two component as $S_{ij} n_i n_j$ with $S$ symmetric traceless. The normalized spherical quadrupole $Q_{ij}=\int (n_i n_j-\delta_{ij}/3)B(n)\,d\Omega/(4\pi)$ equals $2S_{ij}/15$. For axial unit directions $e_i$ and $d_{ij}^\pm=(e_i\pm e_j)/\sqrt2$ put
\[
 Q^{\rm dir}_{ii}=\frac{2}{15}\left[B(e_i)-\frac13\sum_k B(e_k)\right],\qquad
 Q^{\rm dir}_{ij}=\frac1{15}\,[B(d_{ij}^+)-B(d_{ij}^-)],\quad i\ne j.
 \tag{8}
\]
These assignments reconstruct every quadratic harmonic exactly and cancel the scalar at that center. Equation (1) gives $|\partial_x^\alpha (Q^{\rm dir}-Q)|\le C_{F,\alpha} b^{9/2}K(2b)$. Thus for the [positive ball average of the canonical stress](coalescing-curl.md), its divergence curl on these fixed interacting probes is
\[
 -\frac{15c}{b^2}\big(\partial_\rho\partial_j Q^{\rm dir}_{\nu j}
             -\partial_\nu\partial_j Q^{\rm dir}_{\rho j}\big)+O_F(b).
 \tag{9}
\]
All readouts are full, signed, original two-marked magnetic moments. To implement (8) on the lattice round the two opposite offsets at each common physical radius, test the marked centers by a compact mask, and first take the original magnetic subsequence with $b>0$ fixed. Separated moment convergence identifies all of these finitely many samples. A common sufficiently slow $b\downarrow0$ along that subsequence implements the same limits, paying the division by $b^2$; no required rate of microscopic convergence is implicit. Center derivatives are paid by the smooth probes or the mask. In particular, differences between direction stencils that agree on constants and all degree-two harmonics, with uniformly bounded total variation of their weights, have vanishing Ward-normalized responses under these hypotheses. This removes their entire higher-angular connected contribution.

The spin-two part itself can still exceed order $b^2$. Equation (9) retains its diagonal and off-diagonal components with their fixed relative coefficient. A proof of conservation needs their signed double center derivative to be $o(b^2)$ and the closed-region normalization to hold. The angular estimate does not assert either condition, or give a norm for the full stress at coincident insertion points.

## Two magnetic sources in arbitrary separated geometry

For exactly two magnetic sources there is a way to include configurations with the midpoint on the line segment between the sources. On each compact set of mutually distinct macroscopic triples $(x,y,z)$, the full tail in (1), and the error in (8), are
\[
 O\big(b^{3}(1+|\log b|)^{12}\big)                                      \tag{10}
\]
on the selected Euclidean sequence with $K(r)\le C r^{-3/2}$. In particular the error is still $o(b^2)$ on two fixed, mutually separated magnetic supports in **any** orientation with respect to a disjoint compact center support. Purely geometric separation of the three supports is enough. Center derivatives in the tested curl can be moved to the smooth center mask. More generally for a bounded angular signed measure killing all harmonics of degrees less than $L$ (only even degrees occur), the bound is $C_L b^{L+1/2}K(2b)(1+|\log b|)^{2(L+2)}$ for fixed even $L\ge2$. The measures representing evaluation minus its degree-$<L$ spherical harmonic reconstruction have bounded total variation for fixed $L$, uniformly in the evaluation direction.

Here are the details for the passage through the coplanar time arrangement. At each triple take a real unit vector $w$ perpendicular to $y-x$ and $z-x$, allowing any perpendicular choice when they are collinear. Translate both individual magnetic probes by $\tau w$ and keep the split centered at $x$. Let $D_b(\tau)$ be the chosen angular remainder for these two point probes. For $0<|\tau|\le\delta$ a mirror perpendicular to $w$ separates both probes from the marked pair whenever $|\tau|>b$. The reflected norm of the two probes at mirror distance $|\tau|/2$ is at most $C(1+K(|\tau|))$ by the native four-point pairing bound, since their mutual distance is fixed away from zero. The sum following (7) gives for $12b<|\tau|\le\delta$
\[
 |D_b(\tau)|\le C_L b^{L+1/2}K(2b)|\tau|^{-(L+2)}.                  \tag{11}
\]
The extra power $3/2$ here is just the uniform small-distance covariance envelope on the two exterior legs. This estimate also applies to a bounded angular measure as described above.

Uniformly in the triple, in $w$ and at small $b$, $D_b$ is holomorphic in a fixed complex neighborhood of $[-\delta,\delta]$, with bound $C(1+K(b))$. For completeness group the two marked spins into one rigidly translated cluster, and take the two exterior spins as the other two clusters. Choose three independent unit normals such that the three projections of the cluster centers in each normal have pairwise gaps bounded below, and the normals have a bounded inverse basis matrix. This is possible at each distinct triple by avoiding the orthogonality circles; a finite cover of the compact triple set gives uniform constants. Arbitrary normals are available by Euclidean symmetry. In each normal take the two nested upper cuts in its ordering and the common translation. Their nine directions form coordinates on the translations of the three cluster centers, with uniform inverse bounds. Small real changes in these coordinates preserve the cuts. A translation of a cut passes through a strictly empty transfer gap and is holomorphic with a fixed disk and bound from the two reflected group norms. In those norms the only small distances are the two internal marked-spin pairs (one in each reflected copy of the group that contains this cluster), each at distance $b$. The square root and the Ising pairing bound cost at most $C(1+K(b))$ in total. All remaining distances have a uniform lower bound. Centered vacuum subtraction obeys the same bound. This remains uniform in split direction. The [separate-to-joint Chebyshev argument for separated magnetic moments](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md) now applies in these cluster-translation coordinates: pure-direction contour estimates bound a tensor coefficient by $C(1+K(b))q^{-\max_j k_j}$ for a fixed $q>1$, giving a common smaller complex neighborhood in all the coordinates. Restrict there to the bounded direction moving both exterior centers. Shrink $\delta$ uniformly and integrate against the angular measure. This proves the claimed holomorphic bound without differentiating across the small separation of the marked spins.

On $[-\delta,\delta]$ truncate the scalar Chebyshev expansion of $D_b$ at degree $N=\lceil C_L(1+|\log b|)\rceil$. The uniform holomorphic neighborhood makes the error $O((1+K(b))e^{-cN})$, which can be made $O(b^{L+1/2}K(2b))$ on the selected tangent (nonzero Yukawa mass on some bounded mass interval supplies $K(2b)\gtrsim b^{-1}$). Call the polynomial $P$, set $M=\sup|P|$ on the interval and $h=\delta/(8N^2)$. The polynomial Markov inequality bounds $\|P'\|_\infty\le 2 N^2 M/\delta$, allowing complex coefficients by real and imaginary parts. Every point of $[-h,h]$ lies within $h$ of one of its endpoints. Hence $M\le 2\sup_{h\le|\tau|\le\delta}|P(\tau)|$. For small $b$, $h>12b$, so applying (11) costs at most $C_L (1+|\log b|)^{2(L+2)}$. Evaluating at zero proves (10) and its higher-harmonic version. The same proof at $L=2$ bounds the quadrupole in arbitrary separated two-source geometry by $C b^{5/2}K(2b)(1+|\log b|)^8$. The logarithmic loss leaves the strict $o(b)$ gain when $\rho>3/2$ on the indicated branch. Integrating the point bounds gives the stated result on compact separated smooth tests, including a center mask differentiated for the curl. On intersecting supports the previously obtained [all-order, all-overlap bound](coalescing-curl.md) still applies.

## A degree-six quadrature beyond the selected ultraviolet envelope

On any Euclidean magnetic tangent with even a possible covariance contact $c_0\delta$, the separated proof of (2)–(7) uses only the regular Yukawa part $K$: no two distinct magnetic sites on those separated tests collide. If $K=0$, all these separated moments vanish by magnetic pairing domination. Otherwise $K$ is radially decreasing and locally integrable, hence $K(b)=o(b^{-3})$. The degree-six-and-higher angular tail on a fixed buffered test is $O(b^{13/2}K(2b))=o(b^{7/2})$. The two-source continuation argument for disjoint compact supports still applies: replace $K(h)\le C h^{-3/2}$ by $C h^{-3}$ in (11) and retain the logarithmic cut of the small interval. The resulting logarithmic loss leaves this error $o(b^2)$ in every separated two-source geometry.

Consequently a finite positive spherical quadrature exact on polynomials of degree six reconstructs $Q$ to $o(b^2)$ even here. For example use four Gauss–Legendre ordinates in $n_0=\cos\theta$ with normalized weights and eight equally spaced azimuths: the latter kill every nonconstant Fourier mode of a polynomial of degree at most six, and the surviving azimuthal averages are polynomials of degree at most six in $n_0$. Multiplying the weight $n_i n_j-\delta_{ij}/3$ by any degree-zero, two or four harmonic therefore gives its exact integral on this rule. All other harmonics are bounded by the tail just estimated. The coalescing curl is thus measured up to $o(1)$ by these finitely many same-radius spin directions at the order of limits of (8). This extends to every tangent known to be Euclidean, including the [integrable noncontact tail branch](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-rotation-extension.md). The cheaper axial and face-diagonal formula (8) uses the sharper ultraviolet envelope.
