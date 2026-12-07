# One extra layer on an open patch

Take the axis direction as lattice time in a finite transverse cylinder, infinite and stationary in time. Use free transverse sides (or a transverse torus followed by critical uniqueness). Let $P$ be a finite transverse patch and $m$ a time cut. In this section $P$ refers to sites, and all magnetic normalizations continue to refer to the native critical model.

## A two-wall native observable and transverse gluing

Write $A_u=\sigma_{u,m}$, $B_u=\sigma_{u,m+1}$, $u\in P$, and put
$$
 U^P_m(A,B)=
 e^{-\beta\sum_{u\in P} A_u B_u}
 \sum_{\eta\in\{\pm1\}^{P}}
 e^{\beta[\sum_{u\sim v\ {\rm in}\ P}\eta_u\eta_v+
                    \sum_{u\in P}\eta_u(A_u+B_u)]}.
$$
The normalized observable $r^P_m=U^P_m/\langle U^P_m\rangle$ inserts one extra layer of spins only over $P$, replacing each vertical bond $A_u B_u$ by two bonds and giving the new layer free transverse boundaries. The candidate for a normal face is $(r^P_m-1)/a$. Its real-space support consists of the two patch walls. For disjoint adjacent footprints $P,Q$, integrating the independent auxiliary spins with their conditional distributions on the two separate patches gives
$$
 U^{P\cup Q}_m=U^P_m U^Q_m\,
 \mathbb E_{\eta^P,\eta^Q\,|\,A,B}
    \exp\!\left(\beta\sum_{u\in P,\ v\in Q:\,u\sim v}\eta_u\eta_v\right).
$$
The correction lies between $\exp(\pm\beta L_s)$ where $L_s$ is the number of common seam bonds. This identity concerns the unnormalized positive weights. Products of separately centered scores do not inherit it additively.

## Moving the patch to another cut

Fix $m<k$. In a finite periodic time direction one may take the temporal period large and keep both cuts far from the identification; the following comparison also follows by the infinite-cylinder transfer construction. Identify both augmented graphs using intrinsic time on each column. Exterior columns keep their original time. Each $P$-column has one extra site; for a cut at $b$, its original sites are read at $j_b(t)=t+1_{\{t>b\}}$. Intrinsic vertical edges and all transverse edges internal to $P$ are the same in both graphs. For each transverse rim edge $(u,v)$, $u\in P$, $v\notin P$, the exterior spin at time $t$ attaches to the interior spin at intrinsic time $j_b(t)$. These are all the edges that differ. The logarithm of the ratio of weights is therefore
$$
 \Delta=\beta\sum_{(u,v)\in\partial P}\sum_{m<t\le k}
                 \sigma_{v,t}(s_{u,t+1}-s_{u,t}),
$$
where $s$ denotes the interior spin in intrinsic coordinates. For the $k$-graph only $s_{u,k+1}$ is auxiliary. Translation invariance gives equal partition functions, hence $\mathbb E_k e^\Delta=1$ and $d\mu_m=e^\Delta d\mu_k$ in this identification.

For a product $F$ of two buffered magnetic probes, put the first over $P$ and inside the time interval with a one-step margin, and the second entirely outside the moved set. Let $F^+$ translate the first probe one step forward at the level of spin readouts. The pullbacks of the measured products obey $F_m=(F^+)_k$. Direct subtraction gives the **signed** identity
$$
 \frac{\langle(r_m^P-r_k^P)F\rangle}{a}
 =\frac{\langle F^+-F\rangle}{a}
  +\frac{\langle(r_k^P-1)(F^+-F)\rangle}{a}
  +\frac{\mathbb E_k[(e^\Delta-1)(F^+)_k]}a .
$$
The last term can be evaluated entirely in the original law: multiply by $r_k^P$ and integrate the single auxiliary layer conditionally given its walls. The middle term is the calibration cost of computing the translated-source derivative in the patched ensemble. The last term is the contribution of sliding the dislocation rim through the slab. For smooth sources the native first term has the magnetic translation limit. If $P$ is the full transverse section the rim is absent; in general both residuals retain their signs and original weights.

The two intrinsic graph laws have Hellinger affinity at most $e^{-c_\beta L(k-m)}$, $L=|\partial P|$. Of the $L(k-m)$ lost bonds select a fixed fraction whose endpoint pairs are mutually separated in the union graph (bounded degree). Their conditional spin pairs are independent after fixing unselected spins. The odds ratio for each selected pair is $e^{4\beta}$ in one law and $1$ in the other, with uniformly bounded external fields. The conditional Hellinger affinity is bounded away from one on the compact set of possible fields. Multiply the affinities and use Cauchy–Schwarz on the remaining marginal. This is the same finite-energy argument as the pinned closed-collar Hellinger calculation, now on the explicit vertical rim. It gives no small bound for the signed remainder.

## A perimeter bound on the reflected form

On the full transverse spin space let $P_0,C$ be the symmetric transfer matrices for patch and complement with their connecting rim bonds cut, each normalized by its own Perron root. The ferromagnetic vertical transfer is positive since its one-spin matrix has positive eigenvalues; symmetric transverse diagonal factors preserve positivity. Thus $P_0,C$ are positive contractions. Suppressing the product of the two Perron roots, the native full transfer is
$$
 K=G A G,\qquad A=P_0\otimes C,\qquad
 G(\sigma)=\exp[(\beta/2)\sum_{(u,v)\in\partial P}\sigma_u\sigma_v].
$$
Let $K\Omega=\lambda\Omega$ with $\|\Omega\|=1$ its Perron vector. Suppressing the extra positive scalar which drops out upon normalization, the one-patch-layer transfer becomes $B=G(P_0^2\otimes C)G$. Set $c=\langle\Omega,B\Omega\rangle/\lambda$. In operator order $A^2\le P_0^2\otimes C\le A$, hence $c\le1$ and
$$
 c\ge \frac{\langle G\Omega,A^2G\Omega\rangle}{\lambda}
      \ge\frac{\lambda}{\|G\Omega\|^2}\ge e^{-2\beta L}.
$$
For the last step test $K$ on the normalized $G^{-1}$-image of a Perron vector of $A$, giving $\lambda\ge\|G^{-1}\|^{-2}$, and use $\|G^{\pm1}\|\le e^{\beta L/2}$. Consequently the normalized decorated transfer lies between zero and $e^{2\beta L}K/\lambda$ as a quadratic form, independently of patch area. The centered derivative still pays $1/a$. For a fixed macroscopic footprint $L$ itself grows as $a^{-1}$. The perimeter bound and the vertical rim identity hold uniformly in transverse cylinder size; finite-support native mixed correlations of $r^P_m$ pass to the free-state exhaustion at fixed mesh.

A local tensor would need control of the complete normalized signed rim contribution and its behavior when common rims cancel across neighboring patches. Neither the perimeter estimate on reflected forms nor the area estimate for Hellinger affinity evaluates those magnetic matrix elements.

## An additive face insertion with linear seam cost

In a finite cylinder the one-spin vertical transfer is strictly positive definite for $\beta>0$. For a patch with symmetric transfer $P_0$, differentiate the positive matrix power $P_0^{1+s}$ at $s=0$. The resulting signed native wall observable is
$$
 h_P(A,B)=\frac{(P_0\log P_0)(A_P,B_P)}{P_0(A_P,B_P)} .
$$
The denominator is entrywise positive. The physical insertion is $(h_P-\langle h_P\rangle)/a$. Multiplying $P_0$ by a scalar adds a constant to $h_P$, which centering removes. Noninteger powers need not be transition probabilities; the formula is a signed observable in the original law. The preceding finite-strength surgery supplies an independent interpretation of its $s=1$ endpoint.

Cut first the edges between $P$ and its complement $Q$. The two insertions $h_P+h_Q$ decorate the native transfer by $G A\log A G$, since $\log(P_0\otimes C)=\log P_0\otimes I+I\otimes\log C$. The undivided face decorates it by $K\log K$, up to irrelevant scalar choices. Write the polar decomposition $A^{1/2}G=V K^{1/2}$, with $V$ unitary. The decorated difference is exactly $K^{1/2}D K^{1/2}$ with
$$
 D=\log K-V^*(\log A)V,\qquad
 V K V^*=A^{1/2}G^2 A^{1/2}.
$$
Since $e^{-\beta L} A\le VKV^*\le e^{\beta L}A$, operator monotonicity of the logarithm gives $\|D\|\le\beta L$, uniform in the areas of both patches. This order bound remains valid for two adjacent patches inside a larger plane: take their union as the transverse system in the displayed computation, tensor with the unchanged complementary transfer and conjugate by its diagonal rim factor. Without centering, use consistent scalar choices for all transfer matrices. Centering the observable in the full native law raises the bound to at most $2\beta L$ in the relative decorated form.

More precisely put $M(s)=A^{1/2}\exp(s\sum_{e} W_e) A^{1/2}$ where the rim multipliers $W_{uv}=\beta\sigma_u\sigma_v$ commute, $0\le s\le1$. The derivative $M'(s)=\sum_e X_e(s)$ has $-\beta M(s)\le X_e(s)\le \beta M(s)$ termwise. For positive $M$,
$$
 \mathcal L_M(X)=\int_0^\infty(M+t)^{-1}X(M+t)^{-1}dt
$$
is the derivative of the logarithm. It is order preserving and $\mathcal L_M(M)=I$. Therefore
$$
 D=V^*\sum_{e}\int_0^1\mathcal L_{M(s)}(X_e(s))\,ds\,V,
 \qquad
 \left\|\int_0^1\mathcal L_{M(s)}(X_e(s))\,ds\right\|\le\beta .
$$
These summands are indexed by individual rim bonds; the resolvents need not be spatially localized near those bonds. For magnetic probes on opposite sides of the plane the signed error is the actual matrix element of $D-\langle\Omega,D\Omega\rangle I$ between their transfer-prepared wall vectors (each absorbed up to the midpoint using $K^{1/2}$ and the common Perron normalization), divided by $a$. In this statement for a full-plane partition $\Omega$ is the Perron vector of $K$; the same centering is taken with the full-model wall state for an embedded partition. At fixed macroscopic seam length $L\asymp a^{-1}$, an average signed centered matrix element $o(a^2)$ per rim bond would suffice to remove the seam contribution. The bound $\beta$ controls all high-energy modes without supplying this low-energy gain. A common-rim counterterm also remains an option.


## Gluing a full-strength seam in a strip of shrinking physical width

The positive finite-layer weights admit a stronger, uniform gluing statement at the physical coupling. It concerns the entrywise likelihood, with both original walls fixed. Let $E$ be the set of bonds joining different members of an arbitrary partition of a transverse patch, $N=|E|$. Turn these bonds on with strength $s\beta_c$ in the *single auxiliary layer*, leaving the two wall fields $b_u=\beta_c(A_u+B_u)$ fixed. If $U$ is the glued weight and $U_j$ are the disconnected weights, differentiation of this conditional partition function gives exactly
$$
 \Gamma=\log U-\sum_j\log U_j
   = \beta_c\sum_{e=uv\in E}\int_0^1
           \langle\eta_u\eta_v\rangle_{s,b}\,ds .
$$
All edges of this conditional spin model lie in a square lattice. In the unit-bond convention $q=4\tanh\beta_c(\mathbb Z^3)<1$. Only this loose upper bound is needed: see [Qiu, critical-point bounds for the unit-bond cubic lattice](https://arxiv.org/html/2611.31872v1). Thus even the fully coupled auxiliary layer contracts uniformly in arbitrary wall fields. The original three-dimensional model is kept at criticality.

For each edge in the displayed integral compute the same expectation on its transverse radius-$r$ neighborhood with free edges at the truncation and the original wall spins and interpolation coefficients inside. Denote the resulting sum by $\Gamma_r$. Here is an elementary error estimate. Conditional on the neighboring auxiliary spins, changing one neighbor changes the one-site probability of plus by at most $\tanh\beta_c$. This follows by maximizing the difference of two logistic probabilities whose local fields differ by $2\beta_c$. Couple two heat-bath chains inside a ball with arbitrary distinct outside boundary data using the same update sites and uniforms. At stationarity their site disagreement probabilities are bounded at an interior site by $\tanh\beta_c$ times the sum for its four neighbors. Iterating from sites at least $r-O(1)$ from the artificial boundary bounds their disagreement by $C q^r$. A free truncation can be compared by the same recursion, allowing a disagreement bound one on its outermost inner layer. The product of two endpoint spins changes by at most two if either endpoint differs. Uniformly over the two walls, all lateral edges, all partition shapes and all $s$, this gives
$$
 \|\Gamma_r-\Gamma\|_\infty\le C\beta_c N q^r.
$$
Each summand in $\Gamma_r$ is an actual two-wall spin function within distance $r$ of the corresponding seam bond. Define the native positive weight $\widetilde r$ by normalizing $(\prod_j U_j)e^{\Gamma_r}$ in the *original* measure, and let $r_{\rm true}=U/\langle U\rangle$. For $\epsilon=C\beta_cNq^r$, their ratio lies between $e^{-2\epsilon}$ and $e^{2\epsilon}$ pointwise. Consequently
$$
 \frac1a\big|\langle(\widetilde r-r_{\rm true})Y\rangle\big|
 \le \frac{e^{2\epsilon}-1}{a}
                 \langle r_{\rm true}|Y|\rangle .
$$
Take $r=\lceil(\log(2+R))^2\rceil$. For polynomially many seam bonds the error vanishes at Ward normalization for any fixed product of smooth normalized magnetic probes: even its lattice supremum grows only polynomially in $R$. This includes a macroscopic patch cut completely from its complement. The constants are independent of the ambient transverse section. For a full-plane partition with a bounded patch and its complement, its finite seam size is independent of the transverse exhaustion. The glued endpoint is the native process with one more row; for buffered probes its mixed moments are exactly translated native moments. A claim about an infinite-plane likelihood as an ordinary random variable is unnecessary. For partitions in an expanding cylinder with an unbounded number of cut bonds the displayed estimate retains its explicit $N$.

Thus the *multiplicative* gluing law at full strength has a uniformly accurate correction supported at vanishing physical distance from all common patch edges. The orthogonality estimate for transferring an original vacuum to permanently disconnected cylinders concerns a different operation. Here only one auxiliary time layer has been modified.

## A signed test of the missing additive step

For a singleton patch the auxiliary sum is explicit. With $b_u^v=A_uB_u$,
$$
 U_{\{u\}}=\mathrm{const}\, e^{\kappa b_u^v},\qquad
 \kappa=\tfrac12\log\cosh(2\beta_c)-\beta_c<0 .
$$
Hence its centered positive-density increment is exactly
$$
 r_{\{u\}}-1=
 \frac{\sinh\kappa}{\cosh\kappa+\langle b_u^v\rangle\sinh\kappa}
       (b_u^v-\langle b_u^v\rangle).
$$
Take two nonnegative smooth magnetic probes in the same time half-space beyond the cut, with positive buffers. Adding the *whole* layer has zero response at each mesh by stationarity. The sum of the singleton responses on the same original state is a sum of negative multiples of $\operatorname{Cov}(b_u^v,X_a(f)X_a(g))$, each covariance nonnegative by GKS. Thus replacing the multiplicative gluing by additive singleton responses discards a signed contribution whose value is precisely the opposite of this vertical-bond energy response on the same-side test. The formula supplies its sign and original normalization; it does not assert a scale-uniform lower bound on separated probes. For opposite-side probes one must recover the nonzero translated-source value as well. The additively centered logarithmic face insertion above and the positive one-layer construction both lead to concrete connected tests, still open at macroscopic scale.
