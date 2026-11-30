# A Langevin bridge and a current with the same roots

On the strict three-dimensional records \(p_*<3/2\), a zero-field Langevin response bridge and a sourced current supplemented by one independent vacuum current have at least \(c\chi_R^2/R^3\) common exterior sites with probability at least \(c\). The two experiments use **the same ordered pair of roots**. Every counted site has an actual Langevin visit with \(\operatorname{sech}^2>5/6\). There is also a finite-graph identity for a single local noise observation. It expresses the difference between the heat hit weight and the thinned current hit weight through the Dirichlet energy of the posterior Langevin responses. Free deletion introduces a second, explicitly identified cost when the target is the native odd component.

## Common site at matched roots

Write \(g_R=\chi_R/R^3\), \(J_R=R^3g_R^2\), \(B_R=\sum_{|z|_\infty\le R}G(z)^2\), and \(b_R=1+B_R/J_R\). Use the strict axial records and a cube \(Q\) of side comparable to \(R\) at positive macroscopic distance from the probe. The support of the probe and \(Q\) fit inside the fixed record margin. For each \(R\) first take a sufficiently large free box \(H\) and normalize the nonnegative probe \(a\) to variance one there. Choose \((X,Y)=(x,y)\) with probability \(a_xa_yG_H(x,y)\). Conditional on it, sample the following independently.

* Draw the zero-field Langevin bridge from its positive endpoint measure \(\Theta^{xy}/G_H(x,y)\). Let \(V_I\) be the sites visited while the actual local field belongs to a fixed interval \(I\) of positive length within \(\{\operatorname{sech}^2>5/6\}\). Write \(t\) for the duration of the bridge.
* Draw currents with sources \(x\triangle y,\varnothing\) on \(H\). Let \(C\) be the root component in their joint positive support. Write \(K\) for the root component of the odd edges of the first current.

There are \(\epsilon,t_0,c>0\) independent of the record scale for which
\[
 \mathbb P\bigl(|V_I\cap C\cap Q|\ge cJ_R,\quad
             |X-Y|_\infty\ge\epsilon R,\ t\ge t_0R^2\bigr)\ge c .       \tag{1}
\]
The roots are sampled once. In (1) the comparison current keeps both of them even after the entire marked heat bridge has been seen. [Record envelope, tree comparison and time cutoff](response-intersection.md) · [Endpoint measure](langevin-response.md)

Here is the conditional estimate that permits this coupling. For every separated root pair in the support and \(z,w\in Q\), all four root-to-window legs and \(G_H(x,y)\) lie between \(c_\epsilon g_R\) and \(C_\epsilon g_R\). This uses the axial lower bound inside the record margin, the upper envelope away from the diagonal, and finite-volume convergence at fixed \(R\). The switching one- and two-visit formulas therefore give
\[
 \mathbb P(z\in C\mid x,y)=
       \frac{G_H(x,z)G_H(z,y)}{G_H(x,y)}\asymp_\epsilon g_R,\qquad
 \mathbb P(z,w\in C\mid x,y)\le C_\epsilon g_R G(z-w).
                                                                        \tag{2}
\]
The second numerator is bounded by the sum over both orders of \(z,w\) of the product of the three successive spin two-point functions. These formulas already hold on the finite graph. [Aizenman and Duminil-Copin, Proposition A.3](https://arxiv.org/html/1912.07973v4#A1.SS2)

Let \(T\) be the independent finite dyadic percolation tree on \(Q\) with the actual axial spin two-point weights from the response-intersection estimate. By applying the second moment bound in (2) to nonnegative charges on any deterministic \(S\subset Q\), then using the tree energy comparison, one gets
\[
 \mathbb P(C\cap S\ne\varnothing\mid x,y)
 \ \ge\ c_\epsilon\sup_{\substack{e\ge0,\ \mathrm{supp}(e)\subset S\\ e\ne0}}
          \frac{g_R(\sum e)^2}{e^{\mathsf T}G e}
 \ \ge\ c'_\epsilon\,\mathbb P(T\cap S\ne\varnothing).                 \tag{3}
\]
An empty target has bound zero. The same last inequality for \(V_I\), **averaged** with the physical root law, comes from the local-field resolvent estimate. The interval contributes a fixed diagonal term to its energy, which is bounded by a constant times \(e^{\mathsf T}Ge\) for positive charges. The distinction between the conditional and averaged estimates matters in selecting the roots.

Independently keep the sites of \(Q\) with probability \(\delta=(1+b_RJ_R)^{-1}\) to form \(S_\delta\). The tree second moment gives \(\mathbb P(T_1\cap T_2\cap S_\delta\ne\varnothing)\ge c/b_R\). It follows by first conditioning on \(T,S_\delta\) that \(\mathbb P(V_I\cap T\cap S_\delta\ne\varnothing)\ge c'/b_R\). On strict records \(b_R\) is bounded. The cost of \(|X-Y|_\infty<\epsilon R\) tends uniformly to zero as \(\epsilon\downarrow0\). For separated roots the cost of \(t<t_0R^2\) can next be made arbitrarily small by choosing \(t_0\) small, using the spatially separated short-time estimate on finitely many pairs of endpoint boxes. Remove both costs **before** applying (3) to \(V_I\cap S_\delta\) conditional on the bridge. The probability of the matched hit, with the two restrictions, is at least \(c''>0\). Conditional on the two ranges, the chance to hit \(S_\delta\) is at most \(\delta |V_I\cap C\cap Q|\). Subtract the contribution from fewer than \(c_1J_R\) sites to obtain (1). [Tree second moment and root restriction](response-intersection.md) · [Separated heat kernel at short times](crossed-noise.md)

On the general axial records with upper envelope exponent \(3/2\), the same coupling has at least \(cJ_R/b_R\) common sites with probability at least \(c/b_R^2\). Their roots can simultaneously be at distance at least \(cR/b_R^{2/3}\), with duration at least \(cR^2/[b_R^{4/3}(1+\log(2+b_R))]\). Indeed, keeping the root denominator in both estimates (2) shows that the constant in (3) can be taken as \(c\,g_R/G_H(x,y)\). The two root-to-window legs are uniformly comparable to \(g_R\) for every root in the support. The common factor \(g_R/G_H(x,y)\) occurs once after dividing the squared first moment by the second moment. The envelope yields \(g_R/G_H(x,y)\ge c\epsilon^{3/2}\) when the roots are at distance at least \(\epsilon R\). Take \(\epsilon=c_0b_R^{-2/3}\) and the indicated time cutoff with a sufficiently small constant. The near-root and short-time costs in the preceding heat–tree test are then less than half its \(c'/b_R\) mass, by the same cutoff estimates. Applying (3) costs the additional factor \(1/b_R\). Since \(\delta\le1/(b_RJ_R)\), removal of counts below \(c_1J_R/b_R\) proves the assertion.

There is a two-bridge version. Start with the two independent heat bridges of the exterior collision theorem and keep their four roots. Conditional on all heat data, draw the two augmented currents independently at their respective root pairs. On the positive-probability heat event the four roots are mutually separated, the two times exceed \(t_0R^2\), and at least \(cJ_R\) exterior sites carry strong visits of both bridges. For **every** such root tuple, apply (3) twice and use the same thinning argument on the two independent currents. Their two root components have at least \(c'J_R\) common sites in \(Q\) with conditional probability at least \(c'\). Consequently both collision counts exceed their thresholds on the same experiment with positive probability. The two counts may be supported on different sites of \(Q\).

## The single-site Dirichlet identity

On any finite free ferromagnetic graph in the zero-field lift, observe \(\sigma_z\) through a symmetric binary channel of fidelity \(0<r\le1\). Let \(\zeta\) be its sign. The two posterior continuous laws \(\rho^\zeta\) have equal prior weights and mixture \(\rho\). For \(r<1\), the posterior density replaces the factor \(\cosh p_z\) by a constant times \(\cosh(p_z+\zeta\operatorname{arctanh}r)\), where \(p_z=\ell_z\cdot Z\). For \(r=1\) it replaces the factor by \(e^{\zeta p_z}\). Write \(\mathcal E^\zeta\) for the true posterior one-form Dirichlet form and \(g_x^\zeta\) for the solution with constant forcing \(c_x\), the site lifting vector for \(\sigma_x\). Let \(g_x^*\) solve the averaged form \(\mathcal E^*=\sum_\zeta\mathcal E^\zeta/2\) with the same forcing in \(L^2(\rho)\).

At each heat visit to \(z\) with local susceptibility \(v=\operatorname{sech}^2 p_z\), mark the visit independently with probability \(\alpha_r(v)=r^2v/(1-r^2+r^2v)\). Denote the event of any such mark by \(H_r(z)\). The two cut responses satisfy the following identity for each pair of root labels.
\[
 \Theta^{xy}(H_r(z))=r^2G_H(x,z)G_H(z,y)+
 \frac12\sum_{\zeta=\pm1}
 \mathcal E^\zeta(g_x^\zeta-g_x^*,g_y^\zeta-g_y^*).                   \tag{4}
\]
The first term divided by \(G_H(x,y)\) is the probability that the actual current of (2) visits \(z\) and an independent Bernoulli\((r^2)\) mark succeeds. The last term is a positive semidefinite matrix in the root labels. For the probe \(a\) it is the squared Dirichlet error of using one common response field for both signs.

To prove (4), condition first on the continuous coordinates. Binary regression gives \(\mathbb E[\operatorname{Var}(\sigma_z\mid Z,\zeta)\mid Z]=v(1-\alpha_r(v))\). All other site insertions in the Hessian of the posterior density agree with those of the original one-form. The gradient parts average against \(\rho\). The pooled inverse tested on \(c_x,c_y\) is thus the independent Gaussian covariance \(c_x\cdot c_y\) plus \(\Theta^{xy}(H_r(z)^c)\), by the positive path expansion. The true posterior inverse gives the same Gaussian term plus \(\operatorname{Cov}(\sigma_x,\sigma_y\mid\zeta)\). For a linear combination \(c_f\), subtract the two variational optima and complete the square using \(\mathcal E^\zeta(g_f^\zeta,h)=\langle c_f,h\rangle_{\rho^\zeta}\). The difference is \(\sum_\zeta\mathcal E^\zeta(g_f^\zeta-g_f^*,g_f^\zeta-g_f^*)/2\). Polarize and use \(\mathbb E[\sigma_x\mid\zeta]=r\zeta G_H(x,z)\). All variational solutions exist in the finite-graph energy spaces. Equivalently add \(\lambda I\) to all forms and use the finite-box gaps before taking \(\lambda\downarrow0\). [Pooled form and killed resolvent](visited-environment.md) · [Actual noisy-visit weight](response-intersection.md)

The source of this error can be calculated in the original noise coordinates. Write \(m=\tanh p_z\), \(\ell=\ell_z\), \(\partial_\ell=\ell\cdot\nabla_Z\), and \(v_*=(1-r^2)v/(1-r^2m^2)\). For \(0<r<1\) the observation changes the continuous density by \(d\rho^\zeta/d\rho=1+\zeta r m\). The posterior variance at \(z\) is \(v^\zeta=(1-r^2)v/(1+\zeta r m)^2\). Let \(A^\zeta,A_*\) denote the operators of the true and pooled forms. Taking the derivative of the density ratio in the scalar generator and subtracting the two Hessian potentials gives
\[
 (A_*-A^\zeta)g=
 \frac{\zeta r}{1+\zeta r m}
 \big[v\,\partial_\ell g-2m v_*\,\ell(\ell\cdot g)\big].               \tag{4a}
\]
In particular, the cross term in (4) equals \(\sum_\zeta\langle h_x^\zeta,(A^\zeta)^{-1}h_y^\zeta\rangle_{\rho^\zeta}/2\), with \(h_x^\zeta\) the right hand side of (4a) applied to \(g_x^*\). The coefficient of the scalar drift follows from \(\nabla_Z m=v\ell\). The potential follows from \(v^\zeta-v_*=-2\zeta rm v_* /(1+\zeta rm)\). As \(r\downarrow0\) the expression inside brackets converges on the original response \(g_x^0\) to \(\nabla_Z[v(\ell\cdot g_x^0)]\), since \(g_x^0\) is a gradient. The pooled potential differs from its value at \(r=0\) by \(O(r^2)\) in operator norm at fixed graph. The posterior densities and forms also converge there. Gradient intertwining thus identifies the \(r^{-2}\)-scaled cross term with limit \(\operatorname{Cov}_\rho(v\ell\cdot g_x^0,v\ell\cdot g_y^0)\). This is the fluctuating part of the actual susceptibility-weighted visit measurement.

For \(r=1\), let \(A_{xy}=\Theta^{xy}(\text{miss }\{z\})\). It is a positive semidefinite matrix by its killed site-resolvent formula after the zero-insertion Gaussian term is removed. Equation (4) gives \(A_{xx}\le1-G_H(x,z)^2\). At each pair with \(G_H(x,y)>0\), Schwarz therefore yields
\[
 \mathbb P_{\Theta^{xy}}(\text{hit }z)
 \ \ge\
 1-\frac{\sqrt{(1-G_H(x,z)^2)(1-G_H(y,z)^2)}}{G_H(x,y)}.             \tag{5}
\]
The probability in (5) uses the normalized endpoint bridge.

## Free deletion of a visited set

For a deterministic set \(A\), write \(v_D=\operatorname{Var}_{H\setminus A}(a|_{H\setminus A}\cdot\sigma)\) and \(Y_a=a\cdot\sigma\). Let \(\xi=\sigma_A\), and form \(g_a^\xi,g_a^*\) with the true pin and the pooled form as in (4). With \(\Theta^{aa}(1)=1\), one has exactly
\[
 \Theta^{aa}(\text{hit }A)-(1-v_D)
 =\big[v_D-\mathbb E\operatorname{Var}(Y_a\mid\xi)\big]
  +\mathbb E\,\mathcal E^\xi(g_a^\xi-g_a^*,g_a^\xi-g_a^*).           \tag{6}
\]
The first bracket is nonnegative for \(a\ge0\). The conditional exterior has the Ising couplings of \(H\setminus A\) and ordinary boundary fields induced by \(\xi\). Ding–Song–Sun bound its truncated two-point function site by site by the free zero-field function in that same exterior. The second term is the all-site version of the completed square above. [Ding, Song and Sun, Corollary 1.3](https://arxiv.org/html/2107.09243v3#S1)

For a true pin the Hessian multiplication potential is the same in every posterior. Its \(z\in A\) insertions all vanish. The scalar drift difference follows directly from the log-density ratio, since \(d\rho^\xi/d\rho=\mathbb P(\sigma_A=\xi\mid Z)/\mathbb P(\sigma_A=\xi)\). Therefore the second term in (6) has the exact local-noise representation
\[
 \begin{aligned}
 h_\xi&=(A_*-A^\xi)g_a^*
     =\sum_{z\in A}(\xi_z-\tanh p_z)\,\partial_{\ell_z}g_a^*,\\
 \mathbb E\,\mathcal E^\xi(g_a^\xi-g_a^*,g_a^\xi-g_a^*)
     &=\sum_\xi\mathbb P(\sigma_A=\xi)
                    \langle h_\xi,(A^\xi)^{-1}h_\xi\rangle_{\rho^\xi},\\
 \sum_\xi\mathbb P(\sigma_A=\xi)\|h_\xi\|_{\rho^\xi}^2
     &=\sum_{z\in A}\mathbb E_\rho\!\left[
             \operatorname{sech}^2p_z\,|\partial_{\ell_z} g_a^*|^2\right].
 \end{aligned}                                                        \tag{6a}
\]
The first line uses only the site and incident-edge noise rows of each visited site for its derivative. For the second, \(g_a^\xi-g_a^*=(A^\xi)^{-1}h_\xi\). In the third, average the squared forcing conditionally on \(Z\). All distinct-site cross terms vanish because the spins are conditionally independent and centered by \(\tanh p_z\). The identities hold weakly because \(g_a^*\) has square-integrable first derivatives, every posterior drift difference is bounded at fixed graph, and \(d\rho^\xi/d\rho\le1/\mathbb P(\sigma_A=\xi)\). If all the posterior one-form gaps for this target exceed \(\lambda>0\), the middle line is at most the last line divided by \(\lambda\). Without such a gap estimate the inverse in the middle line retains the full posterior time integral.

Let \(\eta\) be one independent vacuum odd graph and \(S_\eta(A)\) the union of its components meeting \(A\), with isolated sites retained. The exact native avoidance formula gives \(\mathbb P(K\cap A\ne\varnothing)=\mathbb E_\eta[1-v_{H\setminus S_\eta(A)}]\), where \(v_{H\setminus B}\) means the free variance on that induced graph with the original coefficients. Since \(V\cap S_\eta(A)\ne\varnothing\) is equivalent to \(S_\eta(V)\cap A\ne\varnothing\), (6) yields the finite-graph comparison
\[
  \mathbb P(S_\eta(V)\cap A\ne\varnothing)-\mathbb P(K\cap A\ne\varnothing)
   =\mathbb E_\eta\big[\text{the two terms in (6) for }S_\eta(A)\big]\ge0 .
                                                                        \tag{7}
\]
Here \(V\) is the full heat range. This equality concerns the unit-variance root mixture. At fixed labels the Dirichlet cross term in (4) retains its sign. Equation (7) exhibits the two costs that a lower transfer to a native hit must pay, even if the roots and the vacuum saturation have already been matched. [Native avoidance law](native-star.md) · [Physical free deletion in the four-point function](source-geometry.md)

On the strict records suppose \(D_R=3-\mathbb E Y_a^4\to0\). Let \(W=S_\eta(V)\), with independent fresh vacua for independent draws, and let \(e(A)\) denote the nonnegative difference in (7). Use the same independently thinned exterior test set \(S_\delta\) as in (1). Independence and symmetry of intersection give
\[
 \begin{aligned}
 &\mathbb P(W_1\cap W_2\cap S_\delta\ne\varnothing)
       -\mathbb P(K_1\cap K_2\cap S_\delta\ne\varnothing)\\
 &\hspace{28mm}=\mathbb E e(W_2\cap S_\delta)+\mathbb E e(K_1\cap S_\delta).
 \end{aligned}
                                                                        \tag{8}
\]
To obtain (8), insert the mixed pair \(K_1,W_2\) between the two probabilities. The left side stays bounded below by a positive constant. The heat ranges alone have the thinned exterior collision bound, and the native pair has collision probability \(O(D_R)\) by switching, including repeated roots. Thus on that branch the combined error in (6) is already of order one for these two random targets supported on a sparse subset of the external cube. [Heat collision](response-intersection.md) · [Native switching upper bound](poisson-component.md)

The first error in (6) can also be isolated on the weak Coulomb calibration \(\chi_{2^j}/2^{2j}\asymp j^{-\alpha}\), \(0<\alpha<1\). On the established high-density layers take the predetermined exterior cube of radius \(R/\sqrt{\log R}\). The explained variance from observing its spins is at least \(c/\sqrt{\log R}\), while its free-deletion loss is at most \(C/\log R\). Their difference is exactly the first bracket in (6). This identifies a loss of at least \(c'/\sqrt{\log R}\) already upon releasing the physical boundary fields, at the original critical coupling under the stated scale assumption. [Predetermined hole, equation (7d)](weak-collision.md)

## A fixed-root obstruction

At any fixed positive edge coupling, including \(\beta_c\), take a finite lattice tree with two disjoint source geodesics joined by a bridge. The two native odd root components are exactly the respective geodesics. Every vacuum odd graph on the tree is empty. Each Langevin bridge has positive mass on a finite walk which visits a prescribed vertex of the joining region and returns to its own route. This follows from its positive product of nearest-neighbor coefficients and \(\operatorname{sech}^2\) factors, integrated over a time simplex of positive volume. In particular the native hit probability at that vertex may vanish even though both fixed-root heat bridges can visit it.

The same obstruction allows a fixed probability of **many** spatial contacts at a single fixed uniform coupling on cubic-lattice subgraphs. For this calibration choose sufficiently large \(J\), the same for all sizes. Take three finite square sheets at heights \(0,2,4\). Join each outer sheet to the middle one with a single length-two vertical path, using no other edges between sheets. Choose two roots in each outer sheet and an \(R\times R\) square \(Q_R\) in the middle sheet. In horizontal projection, each root is at distance at least \(R\) from the square and from the other three roots. Every odd root component stays on its own outer sheet, since each joining edge is a cut edge with even current. This persists upon adding any number of independent vacuum **parities**.

The free sheets may be chosen large enough that every \(z\in Q_R\) and both roots \(x,y\) of either pair have \(G_H(x,z),G_H(y,z),G_H(x,y)\ge0.95\). To see this uniformly in \(R\), the free Ising FK graph dominates independent bonds of density \(t_J=\tanh J\) by its single-edge conditional probabilities. On the infinite square lattice the probability that a specified vertex belongs to the unique infinite Bernoulli cluster tends to one as \(t_J\uparrow1\). The probability of a surrounding dual closed circuit is bounded by \(\sum_{n\ge4} Cn[3(1-t_J)]^n\). In one sheet any prescribed pair is therefore connected with probability arbitrarily close to one. First choose \(J\) large so that this holds with room for the two joining bonds and the finitely many within-sheet connections for each pair. For each \(R\) a finite sheet size then suffices by monotone convergence for the finite list of pairs. FK connectivity is the spin two-point function. [Edwards and Sokal](https://doi.org/10.1103/PhysRevD.38.2009) · [Grimmett, square-lattice percolation](https://www.statslab.cam.ac.uk/~grg1000/books/USpgs.pdf)

By (5) each fixed-root Langevin bridge hits each specified \(z\in Q_R\) with probability at least \(1-(1-0.95^2)/0.95>0.89\). For the two independent bridges the expected fraction of common vertices in \(Q_R\) exceeds \(0.89^2\), so the probability that the fraction is at least \(1/2\) exceeds \(2(0.89)^2-1>0.58\). Their two native odd components have zero probability of meeting. Deleting any subset of the middle sheet has zero cost for either within-outer-sheet two-point function, since the exterior is attached via a single vertex and its conditional partition function is independent of the sign there by spin flip. The large-\(J\) example establishes a limitation of a general finite-graph transfer with fixed roots and arbitrarily many heat contacts. The quantitative statement (1) uses the original critical coupling on full free boxes. A fixed positive probability of collision for two native odd components in those boxes remains open.
