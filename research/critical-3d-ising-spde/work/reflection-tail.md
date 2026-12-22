# The tail of the local Laplacian reflection energy

2026-11-30. Use the nearest-neighbour critical free state in three dimensions and write \(\chi_N=\sum_{|x|_\infty\le N}G(x)\), \(S_N=\chi_N/N^2\) for real \(N\ge1\). For a compact smooth \(g\) supported strictly in the positive half-space of any coordinate or face-diagonal mirror, let \(e_R(g)\) be the physical reflection norm squared of \(R^{-5/2}\sum_x R^2(-\Delta_{\rm lat})g(x/R)\,\sigma_x\). The bound at the **same starting scale** is
\[
 \boxed{\displaystyle
 \sum_{j\ge a}\sup_{2^j\le R\le2^{j+1}}e_R(g)\le C_g S_{2^a}.}        \tag{1}
\]
The constant is uniform for a bounded smooth family on a compact positive-half-space set with fixed margin. Translated lattice mirrors have the same estimate. It holds for every sufficiently large \(a\) and uses neither a power law nor an assumption on \(D_R\). The mirror observables, plane positivity, and transfer measures below are those of the [nine-mirror reflection norm](reflected-laplacian.md).

## Paying only for distant layers

Two native susceptibility bounds suffice. The sliding-scale infrared theorem gives \(S_r\le C S_H\) at \(r\ge H\). Monotone \(\chi_r\) also gives \(S_r\le(H/r)^2S_H\) for \(1\le r\le H\). The spatial MMS inequality with the cube sum yields
\[
          G(x)\le C_b\,S_H/|x|\qquad (|x|\ge bH,\quad H\ge H_0)         \tag{2}
\]
for each fixed \(b>0\). Indeed \(G(x)\le q(|x|_\infty)\), \(q(n)=G(ne_1)\), and the cube has at least \(cn^3\) sites with \(\ell^1\) norm at most \(n\) and two-point function at least \(q(n)\). Hence \(q(n)\le C S_n/n\); apply the two scale comparisons just stated. In particular \(S_H\ge H^{-2}\) by the spin diagonal. [Aizenman–Duminil-Copin, Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5) · [Original-state susceptibility and spatial estimate (W3)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/native-critical-rate.md)

Recall \(U=P*(-\Delta_{\rm lat})\sigma\) with the fixed cubic binomial filter, \(K(x)=\langle U_0 U_x\rangle\), and \(B_v(t)=\sum_{z\in\Lambda_v} [t^2/(t^2+|z|^2)]K(tn+z)\) for \(n=v/|v|\), \(t=k/|v|\), \(k\in2\mathbb Z\). This is nonnegative for \(t\) greater than the fixed support threshold. For each of the nine normals,
\[
                \sum_{\substack{k\in2\mathbb Z\\t\ge2H}}t^2 B_v(t)
                \le C S_H.                                              \tag{3}
\]
To see this, take the smooth cutoff \(\eta\) of the earlier proof nonincreasing in the absolute argument. In its summation-by-parts identity (5) use \(F_T-F_H\), \(T\ge2H\). The left side has nonnegative weights \(c_v t^2[\eta(t/T)-\eta(t/H)]\). The difference vanishes for \(|t|\le H\), which eliminates all possibly unaligned small-support errors.

For the nonoscillating part of each \(F_U\), \(U=H,T\), the discrete bi-Laplacian vanishes in \(|x|\le U-O(1)\) by the fourth-power identity of the nine mirrors. On dyadic annuli of radius \(r\ge U/2\) each remaining summand is \(O(r^{-2})\) inside a slab with \(O(Ur^2)\) sites. Using (2) gives a total \(C S_U\sum_{r\ {\rm dyadic}\ge U/2} U/r\le C S_U\). In particular the two endpoints together cost \(C S_H\).

For each oscillating term the difference of the two weights itself vanishes at \(|x|\le H\) before applying the finite filters. One modulated binomial factor takes eight differences. On \(H-O(1)\le |x|\le T/2\) the term with upper cutoff \(T\) has magnitude \(O(|x|^{-6})\), giving \(O(H^{-4} S_H)\) after multiplication by \(G\) and annular summation. On \(|x|\ge U/2\) the term with cutoff \(U\) costs \(O(U^{-4}|x|^{-2})\) on the same enlarged slab, which contributes \(O(U^{-4}S_U)\). This accounts also for the transition of the lower cutoff. All differences and displacements here have fixed lattice range. The derivative bounds that give these estimates are those immediately after (5) in the preceding proof. Fatou as \(T\to\infty\), keeping \(t\ge2H\), now gives (3).

## The transfer measure and the starting index

For any one of the at most two layer classes of a mirror, use its delayed joint transfer measure \(\mu_d(dr,dp)\) from (7) of the preceding proof. Set \(\rho=-\log|r|+|p|\) with \(\rho=\infty\) at \(r=0\), where \(|p|\) is distance to zero in the transverse dual torus. The localized form of its inverse fifth moment is
\[
            \int_{\rho\le c_0/H}\rho^{-5}\,d\mu_d\le C S_H.             \tag{4}
\]
For a given \(0<\rho\le c_0/H\) take even forward steps in (7) whose physical layer distances \(t\) lie between \(b/\rho\) and \(2b/\rho\), with \(b>0\) fixed small and \(c_0\) sufficiently smaller. These belong to (3), have \(t|p|\le1\) and transfer multiplier at least a fixed positive constant, including the fixed initial delay. Their number is at least \(c_v/\rho\), uniformly for large \(H\). The transverse Fourier multiplier is at least \(c_v t^2\) by (6) of the preceding proof, and the extra layer weight is \(t^2\). The sum is therefore at least \(c'_v\rho^{-5}\). A zero-frequency atom has infinite cost. Positive integration proves (4).

Take \(N=2^a\). For the smoothed source the estimate following (9) of the preceding proof bounds the dyadic tail, including the in-block supremum, by a constant times
\[
       \sum_d\int \rho^{-5}\min\{1,(N\rho)^{-m}\}\,d\mu_d              \tag{5}
\]
for any fixed \(m>2\), with the integrand zero at \(\rho=\infty\). Indeed tangential smoothness supplies any power of \(1+R|p|\), and the positive-half-space distance supplies an exponential in \(R(-\log|r|)\). Bound their product by \(C_m(1+R\rho)^{-m-6}\) and sum \(R^5(1+R\rho)^{-m-6}\) over dyadic \(R\ge N\).

The part \(\rho\le c_0/N\) costs \(C S_N\) by (4). On \(2^k c_0/N<\rho\le 2^{k+1}c_0/N\), while \(H=N/2^{k+1}\) remains large, apply (4) with that \(H\). The corresponding contribution to (5) is at most
\[
        C_m\,2^{-mk} S_{N/2^{k+1}}
                  \le 4C_m\,2^{-(m-2)k} S_N.                          \tag{6}
\]
This last step needs only monotonicity of the *raw* truncated susceptibility and avoids shrinking the starting scale in (1). Frequencies above a fixed positive threshold contribute \(O_m(N^{-m})\) by the finite mass of \(\mu_d\). The original source differs from its binomial smoothing by an ordinary second moment \(O(R^{-4})\), whose dyadic tail is \(O(N^{-4})\). Both remainders are bounded by \(C S_N\). This proves (1).

One consequence that keeps the ordinary magnetic leg in its physical normalization is
\[
 \sum_{j\ge a} S_{2^j}\sup_{2^j\le R\le2^{j+1}}e_R(g)
                 \le C_g S_{2^a}^2 .                                   \tag{7}
\]
It follows immediately by the sliding-scale bound. The ordinary classical second moment of every compact signed magnetic smear, including any fixed smooth Laplacian smear, is at most \(C_g S_R\): dominate its coefficients by a compact box and sum the row bound \(\chi_{cR}\le C_g\chi_R\). Thus \(e_R\le C_gS_R\) and \(m_R=R^{-10}[-\kappa_4(M_R(\varphi))]\le C_\varphi S_R^2\). In the one-versus-three Wick comparison the actual absolute mixed cumulant consequently costs
\[
 C_g(e_R^2+\sqrt{m_R}\,e_R+m_R^{3/4}\sqrt{e_R})
 \le C'_g\big(S_R e_R+\sqrt{m_R S_R e_R}\big),
\]
where \(e_R\) collects the finitely many relevant linear energies. Each Gaussian cross-pairing of the mixed quadratic reflection form is bounded by \(C_g S_R\sqrt{e_R(g_i)e_R(g_j)}\), since its ordinary legs have reflected norm squared at most \(C_g S_R\). These estimates identify the \(S_R e_R\) cost that can be used in a short-window four-point argument. [Cubic Wick expansion](reflected-vertex.md) · [Mixed quadratic reflection form (2)](pair-vertex.md)

## The cost on a weak Coulomb subsequence

The weighted sum of the nine positive plane tails has a sharp normalization on the weak Coulomb records. Assume \(S_T\to0\) and suppose that along a sequence \(H\to\infty\) the native susceptibility-normalized covariance measures satisfy
\[
 \chi_H^{-1}\sum_xG(x)\delta_{x/H}\ \longrightarrow\
                     A_*|y|^{-1}\,d^3y\quad\hbox{vaguely},\qquad A_*>0 .
\]
The [classical four-point summability](pair-vertex.md) gives the first condition. The [weak Coulomb record theorem](../../critical-3d-ising-lorentzian/work/coulomb-scale-selection.md) supplies instances of the second on its stated branch. With the signed aligned layers and coefficients used above, put
\[
 \mathcal P(H)=
 \sum_{v\in\mathcal V} c_v\sum_{k\in2\mathbb Z}
       (1-\eta(t/H))t^2B_v(t),\qquad t=k/|v| .
\]
The small layers have zero coefficient for all large \(H\). On this subsequence,
\[
                 \mathcal P(H)/S_H\longrightarrow 36\pi A_* .          \tag{8}
\]
To prove it, let \(J_0(H)\) denote the nonoscillating endpoint in (5) of the preceding reflection note. Its weight is \(H^2 F(x/H)\) with
\[
 F(y)=\tfrac12\sum_v c_v (n\cdot y)^4|y|^{-2}\eta(n\cdot y)
       =\tfrac32 |y|^2\quad (|y|\le1).
\]
Thus \(F\) is smooth, \(\Delta F(0)=9\), and \(|J_0(T)|\le C S_T\to0\). The oscillating difference between the two endpoints of the cutoff has already been bounded by \(O(H^{-4}S_H)\) uniformly over \(T\ge2H\). Letting \(T\to\infty\) in the exact difference identity yields \(\mathcal P(H)=-J_0(H)+O(H^{-4}S_H)\).

On every fixed rescaled compact set \(P^{*2}*L^2[H^2F(\cdot/H)]=H^{-2}(\Delta^2F)(\cdot/H)+O_F(H^{-4})\). After summation against \(G\) the error divided by \(S_H\) vanishes, by the fixed-ratio susceptibility bound. The outer part \(|x|\ge MH\) has absolute size at most \(CS_H/M\) from the same dyadic slab count as in (3). Vague convergence and then \(M\to\infty\) give
\[
 J_0(H)/S_H\longrightarrow A_*\int |y|^{-1}\Delta^2 F(y)\,d^3y
                            =-4\pi A_*\Delta F(0).
\]
The distributional identity uses \(\Delta |y|^{-1}=-4\pi\delta_0\). It extends to this \(F\) by a radial cutoff tending to one, since \(F\) and its derivatives through order four are \(O(|y|^{-2})\) in the union of fixed-width slabs at infinity. This proves (8).

For each fixed \(\lambda>2\), convergence of the same measures gives \(S_{\lambda H}/S_H\to1\) and the same Coulomb tangent at \(\lambda H\). Hence \([\mathcal P(H)-\mathcal P(\lambda H)]/S_H\to0\). By positivity the sum of all \(c_v t^2B_v(t)\) with \(2H\le |t|\le\lambda H\) is \(o(S_H)\), even though the full positive tail is asymptotic to a nonzero multiple of \(S_H\). This calibrates the plane quantity used in (3); (8) makes no lower-bound assertion for an individual compact test in (1).

A lattice Gaussian comparison describes the precision of the compact-test bound itself. Let \(C_m=(L+m^2)^{-1}\) on \(\mathbb Z^3\) and take the centered Gaussian scalar field with covariance \(C=\sum_{k\ge1} k^{-2} C_{2^{-k}}\). This covariance is a positive sum of nearest-neighbour free covariances and has all nine mirror positivities. For the resulting susceptibility, \(S_{2^a}\asymp 1/a\). Indeed the mass-\(m\) box sum is at most \(C\min(N^2,m^{-2})\), and is at least \(cN^2\) for \(mN\le1\) by comparison with \(m=1/N\) and the massive lattice Green scaling limit. The latter follows by changing variables in its Fourier density \([m^2+2\sum_i(1-\cos k_i)]^{-1}\) against smooth compact smears. In the upper bound the modes \(k<a\) contribute only \(O(a^{-2})\) after division by \(2^{2a}\), while \(\sum_{k\ge a}k^{-2}\asymp a^{-1}\).

Now fix \(g\ge0\) smooth and nonzero strictly on the positive side. At separated reflected supports the contact terms in \(L^2 C_m=L\delta_0-m^2\delta_0+m^4 C_m\) vanish exactly. Every mass therefore makes a nonnegative contribution to \(e_R(g)\). At \(R=2^j\), retain just \(m=2^{-j}\). Its contribution divided by \(j^{-2}\) converges to \(\langle\Theta g,(-\Delta+1)^{-1}g\rangle>0\) by the same Fourier scaling. Thus \(\sum_{j\ge a}e_{2^j}(g)\ge c_g/a\), matching (1) for this fixed compact test. This compares the information of the two-point and reflection assumptions alone. The calculation imposes none of the native Ising current constraints.
