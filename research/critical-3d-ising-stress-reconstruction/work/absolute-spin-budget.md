# A lower bound on the absolute coefficients of a native stress

Take the nonzero contact-free selected tangent with the [window normalization](../input/foundation.md). Write $c_a=a^{-3}b(a)$, so the measured point is $\phi_a(ap)=c_a\sigma_p$, its two-point function at native points is $C_a(ap,aq)=c_a^2 G(p-q)$, and $X_a(f)=a^3\sum_p f(ap)\phi_a(ap)$. The limit off zero is the nonconstant positive Yukawa kernel $K$, with $K(r)\le C r^{-3/2}$ at small physical $r$ on this selector. The result below concerns the original lattice along this sequence. It does not assign a power law to $c_a$.

Let a centered even tensor at center $x$ have a finite spin footprint of physical radius $b_a^*\to0$ on compact center regions. Expand each component in the unique Walsh monomials of **raw signs**, $T_{ij,a}(x)=\sum_A t^{ij}_{a,x}(A)\sigma_A$. The subsets contain distinct native sites; repeated labels in a polynomial are first reduced by $\sigma_p^2=1$. For an even subset $V$ put $P_a(V)=\sum_{\pi}\prod_{\{u,v\}\in\pi}G(u-v)$ over perfect pairings, with $P_a(\varnothing)=1$. Define the following measurable nonnegative budget at a given center:
$$
 D_a(x)=2c_a^{-2}\sum_{ij}\sum_{|A|\ge2}|t^{ij}_{a,x}(A)|
           \sum_{p,q\in A,\ p\ne q} P_a(A\setminus\{p,q\}).
$$
The innermost sum uses **ordered distinct labels** and actual dimensionless lattice spin covariances on the other sites. For a quadratic tensor written in normalized $\phi_a$ pairs the budget is four times the sum of absolute combined unordered-pair coefficients over its entries. The estimate allows any growing footprint size in lattice units, any degree, and arbitrary signs. The factor $c_a^{-2}$ belongs to the use of raw signs in the Walsh expansion.

For two different native exterior labels $u,v$ outside the footprint $B$, the centered mixed reading satisfies
$$
  |\langle T_{ij,a}(x)\phi_a(au)\phi_a(av)\rangle|
       \le D_a(x)\sup_{p\in B} C_a(ap,au)\sup_{q\in B}C_a(aq,av).
$$
Indeed [native current switching](tangential-face.md) bounds $\operatorname{Cov}(\sigma_A,\sigma_u\sigma_v)$ by the sum over a first crossing from a marked site $p$ to either exterior site of $G$ on that edge times the remaining even spin moment. Pairing domination on that moment assigns the other exterior site to some $q\ne p$ and costs $P_a$ on the rest. Multiply by $c_a^2$ for the two measured points, then replace the two crossed $G$ by $C_a/c_a^2$. Centering removes the product of vacuum expectations. The estimate is entirely on the original measure.

Now suppose the tensor has the unit two-source translation response on ordinary separated smooth magnetic profiles and smooth compact velocities that are constant near each of their supports. Put a positive unit-integral source bump in a ball of radius $\rho/4$ about a fixed macroscopic point $y_0$. It is $f_\rho(y)=\rho^{-3}f((y-y_0)/\rho)$ for one fixed nonnegative smooth unit bump supported in the radius-$1/4$ ball. Fix a nonnegative unit-integral smooth remote bump $g$ around $z_0\ne y_0$, with small enough support that one coordinate derivative of $K(y_0-z)$ has fixed strict sign there. Test a compact velocity of unit magnitude in that coordinate near the first bump and zero near the remote bump, using a smooth cutoff equal to one on $|x-y_0|\le\rho$ and zero on $|x-y_0|\ge2\rho$ with gradient $O(1/\rho)$. The absolute Ward value tends as $\rho\downarrow0$ to the nonzero magnitude $|\int\partial_j K(y_0-z)g(z)\,dz|$. In particular it is bounded below independently of every sufficiently small fixed $\rho$.

For each such **fixed physical** $\rho$, take the native mesh to zero first. Throughout the strain annulus the tensor-to-first-source distances exceed a fixed multiple of $\rho$ and remote distances stay bounded below independently of $\rho$, once $b_a^*\ll\rho$. Native separated two-point convergence on the corresponding compact and radial monotonicity of $K$ bound the two suprema by $2K(c\rho)$ and by a fixed constant, respectively, for all sufficiently small meshes depending on $\rho$. The native absolute masses of the two smooth source sums without field factors tend to one; the strain sum costs $O(\rho^2)$ by its annular volume and its gradient bound. Thus for some constants $c,c'>0$, independent of small $\rho$,
$$
 \liminf_{a\to0}\ \sup_{\rho\le |x-y_0|\le2\rho}D_a(x)
             \ \ge\ \frac{c'}{\rho^2 K(c\rho)}
             \ \gtrsim\ \rho^{-1/2}.
$$
Here $x$ ranges over the tensor-center lattice sites in the strain annulus; the standard tensor testing convention is $a^3\sum_x$ with the strain sampled at $x$. For a translation-covariant tensor the budget is the same at every center, so $D_a\to\infty$. This is an iterated macroscopic bound. It gives no lower power of the lattice spacing or of the microscopic footprint radius. It rules out one proof by a uniformly bounded absolute Walsh budget; it leaves signed quadratic estimates such as [critical wall removal](critical-wall-removal.md) open.
