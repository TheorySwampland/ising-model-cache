# A finite quadratic perturbation of the same remote readout

Status: a new matrix comparison and a uniform finite-perturbation estimate in the original Ising response. They replace the derivative defining the common Green potential by a finite change of remote ferromagnetic couplings, with error independent of the size of the killed domain. The matrix comparison also gives a genuine variance decrease for every linear source of zero initial crossed gain. Neither statement supplies the signed mixed response needed for the critical contraction.

All quantities used for the target, including the source coefficients and the native harmonic exit law, are fixed at the unperturbed state. The perturbation below is a device for measuring the response to the same \(M_R^2\); the target field remains the homogeneous nearest-neighbor free state at \(\beta_c\).

## 1. Freeze the source and its normalization

First use a finite zero-field ferromagnetic Ising model. Let
\[
M=\sum_a w_a\sigma_a,\qquad w_a\ge0,\qquad M\not\equiv0,
\quad v=\langle M^2\rangle_0>0.
\]
For \(s\ge0\) put
\[
\langle f\rangle_s
=\frac{\langle f e^{sM^2/2}\rangle_0}
       {\langle e^{sM^2/2}\rangle_0},
\qquad \lambda=sv.
\tag{Q1}
\]
The dimensionless Gibbs coupling of distinct far spins \(a,b\) increases by \(s w_aw_b\). The diagonal contribution is constant. Thus each perturbed law is still a zero-field ferromagnetic pair-interaction Ising law. No external magnetic field or phase mixture is introduced.

For the infinite-volume application, first fix \(R,r,s\), take free thermodynamic limits, and then use the same formulas. The sources have finite support and the tilting density is bounded at every such fixed scale. All the finite-volume correlation inequalities below therefore pass to this limit. The new bonds are confined to the far support; the six-neighbor conditional law at every near site is unchanged.

For any frozen linear source \(X\), write
\[
F_X(s)=\langle XM\rangle_s,\quad F_X=F_X(0),\quad
V(s)=\langle M^2\rangle_s,\quad
G_{XY}(s)=\langle XY\rangle_s.
\]
These are covariances because the laws remain spin-flip symmetric. The variance \(v\) only sets the size of the auxiliary perturbation. It does not replace the fixed outer-envelope variance in the physical Binder normalization.

## 2. A matrix comparison with the rank-one Gaussian update

Let \(S\) be a finite site set containing \(\operatorname{supp}M\) and every other source under discussion. On this set let
\[
C_s=(\langle\sigma_i\sigma_j\rangle_s)_{i,j\in S},\qquad
w=(w_i)_{i\in S},\qquad f=C_0w,
\]
\[
Q_s(i,j)=-\kappa_{4,s}(\sigma_i,\sigma_j,M,M).
\tag{Q2}
\]

**Matrix lemma.** For \(0\le s<1/v\),
\[
\boxed{
C_s\preceq C_0+\frac{s}{1-sv}\,ff^{\mathsf T}.
}
\tag{Q3}
\]
In addition, for nonnegative linear sources \(X,Y\),
\[
\boxed{
0\le G_{XY}(s)-G_{XY}(0)
\le\frac{sF_XF_Y}{1-sv},\qquad
F_X\le F_X(s)\le\frac{F_X}{1-sv}.
}
\tag{Q4}
\]
The first assertion is an order of quadratic forms and therefore covers signed linear sources. The second is a separate entrywise/positive-source assertion.

### Proof of the matrix assertion

[Ding–Song–Sun, Corollary 1.3](https://arxiv.org/pdf/2107.09243) bounds each truncated two-spin correlation in an arbitrary external field by its zero-field value, for fixed ferromagnetic couplings. Sum that inequality with \(w_iw_j\ge0\): the variance of \(M\) is maximized at zero external field. Vary the external field in any signed linear direction \(a\cdot\sigma\) and differentiate twice at zero. This proves
\[
a^{\mathsf T}Q_sa=-\kappa_{4,s}(a\cdot\sigma,a\cdot\sigma,M,M)\ge0.
\tag{Q5}
\]
This argument uses the inequality for the full Ising model, not a claim that its finite marginal is itself a pair-interaction model. The DSS entrywise field bound is not being assumed to be a covariance matrix bound.

Differentiating (Q1) gives the exact matrix equation
\[
C_s'=C_sww^{\mathsf T}C_s-\frac12Q_s.
\tag{Q6}
\]
In finite volume the covariance matrix on \(S\) is positive definite: the spin marginal has full support, so no nonzero linear spin source is almost surely constant. Hence
\[
\frac{d}{ds}C_s^{-1}
=-ww^{\mathsf T}+\frac12C_s^{-1}Q_sC_s^{-1}
\succeq-ww^{\mathsf T}.
\]
After integration,
\[
C_s^{-1}\succeq C_0^{-1}-sww^{\mathsf T}.
\]
The right side is positive definite for \(sv<1\). Inverting the order and applying the rank-one inverse formula yields (Q3). No uniform lower eigenvalue of \(C_s\) is needed. One can pass (Q3), already an inequality without inverses, through finite free volumes; fixed-set full support also follows directly from finite energy in the infinite-volume state.

### Proof of the positive-source assertion

At every \(s\), GKS and Lebowitz give
\[
0\le G_{XY}'(s)=\tfrac12\operatorname{Cov}_s(XY,M^2)
\le F_X(s)F_Y(s).
\tag{Q7}
\]
Taking \(X=Y=M\) gives \(0\le V'(s)\le V(s)^2\), and therefore
\[
V(s)\le\frac{v}{1-sv}.
\]
Taking \(Y=M\) in (Q7), integrating \(F_X'(s)\le F_X(s)V(s)\), and then integrating (Q7) proves (Q4). Source overlaps and repeated spin labels are allowed.

### A finite-perturbation Gram kernel

Set
\[
E_s=C_0+\frac{s}{1-sv}ff^{\mathsf T}-C_s.
\]
Equations (Q3)–(Q4) show both \(E_s\succeq0\) and
\[
0\le E_s(i,j)\le\frac{sF_iF_j}{1-sv}.
\]
Since \(C_s(i,i)=1\), the upper bound is an equality on the diagonal. When \(F_i>0\),
\[
K^{(\lambda)}_{ij}
=\frac{1-\lambda}{sF_iF_j}E_s(i,j),\qquad s=\lambda/v,
\tag{Q8}
\]
is consequently positive semidefinite, takes values in \([0,1]\), and has diagonal one. At fixed lattice scale,
\[
\lim_{\lambda\downarrow0}K^{(\lambda)}_{ij}
=\frac{-\kappa_{4,0}(\sigma_i,\sigma_j,M,M)}{2F_iF_j}=K_{ij}.
\]
This is an exact family constructed from the same readout and the original gains; it assumes no Gaussian scaling limit.

## 3. A six-point bound pays a uniform Taylor remainder

For frozen nonnegative linear sources \(X,Y\), the recursive Gaussian inequality (C2) in [common-green-response](common-green-response.md) gives, at each perturbed law,
\[
\begin{split}
0\le\operatorname{Cov}_s(XY,M^4)
&\le4F_X(s)\langle YM^3\rangle_s\\
&\le12F_X(s)F_Y(s)V(s).
\end{split}
\tag{Q9}
\]
For the first upper bound single out the source \(X\) in \(XYM^4\). The derivative of \(Y\) retains exactly \(G_{XY}(s)\langle M^4\rangle_s\), which is subtracted; the four derivatives of \(M\) give the remaining term. Single out \(Y\) in \(YM^3\) for the second step. This is Newman's positive-polynomial inequality, not a factorization of six-point functions. It covers repeated labels; alternatively reduce spin powers first, observing that formal differentiation only adds nonnegative terms.

Twice differentiating (Q1) gives
\[
G_{XY}''(s)
=\frac14\left[
\operatorname{Cov}_s(XY,M^4)
-2V(s)\operatorname{Cov}_s(XY,M^2)\right].
\tag{Q10}
\]
Together with (Q7) and (Q9),
\[
-F_X(s)F_Y(s)V(s)
\le G_{XY}''(s)
\le3F_X(s)F_Y(s)V(s).
\tag{Q11}
\]
In particular both ends are controlled by
\(F_XF_Yv/(1-sv)^3\). This bound retains the two crossed gains. A bound on the unsubtracted six-point moment would leave a spurious factor involving \(G_{XY}(0)\langle M^4\rangle_0\).

It also upgrades the kernel convergence following (Q8) to a scale-independent estimate:
\[
\boxed{|K^{(\lambda)}_{ij}-K_{ij}|\le\tfrac32\lambda.}
\tag{Q11a}
\]
Indeed put \(\eta_0=G_{ij}'(0)/(F_iF_j)=1-K_{ij}\in[0,1]\). Integrating (Q11) exactly gives
\[
-\frac{\lambda}{2(1-\lambda)}
\le\frac{G_{ij}(s)-G_{ij}(0)}{sF_iF_j}-\eta_0
\le\frac{3\lambda}{2(1-\lambda)}.
\]
Use \(K^{(\lambda)}_{ij}=1-(1-\lambda)[G_{ij}(s)-G_{ij}(0)]/(sF_iF_j)\) and \(0\le\eta_0\le1\). The resulting interval for the difference is
\([\lambda(\eta_0-3/2),\lambda(\eta_0+1/2)]\), proving (Q11a), including repeated labels. Every probability-weighted average has the same error budget.

## 4. The common Green potential is a finite coupling response

Use the native construction in [common-green-response, (C5)–(C9)](common-green-response.md). In each side-\(r\) cell, \(\mu\) is uniform, \(\Omega\) is the threefold buffer, and \(\omega\) is the exit law of the original walk
\(P(x,z)=F_z/\sum_{w\sim x}F_w\), started with \(\mu\). Put
\[
U=\sum_x\frac{\mu_x}{F_x}\sigma_x,\qquad
U_{\rm out}=\sum_z\frac{\omega_z}{F_z}\sigma_z,\qquad
R_U=U-U_{\rm out}.
\tag{Q12}
\]
The letter \(R_U\) denotes an observable, not the outer length \(R\). Both positive sources have initial crossed gain one, so \(F_{R_U}=0\). Their coefficients, exit law and \(F_x\) are all frozen while \(s\) changes.

Define
\[
H(s)=\langle R_UU\rangle_s,\qquad
\mathcal T_\lambda(r,R)
=-\frac{v}{\lambda}\left[H(\lambda/v)-H(0)\right],
\qquad 0<\lambda<1.
\tag{Q13}
\]
The full-exit potential satisfies
\[
N_0=\frac12Q_0(R_U,U)=-H'(0).
\tag{Q14}
\]
The last equality uses the zero initial crossed gain, not any sign of the mixed quantity.

**Finite-response lemma.** Uniformly in the volume, source scale, cell size and coefficients in (Q12),
\[
\boxed{\quad
|\mathcal T_\lambda-N_0|\le\frac{2\lambda}{1-\lambda}.
\quad}
\tag{Q15}
\]
On the critical SQ geometry, the original target-point-stopped potential therefore obeys
\[
\boxed{\quad
|\mathcal T_\lambda-N|\le\frac{2\lambda}{1-\lambda}+\frac Cr.
\quad}
\tag{Q16}
\]
The same statements hold after the prescribed uniform parent-cell average.

For the proof, write \(H=G_{UU}-G_{U_{\rm out}U}\). In (Q11) both terms lie in the same interval \([-B(s),3B(s)]\), where
\(B(s)=v/(1-sv)^3\), because both pairs have unit initial crossed gains. Hence \(|H''(s)|\le4B(s)\). The integral remainder in the first derivative, followed by \(q=sv\), is bounded by
\[
\frac4\lambda\int_0^\lambda\frac{\lambda-q}{(1-q)^3}\,dq
=\frac{2\lambda}{1-\lambda}.
\]
This proves (Q15); (Q16) uses the already paid \(0\le N_0-N\le C/r\). No signed interior Green summand was bounded separately. Doing that would generally leave the \(O(r^2)\) occupation-time budget instead of the scale-independent remainder in (Q15).

## 5. What the positive matrix loss does and does not pay

The matrix lemma proves a real finite-perturbation variance loss:
\[
\boxed{\langle R_U^2\rangle_s\le\langle R_U^2\rangle_0}
\qquad(0\le sv<1).
\tag{Q17}
\]
Indeed \(F_{R_U}=0\), so the rank-one term in (Q3) vanishes in this direction. More precisely,
\[
\mathcal T_\lambda=\frac{E_s(R_U,U)}s,
\]
and matrix Cauchy–Schwarz gives
\[
|s\mathcal T_\lambda|^2
\le
\bigl(\langle R_U^2\rangle_0-\langle R_U^2\rangle_s\bigr)
\left(\langle U^2\rangle_0+\frac{s}{1-sv}-\langle U^2\rangle_s\right).
\tag{Q18}
\]
Both factors are nonnegative. This is a magnitude bound; it gives no sign to the mixed entry \(E_s(R_U,U)\). The critical target needs a positive directional response, not only the squared loss (Q17). All of (Q3)–(Q18), apart from the SQ contact bound, hold at other temperatures as well.

The attempted critical input is audited in [critical-flux-response](critical-flux-response.md). A quadratic perturbation entirely outside a free set does not change its free finite-set flux. For the full-state Simon difference, its derivative contains a positive multiple of the identity-subtracted even covariance that must be subtracted back. In the actual critical SQ window the magnetic transfer gain has the uniform slack
\(t_c\sum_{z\sim x}F_z/F_x-1\ge1/5-O(R^{-2})\).
Thus neither the critical scalar flux nor its mere positive response forces the mixed loss in (Q13). The finite-response lemma pays the perturbation error; it does not turn that slack into an even-channel contraction.

The separate [block-projection calculation](block-projection-response.md) integrates a whole interior conditional law. It identifies the additional conditional-variance response and the difference between the nonlinear conditional boundary readout and \(U_{\rm out}\). An explicit nearest-neighbor cycle shows why a uniform strict factor does not follow from conditional integration alone, even when that boundary comparison is exact. Its physical weight is separately shown to vanish; it is not a counterexample to the critical bulk target.

## 6. The remaining lower bound and its physical transfer

The chosen derivative target remains (C20): for one fixed \(\rho>0\), on unbounded critical SQ scales,
\[
-\tfrac12\overline{\operatorname{Cov}(B_GU,M_R^2)}
\ge\delta\,\eta_{\rm in}(\rho R,R)+o(1),\qquad\delta>0.
\tag{Q19}
\]
All contact and occupation replacements in this statement have already been paid. This note makes available the following sufficient finite-step test for the same directional loss:
\[
\overline{\mathcal T_\lambda(\rho R,R)}
\ge\delta\,\eta_{\rm in}(\rho R,R)
+\frac{2\lambda}{1-\lambda}+o(1)
\tag{Q20}
\]
for one fixed \(0<\lambda<1\). By (Q15) and the common-Green contact estimate, (Q20) implies (Q19). Neither lower bound is proved here. The explicit Taylor budget cannot be omitted or called \(o_R(1)\) when \(\lambda\) is fixed.

There is also a direct acceptance check on any future finite-step estimate. Since
\[
D_{\rm in}=N_0+\tfrac12Q_0(U_{\rm out},U),\qquad
Q_0(U_{\rm out},U)\ge0,
\]
an averaged lower bound \(\overline{\mathcal T_\lambda}\ge2\lambda/(1-\lambda)+\epsilon\) on infinitely many scales would give \(\overline D_r\ge\epsilon\). The already proved physical-weight lemma then gives
\[
B_R(g)\ge c\rho^3\epsilon
\]
for the original fixed smooth outer source \(g\). Deleting a fixed small fraction of near-diagonal pairs preserves a positive gap, and inherited tightness and moment convergence then produce a non-Gaussian subsequence. This implication uses no special form of a hypothetical Gaussian covariance and therefore does not restrict attention to a positive Coulomb-amplitude branch.

In the actual critical geometry, \(v_R=\langle M_R^2\rangle\asymp h_R\): the upper bound follows by the broad coefficient count and SQ susceptibility bound; retaining two separated patches inside the positive far profile gives the lower bound. Thus \(s=\lambda/v_R\) is a controlled perturbation in units of the far variance. The original near-to-far gains and the outer variance still satisfy \(F_x\asymp h_R\) and \(V_R(g)\asymp h_R\) on arbitrarily large records. This is where exact criticality pays macroscopic weight and arbitrarily large observation scales; (Q17) by itself is not critical strictness.

At a fixed \(\beta<\beta_c\), the bounds \(1\le F_X(s)/F_X\le(1-\lambda)^{-1}\) show that a fixed \(\lambda<1\) cannot restore an exponentially suppressed crossed gain. The inherited separated-source Wick weight remains negligible for \(R\gg\xi_\beta\), even if the gain-normalized quantities in (Q13) are order one. Near-critical \(r,R\ll\xi_\beta\) is not excluded; no ordered phase is used.

The limit order is: free thermodynamic limit at fixed lattice parameters; fix \(\rho>0\) and \(0<\lambda<1\); then \(R\to\infty\) along SQ records. Choosing \(\lambda\uparrow1\) depending on \(R\) is not justified by these uniform small-step estimates. The far source is unchanged during the near comparison. A simultaneous dilation changes \(M_R\), and no comparison between the resulting mixed losses, or arbitrarily long uniform iteration, has been proved.
