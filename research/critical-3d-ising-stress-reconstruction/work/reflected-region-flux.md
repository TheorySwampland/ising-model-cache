# Reflected norm of a closed flux and reconstruction on gradient tests

Work at the coupling, field normalization and moment scales in [the sharp copy construction](sharp-region-translation.md). Write $C_D F(\sigma)=F((\sigma_{x+\mathbf1_{D_a}(x)e})_x)$. The forward-copy sign used here is the sign of $T_{\mu\nu}(\partial_\mu 1_D)$ in the input problem. The sign of the outward flux is the opposite one.

## Equality of states before passing to the limit

Reflect in a coordinate plane of lattice sites. For positive-time observables write $\|F\|_{\rm OS}^2=\mu[(\theta\overline F)F]$, where $\theta$ is reflection. Reflection positivity follows directly by conditioning on the plane, since the two halves are conditionally independent reflected copies. The usual Schwarz bound gives $\|F\|_{\rm OS}\le\|F\|_2$. Keep the domain, all positive-time tests, and its enlarged collar on the positive side a fixed physical distance from the reflection plane.

For any negative-time cylinder observable $B$ and positive-time $F$, change of law and $C_DB=B$ give
$$
 \mu[B J_a(D) F]=\mu[B(C_DF-F)/a].
$$
At fixed mesh all functions here with finite spin support are bounded, including the density. Taking $B$ to be the reflected conjugate of the difference proves the **exact OS vector identity**
$$
 [J_a(D)F]_{\rm OS}=[(C_DF-F)/a]_{\rm OS}.                       \tag{1}
$$
This holds for the full negative-time algebra. The OS vector of a closed flux applied to the vacuum is zero. Its action on magnetic insertions inside the closed surface carries the translation.

For $F=\prod_i X_a(f_i)$, write $Y_i(D)=C_DX_a(f_i)-X_a(f_i)$, and set $B_D(F)=\sum_i a^{-1}Y_i(D)\prod_{j\ne i}X_a(f_j)$. By (1) and the ordinary pulled-back remainder estimate in the sharp-copy note,
$$
 \big\|[J_a(D)F]-[B_D(F)]\big\|_{\rm OS}\le C(a+R/\chi_R).
                                                                  \tag{2}
$$
For a fixed decomposition $D=D_1\sqcup D_2$ with matching lattice masks, $B_D=B_{D_1}+B_{D_2}$ pointwise. Consequently the norm of the *original score gluing defect applied to* $F$ is at most $C(a+R/\chi_R)$ in this Hilbert space. The probes may cross the shared face. This uses no bounds on the unreflected likelihood variance.

Even for a sharp box, $\|[B_D(F)]\|_{\rm OS}\le C$ uniformly in the mesh. The coefficient of each differentiated leg before division by $A_R$ is bounded in absolute value by a bulk weight of order one plus a weight of order $R$ on $O(R^2)$ face sites. Its discrete $\ell^1$ mass is $O(R^3)$. In the zero-field Ising pairing upper bound for the reflected square, there is one such leg on each side. If it pairs with a smooth leg, the corresponding normalized double sum is at most $CR^3\chi_R/A_R^2$. If the two face legs pair with each other, their separation is at least $cR$. The pointwise bound at these distances is $G(z)\le C_c\chi_R/R^3$ for sites in the fixed compact supports. Indeed the axial upper comparison and monotonicity, and the lower axial comparison used in the sharp-copy note, give $R^3 q(c'R)\le C_c\chi_R$ by summing over a smaller cube. The double sum is again bounded. The remaining smooth pairs have bounded normalized sums. This argument avoids an ordinary two-point trace estimate on the *same* plane at all scales.

## A flux for every compact smooth velocity

There is a single choice of approximants for every fixed smooth velocity, source family and moment subsequence. Here one coordinate component $v$ multiplies the translation direction $e=e_\nu$. Place a shape-regular periodic tetrahedral subdivision of spacing $\epsilon=R^{-1/100}$ in physical space, and take the continuous piecewise affine nodal interpolant $u=I_\epsilon v$, zero outside a fixed bounded box. On each simplex Taylor's theorem gives $\|u-v\|_\infty\le C\epsilon^2$ and the global Lipschitz seminorm of $u-v$ is $O(\epsilon)$. Use the superlevel and sublevel masks
$$
 D_s^+=\{u>s\},\qquad D_s^-=\{u<-s\},\qquad
 Q_{a,\nu}(v)=\int_0^{\|u\|_\infty}
       [J_{a,\nu}(D_s^+)-J_{a,\nu}(D_s^-)]\,ds .               \tag{3}
$$
At each mesh only finitely many distinct masks occur. The same density proof works for every finite mask. Except for finitely many levels that can be omitted from the integral, the boundary consists of planar pieces in at most $N=O_v(\epsilon^{-3})$ simplices. These lie within $C\epsilon$ of $\operatorname{supp}\nabla v$: a cut simplex has two vertices with distinct nodal values, so a derivative of $v$ is nonzero on the segment between them. A nearest-neighbor lattice jump across a level is within $O(a)$ of such a face. Thus (3) depends only on original spins within $O(\epsilon+a)$ of the support of the strain. Different components of a test vector can be treated separately and added.

The layer estimate for (2) is uniform over these masks with the following cost. A slab of bounded lattice thickness about any plane, intersected with a ball of radius $r\ge1$, contains $O(r^2)$ sites uniformly in orientation, by packing disjoint unit cubes in a slightly thicker slab. Each planar piece costs at most $C\chi_R^{-1/2}$ in the $L^p$ norm of a single increment, by the same infrared and pairing bound. The bulk part costs $Ca$ independently of the number of pieces. Summing pieces gives $C_p(a+N\chi_R^{-1/2})$. This tends to zero uniformly in the level. At each fixed magnetic order the pulled-back product remainder divided by $a$ thus costs at most
$$
 C\big(a+N^2R/\chi_R\big)=o(1).
$$
The critical input $\chi_R\gtrsim R^{4/3}$ suffices for the chosen mesh; the exponent $1/100$ is only a convenient explicit choice. The bound holds in ordinary $L^2$ for the pulled-back differences and survives integration in (3).

For a single marked leg, summation by parts and the layer-cake identity give the integrated increment *exactly* as $-X_a(D^-_{a,\nu}(u f_i))$, with $D^-_a g(z)=(g(z)-g(z-ae))/a$. Uniform Lipschitz approximation gives $\|D^-_a(u f_i)-\partial_\nu(v f_i)\|_\infty\le C(\epsilon+a)$, including differences crossing two simplices. The magnetic pairing bounds turn this into $o(1)$ in any fixed $L^p$. In particular
$$
 \langle Q_{a,\nu}(v)F\rangle
   \longrightarrow -\sum_i M_n(f_1,\ldots,\partial_\nu(v f_i),\ldots,f_n)
                                                                  \tag{4}
$$
on every original moment subsequence, with crossing and coincident source supports. In the positive-half geometry there is the stronger conclusion
$$
 \left\|\left[Q_{a,\nu}(v)F+
     \sum_i X_a(\partial_\nu(v f_i))\prod_{j\ne i}X_a(f_j)
                \right]\right\|_{\rm OS}\longrightarrow0 .       \tag{5}
$$
Use (1) for each mask under the integral and the pulled-back bounds just proved. Here the supports of $v$ and $f_i$ are compact in the open half-space, so all masks and their microscopic enlargements are on that side eventually. Equation (5) specifies convergence by comparison with an explicit magnetic polynomial on the same mesh. Its norm and mixed inner products converge by the original magnetic moment convergence. Linearity in the velocity holds modulo an error tending to zero on these states. This is a statement about **insertions in products**. It does not assert that multiplication by a score descends to an operator on every OS equivalence class. It also does not supply a bounded extension of (3) to arbitrary tensor test functions.

## Several disjoint velocities on the same magnetic field

Take a fixed finite number of smooth velocities with compact, pairwise positively separated supports. Directions may differ. The collars and the full regions of the different copies are then disjoint with a lattice buffer for small enough mesh. For two such regions, the copy for the second region leaves the density of the first fixed. Changing law twice gives exactly
$$
 \mu[J_a(D)J_a(E)F]=\mu[(C_D-I)(C_E-I)F]/a^2 .
$$
The same reasoning iterates. One can work in arbitrary Euclidean positions, with no reflection plane. On a single magnetic leg the two increments never act consecutively: the coefficient support of the increment from one region misses the other region and its shifts. Expanding an entire product therefore assigns disjoint sets of marked legs to the different regions. Every copy must receive at least one leg, by the alternating differences.

Integrate over the independent levels in (3). For each velocity, a singleton set of marked legs gives the same bounded magnetic derivative as in (4). For any set of two or more marked legs, Hölder and the uniform bounds before (4) give an integrated factor tending to zero in every fixed ordinary $L^p$, after its one factor of $a^{-1}$. Integrals factor by velocity in each term. Another application of Hölder proves that the limit is the sum over injections of the velocity labels into the magnetic slots, applying $-\partial_{\nu_j}(v_j f_i)$ in the slot assigned to $j$. There is no simultaneous action on a single slot for these disjoint supports. All limits use the original moment sequence. This controls products of separated *closed* gradient insertions; the collision of two insertions and the construction of open faces require additional information.

## Why shrinking a closed box cannot isolate one face

If all probes avoid $D_a$, their product is fixed by $C_D$. Its pairing with $J_a(D)$ is then exactly zero at each mesh. In particular, any linear sum of scores of small boxes whose *interiors as well as boundaries* avoid the probes has zero response, irrespective of its coefficients. Suppose a patch assignment were obtained on every face of a fixed box by such linear sums with interiors confined to vanishing neighborhoods of that face. Its assembled closed flux would have zero pairing with every buffered inside/outside pair. On a tangent and pair with nonzero relative-translation derivative this contradicts the measured closed flux. This excludes an entire way of using (2) or (5) to complete the reconstruction. A representative for an individual open face must retain correlations with probes away from the face, and its opposite-face cancellations must reproduce the relative translation. The [normal transfer generator](slab-generator.md) does retain those correlations across a complete plane. Localizing it transversely is the next density estimate.
