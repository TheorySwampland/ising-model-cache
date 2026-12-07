# Products of principal tangential momenta on intersecting planes

Use the original critical Gibbs law with the [single magnetic window](../input/foundation.md). Choose a common coordinate direction \(z\) along the planes. In the perpendicular \(x,y\) plane choose any fixed finite list of cuts \(x=s\) or \(y=t\), distinct within each family. Take their lattice approximations between adjacent rows, tending to the indicated positions. Let \(D_j\) be the future half-plane for cut \(j\), extended through the \(z\) direction. At a crossing, both cut operators act on the *same* original sample. For \(F=(f_1,\ldots,f_n)\) use unmodified smooth compact magnetic profiles and the actual limiting moment \(M_X\) on any magnetically convergent sequence.

On a finite rectangular base with free sides and an odd periodic \(z\) circle of length \(L\) in sites, let \(U_j\) denote the unitary for a one-row translation in \(z\) of the complete section perpendicular to cut \(j\). Orient it so an inserted power \(h\) advances the future magnetic reads by \(h\) sites. Insert the skew principal logarithm \(a^{-1}\log U_j\) alongside one row transfer by its ordinary entrywise ratio to the undeformed transfer. This is an even spin function of the two adjacent rows. Take the product of these spin functions over the cuts. In particular the two rows of one insertion can intersect the two rows of another insertion. Exhaust the longitudinal circle first, then the free rectangular base at each mesh.

The resulting joint reading exists, and its continuum limit is
\[
 \boxed{\displaystyle
 \sum_{\nu:J\to[n]} M_X\!\left(
   \bigotimes_{i=1}^n
   1_{\cap_{j:\nu(j)=i}D_j}\,
   (-\partial_z)^{|\nu^{-1}(i)|} f_i\right).}                   \tag{1}
\]
The empty intersection means all of space. Multiplication by \((-i)^{|J|}\) gives the self-adjoint momentum convention. Equation (1) is also the full mixed derivative of the bounded-displacement continuum shear experiment, which has derivatives of all orders on these probes. There is no white intersection term in these components. In the [independent magnetic splitting](gibbs-contact-flux.md), each white Wick pair has constant inner product under every finite shear. White spectators can therefore be contracted before taking any derivatives. This differs from the [two normal gaps](transverse-gap-contact.md), for which a single white pair can contribute on the intersection line.

## Exact product of the lattice spin insertions

Write a site as \((u,z)\) with \(u\) in the rectangular base. Given an integer-valued height \(H(u)\), the map \((u,z)\mapsto(u,z+H(u))\) is a permutation. Under its spin copy the Gibbs density changes only on base bonds. The log of its Radon–Nikodym derivative \(\rho_H\) is
\[
 \beta_c\sum_{\{u,v\}}\sum_z
   [\sigma_{u,z}\sigma_{v,z+H(u)-H(v)}
                  -\sigma_{u,z}\sigma_{v,z}],
\]
using either orientation of each base bond. For the joint height \(H=\sum_j h_j1_{D_j}\), every base bond crosses at most one cut. Hence, configuration by configuration,
\[
               \rho_H=\prod_j \rho_{h_j1_{D_j}} .                \tag{2}
\]
At one cut the latter density is exactly the row ratio for \(U_j^{h_j}\): the transverse energy of a complete section is invariant under its periodic translation, while the normal bonds are reconnected as in the display. Formula (2) survives transverse intersections even though nearby factors can share spins. By multilinearity, a product of arbitrary finite Fourier polynomials of the individual unitaries thus reads their joint coefficients against the *ordinary* word with its finitely shifted sites. There are no separately sampled seam configurations.

## Thermodynamic meaning of the principal branches

Let \(\ell(\theta)=i\theta\) on \(-\pi<\theta<\pi\). Its discrete Fourier coefficients on the odd circle are odd, have zero constant term and are bounded in absolute value by \(C/|h|\) for \(1\le|h|\le(L-1)/2\). This follows by one discrete summation by parts on the sampled sawtooth, using \(|1-e^{2\pi i h/L}|\gtrsim |h|/L\). Fixed coefficients converge to the continuous Fourier coefficients. Absolute summability uniform in the circle length is unnecessary. The following estimate specifies the summation including its thermodynamic limit.

Expand the magnetic word by its finitely many assignments of slots to cells in the rectangular arrangement. For one Fourier index \(h_j\), fixing all the other shifts and the initial magnetic site labels, the integrand is \(\mathbb E[A(z+h_j)B]\), where \(A,B\) are products of spins, with \(A\) made of the slots in \(D_j\). Translation invariance makes \(\mathbb EA\,\mathbb EB\) independent of \(h_j\). On any of the finite or infinite ferromagnets used here,
\[
 |\operatorname{Cov}(A,B)|
       \le \sum_{p\in A,\,q\in B} G(p-q).
\]
Indeed the sum of the spins in each product, counting multiplicities, plus or minus that product is increasing. Apply FKG to each of the four sign choices and add the two inequalities with matching or opposite signs. Spin-flip invariance identifies the constituent spin covariances with \(G\).

Split every Fourier index into symmetric dyadic shells (including the origin as a separate piece). Choose the first index in the largest shell as the distinguished \(j\); the other indices are then summed over smaller or equal symmetric ranges. Write \(M\) for this largest dyadic scale. The constant part for \(j\) cancels by oddness. For fixed finite free base, its longitudinal transfer has a simple Perron vacuum and a strict gap in the odd sector. On the periodic cylinder of any length its spin covariance is bounded by \(C_{\rm base}\exp[-\gamma_{\rm base}\operatorname{dist}_L(z,z')]\), by expanding the two transfer arcs in even and odd sectors; at least one arc propagates odd parity, and each trace has bounded finite rank. The sum of this bound over a shell translated by an arbitrary offset is \(O_{\rm base}(1)\). After the \(1/M\) Fourier weight and the other harmonic sums, the largest-shell contribution is \(O_{\rm base,a,F}(M^{-1}\log^{|J|-1}(2M))\), uniformly in the longitudinal circumference. This proves convergence to the infinite wire at fixed transverse base.

On the infinite wire with free base, Griffiths comparison to the infinite three-dimensional state and the [infrared bound](sharp-region-translation.md) replace the preceding exponential bound by \(C/(1+|z-z'|)\), independently of the base. The displaced shell now costs \(O(\log(2M))\) before its \(1/M\). Restoring all absolute source coefficients on the original compact supports costs at most \(C_F R^{C_n}\), \(R=1/a\), independently of every shift. The tail above a dyadic cutoff \(B\ge2\) is therefore bounded by
\[
         C_F R^{C_n}B^{-1}\log^{|J|}(2B).                         \tag{3}
\]
This allows free-base exhaustion at each mesh, with the retained finite power readings converging to ordinary infinite-volume expectations. Empty \(A\) or \(B\) causes no covariance error. The bounds cover arbitrary crossing and coinciding source profiles.

## The continuum logarithm

For an integer \(N>|J|\) let \(p_N(e^{i\theta})\) be the Taylor polynomial of degree \(N-1\) for \(\log(1+w)\) at \(w=e^{i\theta}-1=0\). We may take \(N\ge 2\). Then
\[
 q_N(\theta)=
 \frac{\ell(\theta)-p_N(e^{i\theta})}{(e^{i\theta}-1)^N}
\]
is smooth near zero and piecewise smooth on the circle, with only the possible jump at \(\pi\). Two integrations by parts on the smooth interval give Fourier coefficients
\(\widehat q_N(h)=b_N(-1)^h/h+O_N(|h|^{-2})\) for nonzero \(h\), for a constant \(b_N\). In particular their absolute shell sum is bounded, and their *signed* symmetric shell sum is \(O_N(M^{-1})\). The argument for (3) consequently works if any one \(\ell\) is replaced by \(q_N\), with finite shifts or differences in any indices and finitely supported polynomial multipliers in the others. The constant part in the distinguished shell now costs at most \(O(M^{-1})\). Multiplication by \((e^{i\theta}-1)^N\) is the \(N\)-th forward difference on the shifted magnetic readings. Shifting a symmetric Fourier cutoff by any bounded number of sites changes only a bounded number of terms at weight \(O(1/B)\) in that coordinate, costing at most \(C_F R^{C_n}B^{-1}\log^{|J|}(2B)\). Thus this summation by parts is valid in the infinite-section reading.

Uniformly in **all** shifts the \(N\)-th difference in a distinguished direction costs \(O_F(a^N)\) in the magnetic expectation. In each fixed cell assignment it translates every selected full profile smoothly along \(z\), preserving its cell indicator. Expand the difference of the product by the discrete product rule. A profile hit \(l\) times has absolute coefficient bounded by \(C a^l\) times a translated compact envelope. Stationarity, the magnetic moment estimate for this envelope and Hölder bound the entire term by \(C_F a^N\), even when the different slots were translated by different large amounts. Replace one logarithm at a time by \(p_N\). In the difference use (3) above \(B\), and below \(B\) use the last bound times \(O_N(\log^{|J|}(2B))\) for the absolute Fourier sums. Choose \(B\) a sufficiently large fixed power of \(R\) to absorb \(R^{C_n}a^{-|J|}\). The normalized replacement error is \(o(1)\) since \(N>|J|\).

The remaining fixed polynomials have zero at 1 and linear coefficient one in \(e^{i\theta}-1\). In their product every term of degree greater than \(|J|\) costs \(O_F(a^{|J|+1})\), by the same product rule in all shift indices. The leading mixed forward difference gives (1): shifts by finitely many steps are absorbed in the smooth derivatives and the cell indicators are independent of \(z\). On compact boxes the absolute joint magnetic moment measures have volume-bounded one-slot marginals, by summing the paired volume label in the even Ising moment bound. The discontinuities of the cell indicators therefore cost arbitrarily little in narrow strips about the finitely many planes, including on white diagonals. This gives convergence to the indicated clipped continuum moment on every original magnetic subsequence.

For two perpendicular cuts and two nonnegative probes placed in opposite cells across both cuts, the second response can detect \(K\ne0\). At equal longitudinal coordinates and positive transverse separation the \(z\)-second derivative of the regular covariance is strictly negative, directly from its positive Yukawa mixture. Taking compact probes about such a pair, small enough to preserve the sign, gives a nonzero mixed reading from the two original momentum insertions. Formula (1) concerns complete cuts; shrinking a tangential patch while keeping its placement resolved remains a local stress problem.
