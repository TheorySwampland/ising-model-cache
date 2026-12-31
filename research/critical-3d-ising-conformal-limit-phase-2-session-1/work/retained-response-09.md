# Complete cell-contact control from two-copy even-observable bounds

Date: 2026-10-27 (America/Los_Angeles). Phase 2, session 1, tenth natural exploration batch. Author derivation; no independent review has been added. The root AGENTS.md and this unit's ENTRY.md were reread in full. This note changes no earlier manuscript or other research unit.

## 1. Result and scope

The complete fourth cumulant of the actual separator predictor can be controlled beyond the previously paid whole-strength window. The new step is an even-observable estimate whose constant does not grow exponentially with the number of boundary spins. It applies to the conditional variance of a whole cell, including all of its boundary dependence.

Let the original law be the prescribed infinite free critical nearest-neighbor Ising state on \(\mathbb Z^3\). Fix
\[
 p(u)=(1+|u|^2)^{-s},\qquad 2<s<\frac52,
 \qquad
 b=v_{R,c}^{-1/2},\qquad
 v_{R,c}=\operatorname{Var}\sum_xp((x-c)/R)\sigma_x,
\]
and set
\[
 w_x=bp((x-c)/R),\qquad
 X=\sum_xw_x\sigma_x,\qquad EX^2=1,\qquad
 B_{R,c}=-\kappa_4(X).
 \tag{CC1}
\]
The center \(c\) may be any real vector and may depend on \(R\).

For the ordinary coordinate separator \(\Sigma_m\), let
\[
 M_m=E[X\mid\mathcal S_m].
\]
There are constants depending on the fixed profile and model, but not on \(R,c,m\), such that
\[
 \boxed{
 |\kappa_4(X)-\kappa_4(M_m)|
 \le C_s\left[
 m^6R^{-3}
 +m^{13/2}R^{-13/3}
 +m^7R^{-17/3}
 +m^4R^{-8/3}
 \right].
 }
 \tag{CC2}
\]
This includes every contact term inside a terminal cell. The zero-source separator law remains its actual interacting marginal.

Combining (CC2) with the already proved all-real-scale Binder growth gives
\[
 \boxed{
 m=O\!\left(\frac{R^{3/8}}{[\log(2+R)]^{1/6}}\right)
 \quad\Longrightarrow\quad
 \frac{-\kappa_4(M_m)}{B_{R,c}}\longrightarrow1.
 }
 \tag{CC3}
\]
The convergence is uniform in the real center. It also holds after \(M_m\) is divided by its own standard deviation.

The same estimate applies to any deterministic collection of disjoint finite interiors whose diameters are at most \(C m\), whose retained nearest-neighbor boundaries have at most \(C m^2\) sites, and between which there are no direct original edges. Periodicity of the collection is not used in (CC2). Ordinary coordinate cells are the principal case.

For any nested sequence of the actual separator records ending at \(m\), (CC2)--(CC3) control the final true predictor without a factor counting the intermediate levels. This follows from the actual conditional-expectation tower; no fresh law is inserted at a scale step.

This result concerns the complete fourth cumulant. It does not extend the whole-axis compensated-pressure or full Mellin theorem to the window (CC3). Those conclusions retain the smaller previously proved window. Nor does (CC3) imply that \(B_{R,c}\) has a positive limit.

## 2. Read sources and attribution

The starting cache commit is
\[
 \texttt{938e0e7dfd1dc2bce65dcb9296a7456289573e51}.
\]
The following sources are adopted with their existing attribution.

1. The prior same-unit [retained-response-08.md](https://github.com/TheorySwampland/ising-model-cache/blob/938e0e7dfd1dc2bce65dcb9296a7456289573e51/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-08.md), blob \(\texttt{345330f9669e6774f4685f4c55720483260cda92}\), supplies the exact fourth conditional-cumulant decomposition, the checkerboard contact result, and the distinction between the complete predictor and its positive off-cell marked sector. Its Sections 3--4 and 7--8 are the relevant earlier work. The present note replaces the fixed-support Walsh step by a two-copy FK argument and pays ordinary large-cell contacts.

2. Session 2, [uniform-fiber-source.md](https://github.com/TheorySwampland/ising-model-cache/blob/6dac6b3e2dbe314e1fee6ca8ca0a2b71496d0434/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/uniform-fiber-source.md), blob \(\texttt{62a734213f75a7a5557aa0cb9da791eac0f5d11d}\), was read in full. Its (UF4)--(UF7) already pay the arbitrary-record conditional covariance and sub-Gaussian bounds on an ordinary finite separator interior, using Ding--Song--Sun with its full signed-field scope. We use exactly that input. Hard moment constraints are not added to the record.

3. Session 2, [retained-interaction-response.md](https://github.com/TheorySwampland/ising-model-cache/blob/938e0e7dfd1dc2bce65dcb9296a7456289573e51/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/retained-interaction-response.md), blob \(\texttt{0adaaeab3b99ec978f9455328f3de06645ceceee}\), was read in full. It studies the actual generated boundary action, rules out strict contraction of its exact periodic influence matrix, and proves a one-sided whole-strength comparison for a positive linear plane source. That plane source differs from the nonlinear conditional predictor used here. Neither its one-sided comparison nor a contraction assumption is substituted for the cell-contact estimate below.

4. The same-unit [symmetry-07.md](https://github.com/TheorySwampland/ising-model-cache/blob/938e0e7dfd1dc2bce65dcb9296a7456289573e51/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/symmetry-07.md), blob \(\texttt{44f9a265b643522dfef2c14f3087deb180a61771}\), Section 1, was read. Its inherited Poisson envelope (FJ3) is
   \[
   \nu_x=w_x(Gw)_x\le C_sR^{-3}p((x-c)/R).
   \tag{CC4}
   \]
   That estimate retains its stated earlier provenance in symmetry-04 and magnetic-localization-03. Its use against a whole conditional cell variance is the new application here.

5. The variance bound \(v_{R,c}\ge c_sR^{13/3}\) is the existing [normalization-05.md](https://github.com/TheorySwampland/ising-model-cache/blob/938e0e7dfd1dc2bce65dcb9296a7456289573e51/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/normalization-05.md), blob \(\texttt{eae0325568d0ce354315ad56872d5cc177cab834}\), Section 8, (T43)--(T44). The adopted section was read. The Binder growth is [normalization-06.md](https://github.com/TheorySwampland/ising-model-cache/blob/938e0e7dfd1dc2bce65dcb9296a7456289573e51/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/normalization-06.md), blob \(\texttt{dc7016bec3b24c30807a3618b62f850c33cd3b9a}\), Section 10, (NG13); that section was read in full. The underlying Gaussian growth remains the frozen Phase-1 result at \(\texttt{ad44e35149b82033b1705c47aabe30227b469c73}\).

6. The zero-field four-point Lebowitz inequality, free FK representation, infrared bound, and GKS edge restoration are established inputs already used in the preceding note. The proof below uses the ordinary four-point inequality only on the original pair model. It assigns no such inequality to a nonlinear predictor. The full signed positive-field Loewner comparison is likewise an inherited Phase-1 theorem, as recorded in provenance-01; it is not newly proved or needed as an extra premise here.

The two-copy construction is given explicitly below, with all constants needed for the application. No historical-priority claim is made for duplication or the FK coupling method.

## 3. A boundary-size-independent even-observable estimate

### 3.1 Two copies and their conditional FK graphs

Start on any finite zero-field ferromagnetic pair graph:
\[
 \mu(\sigma)=Z^{-1}\exp\left(\sum_{\{u,v\}}J_{uv}\sigma_u\sigma_v\right),
 \qquad J_{uv}\ge0.
\]
Let \(\sigma,\tau\) be independent copies. Define
\[
 \eta_x=\frac{\sigma_x+\tau_x}{2},\qquad
 \omega_x=\frac{\sigma_x-\tau_x}{2},\qquad
 A_0=\{x:\sigma_x=\tau_x\},\quad D_0=A_0^c.
 \tag{CC5}
\]
The variables \(\eta\) are signs on \(A_0\) and zero on \(D_0\); \(\omega\) are signs on \(D_0\) and zero on \(A_0\). The duplicated energy is exactly
\[
 \sum_{\{u,v\}}J_{uv}
       (\sigma_u\sigma_v+\tau_u\tau_v)
 =2\sum_{\{u,v\}}J_{uv}(\eta_u\eta_v+\omega_u\omega_v).
 \tag{CC6}
\]
Conditional on the random set \(D_0\), the sign variables on the induced graphs \(D_0\) and \(A_0\) are independent zero-field Ising models with couplings \(2J\). All crossing edges disappear in (CC6). The random partition itself has its actual weight proportional to
\(Z_{D_0}(2J)Z_{A_0}(2J)\); it is not replaced by an independent site partition.

Take the free FK representation separately in the two conditional graphs. Conditional on those two FK configurations, their clusters have independent fair sign labels. An agreement cluster and a disagreement cluster are always distinct, since their vertex sets are disjoint.

For four arbitrary marked vertices, including repetitions, let \(\mathcal E_{ab;cd}\) be the event that \(a,b\) belong to a common disagreement FK cluster and \(c,d\) belong to a common agreement FK cluster. Averaging the cluster labels gives
\[
 \mathbb P(\mathcal E_{ab;cd})
 =E[\omega_a\omega_b\eta_c\eta_d].
 \tag{CC7}
\]
Writing \(G_{uv}=E\sigma_u\sigma_v\), direct expansion using independence of \(\sigma,\tau\) and zero-field symmetry gives
\[
 E[\omega_a\omega_b\eta_c\eta_d]
 =\frac18\left[
 E\sigma_a\sigma_b\sigma_c\sigma_d
 +G_{ab}G_{cd}-G_{ac}G_{bd}-G_{ad}G_{bc}
 \right].
 \tag{CC8}
\]
The original four-point Lebowitz inequality therefore yields
\[
 \boxed{
 0\le\mathbb P(\mathcal E_{ab;cd})
 \le\frac14G_{ab}G_{cd}.
 }
 \tag{CC9}
\]
If a mark would have to lie simultaneously in \(D_0\) and \(A_0\), the event and its exact expression are zero. Thus repetitions and overlapping supports cause no exception to (CC9).

### 3.2 Arbitrary even local functions

For a bounded function \(F\), write
\[
 \operatorname{osc}F=\sup F-\inf F.
\]
Let \(F(\sigma_A)\) and \(H(\sigma_B)\) be bounded even functions of arbitrary finite spin sets \(A,B\):
\[
 F(-\sigma_A)=F(\sigma_A),\qquad H(-\sigma_B)=H(\sigma_B).
\]
The sets need not be disjoint. Put
\[
 L(A,B)=\sum_{a\in A,\ b\in B}G_{ab}.
 \tag{CC10}
\]
Then
\[
 \boxed{
 |\operatorname{Cov}(F,H)|
 \le
 \operatorname{osc}F\,\operatorname{osc}H
 \min\left\{\frac14,\frac18L(A,B)^2\right\}.
 }
 \tag{CC11}
\]

Here is the full cancellation argument. With
\(\Delta F=F(\sigma)-F(\tau)\) and similarly for \(H\),
\[
 \operatorname{Cov}(F,H)=\frac12E[\Delta F\,\Delta H].
 \tag{CC12}
\]
Fix \(D_0\) and both FK configurations. If no disagreement cluster meets both \(A\) and \(B\), flip all disagreement-cluster labels that meet \(A\). On \(A\), this interchanges \(\sigma\) and \(\tau\), so \(\Delta F\) changes sign. It leaves \(H(\sigma),H(\tau)\) unchanged. Thus the conditional label average in (CC12) is zero.

If no agreement cluster meets both supports, instead flip all agreement-cluster labels that meet \(A\). On \(A\), the new pair is \((-\tau,-\sigma)\). Evenness of \(F\) again negates \(\Delta F\), while the two \(H\) values stay unchanged. This conditional average is zero as well.

Consequently a nonzero contribution requires both a disagreement cluster and an agreement cluster to join \(A\) to \(B\). A union bound and (CC9) give probability at most
\[
 \sum_{\substack{a,c\in A\\b,d\in B}}
   \mathbb P(\mathcal E_{ab;cd})
 \le\frac14L(A,B)^2.
\]
Since \(|\Delta F\,\Delta H|
\le\operatorname{osc}F\,\operatorname{osc}H\), this proves the second bound in (CC11). The first is the ordinary covariance bound by the product of the two range lengths divided by four.

The factor in (CC11) is explicit and contains no Walsh-coefficient count or exponential dependence on \(|A|+|B|\). The geometric cross sum remains present; removing it would require another estimate.

### 3.3 The two-spin version keeps the two source leaves separate

For the contact application it is essential to improve on substituting \(B=\{j,k\}\) into the square in (CC11). The resulting \((G_{Aj}+G_{Ak})^2\) would lose the separate source leaves.

For every bounded even \(F(\sigma_A)\),
\[
 \boxed{
 |\operatorname{Cov}(F,\sigma_j\sigma_k)|
 \le\frac{\operatorname{osc}F}{2}
       \left(\sum_{a\in A}G_{aj}\right)
       \left(\sum_{a\in A}G_{ak}\right).
 }
 \tag{CC13}
\]
For \(j=k\), the covariance is zero. For arbitrary \(j,k\), the exact identity
\[
 \sigma_j\sigma_k-\tau_j\tau_k
 =2(\eta_j\omega_k+\omega_j\eta_k)
\]
and (CC12) give
\[
 \operatorname{Cov}(F,\sigma_j\sigma_k)
 =E[\Delta F\,\eta_j\omega_k]
  +E[\Delta F\,\omega_j\eta_k].
 \tag{CC14}
\]
For the first term, the conditional label average vanishes unless the agreement cluster of \(j\) meets \(A\) and the disagreement cluster of \(k\) meets \(A\). Otherwise flipping the unshared cluster changes only the displayed sign factor. The event is covered by
\(\mathcal E_{bk;aj}\), \(a,b\in A\), and its absolute contribution is at most \(\operatorname{osc}F\) times its probability. Equation (CC9) bounds this by
\[
 \frac{\operatorname{osc}F}{4}
       \sum_{a,b\in A}G_{aj}G_{bk}.
\]
The second term has the same bound. This proves (CC13), without a disjointness assumption.

For a nonnegative summable source \(w\), define
\[
 X=\sum_jw_j\sigma_j,\qquad g_a=(Gw)_a.
\]
Summing (CC13) gives the useful scalar form
\[
 \boxed{
 |\operatorname{Cov}(F,X^2)|
 \le\frac{\operatorname{osc}F}{2}
       \left(\sum_{a\in A}g_a\right)^2.
 }
 \tag{CC15}
\]

We also need a one-connection estimate. For any bounded local function \(T(\sigma_A)\),
\[
 |E[T\sigma_j]|
 \le\|T\|_\infty\sum_{a\in A}G_{aj}.
 \tag{CC16}
\]
Indeed, in the original zero-field FK representation the cluster label of \(j\) can be flipped independently of \(T\) unless that cluster meets \(A\). A union bound pays that event. In the application \(T\) is odd, so it also has mean zero.

All these statements pass to the original infinite free state by free exhaustion for fixed local functions. Positive summation and the displayed finite bounds then allow a summable source.

## 4. A complete fourth-contact theorem for actual finite interiors

### 4.1 The actual conditional cumulants

Let \(\{I\}\) be deterministic disjoint finite interiors with no direct edges between different interiors. Retain every other spin in the record \(\mathcal Q\). Let \(A_I\) be the retained vertices adjacent to \(I\). Conditional on \(\mathcal Q\), the original interiors are independent finite pair Ising models with their actual boundary-induced fields.

Keep \(w\ge0\), \(X=\sum_xw_x\sigma_x\), and define
\[
 Y_I=\sum_{x\in I}w_x\sigma_x,\qquad
 M=E[X\mid\mathcal Q].
\]
On each actual boundary fiber put
\[
 V_I=\operatorname{Var}(Y_I\mid\mathcal Q),\qquad
 T_I=\kappa_3(Y_I\mid\mathcal Q),\qquad
 C_I=\kappa_4(Y_I\mid\mathcal Q),
\]
and
\[
 V=\sum_I V_I,\qquad T=\sum_I T_I,\qquad C=\sum_I C_I.
 \tag{CC17}
\]
Each of \(V_I,T_I,C_I\) depends only on the actual retained neighbor spins in \(A_I\). Under their simultaneous flip, \(V_I,C_I\) are even and \(T_I\) is odd.

Let
\[
 D_I=\sum_{x,y\in I}w_xG_{I,0}^{\mathrm f}(x,y)w_y,\qquad
 D=\sum_I D_I,\qquad
 h_I=\sum_{a\in A_I}g_a,\quad g=Gw.
 \tag{CC18}
\]
The matrix in \(D_I\) is the zero-field free covariance on the same open interior. It is not the covariance of a replacement global law.

The already paid uniform-fiber bound says, for every boundary record,
\[
 E\!\left[
 e^{t(Y_I-E[Y_I\mid\mathcal Q])}\mid\mathcal Q\right]
 \le e^{D_It^2/2},\qquad t\in\mathbb R.
 \tag{CC19}
\]
In particular \(0\le V_I\le D_I\). Chernoff's bound and tail integration give
\[
 E[|Y_I-E[Y_I\mid\mathcal Q]|^4\mid\mathcal Q]
 \le16D_I^2.
\]
Cauchy--Schwarz, using also the variance bound, yields the convenient explicit estimates
\[
 |T_I|\le4D_I^{3/2},\qquad
 |C_I|\le19D_I^2.
 \tag{CC20}
\]
No GHS sign is asserted for these mixed-boundary conditional cumulants.

### 4.2 Keep the variance-mixture term with its exact sign

The total fourth-cumulant identity is
\[
 \kappa_4(X)-\kappa_4(M)
 =6\operatorname{Cov}(M^2,V)+4E[MT]+EC+3\operatorname{Var}V.
 \tag{CC21}
\]
This is the earlier exact conditional decomposition, with conditional independence used only to sum the cell cumulants in (CC17).

For the new estimate it is better to rewrite it before taking absolute values. Since
\[
 E[X^2\mid\mathcal Q]=M^2+V,\qquad
 E[XT]=E[MT],
\]
one gets exactly
\[
 \boxed{
 \kappa_4(X)-\kappa_4(M)
 =6\operatorname{Cov}(X^2,V)+4E[XT]+EC-3\operatorname{Var}V.
 }
 \tag{CC22}
\]
This places the original linear source \(X\), rather than the nonlinear predictor, in the two-source-leaf estimate (CC15).

For reference, (CC21) also follows by expanding \(X=M+r\) with
\(E[r\mid\mathcal Q]=0\):
\[
 E[X^4\mid\mathcal Q]=M^4+6M^2V+4MT+C+3V^2,
 \qquad EX^2=EM^2+EV.
\]
Subtracting three times the squared variance proves it. Thus the sign in front of \(\operatorname{Var}V\) in (CC22) has not been assigned heuristically.

### 4.3 Original-covariance contact budget

Define
\[
 \begin{split}
 \mathcal A&=\sum_I D_Ih_I^2,\\
 \mathcal T&=\sum_I D_I^{3/2}h_I,\qquad
 \mathcal C=\sum_I D_I^2,\\
 L_{IJ}&=\sum_{a\in A_I,\ b\in A_J}G_{ab},\\
 \mathcal E&=\sum_{I,J}D_ID_J
       \min\left\{\frac14,\frac18L_{IJ}^2\right\}.
 \end{split}
 \tag{CC23}
\]
Then
\[
 \boxed{
 |\kappa_4(X)-\kappa_4(M)|
 \le3\mathcal A+16\mathcal T+19\mathcal C+3\mathcal E.
 }
 \tag{CC24}
\]
Every quantity on the right uses the original covariance, the specified original source, or a finite-interior free covariance already paid by DSS. All four terms are homogeneous of degree four in \(w\).

To prove (CC24):

* Because \(V_I\) is an even function on \(A_I\), with range contained in \([0,D_I]\), (CC15) gives
  \[
  |\operatorname{Cov}(X^2,V_I)|\le\tfrac12D_Ih_I^2.
  \]
  Summation pays the first term of (CC22).

* Equations (CC16) and (CC20) give
  \[
  |E[XT_I]|\le4D_I^{3/2}h_I.
  \]
  This keeps the actual third conditional cumulant, including its sign changes.

* Equation (CC20) gives \(E|C|\le19\mathcal C\).

* Applying (CC11) to \(V_I,V_J\), including overlapping boundaries, gives
  \[
  \operatorname{Var}V\le\mathcal E
  \le\min\left\{\frac14D^2,\
          \frac18\sum_{I,J}D_ID_JL_{IJ}^2\right\}.
  \tag{CC25}
  \]
  The weaker bound \(D^2/4\) also follows directly from \(0\le V\le D\). No independence of the retained boundary variables is used.

Insert these four bounds in (CC22). This proves the theorem for finite graphs and finite sources. In the original infinite state, the local Gibbs kernels have exactly the same finite-interior form. Truncating the summable source and then using the finite right sides above passes the identities in \(L^4\). The full Poisson source is summable at every fixed \(R\), so this passage introduces no scale-dependent error.

## 5. Paying the complete budget for a Poisson source

### 5.1 Deterministic cell and source bounds

For coordinate separators,
\[
 I_z=mz+\{1,\ldots,m-1\}^3,\qquad
 |I_z|\le m^3,\qquad |A_{I_z}|\le6m^2.
\]
The original infrared estimate and zero-field edge restoration imply
\[
 \sup_{x\in I}\sum_{y\in I}G_{I,0}^{\mathrm f}(x,y)\le Cm^2.
\]
Consequently
\[
 D_I\le Cm^2\sum_{x\in I}w_x^2,\qquad
 D\le Cb^2m^2R^3,\qquad
 D_{\max}:=\sup_I D_I\le Cb^2m^5.
 \tag{CC26}
\]
The source square sum is bounded by \(C_sb^2R^3\), uniformly in the real center.

Now use the actual Poisson envelope (CC4), rather than an infrared convolution bound for \(g\). Since \(w_a=bp((a-c)/R)>0\), division by this exact coefficient gives
\[
 \boxed{
 g_a\le\frac{C_s}{bR^3},\qquad
 h_I\le\frac{C_sm^2}{bR^3}.
 }
 \tag{CC27}
\]
The cancellation of the same profile factor on the two sides of (CC4) is essential. It does not hold merely from a compact profile's nonnegativity.

The geometry needed in (CC26)--(CC27) is only the diameter and retained-boundary-cardinality assumptions stated in Section 1. Thus these estimates also apply to a deterministic nonperiodic family with those same bounds.

### 5.2 Four explicit payments

Using (CC26)--(CC27),
\[
 \begin{aligned}
 \mathcal A
 &\le h_{\max}^2D
 \le C_s m^6R^{-3},\\
 \mathcal T
 &\le D_{\max}^{1/2}h_{\max}D
 \le C_s b^2m^{13/2},\\
 \mathcal C
 &\le D_{\max}D
 \le C_s b^4m^7R^3,\\
 \mathcal E
 &\le D^2/4
 \le C_s b^4m^4R^6.
 \end{aligned}
 \tag{CC28}
\]
Thus an adaptive form of the complete estimate is
\[
 |\kappa_4(X)-\kappa_4(M_m)|
 \le C_s\left[
 m^6R^{-3}+b^2m^{13/2}
             +b^4m^7R^3+b^4m^4R^6
 \right].
 \tag{CC29}
\]
This preserves the actual source normalization \(b=v_{R,c}^{-1/2}\). Applying the existing lower bound
\[
 b^2\le C_sR^{-13/3}
 \tag{CC30}
\]
proves (CC2).

The variance-mixture term in this step is paid by its deterministic range. The more detailed original-covariance estimate (CC25) remains available, but it is not necessary for the enlarged window.

### 5.3 Relative preservation and own-variance normalization

The old Binder growth is
\[
 L_R:=\inf_c R^{3/4}\log(2+R)B_{R,c}\longrightarrow\infty.
 \tag{CC31}
\]
Under the scale condition in (CC3), the first term in (CC2) is
\[
 m^6R^{-3}=O(R^{-3/4}/\log(2+R)).
\]
The other three terms have, before their additional favorable logarithms, the powers
\[
 R^{-91/48},\qquad R^{-73/24},\qquad R^{-7/6},
\]
respectively. Each is \(o(R^{-3/4}/\log(2+R))\). Dividing (CC2) by \(B_{R,c}\) and using (CC31) proves (CC3).

Moreover,
\[
 0\le1-\operatorname{Var}M_m=EV\le D
 \le C_sm^2R^{-4/3}.
 \tag{CC32}
\]
At the window (CC3), this is \(O(R^{-7/12})\), with an additional favorable logarithm, and tends to zero uniformly in the center. The predictor has positive variance for all sufficiently large \(R\), and
\[
 \frac{
  -\kappa_4(M_m)/(\operatorname{Var}M_m)^2
 }{B_{R,c}}
 =
 \frac{-\kappa_4(M_m)}{B_{R,c}}\,
       (\operatorname{Var}M_m)^{-2}
 \longrightarrow1.
 \tag{CC33}
\]
In particular its scalar fourth cumulant is eventually negative in this window. This sign is a consequence of the comparison, not an assumed Lebowitz property of its full tensor.

## 6. More geometry in the variance budget; what it does and does not buy

For ordinary coordinate cells with \(m\le R\), the detailed covariance term also gives
\[
 \mathcal E\le C_s b^4m^{12}R^4.
 \tag{CC34}
\]
Here are the counting details. Write
\(p_z=p((mz-c)/R)\). Since \(m\le R\), profile comparability within a cell gives
\(D_{I_z}\le C_sb^2m^5p_z^2\).
Each \(A_{I_z}\) is contained in six square faces. Summing the infrared kernel on a face gives
\[
 L_{I_zI_{z'}}\le
 \frac{Cm^3}{1+|z-z'|}.
\]
For nearby cells the bound follows by summing \(C/(1+r)\) on two-dimensional faces; for separated cells it follows from
\(|A_{I_z}||A_{I_{z'}}|/\operatorname{dist}(A_{I_z},A_{I_{z'}})\).
Finally, with \(\rho=R/m\ge1\),
\[
 \sum_{z,z'}\frac{p_z^2p_{z'}^2}{(1+|z-z'|)^2}
 \le C_s\rho^4.
\]
For example the inner convolution is bounded by \(C_s\rho\), uniformly in its center, by splitting distances at \(\rho\); the remaining profile square sum is \(O(\rho^3)\). Substitution in (CC25) proves (CC34).

Thus the last term in (CC2) may be replaced, for this geometry, by
\[
 C_s\min\{m^4R^{-8/3},\,m^{12}R^{-14/3}\}.
 \tag{CC35}
\]
For each fixed cell size, (CC29), (CC30), and (CC34) in particular give
\[
 |\kappa_4(X)-\kappa_4(M_m)|=O_{s,m}(R^{-3}).
 \tag{CC36}
\]
This extends the Poisson checkerboard contact order to every fixed ordinary separator cell.

The enlarged \(R^{3/8}\) window instead uses the range branch of (CC35). At that window, the covariance \(\operatorname{Cov}(X^2,V)\) and its two source leaves are the leading payment. A covariance estimate alone followed by Cauchy--Schwarz would lose the gain.

## 7. Nesting, earlier failed estimates, and precise remaining limits

### 7.1 No accumulated depth cost

For
\[
 1=m_0\mid m_1\mid\cdots\mid m_J=m,
 \qquad \mathcal S_m\subset\mathcal S_{m_j},
\]
the actual tower identity gives
\[
 E[E[X\mid\mathcal S_{m_j}]\mid\mathcal S_m]
 =E[X\mid\mathcal S_m].
 \tag{CC37}
\]
The theorem is applied directly to the terminal finite interiors. The intermediate predictors and their residuals need not be independent. The conditional variance correlations in (CC22)--(CC25) are still present and paid.

This terminal statement is distinct from the earlier exact mixed-level identity outside collisions. The latter keeps four possibly different levels in four slots, but excludes terminal-cell collisions. The present theorem includes every collision for the scalar terminal predictor; it does not assert the same new bound for every mixed-level contact tensor.

### 7.2 Why the earlier large-boundary attempts were insufficient

The checkerboard argument in the preceding note expanded an even function of six spins in a finite Walsh basis. Applying that procedure to \(V_I\), a function of \(O(m^2)\) boundary spins, gives an exponential coefficient-count loss if no further structure is used. The two-copy cancellation in Section 3 removes that loss without assuming a Fourier sign for \(V_I\).

There was also a polynomial but insufficient approach. From (CC21), Cauchy--Schwarz and (CC34) give a leading estimate of the order
\[
 \sqrt{\operatorname{Var}V}
 \le C_s b^2m^6R^2
 \le C_sm^6R^{-7/3}.
 \tag{CC38}
\]
For a variance-one positive original source,
\(\operatorname{Var}(X^2)\le2\), so using (CC22) and Cauchy--Schwarz leads to the same order. This only pays \(m\) near
\(R^{19/72}/[\log(2+R)]^{1/6}\), below the already known \(R^{7/24}\) whole-strength window. It is therefore not the source of (CC3).

The successful change is to retain the two distinct source leaves in (CC13), rewrite the exact total-cumulant identity as (CC22), and use the inherited Poisson envelope (CC27). That replaces the leading \(m^6R^{-7/3}\) payment by \(m^6R^{-3}\). The correlated variance mixture is then smaller and can be paid by its range.

### 7.3 Scope comparison

The following are three different existing or newly paid statements for the same Poisson source.

| Object | Sufficient terminal cell scale | Attribution and scope |
|---|---|---|
| Complete predictor whole-axis compensated pressure and full Mellin functional | \(m=O(R^{7/24}/[\log(2+R)]^{1/2})\) | Prior retained-response-08, from the uniform fiber proxy; all strengths |
| Complete terminal predictor fourth cumulant | \(m=O(R^{3/8}/[\log(2+R)]^{1/6})\) | (CC3), including all terminal-cell contacts |
| Positive original fourth marked budget outside terminal-cell collisions, with arbitrary intermediate levels | \(m=O(R^{3/4}/[\log(2+R)]^{1/3})\) | Prior retained-response-08; the contact sector is excluded |

No implication from the last row to either complete-predictor row is used. No implication from fourth-cumulant preservation to whole-axis pressure preservation is used either.

For a compact source, (CC24) remains an exact original-covariance bound, but the global division in (CC27) is unavailable where the source vanishes. The larger Poisson window is therefore not assigned to compact profiles in this note.

The remaining quantitative gap is visible in (CC23): a whole cell is charged through the square of its boundary influence sum. Improving this while keeping the exact conditional law could enlarge the full fourth window further. It would require a stronger estimate on the particular conditional-variance function, or a sharper two-connection boundary budget. An assumption that all generated interactions are pairwise, an independent-boundary replacement, or a sign imposed on the predictor fourth tensor would not supply that missing estimate.

The actual critical model has therefore gained a complete scalar non-Gaussian-budget transfer on a larger terminal-cell window. The existence, uniqueness, non-Gaussianity with a positive limiting defect, and conformal covariance of the requested scaling limit remain unresolved.


## Concurrent source addendum

After the CC derivation was completed, session 2's [fiber-counterterm.md](https://github.com/TheorySwampland/ising-model-cache/blob/58b12d3b25572803c33f49fb7b82b34e779b5f4b/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/fiber-counterterm.md) was read in full at commit \(\texttt{58b12d3b25572803c33f49fb7b82b34e779b5f4b}\), blob \(\texttt{b786f18a0a9a00b1a1bb4ce6050a7d62e4207b7e}\). The shared inputs are the prior UF conditional sub-Gaussian bound, the actual conditional cumulants, and the conditional-expectation tower. That concurrent note develops arbitrary fixed-order local analytic counterterms and source-dependent reconstruction under every integrable terminal retained weight. The present CC increment is instead the original zero-field global even-observable estimate and complete contact control for the bare predictor \(M\). Its global two-copy argument is not extended to arbitrary retained weights, while the larger counterterm windows in the concurrent note do not by themselves control the bare predictor's relative fourth defect. The concurrent FC manuscript is recorded for scope and attribution; it is not a premise of any new CC proof above.


