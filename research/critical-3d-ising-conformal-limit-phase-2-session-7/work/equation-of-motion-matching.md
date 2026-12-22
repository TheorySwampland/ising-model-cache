# Exact cubic matching and Gaussian equation-of-motion noise

Date: 2026-10-28 (America/Los_Angeles), continuation batch. Status: author derivation, not independently reviewed or formally certified. No novelty claim is made. The estimates below are consequences of finite-dimensional integration by parts and the already proved radial moment bounds. They do not assume an infrared limit, a susceptibility exponent, or a critical manifold.

## 1. The useful distinction

The complete sign action leaves a difficult critical interaction comparison. Some microscopic composite-operator terms can nevertheless be eliminated exactly before that comparison. For the double-well family, define

\[
 R_x=\phi_x^3-\phi_x-\frac1{4g}\sum_yJ_{xy}\phi_y,
 \qquad R_w=\sum_xw_xR_x,
 \qquad X_w=\sum_xw_x\phi_x .
 \tag{EM1}
\]

Here \(J\) is a symmetric matrix with zero diagonal, \(0\le J_{xy}\le B\), and at most \(D\) nonzero entries per row. The finite-volume density is

\[
 Z^{-1}\exp\left\{\frac12\phi^TJ\phi
                  -g\sum_x(\phi_x^2-1)^2\right\}d\phi.
 \tag{EM2}
\]

Every edge is thus counted once. In particular, nearest-neighbor coupling \(\beta\) means \(J_{xy}=\beta\mathbf1_{x\sim y}\).

Three conclusions are proved:

1. For every fixed \(p\ge1\), \(\|R_w\|_p\le C_p(B,D)\|w\|_2/\sqrt g\), uniformly in graph volume and \(g\ge1\).
2. At target-type normalization \(a^{3-\Delta}\), the raw cubic field is the linear soft field times \(1+3\beta/(2g)\), plus an error vanishing in every fixed \(L^p\), uniformly over all \(g\ge1\). No hardening-versus-mesh growth condition is needed for this operator comparison.
3. At its own noise normalization, \(\sqrt{2g}\,R\) becomes a Gaussian field as \(g\to\infty\). In a joint hardening/infrared limit this noise is asymptotically independent of any convergent linear soft-field cylinders. This does not say that the soft field is Gaussian.

The limiting object in conclusion 2 is not a cube of a limiting distribution. It is the limit, if it exists, of a specified lattice composite with explicit mixing and contacts.

## 2. Exact integration by parts and contact identities

Write \(D_w=\sum_xw_x\partial_{\phi_x}\). The logarithmic derivative of EM2 is \(-4gR_x\). Quartic tails remove the boundary terms for polynomial functions and for exponentials of linear forms. Consequently

\[
 \boxed{\mathbb E[R_wF]=\frac1{4g}\mathbb E[D_wF].}
 \tag{EM3}
\]

In particular, \(\mathbb ER_w=0\). For any finite list of weights \(v_i\),

\[
 \mathbb E\left[R_w\prod_{i=1}^nX_{v_i}\right]
 =\frac1{4g}\sum_{i=1}^n(w\cdot v_i)
                 \mathbb E\prod_{j\ne i}X_{v_j}.
 \tag{EM4}
\]

Equivalently, differentiating the finite-dimensional generating identity

\[
 \frac{\mathbb E[R_w e^{\sum_i t_iX_{v_i}}]}
      {\mathbb E e^{\sum_i t_iX_{v_i}}}
 =\frac1{4g}\sum_i t_i(w\cdot v_i)
 \tag{EM5}
\]

at zero gives

\[
 \kappa(R_w,X_v)=\frac{w\cdot v}{4g},\qquad
 \kappa(R_w,X_{v_1},\ldots,X_{v_n})=0\quad(n\ge2).
 \tag{EM6}
\]

Only one \(R\)-insertion occurs in EM6; it is not a statement that all cumulants of \(R\) vanish. Disjoint supports eliminate even the second-order contact. The exact two-score covariance is

\[
 \mathbb E[R_wR_v]
 =\frac1{4g}\sum_xw_xv_x(3\mathbb E\phi_x^2-1)
       -\frac1{16g^2}w^TJv .
 \tag{EM7}
\]

Thus the two-point function of this particular composite has only one-site and nearest-neighbor contacts when \(J\) is nearest-neighbor. This is consistent with long-range correlations of \(\phi\): cancellation in EM1, rather than decay of those correlations, proves EM7.

## 3. Uniform all-order bounds for the score

For integer \(p\ge1\), the maximizing-site integration-by-parts bound already derived in [critical-window.md](critical-window.md), Lemma 3.1, gives

\[
 \sup_x\|\phi_x^2\|_p
 \le m_p(g):=1+\frac{2p-1+DB}{4g}.
 \tag{EM8}
\]

The derivative of the composite in its own direction is

\[
 D_wR_w=\sum_xw_x^2(3\phi_x^2-1)-\frac1{4g}w^TJw.
 \tag{EM9}
\]

Since \(|w^TJw|\le DB\|w\|_2^2\), Minkowski's inequality implies

\[
 \|D_wR_w\|_p
 \le\left(3m_p(g)+1+\frac{DB}{4g}\right)\|w\|_2^2.
 \tag{EM10}
\]

Apply EM3 with \(F=R_w^{2p-1}\), and then Hölder:

\[
 \|R_w\|_{2p}^{2p}
 =\frac{2p-1}{4g}\mathbb E[R_w^{2p-2}D_wR_w]
 \le\frac{2p-1}{4g}\|R_w\|_{2p}^{2p-2}
                               \|D_wR_w\|_p.
 \tag{EM11}
\]

If \(\|R_w\|_{2p}=0\) the desired conclusion is immediate; otherwise division yields the explicit estimate

\[
 \boxed{\|R_w\|_{2p}^2
 \le\frac{2p-1}{4g}
       \left(3m_p(g)+1+\frac{DB}{4g}\right)\|w\|_2^2.}
 \tag{EM12}
\]

All other fixed \(L^p\) bounds follow by increasing the even exponent. The Hessian in EM9 need not be positive at every configuration; the proof only uses its absolute \(L^p\) bound. It therefore imposes no uniform convexity condition on the double well.

These identities pass to free-box infinite-volume limits for finite-support weights and polynomial cylinders using the uniform moments. EM12 then extends \(R_w\) by \(L^p\) completion to \(w\in\ell^2\). For \(w\in\ell^1\cap\ell^2\), this completion agrees with the separately convergent sums in EM1. Schwartz lattice weights belong to both spaces at every fixed mesh.

## 4. Cubic-to-linear matching at physical scales

Now take the infinite cubic lattice, \(J_{xy}=\beta\mathbf1_{x\sim y}\), \(0\le\beta\le B\), and any free-box limit. Let

\[
 \Phi^{(k)}_{a,g}(f)
   =c\,a^{3-\Delta}\sum_x\phi_x^k f(ax),\qquad k=1,3,
 \quad f\in\mathcal S(\mathbb R^3),
 \tag{EM13}
\]

where \(c\) and the trial exponent \(\Delta\) are fixed. Define the unscaled lattice difference

\[
 (\mathscr D_af)(z)
 =\sum_{i=1}^3\{f(z+ae_i)+f(z-ae_i)-2f(z)\}.
 \tag{EM14}
\]

Reindexing the absolutely summable nearest-neighbor terms in EM1 gives the exact equality

\[
 \Phi^{(3)}_{a,g}(f)
 -\left(1+\frac{3\beta}{2g}\right)\Phi^{(1)}_{a,g}(f)
 = R_{w_a}+\frac{\beta}{4g}\Phi^{(1)}_{a,g}(\mathscr D_af),
 \quad w_{a,x}=c\,a^{3-\Delta}f(ax).
 \tag{EM15}
\]

Schwartz estimates and Taylor's theorem give, uniformly for \(0<a\le1\),

\[
 \|w_a\|_2\le C_fa^{3/2-\Delta},
 \qquad
 a^3\sum_x|(\mathscr D_af)(ax)|\le C_fa^2 .
 \tag{EM16}
\]

The second inequality follows by writing each centered difference as an integral of the corresponding second derivative along a segment, and using a Schwartz envelope uniform over shifts of length at most one. Thus EM8, Minkowski, and EM12 prove

\[
 \boxed{
 \left\|\Phi^{(3)}_{a,g}(f)
 -\left(1+\frac{3\beta}{2g}\right)\Phi^{(1)}_{a,g}(f)\right\|_p
 \le C_{p,f,B,c}
 \left(\frac{a^{3/2-\Delta}}{\sqrt g}
                   +\frac{a^{2-\Delta}}g\right).}
 \tag{EM17}
\]

This vanishes for every \(\Delta<3/2\), in particular throughout the required \((1/2,1)\), uniformly over \(g\ge1\) and bounded \(\beta\). At a moving critical parameter the existing convergence of \(\beta_c(g)\) supplies the eventual bound on \(\beta\). No existence of the field limit was used.

If \(g(a)\to\infty\) and the linear field is bounded in every fixed moment on a finite list of tests, then the coefficient \(1+3\beta/(2g)\to1\), and the raw cubic fields share the same finite-dimensional limit and all mixed moments. For fixed \(g\), the coefficient remains the explicitly displayed one. Moment transfer uses Hölder and a telescoping product; it is conditional on the bounded linear-field moments and does not manufacture them.

In particular this gives a controlled lattice composite that a subsequent observable RG can remove. It does not justify the continuum expression \(\Phi^3\), assert an operator scaling dimension, or determine a renormalized quartic coupling.

## 5. A quantitative Gaussian factorization identity

The score can be viewed at its own fluctuation scale:

\[
 N_\lambda=\sqrt{2g}\,R_\lambda,\qquad
 \mathcal V_{\lambda,\eta}
   =\frac12\sum_x\lambda_x\eta_x(3\phi_x^2-1)
                      -\frac1{8g}\lambda^TJ\eta .
 \tag{EM18}
\]

EM3 and the chain rule imply, for a smooth bounded function \(F\) of score coordinates \(N_{\lambda_i}\) and linear coordinates \(X_{w_j}\),

\[
 \mathbb E[N_{\lambda_i}F]
  =\sum_k\mathbb E[
           \mathcal V_{\lambda_i,\lambda_k}\partial_{N_k}F]
      +\sum_j\frac{\lambda_i\cdot w_j}{\sqrt{8g}}
                                      \mathbb E[\partial_{X_j}F].
 \tag{EM19}
\]

The radial bounds imply, for every fixed \(p\),

\[
 \sup_x\|\phi_x^2-1\|_p\le C_p(B,D)g^{-1/2}.
 \tag{EM20}
\]

Indeed, factor \(\phi_x^2-1=(|\phi_x|-1)(|\phi_x|+1)\), use Hölder, and combine the radial \(L^{2p}\) estimate with EM8. Therefore

\[
 \|\mathcal V_{\lambda,\eta}-\lambda\cdot\eta\|_p
 \le C_p(B,D)g^{-1/2}\|\lambda\|_2\|\eta\|_2.
 \tag{EM21}
\]

This estimate uses no decorrelation of the amplitudes. Even an atypical correlated sign configuration cannot change its volume-independent bound.

For real finite-support \(\lambda,w\), set
\(\chi(s)=\mathbb E e^{i(sN_\lambda+X_w)}\). EM19 gives

\[
 \chi'(s)
  =-s\,\mathbb E[\mathcal V_{\lambda,\lambda}
                         e^{i(sN_\lambda+X_w)}]
       -\frac{\lambda\cdot w}{\sqrt{8g}}\,\chi(s).
 \tag{EM22}
\]

Solve the linear equation with main coefficient \(s\|\lambda\|_2^2\) on \(0\le s\le1\). Its integrating-factor kernel after evaluation at one is at most one. Since \(|\chi(s)|\le1\), EM21 yields

\[
 \boxed{
 \left|\mathbb E e^{i(N_\lambda+X_w)}
        -e^{-\|\lambda\|_2^2/2}\mathbb E e^{iX_w}\right|
 \le C(B,D)g^{-1/2}\|\lambda\|_2^2
                   +\frac{|\lambda\cdot w|}{\sqrt{8g}}.}
 \tag{EM23}
\]

Linearity in \(\lambda,w\) gives the multivariate version immediately. The first term could retain an inessential factor \(1/2\); it is absorbed into \(C\). No bound on the variance of \(X_w\) is required for this characteristic-function comparison.

## 6. White-noise cylinders in every joint hardening window

Choose any \(g(a)\to\infty\), bounded \(\beta(a)\), and

\[
 \mathcal N_{a,g}(f)
       =\sqrt{2g}\,a^{3/2}\sum_xR_xf(ax).
 \tag{EM24}
\]

For \(\lambda_{a,x}=a^{3/2}f(ax)\),

\[
 \|\lambda_a\|_2^2\to\int f^2,\qquad
 \lambda_a\cdot w_a
     =c\,a^{3/2-\Delta}
               \left(a^3\sum_xf(ax)h(ax)\right).
 \tag{EM25}
\]

EM23 thus proves, for every finite list of real Schwartz tests and coefficients,

\[
 \mathbb E e^{\,i\sum_i t_i\mathcal N_{a,g}(f_i)
                   +i\sum_j u_j\Phi^{(1)}_{a,g}(h_j)}
 -\exp\!\left[-\frac12\left\|\sum_i t_if_i\right\|_{L^2}^2\right]
       \mathbb E e^{\,i\sum_j u_j\Phi^{(1)}_{a,g}(h_j)}
 \longrightarrow0 .
 \tag{EM26}
\]

This holds for \(\Delta<3/2\) with no rate relation between hardening and mesh. The \(\mathcal N\)-cylinders converge to centered Gaussian white-noise cylinders. Whenever the \(\Phi^{(1)}\)-cylinders have a limit, their joint limit with \(\mathcal N\) is the product with that white noise. The result is stated for finite-dimensional distributions; a separate distribution-space tightness assertion is unnecessary for the bridge established here.

If the chosen linear-field cylinders have uniform moments of every fixed order, EM26 also holds at the level of every mixed moment. To see this directly, apply EM19 to products of \(N\)- and \(X\)-coordinates. EM12 uniformly bounds all \(N\)-moments. Replacing each \(\mathcal V\) by its deterministic inner product incurs an error tending to zero by EM21 and Hölder. The \(N\)-\(X\) derivative terms tend to zero by EM25. Induction on the number of \(N\)-factors then gives the Gaussian Wick recursion times the original \(X\)-moments, including zero for an odd number of \(N\)-factors.

At fixed \(g\), EM21 does not tend to zero as \(a\downarrow0\); this argument therefore does not claim a fixed-\(g\) white-noise theorem. Similarly, it does not turn Gaussian equation-of-motion noise into a Gaussian theorem for the long-range field. It isolates a contact-dominated degree of freedom that is asymptotically independent on every successful hardening/infrared path.

## 7. Relation to the unresolved infrared problem

The new estimates remove a specific cubic composite and show exactly how its contact noise scales. They do not control the difference between the critical soft sign interaction and the original nearest-neighbor Ising interaction. They also do not produce a non-Gaussian lower bound, pure-power normalization, or full-law uniqueness.

The first-order sign score in [local-effective-action.md](local-effective-action.md) remains a nontrivial even interaction. EM3 is an odd field equation, not a proof that this entire action perturbation is redundant. Replacing that score by zero would discard the unresolved thermal response.

Parallel session 9, at commit 56d8b6748f6528c962bb6f63b45124b61c485f04, records a different Ising conditional-score subtraction for scalar anisotropy contacts. Its [status](https://github.com/TheorySwampland/ising-model-cache/blob/56d8b6748f6528c962bb6f63b45124b61c485f04/research/critical-3d-ising-conformal-limit-phase-2-session-9/output/status.md) was read for context. No theorem from it is imported here. The present identities are derived directly for the quartic lattice density.

### Sources and dependency scope

- [critical-window.md](critical-window.md), Lemmas 3.1 and 4.1: prior author derivations of the uniform one-site moments and radial concentration used in EM8 and EM20.
- [critical-temperature.md](critical-temperature.md): eventual boundedness and convergence of the moving critical coupling; needed only when specializing the parameter path to \(\beta_c(g)\).
- Gubinelli–Hofmanová, [A PDE construction of the Euclidean \(\Phi^4_3\) quantum field theory, arXiv:1810.01700v4](https://arxiv.org/abs/1810.01700v4), records a continuum integration-by-parts hierarchy and a renormalized cubic distribution. It is context, not an input theorem for EM1–EM26; no identification with that continuum construction is asserted.
