# Composition and elementary variation of the regional translation

Fix the original nearest-neighbor zero-field critical free state and the exact window coefficient $b=b(a)$ of [the foundation](../input/foundation.md). Use the actual integer selector $R=1/a$ of [the Euclidean tangent construction, equations (12)–(15)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md), further extracted for the magnetic law. In either of its two growth cases there is a fixed $1<\alpha_0<3/2$ with $\chi_m/\chi_R\le(m/R)^{\alpha_0}$ for $1\le m\le R$. Window and box normalization are comparable as in the foundation, and all limits below use the window itself. Results about native sharp traces use this **lattice** selection condition.

Let $F=\prod_i X_i$, with $X_i=X_a(f_i)$ and any fixed finite family of unmodified smooth compact bulk profiles, including arbitrary overlaps. In the sign convention of the [centered sharp copy](rough-collar-shape.md), a positive region velocity $v$ has response $\sum_i\int f_i v\cdot\nabla m_i$, where $m_i$ is the smooth pinned moment of the other legs in [the force calculation](time-analytic-force.md). We obtain the following facts at this normalization.

* The antisymmetrized composition of two one-mesh translations on boxes has the full contact of their vector-field commutator, supported on pieces of the two boundaries. Any finite linear combination of these box velocities obeys the same bilinear rule when the boundaries from the two families intersect transversely or are disjoint.
* Moving a site in or out of a macroscopic region recovers its unit volume-force density after division by the volume of **one lattice cell**, at every magnetic order. This compares the two complete regional likelihoods and is uniform over the location of the moved site.
* A two-step combination of original collar likelihoods removes the first nonlinear shape error of each closed region. For a fixed rectangular partition, shared interfaces cancel in mixed readings up to $o(a^2)$ on the selected magnetic sequence. The coefficient it removes can be written in the magnetic field itself on surfaces and volumes.

## Native surface smears

Set $d_a=a^3/b$. For measure weights on lattice points define $X_a[\lambda]=d_a^{-1}\sum_p \lambda(\{ap\})\sigma_p$. Thus the usual smooth weights are $a^3 f(ap)$. On a bounded box the selector, axial comparison and window comparison from the cited construction give
$$
  d_a^{-2}G(p-q)\le C (|ap-aq|+a)^{-u},\qquad u=3-\alpha_0<2.
$$
This includes the same site by using the selector at $m=1$. Let a sequence of signed weights have total variations supported on a common compact set and satisfying
$$
                 |\lambda_a|(B(x,r))\le C(r+a)^2
                 \qquad(0\le r\le1).
\tag{1}
$$
Then its magnetic field has uniformly bounded $L^s$ norm for every fixed finite $s$. Shell summation bounds a pinned covariance row uniformly; the part at distances at most $\delta\ge a$ is $O(\delta^{2-u})$. The original zero-field pair bound on even moments with the absolute weights then gives the assertion. If $\lambda_a\Rightarrow\lambda$ weakly, all such fields, jointly with any fixed finite number of other convergent weights satisfying (1), converge in mixed moments to the tangent field smeared by the corresponding measures. For detail, convolve each discrete weight in physical space with a fixed smooth compact approximate identity of width $\epsilon$ and sample with volume weights on the grid. These smooth weights obey (1) uniformly for $a\le\epsilon$, and for fixed $\epsilon$ their smears converge by the original smooth moment theorem (the convolutions converge in all compact smooth norms). The squared difference from the original weight has a vanishing iterated bound as $a\to0$, then $\epsilon\to0$: use the row estimate on all covariance pairs at distance at most $\delta$, and on the complement use local uniform convergence of the native covariance and uniform continuity after a smooth cutoff. A mollified lattice sum can equivalently be normalized to preserve mass; at fixed $\epsilon$ the sampling error tends to zero. Higher $L^s$ errors follow by interpolation with the uniform even-moment bounds. The same two-point argument defines the tangent smear as a limit of mollifications. It also handles signed measures that meet or coincide. This argument only invokes separated convergence for the two-point function.

For a compact region $D$ set $D_a=\{p:ap\in D\}$ with fixed half-open conventions on boxes. Write
$$
 Y_{i,k}(D)=b\sum_{p\in D_a} f_i(ap)(\sigma_{p+ke}-\sigma_p),\qquad h=ka
$$
for fixed positive integer $k$ and coordinate vector $e$. By summation by parts the weights of $Y_{i,k}/h$ are $a^3[h^{-1}(f_i1_{D_a}(\cdot-ke)-f_i1_{D_a})]$, where the shift is on grid labels. For any finite union of coordinate boxes they are bounded volume weights plus weights of size $O_k(a^2)$ in finitely many face layers. They obey (1) and converge against smooth tests $\varphi$ to $\int_D f_i\partial_e\varphi$. Hence
$$
 Z_i(D)=X[-1_D\partial_e f_i\,dx + n_e f_i\,dS_{\partial D}]
 \quad\text{is the mixed-moment limit of }Y_{i,k}(D)/h.
\tag{2}
$$
The all-space increment divided by $h$ has limit $W_i=-X(\partial_e f_i)$. The surface bound also holds uniformly for any family of bounded masks whose directional boundary edge counts in lattice balls of radius $L\ge1$ are at most $C L^2$. Convergence to (2) in that case requires convergence of the volume indicators with the stated limit; the uniform moment bound itself does not.

## The commutator on a seam

Take two bounded half-open coordinate boxes or finite unions $D,E$, and two positive or negative coordinate vectors $e,d$. Assume their boundaries meet only along finitely many line segments and points, allowing no common two-dimensional face patch. Set $u(p)=1_{D_a}(p)$, $w(p)=1_{E_a}(p)$, $A(p)=p+u(p)e$, $B(p)=p+w(p)d$. For a read map $P$ use the output configuration $\sigma_{P(p)}$ and its original-law density $\rho_P$. Then
$$
 \lim_{a\to0} \left\langle \frac{\rho_{B\circ A}-\rho_{A\circ B}}{a^2}F\right\rangle
 =\sum_i\left[
 -\int_{\partial E\cap D^\circ} n_E\cdot e\;f_i\,\partial_d m_i\,dS
 +\int_{\partial D\cap E^\circ} n_D\cdot d\;f_i\,\partial_e m_i\,dS
 \right].
\tag{3}
$$
The right side is the pairing with $1_D(\partial_e1_E)d-1_E(\partial_d1_D)e$. Reversing the order reverses the sign. Both densities are original even spin functions supported within a fixed number of lattice steps of the union of the boundaries: away from these strips both maps are translations by bounded lattice vectors with unique preimages. The equality constraints, unused input spins and unmatched bonds in the finite-volume [copy proof](sharp-region-translation.md) lie in a bounded enlargement of the strips. No inverse read map or division by a pushforward density is needed. This collar support need not reduce to the active pieces of the two surfaces appearing in the **mixed response**.

For each source let $X_i^P=b\sum f_i(ap)\sigma_{P(p)}$. Under either composition $\|X_i^P-X_i\|_s=O(a)$ for all fixed $s$. Indeed the map is a translation of length at most two on each of finitely many box cells cut out by the original and one-step translated faces. Telescoping translations, or summing coefficients by parts in those cells, gives the bound from (1). The same face-count bound works when a cell is only one step thick. The mismatch $M_i=X_i^{B\circ A}-X_i^{A\circ B}$ involves at most $O(R^2)$ terms, since the two reads agree except within one step of either boundary on the source compact. At each affected site the spin difference can be routed along a bounded-length nearest-neighbor path. Each edge gets $O(1)$ contributions, each of size $O(b)$. [Signed Gaussian domination, equation (3)](rough-collar-shape.md) therefore gives
$$
               \|M_i\|_s\le C_s bR=o(a),
 \qquad bR^2\le C\sqrt{R/\chi_R}\longrightarrow0.
\tag{4}
$$
Telescope the two products of $X_i^P$. In the term featuring $M_i$, returning all spectator fields to their original $X_j$ costs $O(a)\,O(bR)=o(a^2)$ by Hölder. This uses no clearance between the sources and the faces.

For the remaining single difference, translation invariance gives the summand $a^3 f_i(ap)[m_{a,i}(a B(A(p)))-m_{a,i}(a A(B(p)))]$, with $m_{a,i}\to m_i$ locally in $C^k$ for every fixed $k$. At a mismatch the integer displacement difference is exactly
$$
 u(p)[w(p+e)-w(p)]d-w(p)[u(p+d)-u(p)]e.
$$
Taylor expansion about $ap$ costs $O(a^2)$ per mismatch before its volume weight; their total error divided by $a^2$ is $O(a)$. Face Riemann sums of the displayed differences divided by $a$ give (3). Cells within a fixed number of steps of intersecting edges or corners contribute $O(a)$ after normalization. This proves the full response on arbitrary ordinary smooth sources. The predetermined two families of regional velocities can be combined linearly in (3) for each finite collection. For disjoint separated domains the two read maps themselves commute. Coincident faces need a joint one-sided trace convention and are outside (3).

## Comparing two macroscopic collars one cell apart

Write $J_k(D)=(\rho_{D,+ke}-\rho_{D,-ke})/(2ka)$. Let $g_{a,k}(x)=\sum_i f_i(x)[m_{a,i}(x+kae)-m_{a,i}(x-kae)]/(2ka)$ and $r_k(D)=\langle J_k(D)F\rangle-a^3\sum_{p\in D_a}g_{a,k}(ap)$. For $X'_i=X_i+Y_{i,k}(\mathbb Z^3)$, translation of the input in the reverse-copy expectation gives exactly
$$
 2h\langle J_k(D)F\rangle
 =\mathbb E\left[\prod_i(X_i+Y_{i,k}(D))-\prod_i(X'_i-Y_{i,k}(D))\right].
\tag{5}
$$
The constant terms cancel and degree one gives the displayed $g_{a,k}$. Let $D_a,D'_a$ have uniformly bounded directional boundary growth as after (2), and differ on a single site. In every fixed $L^s$ the difference of each of their $Y$'s is at most $C b$; each undifferenced $Y$ costs $O(a)$. For degree two in (5) the difference of the two *spectator* products costs a further $O(a)$ since $X'_i-X_i=O_{L^s}(a)$. For degree three or higher at least two other $Y$'s supply that factor $O(a^2)$. Telescoping and dividing by $2h$ yields
$$
             |r_k(D)-r_k(D')|\le C_{F,k} ba.
\tag{6}
$$
Its ratio to one cell volume $a^3$ is $O(\sqrt{R/\chi_R})=o(1)$. Thus the difference of the two parent collars per added cell converges to $\sum_i f_i\partial_e m_i$ at the cell, uniformly on compact sets; for deletion reverse the sign. This compares two complete likelihoods whose common macroscopic boundary can pass through other magnetic probes. It refines the size threshold in [the arbitrary-mask estimate](rough-collar-shape.md) under the stated surface geometry. The same proof telescopes the $Y$'s directly with the bound $C b\#(D_a\triangle D'_a)$ and requires the growth condition only at the two end masks. The nonlinear error divided by their symmetric-difference volume then has the same bound.

## The first nonlinear coefficient and its removal

Fix $D$ as in (2), and write $X_i^*=X(f_i)$ in the selected tangent. Dividing the part of (5) of degree at least two by $2h^3$ and using (2) gives, for every fixed $k$,
$$
\begin{split}
 \lim_{a\to0} \frac{r_k(D)}{(ka)^2}
 &=\sum_{i<j<l}\mathbb E\left[Z_i(D)Z_j(D)Z_l(D)\prod_{s\notin\{i,j,l\}}X_s^*\right]\\
 &\quad-\frac12\sum_{i<j}\sum_{l\notin\{i,j\}}
 \mathbb E\left[Z_i(D)Z_j(D)W_l\prod_{s\notin\{i,j,l\}}X_s^*\right].
\end{split}
\tag{7}
$$
In degree two expand the spectator difference to first order in $X'_l-X_l$; the other terms there contain at least two whole-space increments. In degree three the spectator sum supplies the factor two. Every higher degree has at least four $O(h)$ factors before dividing by $h^3$. This proof keeps the actual interacting moment and all surface intersections. In particular the coefficient vanishes at order two, where [exact additivity](rough-collar-shape.md) already holds.

The new even native representative $J^{(4)}(D)=(4J_1(D)-J_2(D))/3$ has physical thickness $O(a)$ and the same support and normalization conventions. Its combination cancels (7) since that coefficient is independent of $k$. Moreover $(4g_{a,1}-g_{a,2})/3=\sum_i f_i\partial_e m_{a,i}+O_F(a^4)$ by the uniform fifth derivatives of the smooth pinned functions. Consequently
$$
    \langle J^{(4)}(D)F\rangle
       =a^3\sum_{p\in D_a}\sum_i f_i(ap)\partial_e m_{a,i}(ap)+o_{D,F}(a^2).
\tag{8}
$$
The comparison in (8) uses the *native smooth pinned moment* and its volume sum. No rate for magnetic convergence or surface quadrature has been used. On every fixed finite disjoint rectangular partition these native sums add exactly, so the nonadditivity of (8) is $o(a^2)$ for the unchanged magnetic probes. The rates and composition law control the magnetic action of the closed collars. Constructing a single area density on open faces with the same undifferentiated flux remains a separate step.

## A common lattice action for all smooth velocities

The [finite smooth deformation](finite-deformation.md) already realizes ordered smooth deformation responses using displacement times tending to zero more slowly than every mesh power. Here each constituent displacement is **one lattice step**, including in the twofold commutator with denominator $a^2$, and both copies come from elementary closed cubical collars. There is a single translation-covariant family of linear operators $\mathcal L_a(v)$ on original cylinder functions, linear in **any** compact smooth vector field $v$. It is built entirely out of the regional copies. On every fixed magnetic polynomial its action and its commutator satisfy the following stronger statements in the original spin probability norm, for every fixed $1\le s<\infty$. Put $D_v f=-\nabla\cdot(vf)$ and $[v,w]=(v\cdot\nabla)w-(w\cdot\nabla)v$. Then
$$
\begin{split}
 \left\|\mathcal L_a(v)F-\sum_i X_a(D_v f_i)\prod_{j\ne i}X_j\right\|_s&\to0,\\
 \left\|[\mathcal L_a(w),\mathcal L_a(v)]F-
          \sum_i X_a(D_{[v,w]} f_i)\prod_{j\ne i}X_j\right\|_s&\to0 .
\end{split}
\tag{9}
$$
The reversed operator order in the second line is due to the pullback on densities. This also identifies the commutator action against additional fixed unchanged magnetic probes by Hölder. The expectation of the right side is the true regional force tested by the smooth bracket velocity, by integration by parts on the pinned moments.

Choose $m=m(a)$ a positive integer with $\ell=am\sim1/\log R$. Partition the lattice into half-open cubes of $m$ lattice sites per edge. Average all $m^3$ translations of this partition modulo its period, denoting this finite average by an overbar. Let $c_D$ be the physical center of a cube of lattice sites. Write $U_{D,\nu}F(\sigma)=F((\sigma_{p+1_D(p)e_\nu})_p)$ for the copy acting on observables. Define
$$
 \mathcal L_a(v)=
  \overline{\sum_{D,\nu}v^\nu(c_D)(U_{D,\nu}-I)/a}.
$$
All sums are finite for each velocity. Each summand changes reads in just its own cell. Its original expectation is represented by a one-step likelihood on the cell boundary. A commutator summand for two cells is zero when their one-step enlargements do not meet. For interacting cells its expectation is represented by the two composition likelihoods considered above, on an $O(\ell)$ neighborhood of either cell. This gives shrinking support for each term in the regional decomposition. The action on all bulk sources uses the same regional operators.

On a linear magnetic field the definition is exact:
$$
 \mathcal L_a(v)X_a(f)=X_a(D_{a,v} f),\qquad
 D_{a,v} f(x)=\sum_\nu
 \frac{(\bar v^\nu_a f)(x-a e_\nu)-(\bar v^\nu_a f)(x)}{a}.
\tag{10}
$$
Here $\bar v_a(x)$ is the average of $v(x+\xi)$ over the $m^3$ possible offsets from a lattice site to the center of its cell, each with equal probability. Use the same finite average to extend $\bar v_a$ smoothly to all real $x$. It tends to $v$ in every compact smooth norm, with error bounded by $C\ell$ times one additional derivative. Hence $D_{a,v}f\to D_vf$ in every compact smooth norm, with common compact support. In that sense $[D_{a,w},D_{a,v}]f\to[D_w,D_v]f=D_{[v,w]}f$ as well, by the first-difference bound from one additional derivative. Thus (9) holds on a linear field, including in the original probability norm by the native moment bounds.

For a general product at a fixed grid offset, all one-cell increments $U_{D,\nu}X_i-X_i$ are $O_{L^q}(a)$ by (1), uniformly in the cell size $\ell\le1$, its position and the offset. Only $O(\ell^{-3})$ cells meet a fixed compact set of coefficient centers. Expanding each product, the terms with at least two increments cost $O_{L^s}(a\ell^{-3})$ after division by $a$ and summation. The linear terms add to $\sum_i X_a(D_{a,v}f_i)\prod_{j\ne i}X_j$ after the offset average, proving the first line.

Expand the commutator using two independently averaged offsets. For each pair of cells, the constant and one-copy terms cancel before summation, leaving the difference of the two full products in opposite read orders. For **every** pair of offsets there are at most $C\ell^{-3}$ interacting cell pairs with nonzero coefficients, since each first cell meets the one-step enlargements of at most a bounded number of second cells. Telescoping the two products and replacing the spectators by their bare values gives an $L^s$ error bounded per interacting pair by $C a bR$ before the division by $a^2$. Indeed each one-field mismatch obeys (4), regardless of whether any faces coincide, while each spectator increment under either composition costs $O_{L^q}(a)$ by the face-layer argument. Hölder applies at arbitrarily large fixed $q$. The cumulative error is $O(\ell^{-3} bR^2)=o(1)$ because $bR^2\lesssim \sqrt{R/\chi_R}\lesssim R^{-1/6}$. The remaining terms are exactly
$$
 \sum_i \big([\mathcal L_a(w),\mathcal L_a(v)]X_i\big)\prod_{j\ne i} X_j
 =\sum_i X_a([D_{a,w},D_{a,v}]f_i)\prod_{j\ne i}X_j .
$$
This proves the second line of (9) in $L^s$ even when $v,w$ and all magnetic sources overlap. In particular the commutator minus $\mathcal L_a([v,w])$ tends to zero on these products in the same norm. The last proof bypasses mixed trace conventions for coincident cube faces by evaluating the one-field action before the average. These probability norms concern the **pulled-back magnetic observables**. A norm on the adjoint collar densities themselves, and an open-face stress whose integral against the symmetric strain gives the ordinary mixed readings, are still needed for that route to the full stress.
