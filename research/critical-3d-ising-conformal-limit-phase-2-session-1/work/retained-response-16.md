# Subcritical marked-current cycles at the squared-correlation budget

Seventeenth exploration batch for phase-2-session-1. Date: 2026-10-29 (UTC). Starting remote main: `51f508d6adac2c2e2b56461c02457646da5acf4b`; own preceding batch: `8de4c3c5d47a721221363166dc0a0ba0b031f6cd`. The root AGENTS.md and unit ENTRY.md were read in full. These are author derivations, without an independent review or a claim of literature priority.

This note continues the exact posterior and separated-observation interfaces in [retained-response-15.md](retained-response-15.md), while changing the geometric representation from two FK partitions to the original source-current partitions. The inherited current-color coupling, switching identities, two-visit estimate, and earlier collision bounds retain the precise attributions in section 1. The new results are the source-local squared-correlation path/cycle bounds KC7--KC15 and the explicit normalization boundary KC16--KC20.

## Outcome and scope

There is a source-weighted cycle bound in the original current experiment whose propagation kernel is \(K=G\circ G\), rather than \(G\). Take two independent copies of the genuine sourced-plus-vacuum current experiment, use one common independent reveal mask, and form the bipartite graph of their union components. For reveal probabilities \(p_i=s u_i^2\), under the original allocation constraint
\[
D_uKD_u\preceq I,\qquad 0<s<1,
\]
the probability that a simple cycle contains both marked source components is at most
\[
\boxed{\quad
\frac{4s^2 A}{(1-s^2)^2},\qquad
A=\sum_i u_i^2g_i^4/C^2.
\quad}
\]
The corresponding marked connection probability is at most \(sA/(1-s^2)\). At \(s\le1/16\), the probability that a directly revealed intersection of the marked components is a graph bridge is at least \(sA/2\).

These are probabilities in two independent original source-current samples with a shared independent mask. They are not identities for the even response or the physical deficit. The actual shared-output posterior inserts a likelihood denominator, displayed exactly in section 5. Controlling that denominator after the source cancellations remains unpaid.

Unlike a global forest requirement, the theorem allows arbitrary cycles away from the two marked components. The propagation bound is uniform in the number of observations and in the size of the collective spin covariance mode.

## 1. Actual current laws and adopted source identities

Let \(V\) be a finite free Ising graph, with finite nonnegative pair couplings \(J_e\), zero external field, and
\[
X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad
C=EX^2>0,\quad
G_{ij}=E\sigma_i\sigma_j,\quad
g_i=EX\sigma_i,\quad h_i=g_i^2/C,\quad K_{ij}=G_{ij}^2.
\tag{KC1}
\]
The observation set \(I\subset V\) is arbitrary; source sites need not lie in \(I\).

The vacuum law \(P_0\) consists of two independent sourceless currents at the original couplings. The source law \(Q_w\) is:

1. Choose ordered marks \((x,y)\) with probability \(w_xw_yG_{xy}/C\).
2. Sample independently a current with parity sources \(\{x\}\triangle\{y\}\) and a sourceless current.
3. Let \(S\) be the full union component of the marked vertex \(x\), and retain the complete union partition \(\Pi\).

Pairs with zero source weight or \(G_{xy}=0\) are omitted. If \(x=y\), both currents are sourceless but the marked vertex and its union component remain. No marked component is discarded in this case.

The inherited switching and two-visit identities are
\[
P_0(i\leftrightarrow j)=K_{ij},\qquad
Q_w(i\in S)=h_i,
\]
\[
B_{ij}:=Q_w(i,j\in S)
\le2G_{ij}\sqrt{h_i h_j}-K_{ij}\max(h_i,h_j)
\le2G_{ij}\sqrt{h_i h_j}.
\tag{KC2}
\]
In particular \(B_{ii}=h_i\). The matrix \(B\) is positive semidefinite, since it is the expectation of the outer product of the occupation vector of \(S\).

These are adopted inputs, not new current inequalities. Full source: [source-cluster-collision.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-cluster-collision.md), equations (2)--(4), read in full for this batch. Its checked primary input is Aizenman--Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Proposition A.3 and equations (A.10)--(A.13), using finite-volume switching and GKS. The weighted intersection estimate and its Bernoulli thinning in that source are also inherited; section 4 below uses their calculation with an inhomogeneous mask.

The current-color representation is adopted from the fully read [current-color-source.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md), CC3--CC13. Its general source coupling is credited there to Hansen--Jiang--Klausen, [arXiv:2506.10765v2](https://arxiv.org/abs/2506.10765v2); the frozen note also reconstructs the needed integer-current normalization. Fair independent coloring of \(P_0\)'s union components gives the actual overlap law \(\mu=\operatorname{Law}(\sigma\tau)\). Fair coloring under \(Q_w\) gives \(m\mu\), and fixing the marked component color to plus or minus gives \(f\mu\) or \(g\mu\), where
\[
m=E[X^2/C\mid q],\quad r=E[XX'/C\mid q],\quad
f=m+r,\quad g=m-r.
\tag{KC3}
\]
The density \(g\) in KC3 is distinct from the source correlations \(g_i\) in KC1.

## 2. Full-component factorization and distinct-component products

### Lemma KC-A: the remaining domain has the original vacuum law

Under \(P_0\), expose the complete union component of a specified vertex, including the two internal current configurations and the fact that all incident edges to its complement have current zero in both copies. Conditional on this record, the two currents in the free induced complement are independent sourceless currents at the unchanged physical couplings.

The same statement holds under \(Q_w\) after exposing its marked component, the source marks, and the two internal current configurations.

**Proof.** A current configuration has weight
\(\prod_e J_e^{n_e}/n_e!\). Once the exposed full component and its zero exterior currents are fixed, this product separates into an internal weight and two independent exterior weights. The exterior parity constraints are empty. In the source case both original marks lie in the marked union component: if the marks are distinct, parity forces them to be connected in the first current; if they coincide, there is no parity source outside their retained marked component. Thus the conditional exterior normalizer is the product of the two vacuum partition functions on the free induced complement. Summing over internal records or over the original source mixture leaves that same exterior kernel. No stochastic domination between sourced and vacuum current supports is asserted. \(\square\)

### Lemma KC-B: pair connections in distinct unmarked components cost \(K\)

Let \((a_r,b_r)\), \(1\le r\le k\), be specified pairs. Under the vacuum law on a free induced domain \(D\subset V\), require \(a_r,b_r\) to be connected for every \(r\), with the resulting \(k\) components pairwise distinct. Then
\[
P_{0,D}(\text{these distinct-component connections})
\le\prod_{r=1}^k K_{a_rb_r}.
\tag{KC4}
\]
If some specified point is outside \(D\), the required event has probability zero. The kernel on the right is always that of the original full graph \(V\).

Under \(Q_w\), additionally require a specified set \(A_0\) to lie in \(S\), while every pair above belongs to a component distinct from \(S\) and from the other pair components. Then
\[
Q_w(\text{these conditions})
\le Q_w(A_0\subset S)\prod_{r=1}^k K_{a_rb_r}.
\tag{KC5}
\]
Only \(|A_0|=1\) or \(2\) will be needed, so its factor is respectively \(h_i\) or \(B_{ij}\).

**Proof.** For KC4 expose the full component containing \(a_1\). If it misses \(b_1\), or contains a point from another required component, the event fails. Otherwise apply KC-A and induction on the deleted domain. At every step a pair-connection probability in that remaining domain equals \(G_D(a_r,b_r)^2\). GKS under adding back vertices and edges gives
\(0\le G_D(a_r,b_r)\le G_V(a_r,b_r)\), so that probability is at most \(K_{a_rb_r}\). Integrate the first component and continue.

For KC5 expose the marked component first. Reject records that fail \(A_0\subset S\) or meet a point assigned to a different required component. The remaining law is vacuum by KC-A, and KC4 applies there with the original full-graph bounds. Dropping the additional avoidance requirement only increases the upper bound and leaves the factor \(Q_w(A_0\subset S)\). \(\square\)

The qualification that the participating components are distinct is essential. This is not an unrestricted BK inequality or a higher-visit bound within one current component.

## 3. Source-weighted path and cycle bounds

Take \((\Pi_1,S_1)\) and \((\Pi_2,S_2)\) independently with law \(Q_w\). Independently choose one reveal mask \(J\subset I\), with independent inclusion probabilities \(p_i\). The same mask is used for both partitions.

Form a bipartite multigraph \(\mathscr H_J\). Its left and right vertices are the union components of \(\Pi_1,\Pi_2\), and each site \(i\in J\) gives one edge between its containing left and right components. Retain \(S_1,S_2\) as distinguished vertices, even if isolated. A simple cycle may have length two, consisting of two distinct parallel edges. It has no repeated cluster vertex other than its starting/ending vertex.

Write
\[
H=D_{\sqrt p}KD_{\sqrt p},\qquad
v=D_{\sqrt p}h,\qquad
\mathcal S_p=\|v\|^2=\sum_i p_i h_i^2,\qquad
B_p=D_{\sqrt p}BD_{\sqrt p}.
\tag{KC6}
\]
Assume \(\|H\|_{\mathrm{op}}\le s<1\). The matrices \(K,H,B,B_p\) are positive semidefinite and have nonnegative entries.

KC2 gives a useful source Hilbert--Schmidt budget:
\[
\begin{aligned}
\|B_p\|_{\mathrm{HS}}^2
&=\sum_{ij}p_i p_jB_{ij}^2\\
&\le4\,v^{\mathsf T}Hv-3\sum_i p_i^2h_i^2\\
&\le4s\,\mathcal S_p.
\end{aligned}
\tag{KC7}
\]
The diagonal improvement uses \(B_{ii}=h_i\); for off-diagonal terms use \(B_{ij}^2\le4K_{ij}h_i h_j\). In particular the full expected query count \(\sum_i p_i h_i\) need not be small.

### Theorem KC-C: marked connection

\[
\boxed{\quad
P(S_1\leftrightarrow S_2\text{ in }\mathscr H_J)
\le v^{\mathsf T}(I-H^2)^{-1}v
\le\frac{\mathcal S_p}{1-s^2}.
\quad}
\tag{KC8}
\]
Moreover, the probability that there is a simple marked-to-marked path with at least three edges is at most
\[
\frac{s^2\mathcal S_p}{1-s^2}.
\tag{KC9}
\]

**Proof.** Every connection has a simple path. Since the marked vertices are on opposite sides, its length is odd, say \(2k+1\). List its distinct observed-site edges as \(i_0,\ldots,i_{2k}\). On the first partition, \(i_0\) lies in the marked component, and the internal consecutive pairs assigned to that partition occupy distinct unmarked components. On the second partition, \(i_{2k}\) lies in its marked component, with the analogous distinct internal components. Applying KC5 separately to the independent source samples gives
\[
h_{i_0}h_{i_{2k}}
\prod_{r=0}^{2k-1}K_{i_ri_{r+1}}
\]
as an upper bound on the required current event. The common independent mask contributes \(\prod_{r=0}^{2k}p_{i_r}\).

Sum over all simple paths and then enlarge the sum to all site sequences, whose extra terms are nonnegative. The bound for length \(2k+1\) is \(v^{\mathsf T}H^{2k}v\). Summing \(k\ge0\) proves KC8. Summing \(k\ge1\) and using \(\|H\|\le s\) proves KC9. The repeated site sequences in this enlarged matrix sum are only additional upper-bound terms; no incorrect probability factorization is being assigned to a repeated-edge path. \(\square\)

### Theorem KC-D: a simple cycle containing both marked components

Let \(\mathcal C_\star\) denote the event that a simple cycle of \(\mathscr H_J\) contains both \(S_1\) and \(S_2\). With \(R_H=(I-H^2)^{-1}\),
\[
\boxed{\quad
P(\mathcal C_\star)
\le \operatorname{tr}(B_pR_HB_pR_H)
\le\frac{\|B_p\|_{\mathrm{HS}}^2}{(1-s^2)^2}
\le\frac{4s\,\mathcal S_p}{(1-s^2)^2}.
\quad}
\tag{KC10}
\]

**Proof.** Such a cycle splits at the two marked vertices into two internally vertex-disjoint odd paths. Let their lengths be \(2k+1\) and \(2\ell+1\), with site sequences
\[
i_0,\ldots,i_{2k}
\quad\text{and}\quad
j_0,\ldots,j_{2\ell},
\]
both oriented from the first marked component to the second. The first source component must contain \(i_0,j_0\), and the second must contain \(i_{2k},j_{2\ell}\). Every other component visited on either path is unmarked, and on each partition side these components are pairwise distinct.

KC5 on the two independent source samples bounds the current probability by
\[
B_{i_0j_0}B_{i_{2k}j_{2\ell}}
\left(\prod_{r=0}^{2k-1}K_{i_ri_{r+1}}\right)
\left(\prod_{r=0}^{2\ell-1}K_{j_rj_{r+1}}\right).
\tag{KC11}
\]
All cycle edges correspond to distinct observed sites, so the mask probability is the product of their \(p_i\)'s. Sum the union bound over the admissible pairs of simple paths and enlarge it to all site sequences. For fixed \(k,\ell\), the resulting sum is
\[
\operatorname{tr}(B_pH^{2k}B_pH^{2\ell})
=\|H^\ell B_pH^k\|_{\mathrm{HS}}^2.
\]
Every cycle is represented at least once; overcounting orientations is harmless in this upper bound. For \(k=\ell=0\), this includes the allowed two-edge cycle and also adds nonnegative repeated-site terms when the distinctness restriction is dropped.

Finally
\[
\operatorname{tr}(B_pH^{2k}B_pH^{2\ell})
\le s^{2k+2\ell}\|B_p\|_{\mathrm{HS}}^2.
\]
The double geometric sum proves the first two bounds in KC10, and KC7 proves the last. All denominators in these geometric series are controlled by the specified squared-correlation spectral budget. \(\square\)

Thus for the original allocation and \(p_i=s u_i^2\),
\[
H=sD_uKD_u,\qquad \mathcal S_p=sA,
\]
\[
\boxed{\quad
P(S_1\leftrightarrow S_2)\le\frac{sA}{1-s^2},
\qquad
P(\mathcal C_\star)\le\frac{4s^2A}{(1-s^2)^2}.
\quad}
\tag{KC12}
\]
No bound on \(D_uGD_u\) was used. This is why the single-\(G\) obstruction in NW3--NW6 does not apply to this particular geometry.

## 4. A marked bridge survives at a fixed small budget

Let
\[
N=|J\cap S_1\cap S_2|.
\]
The inherited two-source second-moment calculation, now with the inhomogeneous mask, gives
\[
EN=\mathcal S_p,\qquad
EN^2=\mathcal S_p+\sum_{i\ne j}p_i p_j B_{ij}^2
\le(1+4s)\mathcal S_p.
\]
Hence
\[
P(N\ge1)\ge\frac{\mathcal S_p}{1+4s}
\tag{KC13}
\]
when \(\mathcal S_p>0\). This is the same collision argument as equations (6)--(10) of the inherited source-cluster note; it is not claimed as a new two-visit inequality.

If \(N\ge1\) and no simple cycle contains both marked vertices, there is exactly one edge between them, and that edge is a graph bridge. Indeed two such edges already form a two-cycle; any alternative path between its endpoints would combine with the direct edge into a simple cycle containing both.

Let \(\mathcal E_\star\) be this direct marked-edge bridge event. KC10 and KC13 imply the new source-localized consequence
\[
\boxed{\quad
P(\mathcal E_\star)\ge
\mathcal S_p\left[
\frac1{1+4s}-\frac{4s}{(1-s^2)^2}
\right].
\quad}
\tag{KC14}
\]
In particular, for \(0<s\le1/16\),
\[
P(\mathcal E_\star)\ge\frac12\mathcal S_p
=\frac{sA}{2}
\quad\text{when }p_i=su_i^2.
\tag{KC15}
\]
The bracket is at least \(1/2\) on this interval, as follows by bounding its first term below by \(4/5\) and its second above by \(4s/(1-s^2)^2\) at \(s=1/16\).

This is a fixed-budget geometric margin involving the same independent mask in all events. It is not yet a physical odd-minus-even margin. It permits cycles elsewhere in the component graph, including cycles connected to one side of the marked bridge.

## 5. Exact boundary at the shared-output posterior

The source-current coloring identity supplies an explicit way to see the remaining normalization. Fix a deterministic finite reveal set \(J\), let \(\mu_J\) be its actual overlap law, and let \(\nu_*\) be fair product labels on \(J\). Write
\[
D_J(q)=\frac{d\mu_J}{d\nu_*}(q)>0.
\]
For a current partition \(\Pi\), with \(k_J(\Pi)\) distinct components meeting \(J\), define
\[
L_\Pi(q)
=2^{|J|-k_J(\Pi)}
 {\bf1}\{q\text{ is constant on every block of }\Pi|_J\}.
\tag{KC16}
\]
For a marked source partition, let \(U_\Pi(q)\) be the common label on \(S\cap J\) if that set is nonempty and the labels are compatible, and zero if \(S\cap J=\varnothing\). Values on the incompatible set do not matter because \(L_\Pi=0\).

The exact actual source densities after reveal are
\[
m_J(q)=\frac{E_{Q_w}L_\Pi(q)}{D_J(q)},\qquad
r_J(q)=\frac{E_{Q_w}[L_\Pi(q)U_\Pi(q)]}{D_J(q)},
\]
\[
f_J(q)=\frac{E_{Q_w}[L_\Pi(q)(1+U_\Pi(q))]}{D_J(q)},
\quad
g_J(q)=\frac{E_{Q_w}[L_\Pi(q)(1-U_\Pi(q))]}{D_J(q)}.
\tag{KC17}
\]
In particular
\[
\operatorname{Var}_{\mu_J}m_J
=E_{\nu_*}\frac{(E_{Q_w}L_\Pi-D_J)^2}{D_J},
\]
\[
E_{\mu_J}f_Jg_J
=E_{Q_w\otimes Q_w}E_{\nu_*}
\frac{L_{\Pi_1}L_{\Pi_2}
      (1+U_{\Pi_1})(1-U_{\Pi_2})}{D_J}.
\tag{KC18}
\]
This is the actual shared-output denominator. Two independent source-current partitions in KC8--KC15 have not been sampled from this reweighted law.

There is a useful exact unnormalized identity. For fixed partitions and the bipartite component graph,
\[
E_{\nu_*}[L_{\Pi_1}L_{\Pi_2}]
=2^{\ell(\mathscr H_J)},
\]
\[
E_{\nu_*}[L_{\Pi_1}L_{\Pi_2}U_{\Pi_1}U_{\Pi_2}]
=2^{\ell(\mathscr H_J)}
 {\bf1}_{\{S_1\leftrightarrow S_2\}}.
\tag{KC19}
\]
To check this, compatible shared labels are constant on each connected component of \(\mathscr H_J\). The counting factor is its cycle rank; the component colors are independent fair signs before the insertion of \(D_J^{-1}\). Two observed marked colors agree identically when their vertices are connected, and otherwise have zero correlation under this fair-color counting. An unobserved marked component contributes zero, as required.

On the connected event the opposite forced-color factor in KC18 is indeed zero pointwise. However, KC18 still weights the disconnected configurations by \(D_J^{-1}\). Neither KC19 nor the unweighted bounds KC10/KC15 bound that remaining contribution. In particular they do not identify \(\operatorname{Var}m_J\) with a marked-cycle probability or the physical deficit with a marked connection or bridge probability.

### A source-preserving reason that a global raw likelihood bound cannot replace this step

Consider a finite free model consisting of one isolated source spin \(X=\sigma_0\) and \(n\) disjoint ferromagnetic edges, each with correlation \(\rho\in(0,1)\). This is a diagnostic for an all-graph normalization bound, not the specified connected critical cubic model. The source is genuine, \(C=1\), and \(m\equiv1\), so its actual even response is exactly zero for every observation.

For either vacuum current partition, one edge's endpoints belong to the same union component with probability \(\rho^2\), by KC2. The two independent source-current samples have vacuum laws on all \(n\) irrelevant edges. Reveal both endpoints independently at probability
\(p=s/(1+\rho^2)\), and reveal the isolated source site at probability \(s\). Then
\(\|D_{\sqrt p}KD_{\sqrt p}\|=s<1\), with the obvious separate diagonal value at the source site.

Each irrelevant edge creates a two-cycle in \(\mathscr H_J\) with probability \(p^2\rho^4\), independently across edges. Consequently
\[
E\,2^{\ell(\mathscr H_J)}
=(1+p^2\rho^4)^n\longrightarrow\infty.
\tag{KC20}
\]
The actual denominator in KC18 cancels these independent background factors exactly. The actual source response is unchanged by appending these components. Thus a bounded spectral norm of \(D_{\sqrt p}KD_{\sqrt p}\) cannot by itself bound the global unnormalized two-partition likelihood. A successful use of KC10 must retain the normalization and source-connected cancellations, rather than paying all cycles in the entire observation.

## 6. Critical-state and scaling scope

KC4--KC15 are finite-free-volume inequalities with constants independent of the outer graph size. Their direct application to the original critical lattice is in the established order: fix a finite source and finite observation set, take sufficiently large outer free boxes, and use their actual current laws and their actual finite-volume \(G,g,C,p\). The local spin quantities and the finite matrices converge to those of the prescribed critical free state. One may choose a diagonal sequence of outer boxes for a growing source/observation family, as in the inherited source-cluster note.

No existence or uniqueness theorem for an infinite marked-current component law is silently invoked. If a finite hidden-partition extension is desired at fixed source and \(I\), record only the partition of the finite relevant sites together with membership in the marked component. That record has finitely many possible values, so a subsequence of outer free boxes has a limit. Its coloring marginal is the actual limiting source output by CC23. Every such subsequential finite partition extension inherits the inequalities above. No claim identifies different subsequential global current geometries.

For a compact-source family with an independently established admissible signal floor \(A_R\ge a_*>0\), KC15 gives a positive fixed-\(s\) marked-bridge probability, while KC12 bounds the both-marked cycle probability by a constant times \(s^2A_R\). The signal floor itself is not proved here. These statements hold as well on a fixed deterministic MC separated mask, with its admissible allocation, or conditional on a mask selected independently of the spins.

The actual posterior even-response bound remains open. The new paid step is the source-sensitive \(K\)-cost path/cycle geometry; the unpaid step is a normalization-preserving comparison of KC18 with those source-connected events.

