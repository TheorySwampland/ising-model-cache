# Uniform free-box capture for the critical quartic family

Date: 2026-10-28 (America/Los_Angeles), fourth exploration batch. Status: author derivation, not independently reviewed or a literature-novelty claim.

This note extends an existing finite reflected-Ising boundary estimate through Griffiths–Simon block approximation. The resulting estimate concerns the **homogeneous infinite-volume quartic model at its own critical temperature**, uniformly along hardening. It does not require a plus-boundary one-arm bound or a near-critical supercritical Ising envelope. The reflection and native-component ingredients are inherited from the precisely cited Phase 1 record [R]; the new step is their degree-independent passage to the quartic family and combination with the current hardening comparison.

## 1. Result and conventions

Let
\[
 \rho_g(d\phi)=z_g^{-1}e^{-g(\phi^2-1)^2}\,d\phi,\qquad
 \beta_g=\beta_c(g),
 \quad \beta_I=\beta_c^{\rm Ising}.
 \tag{QB1}
\]
Every unoriented nearest-neighbor edge is counted once. Let \(\mu_g\) denote the infinite-volume free zero-field quartic law at \(\beta_g\). Write \(\mu_I\) for the prescribed critical nearest-neighbor Ising free law.

Put
\[
 \Lambda_N=\{x:\|x\|_\infty\le N\},\qquad
 D_L=\{x:\|x\|_\infty<L\},\qquad L\ge2N\ge2.
\]
For \(0\ne w\ge0\) supported in \(\Lambda_N\), let
\[
 M_w=\sum_xw_x\phi_x,\quad W=\sum_xw_x,\quad
 V_g(w)=E_{\mu_g}M_w^2,\quad
 V_{g,L}(w)=E_{D_L,\beta_g,g}^{\rm f}M_w^2.
 \tag{QB2}
\]
The Ising versions use \(\sigma\), \(\beta_I\), and the same \(w\).

**Theorem QB-A.** There are \(g_0,A<\infty\), independent of \(g,N,L,w\), such that for every \(g\ge g_0\),
\[
 \boxed{
 0\le1-\frac{V_{g,L}(w)}{V_g(w)}
 \le \min\left\{1,\frac{AN}{L-N}\right\}.}
 \tag{QB3}
\]
The same estimate holds for the critical Ising model after increasing \(A\) once. All sources in the positive cone are covered, including a single-site source; no spread-out-source assumption is imposed.

There is also a moment version. For \(k\ge1\), define
\[
 \psi_k(u)=u[1+\log(1/u)]^{k-1}\quad(0<u\le1/2),\qquad
 \psi_k(0)=0.
 \tag{QB4}
\]
Extend it by a fixed bounded value on \(1/2<u\le1\). If
\(\delta=1-V_{g,L}(w)/V_g(w)\le1/2\), then
\[
 0\le E_{\mu_g}M_w^{2k}
       -E_{D_L,\beta_g,g}^{\rm f}M_w^{2k}
 \le C_k V_g(w)^k\psi_k(\delta).
 \tag{QB5}
\]
For \(k=1\), the left side equals \(V_g(w)\delta\). The same right side bounds the absolute difference of a mixed product of \(2k\) linear sources \(M_{h_j}\) with \(|h_j(x)|\le w_x\). Odd total moments vanish. Constants \(C_k\) do not depend on \(g\).

The finite-box source is always normalized by the stated variance; a restriction of an infinite sampled FK graph is not substituted for a fresh free-box law.

## 2. The finite Ising input and why its constant survives block approximation

### 2.1 Reflected source screening

Here is the exact inherited input [R, Section 2, equations (10)–(14)]. Let a finite ferromagnetic Ising graph decompose as
\(H=A\sqcup B\sqcup\theta A\), with \(\theta\) fixing \(B\) pointwise and no edge directly from \(A\) to \(\theta A\). For labeled vertices \(u,v\in A\), the unnormalized mass that the marked component of a current with sources \(u\triangle v\), together with an independent sourceless current, meets \(B\) is at most
\[
 H_{uv}(B)\le2G_H(u,\theta v).
 \tag{QB6}
\]
This is valid for repeated labels and has **no degree, vertex-count, or coupling-size constant**.

The scope of the proof matters for the extension. Conditional on boundary spins \(\zeta\), the two halves have the same partition function \(Z(\zeta)\), and the boundary law is proportional to \(q(\zeta)Z(\zeta)^2\). For an interior deletion \(C\), set
\[
 r_C(\zeta)=Z_{A\setminus C}(h^\zeta)/Z_A(h^\zeta),
 \qquad r_{C,0}=Z_{A\setminus C}(0)/Z_A(0).
\]
Expansion of boundary edges and GKS make both normalized boundary polynomials \(p_U\) and \(p_A-p_U\) have nonnegative Walsh coefficients. Therefore
\[
 E r_C^2\le r_{C,0}E r_C.
 \tag{QB7}
\]
This is an averaged inequality under the squared boundary partition weight, not a pointwise assertion at an arbitrary signed field.

With nonnegative connected two-current coefficients \(a_C\), signed-field switching gives, in the notation \(g=G_H(u,v)\), \(g_0=G_A(u,v)\), \(Q=G_H(u,\theta v)\), and \(K=g-H_{uv}(B)\),
\[
 g-Q=\sum_Ca_C E r_C^2,\qquad
 K=\sum_Ca_C(E r_C)^2,\qquad
 g_0=\sum_Ca_Cr_{C,0}^2.
 \tag{QB8}
\]
The signed-field identity is obtained by preserving the total current, including the sign of ghost-edge weights, before summing the component that avoids the ghost. The remaining partition square is positive. Absolute convergence holds on a finite graph. QB7 and Cauchy–Schwarz give
\(g-Q\le\sqrt{g_0K}\); with \(0\le g_0\le g\), this implies QB6. The zero-\(g_0\) case is handled directly by the nonnegative sums. These are the inherited algebraic steps; none depends on a bound on the graph degree.

### 2.2 From component screening to a purely spin variance inequality

For any finite Ising graph and nonnegative coefficients \(a_v\), choose ordered marks with weights
\(a_ua_vG_H(u,v)/V_H(a)\), and retain the complete marked component in the current's odd-edge graph. The induced odd graph has the usual \(\tanh J\) weights. The elementary vertex log-supermodularity of its even partition function gives, for an induced subgraph \(D\) containing the source,
\[
 0\le1-\frac{V_D(a)}{V_H(a)}
 \le P_H^a(C\not\subset D).
 \tag{QB9}
\]
Indeed, the exact weight of a retained record \((u,v,C,\eta_C)\) is
\[
 \frac{a_ua_v(\tanh J)^{\eta_C}Z_{\rm ev}(H\setminus C)}
      {V_H(a)Z_{\rm ev}(H)}.
\]
For records contained in \(D\), the ratio
\(Z_{\rm ev}(H\setminus C)/Z_{\rm ev}(H)\)
is at most its counterpart in \(D\). Summing this pointwise comparison gives QB9. The vertex insertion ratio has a positive expansion in even spin correlations, so GKS proves the needed log-supermodularity on any finite ferromagnetic graph. This is [R, equations (3)–(7)].

Now put Ising blocks at the sites of an even physical torus of side \(2T\), with \(T>4L\). Inside each block allow arbitrary nonnegative couplings; between neighboring physical blocks use reflection-symmetric nonnegative couplings. Reflect each face \(x_i=\pm L\), retaining the second fixed plane on the torus. The reflection fixes every block coordinate at a plane site. There are still no edges between the two open half-slabs.

Exiting \(D_L\) requires hitting one of its six physical face layers. The odd marked component is contained in the marked sourced-plus-sourceless current component. Contracting QB6 with \(a_ua_v\) and using QB9 yields the **finite spin inequality**
\[
 0\le V_T(a)-V_{D_L}(a)
 \le2\sum_{\text{six faces }F}\sum_{u,v}a_ua_v
                  G_T(u,\theta_Fv).
 \tag{QB10}
\]
Every source block lies in \(\Lambda_N\). Internal edges cannot jump a physical face. Internal block degree and block size are unrestricted. QB10 is the only boundary inequality that is passed to the continuous-spin limit; no limit of a quartic current component is being asserted.

## 3. Griffiths–Simon passage at fixed physical volume

For fixed \(g\), the quartic site law has a ferromagnetic Ising-block approximation
\[
 \Phi_{x,n}=\sum_{i=1}^{n}Q_{n,i}\sigma_{x,i},
 \qquad Q_{n,i}\ge0.
 \tag{QB11}
\]
The standard construction can use a common positive weight in each block. Its internal couplings and the interblock couplings
\(\beta_g Q_{n,i}Q_{n,j}\) are nonnegative for sufficiently large \(n\). The finite-volume convergence includes every polynomial moment; see [GPPS, Proposition 3.24], with \(a=-2g\). The same construction works on any fixed finite physical graph, including the torus and the induced free box.

Apply QB10 to the Ising approximation with coefficients \(a_{x,i}=w_xQ_{n,i}\). Both its variance and its reflected cross-correlation sum become polynomial moments of the block fields. Let \(n\to\infty\) at fixed \(g,T,L,N,w\). Moment convergence gives
\[
 0\le V_{g,T}(w)-V_{g,L}(w)
 \le2\sum_F\sum_{x,y}w_xw_yG_{g,T}(x,\theta_Fy).
 \tag{QB12}
\]
No critical temperature of an approximating Ising-block model is used. The finite reflected inequality was valid at every coupling, so the approximation is evaluated directly at the fixed target \(\beta_g\).

The nearest-neighbor quartic model in dimension three has a unique critical Gibbs state by [GPPS, Theorems 1.2 and 1.3]. Finite-torus subsequential limits satisfy that specification; the standard uniform local moment bounds give polynomial uniform integrability. Consequently the torus limit is the same \(\mu_g\) as the free limit.

Let \(T\to\infty\), still at fixed \(g,N,L,w\). Translation invariance and MMS give
\[
 \boxed{
 0\le V_g(w)-V_{g,L}(w)
 \le12W^2G_g\bigl(2(L-N)e_1\bigr).}
 \tag{QB13}
\]
Every limiting step has fixed observation and boundary scales. The estimates below then make the conclusion uniform in those scales and in \(g\).

## 4. Uniformity along the hardening family

The two-sided critical comparison in
[critical-boundary-comparison.md](critical-boundary-comparison.md), BC35, places \(\beta_g\) in a fixed positive compact interval for all large \(g\). Also the one-site reference variance
\(v_g^{(0)}=\int\phi^2\rho_g(d\phi)\)
is between two positive constants, for example \(1/2\) and \(2\), by the one-site radial concentration estimate.

The sliding-scale infrared theorem [ADC, Theorem 5.6] and MMS apply to common real-valued, sub-Gaussian site laws. If a unit single-site-variance convention is used, rescale \(\phi\) by \(\sqrt{v_g^{(0)}}\); the effective coupling is then
\(\widehat\beta_g=\beta_gv_g^{(0)}\), which stays in the same type of positive compact interval. The ratio of truncated susceptibilities is unchanged by this rescaling. Thus there is one \(K<\infty\) such that
\[
 \chi_s(g)\le K(s/r)^2\chi_r(g)
 \quad(s\ge r\ge1,\ g\ge g_0),
 \qquad
 \chi_r(g)=\sum_{x\in\Lambda_r}G_g(x).
 \tag{QB14}
\]
The critical endpoint is legitimate by critical uniqueness/continuity. No four-dimensional triviality conclusion from [ADC] is used.

For completeness the remaining source estimate is elementary. Put
\(T_N=\sum_{z\in\Lambda_{2N}}\phi_z\). Positivity and translation invariance imply
\[
 \operatorname{Cov}(M_w,T_N)\ge W\chi_N(g),\qquad
 \operatorname{Var}T_N\le2000K N^3\chi_N(g).
\]
Therefore
\[
 V_g(w)\ge\frac{W^2\chi_N(g)}{2000K N^3}.
 \tag{QB15}
\]
MMS gives \(G_g(se_1)\le27\chi_s(g)/s^3\); using QB14, for \(s\ge N\),
\[
 G_g(se_1)\le\frac{27K\chi_N(g)}{sN^2}.
 \tag{QB16}
\]
Insert \(s=2(L-N)\) in QB13. This proves QB3, for example with
\(A=324000K^2\), after increasing it to cover the critical Ising law as well. The constant is not optimized.

This relative variance estimate does not rely on an upper bound for the ordinary wired magnetization. It screens an even source through the reflected source-component identity.

## 5. All fixed mixed moments pass through the same approximation

We give the dimension-independent finite Ising inequality used here, also developed in [R, equations (28)–(29)].

Couple the FK laws of a finite graph and its induced source-containing subgraph monotonically. On the source support the lower partition refines the upper partition. Let
\[
 S=\sum_{\text{upper clusters }C}\left(\sum_{x\in C}a_x\right)^2,
 \quad
 Q=\sum_{\text{lower clusters }D}\left(\sum_{x\in D}a_x\right)^2,
 \quad R=S-Q\ge0.
\]
Then \(E S=V_H(a)\) and \(E R=V_H(a)-V_D(a)\).

For a tuple of \(2k\) spin occurrences, conditional cluster-color expectation is the indicator that every cluster has even source parity. If this indicator is one for the upper partition and zero for the lower, an upper-compatible Wick pairing exists and no lower-compatible pairing exists. Hence, coefficient by coefficient,
\[
 0\le E_H M_a^{2k}-E_D M_a^{2k}
 \le(2k-1)!!E(S^k-Q^k)
 \le k(2k-1)!!E(RS^{k-1}).
 \tag{QB17}
\]
This remains valid for repeated vertices.

Conditional Jensen and Ising Gaussian moment domination give
\[
 E S^m\le E_H M_a^{2m}\le(2m-1)!!V_H(a)^m.
 \tag{QB18}
\]
Let \(\delta=(V_H-V_D)/V_H\). For any integer \(m>k\), use \(R\le S\) and Hölder with
\(\theta=(m-k)/(m-1)\) to obtain
\[
 \frac{E(RS^{k-1})}{V_H^k}
 \le [(2m-1)!!]^{(k-1)/(m-1)}
       \delta^{(m-k)/(m-1)}.
 \tag{QB19}
\]
Choose \(m\) at least \(2k\) and of order \(1+\log(1/\delta)\). The bound
\((2m-1)!!\le(2m)^m\) then gives
\[
 E(RS^{k-1})\le C_kV_H^k\psi_k(\delta).
 \tag{QB20}
\]
The \(\delta=0\) case follows from \(R=0\) almost surely.

Every zero-field monomial increases under domain enlargement. Therefore absolute mixed-source differences with coefficients dominated by \(a\) are bounded by the positive-source difference in QB17. This does not require monotonicity of a fourth cumulant.

Apply QB17–QB20 on the GS blocks with \(a_{x,i}=w_xQ_{n,i}\). The final inequality involves only finitely many block moments and their variances. It passes first through the GS limit and then through the free-volume limit. The constants are independent of the number of clones. This proves QB5 and its mixed version for \(\mu_g\). Quartic GHS also gives
\[
 E_{\mu_g}M_w^{2m}\le(2m-1)!!V_g(w)^m.
 \tag{QB21}
\]

In particular, when \(\delta\le1/2\), both Binder normalizations are positive and
\[
 \left|
 3-\frac{E_{\mu_g}M_w^4}{V_g(w)^2}
 -\left(3-\frac{E_{D_L}^{\rm f}M_w^4}{V_{g,L}(w)^2}\right)
 \right|
 \le C\delta[1+\log(1/\delta)].
 \tag{QB22}
\]
The exact \(O(N/L)\) original-Ising two-current Binder result in session 3 is sharper for that model. QB22 is sufficient here and is passed to the physical quartic law without assuming a corresponding tangled-current record identity.

## 6. A Hilbert-valued coupling form

The maximal-block coloring lemma in
[thermal-modulus.md](thermal-modulus.md), Theorems TM-C and TM-GS, supplies a useful additional consequence. For any finite Hilbert-valued coefficients \(h_x\) with \(\|h_x\|\le w_x\), a coupling of the full critical law and the fresh free-box law can be chosen so that
\[
 \boxed{
 E\left\|\sum_xh_x(\phi_x-\phi_x^{(L)})\right\|^2
 \le V_g(w)-V_{g,L}(w)
 \le \delta V_g(w).}
 \tag{QB23}
\]
It is useful to spell out why this also survives the GS limit. In a coupled pair of nested Ising FK partitions, give the fine clusters independent fair colors. Each coarse cluster takes the color of its fine child with largest scalar \(w\)-mass. If the child masses are \(a_i\), their vector coefficients \(b_i\) satisfy \(\|b_i\|\le a_i\). With the maximal child labeled \(1\), the conditional error is at most
\[
 \left\|\sum_{i>1}b_i\right\|^2+\sum_{i>1}\|b_i\|^2
 \le \left(\sum_i a_i\right)^2-\sum_i a_i^2.
 \tag{QB24}
\]
The final inequality follows from
\(\sum_i a_i^2\le a_1\sum_i a_i\).
Different coarse clusters use disjoint fine colors and hence have the required independent marginal colors.

There is no clone-count constant. Polynomial moment convergence and joint tightness pass the coupling to the finite quartic fields. Free-domain exhaustion passes it to the full critical state. Only finitely many source coordinates enter the cost, and their joint second moments are uniformly integrable. Both prescribed field marginals are preserved.

## 7. Consequence and boundary of the result

QB3 removes the specific missing free-box capture input recorded in the previous session-7 status. It is uniform over the homogeneous critical hardening family and is compatible with the finite-box \(L^2/g\) comparison. The resulting infinite-volume window and full-field consequences are derived separately in
[homogeneous-hardening-window.md](homogeneous-hardening-window.md).

The theorem does not compare free and wired magnetizations, prove a polynomial critical one-arm upper bound, or establish a non-Gaussian scaling limit. It uses an even-source reflection argument and its exact degree-independent GS passage.

## Sources and ownership

- **[R]** Phase 1 author manuscript, [native-component-finite-volume-localization.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md), fixed revision `ad44e35149b82033b1705c47aabe30227b469c73`, blob `7884d5518d30a644b4882b25fff05251cf61dc5a`. Read for its exact finite-graph scope. Equations (3)–(7), (10)–(15), and (28)–(29) supply the inherited native-component, reflected-screen, and moment arguments reconstructed here. Historical review labels are not treated as certification. Session 3's [native-window.md](https://github.com/TheorySwampland/ising-model-cache/blob/39a4810d2c907ef780a912477bb43278d53adcad/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/native-window.md), at [39a4810d](https://github.com/TheorySwampland/ising-model-cache/commit/39a4810d2c907ef780a912477bb43278d53adcad), prompted this extension and preserves the same source ownership.
- **[GPPS]** T. Gunaratnam, C. Panagiotis, R. Panis and F. Severo, *Random tangled currents for \(\varphi^4\): translation invariant Gibbs measures and continuity of the phase transition*, [arXiv:2211.00319v2](https://arxiv.org/html/2211.00319v2). Proposition 3.24 supplies all finite-volume polynomial moments in the GS approximation; Theorems 1.2 and 1.3 identify the critical infinite-volume quartic state; Propositions 3.18–3.20 supply GKS and domain monotonicity.
- **[ADC]** M. Aizenman and H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi^4_4\) models*, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4). Section 5's stated real-spin scope, Proposition 5.1, and Theorem 5.6 are the MMS and sliding-infrared inputs. They apply in \(d>2\). No four-dimensional Gaussian conclusion is used.
- **Local inputs:** [critical-boundary-comparison.md](critical-boundary-comparison.md), BC35; [critical-window.md](critical-window.md), uniform radial and local moment bounds; [thermal-modulus.md](thermal-modulus.md), source-envelope Hilbert coupling.

The new contributions here are the fixed-volume GS passage of the finite reflected estimate, uniformity along the critical quartic hardening family, and its physical moment/coupling consequences. No numerical check is used as a substitute for these arguments.

