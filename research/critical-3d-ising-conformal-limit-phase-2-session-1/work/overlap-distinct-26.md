# Four observed sites: paid path terms and a six-distinct-source remainder

Twenty-seventh exploration batch for phase-2-session-1. Date: 2026-10-31 (Asia/Shanghai). Starting remote main: d1e25d579a822913b0a8e4f9221e7c42dd119034; preceding own batch: dd15808b4f67f67dffdb8ea0bb2d49b7379f0ee0. The repository guide and complete unit ENTRY.md were read. This is an author exploration derivation, without an independent audit or a literature-priority claim.

## Outcome

The actual four-distinct overlap source coefficient splits into a nonnegative, universally paid sum of source-weighted paths and a single-replica fourth-Ursell response. Within the latter response, every source pair touching one of the four observed sites is also paid. On the original critical sparse mesh its tensor norm is smaller by the factor `O(chi_R^{-1})` than the original signal's square root.

Thus the genuinely unpaid part can be confined to source pairs whose two distinct endpoints are both outside the observed quadruple: six distinct original spin sites. No source is deleted, no variance denominator is changed, and all six vacuum subtractions remain present. This does not yet bound the remaining six-distinct contribution or close the complete critical response.

## 1. Original quantities and inherited inequalities

Work first in a finite free zero-field ferromagnetic pair-Ising model. Let
\[
X=\sum_x w_x\sigma_x,\quad w_x\ge0,\quad C=EX^2>0,
\qquad g_i=EX\sigma_i,\quad h_i=g_i^2/C.
\]
Use two independent original replicas, \(q_i=\sigma_i\tau_i\), and one original allocation
\[
U=\operatorname{diag}(u_i),\quad K_{ij}=G_{ij}^2,\quad
G_{ij}=E\sigma_i\sigma_j,\quad UKU\preceq I,
\qquad A=\sum_{i\in I}u_i^2h_i^2.
\tag{DS1}
\]
The source support need not be contained in the observation set I. Set \(f=X^2/C-1\). For a four-element set \(S=\{a,b,c,d\}\subset I\), put
\[
M_S=E\sigma_a\sigma_b\sigma_c\sigma_d,\quad
W_S=G_{ab}G_{cd}+G_{ac}G_{bd}+G_{ad}G_{bc},
\]
\[
U_4(S)=M_S-W_S,\qquad L_S=-U_4(S),\qquad
D_{ij}=\operatorname{Cov}(X^2,\sigma_i\sigma_j).
\tag{DS2}
\]
The following inputs retain their usual repeated-label conventions:
\[
0\le D_{ij}\le2g_i g_j,\quad
G_{ab}G_{cd}\le M_S\le W_S,\quad
g_aG_{ab}\le g_b,
\tag{DS3}
\]
and, for any four spin marks,
\[
0\le L_{abcd}\le
2\min\{G_{ab}G_{cd},G_{ac}G_{bd},G_{ad}G_{bc}\}.
\tag{DS4}
\]
The first two inequalities in DS3 are the inherited GKS/Lebowitz source bounds. The third follows termwise from
\(G_{xa}G_{ab}\le G_{xb}\), the GKS covariance inequality with the repeated spin at a. In particular \(g_i\ge w_i\).

DS4 is the direct bound from the inherited two-current representation
\[
-U_4(a,b,c,d)
=2G_{ab}G_{cd}\,\mathbf P^{ab,cd}(a\leftrightarrow c),
\]
applied to each pairing. The source and repeated-mark convention are recorded in [overlap-source-17.md](overlap-source-17.md), EI15 and its following paragraph, adopting Aizenman--Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Lemma 3.3 and equation (3.11). We use only that previously adopted finite-volume identity, not a new monotonicity statement about its connection probability.

For four distinct observed labels define the twelve-path polynomial
\[
\Pi_S=\frac1C\sum_{\pi\in\mathfrak S_4/\mathrm{reversal}}
g_{\pi_1}g_{\pi_4}
G_{\pi_1\pi_2}G_{\pi_2\pi_3}G_{\pi_3\pi_4}.
\tag{DS5}
\]
Each unoriented Hamiltonian path on the four labeled sites occurs once. Reversal does not change its value. Let \(\mathsf U T\) mean multiplication of a four-index tensor by \(u_a u_b u_c u_d\), and let its norm below sum over ordered, pairwise distinct quadruples. For each fixed path ordering, allowing all index coincidences only enlarges its squared norm and gives exactly the paid contraction
\[
\sum_{a,b,c,d}u_a^2u_b^2u_c^2u_d^2
\frac{g_a^2g_d^2}{C^2}G_{ab}^2G_{bc}^2G_{cd}^2
=(Uh)^{\mathsf T}(UKU)^3(Uh)\le A.
\]
Consequently
\[
\boxed{\qquad \|\mathsf U\Pi\|_{\rm F}\le12\sqrt A.\qquad}
\tag{DS6}
\]
This is AP8/MP's existing open-path payment, applied to the explicit terms obtained below.

## 2. Exact cancellation of the two-point source derivatives

Define
\[
H_S=\operatorname{Cov}(X^2,\sigma_S)
-\sum_{\{i,j\}\subset S}D_{ij}G_{S\setminus\{i,j\}}.
\tag{DS7}
\]
There are six terms in the sum. Here and below \(G_{\{k,l\}}=G_{kl}\). Equivalently, H is the derivative of the single-replica fourth Ursell function under the unnormalized tilt \(e^{\lambda X^2}\), at \(\lambda=0\). Only a derivative at the original law is used; neither sign nor monotonicity of H is assumed.

Replica independence and AP5 give the actual overlap source coefficient
\[
c_S=\operatorname{cum}(f,q_a,q_b,q_c,q_d)
=\frac{M_S}{C}\operatorname{Cov}(X^2,\sigma_S)
-\frac1C\sum_{\{i,j\}\subset S}G_{S\setminus\{i,j\}}^2G_{ij}D_{ij}.
\]
Substituting DS7 yields the exact decomposition
\[
\boxed{\quad c_S=P_S+\frac{M_S}{C}H_S,\qquad
P_S=\frac1C\sum_{\{i,j\}\subset S}
D_{ij}G_{kl}(M_S-G_{ij}G_{kl}),\quad \{k,l\}=S\setminus\{i,j\}.
\quad}
\tag{DS8}
\]
This calculation performs the six actual vacuum subtractions before bounding anything. By DS3,
\[
0\le M_S-G_{ij}G_{kl}\le G_{ik}G_{jl}+G_{il}G_{jk},
\]
so each term in P becomes one of the source paths in DS5. The six endpoint pairs and their two internal orders enumerate those twelve paths exactly. Hence
\[
\boxed{\qquad0\le P_S\le2\Pi_S,
\qquad\|\mathsf U P\|_{\rm F}\le24\sqrt A.\qquad}
\tag{DS9}
\]
The disconnected vacuum trace is absent from this piece.

For clarity, the remaining H is also the explicit connected spin expression
\[
\boxed{\quad H_S=
\operatorname{cum}(X,X,\sigma_a,\sigma_b,\sigma_c,\sigma_d)
+2\sum_{i\in S}g_i
\operatorname{cum}(X,(\sigma_j)_{j\in S\setminus\{i\}}).
\quad}
\tag{DS10}
\]
To verify this, expand the six-spin moment by its even cumulant partitions. Subtracting \(C M_S\) removes the partition containing the two X slots together and no observed slot. The six terms \(D_{ij}G_{kl}\) remove both the \(2g_i g_jG_{kl}\) pair partitions and the \(\operatorname{cum}(X,X,\sigma_i,\sigma_j)G_{kl}\) partitions. The only terms left are DS10. In particular, no sign has been inferred for the six-point cumulant.

## 3. Splitting the original source pairs, without changing the source

For distinct original sites x,y, let \(\partial_{xy}\) denote the derivative in their pair coupling, evaluated in the original model; a missing edge is allowed to have original coupling zero. Since the diagonal terms of \(X^2\) are constants,
\[
H_S=2\sum_{\{x,y\}}w_xw_y\,\partial_{xy}U_4(S).
\tag{DS11}
\]
The sum is over unordered distinct source sites. Split it exactly into \(H_S^{(2)},H_S^{(1)},H_S^{(0)}\), according as the source pair has two, one, or zero endpoints in S. No summand is dropped and no model is reweighted in this decomposition.

Put
\[
\varepsilon=\max_{i\in I:g_i>0}\frac{w_i}{g_i}\in[0,1],
\tag{DS12}
\]
with ratio zero when \(g_i=0\), which also forces \(w_i=0\). The bounds below apply by continuity if some source legs vanish.

### Two source endpoints in the observed quadruple

Direct differentiation and the spin-square identities give
\[
\boxed{\quad
\partial_{ab}U_4(a,b,c,d)
=-2\left\{
G_{ab}(M_S-G_{ab}G_{cd})
+G_{bd}(G_{bc}-G_{ab}G_{ac})
+G_{ad}(G_{ac}-G_{ab}G_{bc})
\right\}\le0.
\quad}
\tag{DS13}
\]
Each bracket is nonnegative by GKS. This establishes the sign only for an edge joining two of the observed sites. It is not extended to arbitrary source edges.

After multiplying DS13 by \(w_aw_bM_S/C\), replace \(w_aw_b\) by \(\varepsilon^2g_ag_b\), use \(M_S\le W_S\), and bound \(M_S-G_{ab}G_{cd}\) by the other two pairings. The twelve resulting nonnegative monomials are all paid paths. Here is complete topology accounting; the entries display only their G factors, with the common source legs \(g_ag_b/C\) understood. Write a path such as `acdb` for its term in DS5.

| G monomial | Paid path |
| --- | --- |
| \(G_{ab}^2G_{cd}G_{ac}G_{bd}\) | acdb |
| \(G_{ab}G_{ac}^2G_{bd}^2\) | cabd |
| \(G_{ab}G_{ac}G_{bd}G_{ad}G_{bc}\) (first copy) | cbad |
| \(G_{ab}^2G_{cd}G_{ad}G_{bc}\) | adcb |
| \(G_{ab}G_{ac}G_{bd}G_{ad}G_{bc}\) (second copy) | cabd |
| \(G_{ab}G_{ad}^2G_{bc}^2\) | cbad |
| \(G_{bd}G_{bc}G_{ab}G_{cd}\) | abcd |
| \(G_{bd}^2G_{bc}G_{ac}\) | acbd |
| \(G_{bd}G_{bc}^2G_{ad}\) | adbc |
| \(G_{ad}G_{ac}G_{ab}G_{cd}\) | bacd |
| \(G_{ad}G_{ac}^2G_{bd}\) | bdac |
| \(G_{ad}^2G_{ac}G_{bc}\) | bcad |

For the first and fourth rows use \(G_{ab}^2\le1\). In every other row, move one or two source legs along an indicated excess edge using \(g_iG_{ij}\le g_j\). For example,
\(g_ag_bG_{ab}G_{ac}^2G_{bd}^2\le g_cg_dG_{ca}G_{ab}G_{bd}\).
No unoriented path in the table occurs more than twice. The factor two in DS13 therefore gives
\(w_aw_bM_S|\partial_{ab}U_4(S)|/C\le4\varepsilon^2\Pi_S\).
There are six internal source pairs and the factor two in DS11. Thus
\[
\boxed{\quad
\frac{M_S}{C}|H_S^{(2)}|\le48\varepsilon^2\Pi_S,
\qquad
\left\|\mathsf U\frac{M H^{(2)}}C\right\|_{\rm F}
\le576\varepsilon^2\sqrt A.
\quad}
\tag{DS14}
\]
In addition, \(H_S^{(2)}\le0\), by DS13.

### One source endpoint in the observed quadruple

Let \(a\in S\) and \(x\notin S\). Differentiating the three pair products in \(U_4(S)\) gives the exact identity
\[
\boxed{\quad
\partial_{ax}U_4(a,b,c,d)
=U_4(x,b,c,d)
-\sum_{b\in S\setminus\{a\}}G_{ab}
\operatorname{Cov}(\sigma_x\sigma_a,\sigma_c\sigma_d)
-G_{xa}U_4(a,b,c,d),
\quad}
\tag{DS15}
\]
where \(\{c,d\}=S\setminus\{a,b\}\) inside each summand. In deriving it, use
\(\partial_{ax}G_{ab}=G_{xb}-G_{xa}G_{ab}\)
and
\(\partial_{ax}G_{cd}=\operatorname{Cov}(\sigma_x\sigma_a,\sigma_c\sigma_d)\).
The last term in DS15 has the opposite sign from its first two terms. We use the triangle inequality, not a claimed sign for the derivative.

Fix the observed anchor a and sum the absolute value against \(w_x\), for \(x\notin S\). Each positive source leg obeys
\(\sum_{x\notin S}w_xG_{xi}\le g_i\).
After multiplication by \(w_a M_S/C\), all three types in DS15 are controlled as follows.

1. **The first four-point Ursell term.** For the term \(G_{ab}G_{cd}\) of \(W_S\), use DS4 with \(L_{xbcd}\le2G_{xc}G_{bd}\). Summing x leaves a multiple of
   \(\varepsilon g_ag_cG_{ab}G_{cd}G_{bd}/C\), the path `abdc`. For each of the other two pairings choose a different pairing in DS4 in the same manner. There are three paid monomials with coefficient two. The coarse bound for this part is \(6\varepsilon\Pi_S\).
2. **The three covariance terms.** Lebowitz gives
   \(0\le\operatorname{Cov}(\sigma_x\sigma_a,\sigma_c\sigma_d)\le G_{xc}G_{ad}+G_{xd}G_{ac}\).
   After summing x, multiplying by \(W_S\), and using \(w_a\le\varepsilon g_a\), there are eighteen monomials, each bounded by \(\varepsilon\Pi_S\). The representative type is \(g_ag_cG_{ab}G_{ad}W_S/C\). For its three pairings, use respectively
   \[
   \begin{aligned}
   g_ag_cG_{ab}^2G_{ad}G_{cd}
   &\le g_bg_cG_{ba}G_{ad}G_{dc},\\
   g_ag_cG_{ab}G_{ad}G_{ac}G_{bd}
   &\le g_dg_cG_{ca}G_{ab}G_{bd},\\
   g_ag_cG_{ab}G_{ad}^2G_{bc}
   &\le g_dg_cG_{cb}G_{ba}G_{ad}.
   \end{aligned}
   \]
   Permuting b,c,d covers all eighteen terms. This part costs at most \(18\varepsilon\Pi_S\).
3. **The last four-point Ursell term.** The x sum is at most \(g_a\). Bound \(L_S\) separately for each of the three pairings in \(W_S\), always choosing a different pairing in DS4. Their union is a four-cycle. Move one of the two source legs at a along one incident edge; the remaining three edges form a Hamiltonian path with the correct two source endpoints. There are three monomials with coefficient two, giving the coarse bound \(6\varepsilon\Pi_S\).

This accounts for every term in the actual derivative. For each anchor, the sum costs at most \(30\varepsilon\Pi_S\). There are four anchors and the factor two in DS11. Therefore
\[
\boxed{\quad
\frac{M_S}{C}|H_S^{(1)}|\le240\varepsilon\Pi_S,
\qquad
\left\|\mathsf U\frac{M H^{(1)}}C\right\|_{\rm F}
\le2880\varepsilon\sqrt A.
\quad}
\tag{DS16}
\]
The constants in DS14 and DS16 are deliberately coarse. Their size and source-support independence, and the explicit powers of \(\varepsilon\), are the relevant points.

## 4. The remaining six-distinct-source tensor

Define
\[
R_S^{(0)}=\frac{2M_S}{C}
\sum_{\substack{\{x,y\}\subset V\setminus S\\x\ne y}}
w_xw_y\,\partial_{xy}U_4(S).
\]
Here x,y,a,b,c,d are all distinct. This is an exact part of the original source insertion; it is not an independently chosen external source. Equations DS8 and DS11--DS16 give
\[
\boxed{\quad
c_S=P_S+\frac{M_S}{C}(H_S^{(1)}+H_S^{(2)})+R_S^{(0)},
\quad
\left\|\mathsf U(c-R^{(0)})\right\|_{\rm F}
\le(24+2880\varepsilon+576\varepsilon^2)\sqrt A.
\quad}
\tag{DS17}
\]
In particular, if \(\mathcal D_4\) is AC13's ordered four-distinct tensor norm,
\[
\left|\sqrt{\mathcal D_4}-\|\mathsf U R^{(0)}\|_{\rm F}\right|
\le(24+2880\varepsilon+576\varepsilon^2)\sqrt A.
\]
Thus a source-relative bound on the remaining tensor is sufficient for the four-distinct target. Conversely, the two norms differ only by an already paid multiple of \(\sqrt A\). This is more specific than replacing the whole coefficient by an uncomputed derivative: the two-point source derivative piece and every source contact have complete bounds.

The derivative in \(R^{(0)}\) still includes its exact lower-point subtractions. DS10 does not license dropping its fourth-Ursell terms or bounding the sixth cumulant before those cancellations. No estimate for \(\|\mathsf U R^{(0)}\|^2/A\) is claimed here.

## 5. Contacts disappear relatively on the original critical mesh

At each fixed R both the compact source support and the observed mesh are finite. The identities and inequalities above pass to the prescribed infinite critical free state through free finite-volume exhaustion: every derivative used is a finite covariance identity for bounded spin products, and every source sum at that R is finite. No uniform complex-field analyticity or exchange of an infinite source sum is used.

Use the unchanged compact source \(X_R=b_R\sum_x f(x/R)\sigma_x\) and the original VG/MP sparse observation mesh inside its positivity box. SG26 in [overlap-signal-13.md](overlap-signal-13.md) gives, uniformly on that box,
\[
g_{R,i}\ge c_f b_R\chi_R,
\qquad w_{R,i}\le b_R\|f\|_\infty.
\]
Its proof is the positive-row correlation sum inside the source's positivity region, with fixed-dilation comparison; the mesh only restricts the points at which it is applied. Thus
\[
\varepsilon_R\le C_f\chi_R^{-1}.
\]
VG's susceptibility lower bound has \(\chi_R\to\infty\) for all sufficiently large real R. DS14 and DS16 therefore imply
\[
\boxed{\quad
\left\|\mathsf U_R\frac{M(H^{(1)}+H^{(2)})}{C_R}\right\|_{\rm F}
\le C_f\chi_R^{-1}\sqrt{A_R},
\qquad
\left\|\mathsf U_R\frac{M(H^{(1)}+H^{(2)})}{C_R}\right\|_{\rm F}^2
\le C_f\chi_R^{-2}A_R.
\quad}
\tag{DS18}
\]
This estimate uses the same source weights and actual original correlations. It is distinct from AC12's repeated *observation-label* reduction: DS18 concerns repeated labels between an otherwise distinct observed quadruple and the two original source marks. It also differs from MP's near-geometric-label estimates; no proximity event is replaced by a squared correlation.

## Provenance and boundary

AP5/AP7/AP8 in [overlap-appell-24.md](overlap-appell-24.md) supply the exact source cumulant, source-tilt interpretation, and paid path contraction. AC13 in [overlap-appell-25.md](overlap-appell-25.md) supplies the ordered/unordered normalization of the four-distinct target. RS14 in [retained-response-25.md](retained-response-25.md) identifies its place in the complete finite-support bound. The GKS/Lebowitz and source transport inequalities used here are original-law inputs; the stronger minimum-pairing bound DS4 comes from the already adopted EI15 current identity. SG26 and VG15 supply the original critical source-leg estimates, whose needed proof and range were read.

The new content is the cancellation DS8--DS10, the actual source-contact derivative identities DS13 and DS15, their complete path payments DS14 and DS16, and the six-distinct residual and critical refinement DS17--DS18. The source-Ursell identity and path reduction were developed jointly with the root contributor. There was no numerical example scan or independent audit of unchanged results.

The remaining six-distinct source tensor is a concrete current/cancellation problem. Its payment would settle this fourth-order budget, not by itself the all-order complete critical response: [overlap-support-26.md](overlap-support-26.md) separately investigates the cost of summing genuinely distinct supports. The critical signal floor, full response, fixed pure-power normalization, all-real-spacing field convergence, all Schwartz mixed moments, complete OS property and Möbius/SCT covariance remain open.
