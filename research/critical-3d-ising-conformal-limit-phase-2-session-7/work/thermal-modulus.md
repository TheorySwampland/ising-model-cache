# Two-point thermal moduli and source couplings

Date: 2026-10-29 (UTC), fourth exploration batch. Status: new author derivations, not independently reviewed or formally certified. This note develops exact couplings from the previous FK comparison. It does not assert a three-dimensional thermal exponent. The separate critical boundary argument is developed in [homogeneous-hardening-window.md](homogeneous-hardening-window.md); its reflected-screen estimates are not inputs to the results below.

The main results are a quadratic-size replacement for the earlier Fourier bound on local sign total variation, a Hilbert-valued source coupling controlled by a two-point variance increment, and a version of that coupling which passes through Griffiths–Simon approximations. A finite-volume wired/free certificate makes the remaining thermal quantity concrete. None of these constructions sums the \(2^{|\Lambda|}\) Fourier coefficients of a local sign law.

## 1. Definitions and the common comparison interval

Write \(\mu_I=\mu_{\beta_I}^{\mathrm f}\) for critical Ising on \(\mathbb Z^3\), and \(\mu_g\) for the homogeneous free soft state at its own critical parameter \(\beta_c(g)\). Let \(s_x=\operatorname{sign}\phi_x\). The critical FK comparison in [critical-boundary-comparison.md](critical-boundary-comparison.md), BC1–BC4, supplies fixed constants \(C_0,g_0\) such that the finite-volume soft FK measure and the finite-volume Ising FK measure at \(\beta_I\) both lie between the Ising FK measures at

\[
 \beta_- =\beta_I-t_g,\qquad
 \beta_+ =\beta_I+t_g,\qquad
 t_g=C_0/g,\qquad g\ge g_0.
 \tag{TM1}
\]

Enlarge \(g_0\) so that \(t_g<\beta_I/2\). The same \(C_0\) works for every source order and every finite observation set. Indeed, BC1 uses order-independent coupling shifts \(\beta_c(g)e^{\pm C/g}\), and BC4 places both shifts inside TM1 after enlarging \(C_0\). All finite graphs here have free boundary unless stated otherwise.

For \(0<t<\beta_I\), define infinite-volume free Ising correlations and their nonnegative thermal increments by

\[
 G_\beta(x,y)=\mathbb E_{\mu_\beta^{\mathrm f}}\sigma_x\sigma_y,
 \qquad
 \Delta_tG(x,y)=G_{\beta_I+t}(x,y)-G_{\beta_I-t}(x,y)\ge0.
 \tag{TM2}
\]

For a finite set \(\Lambda\) and nonnegative finitely supported weights \(w\), put

\[
 \mathcal T_\Lambda(t)=\sum_{\{x,y\}\subset\Lambda}\Delta_tG(x,y),
 \quad
 V_\beta(w)=\sum_{x,y}w_xw_yG_\beta(x,y),
 \quad
 \Delta_tV(w)=V_{\beta_I+t}(w)-V_{\beta_I-t}(w).
 \tag{TM3}
\]

The first sum is over unordered distinct pairs. Diagonal terms in the variance increment vanish. These definitions make sense above criticality: the source has finite support and the chosen state remains the free state. No finite infinite-volume susceptibility is assumed.

## 2. A quadratic local sign modulus

**Theorem TM-L.** For every finite \(\Lambda\), and the same constants as in TM1,

\[
 \boxed{
 \left\|(s|_\Lambda)_*\mu_g-(\sigma|_\Lambda)_*\mu_I\right\|_{\rm TV}
 \le \min\{1,\mathcal T_\Lambda(t_g)\}.}
 \tag{TM4}
\]

For every finite source set \(A\), there is also the individual even-source bound

\[
 \left|\mathbb E_{\mu_g}\prod_{x\in A}s_x
             -\mathbb E_{\mu_I}\prod_{x\in A}\sigma_x\right|
 \le\min\{1,\mathcal T_A(t_g)\}.
 \tag{TM5}
\]

For odd \(|A|\), the left side is zero. Repeated sources reduce to their odd-multiplicity set before applying TM5.

### 2.1 A four-way edge coupling

Work first in one finite ambient free box. Couple four single-edge heatbath chains, using the same selected edge and the same uniform random variable at each update: Ising at \(\beta_-\), soft at \(\beta_c(g)\), Ising at \(\beta_I\), and Ising at \(\beta_+\). Initialize all edges closed. The outside-record conditional probabilities from BC23–BC29, together with ordinary FK-Ising monotonicity, preserve

\[
 \omega_-\le\omega_g\le\omega_+,
 \qquad
 \omega_-\le\omega_0\le\omega_+.
 \tag{TM6}
\]

No ordering between \(\omega_g\) and \(\omega_0\) is required. No attractiveness theorem for the soft edge measure is used: its conditional kernel is bounded by the attractive Ising kernels at its own outside record. A stationary subsequential limit of this finite joint chain has the required four marginals and preserves TM6.

Let \(P_-,P_g,P_0,P_+\) be the partitions of \(\Lambda\) induced by connectivity in the four full ambient edge configurations. Then
\(P_-\preceq P_g,P_0\preceq P_+\), where \(\preceq\) means refinement. If \(P_-=P_+\), the two middle partitions coincide. On this event give their common blocks identical independent symmetric signs. On its complement choose any coupling of their block colors with the correct independent symmetric marginals. Colors on clusters missing \(\Lambda\) can be supplied independently. This construction preserves both sign laws because, given an FK record, its cluster colors are independent fair signs; the soft amplitudes do not change this conditional coloring law.

If \(P_-\ne P_+\), some distinct \(x,y\in\Lambda\) are connected above and disconnected below. Therefore

\[
 \begin{split}
 \mathbb P(s|_\Lambda\ne\sigma|_\Lambda)
 &\le\mathbb P(P_-\ne P_+)\\
 &\le\sum_{\{x,y\}\subset\Lambda}
       \big[\mathbb P(x\leftrightarrow y\text{ in }\omega_+)
            -\mathbb P(x\leftrightarrow y\text{ in }\omega_-)\big].
 \end{split}
 \tag{TM7}
\]

Edwards–Sokal identifies each connectivity probability with the corresponding Ising two-point function. This proves the finite-volume version of TM4. Let the ambient free box increase. Only finite sign laws and two-point spin correlations are passed to limits; there is no assumption that an infinite-connectivity event is continuous under local edge convergence. This proves TM4 for the prescribed free states, or along any chosen soft free-box subsequence.

For TM5, conditional expectation of the sign monomial is the indicator that every FK component contains an even number of sources in \(A\). This event is increasing under merging components. Both middle probabilities lie between the extreme probabilities, and the difference of the two extreme indicators vanishes whenever their induced partitions on \(A\) agree. The same union bound proves TM5, without an extra factor of two.

### 2.2 Consequence for the earlier diagonal band

In the notation of [infinite-volume-diagonal.md](infinite-volume-diagonal.md), TM4 replaces ID15d by

\[
 d_g(L)\le\min\{1,\mathcal T_{\Lambda_L}(C_0/g)\}.
 \tag{TM8}
\]

The number of correlation increments is \({|\Lambda_L|\choose2}\), in place of a sum over all subsets. For fixed \(\Lambda\), \(\mathcal T_\Lambda(t)\to0\) by critical uniqueness and local Gibbs compactness, exactly as in ID15a–ID15d. Thus a sufficient threshold for ID17 can be obtained from the two-point condition \(\mathcal T_{\Lambda_{L_n}}(C_0/T_n)\le\delta_n\). A rate as \(L_n\) grows is still needed to make that particular threshold construction explicit.

## 3. A source coupling controlled by a variance increment

### 3.1 The deterministic partition lemma

For a partition \(P\) of a finite set, let \(C_P(x,y)\) be the indicator that \(x,y\) belong to the same block. Give each block one independent symmetric sign, constant on that block.

**Theorem TM-C — maximal-block coloring.** Suppose \(P\preceq Q\), fix \(w_x\ge0\), and let \(h_x\) be vectors in any real Hilbert space \(\mathcal H\), with \(\|h_x\|\le w_x\). There is a coupling of the two block colorings, depending on \(P,Q,w\), such that

\[
 \boxed{
 \mathbb E\left\|\sum_xh_x(s_x^Q-s_x^P)\right\|_{\mathcal H}^2
 \le w^T(C_Q-C_P)w.}
 \tag{TM9}
\]

The same coupling works simultaneously for every family \((h_x)\) satisfying the displayed envelope bound. The constant is exactly one and is independent of the graph, partition sizes, or Hilbert-space dimension.

**Proof.** In a block \(C\) of \(Q\), enumerate its \(P\)-blocks \(B_i\), and set

\[
 a_i=\sum_{x\in B_i}w_x,\qquad
 b_i=\sum_{x\in B_i}h_x,\qquad
 A=\sum_i a_i.
 \tag{TM10}
\]

Choose an index \(*\) maximizing \(a_i\), with a deterministic rule for ties. Give the coarse block and this fine block a common fair sign \(\eta\). Give all other fine blocks independent fair signs \(\epsilon_i\), independent of \(\eta\). Repeat independently in distinct coarse blocks. Every fine color is still independent and fair, as are all coarse colors.

The source difference on \(C\) is
\(D_C=\eta\sum_{i\ne *}b_i-\sum_{i\ne *}\epsilon_i b_i\). Hence

\[
 \begin{split}
 \mathbb E\|D_C\|^2
 &=\left\|\sum_{i\ne *}b_i\right\|^2+\sum_{i\ne *}\|b_i\|^2\\
 &\le(A-a_*)^2+\sum_{i\ne *}a_i^2\\
 &\le A^2-\sum_i a_i^2.
 \end{split}
 \tag{TM11}
\]

The last inequality is equivalent to \(\sum_i a_i^2\le Aa_*\), which follows from maximality. Distinct \(D_C\) are independent and centered, so their Hilbert second moments add. Summing the last line is precisely \(w^T(C_Q-C_P)w\). This proves TM9.

### 3.2 Ordered spin models and Griffiths–Simon passage

For two zero-field ferromagnetic Ising models with ordered coupling matrices, monotone FK coupling and TM9 give a coupling of their full finite spin configurations such that

\[
 \mathbb E\left\|\sum_xh_x(\sigma_x^+-\sigma_x^-)\right\|^2
 \le\sum_{x,y}w_xw_y\big[G^+(x,y)-G^-(x,y)\big].
 \tag{TM12}
\]

This statement needs neither a bound on maximum degree nor a lower bound on edge strengths.

**Theorem TM-GS.** The same assertion holds for two ordered finite-volume zero-field models with a common symmetric Griffiths–Simon single-site law, whenever the usual finite-graph block-spin approximation converges in second moments for both models. In particular, it applies to free-volume/domain comparisons for the quartic one-site laws used in this unit, with the finite-graph Griffiths–Simon approximation as the stated input.

To prove the passage, write an approximating block spin as
\(X_x^{(n)}=a_n\sum_{j=1}^{N_n}\sigma_{xj}\), with \(a_n>0\). Use weights \(a_nw_x\) and Hilbert vectors \(a_nh_x\) on each clone. The common intra-block couplings are the same in both models, and ordering of physical pair couplings gives ordering of clone pair couplings. Applying TM12 to the clone system yields

\[
 \mathbb E\left\|\sum_xh_x(X_x^{(n),+}-X_x^{(n),-})\right\|^2
 \le\operatorname{Var}\!\left(\sum_xw_xX_x^{(n),+}\right)
       -\operatorname{Var}\!\left(\sum_xw_xX_x^{(n),-}\right).
 \tag{TM13}
\]

The right side is already a physical block-spin variance difference: no sum of absolute clone weights appears. The two finite-dimensional marginals converge, so their joint couplings are tight. Choose a joint subsequential limit. The continuous nonnegative quadratic cost is lower semicontinuous, and Portmanteau bounds its limiting expectation by the limit of the right side, which exists by second-moment convergence. This proves TM12 for the limiting real spins. The coupling can be chosen on the full finite configuration vectors; it therefore works for every bounded-envelope Hilbert source as in TM9.

For a domain \(D\) inside a larger finite domain \(H\), take the lower model to have all edges touching \(H\setminus D\) deleted and use sources supported in \(D\). Its restriction to \(D\) is exactly the free model on \(D\). If the increasing-domain free states and their finite-source second moments converge, another joint compactness argument gives

\[
 \boxed{
 \mathbb E\left\|\sum_{x\in D}h_x(\phi_x^{\infty}-\phi_x^D)\right\|^2
 \le V_\infty(w)-V_D(w).}
 \tag{TM14}
\]

This is a coupling consequence of a variance-capture estimate, whatever method proves that estimate. No current representation for the limiting real-spin model has been assumed.

There is a useful higher-moment upgrade. Suppose the two models have nonnegative even monomials and the GHS source inequality inherited from the ferromagnetic Ising/Griffiths–Simon approximation. Expanding the Hilbert norm and bounding each Gram factor by \(w_xw_y\) gives, for integers \(m\ge1\),

\[
 \mathbb E\left\|\sum_xh_x\phi_x^{\pm}\right\|^{2m}
 \le\mathbb E\left(\sum_xw_x\phi_x^{\pm}\right)^{2m}
 \le2^{m+1}m!\,V_\pm(w)^m.
 \tag{TM15}
\]

For completeness, GHS along a nonnegative source implies \(\mathbb E e^{uS_w}\le e^{u^2V(w)/2}\), as derived again in Section 4. Chernoff and symmetry give \(\mathbb P(|S_w|>r)\le2e^{-r^2/(2V(w))}\). Integration of this tail gives the explicit last constant in TM15. Passing a finite-graph Griffiths–Simon approximation preserves the fixed moments and their bounds. Thus no coefficientwise inference from an inequality of moment-generating functions is needed.

Let \(\delta=[V_+(w)-V_-(w)]/V_+(w)\in[0,1]\). TM12, TM15, and interpolation between \(L^2\) and \(L^{2p}\) show, for real \(p\ge2\),

\[
 \left\|\sum_xh_x(\phi_x^+-\phi_x^-)\right\|_{L^p(\mathcal H)}
 \le C_p\sqrt{V_+(w)}\,\delta^{1/[2(p-1)]}.
 \tag{TM16}
\]

For \(1\le p\le2\), the bound is \(\sqrt{V_+(w)\delta}\). For noninteger exponents use a larger even moment in TM15; the displayed interpolation bound follows by the same Gaussian moment estimates for real orders. In particular every superalgebraic normalized second-moment coupling error stays superalgebraic at each fixed finite \(p\).

A sharper form, which can be useful for field couplings, is

\[
 \boxed{
 \left\|\sum_xh_x(\phi_x^+-\phi_x^-)\right\|_{L^p(\mathcal H)}
 \le C_p\sqrt{V_+(w)}\,
       \delta^{1/p}\bigl(1+\log(1/\delta)\bigr)^{1/2-1/p},
 \qquad p\ge2.}
 \tag{TM16a}
\]

Interpret the right side as zero at \(\delta=0\). Here is a direct proof. If \(Z_\pm=\sum_xh_x\phi_x^\pm\), TM15 implies
\(\mathbb E\exp[c\|Z_\pm\|^2/V_+(w)]\le1+4c/(1-2c)\) for \(0<c<1/2\). Since \(\|Z_+-Z_-\|^2\le2(\|Z_+\|^2+\|Z_-\|^2)\), Cauchy–Schwarz gives a universal sub-Gaussian tail for \(U=\|Z_+-Z_-\|/\sqrt{V_+(w)}\), under the coupling already constructed. Also \(\mathbb E U^2\le\delta\). In the tail integral \(\mathbb E U^p=p\int_0^\infty r^{p-1}\mathbb P(U>r)dr\), use \(\min(1,\delta/r^2)\) up to \(r\) of order \(\sqrt{1+\log(1/\delta)}\), and the sub-Gaussian tail thereafter. For \(p>2\) the result is \(C_p\delta(1+\log(1/\delta))^{p/2-1}\); for \(p=2\) it is the original second-moment bound. This proves TM16a without any clone-weight factor.

The Hilbert-valued source assertion also extends to countable sources with \(\sum_xw_x<\infty\), when the one-site second moments are uniformly bounded and the relevant covariance sums converge. Truncate the source; Minkowski bounds the omitted Hilbert sum in \(L^2\) by a constant times \(\sum_{x\text{ omitted}}w_x\). Extend the local couplings with their original conditional marginals. The induced Hilbert-valued pair laws have fixed tight marginals, so a joint limit and Portmanteau give the full-source inequality. The same tail argument and TM15 handle fixed higher moments when their uniform bounds hold. This extension applies to weighted atomic distribution sources in the Hilbert space \(\mathcal E\) of ID3 whenever its displayed covariance sum is finite.

## 4. Infinite-volume thermal variance controls sign sources and physical moments

### 4.1 Coupling the two middle sign models

Return to the four-way coupling TM6. For a fixed envelope \(w\), use common colors on the upper partition \(P_+\). Apply the maximal-block rule separately to its refinements \(P_g\) and \(P_0\), using additional independent colors for their other blocks. Each middle model has the correct coloring law. Minkowski and TM9 yield

\[
 \begin{split}
 \left\|\sum_xh_x(s_x-\sigma_x)\right\|_{L^2(\mathcal H)}
 &\le\sqrt{V_+(w)-V_g^{\rm sign}(w)}
       +\sqrt{V_+(w)-V_0(w)}\\
 &\le2\sqrt{\Delta_{t_g}V(w)}.
 \end{split}
 \tag{TM17}
\]

First prove this in a finite ambient box, then pass the finite sign marginals and correlations to limits, as in Section 2. Here \(V_g^{\rm sign}\) is the variance of the soft sign source, not the physical soft variance. The last inequality uses the FK pair ordering. A single coupling works for any finite list of sources dominated by the same \(w\), and also for Hilbert vectors with that envelope. It is source-envelope dependent; TM17 does not claim a uniform coupling of all unweighted infinite-volume spins.

A direct physical-source consequence, using the established uniform one-site radial bound, is

\[
 \left\|\sum_xh_x(\phi_x-\sigma_x)\right\|_{L^2(\mathcal H)}
 \le Cg^{-1/2}\|w\|_1+2\sqrt{\Delta_{t_g}V(w)}.
 \tag{TM18}
\]

The soft amplitudes can be sampled with their original conditional law given the coupled sign record; this preserves the soft marginal. The first term follows from Minkowski and \(\||\phi_x|-1\|_2\le Cg^{-1/2}\). For positive moments the next argument avoids that \(\ell^1\) loss altogether.

### 4.2 A variance-only sufficient condition for all fixed moments

For nonzero \(w\ge0\), let

\[
 V_0=V_{\beta_I}(w),\qquad
 \varepsilon_g(w)=\frac{\Delta_{t_g}V(w)}{V_0},\qquad
 X_0=V_0^{-1/2}\sum_xw_x\sigma_x,\qquad
 Y_g=V_0^{-1/2}\sum_xw_x\phi_x.
 \tag{TM19}
\]

**Theorem TM-M.** For every fixed even integer \(k\ge2\), there are finite \(C_k,g_k\), independent of the support and locations of \(w\), such that, if \(g\ge g_k\) and \(\varepsilon_g(w)\le1\),

\[
 \boxed{
 \left|\mathbb E Y_g^k-\mathbb E X_0^k\right|
 \le C_k\left(\sqrt{\varepsilon_g(w)}+g^{-1}\right).}
 \tag{TM20}
\]

For \(k=2\), the stronger right side \(C(\varepsilon_g(w)+g^{-1})\) holds. Odd moments vanish. Thus \(\varepsilon_g(w)\to0\) and \(g\to\infty\) suffice for every fixed normalized physical moment and the Binder ratio to agree, in the exact homogeneous infinite-volume critical states. This condition involves a finite-source thermal variance, not the infinite susceptibility.

**Proof.** Let \(X_\pm\) be the two Ising endpoint sources, also normalized by \(V_0^{1/2}\). An ordered version of TM12 gives

\[
 \|X_\pm-X_0\|_2\le\sqrt{\varepsilon_g(w)}.
 \tag{TM21}
\]

The zero-field GHS bound gives \(\mathbb E e^{uX_\pm}\le\exp(u^2V_\pm(w)/(2V_0))\). One way to see the bound is to apply GHS along the nonnegative source \(uw\): the second derivative of its log moment-generating function is at most its value at zero. Symmetry handles negative \(u\). Passing finite boxes to limits is harmless for the finite Ising source. Since \(V_+(w)/V_0\le1+\varepsilon_g(w)\le2\), all fixed moments of \(X_\pm,X_0\) are uniformly bounded. The elementary inequality

\[
 |x^k-y^k|\le k|x-y|(|x|+|y|)^{k-1}
 \tag{TM22}
\]

and Cauchy–Schwarz therefore bound \(|\mathbb E X_\pm^k-\mathbb E X_0^k|\) by \(C_k\sqrt{\varepsilon_g(w)}\).

The physical monomial sandwich BC3 sums with nonnegative coefficients over the expansion of the positive block source. Enlarging its comparison couplings to TM1 gives

\[
 e^{-C_k/g}\mathbb E X_-^k
 \le\mathbb E Y_g^k
 \le e^{C_k/g}\mathbb E X_+^k.
 \tag{TM23}
\]

Repeated sites in the expansion are allowed by BC3. Combining the last two displays proves TM20. For \(k=2\), use directly \(|V_\pm(w)/V_0-1|\le\varepsilon_g(w)\) in TM23.

The same rate, with constants depending on the fixed total degree, holds for mixed moments of any fixed list of real sources \(v^{(j)}\) satisfying \(|v_x^{(j)}|\le w_x\), all normalized by \(V_0^{1/2}\). To verify this, split each source into its positive and negative parts. Polarize a product of positive source sums by

\[
 k!\prod_{j=1}^k Z_j
 =\sum_{S\subseteq\{1,\ldots,k\}}(-1)^{k-|S|}
                  \left(\sum_{j\in S}Z_j\right)^k.
 \tag{TM24}
\]

Every positive sum uses weights at most \(kw\); its thermal variance increment is at most \(k^2\Delta_{t_g}V(w)\), and its endpoint variance is at most \(k^2V_+(w)\). Repeat TM21–TM23 with the common normalization \(V_0\), then sum the finitely many polarization terms. This is a finite-list statement and does not presume a limiting field or fixed scaling exponent.

For example, with \(B(Z)=3-\mathbb E Z^4/(\mathbb E Z^2)^2\), the lower bound on \(\mathbb E Y_g^2\) following from TM23 makes the denominator bounded away from zero when \(\varepsilon_g(w)+g^{-1}\) is small. Then

\[
 |B(Y_g)-B(X_0)|\le C\left(\sqrt{\varepsilon_g(w)}+g^{-1}\right).
 \tag{TM25}
\]

No polynomial estimate for \(\varepsilon_g(w)\) is imported into this theorem. Its role is to isolate exactly which thermal two-point statement would suffice without boundary or volume factors.

## 5. Finite-volume certificates for the thermal modulus

Let \(D\) be any finite domain containing the source support. Let \(G_{D,\beta}^{\mathrm f}\) and \(G_{D,\beta}^{+}\) denote its free and plus-boundary two-point functions. Plus boundary fixes every exterior nearest neighbor to \(+1\); multiple boundary neighbors produce the corresponding nonnegative site field. Define the critical even-sector boundary gap

\[
 B_D(x,y)=G_{D,\beta_I}^{+}(x,y)-G_{D,\beta_I}^{\mathrm f}(x,y),
 \qquad
 B_D(w)=\sum_{x,y}w_xw_yB_D(x,y).
 \tag{TM26}
\]

These quantities are nonnegative. For even correlations, the plus-boundary representation is also the FK representation with its boundary cluster wired; whether that cluster is given a fixed or a fair common sign does not affect a two-point product.

**Theorem TM-F.** For \(x,y\in D\) and \(0<t<\beta_I\),

\[
 \boxed{
 \Delta_tG(x,y)
 \le G_{D,\beta_I+t}^{+}(x,y)
       -G_{D,\beta_I-t}^{\mathrm f}(x,y).}
 \tag{TM27}
\]

The right side is a finite-partition-function certificate. If \(M_D^{\mathrm f}\) is the number of internal nearest-neighbor edges and \(M_D^+\) additionally counts edges from \(D\) to its fixed exterior, then

\[
 \Delta_tG(x,y)\le B_D(x,y)+t(M_D^++M_D^{\mathrm f})
 \quad(x\ne y),
 \tag{TM28}
\]

and consequently

\[
 \boxed{
 \Delta_tV(w)
 \le B_D(w)+t(M_D^++M_D^{\mathrm f})\|w\|_1^2.}
 \tag{TM29}
\]

For local total variation this gives the explicit sufficient bound

\[
 \mathcal T_\Lambda(t)
 \le\sum_{\{x,y\}\subset\Lambda}B_D(x,y)
       +t(M_D^++M_D^{\mathrm f}){|\Lambda|\choose2}.
 \tag{TM30}
\]

**Proof.** Ferromagnetic domain and boundary monotonicity give
\(G_{D,\beta}^{\mathrm f}(x,y)\le G_\beta(x,y)\le G_{D,\beta}^{+}(x,y)\). One finite-graph proof of the upper inequality identifies all exterior vertices with a single ghost by sending added positive couplings to infinity. GKS increases the two-point function; conditional on the ghost sign the restriction to \(D\) has plus or minus boundary, whose even correlations agree. Take the ambient free limit. This proves TM27 at the two temperatures.

For either finite boundary prescription, differentiating with respect to \(\beta\) expresses a two-point derivative as a sum of covariances with its \(M_D\) energy terms. Each term is a product of two \(\pm1\) spins, or one \(\pm1\) spin for a fixed boundary edge. Its covariance with \(\sigma_x\sigma_y\) is nonnegative by GKS and at most one by Cauchy–Schwarz. Thus the finite derivative lies between zero and \(M_D\). Integrating each endpoint from \(\beta_I\) proves TM28. Sum with positive coefficients for TM29 and TM30. Diagonal thermal increments and diagonal boundary gaps are zero; retaining \(\|w\|_1^2\) only enlarges the bound.

In dimension three \(M_D^++M_D^{\mathrm f}\le12|D|\) is sufficient, and the exact edge counts can be retained. For a fixed source, critical uniqueness implies \(B_D(w)\to0\) as the boundary recedes. Hence

\[
 \Delta_tV(w)
 \le\inf_{D\supset\operatorname{supp}w}
       \big[B_D(w)+12t|D|\|w\|_1^2\big]
 \tag{TM31}
\]

is a deterministic finite-volume upper modulus which tends to zero for a fixed source. The infimum is over finite domains. No numerical evaluation of these finite partition functions, no algorithm for approximating \(\beta_I\), and no rate for the growing-support infimum is asserted here.

If, for a specified source class supported on scale \(R\), an estimate

\[
 \frac{B_{\Lambda_L}(w)}{V_0(w)}\le b(R,L)
 \tag{TM32}
\]

is supplied, then TM29 immediately gives the concrete sufficient criterion
\(b(R,L)+C L^3\|w\|_1^2/(gV_0(w))\to0\) for TM20. This explains both the usefulness and the limitation of a wired/free certificate: the critical boundary term must still be estimated on growing scales. The separate reflected-screen route can use a free/infinite variance-capture estimate instead, through TM14, without paying this crude finite-volume Lipschitz cost.

## 6. Reduction to one nearest-neighbor energy modulus

There is another exact reduction that may be useful when quantitative energy continuity becomes available. Fix \(0<t_0<\beta_I\), set \(\tau=\tanh(\beta_I-t_0)>0\), and let

\[
 e(\beta)=G_\beta(0,e_1),\qquad
 \Delta_te=e(\beta_I+t)-e(\beta_I-t),\qquad
 K_\ell=\sum_{j=0}^{\ell-1}\tau^{-j},\quad K_0=0.
 \tag{TM33}
\]

For \(0<t\le t_0\) and any \(x,y\),

\[
 \boxed{\Delta_tG(x,y)\le K_{|x-y|_1}\,\Delta_te.}
 \tag{TM34}
\]

To prove it, use the edge-removal covariance transport identity CQ19–CQ21 from [critical-shift-quantitative.md](critical-shift-quantitative.md). In a finite ambient box let \(H\) be the sum of all its edge energy monomials. Apply CQ21 with \(F=H\), which is permitted by linearity from its nonnegative monomial terms, along a nearest-neighbor path \(x=x_0,\ldots,x_\ell=y\). Throughout the temperature interval all path couplings are at least \(\beta_I-t_0\), so

\[
 \partial_\beta G_{\beta}(x,y)
 \le\sum_{i=0}^{\ell-1}\tau^{-i}
            \partial_\beta G_{\beta}(x_i,x_{i+1})
 \tag{TM35}
\]

in that finite box. Integrate before passing to infinite volume. The endpoint correlations converge, and lattice symmetries make every limiting nearest-neighbor increment equal to \(\Delta_te\). A shortest path proves TM34. This argument never differentiates an infinite-volume correlation at criticality.

For \(\Lambda\) of \(\ell^1\)-diameter \(R\), the consequences include

\[
 \mathcal T_\Lambda(t)\le {|\Lambda|\choose2}K_R\Delta_te,
 \qquad
 \Delta_tV(w)\le K_R\|w\|_1^2\Delta_te
 \quad(\operatorname{supp}w\subseteq\Lambda).
 \tag{TM36}
\]

Critical uniqueness guarantees \(\Delta_te\to0\). The path constant grows exponentially with \(R\), so TM36 is a reduction to a single local modulus, not a polynomial hardening estimate. Even a hypothetical bound \(\Delta_te\le Ct^\alpha\) would lose an exponential support factor through this particular transport argument. No such quantitative energy modulus is assumed.

## 7. What boundary information has, and has not, been supplied

The exact new mechanisms are TM7, TM9, and their consequences. They show that controlling every local sign atom is unnecessary for fixed sources: a two-point thermal variance is enough for sign coupling and physical all-moment transfer. TM14 also converts any ordered-model variance-capture theorem into a Hilbert-valued field coupling, with constants which survive a Griffiths–Simon limit.

A generic wired one-arm bound must not be silently supplied by the infrared bound. Van Engelenburg, Garban, Panis, and Severo [EGPS], after Theorem 1.12, explicitly state that obtaining a polynomial upper bound for the critical infinite-volume or wired finite-volume FK one-arm probability in dimension three remains open. The Tasaki bound recalled in their discussion after Theorem 1.1 has direction

\[
 \phi_{\Lambda_n,\beta_I}^{1}[0\leftrightarrow\partial\Lambda_n]
 \ge\sqrt{\phi_{\beta_I}[0\leftrightarrow2ne_1]}.
 \tag{TM37}
\]

It is a lower bound on the wired arm probability. An upper bound on the two-point function cannot be inserted into its right side to obtain an upper bound on the left. Thus this route does not justify a polynomial estimate for TM32. This limitation concerns a generic wired-arm mechanism; it does not rule out an even-sector reflection argument or the separate free/infinite boundary estimates used in [homogeneous-hardening-window.md](homogeneous-hardening-window.md).

For a simple conditional thermal target, suppose a source class has the actual Ising increment estimate

\[
 \Delta_tV(w)\le C t^\alpha\|w\|_1^2
 \quad\text{on its required support scales}.
 \tag{TM38}
\]

Then \(g^\alpha V_0(w)/\|w\|_1^2\to\infty\) suffices in TM20. Alternatively, a direct relative estimate \(\Delta_{C_0/g}V(w)/V_0(w)\to0\) suffices with no further volume loss. TM38 is a precisely stated additional hypothesis, not an input currently proved in this note.

The complete conformal-limit problem remains unresolved: no pure-power normalization, limiting field, non-Gaussian lower bound, or conformal symmetry follows from a comparison theorem alone. The value of the present reductions is that they retain the exact homogeneous infinite-volume critical states and isolate considerably smaller quantities than the previous local Fourier modulus.

## Sources and dependency scope

- **Local FK input:** [critical-boundary-comparison.md](critical-boundary-comparison.md), BC1–BC4, BC18–BC31. The uniform edge-record comparison, conditional independent cluster colors, fixed-order radial prefactors, and critical shift are the inputs to Sections 1, 2, and 4. They are not re-proved here.
- **Local source/continuity inputs:** [localized-response.md](localized-response.md), its GKS/GHS arguments; [critical-window.md](critical-window.md), its uniform radial bounds and critical uniqueness input; [infinite-volume-diagonal.md](infinite-volume-diagonal.md), ID3 and ID15a–ID17. Section 6 uses the exact covariance transport CQ19–CQ21 in [critical-shift-quantitative.md](critical-shift-quantitative.md).
- **[ES]** Robert G. Edwards and Alan D. Sokal, *Generalization of the Fortuin–Kasteleyn–Swendsen–Wang representation and Monte Carlo algorithm*, Physical Review D 38 (1988), 2009–2012, [publisher DOI](https://doi.org/10.1103/PhysRevD.38.2009). The required representation is also derived in the local BC note. The four-way coloring and maximal-block coupling above are explicit derivations.
- **[EGPS]** Diederik van Engelenburg, Christophe Garban, Romain Panis, and Franco Severo, *One-arm exponents of the high-dimensional Ising model*, [arXiv:2510.23423v2, primary HTML](https://arxiv.org/html/2510.23423v2), 16 December 2025. Used only for the precise boundary warning in Section 7: the Tasaki inequality in the discussion after Theorem 1.1 and the paragraph immediately following Theorem 1.12. Its high-dimensional exponent theorems are not imported into dimension three.
- **Griffiths–Simon scope:** TM-GS is proved from finite-graph block-spin approximation with second-moment convergence; it does not require approximation rates or bounded clone degree. The exact quartic approximation and the critical-boundary applications are documented separately in [homogeneous-hardening-window.md](homogeneous-hardening-window.md). For TM15–TM16a only nonnegative spin moments, the GHS source bound, and fixed-moment convergence of those approximants are needed.

All thermal-variance, local-TV, and finite-volume certificate assertions above are derived without a quantitative three-dimensional one-arm assumption. No independent audit or claim of literature priority is made.
