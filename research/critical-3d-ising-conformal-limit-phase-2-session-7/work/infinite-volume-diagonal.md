# An infinite-volume hardening band for all Schwartz sources

Date: 2026-10-28 (America/Los_Angeles), third exploration batch. Status: author derivation, not independently reviewed or formally certified. This is an existence theorem for a sufficiently fast hardening path. It gives no computable relation between hardening and physical scale, and constructs no infrared limit.

## 1. Statement: what the local theorem already permits

**Fourth-batch continuation.** [homogeneous-hardening-window.md](homogeneous-hardening-window.md), HW-A–HW-D, now gives the quantitative homogeneous infinite-volume window \(g(a)\gg a^{-2}\) at variance normalization and the explicit faster band \(g(a)\ge g_*\exp(10[\log(1/a)]^2)\) for this note's superalgebraic norm coupling without a target-variance premise. [thermal-modulus.md](thermal-modulus.md), TM4, also replaces the local Fourier sum in ID15d by a sum over two-point thermal increments. The qualitative construction below is retained as an independent consequence of local convergence.

Let \(\mu_I=\mu_{\beta_I}^{\mathrm f}\) be the exact critical Ising state from the problem. For every sufficiently large \(g\), let \(\mu_g\) be the infinite-volume free soft state at its own critical parameter \(\beta_c(g)\), or any choice of free-box limit with the same parameters. Use the established local critical hardening theorem and radial moments:

\[
 (\operatorname{sign}\phi)_*\mu_g\longrightarrow\mu_I
 \quad\hbox{on every finite set},\qquad
 \sup_x\||\phi_x|-1\|_{L^p(\mu_g)}\le C_pg^{-1/2}.
 \tag{ID1}
\]

These are the conclusions of [critical-window.md](critical-window.md) combined with critical-parameter convergence. The bounded-coupling requirement is satisfied eventually by that convergence. No new estimate of the local convergence rate is used.

Define the exact infinite-volume fields

\[
 \Phi_{a,g}=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}\phi_x\delta_{ax},
 \qquad
 \Phi_{a,I}=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}\sigma_x\delta_{ax}.
 \tag{ID2}
\]

Let \(w(z)=(1+|z|^2)^{-3}\) and use the fixed separable Hilbert space

\[
 \mathcal E=\{T\in\mathcal S'(\mathbb R^3):wT\in H^{-2}(\mathbb R^3)\},
 \qquad \|T\|_{\mathcal E}=\|wT\|_{H^{-2}}.
 \tag{ID3}
\]

**Diagonal hardening theorem.** There is a deterministic step function \(\Gamma(a)\to\infty\) as \(a\downarrow0\), independent of the test functions, the moment order, \(c>0\), and the trial exponent \(\Delta\in(1/2,1)\), with the following property. For every choice \(g(a)\ge\Gamma(a)\), the full infinite-volume configurations can be coupled, separately at each real mesh, so that for every \(1\le p<\infty\) and every \(M>0\),

\[
 \boxed{
 \|\Phi_{a,g(a)}-\Phi_{a,I}\|_{L^p(\mathcal E)}
      =o(a^M).}
 \tag{ID4}
\]

The constants may depend on \(p,M,c\). The estimates can be made uniform over the displayed bounded interval of \(\Delta\). The coupling need not be consistent across different meshes and no such consistency is required for distributional or moment comparison.

In particular, for every finite list \(f_1,\ldots,f_k\in\mathcal S\),

\[
 \mathbb E_{\mu_{g(a)}}\prod_{j=1}^k\Phi_{a,g(a)}(f_j)
 -\mathbb E_{\mu_I}\prod_{j=1}^k\Phi_{a,I}(f_j)
 \longrightarrow0.
 \tag{ID5}
\]

This does not require uniform target-scale moments in either model: the superalgebraic coupling error pays for the elementary polynomial growth bound for the individual fields. Neither side of ID5 is asserted to converge separately.

If either family in ID2 has a full or subsequential limit in law in \(\mathcal S'\), the other has the same limit along that mesh family. Thus a sufficiently fast infinite-volume hardening band exists. The open problem is to obtain an effective band that overlaps a proved soft critical infrared theorem.

## 2. A fixed Hilbert space containing all the lattice fields

Use the Fourier definition

\[
 \|U\|_{H^{-2}}^2
   =\int_{\mathbb R^3}(1+|\xi|^2)^{-2}
                         |\widehat U(\xi)|^2\,d\xi
 \tag{ID6}
\]

with any fixed unitary Fourier convention. Since the weight is integrable in dimension three,

\[
 \|\delta_z\|_{\mathcal E}=C_H w(z),\qquad
 C_H=\|\delta_0\|_{H^{-2}}<\infty.
 \tag{ID7}
\]

Multiplication by \(w\) identifies \(\mathcal E\) isometrically with \(H^{-2}\); its inverse multiplies by the polynomial \((1+|z|^2)^3\). Consequently \(\mathcal E\) is separable and complete and embeds continuously in the strong tempered-distribution topology. More explicitly,

\[
 |T(f)|\le \|T\|_{\mathcal E}\,
             \|(1+|\cdot|^2)^3f\|_{H^2}
             =:\|T\|_{\mathcal E}\,q(f).
 \tag{ID8}
\]

The seminorm \(q\) is continuous on Schwartz space and bounded on each of its bounded subsets, proving the strong-topology assertion directly.

For \(0<a\le1\), elementary lattice-cube estimates give

\[
 \sum_xw(ax)\le C a^{-3},\qquad
 \sum_{|x|_\infty>L}w(ax)
       \le C a^{-3}(aL)^{-3}\quad(aL\ge1).
 \tag{ID9}
\]

For example, on the cube of side \(a\) centered at \(ax\), \(w\) differs from \(w(ax)\) by a bounded factor independent of \(a,x\). Compare the sums with the integral of \((1+|z|^2)^{-3}\); outside radius comparable to \(aL\), that integral is bounded by \(C(aL)^{-3}\). Adjusting the constant covers the first shell.

Uniform one-site moments from ID1 and the earlier maximizing-site estimate show that each series in ID2 converges in \(L^p(\mathcal E)\), as well as almost surely absolutely in its weighted atomic norm. Indeed the expected sum of weighted absolute coefficients is finite. In particular

\[
 \|\Phi_{a,g}\|_{L^p(\mathcal E)}
       +\|\Phi_{a,I}\|_{L^p(\mathcal E)}
 \le C_{p,c}a^{-\Delta}.
 \tag{ID10}
\]

These bounds prove the needed measurability by limits of finite lattice sums. They are deliberately crude and do not imply tightness at the desired exponent.

## 3. Coupling a finite sign restriction while preserving both full states

For \(\Lambda_L=[-L,L]^3\cap\mathbb Z^3\), write

\[
 d_g(L)=
 \left\|(\operatorname{sign}\phi|_{\Lambda_L})_*\mu_g
                  -(\sigma|_{\Lambda_L})_*\mu_I\right\|_{\rm TV}.
 \tag{ID11}
\]

The finite space of sign records has finitely many atoms, so the local convergence in ID1 implies

\[
 d_g(L)\longrightarrow0\quad(g\to\infty)
 \quad\hbox{for each fixed finite }L.
 \tag{ID12}
\]

For completeness, the coupling can be constructed without changing the Gibbs-state prescriptions. If the two record laws have masses \(p_t,q_t\), assign common records with mass \(\min(p_t,q_t)\). The remaining masses have total \(d_g(L)\); couple those residual laws arbitrarily. Conditional on the resulting soft and Ising records, sample the respective full configurations using their original measures conditioned on the corresponding finite-record events. This conditioning is defined by ordinary restriction and normalization on each positive-probability atom. Zero-mass records are unused.

The resulting full-configuration marginals are exactly \(\mu_g,\mu_I\), and, with \(s=\operatorname{sign}\phi\),

\[
 \mathbb P(s|_{\Lambda_L}\ne\sigma|_{\Lambda_L})=d_g(L).
 \tag{ID13}
\]

There is no claim of a globally identical sign configuration, a monotone coupling, or a finite-volume approximation of either state.

Split \(\phi-\sigma=(\phi-s)+(s-\sigma)\). ID1, ID7, and Minkowski give

\[
 \left\|c\,a^{3-\Delta}\sum_x(\phi_x-s_x)\delta_{ax}
                                            \right\|_{L^p(\mathcal E)}
       \le C_{p,c}a^{-\Delta}g^{-1/2}.
 \tag{ID14}
\]

Inside \(\Lambda_L\), \(|s_x-\sigma_x|\) vanishes outside the single disagreement event in ID13 and is at most two on it. Outside it, the pointwise bound by two always applies. Therefore ID9 yields the full coupling estimate

\[
 \boxed{
 \|\Phi_{a,g}-\Phi_{a,I}\|_{L^p(\mathcal E)}
 \le C_{p,c}a^{-\Delta}
       \left(g^{-1/2}+d_g(L)^{1/p}+(aL)^{-3}\right),
 \qquad aL\ge1.}
 \tag{ID15}
\]

The only uncontrolled quantity is the actual local total-variation modulus \(d_g(L)\). Every other term is explicit. ID15 is valid in the prescribed infinite-volume states and does not invoke a boundary-screening theorem.

### 3.1 Reduction to a pure-Ising thermal modulus

The new sign FK comparison in [critical-boundary-comparison.md](critical-boundary-comparison.md), BC1–BC2 and its infinite-volume passage, gives a more specific upper bound for the unknown term in ID15. For a finite \(\Lambda\subset\mathbb Z^3\), put

\[
 m_A^I(\beta)=\mathbb E_{\mu_\beta^{\mathrm f}}
                      \prod_{x\in A}\sigma_x,\qquad
 D_\Lambda(t)=\frac12\sum_{A\subseteq\Lambda}
       \big[m_A^I(\beta_I+t)-m_A^I(\beta_I-t)\big],
 \quad 0<t<\beta_I.
 \tag{ID15a}
\]

GKS makes every summand nonnegative and \(D_\Lambda(t)\) nondecreasing in \(t\). Odd subsets and the empty subset contribute zero.

The FK coupling shifts use a constant independent of the source set \(A\). Together with the critical shift BC4, they imply that there are fixed \(C_0,g_0<\infty\) such that, for every finite \(A\), simultaneously, and every \(g\ge g_0\),

\[
 m_A^I(\beta_I-C_0/g)
 \le\mathbb E_{\mu_g}\prod_{x\in A}\operatorname{sign}\phi_x
 \le m_A^I(\beta_I+C_0/g).
 \tag{ID15b}
\]

Increase \(g_0\) so that \(C_0/g<\beta_I\). Indeed, the intermediate comparison couplings are \(\beta_c(g)e^{\pm C/g}\); BC4 places them within \(C_0/g\) of \(\beta_I\), after a fixed enlargement of the constant. GKS then enlarges the comparison interval to the one displayed. This uses sign correlations, so no order-dependent radial prefactor or higher-moment hardening threshold enters ID15b.

For a sign law \(P\) on \(\{-1,1\}^{\Lambda}\), Fourier inversion on this finite group reads

\[
 P(s)=2^{-|\Lambda|}\sum_{A\subseteq\Lambda}
       m_A(P)\prod_{x\in A}s_x.
 \tag{ID15c}
\]

Consequently, for any two such laws,
\(\|P-Q\|_{\mathrm{TV}}\le\tfrac12\sum_A|m_A(P)-m_A(Q)|\): take absolute values in ID15c and sum over all sign records. Both the soft sign moment in ID15b and \(m_A^I(\beta_I)\) lie in the same interval. Applying this estimate with \(\Lambda=\Lambda_L\) therefore gives

\[
 \boxed{d_g(L)\le\min\{1,D_{\Lambda_L}(C_0/g)\}.}
 \tag{ID15d}
\]

For each fixed finite \(\Lambda\), \(D_\Lambda(t)\to0\) as \(t\downarrow0\). To see the continuity being used, take any sequence \(\beta_j\to\beta_I\). Compactness of the Ising configuration space gives local subsequential limits of the free states. The finite-volume Gibbs kernels depend continuously on \(\beta\), so each limit is a Gibbs state at \(\beta_I\). Critical Ising uniqueness, the published input already used in [critical-window.md](critical-window.md), Theorem 6.1, identifies it with \(\mu_I\). Thus all fixed finite spin moments converge from both sides. Summing finitely many of them proves the assertion for \(D_\Lambda\).

This identifies a sufficient pure-Ising input for ID17: choose \(\eta_n>0\) with \(D_{\Lambda_{L_n}}(\eta_n)\le\delta_n\), then any threshold \(T_n\ge\max\{g_0,C_0/\eta_n\}\) works, by monotonicity in \(t\). There is still no estimate of \(\eta_n\) as \(\Lambda_{L_n}\) grows; the Fourier bound includes all \(2^{|\Lambda|}\) subsets. ID15d therefore refines the origin of the unknown modulus without producing a polynomial hardening band or changing the diagonal construction below.

## 4. One hardening band for all real meshes and all moments

For integer \(n\ge1\), set

\[
 I_n=(2^{-(n+1)},2^{-n}],\qquad
 L_n=\left\lceil 2^{n+1}e^{n^2}\right\rceil,\qquad
 \delta_n=e^{-n^2}.
 \tag{ID16}
\]

By ID12, there is a finite \(T_n\) such that

\[
 g\ge T_n\quad\Longrightarrow\quad d_g(L_n)\le\delta_n.
 \tag{ID17}
\]

This is a threshold valid for all \(g\ge T_n\), not merely a favorable subsequence. Its value is not estimated.

Choose recursively

\[
 G_n=\max\{G_{n-1},T_n,e^{4n^2},g_{\rm bounded}\},
 \qquad \Gamma(a)=G_n\quad(a\in I_n),
 \tag{ID18}
\]

where \(g_{\rm bounded}\) ensures the fixed bounded-coupling range used in ID1. Define \(\Gamma\) arbitrarily for larger meshes. For every \(g(a)\ge\Gamma(a)\), use the coupling in Section 3 with \(L=L_n\). Uniformly over \(a\in I_n\),

\[
 aL_n\ge e^{n^2},\quad
 a^{-\Delta}\le2^{n+1}\quad(0<\Delta<1),
\]
\[
 \|\Phi_{a,g(a)}-\Phi_{a,I}\|_{L^p(\mathcal E)}
 \le C_{p,c}2^{n+1}
       \left(e^{-2n^2}+e^{-n^2/p}+e^{-3n^2}\right).
 \tag{ID19}
\]

For each fixed \(p,M\), division by \(a^M\) multiplies the bound by at most \(2^{M(n+1)}\), so it still tends to zero. This proves ID4 uniformly throughout the dyadic intervals and hence on **all real** meshes. No interpolation theorem for a proposed scaling limit is being assumed.

The construction is independent of a particular test function, its derivatives, and the moment order. The same \(\Gamma\) works for the whole Schwartz test class and every fixed mixed moment. One may impose an additional prescribed lower growth requirement on \(g(a)\), because ID17 remains true whenever \(g\) is increased. There is no corresponding assertion that \(\Gamma\) fits under a given upper growth restriction.

## 5. Mixed moments and distributional transfer

For fixed Schwartz \(f_1,\ldots,f_k\), telescope the difference of the two products under the coupling. Hölder with exponent \(k\), ID8, ID10, and ID4 bound each summand by

\[
 C_{k,c,f_1,\ldots,f_k}\,
   \|\Phi_{a,g(a)}-\Phi_{a,I}\|_{L^k(\mathcal E)}
                         a^{-(k-1)\Delta}.
 \tag{ID20}
\]

Choose any \(M>(k-1)\Delta\) in ID4. The bound tends to zero, proving ID5. The argument proves comparison of moments even if the individual moments grow along the chosen mesh sequence.

For every fixed \(f\),

\[
 \left|\mathbb E e^{i\Phi_{a,g(a)}(f)}
             -\mathbb E e^{i\Phi_{a,I}(f)}\right|
 \le q(f)\,\|\Phi_{a,g(a)}-\Phi_{a,I}\|_{L^1(\mathcal E)}
 \longrightarrow0.
 \tag{ID21}
\]

If one family converges in law in \(\mathcal S'\), its characteristic functional converges to that of the limit, which is continuous at zero on Schwartz space. ID21 gives the same characteristic-functional limit for the other family. The Lévy continuity theorem for tempered random distributions, [BDW, Theorem 2.3 and Corollary 2.4], therefore gives convergence of the other family in the strong \(\mathcal S'\) sense. Apply this along any real-mesh sequence to cover the full limiting statement and all subsequences.

If either family also has convergence of every mixed moment to the moments of that limit, ID5 transfers that property. Equality of the limiting field law and moment functionals then transfers any established non-Gaussianity, OS properties, or conformal Schwinger-function identities. None of these limiting properties is proved to hold by the coupling itself.

## 6. Consequence for the route, and its precise limitation

There is now an exact infinite-volume **existence** bridge: a single sufficiently fast hardening band, with unchanged \(a,c,\Delta\) and the correct critical states on both sides, has vanishing field error and vanishing errors for all Schwartz mixed moments. It does not need an assumed scaling exponent or variance bound to establish the comparison.

This sharpens the previous statement that only a local critical law had been matched. It does not replace the quantitative finite-box work. The unknown thresholds \(T_n\) in ID17 can grow faster than every explicit scale proposed so far. In particular the theorem does not prove that a polynomial choice such as \(g=a^{-2-\varepsilon}\), or the susceptibility windows of [localized-response.md](localized-response.md), works for the homogeneous infinite-volume critical states.

More importantly, a fixed-\(g\) infrared theorem has no uniformity along this band. A theorem whose infrared validity demands \(g(a)\) grow slowly can be incompatible with an unquantified fast-hardening requirement. The elementary two-parameter example in [critical-window.md](critical-window.md), Section 8, already demonstrates that separate iterated limits do not settle this issue.

Thus the remaining constructive bridge must either estimate \(d_g(L)\) on useful growing \(L\), control the critical boundary response, or prove the soft infrared theorem uniformly for every sufficiently large \(g\) in a compatible band. No candidate infrared law, fixed pure-power amplitude, exponent, or positive fourth-defect lower bound is created here.

The normalization is deliberately the same fixed \(c\) on both sides. If a soft infrared construction uses \(g\)-dependent normalization constants, proving their convergence to a finite nonzero hard-spin constant remains an additional task.

## Sources and dependency scope

- [critical-window.md](critical-window.md), Lemmas 3.1 and 4.1, Theorem 6.1 and its critical specialization: the prior author derivations of radial moments and local-state hardening. [critical-temperature.md](critical-temperature.md) or its quantitative successors supplies critical-parameter convergence. These are the sole model-specific inputs.
- [BDW] Hermine Biermé, Olivier Durieu, and Yizao Wang, *Generalized random fields and Lévy's continuity theorem on the space of tempered distributions*, [arXiv:1706.09326v1](https://arxiv.org/pdf/1706.09326), Theorem 2.3 and Corollary 2.4; published in Communications on Stochastic Analysis 12 (2018), 427–445, [DOI](https://doi.org/10.31390/cosa.12.4.04). Used only to pass from characteristic-functional agreement with an existing limit to convergence in law in \(\mathcal S'\).

The weighted Hilbert norm, full-state coupling, common all-real-mesh thresholds, and superalgebraic moment comparison are derived above. No separate review round or claim of literature priority is made.
