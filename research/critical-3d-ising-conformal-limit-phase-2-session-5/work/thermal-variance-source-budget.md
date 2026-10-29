# Thermal variance and propagated Ursell-deficit source budgets

Date: 2026-10-29 (UTC). Sixth continuation, from `main@cc76a93ecf8eb9eecfefd60f5b6348d2a19e5200`. The complete unit ENTRY and root guide were read. This is a forward derivation from MT1--MT52 and the zero-field Ursell monotonicity theorem cited below.

## 1. Result and scope

The thermal determinant bound in MT7 can retain the actual energy variance, rather than replacing it at quadratic order by a Gaussian proxy. More strongly, the entire positive-source response is bounded by propagation of the original two- and four-spin response matrix. This propagation subtracts the original four-point Ursell deficit at every order of the Gaussian resolvent expansion.

For a nonnegative finite bond profile `a`, let `sigma^2=Var(E_a)`, `v=Tr(B^2)` and `rho=||B||_op`, with the matrix conventions below. The positive-source consequence is

\[
\log E e^{t(E_a-E E_a)}
\le \frac{\sigma^2t^2}{2}
 +\frac{4\rho v\,t^3}{3(1-2\rho t)}.
\]

There is also a new negative-source bound. Differentiating the four-spin cumulant with respect to a pair interaction produces a sixth cumulant and eight products of a two-spin cumulant and a four-spin cumulant. The sixth-cumulant sign, together with coupling monotonicity of the absolute four-spin cumulant, controls the negative path while its couplings remain ferromagnetic. It gives

\[
\log E e^{-t(E_a-E E_a)}
\le \frac{\sigma^2t^2}{2}+\frac{8}{3}\rho v\,t^3.
\]

Thus `rho v / sigma^3 = O(1)` is a sufficient, explicitly original-law condition for a **two-sided** Laplace neighborhood after normalization by the actual energy standard deviation. The negative-path coupling condition is automatic in a fixed sufficiently small normalized interval for the original nearest-neighbor model. This criterion is not proved for the critical cube. Substituting only the presently established infrared estimates still certifies the thermal scale `R^{-2}` from MT.

The full response theorem is stronger than the displayed scalar consequences. It gives a baseline two-/four-spin criterion and a rank-one nonlinear comparison which can extend a positive-source window past the Gaussian comparison pole. Signed thermal families and magnetic sources are handled by explicit Hölder bounds on the original zero-field law. No zero-field monotonicity is applied to a state already tilted by a magnetic field.

## 2. Conventions and the external monotonicity input

Let `mu` be the prescribed zero-field critical free state. Let `a_e>=0` be supported on finitely many original nearest-neighbor edges, and let `Lambda` contain their endpoints. The case `a=0` is trivial and will be omitted. Put

\[
\begin{split}
E_a&=\sum_{e=\{x,y\}}a_e\sigma_x\sigma_y,
& T_a&=E_a-E_\mu E_a,\\
A_{xy}&=a_{\{x,y\}}/2,
& A_{xx}&=0,\\
d\mu_t&=\frac{e^{tE_a}}{E_\mu e^{tE_a}}\,d\mu,
& F(t)&=\log E_\mu e^{tT_a}.
\end{split}
\tag{TV1}
\]

Every centering in this note is at the unchanged original state `mu`. In particular,

\[
\begin{split}
G_t(x,y)&=E_{\mu_t}\sigma_x\sigma_y,
& C_t(x,y)&=\frac{d}{dt}G_t(x,y)
 =\operatorname{Cov}_{\mu_t}(\sigma_x\sigma_y,E_a),\\
F'(t)&=\operatorname{Tr}[A(G_t-G_0)],
& F''(t)&=\operatorname{Tr}(AC_t)
 =\operatorname{Var}_{\mu_t}(E_a).
\end{split}
\tag{TV2}
\]

All matrices here have indices in `Lambda`. The derivative `C_t=G'_t` is a matrix of pair-observable responses, not a positive-semidefinite covariance matrix of the individual spins. It has zero diagonal. The matrix comparisons below are **entrywise**.

Write

\[
G=G_0,\qquad
B=G^{1/2}AG^{1/2},\qquad
\rho=\|B\|_{\rm op},\qquad
v=\operatorname{Tr}(B^2),\qquad
\sigma^2=F''(0).
\tag{TV3}
\]

The finite marginal has full support, so `G` is positive definite. The matrix `GA` is entrywise nonnegative and is similar to the symmetric matrix `B`. Perron--Frobenius therefore identifies its spectral radius with `rho`. The matrix `B` can have negative eigenvalues; no positive-semidefinite assumption on `A` or `B` is used.

For a list of spins, denote its joint cumulant by `u_k`. At zero site field write `U_4=u_4`, and define

\[
D_t(x,y)=-\sum_{e=\{u,v\}}a_e
 U_{4,t}(x,y,u,v),\qquad
D_E(t)=\operatorname{Tr}(AD_t).
\tag{TV4}
\]

The zero-field Lebowitz inequality and GKS give `D_t>=0` and `C_t>=0` entrywise whenever the perturbed couplings are ferromagnetic. Expanding the four-spin expectation into its three pairings and its fourth cumulant yields the exact identities

\[
C_t=2G_tAG_t-D_t,\qquad
F''(t)=2\operatorname{Tr}(AG_tAG_t)-D_E(t),\qquad
\sigma^2=2v-D_E(0).
\tag{TV5}
\]

The last equality is MT52. Its nonnegative deficit is now kept in the finite-source comparison.

The additional primary input is Camia--Jiang--Newman, *Monotonicity of Ursell functions in the Ising model*, Theorem 1 and equation (6), [arXiv:2207.12247v2](https://arxiv.org/pdf/2207.12247v2). For zero-field ferromagnetic pair interactions, their theorem includes repeated spin positions and gives

\[
-\partial_{J_e}U_4\ge0,
\qquad u_6\ge0.
\tag{TV6}
\]

Consequently `D'_t>=0` entrywise along the nonnegative direction `a`. This statement also holds at negative `t` as long as every coupling on the intervening path remains nonnegative. It is a statement about varying the pair couplings at zero site field.

The derivations can first be made in finite free boxes. At fixed finite source support, `E_a` is bounded, so finite-volume convergence commutes with the source reweighting and with the finitely many derivatives used below. This proves the assertions for the original infinite-volume state without assuming thermodynamic analyticity in a homogeneous temperature perturbation.

## 3. Propagating the original response matrix

### 3.1. Gaussian comparison and its derivative

For `0<=t<(2rho)^{-1}`, define

\[
R_L(t)=(I-2tGA)^{-1},\qquad
R_R(t)=(I-2tAG)^{-1}=R_L(t)^{\mathsf T},
\qquad
\overline G_t=R_L(t)G=GR_R(t).
\tag{TV7}
\]

The Neumann expansions of `R_L,R_R` have nonnegative entries. The Gaussian comparison solves
`overline G'_t=2 overline G_t A overline G_t`. Since `D_t>=0`, TV5 and comparison for the cooperative matrix ODE imply `G_t<=overline G_t` entrywise.

Differentiate TV5. Using `D'_t>=0`, `C_t>=0`, and `G_t<=overline G_t`, one gets

\[
C'_t
=2C_tAG_t+2G_tAC_t-D'_t
\le 2C_tA\overline G_t+2\overline G_tAC_t.
\tag{TV8}
\]

This is a cooperative linear inequality in the matrix entries of `C_t`. Its equality solution with the same initial value is `R_L(t) C_0 R_R(t)`. Indeed `R'_L=2 overline G_t A R_L` and the transpose identity holds on the right. Hence

\[
\boxed{\quad
0\le C_t\le R_L(t)C_0R_R(t),\qquad
F''(t)\le\operatorname{Tr}[AR_L(t)C_0R_R(t)].
\quad}
\tag{TV9}
\]

For completeness, both comparison arguments use the ordinary coordinate order on the finite-dimensional space of matrix entries. The quadratic vector field `K -> 2KAK` is cooperative on nonnegative matrices. The linear vector field in TV8 has nonnegative coefficients. No Loewner comparison is hidden in either step.

### 3.2. A complete baseline response series

Define the nonnegative response coefficients

\[
\nu_m=\operatorname{Tr}[A(GA)^m C_0],
\qquad m\ge0,
\qquad \nu_0=\sigma^2.
\tag{TV10}
\]

Since `R_R A = A R_L`, the trace in TV9 equals `Tr[A R_L^2 C_0]`. Expanding `R_L^2` and integrating the curvature bound twice gives

\[
\boxed{
\begin{split}
F(t)&\le\mathfrak B_a(t)
:=\sum_{m\ge0}\frac{2^m t^{m+2}}{m+2}\,\nu_m,
\\
F'(t)&\le t\operatorname{Tr}[AR_L(t)C_0]
=\sum_{m\ge0}2^m t^{m+1}\nu_m,
\end{split}
\qquad 0\le2\rho t<1.}
\tag{TV11}
\]

The first identity uses
`integral_0^t (t-s)(m+1)s^m ds = t^{m+2}/(m+2)`.
It fixes the actual variance coefficient exactly. A useful full-law consequence is

\[
D(\mu_t\Vert\mu)+D(\mu\Vert\mu_t)
=tF'(t)
\le t^2\operatorname{Tr}[AR_L(t)C_0].
\tag{TV12}
\]

This is a bound on the actual normalized finite-source spin law. It does not replace that law by an output tilt or by an independently chosen code prior.

### 3.3. Propagated deficit and the scalar cubic bound

Set

\[
\delta_m=\operatorname{Tr}[A(GA)^mD_0]\ge0.
\quad\text{Then}\quad
\nu_m=2\operatorname{Tr}(B^{m+2})-\delta_m,
\qquad
0\le\nu_m\le2\rho^m v.
\tag{TV13}
\]

The last inequality follows from `C_0<=2GAG` entrywise and
`abs(Tr B^{m+2})<=rho^m v`. In particular, the Gaussian determinant bound is reduced by a nonnegative propagated deficit at every order:

\[
\begin{split}
\mathfrak B_a(t)
&=F_G(t)-\sum_{m\ge0}\frac{2^m t^{m+2}}{m+2}\delta_m,
\\
F_G(t)&=-t\operatorname{Tr}B-\tfrac12\log\det(I-2tB).
\end{split}
\tag{TV14}
\]

Keeping only the first deficit in TV14 and estimating the remaining Gaussian terms gives the explicit consequence

\[
\boxed{
F(t)\le\frac{\sigma^2t^2}{2}
 +\frac{4}{3}\frac{\rho v\,t^3}{1-2\rho t},
\qquad 0\le2\rho t<1.}
\tag{TV15}
\]

Indeed the cubic-and-higher terms are bounded by
`sum_{m>=1} 2^{m+1} rho^m v t^{m+2}/(m+2)`, and `1/(m+2)<=1/3` for `m>=1`. This is a consequence of TV11, not an assumed Taylor remainder estimate on the unknown tilted variance.

## 4. Completing the negative-source budget

The monotonicity `D_t>=D_0` used for a positive path reverses on a negative path. Subtracting the same constant deficit from the negative-source Gaussian bound would therefore be unjustified. The sixth-cumulant sign gives a different control.

### 4.1. The pair-coupling derivative and its exact factor eight

For a zero-field pair-interaction model, let `W(h)` be its spin log-partition function relative to zero field. For an edge `{p,q}`,
`partial_{J_pq} W = W_pq + W_p W_q - G(p,q)`.
Differentiate this identity in four labeled spin slots `x_1,...,x_4`, and then set the site fields to zero. Spin-flip symmetry removes all odd cumulants. Thus, with repeated positions allowed,

\[
\begin{split}
\partial_{J_{pq}}U_4(x_1,x_2,x_3,x_4)
={}&u_6(x_1,x_2,x_3,x_4,p,q)
\\
&+\sum_{\substack{S\subset\{1,2,3,4\}\\|S|\text{ odd}}}
u_{|S|+1}((x_i)_{i\in S},p)\,
u_{5-|S|}((x_i)_{i\notin S},q).
\end{split}
\tag{TV16}
\]

There are four singleton subsets and four three-element subsets. These are eight terms of type `G U_4`, counted by labeled slots even when spatial positions coincide.

Introduce the two nonnegative contractions

\[
\begin{split}
W_D(t)&=\operatorname{Tr}[AG_tAD_t],
&W_C(t)&=\operatorname{Tr}[AG_tAC_t],
\\
\mathcal U_{6,a}(t)
&=\sum_{e,f,g}a_ea_fa_g\,
u_{6,t}(e_-,e_+,f_-,f_+,g_-,g_+)
\ge0.
\end{split}
\tag{TV17}
\]

Contract TV16 with the three edge weights. Because `A_xy=a_{xy}/2`, summing over ordered endpoint pairs with `A` equals summing over unordered edges with `a`. Each of the eight `G U_4` contractions equals `-Tr(AG_tAD_t)`. Therefore

\[
\boxed{
D_E'(t)=8W_D(t)-\mathcal U_{6,a}(t),
\qquad 0\le D_E'(t)\le8W_D(t).}
\tag{TV18}
\]

The lower inequality is CJN monotonicity. The upper inequality uses the sixth-cumulant sign. More explicitly, a representative singleton term contracts as
`sum A_xy A_uv A_pq G_t(x,p) U_4,t(y,u,v,q) = -Tr(AG_tAD_t)`;
symmetry of the three edge factors and the cumulant identifies the other seven terms.

Differentiating the curvature in TV5 now gives

\[
\begin{split}
F'''(t)
&=4W_C(t)-D_E'(t)
 =4W_C(t)-8W_D(t)+\mathcal U_{6,a}(t),\\
-8W_D(t)&\le F'''(t)\le4W_C(t).
\end{split}
\tag{TV19}
\]

This is a one-sided bound in each direction, with two different original-response contractions. It does not assert a sign for the third thermal cumulant.

### 4.2. Integration on the genuine negative path

Suppose `t>=0` and `t||a||_infty<=beta_c`. For `s in [-t,0]`, all original couplings minus `|s|a` remain ferromagnetic. GKS and CJN imply, entrywise,

\[
0\le G_s\le G,
\qquad 0\le D_s\le D_0,
\qquad W_D(s)\le W_D(0).
\tag{TV20}
\]

Since `F'''(s)>=-8W_D(0)`, integrating backwards from zero yields
`F''(-u)<=sigma^2+8u W_D(0)`. A second integration gives

\[
\boxed{
F(-t)\le\frac{\sigma^2t^2}{2}
 +\frac{4}{3}W_D(0)t^3
\le\frac{\sigma^2t^2}{2}
 +\frac{8}{3}\rho v\,t^3,
\qquad t\|a\|_\infty\le\beta_c.}
\tag{TV21}
\]

For the last step use `D_0<=2GAG`, so
`W_D(0)<=2Tr(B^3)<=2rho v`.
No Gaussian determinant or positive-coefficient exponential expansion is used for this negative source. The finite-graph form of the domain condition is `J_e-t a_e>=0` for every affected edge.

## 5. An explicit actual-variance source radius

Define

\[
t_a=\min\left\{
\frac{1}{4[\sigma+(\rho v)^{1/3}]},\,
\frac{\beta_c}{\|a\|_\infty}
\right\}.
\tag{TV22}
\]

Since `v>=rho^2`, this interval has `2rho|t|<=1/2`. TV15 and TV21 imply the uniform two-sided budget

\[
\boxed{\qquad
\log E_\mu e^{tT_a}\le\frac7{96},
\qquad |t|\le t_a.
\qquad}
\tag{TV23}
\]

Indeed `sigma|t|<=1/4` and `rho v |t|^3<=1/64`; both directions are bounded by `1/32+1/24`. The numerical constant only makes the scale explicit.

For the variance-normalized variable, put

\[
\omega_a=\frac{\rho v}{\sigma^3},\qquad
q_a=\sigma t_a
=\min\left\{
\frac{1}{4(1+\omega_a^{1/3})},\,
\frac{\beta_c\sigma}{\|a\|_\infty}
\right\}.
\tag{TV24}
\]

The original nearest-neighbor model pays the last condition uniformly. GKS makes every covariance of two bond products nonnegative. Moreover conditioning on all spins other than `sigma_x` gives
`abs(E sigma_x sigma_y)<=tanh(6 beta_c)` for a nearest-neighbor edge. Therefore

\[
\sigma^2
\ge\sum_e a_e^2\operatorname{Var}(\sigma_{e_-}\sigma_{e_+})
\ge\operatorname{sech}^2(6\beta_c)\sum_e a_e^2,
\qquad
\frac{\beta_c\sigma}{\|a\|_\infty}
\ge\beta_c\operatorname{sech}(6\beta_c).
\tag{TV25}
\]

Consequently, for any sequence of nonnegative original finite bond profiles,

\[
\boxed{
\sup_R\frac{\rho_Rv_R}{\sigma_R^3}<\infty
\quad\Longrightarrow\quad
\exists q_*>0:\ 
\sup_R\sup_{|q|\le q_*}
E_\mu\exp\!\left(q\frac{T_{a_R}}{\sigma_R}\right)
\le e^{7/96}.}
\tag{TV26}
\]

This is a sufficient condition on explicitly defined original two- and four-spin data. It is stronger than a statement that a tilted variance stays bounded, because the latter would already encode the desired finite-source control.

The criterion can be weaker than requiring the actual variance to be comparable to the Gaussian proxy. Define

\[
r=\frac{v}{\sigma^2}\ge\frac12,
\qquad d_{\rm eff}=\frac{v}{\rho^2}\ge1.
\quad\text{Then}\quad
\omega_a=\frac{r^{3/2}}{\sqrt{d_{\rm eff}}}.
\tag{TV27}
\]

Thus a growing Gaussian effective rank can pay some variance cancellation. This is an algebraic sufficiency statement. No growth estimate for `d_eff`, or compensating estimate for `r`, is asserted for the original critical cube.

## 6. A more precise response criterion and a nonlinear extension

### 6.1. Coefficient control retains the original response geometry

The scalar estimate TV15 forgets most of `C_0`. For example, if baseline information gives constants `K>=1` and `r_0>0` with

\[
\nu_m\le K\sigma^2 r_0^m\quad(m\ge1),
\tag{TV28}
\]

then, for `0<=t<min((2rho)^(-1),(2r_0)^(-1))`,

\[
F(t)\le\frac{\sigma^2t^2}{2}
 +\frac{2K}{3}\frac{\sigma^2 r_0 t^3}{1-2r_0t}
\le\frac{K\sigma^2t^2}{2(1-2r_0t)}.
\tag{TV29}
\]

Here the first displayed bound is the more precise one. The coefficient hypothesis is a condition on weighted propagation of a known original four-spin response, equivalently on all the propagated deficits in TV13. It does not follow merely from the scalar cancellation `sigma^2=2v-D_E(0)`. In particular, `C_0` has zero diagonal and is generally not positive semidefinite, so replacing the coefficient sequence by `rho^m sigma^2` requires an additional argument.

For an explicit finite-dimensional sufficient bound, choose a vector `w>0`, and write

\[
a_w=w^{\mathsf T}Aw,
\qquad
\rho_w=\max_x\frac{(GAw)_x}{w_x},
\qquad
\kappa_w=\max_{x,y}\frac{C_0(x,y)}{w_xw_y},
\qquad
\chi_w=a_w\kappa_w.
\tag{TV30}
\]

These parameters are unchanged by multiplying `w` by a positive constant, except for the separately displayed `a_w` and `kappa_w`, whose product is invariant. Then

\[
C_0\le\kappa_w ww^{\mathsf T},
\qquad GA w\le\rho_w w,
\qquad
\sigma^2\le\chi_w,
\qquad \nu_m\le\chi_w\rho_w^m.
\tag{TV31}
\]

This can improve the amplitude `2v` in TV13. In the original connected model, taking `Lambda` to be the endpoints of the positive source edges makes `GA` strictly positive; a positive Perron vector then has `rho_w=rho`. The value of `chi_w/sigma^2` remains an actual four-spin-response question.

### 6.2. Constant-deficit nonlinear comparison

For a positive path CJN gives `D_t>=D_0`, hence
`G'_t<=2G_tAG_t-D_0`. Let `z` solve the scalar Riccati equation

\[
z'=\chi_w+4\rho_wz+2z^2,
\qquad z(0)=0.
\tag{TV32}
\]

As long as this solution is finite, the matrix
`G+(z/a_w)ww^T` is a supersolution of the preceding matrix inequality. To see this, use `C_0<=kappa_w ww^T` for the constant term, `GAw<=rho_w w` for both linear terms, and `ww^T A ww^T=a_w ww^T` for the quadratic term. Cooperative comparison proves

\[
G_t-G\le\frac{z(t)}{a_w}ww^{\mathsf T},
\qquad
F'(t)\le z(t),
\qquad
F(t)\le\int_0^t z(s)\,ds.
\tag{TV33}
\]

This comparison has no imposed Gaussian pole. An explicit guaranteed interval is obtained by setting

\[
\lambda_w=\max\{\rho_w,\sqrt{\chi_w}\},
\qquad
T_w=\frac{1}{6\lambda_w}
\log\left(1+\frac{6\lambda_w^2}{\chi_w}\right).
\tag{TV34}
\]

While `z<=lambda_w`, TV32 has `z'<=chi_w+6lambda_w z`. Scalar comparison and continuation therefore give

\[
\begin{split}
z(t)&\le\frac{\chi_w}{6\lambda_w}
 (e^{6\lambda_wt}-1)\le\lambda_w,\\
F(t)&\le\frac{\chi_w}{36\lambda_w^2}
 (e^{6\lambda_wt}-1-6\lambda_wt)\le\frac16,
\qquad 0\le t\le T_w.
\end{split}
\tag{TV35}
\]

When `chi_w << rho_w^2`, this lower bound on the paid source window has order
`rho_w^{-1} log(rho_w^2/chi_w)`; it can exceed the Gaussian comparison interval. This statement concerns the positive path. It is not a variance-normalization theorem without further bounds on these baseline response parameters.

The nonlinear bound can also retain the exact initial quadratic coefficient. With
`rho_E,w=(w^T A G A w)/a_w<=rho_w`, trace expansion in TV5 yields

\[
F(t)\le\frac{\sigma^2t^2}{2}
 +\int_0^t(t-s)\,[4\rho_{E,w}z(s)+2z(s)^2]\,ds.
\tag{TV36}
\]

This follows from the same comparison; it does not assume that the initial energy variance equals `chi_w`.

## 7. Signed thermal families, magnetic sources, and normalized laws

### 7.1. Signed spatial profiles

For a signed finite edge profile `b=b^+-b^-`, use `T_b=T_{b^+}-T_{b^-}`. Let `P_a(t)` denote any proved positive-source upper bound above, and let
`N_a(t)=sigma_a^2 t^2/2+(4/3)W_D,a(0)t^3` denote the negative-source bound TV21 on its ferromagnetic domain. Hölder gives, for `q>=0`,

\[
\log E e^{qT_b}
\le\frac12 P_{b^+}(2q)+\frac12 N_{b^-}(2q).
\tag{TV37}
\]

For negative `q`, interchange `b^+` and `b^-`. Each term has its own declared domain. In contrast to applying a zero-field inequality after a magnetic tilt, this argument evaluates every thermal expectation under the original zero-field law.

TV37 controls a signed profile through its positive and negative components. It does not identify `Var(T_b)` with their variance sum: the covariance between those components is nonnegative and is subtracted in `Var(T_b)`. A two-sided claim normalized by the variance of a signed profile needs its own comparison between those component scales and that variance.

### 7.2. A finite, fully signed parameter box

Let `a_1,...,a_m` be nonnegative original profiles, and put
`X_j=T_{a_j}/sigma_j`. Suppose TV26 holds with a common `q_*>0` for these finitely many profiles throughout the scale sequence under consideration. For

\[
S_\theta=\sum_{j=1}^m\theta_jX_j,
\qquad |\theta_j|\le\frac{q_*}{m},
\quad\text{one has}\quad
\log E e^{S_\theta}
\le\frac1m\sum_{j=1}^m\log E e^{m\theta_jX_j}
\le\frac7{96}.
\tag{TV38}
\]

All parameter signs are allowed. A fixed finite family of signed profiles can be split into positive and negative profiles before using this statement, with every resulting coefficient and normalization explicitly accounted for. The dimension `m` is fixed here; the radius is not asserted to be uniform in an increasing number of sources.

Let `M` be a centered normalized magnetic source with the established original DSS bound
`E exp(qM)<=exp(q^2 F_M^2/2)`. Shrink the thermal box to `|theta_j|<=q_*/(4m)`, leaving the factor four needed for the source ratio. Jensen and Hölder imply

\[
\begin{split}
E e^{M+S_\theta}&\ge1,\\
\mathcal A_{M+S_\theta}
&:=\frac{E e^{2(M+S_\theta)}}{(E e^{M+S_\theta})^2}
\le(Ee^{4M})^{1/2}(Ee^{4S_\theta})^{1/2}
\le\exp\left(4F_M^2+\frac7{192}\right).
\end{split}
\tag{TV39}
\]

Thus the natural normalized magnetic/thermal source law has a paid original-law Laplace ratio in this explicit conditional source box. No change of energy center is made after either source is applied.

### 7.3. Consequence for MT's exact energy marks

MT already keeps the complete directional internal and outgoing energy sums exactly. Its source-independent decoder has relative normalizer error at most `N epsilon` and both normalized joint KL errors at most `3 N epsilon` for every finite thermal parameter; its pure-thermal partition function is exact. Those statements need no modification here.

The role of TV39 is to enlarge the set of source parameters for which the **actual and approximate expected information and source-weighted probe bounds** are paid, conditional on the explicit response criterion. This application is restricted to thermal observables represented by MT's stored energy marks, for example blockwise constant directional bond coefficients. An arbitrary new spatial bond profile in TV1 need not be measurable in those marks; it requires a separately paid profile approximation or additional records. In particular, a change to actual-variance normalization does not automatically preserve MT's old smooth-profile freezing error. The AE/MT choice `K=L^4`, `epsilon=L^{-alpha}` still gives expected record information `O_alpha(log^2 L)` per block when `N epsilon` is bounded. The full correlated zero-source record prior remains the same, and its natural source reweighting remains the one specified in MT. These estimates do not produce a local action for that prior.

## 8. A source-specific covariance derivative

The same mechanism also applies to distinct nonnegative edge profiles. For symmetric edge matrices `A,B` associated with profiles `a,b`, set

\[
D_{ab}=-\sum_{e,f}a_e b_f U_4(e_-,e_+,f_-,f_+),
\qquad
\operatorname{Cov}(E_a,E_b)
=2\operatorname{Tr}(AGBG)-D_{ab}.
\tag{TV40}
\]

Along a third nonnegative direction `c`, write
`C_c(x,y)=Cov(sigma_x sigma_y,E_c)>=0`. CJN gives `partial_c D_ab>=0`, so

\[
\boxed{
\kappa(E_a,E_b,E_c)
\le2\operatorname{Tr}(A C_c B G+A G B C_c).}
\tag{TV41}
\]

For `a=b=c`, this is the upper half of TV19 at the original state. Its seed is an actual four-spin response. It does not replace that response by a two-point Gaussian expression unless an explicit further bound is supplied.

## 9. What this establishes for the original three-dimensional model

For a source supported in a cube of side `O(R)`, the existing original infrared estimates give

\[
\rho\le C\|a\|_\infty R^2,
\qquad
v\le C\|a\|_\infty^2R^4,
\qquad
\sigma^2\le2v.
\tag{TV42}
\]

Consequently TV22 always contains a fixed constant times
`(||a||_infty R^2)^{-1}`. This recovers MT's verified thermal window. It does not certify a larger power of `R`: from the available bounds, `(rho v)^{1/3}` can still be of order `||a||_infty R^2`.

For nonnegative profiles of order one on order `R^3` original edges, TV25 also gives `sigma^2>=cR^3`. This does not settle the ratio `rho v/sigma^3`. The cubic bound, propagated coefficients, and nonlinear response envelope specify three concrete quantities which can improve the source window if new original-model estimates become available:

1. the scalar ratio `rho v/sigma^3`;
2. the propagated actual response coefficients `nu_m`, or equivalently the propagated Ursell deficits `delta_m`;
3. the weighted matrix parameters `rho_w, chi_w` in TV30.

The first yields a two-sided actual-variance source theorem, the second retains more response geometry on the positive path, and the third can pass the Gaussian comparison pole. None is currently bounded in the required scale-uniform form for the critical cube. The result therefore advances the thermal source budget and isolates a precise original-model criterion; it does not establish a thermal critical exponent, a thermal RG eigenvalue, a nonzero limiting thermal variance, or the locality of the compressed code prior.

## Sources and dependency boundary

- Camia, Jiang and Newman, *Monotonicity of Ursell functions in the Ising model*, [arXiv:2207.12247v2](https://arxiv.org/pdf/2207.12247v2), Theorem 1 and equation (6); journal DOI [10.1007/s00220-023-04693-x](https://doi.org/10.1007/s00220-023-04693-x). These supply the zero-field signs and pair-coupling monotonicity in TV6, including repeated positions. The resolvent response comparison, contracted sixth-cumulant derivative, source radii and conditional compression consequences are derived above.
- This unit, `work/magnetothermal-emission-compression.md`, MT2--MT18 and MT52: matrix conventions, the original thermal determinant/cooling budgets, infrared estimates, original magnetic-source input and the actual variance deficit. Its exact energy-mark source construction is used without alteration.
- This unit, `work/analytic-emission-compression.md`, AE26--AE34: information costs once the actual normalized source Laplace ratio is bounded. No new claim about latent Wasserstein closeness or the locality of the global code prior is used.
