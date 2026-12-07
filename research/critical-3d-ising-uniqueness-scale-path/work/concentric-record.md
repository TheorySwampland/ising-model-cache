# Concentric collision records lose their joint dependence

Use the smoothed records of [the finite-source comparison](independent-pair-record.md). Take the same density $h$, coordinate map $\iota$, intensity parameter and positive heat time at every scale. At scale $n\ge1$ and integer center $y$, apply their construction in relative coordinates $(x-y)/n$ to the common infinite critical FK configuration. Use fresh independent Poisson and smoothing random variables for each observation. Write $A_{n,y}$ for its full record, $P_n$ for its marginal law and $U_A$ for the number of retained points. For any finite list of inner scales $R_i\ge1$ set $B=\sum_i R_i$ and $I_y=(A_{R_i,y})_i$, with all independent samplers conditional on the single geometry. For some $C,\zeta>0$ depending only on the observation parameters,
$$
 d_{\rm TV}\big(\operatorname{Law}(I_0,A_{S,0}),
                  \operatorname{Law}(I_0)\otimes P_S\big)
 \le C\min\{1,(B/S)^\zeta\}. \tag{1}
$$
The constants do not depend on the length of the inner list. A geometrically separated history ending at $R$ has $B\le C R$. The comparison includes dependence of different clusters and all the smoothed locations without matching cluster identities across scales. The marginal laws may still differ.

## Translation of the larger record

For $|y|_\infty\le d\le S$, the cluster emission densities $g_{C,y}$ used at the outer scale satisfy
$$
 \|g_{C,y}-g_{C,0}\|_1\le C(d/S)u_C^*,\qquad
 \|g_{C,y}\|_1+\|g_{C,0}\|_1\le C u_C^*,\quad
 u_C^*=b_S\sum_{x\in C} h^*(x/S)
$$
with one wider Gaussian $h^*$. This follows term by term from the Gaussian derivative envelope, the globally Lipschitz map $\iota$ and the smooth heat kernel. Conditional on the common geometry, use a shared Poisson process of the pointwise minimum intensity for each cluster and independent residual processes. A residual point changes the post-singleton record only when there is another point in the union of the two coupled processes of its cluster. The expected number of ordered pairs with at least the first point residual is at most $C(d/S)\sum_C(u_C^*)^2$, by Poisson factorial moments. Thus the two outer conditional laws have a coupling with mean discrepancy probability $C d/S$ after averaging. This coupling uses neither inner marks nor inner record tests.

## Mixing translations of the entire inner history

For bounded measurable $F,G$ of a history and distinct integer centers,
$$
 |\operatorname{Cov}(F(I_x),G(I_y))|
 \le C\|F\|_\infty\|G\|_\infty
       \min\{1,B/|x-y|_\infty\}. \tag{2}
$$
For distance at least a fixed multiple of the largest inner scale, isolate disjoint free boxes around the two centers of radii one quarter their distance. Couple one FK configuration with both boxes disconnected below the native full configuration. The two complete box histories are independent under the cut; the entries of a single history keep their common FK geometry. Each original record of scale $R_i$ changes with probability $O(R_i/|x-y|_\infty)$ by [the single-box proof](finite-box-comparison.md). One can first restrict the source to the central quarter of its box and account for its Gaussian tail as there. Inside either box the lower graph is exactly the single free box regardless of the other cut. Use the same coupled geometries for every scale and independent samplers for the entries. A union bound on changed records, followed by comparison of product and marginal expectations, proves (2). Use boundedness at shorter distances.

The number $U_A$ has a uniform exponential tail. A cluster with Poisson mean $v$ contributes $N\mathbf1_{N\ge2}$. For $0<s\le s_0$ its exponential moment is at most $e^{C s v^2}$: for $v\ge1$ this follows from the ordinary Poisson MGF; for $v<1$, sum $\sum_{k\ge2}(e^{sk}-1)e^{-v}v^k/k!\le C s v^2$. Multiply over clusters and use the uniform small exponential moment of $\sum_C m_C(h)^2$ proved in [the collision note](fk-collision.md). This yields $\Pr(U_A>j)\le C e^{-sj}$, uniformly.

## Smoothing only the outer record

Suppose $S\ge B$ and $B\le d\le S$. Use integer translations in $D_d=[-d,d]^3\cap\mathbb Z^3$. For any joint test $|H|\le1$, exact stationarity gives
$$
 E H(I_x,A_{S,0})= E H(I_0,A_{S,-x}),\qquad x\in D_d.
$$
The outer translation coupling leaves the inner history the same, since the two outer samplers can be coupled conditional on geometry independently of the history's samplers. Thus replacing $EH(I_0,A_{S,0})$ by the spatial average of $EH(I_x,A_{S,0})$ costs $C d/S$. This uses translation of the full geometric experiment with spatial coordinates referred to the moving center; translation invariance of the individual marginal alone would not suffice.

Split the outer heat time into two equal parts, with independent displacements at the second step. Condition on the first-stage outer record $A'_{S,0}$. Encode its group sizes in increasing order, resolve groups of equal sizes by an independent uniform permutation, and order each group's points uniformly. For each possible size type $\lambda$ with $j$ positions, the outer conditional density after the second blur is a function $p_{\lambda,z}(A'_{S,0})$ on $z\in T^j$ bounded by $K^j$, $K=\max(1,\|k_{t/2}\|_\infty)$. Explicitly it is zero unless the type matches, and otherwise is the average, over the allowed orderings of the observed points $(v_1,\dots,v_j)$, of $\prod_{a=1}^j k_{t/2}(z_a-v_a)$. For the empty type take its indicator on the one-point reference space. There are at most $2^j$ types at size $j$, each on a unit-volume reference space. Forgetting labels recovers the specified record; pull $H$ back by this map.

For fixed $(\lambda,z)$, write $F_{\lambda,z}(I)=H(I,(\lambda,z))$, let $m_{\lambda,z}=EF_{\lambda,z}(I_0)$, and denote by $\bar F_{\lambda,z}$ the average of $F_{\lambda,z}(I_x)$ over $D_d$. All histories can be placed on the same FK realization, with fresh sampling randomness given it. The integer shell count and (2) give, uniformly over the joint test and $(\lambda,z)$,
$$
 E|\bar F_{\lambda,z}-m_{\lambda,z}|\le C\sqrt{B/d}.
$$
Indeed the mean of the right side of (2) over pairs of centers is at most $C B/d$, including coincident centers. The joint test averaged over translations minus its expectation under the product in (1) equals
$$
 \sum_\lambda\int E\big[
 p_{\lambda,z}(A'_{S,0})(\bar F_{\lambda,z}-m_{\lambda,z})\big]dz.
$$
The identity uses conditional independence of the outer second-blur marks from all histories given the first-stage record and the rest of the underlying experiment. It assumes no independence between the first-stage record and the histories.

For $j\le J$ the absolute contribution is at most $C(3K)^J\sqrt{B/d}$. Larger types cost at most $2\Pr(U_{A_{S,0}}>J)\le C e^{-sJ}$ by the outer-point tail. Taking $J$ a sufficiently small fixed multiple of $\log(d/B)$ and absorbing bounded ratios gives $C(B/d)^\gamma$ for some $\gamma>0$. Including translation costs and optimizing $d\asymp S(B/S)^{\gamma/(1+\gamma)}$ proves (1). If $S<B$, boundedness suffices.

For scales $S_1,\ldots,S_m$ in increasing order, the distance of their joint record law from the product of all its marginals is at most $C\sum_{j=2}^m\min\{1,[(\sum_{i<j}S_i)/S_j]^\zeta\}$, by successive triangle inequalities for product measures. For a single pair with $R/S\to0$, every joint limit of the two native complete experiments is the product of its marginal limits. This independence compares the joint law with a product; identifying the finite-box marginal laws at distinct starts remains necessary for field uniqueness.

## A magnetic perturbation washed out of the outer geometry

Fix a real smooth compact inner test $f$ and add the magnetic field $t b_R f(x/R)$ to the spins, for any real $t$. Marginalizing the original Edwards–Sokal coloring changes its ordinary FK bonds by the density
$$
 L_t/Z_t= Z_t^{-1}\prod_C\cosh(t m_C(f)),\qquad
 Z_t=E e^{tX_{1/R}(f)}\ge1.
$$
This is the true bond marginal with the original couplings. Let $P_S^t$ be the outer record law under those bonds. Independently sample the inner raw collision record with rate parameter $r=1+|t|$, using site weights $b_R h(x/R)$ and saving the physical positions of the sampled sites (multiplicities allowed) with no blur. For each retained group $A$, use
$$
 T_A=\tfrac12\sum_{\epsilon=\pm1}
       \prod_{u\in A}(1+\epsilon t f(u)/(r h(u))),\qquad T=\prod_A T_A .
$$
Empty and singleton groups have factor one. The Poisson product formula gives $E[T\mid\mathrm{FK}]=L_t$. The score may be signed, which causes no change to this identity.

For every fixed even integer $p\ge2$,
$$
 E |T|^p\le C_p e^{C_{p,f} t^2}. \tag{3}
$$
Indeed take $p$ independent colors per cluster to compute the $p$-th power. Conditional Poisson integration then gives an exponential whose exponent sums over nonempty $A\subseteq\{1,\ldots,p\}$. Each summand is a spin field evaluated with coefficients $t^{|A|}r^{1-|A|}b_R f^{|A|}h^{1-|A|}$ at the rescaled sites, using the product of the corresponding colors per cluster. For fixed $A$ these products are fair and independent over clusters, hence this summand has the original normalized spin marginal. Hölder for the finite list of summands and the native subGaussian bounds give (3), since $|t^{|A|}r^{1-|A|}|\le |t|$; all profiles are fixed smooth compact functions. The identities are finite first and then pass by source restriction; only clusters hitting $\mathrm{supp}(f)$ matter for the score. No bound on the number of microscopic sites enters (3).

The proof of (1) permits this unblurred inner observation: only the outer observation was smoothed in the density argument. In (2), the inner free-box Poisson comparison costs $C r^2 R/|x-y|_\infty$, including the Gaussian tail, by its expected number of changed pairs. Replace $B$ by $r^2R$, retaining the original constants and exponent for the outer marginal. For a bounded outer test the difference under the field is the integral of $T/Z_t$ times that test against the joint law minus the product. Apply Cauchy–Schwarz under the absolute signed difference, dominated by the sum of those two laws. Their inner marginals agree, so (3) yields
$$
 d_{\rm TV}(P_S^t,P_S)\le C e^{C_f t^2}
                \min\{1,(r^2R/S)^{\zeta/2}\}. \tag{4}
$$

There is also a direct transport estimate for the actual ranked clusters. Let $M_S(y)$ consist of all cluster masses for one nonnegative fixed smooth outer window $v$, in decreasing order and padded by zeros in $\ell^2$. Here $v$ is compactly supported or Gaussian; its bounded shifts and first derivatives admit a common Schwartz envelope. Write $\mathcal L_t$ for law under the perturbed FK marginal. For every fixed even $p>2$,
$$
 W_1(\mathcal L_t M_S(0),\mathcal L_0 M_S(0))
 \le C_{p,f,v} e^{C_{p,f,v}t^2}
       (r^2R/S)^{(p-2)/(3p-2)},\qquad r^2R\le S. \tag{5}
$$
The metric on ordered lists is the full $\ell^2$ distance. In particular each finite truncation obeys the same bound.

To prove this, the raw small records at two spatial centers have joint distance to product at most $C\min(1,r^2R/|x-y|_\infty)$: isolate the two independent free boxes as in (2), here keeping the whole two-record law. With $T_x$ the local score, Hölder against the variation of joint-minus-product and then (3) give
$$
 |\operatorname{Cov}(T_x,T_y)|
 \le C e^{C t^2}\min(1,r^2R/|x-y|_\infty)^{1-2/p}.
$$
The $p/2$-moment of the product is bounded by Cauchy–Schwarz under either law. Hence the spatial mean satisfies
$\|\bar T-ET\|_2\le C e^{C t^2}(r^2R/d)^{(1-2/p)/2}$ on $r^2R\le d\le S$ by integer shell counting.

Use the same FK clusters to pair the masses for $M_S(y)$ and $M_S(0)$ before sorting them; decreasing rearrangement cannot increase their squared matching cost. The derivative envelope for $v$, followed by the native covariance bound for that envelope, gives $\|M_S(y)-M_S(0)\|_{L^2(\ell^2)}\le C d/S$. Also $E\|M_S(0)\|_2^2\le C$. For any 1-Lipschitz test $H$ vanishing at zero, apply translation stationarity, first to weighted $E[T_0 H(M_S(0))]$, just as above. The shift error is at most $C\|T\|_2 d/S$, and replacing its spatial mean by the product of expectations costs at most $\|\bar T-ET\|_2\|H(M_S(0))\|_2$. Divide by $Z_t\ge1$, optimize in $d$, and apply Kantorovich duality to get (5). Common higher moments under the perturbed law follow by (3), conditional Jensen and Cauchy–Schwarz with the original FK moments. Thus convergence in (5) at fixed $t$ also transfers to $W_2$ by interpolation. For sufficiently small $c_f>0$, (4) and (5) wash out even a diverging normalized magnetic field $|t|\le c_f\sqrt{\log(S/R)}$ as $R/S\to0$, with fixed windows and fixed $p$. They do not compare the two *unperturbed* marginal scale laws.
