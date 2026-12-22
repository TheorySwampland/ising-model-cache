# A coercivity test for the native diagonal contact

Status: a matching variational lower bound for the actual diagonal-hit term, and an upper bound for its total physical contribution through all dyadic near scales. This tests the proposed source of strictness directly: the maximal diagonal gap, even after native Green amplification and repeated counting over arbitrarily many near layers, contributes only \(O(R^{-1})\). The statement concerns this explicit positive contact term. It gives no sign or upper bound for the full signed native response, its nonlinear interior forcing, or its nonlocal boundary term.

## 1. Fix one critical window and one remote source

Work in the zero-field infinite-volume free state at the exact \(\beta_c\). Use only the accessible pinned backend SQ input stated in [critical-scale-weight](critical-scale-weight.md): along unbounded radii \(R\), for one fixed broad positive remote source \(M_R\), an enlarged separated near window, and one fixed smooth outer profile,
\[
F_x=\langle\sigma_xM_R\rangle\asymp h_R,
\qquad g_R(x)=R^{-3}g(x/R),
\qquad V_g=\operatorname{Var}\!\left(\sum_xg_R(x)\sigma_x\right)\asymp h_R.
\tag{CC1}
\]
The comparison for \(F\) includes all near buffers and their exit neighbors. The profile has a positive plateau on the near parent and the remote support; its far coefficients dominate those of \(M_R\) up to a fixed constant.

Choose a near parent cube \(A_R\) of dyadic lattice side \(L_R=2^{J_R}\asymp R\), with the fixed proportionality small enough that every threefold cell buffer lies in this same enlarged near window. For each
\[
r=2^j,\qquad 0\le j\le J_R,
\tag{CC2}
\]
partition \(A_R\) into side-\(r\) cubes \(\tau\). If a translated cell is \(\{0,\ldots,r-1\}^3\), its buffer is \(\Omega_\tau=\{-r,\ldots,2r-1\}^3\). All these scales use exactly the same \(M_R\), \(F\), physical variance \(V_g\), and state. No SQ hypothesis at the smaller radius \(r\) is required.

The native transition law, reversible mass and conductance are
\[
P(x,z)=\frac{F_z}{\sum_{w\sim x}F_w},\qquad
m_x=F_x\sum_{z\sim x}F_z,\qquad c_{xz}=F_xF_z.
\tag{CC3}
\]
By (CC1), on all relevant edges, for constants independent of \(R,r,\tau\),
\[
ah_R^2\le c_{xz}\le bh_R^2,
\qquad 6ah_R^2\le m_x\le6bh_R^2.
\tag{CC4}
\]

## 2. A matching contact bound for the actual walk

Kill \(P\) at its first exit from \(\Omega=\Omega_\tau\). Write
\[
G_\Omega=(I-P_\Omega)^{-1},\qquad
H_\tau(x,y)=\mathbb P_x(T_y<T_{\Omega^c}),\qquad H_\tau(y,y)=1,
\]
\[
\mu_\tau(x)=r^{-3}{\bf1}_{x\in\tau},\qquad
\overline H_\tau=\sum_{x,y}\mu_\tau(x)\mu_\tau(y)H_\tau(x,y).
\tag{CC5}
\]

**Contact lemma.** Uniformly over the entire collection (CC2),
\[
\boxed{\qquad
\overline H_\tau\asymp
\mu_\tau^{\mathsf T}G_\Omega\mu_\tau
\asymp \frac1r.
\qquad}
\tag{CC6}
\]
The constants depend only on the fixed comparison bounds and buffer shape. In particular this includes \(r=1\) and the repeated-site contribution.

### Proof: compare visits with hitting

Let \(L_c\) be the killed conductance Laplacian and let \(D_m\) be the diagonal matrix of \(m_x\). Then
\[
G_\Omega=L_c^{-1}D_m.
\tag{CC7}
\]
The strong Markov property at \(T_y\) gives the exact formula
\[
H_\tau(x,y)=\frac{G_\Omega(x,y)}{G_\Omega(y,y)}.
\tag{CC8}
\]
The time-zero visit implies \(G_\Omega(y,y)\ge1\). Conversely, write \(L_0\) for the unit-conductance killed Laplacian. Dirichlet-form comparison and then domain monotonicity give
\[
G_\Omega(y,y)
=m_y(L_c^{-1})_{yy}
\le\frac{6b}{a}(L_0^{-1})_{yy}
\le\frac{6b}{a}\,g_0(0)<\infty,
\tag{CC9}
\]
where
\[
g_0(0)=\frac1{(2\pi)^3}\int_{[-\pi,\pi]^3}
\frac{dk}{2\sum_{i=1}^3(1-\cos k_i)}.
\]
The integral is finite because its only singularity is of order \(|k|^{-2}\) in dimension three. Every entry of the killed Green matrix is nonnegative. Thus (CC8)–(CC9) prove the first comparison in (CC6), with no omitted diagonal term.

### Proof: the lower bound is variational

The inverse of \(L_c\) is entrywise nonnegative. Therefore (CC4), (CC7) imply
\[
\mu_\tau^{\mathsf T}G_\Omega\mu_\tau
\ge6ah_R^2\,\mu_\tau^{\mathsf T}L_c^{-1}\mu_\tau.
\tag{CC10}
\]
Choose a cutoff \(\psi\) equal to one on \(\tau\), zero outside \(\Omega\), and with neighbor differences at most \(1/r\). For example, use
\(\psi(x)=(1-d_\infty(x,\tau)/r)_+\).
It has \(O(r^3)\) nonzero incident edges, so
\[
\langle\psi,L_c\psi\rangle
=\sum_{\{x,z\}}c_{xz}(\psi(x)-\psi(z))^2
\le Cbh_R^2r,
\qquad \langle\mu_\tau,\psi\rangle=1.
\]
The inverse-form Rayleigh inequality now gives
\[
\mu_\tau^{\mathsf T}L_c^{-1}\mu_\tau
\ge\frac{\langle\mu_\tau,\psi\rangle^2}
{\langle\psi,L_c\psi\rangle}
\ge\frac{c}{h_R^2r}.
\tag{CC11}
\]
Combining (CC10) and (CC11) proves the lower bound \(c/r\). The crossed-gain amplitude cancels exactly.

### Proof: the matching upper bound

The corresponding upper comparison is
\[
\mu_\tau^{\mathsf T}G_\Omega\mu_\tau
\le6bh_R^2\,\mu_\tau^{\mathsf T}L_c^{-1}\mu_\tau
\le\frac{6b}{a}\,\mu_\tau^{\mathsf T}L_0^{-1}\mu_\tau.
\]
Extend \(\mu_\tau\) by zero. Its whole-lattice Green energy bounds the last expression. In the Fourier integral, split at \(|k|=r^{-1}\). On the inner ball, \(|\widehat\mu_\tau(k)|\le1\) gives \(C/r\). On the complement the inverse Laplacian multiplier is at most \(Cr^2\), while Parseval gives
\(\sum_x\mu_\tau(x)^2=r^{-3}\). That part is also at most \(C/r\). This proves the second comparison in (CC6) and completes the proof.

## 3. Pay the contact in the original physical coefficient array

The identity-subtracted normalized DSS kernel has
\[
K_{xy}=\frac{-\kappa_4(\sigma_x,\sigma_y,M_R,M_R)}{2F_xF_y},
\qquad K_{xx}=1,
\tag{CC12}
\]
because \(\operatorname{Cov}(\sigma_x^2,M_R^2)=0\). Its target-stopped native representation has the actual positive diagonal-hit term \(H_\tau(x,y)\). The pointwise diagonal gap is therefore maximal. Equation (CC6) measures how much it can propagate to a uniformly sampled near pair.

The same test applies directly to the pending **finite** response, without first sending the perturbation to zero. Use the already proved finite kernel from [tilt-binder-transfer](tilt-binder-transfer.md),
\[
K^{(\lambda)}_{xy}=\frac{(1-\lambda)E_s(\sigma_x,\sigma_y)}{sF_xF_y},
\qquad s=\lambda/\langle M_R^2\rangle,
\qquad 0\le K^{(\lambda)}_{xy}\le1,
\qquad K^{(\lambda)}_{xx}=1.
\tag{CC12a}
\]
Here \(E_s(X,Y)=\langle XY\rangle_0+s\langle XM_R\rangle_0\langle YM_R\rangle_0/(1-\lambda)-\langle XY\rangle_s\). The unit diagonal follows directly from \(\sigma_x^2=1\). The fixed original exit law gives exactly
\[
\mathcal T_{\lambda,\tau}
=\frac1{1-\lambda}\sum_{x,y}\mu_\tau(x)\mu_\tau(y)
\left[K^{(\lambda)}_{xy}
-\mathbb E_xK^{(\lambda)}_{X_{T_{\Omega^c}},y}\right].
\tag{CC12b}
\]
Stop first at \(T_y\wedge T_{\Omega^c}\). Applying the strong Markov property to the full exit expectation shows that the explicit contact part of the bracket is
\[
H_\tau(x,y)
\left[1-\mathbb E_yK^{(\lambda)}_{X_{T_{\Omega^c}},y}\right]
\in[0,H_\tau(x,y)].
\tag{CC12c}
\]
The remaining part is the signed stopped Green potential of \((I-P)K^{(\lambda)}_{\cdot y}\); no sign for it is inferred. Hence the entire contact contribution to \(\mathcal T_{\lambda,\tau}\) is at most \(C/[(1-\lambda)r]\). This uses a fixed \(\lambda\), not an additive small-\(\lambda\) approximation. In the original positive coefficient array its contribution to \(E_s/s\) is at most the quantity below divided by \(2(1-\lambda)\).

Define its physical contribution at scale \(r\) directly, without applying a Binder lower bound in reverse:
\[
\mathcal C_R(r)=\frac1{V_g^2}
\sum_{\tau\subset A_R}\sum_{x,y\in\tau}
2g_R(x)g_R(y)F_xF_yH_\tau(x,y).
\tag{CC13}
\]
The factor \(2F_xF_y\) is exactly the sum of the crossed Wick contractions after summing both far indices against the fixed coefficients of \(M_R\). Thus (CC13) retains the actual source coefficients and physical variance. It is a contribution in the stopped representation, not a separately asserted positive part of the full four-cumulant.

On the parent plateau, (CC1) gives
\[
\frac{2g_R(x)g_R(y)F_xF_y}{V_g^2}\asymp R^{-6}.
\]
There are \((L_R/r)^3\) cells, and (CC6) gives
\(\sum_{x,y\in\tau}H_\tau(x,y)=r^6\overline H_\tau\asymp r^5\).
Consequently
\[
\boxed{\qquad
\mathcal C_R(r)\asymp R^{-6}\left(\frac{L_R}{r}\right)^3r^5
\asymp\frac{r^2}{R^3}
=\left(\frac rR\right)^3\frac1r.
\qquad}
\tag{CC14}
\]
For one fixed \(\rho=r/R>0\), this is \(\asymp\rho^2/R\), rather than a positive constant. The result is stronger than observing a small diagonal pair fraction: it includes all off-diagonal pairs that hit the target before exiting and proves a matching lower bound for that amplification.

## 4. Arbitrarily many near layers still give a vanishing contribution

Sum (CC14) over every dyadic near scale (CC2), keeping \(M_R\) fixed throughout:
\[
\boxed{\qquad
\sum_{j=0}^{J_R}\mathcal C_R(2^j)
\le\frac{C}{R^3}\sum_{j=0}^{J_R}4^j
\le\frac{C L_R^2}{R^3}
\le\frac CR\longrightarrow0.
\qquad}
\tag{CC15}
\]
The number of layers tends to infinity. A pair may belong to the same cell at multiple scales; (CC15) already permits this repeated counting. It is therefore also an upper bound for any allocation that counts each configuration only once. The top layer, when included, gives the matching order \(R^{-1}\), but no lower estimate of order one.

This is the failed coercivity attempt: the unit diagonal of the DSS kernel supplies genuine positive contact, and the Green amplifier has precisely the strength \(r^{-1}\). Its physically weighted sum cannot pay (BT27), even with all available dyadic near layers. The estimate does not bound the nonlocal residual or the full native response; those terms are not discarded and are not being declared small.

## 5. Exact criticality and the subcritical contrast

Exact \(\beta_c\) is used in (CC1): inherited SQ records provide arbitrarily large common windows with \(F_x\asymp h_R\), \(V_g\asymp h_R\), and uniform conductance comparison simultaneously for all cells and all smaller buffers. This is why (CC6), (CC14), and (CC15) have constants independent of both the record radius and the number of near layers. The variational walk calculation itself is not temperature-specific.

For fixed \(\beta<\beta_c\) and \(R\gg\xi_\beta\), the pinned [disordered-phase cutoff](https://github.com/TheorySwampland/ising-model-cache/blob/963928ab8445ebc76d2e48413411afc271d107d8/research/critical-3d-ising-non-gaussian-tangent/work/critical-ope-cutoff.md#2-exact-native-cutoff-in-the-disordered-phase) instead suppresses the physical crossed gains. A direct bound also suffices for this test. Macroscopic separation and exponential decay give \(F_x\le C_\beta e^{-c_\beta R}\) on the parent. The positive plateau and \(G(x,x)=1\) give \(V_g\ge cR^{-3}\). Using only \(H_\tau\le1\),
\[
\mathcal C_{\beta,R}(r)\le
C_\beta R^3r^3e^{-2c_\beta R},\qquad
\sum_{j\le J_R}\mathcal C_{\beta,R}(2^j)
\le C_\beta R^6e^{-2c_\beta R}\longrightarrow0.
\tag{CC16}
\]
Here a macroscopically wide near window need not have uniformly comparable native conductances; no subcritical version of (CC6) is claimed with scale-independent constants. The pointwise diagonal identity remains exact at both temperatures, but its physical weight is different. The stated subcritical comparison does not exclude near-critical behavior when \(r,R\ll\xi_\beta\); no ordered phase is used.

At each critical record the order is: fix the remote readout and outer variance, sum or compare the specified near scales, then send \(R\) to infinity. The same-source comparison therefore includes arbitrarily many near layers without changing the far source. It makes no assertion about copying the residual response when both \((r,R)\) are dilated and the remote source changes. It uses no critical exponent, numerical conformal input, or preexisting CFT.
