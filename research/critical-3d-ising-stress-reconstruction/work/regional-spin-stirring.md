# Regional bond exchanges generate the Ward action of every compact divergence-free velocity

Work on any magnetic subsequence of the [original critical model](../input/foundation.md), with \(X_a(f)=b(a)\sum_p f(ap)\sigma_p\), and arbitrary smooth compact magnetic words \(F_a=\prod_i X_a(f_i)\). Use a Poisson clock at each coordinate bond \((p,p+e)\), with rate \(a^{-2}\kappa_e(a(p+e/2))\), for nonnegative conductances \(\kappa_e=\phi_e^2\) with \(\phi_e\) real smooth and compactly supported. Swap the two spins each time their clock rings. Start with the original Gibbs spins independently of the clocks. At each mesh and finite run time this is a finite random permutation. Its [original Gibbs likelihood](spin-permutation-contact.md), averaged over clocks, is an even positive mean-one spin function on the moving region and its one-step collar.

Two successive regional experiments can be performed in either order on the same spin sample. Signed combinations of the order differences, divided by the product of the two run times, generate the ordinary divergence-free Ward action on *all* magnetic profiles. The infinitesimal order difference already has this limit when formed at the original mesh, in every finite probability norm. The construction and rates are independent of the magnetic tangent. Finite runs also give a nonnegative experiment measuring its white covariance coefficient.

## The magnetic evolution under stirring

Write \(L=\sum_e\partial_e(\kappa_e\partial_e)\), \(P_t=\exp(tL)\). If \(X_{a,t}(f)\) reads the stirred spins at time \(t\), then for every fixed \(t\) and \(1\le p<\infty\),
\[
 \|X_{a,t}(f)-X_{a,0}(P_t f)\|_{L^p(\mathrm{spins},\mathrm{clocks})}
       \longrightarrow0 .                                               \tag{1}
\]
Consequently all joint moments of finitely many initial and stirred magnetic fields are those of the deterministic test evolutions on the same tangent. Successive stages with different conductances act on the final test by their semigroups in chronological product order, with the last stage's operator acting on the test first.

For a proof let \(L_a\) be the symmetric discrete nearest-neighbor generator with the above edge rates and \(P^a_t\) its Markov semigroup on coefficients. In the elapsed time \(s\in[0,t]\) the sum
\[
 b(a)\sum_p (P^a_{t-s} f)(ap)\,\sigma_p(s)
\]
is a martingale conditional on the initial spins. Here \(f\) at mesh arguments means its samples. The backward equation cancels the conditional drift, by symmetry of each bond swap. Its predictable quadratic variation is bounded deterministically by
\[
 4 b(a)^2\int_0^t a^{-2}\sum_{p,e}\kappa_e(a(p+e/2))
       |P^a_s f(a(p+e))-P^a_s f(ap)|^2 ds
 \ \le\ 2 b(a)^2\sum_p|f(ap)|^2 .
\]
This uses the discrete energy identity and \(|\sigma_p-\sigma_q|\le2\). The bound tends to zero as \(O_f(1/\chi_{1/a})\). Every jump is bounded by \(4b(a)\|f\|_\infty\). For example the exponential martingale estimate follows by subtracting the compensator of \(e^{\lambda\,\mathrm{jump}}-1-\lambda\,\mathrm{jump}\), bounded in absolute value for \(\lambda=\pm1\) by a fixed constant times the quadratic variation. The uniform conditional exponential moment and the \(L^2\) estimate imply convergence of the martingale increment to zero in every fixed \(L^p\).

On bounded time intervals \(P_t f\) has bounded derivatives of every fixed order and common compact support. Indeed an Itô diffusion representing \(L\) has diffusion vectors \(\sqrt{2}\phi_e e\) and drift \(\sum_e(\partial_e\kappa_e)e\). These coefficients are smooth with bounded derivatives. Differentiation of the flow in its starting point gives linear stochastic equations at the first order and equations with previously bounded derivative moments at higher orders, by the usual stochastic integral and Gronwall estimates. Outside the union of the coefficient supports the trajectory is fixed. Taylor expansion at each bond midpoint gives \(L_a u=Lu+O(a^2)\) on smooth tests, uniformly with any fixed number of derivatives when extended by the same translations. Duhamel's formula and the maximum principle now give \(\|P_t^a f-P_t f\|_\infty=O_{t,f}(a^2)\) at mesh points. Both coefficient arrays are supported in a common compact enlarged by one mesh step. The resulting error in the spin sum is even bounded deterministically by \(C b(a)a^{-3} a^2=o(1)\), proving (1). The conditional martingale bound is independent of the incoming spin law, so successive stages follow by starting at the last one and iterating this comparison with the earlier stages. Equivalently one can evolve the discrete coefficients exactly through the stages before comparing their chronological product to the continuum product.

## A stream velocity from two conductances

For distinct coordinate directions \(x,y\) put \(L_x(a_0)=\partial_x(a_0\partial_x)\), and similarly for \(L_y(b_0)\). Here \(a_0,b_0\) denote smooth spatial coefficient functions. Fix a smooth compact stream function \(\psi\) and a smooth compact cutoff \(\xi=1\) near its support. Use the four terms from expanding
\[
 H(u,w)=(u_y-w_y)(w_x-u_x)\psi(u)\xi(w)
                  =\sum_j a_j(u)b_j(w).
\]
All coefficients are compact smooth. Each signed coefficient \(d\) can be used as a difference of positive-clock conductances since \(d=(\zeta+d/4)^2-(\zeta-d/4)^2\) with \(\zeta=1\) near its support. Bilinearity therefore uses only genuine regional experiments. On the diagonal,
\[
  \sum_j a_j\,\partial_x b_j=0,\qquad
  \sum_j b_j\,\partial_y a_j=0,\qquad
  \sum_j(\partial_y a_j)(\partial_x b_j)=\psi .
\]
It follows exactly that
\[
 \sum_j[L_x(a_j),L_y(b_j)]
            =(\partial_y\psi)\partial_x-(\partial_x\psi)\partial_y .     \tag{2}
\]
In fact the only third-order coefficients of a commutator are \(2a_j\partial_x b_j\) and \(-2b_j\partial_y a_j\). The fourth-order part cancels. The sum is formally skew-adjoint, so after cancellation of the third order its second-order part also vanishes. It kills constants. Its coefficient at \(\partial_y\) is \(\sum_j\partial_x(a_j\partial_{xy}b_j)=-\partial_x\psi\), by differentiating the first diagonal identity in \(y\). Its coefficient at \(\partial_x\) follows by exchanging the two directions and signs.

Take \(v=(-\partial_y\psi,\partial_x\psi)\) in these coordinates. In the product of two run-time parameters \(t,s\), subtract the reversed experiment and sum with the coefficients above. After the mesh limit, the derivative at \((0,0)\) of the resulting magnetic moment is
\[
 \sum_i M_X(f_1,\ldots,-v\cdot\nabla f_i,\ldots,f_n)
                          =\int v\cdot G_F,\qquad G_F=\sum_i f_i\nabla m_i ,
                                                                    \tag{3}
\]
where \(m_i\) is the [smooth moment with one magnetic leg pinned](time-analytic-force.md#local-force-before-taking-a-primitive). The rectangular difference divided by \(ts\) has this limit for independently decreasing positive times by smooth semigroup differentiation on the compact tests. In the order difference, derivatives on different slots cancel. The surviving commutator on a single slot is (2). Every compact smooth divergence-free \(v\) in three dimensions is a sum of three such stream fields. Its contraction with Euclidean volume is a closed compactly supported two-form and hence has a compactly supported one-form primitive, since \(H_c^2(\mathbb R^3)=0\).

There is also a direct native infinitesimal result. On spin observables write \(\mathcal D_{a,e}(d)=a^{-2}\sum_E d(a\,\mathrm{mid}(E))(\Pi_E-I)\), over positive \(e\)-bonds, with \(\Pi_E\) the two-spin interchange. Define \(\mathcal B_a=\sum_j[\mathcal D_{a,x}(a_j),\mathcal D_{a,y}(b_j)]\). Then
\[
 \left\|\mathcal B_a F_a-
       \sum_i X_a(-v\cdot\nabla f_i)\prod_{\ell\ne i}X_a(f_\ell)
 \right\|_{L^p}\longrightarrow0 .                                      \tag{4}
\]
Disjoint bond interchanges commute. A sharing pair consists of perpendicular bonds with midpoints \(u,w\) a half-step apart in each of the two coordinates. Its total coefficient \(H(u,w)/a^4\), using physical midpoints, is \(O(a^{-2})\). The two orders are the forward and reverse permutations of a three-site triangle. At each order their action on one magnetic slot changes it by \(O_f(b(a)a)\) deterministically. Expand the products at the original word. By the uniform magnetic moment bounds all terms using two or more increments cost \(O_F(b(a)^2a^2)\) in \(L^p\) per pair before its coefficient. There are \(O(a^{-3})\) contributing pairs. Their combined error is \(O_F(b(a)^2/a^3)=o(1)\). The singleton terms are exactly the sum of the discrete single-slot commutators against unchanged slots. Centered midpoint differences and Taylor expansion give \(L_{a,x}(d)u=L_x(d)u+O(a^2)\) in every fixed smooth seminorm for the translated smooth extension, with a bound using finitely many higher derivatives. Applying this twice gives (2) on each slot with \(O(a^2)\) uniform error on a common compact. Native moment bounds finish (4). In expectation each triangle uses just its finite positive Gibbs likelihood in either orientation. Thus these variations stay localized at the individual bond junctions even when all magnetic sources overlap.

The divergence-free condition is necessary for this strong regional action. Any variation formed from permutations supported in one fixed compact region and with total scalar coefficient zero annihilates \(X_a(f)\) identically if \(f=1\) on a neighborhood of that region. For a proposed compact velocity supported there the Ward action on this field is \(X(-\operatorname{div}v)\). On every normalized tangent a nonzero compact smooth test has strictly positive magnetic variance, since the white covariance or a nonzero Yukawa mixture has a strictly positive Fourier multiplier away from zero momentum. Thus (4), required even just in \(L^2\), forces \(\operatorname{div}v=0\).

## A nonnegative reading of the white coefficient

For two arbitrary profiles \(f,g\), the white part of the equal-time covariance loss between the original fields and those after a run \(t\) is exactly
\[
 c\{\langle f,g\rangle-\langle P_t f,P_t g\rangle\}
   =2c\int_0^t\sum_e\int\kappa_e\,\partial_e P_s f\,\partial_e P_s g\,dx\,ds .
\]
This follows by integrating the symmetric continuum Dirichlet form; the magnetic covariance may also have its measured regular part \(K\). One can isolate \(c\) by a nonnegative measurement with a single source. Center the entire experiment at \(x_0\), replace \(f,\kappa_e\) by their profiles at \((x-x_0)/\epsilon\), and run the clocks for physical time \(\epsilon^2 t\). Denote the resulting field by \(X_{a,\epsilon^2t}^{(\epsilon)}(f_\epsilon)\). Then
\[
 \lim_{\epsilon\downarrow0}\epsilon^{-3}\lim_a
 \mathbb E\!\left|X_{a,\epsilon^2t}^{(\epsilon)}(f_\epsilon)-X_{a,0}(f_\epsilon)\right|^2
       = c\,\|P_t f-f\|_{L^2}^2 .                                      \tag{5}
\]
Both readings use the same Gibbs sample and the second read uses its original spins. By (1) and exact scaling of the continuum generator, at fixed \(\epsilon\) the limiting square is the magnetic variance of \((P_t f-f)_\epsilon\). After division by \(\epsilon^3\) its regular part is \(O(\int_{|r|\le C\epsilon}K(r)\,dr)=o(1)\), since the profile has common bounded amplitude and support of diameter \(O(\epsilon)\). Choosing any \(f\) with \(\sum_e\int\kappa_e|\partial_e f|^2>0\) makes the known factor in (5) strictly positive at \(t>0\), by self-adjointness of the heat semigroup. Formula (3) measures a Ward response through two conservative evolutions. A single symmetric tensor on arbitrary ordinary strains would require a further construction.
