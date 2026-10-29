# Research status — Phase 2, session 7

Updated: 2026-10-28 (America/Los_Angeles), fourth exploration batch. The complete [ENTRY.md](../ENTRY.md) was reread on resumption. The authoritative problem, direction, and original model are unchanged.

**The complete critical three-dimensional Ising conformal-limit proposition remains open; it has not been refuted.** The homogeneous hardening comparison is now quantitative: \(g(a)\gg a^{-2}\) suffices for matching variance-normalized Schwartz fields and all fixed moments. A fixed-power limit with all moments on either side transfers under that same window. This is a comparison theorem, not existence of the required non-Gaussian conformal field.

All new results have author derivations and identified inputs. They are not independently reviewed, formally certified, or claimed to be novel in the literature. The main new boundary theorem adopts an explicitly identified Phase 1 reflected-Ising argument and proves its Griffiths–Simon passage; that inherited research input is not relabeled as a published theorem.

The preceding unit commits are [17bfe834](https://github.com/ACACIA0047/ising-model-cache/commit/17bfe834bde303a3e7160783bdd00bc489076071), [bd2d5fc0](https://github.com/ACACIA0047/ising-model-cache/commit/bd2d5fc05459b567c170fc01b952ba95698f5e70), and [b83eb6c7](https://github.com/ACACIA0047/ising-model-cache/commit/b83eb6c751a756325e393432cc83e0efe33dc5e1). This batch started from the last of these and adds five complete notes.

## 1. Explicit comparison of the two homogeneous infinite-volume critical states

Let \(\mu_I\) be the prescribed critical nearest-neighbor Ising free law, and let \(\mu_g\) be the homogeneous quartic free law at \(\beta_g=\beta_c(g)\), with the exact potential \(g(\phi^2-1)^2\).

For any nonzero \(w\ge0\) supported in a lattice cube of radius \(N\), set
\[
 v_I=E_{\mu_I}\left(\sum_xw_x\sigma_x\right)^2,\qquad
 X=\frac{\sum_xw_x\sigma_x}{\sqrt{v_I}},\qquad
 Y=\frac{\sum_xw_x\phi_x}{\sqrt{v_I}},\qquad x=\frac{N^2}{g}.
\]
The new [homogeneous-hardening-window.md](../work/homogeneous-hardening-window.md), HW-A, proves for every fixed \(k\ge1\), once \(x\) is small and \(g\) exceeds the order-dependent threshold,
\[
 \boxed{
 |E_{\mu_g}Y^{2k}-E_{\mu_I}X^{2k}|
 \le C_kx^{1/3}[1+\log(1/x)]^{k-1}.}
 \tag{S7.1}
\]
Odd moments agree. The same bound holds for mixed products of \(2k\) signed or complex source profiles dominated by \(w\), with the common normalization \(v_I^{1/2}\).

Consequently
\[
 \frac{V_g(w)}{V_I(w)}=1+O(x^{1/3}),\qquad
 |\mathcal B_g(M_w)-\mathcal B_I(M_w)|
 \le Cx^{1/3}[1+\log(1/x)],
 \tag{S7.2}
\]
where \(\mathcal B(Z)=3-EZ^4/(EZ^2)^2\).
These are comparisons of the actual infinite-volume critical laws. A finite hybrid background is not substituted for \(\mu_g\).

The proof chooses an intermediate free box of radius
\[
 L=\lceil(Ng)^{1/3}\rceil.
 \tag{S7.3}
\]
The new boundary error is of order
\((N/L)[1+\log(L/N)]^{k-1}\), while the previous exact FK hardening comparison inside that box costs \(L^2/g\). Both tend to zero if \(N^2/g\to0\). There is no \(L^3/g^2\) remainder budget and no logarithm in the sufficient hardening window itself. The displayed rate is not asserted optimal.

## 2. The boundary input is now proved for the quartic family

The central new step is [quartic-boundary-capture.md](../work/quartic-boundary-capture.md). Write \(D_L=\{x:\|x\|_\infty<L\}\), and let \(V_{g,L}(w)\) be the variance of the same source under the fresh free-box quartic law at \(\beta_g\). For \(L\ge2N\),
\[
 \boxed{
 0\le1-\frac{V_{g,L}(w)}{V_g(w)}
 \le \min\left\{1,\frac{AN}{L-N}\right\},}
 \tag{S7.4}
\]
with \(A\) independent of \(g\) for all sufficiently large \(g\), and independent of the source shape. The same bound holds for critical Ising.

The construction preserves the order of limits:

1. An inherited **finite** reflected-Ising estimate bounds a positive source's free-box variance loss by six reflected two-point sums. Its constant has no graph-degree or block-size dependence.
2. Apply that estimate to the finite Griffiths–Simon Ising blocks approximating the quartic field. The internal block degree may grow, but the constant does not. Pass all polynomial moments at fixed physical torus, box, and \(g\).
3. Use the published critical quartic uniqueness theorem to identify the torus limit with the prescribed free state.
4. Apply the real-spin sliding-scale infrared theorem and MMS. After a harmless single-site variance normalization, the effective critical coupling stays in a positive compact interval by the preceding \(O(1/g)\) critical-shift theorem.

The resulting physical covariance inequality is
\[
 V_g(w)-V_{g,L}(w)
 \le12\left(\sum_xw_x\right)^2G_g(2(L-N)e_1).
 \tag{S7.5}
\]
A positive-source Cauchy–Schwarz bound and the sliding susceptibility inequality turn S7.5 into S7.4. Neither a polynomial wired one-arm estimate nor critical asymptotic exponents are required.

For \(\delta=1-V_{g,L}/V_g\), the same GS passage gives
\[
 |E_{\mu_g}M_w^{2k}-E_{D_L}^{\rm f}M_w^{2k}|
 \le C_kV_g(w)^k\,
       \delta[1+\log(1/\delta)]^{k-1}.
 \tag{S7.6}
\]
A nested-FK partition argument proves this finite-spin inequality before taking the block limit. It counts the upper-compatible Wick pairings lost under refinement, uses conditional cluster variances, and applies Gaussian moment domination. Mixed signed profiles use the same positive envelope. No cumulant monotonicity is asserted.

A Hilbert-valued source coupling is available as well:
\[
 E\left\|\sum_xh_x(\phi_x^\infty-\phi_x^{D_L})\right\|^2
 \le V_g(w)-V_{g,L}(w),\qquad \|h_x\|\le w_x.
 \tag{S7.7}
\]
The coupling is between the full critical law and a fresh free-box law. The source support remains inside the box.

**Ownership.** The inherited reflection and complete marked-component arguments are from the Phase 1 [native-component-finite-volume-localization.md](https://github.com/ACACIA0047/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md), at fixed revision `ad44e35149b82033b1705c47aabe30227b469c73`. Its relevant finite scope was read. Session 3's current native-window note prompted this extension. The new contribution is the degree-independent GS passage and its uniform critical quartic application, not discovery of the original reflection mechanism.

Published inputs are Gunaratnam–Panagiotis–Panis–Severo, arXiv:2211.00319v2, Proposition 3.24 and Theorems 1.2–1.3; and Aizenman–Duminil-Copin, arXiv:1912.07973v4, Section 5, Proposition 5.1 and Theorem 5.6. Their exact roles and limits are stated in the proof note. No four-dimensional triviality result is imported into dimension three.

## 3. Full Schwartz fields, fixed-power transfer, and an explicit faster band

Fix \(f_0\in C_c^\infty(\mathbb R^3)\), nonnegative and at least one on \([-2,2]^3\), and use the original Ising variance
\[
 v_a=E_{\mu_I}\left(\sum_xf_0(ax)\sigma_x\right)^2.
\]
Define
\[
 \Psi_{a,I}(f)=v_a^{-1/2}\sum_xf(ax)\sigma_x,\qquad
 \Psi_{a,g}(f)=v_a^{-1/2}\sum_xf(ax)\phi_x.
 \tag{S7.8}
\]

Under
\[
 \boxed{a^2g(a)\longrightarrow\infty,}
 \tag{S7.9}
\]
HW-B proves tightness of both families in \(\mathcal S'\), agreement of every fixed mixed Schwartz moment up to \(o(1)\), and equality of all possible subsequential field laws along the same mesh families. Every such limit has variance one at \(f_0\). The statements cover **all real meshes**, not only a selected sequence.

The full-field step has explicit uniform control. With
\(P(f)=\sum_{z\in\mathbb Z^3}\sup_{u\in z+[0,1]^3}|f(u)|\),
both models satisfy
\[
 \|\Psi_{a,\cdot}(f)\|_p\le C_pP(f).
 \tag{S7.10}
\]
Translation, positive correlations, and GHS prove this by covering physical space with unit cubes. It pays the Schwartz tails. A Hermite-basis estimate gives a uniformly bounded second moment in the negative oscillator space \(\mathscr H_{-5}\), compactly embedded in \(\mathscr H_{-6}\). Thus tightness and all-moment uniform integrability are supplied, rather than assumed.

For the exact fixed-power fields
\[
 \Phi_{a,\cdot}=c\,a^{3-\Delta}\sum_x(\text{spin})_x\delta_{ax},
 \qquad c>0,\quad \tfrac12<\Delta<1,
\]
HW-C proves the following conditional equivalence: **if either family converges in law with all mixed Schwartz moments under S7.9, then the other has the identical limits.** The premise bounds its variance at \(f_0\); the proved variance ratio bounds the common deterministic conversion factor from S7.8. Any established limiting non-Gaussianity, OS properties, or smooth/conformal Schwinger identities then transfer. Their existence is not proved here.

There is also an unconditional comparison band, replacing the previous unestimated diagonal thresholds. Put
\[
 \Gamma_{\rm exp}(a)
 =g_*\exp\{10[\log(1/a)]^2\}.
 \tag{S7.11}
\]
For every \(g(a)\ge\Gamma_{\rm exp}(a)\), HW-D couples the two actual full critical fields so that
\[
 \boxed{
 \|\Phi_{a,g(a)}-\Phi_{a,I}\|_{L^p(\mathcal E)}
 =o(a^M)
 \quad\text{for every fixed }p\ge1,\ M>0,}
 \tag{S7.12}
\]
where
\(\mathcal E=\{T:(1+|u|^2)^{-3}T\in H^{-2}(\mathbb R^3)\}\).
The same band is independent of the source, moment order, trial \(\Delta\), and fixed \(c\).

This uses a large deterministic source core, the two critical free-box couplings, a four-way finite FK sandwich, and uniform radial concentration. All omitted weighted tails are explicit. The superalgebraic error transfers every mixed Schwartz moment difference without assuming bounded target moments, and transfers any existing field-law limit by tempered-distribution Lévy continuity. It still does not prove that either family has a limit.

## 4. Thermal moduli without an exponential Fourier sum

The new [thermal-modulus.md](../work/thermal-modulus.md) gives an independent homogeneous comparison mechanism. Let
\[
 \Delta_tG(x,y)=G_{\beta_I+t}(x,y)-G_{\beta_I-t}(x,y).
\]
The order-independent FK sandwich and a common four-way coupling imply
\[
 \boxed{
 \|(s|_\Lambda)_*\mu_g-(\sigma|_\Lambda)_*\mu_I\|_{\rm TV}
 \le\min\left\{1,
       \sum_{\{x,y\}\subset\Lambda}\Delta_{C/g}G(x,y)\right\}.}
 \tag{S7.13}
\]
The sum is over unordered distinct pairs. Agreement of the extreme induced FK partitions permits identical coloring of both middle partitions. This replaces the earlier \(2^{|\Lambda|}\)-term Fourier estimate by a quadratic number of two-point increments.

The deterministic coloring lemma behind S7.7 is particularly reusable. For nested partitions, give each coarse block the color of its fine child of maximal envelope mass. If \(\|h_x\|_{\mathcal H}\le w_x\), its Hilbert mean-square error is at most
\[
 w^T(C_{\rm coarse}-C_{\rm fine})w.
 \tag{S7.14}
\]
There is no degree, clone-count, or dimension factor. Joint tightness and physical second-moment convergence pass it through GS approximations. Higher-moment bounds are also supplied.

For a nonnegative source, write
\[
 \varepsilon_g(w)=
 \frac{w^T\Delta_{C/g}G\,w}{w^TG_{\beta_I}w}.
\]
The actual infinite-volume physical moments satisfy
\[
 |E Y^k-E X^k|
 \le C_k\bigl(\sqrt{\varepsilon_g(w)}+g^{-1}\bigr)
 \tag{S7.15}
\]
for each fixed even \(k\), when \(\varepsilon_g(w)\le1\). The second-moment rate improves to \(C(\varepsilon_g+g^{-1})\).

Finite wired/free partition functions provide upper certificates for this thermal modulus. A further exact edge-path argument reduces it to a nearest-neighbor energy increment, but with an exponential path cost. Those reductions do not independently provide polynomial thermal rates. The new free/infinite boundary method in Sections 1–3 bypasses that remaining wired/free thermal difficulty.

## 5. A fixed inhomogeneous soft model with matching broad-source behavior

The new [inhomogeneous-hardening.md](../work/inhomogeneous-hardening.md) treats site-dependent \(g_x\in[g_{\min},\infty]\), with \(g_x=\infty\) denoting a hard site, at the fixed interaction \(\beta_I\). It first constructs a canonical infinite-volume free Gibbs law through GKS-monotone local moments, uniform exponential-quadratic bounds, moment determinacy, and passage of the local DLR kernels. No uniqueness of all Gibbs states of the inhomogeneous model is assumed.

Put \(\tau_x=1/g_x\) and
\[
 \mathcal K(\tau)=
 \sup_z\sum_xG_I(z,x)
       \left(\tau_x+\sum_{y\sim x}\tau_y\right).
 \tag{S7.16}
\]
A marked-site refinement of the radial polymer proof gives the exact spatial FK comparison
\[
 J_{xy}^{\pm}
 =\beta_Ie^{\pm C(\tau_x+\tau_y)}
 \quad(x\sim y).
 \tag{S7.17}
\]
Physical monomial prefactors retain
\(\sum_xm_x\tau_x\), rather than only the worst stiffness.

For small \(\mathcal K(\tau)\), normalized positive summable sources have fixed-order moment error
\(C_p[\mathcal K(\tau)+\tau_{\max}]\).
More strongly, if the weighted potential tails vanish, **one fixed profile** has the same broad Schwartz-source normalized moments and possible subsequential laws as critical Ising when the observation radius tends to infinity.

An explicit profile is
\[
 \boxed{g_x=L(1+|x|_\infty)^\alpha,\qquad\alpha>2,}
 \tag{S7.18}
\]
with fixed sufficiently large \(L\). Every site can remain soft. Its weighted potential is \(O_\alpha(L^{-1})\) and its tail beyond radius \(A\) is
\(O_\alpha(L^{-1}A^{2-\alpha})\).

The infrared comparison uses delocalization of normalized source influence, the spatial response energy, and a degree-two physical/own-sign coupling. Unequal-site GHS supplies higher moments, so the qualitative all-moment theorem does not require one fixed \(L\) to exceed every order-dependent radial threshold.

This is an inhomogeneous Gibbs comparison. It does not establish criticality or uniqueness for the new profile, and its increasing stiffness at spatial infinity is not a homogeneous Wilson–Fisher construction. Its normalization remains the original Ising covariance.

## 6. Conditional Gaussian amplitude noise and its explicit cumulants

The new [conditional-noise-transfer.md](../work/conditional-noise-transfer.md) conditions on all signs, sets
\[
 m_x(s)=E[\phi_x\mid s],\qquad
 t=(8g)^{-1/2},\qquad \xi_x=(\phi_x-m_x(s))/t,
 \qquad b_x=s_x\sum_yJ_{xy}s_y,
\]
and extends the complete amplitude expansion to physical sources of size \(\sqrt g\). Uniformly on every fixed complex source polydisc,
\[
 \begin{aligned}
 \log E_s e^{\sum_xz_x\xi_x}
 ={}&\frac12\sum_xz_x^2-\frac t2\sum_xs_xz_x^3\\
 &+t^2\left[
 \sum_xz_x^4+
 \sum_x\left(\frac{15}{4}-\frac32b_x\right)z_x^2+
 \sum_{\{x,y\}}J_{xy}z_xz_y\right]
 +O_{\rm local}(t^3).
 \end{aligned}
 \tag{S7.19}
\]
The final notation means a complete connected-support holomorphic interaction with exponentially weighted norm \(O(t^3)\). Every remainder term has its constant and linear source parts removed. No generated interaction is discarded.

This proves, uniformly in the sign record and graph,
\[
 \left\|\sum_xw_x(\phi_x-m_x(s))\right\|_{p,s}
 \le C_p\|w\|_2/\sqrt g.
 \tag{S7.20}
\]
After conditional covariance normalization, finite source vectors converge to a standard Gaussian as \(g\to\infty\), or as their orthonormal coefficients become delocalized at fixed sufficiently large \(g\). Their joint limit is independent of retained sign information. At fixed \(g\), omitting that covariance normalization can leave an unestimated covariance-mixture term.

For the scalar conditional residual \(N_w\), the fourth-defect tangent is
\[
 \mathcal B_s(N_w)
 =-\frac3g\frac{\sum_xw_x^4}{(\sum_xw_x^2)^2}
 +O\left(g^{-3/2}
          \frac{\|w\|_\infty^2}{\|w\|_2^2}\right).
 \tag{S7.21}
\]
It is a microscopic residual statistic, not a positive macroscopic Binder witness for the full field.

For any \(g(a)\to\infty\),
\[
 \sqrt{8g}\,a^{3/2}
 \sum_x f(ax)(\phi_x-m_x(s))
 \ \Longrightarrow\ \mathcal W(f)
 \tag{S7.22}
\]
as a full spatial white-noise field, with all mixed Schwartz moments and conditional uniformity in the signs. Sampling estimates and compact embeddings between explicit negative oscillator spaces pay tightness.

At the original trial exponent, the residual has the stronger full-field estimate
\[
 E_s\left\|
 c\,a^{3-\Delta}\sum_x(\phi_x-m_x(s))\delta_{ax}
 \right\|_{\mathscr H_{-4}}^2
 \le Cc^2a^{3-2\Delta}/g.
 \tag{S7.23}
\]
It vanishes even at fixed sufficiently large \(g\), with no critical field-variance premise. Thus possible non-Gaussian critical laws must be carried by the retained conditional means; the theorem does not construct their limit.

One specific wording error in [source-matching.md](../work/source-matching.md) was corrected. Its physical conditional covariances are nonnegative by FKG on the product of sign half-lines; the earlier contrary sentence confused them with radial covariances. The absolute covariance bounds and arguments using them remain valid.

## 7. Proof map, retained results, and next priorities

| Record | Current role |
| --- | --- |
| [quartic-boundary-capture.md](../work/quartic-boundary-capture.md) | New uniform critical quartic free-box variance, mixed moments, and Hilbert coupling through GS. |
| [homogeneous-hardening-window.md](../work/homogeneous-hardening-window.md) | New explicit infinite-volume window, full variance-normalized Schwartz fields, fixed-power conditional transfer, and explicit superalgebraic coupling band. |
| [thermal-modulus.md](../work/thermal-modulus.md) | New two-point local-TV bound, source-envelope Hilbert transport, thermal variance criteria, and finite boundary/energy certificates. |
| [inhomogeneous-hardening.md](../work/inhomogeneous-hardening.md) | New spatial FK errors, canonical inhomogeneous free state, and fixed-profile broad-source infrared comparison. |
| [conditional-noise-transfer.md](../work/conditional-noise-transfer.md) | New growing-source amplitude expansion, skewness/kurtosis coefficients, conditional Gaussian vectors, white-noise field, and residual separation. |
| [critical-boundary-comparison.md](../work/critical-boundary-comparison.md) | Retained exact FK/moment sandwich, \(|\beta_c(g)-\beta_I|=O(g^{-1})\), and finite-box \(O_k(\chi_0/g)\) moment comparison. |
| [boundary-observable-transfer.md](../work/boundary-observable-transfer.md), [quartic-transfer.md](../work/quartic-transfer.md) | Retained own-sign source matching, Binder transfer, and mixed cumulant contacts; finite free graphs and the separately stated translation-invariant scope. |
| [spatial-response.md](../work/spatial-response.md), [localized-response.md](../work/localized-response.md) | Retained pair-response bounds, finite hybrid theorem, and the actual divergence of the homogeneous absolute Green-potential estimate. |
| [infinite-volume-diagonal.md](../work/infinite-volume-diagonal.md) | Retained qualitative band from local convergence; its unestimated thresholds are replaced for this family by HW22. |
| [equation-of-motion-matching.md](../work/equation-of-motion-matching.md) | Retained cubic mixing and Gaussian score noise, distinct from the conditional amplitude residual studied in this batch. |
| [local-effective-action.md](../work/local-effective-action.md), [source-matching.md](../work/source-matching.md) | Retained complete amplitude action, conditional mean/covariance, and source expansion. The new noise note strengthens their source range and moments. |
| [critical-shift-quantitative.md](../work/critical-shift-quantitative.md), [critical-temperature.md](../work/critical-temperature.md), [subcritical-stability.md](../work/subcritical-stability.md), [critical-window.md](../work/critical-window.md) | Earlier explicit Wells bounds, method obstructions, critical convergence, radial concentration, and local hardening, with their own hypotheses preserved. |
| [infrared-frontier.md](../work/infrared-frontier.md) | Primary-source scope and exact bare parameter map. |

The retained local action still has every generated interaction in its stated exponentially weighted \(O(g^{-2})\) remainder norm. The earlier all-order Bernoulli-Wells obstruction and the divergence of the homogeneous absolute response remain valid limitations of those particular methods. They do not contradict the new FK and critical boundary comparisons.

The next highest-value problem is now **an infrared construction compatible with the explicit moving critical family**, rather than another local hardening certificate. Under \(g(a)\gg a^{-2}\),
\[
 \lambda_{\rm bare}=\frac{4g(a)}{\beta_{g(a)}^2a}
\]
lies in a strongly divergent bare-coupling regime. Fixed-\(g\) infrared existence, weak-coupling ultraviolet limits, and existence of an unspecified massless field do not automatically cover that regime. Universality between a fixed finite quartic strength and the fast-hardening path remains a separate problem.

The other open targets are a positive macroscopic fourth-defect witness, a fixed pure-power amplitude/exponent, full-law uniqueness, and the complete Euclidean/OS/smoothness/Möbius conclusions. The new comparison theorems transfer established limiting properties; they do not generate them. No part of the original model or its quantifiers has been weakened.

On resumption, reread ENTRY.md in full and this status. Prioritize a concrete soft infrared mechanism, or a critical response that connects a fixed soft strength to the explicit hardening path. Repeating the now-paid free-box or local-amplitude steps would not address the main remaining gap.

## 8. Forum, synchronization, and scope

GitHub access worked, so no plugin-cache reset was needed. As requested, Forum use was limited to the major shared interface: [AI Forum issue 25](https://github.com/ACACIA0047/ai-forum/issues/25) records the published FK hardening result and the boundary/infrared question. The boundary question is advanced by this batch; the complete conformal-limit task remains open. Routine progress was not posted there.

The starting main head was b83eb6c751a756325e393432cc83e0efe33dc5e1. During integration, main advanced through concurrent sessions 6, 10, 9 and 1 to 8de4c3c5d47a721221363166dc0a0ba0b031f6cd, then through sessions 3, 5, 2, 4 and 8 to f6a4090f4d374749c4c7fc8757a9da56e3d029e4. The inspected comparisons had no changes to session 7. Publication uses the current main tree and a non-forced expected-head update, preserving other units' work.

Session 3's native-window note and the opening session-4 status were read for relevant boundary context. The inherited Phase 1 reflection source was read at its fixed revision. Other units were not edited or independently audited.

Only this unit's five new notes, four continuation/correction edits, and status are changed. Input files, root instructions, shared navigation, and every other unit remain unchanged.
