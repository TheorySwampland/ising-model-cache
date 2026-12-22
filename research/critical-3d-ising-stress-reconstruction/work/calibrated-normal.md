# A calibrated local normal face from two velocities

Take time t positive toward the **future bra** on the left of the symmetric transfer matrix. The original normal row spin field is S_R(f)=(R/A_R)∑ f(ay)Z_y. Set a=1/R, d_R=χ_R/A_R=A_R/R³, s_R=χ_R/R², and let e be a fixed transverse unit vector. Use z=y+Le, r=L/R→0, with L≫1. The explicit choice r≈1/log(2+R) below proves the normal contact on every actual magnetic moment subsequence, without a Gaussian hypothesis. When taking a continuum point-split Wick product one can instead send r to zero in sufficiently slow steps.

## Two independent transfer coefficients

In the symmetric row space put
$$
 V_y^{(j)}=(T^j Z_y T^{-j}-T^{-j}Z_yT^j)/2,\quad
 V_y=V_y^{(1)},\quad D_y=V_y^{(2)}-2V_y,\quad
 P_y=\lambda_R V_y+\mu_R D_y,\quad
 \mu_R=2(1-\gamma\lambda_R)/m_1.
$$
These are real skew, spin-odd matrices. Their finite-section conjugation formulas stabilize on finite transverse neighborhoods: a vertical gate conjugation preserves a single-site matrix footprint and a diagonal transverse layer expands it by at most one step. No infinite-volume inverse enters the physical operators. For any fixed even or odd local row matrix O with finite footprint, insertion of O can be expressed in a free outgoing transfer step as ∑_{s'}O(s,s')T(s',b)/T(s,b) on the adjacent original rows s,b. Only spins in the footprint and their one-step neighbors occur, and spin parity is preserved. All finite-section identities pass to the infinite free state at fixed mesh and compact support.

The finite sums of *original* vacuum coefficients are
$$
 \sum_h\omega([V_y,Z_{y+h}])=\gamma=2\coth(2\beta_c)-2G(e_t),
 \qquad \sum_h\omega([D_y,Z_{y+h}])=m_1>0 .
$$
The first commutator has only h=0. For the second identity, use a periodic plane and its total spin S. Per unit area the vacuum expectation of the full commutator for j is the sum of spectral masses weighted by u^{-j}−u^j at transfer eigenvalue u. Indeed the expectation of the two antisymmetrized products is twice the same contribution before the factor 1/2. Taking j=2 minus twice j=1 gives (u^{-1}−u)(u+u^{-1}−2). This is the first moment m₁ in the [original transfer spectral reserve](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/rotation-spectral-reserve.md), which proves strict positivity at β_c. Translation invariance and the stabilized finite spatial stencils identify these vacuum per-area sums with the single-center commutator sums. The low-frequency time slopes of V and D, by contrast, are respectively one and zero in units of the one-step velocity. The low-frequency coefficient of P is λ_R, while its vacuum commutator sum is η_R=γλ_R+m₁μ_R=2−γλ_R.

For real |λ_R|≤C/s_R define the Hermitian face operator
$$
 Q_{\rm kin}(k)=-\frac1{4a}\sum_y k(ay)(V_yP_z+P_yV_z),\qquad
 Q_{\rm sp}(k)=\frac{\lambda_R}{2a}\sum_{y,i}k(ay)\delta_i Z_y\,\delta_i Z_z,
 \qquad \delta_i Z_y=(Z_{y+e_i}-Z_{y-e_i})/2 ,
$$
where i runs over the two transverse axes. Operators centered at y,z commute since their footprints are separated. Subtract the original vacuum mean of Q_kin+Q_sp to define Q_a(k). These subtractions are linear in k. The support is within a physical r+O(a) of the tested patch, and different masks combine linearly. We use k and f smooth and compact in the plane. The two-sided preparations may be any fixed finite products of smoothly smeared original bulk magnetic fields staying a fixed positive time distance from this row, including overlapping unmarked supports. Write their combined product as F with the bra conjugated.

## A time difference on a distant spectator of a centered local matrix

Let H be any one of the finitely many matrices [V_y,Z_{y+h}], [D_y,Z_{y+h}], with its vacuum mean removed. It is a bounded local even matrix with a bounded even two-row spin representation, independent of mesh after translation. If z is separated as above then
$$
 T^j V_z^{(j)} H T^j=(T^j H T^j Z_z-Z_zT^j H T^j)/2 .
$$
Indeed Z_z commutes with T^{-j}H T^j, whose footprint stays near y. This formula is an ordering identity with all outer time evolution still in the original state. It represents V_z^{(j)}H between distant sources as one half the earlier-spin insertion minus one half the later-spin insertion at z, with H retained at time zero and represented on the same two original rows. It holds for j=1,2, including when the spectator is on the outgoing row of that two-row representation at a distant transverse position.

For the scalar H define b_R(p)=⟨H σ_p F⟩/d_R, with p near the displaced mark and at any of the finitely shifted times. There is a strengthened version of [the two-crossing current estimate](tangential-face.md):
$$
 |b_R(p)|\le C_F(q(c rR)+d_R^2)\le C_F r^{-3}d_R^2 .
$$
In that proof two lines must leave the even local monomial. If one ends at the spectator and one at a bulk leg, their factors are q(crR) and d_R. If two lines end at bulk legs, the spectator still has to pair either with a bulk leg (cost d_R) or a local spin (cost q(crR)); the bound before division by d_R is then C d_R²(d_R+q(crR)). This accounts for the third leg and uses all original weights. On the test family d_R≤C. The axial lower comparison summed over a cube of radius comparable to rR gives q(crR)≤C r^{-3}d_R². The bounds continue to hold with absolute signed source profiles, or derivatives scaled by r on projection slabs of width comparable to r.

The signed difference of this small covariance in the spectator's time coordinate gains an actual lattice derivative. For v=e or e+e_t use the n+1 candidate cuts and the finite one-dimensional smooth partition from [the increasing derivative estimate](shear-correlation.md). Move p and the smooth profiles on its side jointly, keeping the entire footprint of H fixed on the far side. The preceding small bound holds throughout joint displacements ≤c_n r. The normalized second good-direction difference is at most C_F r^{-7/2}: the transfer pays r^{-2}, and only the marked group's reflected norm costs r^{-3/2}. The other group contains bounded H, whose spin representation can be bounded by its sup norm against the absolute products of magnetic tests, or expanded into finitely many spin monomials; there is no d_R^{-1} attached to this group. All bulk-pair and marked-to-bulk contractions remain bounded with the scaled cutoff derivatives. For a bounded sequence of amplitude δ and normalized second difference bound B, averaging successive slopes over ⌊R b⌋ steps bounds the normalized first difference by C(δ/b+bB+aB) for a≤b≤c_n r. Here δ=C r^{-3}d_R² and B=C r^{-7/2}. At a logarithmic split, or at any more slowly shrinking split, b of order d_R r^{1/4} lies in this window eventually (use χ_R≳R^{4/3}, χ_R≲R²). Undoing the translations of the profiles costs at most C r^{-4}d_R² since their derivatives cost 1/r in the small bound. Combining the two good directions to isolate t gives
$$
 |R\Delta_t b_R|\le C_F\big(d_R r^{-13/4}+a r^{-7/2}+d_R^2 r^{-4}\big)=:\epsilon_R .
$$
This estimate also handles a bounded number of translates of p. In particular ε_R/s_R→0 since d_R/s_R=(R s_R)^{-1/2}≲R^{-1/6}, a/s_R≲R^{-1/3}, and d_R²/s_R=a. The trivial case of an empty F has zero covariance by parity. Thus replacing a bounded local commutator coefficient by its vacuum value next to V_z^{(j)} costs at most C a d_R ε_R per center in a magnetic matrix element. The analogous estimate with y and z interchanged is identical.

## Equal-time normal contact

The spatial diagonal and the vacuum subtraction commute with S_R(f). In the commutator of the kinetic term there are four Leibniz terms. At either center the finitely many h have coefficient f(a(y+h)) or f(a(z+h)). Remove the centered pieces by the last estimate. Their weights cost at most C(1+|λ_R|+|μ_R|)≤C'/s_R (s_R is bounded above); no term contains two amplified atoms. The site count and magnetic prefactor obey R²(R/A_R)d_R=1. After the Ward factor 1/a the total removal error is therefore O(ε_R/s_R)=o(1).

In the remaining vacuum sums replace f(a(y+h)) by f(ay) and similarly at z. Their finitely supported coefficient errors are O(a) times the relevant amplitudes. The remaining one-velocity expectation is O(a d_R) for V_y and O(a³ d_R) for D_y, by the ordinary smooth pinned-moment extension of F in the marked coordinate and the time-dipole ordering above. Thus the profile replacement costs O(a/s_R). With no other local factor, V_y equals −a d_R times the centered normal difference of the pinned function and D_y has already canceled its linear slope. The minus sign is because the future is the left outer row. Combine the coefficients *on the lattice* before passing to the pinned-moment limit. The f_y times marked-z slope, and the f_z times marked-y slope, each have multiplier (γλ_R+η_R)/4=1/2, including the overall negative sign of Q_kin and the negative velocity slope. Terms with the third time difference alone cost O(a²/s_R). Consequently on the same original moment subsequence, with m_F the smooth pinned magnetic correlation,
$$
 \lim_a\langle u_+,[Q_a(k),M_{S_R(f)}]u_-\rangle
 =\int k(w)f(w)\partial_t m_F(0,w)\,d^2w .
$$
Indeed the two centered Riemann sums prior to passage involve respectively f(ay)∂_t m_{a,F}(az) and f(az)∂_t m_{a,F}(ay), with z−y=L e and aL→0. Convergence of these pinned functions on compact sets was established in the [sharp-region proof](sharp-region-translation.md). This is a one-marked equal-time commutator with arbitrary fixed buffered magnetic order, not an unbuffered operator-norm approximation.

## Original exterior matrix elements and Gaussian normalization

For the exterior observable itself keep both marked positions and write B_R(p,q;F)=d_R^{-2}⟨σ_pσ_q F⟩, subtracting its vacuum two-point function times ⟨F⟩ when computing Q_a(k). A product V_y^{(j)}V_z^{(l)} between source-free gaps has exactly the product of the two signed time stencils on B_R. In the four-term expansion commute the spatially separated conjugated spins into chronological order; the outer buffered transfers then cancel their inverses. Positive conjugation powers give past displacements and negative powers future ones. Both velocities therefore carry a negative time derivative, yielding a positive mixed second derivative in their product. The spatial diagonal is the ordinary product of the two central transverse differences. This proves the representation for the full interacting correlation, independent of Gaussianity. At fixed physical split the scale after the outside sum and the time/space finite differences is R² a d_R²=s_R.

The terms with D instead of V have one first and one third time difference. Their contribution is at most C_F |μ_R| s_R a² r^{-7} (also for the centered expression). To justify the mixed derivative uniformly, apply the [pure-direction proof](shear-correlation.md) to either p or q with the other held fixed. Multiply by cutoffs in both arguments, of sides c_n r. In six-dimensional Fourier space on period Θ(rR), the pure normalized derivatives in each of the six good basis directions up to order eight bound the full H⁸ norm by C r^{-3}. Fourier inversion bounds every mixed derivative of total order four in L∞ since 8−4>6/2. Rescaling to physical time gives C_F r^{-7}. The two distinct velocity centers and their fixed shifts fit into these neighborhoods. This yields a vanishing error at the logarithmic or slower splits even at |μ_R|=O(1/s_R). The same argument bounds the third and higher-difference errors in converting finite differences to derivatives at a fixed positive split. For a general tangent no limiting value of the surviving shrinking-split mixed second derivatives is asserted.

On a Gaussian Coulomb magnetic moment tangent with covariance U(d)=A/d, A>0, fix a physical split r first, and suppose λ_R s_R→b. The two-pinned convergence and derivative argument of [the separated shear calculation](shear-correlation.md) applies in both marks: pure differences of arbitrary fixed order in either mark are bounded in good directions and the above Fourier argument supplies uniform higher mixed differences. Smearing both marks identifies the unique Gaussian Wick density off the diagonal. Derivative convergence there follows by approximating differences with fixed small physical increments before shrinking those increments. Smooth bulk sources can overlap each other and may be anywhere outside the tested time gap; the adaptive projection partition applies. Thus for every fixed buffered finite magnetic product the exterior continuum matrix element is the Wick point-split insertion with coefficient b/2 and differential operator
$$
 -\partial_{t,p}\partial_{t,q}
       +\sum_i\partial_{i,p}\partial_{i,q}
$$
at p=(0,w), q=(0,w+re), integrated against k(w). Subtracting the original vacuum cancels the marked-pair contraction exactly, including at finite mesh. All remaining Wick contractions in which the two marked spins end at external smooth magnetic legs are smooth as r↓0, with either same-side or opposite-side preparations. Taking r↓0 and choosing λ_R=1/(4π A s_R) yields the separated matrix elements of
$$
 \frac{1}{8\pi A}\int k(w)
  :\!\Big[-(\partial_t\Phi)^2+
                \sum_{i=1}^2(\partial_i\Phi)^2\Big]\!:(0,w)\,d^2w
 =-\int k(w) T^{\rm can}_{tt}(0,w)\,d^2w .
$$
The canonical Gaussian action is ∫|∇Φ|²/(8πA). The Euclidean charge with the future on the bra therefore gives minus the time-time tensor, consistent with the sign of the calibrated spatial momentum face −T_{te} when its own V is interpreted toward that same future. The separated signs are independent of the plus sign of the equal-time *normal commutator*, whose jump includes the ordering at the marked field.

The external Gaussian identification is an iterated limit. A single sufficiently slow staircase also works for all fixed smooth buffered magnetic tests on the chosen sequence. At each fixed splitting, fixed magnetic order n, fixed compact support boxes, and fixed minimum temporal gap, the preceding bounds for the exterior matrix elements use only finitely many profile derivatives (the pure differences through order eight suffice, with additional harmless derivatives for the smooth cutoff and Riemann sums). They give a multilinear bound in a fixed product of C^m norms uniform in R at this split, including the mask. The value of the constant may depend on the split. The limiting Gaussian functional is continuous in those norms as well. On each bounded ball in C^{m+1} of such compactly supported profiles, compactness in C^m and a finite smooth net upgrade pointwise fixed-split convergence to uniform convergence over the ball, by multilinearity. Half-space support conditions can be imposed on the compact sets in choosing the nets. Exhaust all fixed source families by countably many such classes using integer bounds on the support, norms, inverse gap and magnetic order. At splits r_j↓0 choose thresholds on the actual magnetic sequence so that the fixed-split errors are at most 1/j on its first j classes, and enforce r_j≥1/log(2+R) there; use L=⌊r_j R⌋. The single resulting staircase gives (for every fixed test family) the same limiting Wick expression. No test-dependent adjustment of the face operator is then required. The contact proof applies on that same choice and at the explicit logarithmic split independently of Gaussianity. No rate of Gaussian moment convergence at logarithmically shrinking separation is assumed. These statements give matched components and their free conservation law on separated Gaussian magnetic tests; they do not prove such conservation for an interacting tangent or construct tensor–tensor products at coincident faces.
