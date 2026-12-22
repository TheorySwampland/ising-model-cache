# Scalar improvements on actual tensor grids and uniform conformal annuli

Date: 2026-10-28 (America/Los_Angeles). Fifth exploration batch. Own-unit baseline: add195702d91f7dae77a9241d1560ee972a30d28; the later main at 15b515e7baef229dc48c925aa722bb5cb84227ca changed session 3 only. The session-9 ENTRY.md was reread in full. This is an author derivation and adoption of a primary infrared estimate, without an additional independent review.

**Sixth-batch continuation.** The [translation-contact calculation](translation-contact-transport.md)
places the inherited heatbath score on these same edge grids, pays its
entire-source collision correction, and writes the remaining raw-stress
divergence residual explicitly. Adding any scalar improvement constructed
here leaves that residual unchanged pointwise. The annulus bounds below
therefore do not repair the separate translation residual.

## 1. What is paid in this batch

A bounded fixed local even scalar can be inserted into an exact improvement tensor on the **actual vertex and plaquette grids** of the inherited raw tensor. Its divergence is exactly zero, and its trace is exactly minus the nearest-neighbor Laplacian of the same scalar. The construction uses edge-centered vector tests, so no common-site replacement of an offdiagonal tensor is made.

For the cube scalar isolated in the preceding batch, let $\mathcal J_{a,R}(v)$ be the resulting complete compact improvement pairing against the conformal strain of $\chi(\cdot/R)v$. If $v$ is a homogeneous conformal polynomial of degree $m\in\{0,1,2\}$, the new magnetic-response estimate is

$$
\boxed{
\sup_{\|z\|_1\le T}
\left|\partial_z^\alpha
\operatorname{Cov}\big(\mathcal J_{a,R}(v),e^{X_{a,z}}\big)\right|
\le C_{\alpha,T}\,b_a^2a^{-5}r_a^2 R^{m-2},
\qquad R\ge R_0,}
\tag{B5.1}
$$

where $X_{a,z}=\sum_jz_j\Phi_a(f_j)$, the $f_j$ are fixed Schwartz functions, and

$$
N_a=\lfloor a^{-1}\rfloor,\qquad
r_a=\frac{\chi_{N_a}}{N_a^2},\qquad
\chi_N=\sum_{|x|_\infty\le N}G(x).
\tag{B5.2}
$$

Only the original model is used. The estimate retains all external and constituent coincidences. The constant in (B5.1) is independent of the annulus radius and the mesh, on the declared M0 mesh set. The source-ball constant depends on its fixed M0 bound.

For SCT, $m=2$, so the radius cost disappears. M0 at the target normalization $b_a=c_\Phi a^{3-\Delta}$, $\Delta>1/2$, gives

$$
\boxed{
\sup_{R\ge R_0,\ \|z\|_1\le T}
\left|\partial_z^\alpha
\operatorname{Cov}\big(\mathcal J_{a,R}(K_p),e^{X_{a,z}}\big)\right|
\le C_{\alpha,T,p}M^2a^{2\Delta-1}\longrightarrow0.}
\tag{B5.3}
$$

Thus this particular improvement contribution is paid uniformly over expanding conformal annuli, without a pointwise critical exponent, intermediate-mesh M0, or an exchange of an uncontrolled shell limit. A bounded coefficient multiplying the improvement is allowed. The estimate does not control the original signed stress shell.

At exact variance normalization it instead gives an unconditional uniform bound $O(r_a)$. The condition $r_a\to0$ is not proved here.

## 2. A primary sliding-scale input and a spatial convolution gain

The new input is the sliding-scale infrared theorem of Aizenman--Duminil-Copin, Theorem 5.6, equation (5.24), stated for nearest-neighbor ferromagnetic models in $d>2$ and $\beta\le\beta_c$. At the fixed original $\beta_c$ it gives

$$
\frac{\chi_L}{L^2}\le C_{\rm sl}\frac{\chi_N}{N^2},
\qquad L\ge N\ge1.
\tag{B5.4}
$$

The same source's MMS comparison, Proposition 5.1/(5.4), gives
$G(y)\le\chi_L/|\Lambda_L|$ when $|y|_\infty\ge3L$ in dimension three.
Both statements, their dimension range, and the critical-temperature endpoint were read directly. The theorem is not being inferred from the paper's four-dimensional title.

Choose $L=\lfloor|y|_\infty/3\rfloor$ in this comparison and then use (B5.4). For $|y|_\infty\ge C N$,

$$
\boxed{G(y)\le C\,\frac{r_N}{1+|y|_\infty},
\qquad r_N=\chi_N/N^2.}
\tag{B5.5}
$$

Thus a deficit measured at one actual scale controls all farther distances, with the same constant.

A second consequence is a uniform translated-box row estimate:

$$
\sup_v\sum_{|y-v|_\infty\le N}G(y)\le C\chi_N.
\tag{B5.6}
$$

For $|v|_\infty\le C_0N$, use inclusion in a fixed larger centered cube and (B5.4). For farther $v$, every point of the translated cube is in the range of (B5.5); multiplying its point bound by the $O(N^3)$ sites proves (B5.6). Fixed multiples of $N$ in the box have the same property with an adjusted constant.

### A Schwartz convolution with decay in its physical center

For fixed Schwartz $f$, define the positive convolution

$$
A_{a,f}(x)=|b_a|\sum_yG(x-y)|f(ay)|.
$$

For $0<a\le a_0$,

$$
\boxed{
A_{a,f}(x)\le
C_f|b_a|a^{-2}r_a(1+|ax|_\infty)^{-1}.}
\tag{B5.7}
$$

Here $C_f$ is bounded by a finite weighted supremum seminorm of $f$; no derivative of $|f|$ is needed.

To prove (B5.7), first use (B5.6) on physical unit cubes to get the uniform bound $C_f|b_a|\chi_{N_a}$. For $s=|ax|_\infty\ge s_0$, split the sum into $|ay|_\infty\le s/2$ and its complement. In the first part, (B5.5) bounds $G(x-y)$ by $Car_a/s$, while $\sum_y|f(ay)|\le C_fa^{-3}$. In the second part, apply (B5.6) on each physical unit cube. The sum of the corresponding Schwartz suprema outside radius $s/2$ is at most $C_f/s$. Since $\chi_{N_a}\asymp a^{-2}r_a$, this proves (B5.7).

The second part is essential for noncompact sources: spins whose labels meet the outer annulus are included there. No support separation is assumed for Schwartz sources.

Under M0, the inherited same-mesh row bound yields

$$
r_a\le C_\rho M\frac{a^5}{b_a^2}.
\tag{B5.8}
$$

It follows that

$$
b_a^2a^{-5}r_a^2\le CM r_a
\le CM^2a^5/b_a^2.
\tag{B5.9}
$$

All uses of M0 occur at mesh $a$. Equation (B5.4) is an original-model correlation theorem, not an M0 assumption at another mesh.

## 3. A scalar improvement with the correct staggering

Keep the fully cubic cube scalar from B4.20:

$$
E^\square_x
=\frac16\sum_{i=1}^3\{E_i(x)+E_i(x+e_i)\},
\qquad
E_i(x)=\frac12\{
\sigma_x\sigma_{x+e_j+e_k}
+\sigma_{x+e_j}\sigma_{x+e_k}\},
\tag{B5.10}
$$

where $\{i,j,k\}=\{1,2,3\}$. Its center is $a(x+u/2)$, $u=(1,1,1)$, and its common mean is $m_{\rm d}$.

Average the eight surrounding cubes to form a vertex-centered scalar:

$$
F_x^{\rm v}
=\frac18\sum_{\varepsilon\in\{0,1\}^3}
(E^\square_{x-\varepsilon}-m_{\rm d}),
\qquad
L_a(ax)=a^{-1}F_x^{\rm v}.
\tag{B5.11}
$$

This is a fixed bounded local even record before the explicit $a^{-1}$ density factor. The factor is chosen so that
$a^3\sum_xL_a(ax)h(ax)=a^2\sum_xF_x^{\rm v}h(ax)$, the scalar normalization already used in the curvature theorem.

Use the forward and backward physical differences $\delta_i^+,\delta_i^-$ on their natural staggered grids. In particular,

$$
\delta_i^+\delta_i^-L_a(ax)
=\frac{L_a(a(x+e_i))-2L_a(ax)+L_a(a(x-e_i))}{a^2},
\qquad
\Delta_a^{\rm nn}=\sum_i\delta_i^-\delta_i^+.
$$

The diagonal components live at vertices and the offdiagonal components at actual plaquette centers:

$$
\begin{aligned}
I_{ii}^a(ax)
&=\frac12(\delta_i^-\delta_i^+-\Delta_a^{\rm nn})L_a(ax),\\
I_{ij}^a\!\left(a(x+\tfrac12(e_i+e_j))\right)
&=\frac{
L_a(a(x+e_i+e_j))-L_a(a(x+e_i))
-L_a(a(x+e_j))+L_a(ax)}{2a^2},
\quad i<j.
\end{aligned}
\tag{B5.12}
$$

Set $I_{ji}=I_{ij}$. These are exactly the vertex/plaquette locations used by the inherited raw $Q^0$. This constructs a grid-compatible improvement; it does not identify its coefficient in that tensor.

### Exact conservation, trace and test contraction

A vector component $v_j$ is sampled on its $j$-edge centers. Define

$$
(\operatorname{div}_a I)_j
=\delta_j^+I_{jj}+\sum_{i\ne j}\delta_i^-I_{ij}
\quad\hbox{on $j$-edge centers},
\qquad
\operatorname{div}_av=\sum_j\delta_j^-v_j
\quad\hbox{on vertices}.
$$

Let $\mathcal C_a(v)_{ii}=\delta_i^-v_i-\operatorname{div}_av/3$ on vertices and
$\mathcal C_a(v)_{ij}=(\delta_i^+v_j+\delta_j^+v_i)/2$ on plaquette centers.
The tensor contraction includes each offdiagonal component twice and uses its own actual grid.

Commutation of the differences gives, exactly,

$$
\boxed{\operatorname{div}_aI^a=0,\qquad
\operatorname{tr}I^a=-\Delta_a^{\rm nn}L_a.}
\tag{B5.13}
$$

Finite summation by parts on those grids proves, for compactly supported edge-vector tests,

$$
\boxed{
\langle I^a,\mathcal C_a(v)\rangle_a
=\frac{a^3}{3}\sum_x
(\Delta_a^{\rm nn}L_a)(ax)\operatorname{div}_av(ax)
=a^3\sum_xL_a(ax)q_a[v](ax),}
\tag{B5.14}
$$

where

$$
q_a[v]=\frac13\Delta_a^{\rm nn}\operatorname{div}_av.
\tag{B5.15}
$$

For example, the divergence calculation in component $j$ is
$\frac12\delta_j^+(\delta_j^-\delta_j^+-\Delta_a^{\rm nn})L
+\frac12\sum_{i\ne j}\delta_i^-\delta_i^+\delta_j^+L=0$.
The first, symmetric-gradient part of the contraction in (B5.14) is therefore zero; the subtracted trace gives the displayed plus sign.

The trace shift and the compact shell pairing are linked:

$$
\langle I^a,\mathcal C_a(v)\rangle_a
+\left\langle\operatorname{tr}I^a,
             \tfrac13\operatorname{div}_av\right\rangle_a=0.
\tag{B5.16}
$$

Thus adding this improvement changes the trace by
$-\Delta_a^{\rm nn}L_a$ while preserving the divergence. It cannot erase a Ward defect by discarding that linked trace term. The mixed scalar profile and its Laplacian need not have compact support.

### Exact return to the cube centers

For a vertex test $h$, reindex only the integer cube anchors in (B5.11):

$$
a^3\sum_xL_a(ax)h(ax)
=\mathcal E_a^\square(\mathcal A_ah),
\quad
(\mathcal A_ah)\!\left(a(x+\tfrac12u)\right)
=\frac18\sum_{\varepsilon\in\{0,1\}^3}h(a(x+\varepsilon)).
\tag{B5.17}
$$

This is the exact eight-vertex average around each actual cube. It avoids an identification of the cube grid with the vertex grid.

## 4. Complete conformal cutoff and its scalar kernel

Let $\chi$ be a fixed smooth radial cutoff, equal to one on the unit ball and zero outside radius two. For a homogeneous conformal vector polynomial $v$ of degree $m\le2$, sample

$$
v_R(z)=\chi(z/R)v(z)
$$

on the actual edge grids. Translations have $m=0$, rotations and dilation $m=1$, and $K_p(z)=2(p\cdot z)z-|z|^2p$ has $m=2$.

A shifted-origin or recentered conformal polynomial is the sum of its degree-zero, degree-one and degree-two pieces. All formulas below apply term by term, retaining their coefficients; in particular the translation and linear pieces of a recentered SCT are not discarded.

Centered differences between the appropriate edge endpoints differentiate quadratic polynomials exactly. Consequently the untruncated conformal polynomial satisfies $\mathcal C_a(v)=0$, and $\operatorname{div}_av=\operatorname{div}v$ is affine or constant. Define the complete compact improvement observable

$$
\mathcal J_{a,R}(v)
:=\langle I^a,\mathcal C_a(v_R)\rangle_a
=\mathcal E_a^\square(q^\square_{a,R}),
\qquad
q^\square_{a,R}=\mathcal A_a q_a[v_R].
\tag{B5.18}
$$

For $R\ge R_0\ge1$ and $a\le a_0$, the finite stencil and ordinary derivative bounds give

$$
\begin{aligned}
\operatorname{supp}q^\square_{a,R}
&\subset\{R-3a\le |z|\le2R+3a\},\\
\|q^\square_{a,R}\|_\infty
&\le C_v R^{m-3},\\
a^2\sum_{\text{cube centers}}|q^\square_{a,R}|
&\le C_v a^{-1}R^m.
\end{aligned}
\tag{B5.19}
$$

The scalar kernel includes both terms in
$\operatorname{div}(\chi_Rv)=\chi_R\operatorname{div}v+
v\cdot\nabla\chi_R$. No cutoff term is omitted.

For SCT centered at zero, $v_R$ is even and the scalar kernel is exactly odd under cube-center inversion $z\mapsto-z$. Thus it sees only the odd part of a mixed scalar profile. The quantitative estimate below does not require that profile to have extra odd-part decay.

For comparison with the continuum compact test, put
$\omega_R=\operatorname{div}v_R/3$. The difference formulas and the symmetric average in (B5.17) give

$$
\|q^\square_{a,R}-\Delta\omega_R\|_\infty
\le C_v a^2R^{m-5}.
\tag{B5.20}
$$

Both tests have support in the same fixed-width enlarged annulus. The original pair covariance bound then gives

$$
\boxed{\|\mathcal E_a^\square
(q^\square_{a,R}-\Delta\omega_R)\|_2
\le C_v a^2R^{m-3}.}
\tag{B5.21}
$$

In particular the SCT discretization and cube/vertex averaging error is $O_{L^2}(a^2/R)$, uniformly in large $R$. This is a paid comparison after the exact staggered identity, not a replacement of that identity.

## 5. Uniform magnetic shell responses

The committed coefficientwise thermal-envelope theorem EC21 says that for a fixed local even record $F$, a signed spatial sum $U=\sum_xu_xF_x$, and $X_{a,z}=\sum_jz_j\Phi_a(f_j)$,

$$
|\operatorname{Cov}(U,e^{X_{a,z}})|
\le Z(W_z)\sum_e v_e(U)
\left(\sum_yG(y-e^-)W_z(y)\right)
\left(\sum_tG(t-e^+)W_z(t)\right),
\tag{B5.22}
$$

where $W_z(y)=|b_a|\sum_j|z_j||f_j(ay)|$, and the nonnegative edge budget of each translated $F$ has fixed support and total mass $N(F)$. This is an original-measure estimate; no signed magnetic law is ordered.

Apply it to (B5.18), or equivalently to its vertex form, with coefficients $a^2q^\square_{a,R}$. All envelope edges lie within a fixed lattice distance of the annulus. Equation (B5.7) bounds each leg there by

$$
C_f T |b_a|a^{-2}r_a/R,
$$

while M0 gives $Z(W_z)\le e^{CMT^2}$. The total edge budget is bounded by $C N(F)a^{-1}R^m$ from (B5.19). Thus

$$
\boxed{
\sup_{\|z\|_1\le T}
|\operatorname{Cov}(\mathcal J_{a,R}(v),e^{X_{a,z}})|
\le C_v N(F)T^2e^{CMT^2}
b_a^2a^{-5}r_a^2 R^{m-2}.}
\tag{B5.23}
$$

For the cube average $N(F)$ is a fixed model-dependent constant. The same estimate holds for any specified fixed local even scalar with a finite EC14 budget, placed on vertices directly or through a fixed average.

The covariance numerator is entire at each fixed mesh and radius. Cauchy's formula on a slightly larger fixed source ball proves (B5.1) for every fixed multi-index $\alpha$, with constants independent of $R$. At $z=0$, these are all fixed polynomial magnetic responses. Every repeated label was already retained in the coefficientwise theorem.

For the error in (B5.20), the same proof gives an additional factor $(a/R)^2$ relative to (B5.23). Thus all these continuum-kernel comparisons are also uniform in radius in the stated magnetic-response topology.

### Normalization and order of limits

Using (B5.9), for SCT the bound is at most $C_{\alpha,T}M r_a$ and at most $C_{\alpha,T}M^2a^5/b_a^2$. Under the target power and M0 this proves (B5.3) on precisely the specified mesh set. It allows arbitrary choices $R=R(a)\ge R_0$, even when the radius grows too fast for the separate $L^2$ comparison below. It also pays the contribution in the usual order $\lim_{R\to\infty}\limsup_{a\downarrow0}$.

At exact positive-bump variance normalization, overlap counting and (B5.4) give $V_{1/a}\asymp a^{-5}r_a$. Hence (B5.23) is $O(r_a)$ for SCT, uniformly in radius, and is bounded unconditionally by the actual infrared theorem. No vanishing is asserted unless $r_a\to0$.

As a consequence of (B5.4), a subsequence with $r_{N_k}\to0$ would already imply $r_N\to0$ on all larger real scales: fix one sufficiently small $r_{N_k}$ and apply (B5.4) to every $N\ge N_k$. Otherwise $r_N$ has a positive eventual lower bound. This is a consequence of the primary sliding estimate, not a proved choice of branch for critical three-dimensional Ising.

A coefficient $\gamma_a$ multiplying the improvement is allowed whenever the right side of (B5.23), multiplied by $|\gamma_a|$, tends to zero. At target power, the explicit sufficient condition is
$|\gamma_a|a^{2\Delta-1}\to0$ for uniformly bounded M0. No uniformity over unbounded local support or diverging reconstruction budgets is assumed.

## 6. A complementary budget for the entire random shell

The magnetic estimate can be stronger than a whole-observable norm bound. For a separate $L^2$ statement, use the previous covariance bound
$C_\square(x)\le C\sum_{\delta}G(x+\delta)^2$.

Combining (B5.5) with the elementary bubble split gives, for $L\ge C N$,

$$
B_L:=\sum_{|x|_\infty\le L}G(x)^2
\le C\{N\sqrt{r_N}+Lr_N^2\}.
\tag{B5.24}
$$

Indeed the inner bubble $B_{CN}$ is at most
$C\sqrt{\chi_{CN}}\le CN\sqrt{r_N}$, using the already proved infrared optimization and (B5.4). Outside $CN$, square (B5.5) and sum $|x|^{-2}$ in dimension three. No M0 information is requested at that optimizing radius.

The exact covariance sum with (B5.19) then proves

$$
\boxed{
\|\mathcal J_{a,R}(v)\|_2^2
\le C_v\left[
R^{2m-3}\sqrt{r_a}+R^{2m-2}r_a^2
\right].}
\tag{B5.25}
$$

For SCT,

$$
\boxed{\|\mathcal J_{a,R}(K_p)\|_2^2
\le C_p(R\sqrt{r_a}+R^2r_a^2).}
\tag{B5.26}
$$

An observable-specific refinement replaces the first $\sqrt{r_a}$ by
$s_a=N_a^{-1}\chi_\square(CN_a)$, with an adjusted fixed $C$, because the inner covariance sum can be kept as the actual scalar susceptibility. The outer term remains controlled by $r_a^2$.

Thus $R(a)\sqrt{r_a}\to0$ suffices for the whole SCT improvement shell to vanish in $L^2$. Under target-power M0, write $\epsilon=2\Delta-1>0$; the explicit choice

$$
R(a)=a^{-\gamma},
\qquad 0<\gamma<\epsilon/2=\Delta-\tfrac12
\tag{B5.27}
$$

is admissible. The source-response theorem (B5.23) has no such radius restriction.

### Interface with the retained curvature, without redoing shear estimates

Apply the established B4 reduction to the scalar test $\omega_R$, retaining its radius-dependent derivative norms. Its shear and orientation-difference cost is
$Ca^{1/2}R^{m-3/2}$; the paid center changes cost $CaR^{m-2}$. With (B5.21),

$$
\boxed{
\left\|\mathcal K_a(\omega_R)
+\frac16\mathcal J_{a,R}(v)\right\|_2
\le C_v\left[
a^{1/2}R^{m-3/2}
+aR^{m-2}
+a^2R^{m-3}
\right].}
\tag{B5.28}
$$

No unchanged shear proof is repeated. For SCT the right side is
$C_p(\sqrt{aR}+a+a^2/R)$. Thus a whole-observable identification of the curvature with this improvement additionally requires $aR\to0$. The explicit window (B5.27) satisfies that requirement in the target range $\Delta<1$.

The underlying opposite-diagonal Taylor remainder has norm
$O(a^2R^{m-3})$, so it is also paid in this window. Every comparison uses the original plaquette or cube centers; an arbitrary half-grid reindexing is never made.

## 7. What this supplies to a Ward construction

The staggered construction pays a previous geometric gap for this explicit scalar: its improvement lives on the raw tensor's actual grids and has an exact conservation/trace identity. Its full compact conformal contraction, including both cutoff terms, is uniformly small in all fixed magnetic response derivatives under the target normalization and M0.

Therefore a bounded-range, bounded-budget local even improvement with the natural scalar density $a^{-1}F$ cannot supply an order-one SCT Ward response in that regime. If introduced as a counterterm, it must carry its linked trace shift; (B5.16) remains exact before taking any limit.

This is not a bound for the original signed stress flux. The new scalar estimates do not construct stress, calibrate a Ward coefficient, match the even cube scalar to an energy operator, establish the missing spin M0 premise at a fixed power, or prove an infrared deficit at variance normalization. Growing-range scalar fields, unbounded reconstruction budgets, and coefficients beyond the displayed rate require their own estimates.

The relevant order of limits is retained. Equation (B5.23) supplies a uniform annulus bound for the improvement contribution. Equation (B5.28) supplies only the stated joint-radius window for a whole-observable identification with retained curvature. Neither is silently substituted for the remaining original-stress annulus criterion.

## Source record

* [Aizenman--Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6/(5.24)](https://arxiv.org/html/1912.07973v4#S5.E24) and [Proposition 5.1/(5.4)](https://arxiv.org/html/1912.07973v4#S5.E4): primary sliding-scale infrared and MMS inputs read directly in this batch, including their $d>2$ range and the critical endpoint.
* [Even-core thermal envelope at own-unit baseline](https://github.com/TheorySwampland/ising-model-cache/blob/add195702d91f7dae77a9241d1560ee972a30d28/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/even-core-thermal-envelope.md), EC14--EC25 and EC29--EC32: fixed local-even budgets, the actual two-leg magnetic envelope, repeated-label convention, same-mesh M0, and the elementary bubble optimization. Read in full.
* [Curvature scalar reduction at the same baseline](https://github.com/TheorySwampland/ising-model-cache/blob/add195702d91f7dae77a9241d1560ee972a30d28/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/curvature-scalar-reduction.md): the actual cube scalar, paid fixed-profile center changes, and unchanged signed variance inputs used with explicit expanding-profile norms in (B5.28).
* [Scalar improvement flux at the same baseline](https://github.com/TheorySwampland/ising-model-cache/blob/add195702d91f7dae77a9241d1560ee972a30d28/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/scalar-improvement-flux.md): the linked contact/charge convention and the earlier common-site identity. The staggered construction here replaces that grid convention for this explicit cube-derived scalar; it does not promote the older formal identity to a stress matching theorem.
* [Scalar center curvature at the same baseline](https://github.com/TheorySwampland/ising-model-cache/blob/add195702d91f7dae77a9241d1560ee972a30d28/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/scalar-center-curvature.md), B3.24--B3.29: exact opposite-diagonal pairing and raw plaquette center conventions.

The new statements are the actual-grid improvement, the decaying same-scale Schwartz convolution, the radius-uniform all-magnetic-response estimate, and the explicit growing-annulus random-variable budgets. The primary sliding theorem, thermal domination, and signed shear bounds are adopted inputs.

