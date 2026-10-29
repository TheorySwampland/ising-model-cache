# Source-local overlap oscillations and the retained current gain

Nineteenth exploration batch for phase-2-session-1. Date: 2026-10-29 UTC. Starting published main: `c2dee357a8aec69ab20467a588e44bd14622b964`; own preceding batch: `ab8d2bbfa87bde96c8da181ec60da16875abf0a5`. This note continues the actual conditional source interfaces EI in [overlap-source-17.md](overlap-source-17.md). The GHS and current inputs retain their provenance in [overlap-block-17.md](overlap-block-17.md). The LI results below are author derivations without an independent audit.

## 1. Main result: a local source energy on an arbitrary graph

Let \(V\) be any finite free zero-field ferromagnetic pair-Ising graph with finite couplings \(J_{xy}\ge0\). Take the actual source and replicas
\[
X=\sum_iw_i\sigma_i,\quad X'=\sum_iw_i\tau_i,\quad w_i\ge0,\quad w\ne0,
\quad q_i=\sigma_i\tau_i,
\]
\[
C=EX^2,\quad T(q)=E[XX'\mid q],\quad N=ET^2,
\quad F=\frac{3C^2-EX^4}{2}=C^2\delta_X,
\quad K_{ij}=G_{ij}^2.
\tag{LI1}
\]
For each vertex \(i\), define \(d_i\) to be the maximal increase of the actual odd numerator \(T\) when only \(q_i\) changes from minus to plus. Section 3 expresses this in terms of two explicit free-domain source-variance insertion costs. Then
\[
\boxed{N\le\frac14d^{\mathsf T}Kd.}
\tag{LI2}
\]
This holds on every finite original graph, with no restriction on cycles or on a spin-covariance norm. It is an upper certificate, not by itself a uniform response/deficit comparison. Its exact required source-energy condition is
\[
d^{\mathsf T}Kd\le4LF
\quad\Longrightarrow\quad R_X=N/C^2\le L\delta_X.
\tag{LI3}
\]

There is a fully explicit two-point upper envelope. Let \(\widehat G\) be the spin correlation matrix on the same graph with all couplings doubled, and put \(\widehat g=\widehat G w\). Then
\[
\boxed{0\le d_i\le w_i^2+\widehat g_i^2,\qquad
N\le\frac14(w^{\circ2}+\widehat g^{\circ2})^{\mathsf T}
K(w^{\circ2}+\widehat g^{\circ2}).}
\tag{LI4}
\]
The exact deletion profile \(d\) is the primary quantity. The doubled correlation envelope can be much larger because it discards a pinned-variance cancellation.

## 2. Association of the actual overlap law

Write \(\mathcal Z_D\) for the unnormalized free Ising partition function on the induced set \(D\), at couplings \(2J\). The actual overlap law, with \(A=\{i:q_i=+1\}\), has weight proportional to
\[
\mathcal Z_A\mathcal Z_{V\setminus A}.
\tag{LI5}
\]
The set function \(D\mapsto\log\mathcal Z_D\) is supermodular. One direct verification is to add a vertex \(i\) and observe
\[
\frac{\mathcal Z_{D\cup\{i\}}}{\mathcal Z_D}
=2E_D\cosh\!\left(\sum_{j\in D}2J_{ij}\sigma_j\right).
\]
Expand the hyperbolic cosine as a product of coshes times a sum of even spin monomials with nonnegative coefficients. On enlarging \(D\), the old even correlations increase by GKS, new terms are nonnegative, and the new cosh factors are at least one. The displayed ratio is therefore increasing in \(D\), which is the discrete marginal-increment criterion for supermodularity. Complementation preserves its lattice inequality. Thus LI5 is log-supermodular, and the finite FKG theorem gives association of the original overlap law.

Here is the elementary consequence used below. If a real function \(H(q)\) has coordinate oscillations at most \(d_i\), then both
\[
L(q)+H(q),\qquad L(q)-H(q),\qquad L(q)=\frac12\sum_i d_iq_i,
\]
are increasing. Association gives
\[
0\le\operatorname{Cov}(L+H,L-H)=\operatorname{Var}L-\operatorname{Var}H.
\]
Replica independence implies \(Eq_i=0\) and \(E q_iq_j=K_{ij}\). Consequently
\[
\boxed{\operatorname{Var}H\le\frac14d^{\mathsf T}Kd.}
\tag{LI6}
\]
This uses the covariance of the original overlap, not a separately generated current coloring. Since \(ET=0\), LI6 gives LI2 once its coordinate increments are identified.

## 3. The exact local increment is a sum of two variance costs

Fix \(i\) and an assignment \(s=q_{V\setminus\{i\}}\). Let \(D_+(s)\) and \(D_-(s)\) be its plus and minus sets. For either sign \(\varepsilon\), use the original couplings doubled on the indicated free induced graph, and define
\[
C_\varepsilon(s)=E_{D_\varepsilon(s),2J}
\left(\sum_{x\in D_\varepsilon(s)}w_x\sigma_x\right)^2,
\]
\[
C_{\varepsilon,i}(s)=E_{D_\varepsilon(s)\cup\{i\},2J}
\left(w_i\sigma_i+\sum_{x\in D_\varepsilon(s)}w_x\sigma_x\right)^2,
\quad
\Delta_i^\varepsilon(s)=C_{\varepsilon,i}(s)-C_\varepsilon(s).
\tag{LI7}
\]
Empty domains are allowed. GKS and nonnegative weights give \(\Delta_i^\varepsilon\ge0\). Conditional on the actual overlap, the two sign domains are independent, and \(XX'=X_+^2-X_-^2\). Therefore
\[
\boxed{
T(q_i=+1,s)-T(q_i=-1,s)
=\Delta_i^+(s)+\Delta_i^-(s)\ge0,
\quad
d_i=\max_s\{\Delta_i^+(s)+\Delta_i^-(s)\}.
}
\tag{LI8}
\]
This both proves monotonicity of the actual odd numerator and gives its exact coordinate oscillation. The profile is expressed entirely in free-domain two-point source variances, without replacing the conditional law or estimating \(|XX'|\).

## 4. A GHS deletion lemma pays the local bound

Let \(H\) be any finite free zero-field ferromagnet, with a nonnegative source \(Y=w_i\sigma_i+Z\), where \(Z\) uses the other vertices. Let \(H\setminus\{i\}\) retain the original free couplings. Then
\[
\boxed{
0\le EY^2-E_{H\setminus\{i\}}Z^2
\le(E[Y\sigma_i])^2.
}
\tag{LI9}
\]
To prove the upper bound, condition on \(\sigma_i=+1\). The remaining spins have the same internal couplings and nonnegative fields equal to the couplings from \(i\). By spin-flip symmetry,
\[
EY^2=\operatorname{Var}_{+i}Z+(w_i+E_{+i}Z)^2,
\qquad E[Y\sigma_i]=w_i+E_{+i}Z.
\]
The GHS inequality, interpolated along those nonnegative fields, gives
\(\operatorname{Var}_{+i}Z\le\operatorname{Var}_{0}Z
=E_{H\setminus\{i\}}Z^2\).
Indeed the derivative of that susceptibility along the positive field vector is a nonpositive third cumulant of three nonnegative linear combinations. Subtraction proves LI9. The lower bound is GKS under adding the vertex and its incident couplings, with the nonnegative source cross terms retained.

Apply LI9 separately to the two models in LI7. Write
\[
a_i^\varepsilon(s)=E_{D_\varepsilon(s)\cup\{i\},2J}
\left[\left(w_i\sigma_i+\sum_{x\in D_\varepsilon(s)}w_x\sigma_x\right)\sigma_i\right].
\]
Then \(\Delta_i^\varepsilon(s)\le(a_i^\varepsilon(s))^2\). Monotonicity of two-point functions under adding ferromagnetic vertices and edges gives
\[
a_i^\varepsilon(s)\le w_i+
\sum_{x\in D_\varepsilon(s)}w_x\widehat G_{ix}.
\]
The two sums are nonnegative and add to \(\widehat g_i-w_i\). For \(A,B\ge0\),
\((w_i+A)^2+(w_i+B)^2\le w_i^2+(w_i+A+B)^2\).
Thus LI8 proves \(d_i\le w_i^2+\widehat g_i^2\). Since \(K\) is entrywise nonnegative, LI2 implies LI4.

The exact cancellation kept in LI9 before its inequality is
\[
EY^2-E_{H\setminus\{i\}}Z^2
=(E[Y\sigma_i])^2-
\bigl[\operatorname{Var}_{0}Z-\operatorname{Var}_{+i}Z\bigr].
\tag{LI10}
\]
The bracket is nonnegative. The two terms can both be large even when the deletion cost is small. It would therefore be incorrect to identify the explicit envelope in LI4 with the exact profile in LI8.

## 5. Extensive-cycle criteria and an original-current energy identity

For every nonzero positive source, the inherited current expansion gives \(F\ge\sum_iw_i^4\). Let
\(v=w^{\circ2}+(\widehat Gw)^{\circ2}\).
The following source-specific, two-point-data constant is consequently valid on an arbitrary graph:
\[
\boxed{R_X\le L_X\delta_X,
\qquad L_X=\frac{v^{\mathsf T}Kv}{4\sum_iw_i^4}.}
\tag{LI11}
\]
Using \(d\) in place of \(v\) gives a sharper free-domain variance certificate. Using the actual \(F\) in the denominator gives the sharper energy criterion LI3. None of these constants is asserted uniformly bounded without a separate estimate.

A genuine graph-size-independent sufficient operator condition is
\(\|K\|_{\ell^2\to\ell^2}\le\kappa\) and
\(\|\widehat G\|_{\ell^4\to\ell^4}\le\Lambda\). Then
\[
\|v\|_2\le\|w\|_4^2+\|\widehat Gw\|_4^2
\le(1+\Lambda^2)\|w\|_4^2,
\]
and
\[
\boxed{R_X\le\frac{\kappa}{4}(1+\Lambda^2)^2\delta_X.}
\tag{LI12}
\]
This condition allows arbitrarily many cycles and does not count their total coupling. For a specified source family, only the corresponding source ratio \(\|\widehat Gw\|_4/\|w\|_4\) and the Rayleigh quotient of \(K\) on \(v\) are needed; full operator bounds are sufficient rather than necessary.

The full operator corollary is a bounded-covariance regime. Since \(\widehat G\) is symmetric, an \(\ell^4\) operator bound also gives its dual \(\ell^{4/3}\) bound and hence its \(\ell^2\) bound by interpolation. No growing collective mode is claimed to be covered by LI12. In particular there is no bounded doubled-correlation hypothesis supplied here for the original critical cubic model.

The primary energy LI2 has an exact original-current expression. Under the original vacuum law of two independent sourceless currents, let \(\Pi\) be their union partition. The adopted identity \(P_0(i\leftrightarrow j)=G_{ij}^2\) gives
\[
\boxed{d^{\mathsf T}Kd
=E_{P_0}\sum_{A\in\Pi}\left(\sum_{i\in A}d_i\right)^2.}
\tag{LI13}
\]
This identifies the source-local comparison energy with squared masses of genuine original current components. It is an algebraic use of the known two-point identity after LI2; it does not identify a response-biased overlap posterior with an independently sampled current experiment.

Whenever LI3, LI11, or LI12 gives a uniform constant \(L\), the unchanged same-source consequences are
\(\operatorname{Var}m\le(L-1)\delta_X\),
\(\mathcal I_{\rm full}\le\min\{1,\sqrt{L\delta_X}\}\), and
\(\delta_X\ge\mathcal A_I/L\) for every finite observation set, as in EI23.

## 6. Exact pruning and the limit of deterministic oscillations

Suppose a subgraph \(B\) meets the rest of the graph at exactly one articulation vertex \(o\), and all weights on \(B\setminus\{o\}\) vanish. Integrating its spins gives a partition factor independent of \(\sigma_o\), by zero-field spin-flip symmetry. Thus the original source law and its \(C,F\) agree exactly with the law after deleting \(B\setminus\{o\}\).

The same argument holds at fixed actual overlap: its equal-sign conditional graph is still zero-field, and every piece inside \(B\) either attaches only at \(o\) or is disconnected from the source. Its partition factors do not change the conditional source correlations in the retained graph. Therefore \(T(q)\) depends only on the retained overlap coordinates. In particular
\[
\boxed{d_i=0\quad(i\in B\setminus\{o\}),\qquad
N,C,F\text{ are unchanged by this pruning}.}
\tag{LI14}
\]
The overlap marginal on the retained graph is also the correct original one, because the two original replica marginals prune in this way. This proves the full response statement, not merely a statement about unconditioned spin densities. Arbitrarily complicated and strong zero-source cycles may therefore be attached at a single articulation without using any insertion budget.

There is also a sharp boundary to the deterministic linear-comparison method. For \(L(q)=\sum_ic_iq_i\), requiring both \(L+T\) and \(L-T\) to be increasing forces \(2c_i\ge d_i\). Thus the profile in LI8 is the minimal nonnegative deterministic coefficient profile for this method. It must include the all-plus assignment of the other overlap coordinates, which gives
\[
d_i\ge w_i^2+
\left[E_{V,2J}X^2-
E_{V\setminus\{i\},2J}\left(\sum_{x\ne i}w_x\sigma_x\right)^2\right].
\tag{LI15}
\]
This is a doubled-model *deletion cost*, not its pinned-source correlation squared. The deletion cost may itself exhibit the cancellation in LI10. One cannot discard the all-aligned assignment simply because it is unlikely, nor replace deterministic oscillations by averaged ones in LI6 without a new covariance inequality.

## 7. Exact edge-score compensation before the EI mass bound

The following identities give a separate source-local insertion interface. They identify the current gain that EI16 discarded, and keep the signed aggregate insertion term. They do not assert a domination between the different tilted laws that appear.

Vary one original edge coupling \(J_e\), with \(e=uv\), and retain the same nonnegative source. Put
\[
B_e(q)=E[\sigma_u\sigma_v\mid q],\qquad G_e=E\sigma_u\sigma_v,
\]
\[
V_e(q)=1_{\{q_u=q_v\}}
\operatorname{Cov}(X^2,\sigma_u\sigma_v\mid q)\ge0.
\]
The differential form of the exact EI tilt is
\[
\partial_{J_e}\log\mu(q)=2B_e(q)-2G_e,
\qquad \partial_{J_e}T(q)=2q_uV_e(q),
\qquad V_e\le2a_ua_v.
\tag{LI16}
\]

Let \(Z_0\) be the unnormalized sourceless-current partition function and define
\[
\Gamma_e=\partial_{J_e}\log(FZ_0^2)\ge0.
\tag{LI17}
\]
The positivity is the positive-coefficient current numerator used in EI15. For \(J_e>0\), define \(\mathbb Q_w^{\rm conn}\) by weighting ordered marks and two currents proportionally to
\[
w_aw_bw_cw_d\,\mathsf w(n_1)\mathsf w(n_2)
1_{\{a\leftrightarrow c\}},\quad
\partial n_1=\{a\}\triangle\{b\},\quad
\partial n_2=\{c\}\triangle\{d\}.
\]
Its normalizer is exactly \(FZ_0^2\), and
\[
\Gamma_e=E_{\mathbb Q_w^{\rm conn}}
\frac{n_1(e)+n_2(e)}{J_e}.
\tag{LI18}
\]
This is a connected, four-mark source law; it is not the source-plus-vacuum law \(Q_w\). At zero edge coupling the right derivative of the positive series defines LI17, without dividing by zero.

Let \(\nu_T(dq)=T(q)^2\mu(dq)/N\). A direct differentiation, using \(\partial\log Z_0=G_e\), yields
\[
\boxed{
\partial_{J_e}(N/F)
=\bigl(2E_{\nu_T}B_e-\Gamma_e\bigr)(N/F)
+\frac4F E[Tq_uV_e].
}
\tag{LI19}
\]
All unconditioned normalizer terms cancel exactly. The edge contribution remaining from change of law is the difference between a response-tilted conditional energy and the actual connected-current gain. Replacing \(2E_{\nu_T}B_e\) by \(2\), and \(\Gamma_e\) by zero, is precisely the type of extensive loss made by a uniform EI estimate.

For simultaneous increasing couplings \(J_e(t)\), define
\[
\rho_T(t)=\sum_e\dot J_e(t)
\bigl(2E_{\nu_T(t)}B_e-\Gamma_e\bigr),
\qquad
\mathcal W(t)=\frac{\left\|\sum_e\dot J_e(t)q_{u_e}V_e\right\|_{L^2(\mu_t)}}{\sqrt{F_t}}.
\]
Writing \(n(t)=\sqrt{N_t/F_t}\), LI19 gives
\[
\boxed{n'(t)\le\tfrac12\rho_T(t)n(t)+2\mathcal W(t).}
\tag{LI20}
\]
In particular, if along an actual interpolation
\(\int_0^1\rho_T(t)^+dt\le A\) and
\(\int_0^1\mathcal W(t)dt\le B\), then
\[
\boxed{n(1)\le e^{A/2}\bigl(n(0)+2B\bigr).}
\tag{LI21}
\]
This conditional criterion counts neither edges nor total coupling. Its hypotheses are not paid here on a general extensively cyclic model. The signed sum inside \(\mathcal W\) is deliberate: replacing it by the sum of the individual nonnegative norm bounds \(2\dot J_e\|a_ua_v\|_2/\sqrt F\) may create an unnecessary volume factor.

For completeness the EI fourth-norm profile has the parallel local identity. Set \(B_x=Ea_x^4\), \(p_x=(B_x/F)^{1/4}\), and \(\nu_x=a_x^4\mu/B_x\) where \(B_x>0\). With
\(D_{x,e}=1_{\{q_u=q_v\}}\operatorname{Cov}(X\sigma_x,\sigma_u\sigma_v\mid q)\), conditional GKS and Lebowitz give
\(0\le D_{x,e}\le B_{xu}a_v+B_{xv}a_u\). Direct differentiation gives
\[
\partial_{J_e}p_x
=\frac{2E_{\nu_x}B_e-\Gamma_e}{4}p_x
+\frac{2E[a_x^3D_{x,e}]}{F^{1/4}B_x^{3/4}}
\]
\[
\hspace{1cm}\le
\frac{2E_{\nu_x}B_e-\Gamma_e}{4}p_x
+\frac{2\|B_{xu}a_v+B_{xv}a_u\|_4}{F^{1/4}}.
\tag{LI22}
\]
Zero moment cases are handled through the unnormalized moment identity and one-sided continuity; no logarithm of a zero moment is required. LI22 retains the actual conditional spatial kernel before any maximum-profile estimate.

## 8. Status and provenance

The proved new graph-general certificate is LI2, with its exact free-domain profile LI8, GHS upper envelope LI4, original-current energy LI13, and source-free articulation pruning LI14. LI12 is a uniform extensive-cycle theorem under its stated bounded operator hypotheses, not a theorem for a growing collective mode. The current-compensated differential identities LI19–LI22 are exact new interfaces; their uniform budget hypotheses remain unpaid for the original critical cubic source family.

The finite GKS, GHS, and current identities are inherited inputs, with their usage explicitly shown. LI13 uses the vacuum connection identity KC2 in [retained-response-16.md](retained-response-16.md); LI17–LI18 use the positive current numerator EI15 in [overlap-source-17.md](overlap-source-17.md). The overlap lattice-FKG property was also suggested by the root contributor during discussion; Section 2 supplies its finite proof and the needed variance consequence. EI's exact actual-output tilt supplies LI16. No replacement of an original conditional law by independently sampled currents, and no general averaged-oscillation comparison, is asserted.
