# A common band of Gibbs grids at two starting meshes

For the prescribed critical infinite free state write $X_R(f)=b_R\sum_x f(x/R)\sigma_x$. All normalizations below use the original $b_R=b(1/R)$. Fix a nonnegative compact smooth envelope $H$ dominating the fixed normalization test $\psi$ and the absolute values of the tests of interest (constant multiples merely change the constants). Let $n=\min(R,S)$ be large. Use the following grids at each starting scale $T=R,S$:
$$
 r_0(T)=4\lfloor n^{-1/2}T/4\rfloor,\qquad
 r_j(T)=2^j r_0(T),\qquad 0\le j\le N=\lfloor\tfrac14\log_2 n\rfloor .
$$
Their common target physical widths are $2^j n^{-1/2}$; the actual widths have relative rounding error $O(n^{-1/2})$. This convention keeps each lattice grid exactly nested. Write $r=r_j(T)$, $\lambda=r/T$, $G_j=\{x:\text{some }x_i\in r\mathbb Z\}$, and $P_j$ for conditional expectation given the spins on $G_j$. Each open component $D$ is a cube of side $r$ between planes, excluding its faces. Set
$$
 X_D(f)=b_T\sum_{x\in D} f(x/T)\sigma_x,\quad
 m_D(f)=P_j X_D(f),\quad Y_j(f)=P_j X_T(f).
$$
Grid spins contribute to $Y_j$ with their actual source weights. By the finite-set Gibbs specification, $m_D$ depends only on spins on neighboring faces, and the interiors of distinct cells are conditionally independent. For any finite selection of cells this follows by applying DLR to their union given its exterior, and then conditioning on the grid alone.

## The reflected-face budget

The [reflected-current screen, (18) and (18b)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/reflected-current-screen.md) applies to these even-period cubes by translation. For a signed test $|f|\le H$, monotone boundary coupling makes $m_D(H)\pm m_D(f)$ increasing functions of the pins. Their zero-field means vanish and FKG gives $E m_D(f)^2\le E m_D(H)^2$. For the positive envelope,
$$
 e_j(T)=\sum_D E m_D(H)^2
 \le 2\sum_{D,F} E[X_D(H)\,\theta_F X_D(H)]
 \le C_H b_T^2 T^3\sum_{0<|z|_\infty\le 2r}
               G(z)\min(1,|z|_\infty/r). \tag{1}
$$
Here $F$ ranges over six faces. Indeed reflection sends a cell to its adjacent open cell. In summing the reflected pairs, fix the displacement from one point to the reflected point. For a face of orientation $i$, the basepoint lies within $|z_i|$ lattice layers of a plane of the grid. Restricted to the fixed $O_H(T)$-size support of the first point, at most $C_H T^3\min(1,|z_i|/r)$ basepoints can contribute, as $r\le T$. The first point determines the open cell and the face direction determines its reflected partner. The two open cells are disjoint, so the zero displacement contributes nothing.

For each nonzero displacement the sum of its weights over the dyadic periods on the right of (1) is bounded by an absolute constant. Hence, writing $\chi_T=\sum_{|z|_\infty\le T}G(z)$,
$$
 \sum_{j=0}^N e_j(T)\le C_H b_T^2T^3\chi_{2T}\le C'_H. \tag{2}
$$
The final step is the fixed-window normalization comparison and sliding susceptibility bound in [the original-mesh estimate](localized-perturbation.md). The integrability in log width uses the crossing fraction in (1); bounding it by one throughout would lose a factor of $N$.

## Coarsening or changing retained sites

Choose an integer $1\le k\le N/2$. The reverse filtration gives
$$
 d_{j,k}(T)=\|(P_j-P_{j+k})X_T(H)\|_2^2,\qquad
 \sum_{j=0}^{N-k}d_{j,k}(T)\le k\operatorname{Var}X_T(H)\le C_H k. \tag{3}
$$
Indeed the individual successive projection differences are orthogonal, and each belongs to at most $k$ of these intervals. For a signed test, its increment variance is at most $d_{j,k}(T)$ if $|f|\le H$. To see this, the entrywise covariance kernel of the projection difference is
$$
 E\operatorname{Cov}(P_j\sigma_x,P_j\sigma_y\mid\sigma_{G_{j+k}})\ge0.
$$
Fine-grid predictions of each spin are increasing functions of the fine-grid pins, including the case of a measured spin. Given coarse pins, disjoint coarse interiors have independent ferromagnetic laws with the specified boundary fields, hence their joint law is associated. All functions needed for each pair depend on finitely many pins.

By summing (2) and (3) for both starts, some common index $0\le j\le N-k$ satisfies, simultaneously at $T=R,S$,
$$
 e_j(T)\le C_H/N,\qquad d_{j,k}(T)\le C_H k/N. \tag{4}
$$
One can also use a uniformly chosen index: the same right sides bound the respective expectations of its costs. Any deterministic retained set $G_{j+k}\subseteq\Gamma_T\subseteq G_j$, with projection $P_{\Gamma_T}$, satisfies
$$
 \|Y_j(f)-P_{\Gamma_T}X_T(f)\|_2^2\le C_H k/N . \tag{5}
$$
This is projection ordering between the two extreme grids. The retained subsets on the two meshes can be different. For $k\to\infty$, $k=o(N)$, (5) permits keeping only the coarser grid, with asymptotic site-density fraction $O(2^{-k})$ of the finer grid, or altering the intermediate selection arbitrarily within the bounds in (5).

## Deterministic Gaussian replacement of open-cell fluctuations

Write $v_D=E X_D(H)^2$, with zero values omitted. Susceptibility comparison and positivity give
$$
 \max_D v_D\le C b_T^2 r^3\chi_{2r}\le C_H\lambda^3,\qquad
 \sum_D v_D\le \operatorname{Var}X_T(H)\le C_H. \tag{6}
$$
For the first inequality use boundedness of $H$; for the second use $r\le T$ and the fixed-factor susceptibility bound. For arbitrary real $|f|\le H$, let $U_j(f)=\sum_D X_D(f)^2$, $q_j(f)=E U_j(f)$. The critical zero-field four-spin inequality (including repetitions) gives
$$
 \operatorname{Var}U_j(f)\le 2\sum_{D,E}
       [E X_D(H)X_E(H)]^2
 \le C_H\lambda^3. \tag{7}
$$
Indeed each nonnegative cross-cell covariance is at most $\max_D v_D$ by Schwarz, and their sum is bounded by the full envelope variance. Conditional independence gives the total innovation variance
$$
 V_j(f)=\operatorname{Var}(X_T(f)\mid\sigma_{G_j})
        = P_j U_j(f)-\sum_D m_D(f)^2 .
$$
Thus $E|V_j(f)-q_j(f)|\le C_H\lambda^{3/2}+e_j(T)$.

Given the grid, replace the independent centered cell variables $X_D(f)-m_D(f)$ by independent Gaussians with their respective conditional variances. For bounded real $t$, the conditional characteristic-function error is bounded by a constant times $\sum_D E[|X_D(f)-m_D(f)|^3\mid G_j]$, by Taylor's formula to second order, Gaussian third moments and telescoping products of modulus at most one. The unconditional expectation of this bound is at most $C_{H,t}\sum_D v_D^{3/2}\le C_{H,t}\lambda^{3/2}$: the four-spin bound gives $E X_D(f)^4\le3v_D^2$, and conditional Jensen handles $m_D$. Consequently
$$
 E\left| E[e^{itX_T(f)}\mid G_j]-
      e^{itY_j(f)-t^2 q_j(f)/2}\right|
 \le C_{H,t}(\lambda^{3/2}+e_j(T)). \tag{8}
$$
It is permissible to multiply the conditional error by any grid observable of modulus at most one. The same proof works for any fixed real linear combination of source tests with its corresponding envelope and uniform coefficient bounds.

For smooth $f$ the deterministic term in (8) is a single scalar times $\int f^2$, up to $O_f(\lambda)$. In fact with $D_0=\{1,\ldots,r-1\}^3$, define
$$
 c_{T,r}= b_T^2(T/r)^3\operatorname{Var}\!\left(\sum_{x\in D_0}\sigma_x\right)
 \le C . \tag{9}
$$
The bound follows since the unnormalized variance is at most $r^3\chi_{2r}$. Freezing $f(x/T)$ at the lower corner in each cell changes the quadratic sum by at most $C_f\lambda$: the change per pair of weights is $O_f(\lambda)$, and the total positive covariance in the $O_f(\lambda^{-3})$ relevant cells is bounded after normalization by (9). The resulting sum is $c_{T,r}\lambda^3\sum_{z\in\mathbb Z^3} f(\lambda z)^2$, whose error relative to $c_{T,r}\int f^2$ is $O_f(\lambda)$. The diagonal term may remain positive as the cell size shrinks.

## The comparison returned to the full field

For the chosen index and either mesh set $Y_T'=P_{\Gamma_T}X_T$ and
$$
 \widehat c_T=\frac{1-\operatorname{Var}(Y_T'(\psi))}{\int\psi^2}\ge0.
$$
Total variance gives exactly $1-\operatorname{Var}(Y_j(\psi))=EV_j(\psi)$. The difference between this and $q_j(\psi)$ is $\sum_D E m_D(\psi)^2\le e_j(T)$. Replacing the fine-grid predictor by $Y_T'$ increases the variance loss by exactly the squared projection difference, at most $C_H k/N$. Thus $|\widehat c_T-c_{T,r}|\le C_{H,\psi}(\lambda+ k/N)$.

For every fixed smooth real $|f|\le H$, multiplying by any bounded $\Gamma_T$-observable and using (5), (8), (9) yields the following stronger conditional estimate by the tower property and conditional Jensen:
$$
 E\left|E[e^{itX_T(f)}\mid\Gamma_T]-
     e^{itY_T'(f)-t^2\widehat c_T\int f^2/2}\right|
 \le C_{H,f,t}\big(\lambda+N^{-1}+\sqrt{k/N}\big). \tag{10}
$$
For the fine grid itself the $\sqrt{k/N}$ term in (10) can be omitted, because its projection does not change and its calibration error is $O(\lambda+1/N)$. At these widths $\lambda\le n^{-1/4}$. The intermediate field is the conditional prediction on the retained spins plus independent Gaussian white noise of intensity $\widehat c_T$; (10) covers any finite joint source by testing its linear combinations. In particular the difference of the two original characteristic functions is at most the difference of
$$
 e^{-t^2\widehat c_T\int f^2/2}\,E e^{itY_T'(f)},\qquad T=R,S ,
$$
plus the sum of the two errors in (10). Only the same normalization window and the laws of the retained predictors occur in these two terms. Uniform higher moments of the predictors follow by conditional Jensen from the original moments. The estimates apply along every pair of starting sequences and do not identify these remaining predictor laws.

For compact source slots in distinct groups of fine cells (no open cell meets the supports of two slots), conditional independence yields the exact identity $E\prod_i X_T(f_i)=E\prod_i Y_j(f_i)$. Contributions on the grid are fixed under the conditioning. This applies in particular to fixed separated boxes once $\lambda$ is small enough. The signed local moment comparison therefore reduces directly to these predictor moments, even before using their white-noise reconstruction for overlapping sources.

## Moving the grid and averaging the block rule

The proof also works for any band of target widths $\lambda_0,2\lambda_0,\ldots,2^N\lambda_0\le1/4$ such that $n\lambda_0\gg1$. Start with $4\lfloor T\lambda_0/4\rfloor$ and double. The terms depending on size in (8)–(10) use the actual selected width. For example, $\lambda_0=\exp(-\sqrt{\log n})$, $2^N\lambda_0\asymp\exp(-\sqrt{\log n}/2)$, give $N\asymp\sqrt{\log n}$; both meshes then use open cells of side $T^{1-o(1)}$. One may instead fix a long finite band first and then increase the two starting scales.

At any one mesh and period $r=r_j(T)$, consider two arbitrary integer offsets of this grid, $A,B$, and their union $U=A\cup B$. Put
$$
 a_j(T)= b_T^2 T^3\sum_{0<|z|_\infty\le2r}
                  G(z)\min(1,|z|_\infty/r).
$$
For the union grid the open cells are axis-aligned rectangles, each side at most $r$. Some intervals between neighboring planes may contain no lattice sites, and are ignored. The reflected screen (18) in the source of (1) holds for each rectangle: on a sufficiently large common even torus its six integer face planes and their opposite companion planes contain the external vertex boundary, and its support is in one reflected slab for each face. Use the same finite-set Markov property, union bound on the positive current hitting measure, individual reflected-plane bound (15), and fixed-rectangle exhaustion as in the cubic proof. For signed weights use (18b) as before. In the reflected sum the second point need not lie in the next union cell, but the displacement still crosses the rectangle's face, and has norm at most $2r$. The basepoint count in (1) is at most doubled because the face is on one of two periodic grids. Thus $\sum_D E m_D(f)^2\le C_H a_j(T)$ for all the rectangle cells of $U$, independent of either offset.

Write $q_A(f)$ and $q_U(f)$ for the corresponding sums of unconditioned within-cell quadratic forms. Each labeled pair contributing to $q_A-q_U$ originated in an open $A$-cell and either has an endpoint on an added plane or is split by one. Hence also for signed $f$,
$$
 |q_A(f)-q_U(f)|\le C_H\,[a_j(T)+1/r].
$$
For fixed $z$ use the previous count with $|z_i|+1$ allowed instead of $|z_i|$, to include the planes themselves. The extra cost is $C b_T^2 T^3\chi_{2r}/r\le C/r$. The total mean innovation variance for each grid equals its $q$ minus its sum of squared predictions. Projection ordering now gives
$$
 \|(P_U-P_A)X_T(f)\|_2^2
 = E\operatorname{Var}(X_T(f)\mid A)-E\operatorname{Var}(X_T(f)\mid U)
 \le C_H[a_j(T)+1/r].
$$
The identical bound holds with $B$ in place of $A$. Since $\sum_j a_j(T)\le C$ by the argument of (2), choose $j$ in (4) using this larger budget. Every grid offset then yields a predictor within $C_H(N^{-1/2}+r^{-1/2})$ in $L^2$ of the original one, uniformly over all choices of both offsets.

In particular the average over the $r^3$ offsets is exactly the field
$$
 \overline Y_{T,r}(f)=b_T\sum_x f(x/T)\tau^{(r)}_x,\qquad
 \tau^{(r)}_x= r^{-3}\sum_{u\,\mathrm{mod}\, r}
                         E[\sigma_x\mid\sigma_{G_j+u}].
$$
This gives a bounded, odd, increasing, lattice-translation-equivariant block observable, depending only on spins within distance $O(r)$ of the site. For each offset the expectation is either the spin itself or the exact magnetization in its open cell with the observed neighboring pins; no common kernel across distinct lattices is assumed. The $L^2$ estimate permits replacing the predictor in the **unconditional** characteristic function by this explicit local field at additional cost $C_{H,t}(N^{-1/2}+r^{-1/2})$. Its anchored variance differs by the same order, using bounded second moments. It is a function of all shifted records, so the conditional reading in (10) remains stated for a specific retained grid.

## One local conditional magnetization per common cell

The entire face record can be compressed to one scalar per labeled coarse cell. The additional estimate on the reverse conditional source is
$$
 E\left|E[e^{itX_T(f)}\mid (Z_{T,z})_{z\in\mathbb Z^3}]-
       \exp\{itL_T(f)-\tfrac12t^2 c'_T\!\int f^2\}\right|
 \le C_{H,f,t}\left[N^{-1/2}+\lambda+r^{-1/2}+(n\lambda_0)^{-1}\right]. \tag{11}
$$
It holds at the same selected index on both meshes. Here $Z_{T,z}$ is the mark defined below, $L_T(f)$ reads these marks with deterministic cell-center weights, and the single nonnegative scalar $c'_T$ is calibrated from their normalization-window variance. Divisibility of the base period by four ensures all following faces and centers are on the lattice.

Tile the lattice by the half-open cubes
$$
 B_z=(r/2)z+[0,r/2)^3,\qquad z\in\mathbb Z^3.
$$
Each is contained in a concentric open cube $D_z$ of side $r$, centered at $(r/2)z+(r/4)(1,1,1)$, with distance at least $r/4$ from $B_z$ to any face. These larger cubes are open cells of only eight period-$r$ grids, indexed by the three coordinate parities of $z$; different grids may overlap. In each $B_z$ pick one uniform site $U_z$, independently between cubes and independent of the native spins. The same independent unit-cube uniforms indexed by $z$ can select sites at both meshes. Store only
$$
 Z_{T,z}=b_T|B_z|\,E[\sigma_{U_z}\mid\sigma_{\partial_{\rm ext}D_z},U_z],
 \qquad L_T(f)=\sum_z f(c_z)Z_{T,z},\quad
 c_z=2^{j-1}\lambda_0\big(z+(1/2,1/2,1/2)\big).
$$
There is one conditional spin mean in $[-1,1]$ before its known mass factor. Each mean uses the boundary spins of its own enclosing cube; neither independent spins nor independent boundary laws are substituted. The target coordinates $c_z$ are identical at both starts. A fixed compact family of sources uses only a finite list of coarse labels.

Let $\mathcal U$ be the spins on the union of the eight grids and the original grid. The union cuts axis-aligned open rectangles of diameter at most $\sqrt{3}r$; in lattice sup norm their sides are at most $r$. The phase comparison extends verbatim to this finite union by allowing nine families of planes in the displacement count. In particular $e_{\mathcal U}(T)\le C_H a_j(T)$ and $|q_{\mathcal U}(f)-q_j(f)|\le C_H(a_j(T)+1/r)$. For any one of the eight grids $A$,
$\|(P_{\mathcal U}-P_A)X_T(f)\|_2\le C_H\sqrt{a_j(T)+1/r}$. These bounds need only $|f|\le H$, including non-smooth weights.

First use within each $B_z$ the exact weights $f(x/T)$. For each parity class apply the last projection comparison to $f$ multiplied by the indicator of the union of its small cells. Summing eight estimates shows that $P_{\mathcal U}X_T(f)$ is within $C_H\sqrt{a_j(T)+1/r}$ in $L^2$ of
$$
 b_T\sum_z\sum_{x\in B_z}f(x/T)
             E[\sigma_x\mid\sigma_{\partial_{\rm ext}D_z}].
$$
Replacing $f(x/T)$ by $f(c_z)$ costs $C_f[\lambda+(n\lambda_0)^{-1}]$ in this comparison: make the replacement first in the original source and in $P_{\mathcal U}$, where the fixed compact-envelope covariance bound controls the smooth approximation, then apply the same parity comparison to the piecewise constant weights. Allow a fixed larger envelope on the compact region throughout.

The single-spin reflected screen and the [MMS monotonicity, Proposition 5.1, (5.3)](https://arxiv.org/html/1912.07973v4#S5.SS1) imply
$$
 E\big|E[\sigma_x\mid\sigma_{\partial_{\rm ext}D_z}]\big|^2
       \le12\,G((r/2)e_1)\qquad(x\in B_z).
$$
Moreover $r^3G((r/2)e_1)/\chi_T\le C a_j(T)$. Indeed on the shell $r/16<|w|_\infty\le r/8$ one has $|w|_1\le3r/8$ and $G(w)\ge G((r/2)e_1)$ by (5.3), while the weight $|w|_\infty/r$ is bounded below. The shell contains at least $c r^3$ sites for these growing periods, and $b_T^2 T^3\asymp1/\chi_T$. Conditional on the full spins, the independent selector errors have mean zero and their variances add despite the overlap of some enclosing cubes. Using at most $C_f(T/r)^3$ cells and $|B_z|=(r/2)^3$, the total mean-square error when sampling the piecewise constant source is at most $C_f r^3 G((r/2)e_1)/\chi_T\le C_f a_j(T)$. Thus
$$
 \|L_T(f)-P_{\mathcal U}X_T(f)\|_2
 \le C_{H,f}\left[N^{-1/2}+r^{-1/2}+\lambda+(n\lambda_0)^{-1}\right]. \tag{12}
$$
The empirical mark field is centered by spin flip. Set $c'_T=[1-\operatorname{Var}L_T(\psi)]_+/\int\psi^2$. By (12), bounded second moments, and the 1-Lipschitz positive part, this differs from $(1-\operatorname{Var}P_{\mathcal U}X_T(\psi))/\int\psi^2$ by at most the right side of (12) for $\psi$. The latter differs from $c_{T,r}$ by $O_H(\lambda+a_j(T)+1/r)$ using the union-grid $e,q$ estimates above. Apply the independent-cell characteristic argument (6)–(8) to the union rectangles, replace their $q_{\mathcal U}(f)$ by $c'_T\int f^2$, and replace $P_{\mathcal U}X_T(f)$ by $L_T(f)$. Independent auxiliary selectors can be added to the conditioning on $\mathcal U$ before these replacements. Since the scalar marks alone are measurable with respect to that augmented conditioning and the approximant is measurable in the marks, the tower property proves (11).

All fixed finite joint source projections use the same list and calibration. For any prescribed finite source family including $\psi$, the sum of the selectors' mean-square errors at both endpoints has the stated bound in expectation over shared uniforms. Hence one deterministic shared choice of underlying uniform coordinates gives the same total bound up to a fixed family constant. The random list itself is independent of the source to be read. Comparing the correlated unperturbed scalar lists, or their readout laws, across different starting meshes is still required.
