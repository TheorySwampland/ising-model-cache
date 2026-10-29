# Session 9 research status

Date: **2026-10-28 (America/Los_Angeles)**. First exploration batch for `critical-3d-ising-conformal-limit-phase-2-session-9`.

**The original problem remains open.** This batch proves a finite-Ising obstruction and an explicit subtraction for the scalar second anisotropy response, strengthens the obstruction after incorporating the scalar hardening direction identified by parallel session 7, and establishes analytic improvement/contact accounting and a transfer-space criterion for controlled virial-operator mixing. It does not construct the critical Ising stress tensor, establish its complete Ward identities, exclude every possible virial current, or prove or refute the full scaling-limit statement.

The entry [ENTRY.md](../ENTRY.md) was read in full, together with the fixed [problem](../input/problem.md), [input instructions](../input/README.md), [direction](../input/direction.md), and repository exploration guide. The starting `main` was `9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`. Session 9 had no `work/` or `output/` records at that snapshot. Other units and the navigation were read only. Frozen Phase 1 sources remain pinned to `ACACIA0047/ising-model@ad44e35149b82033b1705c47aabe30227b469c73`.

All new proofs are **author-level exploratory derivations**, not independently reviewed or formally verified results. The team prioritized exploration as instructed; it did not organize a separate review round or repeat unchanged historical checks. No claim of literature priority is made.

## 1. Results and their evidence level

| Record | Strongest result | Scope and remaining limit |
| --- | --- | --- |
| [Quadratic anisotropy response](../work/quadratic-anisotropy-response.md) | An exact local scalar Hessian contact has a dual score, a positive extensive variance bound against every nearest-neighbor counterterm, and a probability non-tightness bound. Its explicit conditional quadratic part can be subtracted with a vanishing smooth-source response error. | Actual finite-temperature nearest-neighbor Ising identities, passing to the specified critical free state. The retained scalar response and its continuum interpretation remain uncontrolled. |
| [Two scalar channels](../work/scalar-channel-nonclosure.md) | The contact still has a uniform positive variance after arbitrary nearest-neighbor compensation and arbitrary spatial multiples of the leading hardening scalar. A local score annihilates both compensation classes. | An actual-model algebraic extension prompted by session 7. It does not assert that two independent microscopic scalar channels produce two relevant continuum scalars. |
| [Scalar improvement flux](../work/scalar-improvement-flux.md) | A scalar improvement with noncompact profile and compact Laplacian shifts the dilation/SCT charges by its monopole/dipole moments and shifts the trace-contact evaluation by exactly the same amount. | General distributional theorem and an exact centered-difference identity. No actual Ising scalar improvement field or tail estimate is supplied. |
| [Virial filter stability](../work/virial-filter-stability.md) | Explicit shrinking-support signed filters can destroy a uniform dyadic contraction; a quantitative coefficient budget, including an endpoint-free finite-matrix certificate, restores stability. | Abstract positive-transfer result. Neither the needed Ising matrix contraction nor approximation of the full virial sector is established. |

## 2. Actual-model advance: the second anisotropy response

### 2.1 An exact obstruction to nearest-neighbor compensation

Use the symmetrically anchored bonds

\[
B_i(x)=\frac12\sigma_x(\sigma_{x+e_i}+\sigma_{x-e_i})
\]

and an orthonormal basis of their two traceless diagonal combinations, denoted by \(Q_1(x),Q_2(x)\). The actual source changes only nearest-neighbor couplings and returns exactly to the original model at zero. The scalar local Hessian contact is

\[
\begin{aligned}
P_x&=Q_1(x)^2+Q_2(x)^2\\
&=1+\frac13\sum_i\sigma_{x+e_i}\sigma_{x-e_i}
-\frac16\sum_{i<j}\sum_{s,t=\pm1}
\sigma_{x+s e_i}\sigma_{x+t e_j}.
\end{aligned}
\tag{S1}
\]

For a weighted **diagonal local Hessian trace**, the complete response of any source-independent observable \(F\) is

\[
\sum_{x,\alpha}w_x\partial_{x,\alpha}^2
\langle F\rangle\big|_0
=\operatorname{Cov}(F,P_w+\widetilde K_w),
\qquad P_w=\sum_xw_xP_x,
\tag{S2}
\]

where \(\widetilde K_w\) is a nearest-neighbor energy combination containing both the chosen coupling Hessian and the finite-box mean corrections. This is not the second derivative of one globally summed source: that derivative also contains cross-center terms.

A bounded local conditional score \(C_x\) satisfies

\[
\mathbb E C_x=0,\qquad
\mathbb E[C_xK]=0\quad\text{for every nearest-neighbor energy }K,
\qquad
\mathbb E[C_xP_y]=\tfrac13\mathbf1_{x=y}.
\tag{S3}
\]

Consequently the response (S2), tested against \(C_x\), is exactly \(w_x/3\) for every nearest-neighbor choice of coupling Hessian. This proves nonclosure in the full microscopic observable space without assuming any critical surface or scaling law.

The quantitative statement is

\[
\boxed{
\operatorname{Var}_{\mu_\beta}
\left(P_w+K\right)
\ge\frac{\operatorname{sech}^4(6\beta)}6
\sum_xw_x^2.}
\tag{S4}
\]

It holds for arbitrary real finite weights and arbitrary finite nearest-neighbor counterterms, even with mesh-dependent coefficients and support. Conditioning on one lattice parity makes the opposite parity independent; the opposite-neighbor pair in (S1) has a unique midpoint and an uncancellable quadratic coefficient. An elementary conditional fourth-moment estimate and Paley--Zygmund strengthen (S4) to a genuine probability non-tightness statement whenever \(\|w\|_{\ell^2}\to\infty\), after any deterministic centering. Divergent variance alone is not used to infer non-tightness.

For nonnegative weights, the obstruction also survives arbitrary smooth, two-sided **ferromagnetic pair extensions** through the original nearest-neighbor model. An absent edge has zero initial coupling and a local minimum at zero source, so its Hessian is positive semidefinite. It cannot supply the negative opposite-pair coefficient needed to cancel (S1). Signed non-nearest-neighbor or composite source counterterms are outside this obstruction.

### 2.2 A constructive subtraction, with a paid response error

The obstruction does not imply failure of a continuum response theory. Condition on the even spins and set

\[
N_w^{\rm odd}
=\sum_{u<v\ {\rm odd}}c_{uv}
(\sigma_u-m_u)(\sigma_v-m_v),
\qquad
m_u=\tanh\!\left(\beta\sum_{v\sim u}\sigma_v\right),
\tag{S5}
\]

where \(c_{uv}\) are the actual quadratic coefficients of \(P_w\). This is an explicit finite-range composite on the original spin space. With \(R_w^{\rm odd}=P_w-N_w^{\rm odd}\),

\[
\operatorname{Var}(P_w+K)
=\operatorname{Var}(N_w^{\rm odd})
+\operatorname{Var}(R_w^{\rm odd}+K),
\tag{S6}
\]

and

\[
\frac{\operatorname{sech}^4(6\beta)}3
\sum_{x\ {\rm even}}w_x^2
\le\operatorname{Var}(N_w^{\rm odd})
\le\sum_{x\ {\rm even}}w_x^2.
\tag{S7}
\]

Despite this volume-order noise, for the original spin field with any chosen \(b_a=c a^{3-\Delta}\),

\[
\left|\mathbb E\left[N_w^{\rm odd}e^{i\Phi_a(f)}\right]\right|
\le 3b_a^2\|f\|_\infty^2\sum_{x\ {\rm even}}|w_x|.
\tag{S8}
\]

For \(w_x=w(ax)\) with fixed compact smooth \(w\), this is \(O(a^{3-2\Delta})\); it vanishes throughout the target exponent interval. Fixed \(C_b^2\) cylinders obey the corresponding bound. No field-limit or one-bump variance hypothesis is needed for this comparison.

Thus one explicitly identified microscopic noise component can be removed while preserving the specified slow-source responses. The remaining quantity is **the actual retained scalar response of \(R_w^{\rm odd}+K\)**. Its bound, thermal matching, collision extension and continuum limit are not proved. General conditional-score subtraction is inherited methodology; the new identification is with this specific scalar anisotropy Hessian and its uniform compensation obstruction.

### 2.3 Adding the parallel hardening scalar still leaves a second channel

During integration, `main` advanced to `17bfe834bde303a3e7160783bdd00bc489076071`, containing new session-6 and session-7 batches. Their status introductions were read. The relevant session-7 local-action definition and leading correction, including LE23, were then read in the [actual source](https://github.com/ACACIA0047/ising-model-cache/blob/17bfe834bde303a3e7160783bdd00bc489076071/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/local-effective-action.md). This comparison preserves the published scope: the parallel hardening result is not a new premise about a continuum scaling limit.

Write the opposite and diagonal neighbor-pair sums in (S1) as \(A_x\) and \(D_x\). The parallel hardening correction contains

\[
H_x=A_x+D_x,
\qquad P_x-1=\tfrac13A_x-\tfrac16D_x.
\tag{S8a}
\]

The new extension proves, for arbitrary finite real \(w,k\) and arbitrary nearest-neighbor energy \(K\),

\[
\boxed{\operatorname{Var}\left(P_w+\sum_xk_xH_x+K\right)
\ge\frac3{11}\operatorname{sech}^4(6\beta)
\sum_xw_x^2.}
\tag{S8b}
\]

The proof again conditions on one lattice parity. The common-center graph for diagonal pairs is the degree-12 face-centered-cubic graph. Its unsigned edge map \((Bf)_{xy}=f_x+f_y\) satisfies \(\|Bf\|^2\ge8\|f\|^2\), by summing the elementary four-vertex complete-graph inequality over the unit cubes. With \(\alpha_x=w_x/3+k_x\), the conditional quadratic coefficient norm is

\[
3\|\alpha\|^2+\|B(\alpha-w/2)\|^2
\ge\frac6{11}\|w\|^2.
\tag{S8c}
\]

Taking the larger parity gives (S8b). The argument is independent of the proof of the parallel hardening expansion; it uses the explicitly identified local operator only. The complete note also gives a local dual score annihilating every \(H_x\) and every nearest-neighbor energy, and the corresponding probability obstruction.

This means that temperature plus this one scalar hardening direction does not represent the entire microscopic anisotropy Hessian. Enlarging the source space to include both channels, or controlling an explicit slow-source projection, remains possible. No conclusion about the number of relevant continuum operators is drawn.

## 3. Improvement tails cannot conceal a conformal defect

For a scalar mixed insertion profile \(L\), define

\[
I_{ij}[L]=\tfrac12(\partial_i\partial_j-\delta_{ij}\Delta)L,
\qquad \rho=\Delta L.
\]

For every compact smooth vector test \(w\), with tracefree conformal strain \(\mathcal C(w)\) and \(\omega_w=\operatorname{div}w/3\), the exact identity is

\[
\boxed{\langle I[L],\mathcal C(w)\rangle
=\langle\rho,\omega_w\rangle
=\langle L,\Delta\omega_w\rangle.}
\tag{S9}
\]

If \(\rho\) is compact, let \(m_0=\langle\rho,1\rangle\) and \(m_1=\langle\rho,x\rangle\). The outward dilation and special-conformal charges are

\[
C_D[I]=-m_0,\qquad C_{K_b}[I]=-2b\cdot m_1.
\tag{S10}
\]

In the inherited convention \(C_v=-\mathcal D_vS+A_v\), adding the improvement shifts the trace remainder by \(-\rho\). Hence

\[
\delta A_v=\delta C_v=-\langle\rho,\omega_v\rangle,
\qquad \boxed{\delta(A_v-C_v)=0.}
\tag{S11}
\]

An improvement can cancel an exterior dipole charge only with its compensating trace-contact shift. The physical Ward defect is unchanged. This fills the noncompact-profile/compact-Laplacian case explicitly excluded from the earlier compact-contact argument. It also identifies the earlier \(r^{-4}\) exterior obstruction as an improvement carrying a derivative-delta trace contact.

The note gives a radial scalar \(l=1\) shell projector and a centered-difference lattice analogue with exact odd-part cancellation. Its lattice convention uses a site grid and the square of centered differences. Applying it to the inherited raw tensor with plaquette-centered offdiagonal components still requires explicit matching or reanchoring. For noncompact \(\rho\), only the unrestricted compact-test identity (S9) is available without additional tail control.

## 4. A quantitative requirement for virial-sector approximation

The prior route seeks a uniform separated-channel contraction below \(1/16\), which would exclude a dimension-two scaling channel when the actual virial approximation and scaling hypotheses are supplied. This batch makes the operator-mixing uniformity requirement concrete.

For a positive contraction \(0\le T\le I\) and a source spectral measure satisfying \(\mu([1-x,1])\asymp x^\alpha\), explicit Fejer-polynomial filters of degree \(O(n)\) concentrate the normalized measure at \(1-\lambda=O(n^{-2})\). With \(n=R^q\), \(1/2<q<1\), their added physical support \(n/R\) shrinks and their reflected norm is one, but

\[
Q_n(R)\longrightarrow1,\qquad Q_n(2R)/Q_n(R)\longrightarrow1.
\tag{S12}
\]

An explicit beta spectral measure has unfiltered ratio \(2^{-\alpha}<1/16\) for \(\alpha>4\). This is an abstract counterexample to a blanket statement about all signed shrinking-support filters, not a counterexample to the Ising model or the prior criterion for a specified dimension-two family. The filter coefficients grow exponentially.

For \(A_R(\lambda)=\sum_jc_{j,R}\lambda^j\), the sufficient quantitative repair is

\[
\frac{\sum_jj|c_{j,R}|}
{R|\sum_jc_{j,R}|}\longrightarrow0,
\qquad \sum_jc_{j,R}\ne0.
\tag{S13}
\]

Under the displayed endpoint assumptions, this preserves the original limiting dyadic ratio. Fixed derivative factors must be factored separately; zero-net cancellations cannot be silently divided out.

There is also an **endpoint-free finite-matrix version**. For source vectors \(q_i\), matrices \((M_L)_{ik}=\langle q_i,T^Lq_k\rangle\), a translated mixture \(W=\sum_jT^j(c_j\cdot q)\), and \(s=\sum_jc_j\), define

\[
\varepsilon_L=\frac4{eL}
\frac{\sum_jj\sqrt{c_j^{\mathsf T}M_{L/2}c_j}}
{\sqrt{s^{\mathsf T}M_Ls}}.
\tag{S14}
\]

For nonzero denominator,

\[
(1-\varepsilon_L)_+^2s^{\mathsf T}M_Ls
\le\langle W,T^LW\rangle
\le(1+\varepsilon_L)^2s^{\mathsf T}M_Ls.
\tag{S15}
\]

A base certificate \(M_{2R}\preceq\kappa_0M_R\), \(\kappa_0<1/16\), therefore extends to the mixture if

\[
\max(\varepsilon_R,\varepsilon_{2R})
<\frac{1-4\sqrt{\kappa_0}}{1+4\sqrt{\kappa_0}}.
\tag{S16}
\]

This uses only three finite Gram matrices and the actual coefficients. **The base Ising contraction and closure of the relevant operator sector remain unproved.** The theorem controls propagation of a certificate through a specified mixing operation; it does not generate the missing certificate.

## 5. Inherited results retained, without changing their scope

The starting-point search found substantial prior work. The initial parallel tasks were redirected when their basic candidate results were already recorded. The following are inherited, not new accomplishments of session 9.

| Input read | Retained scope | What is not inferred |
| --- | --- | --- |
| [Session 2 pressure-rotation bridge](https://github.com/ACACIA0047/ising-model-cache/blob/9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-rotation-bridge.md), full note | Its pressure-normalized subsequential laws inherit rotations and analytic separated densities after adopting the explicitly named frozen covariance/hierarchy results. The zero branch is allowed. | Fixed pure-power normalization, a nonzero limit, uniqueness, or SCT covariance. This theorem is not needed for (S1)--(S8). |
| [Session 1 status](https://github.com/ACACIA0047/ising-model-cache/blob/9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5/research/critical-3d-ising-conformal-limit-phase-2-session-1/output/status.md), current summary and relevant scale/common-center/continuation sections | The common-center formula supplies translation relations; its high-order spherical Ward obligations remain explicit. | Dilation or SCT Ward identities from common-center translation alone. |
| [Finite anisotropy response](https://github.com/ACACIA0047/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/anisotropic-response.md) and [Ward bridge](https://github.com/ACACIA0047/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/ward-bridge.md) | Finite Gibbs Hessians, the conditional critical-surface curvature formula, metric-map rank restriction, exact local score, and conditional stress-to-Ward bridge. | An actual continuous stress, a vanishing divergence residual, or smoothness of the true critical surface. |
| [Special-conformal flux](https://github.com/ACACIA0047/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/special-conformal-flux.md) | Three signed charges and the existing exterior obstruction, including compact contact invariance. | Realization of that analytic obstruction by an Ising or OS-positive hierarchy. |
| [SCT annulus response](https://github.com/ACACIA0047/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/sct-annulus-response.md), [Gram stress response](https://github.com/ACACIA0047/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/gram-stress-response.md), and [source-frequency response](https://github.com/ACACIA0047/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-frequency-response.md), relevant definitions and projected-response sections | Actual original-spin pair Gram spaces, paid omitted-source terms, and the stated sufficient retained-stress conditions AN29, GT27, SF16. | A bound on the retained stress vector merely from small rank, conditional prediction, or the spectrum of the source Gram matrix. |
| Prior finite-Mobius theorem, located through navigation and the original Ward bridge | Smooth separated functions with similarity/reflection covariance and SCT Ward equations already satisfy the full legal finite-domain Mobius condition. | A new unresolved infinity-extension premise. The actual Ward equations are still required. |
| [DTW Eq. (24)](https://arxiv.org/html/1501.01776v4), [2018 response](https://arxiv.org/abs/1802.07157), and [structural test](https://arxiv.org/abs/1802.02319) | Operator matching is a substantive nonperturbative premise; the numerical structural evidence guides candidate selection. | Construction of the fixed hard-spin limit, operator completeness, or a rigorous full virial exclusion. |

The fixed-spin target and all its quantifiers are unchanged. In particular, a pressure tangent is not substituted for the prescribed \(c a^{3-\Delta_\sigma}\) normalization.

## 6. Concrete continuation and remaining limits

1. **Continue with the retained scalar response, not the removed noise.** Use (S5)--(S8) to replace the identified quadratic contact by \(R_w^{\rm odd}\) on the declared slow-source class. Estimate its mixed response in a fixed contact scheme and determine its thermal and other scalar components. The two parity choices are not asserted to commute or to be jointly orthogonal.

2. **Obtain an actual stress insertion with its contact normalization.** For the same lattice tensor and field normalization, construct the two-spin mixed insertion as a distribution, retain the collision region, and prove a vanishing bound for its explicit translation-Ward residual against compact smooth configuration tests. The source counterterm must be recorded on both sides of the identity. A separated divergence identity or a global translation formula is insufficient.

3. **Pay the remaining signed stress amplitude.** The original-source SF16 route asks for an actual selected-source stress quantity \(\mathcal L_{a,R,K(a)}\) satisfying \(\limsup_{a\to0}\mathcal L_{a,R,K(a)}\le C R^\kappa\), with \(\kappa<2\Delta\), for every sufficiently large fixed radius. Preserve \(\lim_{R\to\infty}\limsup_{a\to0}\), all source derivatives, the full recentered profile, and uniform-family quantifiers where required. This batch supplies no such bound.

4. **Use a controlled operator space for virial exclusion.** A finite contraction certificate must be accompanied by coefficient/mixing control such as (S14)--(S16) and approximation in the same actual OS norm. Mere shrinking support, a finite catalogue of candidates, or a CFT unitarity bound does not pay this step. No claim that all admissible Ising approximants satisfy (S13) is made.

5. **Keep improvement contacts and flux linked.** If a scalar improvement is used, track (S9)--(S11). For a bulk trace with noncompact Laplacian, retain the complete compact-cutoff identity until the required limit is justified. Cancelling an exterior charge alone cannot establish conformal covariance.

The current limit is mathematical, not a missing routine repository operation: the actual model still lacks the required uniform mixed stress/trace estimates and virial-sector control. Fixed pure-power normalization, nonzero full-mesh convergence, all mixed moments, the complete OS requirements, non-Gaussianity and all-order conformal covariance remain separate parts of the joint target. The new finite-model obstruction concerns a probe/counterterm class, so it is **not** a strict negative answer to the original problem.

On resumption, reread [ENTRY.md](../ENTRY.md) in full, then this status and the relevant working note. Check the current repository for new parallel-unit results before choosing the next estimate. Do not repeat the already completed finite-Hessian, local-score, or finite-Mobius derivations without a concrete new reason.
