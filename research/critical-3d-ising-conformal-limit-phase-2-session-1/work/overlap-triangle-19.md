# Source-bearing triangle blocks through an exact latent forest

Twentieth exploration batch for phase-2-session-1. Starting remote main: 2b4400ed76ca5dc281ce0b6d05c7d4be92691549; own preceding batch: 63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d. Root AGENTS.md and the unit ENTRY.md were read in full. This is theorem development in the continuation, with no independent audit or literature-priority claim.

The new result allows arbitrary positive sources at every vertex of an arbitrarily deep, branching tree of triangle blocks. All three vertices of a triangle may be articulation vertices. Its source therefore need not be supported on the two terminals of a transmission block, nor inside a pendant block with a single attachment vertex.

The proof preserves every original spin by an exact star–triangle extension. An overlap projection then transfers response bounds from a genuine latent forest. A path estimate controls arbitrarily strong edges introduced by that extension without imposing a positive lower bound on the original triangle couplings.

## 1. Original model and the result

Let \(H=(V,E)\) be a finite graph. Remove zero-coupling edges. Assume that each remaining biconnected block is either one edge or a triangle; equivalently, the graph is a forest of edge and triangle blocks, glued at articulation vertices. The number of blocks, their arrangement, the depth, and the degree of an articulation vertex are unrestricted. The original Ising law is free, has zero external field, and has couplings \(0<J_e\le J_*<\infty\) on its remaining edges. No positive lower bound is assumed. Let

\[
\begin{gathered}
X=\sum_{x\in V}w_x\sigma_x,\qquad w_x\ge0,\qquad
C=EX^2>0,\qquad F=-\tfrac12\kappa_4(X)=C^2\delta,\\
q_x=\sigma_x\tau_x,\qquad
T(q)=E[XX'\mid q],\qquad N=ET(q)^2,\\
A_u(q)=E[X\sigma_u\mid q],\qquad
\alpha_u=E[X\sigma_u],\qquad
T_u=-\kappa_4(X,X,X,\sigma_u),\qquad
k_u=E[q_uT(q)A_u(q)].
\end{gathered}
\tag{ST1}
\]

Here \(q\) is the complete original overlap. Every original source weight and every original spin remains in this experiment. Set

\[
\lambda_*=\sqrt{\tanh(2J_*)},\qquad
\kappa_*=\frac{2\lambda_*}{1+\lambda_*^2},\qquad
L_\triangle
=3\,\frac{1+\kappa_*}{1-\kappa_*}
=3\exp\!\big(4\operatorname{atanh}\lambda_*\big).
\tag{ST2}
\]

The constant is deliberately nonoptimal. If there are no positive couplings, one may use the independent-spin constant one instead.

### Theorem ST-A

For the original graph, its arbitrary nonnegative source, and its full original overlap,

\[
\boxed{
\begin{gathered}
N\le L_\triangle F,\qquad
\alpha_u^3\le k_u\le \frac{L_\triangle}{2}\,T_u
\quad (u\in V),\\
\big(\operatorname{Var}A_u\big)^2
\le (EA_u^2)^2
\le \frac{L_\triangle}{2}\,\alpha_uT_u
\quad (u\in V),\\
\max_{u\in V}EA_u^4\le\frac{3L_\triangle}{2}\,F.
\end{gathered}
}
\tag{ST3}
\]

Thus the complete rooted certificate is
\((L_\triangle,L_\triangle/2,L_\triangle/2)\), and the all-vertex fourth-norm constant is \(3L_\triangle/2\). Every original vertex may serve as the queried root. The constants do not accumulate with the number or depth of source-bearing triangles. No bound on the operator norm of the whole-spin covariance is assumed.

The mixed upper bound transfers by the coefficient argument below. Its lower bound follows from the graph-general scalar coarsening result in Section 5.1; it does not rely on positivity of a coarsened marked matrix.

## 2. The exact local star extension

Consider a triangle with vertices \(1,2,3\) and all three couplings positive. Write
\(x=\tanh J_{12}\), \(y=\tanh J_{13}\), \(z=\tanh J_{23}\), and \(D=1+xyz\). Its isolated zero-field correlations are

\[
g_{12}=\frac{x+yz}{D},\qquad
g_{13}=\frac{y+xz}{D},\qquad
g_{23}=\frac{z+xy}{D}.
\tag{ST4}
\]

These formulas follow by expanding the three edge factors
\(\cosh J_{ij}(1+\tanh J_{ij}\sigma_i\sigma_j)\) and retaining the even spin terms. Define

\[
\lambda_1=\sqrt{\frac{g_{12}g_{13}}{g_{23}}},
\qquad
\lambda_2=\sqrt{\frac{g_{12}g_{23}}{g_{13}}},
\qquad
\lambda_3=\sqrt{\frac{g_{13}g_{23}}{g_{12}}},
\qquad K_i=\operatorname{atanh}\lambda_i.
\tag{ST5}
\]

All \(\lambda_i\) lie strictly between zero and one. For example,

\[
g_{23}-g_{12}g_{13}
=\frac{z(1-x^2)(1-y^2)}{D^2}>0,
\]

and the other cases follow by permutation.

Introduce one new spin \(h\) and replace the triangle by the star with couplings \(K_i\) between \(h\) and \(i\). In the free star, \(h\) is fair and the leaves are conditionally independent, with \(E[\sigma_i\mid h]=\lambda_i h\). Its visible marginal is

\[
P_{\rm star}(\sigma_1,\sigma_2,\sigma_3)
=\frac18\left[
1+\lambda_1\lambda_2\sigma_1\sigma_2
 +\lambda_1\lambda_3\sigma_1\sigma_3
 +\lambda_2\lambda_3\sigma_2\sigma_3
\right].
\tag{ST6}
\]

Every zero-field spin-flip-symmetric law on three spins is determined by these three pair correlations. Since \(\lambda_i\lambda_j=g_{ij}\), ST6 is exactly the original triangle law. Equivalently, the original triangle Boltzmann factor and the star factor summed over \(h\) are proportional pointwise in the three original spins, with a constant independent of their values.

Consequently one may replace every triangle independently, without changing the joint marginal of any original spins, including spins outside the triangle. A graph whose block incidence is a forest becomes a genuine forest \(\widetilde H\). Original single-edge blocks are left unchanged. Write \(\widetilde V=V\cup V_{\rm hid}\), put zero source weights on \(V_{\rm hid}\), and use tildes for the lifted experiment.

Two independent copies of this forest have exactly the original two-replica law on \(V\). In particular, \(X,X',C,F,\alpha_u,T_u\) have the same distributions or values before and after lifting. The original overlap is the coordinate projection \(q=\widetilde q|_V\), and therefore

\[
T(q)=E[\widetilde T(\widetilde q)\mid q],\qquad
A_u(q)=E[\widetilde A_u(\widetilde q)\mid q].
\tag{ST7}
\]

The enlargement is an exact original-spin law extension. It does not replace the original overlap posterior by a pair-Ising surrogate.

If an edge of a nominal triangle has zero coupling, remove it first. Its remaining graph is a path, one edge, or isolated vertices and is retained directly as a forest block. No infinite star coupling is introduced. Strictly positive but arbitrarily small triangle couplings are covered by ST5; their star couplings remain finite in each finite graph but need not have a uniform upper bound.

## 3. A positive-source forest comparison allowing very strong edges

The following forest lemma is the ingredient that removes a lower bound on the original triangle couplings.

### Lemma ST-B: short components of strong edges

Let a finite free ferromagnetic forest have arbitrary finite couplings \(K_e\). Choose \(K_0\ge0\). Delete all edges with \(K_e\le K_0\), and assume that the intersection of every remaining connected component with every simple path has at most \(m\) vertices. Then every nonnegative source satisfies

\[
\boxed{
\begin{gathered}
\widetilde N\le L_{\rm path}F,\qquad
\widetilde k_u\le\tfrac12L_{\rm path}T_u,\\
\big(E\widetilde A_u^2\big)^2
\le\tfrac12L_{\rm path}\alpha_uT_u,\qquad
L_{\rm path}=m e^{4K_0}.
\end{gathered}
}
\tag{ST8}
\]

The condition bounds the length of a path inside a strong-edge component, not its total number of vertices. A star with arbitrarily many leaves has path bound \(m=3\).

**Proof.** Write \(\theta_e=\tanh K_e\), \(\eta_e=\tanh(2K_e)\). For complete forest overlap,

\[
B_{ab}(\widetilde q)
=E[\sigma_a\sigma_b\mid\widetilde q]
=\left(\prod_{e\in[a,b]}\eta_e\right)
1_{\{\widetilde q\text{ is constant on }[a,b]\}}.
\tag{ST9}
\]

The forest source kernels are the actual kernels of FT16–FT17 and the one-edge specialization of BT13–BT14. Their precise forms are recalled here. Fix marks \(a,b\) in one positive-correlation component, allow \(a=b\), and let \(P=[a,b]\). Project every vertex \(c\) in this component onto its branch attachment \(\pi(c)\in P\), and put \(H_{c,v}=1_{\{v=\pi(c)\}}G_{cv}\). Rows outside the component are zero. Let \(G_P^{(\theta)}\) and \(G_P^{(\eta)}\) be the path correlation matrices with the indicated edge parameters. With
\(\rho_{ab}=\widetilde q_aB_{ab}\) and
\(\widetilde{\mathscr R}^{ab}_{cd}=E[\rho_{ab}\rho_{cd}]\),

\[
\boxed{
\begin{aligned}
\widetilde{\mathscr R}^{ab}
&=G_{ab}H G_P^{(\eta)}H^{\mathsf T}\succeq0,\\
\tfrac12D^{ab}
&=G_{ab}H G_P^{(\theta)}H^{\mathsf T},\qquad
D^{ab}_{cd}=-\kappa_4(\sigma_c,\sigma_d,\sigma_a,\sigma_b).
\end{aligned}
}
\tag{ST10}
\]

The first formula follows from independent overlap-edge variables
\(\xi_e=\widetilde q_x\widetilde q_y\), \(E\xi_e=\theta_e^2\), and \(P(\xi_e=1)\eta_e=\theta_e\). Tilting by \(B_{ab}/G_{ab}\) fixes all \(\xi_e=1\) on \(P\); the path correlations in the marked kernel are then \(\eta_e\). Off-path shared legs contribute \(\theta_e^2\), and separate legs contribute \(\theta_e\), giving the displayed branch factors. The second formula is the corresponding exact original tree four-point identity. These formulas include repeated marks and zero-length paths; disconnected \(a,b\) give a zero kernel.

Set \(\eta_0=\tanh(2K_0)<1\). Split \(P\) into its successive connected stretches of strong edges. Each stretch has at most \(m\) vertices. Between consecutive stretches there is at least one edge with \(\eta_e\le\eta_0\). For a fixed \(v\in P\), a stretch \(d\) positions to either side of its own stretch contributes at most \(m\eta_0^d\) to the row sum of \(G_P^{(\eta)}\). Its own stretch contributes at most \(m\). Hence

\[
\max_{v\in P}\sum_{z\in P}(G_P^{(\eta)})_{vz}
\le m\left(1+2\sum_{d\ge1}\eta_0^d\right)
=m\frac{1+\eta_0}{1-\eta_0}
=m e^{4K_0}.
\tag{ST11}
\]

This bounds the operator norm of the path matrix \(G_P^{(\eta)}\). It is not a bound on the covariance matrix of the entire forest.

For a nonnegative vector \(v\), the projected vector \(z=H^{\mathsf T}v\) is nonnegative. Since \(G_P^{(\theta)}\) has diagonal one and nonnegative off-diagonal entries,
\(z^{\mathsf T}G_P^{(\theta)}z\ge\|z\|_2^2\). Combining this with ST10–ST11 gives

\[
v^{\mathsf T}\widetilde{\mathscr R}^{ab}v
\le\frac{L_{\rm path}}2\,v^{\mathsf T}D^{ab}v,
\qquad v\ge0.
\tag{ST12}
\]

This is a comparison on the positive cone. No signed-vector Loewner inequality is asserted; \(G_P^{(\theta)}\succeq I\) would be false in general.

Contract ST12 with the source \(w\) in its vector coordinates and then with \(w_aw_b\) in the marks. The exact contractions are
\(\widetilde N=\sum_{a,b}w_aw_b w^{\mathsf T}\widetilde{\mathscr R}^{ab}w\) and
\(F=\tfrac12\sum_{a,b}w_aw_b w^{\mathsf T}D^{ab}w\).
They prove the first bound in ST8. Contract instead in the marks \((u,i)\) with coefficients \(w_i\):

\[
\widetilde k_u
=\sum_iw_iw^{\mathsf T}\widetilde{\mathscr R}^{ui}w
\le\frac{L_{\rm path}}2
 \sum_iw_iw^{\mathsf T}D^{ui}w
=\frac{L_{\rm path}}2T_u.
\tag{ST13}
\]

There is also a direct raw second-moment consequence of the paid Gram positivity in ST10. Set \(M_u=\sum_iw_i\widetilde{\mathscr R}^{ui}\succeq0\) and \(S_u=E\widetilde A_u^2\). Its quadratic form on the two vectors \(w,e_u\) has entries

\[
\begin{pmatrix}
w^{\mathsf T}M_uw & w^{\mathsf T}M_ue_u\\
e_u^{\mathsf T}M_uw & e_u^{\mathsf T}M_ue_u
\end{pmatrix}
=
\begin{pmatrix}
\widetilde k_u&S_u\\ S_u&\alpha_u
\end{pmatrix}
\succeq0.
\]

Indeed, the cross entry is \(E(\sum_iw_iB_{ui})^2\), and the last entry is
\(\sum_iw_iEB_{ui}=\alpha_u\). Thus

\[
\boxed{S_u^2\le\alpha_u\widetilde k_u
\le\frac{L_{\rm path}}2\alpha_uT_u.}
\tag{ST14}
\]

This argument covers \(\alpha_u=0\) without division and proves the remaining assertion of ST8. \(\square\)

## 4. Triangle lifts have uniformly short strong components

For a triangle with couplings at most \(J_*\), the one-site conditional mean gives

\[
g_{ij}
=E\!\left[\sigma_j
\tanh(J_{ij}\sigma_j+J_{ik}\sigma_k)\right]
\le\tanh(J_{ij}+J_{ik})
\le\tanh(2J_*)=\lambda_*^2.
\tag{ST15}
\]

Consequently the star parameters satisfy \(\lambda_i\lambda_j=g_{ij}\le\lambda_*^2\). At most one of its three edges can have \(\lambda_i>\lambda_*\). Call lifted edges with \(\tanh K_e\le\lambda_*\) weak. Original bridge edges are weak too, since
\(\tanh J_*\le\sqrt{\tanh(2J_*)}\).

After deleting all weak edges, every hidden triangle center has degree at most one. There are no remaining edges between original vertices or between hidden centers. Thus every remaining component is a star centered at an original vertex, or a singleton. Its intersection with a simple path has at most three vertices. Lemma ST-B therefore applies with

\[
m=3,\qquad K_0=\operatorname{atanh}\lambda_*,
\qquad L_{\rm path}=L_\triangle.
\tag{ST16}
\]

This is the uniform bound even when a star edge grows arbitrarily strong as an original triangle edge tends to zero. It uses only the upper bound on the original couplings.

For a fixed graph one can also use any better path threshold, or the inherited \(e^{2\max_eK_e}\) forest constant, and take the smaller available constant. ST2 is the explicit bound uniform over the entire stated original graph class.

## 5. Coarsening the actual overlap: a graph-general coefficient comparison

Norm contraction alone transfers the first assertion of ST3. The mixed rooted bound needs an additional argument, because it is a product of two conditional expectations. The following exact coefficient comparison holds beyond forests.

### Lemma ST-C

Let \(\widetilde H\) be any finite free zero-field ferromagnetic pair-Ising graph and let \(S\) be a visible vertex subset. For visible marks \(a,b,c,d\in S\), define

\[
B^S_{ab}=E[\sigma_a\sigma_b\mid q|_S],
\qquad
\rho^S_{ab}=E[\sigma_a\tau_b\mid q|_S]
=q_aB^S_{ab},
\qquad
\mathscr R^{ab,S}_{cd}=E[\rho^S_{ab}\rho^S_{cd}].
\]

Write \(B_{ab}(q)=E[\sigma_a\sigma_b\mid q]\) and
\(\mathscr R^{ab,\rm full}_{cd}=E[q_aq_c B_{ab}(q)B_{cd}(q)]\).
Then

\[
\boxed{\mathscr R^{ab,S}_{cd}
\le\mathscr R^{ab,\rm full}_{cd}
\quad\text{for every four visible marks.}}
\tag{ST17}
\]

This is an entrywise coefficient inequality, not a Loewner claim about the coarsened marked matrix.

**Proof.** Conditional on the full overlap, the spin law is a zero-field Ising model with couplings \(2J_{xy}\) on edges whose endpoint overlaps agree, and zero couplings on the other edges. If \(D_a(q)=\{x:q_x=q_a\}\), then

\[
B_{ab}(q)
=1_{\{q_a=q_b\}}\,
G^{\,2J}_{D_a(q)}(a,b),
\]

where the right side is the free induced-domain correlation; it is zero between different connected components. When \(q_a\) is fixed at plus, this is an increasing function of the other overlaps by GKS under enlarging the plus domain. When \(q_a\) is fixed at minus, it is decreasing, since changing a minus coordinate to plus shrinks its domain. If the observed sign at \(b\) differs, the function is identically zero. The same statements hold for \(B_{cd}\), oriented by \(q_c\).

The actual full-overlap law is log-supermodular by LI5 in overlap-source-18.md. Its finite proof uses the exact density
\(\mathcal Z_A(2J)\mathcal Z_{\widetilde V\setminus A}(2J)\), \(A=\{q=+1\}\), and GKS to prove supermodularity of the logarithm of the induced-domain partition function. Conditioning on any visible record preserves log-supermodularity and therefore FKG association on the hidden coordinates. The conditional covariance of the two domain-monotone functions consequently has the sign

\[
q_aq_c\,\operatorname{Cov}(B_{ab},B_{cd}\mid q|_S)\ge0.
\]

Both \(q_a\) and \(q_c\) are visible. The tower property gives exactly

\[
\mathscr R^{ab,\rm full}_{cd}
-\mathscr R^{ab,S}_{cd}
=E\!\left[
q_aq_c\,\operatorname{Cov}(B_{ab},B_{cd}\mid q|_S)
\right]\ge0.
\tag{ST18}
\]

Repeated marks, disconnected marks, and zero conditional correlations are included. In a forest, ST9 is the explicit path-indicator version of the same domain monotonicity. \(\square\)

For a nonnegative source supported on \(S\), ST17 can be contracted with its four nonnegative source coefficients. It can also be contracted with three source coefficients and a fixed visible root \(u\). Thus

\[
\boxed{N_S\le N_{\rm full},\qquad
k_{u,S}\le k_{u,\rm full}\quad(u\in S).}
\tag{ST19}
\]

The first inequality is also immediate from conditional-expectation contraction. The second is the additional conclusion needed here. Source support inside \(S\) ensures that every mark in these contractions is visible; no restriction of the source is silently made.

Independently, Jensen and the tower property give

\[
EA_{u,S}^2\le EA_{u,\rm full}^2,\qquad
EA_{u,S}^4\le EA_{u,\rm full}^4.
\tag{ST20}
\]

The physical quantities \(F,\alpha_u,T_u\) are unchanged by restricting attention to the visible marginal. Therefore the complete rooted bounds in ST8 transfer to every visible root, although Gram positivity of the coarsened marked matrix has not been asserted.

Apply these statements to \(S=V\) in the exact triangle lift. Lemma ST-B and ST16 give the first three inequalities in ST3. The inherited forest fourth-moment inequality EI19, valid for arbitrary finite forest couplings, is

\[
\max_{u\in\widetilde V}E\widetilde A_u^4
\le\frac32\widetilde N.
\]

Its proof counts the three pairings of four positive source marks on a tree, including repeated marks; no coupling cap is used there. Together with ST19–ST20 this gives the last upper inequality in ST3. The following scalar argument supplies its mixed lower bound and completes Theorem ST-A.

### 5.1. Rooted scalar coarsening with hidden source sites

The scalar mixed moment has a stronger observation statement than the particular visible-mark contraction used above. On any finite free zero-field ferromagnetic graph, keep the same nonnegative source on the entire graph and fix a root \(u\). For observed sets \(u\in I\subseteq J\subseteq V\), put

\[
T_I=E[XX'\mid q_I],\qquad
A_{u,I}=E[X\sigma_u\mid q_I],\qquad
k_{u,I}=E[q_uT_IA_{u,I}].
\]

No assumption that the source is supported in \(I\) or \(J\) is made. Then

\[
\boxed{
\alpha_u^3=k_{u,\{u\}}
\le k_{u,I}\le k_{u,J}\le k_{u,V}.
}
\tag{ST20a}
\]

**Proof.** Let \(s_x=q_uq_x\), so \(s_u=+1\). Global overlap flip preserves the actual overlap law \(\mu\), sends \(T\) to \(-T\), and leaves \(A_u\) unchanged. Consequently the relative-overlap law \(\nu\) is exactly \(\mu(\,\cdot\mid q_u=+1)\), and

\[
q_uT(q)=f(s):=T(s),\qquad
A_u(q)=g(s):=A_u(s).
\]

The function \(f\) is increasing by the exact two-domain source-variance increment of LI8. The function \(g\) is also increasing: on the root-positive fiber it is

\[
g(s)=\sum_x w_x1_{\{s_x=+1\}}
 G^{\,2J}_{D_+(s)}(u,x),\qquad
D_+(s)=\{x:s_x=+1\},
\]

and enlarging the root-aligned free domain increases every existing correlation by GKS and adds nonnegative source terms. These statements concern the original source, including any unobserved source sites.

By LI5, \(\nu\) and every coordinate conditioning of it are lattice-FKG. Conditional expectations of an increasing function remain increasing in their conditioning coordinates. Indeed, after fixing all but one of those coordinates, its conditional-mean increment has the sign of the covariance of that increasing function with the remaining coordinate's plus indicator. Conditional FKG makes that covariance nonnegative. Marginals retain association as well, since increasing functions of the retained coordinates are increasing functions of the full record.

Write \(f_I=E_\nu[f\mid s_I]\), \(g_I=E_\nu[g\mid s_I]\), and similarly for \(J\). The relative flip maps each observed \(q_I\)-fiber to its corresponding \(s_I\)-fiber, so

\[
k_{u,I}=E_\nu[f_Ig_I],\qquad
k_{u,J}-k_{u,I}
=E_\nu[\operatorname{Cov}_\nu(f_J,g_J\mid s_I)]\ge0.
\tag{ST20b}
\]

The covariance is nonnegative because both conditional means are increasing and the remaining conditional marginal is associated. Applying this argument also to \(J=V\) gives the upper bound in ST20a.

For the smallest record, replica independence and the flip symmetries give

\[
E_\nu f=E[Tq_u]=\alpha_u^2,
\qquad
E_\nu g=EA_u=\alpha_u.
\]

For the second identity, \(E[A_uq_u]=E[X\tau_u]=0\); for the first, \(ET=0\). With only the root observed, both relative conditional means are constant, and their product is \(\alpha_u^3\). This proves ST20a. \(\square\)

The same tower and Jensen argument as ST20 gives monotonicity of the second and fourth raw moments of \(A_{u,I}\) as the observed set increases. Thus any paid full-overlap rooted upper certificate can be carried to an arbitrary partial record that keeps the queried root, even when some source sites are hidden. ST20a supplies observation monotonicity of this scalar mixed moment; it does not supply a full-graph bound by the physical fourth cumulant or a signed marked-kernel Loewner order.

## 6. Original physical consequences and extra couplings

Set \(r=T/C\) and \(m=E[X^2/C\mid q]\) in the original model. The existing actual full-overlap identity and source-label inequalities give

\[
\boxed{
\operatorname{Var}m\le(L_\triangle-1)\delta,\qquad
\mathcal I_{\rm full}
=E[r^2/m]\le\min\{1,\sqrt{L_\triangle\delta}\},
\qquad
\delta\ge\mathcal A_I/L_\triangle.
}
\tag{ST21}
\]

The ratio is zero when \(m=0\). The last statement applies to any finite observation set \(I\subseteq V\), with the original source and original squared-correlation allocation constraint. It uses the original odd projection \(Er^2\ge\mathcal A_I\); no hidden-spin observation is included in the allocation. The actual original spin covariance and source moments are exactly preserved by the lift.

The all-vertex fourth norm in ST3 also supplies an EI17 starting norm. Add or increase original ferromagnetic edge couplings by \(j_1,\ldots,j_m\ge0\), without changing the source, and write
\(S=\sum_\ell j_\ell\), \(k_\ell=\tanh(2j_\ell)\), and
\(P_\ell=\prod_{r\le\ell}(1+2k_r)^2\), \(P_0=1\).
The inherited exact recurrence gives

\[
\boxed{
N_{\rm final}\le L_{\rm final}F_{\rm final},\qquad
L_{\rm final}
=L_\triangle e^{2S}
\left[1+\sqrt6\sum_{\ell=1}^m k_\ell P_{\ell-1}\right]^2
\le L_\triangle e^{18S}.
}
\tag{ST22}
\]

Every final physical quantity and overlap response is evaluated under the final original law. This permits a bounded total amount of additional coupling on top of arbitrarily many source-bearing triangles. It does not assert preservation of the full rooted mixed certificate under those insertions.

## 7. Scope and the remaining interface

Theorem ST-A closes arbitrary-source response control for every finite triangle-block cactus, uniformly in block count and depth under a uniform upper coupling bound. It includes chains with positive source on the third vertex of every transmitting triangle, branching arrangements in which all three triangle vertices carry further graph pieces, and any nonnegative source on all their original vertices. These extend source-free two-terminal transmission interiors and distributed one-root attachments.

The mechanism is more specific than a general block recursion. A triangle has only three nontrivial even Fourier coefficients and admits the exact positive Ising-star lift ST5–ST6. A general source-bearing cycle or a block with more visible vertices does not automatically have such a forest extension. Its internal source residual has not been dropped, approximated, or declared nonpositive; in the triangle class, every source spin instead remains an actual visible spin of an exact forest law.

The positive-cone path estimate ST12 does not establish a signed marked-matrix Loewner comparison. The coarsening inequality ST17 is entrywise and does not establish Gram positivity after hiding spins. The raw rooted estimate is transferred from the lifted Gram by Jensen. These distinctions are sufficient for the positive-source theorem and are retained in its proof.

The finite-coupling conclusions do not settle arbitrary source-bearing cactus graphs with longer cycle blocks, general multi-terminal blocks, or the fixed critical cubic model. They do not supply a critical original-lattice allocation floor, a fixed pure-power field limit, full-sequence convergence, or conformal covariance.

### 7.1. The physical subtraction still needed for general transmitting sources

A separate exact identity records the obstacle in the attempted general two-terminal route. It is not needed for the triangle theorem. Replace the edges of a backbone forest by arbitrary ferromagnetic two-terminal blocks with disjoint interiors, as in BT, now allowing an interior positive source \(X_e\) in every block. Put all original terminal weights in a backbone source \(X_0\). The full source is \(X=X_0+\sum_eX_e\).

For a block with endpoints \(u,v\), condition on its two original endpoint spins and write

\[
\begin{gathered}
z_e=E[X_e\mid\sigma_u,\sigma_v]
=\alpha_e\sigma_u+\beta_e\sigma_v,\qquad \alpha_e,\beta_e\ge0,\\
v_e=\operatorname{Var}(X_e\mid\sigma_u,\sigma_v)
=v_{0,e}+v_{1,e}\sigma_u\sigma_v,\qquad v_{1,e}\le0,\\
c_{3,e}=\kappa_3(X_e\mid\sigma_u,\sigma_v)
=t_{u,e}\sigma_u+t_{v,e}\sigma_v,\qquad
\theta_e=E\sigma_u\sigma_v.
\end{gathered}
\tag{ST23}
\]

The nonnegative coefficients of \(z_e\) follow from GKS: for each interior source spin \(x\), \(G_{xu}-\theta_eG_{xv}\ge0\), and the analogous inequality with \(u,v\) exchanged. The variance coefficient sign is the inherited two-terminal field-envelope statement, whose frozen attribution is recorded in provenance-01.md. No sign is assigned to the separate coefficients \(t_{u,e},t_{v,e}\).

Let \(Z=X_0+\sum_ez_e\), a nonnegative linear source on the exact backbone Ising forest. Let \(F_e=-\kappa_4(X_e)/2\) and \(F_{z_e}=-\kappa_4(z_e)/2\) in the original isolated block law; its endpoint marginal agrees with the full network's marginal. Define \(T_e^u=-\kappa_4(X_e,X_e,X_e,\sigma_u)\), and similarly \(T_{z_e}^u\). Given the endpoints of edge \(e\), the conditional mean of the outside projected source \(Z-z_e\) is \(a_e\sigma_u+b_e\sigma_v\), with \(a_e,b_e\ge0\). Then the full physical deficit obeys the exact formula

\[
\boxed{\begin{aligned}
F_X={}&F_Z+\sum_e(F_e-F_{z_e})\\
&+\sum_e\left[
2a_e(T_e^u-T_{z_e}^u)
+2b_e(T_e^v-T_{z_e}^v)
-6v_{1,e}(1-\theta_e^2)a_eb_e
\right].
\end{aligned}}
\tag{ST24}
\]

Here is a direct derivation retaining all conditional cumulants. Conditional on the full backbone, interiors are independent, so with \(V=\sum_ev_e\), \(C_3=\sum_ec_{3,e}\), and \(C_4\) the sum of conditional fourth cumulants,

\[
\kappa_4(X)=\kappa_4(Z)+6\operatorname{Cov}(Z^2,V)
+3\operatorname{Var}V+4E[ZC_3]+EC_4.
\]

The edge products \(\eta_e=\sigma_u\sigma_v\) are independent on the backbone forest, so \(\operatorname{Var}V=\sum_ev_{1,e}^2(1-\theta_e^2)\). For a fixed edge, the outside projected source has an endpoint-independent conditional variance: its two sides are conditionally independent, and flipping either side's endpoint flips its linear source without changing its variance. Thus

\[
\operatorname{Cov}(Z^2-z_e^2,v_e)
=2v_{1,e}(1-\theta_e^2)
 (\alpha_eb_e+\beta_ea_e+a_eb_e).
\]

Subtract the same total-cumulant identity for each local source \(X_e\) and its mean \(z_e\). The conditional fourth cumulants and local variance squares cancel. The remaining third terms are determined by

\[
\begin{aligned}
T_e^u-T_{z_e}^u
&=-3v_{1,e}\beta_e(1-\theta_e^2)
 -(t_{u,e}+\theta_et_{v,e}),\\
T_e^v-T_{z_e}^v
&=-3v_{1,e}\alpha_e(1-\theta_e^2)
 -(t_{v,e}+\theta_et_{u,e}).
\end{aligned}
\tag{ST25}
\]

Combining these expressions proves ST24. The last \(a_eb_e\) term there is nonnegative, but the differences \(F_e-F_{z_e}\) and \(T_e^u-T_{z_e}^u\) have not been controlled by this calculation. For example, in the law pinned at \(\sigma_u=+1\), put \(Y=X_e\sigma_u\), \(\eta=\sigma_u\sigma_v\). Then \(E[Y\mid\eta]=\alpha_e+\beta_e\eta\), and

\[
T_e^u\ge T_{z_e}^u
\quad\Longleftrightarrow\quad
\kappa_3(Y)\le\beta_e^3\kappa_3(\eta).
\]

Ordinary GHS supplies \(\kappa_3(Y)\le0\); the displayed regression-sensitive upper bound is an additional comparison. It is not established here, nor assumed when applying ST-A. Thus ST24 records a concrete remaining physical input for general transmitting blocks while the triangle result avoids this subtraction by preserving all original source spins in an exact forest extension.

## 8. Sources and joint development

The star–triangle transformation is classical. Primary references include Michael E. Fisher, “Transformations of Ising Models,” Physical Review 113, 969–981 (1959), [doi:10.1103/PhysRev.113.969](https://doi.org/10.1103/PhysRev.113.969), and H. J. Hilhorst, “Iterated star-triangle transformation on inhomogeneous 2D Ising lattices,” [arXiv:2104.00923v1](https://arxiv.org/pdf/2104.00923), Section 2, equations (2.1)–(2.6). The Fisher publisher abstract was read, and the root contributor read the indicated Hilhorst primary PDF. The local formulas and preservation of the entire visible law needed here are derived directly in ST4–ST6, rather than inferred from a partition-function-only citation.

The exact full-forest marked Gram and original fourth kernel in ST10 are inherited from overlap-source-16.md, FT16–FT19, and the explicit one-edge specialization of overlap-block-18.md, BT13–BT14. The forest fourth profile and the actual finite-edge recurrence retain their provenance in overlap-source-17.md, EI19–EI21 and EI17. Their needed arguments were read for this application. The actual overlap log-supermodularity used in ST17–ST18 is the proved LI5 input from overlap-source-18.md; its full argument was read. The original full-overlap physical and allocation consequences retain the attribution recorded in those manuscripts and overlap-decoration-18.md, BD4.

The overlap-identity contributor developed the exact latent-forest route, the strong-component path estimate, the initial forest coefficientwise coarsening proof, and the all-original-root contraction. The root contributor independently derived removal of the lower triangle-coupling bound through a positive-cone path estimate and the direct two-vector Gram bound ST14, generalized the coarsening argument to arbitrary original ferromagnetic graphs using the aligned-domain representation and LI5, developed the nested scalar result ST20a–ST20b with only the queried root necessarily observed, and recorded the general transmitting-source identity and unpaid subtraction in ST23–ST25. The sharper strong-component count is used in ST11 and ST16. This is joint theorem development, not an independent review. No numerical scans or unproved source-regression cumulant inequality enters the triangle theorem.
