# The conditional covariance remainder at critical spatial scales

Date: 2026-10-27 (America/Los_Angeles). Phase 2, session 1. Complete author derivations are recorded below; no separate review or literature-priority claim is made.

## 1. Result and exact scope

The preceding [magnetic-inverse-01.md](magnetic-inverse-01.md) gives a positive diagonal contribution and a positive conditional-covariance remainder in the inverse magnetic covariance. This continuation puts that identity on the zero-field linear-observable Hilbert space. Its inverse is a bounded **relative covariance operator**, so it does not invert the infinite critical covariance on lattice coefficient space.

For a nonnegative absolutely summable source \(X=\sum_iw_i\sigma_i\), normalized here by \(E_0X^2=1\), let

\[
g_i=E_0(X\sigma_i),\qquad \eta=\sup_i g_i^2.
\tag{C1}
\]

Write \(\mathsf C_t\) for the relative covariance at the actual tilt \(e^{tX}\). We prove the exact positive decomposition

\[
\boxed{\mathsf C_t^{-1}=I+\mathsf D_t+\mathsf R_t,\qquad
\mathsf D_t\succeq0,\quad\mathsf R_t\succeq0,}
\tag{C2}
\]

where \(\mathsf D_t\) is the explicit sum of one-spin rank-one terms, and \(\mathsf R_t\) is an integral of actual opposite-pin conditional covariance differences with their covariance transport retained. For every \(t\geq0\),

\[
e^{-t^2}I\preceq\mathsf C_t\preceq I,\qquad
0\preceq\mathsf R_t\preceq(e^{t^2}-1)I.
\tag{C3}
\]

When \(t^2\eta<1\), the **whole diagonal operator** obeys

\[
\boxed{\|\mathsf D_t\|_{\rm op}
\leq-\log(1-t^2\eta)
\leq\frac{t^2\eta}{1-t^2\eta}.}
\tag{C4}
\]

Thus, if \(\mathsf A_t=(I+\mathsf R_t)^{-1}\),

\[
\boxed{0\preceq\mathsf A_t-\mathsf C_t,\qquad
\|\mathsf A_t-\mathsf C_t\|_{\rm op}
\leq-\log(1-t^2\eta).}
\tag{C5}
\]

All signed linear testing directions are included.

For the original critical free state and the complete Gaussian spatial source

\[
W_R=\sum_xe^{-|x|^2/(2R^2)}\sigma_x,\qquad
X_R=W_R/\sqrt{E_0W_R^2},
\tag{C6}
\]

the classical infrared estimate and elementary Gaussian comparisons give

\[
\eta_R\leq C/R.
\tag{C7}
\]

Consequently the error in (C5) is \(O_T(R^{-1})\), uniformly on every fixed strength window \(0\leq t\leq T\). No assumed critical power law enters this estimate.

The corresponding normalized Poisson sources obey \(\eta\leq C a/r\). There is also a statement at the original, unnormalized candidate pure-power source: for every \(1/2<\Delta<1\), its diagonal relative-operator error at fixed actual field strength is \(O((a/r)^{2-2\Delta})\), with no bump-variance hypothesis. Section 5a distinguishes these two strength conventions.

There is also a scalar quantitative identification. Define the nonnegative conditional-remainder action

\[
r_X(t)=\langle X,\mathsf R_tX\rangle_0
\tag{C8}
\]

and the original normalized fourth defect \(K_X=3-E_0X^4\). If \(\eta<1\), then at unit strength

\[
\boxed{
\frac{2}{e}r_X(1)\leq K_X
\leq\frac{27}{7}\{r_X(1)-\log(1-\eta)\}.
}
\tag{C9}
\]

For (C6), the additive cost tends to zero as \(O(R^{-1})\). Hence a positive macroscopic fourth-defect floor is equivalent to a positive lower bound on this finite-strength conditional-remainder action; collapse is equivalent to its vanishing. No such lower bound is proved here.

Finally the positive pressure decomposition induced by (C5) gives, for every \(2<p<4\), a complementary Mellin decomposition

\[
F_p(w)=F_p^{\mathrm{cond}}(w)+E_p(w),\qquad
0\leq E_p(w)\leq B_p\eta^{(p-2)/2},
\tag{C10}
\]

with an explicit finite constant \(B_p\). For the actual critical Gaussian sources the error is \(O_p(R^{-(p-2)/2})\).

These results locate the surviving nonlinear response in an explicit positive object under the original field and original conditional laws. The variance normalization in (C6) is a diagnostic for that object. It is not a replacement for the fixed pure-power normalization demanded by the research problem.

## 2. A bounded relative covariance on the original Hilbert space

Let \(\mu_0\) be either a finite zero-field pairwise ferromagnetic Ising law or the prescribed infinite critical free state. Let

\[
\mathcal H=\overline{\operatorname{span}_{\mathbb R}\{\sigma_i\}}^{\,L^2(\mu_0)},
\qquad
\langle Z,W\rangle_0=E_0[ZW].
\tag{C11}
\]

Null directions are identified if necessary. Every element of this real Hilbert space is odd under global spin flip, has mean zero, and is an \(L^2(\mu_0)\) limit of finite signed linear sources. The spin vectors satisfy \(\|\sigma_i\|_0=1\) and \(\langle\sigma_i,\sigma_j\rangle_0=G_{ij}\geq0\).

Fix \(w\geq0\) in \(\ell^1\), \(X=\sum_iw_i\sigma_i\), and \(E_0X^2=1\). The source is bounded by \(L=\|w\|_1\). At each finite strength \(t\), the measure

\[
d\mu_t=M(t)^{-1}e^{tX}\,d\mu_0,\qquad M(t)=E_0e^{tX},
\tag{C12}
\]

has a bounded density bounded away from zero. Therefore covariance extends continuously from finite sources to \(\mathcal H\). There is a bounded positive self-adjoint operator \(\mathsf C_t\) such that

\[
\operatorname{Cov}_t(Z,W)=\langle Z,\mathsf C_tW\rangle_0.
\tag{C13}
\]

The inherited positive-field Loewner theorem gives \(\mathsf C_t\preceq I\).

A useful lower bound has a direct two-replica proof. For any finite signed source \(Z\), take independent zero-field replicas and write primes for the second one. Then

\[
\begin{aligned}
\operatorname{Var}_tZ
&=\frac1{2M(t)^2}
E_0[(Z-Z')^2e^{t(X+X')}]\\
&=\frac1{2M(t)^2}
E_0[(Z-Z')^2\cosh(t(X+X'))]\\
&\geq\frac{\operatorname{Var}_0Z}{M(t)^2}.
\end{aligned}
\tag{C14}
\]

The second equality uses simultaneous global spin flip of the two replicas. Both \(X\) and \(Z\) are odd, and the squared difference is unchanged. The inequality uses \(\cosh\geq1\); no entrywise-to-matrix upgrade is made. Passage to \(\mathcal H\) follows by continuity.

The same lemma is developed and used for fractional-Hessian upper bounds in [normalization-04.md](normalization-04.md). It is an elementary auxiliary argument here, without a separate priority claim. The upper matrix order in (C3) is inherited from frozen Phase 1.

Along the positive source ray,

\[
(\log M)''(t)=\operatorname{Var}_tX\leq1,
\quad \log M(0)=(\log M)'(0)=0.
\]

Thus \(M(t)\leq e^{t^2/2}\). Combining with (C14) proves

\[
e^{-t^2}I\preceq M(t)^{-2}I\preceq\mathsf C_t\preceq I.
\tag{C15}
\]

In particular \(\mathsf C_t^{-1}\) exists as a bounded operator on \(\mathcal H\) and has norm at most \(e^{t^2}\), uniformly in graph size and spatial source scale. This is an inverse relative to the original covariance inner product. No bounded inverse of the critical convolution kernel \(G\) on \(\ell^2(\mathbb Z^3)\) has been introduced.

For the differentiations below, boundedness of \(X\) first gives operator-norm differentiability of (C13) on compact strength intervals, by differentiating its bounded density and mean functional. The uniform estimate (C15), rather than the much larger \(e^{2tL}\) density bound, supplies the final inverse-operator bounds.

## 3. The exact conditional remainder

At the actual field \(tw\), put

\[
m_i(t)=E_t\sigma_i,\qquad v_i(t)=1-m_i(t)^2>0.
\tag{C16}
\]

For finite signed sources \(Z,W\), define a symmetric conditional form

\[
S_i(t)[Z,W]
=\operatorname{Cov}_t(Z,W\mid\sigma_i=-1)
-\operatorname{Cov}_t(Z,W\mid\sigma_i=+1).
\tag{C17}
\]

The conditional plus field on the graph with \(i\) removed is \(tw_j+J_{ij}\), which is nonnegative and dominates \(|tw_j-J_{ij}|\). The inherited absolute-field covariance comparison therefore proves

\[
S_i(t)[Z,Z]\geq0.
\tag{C18}
\]

In the infinite critical state this assertion follows first in finite free boxes, then through their actual fixed-pin limits and deterministic source truncations. Pin probabilities are positive. Both conditional covariance forms are continuous on \(\mathcal H\): at fixed \(w,t\), their densities relative to \(\mu_0\) are bounded, including the pin indicator and its positive denominator. Let \(\mathsf S_i(t)\) denote the resulting bounded positive operator.

The finite one-coordinate identity in magnetic-inverse-01, applied to arbitrary linear sources, reads on this Hilbert space as

\[
-\partial_{h_i}\mathsf C_h
=
\frac{2m_i}{v_i}
|\mathsf C_h\sigma_i\rangle\langle\mathsf C_h\sigma_i|
+\frac{v_i}{2}\mathsf S_i(h).
\tag{C19}
\]

Here \(|u\rangle\langle u|\) is the rank-one operator \(Z\mapsto u\langle u,Z\rangle_0\). Identity (C19) includes the actual conditional means; it follows by differentiating the law-of-total-covariance block with respect to \(h_i\). Its finite-coordinate form was already proved in the preceding note.

Along \(h=tw\), differentiate the bounded inverse:

\[
\frac d{dt}\mathsf C_t^{-1}
=
\sum_i\frac{2w_im_i(t)}{v_i(t)}
|\sigma_i\rangle\langle\sigma_i|
+
\sum_i\frac{w_iv_i(t)}2
\mathsf C_t^{-1}\mathsf S_i(t)\mathsf C_t^{-1}.
\tag{C20}
\]

Integrating from zero gives (C2), with

\[
d_i(t)=\int_0^t\frac{2w_im_i(u)}{v_i(u)}\,du,
\qquad
\mathsf D_t=\sum_i d_i(t)|\sigma_i\rangle\langle\sigma_i|,
\tag{C21}
\]

\[
\boxed{
\mathsf R_t=
\int_0^t\sum_i\frac{w_iv_i(u)}2
\mathsf C_u^{-1}\mathsf S_i(u)\mathsf C_u^{-1}\,du.
}
\tag{C22}
\]

The sums and integrals are well-defined in operator norm at every fixed bounded source and compact strength interval. For example, the bounded tilted density gives a uniform positive lower bound for both pin probabilities over all sites. The coefficients \(d_i\) are then bounded by a fixed constant times \(w_i\); \(\sum_iw_i<\infty\) makes (C21) trace class. The conditional forms, inverse operators and their derivatives have uniform finite bounds on that fixed interval, so the same \(\ell^1\) summation justifies (C22). Finite-source and finite-box derivations therefore pass without an infinite coefficient-matrix inverse.

Every integrand in (C22) is positive. Thus \(\mathsf R_t\) is increasing in \(t\), as is \(\mathsf D_t\). From (C2) and (C15),

\[
0\preceq\mathsf D_t+\mathsf R_t
=\mathsf C_t^{-1}-I
\preceq(e^{t^2}-1)I.
\tag{C23}
\]

This proves the second assertion in (C3).

For the scalar action (C8), define the deterministic transported linear observable

\[
Z_u=\mathsf C_u^{-1}X\in\mathcal H,\qquad
\|Z_u\|_0\leq e^{u^2}.
\tag{C24}
\]

Then the exact underlying quantity is

\[
\boxed{
r_X(t)=\int_0^t\sum_i\frac{w_iv_i(u)}2
\left[
\operatorname{Var}_u(Z_u\mid\sigma_i=-1)
-\operatorname{Var}_u(Z_u\mid\sigma_i=+1)
\right]du.
}
\tag{C25}
\]

Each bracket is nonnegative. The source in the actual probability density remains \(X\); \(Z_u\) is the deterministic covariance-transported testing observable inside the response formula. It is not a selected current-conditioned law or a replacement source normalization.

## 4. A Schur estimate makes the entire diagonal operator small

The improvement over a scalar rooted estimate is the following operator lemma.

**Lemma.** For the normalized positive source above, let

\[
\mathsf T_w=\sum_iw_ig_i|\sigma_i\rangle\langle\sigma_i|.
\tag{C26}
\]

Then

\[
\boxed{\operatorname{Tr}\mathsf T_w=1,\qquad
0\preceq\mathsf T_w\preceq\eta I.}
\tag{C27}
\]

**Proof.** The trace is \(\sum_iw_ig_i=E_0X^2=1\). For the norm, the Gram matrix of the vectors \(\sqrt{w_ig_i}\sigma_i\) is

\[
B_{ij}=\sqrt{w_ig_i}\,G_{ij}\sqrt{w_jg_j}\geq0.
\]

On the support \(w_i>0\), one has \(g_i\geq w_i>0\). Use Schur weights \(q_i=\sqrt{w_i/g_i}\). Their exact row ratio is

\[
\sum_jB_{ij}q_j
=\sqrt{w_ig_i}\sum_jG_{ij}w_j
=g_i^2q_i\leq\eta q_i.
\tag{C28}
\]

The symmetric Schur bound gives \(\|B\|_{\rm op}\leq\eta\), hence the same bound for its synthesis operator \(\mathsf T_w\). Finite-support truncations prove the infinite-support assertion; the row sum on a truncated support is at most the full row sum, and the positive rank-one sum converges in trace norm. QED.

The field magnetization satisfies the entrywise estimate

\[
0\leq m_i(u)
=\int_0^u\sum_jw_j\operatorname{Cov}_v(\sigma_i,\sigma_j)\,dv
\leq u g_i.
\tag{C29}
\]

Here the upper bound is the inherited DSS entrywise comparison with zero field. Nonnegative source weights are essential.

When \(t^2\eta<1\), insert (C29) in (C21). For each positive \(g_i\),

\[
d_i(t)
\leq\int_0^t\frac{2w_iug_i}{1-u^2g_i^2}\,du
=-\frac{w_i}{g_i}\log(1-t^2g_i^2).
\tag{C30}
\]

The function \(x\mapsto-\log(1-t^2x)/x\) increases on \(0<x<t^{-2}\). Thus

\[
\mathsf D_t
\preceq
\frac{-\log(1-t^2\eta)}{\eta}\,\mathsf T_w.
\tag{C31}
\]

Together with (C27), this proves (C4). Its trace can stay of order one even while its operator norm vanishes: this estimate controls its action on **all** linear source directions, rather than only on \(X\).

Let \(\mathsf A_t=(I+\mathsf R_t)^{-1}\). Since
\(\mathsf C_t=(I+\mathsf R_t+\mathsf D_t)^{-1}\), inversion gives
\(\mathsf A_t-\mathsf C_t\succeq0\). The resolvent identity and
\(\|\mathsf A_t\|,\|\mathsf C_t\|\leq1\) give

\[
\|\mathsf A_t-\mathsf C_t\|
\leq\|\mathsf D_t\|.
\tag{C32}
\]

This proves (C5). In particular, for any \(Z,W\in\mathcal H\),

\[
\left|
\operatorname{Cov}_t(Z,W)-\langle Z,\mathsf A_tW\rangle_0
\right|
\leq-\log(1-t^2\eta)\,\|Z\|_0\|W\|_0.
\tag{C33}
\]

This is an additive statement; division by a possibly vanishing fourth-defect or angular normalization would require an additional lower bound.

## 5. The parameter is small in the actual critical model

Let \(w_R^0(x)=e^{-|x|^2/(2R^2)}\), and define in the unchanged critical free state

\[
F_R(x)=(G*w_R^0)(x),\qquad
\lambda_R=F_R(0),\qquad
V_R=\sum_xw_R^0(x)F_R(x).
\tag{C34}
\]

The Gaussian source estimates used here are already recorded in frozen Phase 1 unit 3.3.3, pinned-root-source-flux-and-whole-defect-boundary.md, Section 2:

\[
\lambda_Rw_R^0(x)\leq F_R(x)\leq\lambda_R,\qquad
V_R\asymp R^3\lambda_R,\qquad
\lambda_R\leq C_{\rm IR}R^2.
\tag{C35}
\]

The first two comparisons have short direct explanations. For the lower bound, write the Gaussian translate as
\(w_R^0(x-z)=w_R^0(x)w_R^0(z)e^{x\cdot z/R^2}\), pair \(z\) and \(-z\), and use \(G(z)\geq0\) and \(\cosh\geq1\). For the upper bound, the covariance has a positive spectral measure and the lattice Gaussian has a nonnegative Fourier transform. Thus \(F_R\) is positive definite and \(|F_R(x)|\leq F_R(0)\). Summing the two bounds against \(w_R^0\) proves the comparison for \(V_R\). The last bound is the classical critical infrared input with its original free-state scope, not an assumed pointwise power law.

The coefficients of \(X_R\) in (C6) are \(w_R=w_R^0/\sqrt{V_R}\), so

\[
g_{R,x}=\frac{F_R(x)}{\sqrt{V_R}},\qquad
\eta_R\leq\frac{\lambda_R^2}{V_R}
\leq C\frac{\lambda_R}{R^3}
\leq\frac{C'}R.
\tag{C36}
\]

This proves (C7). Every source is absolutely summable at each real \(R\geq1\), so all preceding identities hold for the full source, without compact-support substitution. For fixed \(T\), choose \(R\) sufficiently large that \(T^2\eta_R\leq1/2\); then (C4)--(C5) are uniform on \(0\leq t\leq T\).

The actual pin events in (C25) also stay uniformly likely:

\[
\Pr_u(\sigma_i=\pm1)
=\frac{1\pm m_i(u)}2
\geq\frac{1-u\sqrt{\eta_R}}2.
\tag{C37}
\]

Thus this formulation has no rare simultaneous all-plus event and no volume-growing likelihood payment at fixed normalized strength. It still retains the sum over sites and the transported observable; their collective lower response remains unknown.

## 5a. Poisson sources, including the original pure-power convention

The companion [symmetry-04.md](symmetry-04.md) develops the needed Poisson susceptibility estimate in the same critical state. Here is the source calculation and its insertion into the operator bound.

For \(s=3-\Delta>3/2\), let
\(p_R(x)=(1+|x|^2/R^2)^{-s}\), \(R\geq1\).
Its positive Gaussian mixture is

\[
p_R(x)=\frac1{\Gamma(s)}
\int_0^\infty u^{s-1}e^{-u}e^{-u|x|^2/R^2}\,du.
\tag{C37a}
\]

Thus its lattice Fourier transform is nonnegative, and
\(\sup_i(G*p_R)(i)\leq\lambda_R^P:=(G*p_R)(0)\).
The elementary inequality
\(1+|x-y|^2/R^2\leq2(1+|x|^2/R^2)(1+|y|^2/R^2)\)
implies

\[
p_R(x-y)\geq2^{-s}p_R(x)p_R(y),\qquad
V_R^P:=\sum_xp_R(x)(G*p_R)(x)\geq c_sR^3\lambda_R^P.
\tag{C37b}
\]

For Gaussian width \(\rho\geq1\), (C35) gives weighted susceptibility at most \(C\rho^2\). For \(\rho<1\), \(G\leq1\) and the lattice Gaussian sum give a constant bound. Inserting this \(C(1+\rho^2)\) bound into (C37a) yields

\[
\lambda_R^P\leq
C\left[1+\frac{R^2}{2(s-1)}\right]\leq C_sR^2.
\tag{C37c}
\]

Therefore the variance-normalized source has \(\eta\leq C_s/R\). A fractional lattice center is handled by its nearest integer translate: its distance from that translate is bounded, and the two positive kernels are pointwise comparable by constants uniform in \(R\geq1\). Since \(G_{ij}\geq0\), the same comparison controls both numerator and variance, giving the estimate uniformly in the fractional center.

For the exact source in this unit,

\[
X_a(z,r)=c a^s\sum_x
\left(\frac{2r}{r^2+|ax-z|^2}\right)^s\sigma_x,
\tag{C37d}
\]

one has \(R=r/a\), fractional center \(z/a\), and common amplitude
\(c\,2^s(a/r)^s\). This common amplitude cancels in variance normalization, so

\[
\sup_i
\left(E_0\!\left[
\frac{X_a(z,r)}{\sqrt{\operatorname{Var}_0X_a(z,r)}}\sigma_i
\right]\right)^2
\leq C_s a/r.
\tag{C37e}
\]

In particular (C9) and (C54) also apply to these normalized Poisson sources, with errors \(O(a/r)\) and \(O((a/r)^{(p-2)/2})\).

There is a separate useful consequence for the original candidate normalization, without dividing the source by its variance. The same calculation gives

\[
\zeta_a:=\sup_i(E_0[X_a(z,r)\sigma_i])^2
\leq C_{s,c}(a/r)^{2s-4}
=C_{s,c}(a/r)^{2-2\Delta}.
\tag{C37f}
\]

For a general unnormalized source \(Y\) of variance \(V_Y>0\), apply (C5) to \(X=Y/\sqrt{V_Y}\) at strength \(t\sqrt{V_Y}\). Its product of squared strength and \(\eta\) is exactly
\(t^2\sup_i(E_0Y\sigma_i)^2\). The decomposition operators represent the same actual field \(tY\). Hence

\[
0\preceq\mathsf A_{a,t}-\mathsf C_{a,t},\qquad
\|\mathsf A_{a,t}-\mathsf C_{a,t}\|
\leq-\log(1-t^2\zeta_a)
=O_T((a/r)^{2-2\Delta})
\tag{C37g}
\]

on each fixed original-strength window, for all sufficiently small \(a/r\). This is a relative-covariance operator estimate on the original linear spin Hilbert space. It is valid for every candidate \(1/2<\Delta<1\), every real sufficiently small mesh, and centers and radii in the stated compact ranges.

No bounded bump variance is needed for (C37g). The uniform inverse bound in this unnormalized convention is only
\(\|\mathsf C_{a,t}^{-1}\|\leq\exp(t^2\operatorname{Var}_0X_a)\); it is not uniform in mesh unless that variance is controlled. Similarly, the scalar covariance error for \(X_a\) itself must multiply (C37g) by its actual variance. The formula must not be turned into a uniform absolute pressure bound by silently dropping that factor.

## 6. A finite-strength comparison with the original fourth defect

Put

\[
\ell_X(t)=1-\operatorname{Var}_tX,\qquad
\psi_X(t)=\langle X,[I-(I+\mathsf R_t)^{-1}]X\rangle_0.
\tag{C38}
\]

Both are nonnegative, and (C5) gives the exact decomposition

\[
\ell_X(t)=\psi_X(t)+\epsilon_X(t),
\quad
\epsilon_X(t)=\langle X,(\mathsf A_t-\mathsf C_t)X\rangle_0\geq0,
\tag{C39}
\]

\[
0\leq\epsilon_X(t)\leq-\log(1-t^2\eta)
\quad(t^2\eta<1).
\tag{C40}
\]

By (C23), functional calculus in \(\mathsf R_t\) gives

\[
e^{-t^2}r_X(t)\leq\psi_X(t)\leq r_X(t).
\tag{C41}
\]

The upper relation between \(r_X\) and \(\ell_X\) is therefore
\(r_X(t)\leq e^{t^2}\ell_X(t)\); the lower is
\(r_X(t)\geq\ell_X(t)+\log(1-t^2\eta)\).

For a bounded positive Ising source, use its retained Lee--Yang product. In the possibly more general limiting notation,

\[
M(z)=e^{bz^2}\prod_j(1+\lambda_jz^2),\qquad
1=2b+2\sum_j\lambda_j,\qquad
K_X=12\sum_j\lambda_j^2.
\tag{C42}
\]

At the present bounded source \(b=0\), but it cancels from the following identity in either case. Direct differentiation gives

\[
\ell_X(t)
=2t^2\sum_j\lambda_j^2
\frac{3+\lambda_jt^2}{(1+\lambda_jt^2)^2}.
\tag{C43}
\]

Each \(\lambda_j\leq1/2\), and \((3+x)/(1+x)^2\) decreases for \(x\geq0\). Consequently

\[
a_tK_X\leq\ell_X(t)\leq b_tK_X,
\quad
a_t=\frac{t^2(3+t^2/2)}{6(1+t^2/2)^2},
\quad b_t=\frac{t^2}{2}.
\tag{C44}
\]

Combining (C40)--(C44) yields, for \(t>0\) with \(t^2\eta<1\),

\[
\boxed{
a_tK_X+\log(1-t^2\eta)
\leq r_X(t)\leq e^{t^2}b_tK_X.
}
\tag{C45}
\]

At \(t=1\), \(a_1=7/27\) and \(b_1=1/2\), which proves (C9).

Thus for the actual sources (C6), a fixed positive lower bound on \(r_{X_R}(1)\) along all sufficiently large real \(R\) is equivalent to a fixed positive lower bound on \(K_{X_R}\). Likewise \(K_{X_R}\to0\) if and only if \(r_{X_R}(1)\to0\). The statements remain valid along any specified sequence without asserting that such a sequence or its limit has been selected. The original normalized Binder parameter is \(\delta_R=K_{X_R}/2\).

### Calibration at zero strength and inherited pinned decomposition

Let \(S(w)=\sum_iw_ig_i^3\). Expanding (C2) at zero gives

\[
\langle X,\mathsf D_tX\rangle_0=t^2S(w)+O(t^4),
\qquad
r_X(t)=t^2\{K_X/2-S(w)\}+O(t^4).
\tag{C46}
\]

The known pinned-GHS identity is

\[
K_X=2S(w)+P(w),
\quad
P(w)=\sum_iw_i[-\kappa_3^{\sigma_i=+1}(X,X,X)]\geq0.
\tag{C47}
\]

It follows that \(\lim_{t\downarrow0}r_X(t)/t^2=P(w)/2\). Identity (C47), its sign, and the small rooted contribution in the critical Gaussian source are all prior Phase 1 results. The present development is the finite-strength conditional action, its uniform operator control, and the quantitative comparison (C45). Integrating the old rooted source-growth flux again would not establish a positive lower bound on \(P\) or on (C25).

## 7. Positive pressure and Mellin remainder budgets

Define the original variance-subtracted pressure

\[
H_X(t)=\tfrac12t^2-\log M(t)
=\int_0^t(t-u)\ell_X(u)\,du.
\tag{C48}
\]

Using (C39), set

\[
H_X^{\mathrm{cond}}(t)=\int_0^t(t-u)\psi_X(u)\,du,
\qquad
E_X(t)=\int_0^t(t-u)\epsilon_X(u)\,du.
\tag{C49}
\]

Then

\[
\boxed{H_X=H_X^{\mathrm{cond}}+E_X,\qquad
H_X^{\mathrm{cond}}\geq0,\quad E_X\geq0.}
\tag{C50}
\]

For \(t^2\eta<1\),

\[
0\leq E_X(t)
\leq\frac{\eta t^4}{12(1-\eta t^2)}.
\tag{C51}
\]

Indeed \(-\log(1-\eta u^2)\leq\eta u^2/(1-\eta t^2)\), and
\(\int_0^t(t-u)u^2du=t^4/12\). At every strength, the simpler bound
\(E_X(t)\leq H_X(t)\leq t^2/2\) holds.

For \(2<p<4\), use the family in normalization-03 with
\(c_p=-\pi/[p\sin(\pi p/2)]>0\). Define

\[
F_p^{\mathrm{cond}}(w)=\frac1{c_p}
\int_0^\infty H_X^{\mathrm{cond}}(t)t^{-p-1}\,dt,
\qquad
E_p(w)=\frac1{c_p}
\int_0^\infty E_X(t)t^{-p-1}\,dt.
\tag{C52}
\]

All integrands are nonnegative. Since both terms are at most \(H_X\), the already paid Mellin endpoints prove their finiteness and (C10)'s equality.

For its quantitative bound, split at \(T=(2\eta)^{-1/2}\). Below \(T\), (C51) gives \(E_X(t)\leq\eta t^4/6\); above \(T\), use \(E_X(t)\leq t^2/2\). Therefore

\[
\boxed{
E_p(w)\leq B_p\eta^{(p-2)/2},\qquad
B_p=\frac1{c_p}
\left[
\frac{2^{(p-4)/2}}{6(4-p)}
+\frac{2^{(p-2)/2}}{2(p-2)}
\right].
}
\tag{C53}
\]

For the actual critical Gaussian sources this is

\[
0\leq F_p(w_R)-F_p^{\mathrm{cond}}(w_R)
\leq C_pR^{-(p-2)/2}.
\tag{C54}
\]

The constants are uniform for \(p\) in compact subintervals of \((2,4)\). No assertion is made about uniformity at the endpoints.

Under the present unit variance, the known interpolation bounds between \(F_p\) and \(K_X\) imply that \(F_p^{\mathrm{cond}}(w_R)\to0\) is equivalent to \(K_{X_R}\to0\). Positive lower floors are likewise equivalent. Thus the entire fractional family can retain macroscopic defect only through the same conditional covariance remainder after the explicit vanishing contribution has been removed.

Independent spins calibrate the distinction: their conditional covariance difference \(\mathsf S_i\) vanishes for every site and field, so \(\mathsf R_t=0\), and all finite-source non-Gaussianity is in \(E_X\). As the positive source becomes diffuse, \(\eta\to0\) and (C53) gives its quantitative disappearance. This calibration is exact and does not substitute an independent model for the critical law.

## 8. Remaining task and source record

The new target is the positive original-law action in (C25) at a fixed normalized strength, for example \(t=1\). Its probabilities, covariance transport, and finite-strength normalization are now controlled, and its one-spin diagonal competitor is uniformly small. A critical lower bound for the weighted sum of conditional covariance contrasts is still missing. Neither positivity of each bracket nor positivity at every fixed radius yields a scale-uniform floor.

The operator identity also permits arbitrary signed testing directions, but it does not force the spatial angular cancellation required by conformal covariance. When the total defect tends to zero, the additive \(O(R^{-1})\) operator error cannot automatically be divided by that defect to compare normalized angle measures.

The fixed power and amplitude, full-real-mesh law convergence, all mixed moments, and the complete Möbius/Ward hierarchy remain open. Nothing here constructs a different Gibbs state or alters the research problem's quantifiers.

Sources and precise inherited inputs:

* [magnetic-inverse-01.md](magnetic-inverse-01.md), especially (I11)--(I14): the finite-coordinate inverse identity and actual opposite-pin covariance remainder. This note extends its formulation and estimates its full relative-operator norm.
* [normalization-04.md](normalization-04.md): the shared two-replica lower covariance lemma, with its own new fractional-Hessian upper and source-smoothing applications. Formula (C14) is reproduced to make this note's operator construction self-contained.
* [normalization-03.md](normalization-03.md): the \(2<p<4\) pressure-deficit Mellin family, Lee--Yang product, endpoint control, and fourth-defect interpolation.
* [Parallel session 2, magnetic-scale.md](https://github.com/TheorySwampland/ising-model-cache/blob/5e7de51cf399f88fe37e7fe1cbe8df2a60bc04ef/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/magnetic-scale.md), read in full at publication, (MS20)--(MS40): independently extends the same preceding inverse identity to a thermodynamic homogeneous field and removes its explicit covariance loss at pressure normalization. Its all-Schwartz extension adopts its named tangent-clustering theorem. The present note treats actual absolutely summable spatial-source tilts, controls the full relative-operator norm, and proves the fixed-strength fourth-defect and Mellin comparisons. These distinct source regimes are not identified; the related parallel remainder conclusion is credited here and is not counted again as an input proved by this note.
* [Frozen Phase 1 unit 3.3.2, fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), Sections 2--3: the full signed absolute-field comparison, credited as an inherited theorem. The earlier session attribution was corrected in provenance-01.
* [Frozen Phase 1 unit 3.3.3, pinned-root-source-flux-and-whole-defect-boundary.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/pinned-root-source-flux-and-whole-defect-boundary.md), read in full, blob a5688d03ef921ff7eda9e95cd98717e75394dd36: the old pinned-GHS decomposition, Gaussian comparisons, critical infrared scale of the rooted contribution, and the limitation of accumulating its positive flux. Its zero-strength decomposition is not counted as a new result here.
* The current entry's exploration-first instruction is followed: this continuation develops new estimates and records their derivations. It does not add an independent review round or infer a theorem from a finite computation.

All displayed deductions in this note are analytic.
