# Scalar improvement tails and the invariant conformal Ward defect

**Working result for phase 2, session 9; 2026-10-28.** This is a general analytic extension of the inherited stress-charge reduction, together with an exact lattice algebra statement. It does not construct the Ising stress insertion, a dimension-one scalar improvement, or a vanishing Ising Ward remainder. In particular no stress, scaling-limit, or operator-matching premise is paid by the results below.

**Fifth-batch continuation.** The [actual scalar-annulus calculation](scalar-improvement-annuli.md)
now realizes the lattice improvement on vertex and plaquette grids using
the retained cube scalar, with exact divergence cancellation and its
linked trace contact. A sliding infrared bound pays its complete magnetic
response on all conformal annuli under target-power M0. The construction
does not identify this improvement with the raw Ising stress or remove
the invariant Ward defect described here.

The initial finite-Möbius task was already completed in the inherited record: [finite-Möbius navigation entry](https://github.com/TheorySwampland/ising-model-cache/blob/9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5/navigation/topic/conformal.md#base-finite-mobius-from-ward) points to the original [conformal bridge](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/conformal-bridge.md), and the pinned [Ward bridge](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/ward-bridge.md), §5.4, supplies an explicit inversion factorization. That theorem is inherited, not a new result of this session. The narrower extension developed here concerns the noncompact **mixed insertion profile** of a scalar improvement. A local scalar operator can have such a profile; “noncompact” here does not imply that the operator itself is nonlocal.

## 1. Baseline and the uncovered case

The pinned inherited note

[special-conformal-flux.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/special-conformal-flux.md)

at commit `ad44e35149b82033b1705c47aabe30227b469c73` establishes the following conditional facts.

* A symmetric stress insertion with the full divergence and trace contacts has exterior conformal charge $C_v=-\mathcal D_vS$.
* Once translation charge vanishes, the special-conformal charge is the three-component first spherical harmonic of normal-normal stress.
* Linked **compactly supported** changes of the stress, divergence contacts, and trace contacts preserve the charge defect.

Its §5 explicitly leaves improvements with noncompact tails outside that compact-contact proposition. The extension here tracks these tails and their contacts together. It shows that a scalar improvement can move the special-conformal charge into a first-derivative trace contact, but cannot remove the physical Ward defect.

All derivatives below act in the stress position $z\in\mathbb R^3$, with a separated spin configuration $X$ regarded as a parameter. Distributional statements can also be smeared in $X$.

## 2. An exact distributional identity for every scalar profile

For $L\in\mathcal D'(\mathbb R^3)$, define

\[
I_{ij}[L]=\frac12(\partial_i\partial_j-\delta_{ij}\Delta)L,
\qquad \rho=\Delta L.
\tag{2.1}
\]

Then, as distributions on all of space,

\[
\partial_iI_{ij}=0,\qquad I_{ii}=-\rho.
\tag{2.2}
\]

For a compact smooth vector field $w$, write

\[
\omega_w=\frac13\partial\!\cdot w,
\qquad
\mathcal C(w)_{ij}
=\frac12(\partial_iw_j+\partial_jw_i)-\delta_{ij}\omega_w.
\]

**Proposition 2.1 (scalarization of the signed improvement response).** Without a decay assumption or a pointwise interpretation of $L$,

\[
\boxed{\langle I[L],\mathcal C(w)\rangle
=\langle\rho,\omega_w\rangle
=\langle L,\Delta\omega_w\rangle.}
\tag{2.3}
\]

**Proof.** Symmetry and conservation give

\[
\langle I_{ij},\tfrac12(\partial_iw_j+\partial_jw_i)\rangle
=-\langle\partial_iI_{ij},w_j\rangle=0.
\]

The subtracted trace gives $-\langle I_{ii},\omega_w\rangle=\langle\rho,\omega_w\rangle$. The last equality is the definition of the distributional Laplacian. All tests are compact. No integration of a noncompact distribution against an affine function has occurred. ∎

If $v$ is a conformal Killing field and $w=\chi_Rv$, with $\chi_R=1$ near the insertions, then

\[
\omega_w=\chi_R\omega_v+\frac13v\!\cdot\nabla\chi_R,
\qquad
\operatorname{supp}\mathcal C(w)\subset\operatorname{supp}\nabla\chi_R.
\tag{2.4}
\]

Equation (2.3) is therefore an exact identity for the signed shell response of an improvement. It remains valid when $\rho$ is not compact; in that case one must retain both terms in (2.4). Dropping the second term, or replacing the compact test by $\omega_v$ without a justified tail limit, is invalid.

## 3. Compact Laplacian: complete charge and contact accounting

Assume now that $\rho=\Delta L$ is compactly supported. Elliptic regularity implies that $L$, and hence (I[L]), is smooth and harmonic outside that support. The first two moments are well defined by testing with any compact cutoff equal to one near the support:

\[
m_0=\langle\rho,1\rangle,
\qquad
(m_1)_k=\langle\rho,z_k\rangle.
\tag{3.1}
\]

For an enclosing sphere, define the outward charge

\[
C_v[I](r)=\int_{|z|=r}n_iI_{ij}(z)v_j(z)\,dS_z.
\]

**Proposition 3.1 (monopole and dipole charge law).** The charge is independent of the enclosing radius and

\[
\boxed{C_v[I]=-\langle\rho,\omega_v\rangle.}
\tag{3.2}
\]

In particular, for translations, rotations, dilation $D(z)=z$, and $K_b(z)=2(b\cdot z)z-|z|^2b$, respectively,

\[
\begin{array}{c|c|c}
v&\omega_v&C_v[I]\\\hline
\text{translation or rotation}&0&0\\
D&1&-m_0\\
K_b&2b\cdot z&-2b\cdot m_1.
\end{array}
\tag{3.3}
\]

**Proof.** Distributionally,

\[
\partial_i(I_{ij}v_j)
=I_{ij}\partial_iv_j
=\omega_v I_{ii}=-\omega_v\rho.
\]

Test with a smooth radial cutoff equal to one on the compact source. Its derivative lies where the current is smooth. The exterior flux is constant there and equals the negative of the source pairing. This proves (3.2) without testing a singular distribution by a sharp ball indicator. Alternatively, (2.3) gives the compact strain pairing $+\langle\rho,\omega_v\rangle$, which is minus the outward exterior charge. ∎

The sign difference between compact strain pairing and outward charge is essential:

\[
\boxed{\langle I,\mathcal C(\chi_Rv)\rangle=-C_v[I].}
\tag{3.4}
\]

### The physical defect is invariant

Allow a general symmetric insertion $G$ with the inherited convention

\[
\partial_iG_{ij}=-\sum_\alpha\delta_{x_\alpha}\partial_{x_\alpha,j}S+E_j,
\qquad
G_{ii}=-\Delta_\sigma S\sum_\alpha\delta_{x_\alpha}+Z,
\tag{3.5}
\]

where $E,Z$ have compact support. Set

\[
A_v=\langle E,v\rangle+\langle Z,\omega_v\rangle,
\qquad
\mathcal D_vS=\sum_\alpha[v(x_\alpha)\cdot\partial_{x_\alpha}
+\Delta_\sigma\omega_v(x_\alpha)]S.
\]

The full identity is $C_v[G]=-\mathcal D_vS+A_v$. On adding the improvement (2.1), the **linked** changes are

\[
G\mapsto G+I[L],\qquad E\mapsto E,\qquad Z\mapsto Z-\rho.
\tag{3.6}
\]

Consequently

\[
\delta C_v=-\langle\rho,\omega_v\rangle,
\qquad
\delta A_v=-\langle\rho,\omega_v\rangle,
\]

and hence

\[
\boxed{\delta(A_v-C_v)=0.}
\tag{3.7}
\]

This extends the compact-contact invariance statement to noncompact scalar improvement profiles with compact Laplacian. It does **not** say that the exterior charge alone is improvement invariant. Its possible shift is precisely (3.3).

For example, starting with canonical contacts $A_{K_b}=0$ and a nonzero charge $C_{K_b}$, one may algebraically choose an improvement with $2b\cdot m_1=C_{K_b}$, making the improved exterior charge zero. The improved contact evaluation is then $-C_{K_b}$. The physical special-conformal derivative $\mathcal D_{K_b}S=A_{K_b}-C_{K_b}$ is unchanged. Zeroing only the exterior tensor tail is therefore not a proof of covariance.

An improvement preserving the dilation contact evaluation has $m_0=0$. Under a change of origin $z\mapsto z-c$, the dipole changes as

\[
m_1^{(c)}=m_1-cm_0.
\tag{3.8}
\]

Thus the remaining special-conformal shift is origin independent once the dilation shift vanishes. If $L$ itself is compactly supported, both $m_0=m_1=0$, since the Laplacian annihilates affine tests. This recovers the prior compact case.

## 4. Tail interpretation, harmonic ambiguity, and a sharp example

Let $N(z)=-1/(4\pi|z|)$, so that $\Delta N=\delta_0$. A canonical profile with the given compact source is

\[
L_0=N*\rho.
\tag{4.1}
\]

Its exterior expansion is

\[
L_0(rn)=-\frac1{4\pi}
\left(\frac{m_0}{r}+\frac{n\cdot m_1}{r^2}\right)+O(r^{-3}),
\tag{4.2}
\]

with corresponding differentiated expansions. Compact distributions, including derivative-delta sources, have these expansions by Taylor expansion of the smooth exterior kernel against the source.

The monopole gives an $r^{-3}$ improvement stress, while the dipole gives an $r^{-4}$ stress. Higher moments first enter at $O(r^{-5})$. Only the displayed monopole and dipole can carry the conformal charges in (3.3).

For a general $L$ with the same compact Laplacian,

\[
L=L_0+H,\qquad \Delta H=0\text{ on all of }\mathbb R^3.
\tag{4.3}
\]

The globally harmonic distribution $H$ is a smooth harmonic function. If it is tempered it is a harmonic polynomial. Its improvement is smooth, conserved and tracefree on all of space, so every enclosing conformal flux is zero by the divergence theorem. Therefore it cannot change (3.2), even if it grows. It **can** invalidate a claimed decaying asymptotic expansion for the full profile. Equation (4.2) is asserted for the canonical choice $L_0$, or for $L$ under an explicit asymptotic condition eliminating the harmonic ambiguity. For example $L(z)\to0$ at infinity forces $H=0$. Bounded harmonic additions are constant and have zero improvement.

### An exact radial projector

For a radial cutoff $\chi_R(r)=\chi(r/R)$, equal to one near zero and zero outside a larger ball, (2.4) becomes

\[
\omega_{\chi_RK_b}=(b\cdot z)
\left(2\chi_R+\frac r3\chi_R'\right).
\]

Direct differentiation yields

\[
\boxed{
\Delta\omega_{\chi_RK_b}
=(b\cdot n)
\left(\frac{28}{3}\chi_R'+4r\chi_R''+
\frac{r^2}{3}\chi_R'''\right).}
\tag{4.4}
\]

Thus the signed scalarized shell pairing sees exactly

\[
\ell(r)=\int_{S^2}nL(rn)\,d\Omega,
\tag{4.5}
\]

the scalar $l=1$ channel. It sees neither the monopole nor higher angular harmonics. If $L=L_0$ and the shell surrounds the compact source, then harmonicity makes this channel exactly $\ell(r)=-m_1/(3r^2)$, not just asymptotically. Integrating (4.4), using

\[
\int\chi_R'=-1,\qquad
\int r\chi_R''=1,\qquad
\int r^2\chi_R'''=-2,
\]

gives $\langle I,\mathcal C(\chi_RK_b)\rangle=2b\cdot m_1$, in agreement with (3.3)–(3.4). This is a sign-preserving reduction, not an estimate using the absolute tensor norm.

### The inherited $r^{-4}$ obstruction is a derivative trace contact

For $q\in\mathbb R^3$, take the globally defined distribution

\[
L_q=\frac23(q\cdot\partial)|z|^{-1},
\qquad
\rho_q=-\frac{8\pi}{3}(q\cdot\partial)\delta_0.
\tag{4.6}
\]

Then $m_0=0$, $m_1=(8\pi/3)q$, and, away from zero,

\[
I_{ij}[L_q]
=\frac13\partial_i\partial_j(q\cdot\partial)|z|^{-1}
=r^{-4}\{q_in_j+q_jn_i+(\delta_{ij}-5n_in_j)(q\cdot n)\}.
\tag{4.7}
\]

This is exactly the inherited exterior tensor $H^q$. The globally conserved extension (2.1) has trace $+(8\pi/3)(q\cdot\partial)\delta_0$, and its special-conformal flux is

\[
C_{K_b}[I[L_q]]=-\frac{16\pi}{3}b\cdot q.
\tag{4.8}
\]

The trace derivative contact gives exactly the same shift in $A_{K_b}$. This explicitly exhibits the compensation that is invisible in a separated-point “improved stress is traceless” calculation. Equation (4.7) is inherited; the full improvement/contact bookkeeping is the extension.

## 5. An exact centered-difference lattice counterpart

This section concerns deterministic lattice algebra and therefore also applies after taking any fixed mixed Ising expectation. Let $z\in a\mathbb Z^3$,

\[
D_i^aL(z)=\frac{L(z+ae_i)-L(z-ae_i)}{2a},
\qquad
\Delta_a=\sum_i(D_i^a)^2,
\]

and define

\[
I_{ij}^a[L]=\frac12(D_i^aD_j^a-\delta_{ij}\Delta_a)L,
\qquad \rho_a=\Delta_aL.
\tag{5.1}
\]

The Laplacian here is explicitly the square of the centered derivative, with step $2a$; it is not silently replaced by the usual nearest-neighbor step-$a$ Laplacian. This choice makes the exact commuting-derivative identities transparent. It does not propose a new Ising action.

**Scope of the lattice identity.** All components in (5.1)–(5.2) live on the same centered site grid. This is not automatically the inherited raw tensor $Q^0$, whose offdiagonal components use plaquette centers. Identifying a counterterm for that tensor requires a separate matching or reanchoring calculation, with the actual centers, coefficient shifts, normalization and induced contact terms retained. The site-grid identity alone does not establish that identification.

For the lattice conformal strain

\[
\mathcal C_a(w)_{ij}
=\tfrac12(D_i^aw_j+D_j^aw_i)
-\tfrac13\delta_{ij}\operatorname{div}_aw,
\]

finite summation by parts gives, for every finitely supported $w$,

\[
\sum_iD_i^a I_{ij}^a=0,\qquad I_{ii}^a=-\rho_a,
\]

\[
\boxed{
a^3\sum_zI_{ij}^a[L](z)\mathcal C_a(w)_{ij}(z)
=\frac{a^3}{3}\sum_z\rho_a(z)\operatorname{div}_aw(z)
=\frac{a^3}{3}\sum_zL(z)\Delta_a\operatorname{div}_aw(z).}
\tag{5.2}
\]

The sums are finite in their test factors, so no decay of $L$ is required. The factor $a^3$ is a density convention for this lemma. If a stress convention stores the measure factor in the lattice observable, it must be converted explicitly.

Centered differences differentiate quadratic polynomials exactly. Therefore

\[
\mathcal C_a(K_b)=0,\qquad
\operatorname{div}_aK_b=6b\cdot z.
\tag{5.3}
\]

If $\rho_a$ has finite support and $w=K_b$ on a stencil neighborhood of that support, the exact signed shell response is

\[
\boxed{
a^3\sum_z I^a[L](z):\mathcal C_a(w)(z)
=2b\cdot m_1^a,
\quad m_1^a=a^3\sum_z z\rho_a(z).}
\tag{5.4}
\]

A compactly supported scalar profile $L$ has $m_0^a=m_1^a=0$, again because $\Delta_a$ annihilates affine functions. A local scalar **observable**, however, generally has a noncompact mixed expectation $L(z)=\langle\mathcal L_a(z)F_a\rangle$; locality of its spin support does not make (5.4) vanish.

### Exact parity cancellation and a useful sufficient norm

Let $2c\in a\mathbb Z^3$, so that $z\mapsto2c-z$ preserves the lattice. Use the centered special-conformal field $K_b(z-c)$ and an even radial cutoff about $c$. Their product $w$ is even under this reflection. The coefficient

\[
q_{a,R}(z)=\tfrac13\Delta_a\operatorname{div}_aw(z)
\]

is odd. Hence (5.2) depends only on

\[
L^-(z)=\tfrac12[L(z)-L(2c-z)]
\]

and has the exact form

\[
a^3\sum_zI^a[L]:\mathcal C_a(w)
=a^3\sum_zL^-(z)q_{a,R}(z).
\tag{5.5}
\]

For a fixed smooth cutoff and $a\le R/10$, elementary difference bounds give

\[
\operatorname{supp}q_{a,R}\subset
\{R-3a\le|z-c|\le2R+3a\},
\qquad
|q_{a,R}|\le C_\chi|b|R^{-1}.
\]

Thus a sufficient condition for this improvement contribution to vanish is

\[
\boxed{
\lim_{R\to\infty}\limsup_{a\downarrow0}
R^{-1}a^3\sum_{R-3a\le|z-c|\le2R+3a}|L_a^-(z)|=0.}
\tag{5.6}
\]

This is only a sufficient estimate for the **improvement contribution**. It neither estimates the original stress shell nor establishes (5.6) for an Ising improvement field. It retains the signed cancellation of the entire reflection-even part, including any large monopole.

For comparison with (4.4), when $w$ is sampled from the same smooth radial profile,

\[
\left|\tfrac13\Delta_a\operatorname{div}_aw
-\Delta\omega_w\right|
\le C_\chi a^2|b|R^{-3}.
\tag{5.7}
\]

This follows from the central-difference remainder of a third-order differential operator acting on $w=|b|R^2$ times a fixed smooth profile. It supplies a concrete scalar shell error if a suitable shell norm of $L_a$ is separately available. The discrete parity cancellation (5.5) is exact and needs no such limiting estimate.

## 6. What this changes for session 9

There are now two distinct tasks when introducing a trace improvement into an attempted stress construction.

1. Construct and control the actual scalar mixed insertion $L_a\to L$, its trace source $\rho=\Delta L$, and its linked spin contacts. Neither a formal dimension-one label nor an exterior Hessian suffices.
2. Track the affine moments of that trace source, or retain the exact compact pairing (2.3)/(5.2) if its source is noncompact. A dipole cancellation in the exterior stress must be accompanied by the compensating trace-contact shift.

For compact $\rho$, the only possible similarity-preserving scalar-improvement ambiguity visible to special conformal transformations is the three-vector $m_1$, with its exactly linked contact. The invariant target is $A_{K_b}-C_{K_b}$, not either term in isolation. The formulas also give a small finite-lattice audit for any proposed counterterm before costly RG estimates: centered derivative improvements have a known signed shell response and cannot be used to hide an uncalibrated contact.

A true virial improvement can initially have a noncompact Laplacian because it cancels a bulk trace. In that situation the unrestricted identity (2.3), not the compact-source corollary, is the correct starting point. Control of the bulk trace, its local contacts, and the limiting tail remains essential.

The inherited finite-Möbius theorem remains the downstream endpoint: smooth separated-point Schwinger functions with similarity covariance, reflection covariance and the SCT Ward equations obey the exact finite-domain quantifier in the problem. There is no additional infinity-extension premise to pay there. The unresolved work is obtaining the local identities and vanishing physical defects for the specified Ising field.

## Sources and attribution

* [Inherited special-conformal charge, compact contact invariance, and exterior obstruction](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/special-conformal-flux.md), especially §§2, 3, and 5. Read in full. The exterior tensor in (4.7) and its flux are already present there; they are not claimed as new.
* [Inherited Ward bridge](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/ward-bridge.md), especially §§5.1–5.4. Read in full. The stress sign, improvement factor $1/(d-1)$, contact distinction, and finite-Möbius completion are retained.
* Pinned cache navigation: [finite-Möbius lemma](https://github.com/TheorySwampland/ising-model-cache/blob/9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5/navigation/topic/conformal.md#base-finite-mobius-from-ward), [stress dipole](https://github.com/TheorySwampland/ising-model-cache/blob/9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5/navigation/topic/conformal.md#u3310-sct-stress-dipole), and [SCT charge obstruction](https://github.com/TheorySwampland/ising-model-cache/blob/9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5/navigation/topic/conformal.md#u3310-sct-charge-obstruction). These are read-only pointers and do not replace the hypotheses in the source notes.

The proofs above are algebraic/distributional derivations. No numerical experiment, conformal unitarity bound, operator completeness claim, or independent review label is used to support them.
