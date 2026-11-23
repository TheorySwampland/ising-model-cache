# An exact octave comparison for an odd near profile

The [actual folded DSS Fourier representation](ope-even-flow.md#9-averaging-translations-gives-an-exact-signed-spectrum-but-no-fixed-ratio-mass) allows an exact same-far spectral comparison for a chosen near family without a critical spectrum conjecture. It localizes the missing lower bound to a nonzero macroscopic frequency band. It does not compare spectra at two far depths.

Use the actual critical SQ near cube of side \(L\asymp R\), far readout \(M_R\), \(F_x=\langle \sigma_x M_R\rangle_c\asymp h_R\), and folded unit Gram vectors \(u_z\) and spectral probabilities \(p(\xi)\) of the cited representation. Let \(\mathcal L\) be the positive nearest-neighbor Laplacian on the labeling torus; \(\Lambda(\xi)=4\sum_j\sin^2(\xi_j/2)\). This is an operator on the **coefficient array only**, not a physical deformation of the Ising model. Choose one coordinate \(i\), use the centered difference \(D_i\) with Fourier multiplier \(i\sin\xi_i\) (up to sign), and put
\[
 k_s=sD_i(1+s^2\mathcal L)^{-k}\delta_0,\qquad
   \widehat k_s(\xi)=\frac{i s\sin\xi_i}{(1+s^2\Lambda(\xi))^k},\qquad k\ge3 .
\tag{1}
\]
Here kernel Fourier transforms have no \(N^{-1}\) factor, whereas the \(u_z\) transform uses \(N^{-1}\) as in the cited note. The scales satisfy \(1\ll s\le cL\), with fixed small \(c\), and \(2s\) is allowed as well. The coefficients are real and odd under reflection in coordinate \(i\), so their sum is zero.

The translation-averaged signed energy is exactly
\[
 \mathcal J_i(s)
 = \frac1N\sum_z\left\|\sum_y k_s(y)u_{z+y}\right\|^2
 =\sum_\xi p(\xi)\frac{s^2\sin^2\xi_i}{(1+s^2\Lambda(\xi))^{2k}} .
\tag{2}
\]
The multiplier zero set is independent of \(s\). On its complement the ratio of its signed Fourier multipliers at \(2s\) and \(s\) is the real positive scalar
\[
 2\left(\frac{1+s^2\Lambda(\xi)}{1+4s^2\Lambda(\xi)}\right)^k
   \in [2\cdot4^{-k},2].
\]
Thus **in the actual** \(p\), including if all mass escapes to intermediate frequencies,
\[
 \boxed{\displaystyle 4\cdot16^{-k}\mathcal J_i(s)
           \le\mathcal J_i(2s)\le4\mathcal J_i(s).}
\tag{3}
\]
No regularity or lower bound on \(p\) is used in (3). Unlike the ratio for a Gaussian profile, the ratio for (1) stays bounded below at arbitrarily large \(s|\xi|\). This is for translation averages: the spectral diagonalization does not imply a pointwise-in-translate comparison.

## Physical probes and truncation

Write \(\ell_s=\|k_s\|_1/2\). Then \(c\le\ell_s\le C\) and \(\|k_s\|_\infty\le Cs^{-3}\) uniformly in the stated range. The lower bound follows by evaluating \(|\widehat k_s|\) at an axis frequency with \(\xi_i\asymp s^{-1}\), which exists for \(s\le cL\). Here are direct kernel bounds for the other assertions and for the support error. On the unfolded lattice use the gamma integral
\[
 k_s=\frac{s}{\Gamma(k)}\int_0^\infty t^{k-1}e^{-t}
          D_i P_{s^2t}\,\mathrm dt,\qquad P_\tau=e^{-\tau\mathcal L}\delta_0 .
\tag{4}
\]
The heat kernel factors into one-dimensional continuous-time random walk kernels. The latter are symmetric unimodal: they are limits of repeated convolutions of symmetric unimodal lazy-step kernels, and positive mixtures of discrete centered intervals verify preservation under convolution. Thus the centered derivative has a fixed sign on each half-axis. Its summed modulus is the telescoping sum \(p_\tau(0)+p_\tau(1)\lesssim (1+\tau)^{-1/2}\) by the one-dimensional Fourier integral. Its second-moment sum is \(\lesssim \sqrt{1+\tau}\), by telescoping the differences of the quadratic weights and bounding the first absolute moment of the one-dimensional walk by its root mean square. In the remaining two directions the second-moment sum of the product derivative is also \(\lesssim\sqrt{1+\tau}\), using the walk variance \(2\tau\) times the gradient \(\ell^1\) bound. Integrating in (4) gives \(\|k_s\|_1\le C\) and \(\sum_y |y|^2 |k_s(y)|\le Cs^2\) for the lattice kernel. Periodization can only reduce these upper bounds if distance is measured from zero on the torus. For the sup bound, the Fourier sum of \(|\sin\xi_i|\exp[-\tau\Lambda(\xi)]\) divided by \(N\) is \(O((1+\tau)^{-2})\): for \(\tau\lesssim L^2\) use the Gaussian sum estimate, and for \(\tau\gtrsim L^2\) its \(i\)-factor has no zero mode and gives \(CL^{-4}\exp(-c\tau/L^2)\) for the entire three-dimensional product. Integrating (4) with \(k>2\) gives \(\|k_s\|_\infty\le Cs^{-3}\).

For each translate, take the two nonnegative actual near children
\[
 X_{\pm,z}=\ell_s^{-1}\sum_y k_s^\pm(y)\,
                  \frac{\sigma_{\pi(z+y)}}{F_{\pi(z+y)}}.
\]
Both have crossed gain one to the common \(M_R\). Their parent is their sum; the exact Haar gap is \(\|( \sum_y k_s(y)u_{z+y})\|^2/(4\ell_s^2)\). The children may be divided by their coefficient masses to restore physical unit-mass weights. Those masses before rescaling are comparable to \(h_R^{-1}\), so physical unit-mass source coefficients are bounded by \(Cs^{-3}\), including at most eight folded occurrences of each physical site. The fixed-ratio test \(s/R=\rho\) has crossed gain of order \(h_R\) after that rescaling, and \(W/V_c(R)^2\asymp1\). Consequently (3) compares the actual averaged **normalized** Haar gaps up to fixed factors for this chosen family, not an unweighted ratio with vanishing physical test weight.

The untruncated kernel uses a common near cube of size \(R\), not strict support \(s\). For a shape localized in width \(O(As)\), zero out the coefficients at torus distance greater than \(As\), retaining reflection symmetry and oddness. The tail cost is \(O(A^{-2})\) in \(\ell^1\) by the second moment above. Folding is 1-Lipschitz along lattice paths, so actual near support is within \(O(As)\) of the folded center and never leaves the original near cube. For fixed sufficiently large \(A\), the retained positive and negative masses stay comparable to one. Since every \(u_z\) has unit norm, the change in the square root of the averaged energy is \(O(A^{-2})\) by Minkowski, including the square root of the mass-normalized Haar gap. One can choose \(A\) large for a *supplied positive gap*, then choose \(\rho\) sufficiently small if a specified inner-to-outer geometry is desired. This truncation is additive, not a multiplicative bound for a sequence with vanishing gap at a fixed permitted truncation. The exact statement (3) uses the untruncated common-cube profile.

## The remaining original-model frequency lower

Summing (2) over the three coordinates avoids spin-direction zeros at small frequency. For \(s\to\infty\), its multiplier is bounded above by \(C\min(a^2,a^{2-4k})\) with \(a=s|\xi|\) for \(\xi\neq0\), and bounded below on any fixed nonzero band \(c_1\le a\le c_2\). The upper uses \(\Lambda(\xi)\asymp|\xi|^2\) on the torus fundamental cube; the lower uses \(\sum_i\sin^2\xi_i\asymp|\xi|^2\) on that shrinking lattice band. Because \(\sum p=1\), a positive lower bound for the sum of the three odd-profile energies along a subsequence is **equivalent** to a positive lower bound, along a subsequence, for the mass in some such band. A large pure zero mode does not count. In particular at fixed \(s/R=\rho\) this is an actual nonzero \(O(1/R)\) marked DSS band, not ordinary magnetic low-frequency power. The historical SQ comparison, positive mixed test weight and nearest-neighbor energy estimate do not give such a band lower. On the conditional positive Coulomb branch the actual \(p(\xi)\le D_*\to0\) excludes it, since the band contains only a bounded number of frequencies. Thus a proof of the band floor from further critical information would also exclude that branch. No countermodel is used in this criterion.

Finally, at outer dilation \(R\mapsto2R\) the actual \(M_R\), per-site \(F_x\), and marked spectral probabilities change. Formula (3) uses the **same physical \(M_R\) and the same actual \(p\)**, and pays the near-profile part of transport only. Even smooth positive far reweighting that is pointwise comparable permits comparison of norms only for the same signed physical source. Re-normalizing the site responses against the new far source can mix Fourier modes and requires its own original-model estimate. Neither (3) nor ordinary low-frequency doubling of the spin structure factor supplies it.
