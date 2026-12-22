# A separated-patch commutator with a shrinking transfer buffer

Use the original positive normal transfer P, K=(I−P²)/(2a), and its transverse positive pieces K_a(k) from [the additive plane construction](sharp-time-energy.md). Take the actual critical sequence from [the plane-trace derivation](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/actual-plane-trace.md). On its magnetic moment subsequence the normalized sharp-time traces S_f=(R/A_R)∑_y f(y/R)σ_y have bounded ordinary Hilbert norms for fixed smooth compactly supported f. The normalized covariance g_R(z)=R³G(z)/χ_R converges uniformly on fixed macroscopic annuli to a nonzero radial Yukawa mixture U(|z|/R), and χ_R≳R^{3/2}. Here and below derivatives of U have physical coordinates. Infinite free sections are taken at fixed mesh as in the referenced results.

Choose real nonnegative smooth transverse traces f,g, neither zero, with supports in small disks separated by positive distance along the first transverse coordinate. Choose compact smooth profiles k,l, also separated by positive distance, such that k=1 near supp f and l=1 near supp g, with k g=l f=0. Let e denote the normal direction and w the first transverse lattice direction. Set j=⌊R^{1/8}⌋ and m=⌊R^{15/16}⌋. In ordinary lattice row-matrix elements define
$$
 C_R=\langle P^j S_f,
  [K_a(k)P^{2m}K_a(l)-K_a(l)P^{2m}K_a(k)]
  P^j S_g\rangle .
$$
This sums only pairs of reveal sites at positive transverse physical separation. Indeed k and l have disjoint supports; for the fixed-order constructions expand each into its positive pieces. An averaged allocation has the same argument using its one-field bounds. All three displayed transfer buffers are original-state buffers. They grow without bound in lattice units while their physical lengths tend to zero. Then
$$
 \boxed{\displaystyle\lim_R C_R
 =\int_{\mathbb R^2\times\mathbb R^2}
 f(u)g(v)\,\frac{U'(|u-v|)}{|u-v|}\,du\,dv <0.}
$$

## Removing the two profile errors

Write V for the direct sum of normalized reveal differences, so K_a(k)=V* k V and V*V=K. The [weighted one-field estimate with a diverging microscopic source buffer](magnetic-face-action.md) gives
$$
 \|k V P^jS_f - V P^j S_{kf}\|^2
  \le C(1+j)\left(\chi_R^{-1/3}\log^{4/3}(2R)+R/\chi_R\right)=:d_R^2 .
$$
The bound also holds for k,g and l,f or l,g. Here kf=f, lg=g and the two crossed products are zero. At h=ma, spectral calculus gives ‖P^m V*‖≤C h^{-1/2} and ‖P^m K‖≤C/h. Thus in the first term of C_R each factor in the inner product can be replaced by P^{m+j}K S_f or P^{m+j}K S_g with norm error at most C h^{-1/2}d_R. In the reverse term *both* factors have norm at most this error. Since the undeformed trace norms are bounded, the resulting total error is O(h^{-3/2}d_R+h^{-1}d_R²). With the displayed choices, d_R=O(R^{-3/16}log^{2/3}(2R)) and h is of order R^{-1/16}. Both errors tend to zero. This leaves precisely the original two-point expression
$$
 \langle S_f,P^{2(m+j)}K^2 S_g\rangle .
$$
In particular the second term (the crossed association of profiles with traces) vanishes by itself. No inverse transfer or fit to a magnetic probe is involved.

## The second time difference at lateral separation

Write τ_v for a one-step shift by the lattice vector v and D_v=τ_v+τ_{−v}−2. Let n=2(m+j). The last expression equals
$$
 R^{-4}\sum_{y,z}f(y/R)g(z/R)
   \frac{R^2}{4}(\tau_{e}^{2}-I)^2
      g_R(z-y,n) .
$$
We justify convergence of the normalized second difference uniformly here, including as n/R→0. In the compact displacement set in question all vectors w,w+e,w−e have scalar product of absolute value at least cR with the displacement when R is large; shrink the two test disks if necessary. For these good reflection directions v, the separated coordinate or face-diagonal transfer bound gives
$$
 \sup |(\tau_v-I)^3 g_R|\le C R^{-3}
$$
on a whole neighborhood of that compact set. To see the third order explicitly, in the separated transfer representation reserve a fixed fraction of the projection length on the two spin legs. Three forward differences insert (Q−I)³ into the remaining order-R powers of the positive contraction Q for the direction v (a full diagonal step advances two diagonal levels). The operator norm costs at most sup_{0≤s≤1} s^{cR}(1−s)³≤C R^{-3}. Reflection Schwarz bounds the remaining legs by C q(c'R), with q the native axial comparison. The rescaling R³/χ_R cancels this factor by R³ q(c'R)≤Cχ_R. This is the same separated moment-measure estimate used for orders one and two in [the native reflection-difference proof](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/critical-exterior-variance-power.md).

Consequently R²D_v g_R converges uniformly there to (v·∇)²U in each good direction. For detail, choose a small fixed physical increment t and an integer b_R≈tR. The centered second difference over b_R steps divided by b_R² is a weighted average of the unit-step centered differences with a normalized triangular kernel. Its difference from D_v g_R is O(b_R R^{-3}) by the third-difference estimate. Multiplying by R² costs O(t); the macroscopic second quotient converges by the uniform covariance convergence. Then send t to zero, using smoothness of U on the annulus.

The bad normal direction e has the exact commuting-shift identity
$$
 2D_e=D_{w+e}+D_{w-e}-2D_w-D_eD_w .
$$
Here R²D_eD_w g_R→0 uniformly because R²D_w g_R converges uniformly to a continuous function, also at its two one-step translates. The three good limits give R²D_e g_R→∂_e²U. Since (τ_e²−I)²=τ_e(τ_e+I)²D_e, the forward quotient in the Riemann sum has this same limit. At zero normal height and nonzero transverse separation the radial derivative is ∂_e²U=U'(r)/r. Each nonzero positive Yukawa mass mixture, including the Coulomb kernel, has strictly negative radial derivative at r>0. This proves the claim.

## Interpretation and the zero-buffer remainder

For the positive pieces that annihilate the vacuum, acting on a magnetic trace inside the patch creates its normal energy derivative; acting on the separated trace has vanishing buffered norm in this calculation. Two such derivatives at distinct transverse positions retain their signed two-point function. The result proves a *nonvanishing* sum over distant patch pairs at the displayed point splitting and in the stated marked magnetic states.

Define the same row matrix element C_R⁰ without the intermediate P^{2m}, retaining its external P^j states. The difference C_R⁰−C_R has the exact insertion
$$
 K_a(k)(I-P^{2m})K_a(l)-K_a(l)(I-P^{2m})K_a(k).
$$
If the unregularized separated-patch commutator vanishes on these states in the limit, this unresolved term has to tend to the *opposite* of the nonzero value calculated above. Conversely, making this term negligible would retain the separated signal. This isolates a definite cancellation obligation at the original normalization. The external states approach the sharp time of the faces as the mesh shrinks; no claim about the unregularized pair commutator on two fixed-positive-distance preparations follows. No multiplication improvement of the patch scores has been included.
