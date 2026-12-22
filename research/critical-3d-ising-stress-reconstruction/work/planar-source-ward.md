# A local quadratic tensor with the two-source Ward contact on parallel source planes

Fix an actual magnetic moment subsequence of the critical Ising measure. Suppose its separated covariance $K=\int G_m\,\eta(dm)$ is nonzero, with $G_m(x)=e^{-m|x|}/(4\pi|x|)$ and positive tempered locally finite $\eta$. A covariance contact at the origin is allowed. Use the native separated moment functions on this same subsequence; Gaussianity of the fourth moment is unnecessary.

There is a single sequence of vacuum-centered quadratic **ordinary spin** tensor insertions with shrinking physical footprint, tested in their position $z$ on a refining auxiliary cubic grid, for which the following holds. Put the two external magnetic spins at $p,q$ in any two distinct prescribed rational-height planes normal to the third axis. They may range independently over compact two-dimensional subsets of their respective planes. The mixed distributions in $z$ converge, uniformly in those external positions, to a symmetric tensor with exactly the unit translation contact at $p,q$. This holds for every compact smooth tensor test in $z$, and after smearing the external positions tangentially against arbitrary finite measures. The local templates are common to all those plane pairs and are independent of the magnetic probes. Their coefficients are chosen from the actual tangent correlations. The quadratic construction uses the freedom in the open tensor response at two magnetic sources. The final section realizes all fixed magnetic orders with a common higher-degree sequence on distinct source planes. Convergence on full three-dimensional magnetic tests remains open.

## Uniform approximation on planar source patches

Let $D_1,\ldots,D_l$ be compact closed disks in distinct parallel planes, and put $L=\bigsqcup_{i<j}D_i\times D_j$. A continuous function on $L$ specifies unordered two-source data (with this fixed ordering of the planes). Let $O$ be any small open ball disjoint from the disks. For distinct $x,y\in O$ define an element of $C(L)$ by
$$
 H(x,y;p,q)=s_4(x,y,p,q)-K(x-y)K(p-q),                              \tag{1}
$$
where $s_4$ is the original separated four-point function. The real linear span of these functions is uniformly dense in $C(L)$. Here the approximants are correlations of actual *centered quadratic* spin observables.

For the localization step let $U=\mathbb R^3\setminus\bigcup_i D_i$. The ordered pair configuration space of distinct points of $U$ is connected: the finite disjoint disks can be bypassed around their rims, and removing one further point from this open three-dimensional region leaves it path connected. For a finite signed measure $\lambda$ on $L$, its pairing with (1) is real analytic in $(x,y)$ on this configuration space. Indeed the compact source sets stay a positive distance from a given pair locally, including a positive gap between $p$ and $q$. The [native joint analytic bound](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/quantitative-higher-analyticity.md) is uniform there and allows integration of the local power series. Annihilation of all local responses in $O$ therefore implies annihilation for *all* distinct $x,y\in U$. By Hahn–Banach and the representation of continuous linear functionals on $C(L)$ by measures, the two closed spans coincide.

It remains to compute the larger span. Write $U_4$ for the native fourth cumulant. Its near-collision estimate in what follows uses both its real Ising bound and its separated derivative estimates. Fix two of the disks, $D_i,D_j$, and put $x$ in a small thickening of a compact enlargement of $D_i$ in its own plane, $y$ near the corresponding enlargement of $D_j$. The thickenings may be chosen disjoint from the other planes in the family. For $(p,q)\in L$, the inequality
$$
 |U_4(x,y,p,q)|\le 2\min\{K(x-y)K(p-q),K(x-p)K(y-q),K(x-q)K(y-p)\}
$$
gives a uniform real bound, since the first product has separated arguments. This is the [native cumulant estimate](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-moment-decomposition.md). For the moment hold $y$ at a fixed positive distance from all source disks. Near a possible collision of $x$ with $p$ or $q$, write $r$ for the distance to the nearer of the two sources, cut off above by a small constant depending on that fixed $y$ gap and the plane separations. The quantitative analytic bound cited above gives $|\partial_x^k U_4|\le C_k r^{-k-N}$ in each fixed real direction for some finite $N$ independent of $k$. Temperedness of $\eta$ bounds $\sup_{|x|\ge r}K(x)$ by a power at small $r$; this supplies $N$ in that bound.

For every $0<\delta<1$ it follows on these real neighborhoods that
$$
 |\partial_n^2 U_4(x,y,p,q)|\le C_{\delta} r^{-2-\delta}                \tag{2}
$$
for the plane normal $n$. For detail recover the second derivative at a point from values at $k$ equally spaced offsets of step $h=c r^{1+N/k}$, using Taylor interpolation through order $k-1$. The value terms cost $C_k h^{-2}$ by the uniform *real* bound, the error costs $C_k h^{k-2}r^{-k-N}$, and $kh$ stays in a ball of radius $r/2$ by choice of $c$. Take $k$ with $2N/k<\delta$. This improvement over the unreduced analytic bound is needed for a two-dimensional set of external positions.

For a mark based at $x'$ in the plane of $D_i$, use the signed operation
$$
 \mathcal L_{i,\epsilon}F(x')=
 [F(x'+\epsilon n)+F(x'-\epsilon n)-F(x'+2\epsilon n)-F(x'-2\epsilon n)]/2 .
$$
Every evaluated point lies in $U$ for small positive $\epsilon$. On its own source plane this operation turns $K(x-p)$ into the nonnegative radial tangential kernel
$$
 k_\epsilon(s)=K(\sqrt{|s|^2+\epsilon^2})-K(\sqrt{|s|^2+4\epsilon^2}),\qquad
 Z_\epsilon=\int_{\mathbb R^2} k_\epsilon(s)\,d^2s
   =\int \frac{e^{-m\epsilon}-e^{-2m\epsilon}}{2m}\,\eta(dm).        \tag{3}
$$
At $m=0$ use $\epsilon/2$. Polar integration, with the radial difference taken before integration for the massless term, proves (3). The mass in a fixed bounded interval gives $Z_\epsilon\ge c\epsilon$. For every $\rho>0$, the mass of $k_\epsilon$ outside $|s|>\rho$ is $O_\rho(\epsilon^2)$. In fact integrating each Yukawa difference from $\rho$ to infinity gives $(e^{-m\sqrt{\rho^2+\epsilon^2}}-e^{-m\sqrt{\rho^2+4\epsilon^2}})/(2m)$, bounded by $C_\rho\epsilon^2 e^{-m\rho}$. Thus $k_\epsilon/Z_\epsilon$ is an approximate identity on the source plane. On a different plane at fixed distance the symmetric mark operation on a compact integration patch costs $O(\epsilon^2)$ by ordinary twice differentiability.

On the connected remainder the same operation, integrated in $x'$ against any uniformly bounded compact weight, is $O(\epsilon^{2-\delta})$, uniformly in $(p,q)\in L$ at the fixed $y$ gap. Within tangential distance $3\epsilon$ of a possible collision use the real bound on a set of area $O(\epsilon^2)$. Outside those disks integrate the second-difference estimate $C\epsilon^2 r^{-2-\delta}$ from (2) using polar area. If neither source lies in the plane of $x'$ the whole integration has a fixed gap. After division by $Z_\epsilon$ the connected contribution tends to zero.

To approximate a prescribed continuous datum on $D_i\times D_j$, extend it to a continuous compactly supported weight $w(x',y')$ on the product of their planes. Apply $\mathcal L_{i,\epsilon}$ and $\mathcal L_{j,\epsilon'}$ to the two marks of (1), integrate against $w$, and divide by $Z_\epsilon Z_{\epsilon'}$. This belongs to the larger closed span by finite quadrature. Take $\epsilon\downarrow0$ first with $\epsilon'>0$ fixed, then $\epsilon'\downarrow0$. The first limit eliminates $U_4$ uniformly, since each placement of $y$ has a fixed gap and $Z_{\epsilon'}$ is then fixed. The two remaining terms are $K(x-p)K(y-q)$ and its exchange. On the designated pair precisely the matched term converges uniformly to $w(p,q)$ by (3) and uniform continuity. Every other disk pair gives zero because at least one mark acts at positive distance from its paired source. Summing over disk pairs proves density. In particular signed errors from interactions are estimated directly on the original law; Wick factorization has not been imposed.

## A common local tensor and its contact

Choose the following continuous target on each separated configuration, with zero scalar improvement. Let $g_p=G_m(z-p)$, $g_q=G_m(z-q)$, with derivatives in $z$, and set
$$
 B_{\mu\nu}(z;p,q)=\int\!
 \left[\partial_\mu g_p\,\partial_\nu g_q+
       \partial_\nu g_p\,\partial_\mu g_q-
       \delta_{\mu\nu}(\nabla g_p\!\cdot\!\nabla g_q+m^2g_pg_q)\right]\eta(dm).
                                                                    \tag{4}
$$
This is the same-mass two-leg kernel. It depends only on the actual two-point function. The theorem above realizes it on the indicated planar tests with native quadratic observables even when the actual four-point function has a nonzero cumulant. The unit normalization comes from $(-\Delta+m^2)G_m=\delta$, not from choosing a source-dependent coefficient in the final tests. Equation (4) is one specified tensor choice among data allowed by the open-response interpolation.

Enumerate the rational heights $t_1,t_2,\ldots$ of the external source planes. At stage $N$ choose $b_N\downarrow0$ whose reciprocal is an integer multiple of the denominators of $t_1,\ldots,t_N$, and take the auxiliary grid $b_N(\mathbb Z^3+e_3/2)$. Use its nodes $z$ inside $[-N,N]^3$ and allow the external positions to range in transverse disks of radius $N$ on these first $N$ planes. For this finite set of nodes all possible $p-z,q-z$ lie on finitely many parallel planes. Merge coinciding relative heights and enclose the compact transverse sets on each plane in a disk. Every such plane has distance at least $b_N/2$ from the origin. For two original distinct heights the corresponding pair of relative heights at a common node is distinct. Therefore the continuous target $B_{\mu\nu}(0;p',q')$ is admissible on all distinct pairs of these enlarged disks.

Use the uniform approximation theorem in a ball of radius less than $b_N/8$ about zero. Choose one finite real linear combination of (1) for each of the six symmetric components, with uniform error $<1/N$ on this entire set. These same coefficients and relative mark placements serve every source position and every tensor node at the stage. At mesh $a=1/R$, write $d_R=A_R/R^3$ and replace each term at a node by the centered actual spin product
$$
 d_R^{-2}\big(\sigma_{[z/a]+[x/a]}\sigma_{[z/a]+[y/a]}
   -\langle\sigma_{[x/a]}\sigma_{[y/a]}\rangle\big)
$$
with a fixed nearest-site rounding rule. Denote the resulting component by $Q^N_{a,\mu\nu}(z)$. The external point variables are $\sigma_{[p/a]}/d_R$ and $\sigma_{[q/a]}/d_R$. At fixed stage every configuration in the finite-template calculation stays in a compact separated set: the mark pair is distinct and within the small ball, and the external planes avoid that ball. The [native locally uniform lattice hierarchy convergence](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md) now allows another $1/N$ error, uniformly over sites and rounded external positions for all sufficiently fine meshes of the original subsequence. Increase $N=N(a)$ sufficiently slowly on that same subsequence. No selection by an individual external test is needed.

For a compact smooth scalar component test $h$ set
$$
 T_{a,\mu\nu}(h)=b_N^3\sum_z h(z) Q^N_{a,\mu\nu}(z) .              \tag{5}
$$
This is a single-copy spin polynomial. Its spin support approaches $\operatorname{supp}h$, and all nodes use translates of the same microscopic template for the given component. The finite mesh realization is indexed by the auxiliary grid. For every fixed distinct rational source-plane pair,
$$
 \lim_{a\to0}\left\langle T_{a,\mu\nu}(h)
                  \frac{\sigma_{[p/a]}\sigma_{[q/a]}}{d_R^2}\right\rangle
   =\int h(z)B_{\mu\nu}(z;p,q)\,dz ,                               \tag{6}
$$
uniformly on compact subsets of those two planes. To verify the quadrature through the possible contacts, their positive separation gives on compact sets the uniform bound
$$
 |B_{\mu\nu}(z;p,q)|\le C(1+|z-p|^{-2}+|z-q|^{-2}).
$$
Near one source use the explicit Yukawa derivatives and the exponential from the other source to integrate every required mass power. Outside both small balls (4) is uniformly smooth. The continuum integral over balls of radius $\rho$ costs $O(\rho)$. The corresponding grid sum costs $O(\rho+b_N)$, by dyadic shells or shell counting, since every node lies at least $b_N/2$ from either source plane. Away from these neighborhoods ordinary uniform Riemann convergence holds. The error of the finite calibration in (5) costs $O_h(1/N)$, proving (6).

In distributions in $z$ at each such external pair the product rule on (4) gives
$$
 \partial_{z^\mu}B_{\mu\nu}(z;p,q)=
 -\delta(z-p)\partial_{p^\nu}K(p-q)-\delta(z-q)\partial_{q^\nu}K(p-q).
                                                                    \tag{7}
$$
Indeed each differentiated leg supplies its own fundamental-solution delta and the other leg is smooth there. The mass integral is legitimate by the separated bound used in (6). Thus (5), tested on a gradient, has exactly the two original unit contacts, including when the tensor test passes through either external source. The conclusion also holds after any fixed tangential smearing, including positive-area planar magnetic tests. A nearest-layer realization with two-dimensional lattice Riemann weights gives the same limit for smooth compact tangential tests by uniformity in (6); one does not need ordinary same-plane variances to state this mixed formula.

For a fixed cubical region whose boundary stays separated from the two source positions, one may sample its six oriented face integrals by the corresponding coarse coordinate faces moved $O(b_N)$ to nodes and the two-dimensional Riemann weights. On fixed compact buffered source sets, (4) is smooth near each face and the same uniform calibration proves convergence to $\int_{\partial D} n^\mu B_{\mu\nu}$. Opposite faces shared by neighboring coarse boxes cancel algebraically using the same translated components. By (7) the outward integral equals the negative sum of the two derivatives selected by the box interior, precisely the sign-reversed sharp-copy convention for outward flux. If both sources are on the same side of the closed boundary the sum vanishes, while an inside/outside pair gives the unit relative-translation response. The closed comparison is at the level of these native mixed correlations.

## What the planar result leaves open

The argument controls an infinite-dimensional class of full two-source measurements on the original law, with a common local tensor template and all three-dimensional tensor tests. The calibration uses the chosen countable family of external heights and a tangent-dependent diagonal choice. It gives no uniform control between consecutive calibrated source planes. Dense heights alone do not justify integrating the external variables through three-dimensional volume. It also gives no bound on tensor–tensor norms or on the coefficients of the local quadratic template, and it does not fix open tensor data by closed flux alone. Extending this construction from the prescribed external heights to bulk magnetic tests requires additional compatibility or compactness in the normal coordinate.

## All magnetic orders on distinct time planes

There is also one sequence of centered local spin **polynomials**, with degree allowed to increase, that realizes the original unit contacts at every fixed magnetic order on pairwise distinct rational time planes. It can retain (4) for two external sources. The following triangular construction uses the actual higher moments, including their connected parts.

For finitely many disks $D_1,\dots,D_l$ on distinct planes consider, simultaneously, the compact product $L_J=\prod_{j\in J}D_j$ for each nonempty even subset $J\subset\{1,\dots,l\}$. Its points have pairwise separated distinct labels. For each even $k\ge2$ use the centered local words with $k$ distinct magnetic marks, whose native response on this direct sum of spaces of continuous functions is
$$
 s_{k+|J|}(x_1,\dots,x_k,p_J)-s_k(x_1,\dots,x_k)s_{|J|}(p_J).
$$
Finite-mirror analyticity and the connectedness of the configuration space of $k$ distinct points in $U$ extend the closed span for each fixed $k$ from the local ball to all of $U$, by the same measure argument as for two marks. No ordinary variance assertion for point fields is used.

Choose a nonempty even set $I$ of designated planes, place one of $k=|I|$ marks at signed normal offsets from each such plane, and integrate their tangential coordinates against a compact continuous weight extending $w\in C(L_I)$. For each mark apply its own normalized operation $\mathcal L_\epsilon/Z_\epsilon$, taking the limits one mark at a time. On $L_J$ the result is
$$
 1_{I\subset J}\, w(p_I)\,s_{|J\setminus I|}(p_{J\setminus I}),\qquad s_0=1.       \tag{8}
$$
To see this, during each single limit the other signed offsets are held at fixed, nonzero, sufficiently small distances, so all the other mutual distances have positive lower bounds. If there is no external point in the current mark's plane, the response is smooth there and the normalized symmetric difference tends to zero uniformly. If that plane carries $p$, the original [GKS and current recursion](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-moment-decomposition.md) gives
$$
 0\le s_m(x,p,\mathbf y)-K(x-p)s_{m-2}(\mathbf y)
 \le\sum_{j} K(x-y_j)s_{m-2}(p,\mathbf y_{\widehat j}) .
$$
The real right side is bounded uniformly with the other offsets fixed. Its signed difference on the left has separated derivative bounds of all orders $C_k r^{-k-N_m}$ for a finite $N_m$, by the quantitative analytic theorem for $s_m$, $s_{m-2}$ and $K$. Precisely the interpolation and area estimate leading to (2) eliminates that remainder after dividing by $Z_\epsilon$. The surviving direct term evaluates the continuous weight at the tangential coordinate of $p$ by (3) and removes the two matched variables from the moment. This works uniformly in all remaining external and integrated coordinates on their compact sets. The subtracted vacuum term is smooth in the first marked plane, with other mark positions separated, and vanishes at this first step as well. Iteration proves (8).

The direct sum over all nonempty even $J$ is consequently in the joint closed span. First prescribe the data on the two-plane sets using their own (8). For each higher even cardinality take the target minus what the earlier stages produced there and apply (8) for each set of this size. These corrections vanish on all smaller sets and on the other sets of the same size. After finitely many stages all data have the prescribed values. Odd external moments vanish for every chosen insertion by spin-flip symmetry; the vacuum value is zero by centering.

For a concrete extension of (4) let $S(\mathbf p)=s_n(\mathbf p)$ at separated external positions of every even order $n\ge4$ and set $a_i=\nabla_{p_i}S(\mathbf p)$. Use the specified symmetric kernel
$$
 B^{(n)}_{\mu\nu}(z;\mathbf p)=\sum_i\big[
  (\partial_\mu G_0(z-p_i)) a_{i,\nu}
 +(\partial_\nu G_0(z-p_i)) a_{i,\mu}
 -\delta_{\mu\nu}\,\nabla G_0(z-p_i)\!\cdot\!a_i\big].             \tag{9}
$$
Its divergence in $z$ is exactly $-\sum_i\delta(z-p_i)\partial_{p_i^\nu}s_n(\mathbf p)$ because the two mixed Hessian terms cancel. This choice is a right inverse of the divergence for the given separated-source Ward data. It is the same prescription for all source positions at a given order and is not inferred to be the physical open stress of the tangent. On compact sets of fixed, distinct source planes the $a_i$ are uniformly bounded, and (9) obeys the quadrature bound $C(1+\sum_i|z-p_i|^{-2})$. The sets of relative heights at a common node in the coarse construction are pairwise distinct. Assign (4) on their two-element subsets and (9) on all even subsets of size at least four, using the same formulas also on unused relative-plane combinations. Translation invariance and symmetry of the original moments guarantee compatibility when a set occurs at more than one node. The direct-sum density supplies one finite centered combination per tensor component, common to *all* magnetic orders and positions in this finite stage. The degree is bounded by the number of relative planes at that stage.

Each $k$-mark summand is discretized as its centered native spin product divided by $d_R^k$. The finite-stage local uniform lattice hierarchy theorem, slow diagonal choice and the contact quadrature now give the analogue of (6) at every fixed order, uniformly over the compact tangential positions on the fixed distinct rational planes. Every source then has its native unit contact, for the complete interacting moment $s_n$. The finite-stage degree, coefficient size and the mesh threshold can grow rapidly. The quadratic result is the lower-degree option when only the two-source family is being tested. The all-order result still leaves full three-dimensional bulk smearing, external collision strata, and control of the open response beyond the calibrated slice data unresolved.

One can additionally prescribe compatibility with the Gaussian branch at **every** magnetic order. Define a connected kernel $b_I$ by (4) for $|I|=2$, by the right side of (9) with $S$ replaced by the original connected cumulant $U_{|I|}$ for even $|I|\ge4$, and by zero at odd orders or with no legs. For the full target choose
$$
 \widetilde B^{(n)}(z;\mathbf p)
  =\sum_{\varnothing\ne I\subseteq[n]} b_I(z;p_I)\,s_{n-|I|}(p_{I^c}).
$$
The divergence still gives the derivative of the full original moment. For each differentiated source, classify the magnetic cumulant partitions by its unique block $I$ containing that source, then sum the remaining partitions into $s_{n-|I|}$. All bounds used in the planar quadrature persist on separated external configurations. On a Gaussian tangent only two-leg blocks survive, giving exactly the same-mass Wick stress at all orders. The same direct-sum calibration works with this choice and realizes the prescribed connected mixed amplitudes of the actual interacting magnetic cumulants on the planar tests.
