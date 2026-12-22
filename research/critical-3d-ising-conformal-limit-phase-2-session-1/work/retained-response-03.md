# A source-sensitive even-response bound on a tree

Date: 2026-10-26 (America/Los_Angeles). Phase 2, session 1. Author derivation; independent review is pending. The root guide and the complete assigned entry were reread before this continuation. No numerical experiment is a proof premise.

## Result

The missing finite-strength bound can be proved in a genuine Ising class where the retained source is supported on one edge of a tree. The observation may be anywhere in the tree, with arbitrary nonnegative Gaussian strengths satisfying the unchanged initial operator condition.

Let \(T\) be a finite tree with finite ferromagnetic couplings \(J_e\ge0\), free boundary and zero field. Let \(a,b\) be the endpoints of an edge, and let

\[
 X=w\sigma_a+v\sigma_b,\qquad w,v\ge0,\quad w+v>0,\qquad C=EX^2.
 \tag{TR1}
\]

For two independent original replicas let \(q_i=\sigma_i\tau_i\). Observe a finite set \(I\subseteq T\) through

\[
 O_i(t)=t u_iq_i+B_i(t),\qquad u_i\ge0,
 \tag{TR2}
\]

with independent Brownian noises. Define, using the **original** spin covariance,

\[
 G_{ij}=E\sigma_i\sigma_j,\qquad
 M=D_u(G_I\circ G_I)D_u,\qquad
 a_i=\frac{(EX\sigma_i)^2}{C},\qquad
 A=\sum_{i\in I}u_i^2a_i^2.
 \tag{TR3}
\]

Assume \(\|M\|_{\rm op}\le1\). With the usual actual even response
\(m_t=E[X^2/C\mid O(s),s\le t]\), one has

\[
 \boxed{\operatorname{Var}(m_t)\le\frac18\,t^2 A
 \qquad\text{for every }t\ge0.}
 \tag{TR4}
\]

The coefficient \(1/8\) is convenient and is not claimed optimal. The proof also gives an exact two-sided comparison with the product of two actual endpoint-reconstruction variances, at every strength.

The theorem extends, with the same original source and the same \(A\), to arbitrary one-terminal source decorations of a tree core, provided the exact projected source on the core has support in the two endpoints of one edge. Each decoration can contain cycles and arbitrarily many source spins. Its constant conditional variance produces the exact one-terminal transfer, so no approximation loss is introduced.

Combining (TR4) with the previously proved Gaussian odd-mode lower bound gives

\[
 \boxed{
 \delta_X:=\frac{3C^2-EX^4}{2C^2}\ge\frac38 A.}
 \tag{TR5}
\]

This is the local consequence of the finite-strength estimate (TR4). A stronger physical-deficit bound, \(\delta_X\ge A/2\), was already proved for arbitrary nonnegative sources on every finite forest in [frozen Phase 1 unit 3.3.4, tree-allocation-linear-budget-batch24.md, T1–T16](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/tree-allocation-linear-budget-batch24.md). Thus (TR5) is not a new improvement of the known tree deficit theorem; the Gaussian even-response bound (TR4) is the increment of this note.

This is a theorem for the stated finite models and their exact observation law. It does not cover a general nonnegative source spread over a tree, a grid predictor, or the multiply connected critical cubic lattice. In particular it does not prove the macroscopic critical signal floor.

## 1. The overlap on a free tree is an ordinary pair Ising model

Choose a root. The original root spin is a fair sign, independent of the edge variables

\[
 \eta_e=\sigma_x\sigma_y,\qquad
 P(\eta_e=\pm1)=\frac{1\pm\rho_e}{2},
 \qquad \rho_e=\tanh J_e.
 \tag{TR6}
\]

The edge variables are mutually independent. This follows directly from the bijection between the root spin and edge signs on one hand and the complete spin configuration on the other. The tree Hamiltonian is \(\sum_eJ_e\eta_e\).

For two independent replicas, the overlap root is again a fair sign, and

\[
 U_e=q_xq_y=\eta_e\eta'_e
\]

are mutually independent with means \(s_e=\rho_e^2\). Therefore the full overlap law is exactly the free zero-field pair Ising model on the same tree with couplings

\[
 K_e=\operatorname{atanh}(\rho_e^2),\qquad
 G^q_{ij}=Eq_iq_j=\prod_{e\in[i,j]}s_e=G_{ij}^2.
 \tag{TR7}
\]

No marginal approximation or replacement of the two-replica output law is involved.

For an arbitrary real field \(h\) on this overlap tree, FKG and Ding–Song–Sun give

\[
 0\le\operatorname{Cov}_h(q_i,q_j)\le G^q_{ij}.
 \tag{TR8}
\]

This application of DSS is legitimate because (TR7) identifies \(q\) itself as a pair Ising spin system. It would not be legitimate for a generic cyclic original graph, where the overlap need not have only pair interactions.

### An operator conclusion, with its exact scope

Set \(R_h=D_u\operatorname{Cov}_h(q_I)D_u\). The matrices are entrywise nonnegative, and (TR8) gives \(0\le R_h\le M\) entrywise. For every real vector \(z\),

\[
 z^TR_hz
 \le |z|^TR_h|z|
 \le |z|^TM|z|
 \le\|M\|_{\rm op}\|z\|_2^2.
 \tag{TR9}
\]

Consequently \(R_h\preceq I\) when \(\|M\|_{\rm op}\le1\). This is a Perron/operator-norm argument. It does **not** assert the generally stronger Loewner comparison \(R_h\preceq M\).

At every Gaussian observation time, the posterior is the field tilt
\(h_i=u_iO_i(t)\), since \(q_i^2=1\) makes the quadratic likelihood term constant. Thus the same operator conclusion holds pathwise throughout the actual observation experiment.

This operator fact alone would only give, for a general centered latent observable \(F\),

\[
 \frac{d}{dt}\operatorname{Var}(E[F\mid\mathscr Y_t])
 \le\operatorname{Var}(F)
       -\operatorname{Var}(E[F\mid\mathscr Y_t]),
 \tag{TR10}
\]

by conditional covariance Cauchy–Schwarz. Its integrated bound is only
\((1-e^{-t})\operatorname{Var}(F)\), with no original signal \(A\).
The next cut identity supplies the additional even-source structure needed for (TR4).

## 2. Exact posterior factorization across the source edge

Write \(\rho=\tanh J_{ab}\), \(s=\rho^2\), and split the tree by removing the edge \(ab\):

\[
 T=T_a\cup T_b,\qquad a\in T_a,\quad b\in T_b.
\]

Let the **cut experiment** use the two independent zero-field overlap models on \(T_a,T_b\), retaining the same observations and strengths on each side. Expectations in this auxiliary product experiment will be denoted \(E_{\rm cut}\). Its purpose is an exact density decomposition of the original law, not a replacement of that law.

The uncut overlap measure has the exact Radon–Nikodym derivative

\[
 \frac{d\mu_q}{d(\mu_{q,T_a}\otimes\mu_{q,T_b})}
 =1+s q_aq_b.
 \tag{TR11}
\]

Indeed the missing edge factor is \(e^{K_{ab}q_aq_b}/\cosh K_{ab}\), and the normalization is one since the two cut endpoint spins have mean zero.

At time \(t\), let

\[
 r_a=E_{\rm cut}[q_a\mid O_{I\cap T_a}(s),s\le t],\qquad
 r_b=E_{\rm cut}[q_b\mid O_{I\cap T_b}(s),s\le t].
 \tag{TR12}
\]

Under the cut output law these random variables are independent, each has a symmetric distribution, and each lies in \([-1,1]\). Their symmetry follows by simultaneously flipping all overlap spins and all observations in the respective component. Let

\[
 v_a(t)=E_{\rm cut}r_a^2,\qquad
 v_b(t)=E_{\rm cut}r_b^2.
\]

Because the observation likelihood factorizes between the two components, the **actual uncut output density** is exactly

\[
 p_t(y_a,y_b)
 =(1+s r_a(y_a)r_b(y_b))\,p_{a,t}(y_a)p_{b,t}(y_b).
 \tag{TR13}
\]

In particular its reciprocal factor must be retained in posterior moments. The exact energy predictor is

\[
 E[q_aq_b\mid\mathscr Y_t]
 =\frac{s+r_ar_b}{1+s r_ar_b}.
 \tag{TR14}
\]

Subtract its actual mean \(s\) and use (TR13). With \(z=r_ar_b\),

\[
 \begin{aligned}
 W_e(t)
 &:=\operatorname{Var}(E[q_aq_b\mid\mathscr Y_t])\\
 &=(1-s^2)^2E_{\rm cut}\frac{z^2}{1+s z}\\
 &=(1-s^2)^2E_{\rm cut}\frac{z^2}{1-s^2z^2}.
 \end{aligned}
 \tag{TR15}
\]

The last equality averages the integrand at \(z\) and \(-z\); its validity uses the symmetric **cut** output law. All denominators are strictly positive for finite \(J_{ab}\). Since \(0\le z^2\le1\) and the two component experiments are independent,

\[
 \boxed{
 (1-s^2)^2v_a(t)v_b(t)
 \le W_e(t)
 \le(1-s^2)v_a(t)v_b(t).}
 \tag{TR16}
\]

This identity and bound apply to any independent, spin-flip-symmetric observation channels on the two sides. The Gaussian channel is used below to pay the endpoint-reconstruction variances.

## 3. Reconstruction on each cut component

Define the deterministic side quantities

\[
 B_a=\sum_{i\in I\cap T_a}u_i^2(G^q_{ai})^2
     =\sum_{i\in I\cap T_a}u_i^2G_{ai}^4,
 \qquad
 B_b=\sum_{i\in I\cap T_b}u_i^2G_{bi}^4.
 \tag{TR17}
\]

Deleting the edge does not change any zero-field covariance whose two endpoints lie in the same component: its unique connecting path does not use the deleted edge.

For the cut component \(T_a\), the standard innovation formula gives

\[
 dr_a(t)=
 \sum_{i\in I\cap T_a}
   u_i\operatorname{Cov}_{a,t}(q_a,q_i)\,dW_i(t).
\]

Apply (TR8) to the actual cut posterior fields and use martingale isometry. Then

\[
 v_a(t)
 =\int_0^t\sum_{i\in I\cap T_a}
     u_i^2E_{\rm cut}\operatorname{Cov}_{a,\tau}(q_a,q_i)^2\,d\tau
 \le tB_a.
 \tag{TR18}
\]

Also \(v_a(t)\le1\), since it predicts a sign. The same holds for \(b\).

Under the unchanged full observation operator condition,

\[
 \boxed{B_a\le1,\qquad B_b\le1.}
 \tag{TR19}
\]

Here is the short matrix proof, including an unobserved endpoint. Let \(K\) be the full zero-field covariance matrix of \(q\) on the chosen cut component, and let \(D\) have the observed strengths on its diagonal and zero elsewhere. The nonzero spectrum of \(K^{1/2}D^2K^{1/2}\) equals that of \(DKD\). The latter is the corresponding principal submatrix of \(M\), padded with zeros, and has norm at most one. Hence

\[
 KD^2K\preceq K.
\]

Its \(aa\) entry is \(B_a\), while \(K_{aa}=1\). This proves (TR19). The argument remains valid if \(K\) is singular, using its positive semidefinite square root, although finite full-support tree laws give positive definite \(K\).

There is also a matching reconstruction lower bound. Linear regression of \(q_a\) on the standardized observations \(O_i(t)/\sqrt t\) yields

\[
 v_a(t)\ge t\,z_a^T(I+tM_a)^{-1}z_a
 \ge\frac{tB_a}{1+t},\qquad
 (z_a)_i=u_iG^q_{ai},\quad \|z_a\|_2^2=B_a.
 \tag{TR20}
\]

Here \(M_a\preceq I\) as an initial covariance matrix by the operator hypothesis. No posterior Loewner comparison is used in (TR20).

Combining (TR16), (TR18), and (TR20) gives the explicit all-strength edge comparison

\[
 (1-s^2)^2\frac{t^2}{(1+t)^2}B_aB_b
 \le W_e(t)
 \le(1-s^2)\min\{tB_a,1\}\min\{tB_b,1\}.
 \tag{TR21}
\]

If only one side is observed, one of \(B_a,B_b\) is zero and the energy predictor is constant at every strength. The even response needs information from both sides; this feature is retained in the exact formula.

## 4. The original source and its original signal

The two-spin source has

\[
 C=w^2+v^2+2wv\rho.
 \tag{TR22}
\]

From the independent original edge-sign representation,

\[
 E[\sigma_a\sigma_b\mid q]
 =E[\eta_{ab}\mid U_{ab}]
 =\frac{\rho}{1+\rho^2}(1+q_aq_b).
 \tag{TR23}
\]

Consequently

\[
 m(q)=1+c_e(q_aq_b-s),\qquad
 c_e=\frac{2wv\rho}{C(1+\rho^2)},
 \qquad
 \operatorname{Var}(m_t)=c_e^2W_e(t).
 \tag{TR24}
\]

For an observed vertex \(i\in T_a\), the original two-point function satisfies \(G_{bi}=\rho G_{ai}\). Thus

\[
 a_i=\frac{(w+v\rho)^2G_{ai}^2}{C}.
\]

The corresponding formula on \(T_b\) exchanges \(w,v\). Therefore the original signal is exactly

\[
 \boxed{
 A=\lambda_aB_a+\lambda_bB_b,\qquad
 \lambda_a=\frac{(w+v\rho)^4}{C^2},\quad
 \lambda_b=\frac{(v+w\rho)^4}{C^2}.}
 \tag{TR25}
\]

This equality is where the source dependence enters. An operator-norm bound by itself would not supply it.

If \(wv\rho=0\), \(c_e=0\) and (TR4) is immediate. Otherwise, the upper bound in (TR21) and (TR19) imply

\[
 \begin{aligned}
 \operatorname{Var}(m_t)
 &\le c_e^2(1-s^2)t^2B_aB_b\\
 &\le
  \frac{c_e^2(1-s^2)}{\lambda_a+\lambda_b}\,t^2 A.
 \end{aligned}
 \tag{TR26}
\]

The second line uses
\((\lambda_a+\lambda_b)B_aB_b
\le\lambda_aB_a+\lambda_bB_b\), valid because \(B_a,B_b\le1\).

By arithmetic–geometric mean,

\[
 (w+v\rho)^4\ge16w^2v^2\rho^2,\qquad
 (v+w\rho)^4\ge16w^2v^2\rho^2.
\]

Also

\[
 c_e^2(1-s^2)
 =\frac{4w^2v^2\rho^2(1-\rho^2)}
        {C^2(1+\rho^2)}.
\]

It follows that

\[
 \frac{c_e^2(1-s^2)}{\lambda_a+\lambda_b}
 \le\frac18\,\frac{1-\rho^2}{1+\rho^2}
 \le\frac18.
 \tag{TR27}
\]

This proves (TR4). Formula (TR26), before this convenient simplification, retains a better source- and edge-dependent constant.

## 5. A direct physical-deficit consequence

The Phase 1 Gaussian allocation result GA9 and GA19, for the same original source and same observation law, states

\[
 \delta_X
 \ge E d_t^2-\operatorname{Var}(m_t),
 \qquad
 E d_t^2\ge\frac{tA}{1+t},
 \tag{TR28}
\]

where \(d_t=E[XX'/C\mid\mathscr Y_t]\). Combining it with (TR4) gives

\[
 \delta_X
 \ge\left(\frac{t}{1+t}-\frac{t^2}{8}\right)A.
 \tag{TR29}
\]

Choosing \(t=1\) proves (TR5). The coefficient in parentheses has its maximum at \(t=1\), since its derivative vanishes when \(t(1+t)^2=4\).

This does not introduce a new source normalization or select an optimized observation. Every deterministic observation set and strengths satisfying the initial \(M\) condition obey the result. A useful large-system lower bound still requires \(A\) itself to remain positive.

## 6. Arbitrary one-terminal source decorations

The theorem extends to a larger actual finite Ising class.

Let an original finite free zero-field ferromagnet contain a retained tree core \(T\). Assume every connected component \(B\) outside the core attaches to at most one core vertex. There may be arbitrary cycles and heterogeneous nonnegative finite couplings inside such components. Only core overlaps are observed.

Take any nonnegative original linear source \(X\). For a component attached at \(x\), global spin flip gives

\[
 E[X_B\mid\sigma_T]=\eta_B\sigma_x,\qquad
 \operatorname{Var}(X_B\mid\sigma_T)=v_B,
 \tag{TR30}
\]

where \(v_B\ge0\) is constant, and GKS gives \(\eta_B=E[X_B\sigma_x]\ge0\) in the auxiliary component-plus-terminal law. A detached component has conditional mean zero and constant variance. The same spin-flip symmetry makes each component's partition factor independent of its sole terminal sign, so integrating it leaves the **original** pair interactions on the core unchanged.

Conditional independence of removed components therefore gives

\[
 P:=E[X\mid\sigma_T]=\sum_{x\in T}v_x\sigma_x,\qquad v_x\ge0,
 \qquad V:=\operatorname{Var}(X\mid\sigma_T)=v_0
 \tag{TR31}
\]

with deterministic \(v_0\). Suppose the support of this exact retained source lies in \(\{a,b\}\), for a core edge \(ab\). Write \(C_*=EP^2\) and \(\alpha=C_*/C\). The exact common-law identities become

\[
 m_t-1=\alpha(m_{*,t}-1),\qquad
 d_t=\alpha d_{*,t},\qquad
 A=\alpha^2A_*,\qquad M=M_*.
 \tag{TR32}
\]

The first two identities follow from conditioning \(X^2\) and \(XX'\) on the two retained spin configurations. The source covariance identity \(EX\sigma_i=EP\sigma_i\), for observed \(i\in T\), proves the last two. No posterior density changes.

Applying (TR4) to \(P\) gives

\[
 \operatorname{Var}(m_t)
 =\alpha^2\operatorname{Var}(m_{*,t})
 \le\frac18t^2\alpha^2A_*
 =\frac18t^2A.
 \tag{TR33}
\]

Thus the original many-spin source obeys the same finite-strength and physical-deficit bounds. If \(C_*=0\), its retained response is constant and \(A=0\), so the assertion is interpreted without division by zero.

This is the already known exact one-terminal transfer combined with the new tree-edge response theorem. The one-terminal reduction itself is not counted as a new result.

### An unobserved corridor

The two source endpoints need not be adjacent in the original tree if the open connecting path, together with all branches attached to its interior, contains no observed vertex and no retained source contribution. Integrating that corridor gives a single effective edge with transmission equal to the product of its original edge transmissions. All retained correlations and the original observed law are preserved. The same theorem then applies to the effective tree.

An observed vertex in the open corridor changes this reduction: it cannot be integrated out while preserving the declared observation. The theorem does not suppress such observations.

### Independent component sums

For an original forest with independent components, the result also adds over components whenever each component satisfies the decorated-edge hypothesis. Conditional simultaneous spin flip in one component kills cross-component source products in \(m(q)\). The actual channels factor between components, so their even variances and their contributions to \(A\) add with the identical squared variance weights. No extra constant is incurred.

## 7. What remains outside the theorem

The overlap pair-Ising property pays the pathwise posterior covariance operator on a tree. That observation alone does not control the source-weighted second kernel in the general GA28 formula. The proof here avoids that gap by the exact single-edge cut and the explicit source/signal identity (TR25).

A positive source with several retained support vertices produces a positive mixture of paths in \(m(q)\). Even on a tree, those path-response terms have shared observations and nontrivial cross terms. The two independent endpoint experiments in (TR13) do not directly represent that general mixture. No pairwise sum of the edge theorem, and no unproved domination of the mixture by the sum of edgewise variances, is used.

The earlier five-spin counterexample to coefficient-one elimination transfer remains valid. It concerns the projected cross response of generated energy terms. This note proves an upper budget for an explicitly specified original-source class, with the original signal \(A\); it does not repair the false universal coefficient-one comparison.

For the critical cubic grid, the retained marginal generally has higher interactions and the exact source predictor is nonlinear. Neither (TR7) nor (TR24) applies there. The discarded-response budget in [retained-response-02.md](retained-response-02.md) remains valid, but its surviving predictor estimate still requires a new argument. The present theorem provides a complete special-geometry case of that missing finite-strength interface, not a solution of the critical conformal-limit problem.

## Source record

The field-comparison inputs are prior results. DSS supplies the entrywise arbitrary-field comparison used in (TR8); the full signed field-envelope Loewner order was already proved in [Phase 1 unit 3.3.2, fourth-cumulant-matrix-and-field-comparison.md, §3](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md). This note does not claim either comparison as new. Its increment is the tree single-edge finite-strength budget with the original source signal, including the exact cut output density and one-terminal transfer.

* [Phase 1 unit 3.3.4, tree-allocation-linear-budget-batch24.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/tree-allocation-linear-budget-batch24.md), T1–T16 and §7: the stronger prior \(\delta_X\ge A/2\) for arbitrary nonnegative forest sources, with the same original \(M\) and \(A\), and its fixed-source limit scope. This source attribution was added in the following continuation; it does not alter (TR4) or the local derivation of (TR5).
* [Phase 1 unit 3.3.6, gaussian-allocation-observation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md), GA4–GA20 and GA27–GA29: the actual Gaussian channel, innovation formula, original deficit and odd-signal lower bound, and the source-weighted kernel left open. These prior results are credited, not re-audited.
* [Phase 1 unit 3.3.6, batch13-two-terminal-source.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch13-two-terminal-source.md), especially its one-terminal starting point and TP19–TP23: exact conditional-source transfer and the need to preserve the generated energy insertion when it is nonconstant.
* Ding, Song and Sun, *A New Correlation Inequality for Ising Models with External Fields*, [arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/pdf/2107.09243): the arbitrary-field entrywise covariance bound. Its precise statement and finite pair-Ising scope were read in the preceding development and reused here without another audit.
* [retained-response-01.md](retained-response-01.md) and [retained-response-02.md](retained-response-02.md): the actual finite-strength obstruction and the bounded residual response budget. Their conclusions are preserved.

The tree representations, density identities, endpoint bounds, and constants used here are derived above. No computation is needed to certify (TR4).
