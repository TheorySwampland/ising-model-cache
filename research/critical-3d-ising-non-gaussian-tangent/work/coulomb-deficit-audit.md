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

The [original translation-source upper, U19](https://github.com/ACACIA0047/ising-model/blob/4883f0d3/research/critical-3d-ising-conformal-limit-3/work/native-energy-spectrum.md#a-rate-at-one-critical-source-scale) is a same-profile estimate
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
which tends to zero by [the full pointwise classical covariance theorem, (29)–(30)](https://github.com/ACACIA0047/ising-model/blob/4883f0d3/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md#pointwise-correlation-and-schwartz-covariance). This is an actual model error, not a proposed exponent.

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

Equation (4) quantitatively pays the **isolated-insertion seed** of [the actual classical Gaussian identification](https://github.com/ACACIA0047/ising-model/blob/4883f0d3/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md#native-null-state-identification). It is not an upper bound on \(d_N\), whose four identical broad weights include nonisolated configurations. The lattice reflection estimate here concerns a coordinate cut, not arbitrary hyperplanes; the known lattice diagonal mirrors do not justify rotating a general configuration into this geometry. The crossed-min switching bound does keep the connected kernel bounded near an isolated pair collision by selecting the pairing that does not join the colliding labels. That leads to a removable singularity in the continuum proof only after a harmonic equation has been continued throughout the separated configurations. To run that identity-theorem and puncture argument with a finite-mesh error would require a uniform finite-mesh continuation estimate for these separated lattice difference kernels, with controlled constants as the separation cutoff is removed. The [existing quantitative Coulomb probe modulus](https://github.com/ACACIA0047/ising-model/blob/4883f0d3/research/critical-3d-ising-conformal-limit/work/coulomb-probe-modulus.md#asymptotic-lattice-consequence) proves its double-logarithmic estimate first for constructed continuum tangents. Its lattice statement is a limsup comparison with an **unspecified vanishing mesh error**. It cannot be inserted at the finite \(n\) in (1) as a pointwise upper for \(d_n\) with no such error.

On \(A_c=0\) there is a different elementary upper: the variance of a fixed compact \(X_N(g)\) is bounded by a constant times \(N^{-2}\sum_{|z|\le CN}G(z)\). Split at \(\sqrt N\) and use the critical \(G(z)\le C/(1+|z|)\) inside, \(\omega(\sqrt N)/|z|\) outside. Then \(0\le d_N\le2\operatorname{Var}(X_N(g))^2\lesssim[N^{-1}+\omega(\sqrt N)]^2\). This does not transfer to the \(A_c>0\) witness, where the variance does not vanish.

## 3. Why the axis drift does not yet give a bulk finite-mesh error

Let \(S_c\) and \(L_c=\nu_c\{0\}\) be the actual critical axis Stieltjes objects in [Native momentum response, (16)–(18), (24)–(26)](https://github.com/ACACIA0047/ising-model/blob/4883f0d3/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md#critical-axis-measure). Put \(a(t)=tS_c(t)-L_c\). This nonnegative residual is increasing in \(t\), tends to zero at zero, and contains the contribution of the actual nonzero-axis spectral mass. For \(k\) in a fixed compact momentum annulus \(0<q_-\le |k|_2\le q_+<\infty\), within an angle \(\alpha\) of a coordinate axis, the native \(\ell^1/\ell^\infty\) axis sandwich directly gives
\[
 \left|N^{-2}g_c(k/N)-\frac{L_c}{|k|_2^2}\right|
 \le C_{q_\pm}\big[\alpha+a(C_{q_+}/N^2)+N^{-2}\big]
 \quad\text{almost everywhere}.
\tag{5}
\]
Indeed replace the axis argument \(r\) by \(\|k\|_1/N\) or \(\|k\|_\infty/N\); then \(2(1-\cos r)=r^2+O(r^4)\), \(0\le a(2(1-\cos r))\le a(C_{q_+}/N^2)\), and both axis norms differ from \(|k|_2\) by \(O(\alpha)|k|_2\) inside that cone. The additive \(C_0N^{-2}\) in the lower sandwich is retained. This is a real quantitative narrow-cone statement. Away from the cones, the two anisotropic squeeze bounds differ by order one even if \(a=0\). The existing proof upgrades them to the radial bulk limit by **tangent radiality and compactness**, not by a uniform finite-mesh off-axis rate. Telescoping the monotone increments of \(a\) gives a finite total drift but no rate for \(\omega\) in (4), and does not couple to the missing finite-mesh continuation. Thus no finite positive-branch upper on \(d_N\) from the Stieltjes drift has been adopted.
