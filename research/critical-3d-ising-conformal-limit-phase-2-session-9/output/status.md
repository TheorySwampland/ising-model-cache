# Session 9 research status

Date: **2026-10-28 (America/Los_Angeles)**. Third exploration batch for `critical-3d-ising-conformal-limit-phase-2-session-9`.

**The original problem remains open.** The third batch closes the fixed-odd matching obligation left in the second status by applying an inherited local-odd projection theorem to the actual retained field. Its common spin-amplitude coefficient reduces to three local amplitudes. The explicit scalar response identity now holds for entire sources and every fixed mixed-moment derivative with $O(R^{-1})$ error at actual variance normalization; replacing the odd insertion by its matched spin field adds a qualitative $o(1)$ error. A radius-two representative and two precisely scoped finite-contact obstructions separate this macroscopic matching from exact local algebra. Retaining the quadratic source-center correction also reduces the remaining scalar recentering error to $O(R^{-2})$. The explicit even core and the retained curvature are not controlled well enough to yield stress/trace Ward identities or the joint conformal-limit statement.

The entry [ENTRY.md](../ENTRY.md) was read in full, together with the fixed [problem](../input/problem.md), [input instructions](../input/README.md), [direction](../input/direction.md), and repository exploration guide. The starting `main` was `9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`. Session 9 had no `work/` or `output/` records at that snapshot. Other units and the navigation were read only. Frozen Phase 1 sources remain pinned to `ACACIA0047/ising-model@ad44e35149b82033b1705c47aabe30227b469c73`.

The first batch was committed at [b931647bb9ec5a3fd8d555abcccf5ceed403e7c3](https://github.com/ACACIA0047/ising-model-cache/commit/b931647bb9ec5a3fd8d555abcccf5ceed403e7c3). The second started from `56d8b6748f6528c962bb6f63b45124b61c485f04` and was committed at [019237b81ace44cb09e2da689831736680094289](https://github.com/ACACIA0047/ising-model-cache/commit/019237b81ace44cb09e2da689831736680094289). The third started from that second commit after rereading the complete entry and refreshing `main`. GitHub access was available. Concurrent work in other units was retained; the adopted input and observed updates are recorded below. Previously stated matching gaps are preserved as historical context and explicitly advanced here.

All new proofs are **author-level exploratory derivations**, not independently reviewed or formally verified results. The team prioritized exploration as instructed; it did not organize a separate review round or repeat unchanged historical checks. No claim of literature priority is made.

## 1. Results and their evidence level

| Record | Strongest result | Scope and remaining limit |
| --- | --- | --- |
| [Matched scalar response](../work/matched-scalar-response.md) | Applies the inherited fixed-local-odd theorem to $B$ and $qH$, yielding a common spin-amplitude coefficient, every finite $L^p$ matching, a finite-scale amplitude calibration, and the matched response for all fixed moments. | Original critical Ising state; M0 suffices and actual variance normalization is unconditional. Matching is qualitative. The even core remains uncontrolled; no new general operator-matching theorem is claimed. |
| [Analytic scalar response](../work/analytic-scalar-response.md) | Extends the explicit retained response to entire sources, locally uniformly in complex source space, with $O(R^{-1})$ error at variance normalization and the same rate for every fixed derivative. | Uses inherited odd-observable exponential control. The response difference is controlled; the score and even core are not separately proved tight or convergent. |
| [Contact representatives](../work/contact-representatives.md) | A radius-two representative gives the same sharp response pairing and reduces the amplitude to three local quantities. Finite-block conditional contacts have explicit concentration bounds. Fixed-star nonlinear contacts and bare contacts plus differences each fail exact spin matching. | The two obstructions concern different dictionaries. Neither covers all nonlinear contacts plus all differences. A finite certificate for the combined dictionary is defined, not evaluated. |
| [Scalar center curvature](../work/scalar-center-curvature.md) | Keeps the quadratic source-center correction explicitly, leaving $O(M^2a^7/b_a^2)=O(R^{-2})$ error at actual variance normalization. An exact midpoint-grid formula separates the correction into even-pair and plaquette-shear responses. | The retained curvature is only $O(1)$ under the unconditional bound. Relative-channel scalar fusion, stress matching, and expanding-annulus uniformity remain open. |
| [Retained scalar response](../work/retained-scalar-response.md) | Exact full-lattice decomposition $P_w=D_w+I_w+N_w$; the linear innovation becomes an explicit odd local field, with its derivative remainder paid. At actual variance normalization the complete response reduction has $O(R^{-1})$ error on all real scales. | Original critical Ising statement. The third batch supplies qualitative matching of its fixed odd field; the even core is still not estimated. |
| [Temperature compensation](../work/scalar-response-counterterms.md) | An isotropic nearest-neighbor counterterm gives an explicit retained even scalar and an odd field-redefinition record, with the same paid error and the counterterm coefficient retained. | Its fixed-odd amplitude obligation is now supplied by the inherited theorem; thermal matching of the even core is not. |
| [Scalar fusion response](../work/scalar-fusion-response.md) | The lifted Wick term is $O(M^2a^7/b_a^2)$ and unconditionally $O(R^{-2})$ at critical variance normalization. Repeated-label corrections and a scalar radial fusion stencil are explicit. | The connected term remains. The third batch retains the previously discarded quadratic source-center term and improves the residual error. |
| [Filter degree and scaling profiles](../work/virial-filter-degree.md) | A degree-one filter breaks the $1/16$ ratio; any unbounded degree allowance permits ratios tending to one. Bounded degree plus a genuine homogeneous profile cannot lower the endpoint exponent. | Abstract positive-transfer result. The square-root degree scale controls unit-norm amplitude retention, not ratio stability; no Ising representation theorem is provided. |
| [Quadratic anisotropy response](../work/quadratic-anisotropy-response.md) | An exact local scalar Hessian contact has a dual score, a positive extensive variance bound against every nearest-neighbor counterterm, and a probability non-tightness bound. Its explicit conditional quadratic part can be subtracted with a vanishing smooth-source response error. | Actual finite-temperature nearest-neighbor Ising identities, passing to the specified critical free state. The retained scalar response and its continuum interpretation remain uncontrolled. |
| [Two scalar channels](../work/scalar-channel-nonclosure.md) | The contact still has a uniform positive variance after arbitrary nearest-neighbor compensation and arbitrary spatial multiples of the leading hardening scalar. A local score annihilates both compensation classes. | An actual-model algebraic extension prompted by session 7. It does not assert that two independent microscopic scalar channels produce two relevant continuum scalars. |
| [Scalar improvement flux](../work/scalar-improvement-flux.md) | A scalar improvement with noncompact profile and compact Laplacian shifts the dilation/SCT charges by its monopole/dipole moments and shifts the trace-contact evaluation by exactly the same amount. | General distributional theorem and an exact centered-difference identity. No actual Ising scalar improvement field or tail estimate is supplied. |
| [Virial filter stability](../work/virial-filter-stability.md) | Explicit shrinking-support signed filters can destroy a uniform dyadic contraction; a quantitative coefficient budget, including an endpoint-free finite-matrix certificate, restores stability. | Abstract positive-transfer result. Neither the needed Ising matrix contraction nor approximation of the full virial sector is established. |

## 2. Third-batch continuation: matching and scalar curvature

### 2.1 The inherited odd projection pays the fixed-record matching obligation

For each fixed bounded local spin-odd observable $O$, the inherited theorem gives a coefficient $\lambda_O$ such that, in the actual critical free state,

$$
\frac{\mu(O\,\tau_xV)}{G(x)}\longrightarrow\lambda_O\lambda_V,
\qquad G(x)=\mu(\sigma_0\sigma_x),
\tag{TC1}
$$

for every other fixed local odd $V$, uniformly over directions at infinity. The map $O\mapsto\lambda_O$ is linear and translation/cubic invariant, with $\lambda_{\sigma_y}=1$. This is a previously recorded theorem, not a new theorem of this unit. The third batch checked its exact-model hypotheses and its bounded current-parity proof, then applied it to the specific $B$ and $qH$ left by the second batch.

For $\widehat O=O-\lambda_O\sigma_0$, define

$$
\varepsilon_O(L)=\sup_{|x|>L}
\frac{|\mu(\widehat O\,\tau_x\widehat O)|}{G(x)}\longrightarrow0.
$$

The same-mesh one-bump bound gives, for each fixed Schwartz $g$,

$$
\|\Psi_a(O,g)-\lambda_O\Phi_a(g)\|_2^2
\le C_g\left[M\varepsilon_O(L)
+C_Ob_a^2a^{-3}(1+L)^3\right].
\tag{TC2}
$$

At actual variance normalization this is at most
$C_g[\varepsilon_O(L)+(1+L)^3/R]$. Taking $R\to\infty$ at fixed $L$, and then $L\to\infty$, proves matching. Inherited exponential moment control upgrades it to every finite $L^p$. The critical lower two-point bound also makes the local term tend to zero under M0 at any normalization obeying that premise. No rate for $\varepsilon_O$ is supplied in dimension three.

For $S_{w,\kappa}=P_w+\kappa E_w$ and
$C_{w,\kappa}=D_w+\kappa C_{E,w}$, the fixed odd field is
$O_\kappa=B+\kappa qH/2$. Consequently

$$
\operatorname{Cov}(S_{w,\kappa},F)
=\operatorname{Cov}(C_{w,\kappa},F)
+\lambda_\kappa\sum_j\mu[F_j\Phi_a(wf_j)]+o(1),
\qquad
\lambda_\kappa=\lambda_B+\frac\kappa2\lambda_{qH}.
\tag{TC3}
$$

This holds for fixed $C_b^2$ cylinders, every fixed polynomial, and entire exponential sources locally uniformly in their complex parameters. It is uniform for bounded $\kappa$; a mesh-dependent $\kappa_a$ uses its corresponding $\lambda_{\kappa_a}$. A fixed limiting coefficient needs convergence of those coefficients. If $w=1$ on the supports of a degree-$m$ monomial's tests, the derivative sum is $m\mu[F]$. This is a field-amplitude response, not the scaling dimension or a conformal charge.

There is also a finite-scale calibration at variance normalization:

$$
\lambda_{O,R}=\mu[\Psi_R(O,\rho)\Phi_R(\rho)]
\longrightarrow\lambda_O,
\qquad \mu[\Phi_R(\rho)^2]=1.
\tag{TC4}
$$

The theorem ensures this coefficient matches every fixed test; calibration against one bump alone would not prove that assertion. The unknown response in (TC3) is now the explicit even core. Repeating fixed-odd matching as an open prerequisite would be incorrect.

### 2.2 Entire sources retain the quantitative response remainder

Let $X_j=\Phi_a(f_j)$ and $Y_j=\Psi_a(O_\kappa,wf_j)$. The analytic note proves

$$
\begin{split}
\mathscr R_a(z)={}&\operatorname{Cov}(S_{w,\kappa},e^{z\cdot X})
-\operatorname{Cov}(C_{w,\kappa},e^{z\cdot X})
-\sum_jz_j\mu[e^{z\cdot X}Y_j],\\
\sup_{\|z\|_1\le T}|\mathscr R_a(z)|
\le{}&C(1+|\kappa|)e^{C(T+MT^2)}
\left[Ta\sqrt M+T^2b_a^2a^{-3}\right].
\end{split}
\tag{TC5}
$$

The proof uses exact Boolean contact identities together with the inherited exponential envelope for bounded local odd observables. It does not assume bounded derivatives of an exponential cylinder. Cauchy's formula gives the same vanishing scale for every fixed source derivative; in particular,

$$
\operatorname{Cov}(S_{w,\kappa},X^\nu)
-\operatorname{Cov}(C_{w,\kappa},X^\nu)
=\sum_j\nu_j\mu[X^{\nu-e_j}Y_j]
+O_\nu\!\left((1+|\kappa|)(a\sqrt M+b_a^2a^{-3})\right).
\tag{TC6}
$$

The explicit error in (TC5)--(TC6) is $O(R^{-1})$ at variance normalization. The matched formula (TC3) has only a qualitative $o(1)$ total error. Along any joint subsequence of the finitely many normalized odd fields, their entire transforms and all mixed moments transfer. The extensive score $S_{w,\kappa}$ and even core $C_{w,\kappa}$ are not included in that tight vector; the result controls their response difference, not their separate limits.

### 2.3 A smaller representative and the limits of exact local contacts

Write $\mathcal C=\sum_\alpha L_\alpha^2-I$. Its only nonzero coefficients are $+1/6$ at $\pm2e_i$ and $-1/6$ at $\pm e_i\pm e_j$. The radius-two odd field

$$
U_0=2q_0(\mathcal C\sigma)(0)
=\frac13q_0\left[
\sum_{y=\pm2e_i}\sigma_y
-\sum_{i<j,\,s,t=\pm1}\sigma_{se_i+te_j}\right]
\tag{TC7}
$$

differs from $B$ by explicit second lattice differences and valid one-site conditional contacts. Its normalized field differs in $L^2$ by $O(R^{-1/2})+O(R^{-2})$, but inside the scalar response pairing the contact identity gains a second normalization factor and preserves the sharper $O(R^{-1})$ error. It can therefore replace $B$ in the quantitative response before matching.

By cubic invariance, only three amplitudes are needed:

$$
\begin{split}
a_{\rm ax}&=\lambda_{q_0\sigma_{2e_1}},\qquad
a_{\rm diag}=\lambda_{q_0\sigma_{e_1+e_2}},\qquad
a_{\rm nn}=\lambda_{q_0\sigma_{e_1}},\\
\lambda_\kappa&=2a_{\rm ax}-4a_{\rm diag}+3\kappa a_{\rm nn}.
\end{split}
\tag{TC8}
$$

No numerical value, sign, or nonvanishing assertion is made for these amplitudes. The conditional variance $q_0$ cannot be replaced by its expectation in them.

For any finite block $S$, the kernel of conditional expectation onto its boundary is exactly the linear span of one-site heat-bath contacts with multipliers independent of the resampled spin. This space is not an algebra ideal. A block innovation has an explicit sub-Gaussian bound from spatial coloring and conditional independence. For bounded observables on radius-$r$ blocks, its variance-normalized smooth sum is $O_{L^p}(\sqrt{(2r+3)^3/R})$ for every fixed finite $p$. This still vanishes for $r=o(R^{1/3})$ if the observable bounds remain uniform; it does not identify the boundary predictor with the spin.

Two different exact-algebra obstructions are proved. On the seven-site nearest-neighbor star, two explicit boundary assignments show $U-\lambda\sigma_0$ is outside the full nonlinear contact span for every $\lambda$ and every $\beta>0$. Separately, a nonzero degree-seven Walsh translation-orbit coefficient excludes $U-\lambda\sigma_0$ from the space of all finite differences plus bare, constant-coefficient one-site contacts. The first permits nonlinear contacts but no arbitrary differences; the second permits differences but only bare contacts. A finite matrix certificate for the combined finite dictionary is defined but not evaluated. None of these results contradicts the macroscopic matching in (TC2).

### 2.4 Retaining center curvature pays the next error

Let $B_a(z,d)$ be the exact covariance of the spin pair with relative displacement $d$ and physical midpoint $z$ against $\Phi_a(f)\Phi_a(g)$, extended off its actual midpoint grid by translating the smooth sources. With $d_{ij}^\pm=e_i\pm e_j$ and $D_{ij}^\pm=\partial_i\pm\partial_j$, define

$$
\begin{split}
\mathcal H_a(z)&=\frac13\sum_iB_a(z,2e_i)
-\frac13\sum_{i<j}[B_a(z,d_{ij}^-)+B_a(z,d_{ij}^+)],\\
\mathcal K_a(z)&=-\frac1{24}\sum_{i<j}
\left[(D_{ij}^+)^2B_a(z,d_{ij}^-)
+(D_{ij}^-)^2B_a(z,d_{ij}^+)\right].
\end{split}
\tag{TC9}
$$

Then, with all repeated labels and external collisions retained,

$$
\operatorname{Cov}(P_w,\Phi_a(f)\Phi_a(g))
=\sum_xw(ax)[\mathcal H_a(ax)+a^2\mathcal K_a(ax)]
+O(M^2a^7/b_a^2).
\tag{TC10}
$$

The remainder is $O(R^{-2})$ at variance normalization. The retained curvature is only bounded by $O(1)$ there; it has not been proved negligible. A relative-channel-independent connected profile cancels through second center order, but that does not cancel arbitrary relative-channel fusion.

An alternative exact identity retains the true vertex grid for the axial pairs and the common plaquette midpoint grid for each diagonal pair. Taylor expansion is then applied to the weight, with the same $O(R^{-2})$ residual. The quadratic correction splits into an even face-diagonal pair response and the actual offdiagonal plaquette shear response. This is a concrete route for the next estimate, not a stress-matching theorem. The constants are for fixed compact weights; expanding conformal annuli require additional uniform bounds.

### 2.5 Sources and concurrent work

The fixed-odd theorem was read in the frozen [local-odd projection note](https://github.com/ACACIA0047/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/local-odd-projection.md), together with the later [local-odd field projection](https://github.com/ACACIA0047/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/local-odd-field-projection.md) and its recorded exponential-moment refinement. The primary [Panis paper, Theorems 2.5 and 3.1](https://arxiv.org/html/2406.15243v2), was checked directly: the adopted dimension-three input is qualitative inner/outer current mixing and the direction-independent local current limit at criticality. The bounded parity insertions used here do not require a nonlocal connectivity extension or a higher-dimensional susceptibility theorem.

Session 7's [quartic-transfer note, QT9--QT15](https://github.com/ACACIA0047/ising-model-cache/blob/019237b81ace44cb09e2da689831736680094289/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/quartic-transfer.md) was also read. Only its convex comparison for associated symmetric signs is used as a proof route to the odd-observable exponential bound; no soft/hard universality conclusion is assumed.

During this batch, `main` advanced from `019237b81ace44cb09e2da689831736680094289` to `b83eb6c751a756325e393432cc83e0efe33dc5e1` through seven commits in sessions 1, 2, 3, 4, 5, 7, and 8. The commit comparison showed no session-9 changes. Those updates are preserved without adding unexamined mathematical premises. All changes in this batch remain in this unit.

The publication base then advanced to `ce8456ce4bb8b4bc4b5fe7cc8d3bf561c32e300c` through one session-6 commit. Its six changed files are preserved; its new even-response results are not assumed by this batch and are a source to inspect on the next continuation.

While the commit was being prepared, session 10 advanced `main` to `3b39cb87e927a6b3dc4da19363117d7bc59de365`. The comparison again showed only that other unit's files. Publication was rebased onto that head without changing the mathematical dependencies.

## 3. Second-batch response formulas retained

The following records the quantitative formulas established in the second batch. Its fixed-odd matching obligation is now paid in Section 2.1, and its source-center remainder is refined in Section 2.4. The even-core response is still open.

### 3.1 The retained linear innovation is identified

Let $m_u=\tanh(\beta_c\sum_{v\sim u}\sigma_v)$, $q_u=1-m_u^2$, and
$L_\alpha=\sum_iq_i^\alpha(\tau_{e_i}+\tau_{-e_i})/2$, using the fixed
traceless diagonal basis. The explicit even core and odd field are

$$
\begin{split}
D_x&=\sum_\alpha(L_\alpha m(x))^2+\frac16\sum_{u\sim x}q_u,\\
B&=-2qm-2\sum_\alpha[L_\alpha,q]L_\alpha m.
\end{split}
\tag{NS1}
$$

For a fixed $C_b^2$ cylinder $F$ of original Schwartz spin fields,
a smooth compact weight $w$, and the same-mesh one-bump variance
bound $M$, the new response formula is

$$
\boxed{
\operatorname{Cov}(P_w,F)
=\operatorname{Cov}(D_w,F)
+\sum_j\mu[F_j\Psi_a(B,wf_j)]
+O(a\sqrt M+b_a^2a^{-3}),
\quad \Psi_a(B,g)=b_a\sum_ug(au)B_u.}
\tag{NS2}
$$

The odd fields have uniformly bounded $L^2$ norms under $M$.
The difference between $B$ and the unreduced local field is
$2\sum_\alpha L_\alpha(qL_\alpha m)$, whose normalized smooth
sum is $O_{L^2}(a^2\sqrt M)$. The commutator in (NS1) is retained;
the microscopic $q$ cannot be treated as a smooth coefficient.
The exact Boolean contacts include overlapping field and score
supports. Averaging the two parity decompositions introduces no
claim of mutual orthogonality.

For the fixed power $b_a=c a^{3-\Delta}$, $1/2<\Delta<1$, the
error in (NS2) vanishes under $M<\infty$. There is also a weaker
deterministic error $O(|b_a|a^{-2}+b_a^2a^{-3})$ without $M$,
which vanishes at those powers; boundedness of the odd insertion
still requires the moment estimate.

More substantively, choose once a nonzero nonnegative bump $\rho$
and set $b_R=V_R^{-1/2}$, where
$V_R=\mu[(\sum_x\rho(x/R)\sigma_x)^2]$. Then $M=1$ for that
bump, and translated-box comparison controls every fixed compact
profile with the same normalization. The established original-model
critical lower bound gives $V_R\ge c_\rho R^4$. Consequently

$$
\boxed{\text{the error in (NS2) is }O(R^{-1})
\text{ on every sufficiently large real }R.}
\tag{NS3}
$$

This quantitative identity alone does not prove a fixed pure-power
normalization or operator matching. The third batch supplies the
fixed-odd matching by an inherited theorem, as recorded in Section 2.1.
The unknown scalar response is the explicit $D_w$ core.

### 3.2 Temperature and amplitude are separate concrete obligations

For
$E_w=\sum_{\{u,v\}}(w_u+w_v)\sigma_u\sigma_v/2$, put
$h_u^w=\sum_{v\sim u}(w_u+w_v)\sigma_v/2$ and
$C_{E,w}=\sum_um_uh_u^w/2$. A temperature coefficient $\kappa$
changes (NS2) to

$$
\begin{split}
\operatorname{Cov}(P_w+\kappa E_w,F)
={}&\operatorname{Cov}(D_w+\kappa C_{E,w},F)\\
&+\sum_j\mu\left[F_j\Psi_a\left(B+\frac\kappa2qH,wf_j\right)\right]
+O\left((1+|\kappa|)(a\sqrt M+b_a^2a^{-3})\right).
\end{split}
\tag{NS4}
$$

Thus bounded temperature compensation preserves the $O(R^{-1})$
variance-normalized error. A controlled scalar-core response and
matching the odd field to one common multiple of the original
spin field were distinct second-batch obligations. Section 2.1 now
pays the latter qualitatively. A first-order local observable change
cancels the displayed derivative term; it does not justify a finite
perturbation of the critical family or differentiation of a scaling
limit. No differentiability of a true critical surface is assumed.

### 3.3 The Wick term is paid; scalar fusion is not

The exact factorization $P_x=\sum_\alpha(L_\alpha\sigma(x))^2$
gives a lifted fourth-cumulant decomposition. The two cross-pair
products have two smooth differences on each leg, and obey

$$
|\mathsf W_a|\le C M^2 a^7/b_a^2.
\tag{NS5}
$$

This is $O(a^{1+2\Delta})$ at the target power under $M$.
At actual variance normalization, the established critical upper
bound gives $V_R\le C_\rho R^5$, hence $\mathsf W_R=O(R^{-2})$
without an exponent assumption. The hard-spin contact
$\kappa(\sigma_u,\sigma_u,\Phi(f),\Phi(g))
=-2\mu(\sigma_u\Phi(f))\mu(\sigma_u\Phi(g))$ must be kept.
Reducing $\sigma_u^2=1$ before defining the Wick split moves an
explicit term between its Wick and connected parts; only their
sum is invariant.

With its own $O(M^2a^5/b_a^2)$ source-center error, the connected
response has common-center relative radii $0,a,a/\sqrt2$. A radial
component contributes $R(0)+R(a)-2R(a/\sqrt2)$: constants and
quadratics cancel, arbitrary scalar fusion does not. That
recentering error vanishes under target-power M0, but the
unconditional variance-normalized infrared bound gives only
$O(1)$ for it. Section 2.4 now retains its quadratic center term
explicitly, leaving an $O(R^{-2})$ residual at variance normalization.
The exact lifted decomposition also remains valid. An independent-spin example in the note
also shows why a small lifted Wick term cannot prove scalar
irrelevance or non-Gaussianity of a smooth-field limit.

### 3.4 One-step filters already defeat the blanket ratio

In the explicit positive-transfer channel
$d\mu_\alpha(\lambda)=\alpha(1-\lambda)^{\alpha-1}d\lambda$,
take $P_R(\lambda)=1-R(1-\lambda)/(\alpha+1)$. At $\alpha=5$,

$$
\frac{Q_1(2R)}{Q_1(R)}\to\frac1{32},\qquad
\frac{Q_{P_R}(2R)}{Q_{P_R}(R)}\to\frac9{128}>\frac1{16}.
\tag{NS6}
$$

The filter uses one translate and only linearly growing signed
coefficients. The note solves the fixed-degree optimization by a
finite gamma-moment matrix; its maxima tend to one with degree.
A diagonal construction therefore defeats every nontrivial
uniform ratio bound under any unbounded degree allowance, however
slowly it grows.

Two positive restrictions survive. A uniformly bounded-degree
family whose full normalized separated profile is a pure power
$r^{-\beta}$ must have $\beta=\alpha+2k$, $k\ge0$; it cannot lower
the homogeneous exponent. Separately, a unit-norm degree-$N$
filter obeys
$Q_P(R)\le C_\alpha((N+1)^2/R)^\alpha$ for $\alpha\ge1$.
Thus $N=o(\sqrt R)$ forces its separated amplitude to zero but
does not preserve its ratio. These are abstract representation
results, not a construction or exclusion of an Ising virial.

### 3.5 Sources synchronized in the second batch

The actual variance normalization and original-model four-point
bound were read in parallel session 3's
[field interface](https://github.com/ACACIA0047/ising-model-cache/blob/56d8b6748f6528c962bb6f63b45124b61c485f04/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md).
Its positive non-Gaussian amplitude remains unproved and is not
assumed here. The primary Duminil-Copin--Panis source was read
directly for its free-state convention and the established
[critical upper/lower bounds (1.6)--(1.7)](https://arxiv.org/html/2404.05700v2#S1.E6).
Only these stated bounds, not an exponent-existence assertion,
are used in (NS3) and (NS5).

The session-1 Gaussian/reveal comparison was read at the starting
snapshot as context; none of its posterior comparison theorems
is a premise of the scalar or transfer proofs. During integration
`main` advanced through session-8, session-10 and session-7 work to
`bd2d5fc05459b567c170fc01b952ba95698f5e70`. The session-7 and
session-8 status introductions were read; their soft-sign transfer
and boundary-coordinate results are not silently used as an
operator-matching theorem here. Changes remain confined to this
unit.

The publication base subsequently advanced to
`b5775d1ec486153a2fba37a7ec23cbb7b6e922b5` through session-6 work.
The commit comparison showed only that other unit's files; they
were preserved without adding new mathematical dependencies.

## 4. First-batch results retained: microscopic nonclosure

### 4.1 An exact obstruction to nearest-neighbor compensation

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

### 4.2 A constructive subtraction, with a paid response error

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

The second batch advanced this first-batch boundary: it identified the linear innovation and controlled its collision errors. The third batch applies inherited fixed-odd matching to (NS2)--(NS4), leaving the explicit even-core response as the remaining scalar obligation.

### 4.3 Adding the parallel hardening scalar still leaves a second channel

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

## 5. First-batch improvement flux and contacts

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

## 6. First-batch criterion for controlled virial mixing

The prior route seeks a uniform separated-channel contraction below \(1/16\), which would exclude a dimension-two scaling channel when the actual virial approximation and scaling hypotheses are supplied. The first batch made the operator-mixing uniformity requirement concrete; Section 3.4 above sharpens the support-only obstruction without invalidating this controlled criterion.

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

## 7. Inherited results retained, without changing their scope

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

## 8. Concrete continuation and remaining limits

1. **Estimate the explicit even core.** Use (TC3) with the same normalization and declared source class. Determine whether one common bounded temperature coefficient controls $D_w+\kappa C_{E,w}$ with the required source derivatives and contacts. The fixed odd insertion already matches one common spin amplitude; this no longer needs to be posed as an unresolved qualitative assumption. Quantifying its matching modulus is a distinct optional refinement. The quadratic noise, linear innovation, derivative remainder and contact errors also need not be rederived. The two parity choices are not asserted to commute or to be jointly orthogonal.

2. **Control the retained relative-channel and center-curvature responses.** Start from (TC10) or the exact vertex/plaquette midpoint formula. The $O(R^{-2})$ remainder is paid, while the quadratic center correction and even pair response remain. A shear/stress estimate must use the actual plaquette anchoring, with uniform bounds for any expanding family of weights. Smallness of the lifted Wick term or of a relative-channel-independent profile does not establish scalar irrelevance.

3. **Obtain an actual stress insertion with its contact normalization.** For the same lattice tensor and field normalization, construct the two-spin mixed insertion as a distribution, retain the collision region, and prove a vanishing bound for its explicit translation-Ward residual against compact smooth configuration tests. The source counterterm must be recorded on both sides of the identity. A separated divergence identity or a global translation formula is insufficient.

4. **Pay the remaining signed stress amplitude.** The original-source SF16 route asks for an actual selected-source stress quantity $\mathcal L_{a,R,K(a)}$ satisfying $\limsup_{a\to0}\mathcal L_{a,R,K(a)}\le C R^\kappa$, with $\kappa<2\Delta$, for every sufficiently large fixed radius. Preserve $\lim_{R\to\infty}\limsup_{a\to0}$, all source derivatives, the full recentered profile, and uniform-family quantifiers where required. This batch supplies no such bound.

5. **Use a controlled operator space for virial exclusion.** A finite contraction certificate must be accompanied by coefficient/mixing control such as (S14)--(S16) and approximation in the same actual OS norm. Even bounded microscopic support does not preserve a blanket ratio; a full homogeneous limit can restore a conclusion only within a justified representation such as the bounded-degree theorem. Neither that representation nor coefficient control for every admissible Ising approximant has been proved. A CFT unitarity bound does not replace these inputs.

6. **Keep improvement contacts and flux linked.** If a scalar improvement is used, track (S9)--(S11). For a bulk trace with noncompact Laplacian, retain the complete compact-cutoff identity until the required limit is justified. Cancelling an exterior charge alone cannot establish conformal covariance.

The current limit is mathematical, not a missing routine repository operation: the actual model still lacks the required uniform mixed stress/trace estimates and virial-sector control. Fixed pure-power normalization, nonzero full-mesh convergence, all mixed moments, the complete OS requirements, non-Gaussianity and all-order conformal covariance remain separate parts of the joint target. The new finite-model obstruction concerns a probe/counterterm class, so it is **not** a strict negative answer to the original problem.

On resumption, reread [ENTRY.md](../ENTRY.md) in full, then this status and the relevant working note. Check the current repository for new parallel-unit results before choosing the next estimate. Do not repeat the already completed finite-Hessian, local-score, or finite-Mobius derivations without a concrete new reason.
