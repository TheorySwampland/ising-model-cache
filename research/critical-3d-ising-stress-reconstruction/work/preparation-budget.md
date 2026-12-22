# A finite preparation budget for an open momentum cut

In the original one-magnetic OS space, every open positive-thickness patch can generate all states if the preparation norm is unrestricted. This section gives a translation-covariant additive assignment for which this saturation disappears. It works for the complete two-source matrix element of the original spatial momentum on any tangent with a nonzero separated radial Yukawa covariance. The input consists of unmodified magnetic two-point functions, including at finite lattice spacing. Higher moments of the tangent may be non-Gaussian. Center localization in the resulting quadratic form and locality of a single spin insertion are distinct issues.

## The native measurement and its continuum limit

Take a physical length $d>0$, $I=(0,d)$, a nonzero nonnegative smooth normal template $r$ supported in $(d,2d)$, and a real radial spatial template $h=-\Delta(\varphi*\check\varphi)$, with $\varphi$ real, smooth, compactly supported and of nonzero integral. Choose its support small enough that $h$ is supported in a disc of radius $d$. Its Fourier multiplier is nonnegative and positive almost everywhere. Fourier transforms of convolutions below use the convention with multiplier $\widehat h(\xi)=\int e^{-i\xi w}h(w)dw$ and Plancherel measure $d^2\xi/(2\pi)^2$.

For $(t,w)\in I\times\mathbb R^2$ let $y_{t,w}$ be the state prepared by the magnetic test $r(s-t)h(x-w)$ in the upper half-space. The opposite external probe is identified by reflection. At mesh $a$ these are original conditional predictions on the central row, with the original bulk magnetic normalization. For a finite center square $L$ define
$$
 A_{a,L}c=\int_{I\times L}c(t,w)y^a_{t,w}\,dt\,dw,\qquad
 G_{a,L}=A_{a,L}^*A_{a,L}.
$$
The integral can equally be approximated on a finite mesh of template centers. Its Gram kernel is the native reflected two-point function. For a buffered magnetic preparation $u_a$, form the coefficient field
$$
 Z_{a,L,\lambda}u_a=(G_{a,L}+\lambda I)^{-1/2}A_{a,L}^*u_a,
 \qquad \lambda>0.                                                     \tag{1}
$$
It is a contraction from the native row space. All entries in (1) can be measured as ordinary magnetic two-source correlations. In particular the construction does not sample a modified Ising measure.

For each fixed $L,\lambda$, the output converges in the coefficient $L^2$ space on the magnetic moment subsequence. Indeed the two-point kernels of smooth translated templates converge uniformly on these compact parameter sets. Testing spatial and temporal derivatives of the templates gives equicontinuity from the native smooth-test second-moment bounds. The same argument gives convergence of $A_{a,L}^*u_a$, also for $D_a u_a$ when $D_a=(U_i-U_i^{-1})/(2ia)$ acts on a smooth magnetic preparation. The bounded-domain Gram kernels thus converge in Hilbert–Schmidt norm. Norm-continuity of continuous functional calculus on a common bounded positive spectral interval proves the assertion. This compact-window argument does not require an infinite-volume lattice operator-norm limit.

In the continuum one-field space write $D$ for multiplication by $\xi_i$. The wavefunctions are $u(\xi,m)=\int e^{-s\omega}\widehat f(s,\xi)ds$, with $\omega=(|\xi|^2+m^2)^{1/2}$, spatial Plancherel measure as above and $\nu_\xi(dm)=\eta(dm)/(2\omega)$. Here $\eta$ is a positive tempered locally finite mass measure. All time separations used for row products are positive. In this representation the template has wavefunction $e^{-iw\xi}\widehat h(\xi)b(\omega)e^{-t\omega}$, where $b(\omega)=\int r(s)e^{-s\omega}ds>0$. Plancherel and Schwarz in $m$ bound the squared norm of synthesis on the whole plane by
$$
 \sup_{\xi\ne0}|\widehat h(\xi)|^2\int_I\int b(\omega)^2 e^{-2t\omega}\nu_\xi(dm)dt <\infty.
$$
The exponential suppresses high masses and $\widehat h=O(|\xi|^2)$ suppresses the possible $|\xi|^{-1}$ at zero. Denote this bounded synthesis by $A$. Its range is dense. Indeed, $A^*u=0$ says at almost every $\xi$ that the Laplace transform in $\omega$ of $b(\omega)u(\xi,m)\nu_\xi(dm)$ vanishes at almost every $t\in I$. This is a finite complex measure at each such $\xi\ne0$ by Schwarz. Analytic continuation, uniqueness of Laplace transforms and injectivity of $m\mapsto\omega$ imply $u=0$.

Put $B=AA^*$. On extending the finite-window outputs by zero, (1) tends, first as $a\to0$ and then $L\uparrow\mathbb R^2$, to
$$
 V_\lambda=A^*(B+\lambda I)^{-1/2}.
$$
For the second limit use $B_L=A1_LA^*\to B$ strongly with uniform norm bound and $Z_{L,\lambda}=1_L A^*(B_L+\lambda I)^{-1/2}$. The polar decomposition of $A^*$ and the dense range prove that $V_\lambda\to V$ strongly, where $V$ is an isometry of the one-magnetic space into the coefficient space. All limits of the whole-plane construction below use this order, with $\lambda\downarrow0$ last. Taking the inverse singular weights in a fixed patch first would give a different localization.

## The error at finite gain and the patch response

For a measurable set $P$ of spatial centers assign
$$
 J_\lambda(P;u,v)=\tfrac12\big(
  \langle1_P V_\lambda u,V_\lambda Dv\rangle+
  \langle1_P V_\lambda Du,V_\lambda v\rangle\big).                 \tag{2}
$$
Smooth probes on opposite sides may be placed at any fixed positive normal distance. The analogous finite-window lattice expression uses (1) and $D_a$. The full-plane sum in (2) is $\langle u,W_\lambda Dv\rangle$ where $W_\lambda=B(B+\lambda I)^{-1}$, since $A$ intertwines all spatial translations. At finite window use the symmetric formula (2), without commuting the window with translations. The total variation at every stage is bounded by $(\|u\|\|Dv\|+\|Du\|\|v\|)/2$. For a continuum preparation with coefficient budget $\|c\|_2\le M$ one has
$$
 \|(I-W_\lambda)u\|\le \|u-Ac\|+\tfrac12\sqrt\lambda M,\qquad
 \langle u,(I-W_\lambda)u\rangle
 =\inf_c\{\|u-Ac\|^2+\lambda\|c\|^2\}.                         \tag{3}
$$
The first inequality uses $\sup_{s\ge0}\lambda\sqrt{s}/(s+\lambda)=\sqrt\lambda/2$. Minimizing the strictly regularized quadratic functional proves the second. The inverse applied to the native coefficient data in (1) has gain at most $\lambda^{-1/2}$.

There is a quantitative far-patch estimate. First restrict a smooth magnetic state by a smooth momentum cutoff in a compact annulus $0<c_0\le|\xi|\le c_1$. The fiber Gram operator on $L^2(I)$ has kernel
$$
 G_\xi(t,s)=|\widehat h(\xi)|^2\int b(\omega)^2e^{-(t+s)\omega}\nu_\xi(dm).
$$
It and the fiber cross-correlation $A_\xi^*u(t)=\overline{\widehat h(\xi)}\int b(\omega)e^{-t\omega}u(\xi,m)\nu_\xi(dm)$ have bounded spatial-frequency derivatives of all fixed orders on this annulus, by exponential damping and the lower bound on $|\xi|$. In frequency space $V_\lambda u=(G_\xi+\lambda I)^{-1/2}A_\xi^*u$. Differentiating the resolvent integral $\pi^{-1}\int_0^\infty z^{-1/2}(G_\xi+(\lambda+z)I)^{-1}dz$ gives norm bounds $C_j\lambda^{-j-1/2}$ for derivatives of order at most $j$, for $0<\lambda\le1$. Each derivative contributes at most one additional resolvent. Plancherel of the derivatives gives
$$
 \|1_{|w|>H}V_\lambda u\|_2
 \le C_{j,u} H^{-j}\lambda^{-j-1/2},\qquad H\ge1.                 \tag{4}
$$
For an uncut smooth magnetic preparation, add the $L^2$ error of the cutoff to the right by contraction. This error can be made arbitrarily small for $u$ and $Du$ simultaneously, using their finite reflected norms. The constants in (4) depend on the cutoff and template. Schwarz on the two products in (2) now bounds the absolute total variation over all centers beyond $H$. Thus fixed gain cannot charge a remote patch as if it had access to arbitrary ill-conditioned local preparations. One explicit subclass needs no density argument in (3): choose a nonzero smooth compactly supported coefficient $c$ and $v=Ac$ with $Dv\ne0$. Then $u=Dv=A(-i\partial_i c)$ is also an actual smooth compact magnetic preparation, and the full-plane defect from $\|Dv\|^2$ is at most $\sqrt\lambda\,\|\partial_i c\|\,\|Dv\|/2$ with the consistent shift convention. The translated templates in these preparations stay at positive macroscopic normal distance.

For arbitrary buffered $u,v$ the final limit of (2) is obtained by replacing $V_\lambda$ by $V$. Its densities converge in $L^1(dw)$ by strong convergence and Schwarz. Thus the full response is exactly the original $\langle u,Dv\rangle$, and its patch assignments are translation-covariant, absolutely continuous in their centers and additive for all measurable partitions. Taking $u=Dv$ for any smooth compact preparation with $Dv\ne0$ gives a nonzero signal. A sufficiently large finite square captures it to any specified accuracy. The finite square, positive regularization and native finite window may then be fixed successively to reproduce this signal to the specified accuracy at small lattice spacing. Each analyzed template has prescribed bounded physical support; the inverse Gram operation acting on the family of their measurements is global.

## Zero-thickness calculation in one mass channel

There is an explicit thin-collar test of the assignment. Assume only that the separated magnetic two-point measure is $\eta=C\delta_m$ with $C>0$. Allow $d\downarrow0$, using the above templates scaled to $d$ and identifying $L^2(0,d)$ with $L^2(0,1)$ by unitary dilation. At fixed $d$ the fiber analysis map is rank one. After polar normalization its nonnegative multiplier $\widehat h b$ cancels. The exact output is
$$
 \widehat{Vu}(q,\xi)=
 \frac{e^{-dq\omega}}{(\int_0^1 e^{-2ds\omega}ds)^{1/2}}\,
 \sqrt{C/(2\omega)}\,u(\xi,m),\qquad 0<q<1.
$$
The prefactor has unit $L^2(dq)$ norm and tends to the constant unit vector at each fixed nonzero momentum. Dominated convergence in the spatial Plancherel integral yields strong convergence to $\phi_u(\xi)=\sqrt{C/(2\omega)}u(\xi,m)$, extended constantly in $q$. Consequently the open-cut limit is
$$
 \tfrac12\int_P\big(\overline{\phi_u(w)}D_i\phi_v(w)
             +\overline{D_i\phi_u(w)}\phi_v(w)\big)dw,           \tag{5}
$$
with inverse spatial transforms understood. Formula (5) is the Newton–Wigner one-particle momentum density. For the native assignment this identifies exactly what the preparation normalization measures.

In particular the canonical same-mass Klein–Gordon flux in this representation has kernel $[p_i\sqrt{\omega_q/\omega_p}+q_i\sqrt{\omega_p/\omega_q}]/2$ multiplying the spatial patch transform between momenta $p,q$, as follows from multiplying one normal derivative and one tangential derivative of the reflected propagators. Formula (5) instead has $(p_i+q_i)/2$. These agree on the full plane and differ on generic open cuts. The difference occurs already for a single Gaussian mass. The calculation isolates the missing stress information even with an exactly recovered full Ward charge, finite-gain estimates, removal of open-patch saturation, and shrinking native template supports. For a general interacting tangent, agreement of an actual local spin insertion with an open face on mixed higher-order tests remains to be proved.

## A connected interacting four-probe signal

The same construction already measures the full interacting Ward charge when **only one side** is linear. In the full OS space let $E_1$ be the orthogonal projection on the closed one-magnetic subspace. Spatial translations preserve it and its orthogonal complement, so $DE_1=E_1D$ on the domain of $D$. For a magnetic word $u$ opposite a single magnetic preparation $v$, use (1) and (2) exactly as written, with the original lattice word in the external cross-correlation. The Gram operator is unchanged. The continuum coefficient limits on $u,Du$ are $VE_1u,VE_1Du$. Finite-window convergence now uses smooth native moment bounds of the order of the word plus one, and the reflected norms of the word and its derivative are finite. Since $Dv$ belongs to the one-magnetic space, the whole-plane limit of (2) is the *full* $\langle u,Dv\rangle$. Its finite-$\lambda$ defect is at most $\|u\|\,\|(I-W_\lambda)Dv\|$, controlled by (3) with the linear state $Dv$. Outside a large square, Schwarz bounds (2) by the tail norms of $V_\lambda v,V_\lambda Dv$ times the full norms of $Du,u$. Hence (4) supplies quantitative leakage even if no spatial-frequency regularity of $E_1u$ is known. The construction uses the actual higher-order correlation with the template on the opposite side.

For a non-Gaussian tangent take three disjoint upper balls and one reflected lower ball and form the vacuum-contraction-subtracted cubic word $F$ in [the connected mass response](connected-mass-response.md). Its pairing with a single reflected $g$ is exactly the original fourth cumulant. For any such four balls, some smooth compact tests have nonzero cumulant, by the separated nonvanishing result there. With the upper triple fixed, the function $s\mapsto\langle F,U_i(s)g\rangle$ is analytic in a strip about the real axis. Indeed $g$ has a positive lower time bound and its one-field wavefunction is exponentially damped in $\omega\ge|\xi_i|$. Pair it with $E_1F$ by Schwarz. On the real line it tends to zero at infinity by Fourier uniqueness of the spatial representation and the Riemann–Lebesgue lemma: the product of the two wavefunctions is integrable in the full spectral measure and its projection to $\xi_i$ is absolutely continuous. Since the function is nonzero at zero and is nonconstant, its derivative is nonzero at some arbitrarily small displacement preserving the four balls. Thus the connected relative-translation matrix element is nonzero in a strictly separated geometry. Equations (1)–(4) transfer this particular signal to a finite physical patch at finite gain and sufficiently fine original mesh. For its lattice measurement the contraction subtractions can use each lattice's own native two-point functions. The sign or size of the required square may depend on the tangent and the probes.

## An interacting word on each side

A larger dictionary gives a probe-independent native assignment when neither external preparation is linear. Fix a cylinder $O=B(0,d)\times(0,d)$ in the original positive half-space. Choose a countable smooth-test-dense collection $z_j$ of compact magnetic words in $O$, allowing every finite order. Here a common spatial derivative of a word differentiates its translation parameter, hence is a finite sum of words with derivatives on the original smooth profiles. For each word include two templates
$$
 y_j=\gamma_j\,\partial_e^6\partial_f^6 z_j,
$$
using an orthonormal pair $(e,f)$ in the transverse plane consisting first of the two coordinate directions and then of the two face-diagonal directions; index both choices in the same sequence. The integer order six is for the spatial tail estimate below. Smoothness, reflection positivity and continuous translation of the magnetic moments pass to the tangent for both pairs of directions. At mesh $a$ evaluate the continuum differentiated smooth test words on the native spins. The weights $\gamma_j>0$ will be specified below. The coefficient space is now $L^2(dw;\ell^2_j)$, and analysis against $y_{j,w}=U(w)y_j$ uses full, unmodified word correlations. Denote the corresponding synthesis operator by $A$ in this subsection.

Here is a bound ensuring that this dictionary has finite gain, including on singular interacting mass spectra. Write $K_{jk}(w)=\langle y_j,U(w)y_k\rangle_{\rm OS}$. It is an ordinary moment of the normal-reflected first word with the translated second word. For any large $|w|$, at least one of the two derivative directions of the first word has $|w\cdot e|\ge|w|/\sqrt2$ (interchange $e,f$ if needed). The two words' supports then have a gap $b\ge c|w|$ along this *transverse* reflection direction. Use reflection about planes perpendicular to that direction and the native positive transfer through the empty gap. With the other six derivatives left on the test word, the six derivatives in the good direction can be taken on the transfer semigroup across the gap. The resulting norm costs at most $\sup_{E\ge0}E^6e^{-bE}\le C b^{-6}$. More explicitly, anchor the two groups against planes lying just outside their projections, reflect the group on the negative side into its OS space and translate the other group back to its anchor. Their pairing is through $e^{-bH_e}$ and a unitary transverse translation. Vary the separation in direction $e$ before differentiating. The anchored OS norms are bounded by the ordinary magnetic $L^2$ norms of the anchored words by reflection Schwarz, independently of the transverse displacement. This uses only the coordinate and face-diagonal reflections of the native model, as in [the separated transfer difference](pair-locality.md); continuous positive transfer on the tangent also follows from the reflected translation semigroup. For bounded $|w|$ use ordinary Schwarz directly.

Let $C_j\ge1$ dominate the ordinary magnetic $L^2$ norms of $z_j$ and of all its derivatives appearing here, including the twelve-derivative template. Take $\gamma_j=2^{-j}/C_j$. Reflection and translation preserve these bounds. Thus
$$
 |K_{jk}(w)|\le C_d 2^{-j-k}(1+|w|)^{-6}.                             \tag{6}
$$
For any compact smooth magnetic word $u$ of any order the cross-kernel $k_{j,u}(w)=\langle U(w)y_j,u\rangle$ similarly satisfies $|k_{j,u}(w)|\le C_{u,d}2^{-j}(1+|w|)^{-6}$; its constant also covers the external footprint and position. These arguments allow overlapping profiles within either word. Bounds on far-separated *groups* do not require bounding pointwise correlations at internal collision points.

Spatial convolution and the matrix Schur bound applied to (6) give bounded global synthesis and a positive fiber Gram multiplier $G(\xi)$ on $\ell^2$. Its spatial-frequency derivatives through order three are uniformly bounded, since $|w|^3(1+|w|)^{-6}$ is integrable in two dimensions. The vector of the Fourier transforms of $k_{j,u}$ has square-integrable derivatives through order three by Plancherel. Applying the resolvent differentiation argument for (4) in this coefficient space gives, for every compact smooth external word,
$$
 \|1_{|w|>H}V_\lambda u\|\le C_{u,d}H^{-3}\lambda^{-7/2}
 \quad(0<\lambda\le1,\ H\ge1),\qquad V_\lambda=A^*(AA^*+\lambda I)^{-1/2}.       \tag{7}
$$
This version needs no momentum cutoff. It also applies to the translated derivative of the external word. The finite native approximants first take the mesh limit at finitely many templates in a bounded center square. Next exhaust templates and center squares at fixed $\lambda$, and finally send $\lambda$ to zero. The middle step uses projections increasing to the identity on the coefficient space and strong continuity of the regularized functional calculus as before. The finite weights can be kept fixed on the tangent subsequence, or obtained as limits of the same ordinary lattice moment norms. Thus only finitely many actual moments are needed at each finite approximation.

Let $S=\overline{\operatorname{ran} A}$ and $E_0$ be the projection on joint spatial momentum zero in the full magnetic OS space. The polar limit is an isometry on $S$ and vanishes on its orthogonal complement. Since the templates enter with all translations, $S$ reduces spatial translations. For every word $z$ supported compactly inside $O$,
$$
 (I-E_0)z\in S.                                                         \tag{8}
$$
Indeed for $q\perp S$ the spatial spectral measure $\langle q,E(dp)z\rangle$ is killed by each multiplier $(e\cdot p)^6(f\cdot p)^6$. This follows by translating the two differentiated templates, using Fourier uniqueness of the resulting finite measures. Smooth-test density and native norms extend the assertion from the chosen countable templates to $z$. The simultaneous zero set of the two multipliers consists of the origin. Thus $\langle q,(I-E_0)z\rangle=0$. The second pair of directions avoids any assumption excluding spectral mass on a coordinate axis.

Assertion (8) also holds for every common spatial translate and every positive common time translate of such a word. For the time extension let $H$ be the normal OS generator. For each $q\perp S$, $\langle q,e^{-sH}(I-E_0)z\rangle$ vanishes for a positive interval of sufficiently small $s$ by (8), since the original word is compactly inside $O$ and $E_0$ commutes with normal translations. The scalar semigroup matrix element is analytic for $\Re s>0$, hence vanishes at all $s>0$. In particular, arbitrarily prescribed positive *external* time buffers are allowed. The same conclusion applies to $Dz$ by differentiation of the spatial translation group.

Define (2) with the sum over these word channels. With an arbitrary smooth magnetic word $u$ on one side and a word $v$ supported in a common translate as in (8) on the other, the full-plane limit is exactly $\langle u,Dv\rangle$. Indeed the limiting coefficient is the projection on $S$; $(I-E_0)v\in S$ and $DE_0=0$. Neither side has to be linear. The finite-budget bound (3) applies on $S$, and (7) controls the exterior variation at fixed gain. Every nonzero such interacting charge can therefore be measured to any prescribed accuracy on a sufficiently large finite patch with finite gain, finite dictionary and bounded native measurement window. The same $O$, countable family and regularization work for all these probes. For general words the formula measures $\langle u,E_S Dv\rangle$, with $E_S$ the projection on $S$. The final section below identifies $S$ for every fixed $O$ from analyticity of native reflected moments, extending this conclusion to arbitrary external footprints. The common inverse Gram operation still acts on all centers at exact normalization.

## A finite measurement rim at fixed gain

For the word dictionary, the inverse in coefficient space can itself be truncated in the spatial center variable, uniformly on all prepared states. With Fourier multiplier $G$ from (6) put
$$
 F_\lambda(\xi)=(G(\xi)+\lambda I)^{-1/2}-\lambda^{-1/2}I.
$$
For $|\alpha|\le3$ the Hilbert–Schmidt norms of $\partial^\alpha G$ are square-integrable in $\xi$. This follows by Plancherel from $w^\alpha K_{jk}(w)$, summing (6) in $j,k$. The same derivatives are bounded in operator norm. In the difference of the two resolvent integrals for $F_\lambda$, the unsubtracted zeroth-order resolvent difference is $-(\lambda+z)^{-1}(G+(\lambda+z)I)^{-1}G$. Thus its integrated $L^2$ Hilbert–Schmidt bound is $C_d\lambda^{-3/2}$. At orders one through three, each term contains between one and three derivatives of $G$ as factors. Bound one factor in $L^2$ Hilbert–Schmidt norm, the others and all resolvents in uniform operator norm. Integration as above gives
$$
 \sum_{|\alpha|\le3}\|\partial^\alpha F_\lambda\|_{L^2_\xi({\rm HS})}
 \le C_d\lambda^{-7/2},\qquad 0<\lambda\le1 .
$$
The inverse Fourier transform $f_\lambda(w)$ hence has third weighted $L^2$ moment and
$$
 \int_{|w|>H}\|f_\lambda(w)\|_{\rm op}\,dw
 \le C_d H^{-2}\lambda^{-7/2},\qquad H\ge1 .
$$
Here Schwarz uses $\int_{|w|>H}|w|^{-6}d^2w=O(H^{-4})$. Replace the full inverse kernel by $\lambda^{-1/2}I\delta_0+1_{|w|\le H}f_\lambda(w)$. Young's inequality bounds the induced $L^2$ coefficient error by $C_d H^{-2}\lambda^{-7/2}\|A\|\|u\|$. The patched quadratic form has the corresponding error by Schwarz applied to its two products. Thus at fixed gain and tolerance, weights precomputed from the translation-invariant original moment Gram suffice to read every patch from native measurements with centers in its prescribed finite rim. Those measurements have template support inside a further distance $d$. To implement the conclusion by finite native moment data, first take a finite dictionary and a sufficiently large calibration window as in (1), or approximate the now fixed bounded-rim continuum convolution and its kernel by finite quadrature and coefficient-channel truncation on the fixed test family. This bounds the spatial extent of probe-dependent data needed after calibration. The width estimate does not shrink to zero as the regularization is removed, and the quadratic patch evaluation still pairs two external measurements.

## Completeness for every fixed open cylinder

In fact $S=(I-E_0)\mathcal H$ on the full polynomial magnetic OS space $\mathcal H$ of the actual tangent, for **each** fixed $d>0$. Thus the word-dictionary patch assignments recover the entire closed-plane translation form on every pair of smooth magnetic words, with arbitrary placements on the two open half-spaces. No Gaussianity or rotational invariance of their higher moments is required.

First use the [native contact contraction and its OS isometry](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-moment-decomposition.md). The regular moment hierarchy $s_n$ consists of locally integrable densities at every order. Its positive-time polynomial OS completion maps unitarily onto the original one by triangular internal contact normal ordering $\mathcal W_c$. This map and its inverse preserve the polynomial algebra of each open region: they only contract pairs of the tests already present. They commute with spatial translations. It suffices to prove that the regular words supported in $O$ span the full regular OS space.

For distinct positive-half-space points $x=(x_1,\ldots,x_n)$ there is a point-word vector $\Psi_n(x)$ in this regular space. Mollify each point inside its own small ball. The squared norm of the difference between two such mollified vectors tends to zero because their pairings converge to the continuous value $s_{2n}(\theta x,x)$. All $2n$ points here are distinct. More generally, for any two individually distinct positive configurations $x,y$,
$$
 \langle\Psi_n(y),\Psi_n(x)\rangle=K_n(y,x)=s_{2n}(\theta y,x).
$$
The reflected and unreflected points cannot collide. The [native finite-mirror analyticity theorem](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md) makes $K_n$ jointly real analytic, in particular in a neighborhood of $(x_0,x_0)$ for every distinct positive configuration $x_0$.

The vector map $x\mapsto\Psi_n(x)$ is real analytic in Hilbert norm. To check this, take finite differences of the vector at $x_0$. Their inner products are the corresponding differences in the two arguments of $K_n$, so the difference quotients for each multi-index $\alpha$ converge in norm to a vector $v_\alpha$ with $\|v_\alpha\|^2=\partial_y^\alpha\partial_x^\alpha K_n(x_0,x_0)$. The local holomorphic power series for the kernel gives $\|v_\alpha\|\le C\alpha!r^{-|\alpha|}$. Thus the vector Taylor series converges in a smaller polydisc. Its squared distance to $\Psi_n(x)$ for real $x$ there is zero by the Taylor series of the same kernel in its two arguments. It follows that pairing against an arbitrary Hilbert vector gives a real-analytic function of the distinct point locations.

If a vector is orthogonal to all regular polynomial words in $O$, its pairing with $\Psi_n(x)$ vanishes on the open set of distinct configurations in $O$, by mollification. The configuration space of ordered distinct points in the positive three-dimensional half-space is connected, so the pairing vanishes at every distinct positive configuration. This gives orthogonality to all compact smooth words even when some profiles overlap. Indeed first cut a smooth product test off a neighborhood of its internal diagonals. On the remaining compact configuration set the integrated point vector is the regular OS word with that joint test, by the kernel identity and tensor approximation, or by finite partitions into disjoint test boxes and mollification. The squared OS norm of the deleted remainder tends to zero by dominated convergence in the reflected $2n$-point integral: the cutoffs are bounded, the tests have fixed compact support and $s_{2n}$ is locally integrable with no remaining diagonal mass. Include the degree-zero word for the vacuum. The orthogonal vector therefore vanishes, proving local cyclicity. In the original OS space the triangular isometry supplies exactly the internal pair contractions this deletion would otherwise miss.

Now (8) applies to a dense local polynomial subspace. Its projection under $I-E_0$ is dense in $(I-E_0)\mathcal H$. Conversely each high-pass template lies in this latter space, proving the asserted equality. For the limiting open assignment, $V^*V=I-E_0$ and $DE_0=0$. Hence for **any** two buffered magnetic words the sum of the patches is precisely $\langle u,Dv\rangle$, and (3), (6), (7) and the finite-rim estimate give the finite native approximants. A small positive template diameter can be prescribed before taking these limits. The bounds do not give a width tending to zero for the inverse kernel as $d$ and $\lambda$ are sent to zero. Nor does cyclicity replace the quadratic measurement by a single local insertion. Those are additional conditions on a stress tensor.

## A transverse reflected-norm obstruction for a single local insertion

The same cyclicity distinguishes the preceding additive forms from a local stress under a directly testable native norm condition. Consider a bounded normal-time face patch and a sesquilinear form $J$ on smooth positive-time magnetic preparations; the left physical word is reflected in the time plane. Assume
$$
 |J(u,v)|\le C(\|u\|+\|Du\|)(\|v\|+\|Dv\|),\qquad
 J(\Omega,v)=0
$$
for all such words, where $D$ is the spatial momentum used above and $\Omega$ the vacuum. Suppose $J$ is nonzero on a pair of buffered words. Then **no sequence of ordinary single-copy spin insertions in a fixed bounded footprint near the patch that realizes all these buffered matrix elements, including the vacuum tests, has a bounded reflected norm along any subsequence of realization in a transverse coordinate mirror separating that footprint from an open exterior half-space**. For (2) the graph bound follows by contraction and $J(\Omega,v)=0$ follows from the spatial high-pass. There are bounded patches with nonzero $J$, since the whole-plane sum is the nonzero translation form.

Here are the two uses of cyclicity in the obstruction. Put the candidate insertion $Q_a$ strictly on the left of a transverse plane $x_1=b$, and take its lateral OS norm $\|[\Theta_b Q_a]\|_{b,\rm OS}$ from reflection in that plane. A sequence of lattice mirrors tending to this fixed plane is sufficient; translate coordinates by the vanishing displacement when identifying external smooth tests. Suppose these norms are bounded along a subsequence. In the *right* spatial half-space choose a small open cylinder wholly in positive normal time, separated from the time cut by a fixed distance. Every word supported there pairs with $Q_a$ to zero in the limit by the assumed time-vacuum test. These words are dense in the right-hand spatial OS Hilbert space by the preceding analyticity and contact argument, applied to the transverse coordinate reflection. For any smooth word $W$ supported in that right half-space, including one with factors on both time sides, approximate it in the spatial OS norm by a polynomial $W'$ in the small cylinder. Native magnetic moment convergence gives $\|W_a-W'_a\|_{b,\rm OS}\to\|W-W'\|_{b,\rm OS}$. Lateral reflection Schwarz bounds $|\mathbb E[Q_a(W_a-W'_a)]|$ by the product of this norm and the assumed bounded norm. Taking the approximation error to zero proves
$$
 \mathbb E[Q_a W_a]\longrightarrow0
$$
for every such exterior word $W$.

On the other hand the smooth preparations of the *time* OS space supported in a fixed arbitrarily small positive-time cylinder far on that same right side are dense also in the graph norm of $D$. For detail choose a smaller concentric cylinder and use its Hilbert-space cyclicity to approximate a target $u\in\operatorname{Dom}D$ in ordinary norm by smooth polynomials $u_n$ there. Convolution $U(\phi_\epsilon)=\int\phi_\epsilon(s)U_i(s)ds$ with a smooth approximate identity in the $i$-th spatial translations maps ordinary norm boundedly to graph norm at fixed $\epsilon$, by differentiating the convolution kernel. It tends to the identity on the graph domain as $\epsilon\downarrow0$. For sufficiently small fixed $\epsilon$ the smeared approximants stay in the larger cylinder; Riemann sums of their translated smooth words converge in graph norm. The same argument applies to the reflected preparation on the opposite time side while retaining the same exterior transverse half-space. Therefore a nonzero bounded graph form must have a nonzero value on some pair of exterior polynomial preparations. Their product is a word $W$ of precisely the type just shown to have zero limit, a contradiction.

In particular, if all buffered matrix elements of such a nonzero vacuum-annihilating form are realized by a single native insertion, its two-insertion correlator with its transverse mirror **must diverge in liminf**, even at a positive physical spatial gap. The assertion concerns each fixed separating transverse coordinate plane and a sequence realizing the stipulated mixed limits. It does not assume a uniform bound on ordinary coincident variances. A Ward construction requiring only one tensor insertion has no a priori lateral two-insertion bound, so the divergent-norm alternative cannot be discarded without further input.
