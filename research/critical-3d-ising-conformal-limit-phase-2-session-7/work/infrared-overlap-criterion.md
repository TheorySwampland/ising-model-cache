# A quantitative infrared overlap criterion for the exact critical family

**Fifteenth-batch continuation.** [ICC](infrared-certificate-compatibility.md) derives the common infrared law and finite nonzero amplitude limit from separate unit-bump certificates whose simultaneous Ising/infrared overlap costs are summable, with a more general comparison-graph criterion. The actual certificates remain unproved. A Gaussian construction satisfies favorable scale coverage and vanishing adjacent errors while its amplitudes oscillate, so coverage alone does not remove the normalization hypothesis.

**Fourteenth-batch continuation.** [IHS](infrared-hardening-selection.md) derives the fixed-model smeared-tightness restriction \(\Delta\le3/4\), quantitative entire-source and mixed-moment conversion from a law-only infrared estimate, and an all-real-mesh coverage criterion for sparse certified hardnesses. The actual infrared estimate and finite nonzero amplitude limit remain unproved; the selection criterion does not require an onset theorem at every hardness.

Date: 2026-10-29 (UTC), fifth exploration batch. Status: author derivations, not independently reviewed. The central theorem is explicitly conditional on an infrared estimate that has not been proved for the three-dimensional quartic family. The window algebra, transfer argument, counterexample to an exchange of limits, and cutoff scaling identity are complete.

**Seventh-batch refinement.** [susceptibility-adaptive-window.md](susceptibility-adaptive-window.md), SW27–SW37, uses the proposed soft law's own tightness to enlarge the sufficient onset range to \(L_{\rm IR}(g)=o(g^{1/(3-2\Delta)})\), with the same exact family, fixed exponent and amplitude limit as IO1–IO4. A polynomial infrared error has an overlap window when \(\omega>(3-2\Delta)\kappa\). The required uniform infrared approximation remains unproved. The older \(o(\sqrt g)\) criterion below remains a sufficient exponent-independent statement.

The new hardening estimate permits a sharper research question than separate existence at each quartic strength: how rapidly may the infrared onset length grow with \(g\)? A uniform onset \(o(\sqrt g)\) is sufficient for the currently proved bridge. A polynomial error \(g^\kappa a^\omega\) has a usable window when \(\omega>2\kappa\). These are sufficient conditions for this comparison method, not claimed necessary physical conditions.

## 1. The exact family and the genuinely additional input

Let \(\mu_g\) be the homogeneous infinite-volume quartic free state at its own critical coupling \(\beta_c(g)\), and let \(\mu_I\) be the prescribed critical nearest-neighbor Ising state. Fix one trial exponent \(1/2<\Delta<1\).

Suppose a candidate soft infrared construction supplies amplitudes
\[
 c(g)>0,\qquad c(g)\longrightarrow c_\infty\in(0,\infty),
 \tag{IO1}
\]
and a random tempered distribution \(\Phi_*\). Define the exact soft approximants
\[
 \widehat\Phi_{a,g}
 =c(g)a^{3-\Delta}\sum_{x\in\mathbb Z^3}\phi_x\delta_{ax}.
 \tag{IO2}
\]
No redefinition of \(\beta_c(g)\), no alternative quartic potential, and no \(a\)-dependent amplitude beyond IO1 is permitted here.

For a finite real Schwartz family \(F=(f_1,\ldots,f_m)\), write
\(\widehat{\mathsf P}_{a,g}^F\) and \(\mathsf P_*^F\) for the corresponding cylinder laws. When their exponential moments exist, also write
\[
 Z_{a,g}^F(z)
 =E_{\mu_g}\exp\left\{\sum_jz_j\widehat\Phi_{a,g}(f_j)\right\},
 \qquad
 Z_*^F(z)
 =E\exp\left\{\sum_jz_j\Phi_*(f_j)\right\}.
 \tag{IO3}
\]
Assume the following **unproved infrared input** holds. There is \(L_{\rm IR}(g)\ge1\) and a function \(\rho(r)\to0\) as \(r\downarrow0\) such that, for every \(F\),
\[
 \boxed{
 d_{\rm BL}(\widehat{\mathsf P}_{a,g}^F,\mathsf P_*^F)
 \le C_F\rho(aL_{\rm IR}(g)),
 \quad aL_{\rm IR}(g)\le1,}
 \tag{IO4}
\]
with \(C_F\) independent of \(a,g\). This is only a law approximation; no infrared moment convergence is assumed. It is enough to impose IO4 on compactly supported smooth tests and a fixed positive reference bump; the Schwartz extension then follows from the control in the proof below. Stating it on Schwartz tests makes the interface easier to use.

Non-Gaussianity, full Euclidean invariance and smooth conformal Schwinger functions remain properties to be proved for \(\Phi_*\). Once the overlap theorem below identifies it with an Ising field limit, stationarity, coordinate reflection positivity and clustering follow from [fixed-profile-field-limit.md](fixed-profile-field-limit.md), Section 6. These structural consequences do not identify the complete conformal field.

## 2. The overlap theorem

**Theorem IO-A.** If IO1–IO4 hold and
\[
 \boxed{L_{\rm IR}(g)=o(\sqrt g)\quad(g\to\infty),}
 \tag{IO5}
\]
then there is a path \(g=g(a)\to\infty\), defined for all sufficiently small real \(a\), such that
\[
 a^2g(a)\to\infty,\qquad
 aL_{\rm IR}(g(a))\to0.
 \tag{IO6}
\]
Along this path the specified Ising fields
\[
 \Phi_{a,I}=c_\infty a^{3-\Delta}
                 \sum_x\sigma_x\delta_{ax}
 \tag{IO7}
\]
converge to \(\Phi_*\) in \(\mathcal S'\), without selecting a mesh subsequence, and every mixed Schwartz moment converges. Thus any already proved target properties of \(\Phi_*\) transfer to the exact Ising model.

### 2.1 Choosing a path on every real mesh

Put \(R=a^{-1}\) and
\[
 e(R)=\sup_{g\ge R^2}\frac{L_{\rm IR}(g)}{\sqrt g}.
 \tag{IO8}
\]
For all sufficiently large \(R\), this is finite and tends to zero by IO5. Set
\[
 H(R)=\min\{R^2,e(R)^{-1}\},\qquad
 g(a)=R^2H(R).
 \tag{IO9}
\]
If \(e(R)=0\), interpret its inverse as infinity. Then \(H(R)\to\infty\), so \(a^2g=H\to\infty\), while
\[
 aL_{\rm IR}(g(a))
 \le e(R)\sqrt{H(R)}
 \le\sqrt{e(R)}\longrightarrow0.
 \tag{IO10}
\]
This selection needs neither continuity nor monotonicity of \(L_{\rm IR}\), and works on all real meshes. It is a sufficient construction, not an effective numerical algorithm when \(L_{\rm IR}\) itself is unknown.

If only \(\liminf_{g\to\infty}L_{\rm IR}(g)/\sqrt g=0\) were known, this argument would instead supply a sequence of overlapping scales. It would not, without another mesh-comparison argument, prove the full all-mesh conclusion.

### 2.2 The normalization and field topology are paid

Let \(f_0\) be the reference bump from HW12 and
\[
 v_a=E_{\mu_I}\left(\sum_xf_0(ax)\sigma_x\right)^2,
 \qquad d_{a,g}=c(g)a^{3-\Delta}\sqrt{v_a}.
 \tag{IO11}
\]
By IO4, the soft \(f_0\) marginal is tight along IO9. The hardening theorem HW3 gives
\[
 \frac{V_g(f_0(a\,\cdot))}{v_a}\longrightarrow1
 \quad\hbox{because }a^2g(a)\to\infty.
 \tag{IO12}
\]
The normalized variable
\[
 Y_a=v_a^{-1/2}\sum_xf_0(ax)\phi_x
\]
therefore has second moment tending to one and fourth moment bounded by a fixed constant, by zero-field Gaussian moment bounds. Paley–Zygmund applied to \(Y_a^2\) gives constants \(b,p>0\) with
\[
 P(|Y_a|\ge b)\ge p
\]
for every sufficiently small mesh. If \(d_{a,g(a)}\) were unbounded along a sequence, \(d_{a,g(a)}Y_a\) could not be tight: at any fixed cutoff its tail probability would remain at least \(p\) along that sequence. Thus \(d_{a,g(a)}\) is bounded. This law-only normalization argument is also recorded in [fixed-profile-field-limit.md](fixed-profile-field-limit.md). It is a conclusion of the proposed infrared law estimate and the proved hardening comparison, not an extra assumption on the Ising exponent or variance.

The variance-normalized fields have a uniform second moment in \(\mathscr H_{-5}\) and are tight in \(\mathscr H_{-6}\), by HW-B. Multiplication by the bounded \(d_{a,g(a)}\) proves tightness at the fixed power on both sides. Their finite-source Laplace functions and all derivatives agree up to \(o(1)\) by [nonlinear-hardening-transfer.md](nonlinear-hardening-transfer.md), NL26, or by HW4 plus the uniform exponential bounds.

The factor \(c_\infty/c(g(a))\to1\) changes every fixed cylinder and moment by \(o(1)\), using those bounded moments. IO4 identifies all resulting cylinder limits with \(\Phi_*\); tightness identifies the full field law. Uniform exponential integrability gives every mixed moment and, in fact, convergence of the entire finite-source Laplace functions on compact sets. The identical reasoning controls Schwartz tails through the original variance seminorm. This proves IO-A.

Thus the qualitative overlap theorem needs neither an additional infrared moment premise nor an independent distribution-space tightness premise. The stronger analytic input used next is useful for explicit quantitative rates.

## 3. Polynomial infrared estimates and explicit balanced rates

A frequently usable sufficient input would have the form
\[
 \sup_{\|z\|_1\le H}|Z_{a,g}^F(z)-Z_*^F(z)|
 \le C_{F,H}g^\kappa a^\omega,
 \qquad \kappa\ge0,\quad\omega>0,
 \tag{IO13}
\]
in a regime where the right side is at most one, with the **same** \(\kappa,\omega\) for the required source families and their analytic neighborhoods. The amplitude convergence IO1 remains necessary; suppose quantitatively that
\[
 |c(g)-c_\infty|\le Cg^{-\nu},\qquad \nu>0.
 \tag{IO14}
\]

The interval
\[
 \boxed{2<q<\omega/\kappa}
 \tag{IO15}
\]
is nonempty precisely when \(\omega>2\kappa\), interpreting the upper endpoint as infinity when \(\kappa=0\). Any \(g(a)=a^{-q}\) in this interval makes both errors vanish.

For fixed compactly supported test families, NL10 and the normalization proof give the complete analytic-source error
\[
 \sup_{\|z\|_1\le H}|Z_{a,I}^F(z)-Z_*^F(z)|
 \le C_{F,H}
 \left[
 a^{(q-2)/6}+a^{\omega-\kappa q}+a^{\nu q}
 \right].
 \tag{IO16}
\]
Here \(Z_{a,I}\) uses the fixed \(c_\infty\). This includes all finite-source response derivatives by Cauchy. The same displayed bound holds for fixed Schwartz families using NL29, which explicitly adopts the concurrent session-8 full-Hilbert coupling at its frozen revision; no separate cutoff-tail rate is then required.

Balancing the first two exponents gives
\[
 q_{\rm an}=\frac{6\omega+2}{6\kappa+1},\qquad
 r_{\rm an}=\frac{\omega-2\kappa}{6\kappa+1}.
 \tag{IO17}
\]
The achieved rate is the smaller of \(r_{\rm an}\) and \(\nu q_{\rm an}\). This is the rate produced by the source coupling, not an optimality claim.

For compactly supported tests and a fixed mixed moment of total even degree \(2k\), HW4's sharper moment estimate instead gives
\[
 C_{F,k}\left[
 a^{(q-2)/3}(1+\log(1/a))^{k-1}
 +a^{\omega-\kappa q}+a^{\nu q}
 \right].
 \tag{IO18}
\]
The first two algebraic exponents balance at
\[
 q_{\rm mom}=\frac{3\omega+2}{3\kappa+1},\qquad
 r_{\rm mom}=\frac{\omega-2\kappa}{3\kappa+1},
 \tag{IO19}
\]
with the displayed logarithm retained. A single admissible \(q\), rather than a separate \(q\) for each moment order, is needed for the original joint limit. The common analytic input IO13 ensures precisely that.

If a proposed infrared theorem has \(g\)-dependent error constants but supplies no bound relating their growth to the rate in \(a\), IO15 cannot be inferred from it.

## 4. Why fixed-\(g\) limits and fast-hardening limits do not automatically join

There is a small exact probability example showing that even strong uniform integrability and a good hardening error do not resolve the overlap issue.

Let \(\nu_{\rm s}\) be the symmetric Rademacher law and \(\nu_{\rm h}\) the standard Gaussian law. Both have mean zero, variance one and
\[
 E e^{tX}\le e^{t^2/2}.
\]
For \(R,g\ge1\), set
\[
 q(R,g)=\frac g{g+R^2},\qquad
 \nu_{R,g}=(1-q(R,g))\nu_{\rm s}+q(R,g)\nu_{\rm h}.
 \tag{IO20}
\]
Its entire generating function is
\[
 Z_{R,g}(z)=(1-q)\cosh z+q e^{z^2/2}.
 \tag{IO21}
\]

For every fixed \(g\), as \(R\to\infty\) the law and all moments tend to the same non-Gaussian \(\nu_{\rm s}\). The error on any compact complex source set is \(O(g/R^2)\). For every fixed \(R\), hardening \(g\to\infty\) gives \(\nu_{\rm h}\); indeed
\[
 \sup_{|z|\le H}|Z_{R,g}(z)-e^{z^2/2}|
 \le C_H R^2/g.
 \tag{IO22}
\]
This is stronger than the presently needed \(O((R^2/g)^{1/6})\) analytic hardening error. Nevertheless every path \(g/R^2\to\infty\) converges to the Gaussian law, not the fixed-\(g\) non-Gaussian infrared law.

All these distributions have the same variance and uniform sub-Gaussian bounds. The failure is therefore not a missing moment bound or a normalization artifact. Their infrared onset is of order \(\sqrt g\), exactly at the endpoint excluded by IO5; the polynomial exponents are \(\kappa=1,\omega=2\).

This scalar family is not a Gibbs model, not an Ising counterexample, and not a claim that a genuine critical surface behaves this way. Its only role is to disprove the abstract implication from the two separate limit statements and their stated estimates to a common limit. Additional infrared uniformity or an actual compensated critical-flow estimate is indispensable.

## 5. A dilation cannot remove the dimensionless cutoff conflict

The bare-parameter identity in [infrared-frontier.md](infrared-frontier.md), Proposition 3.1, reads
\[
 \lambda=\frac{4g}{\beta^2a},\qquad
 m_0^2=-\frac{4g+6\beta}{\beta a^2}.
 \tag{IO23}
\]
Here the canonical continuum-form lattice field is
\(\psi(ax)=\sqrt{\beta/a}\,\phi_x\), and the action contains
\(\frac12|\nabla\psi|^2+\frac12m_0^2\psi^2+\frac\lambda4\psi^4\).

At a finite cutoff, change variables
\[
 y=\lambda x,\qquad
 \chi(y)=\lambda^{-1/2}\psi(y/\lambda).
 \tag{IO24}
\]
The kinetic coefficient stays one, the quartic coefficient becomes one, the bare mass becomes \(m_0^2/\lambda^2\), and the new mesh is
\[
 \boxed{\delta=\lambda a=\frac{4g}{\beta^2}.}
 \tag{IO25}
\]
These are exact identities of the discrete action: the transformed gradient coefficient is
\(\delta\lambda^{-1}/2=a/2\), the quartic coefficient is
\(\delta^3\lambda^{-2}/4=a^3\lambda/4\), and the mass coefficient agrees in the same way.

More generally, under canonical dilation \(\psi_b(x)=b^{1/2}\psi(bx)\), the coupling becomes \(b\lambda\) and the mesh becomes \(a/b\). The product \(\lambda a\) is unchanged.

Along the exact hardening path \(\beta=\beta_c(g)\to\beta_I>0\), IO25 tends to infinity. Thus setting the dimensionful coupling to one by rescaling produces a coarse lattice in the new units, not a vanishing ultraviolet cutoff. This observation sharpens the earlier statement that the bare coupling diverges: its dimensionless value at the cutoff diverges too.

The [Gubinelli–Hofmanová construction, arXiv:1810.01700v4](https://arxiv.org/abs/1810.01700v4), proves a local \(\Phi^4_3\) ultraviolet construction at fixed positive coupling and gives non-Gaussian accumulation points with specified structural properties. Its stated cutoff removal does not itself supply IO4 or change the invariant IO25. Renormalized mass counterterms also have to be matched before identifying critical laws; IO23 is only a bare identity.

This is not a no-go theorem for universality. It identifies the concrete missing step: a strong-coupling infrared estimate, or a proved coarse-graining/critical interpolation that reaches a regime where an existing continuum theorem applies while retaining the original field normalization and complete source response.

## 6. Research consequence

The hard side now pays the full generating functional, its fixed nonlinear source experiments, field tightness, and all moments once an overlapping infrared estimate is supplied. A candidate soft proof can therefore be assessed against IO4–IO5 or IO13–IO15 without reopening local amplitude or boundary capture estimates.

The complementary [critical-hardening-flow.md](critical-hardening-flow.md) investigates the actual compensated hardening tangent. Its surviving local action term still needs a scale estimate; writing it as a squared lattice Laplacian is not itself an infrared irrelevance theorem.

The fixed inhomogeneous model in [fixed-profile-field-limit.md](fixed-profile-field-limit.md) and the fixed-\(g\) amplitude noise theorem in [fixed-hardening-observables.md](fixed-hardening-observables.md) are genuine additional fixed-model statements, but neither substitutes for the homogeneous infrared input IO4. The full original proposition remains open.
