# Shared cluster mass under the actual truncated response

Status: the weighted truncation from `a71ecac` retains a positive amount of total near/far shared mass under the actual FK laws. A collective mass inequality, with no count of geometric exits, gives a shared-mass concentration lower bound of order \(h_R\). The full-response estimate below shows quantitatively that (BT27) needs concentration of constant order. The proved lower bound does not reach that threshold. In particular it is not an upper bound on the actual concentration, and no positive floor for (BT27) is claimed.

This note also proves a test that uses the concentration estimate in the complete response: if the retained shared mass becomes sufficiently diffuse, the positive part of that response must vanish. The companion [shared-mass-cancellation](shared-mass-cancellation.md) evaluates the remaining fluctuation and reweighting costs when concentration is present.

## 1. Fixed source, actual measure, and one cutoff

Use the same state, source, and thick-block geometry as [tilt-binder-transfer](tilt-binder-transfer.md) and [weighted-cluster-tail](weighted-cluster-tail.md). The original state is the infinite-volume free nearest-neighbor Ising state at the exact \(\beta_c\). The smooth positive far source \(M=M_R\) has total coefficient one. Fix an admitted positive \(\rho\), put \(r=\rho R\), and fix \(0<\lambda\le1/4\). Write
\[
v=\langle M^2\rangle_0,\qquad s=\lambda/v,\qquad
d\mu_u\propto e^{uM^2/2}d\mu_0,
\qquad 0\le u\le s.
\tag{SM1}
\]
For each inner cell \(\tau\), \(U=U_\tau\) is its uniform positive source divided by the original crossed gains, and \(W=W_\tau\) is its original native exit source. Thus
\(\langle UM\rangle_0=\langle WM\rangle_0=1\).
Both coefficient arrays and the exit law are frozen throughout the tilt. The FK law \(\phi_u\) is that of the actual tilted Ising model, including all added remote couplings \(u w_aw_b\).

For a cluster \(C\), use its actual coefficient masses \(U_C,W_C,m_C\). Set
\[
z_C=U_Cm_C,\qquad Z=\sum_Cz_C=A_{UM},\qquad
K_U=\sum_Cz_C^2=K_{UU}.
\tag{SM2}
\]
This is the same quartic cluster mass as in (WT3) and (WC2), rather than a count of clusters or an independently sampled pair of connections. All sums over clusters include their original far-source coefficients.

Retain the cutoff of (WT14)--(WT20):
\[
g=(1-\lambda)^{-1},\qquad
K'_\tau=\max\{1,v\langle U^2\rangle_0,
                    v\langle WU\rangle_0\}+\lambda g,
\]
\[
\mathcal G_{L,\tau}
=\left\{\frac{vA_{UU}}{K'_\tau}\le L,
              \frac{S}{gv}\le L\right\},
\qquad S=\sum_Cm_C^2.
\tag{SM3}
\]
The law is not conditioned on this event. The center in the full score is still \(v_u=E_{\phi_u}S\), computed under the untruncated law.

For cell and scale averages choose a single uniform cap
\[
K_*\ge\sup_{R,\tau}K'_\tau,\qquad K_*\le C\rho^{-3},
\]
on the pinned SQ sequence, as justified in (WT9)--(WT12). Set
\[
\delta_L=8\sqrt2\,[gK_*+5g^2]e^{-L/4},\qquad
B_*=gK_*+2g^2,\qquad D_{L,*}=gK_*L^2.
\tag{SM4}
\]
These constants are independent of \(R\), \(u\), and \(\tau\). The cutoff \(L\) will be fixed before the critical scale limit. The existing full-score estimate already gives
\[
\left|\mathcal T_{\lambda,\tau}
      -\mathcal T_{\lambda,\tau}^{\le L}\right|
\le\delta_L.
\tag{SM5}
\]

## 2. Retained total shared mass has positive original weight

**Retained-mass lemma.** For every cell and every \(u\in[0,s]\),
\[
E_{\phi_u}[Z^2\mathbf1_{\mathcal G_L^c}]\le\delta_L,
\qquad
E_{\phi_u}[Z\mathbf1_{\mathcal G_L}]
\ge1-\sqrt{\delta_L}.
\tag{SM6}
\]
Consequently, when \(\delta_L<1\),
\[
(1-\sqrt{\delta_L})^2
\le E_{\phi_u}[Z^2\mathbf1_{\mathcal G_L}]
\le B_*.
\tag{SM7}
\]
If \(\delta_L\le1/16\), then
\[
\boxed{\quad
\phi_u\bigl(\mathcal G_L\cap\{Z\ge1/2\}\bigr)
\ge\frac1{16B_*}.
\quad}
\tag{SM8}
\]

**Proof.** The conditional four-moment identity (WT5) gives
\[
H_{UU}=A_{UU}S+2(Z^2-K_U),
\qquad
H_{UU}-Z^2=(A_{UU}S-K_U)+(Z^2-K_U)\ge0.
\]
Both brackets are sums of nonnegative cross-cluster products. Applying (WT19) with \((X,Y)=(U,U)\), and summing the two tail events in (SM3), proves the first inequality in (SM6). Its constant is precisely bounded by (SM4). This is a bound on the original weighted moment, not just on the probability of the deleted event.

Since \(E_{\phi_u}Z=f_U(u)=\langle UM\rangle_u\ge1\) by GKS,
\[
E[Z\mathbf1_{\mathcal G_L^c}]
\le\sqrt{E[Z^2\mathbf1_{\mathcal G_L^c}]}
\le\sqrt{\delta_L},
\]
which proves the second inequality. Cauchy--Schwarz on the retained event proves the lower bound in (SM7). For its upper bound use the positive-source Gaussian four-moment estimate and (WT11)--(WT12):
\[
EZ^2\le EH_{UU}=\langle U^2M^2\rangle_u
\le v_u\langle U^2\rangle_u+2f_U(u)^2
\le gK_*+2g^2=B_*.
\]
Finally, if \(\delta_L\le1/16\), the retained first moment is at least \(3/4\). Its part with \(Z<1/2\) is at most \(1/2\). Hence the event \(E=\mathcal G_L\cap\{Z\ge1/2\}\) in (SM8) carries at least \(1/4\) of first shared mass. A second application of Cauchy--Schwarz gives \(1/4\le E[Z\mathbf1_E]\le\sqrt{B_*\phi_u(E)}\), proving (SM8). No association property of a conditioned or truncated FK law was used. \(\square\)

Thus loss of all common near/far mass is not the remaining obstacle: a fixed amount of it survives with fixed actual weight throughout the tilt. Its allocation among clusters remains to be estimated.

## 3. A collective concentration estimate without geometric exit counting

For the retained ratios in this section choose \(L\) with \(\delta_L\le1/16\), so all retained probability and mass denominators are strictly positive by (SM6)--(SM8).

Let
\[
b_\tau=\sum_{x\in\tau}\frac{\mu_x}{F_x}
\asymp h_R^{-1}.
\tag{SM9}
\]
This is the total coefficient mass of the frozen near source. It is deterministic and independent of the tilt. In every FK configuration,
\[
\sum_CU_C=b_\tau,\qquad\sum_Cm_C=1.
\]
Cauchy--Schwarz and then Hölder give
\[
\sum_C\sqrt{z_C}\le\sqrt{b_\tau},
\qquad
Z=\sum_C(z_C^2)^{1/3}(\sqrt{z_C})^{2/3}
\le K_U^{1/3}\left(\sum_C\sqrt{z_C}\right)^{2/3}.
\]
Therefore the exact collective mass inequality is
\[
\boxed{\qquad K_U\ge\frac{Z^3}{b_\tau}.\qquad}
\tag{SM10}
\]
This estimate does not use the number of exits, the number of clusters, or any comparison of a particular cluster's exit and interior masses.

Write \(p_L=\phi_u(\mathcal G_L)\) and \(m_L=E[Z^2\mathbf1_{\mathcal G_L}]\). Integrating (SM10) under the actual law and using Hölder on the retained event gives
\[
E[K_U\mathbf1_{\mathcal G_L}]
\ge\frac{(E[Z\mathbf1_{\mathcal G_L}])^3}{b_\tau p_L^2}
\ge\frac{(1-\sqrt{\delta_L})^3}{b_\tau}.
\tag{SM11}
\]
For a concentration statement weighted by shared mass, set
\[
I=\frac{K_U}{Z^2}\quad\text{when }Z>0,
\qquad I=0\quad\text{when }Z=0.
\]
Then \(0\le I\le1\), and its mean under the actual \(Z^2\)-biased retained measure is
\[
\theta_{L,\tau}(u)
:=\frac{E[K_U\mathbf1_{\mathcal G_L}]}{m_L}.
\]
The denominator in this diagnostic is bounded below in (SM7). Applying the third-to-second moment inequality to (SM10), rather than dropping the denominator, gives
\[
\boxed{\qquad
\theta_{L,\tau}(u)
\ge\frac{\sqrt{m_L}}{b_\tau\sqrt{p_L}}
\ge\frac{1-\sqrt{\delta_L}}{b_\tau}.
\qquad}
\tag{SM12}
\]
The change of weight here only describes a ratio of two explicitly computed original moments. It is not a replacement of the FK sampling law in the response.

For an elementary interpretation, on \(Z>0\) write \(p_C=z_C/Z\). Then
\[
I=\sum_Cp_C^2\le\max_Cp_C.
\]
If some \(n\) clusters carry a fraction at least \(\alpha\) of the shared mass, Cauchy--Schwarz gives \(I\ge\alpha^2/n\). Conversely \(I\ge t\) forces one cluster to carry a fraction at least \(t\). A fixed positive fraction is the assertion here; it does not say that finitely many clusters carry all, or almost all, shared mass. In particular, on the positive-weight event in (SM8), (SM10) implies
\[
I\ge\frac1{2b_\tau},\qquad
\max_Cz_C\ge\frac{K_U}{Z}\ge\frac1{4b_\tau}.
\tag{SM13}
\]

Equations (SM11)--(SM13) are the lower bounds actually obtained from the original model weights. Their guaranteed scale is \(b_\tau^{-1}\asymp h_R\), not a constant. The standard spatial infrared upper bound in dimension three is \(G_{\beta_c}(x)\le C/|x|\); see [Duminil-Copin--Panis, equation (1.6)](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf). Together with the pinned separated-point SQ comparison \(G(x-y)\asymp h_R\), for \(|x-y|\asymp R\), it gives \(h_R\le C/R\to0\). This use is only a proved upper bound, not an assumed critical exponent or a positive Coulomb amplitude.

The conclusion is about the strength of this lower-bound method: its guaranteed fraction vanishes. It does not assert that the actual \(K_U\), \(I\), or \(\theta_{L,\tau}\) vanishes. The next estimate identifies quantitatively how much stronger the concentration must be to support (BT27).

## 4. Insert shared mass into the complete response

At every tilted law set
\[
q_{XY}(u)=-\tfrac12\kappa_{4,u}(X,Y,M,M),
\qquad f_X(u)=\langle XM\rangle_u.
\]
The actual FK identity [weighted-cluster-budget, (WC4)](weighted-cluster-budget.md) gives
\[
q_{UU}=EK_U-\operatorname{Var}_{\phi_u}Z
             -\tfrac12\operatorname{Cov}_{\phi_u}(A_{UU},S).
\tag{SM14}
\]
Its two subtractions are nonnegative under the full FK law. Since \(q_{UU}\ge0\), this proves the joint estimate
\[
\boxed{\quad
\operatorname{Var}_{\phi_u}Z
+\tfrac12\operatorname{Cov}_{\phi_u}(A_{UU},S)
\le EK_U,\qquad 0\le q_{UU}\le EK_U.
\quad}
\tag{SM15}
\]
Thus the two actual costs need not be bounded separately by the coarse \(C\rho^{-3}\) budget. If shared mass is diffuse in the sense \(EK_U\to0\), both costs and the fourth deficit are forced small together.

To control the complete response, use the instantaneous positive-semidefinite fourth-deficit form [quadratic-tilt-response, (Q5)](quadratic-tilt-response.md), at the current tilted ferromagnetic couplings. Cauchy--Schwarz for that form and GKS give
\[
q_{UM}^2\le q_{UU}q_{MM}\le v_u^2q_{UU},
\qquad q_{WM}\ge0,\qquad q_{WU}\ge0.
\tag{SM16}
\]
Here \(q_{MM}\le v_u^2\) follows from the nonnegative derivative of \(\langle M^2\rangle_u\). These are inequalities for the untruncated actual law; no matrix property is asserted after conditioning on \(\mathcal G_L\).

Put \(d(u)=f_W(u)-f_U(u)\), with \(d(0)=0\). The exact gain equations and (SM16) give
\[
d'=v_ud+q_{UM}-q_{WM}
\le v_ud+v_u\sqrt{q_{UU}}.
\]
Let \(g_u=(1-uv)^{-1}\). By (Q4), \(v_u\le vg_u\) and \(f_U(u)\le g_u\). Solving the signed differential inequality with its positive integrating factor therefore yields
\[
d_+(u)
\le vg_u\int_0^u\sqrt{q_{UU}(t)}\,dt.
\tag{SM17}
\]
Indeed the exact homogeneous factor is at most
\(\exp(\int_t^u vg_a\,da)=g_u/g_t\), which cancels the factor \(g_t\) in the upper bound for \(v_t\). The negative term \(-q_{WM}\) has only been discarded in an upper estimate; no absolute bound on \(d\) is claimed.

The full join-plus-reweight response, not one of its terms, is
\[
R_{DU}(u)
=\tfrac12\operatorname{Cov}_u((W-U)U,M^2)
=f_Ud+q_{UU}-q_{WU}.
\]
Using (SM17),
\[
R_{DU}(u)
\le q_{UU}(u)+vg_u^2\int_0^u\sqrt{q_{UU}(t)}\,dt.
\tag{SM18}
\]
Define for this cell
\[
Q_\tau=\frac1s\int_0^sq_{UU}(u)\,du,
\qquad A_\tau=\frac1s\int_0^sE_{\phi_u}K_U\,du.
\]
Integrating (SM18) and exchanging its two nonnegative integrals gives
\[
\mathcal T_{\lambda,\tau}
\le Q_\tau+
\frac1s\int_0^s(g-g_t)\sqrt{q_{UU}(t)}\,dt,
\]
because \(v\int_t^sg_u^2\,du=g-g_t\). Set
\[
\ell_\lambda=\frac{-\log(1-\lambda)}{\lambda},\qquad
c_\lambda^2=\frac1s\int_0^s(g-g_t)^2dt
=g^2-2g\ell_\lambda+g.
\tag{SM19}
\]
The last equality uses the exact integrals of \(g_t\) and \(g_t^2\), as in (WC15). It has \(c_\lambda\sim\lambda/\sqrt3\) as \(\lambda\downarrow0\), and \(c_\lambda\le\lambda g\). Cauchy--Schwarz now proves the complete-response upper bound
\[
\boxed{\qquad
(\mathcal T_{\lambda,\tau})_+
\le Q_\tau+c_\lambda\sqrt{Q_\tau}
\le A_\tau+c_\lambda\sqrt{A_\tau}.
\qquad}
\tag{SM20}
\]
Both right sides are nonnegative, which justifies taking the positive part. This assertion does not bound the absolute value of the response.

Since \(K_U\le Z^2\), (SM6) also pays its truncation:
\[
0\le A_\tau-A_{L,\tau}\le\delta_L,
\qquad
A_{L,\tau}=\frac1s\int_0^sE[K_U\mathbf1_{\mathcal G_L}]\,du.
\tag{SM21}
\]
Thus (SM20) actually applies to the retained concentration estimate, with \(A_\tau\) replaced by \(A_{L,\tau}+\delta_L\). No discarded large-mass contribution remains uncontrolled.

## 5. The constant concentration required by (BT27)

Let \(\mathbb P_R\) be the joint probability measure obtained by the prescribed uniform cell average, uniform \(u\in[0,s]\), and the actual FK law \(\phi_u\). In the formulas below \(Z,K_U,\mathcal G_L\) have the corresponding cell and tilt dependence. Put
\[
A=\mathbb E_R K_U,\qquad
A_L=\mathbb E_R[K_U\mathbf1_{\mathcal G_L}],\qquad
M_L=\mathbb E_R[Z^2\mathbf1_{\mathcal G_L}].
\]
Taking the cell average of (SM20), followed by Jensen, gives
\[
\overline{(\mathcal T_{\lambda,\tau})_+}
\le A+c_\lambda\sqrt A
\le A_L+\delta_L+c_\lambda\sqrt{A_L+\delta_L}.
\tag{SM22}
\]
Consequently a proposed floor \(\epsilon>0\) in (BT27) requires
\[
A\ge a_\epsilon,
\qquad
a_\epsilon=
\left(\frac{\sqrt{c_\lambda^2+4\epsilon}-c_\lambda}{2}\right)^2>0.
\tag{SM23}
\]
Choose the same fixed \(L\) so that \(\delta_L\le\min\{1/16,a_\epsilon/2\}\). It then necessarily follows that
\[
A_L\ge a_\epsilon/2,\qquad
\frac{A_L}{M_L}\ge\frac{a_\epsilon}{2B_*}.
\tag{SM24}
\]
The ratio is exactly \(E_{\widehat{\mathbb P}_{R,L}}I\) for the probability measure
\[
d\widehat{\mathbb P}_{R,L}
=\frac{\mathbf1_{\mathcal G_L}Z^2}{M_L}\,d\mathbb P_R.
\]
Here \((1-\sqrt{\delta_L})^2\le M_L\le B_*\), so this weighting has an explicit, scale-uniform denominator. It only reads the original coefficient-weighted FK sum as a concentration statistic; it is not asserted to be the physical Wick normalization. The response is still integrated against \(\mathbb P_R\), with its original \(\phi_u\) laws.

One can also restore a positive bound under the original probability, rather than leave the assertion in the biased measure. Set
\[
t_\epsilon=\frac{a_\epsilon}{4B_*},\qquad
\mathcal C_\epsilon=
\left\{Z>0,\ \max_C\frac{z_C}{Z}\ge t_\epsilon\right\}.
\]
On its complement \(I\le t_\epsilon\), so
\[
\mathbb E_R[
\mathbf1_{\mathcal G_L}Z^2\mathbf1_{\mathcal C_\epsilon}]
\ge A_L-t_\epsilon M_L\ge a_\epsilon/4.
\]
The retained cutoff gives \(Z^2\le A_{UU}S\le D_{L,*}\), and hence
\[
\boxed{\quad
\mathbb P_R(\mathcal G_L\cap\mathcal C_\epsilon)
\ge\frac{a_\epsilon}{4D_{L,*}}.
\quad}
\tag{SM25}
\]
All constants in this necessary condition are independent of \(R\). It shows that (BT27) needs a cluster carrying a fixed fraction of the common mass on a set of fixed original weight. The collective estimate (SM12)--(SM13) supplies only a fraction of order \(h_R\), smaller by a factor of order \(h_R^{-1}\). This states the shortfall of the proved bound; it does not turn that bound into an upper bound on the actual concentration.

There is also a useful precise diffuse-mass failure test. If, along a scale sequence, \(A_L\to0\) for every sufficiently large fixed \(L\), then take a limsup in (SM22) and then let \(L\to\infty\). Its right side tends to zero, so the positive-part average cannot have a floor on that sequence. The order of the two limits matters; a single fixed \(L\) leaves its paid error \(\delta_L\).

## 6. What concentration would still have to overcome

The stronger first inequality in (SM20) records the relevant cancellation. Set \(Q=\overline{Q_\tau}\). At the joint averaged level,
\[
Q=A-\mathbb E_R\left[
\operatorname{Var}_{\phi_u}Z
+\tfrac12\operatorname{Cov}_{\phi_u}(A_{UU},S)
\right],
\tag{SM26}
\]
where the variance and covariance are first computed under the full \(\phi_u\), and then averaged over cells and tilt times. Their joint average lies between zero and \(A\). If it saturates \(A\) to \(o(1)\), then \(Q=o(1)\) and (SM20) forces the positive-part average to vanish even when \(A_L\) has a positive floor. This is a conditional diagnostic in the actual model, not an assertion that such saturation has been proved. The quantitative retained version and the role of the exit deficit \(q_{WU}\) are evaluated in [shared-mass-cancellation](shared-mass-cancellation.md).

The present calculation therefore pays the retained total mass and tests one collective concentration bound, but leaves no new positive lower estimate for the complete response. The unique target remains (BT27), with its already proved transfer to the original Binder normalization and fixed separated positive-weight Wick gap in [tilt-binder-transfer, (BT22)--(BT27)](tilt-binder-transfer.md).

The finite-volume cluster identities and positive-source correlation inequalities used above pass to the free thermodynamic limit at fixed \(R,u\), with all coefficients fixed. The normalized estimates are applied after that limit, when both initial crossed gains are exactly one; they are not asserted to equal one in finite-volume approximations using infinite-volume coefficients. Repeated spin labels in the moments are retained, as in (WT5), (WT13), and (Q5). Exact criticality supplies the unbounded pinned SQ windows and the common \(K_*\), gain, variance, and physical-weight budgets; the cluster identities, Hölder inequality, and gain ODE themselves are not temperature-specific strictness. At fixed \(\beta<\beta_c\) with \(R\gg\xi(\beta)\), the inverse-gain budget does not have this critical uniform control and the separated physical Wick weight is exponentially cut off, as recorded in [critical-scale-weight](critical-scale-weight.md). The regime \(r,R\ll\xi(\beta)\) is not excluded.

The same far source, positive \(\rho\), and tilt parameter \(\lambda\) remain fixed in all near-block comparisons. The cutoff is chosen before the critical sequence; no simultaneous dilation is asserted to be iterable. The fourth cumulants subtract the near-pair identity contribution. No numerical conformal spectrum, exponent assumption, preexisting CFT, or ordered-state mixture is used.
