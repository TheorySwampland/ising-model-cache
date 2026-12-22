# Nonlinear source experiments across the homogeneous hardening bridge

Date: 2026-10-29 (UTC), fifth exploration batch. Status: author derivations using the preceding unit results, not independently reviewed or claimed novel. The exact critical Ising conformal-limit problem remains open.

The preceding comparison matches every fixed moment. This note supplies a single order-independent source estimate: entire finite-source partition functions, all their response derivatives, and genuinely reweighted field laws match. It also allows fixed nonlinear coarse potentials, including a confining quartic potential of arbitrary fixed strength. The number of coarse variables is fixed; no uniform control of a growing interacting coarse lattice is asserted.

## 1. Models and the source coupling

Let \(\mu_I\) and \(\mu_g\) be the actual infinite-volume free critical laws of the nearest-neighbor Ising and quartic models, with \(\mu_g\) at its own \(\beta_c(g)\). The quartic one-site potential is exactly \(g(\phi^2-1)^2\).

For a nonzero nonnegative source \(w\) supported in \(\Lambda_N\), put
\[
 v=E_{\mu_I}\left(\sum_xw_x\sigma_x\right)^2,\qquad
 \epsilon=(N^2/g)^{1/6}.
 \tag{NL1}
\]
For real profiles \(|h_j(x)|\le w_x\), define
\[
 X_j=v^{-1/2}\sum_xh_j(x)\sigma_x,\qquad
 Y_j=v^{-1/2}\sum_xh_j(x)\phi_x.
 \tag{NL2}
\]

**Source-coupling lemma.** There are fixed \(g_0,x_0,C>0\), independent of the source, its support size, and the number of profiles, such that when \(g\ge g_0\) and \(N^2/g\le x_0\), the two full configurations can be coupled with
\[
 \boxed{\|Y_j-X_j\|_2\le C\epsilon
 \quad\hbox{for every }j.}
 \tag{NL3}
\]
One coupling, chosen from \(w,N,g\), works for all the profiles simultaneously. This is a bound for each linear probe, not a bound for the expectation of a supremum over probes. In particular
\[
 \left\|\sum_jz_j(Y_j-X_j)\right\|_2
 \le C\epsilon\|z\|_1,\qquad
 E|Y-X|_{\mathbb R^m}^2\le C^2m\epsilon^2.
 \tag{NL4}
\]

### Proof, including the amplitude cost

Choose \(L=\lceil(Ng)^{1/3}\rceil\). The two free-box boundary couplings in [quartic-boundary-capture.md](quartic-boundary-capture.md), QB23, and [thermal-modulus.md](thermal-modulus.md), TM14, cost
\[
 C v\,N/L
 \tag{NL5}
\]
in mean square for each normalized-envelope source before dividing by \(v\). For the quartic side, its infinite variance is comparable with \(v\) by HW8 of [homogeneous-hardening-window.md](homogeneous-hardening-window.md).

In the fresh free box, couple the two middle FK records with common lower and upper ordinary Ising records, as in TM6. Their comparison couplings differ from \(\beta_I\) by \(O(1/g)\). Maximal-block coloring of each middle partition against the same upper partition gives
\[
 E\left|\sum_xh_x(s_x^g-\sigma_x^I)\right|^2
 \le4\{V_+(w)-V_-(w)\}
 \le C(L^2/g)v.
 \tag{NL6}
\]
The last step is the already paid finite-box pair-response bound BC38a–BC42. Only its order-two case is used.

It is essential to add the physical radii without paying an extensive \(\ell^1\) error. Sample the quartic amplitudes conditionally on its coupled sign record. Write \(M_h=E[\sum h_x\phi_x\mid s]\) and \(S_h=\sum h_xs_x\). BO4 of [boundary-observable-transfer.md](boundary-observable-transfer.md) and CN5 of [conditional-noise-transfer.md](conditional-noise-transfer.md) give
\[
 \begin{split}
 \|M_h-S_h\|_2&\le Cg^{-1}\sqrt{V_s(w)},\\
 \left\|\sum_xh_x\phi_x-M_h\right\|_2
       &\le Cg^{-1/2}\|h\|_2.
 \end{split}
 \tag{NL7}
\]
The sign variance satisfies \(\|w\|_2^2\le V_s(w)\le V_+(w)\le Cv\). Thus the squared amplitude cost is at most \(Cv/g\), uniformly in volume. The present edges have a fixed positive lower coupling because \(\beta_c(g)\to\beta_I>0\), as required by BO4.

Glue these three couplings by their common intermediate marginals. All configuration spaces involved are standard Borel; regular conditional probabilities give a joint law preserving the two actual infinite critical marginals. The envelope-based colorings do not depend on the choice of \(h\). Minkowski in \(L^2\) yields
\[
 \left\|v^{-1/2}\sum_xh_x(\phi_x-\sigma_x)\right\|_2
 \le C\left[\sqrt{N/L}+L/\sqrt g+g^{-1/2}\right]
 \le C\epsilon .
 \tag{NL8}
\]
This proves NL3–NL4. Only fixed order-two amplitude and response estimates enter. No order-dependent threshold \(g_{0,k}\) is needed in the conclusions below.

## 2. Entire partition functions and all response derivatives

Define
\[
 {\cal Z}_I(z)=E_{\mu_I}e^{z\cdot X},\qquad
 {\cal Z}_g(z)=E_{\mu_g}e^{z\cdot Y},\qquad z\in\mathbb C^m.
 \tag{NL9}
\]
Both are entire. They obey the following quantitative comparison:
\[
 \boxed{
 |{\cal Z}_g(z)-{\cal Z}_I(z)|
 \le C\epsilon\,\|z\|_1 e^{C\|z\|_1^2}.}
 \tag{NL10}
\]
The constants are independent of \(m\); the dependence on the number of sources is displayed in \(\|z\|_1\).

### 2.1 Uniform exponential integrability

GHS along a nonnegative source, zero-field symmetry, and two integrations imply
\[
 E e^{tS_w}\le e^{t^2V(w)/2}\quad(t\in\mathbb R)
 \tag{NL11}
\]
for the relevant Ising and quartic laws. This is inherited through the finite Griffiths–Simon approximation and free-volume limits. The theorem input and its scope are the same as in TM15 and HW15; the published GS construction is [GPPS, Proposition 3.24](https://arxiv.org/html/2211.00319v2).

For a signed real source \(h\), the expansion of every even moment is bounded in absolute value by the expansion with \(|h|\), because zero-field even monomial correlations are nonnegative. Odd moments vanish. Consequently, if \(|h|\le r w\), its normalized exponential moment is at most \(e^{Cr^2t^2}\). Finite-volume exponential bounds pass to the infinite law by Fatou and moment convergence. They also justify absolute convergence of the entire series.

For any real \(u\in\mathbb R^m\), therefore,
\[
 E e^{u\cdot X}\le e^{C\|u\|_1^2},\qquad
 E e^{u\cdot Y}\le e^{C\|u\|_1^2}.
 \tag{NL12}
\]
Replacing \(u\) by \(2\operatorname{Re}z\) supplies the needed complex-source envelope. No GHS inequality at an arbitrary signed external field is being invoked.

### 2.2 The comparison and its derivatives

For \(A=z\cdot Y\), \(B=z\cdot X\),
\[
 |e^A-e^B|
 \le |A-B|\{e^{\operatorname{Re}A}+e^{\operatorname{Re}B}\}.
\]
Cauchy–Schwarz, NL4 and NL12 prove NL10. This compares the complete generating functions, rather than a truncation of their source Taylor expansions.

For a multi-index \(\alpha\), Cauchy's formula on a polydisc of coordinate radius \(1/m\) gives, uniformly on \(\|z\|_1\le R\),
\[
 \boxed{
 |\partial^\alpha({\cal Z}_g-{\cal Z}_I)(z)|
 \le C\,\alpha!\,m^{|\alpha|}\epsilon
       (R+1)e^{C(R+1)^2}.}
 \tag{NL13}
\]
There is a single fixed lower threshold on \(g\) for all these derivative statements; the displayed constants, as expected, increase with derivative order.

For real \(\theta\), Jensen and zero-field centering give
\({\cal Z}_I(\theta),{\cal Z}_g(\theta)\ge1\).
Define \(W_\cdot(\theta)=\log{\cal Z}_\cdot(\theta)\). Then
\[
 |W_g(\theta)-W_I(\theta)|
 \le C\epsilon\|\theta\|_1e^{C\|\theta\|_1^2}.
 \tag{NL14}
\]
Every derivative of \(\log{\cal Z}\) is a finite polynomial in derivatives of \({\cal Z}\) divided by positive powers of \({\cal Z}\). NL12–NL13 and the lower bound one imply
\[
 \sup_{\|\theta\|_1\le R}
 |\partial^\alpha W_g(\theta)-\partial^\alpha W_I(\theta)|
 \le C_{\alpha,m,R}\epsilon .
 \tag{NL15}
\]
These are all joint cumulants under the actual tilted laws, including nonlinear magnetization and susceptibility responses.

The un-differentiated estimate also has a growing-source range. If
\[
 R_{N,g}\ge1,\qquad
 \epsilon R_{N,g}e^{CR_{N,g}^2}\longrightarrow0,
 \tag{NL16}
\]
then NL10 is uniform on \(\|z\|_1\le R_{N,g}\). A sufficiently small constant times \(\sqrt{\log(1/\epsilon)}\) is one sufficient radius. This is a guaranteed range of this estimate, not a statement of maximal physical validity.

## 3. The actual reweighted source laws

For real \(\theta\), let \(\mathsf P_I^\theta\) and \(\mathsf P_g^\theta\) be the laws of \(X,Y\) reweighted by \(e^{\theta\cdot X}\) and \(e^{\theta\cdot Y}\), with their own exact normalizers. For the bounded-Lipschitz distance based on Euclidean norm,
\[
 \boxed{
 d_{\rm BL}(\mathsf P_g^\theta,\mathsf P_I^\theta)
 \le C\epsilon(\sqrt m+\|\theta\|_1)e^{C\|\theta\|_1^2}.}
 \tag{NL17}
\]

Indeed, for \(\|F\|_\infty,\operatorname{Lip}(F)\le1\), insert the same coupling in
\[
 \frac{E[F(Y)e^{\theta\cdot Y}]}{{\cal Z}_g(\theta)}
 -
 \frac{E[F(X)e^{\theta\cdot X}]}{{\cal Z}_I(\theta)}.
\]
The change in \(F\) is bounded by
\(\|Y-X\|_2(Ee^{2\theta\cdot Y})^{1/2}\).
The change in the exponential and the change in its normalizer are both paid by NL10. The denominators are at least one. This proves NL17.

The tilted measures are the true source experiments. In the lattice model the applied field is
\[
 h_x^{\rm ext}=v^{-1/2}\sum_j\theta_jh_j(x).
 \tag{NL18}
\]
For finite support this is a finite perturbation of the prescribed infinite Gibbs state. The comparison does not keep a zero-source marginal while changing only a conditional decoder.

All tilted mixed moments match by NL13 and the exact normalizers. Their connected versions match by NL15. These statements do not require small \(\theta\); any fixed compact set of real source parameters is allowed.

## 4. Fixed nonlinear coarse potentials

Let \(U:\mathbb R^m\to\mathbb R\) be continuous and suppose
\[
 A=e^{-U},\qquad
 K_A=\|A\|_\infty<\infty,\qquad
 L_A=\operatorname{Lip}(A)<\infty .
 \tag{NL19}
\]
Use the exact reweighted laws \(A(X)\,d\mathsf P_I/Z_I^U\) and \(A(Y)\,d\mathsf P_g/Z_g^U\). NL4 gives
\[
 |Z_g^U-Z_I^U|\le C L_A\sqrt m\,\epsilon.
 \tag{NL20}
\]

There is no unpaid small-denominator assumption when \(U\) is fixed. By NL12, \(E|X|^2,E|Y|^2\le C_0m\). Choose \(r_m=(2C_0m)^{1/2}\). Markov gives at least one-half probability to this ball in either law. Hence
\[
 Z_I^U,Z_g^U\ge
 \eta_U:=\frac12\exp\{-\sup_{|z|\le r_m}U(z)\}>0.
 \tag{NL21}
\]
The same numerator/normalizer calculation now gives
\[
 \boxed{
 d_{\rm BL}(\mathsf P_g^U,\mathsf P_I^U)
 \le \frac{C\sqrt m}{\eta_U}(K_A+2L_A)\epsilon.}
 \tag{NL22}
\]

For example,
\[
 U(z)=\sum_{j=1}^m\lambda_jz_j^4+Q(z)+\ell\cdot z,
 \qquad \lambda_j>0,
 \tag{NL23}
\]
with any fixed real quadratic form \(Q\) and any fixed \(\ell\), satisfies NL19. Coercivity of the leading quartic term makes \(A\) and its gradient bounded; no sign assumption on \(Q\) is required. Thus a fixed strongly nonlinear coarse interaction can be matched without Taylor truncation in its strength. Weighted polynomial moments of these coarse variables are covered as well: \(z^\alpha A(z)\) and its gradient are bounded for NL23, so the same coupling calculation applies to their numerators.

The constants depend on the complete coarse potential and on \(m\). In particular NL22 does not close an RG step containing an increasing number of coarse variables or an extensive interacting potential. Paying that growth and its locality remains part of the infrared task.

## 5. Full Schwartz fields and source-dependent limits

Use the reference bump \(f_0\) and original Ising variance \(v_a\) from HW12:
\[
 \Psi_{a,I}(f)=v_a^{-1/2}\sum_xf(ax)\sigma_x,\qquad
 \Psi_{a,g}(f)=v_a^{-1/2}\sum_xf(ax)\phi_x.
 \tag{NL24}
\]
Assume \(a^2g(a)\to\infty\). The HW14 seminorm
\[
 P(f)=\sum_{z\in\mathbb Z^3}
            \sup_{u\in z+[0,1]^3}|f(u)|
\]
gives a uniform exponential estimate
\[
 E e^{t\Psi_{a,\cdot}(f)}
 \le e^{C t^2P(f)^2}.
 \tag{NL25}
\]
To verify it, replace coefficients by their absolute values as in Section 2. The positive envelope variance is at most \(CP(f)^2v_a\): use the triangle inequality in \(L^2\), translation invariance and the unit-cube domination by translates of \(f_0\). Apply NL11. This is stronger than using a separate unspecified constant for each moment order.

For compactly supported tests, NL10 applies with \(N=O(a^{-1})\), and the envelope variance is comparable above to \(v_a\). For general Schwartz tests, use a smooth physical cutoff \(\zeta_T\). The omitted source has \(L^2\) norm at most \(C P((1-\zeta_T)f)\). Cauchy–Schwarz and NL25 bound the resulting exponential error by this quantity times a fixed source exponential constant. It tends to zero uniformly in \(a\).

Consequently, for every finite Schwartz family and every compact complex source set,
\[
 \sup_{z\in K}
 \left|
 E e^{\sum_jz_j\Psi_{a,g(a)}(f_j)}
 -
 E e^{\sum_jz_j\Psi_{a,I}(f_j)}
 \right|\longrightarrow0.
 \tag{NL26}
\]
The conclusion is also uniform when the tests range over a bounded subset of Schwartz space: its uniform rapidly decaying envelope pays the tails, and the compact-support comparison only uses the common support radius and envelope seminorm. Cauchy gives all cylindrical response derivatives.

Suppose \(\Psi_{a_n,I}\) converges to \(\Psi\) in \(\mathcal S'\). HW-B gives the same untilted limit for the soft field. For any fixed real Schwartz source \(f\), the two actual full-field laws tilted by \(e^{\Psi_{a,\cdot}(f)}\) converge to
\[
 \frac{e^{\Psi(f)}}{E e^{\Psi(f)}}\,d\operatorname{Law}(\Psi).
 \tag{NL27}
\]
Uniform exponential integrability from NL25 permits passage of the unbounded weight under weak convergence. All mixed moments pass by Hölder and the same exponential bounds. Tilted tightness follows, for example, from Cauchy–Schwarz and the uniform fourth moment of the \(\mathscr H_{-5}\) norm. That fourth moment is finite by Minkowski applied to its squared Hermite-series norm and HW15–HW17.

Likewise a bounded continuous weight \(e^{-U}\) of finitely many Schwartz cylinders, positive everywhere, transfers to the identical nonlinear tilt of \(\Psi\). Its denominator is bounded below exactly as in NL21. No limit existence for the untilted critical field is being introduced by this reweighting.

At a fixed pure-power normalization, the same statements hold whenever its deterministic factor relative to NL24 is bounded. In fact law tightness of either family already supplies this bound, by the Paley–Zygmund argument FP-H in [fixed-profile-field-limit.md](fixed-profile-field-limit.md). The next note uses this law-only improvement in its infrared interface.

### 5.1 Concurrent full-Hilbert refinement and a quantitative Schwartz corollary

At synchronization, session 8's [quantitative-full-law-coupling.md at 339bf7da](https://github.com/TheorySwampland/ising-model-cache/blob/339bf7da1f8b61daac12acbd0fdc34834f2660bb/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quantitative-full-law-coupling.md) was read in full. Its QF-A is a concurrent author refinement of the preceding session-7 boundary/finite-box inputs. It keeps the boundary estimate at the original unit-scale variance before cutting off a summable Hilbert envelope. For
\[
 \mathcal H_q=\{f:\langle u\rangle^qf\in H^2\},\qquad q\ge7/2,
\]
it supplies one full-configuration coupling with
\[
 \|\Psi_{a,g}-\Psi_{a,I}\|_{L^2(\mathcal H_q^*)}
       \le C(a^2g)^{-1/6},
 \qquad
 \sum_{\cdot\in\{I,g\}}
 E e^{c\|\Psi_{a,\cdot}\|_{\mathcal H_q^*}^2}\le C.
 \tag{NL28}
\]
This is adopted with its stated inherited dependencies, without an independent audit. The compact-source proof NL3–NL26 above does not depend on it.

Applying the Cauchy–Schwarz argument of Section 2 directly to NL28 gives, for \(f_j\in\mathcal H_q\) and \(R=\sum_j|z_j|\|f_j\|_{\mathcal H_q}\),
\[
 \boxed{
 \left|E e^{\sum_jz_j\Psi_{a,g}(f_j)}
       -E e^{\sum_jz_j\Psi_{a,I}(f_j)}\right|
 \le C(a^2g)^{-1/6}R e^{CR^2}.}
 \tag{NL29}
\]
Thus the qualitative Schwartz-tail conclusion NL26 has this quantitative version on whole \(\mathcal H_q\) source balls, in particular on bounded Schwartz families. All its fixed derivative and reweighting consequences follow as before.

Session 8's concurrent [true-law-source-experiments.md](https://github.com/TheorySwampland/ising-model-cache/blob/339bf7da1f8b61daac12acbd0fdc34834f2660bb/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/true-law-source-experiments.md), whose opening source-comparison argument was read, develops real-source experiments and Bayes-kernel comparison from this full coupling. Its Section 3 shares the exponential-coupling mechanism used here. QF Section 8.3 also independently records the Paley–Zygmund law-only upgrade. These overlapping concurrent results are credited, not represented as exclusive discoveries of this note.

## 6. What this pays in the infrared program

The hardening contribution to the direction document's complete generating-functional comparison is now quantitative on bounded source sets, including response derivatives and the true source-tilted laws. Fixed confining coarse potentials are allowed with explicit normalization costs.

The unpaid input is a uniform infrared approximation for the retained critical fields along a path with \(a^2g(a)\to\infty\), or a genuine critical interpolation connecting that path to a fixed soft strength. Increasingly many nonlinear blocks cannot be hidden inside the constants of NL22. A microscopic high-degree odd term cannot be dismissed as an irrelevant operator solely because of its degree; [fixed-hardening-observables.md](fixed-hardening-observables.md) gives an exact diagnostic for that issue.

### Dependencies and source scope

- [quartic-boundary-capture.md](quartic-boundary-capture.md), QB3 and QB23: inherited author boundary and coupling inputs; their Phase-1 reflection dependency is retained.
- [critical-boundary-comparison.md](critical-boundary-comparison.md), BC35 and BC38a–BC42: the exact critical shift and finite-box second-moment comparison.
- [thermal-modulus.md](thermal-modulus.md), TM9–TM15: maximal-block coloring and its GS passage.
- [boundary-observable-transfer.md](boundary-observable-transfer.md), BO4–BO5, and [conditional-noise-transfer.md](conditional-noise-transfer.md), CN5: the volume-independent physical-amplitude source cost.
- [homogeneous-hardening-window.md](homogeneous-hardening-window.md), HW8 and HW-B: variance ratios, full-field tightness and Schwartz control.
- Gunaratnam–Panagiotis–Panis–Severo, [arXiv:2211.00319v2](https://arxiv.org/html/2211.00319v2), Proposition 3.24: finite-graph quartic Griffiths–Simon approximation. Published correlation inequalities are used within the scope already recorded in the preceding notes.

All additional coupling, exponential, derivative and reweighting steps are proved above. No separate critical exponent, source analyticity radius uniform at nonzero thermodynamic field, or critical-manifold differentiability is assumed.
