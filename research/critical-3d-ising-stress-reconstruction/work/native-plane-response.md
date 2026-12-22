# The microscopic plane spectrum, the magnetic mass measure, and the sharp energy excess

Take the critical nearest-neighbor free state and the single-window convention of the [foundation](../input/foundation.md). Put \(R=1/a\), \(b=b(a)\), \(s_a=1/(b^2R^5)\). The following fixed finite measure \(\nu\) on \([0,1]\) uses only the unchanged lattice two-point function \(G\):
\[
 m_k=\sum_{z\in\mathbb Z^2}[G(0,z)-G(2k,z)],\qquad
 \int\lambda^{2k}d\nu=m_{k+1}-m_k,\qquad m_0=0.
\]
Its construction and the fixed-layer polynomial energy formula are in [the true plane logarithm](sharp-plane-logarithm.md). The variable \(\lambda\) is a **one-step microscopic** transfer eigenvalue. We prove that along *every* window-normalized magnetically convergent sequence the dilated finite-energy part of this same measure recovers the entire regular two-point mass measure:
\[
 \boxed{\displaystyle
 s_a^{-1}(-R\log\lambda)_*\nu\ \longrightarrow\ d\eta(m)
 \quad\text{vaguely on }[0,\infty),\qquad
 K(r)=\int_{[0,\infty)}\frac{e^{-mr}}{4\pi r}\,d\eta(m).}       \tag{1}
\]
In particular the convergence tests smooth functions nonzero at mass zero. A white-noise contact in the limiting covariance is allowed and is invisible at positive time. There is no uniform trace-envelope hypothesis in (1). The energy results below, involving actual sharp spin polynomials, use the stronger trace convergence where stated.

## Controlling the remote transverse plane at the window normalization

We need cancellation at transverse infinity even when the window susceptibility is much smaller than \(R^2\). For a primitive coordinate or face-diagonal reflection normal \(v\), let \(q_v(j)=G(jv)\). It is nonincreasing for integer \(j\ge0\) by the reflection comparison. With \(D_v=\tau_v+\tau_{-v}-2\), there are positive constants \(c,C\), depending only on a fixed positive projection fraction, such that on a dyadic annulus \(|x|\asymp L\) with \(|v\cdot x|\gtrsim L\),
\[
 |D_vG(x)|\le C L^{-2}
       [q_v(\lfloor cL\rfloor)-q_v(\lceil CL\rceil)].                 \tag{2}
\]
It is enough throughout to take \(L\) sufficiently large. In the usual two-point reflection proof, place a cut between the two sites with both depths comparable to \(L\), keeping an integer number \(l\asymp L\) of transfer steps in the gap. The two endpoint vectors are the single reflected-spin states at reserved depths comparable to \(L\). Tangential displacement is allowed. In the mixed spectral measure the centered difference costs \(\lambda^{l-1}(1-\lambda)^2\); for integers \(d\asymp l\),
\[
 \lambda^{l-1}(1-\lambda)^2\le C l^{-2}(1-\lambda^d),\qquad 0\le\lambda\le1.
\]
For example use \(1-\lambda^d\ge c\min(1,d(1-\lambda))\) and split at \(l(1-\lambda)=1\). Apply spectral Schwarz with this positive multiplier. For each endpoint the squared norm with the reserved factor \(1-P_v^d\) is its reflected diagonal correlation minus that correlation with the reflected pair separated by \(d\) more full \(v\)-steps. The two arguments are \(jv,(j+d)v\), with \(j\asymp L\); reflecting a lattice spin across a coordinate or face-diagonal lattice mirror keeps this displacement an integer multiple of \(v\). By monotonicity each difference is bounded by the bracket in (2). This retains the difference of the diagonal correlations in the [original two-sided reflection estimate](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/critical-exterior-variance-power.md).

Let \(e\) denote the normal to our original coordinate plane. At \(x=(h,z)\), \(|z|\asymp L\), \(|h|\le c_0L\) with \(c_0\) sufficiently small, take a dominant transverse axis \(w\). The normals \(w,w+e,w-e\) are good also at bounded neighboring shifts. The identity
\[
 2D_e=D_{w+e}+D_{w-e}-2D_w-D_wD_e
\]
bounds \(D_eG\) by (2), treating the last term as three shifted \(D_w\)'s. Use the sum of the brackets over the finite list of possible normals, with common \(c,C\). Reflection evenness in \(h\) and telescoping twice give, for \(0\le n,n'\le c_0L\),
\[
 |G(n,z)-G(n',z)|
 \le C (1+n+n')^2 L^{-2}
 \sum_v [q_v(\lfloor cL\rfloor)-q_v(\lceil CL\rceil)].
\]
After summing an annulus its area cancels \(L^{-2}\). The dyadic annular brackets sum to at most \(C\sum_v q_v(\lfloor c' L_0\rfloor)\) for \(L\ge L_0\): choose a fixed dyadic ratio \(2^J>C/c\), enlarge the upper argument to a later lower argument, then telescope at lag \(J\). Consequently for \(L_0\ge C(1+n+n')\)
\[
 \sum_{|z|\ge L_0}|G(n,z)-G(n',z)|
 \le C (1+n+n')^2\sum_v q_v(\lfloor c' L_0\rfloor).                 \tag{3}
\]
Using just the \(C/|z|\) infrared ceiling in (3) would lose the relative scale needed for (1).

Fix \(0<u<t\) and take \(k=\lfloor tR\rfloor,j=\lfloor uR\rfloor\). On \(|z|\le AR\) the window-rescaled layer difference involves only positive separated normal heights. The original [local uniform convergence on separated compacts](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md) applies to \(b^2R^6G\). By (3), the limsup contribution of \(|z|>AR\) to \(b^2 R^4(m_k-m_j)\) is at most \(C_t\sum_v K(c' A|v|)\), which tends to zero by magnetic clustering or the large-distance radial bound in the foundation. This order of the two limits also covers a pure contact tangent. Thus polar integration gives
\[
 b^2 R^4(m_k-m_j)\longrightarrow
  2\pi\int_{2u}^{2t}rK(r)\,dr.                                       \tag{4}
\]
Indeed on a disk of radius \(A\) the two radial integrals have upper endpoints \(\sqrt{A^2+4u^2}\) and \(\sqrt{A^2+4t^2}\); the extra interval costs at most \(C_t\sup_{r\ge A} K(r)\). Positive base time avoids the possibly divergent surface variance at the origin.

The piecewise linear interpolation of \(m_k\) is concave, since its slopes are the moments of \(\nu\). Its forward slopes at \(k=\lfloor tR\rfloor\), multiplied by \(b^2R^5\), are squeezed between finite secants to either side of \(t\) using (4), with rounding in the secant endpoints allowed. Their limit, locally uniform in \(t>0\) by monotonicity and continuity, is
\[
 \frac1{s_a}\int\lambda^{2\lfloor tR\rfloor}\,d\nu
       \ \longrightarrow\ 8\pi t K(2t)=\int e^{-2tm}\,d\eta(m).
\]
Replacing the integer exponent by \(2tR\) follows by the same squeeze. Damping at any fixed positive time makes these finite measures tight at large mass by the bound at half that time. Laplace uniqueness followed by removal of the damping on compact tests proves (1). Ordinary weak convergence on sets with endpoints carrying atoms is not asserted.

Once the variance-one window is specified, its variance also determines the remaining coefficient of the contact. Indeed the contribution of the regular kernel to that variance is determined by (1); subtract it from one and divide by \(\int\psi^2\). This identification of the full covariance uses an ordinary volume measurement in addition to the positive-time plane data.

## A finite native criterion for all bulk Ward contacts

Take any fixed \(d\ge1\) and write \(n=\lfloor R\rfloor\), \(L(j)=m_{j+1}-m_j>0\). Using just \(2d+1\) real plane readings at a given scale, form
\[
 D_{d,n}=\det\left[\frac{L((1+i+j)n)}{L(n)}\right]_{i,j=0}^{d}\ \ge 0.
\]
It is a Gram determinant of the powers of \(\lambda^{2n}\) under the probability measure \(\lambda^{2n}d\nu/L(n)\). If \(D_{d,n}\to0\) along any set of real spacings tending to zero, the adaptive original-spin tensor of [the normalized Ward construction](normalized-ward-flow.md) gives the full mixed bulk Ward distribution on every magnetically convergent sequence of these spacings. To prove this, take an actual field limit. When \(K\ne0\), (1) and the positive-time Laplace convergence above take the determinant to the same Gram determinant of the powers of \(e^{-2m}\) under the probability proportional to \(e^{-2m}d\eta\). Its vanishing gives a nonzero polynomial of degree at most \(d\) vanishing almost everywhere under that measure. Strict monotonicity of \(e^{-2m}\) then gives at most \(d\) finite masses. Possible contact is retained. [Finite-spectrum Ising rigidity](finite-spectrum-rigidity.md#higher-moments-and-stress) yields Gaussianity. If \(K=0\), the tangent is already pure Gaussian contact by the [native contact splitting](../input/foundation.md). Compactness puts the whole indicated set of meshes at vanishing distance from the Gaussian subset, the precise hypothesis of the adaptive tensor result. Field-law uniqueness is unnecessary.

For instance \(L(n)L(3n)/L(2n)^2\to1\) is sufficient by \(d=1\) and \(L(2n)\le L(n)\). Already \(L(2n)/L(n)\to1\) suffices: under the same tilted probability, \(\lambda^{2n}\in[0,1]\) then has mean tending to one and variance tending to zero. The latter condition includes a slowly varying \(L(n)\) tending to zero, allowing a vanishing classical amplitude. No saturation of these native inequalities is asserted for the critical model.

The criterion can use finite spin regions at every scale. Replace each \(L(j)\) by the sum over \(|z|_\infty\le n^2\) of \(G(2j,z)-G(2j+2,z)\). For \(n\le j\le (2d+1)n\) the [uniform reflected-layer tail](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/rotation-spectral-reserve.md) bounds the error by \(C_d/n\). Window comparison and the [original susceptibility lower bound](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md) give \(s_a\ge cR^{-2/3}\), so this error is \(o(s_a)\). In the common denominator add \(n^{-1}\) to the truncated reading for \(L(n)\). Its summands are nonnegative by reflection comparison. On any tangent with nonzero regular part the normalized matrix has the same limit. On a pure-contact tangent Gaussianity is automatic. Therefore vanishing of this finite-region determinant still suffices, even though the truncated matrix need not be positive. No Monte Carlo or finite-size extrapolation is involved in the implication.

## A positive increasing test at the original mesh

There is also a finite-plane test for a **positive exponential mass moment**, allowing infinitely many masses. It connects (1) to [the exponential-moment Ward branch](analytic-mass-ward.md) and the [independent Gaussian rigidity and axial test](https://github.com/TheorySwampland/ising-model-cache/blob/da7de22092e9695a80547e910cc114aae14c6fda/research/critical-3d-ising-uniqueness-source-flow/work/ultraviolet-magnetic-spectrum.md). Let \(n=\lfloor R\rfloor\), \(L(j)=m_{j+1}-m_j\), fix \(a_0>0\), and put \(\alpha=1+a_0/2\). Form the statistic
\[
 W_{R,M}=s_a^{-1}\sum_{k=0}^M \frac{(\alpha)_k}{k!}
                \sum_{j=0}^k(-1)^j\binom{k}{j}L((j+1)n).
\]
Here \((\alpha)_k\) is the rising factorial. Before any limit each inner sum is exactly \(\int x(1-x)^k d\nu\) for \(x=\lambda^{2n}\). Thus the statistic is nonnegative and increases with the order **at the same mesh**. Along an actual magnetically convergent sequence, positive-time Laplace convergence gives each fixed-order limit with \(x=e^{-2m}\) and measure \(d\eta\) in this integral. The increasing sum of these limits is \(\int e^{a_0m}d\eta\), by the binomial series. No control of high derivatives of magnetic moments is used.

One explicit finite statistic uses \(M=\lfloor(\log n)/5\rfloor\) and truncates the transverse sum of every \(L(j)\) to \(|z|_\infty\le n^2\). Its difference from \(W_{R,M}\) is \(o(1)\) on all sufficiently fine real meshes. Indeed the native centered second-difference bound \(C|z|^{-3}\) for \(|z|\gg j\), summed from normal height zero using reflection evenness, gives \(|G(2j,z)-G(2j+2,z)|\le C(j+1)|z|^{-3}\). Summing the tail costs \(C(j+1)/n^2\) uniformly for \(j\le (M+1)n\). After division by \(s_a\ge c n^{-2/3}\), all binomial coefficients together cost at most \(C_\alpha n^{-1/3}(1+M)^{C_\alpha}2^M=o(1)\), with natural logarithms. The finite sum uses expectations in the original infinite-volume state at finitely many offsets.

Consequently boundedness of this specified statistic on a family of meshes implies Gaussianity of **every** magnetic tangent on that family and supplies the [adaptive native bulk Ward stress](normalized-ward-flow.md) there. On a convergent sequence to any non-Gaussian tangent the statistic diverges to positive infinity. The same divergence is uniform over all sufficiently large real radii with \(3-\mathbb E X_a(\psi)^4\ge\delta>0\): a bounded contrary sequence would have a magnetically convergent subsequence retaining that positive gap. Across one convergent sequence finiteness of the positive mass moment conversely allows some sufficiently slow order \(M(R)\uparrow\infty\), bounded above by \((\log n)/5\), with bounded statistic, by fixed-order convergence and a diagonal choice. A Gaussian tangent need not have a finite exponential mass moment. The explicit log-order statistic has not been bounded for the actual critical model.

## A strict energy excess for the native sharp magnetic Hamiltonian

An existing independent lattice calculation already identifies the classical Coulomb amplitude \(A_c\) (possibly zero) at the \(R^{-5/2}\) normalization and gives an original positive spectral reserve. We use the [critical Stieltjes sum rule and reserve, equations (3), (10), (13)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/rotation-spectral-reserve.md) in its critical, thermally defined zero-transverse-momentum convention. In particular, if \(\rho\) denotes its finite positive measure pushed from the Stieltjes variable \(t\) to the one-step eigenvalue \(\lambda\), where \(t=\lambda^{-1}+\lambda-2\), then
\[
 \int d\rho=\gamma=2[\coth(2\beta_c)-G(e)],\quad
 \rho(\{1\})=4\pi A_c=:d_0,\quad \rho((0,1))>0.
\]
There is no mass at \(\lambda=0\). Equation (13) there at layer number \(2k+1\) says \(m_{k+1}-m_k=\int\lambda^{2k+1}d\rho\). Hausdorff moment uniqueness therefore identifies exactly \(d\nu=\lambda d\rho\). In particular the same fixed plane measure enters (1) and the sharp Hamiltonian coefficient
\[
 c_H=\int\frac{-\lambda\log\lambda}{1-\lambda^2}\,d\rho.
\]
Since \(\rho\) has positive mass in \((0,1)\), the three inequalities are strict:
\[
                    d_0<m_1<2c_H<\gamma .                            \tag{5}
\]
For the middle and last inequalities put \(h=-\log\lambda>0\); the respective integrands are \(e^{-h}<h/\sinh h<1\). Thus the positive one-step plane energy, the **true** unbuffered row Hamiltonian, and the calibrated-single-translation site flip of [the local face](local-normal-face.md) have different sharp double-contact coefficients even in vacuum: respectively \(m_1,2c_H,\gamma\) after the common \(s_a\) factor. For the first two, both whole-plane charges kill the vacuum and their double commutator is twice the polynomial Dirichlet pairing. For the third use [the exact flip calculation](plane-dipole-contact.md#two-commutators-and-a-strictly-local-face-comparison). The comparison already holds with one nonzero linear trace on both marked slots. It preserves the separate original unit single-commutator normalization; a sharp double contact alone cannot identify the correct Hamiltonian.

## Removal by a shrinking physical time buffer

Let \(H_a=-a^{-1}\log P\) and take a real row polynomial \(F\) in finitely many sharp magnetic traces, including powers and overlapping supports. Denote by
\(\mathcal D(F,F)=\sum_{i,j}(\int f_i f_j)\,\mathbb E[\partial_iF\,\partial_j F]\)
the derivative contraction at the limiting sharp fields. For fixed integer \(k\) the [sharp spectral energy result](sharp-plane-logarithm.md) yields on its surface selector
\[
 s_a\langle F,H_aP^{2k}F\rangle\ \longrightarrow\
 \mathcal D(F,F)\int\lambda^{2k}\frac{-\log\lambda}{1-\lambda^2}\,d\nu.
\]
Taking \(k\to\infty\) on the right gives \(d_0\mathcal D(F,F)/2\). If \(A_c=0\), then \(s_a\to0\) by the classical covariance result and the window integral. Positivity and monotonicity now give both of the following on the trace selector: the unbuffered unscaled \(H_a\) energy diverges whenever \(\mathcal D(F,F)>0\), whereas for **any** \(k_R\to\infty\) the energy with \(P^{2k_R}\), multiplied by \(s_a\), tends to zero. This identifies the divergent scale without determining its finite remainder.

If \(A_c>0\), write \(I_\psi=\iint\psi(x)\psi(y)|x-y|^{-1}\,dx\,dy\). The existing classical result gives \(s_a\to s_0=A_c I_\psi>0\); every window-normalized limit has the full covariance \(1/(I_\psi |x|)\) with no contact by the infrared bound. The Coulomb Ising rigidity in the [foundation](../input/foundation.md), using its corrected Gaussian criterion, gives the Gaussian law. The uniform lattice bound \(b^2R^6G(x)\le C R/(1+|x|)\) makes transverse surface traces integrable uniformly. In particular, the hypotheses used in the fixed-layer sharp polynomial formulas and their Taylor estimates hold on all real spacing sequences here. The corresponding bulk [native stress](normalized-ward-flow.md) exists in this branch. On the whole mesh family, for every \(k_R\to\infty\) with \(k_R/R\to0\),
\[
 \langle F,H_aP^{2k_R}F\rangle\longrightarrow
       \frac{d_0}{2s_0}\mathcal D(F,F)
        =\frac{2\pi}{I_\psi}\mathcal D(F,F).                          \tag{6}
\]
Polarization gives the mixed form for any two polynomials. Thus (5) identifies a strictly positive additive excess \((c_H-d_0/2)\mathcal D(F,F)/s_0\) in the unbuffered energy when the derivative norm is positive.

For (6), monotonicity bounds the limsup by any fixed microscopic \(k\), then by \(k\to\infty\) as above. For a lower bound use instead \(\lfloor\delta R\rfloor\) on both sides with fixed physical \(\delta>0\). The transfer correlator at any positive time converges to the two-row continuum moment: the traces converge jointly by the uniform integrable surface bound (Wick domination controls all internal pairs, even within one row). Buffered first derivatives converge there as well: the positive energy spectral measures of the finite-norm states are uniformly bounded in mass, their Laplace transforms converge for positive time, and the multiplier \(E e^{-2\delta E}\) is continuous and vanishes at infinity. Rounding by one transfer step only changes this damped multiplier uniformly by \(o(1)\). Finally let \(\delta\downarrow0\). For the Coulomb covariance the spatial Fourier kernel between two rows is \((4\pi/I_\psi)e^{-t|p|}/(2|p|)\) in unitary Fourier pairing. Its negative first time derivative at zero is \((2\pi/I_\psi)\int f g\); the smooth tests justify differentiation. In each Gaussian pairing only edges crossing between the rows vary with time. Selecting one such edge and summing the remaining pairings gives exactly the derivative contraction in (6).

The measure identity (1) concerns the original magnetic covariance with the precise window normalization. Equations (5) and (6) constrain the assignment of an actual normal charge to a patch. They do not yet control a finite local stress remainder on free three-dimensional magnetic sources in the general branch.
