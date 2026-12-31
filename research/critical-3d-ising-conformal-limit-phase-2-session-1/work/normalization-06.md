# Complete Mellin and Lee--Yang spectrum transfer to positive block sources

Date: 2026-10-27, America/Los_Angeles. Seventh continuation batch, from main `df84fb4f9a4c238aff8594eac0f2bca520cc3ebe`.

The complete root `AGENTS.md` and this unit's `ENTRY.md` were reread. This note keeps the prescribed infinite critical nearest-neighbor free Ising law, the original positive constant `c`, and the original candidate exponent `1/2<Delta<1`. All mesh estimates hold for every sufficiently small real `a`; choosing an integer block size does not select a mesh subsequence.

The new application is a complete Mellin approximation by an actual **positive linear block source**. Its unconditioned law retains the original Lee--Yang and positive-source inequalities. Thus its fractional spectrum and its finite-radius Jensen production are genuine positive-source objects. A separate quantitative estimate transfers the normalized Lee--Yang root probability to this local retained model. Neither conclusion gives a non-Gaussian floor or a fixed pure-power amplitude.

## 1. What is new, and the exact prior inputs

The general probability estimate proved below is the following. Let `X,Z` be centered variables on the same probability space, each sub-Gaussian with proxy `A`, and let `R=X-Z` be sub-Gaussian with proxy `epsilon^2`. For the even, variance-subtracted Mellin functional from normalization-05,

\[
\boxed{
|\mathfrak F_p(X)-\mathfrak F_p(Z)|
\le C_p\varepsilon A^{(p-1)/2},\qquad 2<p<4.
}
\tag{L1}
\]

No conditional centering of `R` is assumed. The proof pays the entire strength axis, the variance difference, and the odd part of each pressure. Its first-order dependence on `epsilon` is necessary even for one actual Ising spin.

For the original source

\[
X_a(f)=ca^{3-\Delta}\sum_x f(ax)\sigma_x,
\tag{L2}
\]

partition the lattice into full half-open cubes `B` of side `m` fine sites, put `ell=am`, and define

\[
\bar f_B=|B|^{-1}\sum_{x\in B}f(ax),\qquad
Z_{a,m}(f)=ca^{3-\Delta}\sum_B\bar f_B\sum_{x\in B}\sigma_x.
\tag{L3}
\]

The sum in (L3) includes the separator sites. The actual-model conclusion is

\[
\boxed{
|F_p(X_a(f))-F_p(Z_{a,m}(f))|
\le C_{p,f,c,\Delta}\,\ell^2 a^{p(1/2-\Delta)}.
}
\tag{L4}
\]

Both terms here have their usual positive Lee--Yang meaning. Choosing `ell` comparable to `a^theta` with

\[
2\Delta-1<\theta<1
\tag{L5}
\]

makes (L4) tend to zero for every `2<p<4`, throughout the original candidate interval. This does not require bounded original variances. One explicit choice is `theta=Delta`, giving the positive exponent

\[
2\Delta+p(1/2-\Delta)
=p/2-(p-2)\Delta>2(1-\Delta)>0.
\tag{L6}
\]

The new consequences developed below are uniformity on finite positive source cones, preservation and approximation of finite-radius Jensen production, and an actual normalized root-probability estimate. With `rho_X,rho_Z` the variance-normalized Lee--Yang root probabilities defined in Section 7,

\[
\boxed{
W_1(\rho_{X_a},\rho_{Z_{a,m}})
\le \frac{C_{f,\theta}}{\sqrt{\log(1/a)}}
\qquad(\theta>1/6, a\text{ sufficiently small}).
}
\tag{L7}
\]

This is a finite-mesh comparison of two actual spectra, without an assumed limit or a non-Gaussian floor. The logarithmic rate is not claimed to be optimal.

The provenance boundaries are as follows.

* The full signed positive-field Loewner comparison is frozen Phase 1, with its attribution corrected in [provenance-01.md](provenance-01.md). The `2<p<4` positive-source functional and its convexity are [normalization-03.md](normalization-03.md), while the upper Hessian, the signed `L^2` estimate (N19), and the normalized root probability are [normalization-04.md](normalization-04.md). In particular, (N19) and the scalar upper bound there already imply an estimate of the form (L1) **for two positive Ising sources**. That abstract positive-source estimate is not counted again as new here.
* [normalization-05.md](normalization-05.md) proves a different complete-axis estimate using `Y=E[X|Q]` and actual conditional centering. Its nonlinear predictor need not have Lee--Yang zeros. The present proof uses no such centering and keeps a linear positive source.
* At the fixed main snapshot displayed above, session-2 [separator-observables.md](https://github.com/TheorySwampland/ising-model-cache/blob/df84fb4f9a4c238aff8594eac0f2bca520cc3ebe/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/separator-observables.md), blob `828b4a9c50732f035dd4fbbf9b7adcf1dd207b9b`, is read in full. Its (SO16)--(SO19) own the full-block flow and the separate separator deletion error; its Section 7 owns the exact positive-linear inheritance. Its stated source application uses pressure normalization. Here the same deterministic flow is used at the original fixed pure-power amplitude, with the full strength-axis integral paid.
* Session-2 [separator-flow.md](https://github.com/TheorySwampland/ising-model-cache/blob/df84fb4f9a4c238aff8594eac0f2bca520cc3ebe/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/separator-flow.md), blob `b5d2821764066843c69313d64170f3ef64068415`, is read in full. Its (SF9)--(SF10) already give the actual infinite-state posterior factorization and the exact local retained specification used in Section 5. Locality is an input, not a new assertion of this note.
* Session-2 [boundary-load.md](https://github.com/TheorySwampland/ising-model-cache/blob/df84fb4f9a4c238aff8594eac0f2bca520cc3ebe/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/boundary-load.md), blob `b758f7a1e91cd4b2ed42f3ef687b1286030559a8`, supplies its unconditional (BL5)--(BL11): `chi_R>=cR^(4/3)` and block variance at least `cR^(13/3)`. The complete proof of that adopted portion was read. No conditional pressure upper bound from its later sections is used.

These are author-level derivations and applications, without an independent review or a literature-priority claim.

## 2. General centered sub-Gaussian variables

All sub-Gaussian statements below mean the two-sided bound

\[
E e^{tU}\le e^{v t^2/2}\qquad(t\in\mathbb R),\qquad EU=0.
\tag{L8}
\]

The variable `v` is a proxy; it need not equal the variance. Write

\[
P_U(t)=\log Ee^{tU},\qquad
P_U^{\rm ev}(t)=\frac{P_U(t)+P_U(-t)}2,
\]

\[
\mathfrak F_p(U)=\frac1{c_p}\int_0^\infty
\left\{\frac{t^2\operatorname{Var}U}{2}-P_U^{\rm ev}(t)\right\}
t^{-p-1}\,dt,
\qquad c_p=-\frac{\pi}{p\sin(\pi p/2)}>0.
\tag{L9}
\]

The functional can be signed for general `U`. In particular, the following proof does not manufacture a root representation or convexity for arbitrary sub-Gaussian laws.

Let

\[
R=X-Z,\qquad H_s=Z+sR,\qquad 0\le s\le1.
\tag{L10}
\]

Holder's inequality shows that every `H_s` has proxy `A`:

\[
Ee^{tH_s}\le(Ee^{tX})^s(Ee^{tZ})^{1-s}
\le e^{At^2/2}.
\tag{L11}
\]

No independence is used. Sub-Gaussian tails supply all the joint moments and real exponential integrability needed to differentiate this interpolation. The case `A=0` is trivial, so take `A>0`.

### 2.1 A whole-axis pressure bound

For the actual probability tilt `dmu_(t,s)=e^(tH_s)dmu/Ee^(tH_s)`, convexity gives

\[
D(\mu_{t,s}\Vert\mu)
=tP_{H_s}'(t)-P_{H_s}(t)
\le P_{H_s}(2t)-2P_{H_s}(t)
\le2At^2.
\tag{L12}
\]

The last step uses centeredness, which implies `P_(H_s)(t)>=0`. The entropy variational inequality and (L8) for `R` give, for every law `nu` with finite relative entropy,

\[
|E_\nu R|\le\varepsilon\sqrt{2D(\nu\Vert\mu)}.
\tag{L13}
\]

Indeed, for `r>0`, `+/-r E_nu R<=D(nu||mu)+epsilon^2r^2/2`, and optimizing `r` proves the assertion. Consequently

\[
|\partial_s P_{H_s}(t)|=|tE_{\mu_{t,s}}R|
\le2\varepsilon\sqrt A\,t^2.
\tag{L14}
\]

Also,

\[
|\operatorname{Var}X-\operatorname{Var}Z|
=|E[R(X+Z)]|\le2\varepsilon\sqrt A.
\tag{L15}
\]

Define the fully compensated difference

\[
B(t)=\frac{t^2}{2}(\operatorname{Var}X-\operatorname{Var}Z)
       -P_X^{\rm ev}(t)+P_Z^{\rm ev}(t).
\tag{L16}
\]

Integrating (L14) in `s`, evenizing, and using (L15) proves

\[
|B(t)|\le3\varepsilon\sqrt A\,t^2
\qquad(t\in\mathbb R).
\tag{L17}
\]

This controls the large-strength end but is not integrable at zero against `t^(-p-1)` when `p>2`.

### 2.2 The compensated fourth-order estimate at zero

Here every cumulant is in the actual tilted law. For `|t|sqrt(A)<=1`, a variable `U` with proxy `v` satisfies

\[
E_{\mu_{t,s}}|U|^4
\le(E|U|^8)^{1/2}(Ee^{2tH_s})^{1/2}
\le28e\,v^2.
\tag{L18}
\]

The denominator is at least one. For clarity, the elementary sub-Gaussian tail bound yields `E|U|^8<=768v^4`, and the remaining factor is at most `e`; the harmless constant `28` exceeds `sqrt(768)`.

Let `R_c,H_c` denote centering under this same tilt. Since `||U-E_tU||_4<=2||U||_4`, Holder gives

\[
\begin{aligned}
|\kappa_{4,tH_s}(R,H_s,H_s,H_s)|
&=|E_t(R_cH_c^3)-3E_t(R_cH_c)E_tH_c^2|\\
&\le4\|R_c\|_{4,t}\|H_c\|_{4,t}^3\\
&\le1792e\,\varepsilon A^{3/2}.
\end{aligned}
\tag{L19}
\]

For fixed `s` put `g_s(t)=E_(tH_s)R`. Then

\[
g_s'(0)=\operatorname{Cov}(R,H_s),\qquad
g_s'''(t)=\kappa_{4,tH_s}(R,H_s,H_s,H_s).
\]

Taylor's formula applied at both `t` and `-t` cancels the constant and quadratic terms and shows

\[
\left|\frac{g_s(t)-g_s(-t)}2
      -t\operatorname{Cov}(R,H_s)\right|
\le\frac{1792e}{6}\varepsilon A^{3/2}|t|^3.
\tag{L20}
\]

On the other hand, differentiation of the **actual-variance** compensation is exactly

\[
\partial_s\left\{
\frac{t^2\operatorname{Var}H_s}{2}-P_{H_s}^{\rm ev}(t)
\right\}
=t^2\operatorname{Cov}(R,H_s)
 -\frac t2[g_s(t)-g_s(-t)].
\tag{L21}
\]

Thus (L20), integrated in `s`, gives

\[
|B(t)|\le512e\,\varepsilon A^{3/2}t^4
\qquad(|t|\sqrt A\le1).
\tag{L22}
\]

For `|t|sqrt(A)>=1`, (L17) is at most `3 epsilon A^(3/2)t^4`. We have therefore proved the all-axis two-end bound

\[
\boxed{
|B(t)|\le
\min\{512e\,\varepsilon A^{3/2}t^4,
            3\varepsilon\sqrt A\,t^2\}.
}
\tag{L23}
\]

The cancellation in (L21) is essential. Replacing the variance by a proxy leaves an uncontrolled quadratic term. Without evenization, a generally nonzero cubic cumulant obstructs the integral at zero for `p>=3`.

### 2.3 Integrating both ends, and first-order sharpness

Each integral in (L9) exists. At infinity, `0<=P_U^ev(t)<=At^2/2` and `Var U<=A`, so the integrand before the Mellin weight has absolute value at most `At^2/2`. At zero the same argument as (L19)--(L22), or ordinary centered fourth-order Taylor expansion after evenization, gives `O(A^2t^4)`.

Split the integral for (L16) at `t=A^(-1/2)`. Equation (L23) proves (L1) with the explicit nonoptimal constant

\[
\boxed{
C_p=\frac1{c_p}
\left(\frac{512e}{4-p}+\frac3{p-2}\right).
}
\tag{L24}
\]

The bound is uniform on any fixed compact subinterval of `(2,4)`. No cutoff at a mesh-dependent finite strength has been substituted for the complete integral.

The order `epsilon` cannot generally be replaced by `epsilon^2` at bounded `A`. Take one symmetric Ising spin `sigma`, `Z=sigma`, and `X=(1+h)sigma`, with `h>0`. The common proxy is `(1+h)^2` and the difference proxy is `h^2`, while

\[
F_p(X)-F_p(Z)=F_p(\sigma)[(1+h)^p-1]
=pF_p(\sigma)h+O(h^2)>0.
\tag{L25}
\]

Here `F_p(sigma)>0` follows directly from the zeros of `cosh`, or from its strictly positive pressure deficit. This is a finite genuine ferromagnetic example. The quadratic conditional-centering mechanism of normalization-05 is absent.

## 3. The actual block error at the original amplitude

For this section allow any positive amplitude `b_a`, and write `X=b_a sum_x f(ax)sigma_x` and `Z=b_a sum_B bar f_B sum_(x in B)sigma_x`. Take `f` smooth with a summable weighted bound on `f` and its first derivatives, for example

\[
|f(x)|+|\nabla f(x)|\le C_f(1+|x-z|)^{-\eta},
\qquad\eta>3.
\tag{L26}
\]

The constants may be uniform over translations `z`. Schwartz functions satisfy this condition; the Poisson profiles in this unit satisfy it uniformly when their radii range over a fixed compact subset of `(0,infinity)`.

The real-space infrared bound and the weighted lattice convolution estimate give

\[
\operatorname{Var}\!\left(b_a\sum_x |f(ax)|\sigma_x\right)
\le C_f b_a^2a^{-5}.
\tag{L27}
\]

Indeed the coefficient sum is `O(a^(-3))`, and its convolution against `(1+|x-y|)^(-1)` is uniformly `O(a^(-2))`. Blockwise averages satisfy the same envelope when `ell<=1`. GHS along a nonnegative source ray gives its variance as a sub-Gaussian proxy. For a signed profile, replacing coefficients by absolute values in the spin-flip even moment expansion is justified by GKS. Hence a common proxy for `X,Z` is

\[
A_a=C_f b_a^2a^{-5}.
\tag{L28}
\]

We use the deterministic flow of session-2 (SO17), keeping its amplitude dependence explicit. Set `r_x=f(ax)-bar f_(B(x))`; it has zero sum in each block and

\[
\sum_xr_x^2\le C_f a^{-3}\ell^2.
\]

The internal Neumann inverse on the mean-zero subspace of a cube has norm at most `Cm^2`. Solving its divergence equation independently in each block produces a bond flow with energy bounded by

\[
C_f b_a^2m^2\sum_xr_x^2
\le C_f b_a^2a^{-5}\ell^4.
\]

Original-state Gaussian domination, with its fixed `beta_c` constant absorbed into `C_f`, therefore gives

\[
\boxed{
E e^{t(X-Z)}\le e^{\varepsilon_a^2t^2/2},
\qquad\varepsilon_a^2\le C_f b_a^2a^{-5}\ell^4.
}
\tag{L29}
\]

This is the same actual-law bound proved in (SO17); it is not a Gaussian assertion about a constrained posterior fiber. Whole-block truncation preserves the zero-sum condition. The summable envelopes then give the infinite-volume/source identities at fixed `a` by deterministic coefficient truncation. Thus no order of a whole-record conditioning limit is hidden in (L29).

Applying (L1) yields

\[
|\mathfrak F_p(X)-\mathfrak F_p(Z)|
\le C_{p,f}b_a^p a^{-5p/2}\ell^2.
\tag{L30}
\]

For `f>=0`, `X,Z` are actual positive linear spin sources, so both functionals in (L30) equal `F_p`. Setting `b_a=ca^(3-Delta)` proves (L4). In the same original normalization, (L15) gives

\[
|\operatorname{Var}X_a-\operatorname{Var}Z_{a,m}|
\le C_{f,c,\Delta}\,\ell^2a^{1-2\Delta}.
\tag{L31}
\]

In particular the variance difference also vanishes under (L5), even though the common upper bound `A_a=O(a^(1-2Delta))` diverges. Neither individual variance is asserted to converge.

For every real small `a`, choose a dyadic integer `m(a)` within a fixed factor of `a^(theta-1)`. Then `ell` is comparable to `a^theta`, `m` tends to infinity, and `ell` tends to zero. All constants above remain valid. This implements (L5) on the original full real-mesh parameter.

There is also a simple useful full-spin information estimate for these **positive linear** sources. The entire interpolation `H_s` is a nonnegative Ising source; the already proved signed Loewner envelope gives

\[
D(\mu_{tX}\Vert\mu_{tZ})+D(\mu_{tZ}\Vert\mu_{tX})
=t^2\int_0^1\operatorname{Var}_{tH_s}(X-Z)\,ds
\le t^2\operatorname{Var}_0(X-Z)
\le\varepsilon_a^2t^2.
\tag{L32}
\]

Negative `t` follows by spin flip. This consequence of the prior matrix comparison has no volume-dependent `e^(|t| ||w||_1)` cost. Its finite-strength smallness does not by itself prove (L30); the compensated zero-strength analysis and the full-axis integral were still needed.

## 4. Uniformity on positive source cones

Fix finitely many nonnegative profiles `f_1,...,f_d` obeying (L26). For `lambda_j>=0`, set

\[
f_\lambda=\sum_{j=1}^d\lambda_j f_j,
\qquad L=\sum_j\lambda_j.
\tag{L33}
\]

The block map `f -> bar f_(B(x))` is positive and linear. The common envelope and the flow show that one can take `A_(a,lambda)<=L^2 A_a` and `epsilon_(a,lambda)<=L epsilon_a`, with `A_a,epsilon_a` independent of `lambda` on the simplex `L=1`. Therefore

\[
\boxed{
|F_p(X_a(f_\lambda))-F_p(Z_{a,m}(f_\lambda))|
\le C_{p,f_1,...,f_d,c,\Delta}
L^p\ell^2a^{p(1/2-\Delta)}.
}
\tag{L34}
\]

This is a uniform estimate for the complete positive source cone, with its natural degree-`p` scaling. The old convexity, degree-`p` homogeneity and positive-cone Minkowski inequality for `F_p^(1/p)` hold exactly after the block map: they are simply restricted to a positive linear image of the original site source cone. The same is true for the prior signed Hessian bound, with a signed source direction mapped by the same linear block map. No new unintegrated higher-cumulant Hessian sign is claimed.

The estimate compares actual functions on the source cone; it is not a premise that these functions converge as `a` tends to zero. Their possibly remaining scale drift is preserved.

## 5. The retained record is local and the source remains positive

Use precisely the degree-zero separator record of session-2. Write

\[
\Sigma_m=\{x:\text{some }x_i\in m\mathbb Z\},\qquad
I_B=B\setminus\Sigma_m,\qquad
T_B=\sum_{x\in I_B}\sigma_x.
\tag{L35}
\]

Retain all `sigma_x` on `Sigma_m` and all `T_B`; equivalently retain separator spins and full block sums. Then

\[
Z_{a,m}(f)
=b_a\sum_B\bar f_BT_B
 +b_a\sum_{x\in\Sigma_m}\bar f_{B(x)}\sigma_x.
\tag{L36}
\]

This is a local linear function of the retained vector with nonnegative coefficients whenever `f>=0`. Section 7 of separator-observables already proves GKS/GHS and Lee--Yang inheritance for this unconditioned retained vector. It remains a statement about the original Ising law and its positive linear sources, even though its exact retained Hamiltonian has constraints and multispin interactions.

For precision, the previously proved local retained weight has the finite-volume form

\[
\nu_m(s,T)\ \propto\
\exp\!\left\{\beta_c\sum_{\{x,y\}\subset\Sigma_m:x\sim y}s_xs_y\right\}
\prod_B Z_{I_B}(s_{\partial I_B},T_B).
\tag{L37}
\]

Here each `Z_I` is the actual constrained finite Ising partition function from (SF8), and (SF9)--(SF10) prove the corresponding posterior factorization and retained DLR specification for the prescribed infinite free state. Adding (L36) only adds a source depending on one retained cell. Thus the positive block source in (L4) and (L34) is realized on that exact finite-range retained specification, with physical dependence range `O(ell)`.

Dyadic nesting of the degree-zero retained vectors is also positive, as already proved there: a parent interior sum is a sum of child interior sums and the finer separator spins inside the parent. The source-inequality inheritance is therefore compatible with the exact hierarchy.

None of this attributes GHS or Lee--Yang to an individual constrained posterior fiber. Nor does it control the growing separator alphabet or the area-order interaction bound in (SF11)--(SF13). The new result is the complete-axis, original-amplitude source transfer into this existing local representation.

## 6. Finite-radius Jensen production stays nonnegative

Let `X_y` be a measurable family of nonnegative original spin sources, `Z_y` their images under the **same** block map, and `pi` a probability measure on the labels. Suppose the common proxies `A,epsilon^2` for `X_y,Z_y,X_y-Z_y` are uniform in `y`. Assume the fixed-mesh coefficient sums are uniformly finite, as for translated fixed-radius Poisson profiles. Define actual barycenters

\[
\bar X=\int X_y\,\pi(dy),\qquad
\bar Z=\int Z_y\,\pi(dy).
\tag{L38}
\]

The block map commutes with the integral. Jensen's inequality for the exponential shows that the barycenters and their difference have the same proxies. The prior convexity of `F_p` proves both

\[
\mathcal D_X:=\int F_p(X_y)\pi(dy)-F_p(\bar X)\ge0,
\qquad
\mathcal D_Z:=\int F_p(Z_y)\pi(dy)-F_p(\bar Z)\ge0.
\tag{L39}
\]

The scalar bound and the uniform proxy make these integrals finite. Applying (L1) to every label and to the barycenter gives the new transferred budget

\[
\boxed{
|\mathcal D_X-\mathcal D_Z|
\le2C_p\varepsilon A^{(p-1)/2}.
}
\tag{L40}
\]

Both sides of the comparison retain their exact nonnegativity. There is no signed generalized Mellin functional of a nonlinear predictor in (L39).

For the actual Poisson sources of [symmetry-04.md](symmetry-04.md), let `s=3-Delta` and

\[
B_r(x)=\left(\frac{2r}{r^2+|x|^2}\right)^s,
\qquad X_{a,z,r}=ca^{3-\Delta}\sum_xB_r(ax-z)\sigma_x.
\]

That note's (B12), already proved by the positive Bessel hitting-time convolution, is the exact identity

\[
\int X_{a,z-y,r}\,Q_{R,r}(dy)
=(r/R)^\Delta X_{a,z,R},\qquad R>r>0.
\tag{L41}
\]

Let `Z_(a,z,r)` be the full block approximation with one fixed aligned block grid. Positivity and linearity give the **same** identity with every `X` replaced by `Z`. Consequently

\[
\begin{aligned}
\mathcal D_{Z,a}(z;r,R)
&=\int F_p(Z_{a,z-y,r})Q_{R,r}(dy)
 -(r/R)^{p\Delta}F_p(Z_{a,z,R})\ge0,\\
|\mathcal D_{X,a}(z;r,R)-\mathcal D_{Z,a}(z;r,R)|
&\le C_{p,c,\Delta,r,R}\ell^2a^{p(1/2-\Delta)}.
\end{aligned}
\tag{L42}
\]

Constants are uniform in `z` and when the two radii stay in fixed positive compact ranges. Thus (L5) transfers the original complete-strength finite-radius production to a positive local block source on every real small mesh.

The translated block sources remain inside the integral in (L42). An aligned block map is not covariant under arbitrary fine translations, so a spurious center-stationarity simplification would be incorrect. Also (L42) is an additive estimate for finite intervals. Dividing it by `R-r` and taking `R` down to `r` is not justified by this bound.

## 7. Actual normalized fractional spectra and root probabilities

### 7.1 The variance cost is paid by the existing susceptibility lower bound

Assume now that `f>=0` is not identically zero. It is bounded below by a positive constant on some fixed physical ball. GKS positivity and the actual block variance lower bound (BL11) give

\[
V_a:=\operatorname{Var}X_a(f)
\ge c_f b_a^2a^{-13/3}.
\tag{L43}
\]

This uses only the unconditional `chi_R>=cR^(4/3)` of boundary-load, not a proposed critical exponent or a pressure upper bound. In particular,

\[
d_a:=\frac{\varepsilon_a}{\sqrt{V_a}}
\le C_f a^{-1/3}\ell^2.
\tag{L44}
\]

The amplitude `b_a` cancels. Thus this is an actual bound for pure-power, pressure-normalized, and variance-normalized sources alike.

Write `s_X=sqrt(Var X)`, `s_Z=sqrt(Var Z)`. The same-space `L^2` triangle inequality gives

\[
|s_X-s_Z|\le\|X-Z\|_2\le\varepsilon_a.
\tag{L45}
\]

For small enough `a` with `d_a<1/2`, both variances are positive. Put

\[
U=X/s_X,\qquad W=Z/s_Z.
\]

These are positive Ising sources of variance one and hence both have sub-Gaussian proxy one. Moreover,

\[
\|U-W\|_2\le2d_a.
\tag{L46}
\]

The difference is also sub-Gaussian with proxy at most `4d_a^2`. To see this, use the exact decomposition

\[
U-W=(X-Z)/s_X+Z(1/s_X-1/s_Z).
\]

The square roots of the two proxies are at most `epsilon_a/s_X` and `|s_Z-s_X|/s_X`. Holder's inequality combines them additively, giving (L46) also at the proxy level. No signed-source variance proxy has been assumed.

Equations (L1) and (L44) now yield the actual normalized fractional comparison

\[
\boxed{
\left|\frac{F_p(X)}{V_X^{p/2}}
      -\frac{F_p(Z)}{V_Z^{p/2}}\right|
\le C_{p,f}a^{-1/3}\ell^2.
}
\tag{L47}
\]

For `ell` comparable to `a^theta`, this is `O(a^(2theta-1/3))` whenever `theta>1/6`. For example `theta=1/3` gives `O(a^(1/3))`. The universal pure-power choice `theta=Delta` from (L6) simultaneously gives (L4) and the normalized error `O(a^(2Delta-1/3))`.

The same bounds are uniform over a fixed finite positive source simplex from Section 4 when every generating profile is nonzero. Indeed, at least one coefficient is at least `1/d`; positivity then gives a uniform lower bound in (L43), with the minimum of finitely many profile constants. This proves a quantitative approximation of the entire normalized fractional spectrum on those positive cones.

### 7.2 The root probability and an explicit stability metric

Adopt the established Lee--Yang product and root probability from normalization-04. For any variance-one positive source `U`, write

\[
M_U(z)=e^{g_Uz^2}\prod_j(1+\lambda_{U,j}z^2),
\qquad g_U\ge0,\quad
g_U+\sum_j\lambda_{U,j}=\tfrac12.
\tag{L48}
\]

The probability on `[0,1]` is

\[
\rho_U=2g_U\delta_0+\sum_j2\lambda_{U,j}\delta_{2\lambda_{U,j}}.
\tag{L49}
\]

At every fixed mesh the sources are bounded spin sums; retaining the possible Gaussian factor in the notation also covers limiting laws. The standardization is important: this probability is invariant under positive scalar multiplication and contains no absolute field amplitude.

For `q=p/2`, the complete fractional data are exactly

\[
\int_0^1r^{q-1}\rho_U(dr)=2^qF_p(U).
\tag{L50}
\]

Thus (L47) is already a polynomial error for every fractional root moment with exponent in `(0,1)`, uniformly on compact exponent intervals. We next control the root probability itself, rather than merely invoke a moment-separation criterion.

Let `U,W` be two symmetric variance-one positive Ising sources on the same space, and put `tau=||U-W||_2`. For `|z|<=1`, interpolation of the exponentials and Cauchy--Schwarz give

\[
\begin{aligned}
|M_U(z)-M_W(z)|
&\le |z|\tau\int_0^1
 (Ee^{2\operatorname{Re}(z)((1-s)W+sU)})^{1/2}\,ds\\
&\le e\tau.
\end{aligned}
\tag{L51}
\]

The interpolants have proxy one. Symmetry and that same proxy also imply

\[
|M_U(z)-1|\le M_U(|z|)-1\le e^{1/2}-1<1,
\tag{L52}
\]

and likewise for `W`. Hence the logarithms vanishing at zero are analytic in the unit disk, and the segment between their MGF values stays at distance at least `2-sqrt(e)` from zero. It follows that

\[
\sup_{|z|\le1}|\log M_U(z)-\log M_W(z)|
\le C_*\tau,\qquad
C_*:=\frac e{2-\sqrt e}.
\tag{L53}
\]

For every integer `n>=1`, expansion of (L48) and Cauchy's coefficient estimate now give

\[
\begin{aligned}
m_n(U)&:=\int r^n\rho_U(dr)
=2^{n+1}\sum_j\lambda_{U,j}^{n+1},\\
|m_n(U)-m_n(W)|
&\le C_*\tau(n+1)2^{n+1}.
\end{aligned}
\tag{L54}
\]

The zeroth moments are identically one. This bounds all integer root moments at the same finite mesh; the constants' growth is explicit.

To obtain a metric, let `phi` be one-Lipschitz on `[0,1]`, subtract its value at zero, and use its degree-`N` Bernstein polynomial

\[
B_N\phi(r)=\sum_{k=0}^N\phi(k/N)\binom Nk r^k(1-r)^{N-k}.
\]

The binomial variance proves

\[
\|B_N\phi-\phi\|_\infty\le(4N)^{-1/2}.
\tag{L55}
\]

If `B_N phi=sum_j c_j r^j`, expansion of the binomial factors and `|phi|<=1` give the useful explicit coefficient bound

\[
\sum_{j=0}^N|c_j|2^j
\le\sum_{k=0}^N\binom Nk2^k3^{N-k}=5^N.
\tag{L56}
\]

Combining (L54)--(L56) and taking the supremum over one-Lipschitz functions yields

\[
\boxed{
W_1(\rho_U,\rho_W)
\le\min\left\{1,\ 
\inf_{N\ge1}\left[\frac1{\sqrt N}
 +2C_*\tau(N+1)5^N\right]\right\}.
}
\tag{L57}
\]

Here `W_1` is the usual Wasserstein distance on `[0,1]`, equivalently its Lipschitz dual. Choosing `N` comparable to `log(1/tau)/(2log 5)` gives

\[
W_1(\rho_U,\rho_W)
\le\frac C{\sqrt{\log(e/\tau)}}\qquad(0<\tau\le1).
\tag{L58}
\]

When `tau=0`, the MGFs agree and (L54) gives equality of the compactly supported root probabilities. Equations (L44), (L46), and (L58) prove (L7). The entire derivation concerns the actual positive block source, so it does not assign a Lee--Yang spectrum to a nonlinear conditional expectation.

For instance the first integer moment is `m_1=-kappa_4(U)/3`, so it transfers with the polynomial error in (L54); general Lipschitz tests of the root probability have the explicit logarithmic error (L57). These errors do not imply that either first moment is bounded below. The Gaussian possibility `rho=delta_0` is allowed throughout.

## 8. Why full block averages and interior-only sums are different

The source `Z` in (L3) is exactly the full-block observable (SO16). It is not the interior-only `Psi` of (SO5). If one removes the last term of (L36), session-2's actual sparse-plane estimate adds a sub-Gaussian scale

\[
\varepsilon_{\rm sep}
\le C_f\frac{b_a a^{-3/2}}\ell.
\tag{L59}
\]

At the original pure-power amplitude the resulting complete Mellin estimate is therefore

\[
|F_p(X_a)-F_p(\Psi_{a,m})|
\le C_{p,f,c,\Delta}
a^{p(1/2-\Delta)}\left(\ell^2+\frac a\ell\right).
\tag{L60}
\]

Balancing these two already paid errors chooses `ell` comparable to `a^(1/3)` and gives exponent

\[
\frac23+p(1/2-\Delta).
\tag{L61}
\]

For a fixed `p`, this exponent is positive when `Delta<1/2+2/(3p)`. In particular this bound alone does not cover the whole original candidate interval simultaneously for all `2<p<4` after deleting the separator source. This is a limit of the displayed estimate, not an impossibility theorem about the actual model.

Keeping the full positive source (L36) removes this extra cost and gives (L4)--(L7) while using exactly the same already local retained specification. No separator information is integrated out. Its source contribution and its information-bearing role in the retained law are distinct issues.

## 9. What the transfer has and has not resolved

The original fixed pure-power source now has a local positive-linear retained representative with vanishing error for the entire even Mellin integral, uniformly on finite positive source cones. Finite-radius positive-source Jensen production is preserved and approximated. Actual variance normalization, paid using the unconditional susceptibility lower bound, gives polynomial errors for the fractional root moments and an explicit vanishing metric error for the normalized root probability itself. These are original-model estimates, not additional convergence premises.

The proof keeps the same microscopic state, the same pure-power amplitude in (L4), and the full original strength axis. It also keeps the growing retained alphabet and the exact local Gibbs law from session-2. No uniform interaction norm, contraction of that retained law, non-Gaussian positive floor, unique scale limit, fixed amplitude, or complete conformal covariance has been obtained.

Useful obstructions have been retained explicitly: generic first-order source errors are sharp by (L25); omitting evenization or individual variance subtraction invalidates the near-zero Mellin argument; interior-only source deletion has the additional cost (L60); normalized root data cannot select amplitude; and a finite-radius additive estimate cannot be differentiated into an infinitesimal production estimate without another bound. These are the boundaries of the completed transfer, rather than missing terms in it.

Only this new session-1 manuscript is written by this branch. Other units and frozen Phase 1 sources are read-only. No numerical search, additional independent audit, or repository commit is performed here.

## 10. Transferring the inherited Gaussian Binder growth to actual spatial profiles

This supplementary deduction has independent labels `NG1` onward. The Gaussian Binder growth below is an **existing frozen Phase 1 result**, not a seventh-batch result. The addition here is its transfer to the actual Poisson profiles and to every fixed nonzero nonnegative compact smooth profile, uniformly in fractional centers and along all real scales.

All four adopted sources are read at `TheorySwampland/ising-model@ad44e35149b82033b1705c47aabe30227b469c73`. The complete relevant proof portions, rather than navigation summaries, were read; no independent re-audit is added.

| Frozen source | Blob and adopted portion |
|---|---|
| 3.3.3 [fourth-block-collision-separation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fourth-block-collision-separation.md) | `69b2d6aa2cc34ae6d0581ffad514faed5881eb8b`; (BC3)--(BC5), including the precise original Gaussian law, all-real-scale growth and full four-mark tail input |
| 3.3.2 [gaussian-law-flow-gradient-energy.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-law-flow-gradient-energy.md) | `40df2e0064ab7415e42bf4893a81209dc0cc439c`; Section 6, especially (6.1), which credits the native capacity and weighted radial-growth theorems |
| 3.3.3 [gaussian-heat-scale-bridge.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-heat-scale-bridge.md) | `e6ef035f99f0058436c54cf3563d6a8c9a8a991e`; Section 3.1--3.2, (GHSC5)--(GHSC10), proving the widening comparison and the amplitude-independent exponential tail for all four marks |
| 3.3.2 [gaussian-variance-spectral-coercivity.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-variance-spectral-coercivity.md) | `ce6428a42e71719f82be04bd3fba0740b01685df`; Section 3, (3.1)--(3.3), the exact positive Laplace representation of `V_G(sqrt(t),0)/t^3` |

For a nonnegative summable profile at scale `R` and any real lattice-unit center `c in R^3`, define

\[
\begin{aligned}
M_f(R,c)&=\sum_{x\in\mathbb Z^3}f((x-c)/R)\sigma_x,\\
V_f(R,c)&=E M_f(R,c)^2,\qquad
K_f(R,c)=-\kappa_4(M_f(R,c)),\\
B_f(R,c)&=K_f(R,c)/V_f(R,c)^2,\qquad
g(u)=e^{-|u|^2/2}.
\end{aligned}
\tag{NG1}
\]

The fixed law is still precisely the prescribed infinite critical free state. Entrywise nonnegativity of the covariance and of the four-point defect, including repeated marks, makes `V` and `K` coordinatewise increasing in nonnegative source weights. An overall positive source amplitude cancels from `B`.

The credited Gaussian growth, (BC4) and Gaussian law-flow (6.1), is

\[
R^{3/4}\log(2+R)B_g(R,0)\longrightarrow\infty
\qquad\text{as }R\to\infty\text{ through all real scales}.
\tag{NG2}
\]

The credited full four-mark exponential moment is

\[
E_{\Pi_{g,R,0}}\exp\!\left\{
\frac1{4R^2}\sum_{i=1}^4|X_i|^2\right\}\le81,
\tag{NG3}
\]

where `Pi` is the original Gaussian-weighted four-defect probability, not an independent-endpoint law. Its denominator is `K_g`, so (NG3) carries no inverse Binder factor.

### 10.1 Uniform fractional centers and Gaussian widening

Both the variance and the fourth defect have a uniform relative center comparison. To see it without dividing by an unknown defect bound, use `n=2` or `n=4`, put `v_1=0`, `v_i=x_i-x_1`, and `bar v=n^(-1)sum_i v_i`. Completing the product of the `n` Gaussians leaves a nonnegative relative-coordinate sum multiplied by

\[
\Theta_{n,R}(\bar v-c)
=\sum_{a\in\mathbb Z^3}
e^{-n|a+\bar v-c|^2/(2R^2)}
=\left(\frac{2\pi}{n}\right)^{3/2}R^3
\{1+O(e^{-2\pi^2R^2/n})\}.
\]

The Fourier-series error is uniform in the entire center argument. All remaining coefficients are nonnegative and independent of `c`. Thus, uniformly for every real `c`,

\[
\boxed{
\frac{V_g(R,c)}{V_g(R,0)}=1+O(e^{-c_0R^2}),\qquad
\frac{K_g(R,c)}{K_g(R,0)}=1+O(e^{-c_0R^2}).
}
\tag{NG4}
\]

There are also fixed two-sided comparison constants for all `R>=1`. This directly allows centers depending arbitrarily on `R`, including fractional centers; no rounding of a source center is necessary.

The adopted positive Laplace representation makes `V_g(R,0)/R^6` nonincreasing in `R`. Hence, using (NG4),

\[
V_g(LR,c)\le C L^6V_g(R,c)
\qquad(L\ge1,\ R\ge1, c\in\mathbb R^3).
\tag{NG5}
\]

For a smaller width at the same center, coordinatewise positivity gives `V_g(r,c)<=V_g(R,c)` whenever `r<=R`, even if `r<1`. Likewise (GHSC7), (NG4), and the exact multiplication of every Gaussian leg give

\[
E_{\Pi_{g,R,c}}\exp\!\left\{
\frac1{4R^2}\sum_{i=1}^4|X_i-c|^2\right\}
=\frac{K_g(\sqrt2R,c)}{K_g(R,c)}\le C_4.
\tag{NG6}
\]

The constant is independent of `R>=1` and `c`. In particular the probability that any one of the four Euclidean distances exceeds `LR` is at most `C_4 exp(-L^2/4)`.

### 10.2 Poisson profiles

Let `p_s(u)=(1+|u|^2)^(-s)`. The requested interval `2<s<5/2` is covered; the following argument in fact works for every fixed `s>3/2`. There is `a_s>0` such that `p_s>=a_s g` pointwise, and there is the exact gamma mixture

\[
p_s(u)=\frac1{\Gamma(s)}\int_0^\infty
t^{s-1}e^{-t}e^{-t|u|^2}\,dt,
\qquad
e^{-t|u|^2}=g(\sqrt{2t}\,u).
\tag{NG7}
\]

All weights are nonnegative. The lattice sums are summable for `s>3/2`, so Tonelli and the `L^2` triangle inequality apply to the corresponding original spin variables. By (NG5) and the smaller-width monotonicity,

\[
\begin{aligned}
\sqrt{V_{p_s}(R,c)}
&\le\frac1{\Gamma(s)}\int_0^\infty
t^{s-1}e^{-t}\sqrt{V_g(R/\sqrt{2t},c)}\,dt\\
&\le C_s\sqrt{V_g(R,c)},
\end{aligned}
\tag{NG8}
\]

because the only additional moment required at zero is `int_0^(1/2) t^(s-1)t^(-3/2)dt<infinity`. For `t>=1/2` the integrand's variance is at most `V_g(R,c)`. This keeps the moment requirement at `s>3/2`; bounding the variance of the mixture by a second-moment average of variances would unnecessarily demand a higher gamma moment.

The pointwise lower comparison gives `K_(p_s)>=a_s^4 K_g`. Consequently

\[
\boxed{
B_{p_s}(R,c)\ge c_s B_g(R,c)
\ge c_s' B_g(R,0)
\qquad(R\ge1, c\in\mathbb R^3).
}
\tag{NG9}
\]

Constants may depend on the fixed `s`; they can be chosen uniformly on compact subsets of `s>3/2`.

### 10.3 Every fixed nonzero nonnegative compact smooth source

Fix `0<=f in C_c^infinity(R^3)`, not identically zero. Choose `u_0`, `rho>0`, and `a_f>0` with `f>=a_f` on the Euclidean ball `B(u_0,rho)`, and choose `D<infinity` containing its support in `B(u_0,D)`. Fix `L>=1` so large that `C_4 exp(-rho^2L^2/4)<=1/2`. Put

\[
r=R/L,\qquad d=c+Ru_0,
\qquad A_{R,c}=\{x:|x-d|\le\rho R\}.
\tag{NG10}
\]

For every `R>=L`, (NG6) says that the actual full four-mark law of the Gaussian of width `r` centered at `d` puts at least one half of its mass on `A_(R,c)^4`. On this set every leg of the compact source is at least `a_f` times its Gaussian leg, because the Gaussian weight is at most one. Positivity of the full four-point tensor therefore gives

\[
K_f(R,c)\ge\frac{a_f^4}{2}K_g(R/L,d).
\tag{NG11}
\]

For the variance upper bound use the global coefficient comparison

\[
f((x-c)/R)
\le A_{f,L}e^{-|x-d|^2/(2(R/L)^2)},
\qquad A_{f,L}=\|f\|_\infty e^{L^2D^2/2}.
\]

It holds on the support by its definition, and outside the support the left side is zero. Thus `V_f(R,c)<=A_(f,L)^2 V_g(R/L,d)`. Combining it with (NG11) and (NG4) proves

\[
\boxed{
B_f(R,c)\ge c_f B_g(R/L,c+Ru_0)
\ge c_f' B_g(R/L,0)
\qquad(R\ge L, c\in\mathbb R^3).
}
\tag{NG12}
\]

The constants and the fixed `L` depend on the profile, not on its scale or center. A nonexistent global lower bound of a compact source by a Gaussian has not been assumed; the inherited full four-mark tail is what pays the lower comparison.

### 10.4 Transferred growth and its precise scope

Equations (NG2), (NG9), and (NG12) establish the profile-transfer conclusion

\[
\boxed{
\inf_{c\in\mathbb R^3}
R^{3/4}\log(2+R)B_f(R,c)\longrightarrow\infty
}
\tag{NG13}
\]

for `f=p_s`, `2<s<5/2`, and for every fixed nonzero nonnegative compact smooth `f`. The proof for the latter uses only a fixed scale ratio `L`, so `(R/L)^(3/4)log(2+R/L)B_g(R/L,0)->infinity` is exactly the all-real-scale old theorem, not a regular-variation assumption. Multiplying these sources by any positive deterministic amplitude leaves (NG13) unchanged. In physical coordinates, a fractional macroscopic center is included by taking `c=z/a` and `R` proportional to `1/a`.

For the intended rooted-removal application, (NG13) gives the explicit implication

\[
S_f\le C_fR^{-1}V_f^2
\quad\Longrightarrow\quad
\frac{2S_f}{K_f}
\le\frac{2C_f}{RB_f}
=o\!\left(R^{-1/4}\log(2+R)\right)\longrightarrow0.
\tag{NG14}
\]

Thus an already established exact decomposition `K_f=2S_f+P_f` with that separately paid source-pattern bound gives `P_f/K_f->1`, uniformly in the same centers. This last step is only algebra; the decomposition and the `S_f` estimate are not re-proved or counted as new here. The substantive addition is (NG9)--(NG13), transferring the inherited Gaussian growth to the original Poisson and compact source profiles. It remains a decaying lower-rate statement and does not imply a positive limiting Binder defect.
