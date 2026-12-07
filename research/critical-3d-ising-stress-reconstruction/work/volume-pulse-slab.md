# Local slab operators from time intervals of magnetic source

Use the actual magnetic subsequence, normalization, ordinary magnetic OS space and clustering in the [foundation](../input/foundation.md). Write its covariance as
\[
 C(dx)=c\delta_0(dx)+K(|x|)dx,\qquad
 K(r)=\frac1{4\pi r}\int e^{-mr}\,d\eta(m).
\]
Assume
\[
                       \int_1^\infty K(r)\,dr<\infty.                     \tag{1}
\]
There is no extra short-distance condition. In every nonempty open cylinder strictly between two cuts at times 0 and \(d\), ordinary volume magnetic insertions approximate the action of **any bounded operator and its adjoint** on norm-compact families of smooth buffered magnetic preparations, in the two native reflected norms. In particular the complete translation flux on buffered words, and the crossed same-mass two-source tensor, admit point-local original-spin representatives on this same subsequence. White contact is allowed. The earlier [sharp-time proof](two-ball-flux.md) also covers tangents with a surface-integrable regular magnetic field under its stated contact hypotheses. Here all approximants use three-dimensional smearing.

## The transfer operator for a finite pulse

For real smooth \(g\) in a transverse disc let \(M_t=X(1_{(0,t)}g)\). Smooth approximations to these tests converge in every finite Euclidean moment norm. Indeed the full covariance pairing of the absolute error goes to zero by dominated convergence, including the diagonal white term, and the Ising pairing bound controls the higher moments. Common sub-Gaussian bounds give convergence of real exponentials in every finite moment norm as well. In particular interval endpoints introduce no time-surface evaluations.

For any real \(\lambda\) and \(t>0\),
\[
 \log\mathbb E e^{\lambda M_t}\le \lambda^2 t A_g/2,\qquad
 A_g=c\|g\|_2^2+2\int_0^\infty ds\iint |g(u)g(v)|
                K(\sqrt{s^2+|u-v|^2})\,du\,dv.                          \tag{2}
\]
The short-distance part is finite by local integrability in **three** dimensions, with bounded compact transverse smears. For \(s>1\) use radial monotonicity and (1). The variance of the absolute envelope is at most \(t A_g\); summing the even Ising moment majorant proves (2). Equivalently (1) requires integrability of \(\log_+(1/m)\) at the origin against the mass measure, including the infinite value at an atom at zero. This follows by Tonelli from \(\int_1^\infty e^{-mr}dr/r\), using the original weighted mass bound at large mass.

On positive-time representatives set
\[
 S(t)[F]=[e^{\lambda M_t}\tau_tF],\qquad S(0)=I ,
\]
where \(\tau_t\) shifts each future preparation forward by \(t\). Use initially finite linear combinations of polynomials in compact volume smears multiplied by real exponentials of finitely many smooth or step-time volume smears. This is a dense test space, invariant under the displayed operation. Intervals may abut zero by volume approximation. Interval additivity gives the semigroup law on representatives. Reflection of the pulse in its midpoint and stationarity give symmetry in the OS pairing. In particular \(\|S(t)F\|^2=\langle F,S(2t)F\rangle\), which descends through all null vectors. Euclidean Hölder and OS Schwarz give
\[
 \|S(T)F\|\le \|F\|_{L^4}\big(\mathbb E e^{4\lambda M_T}\big)^{1/4}
             \le \|F\|_{L^4}e^{2\lambda^2 A_gT}.
\]
Iterate the preceding doubling identity and Schwarz to obtain
\(\|S(t)F\|\le\|F\|^{1-2^{-k}}\|S(2^kt)F\|^{2^{-k}}\).
Thus \(S(t)\) extends with norm at most \(e^{2\lambda^2 A_gt}\) on the same magnetic Hilbert space. Strong continuity at zero follows first on polynomials from the ordinary transfer semigroup, Hölder and \(e^{\lambda M_t}\to1\) in \(L^4\), then by density. The [self-adjoint semigroup theorem](https://apps.math.msu.edu/PageSpace/pb/jeffrey-schenker/Teaching/921_Lecture_Notes.pdf#page=110) gives \(S(t)=e^{-tH_{\lambda,g}}\) with self-adjoint generator bounded below. For zero coupling write \(H\). The proof also works assuming just a finite upper linear growth rate at infinity for the log Laplace transform at the required couplings in a neighborhood of zero, keeping the original finite-interval magnetic moment bounds.

For a nonnegative nonzero transverse smear, (1) is also necessary for a bound quadratic in the coupling of the form (2), uniformly in duration. Differentiating at zero would bound the variance divided by duration. Its limit, by the covariance formula and monotone convergence of the triangular time weights, is precisely \(A_g\). The time tail in this integral diverges with \(\int_1^\infty K(s)ds\), since bounded transverse displacements give a lower bound by a positive constant times \(K(s+C)\). For a pure Coulomb covariance \(K(r)=\kappa/(4\pi r)\), even a fixed nonzero real coupling has log Laplace transform \(\lambda^2\kappa(\int g)^2 T\log(T)/(4\pi)+O(T)\) when the transverse integral is nonzero. This follows from the Gaussian formula and the uniform \(1/s+O_g(s^{-3})\) expansion at large time separation. In that case the [native Gaussian stress](native-contact-stress.md) is available directly.

## Uniqueness between two cuts

Choose a small fixed transverse disc and a short open time interval whose product lies inside the prescribed cylinder. Alternate ordinary free intervals and positive-duration pulses with independent real amplitudes and transverse smears supported in that disc. Allow strictly positive free gaps and both free end intervals. The durations sum to \(d\). The product of semigroups in this temporal order is the bounded slab operator for the local exponential of the sum of the pulses. This identity follows first by placing the prescribed representatives successively on the future side and testing on a past preparation.

Suppose a trace-class \(N\) annihilates every such operator, including the empty pulse. For each fixed list of pulses, its trace pairing is holomorphic in their endpoints on the connected tube where the real parts of the endpoints are strictly ordered between 0 and \(d\). Indeed each factor is the semigroup of a lower-bounded self-adjoint operator at a duration of positive real part. Vanishing on the open set of endpoints in the chosen time interval implies vanishing on the tube. Bring their real parts to \(d/2\), retaining strict ordering until the limit, and assign their imaginary parts arbitrarily. The factors have bounded norms along each such approach and converge strongly by spectral calculus. The result says that \(e^{-dH/2}N e^{-dH/2}\) annihilates every unitary word in the free and tilted evolutions whose **signed real-time durations sum to zero**. Consecutive tilts may be separated by free evolutions of zero duration. Zero durations, arbitrary choices of the end free evolutions and the empty word are included by the same limit. Such words form a unital star algebra invariant under conjugation by the free evolution; take its von Neumann closure \(\mathcal A\).

The vacuum is cyclic for \(\mathcal A\). A vector orthogonal to \(\mathcal A\Omega\) pairs to zero with *all* real-time words acting on \(\Omega\), since a final free evolution can always balance the signed durations. Continue each independent duration into the right half-plane in turn. For fixed remaining parameters the scalar pairing is continuous up to the imaginary axis and holomorphic inside, and zero boundary values imply zero inside by reflection on a finite interval. Thus that vector annihilates every positive Euclidean word. In particular these include vacuum preparations by the step-time exponentials in the disc. For a smooth spacetime test compactly supported inside a positive-time cylinder over the disc, approximate it by finite step-time functions using its transverse slices. Compact support, the volume covariance and pairing domination give convergence of the exponentials in \(L^2\). Scalar amplitude derivatives of exponentials of linear combinations then recover all local ordinary polynomial words by polarization, also for overlapping profiles. These words are cyclic in the actual magnetic OS space by [local completeness, including the white pair contractions](preparation-budget.md#completeness-for-every-fixed-open-cylinder).

For \(A\in\mathcal A'\), \(B\in\mathcal A\), free-time invariance gives
\[
 \langle\Omega, B e^{isH} A\Omega\rangle
       =\langle\Omega,A e^{-isH} B\Omega\rangle .
\]
The two finite Fourier measures have opposite spectral supports. Their common constant is the product of the two vacuum expectations because \(\ker H=\mathbb C\Omega\), by magnetic clustering and density of magnetic polynomials. Cyclicity makes \(A\Omega\) scalar and then \(A\) scalar. Thus \(\mathcal A=\mathcal B(\mathcal H)\). Normality gives \(e^{-dH/2}N e^{-dH/2}=0\) and dense range gives \(N=0\).

## Returning to original spins

The [compact-family separation argument](yukawa-reflection.md#strong-approximation-on-a-time-slab) now gives simultaneous approximation to \(A,A^*\) for any bounded target \(A\). Its dual consists, on restrictions of operators and their adjoints, of real parts of trace-class pairings. For the lattice lift take compact buffered smooth preparation families of bounded degree, support and smooth norms, which have common finite Euclidean moment bounds. At each stage smooth the pulse intervals strictly inside the cylinder, then truncate the real exponential series. Both changes are small on those preparations and on their reflections in output OS norm by Euclidean Hölder and the compact-volume Gaussian majorant. This last use of Euclidean norms is on actual preparations, not arbitrary abstract vectors. Fixed-stage convergence of the squared norms and of all cross terms against a finite net of ordinary target representatives follows from the original magnetic moment convergence. Shrink the cylinder and exhaust degrees, preparation boxes and test seminorms as in the cited proof. Centering, conjugation and spin parity can be imposed for targets with the corresponding vacuum and symmetry data.

For example \(A=-He^{-dH}\) or \(iP_j e^{-dH}\) gives the actual one-sided translation derivative of every buffered magnetic word, with the stated generator convention. The spectral cone bounds these targets. The mass-preserving operator of [the two-cut tensor construction](yukawa-reflection.md#strong-approximation-on-a-time-slab) gives its same-mass Yukawa kernel between opposite magnetic sources and its ordered two-insertion test under the original strict time ordering. Both conclusions allow arbitrary isotropic short-distance singularities admitted by the foundation. Each is a fixed-normal construction. A source passing through the shrinking insertion requires an additional contact argument.
