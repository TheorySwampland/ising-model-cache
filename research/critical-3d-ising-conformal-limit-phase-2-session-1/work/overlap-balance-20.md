# Source-deletion compensation beyond microscopic phase balance

Date: 2026-10-29 UTC. Starting remote main: 9d328408537c028a3687382f527a8eb20de97dbd; own preceding batch: 5aeefa3d4bc57ff6a8d635cee59b7e528b647d8f. Root AGENTS.md and the unit ENTRY.md were read in full. This is a continuation of the original-model response analysis, not an independent audit or a literature-priority claim.

The exact reveal martingale and source-deletion coupling are inherited from AR5–AR11 of [overlap-balance-19.md](overlap-balance-19.md), with the earlier ER22/ER30 and RI19/RI20 provenance retained there. The one-query payment used below is inherited from AR18 and the frozen query bridge. The new contribution is an exact compensation for the loss in AR's harmonic reduction, an order-independent upper obstruction for that harmonic term, and an explicit growing-covariance family in which the compensation pays the response. Sections 6–8 give a complementary rooted conditional-cumulant interface and a precise limitation of localization at the queried root. Their moment manipulations are applications of elementary replica and total-cumulant algebra, not new cumulant identities in general probability.

## 1. Original model and the inherited actual reveal experiment

Let \(H=(V,E)\) be a finite free zero-field ferromagnetic pair-Ising graph. All couplings are finite and nonnegative; remove zero-coupling edges when counting degrees. Let \(X=\sum_iw_i\sigma_i\), where \(w_i\ge0\) and \(X\) is nonzero. For independent original replicas \(\sigma,\tau\), put \(X'=\sum_iw_i\tau_i\) and
\[
\begin{gathered}
q_i=\sigma_i\tau_i,\qquad
C=EX^2,\qquad F=-\tfrac12\kappa_4(X)=C^2\delta_X,\\
T(q)=E[XX'\mid q],\qquad M(q)=E[X^2\mid q],\\
N=ET(q)^2,\qquad R_X=N/C^2,\qquad
G_{ij}=E[\sigma_i\sigma_j],\qquad
\alpha_i=E[X\sigma_i].
\end{gathered}
\tag{AV1}
\]
In particular \(0\le N\le C^2\), by conditional-expectation contraction and independence of the two original replicas.

Use any full coordinate reveal order, including an adaptive order chosen from the past record and independent auxiliary randomness. At a common history \(\mathcal H\), the next site \(i\) has conditional plus probability \(p\), and \(\eta=p(1-p)\). Couple the actual future overlap laws under \(q_i=-1\) and \(q_i=+1\) monotonically, and flip their disagreement coordinates from minus to plus along any monotone path. The coupling and its path are not revealed to the observer.

At a path flip of vertex \(j\), let \(D_+\) and \(D_-\) be its two sign domains with \(j\) omitted. Write \(\mathcal C_D(w)\) for the free source variance in the induced graph \(D\) with couplings \(2J\). The two exact nonnegative source-variance insertion costs are
\[
\Delta_j^\pm
=\mathcal C_{D_\pm\cup\{j\}}(w)
-\mathcal C_{D_\pm}(w).
\tag{AV2}
\]
The source in each expression is the restriction of the same original \(w\). These are the actual conditional kernels, not a replacement dilution or current model.

At the fixed history set
\[
A=E_{\rm coup}\sum_j\Delta_j^+,\qquad
B=E_{\rm coup}\sum_j\Delta_j^-,\qquad S=A+B,
\]
\[
h=E_{\rm coup}\sum_j
\frac{4\Delta_j^+\Delta_j^-}{\Delta_j^++\Delta_j^-},
\tag{AV3}
\]
with a zero summand when its denominator is zero. AR9–AR11 give
\[
F=4\sum E[\eta AB],\qquad
N=\sum E[\eta S^2],\qquad
\mathfrak H:=\sum E[\eta Sh]\le F.
\tag{AV4}
\]
The sums include expectation over the actual histories. The two quantities \(A,B\) are the conditional mean increments after averaging the future geometry. They do not depend on the auxiliary coupling or path, although \(h\) generally does.

## 2. The exact compensation discarded by harmonic reduction

At a history with \(S>0\), define a probability measure \(\Pi\) on the sampled coupling path together with one of its disagreement flips by
\[
\int \varphi\,d\Pi
=\frac1S E_{\rm coup}\sum_j
(\Delta_j^++\Delta_j^-)\,\varphi(j,\text{path}).
\]
It is a source-cost weighting of the auxiliary path experiment, conditional on the same original history. On its positive-mass points put
\[
e=\frac{\Delta_j^+-\Delta_j^-}{\Delta_j^++\Delta_j^-}.
\]
Then
\[
E_\Pi e=\frac{A-B}{S},\qquad
E_\Pi e^2=1-\frac hS.
\tag{AV5}
\]
The first formula is telescoping after the cost weighting. The second is the identity
\((a-b)^2=(a+b)^2-4ab\), summed under the same measure.

It follows exactly that
\[
\boxed{\frac{4AB}{S^2}
=\frac hS+\operatorname{Var}_\Pi(e).}
\tag{AV6}
\]
Equivalently,
\[
\boxed{F=\mathfrak H+\mathfrak V,\qquad
\mathfrak V:=\sum E[\eta S^2\operatorname{Var}_\Pi(e)]\ge0.}
\tag{AV7}
\]
At \(S=0\) assign both terms zero. Thus the Cauchy loss in AR11 is itself an explicit nonnegative contribution to the physical deficit.

This term measures variation of the favored phase among the different source-variance insertions at one common history. Two large costs may favor opposite phases at different flips or in different coupled paths. Their averaged product contributes to \(AB\), although neither individual flip has a large harmonic product. AV7 retains exactly that contribution.

If \(AB=0\) and \(S>0\), then \(E_\Pi e=\pm1\). Since \(-1\le e\le1\), both \(h\) and \(\operatorname{Var}_\Pi(e)\) vanish. Such histories can still have \(\eta S^2>0\). Accordingly AV7 does not discard the zero-payment innovation term \(N_0\) of AR19.

For \(N>0\), give histories mass proportional to \(\eta S^2\), as in AR12. With this odd-innovation-energy probability measure \(\nu_N\),
\[
\boxed{
\frac FN
=E_{\nu_N}\!\left[\frac hS+\operatorname{Var}_\Pi(e)\right]
=E_{\nu_N}\!\left[1-\left(\frac{A-B}{S}\right)^2\right].
}
\tag{AV8}
\]
Either summand can supply a uniform comparison. For example, if a set of histories carries at least a fraction \(a\) of the odd innovation energy and satisfies \(\operatorname{Var}_\Pi(e)\ge b\), then \(N\le (ab)^{-1}F\). The analogous statement applies to their sum. This is a sufficient input, not a proof that such a set exists in the original cubic model.

## 3. An unavoidable harmonic loss on graphs with leaf sources

Assume now that

- every vertex with \(w_j>0\) has degree at most one;
- every vertex with \(w_j=0\) has degree at most three.

These conditions allow cycles among the source-free vertices. The conclusion below is independent of the reveal order, its adaptive choices, the monotone couplings, and the orders of their disagreement flips.

### Lemma AV-A

For this graph and source, set
\[
P_w=\sum_jw_j^2\alpha_j^2.
\]
Then
\[
\boxed{P_w\le\mathfrak H\le2P_w.}
\tag{AV9}
\]
The lower estimate is the specialization of AR15; the new upper estimate shows that no choice within this harmonic construction can recover more than twice this diagonal source quantity.

**Proof.** First suppose \(w_j=0\). Among the two sign domains, at least one contains at most one neighbor of \(j\). If \(j\) has no neighbor in that domain, summing its zero-source spin contributes a factor two. If it has a single neighbor, summing it contributes \(2\cosh(2J_{jv})\), independent of the neighbor's spin. Thus insertion leaves the entire remaining spin marginal and its source variance unchanged. That phase has \(\Delta_j^\pm=0\). Consequently the harmonic summand in AV3 is zero at every source-free flip.

If \(w_j>0\), one of the phases contains no neighbor of \(j\); its insertion cost is exactly \(w_j^2\). In the other phase GKS gives a cost at least \(w_j^2\). For \(a,b\ge c\ge0\), one has \(4ab/(a+b)\ge2c\); if one of \(a,b\) equals \(c\), one also has \(4ab/(a+b)\le4c\). This covers isolated source vertices, where both costs equal \(w_j^2\). Therefore, at every history,
\[
2E_{\rm coup}\sum_{j\in\mathrm{disagreement}}w_j^2
\le h\le
4E_{\rm coup}\sum_{j\in\mathrm{disagreement}}w_j^2.
\tag{AV10}
\]

Define \(L_w(q)=\sum_jw_j^2q_j\). Its predictable increment under the next plus rather than minus observation is
\[
\ell=E[L_w\mid\mathcal H,q_i=+1]
-E[L_w\mid\mathcal H,q_i=-1]
=2E_{\rm coup}\sum_{j\in\mathrm{disagreement}}w_j^2.
\]
Hence \(\ell\le h\le2\ell\). The predictable increment of \(T\) is \(S\). The inherited binary Doob covariance identity gives
\[
\sum E[\eta S\ell]
=\operatorname{Cov}(T,L_w)
=\sum_jw_j^2 E[Tq_j]
=\sum_jw_j^2\alpha_j^2.
\tag{AV11}
\]
The last equality uses original replica independence:
\(E[Tq_j]=E[XX'\sigma_j\tau_j]=\alpha_j^2\).
Multiplying the pointwise bounds by \(\eta S\), and summing, proves AV9. This argument remains valid for adaptive reveal orders because their choices expose no additional spin information. \(\square\)

The zero-source part of this proof also identifies a structural restriction beyond this graph class: a zero-source vertex can contribute a positive same-flip harmonic term only if each sign domain contains at least two of its neighbors. In the cubic lattice this is possible, since the degree is six. The lemma is therefore not a cubic-lattice counterexample; it identifies what the microscopic harmonic term excludes.

## 4. First-query payment versus microscopic effective source count

Remain in the graph class of Lemma AV-A and reveal an arbitrary vertex \(u\) first. Suppose \(\alpha_u>0\). By the inherited one-query identity,
\[
p=\tfrac12,\qquad A=B=\alpha_u^2,\qquad S=2\alpha_u^2,\qquad
F_{\rm first}=N_{\rm first}=\alpha_u^4.
\tag{AV12}
\]
Let
\[
p_u=\sum_jw_j^2G_{uj}^2,\qquad
n_{\rm eff}(u)=\frac{\alpha_u^2}{p_u}
=\frac{(\sum_jw_jG_{uj})^2}{\sum_jw_j^2G_{uj}^2}\ge1.
\]
Because \(E[q_jq_u]=G_{uj}^2\), the increment of \(L_w\) at this first query is \(2p_u\). AV10 therefore yields
\[
\boxed{
\frac1{n_{\rm eff}(u)}
\le\frac hS
\le\min\left\{1,\frac2{n_{\rm eff}(u)}\right\}.
}
\tag{AV13}
\]
The exact physical balance at the same history is \(4AB/S^2=1\). Consequently
\[
\boxed{
\mathfrak V_{\rm first}
\ge\left(1-\frac2{n_{\rm eff}(u)}\right)_+\alpha_u^4.
}
\tag{AV14}
\]
This is not an imbalance of the two actual conditional means: those means are perfectly balanced at the first query. It is the loss caused by demanding that both phase payments occur at the same microscopic insertion.

When \(\alpha_u=0\), all \(w_jG_{uj}\) vanish, the first response is zero, and no ratio is needed.

## 5. A paid family with growing collective covariance

Take the complete binary tree of depth \(d\ge1\), put weight one on each of its \(n=2^d\) leaves and zero elsewhere, and give every edge the same finite coupling \(J\). Put
\[
\theta=\tanh J,\qquad a=2\theta^2,
\]
and assume \(1<a<2\). This is an explicit finite-model condition, with no scaling-exponent assumption.

On a free zero-field tree, writing each child spin as its parent spin times the corresponding independent edge spin gives
\(G_{xy}=\theta^{\operatorname{dist}(x,y)}\). Every leaf has the same source covariance
\[
g_d=1+\sum_{\ell=1}^{d}2^{\ell-1}\theta^{2\ell}
=\frac{a^{d+1}+a-2}{2(a-1)}.
\]
Here \(2^{\ell-1}\) leaves have their last common ancestor with the given leaf at distance \(\ell\) toward the root. Thus
\[
C=ng_d,\qquad
\alpha_o=n\theta^d,\qquad
\alpha_o^4=n^2a^{2d},\qquad
P_w=ng_d^2.
\tag{AV15}
\]
The leaf covariance matrix has constant row sum \(g_d\), so the all-ones vector is an eigenvector with eigenvalue \(g_d\to\infty\). The collective covariance mode genuinely grows; there is no bounded-Perron hypothesis.

Revealing the root first gives \(F\ge\alpha_o^4\). Together with \(N\le C^2\), this proves the fully paid comparison
\[
\boxed{
N\le\left(\frac{g_d}{a^d}\right)^2 F
\le\left(\frac{a}{2(a-1)}\right)^2F.
}
\tag{AV16}
\]
The last inequality follows from \(a-2<0\). This payment is the inherited one-query theorem applied to the explicit tree source; no new forest theorem is being claimed.

For every reveal order and every allowed choice of couplings and paths in AV3, Lemma AV-A and \(N,F\ge\alpha_o^4\) give
\[
\boxed{
\frac{\mathfrak H}{N},\ \frac{\mathfrak H}{F}
\le
\frac{2g_d^2}{n a^{2d}}
\le\frac{a^2}{2(a-1)^2n}\longrightarrow0.
}
\tag{AV17}
\]
For the root-first order specifically, all leaves have the same \(G_{oj}=\theta^d\), so \(n_{\rm eff}(o)=n\). Hence
\[
\boxed{
\mathfrak V_{\rm first}\ge
\left(1-\frac2n\right)_+n^2a^{2d}
\ge
\left(1-\frac2n\right)_+
\left(\frac{2(a-1)}a\right)^2N.
}
\tag{AV18}
\]
For \(d\ge2\), the right side is a uniform positive fraction of \(N\); as \(d\) grows, almost all of the first-query payment is in the compensation term. The family therefore proves that an energy-weighted harmonic lower bound alone cannot be the general route to a response comparison allowing growing collective covariance, even when the underlying graph is a forest and a simple reveal order already pays the comparison.

## 6. A rooted exact phase and conditional-cumulant interface

The remainder applies to an arbitrary finite free zero-field ferromagnetic graph, with the same unrestricted nonnegative source. Fix a root \(u\), and write
\[
A_u(q)=E[X\sigma_u\mid q],\qquad
\mathcal T_u=-\kappa_4(X,X,X,\sigma_u),\qquad
k_u=E[q_uT(q)A_u(q)].
\]
The symbol \(\mathcal T_u\) distinguishes the physical rooted fourth deficit from the conditional source \(T(q)\).

Pin each original replica at \(\sigma_u=\tau_u=+1\) and write their source variables as \(Y,Y'\). Their overlap law is exactly
\(\nu_u=\mu(\,\cdot\mid q_u=+1)\). Equivalently, this is the law of the relative overlap \(q_uq_x\) under the unpinned original experiment. Put
\[
D_+=\{x:q_x=+1\},\qquad D_-=\{x:q_x=-1\}.
\]
Conditional on this rooted overlap, the first-replica spins form a doubled-coupling plus-domain model with the root positively pinned and an independent free doubled-coupling minus-domain model. If \(Y_+\) and \(Y_-\) are their restricted source variables, then
\[
Y=Y_++Y_-,\qquad Y'=Y_+-Y_-.
\]
Write
\[
A=E[Y_+\mid q]=A_u(q),\qquad
C_+=E[Y_+^2\mid q],\qquad C_-=E[Y_-^2\mid q].
\]
The even second moment \(C_+\) is also the free plus-domain source variance: conditioning the root of a zero-field domain at plus does not change even moments. Therefore these \(C_\pm\) are precisely the original free-domain quantities. In particular
\[
E_{\nu_u}A=\alpha_u,\quad
E_{\nu_u}(C_+-C_-)=\alpha_u^2,\quad
k_u=E_{\nu_u}[A(C_+-C_-)].
\tag{AV19}
\]
On the root-positive fiber, \(A\) and \(C_+\) are increasing and \(C_-\) is decreasing. These signs follow from the GKS domain monotonicity and the original overlap FKG law already used in LI and ST20a–ST20b.

For two independent copies of an arbitrary integrable variable with three moments,
\[
\kappa_3(Y)
=\tfrac12E[(Y-Y')^2(Y+Y'-2EY)].
\]
Applying the conditional domain decomposition gives
\(\kappa_3(Y)=4\operatorname{Cov}_{\nu_u}(A,C_-)\).
Also
\(\kappa_3(Y)=-\mathcal T_u+2\alpha_u^3\).
Consequently, with
\[
P_u=\operatorname{Cov}_{\nu_u}(A,C_+)\ge0,\qquad
Q_u=-\operatorname{Cov}_{\nu_u}(A,C_-)\ge0,
\]
one has the exact identities
\[
\boxed{
\mathcal T_u/2=\alpha_u^3+2Q_u,\qquad
k_u=\alpha_u^3+P_u+Q_u.
}
\tag{AV20}
\]
Thus the remaining rooted problem is a comparison of the two actual phase covariances, with the nonzero \(\alpha_u^3\) term retained.

For a free induced domain \(D\) containing \(u\), let
\[
\mathcal T^{D,2J}_u
=-\kappa_4^{D,2J}(X_D,X_D,X_D,\sigma_u),
\qquad
\mathcal H_u=E_{\nu_u}\mathcal T^{D_+,2J}_u.
\]
Every source in this definition is the restriction of the original source; the averaging law remains the actual rooted overlap law. Then
\[
\boxed{3k_u=\mathcal T_u/2+\mathcal H_u.}
\tag{AV21}
\]

**Proof.** Let \(m_3=E[X^3\sigma_u]=EY^3\). Independence of the two pinned replicas and the conditional domain decomposition give
\[
E_{\nu_u}[AC_-]=(m_3-C\alpha_u)/4.
\]
Indeed \(E[(Y-Y')^2(Y+Y')]=2(m_3-C\alpha_u)\), whereas its conditional expectation is \(8AC_-\). Within the root-positive domain,
\[
\mathcal T^{D_+,2J}_u
=3AC_+-E[Y_+^3\mid q].
\]
Since \(m_3=E_{\nu_u}[E(Y_+^3\mid q)+3AC_-]\), averaging gives
\[
\mathcal H_u
=3E_{\nu_u}[A(C_++C_-)]-m_3
=3k_u+(m_3-3C\alpha_u)/2.
\]
The last term is \(-\mathcal T_u/2\), proving AV21. \(\square\)

The inherited positively pinned GHS inequality, applied in each plus domain as in CY21, gives
\[
\mathcal H_u\ge2E_{\nu_u}A^3\ge0.
\]
It does not give the needed upper comparison. A sufficient rooted bound is
\[
\mathcal H_u\le\frac{3L-1}{2}\mathcal T_u,
\]
which by AV21 is exactly \(k_u\le L\mathcal T_u/2\). This retains a positive domain-fourth-cumulant quantity suitable for a conditional current representation. It does not identify the resulting domain-current mixture with any independent original current law.

## 7. The summed fourth-cumulant identity and coarsening scope

For the unrooted full-overlap experiment, define
\[
F_\pm(q)=-\tfrac12\kappa_4^{D_\pm,2J}(X_{D_\pm}).
\]
Conditional on \(q\), the two domains are independent and centered, so
\[
E[X^4\mid q]=3M(q)^2-2(F_+(q)+F_-(q)).
\]
Together with the inherited \(N=F+\operatorname{Var}M\), this gives
\[
\boxed{
E(F_++F_-)=F+\tfrac32\operatorname{Var}M,\qquad
3N=F+2E(F_++F_-).
}
\tag{AV22}
\]
This is the law of total cumulance applied to the actual domains. It is recorded as an exact alternative budget, not as a new total-cumulant principle.

The same relation follows by summing AV21 with source weights:
\[
T(q)=\sum_u w_uq_uA_u(q),\quad
N=\sum_u w_uk_u,\quad
\sum_u w_u\mathcal T_u=2F,\quad
\sum_u w_u\mathcal H_u=2E(F_++F_-).
\tag{AV23}
\]
The last equality uses global overlap flip to pass from each rooted \(\nu_u\) to its root-aligned domain under the full law, and contracts the rooted cumulant over all marks in that domain.

Thus an annealed comparison \(E(F_++F_-)\le bF\) would give \(N\le(1+2b)F/3\). No such graph-general uniform upper comparison has been paid here. Its left side includes actual conditional fourth cumulants in doubled domains; it is not bounded by replacing those domains with the all-aligned doubled graph.

For partial observed sets keeping \(u\), ST20a–ST20b give \(k_{u,I}\le k_{u,\mathrm{full}}\), even when source sites are hidden. Therefore a paid full bound from AV21 transfers to those partial mixed responses. The partial posterior is generally not a single free-domain pair-Ising law. In particular, the formal quantity \(3k_{u,I}-\mathcal T_u/2\) must not be identified with a nonnegative conditional domain cumulant without a separate representation.

## 8. A pendant edge transports the entire rooted ratio

Take any original graph and source, choose an old vertex \(v\), and attach a new zero-source leaf \(u\) by an edge with \(\theta=\tanh J\in(0,1)\). The source is wholly in the old graph. Then
\[
\boxed{
\alpha_u=\theta\alpha_v,\qquad
\mathcal T_u=\theta\mathcal T_v,\qquad
k_u=\theta k_v,\qquad
\mathcal H_u=\theta\mathcal H_v.
}
\tag{AV24}
\]

**Proof.** One original replica can be sampled by keeping the entire old law and setting \(\sigma_u=\varepsilon\sigma_v\), where \(\varepsilon\) is independent with mean \(\theta\). This gives the first two identities. For two replicas let \(\xi=\varepsilon\varepsilon'\), so \(q_u=\xi q_v\). The variable \(\xi\) is independent of the old two-replica experiment and has mean \(\theta^2\). Conditional on the full new overlap,
\[
T_{\rm new}=T_{\rm old},\qquad
A_u=\frac{2\theta}{1+\theta^2}\,1_{\{\xi=+1\}}A_v.
\]
Therefore
\[
k_u=\frac{2\theta}{1+\theta^2}P(\xi=+1)k_v
=\theta k_v.
\]
The final identity follows from AV21. Zero coupling gives all four new-root quantities zero; no ratio is then taken. \(\square\)

Where \(\mathcal T_v>0\), the ratios \(k_u/\mathcal T_u\) and \(\mathcal H_u/\mathcal T_u\) are exactly the old rooted ratios, through an arbitrarily weak new edge. Consequently a uniform theorem whose constant depends only on the total incident coupling at the queried root would already bound the rooted ratio on every surrounding graph. Weak coupling at a newly appended queried root does not itself provide the missing payment. This is a transport obstruction to that localization argument, not a counterexample to the possible existence of a graph-general constant.

## 9. What is paid, and the original cubic input still required

AV7 exactly restores the contribution discarded by AR's harmonic reduction. AV9 and AV17 show that no selection of reveal order or microscopic monotone coupling can rescue that harmonic term on the stated leaf-source graph class. AV18 pays the compensation directly on a family with an unbounded collective covariance eigenvalue. Its uniform response estimate uses a root that remains macroscopically correlated with the collective source, and is not asserted for the prescribed compact-source critical cubic scaling family.

For that original family, a sufficient reveal input is an odd-innovation-energy lower bound for
\[
\frac hS+\operatorname{Var}_\Pi(e),
\]
or a direct estimate of \(4AB/S^2\), with the common history and the zero-payment histories retained. A harmonic lower bound alone is an unnecessarily restrictive target. The rooted alternative is an actual averaged domain-cumulant comparison in AV21 or AV22. Neither route currently has a paid uniform original-cubic estimate, and the pendant identity explains why a weak local queried-root coupling cannot supply one by itself.

The source-deletion coupling, binary martingale identities, query payment, GKS/GHS inequalities, and ST20 scalar coarsening are inherited and attributed above. The compensation identity, the order-independent harmonic upper obstruction, and their explicit growing-covariance realization were developed by the signal contributor. The rooted pin-replica phase identities AV19–AV20 were supplied by the root contributor; the averaged domain-cumulant formulation AV21–AV23 and pendant transport were developed jointly in this continuation. The exact moment algebra is elementary and carries no literature-priority claim. No numerical sweep, independent audit, posterior-law substitution, critical Binder lower bound, or conformal-limit conclusion is used or claimed.
