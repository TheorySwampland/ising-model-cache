# Translation contact transport with an explicit centered bond correction

Date: 2026-10-28 (America/Los_Angeles). Sixth exploration batch at main c2dee357a8aec69ab20467a588e44bd14622b964. The session-9 ENTRY.md was reread in full. This is an author derivation and source adoption, without an additional independent review.

**Seventh-batch continuation.** [Stress contact projection](stress-contact-projection.md)
replaces the actual tensor's pairs by products of conditional means, with a
specified finite trace contact. It also extracts the original residual's
degree-five conditional contact: its variance is of order $a^{-5}$ while
its magnetic response is $O(a^{41/6})$. Subtracting it gives the projected
Ward interface SP33. The remaining signed residual is still unestimated;
the exact scalar-improvement invariance below remains unchanged.

## 1. Advance over the inherited translation score

The proposed local heat-bath translation score is already present in the frozen Ward bridge. Its finite-range divergence obstruction is also already proved there. The inherited characteristic-Ward supplement further controls its characteristic-source action with an $O(a)$ error along an existing spin tangent. None of those identities is claimed as new here.

The new quantitative consequence uses the committed coefficientwise thermal envelope. For arbitrary overlapping Schwartz magnetic sources and the same-mesh M0 premise:

* The exact entire-source collision correction is a **centered nearest-neighbor bond insertion with a discrete derivative on its coefficient**.
* Its magnetic response is $O(M^2a^3)$, uniformly on every fixed complex source ball and with every fixed source derivative.
* The nonlinear source-transport remainder is $O(Mb_a^2)$.
* Thus the score agrees with the discrete transported magnetic source up to $O(a^3)$ at actual variance normalization, on every sufficiently small real mesh. Replacing the central difference by the continuum derivative costs $O(a^2)$.
* For two spin fields, the collision correction vanishes **exactly**, including overlapping or identical tests.

An actual-grid residual identity then couples this source action to the specified raw tensor on its vertex/plaquette grids. That residual remains unestimated. The previous batch's staggered scalar improvements leave it unchanged pointwise.

## 2. Fixed objects and the inherited exact score

The measure is the prescribed zero-field, nearest-neighbor, critical infinite-volume free Ising state. Put

$$
m_x=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),
\qquad q_x=1-m_x^2,
\qquad q_x\ge\operatorname{sech}^2(6\beta_c)>0.
$$

For a real compact smooth vector field $v$ define

$$
P_j(x)=\frac{\sigma_x-m_x}{q_x}
       \frac{\sigma_{x+e_j}-\sigma_{x-e_j}}2,
\qquad
\mathcal P_a(v)=\frac1a\sum_{x,j}v_j(ax)P_j(x).
\tag{B6.1}
$$

The local record $P_j$ is bounded and even under global spin flip. It is conditionally centered at $x$. For any function independent of $\sigma_x$ multiplying the score, the exact DLR identity is

$$
\mu\!\left[\frac{\sigma_x-m_x}{q_x}V_xF\right]
=\mu[V_x\partial_xF],
\qquad
\partial_xF=\frac{F(\sigma_x=1)-F(\sigma_x=-1)}2.
\tag{B6.2}
$$

This is inherited Ward-bridge (3.2)--(3.3). In particular $\mu\mathcal P_a(v)=0$.

Write

$$
\Phi_a(f)=b_a\sum_x f(ax)\sigma_x,\qquad
h_z=\sum_{\ell=1}^nz_\ell f_\ell,\qquad
X_{a,z}=\Phi_a(h_z),
\tag{B6.3}
$$

where $f_\ell$ are fixed Schwartz functions and $b_a>0$. Assume M0, $\mu[\Phi_a(\rho)^2]\le M$, on the stated mesh set. Its inherited translated-box and exponential bounds are used below. No spin scaling-limit existence is needed.

Let

$$
D_{j,a}g(y)=\frac{g(y+ae_j)-g(y-ae_j)}{2a},
\qquad
\delta_{j,a}^+g(y)=\frac{g(y+ae_j)-g(y)}a.
\tag{B6.4}
$$

These act on sampled deterministic functions. Set
$B_j(x)=\sigma_x\sigma_{x+e_j}$ and $g_j=\mu B_j(x)$; the latter is independent of $x$.

## 3. Exact entire-source identity and its vacuum cancellation

For complex $t_x=b_ah_z(ax)$ the Boolean derivative is exactly

$$
\partial_xe^{X_{a,z}}
=e^{X_{a,z}}\{\sinh t_x\cosh t_x-\sigma_x\sinh^2t_x\}.
\tag{B6.5}
$$

Define

$$
p(t)=\sinh t\cosh t,\qquad r(t)=\sinh^2t,
$$

and the sampled transported test

$$
G_{a,z}^v
=\sum_jD_{j,a}\left[
v_j\,\frac{p(b_ah_z)}{b_a}\right].
\tag{B6.6}
$$

Also define the explicitly source-dependent centered bond insertion

$$
\mathcal B_{a,z}(v)
=\frac12\sum_{x,j}
\delta_{j,a}^+\!\left[v_jr(b_ah_z)\right](ax)
\{B_j(x)-g_j\}.
\tag{B6.7}
$$

Then

$$
\boxed{
\mu[\mathcal P_a(v)e^{X_{a,z}}]
=-\mu[\Phi_a(G_{a,z}^v)e^{X_{a,z}}]
+\mu[\mathcal B_{a,z}(v)e^{X_{a,z}}].}
\tag{B6.8}
$$

**Derivation.** Substitute (B6.5) into (B6.2). Central summation by parts gives the first term. For the second term, the exact unordered-bond reindexing is

$$
\frac1{2a}\sum_xc_x\sigma_x
  (\sigma_{x+e_j}-\sigma_{x-e_j})
=-\frac12\sum_x\delta_{j,a}^+c_x\,B_j(x).
\tag{B6.9}
$$

The minus sign in front of $\sigma_xr(t_x)$ in (B6.5) therefore produces the plus sign in (B6.7). Finally

$$
\sum_x\delta_{j,a}^+[v_jr(b_ah_z)](ax)=0
\tag{B6.10}
$$

because the coefficient is compactly supported. Translation invariance makes its pairing with $g_j$ vanish exactly, separately for each direction. This proves (B6.8).

The score remains source independent. The correction $\mathcal B_{a,z}(v)$ is nonlinear in $z$; it is an insertion identity, not a newly constructed source-independent stress counterterm. All repeated labels and self-collisions are encoded by (B6.5), rather than discarded.

## 4. A thermal estimate improves the transport error

For $\|z\|_1\le T$ and sufficiently small meshes, the coefficient sum in (B6.7) satisfies

$$
\sum_{x,j}\left|
\delta_{j,a}^+[v_jr(b_ah_z)](ax)\right|
\le C_{v,f}b_a^2T^2a^{-3}.
\tag{B6.11}
$$

The committed thermal envelope EC21 bounds a signed bond insertion by the product of two original spin convolutions. M0 bounds each convolution by $CMTa^3/b_a$, and the magnetic partition factor by $e^{CMT^2}$. Since the insertion is exactly centered,

$$
\boxed{
\sup_{\|z\|_1\le T}
|\mu[\mathcal B_{a,z}(v)e^{X_{a,z}}]|
\le C_{v,f}M^2T^4e^{CMT^2}a^3.}
\tag{B6.12}
$$

The coefficientwise comparison handles complex coefficients by absolute values. Its repeated-label convention includes overlaps with the bond endpoints. The bound does not use a false signed Wick inequality.

The remaining nonlinear source error is also paid using M0. On bounded complex source balls,

$$
\frac{p(b_ah_z)}{b_a}=h_z+O_{\mathcal S}(b_a^2T^3)
\tag{B6.13}
$$

after multiplication by the fixed compact $v$ and its fixed derivatives. For any compact smooth test $k$, the positive-field GHS envelope gives

$$
|\mu[\Phi_a(k)e^{\Phi_a(h_z)}]|
\le CMe^{CMT^2}\,p(k)\,T,
\tag{B6.14}
$$

where $p$ is a fixed Schwartz seminorm for the source families in question. Indeed, expand absolute coefficients and bound the magnetization under the nonnegative source $|b_a|\sum|z_\ell||f_\ell|$ by its zero-field convolution; translated-box comparison then bounds the resulting mixed spin covariance.

Combining (B6.8)--(B6.14) gives the quantitative discrete transport theorem

$$
\boxed{
\begin{aligned}
\sup_{\|z\|_1\le T}
\bigg|
\mu[\mathcal P_a(v)e^{X_{a,z}}]
+\mu\!\left[
\Phi_a\!\left(\sum_jD_{j,a}(v_jh_z)\right)e^{X_{a,z}}
\right]
\bigg|
\le C T^4e^{CMT^2}(Mb_a^2+M^2a^3).
\end{aligned}}
\tag{B6.15}
$$

Replacing the central difference by the continuum derivative adds at most
$CMa^2T^2e^{CMT^2}$:

$$
\boxed{
\begin{aligned}
\sup_{\|z\|_1\le T}
\left|
\mu[\mathcal P_a(v)e^{X_{a,z}}]
+\mu[\Phi_a(\operatorname{div}(vh_z))e^{X_{a,z}}]
\right|
\le Ce^{CMT^2}
\{Ma^2T^2+(Mb_a^2+M^2a^3)T^4\}.
\end{aligned}}
\tag{B6.16}
$$

All quantities are entire in the finitely many $z_\ell$. Cauchy's formula on a slightly larger fixed source ball gives the same mesh rates for every fixed source derivative, including every fixed overlapping polynomial cylinder.

The original critical lower bound $G(x)\ge c(1+|x|)^{-2}$ implies
$b_a^2\le C_\rho Ma^4$ from M0, as already used in the inherited characteristic-Ward supplement. Hence at fixed bounded $M$ the error in (B6.15) is $O(a^3)$ and that in (B6.16) is $O(a^2)$. At exact positive-bump variance normalization $M=1$, these are unconditional on all small real meshes. A fixed pure-power normalizer uses the same implication if M0 is supplied.

This improves an insertion estimate, not the norm of the large raw score $\mathcal P_a(v)$.

### Uniformity for cut off conformal polynomials

Let $v$ be a fixed polynomial vector field of degree at most two and
$v_R(y)=\chi(y/R)v(y)$, with one fixed smooth compact cutoff equal to
one near zero. The bounds (B6.11)--(B6.16) are uniform over $R\ge1$.
Indeed they use only Schwartz seminorms of $v_Rh_z$,
$v_Rh_z^2$, and their fixed derivatives. Those seminorms are uniform
because $h_z$ is Schwartz, while derivatives of the cutoff carry
nonpositive powers of $R$. The sampled coefficient sum in (B6.11)
is bounded by a weighted Schwartz sum, independently of the growing
support of $v_R$.

More precisely, for $S\ge R\ge1$, the same seminorms with
$v_R-v_S$ gain $C_NR^{-N}$ for every fixed $N$. The exact source
identity (B6.8) consequently gives

$$
\sup_{\|z\|_1\le T}
\left|\partial_z^\alpha\mu\!\left[
\{\mathcal P_a(v_R)-\mathcal P_a(v_S)\}e^{X_{a,z}}\right]\right|
\le C_{N,\alpha,T}R^{-N},
\tag{B6.16a}
$$

uniformly on the M0 mesh set. Thus these mixed insertion responses
have a cutoff limit, and the $O(a^2)$ continuum source-transport
estimate is uniform for every radius schedule $R(a)\ge1$. This is
an insertion statement. It does not define the unsmeared random
sum $\mathcal P_a(v)$, bound the raw stress on growing annuli, or
insert a conformal primary weight into the translation generator.

## 5. Two fields are exact; four fields expose the first correction

### 5.1 No two-field collision remainder

The right side error of (B6.15) starts at fourth order in $z$. Equivalently, direct differentiation of (B6.8) gives

$$
\boxed{
\begin{aligned}
\mu[\mathcal P_a(v)\Phi_a(f)\Phi_a(g)]
={}&-\mu\!\left[
\Phi_a\!\left(\sum_jD_{j,a}(v_jf)\right)\Phi_a(g)\right]\\
&-\mu\!\left[
\Phi_a(f)\Phi_a\!\left(\sum_jD_{j,a}(v_jg)\right)\right].
\end{aligned}}
\tag{B6.17}
$$

This is exact at each mesh for arbitrary Schwartz $f,g$, including $f=g$ and overlapping supports. The Boolean derivative initially produces a repeated-site term. After (B6.9) it is proportional to
$\sum_x\delta_{j,a}^+(v_jfg)(ax)g_j$, which is exactly zero. Thus the cancellation uses translation invariance of the bond mean, not a neglect of collisions.

### 5.2 The exact four-field correction

For four labelled tests, abbreviate
$\mathscr D_a(v,h)=\sum_jD_{j,a}(v_jh)$.
Differentiating four times in (B6.8), using
$p(t)=t+\frac23t^3+O(t^5)$ and
$r(t)=t^2+\frac13t^4+O(t^6)$, yields

$$
\begin{aligned}
&\mu\!\left[\mathcal P_a(v)\prod_{\ell=1}^4\Phi_a(f_\ell)\right]
+\sum_{\ell=1}^4
\mu\!\left[\Phi_a(\mathscr D_a(v,f_\ell))
             \prod_{s\ne\ell}\Phi_a(f_s)\right]\\
={}&-4b_a^2\sum_{\ell=1}^4
\mu\!\left[
\Phi_a\!\left(\mathscr D_a
       \left(v,\prod_{s\ne\ell}f_s\right)\right)
\Phi_a(f_\ell)\right]\\
&+b_a^2\sum_{1\le r<s\le4}\sum_{x,j}
\delta_{j,a}^+(v_jf_rf_s)(ax)\,
\operatorname{Cov}\!\left(
B_j(x),\prod_{\ell\notin\{r,s\}}\Phi_a(f_\ell)\right).
\end{aligned}
\tag{B6.18}
$$

No omitted term remains at degree four. The numerical factor $4$ is $(2/3)\cdot3!$; the bond coefficient is $(1/2)\cdot2!$. Labelled sums keep their multiplicities when tests coincide. The two terms are respectively bounded by $CMb_a^2$ and $CM^2a^3$.

This identifies precisely the first contact correction: a transported cubic test plus a signed centered thermal response. It is not an unexplained error with an unspecified local operator.

## 6. The actual stress grids and the unestimated divergence residual

Use the inherited raw tensor, writing physical positions explicitly:

$$
Q^0_{ii}(ax)=\frac{\beta_c}{2}
(1-\sigma_{x-e_i}\sigma_{x+e_i}),
\qquad
Q^0_{ij}\!\left(a(x+\tfrac12(e_i+e_j))\right)
=\frac{\beta_c}{2}
(\sigma_{x+e_i}\sigma_{x+e_j}
-\sigma_x\sigma_{x+e_i+e_j}).
\tag{B6.19}
$$

Vector tests are sampled on $j$-edge centers. Put

$$
P_j^{\rm e}\!\left(x+\tfrac12e_j\right)
=\frac12(P_j(x)+P_j(x+e_j)),
\qquad
\mathcal P_a^{\rm e}(v)
=\frac1a\sum_{x,j}v_j(a(x+e_j/2))
P_j^{\rm e}(x+e_j/2).
\tag{B6.20}
$$

The exact vertex test produced by reindexing is

$$
\bar v_{j,a}(ax)
=\frac12\{v_j(a(x+e_j/2))+v_j(a(x-e_j/2))\},
\qquad
\mathcal P_a^{\rm e}(v)=\mathcal P_a(\bar v_a).
\tag{B6.21}
$$

For sampled smooth $v$, $\bar v_a-v=O_{\mathcal S}(a^2)$ on a fixed compact collar. Thus (B6.16) remains valid for this edge score with the same $O(a^2)$ rate. The exact two-field identity uses $\bar v_a$ in (B6.17).

Let the actual staggered divergence be

$$
(\operatorname{div}_aQ^0)_j
=\delta_j^+Q^0_{jj}+\sum_{i\ne j}\delta_i^-Q^0_{ij}
\quad\hbox{on $j$-edge centers}.
\tag{B6.22}
$$

Here the offdiagonal backward difference compares the two adjacent actual plaquette centers. Let $\mathcal S_a(v)$ be the full symmetric gradient: diagonal $\delta_i^-v_i$ on vertices and offdiagonal $(\delta_i^+v_j+\delta_j^+v_i)/2$ on plaquettes. In the raw tensor contraction $\mathcal T_a(\mathcal S_a(v))$, offdiagonal components count twice and no extra $a^3$ is attached to $Q^0$.

Define the actual residual, rather than assuming it vanishes:

$$
\boxed{
\mathcal R_a(v)
=\sum_{\text{$j$-edge centers}}v_j
\left[\frac1aP_j^{\rm e}
      +(\operatorname{div}_aQ^0)_j\right].}
\tag{B6.23}
$$

Exact staggered summation by parts gives the identity of random observables

$$
\boxed{\mathcal P_a^{\rm e}(v)
=\mathcal T_a(\mathcal S_a(v))+\mathcal R_a(v).}
\tag{B6.24}
$$

Combining it with (B6.16) proves, with every fixed source derivative,

$$
\boxed{
\begin{aligned}
&\mu[\mathcal T_a(\mathcal S_a(v))e^{X_{a,z}}]
+\mu[\mathcal R_a(v)e^{X_{a,z}}]\\
&\qquad
=-\mu[\Phi_a(\operatorname{div}(vh_z))e^{X_{a,z}}]
+O_{\alpha,T,v,f,M}(a^2).
\end{aligned}}
\tag{B6.25}
$$

The tensor uses the full strain, not its tracefree part. No conformal primary weight has been inserted into the source action.

Equation (B6.25) pays the entire overlapping-source contact side of this translation-Ward interface. To turn it into a stress Ward identity, the mixed residual in (B6.23) still must tend to zero in the declared contact topology, and the raw stress insertion needs its own convergence and extension construction. Neither is supplied by the contact score.

### Scalar improvements cannot repair this residual

Let $I^a$ be the exact vertex/plaquette improvement constructed in the preceding scalar-annulus note, with $\operatorname{div}_aI^a=0$. Adding it in the raw coefficient convention means

$$
Q^0\longmapsto Q^0+\gamma_a a^3I^a.
$$

For any coefficient $\gamma_a$,

$$
\boxed{\mathcal R_a^{\,Q^0+\gamma_a a^3I^a}(v)
=\mathcal R_a^{\,Q^0}(v)}
\tag{B6.26}
$$

pointwise. Its full symmetric-strain contraction is also exactly zero; its trace and tracefree contractions cancel as in the previous batch. This is an actual-grid conservation statement, not a limiting estimate. Those scalar improvements can redistribute trace contacts, but cannot repair the translation residual.

### The inherited local obstruction survives the correct anchoring

The frozen Ward bridge proves that $\sum_xP_1(x)$ has a positive Walsh coefficient

$$
c_\beta=\frac14\cosh^2(2\beta)\sinh^2(2\beta)>0
$$

on the translation orbit of $\{0,e_1,e_2,e_3\}$ on sufficiently large periodic tori. A finite-range translation-covariant divergence sums to zero there. Edge averaging preserves $\sum_xP_j^{\rm e}=\sum_xP_j$, so the same obstruction applies to an exact finite-range solution of $P^{\rm e}/a+\operatorname{div}_aQ=0$.

This obstruction is inherited, not strengthened into a no-go theorem for a renormalized stress. It does show why the contact identity and the paid analytic error cannot be relabelled as an exact local stress representation.

## 7. Scope and sources

The new estimate is (B6.12), and its consequences (B6.15)--(B6.18): a centered thermal envelope improves the inherited deterministic contact estimate to $O(a^3)$ for discrete source transport and $O(a^2)$ after continuum test differentiation. The exact overlap cancellation for two fields and explicit first four-field correction are retained. Equations (B6.20)--(B6.26) place this result on the actual tensor grids and separate it from the still-unestimated stress residual.

No convergence or tightness of the raw score, no stress normalization, no thermal matching, and no vanishing of the residual is asserted. Source-dependent bond corrections in (B6.7) do not by themselves define a source-independent stress. The finite-range obstruction does not exclude a scale-dependent, growing-range, or insertion-only stress construction.

* [Frozen Ward bridge](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/ward-bridge.md), Section 3: exact DLR translation score, disjoint-source identity, Walsh obstruction, and declared residual. Read for these statements.
* [Characteristic Ward tangents](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/characteristic-ward-tangents.md), Sections 1--3: inherited exact Boolean exponential identity, signed bond cancellation, $O(a)$ deterministic transport bound, and normalization consequence of the actual lower two-point estimate. Read in full.
* [Even-core thermal envelope at current baseline](https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/even-core-thermal-envelope.md), EC18--EC25: actual coefficientwise thermal comparison and same-mesh source bounds used in (B6.12).
* [Scalar improvement annuli at current baseline](https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/scalar-improvement-annuli.md): exact staggered conservation and trace convention used in (B6.26).
* [Session-7 score transport at current baseline](https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/score-transport-identities.md), introductory sections inspected for overlap: its score is a soft-spin dilation/hardening score. No soft-spin transport or universality conclusion is adopted here.

All displayed estimates remain in the original Ising state and retain its hard-spin collision identities.

