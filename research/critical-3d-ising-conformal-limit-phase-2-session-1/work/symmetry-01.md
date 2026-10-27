# A Poisson source balance and a finite conformal anisotropy

Date: 2026-10-27. Exploration, with complete derivations below; no independent review or formal proof is claimed. The underlying measure throughout the lattice statement is the prescribed critical infinite-volume free Ising state. No coupling is changed.

## 1. Result and scope

This note introduces a source family on hyperbolic four-space for the actual three-dimensional spins. The source satisfies a linear eigen-equation at every mesh. Its moment generating function satisfies an exact positive-gradient-energy identity. The spatial-center term in that identity is exponentially small in the inverse mesh, using only bounded spins and lattice stationarity. Consequently the original, unaveraged source has a scale-response balance with an exponentially small error.

A second result removes the global pointwise two-point envelope from the earlier spherical compactification argument: one uniform positive-bump variance across all sufficiently small meshes pays the same tail estimate and every fixed source-derivative moment. This weaker premise is itself required by the original full moment-convergence target.

If a full pure-power limit is supplied, the new balance becomes a Stein identity. Lee–Yang then gives a positive, quantitative measure of non-Gaussianity through the loss of total gradient energy under a positive source tilt. The trace of the resulting Fisher information metric is fixed by the one-source law. Its radial-versus-spatial anisotropy remains an explicit conformal obstruction. Vanishing of this one anisotropy would be necessary, and is not asserted to be sufficient for the full conformal hierarchy.

No exponent, nonzero normalization, full field limit, positive fourth deficit, or special-conformal invariance is proved here.

## 2. The actual source and its exact eigen-equation

Fix any numbers

\[
\tfrac12<\Delta<1,\qquad c>0,\qquad
s=3-\Delta,\qquad \lambda=\Delta(3-\Delta)=s(3-s).
\tag{P1}
\]

They are parameters for this construction, not newly identified Ising exponents. On the upper-half-space model

\[
\mathbb H^4=\{q=(z,r):z\in\mathbb R^3,r>0\},\qquad
g_H=r^{-2}(dz^2+dr^2),
\]

define

\[
B_q(x)=\left(\frac{2r}{r^2+|x-z|^2}\right)^s,
\qquad
X_a(q)=c a^s\sum_{x\in\mathbb Z^3} B_q(ax)\sigma_x.
\tag{P2}
\]

The sum and all its parameter derivatives converge absolutely at every fixed mesh, locally uniformly in q: the tail is O(|x|^{-2s}) and 2s>3. Every X_a(q) is thus an ordinary bounded random variable at fixed a, albeit with a bound that can grow as a decreases.

Use the orthonormal frame

\[
E_0=r\partial_r,\qquad E_i=r\partial_{z_i}\quad(1\le i\le3).
\]

The Laplacian and gradient norm are

\[
\Delta_H=r^2(\partial_r^2+\Delta_z)-2r\partial_r
=E_0^2-3E_0+\sum_i E_i^2,
\qquad |\nabla_H F|^2=\sum_{\alpha=0}^3(E_\alpha F)^2.
\tag{P3}
\]

Write Q=r^2+|x-z|^2 and ell=log B_q(x). Direct differentiation gives

\[
E_0\ell=s(1-2r^2/Q),\qquad
E_i\ell=2sr(x_i-z_i)/Q,
\]

\[
|\nabla_H\ell|^2=s^2,
\qquad \Delta_H\ell=-3s.
\]

For the second equality, the ordinary four-dimensional Laplacian of log Q is 4/Q, while that of log r is -1/r^2; substituting into P3 cancels the terms proportional to r^2/Q. Therefore

\[
\boxed{\Delta_H B_q=-\lambda B_q,
\qquad \Delta_H X_a(q)=-\lambda X_a(q).}
\tag{P4}
\]

This is an identity of the original random variables, before any scaling limit or correlation assumption.

At q_*=(0,1), stereographic coordinates are

\[
u_i(x)=\frac{2x_i}{1+|x|^2},\qquad
u_4(x)=\frac{|x|^2-1}{1+|x|^2},\qquad
\omega(x)=\frac2{1+|x|^2}.
\]

With the original spherical source

\[
\Psi_a(h)=c a^s\sum_x\omega(ax)^s h(u(ax))\sigma_x,
\]

P2–P4 say

\[
X_a(q_*)=\Psi_a(1),\qquad
E_iX_a(q_*)=s\Psi_a(u_i),\qquad
E_0X_a(q_*)=s\Psi_a(u_4).
\tag{P5}
\]

Thus the four gradient variables are explicit signed first-harmonic sources. They are not microscopic stress operators.

## 3. Exponentially small center aliasing without a correlation input

Set

\[
M_a(z,r;t)=\mathbb E e^{tX_a(z,r)}.
\tag{P6}
\]

Lattice translation invariance makes M_a a-periodic in each real coordinate of z. At r=1 it is holomorphic in a complex tube of fixed width. Indeed, if z=v+iw and |w|<1/2, then

\[
\Re(1+(ax-z)\cdot(ax-z))
=1+|ax-v|^2-|w|^2
\ge(1-|w|^2)(1+|ax-v|^2)>0.
\tag{P7}
\]

The principal power is holomorphic there and

\[
|B_{v+iw,1}(ax)|\le C_s B_{v,1}(ax).
\]

Comparison with cubes gives, uniformly in real v and 0<a<=1,

\[
\sum_x B_{v,1}(ax)\le C_s a^{-3},
\qquad
|X_a(v+iw,1)|\le C_{s,c}a^{-\Delta}.
\tag{P8}
\]

In particular, for every fixed T<infinity,

\[
\sup_{|t|\le T,\ |\Im z_j|\le\rho}
|M_a(z,1;t)|\le \exp(C_T a^{-\Delta})
\tag{P9}
\]

for any fixed sufficiently small rho>0. This uses the deterministic spin bound only. No Gaussian domination, infrared estimate, or proposed power-law covariance enters P9.

Let \(\widehat M_a(k;t)\) be the Fourier coefficient on one a-periodic center cell. Shift each contour by \(-i\rho\,\mathrm{sign}(k_j)\). Analyticity and periodicity yield

\[
|\widehat M_a(k;t)|
\le\exp(C_Ta^{-\Delta}-2\pi\rho |k|_1/a).
\tag{P10}
\]

The Fourier series converges normally on a smaller tube. If bar M_a is its k=0 coefficient, then for every fixed multi-index alpha,

\[
\sup_{z\in\mathbb R^3,\ |t|\le T}
|\partial_z^\alpha(M_a(z,1;t)-\overline M_a(1;t))|
\le C_{\alpha,T}\exp(-\gamma/a)
\tag{P11}
\]

for all sufficiently small a, with gamma>0. For alpha=0 subtract the constant mode; for positive alpha its derivative is zero. The Fourier derivative costs only a^{-|α|}|k|^{|α|}. The exponential estimate follows because Delta<1, so both C_Ta^{-Delta} and every logarithmic polynomial cost are o(a^{-1}). Cauchy estimates in the source parameter extend P11 to any fixed number of t derivatives, after enlarging T slightly.

The same argument works uniformly when r ranges in a fixed compact subset of (0,infinity). In particular,

\[
\boxed{|\Delta_z M_a(0,1;t)|\le C_Te^{-\gamma/a}
\quad (|t|\le T).}
\tag{P12}
\]

The estimate controls the unaveraged source. Center averaging is not an assumption about the original law.

## 4. The original scale-response identity

The chain rule and P4 give an exact identity at every mesh:

\[
\Delta_H M_a(q;t)
=-\lambda t\,\partial_tM_a(q;t)
+t^2\mathbb E\bigl[|\nabla_H X_a(q)|^2e^{tX_a(q)}\bigr].
\tag{P13}
\]

Absolute convergence and fixed-mesh boundedness justify all differentiations. For real t, the second expectation is nonnegative.

The deterministic source has the exact scale relation

\[
X_a(z,r)=X_{a/r}(z/r,1).
\tag{P14}
\]

Put ell=log(1/a),

\[
F(\ell,t)=M_{e^{-\ell}}(0,1;t),
\qquad
\mathcal E(\ell,t)=
\mathbb E\bigl[|\nabla_H X_{e^{-\ell}}(q_*)|^2
e^{tX_{e^{-\ell}}(q_*)}\bigr].
\]

Using P3 and P14 in P13 at q_* gives

\[
\boxed{
t^2\mathcal E(\ell,t)
= (\partial_\ell^2-3\partial_\ell)F(\ell,t)
+\lambda t\partial_tF(\ell,t)+R(\ell,t),
\qquad
|R(\ell,t)|\le C_Te^{-\gamma e^\ell}.
}
\tag{P15}
\]

Here R is exactly \(\Delta_zM_{e^{-\ell}}(0,1;t)\). P15 holds for every parameter choice P1 in the actual model. It does not presume that F, its variance, or any normalized fourth deficit converges.

There is also an exact, error-free averaged version. Average P13 over z in [0,a]^3 at fixed r. The center Laplacian integrates to zero. By changing variables z'=z/r and using P14, the averaged MGF is a function of a/r alone. Thus P15 holds with bars and R=0, where the bar on the energy means the same original source-center average. The unaveraged estimate P12 is what returns this relation to the originally centered probe.

Taking the t^2 coefficient gives a particularly transparent second-moment identity. With

\[
V(\ell)=\mathbb E X_{e^{-\ell}}(q_*)^2,
\qquad
G(\ell)=\mathbb E|\nabla_H X_{e^{-\ell}}(q_*)|^2,
\]

one has

\[
G(\ell)
=\lambda V(\ell)
+\tfrac12\bigl(V''(\ell)-3V'(\ell)\bigr)
+O(e^{-\gamma e^\ell}).
\tag{P16}
\]

The source derivatives are signed. The positive quantity in P15 and P16 is their complete squared hyperbolic gradient, with every component retained. Positivity of this energy does not determine the sign or the tail integral of the scale drift.

## 5. A one-bump replacement for the pointwise envelope

The earlier spherical-source construction used the additional global estimate G(x)<=C(1+|x|)^{-2Delta}. The following argument does not need that estimate.

Assume only that one fixed nonnegative smooth compact bump psi, with psi>=1 on [-2,2]^3, satisfies

\[
\sup_{0<a\le a_0}
\mathbb E\Phi_a(\psi)^2\le C_\psi,
\qquad
\Phi_a(f)=c a^s\sum_xf(ax)\sigma_x.
\tag{P17}
\]

The quantifier is over all sufficiently small real meshes. A bound only on a selected sequence is not substituted into P17. Full moment convergence in the original problem implies P17 for this bump.

For R>=1, take a dyadic annulus R<=|x|<=2R. A tail of B_{q_*}, or of any fixed q derivative on a compact q set, is bounded in absolute value on that annulus by C R^{-2s}psi(x/R). Positivity of the Ising two-point function and exact mesh reparametrization give

\[
\begin{aligned}
\|\Phi_a(B_{q_*}\mathbf1_{R\le|\cdot|\le2R})\|_2
&\le C R^{-2s}\|\Phi_a(\psi(\cdot/R))\|_2\\
&= C R^{-s}\|\Phi_{a/R}(\psi)\|_2
\le C'R^{-s}.
\end{aligned}
\tag{P18}
\]

The same comparison works for a signed derivative by first taking its deterministic absolute source. Summing dyadic shells by the L2 triangle inequality yields

\[
\sup_{a\le a_0}
\|\Phi_a(\partial_q^\alpha B_q\,\mathbf1_{|\cdot|>R})\|_2
\le C_{K,\alpha}R^{-s}
\quad(q\in K\Subset\mathbb H^4).
\tag{P19}
\]

Indicators can be replaced by smooth cutoffs with the same bound. Fixed compact parts are bounded by an enlarged positive bump and exact scale reparametrization. Thus the complete sources and every fixed derivative have uniformly bounded variances.

The zero-field Ising pairing bound gives, for each fixed integer m>=1,

\[
\|\Phi_a(\partial_q^\alpha B_q\,\mathbf1_{|\cdot|>R})\|_{2m}
\le ((2m-1)!!)^{1/(2m)}C_{K,\alpha}R^{-s}.
\tag{P20}
\]

It also supplies uniform exponential moments for every fixed finite real combination of these sources, by domination by a nonnegative envelope. Finite source truncations pass to the infinite source by absolute summability at each mesh.

Consequently compact-test field convergence, together with P17, extends to the joint Poisson sources, their derivatives, and all mixed moments. On compact subsets of H4, high derivative moment bounds and the usual Sobolev embedding give tightness in every finite C^k topology; a diagonal argument gives tightness in C^infinity_loc. The limit retains P4. The same shell proof extends the earlier compactification to all smooth S3 sources with its original R^{-3+Delta} L2 tail and every moment, under P17 instead of the global covariance envelope.

This is a hypothesis improvement for that extension, not a proof of the unpaid uniform bump bound at a nontrivial exponent.

## 6. The limiting Stein identity and a weaker sufficient convergence input

Suppose the original full pure-power field limit is supplied and P17 holds. Translation invariance and exact scale reparametrization make the onepoint law of the limiting X(q) independent of q. Neither higher-point rotation invariance nor special-conformal covariance is needed for this assertion. The kernel extension of Section 5 permits differentiation under expectation.

For a smooth F of admissible growth,

\[
0=\Delta_H\mathbb E F(X(q))
=-\lambda\mathbb E[XF'(X)]
+\mathbb E[|\nabla_HX|^2F''(X)].
\]

Writing f=F' gives

\[
\boxed{
\mathbb E[|\nabla_HX|^2f'(X)]
=\lambda\mathbb E[Xf(X)].
}
\tag{P21}
\]

In particular,

\[
\tau(X)=\lambda^{-1}
\mathbb E[|\nabla_HX|^2\mid X]
\tag{P22}
\]

is a nonnegative Stein kernel for the centered one-source law. This does not say that tau is constant.

Let V=EX^2 and K=3V^2-EX^4. Taking f(x)=x and f(x)=x^3 gives

\[
\mathbb E|\nabla_HX|^2=\lambda V,
\qquad
\boxed{
\operatorname{Cov}(X^2,|\nabla_HX|^2)
=-\lambda K/3.
}
\tag{P23}
\]

There is a useful minimal version. Under P17, it is enough for the one centered Poisson MGF F(ell,t) to converge as all ell->infinity, locally uniformly in t. P14 and P11 then give the same constant limit for M_a(q;t), uniformly on compact real q sets. Uniform parameter-derivative bounds from Section 5 imply that its first and second q derivatives tend to zero, for example by real finite-difference interpolation with one further bounded derivative. P13 therefore proves convergence of the complete energy-weighted transforms to the right side of P24 below. Joint convergence of the entire field is unnecessary for this scalar consequence. A subsequence-only limit does not pay this step, since a/r need not remain on the original subsequence.

## 7. Exact positive tilted-energy loss from Lee–Yang

For a real source strength t, let E_t denote expectation with density e^{tX}/M(t), where M(t)=Ee^{tX}. P21 with f(x)=e^{tx} yields

\[
\boxed{
\mathbb E_t|\nabla_HX|^2
=\lambda\frac{m(t)}t,
\qquad m(t)=(\log M)'(t).
}
\tag{P24}
\]

At t=0 use the continuous limit lambda V. The source X is the limit of nonnegative weighted zero-field Ising sources. The Lee–Yang product, including its possible Gaussian factor in the limit, has the form

\[
M(z)=e^{bz^2}\prod_j(1+r_jz^2),
\qquad b\ge0,\quad r_j\ge0,\quad\sum_jr_j<\infty.
\tag{P25}
\]

This can be obtained directly from the finite positive-source products by ordering their r_j, using the bounded total sum, and letting the unresolved small roots contribute the nonnegative Gaussian factor. Uniform exponential bounds from P17 give local uniform convergence of the entire functions. The resulting identities are

\[
V=2b+2\sum_jr_j,
\qquad K=12\sum_jr_j^2,
\qquad
\frac{m(t)}t=2b+2\sum_j\frac{r_j}{1+r_jt^2}.
\tag{P26}
\]

Combining P24–P26 gives the exact formula

\[
\boxed{
\lambda V-\mathbb E_t|\nabla_HX|^2
=2\lambda t^2\sum_j\frac{r_j^2}{1+r_jt^2}.
}
\tag{P27}
\]

In particular the tilted total energy is nonincreasing for t>=0 and lies between zero and lambda V. Since each r_j<=V/2,

\[
\boxed{
\frac{\lambda Kt^2}{6(1+Vt^2/2)}
\le \lambda V-\mathbb E_t|\nabla_HX|^2
\le\frac{\lambda Kt^2}{6}.
}
\tag{P28}
\]

For a nonzero fixed t, a positive fourth deficit is therefore equivalent to a positive total-energy loss. The bounds retain finite positive source strength; no truncated small-t approximation is used. They provide no independent positive lower bound for K in the actual critical scaling problem. At finite mesh the extra scale-curvature term in P15 must still be retained, and P24–P28 cannot be asserted by dropping that term.

## 8. A finite Fisher anisotropy that the trace does not fix

Write at q_*

\[
Y_0=E_0X=s\Psi(u_4),\qquad
Y_i=E_iX=s\Psi(u_i).
\tag{P29}
\]

The tilted means E_tY_alpha vanish because the onepoint normalizer is constant in q. If the supplied limit is spatially rotation invariant, the tilted gradient covariance is diagonal with one radial entry and three equal spatial entries:

\[
B_0(t)=\mathbb E_tY_0^2,
\qquad B_s(t)=\mathbb E_tY_1^2
=\mathbb E_tY_2^2=\mathbb E_tY_3^2.
\]

Spatial reflections kill the mixed entries. P24 fixes exactly

\[
B_0(t)+3B_s(t)=\lambda m(t)/t.
\tag{P30}
\]

The source family dmu_{q,t}=e^{tX(q)}dmu/M(t) has score tY_alpha in an orthonormal hyperbolic frame. Its Fisher information matrix is therefore

\[
I(t)=t^2\operatorname{diag}(B_0(t),B_s(t),B_s(t),B_s(t)),
\qquad \operatorname{tr}I(t)=\lambda t m(t).
\tag{P31}
\]

Full boundary Möbius covariance would make the Poisson field invariant under the full H4 isometry group. The O(4) stabilizer of q_* would then force B_0(t)=B_s(t). Thus

\[
\mathcal A(t)=B_0(t)-B_s(t)
\tag{P32}
\]

is a finite, explicitly specified necessary conformal test. Under the target Riesz two-point function, the spherical covariance is O(4)-invariant and P23 gives B_0(0)=B_s(0)=lambda V/4. The first potentially nonzero term is

\[
\mathcal A(t)=\frac{t^2}{2}
\bigl[\kappa_4(X,X,Y_0,Y_0)
-\kappa_4(X,X,Y_1,Y_1)\bigr]+O(t^4).
\tag{P33}
\]

The Ising fourth amplitude K controls the trace loss P27. It does not determine the difference P32. Even positivity of the Fisher matrix only yields

\[
-\tfrac13\lambda m(t)/t
\le\mathcal A(t)\le\lambda m(t)/t.
\tag{P34}
\]

There is a further reduction to a linear quadrupole under that same positive tilt. The hyperbolic covariant Hessian of the kernel has the explicit form

\[
(\nabla_H^2B)_{\alpha\beta}(q_*;x)
=s(s+1)B_{q_*}(x)u_\alpha(x)u_\beta(x)
-sB_{q_*}(x)\delta_{\alpha\beta},
\tag{P35}
\]

where index 0 denotes u_4. This follows by differentiating P5 and using the Levi-Civita connection of P3; the radial connection term in each spatial diagonal cancels its extra s u_4 contribution. Taking the covariant Hessian of the constant onepoint MGF gives

\[
t\,\mathbb E_t[Y_\alpha Y_\beta]
=s m(t)\delta_{\alpha\beta}
-s(s+1)\mathbb E_t\Psi(u_\alpha u_\beta).
\tag{P36}
\]

Its trace is P30. Its traceless part is an exact formula for the anisotropic Fisher information:

\[
I_{\alpha\beta}(t)
-\tfrac14\operatorname{tr}I(t)\delta_{\alpha\beta}
=-t s(s+1)\mathbb E_t\Psi
\left(u_\alpha u_\beta-\tfrac14\delta_{\alpha\beta}\right).
\tag{P37}
\]

Under spatial rotations this leaves only one radial quadrupole. In particular,

\[
\boxed{
\mathcal A(t)=-\frac{s(s+1)}t\mathbb E_t\Psi(Q),
\qquad
Q(u)=u_4^2-\tfrac13\sum_{i=1}^3u_i^2
=\frac{4u_4^2-1}{3}.
}
\tag{P38}
\]

The t=0 expression is understood by its analytic limit. For t>0 this is a linear signed source in a nonnegative magnetic background. The background is retained: its original lattice weight is t c a^s omega(ax)^s. Negative t follows by global spin flip.

Equations P32 and P38 identify the same unresolved quantity as, respectively, a difference of squared first-harmonic sources and a quadrupole magnetization under a positive constant spherical tilt. They avoid a raw stress sum and its ultraviolet norm while keeping a genuine signed conformal obligation. Establishing their vanishing for all t would still control only this local second-gradient test; the full higher-jet or spherical-source hierarchy would remain unless an additional closure theorem were proved.

## 9. Source and next step

The original task and Phase 1 navigation are fixed at the source commits specified in input/README.md. The exact prior material consulted was:

* `research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md`, at `ad44e35149b82033b1705c47aabe30227b469c73`: separated analyticity and its stated angular limitation.
* `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/spectral-cutoff-rotation.md`, same commit: the conditional full round-cone rotation result. Its existing proof was not independently re-audited here.
* `research/critical-3d-ising-conformal-limit/work/conformal-cut-defect.md`, same commit: the shifted-cut obstruction, explaining why direct copying of the rotation proof does not close conformality.
* `research/critical-3d-ising-conformal-limit-3/work/spherical-ward.md` and `work/spherical-response.md`, same commit: the actual spherical source, the earlier pointwise-envelope tail proof, the all-order current response, and the positive-source Lee–Yang input. Section 5 above replaces the stronger tail hypothesis; it does not claim closure of their signed Ward response.
* Charles M. Newman and Wei Wu, [Lee–Yang Property and Gaussian multiplicative chaos](https://arxiv.org/abs/1708.08820), especially the positive weighted Ising Lee–Yang property and product representation. P25–P28 use precisely this positive-source class, not arbitrary signed-source Lee–Yang assertions.
* Hugo Duminil-Copin, [Lectures on the Ising and Potts models on the hypercubic lattice](https://www.ihes.fr/~duminil/publi/2017PIMS.pdf), Sections 4.2–4.4: standard original-model current and infrared context. The infrared estimate was inspected during exploration but is not needed for the exponential alias proof.

The new original-model result is P15 with P12. The useful automatic extension is P19–P20 under the single necessary one-bump premise. The quantitative limit consequence is P27–P28. None supplies the required scale-tail cancellation or positivity of K.

The most concrete next calculation is the original-current representation of P33 or, equivalently, the positive-background quadrupole magnetization in P38, with the exact Poisson weights. Any proposed comparison must retain the sign-changing quadrupole. The positive trace P30 has already been evaluated; estimating it again cannot settle P32. In parallel, P15 offers a source family whose scale drift is paired with an exact geometric eigen-equation, which may be useful for the separate normalization route.
