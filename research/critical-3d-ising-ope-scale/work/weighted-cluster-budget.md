# A failed quantitative lower bound for the full weighted cluster response

Status: this note carries one concrete lower-bound attempt through the actual tilted FK measure, the original many-spin far weights, and the frozen native exit source. The attempt uses the finite number of exit vertices traversed by near-to-far clusters. It produces a gain of order \(r^{-2}\), while its complete subtraction is only bounded by \(C\rho^{-3}\). The resulting lower bound is weaker than the already proved \(-1/[4(1-\lambda)]\), so it supplies no strictness in (BT27). No negative native response or nonvanishing lower bound on an individual subtraction is claimed.

## 1. Retain the entire response and the same far source

Use the geometry and notation of [weighted-cluster-tail](weighted-cluster-tail.md). The original state is the infinite-volume free state at the exact \(\beta_c\), with the pinned SQ windows. Fix \(\rho>0\), \(r=\rho R\), and \(0<\lambda\le1/4\). Write
\[
v=\langle M_R^2\rangle_0,\qquad s=\lambda/v,\qquad
d\mu_u\propto e^{uM_R^2/2}d\mu_0,\qquad 0\le u\le s.
\]
The positive sources \(U,W\) are exactly the uniform inner-cell and frozen native-exit sources. Their initial crossed gains are one. Put \(D=W-U\). The complete finite response is
\[
\mathcal T_\lambda
=\frac1s\int_0^s R_{DU}(u)\,du,
\qquad R_{XY}(u)=\frac12\operatorname{Cov}_u(XY,M_R^2).
\tag{WC1}
\]
No replacement of \(M_R\) by a selected remote pair is made.

For an FK cluster \(C\), let \(m_C,X_C\) be its far and source coefficient masses. Define
\[
S=\sum_Cm_C^2,\quad A_{XY}=\sum_CX_CY_C,\quad
Z_X=A_{XM}=\sum_CX_Cm_C,\quad
K_{XY}=\sum_CX_CY_Cm_C^2.
\tag{WC2}
\]
The cluster quantities \(A,S,K\) have the same meanings as in (WT3), and \(Z_X\) abbreviates the marked mass \(A_{XM}\). Expectations and covariances of these quantities are always under the actual \(\phi_u\). Set
\[
f_X(u)=\langle XM_R\rangle_u=E_{\phi_u}Z_X,
\qquad v_u=E_{\phi_u}S.
\]

The identities can first be derived in a free finite volume with arbitrary fixed positive coefficients. They pass to the free thermodynamic limit at fixed source scale and fixed \(u\). The unit initial gains are used only after that limit; they are not asserted for finite-volume approximations using the infinite-volume coefficients.

## 2. The common Wick gain and the actual three costs

Conditional summation over the independent cluster signs gives
\[
E_\varepsilon[XYM_R^2\mid\omega]
=A_{XY}S+2Z_XZ_Y-2K_{XY}.
\]
The two magnetic slots can either occur in the same cluster or pair with the two distinct source clusters. This includes repeated sites and all original remote-pair weights. Hence
\[
R_{XY}(u)=\frac12\operatorname{Cov}_{\phi_u}(A_{XY},S)
 +E_{\phi_u}(Z_XZ_Y-K_{XY}).
\tag{WC3}
\]
For the identity-subtracted fourth deficit write
\[
q_{XY}(u)=-\frac12\kappa_{4,u}(X,Y,M_R,M_R).
\]
The exact relation to the actual cluster masses is
\[
\boxed{\quad
q_{XY}=E K_{XY}
-\operatorname{Cov}(Z_X,Z_Y)
-\frac12\operatorname{Cov}(A_{XY},S),
\qquad R_{XY}=f_Xf_Y-q_{XY}.
\quad}
\tag{WC4}
\]

For positive \(X,Y\), \(A_{XY},S,Z_X,Z_Y\) are increasing under FK edge opening. FK association therefore makes both covariances in (WC4) nonnegative. Also
\(Z_XZ_Y-K_{XY}=\sum_{C\ne C'}X_Cm_CY_{C'}m_{C'}\ge0\).
GKS and Lebowitz give
\[
0\le R_{XY}\le f_Xf_Y,\qquad 0\le q_{XY}\le f_Xf_Y.
\tag{WC5}
\]
These signs hold for the tilted law, whose added couplings are ferromagnetic.

For the complete native difference,
\[
\boxed{\quad
R_{DU}=f_U(f_W-f_U)+q_{UU}-q_{WU}.
\quad}
\tag{WC6}
\]
At the unperturbed state \(f_U=f_W=1\). The two common Wick constants thus cancel exactly. A lower bound on one positive cluster term cannot be left unpaired with the variance, reweighting, and exit-deficit terms in (WC4)--(WC6).

## 3. What counting the actual exits guarantees

Translate the near cell and its buffer to
\[
\tau=\{0,\ldots,r-1\}^3,\qquad
\Omega=\{-r,\ldots,2r-1\}^3.
\]
Let \(\Gamma=\partial_{\rm out}\Omega\) be the nearest-neighbor exterior vertex boundary. Its six disjoint faces each contain \((3r)^2\) vertices, so
\[
N:=|\Gamma|=54r^2.
\tag{WC7}
\]
The far support is outside this shell. Every FK cluster carrying both positive \(U\)-mass and positive \(M_R\)-mass contains a vertex of \(\Gamma\). Distinct clusters use distinct vertices. This remains true for every \(u\): all new tilt bonds have both endpoints in the remote support, so a path starting in \(\tau\) must first leave \(\Omega\) through an original nearest-neighbor edge.

There are therefore at most \(N\) nonzero summands in \(Z_U=\sum_CU_Cm_C\). Cauchy--Schwarz in each configuration gives
\[
K_{UU}=\sum_C(U_Cm_C)^2\ge\frac{Z_U^2}{N}.
\tag{WC8}
\]
The case of no such cluster has both sides zero. After averaging,
\[
E K_{UU}\ge\frac{f_U^2+\operatorname{Var}Z_U}{N}.
\]
To see exactly what this pays in the full response, define only for bookkeeping
\(\Delta_{\rm cut}=E[K_{UU}-Z_U^2/N]\ge0\).
Substituting into (WC4)--(WC6) gives the exact decomposition
\[
\begin{split}
R_{DU}={}&f_U(f_W-f_U)+\frac{f_U^2}{N}+\Delta_{\rm cut}\\
&-\left(1-\frac1N\right)\operatorname{Var}Z_U
-\frac12\operatorname{Cov}(A_{UU},S)-q_{WU}.
\end{split}
\tag{WC9}
\]
In particular, at \(u=0\), dropping only the proved nonnegative remainder yields
\[
\boxed{\quad
R_{DU}(0)\ge\frac1N
-\left(1-\frac1N\right)\operatorname{Var}_{\phi_0}Z_U
-\frac12\operatorname{Cov}_{\phi_0}(A_{UU},S)-q_{WU}(0).
\quad}
\tag{WC10}
\]
All three displayed subtractions are nonnegative quantities under the original FK weights. The last one retains the native exit source. No clusterwise comparison of exit mass with inner mass has been used, and no event has been selected or assigned a substitute weight.

## 4. Pay every subtraction throughout the finite tilt

Let
\[
k_U(u)=v_u\langle U^2\rangle_u.
\]
For positive \(U,M_R\), the conditional identity in (WC3) also implies
\(Z_U^2\le E_\varepsilon[U^2M_R^2\mid\omega]\).
Indeed the difference is
\((A_{UU}S-K_{UU})+(Z_U^2-K_{UU})\ge0\).
Gaussian four-moment domination therefore gives
\[
\operatorname{Var}_{\phi_u}Z_U
\le\langle U^2M_R^2\rangle_u-f_U^2
\le k_U(u)+f_U^2.
\tag{WC11}
\]
The nonnegative direct term in (WC3) and (WC5) give a separate bound
\[
0\le\frac12\operatorname{Cov}_{\phi_u}(A_{UU},S)
\le R_{UU}(u)\le f_U^2,
\qquad 0\le q_{WU}(u)\le f_Wf_U.
\tag{WC12}
\]
These are upper budgets, not lower bounds on the actual sizes of the costs.

Apply the last inequality in (WC12) directly to (WC9). It cancels the positive product \(f_Uf_W\) in the gain term:
\[
\begin{split}
R_{DU}
&\ge\frac{f_U^2}{N}-f_U^2
-\left(1-\frac1N\right)\operatorname{Var}Z_U
-\frac12\operatorname{Cov}(A_{UU},S)\\
&\ge\frac{f_U^2}{N}-k_U(u)-3f_U^2.
\end{split}
\tag{WC13}
\]
Thus the genuine equality of the initial gains, followed by their genuine finite-tilt upper bounds, does not leave a free positive Wick contribution.

Put
\[
K_0=v\langle U^2\rangle_0\ge1,\qquad
g_u=(1-uv)^{-1},\qquad g=(1-\lambda)^{-1},\qquad
\ell_\lambda=\frac{-\log(1-\lambda)}{\lambda}.
\]
The first inequality follows from the initial unit crossed gain and Cauchy--Schwarz. The existing finite-tilt comparison [quadratic-tilt-response, (Q4)](quadratic-tilt-response.md), with all coefficients frozen, yields
\[
1\le f_U(u),f_W(u)\le g_u,\quad
v_u\le vg_u,\quad
\langle U^2\rangle_u\le\langle U^2\rangle_0+ug_u.
\]
Consequently
\[
k_U(u)\le K_0g_u+uvg_u^2.
\tag{WC14}
\]
The exact integrals are
\[
\frac1s\int_0^s g_u\,du=\ell_\lambda,\qquad
\frac1s\int_0^s g_u^2\,du=g,\qquad
\frac1s\int_0^s uvg_u^2\,du=g-\ell_\lambda.
\]
Thus
\[
\frac1s\int_0^s k_U(u)\,du
\le(K_0-1)\ell_\lambda+g.
\tag{WC15}
\]
Integrating (WC13) proves the actual attempted lower estimate
\[
\boxed{\qquad
\mathcal T_\lambda
\ge\frac1{54r^2}-(K_0-1)\ell_\lambda-4g.
\qquad}
\tag{WC16}
\]
Every term here is normalized using the original \(M_R\), not a selected far pair or a product of replacement variances. It also holds after the prescribed cell average, with the corresponding average of \(K_0\).

## 5. Why this complete lower estimate fails

The pinned SQ susceptibility and gain comparison give
\[
1\le K_0
\le\frac{C\chi(Cr)}{r^3h_R}\le C\rho^{-3},
\tag{WC17}
\]
by the same volume coefficient count as (BT16). Hence every subtraction in the derivation has a paid, scale-uniform budget. None is an unbounded normalization error.

The positive contribution actually forced by the exit count is
\[
\frac1N\le
\frac1s\int_0^s\frac{f_U(u)^2}{N}\,du
\le\frac gN=\frac g{54r^2}.
\tag{WC18}
\]
These are matching bounds on the contribution guaranteed by this argument, not upper bounds on \(E K_{UU}\) or on its nonnegative excess \(\Delta_{\rm cut}\). At fixed \(\rho,\lambda\), (WC18) vanishes as \(R\to\infty\). The paid subtraction in (WC16) is bounded above by \(C\rho^{-3}\), but no claim that its actual FK components stay bounded below by a constant has been proved.

The available estimate therefore has the form
\[
\text{guaranteed gain of order }r^{-2}
\quad-\quad\text{a paid budget of order at most }\rho^{-3}.
\]
It cannot leave a fixed positive \(\epsilon\). In fact (WC16) is weaker than the existing uniform bound
\(\mathcal T_\lambda\ge-g/4\) in (TB15a). Even an improved cancellation of the displayed costs to the order of the guaranteed exit-count term would only leave a quantity tending to zero; a further macroscopic contribution would still have to be established in the complete response. This is the failure of this specific quantitative attempt, not evidence that the actual response is negative or that the target theorem is false.

Large cluster masses do not account for the gap in this attempted estimate. The independently proved full-score tail bound (WT21) gives, for any fixed error \(\delta>0\), an \(R\)-independent cutoff with
\(\lvert\mathcal T_\lambda-\mathcal T_\lambda^{\le L}\rvert\le\delta\).
Transferring (WC16) to that retained score only adds \(-\delta\); it does not improve its disappearing gain or its unseparated actual covariance terms. The truncation retains the full law's centering and introduces no conditional FK association assumption.

Exact criticality enters only when (WC17) is paid on unbounded pinned SQ windows and the inherited physical weight comparison applies. The exit-count inequality, the cluster identities, and the finite-tilt algebra hold at other temperatures. For fixed \(\beta<\beta_c\), their inverse-gain budget need not remain uniform when \(R\gg\xi(\beta)\), and the separated configurations have the already proved exponentially small physical weight. Near-critical \(r,R\ll\xi(\beta)\) is allowed. No ordered state, numerical exponent, or preexisting CFT is used.

Throughout this test the same \(M_R\) and the same native exit coefficients are retained. No near/far simultaneous dilation is iterated. The complete response remains the subject of the attempted lower bound; no isolated positive summand or rare configuration is offered as its substitute.
