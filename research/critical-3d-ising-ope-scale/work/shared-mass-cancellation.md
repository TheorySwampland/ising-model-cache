# The actual fluctuation cost of retained shared-cluster mass

Status: a proved quantitative test of the shared-mass concentration attempt. It retains the original FK law at each point of the complete tilt, and the unconditioned centering after the mass cutoff. A constant retained collision mass is not a constant fourth deficit: on any hypothetical small-Binder sequence, two particular near-source FK fluctuation terms must consume that collision mass to within an explicit exponential cutoff error and an error proportional to the physical Binder quantity. The native crossed deficit has a separate square-root Binder budget. No small-Binder sequence is asserted to exist, and no positive floor in (BT27) is proved.

The companion [shared-mass-concentration](shared-mass-concentration.md) attempts to force concentration of the shared masses without counting geometric exits. This note inserts that quantity into the complete response and pays the actual cancellation terms. The identities used for bookkeeping are not claimed as additional progress.

## 1. Keep the original centering after truncation

Use exactly the sources and free critical state of [weighted-cluster-tail](weighted-cluster-tail.md). The far source \(M=M_R\), the positive ratio \(\rho\), the tilt parameter \(0<\lambda\le1/4\), and every coefficient of \(U,W\) are fixed. Write
\[
v=\langle M^2\rangle_0,\qquad s=\lambda/v,\qquad
g=(1-\lambda)^{-1},\qquad g_u=(1-uv)^{-1},\qquad 0\le u\le s.
\]
The FK law \(\phi_u\) includes all actual remote pair couplings \(u w_aw_b\). In one cell suppress the cell index and put
\[
A=A_{UU}=\sum_CU_C^2,\qquad S=\sum_Cm_C^2,\qquad
Z=A_{UM}=\sum_C U_Cm_C,\qquad K_c=K_{UU}=\sum_C(U_Cm_C)^2.
\tag{SC1}
\]
Thus \(K_c\) measures the collision of two samples of the **shared** near/far mass; it is not a cluster count. Also set
\[
f=f_U(u)=E_{\phi_u}Z,\qquad v_u=E_{\phi_u}S,
\qquad H=H_{UU}=AS+2(Z^2-K_c).
\]
The centered pointwise fluctuation cost and its residual are
\[
b(u,\omega)=(Z-f)^2+\frac12A(S-v_u),\qquad
h(u,\omega)=K_c-b(u,\omega).
\tag{SC2}
\]
The second summand of \(b\) is a signed pointwise quantity. Its full-law expectation is a nonnegative covariance by FK association; no sign is asserted after conditioning on a cutoff event.

Let
\[
q_{XY}(u)=-\frac12\kappa_{4,u}(X,Y,M,M).
\]
The actual weighted cluster identity [weighted-cluster-budget, (WC4)](weighted-cluster-budget.md) gives
\[
E_{\phi_u}h=q_{UU}(u),\qquad
E_{\phi_u}b=\operatorname{Var}_{\phi_u}Z
  +\frac12\operatorname{Cov}_{\phi_u}(A,S).
\tag{SC3}
\]
Both terms on the second right side are nonnegative. In particular
\(0\le E b\le E K_c\), since \(q_{UU}\ge0\). This is the joint budget; the two costs are not bounded separately by unrelated constants and then added.

Retain precisely the event from (WT14), (WT20):
\[
P=\frac{vA}{K'},\qquad Q=\frac{S}{gv},\qquad
\mathcal G_L=\{P\le L,\ Q\le L\},
\]
where \(K'=\max\{1,v\langle U^2\rangle_0,v\langle WU\rangle_0\}+\lambda g\).
Define the actual tilted averages
\[
\mathcal K_{\tau,L}=\frac1s\int_0^s E_{\phi_u}[K_c\mathbf1_{\mathcal G_L}]\,du,
\qquad
\mathcal C_{\tau,L}=\frac1s\int_0^s E_{\phi_u}[b\mathbf1_{\mathcal G_L}]\,du.
\tag{SC4}
\]
The original \(f\) and \(v_u\) in (SC2) are retained. The restricted measure is not renormalized, and neither center is replaced by a conditional mean.

## 2. A tail bound for the entire cancellation residual

The cutoff in (WT21) controls the response score. Here its moment tool also controls the distinct residual \(h\), including the centered shared-mass variance.

First, conditional Jensen and the positive-source Gaussian moment bound give, for every integer \(k\ge0\),
\[
E_{\phi_u}P^k\le(2k-1)!!,\qquad
E_{\phi_u}Q^k\le(2k-1)!!,
\]
with \((-1)!!=1\). For example, \(A^k\le E_\varepsilon[U^{2k}\mid\omega]\), and \(\langle U^2\rangle_u\le K'/v\). The other estimate uses \(S^k\le E_\varepsilon[M^{2k}\mid\omega]\) and \(v_u\le gv\). Nonnegative series summation yields
\[
E_{\phi_u}e^{P/4},\ E_{\phi_u}e^{Q/4}\le\sqrt2,
\qquad
\phi_u(\mathcal G_L^c)\le2\sqrt2e^{-L/4}.
\tag{SC5}
\]

All shared masses are nonnegative. Hence
\[
J:=Z^2-K_c\ge0,\qquad
Z^2\le H,
\]
where the latter follows from
\(H-Z^2=(AS-K_c)+(Z^2-K_c)\ge0\).
Writing \(h=-J+2fZ-f^2-A(S-v_u)/2\), and using \(f\le g\), gives the pointwise bound
\[
\begin{split}
|h|
&\le J+2fZ+f^2+\frac12A(S+v_u)\\
&=\frac12(H+v_uA)+2fZ+f^2\\
&\le\frac32(H+v_uA)+2g^2.
\end{split}
\tag{SC6}
\]
Here \(2fZ\le Z^2+f^2\le H+f^2\). This estimate keeps the reweighting contribution together with the mass-variance contribution.

The weighted exponential estimate (WT19), applied separately to \(P,Q\), gives
\[
E_{\phi_u}[(H+v_uA)\mathbf1_{\mathcal G_L^c}]
\le8\sqrt2\,[gK'+5g^2]e^{-L/4}.
\]
Combining this with (SC5)--(SC6) proves, uniformly over the actual tilt interval,
\[
\boxed{\quad
E_{\phi_u}[|h|\mathbf1_{\mathcal G_L^c}]
\le\delta_{\tau,L}:=
4\sqrt2\,[3gK'+16g^2]e^{-L/4}.
\quad}
\tag{SC7}
\]
In the pinned critical SQ geometry, \(K'\le C\rho^{-3}\), so one may use a common
\(\delta_{\rho,L}\le C\rho^{-3}e^{-L/4}\) for all cells and radii. This is a bound under the original tilted FK weights, not a conditional FK association statement.

## 3. The diagonal finite response bounds the integrated fourth deficit

Let
\[
d_\tau=E_s(U,U)/s,\qquad
\mathcal Q_{XY}=\frac1s\int_0^s q_{XY}(u)\,du.
\]
The unit initial crossed gain, the exact derivative
\(\partial_u\langle U^2\rangle_u=f_U(u)^2-q_{UU}(u)\), and
\(s^{-1}\int_0^s g_u^2\,du=g\) give
\[
\boxed{\quad
d_\tau=\frac1s\int_0^s
\bigl[g_u^2-f_U(u)^2+q_{UU}(u)\bigr]du,
\qquad 0\le\mathcal Q_{UU}\le d_\tau.
\quad}
\tag{SC8}
\]
Every term in the integrand is nonnegative: \(f_U(u)\le g_u\) follows from (Q4), and \(q_{UU}\ge0\) from Lebowitz. Thus no cancellation inside this integral is used to claim the upper bound.

For completeness, the physical bound on \(\overline d\) follows directly from the diagonal lemma (BT8), not by reversing the implication (BT22). Let \(B_R\) denote the Binder quantity of the same fixed positive smooth outer envelope in (BT15)--(BT21). Put
\[
A_\tau=\sqrt v\,U_\tau,\qquad B=M/\sqrt v,\qquad
Y_\tau=\alpha A_\tau+B,\qquad \alpha=c_0\rho^{9/4},
\]
with the fixed small \(c_0\) chosen in (BT17). The critical source and susceptibility estimates give
\(\operatorname{Var}A_\tau\le C_0\rho^{-3}\),
\(\langle A_\tau B\rangle=\operatorname{Var}B=1\), and hence
\(\operatorname{Var}Y_\tau\le9/4\).
Apply [tilt-binder-transfer, (BT8)](tilt-binder-transfer.md) with \(X=U_\tau\), \(a=\alpha v\), and dimensional envelope \(aU_\tau+M=\sqrt vY_\tau\). The resulting bound is
\[
0\le d_\tau\le
\frac{\sqrt{1-\lambda}}
 {12\alpha^2(1-\lambda\operatorname{Var}Y_\tau)^{3/2}}
[-\kappa_4(Y_\tau)].
\tag{SC9}
\]
The denominator has \(1-\lambda\operatorname{Var}Y_\tau\ge7/16\). For the term with \(k\ge1\) near labels in the expansion of \(-\kappa_4(Y_\tau)\), uniform cell averaging bounds its coefficient array by
\(C\rho^{-3(k-1)}R^{-12}h_R^{-2}\), as in (BT20). The far-only term has the same bound without the \(\rho\) factor. The outer envelope has a positive plateau and variance comparable to \(h_R\). Entrywise nonnegativity of the fourth deficit therefore yields
\[
\begin{split}
\alpha^{-2}\overline{[-\kappa_4(Y_\tau)]}
&\le C B_R\bigl[
\alpha^{-2}+4\alpha^{-1}+6\rho^{-3}
  +4\alpha\rho^{-6}+\alpha^2\rho^{-9}\bigr]\\
&\le C\rho^{-9/2}B_R.
\end{split}
\]
Combining with (SC9) proves
\[
\boxed{\qquad
0\le\overline{\mathcal Q_{UU}}\le\overline d
\le C\rho^{-9/2}B_R.
\qquad}
\tag{SC10}
\]
Only volume-supported positive sources occur in this coefficient comparison. There is no coefficientwise domination of \(W\) by a volume envelope.

## 4. The retained collision mass has a paid fluctuation cost

Equations (SC3)--(SC4) and the tail estimate (SC7) give
\[
\mathcal Q_{UU}
=\mathcal K_{\tau,L}-\mathcal C_{\tau,L}+r_{\tau,L},
\qquad |r_{\tau,L}|\le\delta_{\tau,L}.
\]
Use (SC8) before averaging cells. This proves the localized joint comparison
\[
\boxed{\qquad
-\delta_{\tau,L}\le
\mathcal K_{\tau,L}-\mathcal C_{\tau,L}
\le d_\tau+\delta_{\tau,L}.
\qquad}
\tag{SC11}
\]
In particular,
\[
\boxed{\qquad
-\delta_{\rho,L}\le
\overline{\mathcal K_{\tau,L}-\mathcal C_{\tau,L}}
\le C\rho^{-9/2}B_R+\delta_{\rho,L}.
\qquad}
\tag{SC12}
\]
This is the test used below. The retained reweighting term may have either sign, but its exact full-law center and its entire discarded tail have been paid. No replacement variance under \(\phi_u(\,\cdot\mid\mathcal G_L)\) occurs.

Since \(\mathcal Q_{UU}\ge0\), the same tail estimate also gives
\[
0\le\overline{(\mathcal K_{\tau,L}-\mathcal C_{\tau,L})_+}
\le\overline{|\mathcal K_{\tau,L}-\mathcal C_{\tau,L}|}
\le C\rho^{-9/2}B_R+\delta_{\rho,L}.
\tag{SC12a}
\]
Thus cancellation between different cells cannot hide a positive retained residual in the small-Binder test.

## 5. Insert the native crossed response as well

The fourth-deficit matrix \(q_{XY}(u)\) is positive semidefinite. Indeed, apply the finite-tilt matrix comparison (Q3) to the law at \(u\), divide by a further tilt increment, and let that increment decrease to zero. Its limit is
\(f_X(u)f_Y(u)-\tfrac12\operatorname{Cov}_u(XY,M^2)=q_{XY}(u)\).
The auxiliary law remains zero-field and ferromagnetic, so the same comparison applies. Consequently
\[
0\le q_{WU}(u)\le\sqrt{q_{UU}(u)q_{WW}(u)}
\le g\sqrt{q_{UU}(u)},
\]
where \(q_{WW}\le f_W(u)^2\le g^2\). Averaging first in \(u\) and then in cells gives
\[
\boxed{\qquad
0\le\overline{\mathcal Q_{WU}}
\le g\sqrt{\overline{\mathcal Q_{UU}}}
\le g\sqrt{\overline d}
\le C\rho^{-9/4}\sqrt{B_R}.
\qquad}
\tag{SC13}
\]
This uses the full law before the cutoff; it asserts no matrix positivity for a conditionally sampled configuration.

Let the actual finite-tilt gain drift be
\[
\mathcal A_\tau=\frac1s\int_0^s f_U(u)[f_W(u)-f_U(u)]\,du.
\]
The full response (WC6), together with (SC11), is
\[
\mathcal T_{\lambda,\tau}
=\mathcal A_\tau+
\mathcal K_{\tau,L}-\mathcal C_{\tau,L}
-\mathcal Q_{WU}+r_{\tau,L},
\qquad |r_{\tau,L}|\le\delta_{\tau,L}.
\tag{SC14}
\]
Both joining and reweighting are included. The equality only identifies which terms have to be compared; it is not a lower estimate by itself.

There is also a paid bound on the gain drift in a possible small-Binder regime. The finite matrix estimate [thick-block-budget, (TB15)](thick-block-budget.md) gives
\(\overline{|\mathcal T|}\le\sqrt{g\,\overline d}\).
Using \(\mathcal A=\mathcal T-\mathcal Q_{UU}+\mathcal Q_{WU}\), (SC8), and (SC13) yields
\[
\overline{|\mathcal A|}
\le(\sqrt g+g)\sqrt{\overline d}+\overline d.
\tag{SC15}
\]
Thus all native crossed terms have been retained. On a hypothetical sequence with \(B_R\to0\), they tend to zero at fixed \(\rho,\lambda\). They cannot silently be discarded at finite \(R\).

## 6. The actual concentration test and the remaining margin

Apply the preceding estimates to the concentration attempt in the companion note. Suppose, even more strongly than its proved lower estimate, that the actual retained collision mass obeyed
\[
\overline{\mathcal K_{\tau,L}}\ge\kappa>0
\]
on an unbounded sequence, for some fixed cutoff \(L\). Equations (SC11)--(SC12) then force
\[
\overline{\mathcal C_{\tau,L}}
\ge\kappa-C\rho^{-9/2}B_R-\delta_{\rho,L}.
\tag{SC16}
\]
If \(B_R\) were to tend to zero, enlarge the fixed cutoff if necessary so that \(\delta_{\rho,L}\le\kappa/4\); the lower bound on \(\mathcal K_{\tau,L}\) is preserved because \(K_c\ge0\) and the retained events increase with \(L\). For all sufficiently large radii on that hypothetical sequence, the actual retained fluctuation cost is at least \(\kappa/2\). More precisely it tracks the retained collision mass with error at most \(C\rho^{-9/2}B_R+\delta_{\rho,L}\). The two terms doing so are exactly
\[
\frac1s\int_0^sE_{\phi_u}\!\left[
\mathbf1_{\mathcal G_L}(Z-f_U(u))^2\right]du,
\qquad
\frac1{2s}\int_0^sE_{\phi_u}\!\left[
\mathbf1_{\mathcal G_L}A_{UU}(S-v_u)\right]du.
\]
They measure fluctuations of the total shared mass and reweighting by the far cluster square mass. This conclusion neither asserts that either individual term has a constant lower bound in the actual critical model nor asserts the existence of a vanishing-Binder sequence. It identifies the necessary cancellation under that still-unexcluded alternative, with original weights and a controlled cutoff error. The cross deficit in (SC13) is then only of order \(\sqrt{B_R}\); it is the near fluctuation/reweight pair that must consume a putative constant collision contribution.

Consequently a concentration estimate alone, even one of constant scale, does not leave a positive response in this calculation. To obtain (BT27) from (SC14), the retained **difference**, including \(\mathcal A_\tau-\mathcal Q_{WU}\), must have a positive-part average exceeding the chosen cutoff error by a fixed constant. Bounds on \(\mathcal K_{\tau,L}\) alone have left that entire constant-order margin unpaid. The already available lower bound \(\mathcal T\ge-g/4\) remains the strongest unconditional signed lower bound used here, and the available lower bound for its positive-part average remains zero.

There is a sharper success diagnostic before the native subtraction: if one could prove
\(\overline{(\mathcal K_{\tau,L}-\mathcal C_{\tau,L})_+}\ge\epsilon>\delta_{\rho,L}\), then (SC12a) would already imply a positive physical Binder floor of order
\(\rho^{9/2}(\epsilon-\delta_{\rho,L})\). This is a conditional consequence of a genuinely separated mass/fluctuation estimate, not a proved gap and not an assertion that the native response has the same sign. The current concentration estimate does not provide that separation.

The cutoff has therefore been used to remove a real uncontrolled tail from this comparison; it has not converted concentration into a fourth-deficit lower bound. The missing effect has constant scale at fixed \(\rho,\lambda\), rather than being an error that disappears merely by increasing \(R\).

## 7. Limit and scope

The source supports are finite at each lattice scale. Derive the finite-law moment and matrix inequalities first and pass to the infinite-volume free state at fixed \(R,u\); the frozen infinite-volume gains are used as unit gains only in that limit. Then fix \(\rho>0\), \(\lambda>0\), and a desired cutoff error, choose \(L\), and let \(R\) grow along the pinned critical SQ scales. All cutoff estimates are uniform over the actual tilt interval before averaging.

Exact criticality is used in the uniform \(K'\le C\rho^{-3}\) budget and the positive-volume comparison proving (SC10). At fixed \(\beta<\beta_c\) with \(R\gg\xi(\beta)\), the corresponding inverse-gain budget need not stay bounded and the original separated physical Wick weight is cut off. The argument permits \(r,R\ll\xi(\beta)\). It uses no ordered state, critical exponent, CFT spectrum, or unproved strict scale iteration. It keeps the near-pair identity contribution subtracted throughout.

The exact [shared-mass audit](../script/verify_shared_mass.py) is an algebra check in a finite Ising law; it does not supply a critical bulk concentration estimate. All older units remain read-only, and the backend input remains the version fixed by `input/source.md`.
