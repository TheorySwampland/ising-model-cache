# Disagreement-set order and the two-terminal variance sign

Date: 2026-10-27. Phase 2, session 1. Author development; no separate independent review was commissioned. The finite proof is complete. No claim of literature priority is made. The original critical three-dimensional scaling-limit conjunction remains open.

## Result

**Provenance correction, continuation batch.** The two-terminal conditional-variance sign and the full signed envelope covariance comparison already follow from [frozen Phase 1 unit 3.3.2, fourth-cumulant-matrix-and-field-comparison.md, Sections 2--3](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), blob 0737ca3d32e3fbb2078b86e61830b2560bdb92c7. That original was read in full in the fourth batch. The older unit 3.3.6 gap is therefore a cross-unit reconciliation, not a newly established sign theorem here. This manuscript retains its disagreement-set representation, stochastic domination proof, and explicit retained-source coefficient applications. See [provenance-01.md](provenance-01.md).

This note gives a disagreement-set proof and source application of the specifically recorded Phase 1 question **“The stronger two-terminal conditional-variance sign”**. For any finite zero-field pairwise Ising ferromagnet, two retained terminal spins \(a,b\), and a nonnegative interior source \(X=\sum_iw_i\sigma_i\),

\[
\operatorname{Var}(X\mid \sigma_a=\sigma_b=+1)
\leq
\operatorname{Var}(X\mid \sigma_a=+1,\sigma_b=-1).
\tag{DG1}
\]

In the Phase 1 two-terminal elimination notation, this is exactly \(\nu_1\leq0\). It improves the retained quadratic-source bound from \(0\leq\Lambda_{ab}\leq4v_av_b\) to \(0\leq\Lambda_{ab}\leq2v_av_b\). Arbitrary interior cycles, heterogeneous finite nonnegative pair couplings, and arbitrary numbers of interior spins are permitted.

The proof gives a stronger finite-volume field comparison. If \(g\in\mathbb R^V\) and \(H_i\geq|g_i|\) at every site, then

\[
\operatorname{Cov}_{H}(\sigma_i,\sigma_j)
\leq
\operatorname{Cov}_{g}(\sigma_i,\sigma_j),
\qquad i,j\in V.
\tag{DG2}
\]

More fundamentally, the disagreement set of two independent replicas in field \(H\) is stochastically dominated, under set inclusion, by the disagreement set in field \(g\). This is a lower comparison at a nonnegative field dominating the absolute comparison field. Its direction and reference field differ from the Ding–Song–Sun zero-field upper comparison used in Phase 1.

The proof uses GKS, finite FKG, an exact two-replica decomposition, and two auxiliary free spins. GKS is never applied to the signed-field model. [The companion development](replica-boundary-moment.md) derives the all-occurrence even replica-moment and symmetrized-pressure consequences from the same disagreement-set order.

## 1. Model and partition convention

Let \(V\) be finite and

\[
\mu_h(\sigma)=Z_V(J,h)^{-1}
\exp\!\left(\sum_{\{i,j\}\subset V}J_{ij}\sigma_i\sigma_j
+\sum_{i\in V}h_i\sigma_i\right),
\qquad J_{ij}\geq0,
\tag{DG3}
\]

with every parameter finite. Absent edges have coupling zero. For \(S\subseteq V\), \(Z_S(J,h)\) is the unnormalized partition function of the induced model, retaining edges wholly in \(S\) and restricting fields to \(S\). Set \(Z_\varnothing=1\). The notation \(2J\) doubles every retained pair coupling. All finite spin laws and disagreement-set weights below are strictly positive.

The two classical inputs are:

* GKS: with nonnegative fields and ferromagnetic couplings, every spin monomial has nonnegative expectation, and any two spin monomials have nonnegative covariance.
* Finite FKG: a positive weight \(W\) on subsets with \(W(S\cup T)W(S\cap T)\geq W(S)W(T)\) makes increasing functions positively correlated.

Their primary references are listed in §8. The domain comparison, replica likelihood order, and their applications are proved below.

## 2. Domain supermodularity

**Lemma 1.** If \(J,h\geq0\), then

\[
Z_{S\cup T}(J,h)Z_{S\cap T}(J,h)
\geq Z_S(J,h)Z_T(J,h)
\qquad(S,T\subseteq V).
\tag{DG4}
\]

**Proof.** Define, using uniform independent signs on all of \(V\),

\[
F(\theta)=\log\mathbb E_{\mathrm{unif},V}
\exp\!\left(\sum_e\theta_e\sigma_e+\sum_i\theta_i\sigma_i\right),
\]

where \(\sigma_e=\sigma_i\sigma_j\) for \(e=\{i,j\}\) and every coordinate of \(\theta\) is nonnegative. Differentiating the finite partition function and using GKS gives

\[
\partial_\alpha F=\langle\sigma_\alpha\rangle_\theta\geq0,
\qquad
\partial_\alpha\partial_\beta F
=\operatorname{Cov}_\theta(\sigma_\alpha,\sigma_\beta)\geq0.
\tag{DG5}
\]

Thus \(F(u\vee v)+F(u\wedge v)\geq F(u)+F(v)\). For example, start at \(u\wedge v\), split the increases into the disjoint coordinate sets leading to \(u\) and \(v\), and integrate the nonnegative mixed derivatives over the resulting coordinate rectangles.

Put \(\theta_e(S)=J_e\mathbf1_{\{e\subseteq S\}}\) and \(\theta_i(S)=h_i\mathbf1_{\{i\in S\}}\). Then

\[
\theta(S\cap T)=\theta(S)\wedge\theta(T),
\qquad
\theta(S\cup T)\geq\theta(S)\vee\theta(T).
\tag{DG6}
\]

An edge with its endpoints in opposite set differences explains the possible strict inequality in the second formula. Coordinatewise monotonicity of \(F\) pays those extra edges. Therefore

\[
F(\theta(S\cup T))+F(\theta(S\cap T))
\geq F(\theta(S))+F(\theta(T)).
\]

Now \(F(\theta(S))=\log Z_S(J,h)-|S|\log2\). The cardinality terms cancel, proving (DG4). Empty and disconnected domains, as well as zero couplings, are included. ∎

The same inequality holds for the function \(S\mapsto Z_{V\setminus S}(J,h)\), because complementation exchanges union and intersection.

## 3. Exact disagreement-set law

Let \(\sigma,\tau\) be independent with law \(\mu_h\), and set

\[
D=\{i\in V:\sigma_i\neq\tau_i\},\qquad A=V\setminus D.
\]

For fixed \(D\), the second replica equals minus the first on \(D\), and equals the first on \(A\). In the sum of their Hamiltonians, every edge crossing \(D,A\) cancels. Edges within either set have coupling \(2J\). Fields cancel on \(D\), while the fields on \(A\) become \(2h\). Hence

\[
\pi_h(D):=\mathbb P_h(D)
=\frac{W_h(D)}{Z_V(J,h)^2},
\qquad
W_h(D)=Z_D(2J,0)Z_A(2J,2h).
\tag{DG7}
\]

There is no missing multiplicity: \(D\) and the first replica determine the second. Summing the displayed product over \(D\) gives exactly the two-replica partition function.

Conditional on \(D\), the first replica on \(D\) has the free zero-field induced Ising law at couplings \(2J\). It is independent of its restriction to \(A\), which has couplings \(2J\) and fields \(2h\). This factorization holds even when \(h\) is signed.

For \(H\geq0\), apply Lemma 1 to the two factors in \(W_H\), with complementation for the second. It follows that

\[
W_H(S\cup T)W_H(S\cap T)\geq W_H(S)W_H(T).
\tag{DG8}
\]

Thus **\(\pi_H\) is an FKG measure on subsets whenever \(H\geq0\)**. No association claim is needed for a signed-field disagreement law.

## 4. Increasing likelihood ratio from two auxiliary spins

Write

\[
p=(H+g)/2\geq0,\qquad q=(H-g)/2\geq0,
\qquad H=p+q,\quad g=p-q.
\tag{DG9}
\]

For each agreement set \(A\), introduce distinct auxiliary spins \(a,b\). On \(A\cup\{a,b\}\), use zero external fields, interior couplings \(2J\), no \(ab\) edge, and

\[
J^{\mathrm{aux}}_{ai}=2p_i,\qquad
J^{\mathrm{aux}}_{bi}=2q_i
\quad(i\in A).
\tag{DG10}
\]

Let \(r_A=\langle\sigma_a\sigma_b\rangle^{\mathrm{aux}}\). GKS and finite full support give \(0\leq r_A<1\). Disconnected terminals simply give \(r_A=0\).

Fixing the auxiliary signs to \(++\) produces exactly the field \(2H\) on \(A\). Fixing them to \(+-\) produces \(2g\). Global spin-flip symmetry gives equal weights for \(++\) and \(--\), and for \(+-\) and \(-+\). Therefore

\[
\frac{Z_A(2J,2g)}{Z_A(2J,2H)}
=\frac{1-r_A}{1+r_A}.
\tag{DG11}
\]

For \(A\subseteq B\), GKS domain monotonicity in this zero-field auxiliary graph gives \(r_A\leq r_B\). On a common vertex set, this amounts to increasing from zero every coupling incident to \(B\setminus A\); isolated-spin factors cancel from the terminal correlation. Since \(r\mapsto(1-r)/(1+r)\) decreases,

\[
L(D):=\frac{Z_{V\setminus D}(2J,2g)}
{Z_{V\setminus D}(2J,2H)}
=\frac{1-r_{V\setminus D}}{1+r_{V\setminus D}}
\tag{DG12}
\]

is increasing in \(D\), and is strictly positive.

The \(Z_D(2J,0)\) factors cancel from the likelihood ratio in (DG7), giving

\[
\pi_g(D)=\frac{L(D)}{\mathbb E_{\pi_H}L}\,\pi_H(D).
\tag{DG13}
\]

For every increasing real set function \(F\), FKG under \(\pi_H\) yields

\[
\boxed{
\mathbb E_{\pi_g}F-\mathbb E_{\pi_H}F
=\frac{\operatorname{Cov}_{\pi_H}(F,L)}
{\mathbb E_{\pi_H}L}\geq0.}
\tag{DG14}
\]

This is the stochastic order \(D_H\preceq D_g\). The association step is entirely under the nonnegative-field reference measure.

## 5. Covariance and its positive remainder

Write \(G_D^{(2J)}(i,j)\) for the free zero-field two-point function in \(D\), and define the set function

\[
F_{ij}(D)=
\begin{cases}
G_D^{(2J)}(i,j),&i,j\in D,\\
0,&\text{otherwise}.
\end{cases}
\]

It is nonnegative and increasing. Once both marks enter the domain, GKS domain monotonicity applies. Before then the function vanishes. The diagonal convention is \(G_D(i,i)=1\).

Replica independence and (DG7) give

\[
\begin{aligned}
\operatorname{Cov}_h(\sigma_i,\sigma_j)
&=\frac12\mathbb E_h[(\sigma_i-\tau_i)(\sigma_j-\tau_j)]\\
&=2\mathbb E_{\pi_h}F_{ij}(D).
\end{aligned}
\tag{DG15}
\]

Consequently (DG14) proves (DG2), together with

\[
\boxed{
\operatorname{Cov}_g(\sigma_i,\sigma_j)
-\operatorname{Cov}_H(\sigma_i,\sigma_j)
=\frac{2\operatorname{Cov}_{\pi_H}(F_{ij},L)}
{\mathbb E_{\pi_H}L}\geq0.}
\tag{DG16}
\]

For any two nonnegative source vectors \(u,v\), summation gives

\[
\operatorname{Cov}_{H}\!\left(\sum_i u_i\sigma_i,\sum_jv_j\sigma_j\right)
\leq
\operatorname{Cov}_{g}\!\left(\sum_i u_i\sigma_i,\sum_jv_j\sigma_j\right).
\tag{DG17}
\]

For \(X=\sum_iw_i\sigma_i\), \(w_i\geq0\), put
\(F_X(D)=\sum_{i,j\in D}w_iw_jG_D^{(2J)}(i,j)\). Then

\[
\operatorname{Var}_gX-\operatorname{Var}_HX
=\frac{2\operatorname{Cov}_{\pi_H}(F_X,L)}
{\mathbb E_{\pi_H}L}\geq0.
\tag{DG18}
\]

This proves entrywise and positive-source comparisons. No Loewner order for arbitrary signed sources is used or asserted.

## 6. Two-terminal coefficient

Consider a finite zero-field branch with interior \(B\) and distinct terminals \(a,b\). Upon fixing the terminals, its interior fields are

\[
h_i^{++}=J_{ia}+J_{ib},\qquad
h_i^{+-}=J_{ia}-J_{ib}.
\]

Thus \(h_i^{++}\geq|h_i^{+-}|\), and (DG18) proves (DG1). An optional terminal edge changes only a constant under each conditioning.

For \(X_B=\sum_{i\in B}w_i\sigma_i\), \(w_i\geq0\), global spin flip implies

\[
\begin{aligned}
\mathbb E(X_B\mid\sigma_a,\sigma_b)&=\eta_a\sigma_a+\eta_b\sigma_b,\\
\operatorname{Var}(X_B\mid\sigma_a,\sigma_b)&=\nu_0+\nu_1\sigma_a\sigma_b.
\end{aligned}
\tag{DG19}
\]

The finite GKS argument already in TP gives \(\eta_a,\eta_b\geq0\), and
\(\nu_1=u_1-2\eta_a\eta_b\) with \(u_1\geq0\). Combining this lower bound with (DG1) gives

\[
\boxed{-2\eta_a\eta_b\leq\nu_1\leq0.}
\tag{DG20}
\]

The positive remainder also identifies the coefficient exactly:

\[
-\nu_1
=\frac{\operatorname{Cov}_{\pi_{++}}(F_{X_B},L)}
{\mathbb E_{\pi_{++}}L}\geq0,
\tag{DG21}
\]

where the disagreement experiment is on the branch interior and \(L\) compares its \(+-\) and \(++\) fields. Indeed the variance difference in (DG18) is
\((\nu_0-\nu_1)-(\nu_0+\nu_1)=-2\nu_1\), so its factor of two cancels.

This answers the precise question recorded in Phase 1 unit 3.3.6, [batch13-two-terminal-source.md, §7, TP28](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch13-two-terminal-source.md). That source retained \(\nu_1\leq0\) as open and proved only
\(\nu_1\leq2g\min(\eta_a^2,\eta_b^2)\). Its finite search did not prove the sign. The frozen 3.3.2 conditional-covariance theorem already proves the sign across units; (DG14) supplies the disagreement-set formulation used here.

## 7. Retained-source consequence

Retain a nonempty spin set \(R\), with every connected component of its complement attached to at most two retained vertices. This is precisely TP's finite elimination hypothesis. Integrating a complementary component produces an ordinary ferromagnetic pair interaction on \(R\); denote the actual marginal expectation by \(\mathbb E_R\).

For the complete nonnegative source \(X\), write

\[
X_*=\mathbb E(X\mid\sigma_R)=\sum_{a\in R}v_a\sigma_a,\qquad
v_a=w_a+\sum_{B:\,a\in\partial_RB}\eta_{B,a}\geq0.
\]

Conditional independence of removed components gives, for \(Q_R=\mathbb E(X^2\mid\sigma_R)\),

\[
Q_R=X_*^2+\sum_B\nu_{B,0}
+\sum_{B:\,\partial_RB=\{a_B,b_B\}}\nu_{B,1}\sigma_{a_B}\sigma_{b_B}.
\tag{DG22}
\]

Set \(C=\mathbb E X^2\), and for each unordered retained pair define

\[
\Lambda_{ab}=2v_av_b+
\sum_{B:\,\partial_RB=\{a,b\}}\nu_{B,1}.
\]

Because \(\eta\geq0\),
\(\sum_{B:\,\partial_RB=\{a,b\}}\eta_{B,a}\eta_{B,b}\leq v_av_b\).
Using both sides of (DG20),

\[
\boxed{
0\leq\Lambda_{ab}\leq2v_av_b,\qquad
Q_R-C=\sum_{a<b}\Lambda_{ab}(\sigma_a\sigma_b-G_{ab}).}
\tag{DG23}
\]

This improves the old TP15 upper constant by two. GKS in the actual retained pair ferromagnet gives, for every retained spin monomial \(\sigma_T\),

\[
0\leq\operatorname{Cov}_R(Q_R,\sigma_T)
\leq\operatorname{Cov}_R(X_*^2,\sigma_T).
\tag{DG24}
\]

For an even monomial each coefficient multiplies a nonnegative GKS covariance. Empty and odd monomials give zero. The full original source and its original normalization are retained.

In TP's allocation convention let \(q_i=\sigma_i\tau_i\) for two independent original replicas, \(m=\mathbb E(X^2/C\mid q)\), and let \(m_*\) be the corresponding retained-source variable normalized by \(C_*=\mathbb E_R X_*^2>0\). Set \(\alpha=C_*/C\). Replica independence and (DG24) give

\[
\boxed{
0\leq\mathbb E[(m-1)q_T]
\leq\alpha\,\mathbb E[(m_*-1)q_T].}
\tag{DG25}
\]

The old TP24 upper coefficient was \(2\alpha\). Thus at zero strength in the same Gaussian allocation channel the TP25 initial source-Hessian consequence improves to

\[
\|H^m(0)\|_{\mathrm{HS}}^2
\leq\alpha^2\|H^{m_*}(0)\|_{\mathrm{HS}}^2.
\tag{DG26}
\]

The old squared coefficient was \(4\alpha^2\). If \(C_*=0\), full support and positivity force \(v=0\), hence every \(\nu_1=0\) by (DG20), so the retained even source is constant without dividing by \(C_*\).

The energy insertion in (DG22) remains present. These coefficient and zero-strength bounds do not by themselves order finite-strength posterior variances, whose exact expressions contain the reciprocal common output density. No all-strength comparison is inferred.

## 8. Source and remaining target

The designated Phase 2 entry, full original problem, and input notes were read in full. Phase 1 sources were read at immutable commit ad44e35149b82033b1705c47aabe30227b469c73:

* [Unit 3.3.6 TP manuscript](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch13-two-terminal-source.md), especially TP3, TP6–16, and TP24–28. Its elimination identities and original bounds are credited as prior work.
* [Unit 3.3.2 fourth-cumulant matrix and field comparison](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), Sections 2--3. The full original, read in the fourth batch, already proves the signed two-terminal and envelope covariance order. This corrects the first-batch attribution, without changing its disagreement-set proof or coefficient consequences.
* [Unit 3.3.6 batch 13 direction](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch13-direction-and-intake.md), §4. The recorded stronger-sign gap motivated the new representation.
* [Unit 3.3.3 exact singleton transport](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/exact-singleton-product-transport.md), all sections. Its Theorem 1 already proves \(D(u;P)\geq G_{uw}D(w;P)\) for every odd occurrence list and passes to the prescribed critical free state. The older one-leg gap in the frontier is therefore already closed across Phase 1 units; that inequality is not new session output. Its fixed-root factor does not pay the remaining relative spatial modulus.

Classical inputs:

* D. G. Kelly and S. Sherman, *General Griffiths' Inequalities on Correlations in Ising Ferromagnets*, Journal of Mathematical Physics **9** (1968), 466–484, [DOI 10.1063/1.1664600](https://doi.org/10.1063/1.1664600). Only the finite GKS statements explicitly given in §1 are used.
* C. M. Fortuin, P. W. Kasteleyn and J. Ginibre, *Correlation Inequalities on Some Partially Ordered Sets*, Communications in Mathematical Physics **22** (1971), 89–103, [DOI 10.1007/BF01651330](https://doi.org/10.1007/BF01651330), [primary PDF](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf). Only finite distributive-lattice association is imported.

The complete proof is analytic. One source-optimized floating discovery run on finite graphs with three through eight interior spins found no positive \(\nu_1\), and only informed route selection. It is not a sign certificate; no numerical sample is used as a proof premise.

The finite comparison applies to actual conditional Ising laws in boxes whenever the compared field vectors satisfy \(H\geq|g|\). Any specified limiting pair of measures inherits the fixed-coordinate covariance inequality when the corresponding moments converge. The companion development makes the conditional-boundary passage and higher replica-moment extension precise.

For the full research target, the useful next question is whether the negative generated energy coefficient or the positive covariance in (DG21) can produce a source-scale lower bound in the actual critical geometry. General three-dimensional exteriors have more than two attachments, generate higher interactions, and have nonlinear conditional means. Even in the two-terminal class, the finite-strength reciprocal-density cost is not paid by the coefficient order. A positive normalized fourth-defect floor, pure-power normalization, full-sequence convergence, and Möbius covariance remain open.

