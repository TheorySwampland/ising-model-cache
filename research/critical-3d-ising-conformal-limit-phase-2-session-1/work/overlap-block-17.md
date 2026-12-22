# Exact cycle overlap and a uniform source-response bound for bouquets of blocks

Eighteenth exploration batch for phase-2-session-1. Baseline: TheorySwampland/ising-model-cache at 1f531937af2adc23b6327716f3c21a77b242da7f. Author development without an independent review. The root AGENTS.md and unit ENTRY.md were read in full. Only the original free, zero-field pair-Ising law and its original positive source are used.

The main increment goes beyond a single added edge. A graph formed by identifying one vertex of arbitrarily many cycle blocks has an original-source response bound whose constant does not depend on the number or lengths of the cycles. Arbitrary free-forest blocks may also be included using the rooted certificate derived from FT20 below. A global conditional fourth-moment bound then allows additional ferromagnetic couplings with a bounded total strength, using the exact EI17 recurrence. The argument retains the cycle parity constraint and the all-aligned overlap sector, proves the rooted moments needed at the common vertex, and then applies exact articulation and output-normalization calculations.

For a positive source \(X=\sum_iw_i\sigma_i\), write

\[
C=EX^2,\qquad
F=-\frac12\kappa_4(X,X,X,X)=C^2\delta,\qquad
N=E\left(E[XX'\mid q]\right)^2=C^2Er^2.
\tag{CY1}
\]

The final conclusion is \(N\leq L_{\rm bouquet}F\). Thus the actual full-allocation even response and source information obey

\[
\operatorname{Var}m\leq(L_{\rm bouquet}-1)\delta,\qquad
\mathcal I_{\rm full}\leq\sqrt{L_{\rm bouquet}\delta},\qquad
\delta\geq\mathcal A_I/L_{\rm bouquet}.
\tag{CY2}
\]

No bound on the covariance operator of the whole graph is assumed. An arbitrary-depth cactus is not yet covered; the missing step is transfer of a rooted certificate to a different articulation vertex within a block.

## 1. Exact edge law on a nonuniform cycle

Let the cycle have \(n\geq3\) vertices and couplings \(0\leq J_e\leq J_*<\infty\). Put

\[
\theta_e=\tanh J_e,\quad
\kappa_e=\tanh(2J_e)=\frac{2\theta_e}{1+\theta_e^2},
\quad
\Theta=\prod_e\theta_e,\quad \Xi=\prod_e\kappa_e,
\quad p_e=\frac{1+\theta_e^2}{2}.
\tag{CY3}
\]

Products over an edge set \(A\) carry the corresponding subscript, such as \(\theta_A,\kappa_A,p_A\). Empty products equal one.

For one original replica, the edge spins \(\eta_e=\sigma_x\sigma_y\) have the independent biased-edge law with means \(\theta_e\), conditioned on \(\prod_e\eta_e=1\); one root spin is independently fair. For two original replicas let \(\xi_e=\eta_e\eta'_e=q_xq_y\). Let \(\nu\) be the independent law of the \(\xi_e\) with means \(\theta_e^2\), let \(1_{\rm ev}=1_{\{\prod_e\xi_e=1\}}\), and let \(1_+=1_{\{\xi_e=1\ {\rm for\ every}\ e\}}\). The exact overlap edge law is

\[
\boxed{\quad
\mu_\xi(d\xi)=\frac{2}{(1+\Theta)^2}
\,1_{\rm ev}(1+\Xi1_+)\nu(d\xi).
\quad}
\tag{CY4}
\]

The overlap root remains independently fair. To derive CY4, before the original parity conditioning, the conditional first-replica edge mean is
\(\kappa_e1_{\{\xi_e=1\}}\). Given \(\xi\), the two original parity constraints therefore have weight
\(1_{\rm ev}(1+\Xi1_+)/2\). Their unconditional probability is \((1+\Theta)^2/4\). This proves the formula, including its normalization; indeed \(p_E\Xi=\Theta\) and \(\nu(1_{\rm ev})=(1+\Theta^2)/2\).

For vertices \(a,b\), let \(\mathcal P_{ab}\) consist of their two cycle arcs. If \(a=b\), use the empty arc and the whole cycle. Let \(1_A\) mean that every overlap edge in \(A\) is positive. Then

\[
\boxed{\quad
G_{ab}=\frac{\theta_A+\theta_{A^c}}{1+\Theta},\qquad
B_{ab}(q):=E[\sigma_a\sigma_b\mid q]
=\frac{\kappa_A1_A+\kappa_{A^c}1_{A^c}}{1+\Xi1_+}.
\quad}
\tag{CY5}
\]

This follows from the conditional edge law with its remaining original parity constraint. The formulas give \(G_{aa}=B_{aa}=1\). Zero couplings cause no division by a zero correlation and are allowed.

The all-aligned sector has probability

\[
\mu_\xi(1_+)=\frac{2p_E(1+\Xi)}{(1+\Theta)^2}.
\tag{CY6}
\]

On that sector all overlaps have one common fair sign, and \(B\) is the cycle covariance at couplings \(2J\). If \(C_{2J}\) is the variance of the same source in that finite doubled-coupling cycle, its contribution to the original raw response \(N\) is exactly
\(2p_E(1+\Xi)C_{2J}^2/(1+\Theta)^2\). This sector is retained, not discarded as a rare or impossible event.

## 2. The exact source-pair kernel and its negative correction

Put \(\rho_{ab}=q_aB_{ab}\), as in FT6, and define

\[
\mathscr R^{ab}_{cd}=E[\rho_{ab}\rho_{cd}].
\]

Fix either arc \(Q\) from \(a\) to \(c\). For an arc pair \(A\in\mathcal P_{ab}\), \(D\in\mathcal P_{cd}\), set \(U=A\cup D\). Directly substituting CY4–CY5 gives

\[
\boxed{
\begin{aligned}
\mathscr R^{ab}_{cd}
=\frac1{(1+\Theta)^2}\bigg\{&
\sum_{A\in\mathcal P_{ab},\,D\in\mathcal P_{cd}}
 \kappa_A\kappa_D p_U
 \left(\theta_{Q\setminus U}^2+
       \theta_{Q^c\setminus U}^2\right)\\
&-\frac{2\Theta}{1+\Xi}
 \left(\sum_{A\in\mathcal P_{ab}}\kappa_A\right)
 \left(\sum_{D\in\mathcal P_{cd}}\kappa_D\right)
\bigg\}.
\end{aligned}}
\tag{CY7}
\]

In fact

\[
E_\nu[1_{\rm ev}\xi_Q1_U]
=\frac{p_U}{2}
 \left(\theta_{Q\setminus U}^2+
       \theta_{Q^c\setminus U}^2\right),
\]

while the remaining denominator is
\((1+\Xi1_+)^{-1}=1-\Xi1_+/(1+\Xi)\).
Using \(p_E\Xi=\Theta\) gives exactly the negative term in CY7.

After contraction with four positive source weights, the displayed negative correction is
\(-2\Theta(1+\Xi)C_{2J}^2/(1+\Theta)^2\). It corrects the overcount of the all-aligned sector in the preceding sum. Dropping this term for an upper bound is legitimate because of its sign; removing the parity constraint or the denominator before deriving CY7 would not be legitimate.

There are eight nonnegative terms in the first line. For any one of them, its edge weights are \(\theta_e\) on an edge in exactly one of \(A,D\), \(\theta_e\kappa_e\) on an edge in both, and \(\theta_e^2\) on the connecting arc outside \(U\). Thus its weight is at most the product of the original \(\theta_e\)'s over its connected support. That support connects all four marks.

No positive-semidefinite assertion about the cycle matrices \(\mathscr R^{ab}\) is needed or inferred here. The upper bounds below use nonnegative source coefficients.

## 3. Uniform cycle response by an exact span summation

Write \(t=\tanh J_*<1\). Let \(\ell(a,b,c,d)\) be the minimum number of edges in a connected cycle arc containing these four marks, with repetitions allowed. The support observation above gives

\[
\mathscr R^{ab}_{cd}\leq8t^{\ell(a,b,c,d)}.
\tag{CY8}
\]

If a term uses the whole cycle, delete an edge and prune unmarked end pieces; removing factors at most one only increases the bound. The remaining connected path contains the marks and has length at least \(\ell\).

For a fixed vertex \(a\),

\[
\sum_{b,c,d}t^{\ell(a,b,c,d)}
\leq F_4(t):=\frac{1+11t+11t^2+t^3}{(1-t)^3}.
\tag{CY9}
\]

To prove this without a length-dependent estimate, choose a shortest containing arc and lift it to the integer line with \(a=0\), breaking ties deterministically. The map of ordered triples to their lifts is injective, and their integer range equals \(\ell\). On the integer line, the number of triples \((b,c,d)\) for which the range of \(\{0,b,c,d\}\) is \(h\geq1\) is \(12h^2+2\). If zero is an endpoint, the two contributions are \(2[(h+1)^3-h^3]\); the \(h-1\) interior positions each contribute \((h+1)^3-2h^3+(h-1)^3=6h\). Summing the resulting geometric series proves CY9.

Since \(w_aw_bw_cw_d\leq(w_a^4+w_b^4+w_c^4+w_d^4)/4\), symmetry of the span and CY8–CY9 give

\[
N\leq8F_4(t)\sum_iw_i^4.
\]

The ordinary repeated-label Lebowitz inequality makes every coefficient of
\(F=-\kappa_4(X)/2\) nonnegative, and the coefficient for four identical labels is \(w_i^4\). Therefore

\[
\boxed{\quad
N\leq L_*F,\qquad L_*=8F_4(t).
\quad}
\tag{CY10}
\]

The constants are uniform in cycle length and nonuniform couplings. This scalar cycle conclusion is also covered, with a different constant, by the companion finite-feedback-edge theorem. The rooted estimates below are what permit the new bound independent of the number of cycle blocks.

## 4. Rooted cycle certificates

Fix a root \(u\), and define the original rooted quantities

\[
\begin{gathered}
A_u(q)=E[X\sigma_u\mid q]=\sum_iw_iB_{ui}(q)\geq0,\qquad
\alpha_u=EA_u=EX\sigma_u,\\
d_u(q)=q_uE[XX'\mid q],\qquad
k_u=E[d_uA_u],\qquad s_u=\operatorname{Var}A_u,\\
T_u=-\kappa_4(X,X,X,\sigma_u).
\end{gathered}
\tag{CY11}
\]

Repeated-label Lebowitz gives
\(T_u\geq2\sum_iw_i^3G_{ui}\).
We will prove

\[
\boxed{\quad
k_u\leq K_*T_u,\qquad
s_u^2\leq B_*\alpha_uT_u,
\quad
K_*=4F_3(t^{1/3}),\quad B_*=\tfrac12e^{8J_*},
\quad}
\tag{CY12}
\]

where

\[
F_3(r)=\frac{1+4r+r^2}{(1-r)^2}.
\]

### 4.1 The rooted mixed third moment

Apply CY7 to \(\mathscr R^{u i}_{jk}\). For one of its eight nonnegative terms, take a path tree \(T\) inside its connected support connecting \(u,i,j,k\), deleting an edge if the support is the whole cycle and pruning unmarked tails. Its weight is at most \(\theta_T\).

For each edge of \(T\), let \(m_e\in\{1,2,3\}\) count how many of the three root-to-source paths \([u,i],[u,j],[u,k]\) use it. Then

\[
\theta_T=
\left(\theta_{[u,i]}\theta_{[u,j]}\theta_{[u,k]}\right)^{1/3}
\prod_{e\in T}\theta_e^{1-m_e/3}.
\]

An edge in the minimal subtree connecting \(i,j,k\) has \(m_e=1\) or \(2\), so retains exponent at least \(1/3\). Any common stem from the root to that subtree has \(m_e=3\). If \(\ell(i,j,k)\) denotes the shortest cycle arc containing just the three source marks, CY5 consequently gives

\[
\theta_T\leq
(1+\Theta)(G_{ui}G_{uj}G_{uk})^{1/3}
\,t^{\ell(i,j,k)/3}.
\]

This argument also covers repeated marks. If a term vanishes, its bound is immediate; a positive term has positive correlations along all root paths used, so zero couplings create no exceptional division. After the common denominator in CY7 and the negative correction are accounted for,

\[
\mathscr R^{u i}_{jk}
\leq8(G_{ui}G_{uj}G_{uk})^{1/3}
 (t^{1/3})^{\ell(i,j,k)}.
\tag{CY13}
\]

For a fixed source vertex \(i\), the same lift-to-the-line argument gives

\[
\sum_{j,k}r^{\ell(i,j,k)}\leq F_3(r).
\]

On the line there are \(6h\) ordered pairs of range \(h\geq1\); the endpoint cases contribute \(2[(h+1)^2-h^2]\) and the \(h-1\) interior cases each contribute two. Set \(x_i=w_iG_{ui}^{1/3}\) and use
\(x_ix_jx_k\leq(x_i^3+x_j^3+x_k^3)/3\). Since

\[
k_u=\sum_{i,j,k}w_iw_jw_k\,\mathscr R^{u i}_{jk},
\]

CY13 proves

\[
k_u\leq8F_3(t^{1/3})\sum_iw_i^3G_{ui}
\leq4F_3(t^{1/3})T_u.
\tag{CY14}
\]

This is the mixed rooted quantity needed for articulation. A scalar bound on \(N\) alone would not supply it.

### 4.2 The rooted variance

Let \(\Lambda_*=e^{4J_*}\). Every conditional covariance row obeys

\[
\sum_iB_{ui}(q)\leq
1+2\sum_{h\geq1}\tanh(2J_*)^h=\Lambda_*.
\tag{CY15}
\]

If not all overlap edges align, the relevant induced domain is a path. In the all-aligned sector, CY5 at doubled couplings gives the same bound by summing the two directed arcs. Thus this is a proved block estimate, not an assumption on the covariance of the eventual glued graph.

Weighted Hölder now gives, for \(p\geq1\),

\[
E A_u^p\leq\Lambda_*^{p-1}\sum_iw_i^pG_{ui}.
\tag{CY16}
\]

In particular, \(EA_u^3\leq\Lambda_*^2T_u/2\). Cauchy–Schwarz applied to \(A_u^{1/2}A_u^{3/2}\) gives

\[
s_u^2\leq(EA_u^2)^2
\leq(EA_u)(EA_u^3)
\leq\tfrac12\Lambda_*^2\alpha_uT_u.
\]

This proves the second half of CY12. Also \(EA_u^4\leq\Lambda_*^3F\), using \(G_{ui}\leq1\) and \(F\geq\sum_iw_i^4\).

## 5. Rooted certificates inherited from the forest kernel

Arbitrary free-forest blocks can be admitted without a conditional row-sum assumption. Put \(c_*=e^{2J_*}\). The forest theorem gives \(N\leq c_*F\). Its stronger pairwise kernel comparison FT20 may be contracted in marks \((u,i)\) with coefficients \(w_i\) and tested on the signed vector \(w+z e_u\). Writing \(S_u=EA_u^2\), this gives, for every real \(z\),

\[
k_u+2zS_u+z^2\alpha_u
\leq c_*\left(T_u/2+2z\alpha_u^2+z^2\alpha_u\right).
\tag{CY17}
\]

The same forest Gram positivity gives \(k_u\geq0\). Thus

\[
k_u\leq c_*T_u/2,\qquad
(S_u-c_*\alpha_u^2)^2
\leq(c_*-1)\alpha_u(c_*T_u/2-k_u).
\]

The original rooted GHS bound \(T_u\geq2\alpha_u^3\), recalled below, implies

\[
s_u^2\leq S_u^2
\leq \frac{[c_*+\sqrt{c_*(c_*-1)}]^2}{2}\,\alpha_uT_u.
\tag{CY18}
\]

The case \(\alpha_u=0\) is immediate from \(A_u\geq0\) and \(EA_u=0\); \(c_*=1\) is included in the quadratic inequality. Therefore a free-forest block has certificate

\[
(L_{\rm F},K_{\rm F},B_{\rm F})
=
\left(c_*,\,c_*/2,\,
\tfrac12[c_*+\sqrt{c_*(c_*-1)}]^2\right).
\tag{CY19}
\]

This deduction uses the signed-test part of the actual forest kernel theorem, not a generic covariance relaxation.

## 6. Uniform one-vertex gluing

Here is an abstract certificate that can be applied to the paid block estimates above. Let finitely many zero-field ferromagnetic blocks \(H_j\) meet only at one common vertex \(u\), with disjoint edge sets. Write

\[
X=w_0\sigma_u+\sum_jX_j,\qquad
w_0\geq0,
\]

where each \(X_j\) is a nonnegative source supported on \(H_j\setminus\{u\}\). For each block use the notation \(F_j,N_j,\alpha_j,T_j,A_j,d_j,k_j,s_j\) from CY1 and CY11. Suppose, uniformly in \(j\),

\[
N_j\leq L F_j,\qquad
k_j\leq K T_j,\qquad
s_j^2\leq B\alpha_jT_j,\qquad L\geq1.
\tag{CY20}
\]

### Two inherited original-source bounds

The one-overlap query identity gives \(F_j\geq\alpha_j^4\): the revealed density has \(m_{\{u\}}=1\), \(r_{\{u\}}=(\alpha_j^2/C_j)q_u\), and its physical deficit is bounded by the original deficit. This is equation (28) of the frozen query-bridge manuscript.

Also

\[
T_j\geq2\alpha_j^3.
\tag{CY21}
\]

Indeed, under the original positive pin \(\sigma_u=+1\), put \(Z_j=X_j\sigma_u\). Its mean is \(\alpha_j\), its second moment is \(C_j\), and its third moment is \(E[X_j^3\sigma_u]\). GHS in that positively pinned ferromagnet, obtained by a positive-field limit at \(u\), gives
\(\kappa_3(Z_j)\leq0\). Since
\(\kappa_3(Z_j)=-T_j+2\alpha_j^3\), CY21 follows. These are inherited correlation inequalities; no new spin law is imposed.

### Exact composition identities

The common overlap \(q_u\) is fair. The relative overlap records \((q_iq_u)_{i\in H_j}\) are independent across blocks, and independent of \(q_u\). This follows by conditioning each original replica on its root spin and using block factorization and spin-flip symmetry.

Conditionally on a relative record, the two copies of \(Z_j\) have the same conditional mean \(A_j\). Thus

\[
q_uE[XX'\mid q]
=w_0^2+2w_0\sum_jA_j
 +2\sum_{i<j}A_iA_j+\sum_jd_j,
\tag{CY22}
\]

where \(EA_j=\alpha_j\), \(Ed_j=\alpha_j^2\). Set
\(M=w_0+\sum_j\alpha_j\) and \(M_j=M-\alpha_j\). Expanding into centered independent block terms gives the exact response identity

\[
\begin{aligned}
N_{\rm tot}
={}&M^4+\sum_j(N_j-\alpha_j^4)
 +4\sum_jM_j(k_j-\alpha_j^3)\\
&+4\sum_jM_j^2s_j
 +4\sum_{i<j}s_i s_j.
\end{aligned}
\tag{CY23}
\]

For example, the centered expression in CY22 is the sum of
\(d_j-\alpha_j^2+2M_j(A_j-\alpha_j)\)
and \(2(A_i-\alpha_i)(A_j-\alpha_j)\); these terms are mutually orthogonal except for the displayed within-block variances.

Expanding the third and fourth moments of the independent root-pinned variables \(Z_j\) also gives

\[
\boxed{\quad
F_{\rm tot}
=M^4+\sum_j(F_j-\alpha_j^4)
 +2\sum_jM_j(T_j-2\alpha_j^3).
\quad}
\tag{CY24}
\]

In particular \(F_{\rm tot}\geq M^4\) and \(F_{\rm tot}\geq\sum_jF_j\).

### The number-independent bound

Let \(U=\sum_jM_jT_j\), \(V=\sum_jM_j\alpha_j^3\). Since
\(\alpha_j(M-\alpha_j)\leq M^2/4\),

\[
V\leq\frac{M^2}{4}\sum_j\alpha_j^2\leq M^4/4.
\]

Equation CY24 and \(F_j\geq\alpha_j^4\) then yield the sharper bound

\[
U\leq F_{\rm tot}/2.
\tag{CY25}
\]

The first line of CY23 without its mixed \(k_j-\alpha_j^3\) term is at most \(L F_{\rm tot}\), because \(L\geq1\). The mixed term is at most \(4KU\leq2K F_{\rm tot}\). Moreover,

\[
\begin{aligned}
\sum_jM_j^2s_j
&\leq
\sqrt{B\left(\sum_j\alpha_jM_j^3\right)U}
\leq\sqrt{B/2}\,F_{\rm tot},\\
\sum_{i<j}s_i s_j
&\leq \frac B2
 \sum_j\left(\sum_{i\ne j}\alpha_i\right)T_j
\leq \frac B2 U
\leq \frac B4F_{\rm tot}.
\end{aligned}
\]

The first line uses \(\sum_j\alpha_jM_j^3\leq M^4\). The second uses
\(2\sqrt{\alpha_iT_i\alpha_jT_j}
\leq\alpha_iT_j+\alpha_jT_i\).
Substitution in CY23 proves

\[
\boxed{\quad
N_{\rm tot}\leq
\left[L+2K+4\sqrt{B/2}+B\right]F_{\rm tot}.
\quad}
\tag{CY26}
\]

The constant is independent of the number of blocks, their source weights, and their sizes.

### Explicit cycle bouquet constant

For cycle blocks, substitute CY10 and CY12. With \(t=\tanh J_*\),

\[
\boxed{\quad
L_{\rm bouquet}
=
8F_4(t)+8F_3(t^{1/3})
+2e^{4J_*}+\tfrac12e^{8J_*}.
\quad}
\tag{CY27}
\]

For a mixture of arbitrary free-forest and cycle blocks, take the maximum of their \(L\), \(K\), and \(B\) certificates in CY12 and CY19, respectively, and insert those maxima in CY26. This includes blocks with a growing collective spin-covariance mode. It is not a weak-core restriction.

The normalized conclusions CY2 now follow from \(Er^2-\operatorname{Var}m=\delta\), \(|r|\leq m\), and the unchanged original-source odd projection \(Er^2\geq\mathcal A_I\).

## 7. What the gluing preserves at its central root

The rooted variance certificate itself survives at the common vertex. In fact

\[
A_{\rm tot}=w_0+\sum_jA_j,\quad \alpha_{\rm tot}=M,\quad
T_{\rm tot}=2M^3+\sum_j(T_j-2\alpha_j^3).
\]

Cauchy–Schwarz and \(\sum_jT_j\leq T_{\rm tot}\) give

\[
\left(\operatorname{Var}A_{\rm tot}\right)^2
=\left(\sum_js_j\right)^2
\leq B M T_{\rm tot}.
\tag{CY28}
\]

If \(K\geq1/2\), the mixed moment also has the explicit bound

\[
k_{\rm tot}
=M^3+\sum_j(k_j-\alpha_j^3+2M_js_j)
\leq[K+\sqrt{2B}]T_{\rm tot}.
\tag{CY29}
\]

For the last step, the terms without \(s_j\) are at most \(K T_{\rm tot}\), and
\(\sum_jM_js_j\leq\sqrt{B M^3T_{\rm tot}}
\leq\sqrt{B/2}\,T_{\rm tot}\).
Both the cycle and forest constants above satisfy \(K\geq1/2\).

These are certificates at the common articulation vertex. They do not establish transport of the certificate to another vertex in one of its cycles. Repeated use at the same common vertex can be flattened into one application of CY26; repeated use through different articulation vertices requires a new estimate.

## 8. A global conditional fourth norm and bounded added couplings

This section supplies the additional starting norm required by the exact insertion recurrence EI17 in [overlap-source-17.md](overlap-source-17.md). The starting graph may already have arbitrarily many cycle or forest blocks. The argument is due to the root contributor and is integrated here as joint theorem development.

### 8.1 A fourth-moment bound for independent nonnegative sums

Let \(Z_j\geq0\) be independent, and write \(M=\sum_jEZ_j\), \(H=\sum_jEZ_j^4\). Then

\[
\boxed{\quad E\left(\sum_jZ_j\right)^4\leq8(M^4+H).\quad}
\tag{CY30}
\]

Here is the complete estimate. Interpolation of each variable followed by Hölder over the index gives
\(S_2:=\sum_jEZ_j^2\leq M^{2/3}H^{1/3}\) and
\(S_3:=\sum_jEZ_j^3\leq M^{1/3}H^{2/3}\).
Expansion of the fourth power using independence and nonnegativity yields

\[
\begin{aligned}
E\left(\sum_jZ_j\right)^4
&\leq H+4MS_3+3S_2^2+6M^2S_2+M^4\\
&\leq H+7M^{4/3}H^{2/3}+6M^{8/3}H^{1/3}+M^4\\
&\leq \frac{22}{3}M^4+\frac{23}{3}H
\leq8(M^4+H).
\end{aligned}
\]

The last line uses weighted arithmetic–geometric mean twice. Cases with a zero moment are included directly.

### 8.2 Local block bounds give the global maximum norm

For an original source \(X\) on a graph, use the EI notation

\[
a_x(q)=E[X\sigma_x\mid q],\qquad
\mathcal B=\max_xE[a_x(q)^4].
\]

Every allowed block has a local bound, uniform over its source and the queried vertex:

\[
\sup_xE[a_{x,\mathrm{block}}^4]\leq b_4 F_{\mathrm{block}},
\qquad
b_4=\max\left\{1,\ e^{12J_*},\ \frac32e^{2J_*}\right\}.
\tag{CY31}
\]

For a cycle this is CY16 at \(p=4\), together with \(F\geq\sum_iw_i^4\). For a forest it is EI19 combined with the inherited FT21 bound \(N\leq e^{2J_*}F\). A singleton has \(a_x=w_x\) and \(F=w_x^4\). The maximum in CY31 permits all three block types; a homogeneous class may use its corresponding smaller constant.

At the common root \(o\), the exact source factorization is

\[
a_o=w_0+\sum_jA_j,
\]

where the \(A_j\)'s are independent and nonnegative. Treat \(w_0\) as a deterministic singleton with deficit \(F_0=w_0^4\). The source mean is \(M=w_0+\sum_j\alpha_j\). The positive-coefficient fourth-deficit expansion, or CY24, gives
\(F_{\rm tot}\geq M^4\) and
\(F_{\rm tot}\geq F_0+\sum_jF_j\).
Therefore CY30 proves

\[
E[a_o^4]\leq8(1+b_4)F_{\rm tot}.
\tag{CY32}
\]

Now fix \(x\) in a block \(H_j\). Split the source into the part \(X_j\) in that block excluding \(o\), and the remaining source \(X_{\rm rest}\), which includes \(w_0\sigma_o\). Conditional on the actual overlap, the first-replica law is a zero-field ferromagnet on the equal-overlap domains. Its cut-vertex factorization gives exactly

\[
a_{x,\mathrm{whole}}
=a_{x,j}+B^{(j)}_{xo}A_{\rm rest},
\qquad
0\leq B^{(j)}_{xo}\leq1.
\tag{CY33}
\]

Here \(A_{\rm rest}=E[X_{\rm rest}\sigma_o\mid q]\) is the root quantity in the remaining bouquet. The formula also covers unequal overlap signs: then \(B^{(j)}_{xo}=0\), and the cross-block conditional covariance vanishes.

Using \((a+b)^4\leq8(a^4+b^4)\), CY31, and CY32 on the remaining bouquet,

\[
E[a_{x,\mathrm{whole}}^4]
\leq8b_4F_j+64(1+b_4)F_{\rm rest}
\leq64(1+b_4)F_{\rm tot}.
\]

The last inequality uses the nonnegative repeated-label Lebowitz coefficients, which imply \(F_{\rm tot}\geq F_j+F_{\rm rest}\). The component source deficits are evaluated in their own unforced block or remaining bouquet. Attaching a zero-source block at a single vertex does not change those spin marginals: its partition factor is independent of that vertex's sign. Thus these are the same marginal source cumulants as in the whole original graph. Zero-source portions cause no division and simply contribute zero.

We have proved the global starting norm

\[
\boxed{\quad
\mathcal B\leq B_0F,\qquad B_0=64(1+b_4).
\quad}
\tag{CY34}
\]

This estimate holds uniformly over all vertices, including vertices far from the common articulation point. It is stronger than a bound only on the central-root fourth moment.

### 8.3 Seed EI17 at the bouquet and add cross couplings

Let the starting bouquet obey \(N/F\leq L\), with \(L\) given by CY26 or CY27, and use CY34. Add or increase arbitrary original ferromagnetic couplings by \(j_1,\ldots,j_m\geq0\). Set

\[
S=\sum_{\ell=1}^m j_\ell,\qquad
k_\ell=\tanh(2j_\ell),\qquad
P_0=1,\qquad
P_\ell=\prod_{i=1}^{\ell}(1+2k_i)^2.
\]

At every intermediate graph the source weights are unchanged, while all raw moments, its variance, and its deficit are those of that intermediate original law. EI17 applies to any finite ferromagnetic starting graph and states, for
\(n=\sqrt{N/F}\) and \(b=\sqrt{\mathcal B/F}\),

\[
n_+\leq e^j(n+2kb),\qquad
b_+\leq e^j(1+2k)^2b.
\tag{CY35}
\]

The partition-function ratio has already been canceled in EI17 by the positive-current numerator bound for the same raw deficit \(F\). Consequently no comparison between two different source normalizations is being assumed here.

Starting from \(n_0\leq\sqrt L\), \(b_0\leq\sqrt{B_0}\), direct iteration gives

\[
n_m\leq
e^S\left[\sqrt L+
2\sqrt{B_0}\sum_{\ell=1}^m k_\ell P_{\ell-1}\right].
\]

For the final model, write \(R_{\rm final}=E[r_{\rm final}^2]\). Since
\(R_{\rm final}/\delta_{\rm final}=N_{\rm final}/F_{\rm final}=n_m^2\), this proves

\[
\boxed{
R_{\rm final}\leq L_{\rm add}\,\delta_{\rm final},
\qquad
L_{\rm add}
=
e^{2S}\left[\sqrt L+
2\sqrt{B_0}\sum_{\ell=1}^m k_\ell P_{\ell-1}\right]^2.
}
\tag{CY36}
\]

The sharper expression returns exactly the bouquet constant \(L\) when \(S=0\).

For order-independent bounds, use
\(P_\ell-P_{\ell-1}=4k_\ell(1+k_\ell)P_{\ell-1}
\geq4k_\ell P_{\ell-1}\)
and \(P_m\leq e^{8S}\). It follows that

\[
\boxed{
L_{\rm add}
\leq e^{2S}
\left[\sqrt L+\frac{\sqrt{B_0}}2(P_m-1)\right]^2
\leq\max\{L,B_0/4\}\,e^{18S}.
}
\tag{CY37}
\]

The second inequality uses \(a+d(P-1)\leq\max\{a,d\}P\) for \(P\geq1\). The final exponential bound is a convenient uniform estimate; CY36 retains the exact no-insertion baseline.

Thus arbitrary numbers of the paid cycle or forest blocks can be combined with bounded total added coupling mass, with constants independent of the number and sizes of the starting blocks. Insertions may cross between blocks, join initially disconnected components, or increase existing couplings, as allowed by EI17. The final full-allocation even response, source-label information, and optimal-signal consequences are CY2 with \(L_{\rm add}\) and the final original law throughout.

## 9. Scope and remaining gap

The results cover finite nonuniform cycles, bouquets formed by arbitrary finite one-vertex unions of the paid cycle or free-forest blocks, and graphs obtained from such starting graphs by additional couplings of bounded total strength. Source weights are nonnegative and may vanish. Couplings in the starting blocks are bounded by the fixed \(J_*\); the added increments are controlled by their total \(S\). Zero couplings, repeated source labels, the overlap parity constraint, and the all-aligned sector are included in the formulas.

The single-cycle scalar bound is not being used as evidence that arbitrary block gluing preserves it. The additional rooted third and variance estimates CY12, together with the exact block identities, are what prove CY26.

The unresolved arbitrary-depth cactus step is two-terminal transfer: after assembling a rooted collection at a vertex \(v\), control its rooted mixed and variance certificates as viewed from a different articulation vertex \(u\) across the next cycle, uniformly in depth and total feedback-edge mass. CY28–CY29 are only central-root statements. General cubic-lattice cycles overlap more substantially, so even such a cactus extension would not itself settle the original critical three-dimensional model.

## 10. Provenance and division of work

The actual source densities, source-label interpretation, and physical deficit identity remain the frozen GA, query-bridge, and CC inputs. The one-pin bound \(F\geq(EX\sigma_u)^4\) is equation (28) of the frozen [query-bridge.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md). The standard GHS inequality is used only in the explicitly positively pinned original block, as explained before CY22.

FT20 from the preceding batch supplies the actual forest kernel comparison used in CY17–CY19; the unchanged forest theorem was not independently audited again. Its inherited fourth-cumulant matrix source is the frozen [fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md).

The exact cycle parity formula, all-aligned correction, span estimates, and rooted cycle certificates were derived here. The root contributor independently developed the articulation variance and deficit identities and the sharper bound \(U\leq F_{\rm tot}/2\); their integration with the rooted certificates is joint development, not an independent review. The root contributor also supplied the independent-sum fourth-moment bound, the global cut-vertex conditional norm argument, and their combination with EI17 in Section 8. The complementary signal contributor proved the exact EI17 output-normalization recurrence and the forest auxiliary estimate EI19 in [overlap-source-17.md](overlap-source-17.md). Their complete needed statements and the EI19 proof were read for this integration. The resulting bridge starts that recurrence at a graph already containing arbitrarily many cycle blocks; it is not obtained merely by paying one insertion factor for every starting cycle. No parameter scan, finite-example audit, or new public theorem is used as proof. No literature-priority claim is made.

