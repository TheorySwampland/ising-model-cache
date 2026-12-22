# A positive angular measure for the nonlinear magnetic deficit

Date: 2026-10-27. Exploration with complete author-level derivations; independent review remains outstanding. This note continues [symmetry-01.md](symmetry-01.md) and uses the established Phase 1 positive-field Loewner comparison, with a conditional-projection presentation in [normalization-02.md](normalization-02.md). It does not prove the original scaling-limit proposition.

**Source correction.** The full signed envelope comparison, including positive-field Loewner monotonicity, was already proved in [Phase 1 `fourth-cumulant-matrix-and-field-comparison.md`, Section 3](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), frozen blob `0737ca3d32e3fbb2078b86e61830b2560bdb92c7`. It is an inherited input here. The angular-measure and geometric deductions below retain their stated scope.

## 1. Result and scope

The signed quadrupole under the positive Poisson background has an exact representation through a positive measure on the boundary sphere. At finite mesh the measure records the loss of the original spin covariances as the positive source is turned on. It retains the source signs through a bounded angular observable; taking an absolute envelope is unnecessary.

This yields two kinds of result.

* For the actual finite-mesh source, the non-Gaussian pressure deficit satisfies a matrix identity, a gradient bound, and a Hessian lower bound on hyperbolic four-space. Every scale derivative is retained. No critical power law, uniform variance bound, or field limit is assumed for these identities.
* Under the full pure-power/Riesz limiting hypotheses stated in Section 7, the angular deficit measure has a quantitatively constrained second-moment matrix. Every tilted directional gradient variance decreases, and the conformal anisotropy is bounded by the scalar non-Gaussian energy loss. Its vanishing is still a separate signed condition.

The finite-strength measure converges, as the source strength goes to zero, to the rooted fourth-defect measure. Thus the construction is a real-positive-field extension of the fourth-order current geometry; it does not replace that geometry by a Gaussian model.

## 2. The covariance-loss input

Let a finite zero-field ferromagnetic Ising model have spins \(\sigma_i\), and let \(w_i\ge0\). Write

\[
X=\sum_iw_i\sigma_i,\qquad
P(t)=\log E e^{tX},\qquad
m(t)=P'(t),\qquad V=EX^2.
\tag{A1}
\]

The expectation \(E_t\) has density \(e^{tX-P(t)}\) relative to the original zero-field law. Its underlying magnetic field is exactly \(tw\). Set

\[
G_{ij}=E\sigma_i\sigma_j,\qquad
C_t(i,j)=\operatorname{Cov}_t(\sigma_i,\sigma_j),\qquad
K_t=G-C_t.
\tag{A2}
\]

The inputs, with their distinct meanings retained, are

\[
K_t(i,j)\ge0\quad\text{entrywise},\qquad K_t\succeq0
\quad(t\ge0).
\tag{A3}
\]

The first is the zero-field maximum covariance comparison. The second is the positive-field consequence of the established Phase 1 envelope theorem, Section 3 cited above: covariance decreases in matrix order when a nonnegative field is increased coordinatewise. The companion [normalization-02.md](normalization-02.md) supplies a conditional-projection presentation using free ghosts and the fixed-pair zero-field fourth-cumulant form. A3 applies to arbitrary signed test vectors in its matrix statement; it is not inferred merely from entrywise positivity.

Only the finite-graph statement is needed initially. Section 6 passes the resulting identities to the prescribed critical free state, with the original summable source and its actual tilt.

## 3. A positive pair measure and its angular marginal

For \(t>0\), define the sitewise nonlinear magnetization deficit

\[
r_i(t)=t\sum_jG_{ij}w_j-E_t\sigma_i.
\tag{A4}
\]

Differentiating the magnetization along the same positive source gives the exact formula

\[
r_i(t)=\sum_jw_j\int_0^tK_u(i,j)\,du\ge0.
\tag{A5}
\]

The total deficit and its divided version are

\[
D(t)=\sum_iw_ir_i(t)=tV-m(t),\qquad
d(t)=D(t)/t=V-m(t)/t.
\tag{A6}
\]

When \(D(t)>0\), the array

\[
\widehat\nu_t(i,j)=
\frac{w_iw_j\int_0^tK_u(i,j)\,du}{D(t)}
\tag{A7}
\]

is a symmetric probability measure on ordered pairs of source sites. Moreover it is a positive semidefinite matrix: for every real \(f\),

\[
\sum_{i,j}f_i f_j\widehat\nu_t(i,j)\ge0.
\tag{A8}
\]

This follows by conjugating \(\int_0^tK_u\,du\succeq0\) with the diagonal matrix of source weights. Let \(\nu_t\) be the first marginal, so

\[
\nu_t(i)=\frac{w_ir_i(t)}{D(t)}.
\tag{A9}
\]

For every bounded real shape \(f_i\), the signed source \(Z_f=\sum_iw_if_i\sigma_i\) obeys

\[
\boxed{
E_t Z_f=t\operatorname{Cov}_0(Z_f,X)
-t d(t)\,\nu_t(f).
}
\tag{A10}
\]

There is no sign assumption on \(f\) in A10. The sign-changing factor remains inside the expectation under \(\nu_t\).

For a nonzero finite positive source, \(D(t)>0\) at every \(t>0\). One way to see strictness is the Lee–Yang product used below: a nonconstant bounded source cannot have a purely Gaussian moment generating function. In fact the nonnegative fourth-defect kernel gives \(-\kappa_4(X)\ge2\sum_iw_i^4>0\). For a limiting Gaussian source, \(D\) may vanish; all statements involving the normalized measure are then restricted to \(D>0\), while the unnormalized identities remain valid.

## 4. Exact finite-mesh geometry

Retain the parameters and source of symmetry-01:

\[
\tfrac12<\Delta<1,\quad s=3-\Delta,\quad
\lambda=s(3-s),\quad
B_q(x)=\left(\frac{2r}{r^2+|x-z|^2}\right)^s,
\quad q=(z,r)\in\mathbb H^4,
\tag{A11}
\]

\[
w_{a,q}(x)=ca^s B_q(ax),\qquad
X_a(q)=\sum_xw_{a,q}(x)\sigma_x.
\tag{A12}
\]

The parameters \(\Delta,c\) in this construction remain arbitrary in the displayed range. Define, in the orthonormal hyperbolic frame \(E_0=r\partial_r\), \(E_i=r\partial_{z_i}\), the unit boundary vector

\[
u_0(q;x)=\frac{|ax-z|^2-r^2}{r^2+|ax-z|^2},\qquad
u_i(q;x)=\frac{2r(ax_i-z_i)}{r^2+|ax-z|^2}.
\tag{A13}
\]

Thus \(|u|=1\). The already explicit kernel derivatives are

\[
\nabla_H w=swu,\qquad
\nabla_H^2w=s(s+1)w\,u\otimes u-sw g_H.
\tag{A14}
\]

All objects in A1–A10 now depend on \((a,q)\). Push the marginal measure A9 onto the sphere by the map A13, and put

\[
b=\nu_t(u),\qquad M=\nu_t(u\otimes u).
\tag{A15}
\]

They satisfy \(\operatorname{tr}M=1\), \(M\succeq b\otimes b\), and \(|b|\le1\). Write

\[
\mathcal D_a(q,t)=\frac12 V_a(q)-\frac1{t^2}P_a(q,t),
\qquad
\Gamma_t(q)=\operatorname{Cov}_t(\nabla_HX_a,\nabla_HX_a).
\tag{A16}
\]

Here \(\Gamma_t\) is a covariance matrix; a finite-mesh radial tilted mean is not silently set to zero. A3 gives \(\Gamma_0-\Gamma_t\succeq0\).

Differentiating A16 once and using A4 gives

\[
\nabla_H\mathcal D_a
=\sum_x\nabla_Hw_x
\left(\sum_yG_{xy}w_y-\frac{E_t\sigma_x}{t}\right)
=s d\,b.
\tag{A17}
\]

Differentiating twice separates the two covariance matrices and the original kernel Hessian:

\[
\begin{aligned}
\nabla_H^2\mathcal D_a
&=\Gamma_0-\Gamma_t
+\frac1t\sum_x(\nabla_H^2 w_x)r_x(t)\\
&=\Gamma_0-\Gamma_t
+s(s+1)d M-sd g_H.
\end{aligned}
\tag{A18}
\]

Consequently the exact finite-mesh identities are

\[
\boxed{
\nabla_H\mathcal D_a=s d\,\nu_t(u),\qquad
\nabla_H^2\mathcal D_a
=\Gamma_0-\Gamma_t-sd\,[g_H-(s+1)\nu_t(u\otimes u)].
}
\tag{A19}
\]

Taking the trace gives

\[
\boxed{
\Delta_H\mathcal D_a
=\operatorname{tr}(\Gamma_0-\Gamma_t)-\lambda d.
}
\tag{A20}
\]

There is no omitted center average, scale derivative, or normalization term. These identities concern \(\log Ee^{tX}\), hence their covariance terms differ from an uncentered squared-gradient identity by the actual tilted gradient means.

The positive matrix in A18 and Jensen's inequality give the stronger Hessian estimate

\[
\boxed{
\nabla_H^2\mathcal D_a+sd g_H
\succeq \frac{s+1}{s d}
\nabla_H\mathcal D_a\otimes\nabla_H\mathcal D_a.
}
\tag{A21}
\]

It holds wherever \(d>0\). In particular,

\[
|\nabla_H\mathcal D_a|\le sd,
\qquad
\nabla_H^2\mathcal D_a\succeq-sd g_H,
\qquad
\Delta_H\mathcal D_a\ge-\lambda d.
\tag{A22}
\]

## 5. Lee–Yang comparison and scale meaning

For the positive source, use the Lee–Yang representation

\[
Ee^{zX}=e^{bz^2}\prod_j(1+\rho_j z^2),
\qquad b\ge0,\quad \rho_j\ge0,\quad \sum_j\rho_j<\infty.
\tag{A23}
\]

The finite-mesh source is bounded and has \(b=0\); allowing \(b\) includes a possible scaling-limit Gaussian factor. The source-class input and its local-uniform passage are the ones used in symmetry-01, Section 7, based on Newman–Wu. Direct substitution gives

\[
\mathcal D(t)=\frac1{t^2}\sum_j
[\rho_jt^2-\log(1+\rho_jt^2)],
\qquad
d(t)=2t^2\sum_j\frac{\rho_j^2}{1+\rho_jt^2}.
\tag{A24}
\]

For \(x\ge0\),

\[
\frac{x^2}{2(1+x)}
\le x-\log(1+x)\le\frac{x^2}{1+x}.
\tag{A25}
\]

For example the lower bound follows by differentiating the difference, whose derivative is \(x^2/[2(1+x)^2]\ge0\); the upper bound is equivalent to \(\log(1+x)\ge x/(1+x)\). Therefore

\[
\boxed{2\mathcal D\le d\le4\mathcal D.}
\tag{A26}
\]

Together with A21–A22 this proves the original-model bounds

\[
\boxed{
|\nabla_H\log\mathcal D_a|\le4s,
\qquad
\nabla_H^2\mathcal D_a+4s\mathcal D_a g_H
\succeq\frac{s+1}{4s\mathcal D_a}
\nabla_H\mathcal D_a\otimes\nabla_H\mathcal D_a,
}
\tag{A27}
\]

and

\[
\boxed{\Delta_H\mathcal D_a+4\lambda\mathcal D_a\ge0.}
\tag{A28}
\]

Along a hyperbolic geodesic of length L, A27 implies

\[
e^{-4sL}\mathcal D_a(q,t)
\le\mathcal D_a(q',t)
\le e^{4sL}\mathcal D_a(q,t).
\tag{A29}
\]

In particular, exact source reparametrization gives
\(\mathcal D_a(0,r;t)=\mathcal D_{a/r}(0,1;t)\). Thus A29 controls how fast the nonlinear pressure deficit can change between finite scales; it does not make it monotone or prove convergence.

At \(q_*=(0,1)\), put \(\ell=\log(1/a)\). The radial part of A17 is the exact drift formula

\[
\boxed{
\partial_\ell\mathcal D_a=s d\,\nu_t(u_4).
}
\tag{A30}
\]

The three spatial components vanish at the centered source by the lattice reflections. The radial component is unpaid in general. A21 gives, without discarding it,

\[
\partial_\ell^2\mathcal D_a
\ge\frac{s+1}{s d}(\partial_\ell\mathcal D_a)^2-sd.
\tag{A31}
\]

The finite-strength pressure/diffusion identity in [scale-pressure-02.md](scale-pressure-02.md) keeps the instantaneous covariance-loss pair law; A7 instead integrates that same loss from zero to t. The two measures have different denominators and must not be interchanged.

## 6. Passage to the original critical free law

At a fixed mesh, \(\sum_xw_{a,q}(x)<\infty\), locally uniformly in q. All fixed q derivatives of w have the same summable envelope. Consequently X and its derivatives are bounded random variables at each fixed mesh.

First truncate the source and exhaust finite free boxes. Cylinder convergence gives convergence of the tilted moments for the finite source. Then remove the source truncation using its deterministic \(\ell^1\) tail. The denominators of the tilted expectations remain positive; for zero-field symmetric sources they are at least one. This passes A2–A6, all finite-dimensional covariance quadratic forms, and A17–A22 to the prescribed critical infinite-volume free state.

The pair measure itself can also be defined directly through A7 in that state. Its entries are nonnegative, and its total mass is the absolutely convergent sum in A6. For bounded site functions, truncation passes A8. This avoids claiming convergence of a nonlocal current event under local weak current convergence.

No one-bump variance premise is needed for these fixed-mesh statements. Such a premise is needed for the following scaling-limit passage, where boundedness at each mesh alone does not give uniform integrability.

## 7. Conditional pure-power limit and a constrained angular measure

Assume here the full pure-power field/moment limit and its Riesz two-point function, together with the uniform positive-bump variance bound of symmetry-01, Section 5. These are hypotheses; none is proved by A19 or A27. The bump bound transfers every fixed smooth sphere source, all Poisson-source q derivatives, and the required fixed exponential moments.

The resulting onepoint law of X(q) is independent of q. Put

\[
V=EX^2,\qquad m(t)=(\log Ee^{tX})',\qquad
L(t)=m(t)/t,\qquad d(t)=V-L(t).
\tag{A32}
\]

Whenever d(t)>0, A10 defines a limiting positive probability measure \(\nu_t\) on the sphere. Concretely, the numerator converges for every smooth f:

\[
td(t)\nu_t(f)
=t\operatorname{Cov}_0(\Psi(f),X)-E_t\Psi(f).
\tag{A33}
\]

Its finite-mesh positive measures have compact underlying space, and convergence on smooth functions identifies a unique weak limit. Similarly A7 determines a positive symmetric pair measure through all smooth tensor tests; its positive semidefinite kernel property survives. No density with respect to round area is asserted.

Constancy of the onepoint law makes \(\nabla\mathcal D=\nabla^2\mathcal D=0\). Equations A19 now imply

\[
\nu_t(u)=0,
\qquad
\boxed{
\Gamma_0-\Gamma_t=sd(t)[I-(s+1)M_t],
\quad M_t=\nu_t(u\otimes u).
}
\tag{A34}
\]

The target Riesz covariance gives \(\Gamma_0=\lambda V I/4\). The onepoint trace identity gives \(\operatorname{tr}\Gamma_t=\lambda L(t)\). The established positive-field Loewner comparison therefore gives

\[
\boxed{
\frac{s-2}{s+1}I\preceq M_t\preceq\frac1{s+1}I.
}
\tag{A35}
\]

The upper bound is A34 and \(\Gamma_0-\Gamma_t\succeq0\). Since \(\operatorname{tr}M_t=1\), the sum of the other three eigenvalues is at most \(3/(s+1)\), which proves the lower bound. In terms of Delta the bounds are \((1-\Delta)/(4-\Delta)\) and \(1/(4-\Delta)\). These constrain the angular measure without asserting that it is round.

Suppose also that the supplied limit is spatially rotation invariant. The centered tilted gradient covariance has the form

\[
\Gamma_t=\operatorname{diag}(B_0(t),B_s(t),B_s(t),B_s(t)),
\qquad B_0+3B_s=\lambda L(t).
\tag{A36}
\]

The same conclusion for this second-rank tensor follows from the inherited cubic symmetries. With

\[
\mathcal A(t)=B_0(t)-B_s(t),\qquad
Q(u)=u_4^2-\tfrac13\sum_{i=1}^3u_i^2,
\tag{A37}
\]

the Riesz covariance has \(\operatorname{Cov}(\Psi(Q),X)=0\). Therefore A33 and the Hessian formula of symmetry-01 give

\[
\boxed{
E_t\Psi(Q)=-td(t)\nu_t(Q),\qquad
\mathcal A(t)=s(s+1)d(t)\nu_t(Q).
}
\tag{A38}
\]

The sign in the second formula is positive: both the magnetization deficit formula and the previous anisotropy-to-quadrupole formula have a minus sign.

The two directional losses
\(\lambda V/4-B_0\) and \(\lambda V/4-B_s\) are nonnegative and have sum, with spatial multiplicity three, \(\lambda d\). It follows that

\[
\boxed{
-\lambda d(t)\le\mathcal A(t)\le\tfrac13\lambda d(t).
}
\tag{A39}
\]

Equivalently,

\[
-\frac{\Delta}{s+1}\le\nu_t(Q)
\le\frac{\Delta}{3(s+1)}.
\tag{A40}
\]

The independent positivity \(\Gamma_t\succeq0\) gives
\(-\lambda L/3\le\mathcal A\le\lambda L\). Combining it with A39 yields the sharper all-strength interval

\[
\boxed{
-\lambda\min\{d(t),L(t)/3\}
\le\mathcal A(t)
\le\lambda\min\{d(t)/3,L(t)\}.
}
\tag{A41}
\]

In particular \(|\mathcal A(t)|\le\lambda V/4\). More usefully near zero source, the Lee–Yang identity gives, with \(K=-\kappa_4(X)\),

\[
0\le d(t)\le Kt^2/6,
\qquad
-\lambda Kt^2/6\le\mathcal A(t)\le\lambda Kt^2/18.
\tag{A42}
\]

Thus the conformal anisotropy is controlled by the same scalar nonlinear loss as the total gradient energy, with asymmetric constants fixed by the three spatial directions. No absolute higher-order envelope or exponential-in-variance factor is used.

If the limiting Lee–Yang representation happens to have no Gaussian factor, then \(L(t)\to0\) as \(t\to\infty\): use dominated convergence in \(L=2b+2\sum_j\rho_j/(1+\rho_jt^2)\). In that additional case A41 implies \(\mathcal A(t)\to0\) at large t, and A34 gives \(M_t\to I/4\). Absence of the Gaussian factor is not proved here. Nor does decay at both endpoints force vanishing at intermediate t.

## 8. Fourth-order limit and what remains unpaid

At a fixed finite source, Taylor expansion at zero gives

\[
r_i(t)=-\frac{t^3}{6}\kappa_4(\sigma_i,X,X,X)+O(t^5),
\qquad
D(t)=\frac{t^3}{6}K+O(t^5).
\tag{A43}
\]

When K>0, the angular marginal therefore tends to the rooted fourth-defect law

\[
\nu_0(i)=\frac{-w_i\kappa_4(\sigma_i,X,X,X)}K.
\tag{A44}
\]

The pair law tends to

\[
\widehat\nu_0(i,j)
=\frac{-w_iw_j\kappa_4(\sigma_i,\sigma_j,X,X)}K.
\tag{A45}
\]

Both formulas keep repeated sites and all original source coefficients. Entrywise positivity follows from the Ising fourth-defect kernel; positive semidefiniteness of A45 follows from the fixed-pair signed fourth form or from A8. Uniform exponential/moment bounds permit the same expansion for the limiting source where the preceding assumptions hold.

The meaningful remaining condition is now explicit:

\[
\nu_t(Q)=0\quad\text{for every fixed }t>0.
\tag{A46}
\]

For a non-Gaussian limiting positive source, d(t)>0 at every positive t, so A38 makes A46 equivalent to this second-gradient conformal test. The comparison A35 gives a genuine interval around the isotropic matrix \(I/4\), not a singleton. In particular the matrix relations and their positivity allow unequal radial and spatial entries. They cannot by themselves prove A46.

The finite-mesh problem is stronger still: A30 identifies a nonzero first angular moment with the original scale drift, while A18 retains the second derivative. Setting these derivatives to zero before a full limiting or tail argument would discard the normalization problem. A27–A31 restrict possible trajectories but give no sign of the drift and no integrable tail.

Even A46 would settle only the displayed quadrupole/Fisher test. The complete higher-source spherical Ward hierarchy in the original task would remain unless a separate closure theorem were established.

## 9. Source and handoff

* [symmetry-01.md](symmetry-01.md), Sections 2, 5–8: the original Poisson family, the one-bump tail/moment extension, the conditional Stein/Lee–Yang trace identity, and the explicit quadrupole.
* Phase 1 `3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md`, Section 3, at the frozen commit and blob linked in the source correction above: the prior signed envelope and positive-field Loewner comparison. [normalization-02.md](normalization-02.md) supplies the local conditional-projection presentation and summable-source passage. The inherited matrix order supplies the matrix part of A3; entrywise comparison alone would not pay A21, A35, or A39.
* [scale-pressure-02.md](scale-pressure-02.md): the companion finite-scale pressure equation with the instantaneous covariance-loss angular pair measure.
* Phase 1 `research/critical-3d-ising-conformal-limit-3/work/spherical-response.md`, fixed at `TheorySwampland/ising-model@ad44e35149b82033b1705c47aabe30227b469c73`: the earlier rooted-current all-order Ward expansion and its absolute positive-envelope limitation. The present real-positive-field measure keeps the signed quadrupole under a normalized nonnegative defect law instead of trying to suppress the interaction amplitude.
* Charles M. Newman and Wei Wu, [Lee–Yang Property and Gaussian multiplicative chaos](https://arxiv.org/abs/1708.08820): positive weighted Ising sources and the Lee–Yang product input. The elementary comparisons A25–A26 are derived here.

The author-level new deliverables are A7–A10, the exact geometry A19–A21, its all-strength bounds A27–A31, and the conditional angular/matrix constraints A34–A42. The original critical exponent, amplitude, full-sequence limit, positive macroscopic fourth deficit, and conformal cancellation are unchanged open obligations.
