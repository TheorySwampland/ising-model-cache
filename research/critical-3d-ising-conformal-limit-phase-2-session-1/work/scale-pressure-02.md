# A positive pair angle and the original scale drift

Date: 2026-10-27 (Asia/Shanghai). This note continues the exact Poisson source of `symmetry-01.md`, using the established Phase 1 signed positive-field covariance order, with a conditional-projection presentation in `normalization-02.md`. The finite-mesh statements concern the prescribed critical free Ising law itself. The new identities and conditional implications have complete author-level derivations below; no independent review or historical priority is claimed.

**Source correction.** The full signed envelope comparison, including positive-field Loewner monotonicity, was already proved in [Phase 1 `fourth-cumulant-matrix-and-field-comparison.md`, Section 3](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), frozen blob `0737ca3d32e3fbb2078b86e61830b2560bdb92c7`. It is an inherited input here. The pressure, pair-angle, and scale deductions below retain their stated scope.

## 1. Result and scope

The centered gradient-covariance loss under a positive Poisson tilt is nonnegative. More precisely, its ratio to the scalar susceptibility loss is the mean dot product of two spherical directions under a genuine positive pair measure. The established Loewner comparison proves that this mean lies in \([0,1]\), despite individual dot products having either sign.

This gives an exact finite-strength scale equation in which the unpaid term is one explicit angular selection error. A future resolvent expresses the original logarithmic-scale derivative in terms of that error. At fourth order the pair measure is an actual positive four-spin-defect marginal. A persistent strict angular surplus forces a quantitative decay of the fourth defect, while a persistent strict angular shortfall is incompatible with a bounded positive-bump variance. These are conditional criteria and an obstruction, not estimates of the actual angle at criticality.

No exponent, fixed amplitude, non-Gaussian floor, unique field limit, or conformal invariance is established here. In particular, the angle is not replaced by its stationary target value.

## 2. Definitions in the original law

Keep

\[
\frac12<\Delta<1,\qquad s=3-\Delta,\qquad
\lambda=s(3-s),\qquad c>0.
\tag{S1}
\]

These are prescribed construction parameters. For \(q=(z,r)\in\mathbb H^4\), set

\[
w_{a,q}(x)=ca^s\left(\frac{2r}{r^2+|ax-z|^2}\right)^s,
\qquad X_a(q)=\sum_xw_{a,q}(x)\sigma_x.
\tag{S2}
\]

Every source and every fixed parameter derivative is absolutely summable at fixed \(a>0\). All expectations below are in the original infinite-volume free state or its actual density \(e^{tX_a(q)}/Ee^{tX_a(q)}\). Write

\[
p_a(q,t)=\log Ee^{tX_a(q)},\quad
V_a(q)=EX_a(q)^2,\quad
\mathscr H_a(q,t)=\frac{t^2}{2}V_a(q)-p_a(q,t).
\tag{S3}
\]

Thus \(\mathscr H=t^2\mathcal D\), where \(\mathcal D\) is the normalized pressure deficit in `symmetry-02.md`. Take \(t>0\) unless a continuous value at zero is specified. The positive-source Lee--Yang product or the usual Gaussian upper bound gives \(\mathscr H\geq0\).

Use the orthonormal frame \(E_0=r\partial_r\), \(E_i=r\partial_{z_i}\), and the four-vector

\[
u_0(q;x)=\frac{|ax-z|^2-r^2}{r^2+|ax-z|^2},\qquad
u_i(q;x)=\frac{2r(ax_i-z_i)}{r^2+|ax-z|^2}.
\tag{S4}
\]

Then \(|u|=1\), \(E_\alpha w=s w u_\alpha\), and
\(\Delta_H X_a=-\lambda X_a\). Put \(Y_\alpha=E_\alpha X_a\).

For the spin covariance under the actual field \(tw\), define

\[
K_t(x,y)=\operatorname{Cov}_0(\sigma_x,\sigma_y)
-\operatorname{Cov}_{tw}(\sigma_x,\sigma_y).
\tag{S5}
\]

There are two different positivity inputs:

* Every entry of \(K_t\) is nonnegative, by the fixed-pair field comparison.
* \(K_t\) is positive semidefinite on arbitrary signed summable sources, by the established Phase 1 envelope comparison, Section 3 cited above, and its summable-source passage presented in `normalization-02.md`, (G10)--(G14).

Both pass to this infinite summable source by the exhaustion and truncation argument in that note. Neither statement discards a tilted mean.

## 3. The instantaneous positive pair measure

The scalar susceptibility loss is

\[
\mathscr H_{tt}=V_a-\operatorname{Var}_{tw}X_a
=\sum_{x,y}w_xw_yK_t(x,y)\geq0.
\tag{S6}
\]

Whenever it is nonzero, define the probability measure

\[
\boxed{\Pi_{a,q,t}(x,y)
=\frac{w_xw_yK_t(x,y)}{\mathscr H_{tt}}.}
\tag{S7}
\]

It is symmetric and retains the exact positive magnetic background. It differs from the integrated covariance-loss measure \(\widehat\nu_t\) in `symmetry-02.md`; no identification of those two experiments is made.

The complete centered gradient loss is

\[
\begin{aligned}
\mathscr L_a(q,t)
&=\sum_{\alpha=0}^3
\{\operatorname{Var}_0Y_\alpha-
\operatorname{Var}_{tw}Y_\alpha\}\\
&=s^2\sum_{x,y}w_xw_y\,u(q;x)\cdot u(q;y)K_t(x,y).
\end{aligned}
\tag{S8}
\]

Define \(\eta_a(q,t)=\Pi_{a,q,t}[u(x)\cdot u(y)]\). Loewner positivity gives \(\mathscr L_a\geq0\); entrywise positivity and \(u(x)\cdot u(y)\leq1\) give \(\mathscr L_a\leq s^2\mathscr H_{tt}\). Therefore

\[
\boxed{0\leq\eta_a(q,t)\leq1,\qquad
\mathscr L_a=s^2\eta_a\mathscr H_{tt}.}
\tag{S9}
\]

If the denominator is zero, all terms in its nonnegative sum vanish, hence \(\mathscr L_a=0\); setting \(\eta_a=0\) preserves the last equality. This convention is unnecessary at a nontrivial fixed-mesh positive source, but handles degeneracy without division.

The sign of the dot product was not removed term by term. It is the PSD quadratic-form sum in (S8) that pays its nonnegative average. This is where the established signed-field comparison enters the angular derivation.

## 4. An exact positive pressure equation

For any finite mesh, differentiation of the original tilted normalizer gives

\[
\Delta_Hp_a=-\lambda t\,p_{a,t}
+t^2\sum_\alpha\operatorname{Var}_{tw}Y_\alpha,
\qquad
\Delta_HV_a=-2\lambda V_a+2\sum_\alpha EY_\alpha^2.
\tag{S10}
\]

The first identity uses centered covariances. In particular the gradient mean square has already been subtracted by taking \(\log M\); it cannot be dropped in an identity for \(M\) or for uncentered energy. Since the zero-field means of the linear sources vanish, substitution in (S3) yields

\[
\boxed{
(\Delta_H+\lambda t\partial_t)\mathscr H_a
=t^2\mathscr L_a
=s^2\eta_a t^2\mathscr H_{a,tt}\geq0.
}
\tag{S11}
\]

Thus, also exactly,

\[
0\leq(\Delta_H+\lambda t\partial_t)\mathscr H_a
\leq s^2t^2\mathscr H_{a,tt}.
\tag{S12}
\]

This holds before any limiting field or bounded-variance hypothesis. The positive source law, the centered directional loss, and the source-strength derivative all remain in the formula.

One useful interpretation is that the source functional
\(h\mapsto\tfrac12 h^TC_0h-\log E e^{h\cdot\sigma}\)
is convex on the nonnegative field orthant: its Hessian is \(C_0-C_h\succeq0\). Equation (S11) is its exact chain rule along the Poisson source, whose individual coordinates solve the same hyperbolic eigen-equation. This interpretation does not imply convexity for arbitrary mixed fields.

## 5. All-strength scalar response and the original scale equation

For each fixed positive source, the Lee--Yang product used in `symmetry-01.md` is

\[
M(t)=e^{bt^2}\prod_j(1+r_jt^2),\quad
b\geq0,\quad r_j\geq0,\quad\sum_jr_j<\infty.
\tag{S13}
\]

Consequently

\[
\mathscr H(t)=\sum_j\{r_jt^2-\log(1+r_jt^2)\},
\quad
\mathscr H_t=2t^3\sum_j\frac{r_j^2}{1+r_jt^2},
\]

\[
\mathscr H_{tt}=2t^2\sum_j
\frac{r_j^2(3+r_jt^2)}{(1+r_jt^2)^2}.
\tag{S14}
\]

The Gaussian factor cancels from all these deficits. At a nonzero deficit set

\[
\vartheta_a(q,t)=\frac{t\mathscr H_{tt}}{\mathscr H_t}.
\]

It is a positive weighted average of \((3+x)/(1+x)\), so

\[
\boxed{1\leq\vartheta_a(q,t)\leq3.}
\tag{S15}
\]

This is an all-strength identity and bound, not a small-\(t\) truncation.

Now fix \(q_*=(0,1)\), put \(a=e^{-\ell}\), and abbreviate
\(\mathscr H(\ell,t)=\mathscr H_{e^{-\ell}}(q_*,t)\).
The exact scale relation \(X_a(0,r)=X_{a/r}(0,1)\) gives

\[
\boxed{
\mathscr H_{\ell\ell}-3\mathscr H_\ell
=t\mathscr H_t\{s^2\eta(\ell,t)\vartheta(\ell,t)-\lambda\}
+\varepsilon(\ell,t),
}
\tag{S16}
\]

where \(\varepsilon=-\Delta_z\mathscr H_a(q_*,t)\). The original-center analytic estimate in `symmetry-01.md` gives, for every fixed \(T\),

\[
\sup_{|t|\leq T}|\varepsilon(\ell,t)|
\leq C_Te^{-\gamma e^\ell}.
\tag{S17}
\]

For completeness, this also applies to \(p=\log M\): for real \(t\), spin-flip symmetry gives \(M\geq1\), and the first two center derivatives of \(\log M\) are sums of exponentially small center derivatives of \(M\), divided by powers of \(M\). Fixed \(t\)-derivatives cause at most \(\exp(C_Ta^{-\Delta})\) growth at fixed mesh; since \(\Delta<1\), the same \(e^{-\gamma/a}\) estimate survives with a smaller \(\gamma\). The variance coefficient is controlled by the same differentiation. No scale-uniform covariance estimate is needed for (S17).

The angular value that would cancel the scale drift is therefore

\[
\boxed{
\eta_*(\ell,t)=\frac{\lambda}{s^2\vartheta(\ell,t)}
=\frac{\Delta}{s\vartheta(\ell,t)},
\qquad
\frac{\Delta}{3s}\leq\eta_*\leq\frac{\Delta}{s}.
}
\tag{S18}
\]

Both \(\eta\) and \(\eta_*\) are bounded positive quantities, but no ordering between them has been established. The trace positivity in (S11) does not provide that ordering.

## 6. A future resolvent with all real meshes retained

Assume the single positive-bump hypothesis (P17) of `symmetry-01.md`, on **every** sufficiently small real mesh with the normalization (S1). The proved tail/derivative extension there gives locally uniform bounds on \(\mathscr H\), its first two scale derivatives, and its fixed source-strength derivatives. The quantifier over real meshes is essential here.

Put

\[
\mathscr A(\ell,t)
=t\mathscr H_t(\ell,t)
\{s^2\eta(\ell,t)\vartheta(\ell,t)-\lambda\}.
\tag{S19}
\]

Multiply (S16) by \(e^{-3\ell}\) and integrate to infinity. Boundedness of \(\mathscr H_\ell\) makes the boundary term at infinity zero. The exact consequence is

\[
\boxed{
\mathscr H_\ell(\ell,t)
=-\int_0^\infty e^{-3v}\mathscr A(\ell+v,t)\,dv
-\int_0^\infty e^{-3v}\varepsilon(\ell+v,t)\,dv.
}
\tag{S20}
\]

The second integral is still \(O_T(e^{-\gamma e^\ell})\). In particular:

* Absolute integrability of \(\mathscr A(\cdot,t)\) on the actual scale tail gives absolute integrability of \(\mathscr H_\ell\), hence convergence of this pressure deficit.
* If \(\mathscr A(\cdot,t)\) has either fixed sign on a tail, (S20) makes \(\mathscr H\) monotone up to an integrable error. Its boundedness and nonnegativity again give a limit.

For the second assertion, subtract an antiderivative of the exponentially small term; the resulting derivative has the claimed sign. If the same inputs hold at each \(t\) in an interval, the already paid uniform derivative bounds give local uniform convergence of the deficits there.

These statements concern \(\mathscr H\). Convergence of \(V_a\) is still separately needed to reconstruct convergence of \(M_a=\exp(t^2V_a/2-\mathscr H_a)\). Neither a pressure-deficit limit nor the above one-source MGF consequence proves joint field-law uniqueness.

## 7. The actual fourth-defect angle

Let

\[
\mathcal K_a(q)=-\kappa_4(X_a(q),X_a(q),X_a(q),X_a(q))\geq0,
\]

\[
\mathcal J_a(q)
=-\sum_{\alpha=0}^3\kappa_4(X_a,X_a,Y_\alpha,Y_\alpha).
\tag{S21}
\]

The fixed-pair fourth PSD form, summed with the nonnegative two base weights, gives \(\mathcal J_a\geq0\). Entrywise nonnegativity of \(-\kappa_4(\sigma_{x_1},\ldots,\sigma_{x_4})\), including repeated sites, gives \(\mathcal J_a\leq s^2\mathcal K_a\).

More explicitly, form the actual positive probability measure

\[
\rho_{a,q}(x_1,x_2,x_3,x_4)
=\frac{\prod_{j=1}^4w_{a,q}(x_j)
[-\kappa_4(\sigma_{x_1},\ldots,\sigma_{x_4})]}{\mathcal K_a(q)}.
\tag{S22}
\]

It retains all repeated occurrences. Define

\[
\eta_0(a,q)=E_{\rho_{a,q}}[u(q;x_3)\cdot u(q;x_4)]
=\frac{\mathcal J_a}{s^2\mathcal K_a}\in[0,1].
\tag{S23}
\]

This is the \(t\downarrow0\) limit of (S7)--(S9):
\(K_t(x,y)=\tfrac12t^2[-\kappa_4(\sigma_x,\sigma_y,X_a,X_a)]+O(t^4)\).
At fixed mesh all Taylor expansions are justified by boundedness of the sources.

Since \(\mathscr H=\mathcal K_at^4/24+O(t^6)\), (S11) gives the exact identity

\[
\boxed{(\Delta_H+4\lambda)\mathcal K_a
=12\mathcal J_a.}
\tag{S24}
\]

At the original center it becomes

\[
\boxed{
\mathcal K''(\ell)-3\mathcal K'(\ell)
=12s^2\mathcal K(\ell)
\left\{\eta_0(\ell)-\frac{\Delta}{3s}\right\}
+\varepsilon_4(\ell),
\quad |\varepsilon_4(\ell)|\leq Ce^{-\gamma e^\ell}.
}
\tag{S25}
\]

The fourth-order stationary angle is \(\Delta/(3s)\). Equation (S25) has no sixth- or higher-cumulant positivity assumption.

### Relative error and derivative control

The diagonal terms of the positive four-spin kernel obey
\(-\kappa_4(\sigma_x,\sigma_x,\sigma_x,\sigma_x)=2\). Summing just these terms in (S22), and then the lattice sites in a fixed macroscopic ball, gives

\[
\mathcal K_a(q_*)\geq2\sum_xw_{a,q_*}(x)^4
\geq c_1a^{4s-3}
\quad(0<a\leq a_1).
\tag{S26}
\]

Thus the exponentially small center error remains exponentially small after division by the actual fourth defect. This polynomial lower bound is microscopic and vanishes; it supplies no macroscopic non-Gaussian floor.

The same positive four-spin measure gives exact original-scale differentiation formulas. Put \(k(\ell)=\log\mathcal K(\ell)\) and \(U_j=u_0(q_*;x_j)\). Since \(E_0\log w=sU\) and \(E_0U=-(1-U^2)\),

\[
k'=sE_\rho\sum_{j=1}^4U_j,
\qquad
k''=s^2\operatorname{Var}_\rho\left(\sum_{j=1}^4U_j\right)
-sE_\rho\sum_{j=1}^4(1-U_j^2).
\tag{S27}
\]

In particular \(|k'|\leq4s\), and \(|\mathcal K'|+|\mathcal K''|\leq C_s\mathcal K\). These formulas use differentiation of the weights in a fixed original spin law; the cumulant kernel is not differentiated.

## 8. Two rigorous consequences under the one-bump bound

The bump hypothesis bounds \(V_a\), hence \(0<\mathcal K_a\leq2V_a^2\leq C\). Formula (S27) also bounds \(\mathcal K'\). These are all the boundedness inputs needed in this section.

### Persistent angular shortfall is impossible

For every \(\epsilon>0\), it is impossible to have

\[
\eta_0(\ell)\leq\frac{\Delta}{3s}-\epsilon
\quad\text{for all sufficiently large }\ell.
\tag{S28}
\]

Indeed, (S26) absorbs the relative exponentially small error, so (S25) would give
\(\mathcal K''-3\mathcal K'\leq-c\mathcal K\) for some \(c>0\) on a tail. The same future-resolvent calculation as in (S20) then gives

\[
\mathcal K'(\ell)
\geq c\int_0^\infty e^{-3v}\mathcal K(\ell+v)\,dv>0.
\]

Hence \(\mathcal K\) is increasing there and is bounded below by a fixed positive value. The displayed derivative is consequently bounded below by a fixed positive constant, contradicting boundedness of \(\mathcal K\). Thus

\[
\boxed{\limsup_{\ell\to\infty}\eta_0(\ell)
\geq\frac{\Delta}{3s}.}
\tag{S29}
\]

This does not give a lower bound on \(\mathcal K\); it is compatible with a Gaussianizing sequence or tail.

### Persistent angular surplus forces Gaussianization of this source

Suppose instead that for some \(\epsilon>0\),

\[
\eta_0(\ell)\geq\frac{\Delta}{3s}+\epsilon
\quad\text{on an all-real-scale tail}.
\tag{S30}
\]

For every \(0<\epsilon'<\epsilon\), the relative error in (S25) can be absorbed to give

\[
\mathcal K''-3\mathcal K'-c_*\mathcal K\geq0,
\qquad c_*=12s^2\epsilon'>0.
\]

Set

\[
\rho_* =\frac{\sqrt{9+48s^2\epsilon'}-3}{2}>0.
\tag{S31}
\]

A one-dimensional maximum principle implies, after increasing the starting scale \(L\),

\[
\boxed{\mathcal K(\ell)
\leq\mathcal K(L)e^{-\rho_*(\ell-L)},
\qquad \ell\geq L.}
\tag{S32}
\]

Here are the boundary details. The decaying comparison function on the right solves \(f''-3f'-c_*f=0\). On \([L,R]\), add \(M\exp(r_+(\ell-R))\), where \(M\) is a uniform upper bound for \(\mathcal K\) and \(r_+=(3+\sqrt{9+4c_*})/2\). The sum dominates \(\mathcal K\) at both ends. A positive interior maximum of their difference is impossible because the zeroth-order coefficient is \(-c_*\). Let \(R\to\infty\) to obtain (S32).

This means \(\mathcal K_a\leq C a^{\rho_*}\) for the original source. Its characteristic function becomes uniformly close, on each fixed real compact \(t\)-interval, to its own matched Gaussian characteristic function. To see this directly, (S13) gives
\(\mathcal K=12\sum_jr_j^2\) and \(r_{\max}\leq\sqrt{\mathcal K/12}\). Once \(r_{\max}T^2\leq1/2\),

\[
\left|\log M(it)+\frac12V_at^2\right|
\leq\frac{t^4\mathcal K}{24(1-r_{\max}t^2)}
\quad(|t|\leq T).
\tag{S33}
\]

All factors \(1-r_jt^2\) are then positive. Equation (S33) gives an \(O_T(\mathcal K_a)\) matched-Gaussian error. No limit of \(V_a\) is asserted; if one is separately supplied, this one-source law converges to that Gaussian.

Thus an actual nonzero limiting fourth defect would rule out a persistent strict surplus in (S30). Establishing the opposite, physically needed angular saturation is a further estimate.

The rate has a useful exact endpoint example. For independent symmetric spins with the same Poisson weights, the fourth-defect kernel is supported on four equal sites, so \(\eta_0=1\) exactly and
\(\mathcal K_a=2\sum_xw_{a,q_*}(x)^4\asymp a^{4s-3}\).
Putting the maximal surplus \(1-\Delta/(3s)\) in the characteristic-root formula gives precisely \(4s-3\). This example checks the interpretation of the angular surplus as decay of local noise; it is not a replacement for the critical interacting model. The theorem with an exponentially small remainder was stated with \(\epsilon'<\epsilon\), so it does not assert an endpoint rate without further remainder control.

## 9. A logarithmic amplitude identity and its limitation

Divide (S25) by the positive \(\mathcal K\), using (S26), to obtain

\[
k''+(k')^2-3k'
=12s^2\left(\eta_0-\frac{\Delta}{3s}\right)
+O(e^{-\gamma e^\ell}).
\tag{S34}
\]

In particular, on any interval \([L,U]\),

\[
\begin{aligned}
12s^2\int_L^U\left(\eta_0-\frac{\Delta}{3s}\right)d\ell
={}&k'(U)-k'(L)-3\{k(U)-k(L)\}\\
&+\int_L^U(k')^2d\ell
+O\left(\int_L^Ue^{-\gamma e^\ell}d\ell\right).
\end{aligned}
\tag{S35}
\]

If an additional non-Gaussian band \(\inf_{\ell\geq L}\mathcal K(\ell)>0\) is supplied, then \(k\) is bounded and (S27) bounds \(k'\). After division by \(U-L\), the excess mean angle equals the mean squared logarithmic-scale drift divided by \(12s^2\), up to an error tending to zero. Its lower limiting mean is therefore nonnegative.

The band is not proved. Even with it, an \(L^2\) bound on \(k'\) does not supply an \(L^1\) bound or an amplitude limit. The exact signed expression in (S19), or the original fourth-angle deviation in (S25), still requires genuine scale control. This note identifies that expression and proves consequences of controlling it; it does not assume the needed control.

## Source and next calculation

The root `AGENTS.md`, this unit's full `ENTRY.md`, the previous status, and `symmetry-01.md` were read on continuation. The designated model and all-real-mesh target remain unchanged.

* [symmetry-01.md](symmetry-01.md): exact Poisson eigen-equation, original-center exponential alias estimate, single-bump tail/derivative passage, and the positive-source Lee--Yang product.
* Phase 1 `3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md`, Section 3, at the frozen commit and blob linked in the source correction above: the prior signed envelope and positive-field Loewner comparison. [normalization-02.md](normalization-02.md), (G7)--(G18), supplies the local conditional-projection presentation, covariance-dissipation identity, and fixed-mesh summable-source passage. The inherited covariance order supplies the sign used in (S9)--(S12).
* [symmetry-02.md](symmetry-02.md): the distinct integrated-deficit pair measure, its complete finite-mesh Hessian, and the conditional quadrupole consequence. Its formulas retain the scale derivatives that (S16) resolves here.
* [Ding--Song--Sun, arXiv:2107.09243v3](https://arxiv.org/abs/2107.09243): the fixed-pair covariance maximum used to obtain the fourth PSD form. The ghost deduction itself is written out in this unit.
* [Newman--Wu, arXiv:1708.08820](https://arxiv.org/abs/1708.08820): the positive weighted Ising Lee--Yang class and product representation, already adopted with its exact scope in `symmetry-01.md`.

The concrete new target is the original pair angle (S7), or its fourth-defect marginal (S22)--(S23), relative to (S18). The measure has positive weights and an exact current-compatible covariance-loss or four-cumulant definition. An estimate of its actual scale-dependent angular correlation could now pay a pressure or fourth-amplitude statement through (S20) or (S25). Positivity alone only supplies \(0\leq\eta\leq1\), which leaves the stationary value strictly inside the allowed interval.
