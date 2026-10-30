# Full Gaussian observation of arbitrary one-port cyclic decorations

Twenty-fifth exploration batch for phase-2-session-1. Date: 2026-10-29 (UTC). Starting remote main: `0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12`; preceding own batch: `0b0279a3e709174b94e363dde490f7096df736fb`. The repository guide and unit ENTRY.md were read in full. These are author exploration derivations, without an independent audit or a claim of literature priority.

## Outcome

There is a complete original-source Gaussian window on a forest decorated at every vertex by an arbitrary finite one-terminal ferromagnetic graph. Every original coordinate can be observed at strictly positive Gaussian strength. The number, depth, sizes, internal coupling masses, and internal cycle counts of the decorations do not enter the window. Two explicit costs remain: an upper bound on the forest-edge couplings, and a lower bound on the source-weighted correlation with each decoration's attachment vertex.

The posterior payment is new: a local squared-strength budget transfers an all-field overlap covariance bound through arbitrary one-port attachments. It does not charge a multiplicative factor at successive depths. A positive-source relocation inequality, together with the already proved BD physical source projection, pays the full even variance. FC supplies the forest allocation and QP converts those payments into an actual finite-time response.

## 1. Original graph, source, and observation

Let \(F=(U,E_F)\) be a finite free zero-field ferromagnetic forest. At every \(v\in U\), attach a finite free zero-field ferromagnetic graph \(H_v\) which meets the forest only at its root \(v\). The sets \(H_v\setminus\{v\}\) are disjoint and there are no edges between them. A singleton attachment is allowed. Multiple graphs attached at the same root may be regarded as a single \(H_v\).

All original couplings are finite and nonnegative. The forest edges satisfy \(J_e\le J_*<\infty\); no upper bound is imposed on couplings inside \(H_v\). Write \(\mathcal V=\bigcup_vH_v\). Fix the complete original positive source
\[
X=\sum_{v\in U}X_v,\qquad
X_v=\sum_{x\in H_v}w_x\sigma_x,\qquad w_x\ge0,
\qquad C_X=EX^2>0.
\tag{OP1}
\]
Each root weight belongs to its own attachment exactly once. Define its source mass and its actual projected weight by
\[
s_v=\sum_{x\in H_v}w_x,\qquad
z_v=E[X_v\sigma_v]=\sum_{x\in H_v}w_xG_{xv},
\qquad
W=\sum_vs_v\sigma_v,\quad Z=\sum_vz_v\sigma_v.
\tag{OP2}
\]
The marginal on \(U\) is exactly the original forest law, and \(Z=E[X\mid\sigma_U]\). The source \(W\) moves every original weight to its attachment vertex without changing the weight. Both are auxiliary sources; the final experiment keeps \(X\) and \(C_X\).

For two independent original replicas put \(q_x=\sigma_x\tau_x\). The actual coordinatewise Gaussian experiment is
\[
Y_x(t)=\sqrt t\,u_xq_x+N_x,\qquad x\in\mathcal V,
\qquad N\sim N(0,I),
\tag{OP3}
\]
with independent noise. The original signal and responses are
\[
h_x^X=\frac{(EX\sigma_x)^2}{C_X},\qquad
A_X=\sum_{x\in\mathcal V}u_x^2(h_x^X)^2,
\]
\[
V_X(t)=\operatorname{Var}(E[X^2/C_X\mid Y(t)]),\qquad
\Delta_X^{\rm G}(t)=E(E[XX'/C_X\mid Y(t)])^2-V_X(t).
\tag{OP4}
\]
Every covariance and conditional expectation here uses the complete original graph.

## 2. A posterior covariance budget survives arbitrary one-port attachments

The following transfer is more general than the forest application. Suppose a core overlap law on \(q_U\) and an allocation \(b_v\ge0\) obey
\[
\operatorname{Cov}_{\ell}(D_bq_U)\preceq I
\quad\hbox{for every finite real field }\ell\hbox{ on }U.
\tag{OP5}
\]
For an Ising core, the zero-field case gives \(b_v^2\le1\). Assume the attached relative-spin configurations are independent of the core and of each other, as is exactly the case for the one-port zero-field attachments above.

Choose nonnegative local numbers \(\gamma_{v,x}\), including the root, with
\[
\gamma_{v,v}^2+2\sum_{x\in H_v\setminus\{v\}}\gamma_{v,x}^2\le1,
\qquad u_x=b_v\gamma_{v,x}\quad(x\in H_v).
\tag{OP6}
\]
Then the full original overlap law satisfies
\[
\boxed{\quad
\operatorname{Cov}_{h}(D_uq_{\mathcal V})\preceq I
\quad\text{for every finite real field }h\text{ on }\mathcal V.
\quad}
\tag{OP7}
\]

### Proof of the transfer

In each replica, write \(\sigma_x=\sigma_v\varepsilon_{v,x}\), with \(\varepsilon_{v,v}=1\). Zero-field spin-flip symmetry makes the relative configurations \(\varepsilon_v\) independent across attachments and independent of the entire core. This is the inherited BD5 articulation disintegration. Thus, under the original two-replica law,
\[
\xi_{v,x}=q_xq_v=\varepsilon_{v,x}\varepsilon'_{v,x}
\]
are independent attachment records, independent of \(q_U\).

After adding arbitrary overlap fields, integrate the interior of each attachment. Its contribution is a strictly positive function of the single variable \(q_v\), hence a constant times \(\exp(\ell_vq_v)\). The core posterior is therefore its original core law with additional fields only. Conditional on \(q_U\), the attachment interiors remain independent. No effective edge coupling is introduced or changed by this integration.

Fix a real test vector \(a=(a_x)_{x\in\mathcal V}\), and put \(L_a=\sum_xa_xu_xq_x\). At the current posterior, each interior conditional mean has the exact binary form
\[
E_h[q_x\mid q_U]=c_x+d_xq_v,
\qquad |d_x|\le1,
\qquad x\in H_v\setminus\{v\}.
\]
Define \(r_v^2=\sum_{x\ne v}\gamma_{v,x}^2\). The conditional covariance matrix of the weighted interior vector \((\gamma_{v,x}q_x)_{x\ne v}\) is positive semidefinite and has trace at most \(r_v^2\). Consequently
\[
E_h\operatorname{Var}_h(L_a\mid q_U)
\le\sum_v b_v^2r_v^2\sum_{x\in H_v\setminus\{v\}}a_x^2
\le\sum_v r_v^2\sum_{x\in H_v\setminus\{v\}}a_x^2.
\tag{OP8}
\]
The centered conditional mean of \(L_a\) is a linear combination of \(D_bq_U\), with coefficients
\[
c_v^{\rm lin}=\gamma_{v,v}a_v+
\sum_{x\in H_v\setminus\{v\}}\gamma_{v,x}d_xa_x.
\]
By OP5 and Cauchy--Schwarz,
\[
\operatorname{Var}_h(E_h[L_a\mid q_U])
\le\sum_v(c_v^{\rm lin})^2
\le\sum_v(\gamma_{v,v}^2+r_v^2)\sum_{x\in H_v}a_x^2.
\tag{OP9}
\]
Adding OP8 and OP9, and using OP6, gives \(\operatorname{Var}_hL_a\le\sum_xa_x^2\). This proves OP7. The proof uses no bound on attachment size, local degree, internal coupling mass, or field magnitude.

For a forest core, let \(K^0_{vw}=(G^0_{vw})^2\). The inherited FC6--FC14 theorem states that every original core allocation \(D_bK^0D_b\preceq I\) satisfies OP5. Its proof uses the actual pair-Ising forest overlap marginal and its all-field covariance bound. The zero-field case of OP7 also proves the full original admissibility \(D_u(G\circ G)D_u\preceq I\); it is not separately assumed for the enlarged graph.

One convenient local choice with a fixed positive root share is
\[
\gamma_{v,v}=2^{-1/2},\qquad
\gamma_{v,x}=\frac1{2\sqrt{|H_v|-1}}\quad(x\ne v)
\tag{OP10}
\]
when \(|H_v|>1\), and \(\gamma_{v,v}=2^{-1/2}\) for a singleton. Every local coordinate then has positive strength whenever \(b_v>0\). Large attachments use smaller individual interior strengths, while their root share remains fixed.

## 3. A complete-record source relocation bound

For any original positive source \(Y\), let
\[
F_Y=-\tfrac12\kappa_4(Y),\quad
N_Y=E(E[YY'\mid q])^2,\quad M_Y=E[Y^2\mid q].
\]
The complete-overlap identity is \(N_Y-F_Y=\operatorname{Var}M_Y\). Here the record for \(X\) is the full \(q_{\mathcal V}\), and the record for \(W\) is \(q_U\).

For a free zero-field graph \(H\), define its four-mark coefficient
\[
\mathscr R_H(a,b;c,d)=E_H[\rho_{ab}\rho_{cd}],
\qquad
\rho_{ab}=E_H[\sigma_a\tau_b\mid q]
=q_aE_H[\sigma_a\sigma_b\mid q].
\]
The already proved UM12 gives \(\mathscr R_H\ge0\), including repeated marks; also \(|\rho_{ab}|\le1\), so \(\mathscr R_H\le1\).

Let \(\pi(x)=v\) for \(x\in H_v\). For a mark \(a\), put \(a^{(v)}=a\) if \(a\in H_v\), and \(a^{(v)}=v\) otherwise. Conditional correlation factorization at each articulation, followed by independence of the relative records, gives the exact coefficient identity
\[
\mathscr R_{\mathcal V}(a,b;c,d)
=\mathscr R_F(\pi a,\pi b;\pi c,\pi d)
\prod_{v\in U}
\mathscr R_{H_v}(a^{(v)},b^{(v)};c^{(v)},d^{(v)}).
\tag{OP11}
\]
Only attachments carrying at least one of the four marks can contribute a nontrivial factor.

For clarity, a pair of marks in different attachments contributes the core conditional correlation times the two local root-to-mark conditional correlations. If both marks lie in the same attachment, the core pair is the repeated root and contributes \(q_v\); the remaining factor is the actual local pair response relative to that root. Thus each local factor in the product of two pair responses is precisely the free-block four-mark coefficient with every outside mark replaced by its root. This includes local configurations with negative individual pair responses: their averaged product is nonnegative by UM12. The complete local records have not been discarded.

Every factor on the right of OP11 lies in \([0,1]\), and the core coefficient is nonnegative. Summing against the unchanged nonnegative source weights proves
\[
\boxed{\quad N_X\le N_W.\quad}
\tag{OP12}
\]
This is a source relocation inequality for the complete original overlap. It is not an inequality obtained by conditioning on fewer overlaps. Its factorization uses the same articulation mechanism already present in BD5 and the full-record marked products of BI.

The inherited physical source projection is
\[
F_X\ge F_Z.
\tag{OP13}
\]
In the present geometry it is exactly BD7--BD8. To recall its payment, let \(Y_v=\sigma_vX_v\) under the positively pinned attachment. Then the \(Y_v\)'s are independent of the core, \(EY_v=z_v\), and pinned GHS gives \(\kappa_3(Y_v)\le0\). The total-cumulant identity is
\[
F_X=F_Z+\sum_v(F_{X_v}-z_v^4)
-2\sum_v(E[Z\sigma_v]-z_v)\kappa_3(Y_v).
\]
Both displayed additions are nonnegative: the one-root physical inequality gives \(F_{X_v}\ge z_v^4\), and original GKS gives \(E[Z\sigma_v]\ge z_v\). This is an inherited projection proof, not a new monotonicity claim for general coupling changes.

Assume the source-weighted attachment correlation floor
\[
z_v\ge g_0s_v\quad(v\in U),\qquad 0<g_0\le1.
\tag{OP14}
\]
Only attachments with \(s_v>0\) impose a restriction. A sufficient condition is \(G_{xv}\ge g_0\) at every positively weighted site, but OP14 is weaker: only the weighted average is required. Repeated-label Lebowitz coefficient positivity gives \(F_Z\ge g_0^4F_W\). The full positive-source forest estimate FT gives \(N_W\le LF_W\), with \(L=e^{2J_*}\). Consequently
\[
\boxed{\quad
\operatorname{Var}M_X=N_X-F_X
\le(L-g_0^4)F_W.
\quad}
\tag{OP15}
\]
No per-attachment scalar or mixed response certificate, and no upper internal-coupling bound, has been assumed.

## 4. An allocation with positive strength at every original coordinate

Let \(C_W=EW^2\) and \(h_v^W=(EW\sigma_v)^2/C_W\). The inherited FC19--FC25 forest theorem gives an original maximizing allocation \(b^*\), satisfying
\[
A_W^*=\sum_v(b_v^*)^2(h_v^W)^2,
\qquad
\frac{F_W}{C_W^2}\le A_W^*,
\qquad D_{b^*}K^0D_{b^*}\preceq I.
\tag{OP16}
\]
This reverse comparison concerns the auxiliary positive forest source \(W\), not a hypothetical reverse inequality for arbitrary original Ising sources.

To make every coordinate genuinely observed, put \(n=|U|\) and
\[
b_v^2=\frac12\left((b_v^*)^2+\frac1n\right).
\tag{OP17}
\]
The constant allocation \(n^{-1/2}\) is admissible because \(\|K^0\|_{\rm op}\le\operatorname{tr}K^0=n\). Admissibility is convex in squared strengths: it is equivalent to
\((K^0)^{1/2}\operatorname{diag}(b^2)(K^0)^{1/2}\preceq I\). Thus OP17 is admissible, is strictly positive everywhere, and retains at least \(A_W^*/2\).

Use OP10 and set \(u_x=b_v\gamma_{v,x}\). OP7 proves its actual all-field full covariance budget. At each core vertex,
\[
EX\sigma_v=EZ\sigma_v\ge g_0EW\sigma_v.
\]
Keeping the original denominator and using only the root coordinates in the nonnegative signal sum gives
\[
\boxed{\quad
A_X\ge\frac{g_0^4}{4}\frac{C_W^2}{C_X^2}A_W^*.
\quad}
\tag{OP18}
\]
There is also \(C_X\le C_W\): within one attachment use \(G_{xy}\le1\); between two attachments use the exact factorization \(G_{xy}=G_{xv}G^0_{vw}G_{wy}\le G^0_{vw}\). Therefore \(A_X\ge(g_0^4/4)A_W^*\).

Combining OP15--OP18 proves the paid same-source full-record estimate
\[
\boxed{\quad
\operatorname{Var}(M_X/C_X)\le B_{\rm one} A_X,
\qquad
B_{\rm one}=4\left(\frac{e^{2J_*}}{g_0^4}-1\right).
\quad}
\tag{OP19}
\]
Every original coordinate has strictly positive \(u_x\). No lower bound uniform in graph size is claimed for each individual strength. If zero strengths are allowed, use \(b=b^*\) directly and replace the factor four in OP19 by two. The local posterior transfer itself, OP6--OP9, applies to any core allocation satisfying OP5.

## 5. Complete actual Gaussian response

The original overlap law is centrally symmetric and \(M_X(q)/C_X\) is even. OP7 is precisely the actual conditional covariance hypothesis of QP1, for every output of OP3. OP19 is its source-variance payment. The inherited QP10--QP12 Gaussian parity theorem, with \(c_*=e^2-e\), therefore gives
\[
\boxed{\quad
V_X(t)\le c_*B_{\rm one}\,t^2e^{-2t}A_X,
\qquad0\le t\le1.
\quad}
\tag{OP20}
\]
Separately, the unchanged coordinatewise Gaussian odd projection is \(E(E[XX'/C_X\mid Y(t)])^2\ge tA_X/(1+t)\). The inherited physical Gaussian interface consequently yields
\[
\boxed{\quad
\delta_X\ge\Delta_X^{\rm G}(t)
\ge\left[\frac{t}{1+t}-c_*B_{\rm one}t^2e^{-2t}\right]A_X
\ge\frac14tA_X,
\quad
0<t\le t_{\rm one}:=\frac1{1+4c_*B_{\rm one}}.
\quad}
\tag{OP21}
\]
This is the complete posterior response at a fixed positive observation time, with all original interior source terms present and every original coordinate observed. It is not merely a polynomial predictor bound.

### A fixed-coupling growing family with source in every decoration

Fix one finite connected rooted ferromagnet \(H\) and a nonzero positive source on its interior, with a positive-coupling path from the root to at least one weighted vertex. Write \(s\) for its total source mass and \(z\) for its root covariance; then \(g_0=z/s>0\). A source positive at every interior vertex is allowed.

Attach a copy of \(H\), with this source, at every vertex of a depth-\(R\) \(b\)-ary tree. Give every tree edge a fixed correlation \(\theta\in(0,1)\), with \(b\theta^2>1\). The relocated source is \(W_R=s\sum_{v\in U_R}\sigma_v\). Put
\[
D=\frac{(b-1)\theta^2}{b\theta^2-1}>1.
\]
The level magnetization \(L_\ell=\sum_{|v|=\ell}\sigma_v\) has
\(EL_\ell\sigma_o=(b\theta)^\ell\) and
\(\operatorname{Var}L_\ell\le D(b\theta)^{2\ell}\). The latter follows from the exact leaf covariance row sum
\(1+(b-1)\theta^2\sum_{j=0}^{\ell-1}(b\theta^2)^j\). Cauchy--Schwarz across levels gives
\(C_{W_R}\le D(EW_R\sigma_o)^2\).

The root-only admissible forest allocation is used solely to lower-bound the full optimum: \(A_{W_R}^*\ge D^{-2}\). The actual experiment still uses the strictly positive full allocation OP17 and OP10. Hence
\[
\boxed{\quad
A_{X_R}\ge\frac{g_0^4}{4D^2},\qquad
\Delta_{X_R}^{\rm G}(t)\ge\frac{t g_0^4}{16D^2}
\quad(0<t\le t_{\rm one}),
\quad R\ge1.
\quad}
\tag{OP22}
\]
The original spin covariance has an unbounded operator norm, already on the backbone leaves, whose row sum grows as \((b\theta^2)^R\). All local couplings and the maximum degree can remain fixed. This is an unbounded number of genuinely source-bearing cyclic pieces distributed over a growing forest, rather than a fixed common-root star.

There is, however, a nonvanishing individual root factor: \(h_o^{X_R}\ge g_0^2/D\). This family is not the diffuse compact-source critical cubic regime, and the single-root physical mechanism is already available. OP22 records the additional full-record finite-time response consequence, not a new critical signal mechanism.

## 6. Scope and relation to the earlier attachment results

BD already treated distributed rooted source attachments and paid complete-overlap scalar and mixed certificates from local input certificates. Its source decomposition, independent relative records, and physical projection remain inherited here. The new payment is the actual all-output covariance transfer OP6--OP9, followed by the original allocation and full finite-time source response. OP12 is the direct four-mark relocation consequence used to avoid importing a separate local response certificate.

LD restored arbitrarily many source-bearing leaves in a paid core, without coupling floors, and retained all leaf overlaps. Its exact compensation can handle source components with weak attachment correlation. OP19 instead uses the explicit weighted source-to-port floor OP14. Removing that floor from the present Gaussian theorem would require a payment of the local source variance by its own observed signal; the relocation argument alone does not supply it.

NR and MB proved actual Gaussian/reveal response on a common-articulation observation class. Their root is unobserved; MB allows a fixed number of observed vertices in each branch with a local finite-energy cap. The present theorem observes the whole core and every decoration coordinate, allows arbitrarily large observed decorations through OP6, and uses a forest with arbitrarily many distinct articulation vertices. It does not supersede the different hypotheses or signal families of NR/MB.

The one-port condition is essential to the posterior proof: integrating a decoration adds only a field at its attachment. A block joining two distinct core vertices can change their effective interaction in an output-dependent way. SQ proves that such changes can amplify through square-block trees, even under a bounded full prior covariance. OP7 therefore does not assert a generic bounded-block posterior bound, and it is compatible with the SQ obstruction. Likewise BO's backbone-only observation theorem for two-terminal blocks remains a separate result.

The graph need not have bounded total internal coupling or bounded total number of cycles. Conversely, a sparse observed mesh in the fixed critical cubic lattice does not acquire an exact one-port decomposition. The conformal-limit problem and its critical compact-source response remain open.

## Provenance and remaining target

* BD5 and BD7--BD8 of [overlap-decoration-18.md](overlap-decoration-18.md): independent relative source records and the already proved positive physical source projection. The relevant proofs and the prior distributed-attachment scope were read for this continuation.
* UM12 of [overlap-moment-21.md](overlap-moment-21.md), and the marked factorization of [overlap-block-22.md](overlap-block-22.md): nonnegative actual four-mark response coefficients and complete-record articulation products. OP11--OP12 specialize these mechanisms to simultaneous one-port source relocation.
* [overlap-leaf-21.md](overlap-leaf-21.md), LD1--LD15: the distinct restored-leaf compensation result, with no source-port floor. It is not being claimed again as a new attachment theorem.
* [retained-response-21.md](retained-response-21.md), FC6--FC25, and [retained-response-22.md](retained-response-22.md), QP1--QP12: forest all-field covariance, the original optimal allocation/reverse forest signal, and the Gaussian parity response conversion. The full source and allocation remain those specified above.
* [retained-response-17.md](retained-response-17.md) and [retained-response-19.md](retained-response-19.md), NR and MB: the earlier normalized common-articulation observation classes. Their setup and finite-time scope were read to distinguish the present increment.
* [overlap-posterior-23.md](overlap-posterior-23.md), SQ, and [overlap-block-23.md](overlap-block-23.md), BO: the two-terminal full-output covariance obstruction and the separate backbone-only observation theorem. Neither is altered by one-port closure.

The source-response contributor developed OP6--OP12, its full finite-time application, and the growing distributed-source consequence. The root contributor supplied the strictly positive squared-allocation mixture. These are joint exploration developments. No unchanged theorem was independently audited, and no numerical example sweep was performed. The separate [connected output-polynomial manuscript](overlap-appell-24.md) records a general finite-degree bound and its exact all-order normalization obstruction; OP20 does not depend on that polynomial route.

The fixed critical cubic model, a scale-uniform compact-source signal and nonlinear response, fixed pure-power normalization, full real-spacing field convergence, Schwartz mixed moments, complete OS property, and Möbius/SCT covariance remain open.
