# A joint budget for the two thick-block responses

Status: new bounds for the actual conditional-variance loss and nonlinear conditional-mean response in a three-dimensional buffered block. The field-comparison tool from the previous unit commit gives a common conditional-variance range. That range pays an absolute finite-tilt bound without assuming a many-port sign. Positive semidefiniteness of the finite-tilt kernel then gives a two-sided, physical Binder bound on the difference of the two responses. These estimates do not prove the positive floor in (BT27).

## 1. Keep the actual block, readout and exit law fixed

Use the critical SQ geometry and notation of [tilt-binder-transfer](tilt-binder-transfer.md). The state is the zero-field infinite-volume free state at the exact \(\beta_c\). Fix one admitted \(\rho>0\), one \(0<\lambda\le1/4\), and a near cell \(\tau\) of side \(r=\rho R\), with its threefold buffer \(\Omega\). Write
\[
M=M_R,\quad v_R=\langle M^2\rangle_0,\quad s=\lambda/v_R,
\qquad F_x=\langle\sigma_xM\rangle_0,
\]
\[
U=\sum_{x\in\tau}\frac{\sigma_x}{r^3F_x},\qquad W=U_{\rm out},
\qquad \langle UM\rangle_0=\langle WM\rangle_0=1.
\tag{TB1}
\]
The remote support is outside \(\Omega\). The native exit law and every coefficient in \(U,W\) are those of the unperturbed state. In particular, no surface source is replaced by a conditional expectation.

Let \(\mathscr F\) be all exterior spins, and set
\[
V=E_0[U\mid\mathscr F],\qquad
v_\Omega(\eta)=\operatorname{Var}_0(U\mid\mathscr F=\eta).
\]
Because the tilt \(e^{sM^2/2}\) is exterior-measurable, these conditional functions are exactly the same under the tilted law. Define the actual two responses
\[
\mathcal L_\tau=\frac{E_0v_\Omega-E_sv_\Omega}{s},\qquad
\mathcal H_\tau=
\frac{E_s[(V-W)V]-E_0[(V-W)V]}s.
\tag{TB2}
\]
Conditioning gives \(E_s[(U-W)U]=E_s[v_\Omega+(V-W)V]\), and hence the existing exact identity
\[
\mathcal T_{\lambda,\tau}=\mathcal L_\tau-\mathcal H_\tau.
\tag{TB3}
\]
The estimates below apply jointly to these terms. Neither \(\mathcal L_\tau\) nor \(\mathcal H_\tau\) is assumed nonnegative.

## 2. The conditional variance has a smaller paid range

Evaluate the same frozen positive source \(U\) in two finite-volume Ising laws on \(\Omega\): free boundary and all-plus boundary. Define
\[
b_0=\operatorname{Var}^{\rm free}_{\Omega,0}(U),\qquad
b_+=\operatorname{Var}^{+}_\Omega(U),\qquad
D_\Omega=b_0-b_+.
\tag{TB4}
\]
All coefficients of \(U\) still use the original full-state gains \(F_x\).

For a boundary assignment \(\eta\), the induced internal field is
\(h_x^\eta=\sum_{z\notin\Omega}J_{xz}\eta_z\).
The all-plus field is \(H_x=\sum_{z\notin\Omega}J_{xz}\), so \(|h_x^\eta|\le H_x\). The newly proved [field-comparison lemma (CV1)](conditional-variance-loss.md) gives the lower bound below, and the arbitrary-field DSS inequality gives the upper bound:
\[
\boxed{\qquad
b_+\le v_\Omega(\eta)\le b_0\quad\text{for every exterior assignment }\eta.
\qquad}
\tag{TB5}
\]
The comparison is entrywise for the conditional spin covariances and is summed against the nonnegative coefficients of \(U\). Thus it applies to this genuine many-port thick block; no two-port reduction is used.

There is a second useful bound on the range. In nonnegative fields, GKS gives
\(\langle U^2\rangle^+_\Omega\ge\langle U^2\rangle^{\rm free}_{\Omega,0}=b_0\).
If \(m_+(U)=\langle U\rangle^+_\Omega\), then
\[
\boxed{\qquad 0\le D_\Omega\le\min\{b_0,m_+(U)^2\}.\qquad}
\tag{TB6}
\]
Indeed \(b_+=\langle U^2\rangle^+_\Omega-m_+(U)^2\ge b_0-m_+(U)^2\); the bound \(D_\Omega\le b_0\) follows from \(b_+\ge0\). No assertion that this range is attained by the random exterior law is needed.

## 3. A bounded-range observable under a positive square tilt

For any bounded observable \(f\) taking values in an interval of width \(D\), put \(Z_s=\langle e^{sM^2/2}\rangle_0\). Since the tilt factor is at least one,
\[
\mu_s=Z_s^{-1}\mu_0+(1-Z_s^{-1})\widehat\mu_s,
\qquad
\frac{d\widehat\mu_s}{d\mu_0}
=\frac{e^{sM^2/2}-1}{Z_s-1},
\tag{TB7}
\]
when \(Z_s>1\); the remaining case is trivial. This convex-mixture identity gives
\[
|E_sf-E_0f|\le D(1-Z_s^{-1}).
\]
Positive-source Gaussian moment domination gives
\(1\le Z_s\le(1-sv_R)^{-1/2}=(1-\lambda)^{-1/2}\), as proved in (BT9)–(BT10). Therefore
\[
\boxed{\qquad
\frac{|E_sf-E_0f|}{s}
\le\frac{v_RD}{1+\sqrt{1-\lambda}}.
\qquad}
\tag{TB8}
\]
The factor \(\lambda\) cancels exactly using
\(1-\sqrt{1-\lambda}=\lambda/(1+\sqrt{1-\lambda})\).
This is stronger than dividing the full range by \(s\); it has no spurious \(\lambda^{-1}\) divergence. It is an absolute bound and supplies no monotonicity of \(E_sf\).

Apply (TB8) to (TB5). With the dimensionless actual range
\(a_{\tau,R}=v_RD_\Omega\),
\[
\boxed{\qquad
|\mathcal L_\tau|\le
\frac{a_{\tau,R}}{1+\sqrt{1-\lambda}}.
\qquad}
\tag{TB9}
\]
This uses both the plus and free conditional-variance bounds, not merely the upper bound \(v_\Omega\le b_0\).

## 4. Pay the range in the true critical geometry

Adding the removed exterior ferromagnetic couplings to the free block increases its zero-field two-point functions by GKS. Hence \(b_0\le\operatorname{Var}_0(U)\). The pinned SQ comparisons are
\[
F_x\asymp h_R,\qquad v_R\asymp h_R,\qquad
\chi(CR)\le C'R^3h_R.
\]
Using the same coefficient count as (BT16),
\[
v_Rb_0\le v_R\operatorname{Var}_0(U)
\le\frac{C\chi(Cr)}{r^3h_R}
\le C\rho^{-3}.
\tag{TB10}
\]
The susceptibility cutoff is kept within the original record margins, exactly as in the inherited physical-weight argument. Combining (TB6), (TB9), and (TB10) yields
\[
\boxed{\qquad
|\mathcal L_\tau|
\le\frac{v_R\min\{b_0,m_+(U)^2\}}{1+\sqrt{1-\lambda}}
\le C\rho^{-3}.
\qquad}
\tag{TB11}
\]
For comparison with a one-arm observable, set
\(m_{\tau,\Omega}^+=r^{-3}\sum_{x\in\tau}\langle\sigma_x\rangle^+_\Omega\).
The same gain comparison gives
\[
a_{\tau,R}\le C\min\{\rho^{-3},(m_{\tau,\Omega}^+)^2/h_R\}.
\tag{TB12}
\]
No decay rate for the last ratio follows from the SQ inputs used here. Equations (TB10)–(TB12) are upper budgets, not matching lower bounds. In particular they do not assert that \(\mathcal L_\tau\) is of constant size. If the actual range \(v_RD_\Omega\) tends to zero, (TB9) forces \(\mathcal L_\tau\to0\).

## 5. The nonlinear mean term must track the variance loss when Binder is small

Write the finite linear-source deficit as in (BT1), and define
\[
d_\tau=E_s(U,U)/s,\qquad e_\tau=E_s(W,U)/s,
\qquad f_\tau=E_s(W,W)/s,\qquad c_\lambda=(1-\lambda)^{-1}.
\tag{TB13}
\]
Both \(U,W\) are positive sources with frozen initial gain one. The entrywise finite-tilt comparison and its positive semidefinite matrix give
\[
0\le d_\tau,f_\tau\le c_\lambda,
\qquad 0\le e_\tau\le\sqrt{d_\tau f_\tau}\le\sqrt{c_\lambda d_\tau}.
\tag{TB14}
\]
Only the linear sources \(U,W\) enter this matrix Cauchy–Schwarz inequality. It is not applied to the nonlinear \(V\).

By the exact native identity (BT13), \(\mathcal T_{\lambda,\tau}=d_\tau-e_\tau\). Consequently
\[
\boxed{
\begin{aligned}
(\mathcal L_\tau-\mathcal H_\tau)_+
&\le d_\tau,\\
(\mathcal H_\tau-\mathcal L_\tau)_+
&\le\bigl(\sqrt{c_\lambda d_\tau}-d_\tau\bigr)_+,\\
|\mathcal H_\tau-\mathcal L_\tau|
&\le\sqrt{c_\lambda d_\tau}.
\end{aligned}}
\tag{TB15}
\]
For the last line, both \(d_\tau\) and \(e_\tau\) belong to
\([0,\sqrt{c_\lambda d_\tau}]\), since \(d_\tau\le c_\lambda\).
The same constraints give the sharper uniform one-sided budget
\[
\boxed{\qquad
d_\tau-\sqrt{c_\lambda d_\tau}
\le\mathcal T_{\lambda,\tau}\le d_\tau,
\qquad \mathcal T_{\lambda,\tau}\ge-c_\lambda/4.
\qquad}
\tag{TB15a}
\]
Indeed
\(d-\sqrt{c_\lambda d}=(\sqrt d-\sqrt{c_\lambda}/2)^2-c_\lambda/4\).
This improves the earlier lower budget \(-c_\lambda\), but supplies no positive sign. It is only a consequence of the stated matrix constraints; no claim that an actual Ising geometry attains its lower endpoint is made.

The positive-envelope proof (BT8) and the actual coefficient comparison (BT21), applied to \(d_\tau\) itself before subtracting any mixed entry, give
\[
\overline d\le C\rho^{-9/2}B_R(g),\qquad
B_R(g)=-\kappa_4(X_R(g))/V_g^2.
\tag{TB16}
\]
Here and below the bar is the prescribed uniform parent-cell average. This uses the original positive volume envelope and its physical variance. It introduces no domination of the surface-supported coefficients of \(W\).

Average (TB15), use Jensen for the square root, and use \(c_\lambda\le4/3\). The resulting joint physical bounds are
\[
\boxed{
\begin{aligned}
\overline{(\mathcal L-\mathcal H)_+}
&\le C\rho^{-9/2}B_R(g),\\
\overline{(\mathcal H-\mathcal L)_+}
&\le C\rho^{-9/4}\sqrt{B_R(g)},\\
\overline{|\mathcal H-\mathcal L|}
&\le C\rho^{-9/4}\sqrt{B_R(g)}.
\end{aligned}}
\tag{TB17}
\]
The more precise negative-part bound before substituting the Binder estimate is
\(\overline{(\mathcal H-\mathcal L)_+}\le
\sqrt{c_\lambda\overline d}-\overline d\), since \(0\le d_\tau\le c_\lambda\).

The cancellation can be resolved into the two actual conditional-mean increments, with different paid error rates. Write \(\Delta E f=E_sf-E_0f\). The identities
\(E_sU^2=E_sv_\Omega+E_sV^2\) and \(E_sWV=E_sWU\), valid in both laws, give
\[
\boxed{\qquad
\frac{\Delta E V^2}{s}=\mathcal L_\tau+c_\lambda-d_\tau,
\qquad
\frac{\Delta E(WV)}s=c_\lambda-e_\tau.
\qquad}
\tag{TB17a}
\]
Here the first linear-source increment is
\(\Delta E U^2/s=c_\lambda-d_\tau\), and the second is
\(\Delta E WU/s=c_\lambda-e_\tau\), directly from (BT1) and the unit gains. Thus the positive volume-envelope bound and matrix Cauchy–Schwarz pay
\[
\boxed{\begin{aligned}
\overline{\left|\frac{\Delta E V^2}{s}
 -(\mathcal L+c_\lambda)\right|}
&=\overline d\le C\rho^{-9/2}B_R(g),\\
0\le\overline{\left|\frac{\Delta E(WV)}s-c_\lambda\right|}
&=\overline e\le C\rho^{-9/4}\sqrt{B_R(g)}.
\end{aligned}}
\tag{TB17b}
\]
The conditional-mean square therefore contains the same variance loss \(\mathcal L\), with an averaged error of order \(B_R(g)\) at fixed \(\rho\). Its mixed term with the actual exit source removes the common Gaussian increment \(c_\lambda\), with an averaged error of order \(\sqrt{B_R(g)}\). Subtracting these particular increments gives \(\mathcal H=\mathcal L+e-d\). This identifies the source of the tracking in (TB17), rather than merely allowing an unspecified cancellation.

Combining (TB9) and (TB17) also controls the nonlinear mean response itself:
\[
\boxed{\qquad
\overline{|\mathcal H|}
\le\frac{\overline{a_{\tau,R}}}{1+\sqrt{1-\lambda}}
+C\rho^{-9/4}\sqrt{B_R(g)}.
\qquad}
\tag{TB18}
\]
Without using the Binder factor one has the uniform version
\(\overline{|\mathcal H|}\le C\rho^{-3}+c_\lambda\), because
\(|\mathcal T_{\lambda,\tau}|\le c_\lambda\). Both bounds are independent of \(R\).

## 6. The size of the unpaid separation

These bounds test an attempted proof that keeps the conditional-variance loss and discards the nonlinear mean term. Along any admitted sequence with \(B_R(g)\to0\), at the fixed \(\rho,\lambda\) under consideration, (TB17) forces
\[
\overline{|\mathcal H-\mathcal L|}\longrightarrow0.
\tag{TB19}
\]
Thus small physical Binder does not justify making \(\mathcal H\) small independently of \(\mathcal L\). It forces the two responses to track each other. If the range budget also vanishes, then both responses vanish; if it does not, no lower size or sign for either response has been established. The formulas allow complete cancellation of a nonvanishing conditional-variance loss.

At fixed \(\rho\), the general range budget \(C\rho^{-3}\) is a constant, not an \(o_R(1)\) error. The new theorem neither supplies a positive sign for \(\mathcal L\) nor separates \(\mathcal L\) from \(\mathcal H\) by a fixed positive amount. The desired (BT27) floor requires such a positive separation on a nonvanishing fraction of the prescribed cells. All contact contributions are already small by [contact-coercivity-test](contact-coercivity-test.md); the remaining issue is the full nonlocal cancellation measured here, not an unpaid contact or source-normalization factor.

The distinction between what the current inequalities pay and the missing lower estimate is quantitative:

| Quantity | Proven uniform budget | What remains unpaid |
| --- | --- | --- |
| Conditional-variance loss \(\mathcal L_\tau\) | \(\lvert\mathcal L_\tau\rvert\le a_{\tau,R}/(1+\sqrt{1-\lambda})\le C\rho^{-3}\) | A lower size or sign in the actual many-port block |
| Native difference \(\mathcal L_\tau-\mathcal H_\tau\) | \(\mathcal T_{\lambda,\tau}\ge-c_\lambda/4\) and the two-sided Binder bounds (TB17) | A positive floor on a nonvanishing fraction of cells |
| Nonlinear cancellation at vanishing Binder | \(\overline{\lvert\mathcal H-\mathcal L\rvert}=o(1)\) | Any contradiction to that tracking in the critical thick block |

The algebraic lower endpoint is still \(c_\lambda/4+\epsilon\) below a hypothetical pointwise \(+\epsilon\) response. This number measures the gap in the present bounds, not a negative response constructed in the Ising model; (BT27) itself only asks for a positive averaged part.

The variance sandwich and bounded-range tilt lemma hold at other temperatures. Exact criticality enters in (TB10), (TB12), and (TB16): unbounded pinned SQ windows supply the common gain, susceptibility and physical-variance budgets. For fixed \(\beta<\beta_c\), macroscopically separated gains are exponentially suppressed when \(R\gg\xi_\beta\), the inverse-gain source \(U\) need not satisfy (TB10) uniformly, and the physical crossed weight is cut off. This does not exclude near-critical \(r,R\ll\xi_\beta\), and no ordered phase is used.

The limits remain the free thermodynamic limit at each fixed source scale, followed by \(R\to\infty\) on SQ radii with the same prescribed \(\rho,\lambda\). The readout \(M_R\) is fixed throughout the near-block comparison. No claim about repeated strict contraction after dilating both the near and remote source is made.

The companion [thick-block-cluster-test](thick-block-cluster-test.md) uses the cancellation before applying FK tools, pays the separate positive reweight and direct-joining budgets, and tests the proposed joining comparison on the full critical thick-cube graph. Its rare-event obstruction is not a negative averaged response. The exact finite-law check in [verify_thick_block.py](../script/verify_thick_block.py) tests that FK algebra and the abstract Gram bound; it supplies no critical scale lower bound.
