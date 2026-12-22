# A nonzero massive spin-two channel of the actual marked spin pair

Use the contact-free Euclidean magnetic subsequence from [the angular estimate](angular-spectrum.md). Its radial covariance is a nonzero Yukawa mixture, with $K(r)\le Cr^{-3/2}$ at short distance. Write $Q^b$ for the angular quadrupole of the two original spins at $x\pm bn/2$, with probability area measure on the sphere, and $T>b$ for the distance between the centers of a reflected pair. The [local polynomial correction](plane-curl.md) retains the massive spatial block of this observable. We show that this block contains **nonzero massive helicity two at every split radius**. In addition, on infinitely many radii its size at a time buffer proportional to the radius is of order $K(b)$ in reflected norm, already in an invariant mass window $u/b\le m\le V/b$ with $0<u<V<\infty$. Both results use the full four-point function. The distinction between a nonzero local tensor and a nonzero closed-surface charge can be made exactly on the lattice.

## A differential test for helicity two

Use the Euclidean center derivatives and put $L_{ij}=\delta_{ij}\Delta-\partial_i\partial_j$. For a symmetric tensor set
$$
 (\mathcal C Q)_{ij}=L_{i\alpha}L_{j\beta}Q_{\alpha\beta}
                 -\tfrac12L_{ij}L_{\alpha\beta}Q_{\alpha\beta}.               \tag{1}
$$
It kills the trace and symmetrized gradients, and its image is trace-free and divergence-free. On a massive rest frame it equals $m^4$ times the spatial traceless projection. This follows from $L= m^2$ on spatial indices and $L=0$ on the time index, with the Wick phases on tensor components as in [the plane-curl calculation](plane-curl.md). The massless polarization of the original trace-free pair is proportional to $p\otimes p$ and gives zero. Thus a nonzero reflected norm of (1) detects precisely positive massive helicity-two weight. All these statements concern the spectrum created from the vacuum by one insertion of the marked pair.

Let $H_b(T)$ be the sum of the five independent component squared norms of $(\mathcal C Q^b)(T/2,0)$ in the positive-time OS space, with any fixed orthonormal component basis before reflection. Equivalently take the trace of its damped positive spectral matrix at gap $T$. We first prove $H_b(T)>0$ for every $b>0$, $T>b$. If it vanished once, positivity and strict positivity of exponential damping would give zero vectors at every admissible time buffer. By reflected Schwarz the corresponding tensor with two magnetic sources would vanish on the open set admitting a strict separating plane. For fixed distinct sources $y,z$ at distance greater than $b$, its three-point function as a function of the center is real analytic outside the two closed radius-$b/2$ balls about $y,z$. Indeed on compact subsets all four spin sites, uniformly in $n$, have positive pairwise spacings. The separated magnetic analyticity estimates give a common analytic neighborhood and derivative bounds, by compactness in $n$. The complement of the two disjoint balls is connected. The asserted vanishing would therefore hold everywhere there. The following two-source calculation contradicts it.

## Bringing the two external sources to opposite ends

Keep $b$ fixed, put $a=b/2$, and use a unit vector $e$ as the 0-axis. Write
$$
 y=-(a+3\epsilon)e,\qquad z=(a+3\epsilon)e,\qquad x=\epsilon X .
$$
Every compact subset of the slab $|X_0|<1$ stays outside both source balls in the above sense. Write $F_\epsilon(X)$ for the matrix $\langle Q^b(\epsilon X)\Phi(y)\Phi(z)\rangle$. The internal pairing integrates to zero. Of the two crossed pairings one has its double short distance at $n=e$ and the other at $n=-e$. In contrast the connected contribution to $F_\epsilon(X)-F_\epsilon(0)$ tends uniformly to zero on these compacts. To see this, the Ising four-cumulant satisfies $0\le-U_4\le$ the sum of either two of the three products of covariances. Near each pole bound by the two products which omit the singular pairing. Off the poles the distances are uniformly positive. Hence $|U_4|\le C_b$ for all the angular integrations here, also with both source distances going to zero. At almost every $n$ separated-moment continuity gives a common limit independent of $X$. Deleting small fixed caps and then shrinking their areas proves the uniform assertion. No derivative of the connected function at a collision has been assumed.

Set $d_\epsilon=\epsilon^2K(\epsilon)^2$. It is bounded below by a positive constant since the Yukawa measure is nonzero on a bounded mass interval. There is a sequence $\epsilon\downarrow0$ along which $k_\epsilon(r)=K(\epsilon r)/K(\epsilon)$ has a nonzero limit for $r>1$. Here are precise choices and bounds. Put $B(t)=tK(t)$. It is a positive Laplace transform, $B(t)=O(t^{-1/2})$ at zero. Along arbitrarily small dyadic $t$ one has $B(2t)/B(t)\ge1/2$, since eventual failure would force growth at least $t^{-1}$. Under the exponentially tilted probability law proportional to $e^{-t m}\,d\eta(m)$, the compactified variable $t m\in[0,\infty]$ then has a subsequential limit $\pi$ with positive finite part, as its $e^{-t m}$ mean is bounded below. For $r>1$ this gives
$$
  k(r)=\frac1r\int_{[0,\infty)}e^{-(r-1)M}\,d\pi(M).
$$
Convergence is uniform on compact subsets of $r>1$. For $r\ge2$, the mixture and $v^j e^{-v/2}\le C_j$ give $|k_\epsilon^{(j)}(r)|\le C_j r^{-1-j}$ for every fixed $j$; use $r/2\ge1$ for the remaining mass integral. In particular $d_\epsilon$ can be used for a lower bound without assuming a short-distance scaling exponent. The argument also applies with $K(t)=O(t^{-q})$ for any fixed $1\le q<2$.

Put $A=e\otimes e-I/3$, $X=(s,w)$ and abbreviate $k(h,v)=k(\sqrt{h^2+|v|^2})$. As matrix distributions on $|s|<1$, in fact locally uniformly, the limit along this sequence is
$$
 \frac{F_\epsilon(X)-F_\epsilon(0)}{d_\epsilon}
 \longrightarrow \frac{2A}{4\pi a^2}\,[f(s,w)-f(0,0)],                         \tag{2}
$$
where the bracket means a single subtracted plane integral,
$$
 \int_{\mathbb R^2}
 [ k(3+s,w+v)k(3-s,w-v)-k(3,v)k(3,-v) ]\,d^2v.                              \tag{3}
$$
For the cap near $+e$ change variables to $v=a n_\perp/\epsilon$ for the singular pairing, with either sign of $v$. Its area Jacobian on bounded $v$ tends, after division by $\epsilon^2$, to $a^{-2}$, its angular tensor tends to $A$, and the two longitudinal distances in units of $\epsilon$ tend to $3\pm s$. Both exceed 1 uniformly. To justify the large-$v$ tail without normalizing a divergent constant, use polar angle $\theta$ from the singular pole. For $a\theta>L\epsilon$ with $L$ large compared with $|X|$, both point separations are comparable to $a\theta$ on the full complementary angular range. Subtracting the value at $X=0$ and using the first derivative bound for $k_\epsilon$ bounds the normalized difference of the two kernels, before the area factor $\epsilon^{-2}$, by $C_X(a\theta/\epsilon)^{-3}$. The area integral with that factor is at most $C_{a,X}/L$. The same integrable difference controls (3). The second pairing contributes an identical term at the opposite pole. The centered connected part already tends to zero and $d_\epsilon$ is bounded below. These facts prove (2).

Applied to $A f$, the $ee$ component of (1) is $\tfrac12\Delta_w^2 f$, since (1) annihilates the metric and $L_{ee}=\Delta_w$. This derivative of (3) is strictly positive at $s=0,w=0$. For example define the positive two-dimensional Fourier multiplier
$$
 g_h(\xi)=2\pi\int_{[0,\infty)}
            \frac{e^{M-h\sqrt{M^2+|\xi|^2}}}{\sqrt{M^2+|\xi|^2}}\,d\pi(M).
$$
It is the transform of $k(h,v)$ for $h>1$, obtained from the ordinary partial Fourier transform of the Yukawa kernel. The $w$-dependent convolution in (3) has argument $2w$. Hence
$$
 \Delta_w^2 f(0,0)=
    \int_{\mathbb R^2}\frac{d^2\xi}{(2\pi)^2}
                16|\xi|^4 g_3(\xi)^2 >0 .                                       \tag{4}
$$
The integrand is integrable at zero since $g_3\le C/|\xi|$, and has exponential decay at infinity. One may first replace $M$ in the two Yukawa kernels by $M+\delta$ in their exponents and denominators, keeping the weight $e^M d\pi$. This gives an ordinary integrable convolution; the subtracted position integrals and (4) pass to the limit by the same bounds. If the original differentiated tensor vanished on the exterior, applying (1) in $X$ to the left side of (2) would give zero, including after subtraction of its constant. Equation (4) contradicts this in the open slab. This proves strict positivity of $H_b(T)$. It also shows why a bound on the connected part before differentiating suffices: the two-derivative-products in (1) are transferred to the common center test only after taking the rescaled distributional limit.

## A band of massive helicity two at shrinking radii

Fix $q$ strictly between $3/2$ and 2. For $t\downarrow0$ choose a point $b\in(0,t]$ attaining the maximum of $s^q K(s)$ on $(0,t]$; the function tends to zero at the left endpoint. Along these radii the rescaled covariance $K_b(r)=K(br)/K(b)$ obeys
$$
 K_b(1)=1,\qquad K_b(r)\le r^{-q}\ (0<r\le1),\qquad
 K_b(r)\le r^{-1}\ (r\ge1).
$$
The last inequality follows from monotonicity of $rK(r)$. For every fixed $T>1$, on this family
$$
 0<\liminf_{b\downarrow0}\frac{b^8 H_b(bT)}{K(b)^2}
 \ \le\ \limsup_{b\downarrow0}\frac{b^8 H_b(bT)}{K(b)^2}<\infty.                 \tag{5}
$$
Indeed dilate the full magnetic law in space by $b$ and divide each field by $\sqrt{K(b)}$. The expression is now the squared norm of (1) at unit split and fixed gap $T$; four center derivatives per observable account for $b^8$. The centered moment measures of the original law are obtained from its ordinary moments, and the latter are positive, with the usual Ising pairing domination. On each order and compact box the rescaled moments are bounded by a fixed locally integrable sum of products on disjoint leg pairs using the displayed envelope. By local weak compactness and diagonal extraction there are limiting moments of all orders, with the same domination and no diagonal masses. Euclidean invariance, reflected positivity and both four-point inequalities pass to the limit. The covariance stays nonzero: the tilted probability laws at $r=1$ have uniformly bounded $e^{M/2}$ moments because $K_b(1/2)\le 2^q$, so no mass escapes in the normalization. The scaled covariance limits are Yukawa mixtures of the same form, $K_*(1)=1$.

On compact sets of distinct sites all rescaled moments and their derivatives converge after extraction. To spell out uniformity, choose a finite collection of cut normals giving independent nested translations of the separated point clusters in small neighborhoods. Reserve a strictly positive projected gap at each cut. OS Schwarz, the semigroup derivative bounds at that gap and the uniform pairing majorant bound the separate analytic continuations, and hence give joint compact derivative bounds by the [separated-moment argument](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md). Compactness in both angular variables applies to the squared norm at $T>1$. Thus its limit is the actual squared norm of the extracted unit-split tensor. The proof of (2)–(4) applies to this law with its $q<2$ envelope. Its spectral matrix can equivalently be obtained by weak compactness after strict damping in (2) of [the angular note](angular-spectrum.md), preserving the closed forward cone. That law has strictly positive norm by the preceding contradiction. If a sequence approached zero in (5) this extraction would give a contradiction. The same uniform derivative bounds prove the upper estimate.

In the rescaled units, the norm in (5) can already be bounded below in an invariant mass band $u\le m\le V$ independent of the selected radius. To see this, write $G_N(T)$ for the unit-split null-polarized quadrupole kernel. For every $T'>1$ it is uniformly bounded by the two crossed covariances, $2K_b(T'-1)^2$. The massive rest matrix of $Q$ has trace bounded by $C m^4d\lambda(m^2)$, where $d\lambda$ is the positive null-polarized measure in (6) of the angular note. The spatial traceless projection in (1) contributes a squared factor $m^8$, and boosting both indices costs at most $C(E/m)^4$ in squared norm. After angular integration the average of $(E+p_1)^4$ dominates $E^4$. Therefore the $m<u$ contribution to the norm of (1) is at most $Cu^8G_N(T)$. For $m>V$ it is bounded by
$$
 C\sup_{m>V}m^8e^{-(T-T')m}G_N(T'),\qquad 1<T'<T .
$$
The massless sector is exactly zero. Choose $u$ small and $V$ large in these uniform estimates and use (5). On the middle band undoing $m^4$ in (1) on the two projected legs costs only fixed factors. In original units the massive helicity-two part of the unmodified $Q^b$ restricted to $u/b\le m\le V/b$ thus has reflected norm bounded above and below by positive constants times $K(b)$ at gap $Tb$. The longitudinal correction in [the previous construction](plane-curl.md) retains this very block. Each fixed-radius statement is a statement on an actual magnetic limit; finite stage measurements of the tensors and their reflected kernels are obtained by the separated smooth two-leg implementation there, then a common slow mesh diagonal if the radius is varied.

## Closed-surface flux of the projected field

The helicity-two detector (1) itself has exactly zero closed-surface charge even for ordinary products on the lattice. For example take commuting centered site differences $D_i$, use $\Delta_a=\sum_iD_i^2$ and $L^a_{ij}=\delta_{ij}\Delta_a-D_i D_j$. Then $\sum_i D_i L^a_{ij}=0$ as a pointwise identity for translations of any complete marked-pair spin function. Summation by parts against $D_i v$ gives zero already before multiplying by any external word. For a discrete region one uses the matched differences of its indicator. Smooth closed fluxes follow with the same identity. Likewise $P(\Delta_a)L^a_{i\alpha}L^a_{j\beta}Q_{\alpha\beta}$ carries identically zero flux for every polynomial $P$. Consequently the entire gradient-test response of the re-mixed tensor at any such lattice stage is exactly the response of
$$
    (1-\Delta_a^2 P(\Delta_a))Q^b .
$$
This follows on expanding (6) of the [plane calculation](plane-curl.md), for the same spin readout in both terms. In every fixed positive vacuum buffer the massive part of this last term can be driven to zero, by the same polynomial density applied to the full tensor on $m>0$; on a massless $p\otimes p$ component its multiplier is one. A nonzero ordinary Ward charge for that re-mixing must accordingly be shown in its source-dependent residual. The positive mass of helicity two in (5) is detected at a buffer of order $b$. Its survival at fixed macroscopic buffer in the $b^{-2}$ normalization, and a unit closed charge around a fixed exterior source, remain separate estimates.
