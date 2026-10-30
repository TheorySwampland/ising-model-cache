# An explicit homogeneous infinite-volume hardening window

**Fourteenth-batch continuation.** [SCH](static-completion-hardening.md) gives a separate static bridge for every quadrature order and every completion critical state, with bulk cost \(C|\Lambda_L|/g\), a common per-site coupling and an explicit original-Ising boundary modulus. Its cheaper field-law and all-fixed-moment band is distinct from its stronger Gaussian/entire-source band; a quasipolynomial hardness formula requires the stated additional boundary-decay hypothesis. The efficient \(a^2g\to\infty\) window below retains its actual-quartic free-state scope.

**Thirteenth-batch continuation.** [UCH](uniform-completion-hardening.md) proves a separate original-Ising field bridge for every quadrature order and every completion critical Gibbs state, using one qualitative hardness cutoff specified through the actual critical Ising plus-boundary magnetization modulus and a finite Ising heatbath budget. It also identifies the exact order-one rescaled-Ising subclass. The efficient \(a^2g\to\infty\) window in the present note retains its actual-quartic free-state scope.

Date: 2026-10-28 (America/Los_Angeles), fourth exploration batch. Status: complete author derivations with the dependencies identified below; not independently reviewed, formally certified, or a novelty claim.

**Seventh-batch refinement.** [susceptibility-adaptive-window.md](susceptibility-adaptive-window.md), SW13–SW30, replaces the worst-case small parameter \(N^2/g\) by \(\min\{\chi_I(N),\chi_g(N)\}/g\). The lower ordinary FK envelope is controlled by the actual physical soft susceptibility, so either side may pay this condition. If one positive bump is tight at a proposed fixed exponent \(\Delta\), the sufficient law-and-moment transfer window improves to \(g(a)a^{3-2\Delta}\to\infty\). Tightness and the exponent remain explicit premises; the unconditional \(a^2g\to\infty\) conclusion below is retained.

**Fifth-batch continuation.** [nonlinear-hardening-transfer.md](nonlinear-hardening-transfer.md) upgrades this window to entire source functions, all tilted response derivatives and fixed nonlinear coarse potentials. [fixed-profile-field-limit.md](fixed-profile-field-limit.md) proves a law-only normalization lemma that removes the moment premise from HW-C, and proves translation invariance and clustering of the common subsequential limits. The quantitative infrared input still needed is stated in [infrared-overlap-criterion.md](infrared-overlap-criterion.md).

The previous unit batch had a quantitative free-box comparison and only a nonconstructive band for the two full homogeneous critical fields. The uniform quartic free-box capture proved in [quartic-boundary-capture.md](quartic-boundary-capture.md) now joins those limits. The main sufficient window is \(N^2/g\to0\) for observations on lattice scale \(N\). At variance normalization it covers all Schwartz sources and all possible field limits. A faster explicit band also replaces the earlier unknown diagonal thresholds without assuming a bounded target variance.

## 1. Infinite-volume block theorem

Let \(\mu_I\) be the specified nearest-neighbor critical Ising free state on \(\mathbb Z^3\), and let \(\mu_g\) be the homogeneous quartic free state at its own critical coupling \(\beta_g=\beta_c(g)\), with potential \(g(\phi^2-1)^2\).

For a nonzero \(w\ge0\) supported in
\(\Lambda_N=\{x:\|x\|_\infty\le N\}\), \(N\ge1\), define
\[
 v_I=E_{\mu_I}\left(\sum_xw_x\sigma_x\right)^2,\qquad
 X=\frac{\sum_xw_x\sigma_x}{\sqrt{v_I}},\qquad
 Y=\frac{\sum_xw_x\phi_x}{\sqrt{v_I}},\qquad
 x=\frac{N^2}{g}.
 \tag{HW1}
\]
Both laws here are infinite-volume laws.

**Theorem HW-A.** For every fixed \(k\ge1\), there are constants \(x_0>0\), \(g_{0,k}\), and \(C_k\), independent of \(N,w,g\), such that for \(g\ge g_{0,k}\) and \(x\le x_0\),
\[
 \boxed{
 |E_{\mu_g}Y^{2k}-E_{\mu_I}X^{2k}|
 \le C_k x^{1/3}[1+\log(1/x)]^{k-1}.}
 \tag{HW2}
\]
Odd moments agree exactly. In particular,
\[
 \frac{V_g(w)}{V_I(w)}=1+O(x^{1/3}),
 \qquad
 |\mathcal B_{\mu_g}(M_w)-\mathcal B_{\mu_I}(M_w)|
 \le Cx^{1/3}[1+\log(1/x)],
 \tag{HW3}
\]
where \(\mathcal B(Z)=3-EZ^4/(EZ^2)^2\).

For any \(2k\) signed or complex sources \(h_j\) with \(|h_j(x)|\le w_x\), HW2 also bounds
\[
 v_I^{-k}\left|
 E_{\mu_g}\prod_{j=1}^{2k}\sum_xh_j(x)\phi_x
 -
 E_{\mu_I}\prod_{j=1}^{2k}\sum_xh_j(x)\sigma_x
 \right|.
 \tag{HW4}
\]
This is an error bound for actual homogeneous critical states. It does not compare the critical soft state to a finite hybrid background, and it does not use a supercritical Ising envelope at infinite volume.

The exponent \(1/3\) and logarithm in this rate are not asserted optimal. The substantive scale conclusion is
\[
 \boxed{N^2/g\longrightarrow0.}
 \tag{HW5}
\]

## 2. Matching the free-box and boundary errors

Choose an integer \(L\ge2N\) and write \(D_L=\{x:\|x\|_\infty<L\}\). Let
\[
 v_{I,L}=E_{D_L,\beta_I}^{\rm f}M_w^2,\qquad
 v_{g,L}=E_{D_L,\beta_g,g}^{\rm f}M_w^2.
\]
Theorem QB-A of the companion boundary note gives, with one constant \(A\) for both models,
\[
 0\le1-v_{I,L}/v_I\le\delta,\qquad
 0\le1-v_{g,L}/v_g\le\delta,\qquad
 \delta=\min\{1,AN/(L-N)\}.
 \tag{HW6}
\]
The critical shift BC35 and the finite-box moment theorem BC38a–BC42 of
[critical-boundary-comparison.md](critical-boundary-comparison.md) give
\[
 \left|
 E_{D_L,\beta_g,g}^{\rm f}(M_w/\sqrt{v_{I,L}})^{2k}
 -
 E_{D_L,\beta_I}^{\rm f}(M_w/\sqrt{v_{I,L}})^{2k}
 \right|
 \le C_k L^2/g,
 \tag{HW7}
\]
when \(g\) is large enough for that order and \(CL^2/g\) is small. This uses the original finite-free-box critical susceptibility bound \(\chi_{I,L}\le CL^2\). No term proportional to \(|D_L|/g^2\) appears.

At order two, HW6–HW7 imply
\[
 (1-\delta)(1-C L^2/g)
 \le v_g/v_I
 \le\frac{1+C L^2/g}{1-\delta}.
 \tag{HW8}
\]
In particular \(v_g/v_I\) stays between fixed positive constants when both errors are small.

For the outer-volume errors use QB5:
\[
 |E_{\mu_g}M_w^{2k}-E_{D_L,\beta_g,g}^{\rm f}M_w^{2k}|
 \le C_kv_g^k\psi_k(\delta),
\]
and the corresponding Ising estimate. Monotonicity of the actual variance deficit and the displayed form of \(\psi_k\) permit increasing the constants when an upper bound on \(\delta\) is used. Divide by \(v_I^k\), use HW8, and insert HW7. This gives
\[
 v_I^{-k}|E_{\mu_g}M_w^{2k}-E_{\mu_I}M_w^{2k}|
 \le C_k\left\{
 \frac NL\left[1+\log\left(\frac LN\right)\right]^{k-1}
 +\frac{L^2}{g}\right\}
 \tag{HW9}
\]
for sufficiently large \(L/N\) and sufficiently small \(L^2/g\).

Take
\[
 L=\left\lceil N(g/N^2)^{1/3}\right\rceil
   =\left\lceil(Ng)^{1/3}\right\rceil.
 \tag{HW10}
\]
For \(x=N^2/g\) sufficiently small this has \(L\ge2N\), and both \(N/L\) and \(L^2/g\) are \(O(x^{1/3})\). This proves HW2. The same \(L\) works for every fixed moment order; only its eventual hardening threshold depends on that order.

For HW4, the boundary terms are already covered by QB5's mixed version. For the middle term, expand into monomials. The absolute coefficient product is dominated by the product of \(w\)'s. If \(m_-,m_0,m_+\) are the ordinary Ising monomial moments at comparison temperatures bracketing \(\beta_I\), BC3 gives
\[
 |m_{\rm soft}-m_0|
 \le (e^{C_{2k}/g}m_+-m_0)
       +(m_0-e^{-C_{2k}/g}m_-).
 \tag{HW11}
\]
Both terms on the right are nonnegative. Summing with the positive envelope coefficients is exactly the positive-block comparison used in HW7. This proves HW4 without invoking GHS at a signed field.

HW3 follows from HW2 at orders two and four and the Ising bound \(EX^4\le3\), keeping the actual positive soft variance in its Binder denominator.

## 3. The full variance-normalized Schwartz fields

Choose once and for all \(f_0\in C_c^\infty(\mathbb R^3)\), nonnegative, with \(f_0\ge1\) on \([-2,2]^3\). Define
\[
 v_a=E_{\mu_I}\left(\sum_xf_0(ax)\sigma_x\right)^2,\qquad
 \Psi_{a,I}(f)=v_a^{-1/2}\sum_x f(ax)\sigma_x,
\]
\[
 \Psi_{a,g}(f)=v_a^{-1/2}\sum_x f(ax)\phi_x.
 \tag{HW12}
\]
These fields use the **same original Ising variance** for every test function and both models. It is an adaptive normalization, not an asserted pure power.

**Theorem HW-B.** If
\[
 \boxed{a^2g(a)\longrightarrow\infty}
 \tag{HW13}
\]
on all real \(a\downarrow0\), then:

1. The two field families are tight in \(\mathcal S'(\mathbb R^3)\).
2. For every fixed finite list of Schwartz functions, all mixed moments of the two families differ by \(o(1)\).
3. Along any real-mesh subsequence on which either field has a law limit, the other has the same limit, and all mixed moments converge to those of that common limit.
4. The limiting variance at \(f_0\) is one. Non-Gaussianity and uniqueness of the possible limits are not supplied.

### 3.1 Uniform source envelopes

Let \(Q_z=z+[0,1]^3\) for \(z\in\mathbb Z^3\), and set
\[
 P(f)=\sum_{z\in\mathbb Z^3}\sup_{u\in Q_z}|f(u)|.
 \tag{HW14}
\]
This is a continuous seminorm on Schwartz space. For example it is bounded by a constant times
\(\sup_u(1+|u|^2)^2|f(u)|\).

For all sufficiently small \(a\), the lattice points of any physical unit cube fit inside an integer translate of the region where \(f_0(a\,\cdot)\ge1\). Translation invariance, nonnegative monomial correlations, and positive-source Gaussian moment domination give
\[
 \|\Psi_{a,I}(f)\|_p\le C_pP(f).
 \tag{HW15}
\]
To see the signed-source step, first take an even integer moment. Replacing each coefficient by its absolute value only increases the expansion term by term, since every even monomial is nonnegative. Apply GHS/Gaussian domination to the positive cube source and then Minkowski over the cubes. General finite \(p\) follows by increasing to an even integer.

Theorem HW-A applied to \(f_0(a\,\cdot)\), whose support is in a cube of radius \(C/a\), gives \(v_{g(a)}(f_0(a\,\cdot))/v_a\to1\). The same cube argument consequently gives
\[
 \|\Psi_{a,g(a)}(f)\|_p\le C_pP(f).
 \tag{HW16}
\]
No assumption that a target pure-power variance is bounded has entered HW15–HW16.

For compactly supported \(f_1,\ldots,f_m\), choose a fixed nonnegative compact smooth envelope \(F\) dominating them. Its variance divided by \(v_a\) is uniformly bounded by the cube argument. Apply HW4 with \(w_x=F(ax)\), \(N=O(a^{-1})\), and multiply by that bounded variance ratio. This proves mixed-moment agreement for compact sources.

For general Schwartz sources, multiply by a smooth cutoff \(\zeta_M\) equal to one on a growing physical cube. The quantities \(P((1-\zeta_M)f_j)\) tend to zero. Hölder, HW15–HW16, and a telescoping product make the mixed-moment tail error uniformly small in \(a\). First take \(a\to0\) at fixed \(M\), then \(M\to\infty\). This proves assertion 2.

### 3.2 Tightness in one fixed Hilbert space

Here is an explicit nuclear-space implementation. Let \(e_\alpha\), \(\alpha\in\mathbb N^3\), be the normalized Hermite basis. Sobolev embedding applied to
\((1+|u|^2)^2e_\alpha(u)\), followed by the elementary Hermite raising/lowering identities, gives
\[
 P(e_\alpha)\le C(1+|\alpha|)^3.
 \tag{HW17}
\]
Indeed the weighted \(H^2\) norm contains at most six powers of coordinate multiplication or differentiation; each has matrix coefficients of order \((1+|\alpha|)^{1/2}\).

Define
\[
 \|T\|_{\mathscr H_{-s}}^2
  =\sum_{\alpha}(1+|\alpha|)^{-2s}|T(e_\alpha)|^2.
 \tag{HW18}
\]
There are \(O((n+1)^2)\) indices with \(|\alpha|=n\). HW15–HW17 yield
\[
 \sup_a E\|\Psi_{a,I}\|_{\mathscr H_{-5}}^2
 +\sup_a E\|\Psi_{a,g(a)}\|_{\mathscr H_{-5}}^2<\infty.
 \tag{HW19}
\]
The embedding \(\mathscr H_{-5}\hookrightarrow\mathscr H_{-6}\) is compact, since its diagonal singular values tend to zero. Markov's inequality therefore proves tightness in the separable Hilbert space \(\mathscr H_{-6}\), and hence in \(\mathcal S'\). The lattice distributions agree with their Hermite expansions as tempered distributions; the uniform continuous Schwartz moment bounds justify the expansion.

Every fixed Schwartz cylinder has uniform moments of every order, so moment convergence follows along field-law limits. Its law is determined by its moments: for any finite real linear combination of tests, replacing the profile by its absolute value and using GHS gives a uniform Gaussian moment bound, and thus an exponential-moment bound in a neighborhood of zero. The matching mixed moments therefore identify all cylinder laws. Tightness then proves the same limit for the second family whenever the first converges. This establishes assertions 1 and 3. Assertion 4 is immediate from HW12 and HW2.

The constants in these estimates are uniform over real meshes. No interpolation from a selected lattice subsequence is needed.

## 4. Consequence at the exact fixed-power normalization

Fix \(c>0\) and \(1/2<\Delta<1\), and define
\[
 \Phi_{a,I}=c\,a^{3-\Delta}\sum_x\sigma_x\delta_{ax},
 \qquad
 \Phi_{a,g}=c\,a^{3-\Delta}\sum_x\phi_x\delta_{ax}.
 \tag{HW20}
\]
Let \(d_a=c\,a^{3-\Delta}\sqrt{v_a}\), so that
\(\Phi_{a,\cdot}=d_a\Psi_{a,\cdot}\).

**Corollary HW-C.** Under HW13, if either family in HW20 converges in law with all mixed Schwartz moments, then the other family has the same law and moment limits.

The premise makes its second moment at \(f_0\) bounded. By the variance ratio in HW3, \(d_a\) is then bounded, whichever family is assumed convergent. All moment differences vanish by Theorem HW-B after multiplication by bounded powers of \(d_a\). Tightness follows from HW19. On any subsequence, extract a further subsequence where \(d_a\) converges; matching variance-normalized cylinders then gives the same fixed-power field law. This proves the full implication.

Thus any already established limiting non-Gaussianity, OS properties, or smooth off-diagonal Schwinger identities transfer between the two families along HW13. Equal limiting moment distributions have the same smooth representatives wherever one exists, so the corresponding conformal identities transfer as well.

This is a conditional equivalence of the required limiting conclusions. It proves neither their existence nor the needed fixed \(c,\Delta\). A soft infrared construction must use this exact moving critical family and the same normalization, or prove its matching to them.

## 5. An explicit band with no target-variance premise

The previous note [infinite-volume-diagonal.md](infinite-volume-diagonal.md) constructed a band through unestimated local total-variation thresholds. The next theorem replaces those thresholds by a particular explicit growth function.

Use the same weighted Hilbert space
\[
 \mathcal E=\{T:\omega T\in H^{-2}(\mathbb R^3)\},
 \qquad \omega(u)=(1+|u|^2)^{-3}.
 \tag{HW21}
\]
The norm of \(\delta_u\) in this space is \(C_H\omega(u)\).

**Theorem HW-D.** For a fixed sufficiently large \(g_*\), let
\[
 \Gamma_{\rm exp}(a)
  =g_*\exp\{10[\log(1/a)]^2\},\qquad 0<a<e^{-2}.
 \tag{HW22}
\]
For every \(g(a)\ge\Gamma_{\rm exp}(a)\), the two actual homogeneous infinite-volume critical fields in HW20 admit couplings such that
\[
 \boxed{
 \|\Phi_{a,g(a)}-\Phi_{a,I}\|_{L^p(\mathcal E)}
 =o(a^M)
 \quad\text{for every fixed }p\ge1,\ M>0.}
 \tag{HW23}
\]
The same band works for every fixed \(c>0\), every trial \(1/2<\Delta<1\), and every fixed moment order. The constants in individual estimates can depend on those fixed choices. No pure-power variance hypothesis is used.

### 5.1 The finite-box middle coupling

At fixed finite \(D_L\), use the FK sandwich BC1–BC2 and \(|\beta_g-\beta_I|\le C/g\). Enlarge the two comparison temperatures to bracket \(\beta_I\). A simultaneous shared-uniform heatbath coupling gives
\[
 \omega_-\subseteq\omega_{\rm soft},\omega_I\subseteq\omega_+.
 \tag{HW24}
\]
The two middle graphs need not be ordered with respect to each other. The comparison Ising kernels supply the ordering; no soft FK attractiveness is assumed.

Given a positive source envelope \(u\), color the finest partition independently, and color each of the two middle partitions by its child of maximal \(u\)-mass. The Hilbert coloring lemma TM-C then gives, for coefficients \(\|h_x\|_{\mathcal E}\le u_x\),
\[
 E\left\|\sum_xh_x(s_x-\sigma_x)\right\|_{\mathcal E}^2
 \le4\{V_{I,+}(u)-V_{I,-}(u)\}
 \le C(L^2/g)V_{I,0}(u).
 \tag{HW25}
\]
The last step is the finite pair-response coefficient estimate at order two, valid for \(CL^2/g\) small. Each middle coloring has independent fair cluster signs in its own marginal.

Sample the soft radii conditional on its sign configuration to recover the exact physical quartic marginal. The uniform radial estimate from critical-window.md gives
\[
 \left\|\sum_xh_x(\phi_x-s_x)\right\|_{L^2(\mathcal E)}
 \le Cg^{-1/2}\sum_xu_x.
 \tag{HW26}
\]
The elementary \(\ell^1\) loss is harmless for the explicit band below. This argument does not need an order-dependent physical-monomial threshold.

### 5.2 Coupling the full fields through the two free boxes

Let \(\ell=\log(1/a)\), choose
\[
 N_a=\lceil e^{\ell^2}\rceil,\qquad
 L_a=\lceil(N_ag(a))^{1/3}\rceil,
 \tag{HW27}
\]
and retain source sites in \(\Lambda_{N_a}\). Use
\[
 h_x=c\,a^{3-\Delta}\delta_{ax},\qquad
 u_x=C_Hc\,a^{3-\Delta}\omega(ax)\mathbf1_{\Lambda_{N_a}}(x).
\]
Uniform one-site second moments and the weighted lattice sum imply
\[
 \sum_xu_x\le C_ca^{-\Delta},\qquad
 V_I(u)+V_g(u)\le C_ca^{-2\Delta}.
 \tag{HW28}
\]

Apply QB23 to couple each full homogeneous field to its own fresh free-box field on \(D_{L_a}\), with the same Hilbert-valued coefficients and envelope. Couple the two middle free-box fields by HW25–HW26. Gluing the probability couplings over their shared finite-field marginals preserves both prescribed infinite-volume laws.

The retained-core error is bounded by
\[
 C_ca^{-\Delta}
 \left[
 \left(\frac{N_a}{L_a}+\frac{L_a^2}{g(a)}\right)^{1/2}
       +g(a)^{-1/2}\right].
 \tag{HW29}
\]
For each full field, Minkowski and uniform one-site \(L^2\) bounds give the omitted weighted tail
\[
 \left\|c\,a^{3-\Delta}
       \sum_{|x|_\infty>N_a}\phi_x\delta_{ax}\right\|_{L^2(\mathcal E)}
 \le C_ca^{-\Delta}(aN_a)^{-3},
 \tag{HW30}
\]
and similarly for Ising. The same estimate holds in every fixed \(L^p\).

Since \(g(a)\ge g_*e^{10\ell^2}\), one has
\[
 N_a^2/g(a)\le Ce^{-8\ell^2},\qquad
 aN_a\ge e^{\ell^2-\ell}.
\]
Equations HW29–HW30 therefore give
\[
 \|\Phi_{a,g(a)}-\Phi_{a,I}\|_{L^2(\mathcal E)}
 \le C_c\exp\{-\tfrac43\ell^2+C_\Delta\ell\},
 \tag{HW31}
\]
after increasing constants for integer rounding. This is smaller than every fixed power of \(a\).

The full fields separately satisfy
\[
 \|\Phi_{a,g(a)}\|_{L^p(\mathcal E)}
 +\|\Phi_{a,I}\|_{L^p(\mathcal E)}
 \le C_{p,c}a^{-\Delta}
 \tag{HW32}
\]
by the weighted atomic norm and the uniform local moment bound. For \(p>2\), interpolate the \(L^2\) difference in HW31 with the \(L^{2p}\) bound furnished by HW32. The positive interpolation exponent retains a negative quadratic term in \(\ell\). For \(p\le2\), use the \(L^2\) bound directly. This proves HW23 for all fixed \(p\).

There is one coupling at each \(a\), determined by the fixed envelope, that has these bounds for every \(p\); different moments do not require different hardening bands.

### 5.3 Unconditional moment differences and law transfer on this band

For a Schwartz function,
\[
 |T(f)|\le\|T\|_{\mathcal E}\|\omega^{-1}f\|_{H^2}.
\]
Telescope any fixed mixed moment under the coupling. HW23 beats the polynomial growth of the remaining factors in HW32, proving
\[
 E\prod_{j=1}^m\Phi_{a,g(a)}(f_j)
 -
 E\prod_{j=1}^m\Phi_{a,I}(f_j)\longrightarrow0
 \tag{HW33}
\]
without asserting convergence of either moment separately.

The characteristic functionals differ by \(o(1)\) at every test function. If either family has a full or subsequential law limit, the tempered-distribution Lévy continuity theorem [BDW] transfers that same limit to the other. These are the earlier diagonal note's conclusions with an explicit band; the unknown local thermal-modulus thresholds are no longer required for them.

## 6. What has and has not been closed

The homogeneous infinite-volume hardening interface is now quantitative at variance normalization: \(g\gg a^{-2}\) suffices for all Schwartz moments and matching possible field laws. At the target fixed-power normalization, convergence with all moments on either side transfers under the same window. Without any bounded-variance premise, HW22 gives a concrete faster band and a norm coupling.

The following remain open:

- An infrared construction proving a non-Gaussian full critical field limit along an admissible moving \(g(a)\).
- Identification of a fixed \(\Delta\in(1/2,1)\) and finite nonzero amplitude \(c\).
- Full-law uniqueness and the required Euclidean, OS, smoothness, and special-conformal properties of the original limiting law.

The bare continuum relation still reads
\(\lambda_{\rm bare}=4g/(\beta_g^2a)\). In the effective window HW13 this is a strongly divergent bare-coupling regime. A theorem about fixed-\(g\) soft infrared behavior, weakly coupled ultraviolet constructions, or merely the existence of a massless model cannot be substituted without a uniform matching theorem.

The source-weighted thermal and inhomogeneous comparisons remain useful independent routes, but the absolute homogeneous Green-potential divergence is no longer an obstacle to the specific critical hardening comparison proved here. The boundary argument compares each model at its own critical point before comparing them inside a finite free box.

## Sources and dependency scope

- [quartic-boundary-capture.md](quartic-boundary-capture.md), QB3–QB5 and QB23: the uniform critical physical free-box capture, mixed moments, and Hilbert coupling. Its finite reflected Ising input is explicitly credited to the Phase 1 author record at revision `ad44e35149b82033b1705c47aabe30227b469c73`; the new GS passage is derived there.
- [critical-boundary-comparison.md](critical-boundary-comparison.md), BC1–BC3, BC35 and BC38a–BC42: exact FK sandwich, two-sided critical shift, and normalized finite-box moments.
- [thermal-modulus.md](thermal-modulus.md), TM-C and TM-GS: degree-independent Hilbert cluster coloring and GS transport.
- [critical-window.md](critical-window.md): uniform radial concentration and local moments. [infinite-volume-diagonal.md](infinite-volume-diagonal.md), Sections 2 and 5: the weighted distribution space and the earlier abstract transfer argument; HW22 replaces its unknown thresholds.
- **[BDW]** H. Biermé, O. Durieu and Y. Wang, *Generalized random fields and Lévy's continuity theorem on the space of tempered distributions*, [arXiv:1706.09326](https://arxiv.org/abs/1706.09326), Theorem 2.3 and Corollary 2.4; [DOI](https://doi.org/10.31390/cosa.12.4.04). Used only to transfer an existing field-law limit.
- Uniform critical uniqueness, real-spin sliding infrared regularity, finite GS moment convergence, and GKS/GHS are sourced precisely in the companion boundary note. No unpublished theorem from another Phase 2 unit is silently assumed.

These results provide an explicit bridge. They do not establish the full original conformal-limit proposition or a literature novelty claim.

## Sixth-batch continuation: a distinct RP reference and a shorter response integral

[reflection-positive-pair-family.md](reflection-positive-pair-family.md),
RP27–RP34, proves full-field comparison of the actual critical quartic
family with a new exactly reflection-positive resolvent pair family when
\(ag(a)\to\infty\), with weighted-Hilbert \(L^2\) error \(C(ag)^{-1/3}\)
at its reference variance normalization. This is a different comparison
target; HW's direct original-Ising requirement \(a^2g\to\infty\) remains.

[score-transport-identities.md](score-transport-identities.md),
ST53–ST57, uses HW to pay the initial endpoint of a fixed-strength
comparison at any \(g_R\gg R^2\). The remaining integral is an exact
quadratic projected response, and the scalar amplitude integral is
recorded separately.

