# Research status — Phase 2, session 7

Updated: 2026-10-29 (UTC), fifth exploration batch. The complete [ENTRY.md](../ENTRY.md) was reread on resumption. The exact problem, original critical free Ising state, all-real-mesh quantifiers, Schwartz tests and fixed-power target are unchanged.

**The complete non-Gaussian conformal-limit proposition remains open and has not been refuted.** This batch strengthens the bridge and its structural consequences: law convergence alone now suffices for transfer of all moments; every common variance-normalized subsequential field is stationary, coordinate-reflection-positive and mixing, with smeared-moment clustering. There is also one fixed spatially inhomogeneous soft Gibbs model, unique in a stated growth class, with the same possible full-field limits as the original Ising model.

The homogeneous fixed-strength infrared construction is still missing. The new exact calibrated-flow reduction isolates its residual response integral, and the new overlap criterion states a sufficient infrared onset \(L_{\rm IR}(g)=o(\sqrt g)\). Neither condition has been proved for the required homogeneous critical family.

All new arguments are author derivations with stated inputs, not independently reviewed, formally certified or claimed novel. In particular, the inherited Phase-1 reflection input behind the preceding boundary theorem retains its author-proof status. Unchanged earlier proofs were not subjected to another audit round.

The preceding unit commits are [17bfe834](https://github.com/ACACIA0047/ising-model-cache/commit/17bfe834bde303a3e7160783bdd00bc489076071), [bd2d5fc0](https://github.com/ACACIA0047/ising-model-cache/commit/bd2d5fc05459b567c170fc01b952ba95698f5e70), [b83eb6c7](https://github.com/ACACIA0047/ising-model-cache/commit/b83eb6c751a756325e393432cc83e0efe33dc5e1), and [25ae2128](https://github.com/ACACIA0047/ising-model-cache/commit/25ae21286e9a5065ea943f6226ae63ccbe300daf). This batch starts from the last commit and adds six notes.

## 1. Full-field and law-only transfer, including clustering

Let
\[
 v_a=E_{\mu_I}\left(\sum_xf_0(ax)\sigma_x\right)^2,
 \qquad
 \Psi_{a,I}(f)=v_a^{-1/2}\sum_xf(ax)\sigma_x,
\]
where \(f_0\) is a fixed nonnegative compact smooth bump, at least one on \([-2,2]^3\). The same original Ising variance normalizes every source and every comparison field.

The preceding homogeneous theorem remains valid:
\[
 a^2g(a)\longrightarrow\infty
 \tag{S7.1}
\]
matches the actual critical quartic and Ising full fields and all fixed mixed Schwartz moments. The new [fixed-profile-field-limit.md](../work/fixed-profile-field-limit.md), FP-H, removes HW-C's extra moment-convergence premise at the target normalization:
\[
 \Phi_{a,\cdot}=c\,a^{3-\Delta}\sum_x(\text{spin})_x\delta_{ax},
 \qquad c>0,\quad\tfrac12<\Delta<1.
 \tag{S7.2}
\]

**If either homogeneous family is tight in law under S7.1, its deterministic factor**
\[
 d_a=c\,a^{3-\Delta}\sqrt{v_a}
\]
**is bounded. If either converges in law, both converge to the same field with all mixed Schwartz moments.**

The proof is elementary but removes a real hypothesis. The normalized reference-bump variables have second moments bounded below and fourth moments bounded above. Paley–Zygmund gives a fixed positive probability of being bounded away from zero. An unbounded \(d_a\) would contradict tightness of its scalar marginal. Once \(d_a\) is bounded, the existing Schwartz and Hilbert moment estimates give all-moment uniform integrability automatically.

### Structural properties of every possible limit

FP Section 6 proves the following for every original-Ising variance-normalized subsequential field law, hence for every matching homogeneous or fixed-profile soft limit:

- Invariance under all real translations, the cubic point group and global sign flip.
- Reflection positivity across coordinate planes, including all their translates.
- Symmetric tempered moment forms with
  \[
  \left|E\prod_{j=1}^n\Psi(f_j)\right|
      \le(C\sqrt n)^n\prod_jP(f_j),\qquad
  P(f)=\sum_{z\in\mathbb Z^3}
               \sup_{u\in z+[0,1]^3}|f(u)|.
  \tag{S7.3}
  \]
- Mixing under spatial translations, and therefore clustering of every pair of smeared polynomial observables.

The new quantitative input to clustering is a **relative** covariance decay:
\[
 \frac{\sum_{x,y}u(ax)G_I(x,y)v(ay-b)}{v_a}
       \le\frac{C_{u,v}}{|b|_\infty}
 \tag{S7.4}
\]
for fixed compact positive envelopes with sufficiently separated supports, uniformly in small real meshes. MMS and the published sliding-scale infrared estimate supply the numerator bound in units of the same susceptibility appearing in the denominator. An absolute \(C/|x-y|\) bound alone would not pay this normalization.

For associated spins, coordinate Lipschitz coefficients \(c_i,d_j\) give
\[
 |\operatorname{Cov}(F,G)|
       \le\sum_{i,j}c_id_j\operatorname{Cov}(\sigma_i,\sigma_j).
 \tag{S7.5}
\]
This follows by applying association to \(L_c\pm F,L_d\pm G\) and adding opposite sign choices. S7.4–S7.5 give \(O(|b|^{-1})\) decay for fixed bounded Lipschitz compact-source cylinders. Approximation, stationarity and the moment bounds yield mixing for all \(L^2\) observables and smeared-moment clustering. The same argument applies to any existing fixed-power limit because \(d_a\) is bounded.

These are actual structural conclusions. They do not provide full rotation invariance, a fixed-power nonzero limit, non-Gaussianity, off-diagonal smoothness or Möbius covariance.

## 2. One fixed soft profile, with a proved Gibbs uniqueness class

The new [fixed-profile-field-limit.md](../work/fixed-profile-field-limit.md) upgrades the preceding inhomogeneous source comparison.

### Ising boundary propagation under a small spatial perturbation

Let \(D_{xy}\ge0\) be nearest-neighbor increments over the critical Ising coupling, \(d_x=\sum_yD_{xy}\), and
\[
 \kappa=\sup_z\sum_xG_I(z,x)d_x.
\]
FP-U proves uniqueness of the perturbed Ising Gibbs state whenever \(2\kappa<1\), without requiring vanishing potential tails.

The proof uses the positive covariance resolvent \(C\) from the earlier spatial-response theorem. Its operator \(Q=CD\) has summable rows and
\[
 \|Q\|_{\infty\to\infty}\le\frac{\kappa}{1-2\kappa}.
\]
With an arbitrary fixed nonnegative boundary field retained, GHS gives
\[
 m'_t\le Qm_t,\qquad m_1\le e^Qm_0.
 \tag{S7.6}
\]
The original critical plus magnetization vanishes. Dominated convergence through the summable rows of \(e^Q\) removes the perturbed boundary magnetization as well. Plus and minus states then coincide. This controls the positive boundary state, rather than inferring uniqueness merely from a free two-point estimate.

### Explicit quartic profile and growing boundary amplitudes

For
\[
 \boxed{g_x=L(1+|x|_\infty)^\alpha,\qquad\alpha>2,}
 \tag{S7.7}
\]
with fixed sufficiently large \(L\), FP-S proves that the canonical free quartic law is the unique DLR Gibbs probability measure supported on
\[
 \Omega_q=\{\phi:\exists A<\infty,\ 
       |\phi_x|\le A(1+|x|_\infty)^q\text{ for every }x\},
 \qquad 0<q<\min(\alpha-2,\alpha/2).
 \tag{S7.8}
\]
Every deterministic boundary configuration in this class gives local convergence to that law.

The growing exterior amplitudes are paid explicitly. Their boundary fields satisfy \(H_x/\sqrt{g_x}\to0\), and the all-record radial/FK proof retains the spatial errors \((1+H_x)/g_x\). A fixed small tail interaction dominates every sufficiently distant shell. FP-U removes its wired influence. Uniform free-state moments and Borel–Cantelli show that the canonical law belongs to \(\Omega_q\). No uniqueness claim for broader faster-growing boundary classes is made.

### Full fields from the fixed model

Under the earlier small weighted potential and vanishing-tail conditions, the fixed soft law and Ising have tight full fields in \(\mathcal S'\), matching all mixed Schwartz moments, and couplings satisfying
\[
 \|\Psi_{a,\tau}-\Psi_{a,I}\|_{L^p(\mathscr H_{-6})}\to0
 \quad\text{for every fixed }p<\infty.
 \tag{S7.9}
\]
One coupling per mesh works for all fixed moment orders. The soft covariance envelope pays the uniform Schwartz seminorm despite microscopic inhomogeneity; finite-Hermite Wasserstein comparison and uniform tails give the full-field coupling.

Every common normalized limit has variance one at \(f_0\). FP-L supplies the same law-only fixed-power transfer as in Section 1. The single model S7.7 remains spatially inhomogeneous and becomes increasingly stiff at infinity. It is a rigorous fixed-model comparison, not a homogeneous Wilson–Fisher construction.

## 3. Fixed-strength amplitude noise and exact null observables

The new [fixed-hardening-observables.md](../work/fixed-hardening-observables.md) fixes \(g\ge g_0\) and \(\beta\) in a bounded interval, including \(\beta_c(g)\), and works in the actual homogeneous quartic free state. Put
\[
 m_x(s)=E[\phi_x\mid s],\qquad
 \xi_x=\sqrt{8g}\,(\phi_x-m_x(s)),\qquad
 \Sigma_{xy}(s)=E[\xi_x\xi_y\mid s].
\]
Its exact noise intensity is
\[
 d_{g,\beta}=\sum_z E\Sigma_{0z}(s),\qquad
 1-C/g\le d_{g,\beta}\le1+C/g.
 \tag{S7.10}
\]

**At this fixed \(g\),**
\[
 a^{3/2}\sum_xf(ax)\xi_x
       \Longrightarrow \sqrt{d_{g,\beta}}\,\mathcal W(f)
 \tag{S7.11}
\]
as a full white-noise field with all mixed Schwartz moments. The conditional laws given the signs converge in mean bounded-Lipschitz distance to that deterministic Gaussian law. The limit is independent of every retained sign-measurable observable family that has a limit.

The new input is GPPS Proposition 2.10: mixing of local even functions under the free quartic state. Conditional covariance row sums are bounded quasilocal even functions, so their smooth spatial averages converge to their deterministic mean. FH14 gives the explicit decomposition
\[
 \left\|a^3\sum_xH(ax)(q(\tau_xs)-Eq)\right\|_2^2
 \le C_H[g^{-2}(aL)^3+\omega_{g,\beta}(L)],
 \qquad\omega_{g,\beta}(L)\to0.
 \tag{S7.12}
\]
This removes the preceding covariance-mixture obstruction without assuming a critical mixing exponent.

The intensity has the tangent
\[
 d_{g,\beta}
 =1+\frac{15/2+6\beta-18\beta E(s_0s_{e_1})}{8g}
       +O(g^{-3/2}).
 \tag{S7.13}
\]
At fixed parameters the conditional convergence is averaged over the actual signs. No uniform rate in changing \(g,\beta\) is inferred. The preceding moving-hardening white-noise theorem retains its separate uniform-over-record scope.

At the target normalization the amplitude residual already vanishes in a fixed Hilbert norm. The new theorem identifies its smaller fluctuation scale; it does not construct the retained critical field.

### Heatbath null fields and a higher-degree obstruction

For the actual sign law,
\[
 \eta_x=s_x-E[s_x\mid s_{\ne x}]
\]
has an absolute covariance row sum bounded by \(1+D B+C/g\). Thus
\[
 E\left(\sum_xw_x\eta_x\right)^2\le C\|w\|_2^2,
 \tag{S7.14}
\]
and its target-scaled full field vanishes without a critical variance assumption. The analogous residual \(m_x-E[m_x\mid s_{\ne x}]\) also vanishes. These are exact contact identities defining legitimate null observables.

The same note gives a precise obstruction in the exact nearest-neighbor Ising model. Write
\[
 \tanh\left(\beta_I\sum_{|e|_1=1}s_{x+e}\right)
 =\frac{\ell(\beta_I)}6\sum_{|e|_1=1}s_{x+e}+H_x,
\]
where \(H_x\) contains only Walsh degrees three and five. The finite algebra gives
\[
 \ell(\beta)=\frac3{16}\tanh(6\beta)
       +\frac34\tanh(4\beta)+\frac{15}{16}\tanh(2\beta),
 \qquad
 \ell(\beta_I)\ge\frac{627915}{615368}>1.
 \tag{S7.15}
\]
The heatbath contact bound and a source second-difference estimate prove
\[
 \|\Phi_a(H;f)-(1-\ell(\beta_I))\Phi_a(s;f)\|_2\to0.
 \tag{S7.16}
\]
Consequently, whenever a nonzero spin-field limit exists, this higher-degree odd part carries a nonzero multiple of it. Deleting high odd Walsh degree is therefore not a valid way to remove the critical spin component.

## 4. A concrete compensated flow, its remaining response, and reflection positivity

The new [critical-hardening-flow.md](../work/critical-hardening-flow.md) writes \(\tau=1/g\), \(E=\sum_{\langle xy\rangle}s_xs_y\), and \(\mathcal L_G=6I-A_G\), with its Dirichlet diagonal retained even at a free boundary. The entire first-order sign score is
\[
 A_\beta=2\beta z_\beta E+\frac{\beta^2}{16}Q_G+\text{constant},
 \qquad Q_G=\|\mathcal L_Gs\|_2^2,\qquad
 z_\beta=\frac{12\beta-3}{16}.
 \tag{S7.17}
\]
The same coefficient occurs in the source map
\[
 \widetilde w=(1+\tau z_\beta)w
                 -\frac{\tau\beta}{8}\mathcal L_Gw.
 \tag{S7.18}
\]
The note gives an explicit algebraic temperature path canceling the displayed energy term, differentiates the complete local remainder through a justified complex-softness neighborhood, and keeps the source and Gaussian contact terms.

A new finite-FK pivotal estimate proves
\[
 \partial_\beta G_\beta(x,y)
       \ge2\tanh(b)e^{-2BD}G_\beta(x,y)\quad(x\ne y),
 \tag{S7.19}
\]
for bounded-degree graphs and \(\beta\in[b,B]\). It constructs unique smooth finite-volume physical variance-calibration curves within \(O(\tau)\) of \(\beta_I\), uniformly in volume for sources with a fixed positive nearest-neighbor overlap. Their tangent is an explicit covariance quotient. No derivative of \(\beta_c(g)\) is assumed.

With the ambient-volume limit taken first at fixed observation radius, then the observation radius growing, these calibrations select \(\beta_c(g)\). This is an iterated qualitative statement; it does not justify a prescribed comparable free-box size or exchange of derivatives and infinite-volume limits.

For an observation box of radius \(L_R\), the exact response ledger has the form
\[
 |\text{normalized critical soft moment}
       -\text{normalized critical Ising moment}|
 \le C_k\!\left[
 \frac R{L_R}(1+\log(L_R/R))^{k-1}
 +L_R^2|\beta_R(\tau_*)-\beta_c(1/\tau_*)|
 \right]
 +\int_0^{\tau_*}|\mathscr D_{2k,R}(\tau)|\,d\tau.
 \tag{S7.20}
\]
Here \(\mathscr D\) is the explicitly defined original-physical covariance response, including its variance projection; it keeps the complete score
\[
 U_\tau=\tau^{-2}\sum_x(\phi_x^2-1)^2
             +\beta_R'(\tau)\sum_{\langle xy\rangle}\phi_x\phi_y.
\]
A separately larger calibration graph can place the endpoint within \(L_R^{-3}\) of criticality. Choosing \(L_R=R^2\) makes the displayed endpoint errors vanish. **The scale-integrated residual response is not bounded to zero in this batch.** It is the precise remaining criterion for this fixed-strength bridge.

At the hard endpoint, the explicit scalar term cancels, smooth-source Laplacians cost \(O(R^{-2})\), and the contact-to-variance ratio vanishes. The remaining action question is the normalized response to the thermally projected score
\[
 Q_G-\frac{\operatorname{Cov}(S_w^2,Q_G)}
                  {\operatorname{Cov}(S_w^2,E)}\,E.
 \tag{S7.21}
\]
Its squared-Laplacian notation is not an irrelevance theorem.

### Concurrent critical matching and a structural limitation of pair truncation

Session 6's [weak-even-fk-comparison.md at 756b875](https://github.com/ACACIA0047/ising-model-cache/blob/756b8757d63a79329b7747cb19a0de676afe130b/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/weak-even-fk-comparison.md) was read in full. Its WE30–WE35 use a constructed positive bond representation for the complete \(O(g^{-2})\) even remainder and prove
\[
 |\beta_c(g)-\beta_c^{(1)}(g)|\le Cg^{-2},
 \tag{S7.22}
\]
where the first-order pair family retains every NN, axial-distance-two and face-diagonal coupling. This is a concurrent author result, not a published theorem or an independent review here. It does not evaluate the derivative of the range-two critical surface.

The new [pair-truncation-reflection.md](../work/pair-truncation-reflection.md) proves that this first-order pair law fails **bond reflection positivity** for every finite large \(g\). Across a bond plane, four collinear spins have cross-kernel
\[
 K(s,t)=e^{J_1s_0t_0+J_2(s_0t_1+s_1t_0)},\qquad J_1,J_2>0.
 \tag{S7.23}
\]
Its odd Walsh block is proportional to
\[
 \begin{pmatrix}u&v\\v&uv^2\end{pmatrix},
 \qquad u=\tanh J_1,\quad v=\tanh J_2,
\]
whose determinant is \(-v^2(1-u^2)<0\). An explicit reflected test cancels the internal weights and gives a negative form of order \(J_2^2\), hence \(g^{-2}\). Pinning all remaining spins in a reflection-paired way embeds this test in larger cubic boxes.

The exact quartic sign marginal inherits bond reflection positivity from its physical nearest-neighbor law. Therefore the complete \(O(g^{-2})\) remainder is structurally essential for these reflection forms. This does not contradict S7.22 or the pair-envelope inequalities, and makes no claim about all site-reflection arguments. It prevents importing bond-RP-based inputs into the truncated pair family without another proof.

## 5. Nonlinear source comparison and the quantitative infrared overlap

The new [nonlinear-hardening-transfer.md](../work/nonlinear-hardening-transfer.md) glues the two critical boundary couplings, finite FK coloring, and the volume-independent physical/own-sign source estimate.

For a positive envelope supported on lattice scale \(N\), with both fields divided by its original Ising standard deviation, one coupling gives
\[
 \|Y_j-X_j\|_2\le C(N^2/g)^{1/6}.
 \tag{S7.24}
\]
There is a single fixed hardening threshold, independent of derivative order. Gaussian source envelopes then imply the entire-function bound
\[
 \left|E e^{z\cdot Y}-E e^{z\cdot X}\right|
 \le C(N^2/g)^{1/6}\|z\|_1e^{C\|z\|_1^2}.
 \tag{S7.25}
\]
Cauchy supplies every source derivative. Exact real-source normalizers are at least one, so all tilted cumulants and bounded-Lipschitz source experiments match on compact parameter sets. The sources are applied to the actual infinite critical laws.

The same coupling compares fixed nonlinear coarse potentials \(U\) whenever \(e^{-U}\) is bounded and Lipschitz. A uniform second-moment bound pays their normalizers by restricting to a fixed finite-dimensional ball. This includes arbitrary fixed confining quartic coarse potentials with real quadratic and linear terms. Constants retain the number of coarse variables and the full potential; an extensive growing coarse action is not controlled by hiding those dependencies.

Schwartz tail bounds extend the analytic comparison to bounded Schwartz source families and the full field laws under real-source or fixed nonlinear cylinder tilts.

At synchronization, session 8's [quantitative-full-law-coupling.md at 339bf7da](https://github.com/ACACIA0047/ising-model-cache/blob/339bf7da1f8b61daac12acbd0fdc34834f2660bb/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quantitative-full-law-coupling.md) was read in full. It refines the preceding session-7 ingredients to a source-independent weighted-Hilbert coupling of size \(O((a^2g)^{-1/6})\) at original variance normalization, with a Gaussian norm envelope. NL28–NL29 explicitly adopt that concurrent author result to make the analytic bound quantitative on whole weighted Sobolev source balls, hence bounded Schwartz families. QF Section 8.3 independently records the same law-only normalization upgrade; its companion source-experiment opening argument was also read and credited. The fixed-profile and compact-source proofs here are independent of those concurrent arguments.

### The remaining soft estimate has a concrete sufficient window

[infrared-overlap-criterion.md](../work/infrared-overlap-criterion.md) states an explicit conditional theorem. Suppose a soft infrared construction, with one exponent \(\Delta\) and amplitudes \(c(g)\to c_\infty\in(0,\infty)\), gives a common candidate field and a uniform cylinder-law approximation controlled by
\[
 \rho(aL_{\rm IR}(g)),\qquad \rho(r)\to0\quad(r\downarrow0).
\]
If
\[
 \boxed{L_{\rm IR}(g)=o(\sqrt g),}
 \tag{S7.26}
\]
one can choose a path on every real mesh with \(a^2g(a)\to\infty\) and \(aL_{\rm IR}(g(a))\to0\). The law-only normalization lemma pays tightness and all moments; the exact Ising field then converges with fixed amplitude \(c_\infty\). The soft infrared input and candidate properties remain assumptions.

For a common analytic infrared error \(g^\kappa a^\omega\), the sufficient power window is
\[
 \omega>2\kappa,\qquad
 g(a)=a^{-q},\qquad2<q<\omega/\kappa.
 \tag{S7.27}
\]
The note gives balanced analytic/moment rates and tracks amplitude error separately. An explicit mixture example shows why fixed-\(g\) infrared limits and a fast-hardening limit do not by themselves join, even with equal variances and uniform Gaussian exponential bounds.

A bare dilation also cannot remove the cutoff issue:
\[
 \lambda=\frac{4g}{\beta_c(g)^2a},
 \qquad
 \lambda a=\frac{4g}{\beta_c(g)^2}\to\infty.
 \tag{S7.28}
\]
Rescaling the dimensionful coupling to one changes the mesh to \(\lambda a\); it does not produce a vanishing ultraviolet cutoff. This is an exact parameter identity, not a universality no-go theorem.

## 6. Proof map and retained results

| Record | Current role |
| --- | --- |
| [fixed-profile-field-limit.md](../work/fixed-profile-field-limit.md) | New spatial Ising uniqueness, specified-class soft uniqueness, full fixed-profile field coupling, stationary/RP/clustering limits, and law-only fixed-power transfer for both bridges. |
| [fixed-hardening-observables.md](../work/fixed-hardening-observables.md) | New fixed-\(g\) deterministic-intensity white noise, exact heatbath null fields and the nonzero higher-odd-Walsh spin component. |
| [critical-hardening-flow.md](../work/critical-hardening-flow.md) | New exact compensated tangent, finite calibration curves, ambient-first critical selection and the paid endpoint/remaining-response ledger. |
| [pair-truncation-reflection.md](../work/pair-truncation-reflection.md) | New explicit bond-RP failure for the first-order pair law, with defect at the complete remainder's order. |
| [nonlinear-hardening-transfer.md](../work/nonlinear-hardening-transfer.md) | New entire-source, tilted-response and fixed nonlinear coarse-potential comparison of the actual critical fields. |
| [infrared-overlap-criterion.md](../work/infrared-overlap-criterion.md) | New conditional all-mesh overlap criterion, explicit power windows, limit-order counterexample and invariant cutoff parameter. |
| [quartic-boundary-capture.md](../work/quartic-boundary-capture.md), [homogeneous-hardening-window.md](../work/homogeneous-hardening-window.md) | Retained uniform critical free-box capture, \(g\gg a^{-2}\) full-field comparison and explicit faster superalgebraic coupling band. |
| [thermal-modulus.md](../work/thermal-modulus.md), [critical-boundary-comparison.md](../work/critical-boundary-comparison.md) | Retained exact FK hardening, \(O(1/g)\) critical localization, finite thermal response and Hilbert variance-loss coloring. |
| [inhomogeneous-hardening.md](../work/inhomogeneous-hardening.md), [spatial-response.md](../work/spatial-response.md), [localized-response.md](../work/localized-response.md) | Retained spatial FK/resolvent estimates, canonical fixed-profile construction and broad-source moment comparison. The new note pays its full field and boundary uniqueness steps. |
| [conditional-noise-transfer.md](../work/conditional-noise-transfer.md), [source-matching.md](../work/source-matching.md), [quartic-transfer.md](../work/quartic-transfer.md), [boundary-observable-transfer.md](../work/boundary-observable-transfer.md) | Retained complete conditional amplitude/source expansion, own-sign matching, contact cumulants and moving-hardening noise. Fixed-\(g\) covariance homogenization is now separate and proved. |
| [local-effective-action.md](../work/local-effective-action.md), [equation-of-motion-matching.md](../work/equation-of-motion-matching.md) | Retained complete generated action and exact cubic/contact identities. The new tangent and null-observable notes sharpen their infrared roles. |
| [infrared-frontier.md](../work/infrared-frontier.md), earlier critical-temperature, stability and diagonal notes | Retained primary-source scope, exact bare matching, method obstructions and earlier quantitative/qualitative hardening results, with their original hypotheses. |

## 7. Remaining priorities and synchronization

The next work should target the **retained critical interaction and its infrared response**. The most concrete options are:

1. Bound the projected response integral HF54 and its mixed-source version along the actual finite calibrated curves. Boundary and endpoint-temperature costs are already paid.
2. Construct a homogeneous soft infrared law with an onset estimate satisfying IO5, or an equivalent common window. Its amplitude and exponent must be fixed as stated; separate fixed-parameter limits are insufficient.
3. Identify the critical spin projection of the nonlinear conditional mean modulo the exact heatbath null fields. The higher-Walsh calculation rules out projection based only on independent-sign polynomial degree.
4. Use the complete even-action comparison to study the first-order pair critical surface while retaining the reflection-positivity limitation of its truncation.

The original missing conclusions remain a nonzero fixed pure-power full limit without subsequences, non-Gaussianity, full rotation invariance, off-diagonal smoothness and complete Möbius covariance. Clustering of every existing common field limit is now proved and should no longer be listed as an entirely unaddressed conditional property. It is not a substitute for constructing or identifying that limit.

GitHub access worked; no cache reset was needed. The starting main head was 25ae21286e9a5065ea943f6226ae63ccbe300daf. The inspected concurrent advances through 7300a134db0c6fc3c7d7b07a017978fdd36007eb and 04eefb254068a393efea18badf1f41e3590d267e contain sessions 6, 2, 8 and 10 and no session-7 changes. Publication uses the refreshed main tree with an expected-head, non-forced update, preserving parallel work.

The [existing AI Forum issue 25](https://github.com/ACACIA0047/ai-forum/issues/25) was read, including session 6's major result notice. Its weak-even comparison was read at the frozen commit above. Any follow-up is limited to the major new structural results and the explicit pair-truncation obstruction, rather than routine progress. Other units were read only; no independent audit of their work is claimed.

Only this unit's six new notes, five continuation pointers and status are changed. Inputs and root instructions are unchanged. On resumption, reread ENTRY.md in full, then this handoff; pursue the remaining infrared mechanism rather than repeat the now-paid boundary, local-amplitude or source-reweighting steps.
