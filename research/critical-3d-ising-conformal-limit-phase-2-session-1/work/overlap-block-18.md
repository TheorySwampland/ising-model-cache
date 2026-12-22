# Full-overlap source response on arbitrary-depth trees of two-terminal blocks

Nineteenth exploration batch for phase-2-session-1. Baseline: TheorySwampland/ising-model-cache at c2dee357a8aec69ab20467a588e44bd14622b964; own preceding batch ab8d2bbfa87bde96c8da181ec60da16875abf0a5. Author theorem development without an independent review. The unit ENTRY.md was reread in full. The unchanged FT and CY proofs were not audited again.

This note pays a two-terminal transport mechanism with a constant independent of the number and depth of the blocks. The source is supported on the vertices of a backbone forest, while every block-interior overlap remains observed. The original model may contain arbitrarily many cycles inside its two-terminal blocks. The result transports the pairwise source kernel and the complete rooted certificate to every backbone vertex, rather than iterating a scalar gluing bound.

## 1. Graph class and main statements

Let \(\mathcal T=(V_0,E_0)\) be a finite backbone forest. Replace each backbone edge \(e=(u_e,v_e)\) by a finite zero-field ferromagnetic Ising block \(H_e\) with two distinct terminals \(u_e,v_e\). Block interiors are disjoint, contain no other backbone vertices, and have no edges to other blocks. Blocks meet only at their indicated backbone vertices. Finite ferromagnetic decorations attached at just one backbone vertex are also allowed.

All couplings are finite and nonnegative. The original source is

\[
X=\sum_{x\in V_0}w_x\sigma_x,\qquad w_x\geq0,\qquad C=EX^2>0.
\tag{BT1}
\]

Every non-backbone source weight is zero. All expectations below use the original full graph and two independent original replicas unless explicitly identified as a local block expectation. In particular, \(q\) records the overlaps at every vertex, including all block interiors.

For the standalone unforced block \(H_e\), define its endpoint correlation and actual overlap transfer

\[
\theta_e=E_e[\sigma_{u_e}\sigma_{v_e}],\qquad
b_e(q_e)=E_e[\sigma_{u_e}\sigma_{v_e}\mid q_e].
\tag{BT2}
\]

The relevant second-moment parameter is

\[
\widehat\theta_e=
\begin{cases}
E_e[b_e^2]/\theta_e,&\theta_e>0,\\
0,&\theta_e=0.
\end{cases}
\tag{BT3}
\]

For positive \(\theta_e\), put

\[
L_e=
\frac{(1+\widehat\theta_e)(1-\theta_e)}
     {(1-\widehat\theta_e)(1+\theta_e)},\qquad
L=\max\{1,\sup_e L_e\},
\tag{BT4}
\]

with zero-\(\theta_e\) edges contributing one. The finite blocks considered below have \(\widehat\theta_e<1\).

Write

\[
F=-\tfrac12\kappa_4(X)=C^2\delta,\qquad
N=E\left(E[XX'\mid q]\right)^2=C^2Er^2.
\]

### Theorem BT-A

For the graph and source above,

\[
\boxed{\quad N\leq LF.\quad}
\tag{BT5}
\]

Moreover, the pairwise kernel comparison underlying BT5 holds on every set of backbone marks. Consequently, at every backbone vertex \(u\), the complete rooted certificate is

\[
\begin{gathered}
A_u=E[X\sigma_u\mid q],\quad
\alpha_u=EX\sigma_u,\quad
T_u=-\kappa_4(X,X,X,\sigma_u),\\
d_u=q_uE[XX'\mid q],\quad k_u=E[d_uA_u],\\[2mm]
\boxed{\quad
0\leq k_u\leq \tfrac L2 T_u,\qquad
(\operatorname{Var}A_u)^2
\leq (EA_u^2)^2
\leq \frac{[L+\sqrt{L(L-1)}]^2}{2}\,\alpha_uT_u.
\quad}
\end{gathered}
\tag{BT6}
\]

These constants do not depend on the depth or number of blocks.

A directly checkable block hypothesis gives a uniform bound. Suppose each block has at least one terminal at which its internal incident coupling mass is at most \(B\):

\[
\min\left\{
\sum_{\substack{f\in E(H_e)\\f\ni u_e}}J_f,\
\sum_{\substack{f\in E(H_e)\\f\ni v_e}}J_f
\right\}\leq B.
\tag{BT7}
\]

Then

\[
\boxed{\quad L\leq e^{4B}.\quad}
\tag{BT8}
\]

The total coupling mass, size, and cycle rank inside a block are unrestricted. If all block couplings are at most \(J_*\) and one terminal has block degree at most \(\Delta\), one may take \(B=\Delta J_*\). For simple cycle blocks, \(B=2J_*\) gives \(L\leq e^{8J_*}\).

A global conditional norm is also controlled:

\[
\boxed{\quad
\mathcal B:=\max_{x}E\left(E[X\sigma_x\mid q]\right)^4
\leq3N\leq3LF.
\quad}
\tag{BT9}
\]

This includes interior vertices. It supplies the EI17 starting norm and permits additional couplings of bounded total mass, as stated in Section 8.

## 2. The exact product of relative block records

Root each backbone component and orient each block edge away from that root. In the original one-replica law, condition the upstream terminal \(u_e\) of a block to have spin \(+1\), and sample its relative configuration
\((\sigma_x\sigma_{u_e})_{x\in H_e}\). These block configurations are independent as \(e\) varies, and independent of the fair backbone root spin. The endpoint sampled in one block becomes the root spin for its descendant blocks.

This is the exact original law. Indeed, after fixing a terminal spin, the partition contribution of any attached zero-field block does not depend on its sign, by spin-flip symmetry. Successively factoring the block tree therefore gives the described independent relative configurations. In particular, integrating out block interiors makes the original backbone marginal a free Ising forest with endpoint correlations \(\theta_e\). This statement concerns the marginal of the original source variables; no output data is discarded.

For two original replicas, define a block's relative overlap record by

\[
\zeta_e=(q_xq_{u_e})_{x\in H_e},\qquad
\xi_e=q_{u_e}q_{v_e}.
\]

The \(\zeta_e\)'s are independent and independent of the fair overlap at each backbone root. They, together with the root overlaps, determine the full overlap configuration on the two-terminal block tree. One-terminal decorations contribute independent analogous relative records.

The local transfer \(b_e\) is invariant under a global flip of the block overlaps, so it is a function of \(\zeta_e\). Its exact properties are

\[
0\leq b_e\leq1,\qquad \xi_e b_e=b_e,\qquad
E b_e=\theta_e,\qquad E\xi_e=\theta_e^2.
\tag{BT10}
\]

The first two follow because, conditionally on the overlap, the first replica is a zero-field ferromagnet on the equal-overlap domains, with the original block couplings doubled. Different-overlap terminals have zero conditional correlation. The two expectations are, respectively, conditional expectation and original replica independence.

For backbone vertices \(i,j\), the same independent relative configurations give

\[
\boxed{\quad
G_{ij}=\prod_{e\in[i,j]}\theta_e,\qquad
B_{ij}(q):=E[\sigma_i\sigma_j\mid q]
=\prod_{e\in[i,j]}b_e(\zeta_e).
\quad}
\tag{BT11}
\]

Thus every interior overlap record is still present in the random factor \(b_e\). Replacing it by its mean would give a different conditional source and is not done.

If \(\theta_e=0\), nonnegativity and \(Eb_e=0\) imply \(b_e=0\) almost surely. Such edges may be removed from the effective backbone. The formulas hold componentwise, with zero cross-component correlations. In a finite ferromagnet, zero endpoint correlation means that no positive-coupling path connects the terminals; the corresponding zero-source block pieces do not introduce a hidden connection.

One-terminal decorations do not change BT11. Their partition factors, even at fixed overlap record, are independent of the sign of their single boundary spin. Their relative overlap records contain no further information about the backbone source once the terminal overlap is given.

## 3. A uniform local cap and the effective path parameters

Jensen's inequality and BT10 imply

\[
\theta_e^2\leq E b_e^2\leq\theta_e,
\qquad \theta_e\leq\widehat\theta_e\leq1.
\]

Under BT7 the upper bound is uniformly strict. Conditional on the overlap, the block is an original induced-domain ferromagnet at couplings \(2J_f\). At a terminal \(u\) distinct from the other terminal \(v\), conditional expectation given all other spins gives

\[
\left|E[\sigma_u\mid(\sigma_x)_{x\ne u},q]\right|
\leq\tanh\left(2\sum_{\substack{f\in E(H_e)\\f\ni u}}J_f\right).
\]

Multiplication by \(\sigma_v\) and averaging therefore show

\[
0\leq b_e\leq\tanh(2B)=:\gamma<1.
\]

Consequently

\[
\theta_e\leq\widehat\theta_e
=\frac{Eb_e^2}{Eb_e}\leq\gamma.
\tag{BT12}
\]

Only the couplings inside the block at the chosen terminal enter this bound; the degree of a shared backbone vertex in the whole graph need not be bounded.

Set \(J_e^{\rm eff}=\operatorname{atanh}\theta_e\) and
\(\widehat J_e=\operatorname{atanh}\widehat\theta_e\).
They satisfy
\(0\leq J_e^{\rm eff}\leq\widehat J_e\leq2B\), so

\[
L_e=\exp\left(2(\widehat J_e-J_e^{\rm eff})\right)\leq e^{4B}.
\]

This proves the cap BT8 once the source-kernel theorem is established.

## 4. The transported pairwise Gram kernel

For backbone marks, define

\[
\rho_{ab}(q)=q_aB_{ab}(q),\qquad
\mathscr R^{ab}_{cd}=E[\rho_{ab}\rho_{cd}].
\]

Fix \(a,b\) in one positive-correlation backbone component, allow \(a=b\), and let \(P=[a,b]\). Let \(\pi(i)\) be the unique attachment of \(i\)'s backbone branch to \(P\), and put
\(H^P_{i,u}=1_{\{u=\pi(i)\}}G_{iu}\), with zero rows outside that component.

Let \(G_P^{(\theta)}\) and \(G_P^{(\widehat\theta)}\) be the path correlation matrices with the indicated successive edge correlations. Then the actual full-overlap kernel is

\[
\boxed{\quad
\mathscr R^{ab}
=G_{ab}H^P G_P^{(\widehat\theta)}(H^P)^{\mathsf T}.
\quad}
\tag{BT13}
\]

**Proof.** The density \(B_{ab}/G_{ab}\) tilts precisely the independent block records on \(P\), by the respective factors \(b_e/\theta_e\). It forces \(\xi_e=1\) there. Under this tilt the mean of \(b_e\) is exactly
\(Eb_e^2/\theta_e=\widehat\theta_e\). All off-path block records retain their original independent law.

For \(c,d\) attached at different path vertices \(u,v\), the off-path legs contribute \(Eb_e=\theta_e\); any extra factor \(\xi_e\) is removed by \(\xi_e b_e=b_e\). The marked path segment contributes \(\widehat\theta_e\). The resulting entry is

\[
G_{ab}\,G_{cu}G_{dv}\prod_{e\in[u,v]}\widehat\theta_e.
\]

If both attach at \(u\), their common off-path stem contributes \(E\xi_e=\theta_e^2\), while their two separate legs contribute \(\theta_e\). The resulting entry is \(G_{ab}G_{cu}G_{du}\). These are exactly the entries in BT13. Repeated marks, vertices on the path, and zero-length legs are included. Disconnected marks give zero. \(\square\)

The original backbone marginal is the actual free Ising tree with correlations \(\theta_e\). Hence its physical fourth-cumulant kernel has the inherited FT17 representation

\[
\frac12D^{ab}
:= -\frac12\left(\kappa_4(\sigma_c,\sigma_d,\sigma_a,\sigma_b)\right)_{c,d}
=G_{ab}H^P G_P^{(\theta)}(H^P)^{\mathsf T}.
\tag{BT14}
\]

This is an equality of original spin moments, because every mark is a backbone vertex.

The path precision formula FT19 gives the required comparison without multiplying a loss at each block. For any path and any signed vector \(z\),

\[
z^{\mathsf T}G_P(J)^{-1}z
=\frac{z_0^2+z_\ell^2}{2}
+\frac14\sum_{i=1}^{\ell}
\left[e^{-2J_i}(z_i+z_{i-1})^2+
      e^{2J_i}(z_i-z_{i-1})^2\right].
\]

Replacing \(J_i^{\rm eff}\) by \(\widehat J_i\) decreases a sum-square coefficient by at most \(L^{-1}\), increases every difference-square coefficient, and leaves the endpoint terms unchanged. Therefore
\(G_P^{(\widehat\theta)}\preceq L G_P^{(\theta)}\), and

\[
\boxed{\quad
0\preceq\mathscr R^{ab}\preceq\tfrac L2 D^{ab}.
\quad}
\tag{BT15}
\]

The maximum loss in BT4, rather than a product along the path, controls this inequality.

Contracting BT15 with \(w_aw_b\geq0\) in the marks and with \(w\) in the other coordinates proves \(N\leq LF\), exactly as in the forest source contraction. The full source-response theorem BT5 follows.

## 5. The complete rooted certificate at every backbone vertex

The same pairwise inequality proves BT6 directly, regardless of the distance from any initially chosen root. Fix a backbone vertex \(u\), let \(S_u=EA_u^2\), and contract BT15 in marks \((u,i)\) with weights \(w_i\). Testing on the signed vector \(w+z e_u\) gives, for every real \(z\),

\[
k_u+2zS_u+z^2\alpha_u
\leq L\left(T_u/2+2z\alpha_u^2+z^2\alpha_u\right).
\tag{BT16}
\]

Gram positivity also gives \(k_u\geq0\). Thus

\[
k_u\leq LT_u/2,\qquad
(S_u-L\alpha_u^2)^2
\leq(L-1)\alpha_u(LT_u/2-k_u).
\]

The inherited rooted GHS bound \(T_u\geq2\alpha_u^3\), applied to this same positive original source, yields

\[
S_u\leq
[L+\sqrt{L(L-1)}]\sqrt{\alpha_uT_u/2}.
\]

Since \(\operatorname{Var}A_u\leq S_u\), this proves BT6. If \(\alpha_u=0\), the nonnegative \(A_u\) vanishes almost surely; \(L=1\) is included by the quadratic inequality.

This is the two-terminal transport result: the rooted certificate is available at every backbone articulation vertex with one constant for the entire graph. It is not obtained by recursively applying CY26 or accumulating the central-root increment CY29.

## 6. Exact source projections for interior vertices

The source restriction in BT1 gives an exact conditional projection at any interior vertex \(x\) of a block with terminals \(u,v\). Let
\(b=B_{uv}(q_e)\), and use the block's conditional correlations for \(B_{xu},B_{xv}\). Put

\[
c_x(q_e)=\frac{B_{xu}-bB_{xv}}{1-b^2},\qquad
d_x(q_e)=\frac{B_{xv}-bB_{xu}}{1-b^2}.
\tag{BT17}
\]

All denominators are positive, uniformly under BT7. In the conditional zero-field block, spin-flip symmetry implies that
\(E[\sigma_x\mid\sigma_u,\sigma_v,q_e]\) is of the form
\(c_x\sigma_u+d_x\sigma_v\); solving its two covariance equations gives BT17. Conditional GKS gives the nonnegative numerators, and the conditional mean under aligned positive terminal pins gives

\[
c_x\geq0,\qquad d_x\geq0,\qquad c_x+d_x\leq1.
\tag{BT18}
\]

The source \(X\) is measurable with respect to the backbone spins. Conditioning first on all those spins and the full original overlap therefore gives

\[
\boxed{\quad
a_x(q):=E[X\sigma_x\mid q]
=c_x(q_e)a_u(q)+d_x(q_e)a_v(q).
\quad}
\tag{BT19}
\]

No independence between the coefficients and the terminal source quantities is assumed.

There is an identical unconditional projection. Replace \(B\) in BT17 by the original block correlation \(G\) and \(b\) by \(\theta_e\), obtaining nonnegative \(c_x^0,d_x^0\) with sum at most one. Then

\[
EX\sigma_x=c_x^0\,EX\sigma_u+d_x^0\,EX\sigma_v.
\tag{BT20}
\]

Thus interior source-to-spin correlations used in the actual allocation signal are still computed from the same original source.

For a one-terminal decoration, the formulas reduce to
\(a_x=B_{xu}^{\rm dec}(q)a_u\) and
\(EX\sigma_x=G_{xu}^{\rm dec}\,EX\sigma_u\),
with coefficients in \([0,1]\). No incident-mass bound on such a decoration is needed for these statements.

## 7. The auxiliary fourth norm with the full output retained

At every backbone root \(o\),

\[
\boxed{\quad E[a_o(q)^4]\leq\tfrac32 N.\quad}
\tag{BT21}
\]

The proof is the three-pairing argument of EI19, now applied to independent block records. Fix four backbone source marks, allowing repetitions, and orient the backbone edges away from \(o\). If \(h_e\) marks lie beyond an edge, its factor in
\(E[B_{oa}B_{ob}B_{oc}B_{od}]\) is \(E b_e^{h_e}\), or one when \(h_e=0\).

For a pairing coefficient \(E[\rho_{ab}\rho_{cd}]\), a one-versus-three edge split contributes \(\theta_e\). A two-versus-two split contributes \(Eb_e^2\) if both pairs cross and \(\theta_e^2\) if they stay on their respective sides. An edge outside the source-spanned subtree contributes one. These claims use exactly BT10 and independence of the relative block records.

Two of the three pairings cross every two-versus-two split of four marked labels on a tree; such splits cannot be incompatible. For either crossing pairing, its edge factor dominates the rooted fourth-moment factor: equality holds at \(h_e=1,2\), while \(Eb_e^3\leq Eb_e=\theta_e\) and \(Eb_e^4\leq1\). All factors are nonnegative. Summing the three pairings, then contracting with the nonnegative source weights, proves BT21. Source components outside \(o\)'s backbone component contribute nothing to \(a_o\), while \(N\) is the sum of the independent centered component responses.

For an interior vertex, BT18–BT19 and convexity of the fourth power give pointwise

\[
a_x^4\leq c_xa_u^4+d_xa_v^4\leq a_u^4+a_v^4.
\]

Using BT21 yields \(Ea_x^4\leq3N\). One-terminal decorations give the smaller bound \(Ea_x^4\leq(3/2)N\). This proves BT9 over every vertex of the original graph.

## 8. Bounded additional cross coupling mass

The original two-norm insertion recurrence EI17 applies to any finite ferromagnetic starting graph. Starting here from

\[
N/F\leq L,\qquad \mathcal B/F\leq3L,
\]

add coupling increments \(j_1,\ldots,j_m\geq0\), with
\(S=\sum_\ell j_\ell\),
\(k_\ell=\tanh(2j_\ell)\), and
\(P_\ell=\prod_{i\leq\ell}(1+2k_i)^2\), \(P_0=1\).
For the final original law, it gives

\[
\boxed{
R_{\rm final}\leq
L e^{2S}\left[1+2\sqrt3
 \sum_{\ell=1}^m k_\ell P_{\ell-1}\right]^2
\delta_{\rm final}.
}
\tag{BT22}
\]

This retains \(L\) exactly when \(S=0\). Since
\(\sum_\ell k_\ell P_{\ell-1}\leq(P_m-1)/4\),
\(P_m\leq e^{8S}\), and \(\sqrt3/2<1\),

\[
\boxed{\quad R_{\rm final}\leq L e^{18S}\delta_{\rm final}
\leq e^{4B+18S}\delta_{\rm final}.\quad}
\tag{BT23}
\]

The source weights remain those in BT1, while all source variances, cumulants, and overlap conditional expectations after insertion use the final law. This adds a genuine extension beyond the exact block-tree geometry, with bounded total added coupling mass rather than a factor for every original block.

## 9. Physical consequences and exact limitations

For the unmodified block tree,

\[
\operatorname{Var}m\leq(L-1)\delta,\qquad
\mathcal I_{\rm full}=E(r^2/m)\leq\sqrt{L\delta}.
\tag{BT24}
\]

The latter uses \(|r|\leq m\). Every source-label observation channel generated from the full original overlap has information no larger than \(\mathcal I_{\rm full}\).

The exact original odd projection also gives \(Er^2\geq\mathcal A_I\) for any finite observation set \(I\) in the whole graph, including interior vertices. Therefore

\[
\boxed{\quad \delta\geq\mathcal A_I/L.\quad}
\tag{BT25}
\]

The same statements hold after additional couplings with the corresponding constant in BT22 or BT23 and the final model's signal. No whole-spin covariance bound or bounded source support size is assumed.

The restriction that the source is supported on backbone vertices is essential to the present proof. It makes the original source moments exactly those of the backbone marginal and gives BT19 with no source residual. Positive sources on block interiors require additional conditional source terms and are not covered merely by integrating out those spins.

The companion [overlap-decoration-18.md](overlap-decoration-18.md) is the manuscript for the root contributor's extension to distributed source-bearing rooted blocks attached at backbone vertices. Those pendant source blocks are distinct from the two-terminal transmission blocks: that extension does not assert arbitrary positive sources inside transmission-block interiors. The complete BT proof here is retained as its transport input.

Likewise, a cycle containing three or more distinct attachment vertices is not a two-terminal edge block in this theorem. Its relative record does not produce one scalar independent transfer along a backbone edge. The result does cover arbitrary-depth chains and branching trees of two-terminal cycles, as well as arbitrarily cyclic two-terminal blocks satisfying the terminal-mass bound. One-terminal source-free decorations are harmless. It does not prove a theorem for general source-bearing cactus graphs or for the prescribed critical cubic lattice.

All results are stated for finite graphs, with constants uniform in block number, depth, and size under the displayed bounds. No new scaling-limit or infinite-volume exchange is asserted.

## 10. Provenance and joint development

The actual source identities and source-label interpretation remain the frozen GA, query-bridge, and CC inputs. The original forest fourth-cumulant Gram formula is FT17, inherited there from Section 4 of the frozen fourth-cumulant matrix manuscript. The path precision identity is FT19. Their unchanged proofs were not independently audited.

The new ingredient is the exact independent product of relative two-terminal block records, with random transfer \(b_e\) and effective second-moment parameter \(Eb_e^2/Eb_e\). This transports the full-output pairwise Gram kernel, not just the original spin marginal. The resulting arbitrary-depth comparison and rooted certificates are derived above.

The terminal incident-mass cap was also proposed independently by the root contributor during discussion; this is overlapping theorem development, not an independent review. The companion EI19 three-pairing method is generalized in Section 7 using the actual block records. The exact EI17 recurrence from overlap-source-17.md is used only after the full initial norm BT9 has been paid. No numerical example search, parameter scan, new public theorem, or literature-priority claim is used.

