# Signed covariance order from a ghost projection

Date: 2026-10-27 (Asia/Shanghai). Unit: `critical-3d-ising-conformal-limit-phase-2-session-1`.

## Result and scope

**Provenance correction, continuation batch.** The full signed absolute-field Loewner comparison below was already proved in [frozen Phase 1 unit 3.3.2, fourth-cumulant-matrix-and-field-comparison.md, Sections 2--3](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), blob 0737ca3d32e3fbb2078b86e61830b2560bdb92c7. Reading that full original in the next continuation identified the overlap. This corrects the preceding batch's attribution of the core comparison as a new strengthening; its mathematical statement and proof remain valid. The conditional-projection formulas below are a local presentation and a basis for applications. The quartet-supported all-order development in Section 7 remains a separate contribution. See [provenance-01.md](provenance-01.md).

The fixed-pair fourth-cumulant positive semidefinite form retained in `normalization-01.md` gives the inherited real-field comparison by a linear conditional projection onto two free auxiliary spins:

\[
\boxed{\operatorname{Cov}_{H}\preceq\operatorname{Cov}_{g}
\quad\text{whenever }H\geq |g|\text{ coordinatewise}.}
\tag{G1}
\]

This is full Loewner order on the covariance matrix of the original spins: its quadratic directions can have arbitrary real signs. In particular, on the nonnegative orthant the covariance matrix decreases in every nonnegative field direction. There is an exact positive-semidefinite representation for both the finite covariance gap and its infinitesimal derivative. The result applies to every finite pairwise ferromagnetic Ising graph, and passes to summable tilts and signed summable directions in the prescribed infinite critical free state.

The two-terminal conditional covariance coefficient is consequently negative semidefinite as a matrix. This consequence, too, is already covered by the frozen Phase 1 theorem and reconciles the stronger-sign gap left in another Phase 1 unit. None of these statements compares an arbitrary mixed field with zero in Loewner order. The finite-strength overlap-channel counterexample in `retained-response-01.md` remains valid: it concerns a different quadratic response and its actual cross terms.

A second consequence, developed in Section 7, advances the four-site source branch. At the genuine lattice tetrahedral quartet, every alternating even signed cumulant Hessian is positive for directions supported on that quartet, with a sharp comparison to the fourth form. This extends the Phase 1 sixth-order quartet theorem to all orders. Exterior signed directions at four source sites remain open.

The derivations below are complete author-level arguments, awaiting any separately commissioned review. No historical priority claim is made. The main critical-three-dimensional scaling-limit problem remains open.

## 1. The fourth form used on an enlarged graph

Let \(E\) be a finite, zero-field, pairwise ferromagnetic Ising law. For any two vertices \(a,b\), including auxiliary vertices added by nonnegative pair couplings, write

\[
D^{ab}(U,V)=-\kappa_4(U,V,\sigma_a,\sigma_b),
\tag{G2}
\]

where \(U,V\) are arbitrary real linear spin sources on the entire enlarged graph. The retained input is

\[
D^{ab}(U,U)\geq0.
\tag{G3}
\]

Here is the precise source dependency. Ding--Song--Sun, Corollary 1.3, states for arbitrary real external field \(f\) that the covariance of a fixed pair \(\sigma_a,\sigma_b\) is at most its zero-field value. Apply that statement to the enlarged graph along \(f=t u\), where the entries of \(u\) are the coefficients of \(U\). The smooth scalar function
\(t\mapsto\operatorname{Cov}_{tu}(\sigma_a,\sigma_b)\)
has a maximum at zero. Its second derivative there is
\(\kappa_4(U,U,\sigma_a,\sigma_b)\), proving (G3). This use permits signed \(u\), since the theorem's external field is arbitrary. It does not assume a covariance-matrix comparison at nonzero field.

The zero-field expansion is

\[
D^{ab}(U,V)=G_{ab}E[UV]
+(EU\sigma_a)(EV\sigma_b)
+(EU\sigma_b)(EV\sigma_a)
-E[UV\sigma_a\sigma_b].
\tag{G4}
\]

All subsequent deductions use (G3) on actual ferromagnetic enlarged graphs.

## 2. Two free auxiliary spins and an exact finite gap

Fix a finite original graph, its nonnegative pair couplings \(J\), and fields \(g,H\) with \(H\geq |g|\). Put

\[
p=(H+g)/2\geq0,\qquad q=(H-g)/2\geq0.
\]

Add two **free** auxiliary spins \(a,b\), with edges of strength \(p_i\) from \(a\) to original site \(i\), and strength \(q_i\) from \(b\) to \(i\). Leave the enlarged model at zero external field. Conditional on \((a,b)=(+,+)\), its original-spin law is exactly the law with field \(H\). Conditional on \((a,b)=(+,-)\), that law is exactly the law with field \(g\). No coupling is changed on the original graph.

Denote enlarged expectation by \(\widetilde E\) and put \(r=\widetilde E[ab]\). Finite couplings give \(r<1\); nonnegative couplings give \(r\geq0\). For an original signed linear source \(Z\), spin flip implies that

\[
\widetilde E[Z\mid a,b]=\alpha_Z a+\beta_Z b.
\tag{G5}
\]

An odd function on two binary variables has precisely this form. In particular the conditional mean remains a linear spin source. With

\[
s_Z=\widetilde E[Za],\quad t_Z=\widetilde E[Zb],
\qquad
\alpha_Z=\frac{s_Z-r t_Z}{1-r^2},\quad
\beta_Z=\frac{t_Z-r s_Z}{1-r^2},
\]

define the linear residual

\[
RZ=Z-\alpha_Za-\beta_Zb.
\tag{G6}
\]

It satisfies \(\widetilde E[RZ\mid a,b]=0\), hence
\(\widetilde E[(RZ)a]=\widetilde E[(RZ)b]=0\). The residual depends linearly on \(Z\).

**Theorem G1 (exact signed envelope comparison).** For any original signed linear sources \(Z,W\),

\[
\boxed{
\operatorname{Cov}_{g}(Z,W)-\operatorname{Cov}_{H}(Z,W)
=\frac{2}{1-r^2}D^{ab}(RZ,RW).
}
\tag{G7}
\]

In (G7), \(D^{ab}\) is computed in the actual enlarged zero-field law. In particular (G3) proves (G1).

### Proof

The observable \((RZ)(RW)\) is even under global spin flip. For any such even observable \(A\),

\[
\widetilde E[A\mid a=b=+]
=\frac{\widetilde EA+\widetilde E[Aab]}{1+r},
\qquad
\widetilde E[A\mid a=+,b=-]
=\frac{\widetilde EA-\widetilde E[Aab]}{1-r}.
\tag{G8}
\]

This follows by expanding the two boundary indicators; the odd terms have zero expectation. Because the residuals are conditionally centered, these two expectations are respectively \(\operatorname{Cov}_H(Z,W)\) and \(\operatorname{Cov}_g(Z,W)\). Their difference is

\[
\frac{2}{1-r^2}
\{r\widetilde E[(RZ)(RW)]-\widetilde E[(RZ)(RW)ab]\}.
\]

The two middle terms in (G4) vanish for the residuals, leaving exactly (G7). No inverse of \(r\) is used, so the case \(r=0\) is included. QED.

For comparison with a direct Schur-complement calculation, (G4) gives

\[
D^{ab}|_{\operatorname{span}\{a,b\}}
=2r\begin{pmatrix}1&r\\r&1\end{pmatrix},
\quad
D^{ab}(Z,a)=2r s_Z,\quad D^{ab}(Z,b)=2r t_Z.
\]

Thus

\[
D^{ab}(RZ,RZ)
=D^{ab}(Z,Z)
-\frac{2r}{1-r^2}(s_Z^2+t_Z^2-2r s_Zt_Z).
\tag{G9}
\]

This is the exact positive semidefinite remainder retained by the conditional projection. It includes the two tilted mean squares that would be lost by comparing only raw second moments.

## 3. Positive-field monotonicity and its infinitesimal form

If \(0\leq h\leq h'\), apply Theorem G1 with \(g=h\) and \(H=h'\). Then

\[
\boxed{\operatorname{Cov}_{h'}\preceq\operatorname{Cov}_h.}
\tag{G10}
\]

The derivative admits a particularly short exact fourth-form representation. Represent a fixed nonnegative field \(h\) by one free auxiliary spin \(\tau\), joined to site \(i\) with coupling \(h_i\). Its conditional law given \(\tau=+\) is the original law with field \(h\). Write \(m_h(Z)=E_hZ\), and let

\[
R_hZ=Z-m_h(Z)\tau.
\tag{G11}
\]

The source in (G11) is a real signed linear source on the enlarged graph. For any original vertex \(i\),

\[
\boxed{
-\kappa_{3,h}(Z,W,\sigma_i)
=D^{i\tau}(R_hZ,R_hW).
}
\tag{G12}
\]

To verify the identity, even original-spin moments in the enlarged zero-field law equal their values under \(h\), while each odd moment acquires one factor \(\tau\). Thus (G4) gives

\[
\kappa_{3,h}(Z,W,\sigma_i)
=-D^{i\tau}(Z,W)+2m_h(\sigma_i)m_h(Z)m_h(W).
\]

Also
\(D^{i\tau}(Z,\tau)=2m_h(\sigma_i)m_h(Z)\)
and \(D^{i\tau}(\tau,\tau)=2m_h(\sigma_i)\).
Expanding (G11) now proves (G12), including the case of zero magnetization without division. Since differentiating covariance in field \(h_i\) gives this third cumulant,

\[
\partial_{h_i}\operatorname{Var}_h Z
=\kappa_{3,h}(Z,Z,\sigma_i)\leq0
\tag{G13}
\]

for every signed \(Z\). Consequently the Hessian, in arbitrary signed field directions, of each single-site magnetization is negative semidefinite throughout the nonnegative orthant. The background field's nonnegativity is essential to this ghost construction.

For a nonnegative source \(H_0=\sum_i w_i\sigma_i\), \(w_i\geq0\), and \(t\geq0\), define on the enlarged graph with ghost couplings \(sw_i\)

\[
D_s^{H_0\tau}=\sum_iw_iD_s^{i\tau},\qquad
R_sZ=Z-E_{sH_0}(Z)\tau.
\]

Integration of (G12) gives the nonnegative dissipation identity

\[
\boxed{
\operatorname{Var}_0Z-\operatorname{Var}_{tH_0}Z
=\int_0^t D_s^{H_0\tau}(R_sZ,R_sZ)\,ds\geq0.
}
\tag{G14}
\]

The integrand is evaluated in the field-dependent actual enlarged model; no replacement by its zero-field value is made. Near \(t=0\), spin flip and differentiation give

\[
\operatorname{Var}_0Z-\operatorname{Var}_{tH_0}Z
=\frac{t^2}{2}\big[-\kappa_{4,0}(Z,Z,H_0,H_0)\big]+O(t^4).
\tag{G15}
\]

The complete integral (G14), not only its initial coefficient, has a sign. It supplies no uniform rate or positive lower bound at a physical scaling limit.

## 4. Boundary covariance and the earlier two-terminal result

Consider an interior Ising graph whose two boundary spins are fixed to \((\eta_a,\eta_b)\). Their couplings induce fields
\(g_i=J_{ia}-J_{ib}\) for opposite signs and
\(H_i=J_{ia}+J_{ib}\) for agreeing positive signs. The condition \(H\geq|g|\) holds. Therefore

\[
\operatorname{Cov}(\sigma_I\mid++)
\preceq\operatorname{Cov}(\sigma_I\mid+-).
\tag{G16}
\]

By spin flip the conditional covariance matrix has the form
\(\Sigma_0+\eta_a\eta_b\Sigma_1\). Equation (G16) says

\[
\boxed{\Sigma_1\preceq0.}
\tag{G17}
\]

Thus the upper sign \(\nu_1\leq0\) in `non-gaussian-01.md` now holds for every signed linear interior source. The earlier lower bound
\(-2\eta_a\eta_b\leq\nu_1\) retains its stated nonnegative-source hypothesis; no signed analogue of that lower bound is inferred here. The bounds on the positive-source allocation coefficients remain valid.

More generally, for any finite set of pinned boundary spins, the all-plus configuration induces the nonnegative envelope of every other pin configuration. Hence its interior covariance matrix is minimal in Loewner order among those boundary assignments. A common nonnegative interior field may also be added: the all-plus field still dominates the absolute value of every resulting field.

This comparison does not state that the unpinned zero-field covariance dominates every signed-field covariance in Loewner order. Such a conclusion would use the wrong envelope. Nor does a covariance-matrix sign control the posterior energy-channel Gram matrix that occurs in the finite-strength retained-response problem.

## 5. Passage to the original infinite free state

Take increasing finite free boxes for the original nearest-neighbor lattice, at its prescribed \(\beta_c\). For finite source support and finite field support, each finite-volume inequality (G1), (G10), and (G12) is an inequality in finitely many bounded spin moments and the strictly positive finite tilted normalization. The given free-state limit therefore preserves it. For a finite pin assignment, the same passage uses its positive probability, as guaranteed by the finite-energy property; the conditional cylinder moments converge by division by that positive probability.

Let now \(h\in\ell^1\) be nonnegative and \(Z=\sum_xz_x\sigma_x\) with \(z\in\ell^1\), allowing arbitrary signs. The tilt \(e^{\sum_xh_x\sigma_x}\), its normalization, \(Z\), and every fixed product needed above are uniformly approximated by finite truncations, since

\[
\left|\sum_{x\notin\Lambda}h_x\sigma_x\right|
\leq\sum_{x\notin\Lambda}|h_x|,
\qquad
\left|\sum_{x\notin\Lambda}z_x\sigma_x\right|
\leq\sum_{x\notin\Lambda}|z_x|.
\]

The same argument works for an envelope pair \(g,H\in\ell^1\), \(H\geq|g|\). Thus the covariance orders hold for the summable tilts of the exact original free-state law. Derivatives along a fixed summable field are justified by the same deterministic domination, uniformly on compact tilt-parameter intervals, so (G12)--(G14) pass as well. The infinite-volume auxiliary-spin model need not be constructed separately: it is the limit of the finite identities.

At each fixed mesh \(a>0\), the Poisson source and each fixed hyperbolic parameter derivative in `symmetry-01.md` are absolutely summable. For its positive source \(X_a\) and signed gradient vector \(Y_a=\nabla_HX_a\), the conclusion is the genuine matrix inequality

\[
0\preceq\operatorname{Cov}_{tX_a}(Y_a)
\preceq\operatorname{Cov}_0(Y_a),\qquad t\geq0.
\tag{G18}
\]

The lower inequality is ordinary positivity of a covariance matrix; the upper one is new in this route. The total energy additionally contains the tilted gradient mean:

\[
E_{tX_a}|Y_a|^2
=\operatorname{tr}\operatorname{Cov}_{tX_a}(Y_a)
+|E_{tX_a}Y_a|^2.
\tag{G19}
\]

Thus (G18) alone does not compare uncentered energies at finite mesh. Scale derivatives or other terms paying for the last square must be retained. A continuum use requires the specified moment/tail passage; the inequality does not produce that limit or select \(\Delta\).

## 6. What the positive-field result does not settle

The monotonicity of the real-field covariance along a nonnegative ray does not imply complete monotonicity as a function of the squared ray parameter. In particular, repeated differentiation of (G13) does not establish all alternating even cumulant Hessians at arbitrary macroscopic sources. The fourth-site exterior parity response identified in Phase 1 is still a separate issue.

A bounded exploratory calculation evaluated the four-site equal-phase imaginary covariance and positive real-field covariance on finite ferromagnetic graphs with five through nine spins. No negative matrix direction was found. That absence was not used to prove any inequality, and the exploratory scan was stopped once the ghost projection supplied an exact argument for the real-field question. The following quartet theorem uses a separate algebraic reduction and does not infer its sign from that scan.

## 7. All orders at the actual tetrahedral quartet

Let \(\sigma_1,\ldots,\sigma_4\) have the exchangeable, spin-flip-symmetric marginal used in Phase 1 `source-hessian-batch-02.md`, with

\[
g=E\sigma_i\sigma_j\ (i\ne j),\quad
q=E\sigma_1\sigma_2\sigma_3\sigma_4,
\quad 0\leq g\leq1,\quad g^2\leq q\leq3g^2.
\tag{G20}
\]

In the original critical free lattice state this is the actual quartet

\[
T_R=\{(R,R,R),(R,-R,-R),(-R,R,-R),(-R,-R,R)\},
\qquad R\in\mathbb N.
\tag{G21}
\]

The full permutation symmetry is realized by lattice coordinate permutations and sign changes with product \(+1\); (G20) is precisely the retained GKS/fourth-truncation input. Also \(q\leq1\), since it is a spin-product expectation.

Set \(H=\sum_{i=1}^4\sigma_i\). For a signed quartet-supported direction write

\[
Z=cH+U,\qquad U=\sum_i u_i\sigma_i,\quad\sum_i u_i=0.
\]

Permutation symmetry kills the mixed radial--transverse covariance, including under the equal imaginary tilt. At \(v=\tan^2\theta\), define

\[
S=6g,\qquad
\rho,\zeta=\frac{S\pm\sqrt{S^2-4q}}2,\qquad\rho\geq\zeta\geq0.
\tag{G22}
\]

The discriminant is nonnegative by \(q\leq3g^2\); if \(g=0\), both roots are zero. The exact characteristic function is

\[
F(\theta)=Ee^{i\theta H}
=\cos^4\theta\,(1-Sv+qv^2)
=\cos^4\theta\,(1-\rho v)(1-\zeta v).
\tag{G23}
\]

Take \(0\leq v<1/\rho\), with the usual infinite endpoint if \(\rho=0\).

### Transverse sector

The four-spin expansion gives

\[
\operatorname{Cov}_{i\theta H}(U,U)-EU^2
=\|u\|_2^2\frac{v(A-Bv)}{(1-\rho v)(1-\zeta v)},
\tag{G24}
\]

where

\[
A=1+4g+q-6g^2
=(1-g)(1+5g)+(q-g^2)\geq1-g,
\quad B=g(1-q).
\]

For example, the off-diagonal tilted raw pair expectation has numerator
\(g-(1+4g+q)v+gv^2\) and denominator \(1-Sv+qv^2\). Since \(\sum_i u_i=0\), its tilted mean vanishes and subtracting the zero-field transverse covariance proves (G24).

The useful positive decomposition is

\[
\boxed{
\frac{v(A-Bv)}{(1-\rho v)(1-\zeta v)}
=\frac A2\left(\frac v{1-\rho v}+\frac v{1-\zeta v}\right)
+C\frac{v^2}{(1-\rho v)(1-\zeta v)},
}
\tag{G25}
\]

with

\[
C=\frac{SA}{2}-B
=2g(1-g)(1+7g)+4g(q-g^2)\geq0.
\tag{G26}
\]

Every Taylor coefficient in \(v\) is nonnegative, and the first is \(A\).

### Radial sector

Write \(f_r(\theta)=-\log(1-r\tan^2\theta)\). Differentiating (G23) yields

\[
\operatorname{Cov}_{i\theta H}(H,H)-EH^2
=4v+\{f_\rho''(\theta)-2\rho\}
+\{f_\zeta''(\theta)-2\zeta\}.
\tag{G27}
\]

Indeed \(EH^2=4+2S\). The identities
\(v'=2\tan\theta(1+v)\), \(v''=2+8v+6v^2\) give

\[
\boxed{
f_r''-2r
=\frac{r\{(8+2r)v+6v^2\}}{1-rv}
+\frac{4r^2v(1+v)^2}{(1-rv)^2}.
}
\tag{G28}
\]

Again every coefficient in \(v\) is nonnegative. The first coefficient of (G27) is

\[
A_H=4+8S+6(\rho^2+\zeta^2)\geq4+2S=EH^2.
\tag{G29}
\]

### The all-order conclusion

The radial and transverse sectors are orthogonal, so (G25) and (G27)--(G28) give a positive-semidefinite Taylor series in \(v\) for every signed quartet direction. The first coefficient is

\[
Q_1(Z)=c^2A_H+\|u\|_2^2A
=\frac12[-\kappa_4(Z,Z,H,H)]\geq EZ^2.
\tag{G30}
\]

As in `normalization-01.md`, \(\tan^2\theta\) has nonnegative coefficients in \(\theta^2\). Let
\(r_n=(-1)^{n-1}\kappa_{2n}(\varepsilon)\)
for one symmetric sign, so \(r_2=2,r_3=16,r_4=272\). Comparing coefficients proves, for every \(n\geq2\),

\[
\boxed{
(-1)^{n-1}\kappa_{2n}(Z,Z,H,\ldots,H)
\geq\frac{r_n}{2}[-\kappa_4(Z,Z,H,H)]
\geq r_n EZ^2.
}
\tag{G31}
\]

The first inequality has equality for four independent spins, so its universal comparison factor cannot be increased. Equation (G31) includes the earlier sixth-order quartet covariance-metric bound and adds every higher even order. It also proves the equal-phase imaginary covariance comparison throughout the explicitly stated interval.

This proof does not require a pairwise Hamiltonian on the four-site marginal itself. Its stated exchangeability and inequalities (G20) suffice, hence it applies directly to (G21) inside the complete lattice. However, the direction \(Z\) is restricted to this quartet. For an arbitrary exterior \(Z\), neither the radial--transverse reduction nor the off-diagonal numerator in (G24) applies. The exterior parity term is not eliminated.

The conditional theorem also propagates to an actual finite graph obtained by attaching zero-field Ising components to a symmetric quartet core through at most one core vertex per component. Conditional means of arbitrary signed component sources are linear in that one boundary spin; their conditional variances are constant by spin flip. Conditional independence then makes the ambient covariance under a quartet tilt equal to the covariance of its linear quartet predictor plus a tilt-independent remainder. Every mixed cumulant of order at least four is therefore the corresponding quartet-predictor cumulant, so the first comparison in (G31) extends to every ambient signed source on this restricted graph class. The covariance-metric lower bound in its second comparison need not extend, because the independent conditional noise contributes to \(EZ^2\) without contributing to the higher cumulants. Generic three-dimensional exterior components do not have this one-terminal structure.

## Source and continuation record

The full root `AGENTS.md`, this unit's `ENTRY.md`, its preceding status, and `work/normalization-01.md` were read. The source task and permissions are unchanged. No other research unit or input cache was edited.

* [Ding--Song--Sun, arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/pdf/2107.09243), page 2: directly read for the arbitrary-real-field fixed-pair comparison. This is the only non-elementary input to (G1)--(G18).
* [Phase 1 unit 3.3.2, fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), read in full in the subsequent continuation: the prior full signed envelope comparison and two-terminal conditional covariance order. This source supersedes any original new-result attribution for the core real-field order in this note.
* [Phase 1 `source-hessian-batch-02.md`](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/source-hessian-batch-02.md), read in full at the frozen commit: actual tetrahedral realization, its sixth-order bound, and the unchanged exterior parity obstruction. Section 7 here uses its precise marginal hypotheses, then supplies the new all-order generating-function decomposition.
* [Own `normalization-01.md`](normalization-01.md): retained fourth form and three-site results, used without a repeat validation round.
* [Own `non-gaussian-01.md`](non-gaussian-01.md), [own `retained-response-01.md`](retained-response-01.md), and [own `symmetry-01.md`](symmetry-01.md): the scope of the existing boundary/response/Poisson routes, as recorded in the unit status.

The most direct new application is the centered directional energy loss in the actual positive Poisson background, using (G18) with the uncentered correction (G19). A full critical proof would still require the scale compensation, a nonzero macroscopic defect, an exponent and fixed amplitude, full-sequence convergence, and the complete conformal Ward hierarchy. Neither the positive real-field order nor the four-site all-order theorem pays those remaining obligations.
