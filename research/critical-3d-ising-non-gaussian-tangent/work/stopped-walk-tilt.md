# The stopped walk differs from a simple walk by an endpoint tilt

This compares the deterministic walk in [Astra's stopped response](https://github.com/TheorySwampland/ising-model-cache/blob/53a5b50ad5299b3499fca139a1bb3eb42612c0aa/research/critical-3d-ising-ope-scale/work/stopped-scale-response.md) to the ordinary nearest-neighbor walk, with the same physical \(F_x=\langle\sigma_x M_R\rangle_c\) and fixed smooth positive far source. It removes the inhomogeneous path weight to order \(O((r/R)^2)\) if the endpoint tilt is retained, not the signed nonlinear forcing.

Write \(M_R=\sum_a b_R(a)\sigma_a\) for the unit-mass sampled smooth far profile. On the buffered near SQ window \(F_x\asymp h_R\). Moreover,
\[
 |F_{x+e}-F_x|\lesssim h_R/R,\qquad
 |F_{x+e}+F_{x-e}-2F_x|\lesssim h_R/R^2
 \tag{1}
\]
for any coordinate unit \(e\). Shift the lattice variable in the convolution \(F_x=\sum_a b_R(a)G_c(x-a)\) to take each difference on \(b_R\), whose first and centered second differences have \(\ell^1\) sizes \(O(R^{-1})\), \(O(R^{-2})\). All labels in those enlarged supports remain separated and have \(G_c(x-a)\le C h_R\) on the same SQ history. This does not assume gradients of point two-point functions.

Let \(\tau\) stop either at the first exit of a cube of side \(3r\), or at that exit or at a specified site in it, as in the Astra comparison. Let \(\mathbb P_x^0\) be simple random walk, and \(\mathbb P_x^P\) the \(F\)-walk from its kernel \(P(x,z)=F_z/H_x\) with \(H_x=\sum_{z\sim x}F_z\). Every stopped path has exact likelihood ratio
\[
 \frac{\mathrm d\mathbb P_x^P}{\mathrm d\mathbb P_x^0}
 = \frac{F_{X_\tau}}{F_x}
   \prod_{j<\tau}\frac{6F_{X_j}}{H_{X_j}} .
 \tag{2}
\]
The product uses the same unrestricted six neighbors as the native equation. By (1) each log factor is \(O(R^{-2})\) uniformly, while the endpoint factor is bounded on this window.

The simple walk has \(E_x^0\tau\lesssim r^2\) uniformly, by stopping the squared distance martingale at the box exit (killing at a site only reduces the time). Markov's inequality at time \(Cr^2\) followed by the Markov property gives a geometric tail in blocks of \(Cr^2\). Thus \(E_x^0[\tau e^{c\tau/r^2}]\lesssim r^2\) for a fixed small \(c>0\). For \(r/R\) sufficiently small, \(|e^u-1|\le |u|e^{|u|}\) in (2) gives
\[
 \sup_{\|f\|_\infty\le1}
 \left|
 E_x^P f(X_\tau)
 -\frac{E_x^0[F_{X_\tau} f(X_\tau)]}{E_x^0 F_{X_\tau}}
 \right|
 \lesssim (r/R)^2 .
 \tag{3}
\]
For this bound one can first compare with the unnormalized endpoint weight \(F_{X_\tau}/F_x\); the same error at \(f=1\) proves its mass is \(1+O((r/R)^2)\). Both statements also apply against bounded vector-valued observables (or directly by the likelihood bound). Dropping the endpoint tilt costs \(O(r/R)\), since \(|F_{X_\tau}/F_x-1|\lesssim r/R\) by (1). The estimates hold with or without the pinned site and uniformly in the translating near cell while its window remains SQ.

In particular the shell pair functional and the common exit Gram vector can be computed with a simple-walk harmonic measure and the precise endpoint factor, to \(O((r/R)^2)\). At fixed positive \(\rho=r/R\), this is an \(O(\rho^2)\) error, not an \(o_R(1)\) error; it is smaller than a proposed gap only if that gap dominates this bound or the endpoint correction is kept exactly. The identity does not estimate the signed Green sum of compensated triple/quintuple observables. Nor does it turn a stopped harmonic measure on a shell into a uniform near parent profile or transfer the readout when the far source moves.
