# Classical covariance drift and the finite-scale fourth deficit

This continues the [conditional bulk lower rate](bond-spectral-gap.md#7-a-smaller-deterministic-terminal-scale-from-an-averaged-near-pair). The known Coulomb endpoint proof controls a genuine finite-mesh, strictly separated Laplacian insertion, but it does not supply a finite-mesh upper for the full raw fourth deficit from the magnetic axis drift. An independent source-cover argument nevertheless removes the future tail supremum from one version of the conditional rate.

## 1. A one-scale conditional lower, without \(D_N\)

Use **the same fixed plateau profile \(g\)** as in (7)–(10) of the spectral note and write
\[
 X_N(f)=N^{-5/2}\sum_{x\in\mathbb Z^3} f(x/N)\sigma_x,\qquad
 d_N=-\kappa_4(X_N(g)).
\]
On the positive Coulomb branch, the actual spectral lower (9) implies, for all sufficiently large integer \(n\) and \(s=A/n\), a fixed-bond Laplace lower at separation \(T\) of the form
\[
 H_{\rm b}(T)\ge
 \exp[-C(T/n+n d_n^{1/3}+\log n)] .
\tag{1}
\]
Here \(A\) is the fixed sufficiently large constant in that cutoff. It does not depend on \(n,T\); all other geometric choices are the fixed profiles in that proof. The same lower, with harmless constants, holds for the bulk single-vacuum odd connection by the exact thermal comparison. In particular one may optimize over any actual mesoscopic \(n\), not just an interval on which \(d_n\) is known uniformly small.

The [original translation-source upper, U19](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-energy-spectrum.md#a-rate-at-one-critical-source-scale) is a same-profile estimate
\[
 d_n\le C_g(n/m)^2 d_m,\qquad n\ge m\ge m_0 .
\tag{2}
\]
Any fixed compact nonnegative \(g\) with a positive plateau admits the same proof: cover \(g(\cdot/n)\) by \(O_g((n/m)^3)\) integer translates of a fixed multiple of \(g(\cdot/m)\), then apply the original fourth-root Minkowski inequality to its nonnegative fourth-cumulant kernel. Translation invariance keeps the raw fourth deficit of each translate identical. Dividing the resulting factor \((n/m)^{12}\) by the classical fourth normalization gives \((n/m)^2\). A different normalization is not substituted at the new scale.

For \(m=\lceil\sqrt T\rceil\), choose \(n=\lceil m d_m^{-1/8}\rceil\); for large \(T\), \(n\ge m\) since \(d_m\to0\). Then \(T/n\lesssim m d_m^{1/8}\) and
\[
 n d_n^{1/3}\le C n(n/m)^{2/3}d_m^{1/3}
       \lesssim m d_m^{1/8}.
\]
Even the unconditional repeated-site \(d_m\gtrsim m^{-7}\) makes \(\log n=O(\log T)=o(m d_m^{1/8})\); the positive-branch repeated-near-label \(m^{-3}\) bound from the spectral note is stronger. Thus
\[
 \boxed{\quad
 H_{\rm b}(T),\quad
 P^{\rm odd}(0\leftrightarrow Te_0)
 \ \ge\ \exp[-C\sqrt T\, d_{\lceil\sqrt T\rceil}^{1/8}]
 \qquad(A_c>0).
 \quad}
\tag{3}
\]
All spin, energy and odd-component laws are unchanged. Equation (3) is a data-local version of the improved stretched lower, not a universal improvement over the earlier tail-supremum version: with \(D_m=\sup_{n\ge m}d_n\), one can take the better exponent \(\min\{d_m^{1/8},D_m^{1/6}\}\) up to constants. The one-scale choice is better if the witnessed \(d_m\) is small enough compared with future values. Neither formula assumes or proves a polynomial decay rate for \(d_m\).

## 2. What the canonical bulk amplitude gives at finite mesh

Define the actual pointwise amplitude modulus
\[
 \omega(R)=\sup_{|x|_2\ge R}\big||x|_2G(x)-A_c\big|,
\]
which tends to zero by [the full pointwise classical covariance theorem, (29)–(30)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md#pointwise-correlation-and-schwartz-covariance). This is an actual model error, not a proposed exponent.

Let \(f,h_1,h_2,h_3\) be fixed smooth compact functions strictly inside a coordinate positive half-space. Let \(\theta\) be the corresponding coordinate reflection about the origin plane. They may overlap each other on that side; their reflected and unreflected supports have positive normal separation. Use the macroscopic signed lattice difference
\[
 (\Delta_N f)(u)=N^2\sum_{j=0}^2[f(u+e_j/N)-2f(u)+f(u-e_j/N)] .
\]
It is still supported strictly inside the half-space for large \(N\), and \(\Delta_N f=\Delta f+O_f(N^{-2})\) uniformly. Then the genuine finite-mesh OS norm and connected four-point insertion satisfy
\[
 \begin{split}
 0\le \|X_N(\Delta_N f)\|_\theta^2&\le
                 C_f[\omega(c_fN)+N^{-2}],\\
 \left|\kappa_4\!\left(\theta X_N(\Delta_N f),
                    X_N(h_1),X_N(h_2),X_N(h_3)\right)\right|
       &\le C_{f,h_i}[\omega(c_{f,h_i}N)+N^{-2}]^{1/2}.
 \end{split}
\tag{4}
\]
To prove the first inequality, the exact norm is \(N^{-5}\) times the sum of \((\Delta_N f)(x/N)(\Delta_N f)(y/N)G(x-\theta y)\). On those supports \(N G(x-\theta y)\) differs from \(A_c/|(x-\theta y)/N|\) by \(O_f(\omega(c_fN))\). This leaves a six-dimensional Riemann sum with weight \(N^{-6}\), not \(N^{-5}\). Replacing \(\Delta_N f\) by \(\Delta f\) costs \(O(N^{-2})\); the limiting continuum integrand is smooth and compact, since reflected supports are separated. Its centered-cell quadrature error is \(O(N^{-2})\), from cancellation of the linear term on each cell and the bounded second derivatives. The continuum integral is zero by integration by parts against the Coulomb kernel harmonic on the reflected support. Under \(A_c=0\) the leading term is simply zero. Positivity of the lattice reflection form supplies the sign.

For the second inequality, use the actual OS Cauchy–Schwarz bound against the triple product of the unreflected fields. Its reflection norm is bounded by its ordinary \(L^2\) norm, uniformly by the fixed-smear even pairing bounds and Hölder. Every Wick subtraction has one covariance of the reflected \(\Delta_N f\) insertion against an unreflected \(h_i\); the same harmonic Riemann argument with only one differentiated probe bounds it by \(C[\omega(cN)+N^{-2}]\). The other covariance stays bounded. No assumption that \(\Delta_N f\) has nonnegative coefficients is made.

Equation (4) quantitatively pays the **isolated-insertion seed** of [the actual classical Gaussian identification](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md#native-null-state-identification). It is not an upper bound on \(d_N\), whose four identical broad weights include nonisolated configurations. The lattice reflection estimate here concerns a coordinate cut, not arbitrary hyperplanes; the known lattice diagonal mirrors do not justify rotating a general configuration into this geometry. The crossed-min switching bound does keep the connected kernel bounded near an isolated pair collision by selecting the pairing that does not join the colliding labels. That leads to a removable singularity in the continuum proof only after a harmonic equation has been continued throughout the separated configurations. To run that identity-theorem and puncture argument with a finite-mesh error would require a uniform finite-mesh continuation estimate for these separated lattice difference kernels, with controlled constants as the separation cutoff is removed. The [existing quantitative Coulomb probe modulus](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/coulomb-probe-modulus.md#asymptotic-lattice-consequence) proves its double-logarithmic estimate first for constructed continuum tangents. Its lattice statement is a limsup comparison with an **unspecified vanishing mesh error**. It cannot be inserted at the finite \(n\) in (1) as a pointwise upper for \(d_n\) with no such error.

On \(A_c=0\) there is a different elementary upper: the variance of a fixed compact \(X_N(g)\) is bounded by a constant times \(N^{-2}\sum_{|z|\le CN}G(z)\). Split at \(\sqrt N\) and use the critical \(G(z)\le C/(1+|z|)\) inside, \(\omega(\sqrt N)/|z|\) outside. Then \(0\le d_N\le2\operatorname{Var}(X_N(g))^2\lesssim[N^{-1}+\omega(\sqrt N)]^2\). This does not transfer to the \(A_c>0\) witness, where the variance does not vanish.

## 3. Why the axis drift does not yet give a bulk finite-mesh error

Let \(S_c\) and \(L_c=\nu_c\{0\}\) be the actual critical axis Stieltjes objects in [Native momentum response, (16)–(18), (24)–(26)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md#critical-axis-measure). Put \(a(t)=tS_c(t)-L_c\). This nonnegative residual is increasing in \(t\), tends to zero at zero, and contains the contribution of the actual nonzero-axis spectral mass. For \(k\) in a fixed compact momentum annulus \(0<q_-\le |k|_2\le q_+<\infty\), within an angle \(\alpha\) of a coordinate axis, the native \(\ell^1/\ell^\infty\) axis sandwich directly gives
\[
 \left|N^{-2}g_c(k/N)-\frac{L_c}{|k|_2^2}\right|
 \le C_{q_\pm}\big[\alpha+a(C_{q_+}/N^2)+N^{-2}\big]
 \quad\text{almost everywhere}.
\tag{5}
\]
Indeed replace the axis argument \(r\) by \(\|k\|_1/N\) or \(\|k\|_\infty/N\); then \(2(1-\cos r)=r^2+O(r^4)\), \(0\le a(2(1-\cos r))\le a(C_{q_+}/N^2)\), and both axis norms differ from \(|k|_2\) by \(O(\alpha)|k|_2\) inside that cone. The additive \(C_0N^{-2}\) in the lower sandwich is retained. This is a real quantitative narrow-cone statement. Away from the cones, the two anisotropic squeeze bounds differ by order one even if \(a=0\). The existing proof upgrades them to the radial bulk limit by **tangent radiality and compactness**, not by a uniform finite-mesh off-axis rate. Telescoping the monotone increments of \(a\) gives a finite total drift but no rate for \(\omega\) in (4), and does not couple to the missing finite-mesh continuation. Thus no finite positive-branch upper on \(d_N\) from the Stieltjes drift has been adopted.

## 4. Finite-mesh interpolation inside one ordered cell

There is a quantitative finite-mesh germ on each uniformly **coordinate-ordered** separated cell, which sharpens (4) to a pointwise seed when the differentiated slot is isolated. It does not extend (4) into an ordering cell in which this slot is not exposed. The [known continuum strict-cut argument](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/quantitative-higher-analyticity.md#uniform-partial-continuation) interpolates actual continuous real slices at the tangent level. The finite grid below instead needs a discrete coefficient argument.

Fix a compact family of four-point configurations with all signed differences of each coordinate projection separated from zero by \(\delta>0\), and fix one order of the labels in each coordinate on that family. At a nearby sampled lattice configuration write deviations using the three independent full translations and the nested proper suffix cuts (translate all labels to the right of each gap along its coordinate normal). The resulting twelve-by-twelve integer basis is unimodular (a triangular suffix matrix in each coordinate). In a cut-coordinate box of physical side \(O_\delta(1)\) and mesh \(1/N\), all coordinate gaps and pair distances remain \(\gtrsim_\delta 1\).

For one proper cut and all other coordinates fixed at lattice values, the **normalized** moment \(N^2\mathbb E[\sigma_{x_1}\sigma_{x_2}\sigma_{x_3}\sigma_{x_4}]\) admits a bounded one-variable holomorphic interpolation on a disk containing that cut interval by a fixed margin. In fact the cut separates a left group and a right group at distance \(\gtrsim_\delta N\). Choose a coordinate site mirror with buffer of order \(N\) from both groups, and start the right group at a fixed integer shift sufficiently far left that all relevant shifts are nonnegative for the normal transfer, while still keeping that buffer. In the analytic interpolation of the varying coordinate the shift is \(\mathcal T^{N z+\ell_0}\), with real part of its exponent \(\gtrsim_\delta N\) on the whole disk. Its operator norm is at most one. The left and right OS vector norms for groups of size \(k\) and \(4-k\) are \(O_\delta(N^{-k/2})\) and \(O_\delta(N^{-(4-k)/2})\) by the reflected pairing bound: all distinct labels in each vector and its reflection have mutual separation at least \(c_\delta N\). Their product exactly pays the normalization \(N^2\). Full translation is constant. Wick products satisfy the same one-variable interpolation, since a single shifted leg of a crossed covariance uses the analogous two-point transfer bound \(O_\delta(N^{-1})\), whereas a pair within one group is fixed. Hence the statements apply to \(F_N=N^2(-U_4)\). Moving a **single** spin between two other normal levels by inserting a plane spin between two transfers does not give this argument: its bounded plane multiplication contributes no \(N^{-1/2}\), leaving three outer spins and a possible \(N^{1/2}\) loss after normalization.

Here is a discrete tensor interpolation lemma sufficient within this cell. Rescale each cut interval to \([-1,1]\) with \(L\asymp_\delta N\) evenly spaced nodes. Suppose the array is bounded by \(M\) and each separate slice at fixed other nodes extends holomorphically with bound \(M\) to a disk of radius \(\rho>1\) in these coordinates. Let \(P_j\) be the degree-\(j\) orthonormal polynomials for the uniform discrete law on the nodes. In the tensor basis, the coefficient of index \(\nu\) is at most \(C_\rho M\rho_0^{-\max_i\nu_i}\) for some fixed \(1<\rho_0<\rho\). Indeed in the index \(i\) achieving the maximum use the Taylor polynomial of degree \(\nu_i-1\) in that slice; its exact discrete pairing with \(P_{\nu_i}\) vanishes and the uniform remainder is bounded by the geometric Taylor tail. The discrete \(L^1\) norms of all other normalized polynomials are at most one, even though the known holomorphic slices are only at real nodes of the other coordinates. For \(\nu=0\) use the original bound.

Truncate to degrees \(j\le c\sqrt L\) per coordinate. At a real supremum of such a polynomial, Markov's derivative inequality gives a one-sided interval of length \(\gtrsim(j+1)^{-2}\) on which its modulus is at least half its maximum. There are \(\gtrsim L/(j+1)^2\) nodes on that interval for \(c\) sufficiently small, so discrete normalization implies \(\|P_j\|_{[-1,1]}\lesssim j+1\). On a Bernstein ellipse of parameter \(\rho_1>1\) the bound is \(C(j+1)\rho_1^j\), by the Joukowski map and the maximum principle. Choose \(\rho_1<\rho_0^{1/(2D)}\) with \(D=12\). The low-degree tensor sum is then bounded by \(CM\) there, since \(\max_i\nu_i\ge|\nu|/D\). On the sampled grid the discarded sum is at most \(C M L^{3D/2} e^{-c'\sqrt L}\): each discarded coefficient decays exponentially, each basis value is bounded by \(\sqrt L\) per coordinate by discrete normalization, and there are at most \(O(L^D)\) indices. Absorb polynomial factors by decreasing the exponential constant. Thus the finite tensor array has a uniformly bounded holomorphic **approximant** on a fixed smaller complex box and lattice error \(C_\delta e^{-c_\delta\sqrt N}\); this is not an exact simultaneous holomorphic continuation of all separate spectral germs.

Apply the scaled discrete Laplacian \(N^2\sum_{j=0}^2(\tau_{e_j/N}+\tau_{-e_j/N}-2)\) in the chosen **single slot** to that approximant in a still smaller complex box. Cauchy's estimate and the integral second difference formula make it uniformly bounded and Lipschitz there. The shifted lattice samples remain covered by the unimodular box. Its difference from the actual scaled lattice residual of \(F_N\) at those nodes is at most \(C_\delta N^2 e^{-c_\delta\sqrt N}\). In particular one can get approximate analytic continuation along compact overlapping boxes of the **same** uniformly ordered cell for the same slot: the approximants agree up to this error on grid sites in the overlap; on its real interior they agree up to \(O_\delta(N^{-1})+O_\delta(N^2e^{-c_\delta\sqrt N})\) by their uniform Lipschitz bounds. Classical one-line holomorphic propagation on smaller overlap neighborhoods carries powers of this real error, with constants depending on the fixed compact chain. This assertion is not uniform as a coordinate gap tends to zero.

For one explicit pointwise use, assume the chosen slot is in addition separated from the other three by a coordinate reflection plane, each at a fixed positive macroscopic depth. Around four such sampled labels mollify at a common physical width \(\ell\), where \(N^{-1}\ll\ell\ll\delta\), using fixed smooth nonnegative unit-mass templates. Their sampled masses tend to one uniformly and can equivalently be divided out. Move the first slot's discrete Laplacian onto its mollifier by discrete summation by parts. In (4), the **squared** OS norm of that mollified differentiated probe is bounded by
\[
 C_\delta\big[\ell^{-4}\omega(c_\delta N)+N^{-2}\ell^{-6}\big].
\]
The first term uses the two \(L^1\) costs \(O(\ell^{-2})\) of a scaled Laplacian probe; the quadrature and difference-replacement errors in the second term use two additional derivatives of the normalized mollifier and centered-cell quadrature. The triple OS norm is \(O_\delta(1)\), uniform in \(\ell\), since its six reflected and unreflected labels are all separated and the test masses stay bounded. Differentiated Wick subtraction has error \(O_\delta(\ell^{-2}\omega(c_\delta N)+N^{-2}\ell^{-4})\), bounded by the same main square-root estimate in this range. Thus the actual grid-average normalized residual is bounded in modulus by \(C_\delta(\ell^{-2}\sqrt{\omega(c_\delta N)}+N^{-1}\ell^{-3})\). Its pointwise value differs by \(O_\delta(\ell+N^2e^{-c_\delta\sqrt N})\) using the approximant's Lipschitz bound. Choosing \(\ell=\max\{\omega(c_\delta N)^{1/6},N^{-1/4}\}\) yields the strict-cell pointwise estimate
\[
 \big|(\Delta_N)_{\rm slot}\big[N^2(-U_4)\big]\big|
 \le C_\delta\big[\omega(c_\delta N)^{1/6}+N^{-1/4}\big].
\tag{6}
\]
This result controls variation in a safe local chart. For a chosen slot between other projections, its ordering cell need not contain a point where the same slot is isolated by any coordinate plane. Crossing an ordering wall destroys the uniform coordinate suffix gaps used in the interpolation; at the tie one must instead combine the available stable (possibly diagonal) cuts with approximate matching of the full and partial germs on their lattice cosets. That patching problem, and deterioration of constants towards true collisions, are not paid here. Thus (6) does not give a full lattice \(d_N\) upper or a signed change when doubling an arbitrary internal near-pair distance.

## 5. A direct scale test for the same far readout

For the actual translated folded near probes of [the signed scale comparison](ope-even-flow.md#9-averaging-translations-gives-an-exact-signed-spectrum-but-no-fixed-ratio-mass), keep \(M_R^2\) and the original normalized Gram vectors fixed, and let \(\eta(r)=1-\mathcal A_r\) be the normalized same-window even response at internal width \(r\). The width-\(2r\) response is \(\eta(2r)=\eta(r)+E_r\), where \(E_r=\mathcal A_r-\mathcal A_{2r}\) is exactly the Haar energy in (23) of that note. A concrete strict scale contraction \(\eta(r)\le q\,\eta(2r)\) for some \(q<1\) would follow from the following no-alias spectral payment on that **same** physical response:
\[
 \sum_{|\xi|_\infty>c/r}p(\xi)
 \ \le\ C r^2 \sum_{|\xi|_\infty\le c/r}|\xi|_2^2 p(\xi),
 \qquad 0<c<1\ \text{fixed}.
\tag{7}
\]
Indeed on the low band \(|B_r|^2\ge c_1\) and \(1-\prod_j\cos^2(r\xi_j/2)\ge c_2 r^2|\xi|_2^2\), whereas \(1-|B_r|^2\le C\min\{r^2|\xi|_2^2,1\}\) on the full torus. Inserting into the two exact spectral formulas gives \(E_r\ge c'\eta(r)\). Thus (7) is a quantitative localization target specifically for the original \(r\) versus \(2r\) comparison, not geometric regularity of an analytically continued continuum law. Neither the pointwise strict-cell seed (6) nor the known nearest-neighbor energy tail yields the required ratio. On the hypothetical Coulomb branch at fixed \(r/R>0\), the actual spectral escape from §9 of that note puts \(1-o(1)\) above this cutoff and \(o(1)\) below it, explaining why strict localization would be new rather than a consequence of positive transfer alone.
