# Local changes of the bond and magnetic fields under dilation

Consider the fixed critical infinite free state in [the foundation](../input/foundation.md). Write $G(x)=\langle\sigma_0\sigma_x\rangle$, $\chi_R=\sum_{|x|_\infty\le R}G(x)$, $q_R=\chi_R/R^3$ and $b_R=b(1/R)$. The following comparisons use this same original $b_R$, including in each modified model.

For all real $1\le R\le S$,
$$
 b_S^{-2}\asymp S^3\chi_S,\qquad q_S\le C(R/S)q_R. \tag{1}
$$
The second inequality is Aizenman–Duminil-Copin, [Theorem 5.6, (5.24)](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6), at the fixed positive critical coupling, with integer rounding absorbed by monotonicity. For the first, bound the double sum defining the window variance above by $CS^3\chi_{CS}$. For the lower bound take anchors in the middle half of the cube on which the window is one and displacements in a cube of radius $S/8$. This gives $cS^3\chi_{S/8}$ for large $S$. Fixed-factor changes of susceptibility are covered by (5.24). These are the same comparisons as in the [arbitrary-tangent argument, (39)–(44)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md).

Earlier work establishes a variance-deficit coupling for ordered interactions and a Gaussian-smoothed vector comparison weighted by two endpoint potentials. See the [ordered FK coupling](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/near-critical-normalization.md) and [annular weakening](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/annular-weakening-information.md). Below the observable is the full signed real log MGF at the original normalization. The two-cut comparison and the macroscopic lower test track how far a growing replacement can go.

## Even changes of the interaction

Take any finite free subgraph and two systems of nearest-neighbor edge couplings $0\le J_e,J'_e\le\beta_c$. Let $K_J(h)=\log\langle e^{\sum h_x\sigma_x}\rangle_{J,0}$, and put $T_u=(G*|h|)(u)$, $V_h=\sum_u|h_u|T_u$, extending sources by zero. Then
$$
 |K_{J'}(h)-K_J(h)|
 \le e^{V_h/2}\sum_{e=uv}|J'_e-J_e|T_uT_v. \tag{2}
$$
Only the full original infinite-volume two-point function appears on the right.

Indeed, at fixed interpolating coupling write $G_J(u,v)=\langle\sigma_u\sigma_v\rangle_{J,0}$. For $k=|h|$, GKS gives $\langle\sigma_u\sigma_v\rangle_{J,k}\ge G_J(u,v)$. The arbitrary-field covariance inequality of Ding–Song–Sun, [Corollary 1.3, (1.4)](https://arxiv.org/html/2107.09243v3), gives the upper bound
$$
 \langle\sigma_u\sigma_v\rangle_{J,k}-G_J(u,v)
 \le m_u(k)m_v(k)\le T_uT_v.
$$
Here $m_u(k)=\langle\sigma_u\rangle_{J,k}$. Integrating its field derivative from zero proves $m_u(k)\le T_u$, using the same covariance comparison and zero-field GKS domination $G_J(u,x)\le G(u-x)$. A second integration gives $\langle e^{k\cdot\sigma}\rangle_{J,0}\le e^{V_h/2}$.

For signed $h$, every coefficient of the ordinary power series of $\operatorname{Cov}_{J,0}(\sigma_u\sigma_v,e^{h\cdot\sigma})$ is nonnegative by GKS, including repeated spin labels. Hence its absolute value is bounded by the positive-source numerator. Also $\langle e^{h\cdot\sigma}\rangle_{J,0}\ge1$ by spin flip and Jensen. Dividing gives
$$
 |\partial_{J_e}K_J(h)|=|\langle\sigma_u\sigma_v\rangle_{J,h}-G_J(u,v)|
 \le e^{V_h/2}T_uT_v .
$$
Integrate on the line segment between the two interactions. The segment stays in the stated coupling cube. Finite-volume estimates pass by free exhaustion for finite changes and compact sources at each fixed mesh.

For $h_x=b_S g(x/S)$, $g$ a fixed signed compact smooth probe, and changes within a fixed multiple of $R$ of the origin, $T_u\le C_g b_S\chi_{C_g S}\le C_g\sqrt{q_S}$ and $V_h\le C_g$ by (1) and support counting. Define the dimensionless bond budget $A_R=q_R\sum_e|J'_e-J_e|$. Then
$$
 |K_{J'}(h)-K_J(h)|\le C_g q_S\sum_e|J'_e-J_e|
 \le C_g(R/S)A_R. \tag{3}
$$
This handles weakening throughout a thick $R$-block by $O(1/\chi_R)$ per bond, or arbitrary changes on $O(R^3/\chi_R)$ edges with bounded strength. It applies to every fixed linear combination of outer test sources. The constants are uniform for bounded coefficients of a fixed finite test family. The common exponential moments follow by the same comparison. Several layers obey the sum of (3) along any interpolation sequence that stays in the coupling cube.

## Replacing a growing core

Suppose the two interactions differ arbitrarily inside $B_r$ or on its incident bonds, and agree on all exterior bonds, $1\le r\le S$. Cut all crossing bonds in each model. Each cut changes $O(r^2)$ edges, costing $C_g r^2 q_S$ by (2). The cut exterior contributions to the log MGF agree exactly. For each independent interior law, Jensen and the field covariance comparison imply
$$
 0\le K_{\mathrm{int}}(h)\le C_g b_S^2 r^3\chi_{2r}
 \le C_g (r/S)^3.
$$
Consequently the total signed-source discrepancy is bounded by
$$
 C_g\big[r^2 q_S+(r/S)^3\big]. \tag{4}
$$
Since $q_S\le C/S$, one may replace all couplings in a thick cube of radius $r=o(\sqrt S)$, still within the coupling cube, with vanishing error in every fixed outer log MGF. The sharper requirement is $r^2 q_S\to0$ and $r/S\to0$. Replacing only the bonds and using the common original normalization are essential to this statement.

For nonnegative outer probes equal to one near the core, $T_u\asymp_g\sqrt{q_S}$ for every $u$ in a central $o(S)$ cube by (1). Thus the positive majorant in (2) itself charges order $r^2q_S$ for an order-one cut at all crossing edges. Improving this area cost for larger cores requires new information on the actual response.

## Magnetic changes

For arbitrary common real background field $k$ on the finite graph, integrating the covariance twice gives
$$
 |K_J(k+u+h)-K_J(k+u)-K_J(k+h)+K_J(k)|
 \le \sum_{x,y}|u_x|G(x-y)|h_y|. \tag{5}
$$
Here FKG supplies nonnegativity of the field covariance and Ding–Song–Sun gives its entrywise upper bound. With $u_x=b_R f(x/R)$, $h_y=b_S g(y/S)$, (1) gives a bound $C_{f,g}\sqrt{q_S/q_R}\le C_{f,g}\sqrt{R/S}$, since $b_RR^3\asymp 1/\sqrt{q_R}$. This compares the complete normalized outer magnetic response in the two magnetic backgrounds. Again, the bound sums over multiple layers and allows signed sources.

Equations (3)–(5) control concrete families of original-spin perturbations after genuine enlargement of the observation scale. A comparison between two unperturbed starting meshes still needs a representation of their difference by controlled perturbations, or a further estimate on the retained marginal. A change of lattice spacing affects the bulk. No bound placing that change in the budgets above has been proved.

## Cutting a fixed fraction of the observation scale

For the original state there are two fixed nonnegative smooth probes with disjoint supports and a set of dyadic radii of positive lower density on which cutting a single surrounding surface costs a fixed positive amount in the outer log MGF. This supplies a lower test with the true weights, complementary to (4).

Take $R=2^n$ and put $e_n=\log(\chi_{2R}/\chi_R)$. Equation (1) yields $0\le e_n\le B$ for a constant $B$. The [all-scale lower bound](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md) gives $\sum_{n<N} e_n\ge(4/3)N\log2-O(1)$. Enlarge $B$ if necessary. The radii with $e_n\ge\log2$ have lower asymptotic density in $n$ at least $(\log2)/(3(B-\log2))>0$.

Choose $f$ supported inside $|u|_\infty<1/4$ and equal to one on $|u|_\infty\le1/8$. Choose $g$ supported outside $|u|_\infty\le2/3$ and equal to one on $7/8\le |u|_\infty\le17/8$, with compact support. Both may be chosen smooth and nonnegative. Every $x$ in the smaller cube and $R<|z|_\infty\le2R$ has $g((x+z)/R)=1$. Therefore for the native state
$$
 \mathbb E X_{1/R}(f)X_{1/R}(g)
 \ge c b_R^2 R^3(\chi_{2R}-\chi_R)\ge c_0>0
$$
on the stated radii. Cut the bonds crossing the cube $|x|_\infty\le R/2$, keeping $b_R$. The two sources are now independent and centered. Every even spin correlation decreases or stays the same by GKS. Term by term in the positive-source exponential with $h=b_R(f+g)(\cdot/R)$, the native MGF minus its cut version is at least the displayed cross covariance, from its quadratic term. Both MGFs are bounded above by a constant depending only on the probes. Their logarithms therefore differ by at least a fixed positive amount.

The same cut also incurs a positive cost for the [smoothed two-replica comparison](replica-comparison.md). Indeed all native-minus-cut covariances are entrywise nonnegative. The Gaussian translates indexed by $D$ uniformly dominate positive multiples of $f$ and $g$ on their supports. The cut thus lowers the smoothed second-moment kernel by at least a constant throughout $D^2$ on these radii. The $k=2$ term in (4) of that note bounds the squared density distance below. The uniform third moment bound then bounds the ordinary total variation away from zero as well. This obstruction concerns a cut with zero transmission between its two sides. A retained interfacial interaction can still carry the missing response. No claim that (4)'s power $1/2$ is optimal follows from the macroscopic cut.
