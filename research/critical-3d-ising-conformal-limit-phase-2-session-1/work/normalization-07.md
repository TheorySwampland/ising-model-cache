# Relative block-source transfer of the full non-Gaussian budget

Date: 2026-10-27, America/Los_Angeles. Eighth exploration batch, from main `e6ef4ca8908ab62ccd4ea3d8b1d43c5f9724740e`.

The complete root `AGENTS.md` and unit `ENTRY.md` were reread. Only this new session-1 manuscript is written by this branch. The model throughout is the prescribed infinite critical nearest-neighbor free Ising state. The source, block observable, tilted laws, and ordinary spin pins are all defined in that original state.

The main result is stronger than an absolute approximation divided by a lower fourth-defect estimate. For each fixed nonzero nonnegative smooth spatial profile, the complete positive block average preserves its variance, fourth defect, every `2<p<4` fractional functional, and its whole-strength pressure deficit with **relative** error `O(m/R)`. Here `R` is the original source radius in lattice units and `m` is the integer block side. There is no inverse fourth defect in this error. Actual covariance deficits have a uniform whole-strength relative error `O(sqrt(m/R))`. The inherited Binder growth is used subsequently to transfer actual integrated pin-response budgets, not to obtain these relative source estimates.

## 1. Main statements and prior inputs

Let `f>=0` be a fixed nonzero `C^1` profile satisfying, for some `eta>3`,

\[
|f(u)|+|\nabla f(u)|\le C_f(1+|u|)^{-\eta}.
\tag{RS1}
\]

This includes every nonzero nonnegative Schwartz profile, the Gaussian, and the Poisson profiles `(1+|u|^2)^(-s)` with `s>3/2`, in particular the original range `2<s<5/2`. Fix any real center `c`, any positive amplitude `b`, and put

\[
w_x=b f((x-c)/R),\qquad X=W_w=\sum_xw_x\sigma_x.
\]

Partition the fine lattice into half-open cubes of integer side `m`, with an arbitrary fixed integer origin, and let

\[
v_x=\frac1{|B(x)|}\sum_{y\in B(x)}w_y,
\qquad Z=W_v,\qquad E_x=|v_x-w_x|,\qquad
\ell=\frac mR\le1.
\tag{RS2}
\]

These are full block averages, including separator sites. Their coefficients are positive. A constant depending only on the fixed profile gives, for all sufficiently large real `R`, uniformly in `c,b,m` and the block alignment,

\[
\boxed{
\left|\frac{\mathcal F(v)^{1/d}}{\mathcal F(w)^{1/d}}-1\right|
\le C_f\ell,
\qquad
(\mathcal F,d)=(V,2),(K,4),(F_p,p),\quad2<p<4.
}
\tag{RS3}
\]

For multiplicative formulas containing `1-epsilon` below, take `epsilon=C_f ell<1/4`. This holds eventually whenever `m/R` tends to zero, and is the approximation regime of all relative conclusions.

The constant is independent of `p`. In particular all these functionals have relative error `O_f(ell)`, even if their values tend to zero. Let

\[
\mathscr H_w(t)=\frac{t^2V(w)}2-\log Ee^{tW_w},\qquad
d_w(t)=\mathscr H_w''(t)=V(w)-\operatorname{Var}_{tW_w}(W_w).
\tag{RS4}
\]

For nonzero positive summable sources, both displayed deficits are strictly positive when `t>0`. The whole-axis conclusions are

\[
\boxed{
\sup_{t>0}\left|\frac{\mathscr H_v(t)}{\mathscr H_w(t)}-1\right|
\le C_f\ell,
\qquad
\sup_{t>0}\left|\frac{d_v(t)}{d_w(t)}-1\right|
\le C_f\sqrt\ell.
}
\tag{RS5}
\]

The same statements hold after normalizing `X` and `Z` by their **own actual variances**. For that version, `d_X(t)=1-Var_(tX)(X)`. It is not the inverse-remainder action denoted by `r_X` in earlier work.

Taking `R=1/a`, `b=ca^(3-Delta)`, and any dyadic integer `m` with `am` comparable to `a^theta`, `0<theta<1`, gives (RS3)--(RS5) on every sufficiently small real mesh, with rates `O(a^theta)` and `O(a^(theta/2))`. The original amplitude and exponent remain fixed. No condition `theta>17/48` is needed for these fixed-profile conclusions.

The adopted inputs are kept distinct from the new application:

* The fourth-root positive-cone Minkowski theorem and full signed positive-field covariance comparison are frozen Phase 1, as credited in [provenance-01.md](provenance-01.md). They are not new finite-model inequalities here.
* [normalization-03.md](normalization-03.md), (M2)--(M4), (M16)--(M22), supplies convexity and coordinatewise monotonicity of the pressure deficit, and the corresponding positive-cone properties of `F_p^(1/p)`. [magnetic-localization-03.md](magnetic-localization-03.md), (ML28)--(ML29), records the coordinate-gradient order used for source marks below. These adopted portions were read.
* [normalization-04.md](normalization-04.md), (N8)--(N11), supplies the two-replica covariance lower bound. It is used only in the supplementary general signed-`L^2` estimate in Section 9.
* [normalization-06.md](normalization-06.md) owns the earlier absolute whole-axis approximation, the exact choice of the positive full-block observable, and the profile transfer of the **old** Gaussian Binder growth in (NG13). Its source-provenance record remains in force.
* [magnetic-localization-04.md](magnetic-localization-04.md), (PC30)--(PC35) and (PC51)--(PC55), supplies the exact actual pin-response decomposition and its relative capture estimates. The full proof portions used in Section 8 were read. The local separator specification belongs to session-2's separator-flow and separator-observables, as already sourced in normalization-06; it is not constructed anew here.

The new mechanism is an original-lattice positive convolution envelope for the block error, uniform over an entire class of positive-source gauges. It gives the relative statements above, a relative normalized root-spectrum comparison, and transfer of actual pin-response budgets. No independent review, numerical premise, historical-priority claim, or solution of the full scaling-limit problem is asserted.

## 2. A positive convolution envelope for the complete block error

The useful deterministic statement is stronger than an estimate in one selected norm. There are `C_f,R_f<infinity` and, for each real `R>=R_f`, a probability mass function `pi_R` on integer lattice translations such that

\[
\boxed{
E\le\varepsilon\,(\pi_R*w)
\quad\hbox{coordinatewise},\qquad
\varepsilon=C_f\ell.
}
\tag{RS6}
\]

The same envelope works for every real center and block alignment. Its translations are genuine integer translations of the original source; continuous stationarity is not assumed.

### 2.1 The derivative envelope

Points in one physical block are at distance at most `sqrt(3)ell`. Hence the mean value theorem gives

\[
E_x\le b\ell\,h((x-c)/R),\qquad
h(u)=\sqrt3\sup_{|z-u|\le\sqrt3}|\nabla f(z)|.
\tag{RS7}
\]

The fixed function `h` obeys a summable bound `h(u)<=C(1+|u|)^(-eta)`. This pays the compact-support boundary as well: a block touching the support is included in the supremum, even if `f` vanishes at the displayed site. No pointwise bound of `|nabla f|` by `f` is imposed.

### 2.2 Covering the envelope by integer translates of one positive core

Choose `u_0,rho,q_0` with `rho,q_0>0` and
`f>=q_0` on `B(u_0,rho)`. Such a ball exists for every profile in (RS1). Partition physical space into cubes `C_j` centered at `y_j`, on a fixed grid whose cubes have diameter at most `rho/4`. Define

\[
a_j=q_0^{-1}\sup_{u\in C_j}h(u),\qquad
A_f=\sum_j a_j<\infty.
\tag{RS8}
\]

Choose an integer vector `k_j(R)` nearest to `R(y_j-u_0)`. Its rounding error divided by `R` is at most `sqrt(3)/(2R)`. For large enough `R`, every `u in C_j` therefore satisfies

\[
f(u-k_j(R)/R)\ge q_0.
\]

Consequently, at every original lattice site,

\[
h((x-c)/R)
\le\sum_j a_j f((x-c-k_j(R))/R).
\tag{RS9}
\]

The coefficient sum is finite by `eta>3`. Combining (RS7)--(RS9) proves (RS6), with `C_f=A_f` and `pi_R` the probability obtained from the weights `a_j/A_f`; coincident rounded translations are combined. The nonzero decaying profile is not constant, so its derivative envelope is nonzero and `A_f>0`. The zero-error case would in any event be immediate.

All sums converge in `ell^1` at fixed scale because the original source is summable and `sum_j a_j<infinity`. Thus this is an inequality between actual original source coefficients, not a statement about a continuum approximation or a new effective law. The covering depends on the fixed profile; the rounding depends on `R`; neither depends on `c`, the amplitude, nor the norm to be used next.

For the Poisson profile one can alternatively use its global logarithmic derivative to obtain a pointwise multiplicative comparison between `v` and `w`. The covering proof is useful because it treats compact profiles, Gaussians, and general nonnegative Schwartz profiles by the same argument.

## 3. Simultaneous transfer for positive-source gauges

Let `N` be a functional on nonnegative summable lattice sources which is degree-one homogeneous, subadditive, coordinatewise increasing, invariant under integer translations, and continuous under `ell^1` source convergence. These are positive-cone properties; no formula for a signed source is implied. They give

\[
N(\pi*w)\le N(w),\qquad
|N(v)-N(w)|\le N(|v-w|).
\tag{RS10}
\]

The second inequality follows from `v<=w+|v-w|` and its reverse counterpart. Countable convolutions pass through finite mixtures in `ell^1`. Equation (RS6) now gives the common bound

\[
\boxed{
N(E)\le\varepsilon N(w),\qquad
(1-\varepsilon)N(w)\le N(v)\le(1+\varepsilon)N(w).
}
\tag{RS11}
\]

The constant is uniform over **every** functional having these properties. In particular it does not depend on `p`, a magnetic strength, or the size of a non-Gaussian defect.

The old source theorems apply (RS11) to

\[
N=V^{1/2},\quad K^{1/4},\quad F_p^{1/p}\ (2<p<4),
\tag{RS12}
\]

proving (RS3). All these gauges are strictly positive on a nonzero positive source. For `K`, the repeated-site terms alone give `K(w)>=2sum_i w_i^4`; the old Lee--Yang factorization gives the corresponding strict positivity of `F_p`.

### Normalization and finite positive cones

Let `U=X/sqrt(V(w))` and `W=Z/sqrt(V(v))`. Dividing the two inequalities in (RS11), one for a chosen `N` and one for `sqrt(V)`, gives

\[
\frac{1-\varepsilon}{1+\varepsilon}
\le\frac{N(v/\sqrt{V(v)})}{N(w/\sqrt{V(w)})}
\le\frac{1+\varepsilon}{1-\varepsilon}.
\tag{RS13}
\]

Hence the standardized Binder defect and every standardized `F_p` have relative error `O_f(ell)`, uniformly over `2<p<4`. This is stronger than an absolute error for the root probability which could disappear relative to its small non-Gaussian mass.

For finitely many fixed positive profiles, the result is uniform on their positive source cone. Indeed, write `w=sum_j lambda_j w_j` and `v=sum_j lambda_j v_j`, with `lambda_j>=0`. Then `|v-w|<=sum_j lambda_j E_j`. For every such `N`, monotonicity gives `lambda_jN(w_j)<=N(w)`. Summing the finitely many bounds (RS11) gives `N(|v-w|)<=C ell N(w)`, with a constant independent of the coefficients and of `N`. The zero source is excluded only where a ratio is written.

## 4. The same envelope controls all magnetic strengths relatively

The pressure deficit is not homogeneous, so its fourth root must not simply be treated as one of the gauges in (RS12). Instead use its **actual convex sublevel gauge**.

Fix `t>0` and `h>0`, and define

\[
N_{t,h}(u)=\inf\{r>0:\ \mathscr H_u(t/r)\le h\}
=\inf\{r>0:\ \mathscr H_{u/r}(t)\le h\}.
\tag{RS14}
\]

The inherited signed covariance comparison says that `u -> mathscr H_u(t)` is convex on the positive cone; its inherited coordinate monotonicity is separate and is also used here. Thus its sublevel set is convex and downward closed. Its gauge has all the properties required in Section 3, including subadditivity and integer-translation invariance.

For completeness, along a nonzero positive summable source, `mathscr H_(alpha u)(t)` is continuous, strictly increasing from zero to infinity as `alpha` increases from zero to infinity. Strict increase follows from the positive Lee--Yang factors, while divergence also follows from the quadratic variance term and `log Ee^(alpha tW)<=alpha t||u||_1`. Thus the gauge is finite and positive, and its level is attained uniquely. Summable-source continuity follows from bounded-spin `ell^1` continuity of the MGF and this strict radial monotonicity. There is no Gaussian-limit gauge being silently substituted at a vanishing finite-mesh deficit.

The scalar Lee--Yang representation is

\[
\mathscr H_u(t)=\sum_j h(\lambda_jt^2),\qquad
h(x)=x-\log(1+x),\qquad \lambda_j\ge0.
\tag{RS15}
\]

A possible Gaussian factor cancels. The elementary bounds

\[
\frac{x^2}{2(1+x)}\le h(x)\le\frac{x^2}{1+x}
\]

give the exact radial elasticity range

\[
\boxed{2\le\frac{t\mathscr H_u'(t)}{\mathscr H_u(t)}\le4.}
\tag{RS16}
\]

Indeed `t d_t h(lambda t^2)=2x^2/(1+x)`; summing the positive terms preserves both inequalities. It follows that for `alpha>=1`,

\[
\alpha^2\mathscr H_u(t)
\le\mathscr H_u(\alpha t)
\le\alpha^4\mathscr H_u(t),
\tag{RS17}
\]

with the corresponding reversed powers for `0<alpha<=1`.

Now set `h=mathscr H_w(t)`, so `N_(t,h)(w)=1`. The norm-independent envelope (RS11) gives `N_(t,h)(v) in [1-epsilon,1+epsilon]`. Using the attained level in (RS14) and (RS17) proves, for every `t>0`,

\[
\boxed{
(1-\varepsilon)^4\mathscr H_w(t)
\le\mathscr H_v(t)
\le(1+\varepsilon)^4\mathscr H_w(t).
}
\tag{RS18}
\]

This establishes the first assertion of (RS5). Both the gauge and its level may depend on `t`; the deterministic domination (RS6) and its constant do not. That uniformity is what pays the entire strength axis.

After the two actual variance normalizations, the additional radial factor lies between `(1+epsilon)^(-1)` and `(1-epsilon)^(-1)`. Hence

\[
\left(\frac{1-\varepsilon}{1+\varepsilon}\right)^4
\le\frac{\mathscr H_W(t)}{\mathscr H_U(t)}
\le\left(\frac{1+\varepsilon}{1-\varepsilon}\right)^4
\qquad(t>0).
\tag{RS19}
\]

Integrating (RS18) against the positive complete Mellin weight gives another direct proof of relative `F_p` transfer. The sharper root inequality (RS3) remains available, with constants uniform in the fractional parameter.

## 5. Whole-strength relative covariance deficits

A relative pressure inequality cannot be differentiated without another estimate. Here the additional estimate is paid explicitly by the scalar Lee--Yang kernels, with no higher signed-source Hessian assertion.

For every positive source with nonzero deficit and every `t>0`, direct differentiation of (RS15) gives

\[
\boxed{
\frac{2\mathscr H_u(t)}{t^2}
\le\mathscr H_u''(t)
\le\frac{12\mathscr H_u(t)}{t^2},
\qquad
|\mathscr H_u^{(4)}(t)|\le\frac{48\mathscr H_u(t)}{t^4}.
}
\tag{RS20}
\]

For the first pair, the ratio `t h_t''/h_t'` of each term is `(3+x)/(1+x) in [1,3]`, and (RS16) supplies the other factor. For the fourth derivative,

\[
\frac{d^4}{dt^4}h(\lambda t^2)
=12\lambda^2\frac{1-6x+x^2}{(1+x)^4},\qquad x=\lambda t^2.
\]

The absolute numerator is at most `2(1+x)^2`; combining this with the lower bound on `h(x)` used in (RS16) gives the constant `48`. Summable root weights justify the derivatives on each compact real interval. These formulas also cover a Gaussian factor because it has already canceled from the deficit.

Here is the complete differentiation argument. Suppose two such deficits `H_1,H_2` obey `|H_2(t)-H_1(t)|<=delta H_1(t)` for all `t>0`, with `delta` small. Fix `t>0` and use a centered second difference of step `q t`, `0<q<=1/2`. Equations (RS16) and (RS20) control each fourth derivative on `[(1-q)t,(1+q)t]` by `C H_1(t)/t^4`; the same holds for `H_2` using the relative bound. Taylor's integral remainder and the three pressure errors therefore give

\[
|H_2''(t)-H_1''(t)|
\le C\frac{H_1(t)}{t^2}
\left(\frac\delta{q^2}+q^2\right).
\tag{RS21}
\]

Choose `q=delta^(1/4)` and divide by the lower bound `H_1''(t)>=2H_1(t)/t^2`. Enlarging the constant for the remaining bounded range of small `delta` proves

\[
\boxed{
\sup_{t>0}\left|\frac{H_2''(t)}{H_1''(t)}-1\right|
\le C\sqrt\delta.
}
\tag{RS22}
\]

Equations (RS18)--(RS19) prove the second assertion of (RS5), both before and after actual variance normalization. This is a direct relative comparison of the same-direction scalar covariance deficits under their two actual positive source tilts. It does not identify the full tilted covariance operators and does not identify an inverse-covariance quadratic form with a reciprocal scalar variance.

## 6. Relative source-mark laws and the non-Gaussian part of the root spectrum

### 6.1 The actual ordered four-mark law

Let `T(i_1,i_2,i_3,i_4)=-kappa_4(sigma_(i_1),...,sigma_(i_4))>=0`, including all repeated marks, and let

\[
\mathbb L_w(i_1,i_2,i_3,i_4)
=\frac{\prod_{j=1}^4w_{i_j}\,T(i_1,i_2,i_3,i_4)}{K(w)}.
\tag{RS23}
\]

For `E=|v-w|`, the absolute difference of the two unnormalized products is at most the product with all four coefficients `w+E` minus the product with all four coefficients `w`. Therefore

\[
\sum_{i_1,\ldots,i_4}
T\left|\prod_jv_{i_j}-\prod_jw_{i_j}\right|
\le K(w+E)-K(w)
\le[(1+\varepsilon)^4-1]K(w).
\tag{RS24}
\]

The last step is the old positive-cone fourth-root triangle inequality and (RS11). Normalizing the two positive measures gives

\[
\boxed{
\|\mathbb L_v-\mathbb L_w\|_{\rm TV}
\le(1+\varepsilon)^4-1=O_f(\ell).
}
\tag{RS25}
\]

Total variation uses the `sup_A` convention. This is a relative comparison of the complete actual four-mark laws, including diagonal configurations, with no Binder denominator left in the error. Source amplitudes cancel.

### 6.2 Fractional Euler source marks

For each `mathcal F=V,K,F_p` of degree `d`, its existing normalized coordinate mark is

\[
\omega_i^{\mathcal F}(w)
=\frac{w_iD_i\mathcal F(w)}{d\mathcal F(w)}.
\tag{RS26}
\]

The old coordinate-gradient order (ML29) makes both unnormalized marks for `w` and `v` at most the mark for `u=w+E`. Their summed absolute difference is consequently at most

\[
d[2\mathcal F(u)-\mathcal F(w)-\mathcal F(v)].
\]

Applying (RS11) and then normalizing gives

\[
\boxed{
\|\omega^{\mathcal F}(v)-\omega^{\mathcal F}(w)\|_{\rm TV}
\le C\varepsilon,
\qquad \mathcal F=V,K,F_p,\quad 2<p<4,
}
\tag{RS27}
\]

with one constant over `d in [2,4]` once `epsilon` is sufficiently small. Matrix positive semidefiniteness alone would not give the required coordinate-gradient order; that separate existing input is why the argument applies.

### 6.3 A metric for the defect-normalized Lee--Yang roots

Normalize a source to variance one, and let `lambda_j` be its positive paired Lee--Yang weights. Set

\[
\nu_U=\frac{\sum_j\lambda_j^2\delta_{2\lambda_j}}
                  {\sum_j\lambda_j^2}.
\tag{RS28}
\]

This is a probability on `[0,1]`, normalized by the **fourth defect**, since `K(U)=12sum_j lambda_j^2`. Unlike an absolute error for the variance-weighted root probability, the following estimate continues to compare the entire probability after the fourth defect becomes small. The possible Gaussian atom is absent from its numerator; a weak limit of `nu_U` may still be concentrated at zero.

For `t>0`, define the continuous kernel

\[
\psi_t(r)=\frac8{t^4r^2}
\left\{\frac{rt^2}{2}-\log(1+rt^2/2)\right\},
\qquad\psi_t(0)=1.
\]

It lies in `[0,1]`, and the exact identity is

\[
\int\psi_t(r)\nu_U(dr)
=\frac{24\mathscr H_U(t)}{K(U)t^4}.
\tag{RS29}
\]

Combining the relative standardized fourth-defect estimate with (RS19) gives the unconditional finite-scale bound

\[
\boxed{
\sup_{t>0}\left|
\int\psi_t\,d\nu_W-\int\psi_t\,d\nu_U\right|
\le C_f\ell.
}
\tag{RS30}
\]

For an explicit probability metric take `t_n=1/(n+1)` and

\[
\mathsf d_{\rm def}(\nu,\widetilde\nu)
=\sum_{n=1}^\infty2^{-n}
\left|\int\psi_{t_n}\,d(\nu-\widetilde\nu)\right|.
\tag{RS31}
\]

This metric separates probabilities and metrizes weak convergence on `[0,1]`. To check separation, the integrals are analytic in `u=t^2` for `|u|<2`; the expansion

\[
\psi_{\sqrt u}(r)
=\sum_{k=0}^\infty
\frac{(-1)^k2^{1-k}}{k+2}r^k u^k
\]

has every coefficient nonzero. Equality at `t_n^2` accumulating at zero therefore gives equality of all moments, hence of the compactly supported probabilities. Weak convergence implies convergence in the metric by bounded continuous kernels and the summable weights. The converse follows by compactness of probability measures on `[0,1]` and that separation. Thus

\[
\mathsf d_{\rm def}(\nu_W,\nu_U)\le C_f\ell.
\tag{RS32}
\]

In particular the actual original and block defect-normalized root probabilities have the same weak subsequential limits, without assuming that either family converges. No Wasserstein rate for this defect-normalized probability is asserted. Equation (RS32) is a paid finite-scale metric error, rather than an unverified convergence premise.

## 7. Finite-radius production: the denominator remains explicit

For a positive probability mixture `bar w=int w_y pi(dy)` and its common block image `bar v`, write the existing nonnegative Jensen productions

\[
\mathcal D_w=\int F_p(w_y)\pi(dy)-F_p(\bar w),\qquad
\mathcal D_v=\int F_p(v_y)\pi(dy)-F_p(\bar v).
\tag{RS33}
\]

Whenever the shape estimate applies uniformly to the endpoints and their barycenter, (RS3) gives

\[
\boxed{
|\mathcal D_v-\mathcal D_w|
\le C_f\ell\left[\int F_p(w_y)\pi(dy)+F_p(\bar w)\right]
\le2C_f\ell\int F_p(w_y)\pi(dy).
}
\tag{RS34}
\]

This applies to the actual finite Poisson-radius mixture of symmetry-04 and normalization-06, with radii in fixed positive compact ranges. The translated block sources remain in the integral; the aligned block grid is not continuously stationary. Both productions remain nonnegative. The error is relative to the total source functional in (RS34), not to the possibly smaller production itself. A vanishing production ratio is not excluded, and differentiating (RS34) in the radius is not justified by this estimate.

## 8. Actual integrated pin budgets transfer relatively

For this section take the original Gaussian, Poisson, or a fixed compact nonnegative profile, for which the already paid bounds from normalization-06 and magnetic-localization-04 are

\[
\eta_w:=\frac{\sup_i(EW_w\sigma_i)^2}{V(w)}\le\frac C R,
\qquad
R^{3/4}\log(2+R)\,B_w\longrightarrow\infty,
\quad B_w=K(w)/V(w)^2.
\tag{RS35}
\]

The growth theorem is the inherited frozen Gaussian result and its previously proved profile transfer. It is not required for (RS3)--(RS34). It enters now to show that the explicit regression term is negligible relative to the pin budget.

### 8.1 The changing block profile has the same paid influence scale

It would be insufficient merely to call the block profile fixed and smooth. Instead (RS6) itself pays its maximal influence. Positivity of `G` and integer translation invariance give

\[
\sup_i(G*v)_i\le(1+\varepsilon)\sup_i(G*w)_i.
\]

The variance lower comparison from (RS11) consequently implies

\[
\boxed{
\eta_v\le
\left(\frac{1+\varepsilon}{1-\varepsilon}\right)^2\eta_w
\le\frac{C_f}{R},\qquad
\frac{B_v}{B_w}=1+O_f(\ell).
}
\tag{RS36}
\]

This treats the actual block coefficients at every mesh. No smoothness or monotonicity of the blockwise-constant profile has been assumed.

For a positive source `Y=sum_i q_i sigma_i`, recall the old exact quantities

\[
S_Y=\sum_iq_i(EY\sigma_i)^3,\qquad
K_Y=2S_Y+P_{{\rm pin},Y}.
\]

The elementary bound `S_Y<=eta_Y V_Y^2`, (RS35), and (RS36) show, for both the original and block source,

\[
\delta_Y:=\frac{2S_Y}{K_Y}
\le\frac{C_f}{RB_w}
=o\!\left(R^{-1/4}\log(2+R)\right).
\tag{RS37}
\]

Thus the complete pinned-cumulant budgets obey, at the same amplitude or after their own variance normalizations,

\[
\frac{P_{{\rm pin},Z}}{P_{{\rm pin},X}}
=1+O_f(\ell)+O_f\!\left(\frac1{RB_w}\right).
\tag{RS38}
\]

The existing exact four-mark mixture identity (PC53), together with (RS25), also gives for the two normalized pinned four-mark laws

\[
\|\mathbb P_v-\mathbb P_w\|_{\rm TV}
\le C_f\ell+\delta_v+\delta_w\longrightarrow0.
\tag{RS39}
\]

All marks remain original lattice spins. A block source does not turn ordinary fine-spin pinning into conditioning on a block magnetization.

### 8.2 The two source laws' genuine integrated conditional remainders

Normalize `U=X/sqrt(V(w))`, `W=Z/sqrt(V(v))`. For either variance-one positive source `Y=sum_i q_i sigma_i`, use exactly the actual conditional covariance remainder from (PC30):

\[
Q_i^Y(t)=\frac{q_i(1-m_i(t)^2)}2
\left[\operatorname{Var}_{tY}(Y\mid\sigma_i=-1)
     -\operatorname{Var}_{tY}(Y\mid\sigma_i=+1)\right]\ge0,
\]

\[
\mathcal N_Y(T)=\int_0^T\sum_iQ_i^Y(t)\,dt.
\tag{RS40}
\]

These are two genuine original-spin source tilts and their corresponding ordinary pin conditionals. The already proved identity and estimate (PC31), (PC55) give, for any fixed `T_0>0` and all sufficiently large `R`,

\[
0\le1-\frac{\mathcal N_Y(T)}{d_Y(T)}
\le C_{T_0}\delta_Y,
\qquad 0<T\le T_0,\quad Y=U,W.
\tag{RS41}
\]

The scalar denominator is `d_Y(T)=1-Var_(TY)(Y)>0`. Combining (RS22), (RS37), and (RS41) now proves the relative actual-response transfer

\[
\boxed{
\sup_{0<T\le T_0}
\left|\frac{\mathcal N_W(T)}{\mathcal N_U(T)}-1\right|
\le C_{f,T_0}
\left[\sqrt\ell+\frac1{RB_w}\right]
\longrightarrow0.
}
\tag{RS42}
\]

At `R=1/a`, `ell` comparable to `a^theta`, its error is
`O(a^(theta/2))+o(a^(1/4)log(1/a))`, for every `0<theta<1`. This compares the complete integrated nonlinear pin budgets relatively even when both budgets vanish. No replacement by a nonlinear conditional predictor has been made.

The covariance-transported inverse remainder in (PC33)--(PC35) is a different object. Its source action is compared there with `J_T=<Y,(C_T^(-1)-I)Y>`, not with a scalar reciprocal variance. Neither (RS22) nor (RS42) identifies that inverse action with `d_Y`, or compares its entire transported response measure between the two sources.

The positive block source is measurable on the exact local separator-plus-block-sum record already proved in session-2. Thus the relative source and response estimates concern a concrete source on that local retained law. The fine-spin conditionals in (RS40) still have their stated original-law meaning, and no GHS or Lee--Yang assertion is assigned to a constrained block fiber.

## 9. A useful general signed-variance estimate and its weaker spatial threshold

For comparison, the proposed signed-`L^2` mechanism also closes and is useful when there is no uniform fixed-profile convolution envelope. This section records it without replacing the stronger application above.

Let `X,Z` be any nonnegative summable Ising spin sources, let `D=Z-X` be signed, and write `H_s=(1-s)X+sZ`. The already paid two-replica estimate (N11), expanded at zero strength, gives

\[
0\le-\kappa_4(D,D,H_s,H_s)
\le2\operatorname{Var}D\operatorname{Var}H_s.
\tag{RS43}
\]

Indeed `Var_0D-Var_(tH_s)D=-(t^2/2)kappa_4(D,D,H_s,H_s)+O(t^4)`, while its upper bound is `(1-e^(-t^2 Var H_s))Var D`. The nonnegative fixed-pair fourth forms contracted against the positive weights of `H_s` form a positive semidefinite bilinear form in its first two entries. Cauchy--Schwarz in this form therefore gives

\[
|\kappa_4(D,H_s,H_s,H_s)|
\le\sqrt{2\operatorname{Var}D\operatorname{Var}H_s\,K(H_s)}.
\tag{RS44}
\]

Differentiating `sqrt(K(H_s))`, integrating, and using the ordinary `L^2` triangle inequality for `H_s` proves

\[
\boxed{
|\sqrt{K(Z)}-\sqrt{K(X)}|
\le\sqrt2\,\|Z-X\|_2
\left(\sqrt{V(X)}+\sqrt{V(Z)}\right).
}
\tag{RS45}
\]

Zero endpoints follow by continuity. Finite-source derivation and the prior summable-source passage cover the infinite free state; no unknown higher signed-cumulant sign enters.

If one uses only the old Neumann-flow error and susceptibility lower bound, then

\[
\frac{\|Z-X\|_2}{\sqrt{V(X)}}
\le C a^{-1/3}\ell^2,
\qquad
\sqrt{B_X}\gg\frac{a^{3/8}}{\sqrt{\log(1/a)}}.
\]

Equation (RS45) gives a relative square-root fourth-defect error

\[
o\!\left(a^{2\theta-17/24}\sqrt{\log(1/a)}\right),
\qquad\ell\asymp a^\theta,
\tag{RS46}
\]

which tends to zero for `theta>17/48`. The equality case is not paid by the available little-o bound. This improves the direct absolute fourth-error threshold `theta>13/24`, but is superseded by the shape argument for the fixed positive profiles in (RS1), which works for every `theta>0`. The general estimate (RS45) remains available for other positive-source approximations whose signed variance error is controlled but whose shapes do not satisfy a uniform version of (RS6).

## 10. Completed scope and limits

The block approximation now preserves the original total non-Gaussian source budgets relatively, including the complete magnetic-strength axis. The resulting actual covariance-deficit comparison transfers the integrated ordinary-pin conditional budgets once the explicitly credited old Binder growth removes the regression share. Fourth-defect and fractional source-mark laws, as well as the defect-normalized root probability in the metric (RS31), also remain close after normalization by their possibly small masses.

All statements use full positive block averages. They hold at arbitrary real centers and integer block alignments, and therefore on the original all-real-mesh parameter. The exact local retained specification is inherited; its interface alphabet and interaction norms still grow. Relative preservation does not make a vanishing defect nonzero, select a fixed pure-power amplitude, establish convergence of the original source laws, or prove special conformal covariance. Finite-radius production retains its own denominator, and the scalar covariance deficit remains distinct from the inverse-covariance action.

The useful failed shortcuts are explicit: the nonhomogeneous pressure deficit required a convex sublevel gauge rather than a presumed fourth-root norm; pressure bounds required the extra scalar fourth-derivative estimate before differentiating; a compact source required a translated positive-core cover rather than a global logarithmic derivative; and no normalization by a small defect was paid using an absolute error alone.
