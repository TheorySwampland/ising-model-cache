# Retaining scalar center curvature with a vanishing all-scale error

Date: 2026-10-28 (America/Los_Angeles). Research baseline: main at 019237b81ace44cb09e2da689831736680094289. The session-9 ENTRY.md was reread in full.

**Fourth-batch continuation.** The [scalar reduction](curvature-scalar-reduction.md)
proves the midpoint remainder is $O_{L^2}(a^2)$ as a random observable and
removes both the actual plaquette shear and the face-diagonal orientation
differences. The retained correction becomes
$-\mathcal E_a^\square(\Delta w)/6+O_{L^2}(a^{1/2})$, with one cubic even
scalar. It vanishes for every fixed compact weight exactly when that
scalar's susceptibility is $o(R)$ on all scales. This condition is not
proved unconditionally. A prospective target-power M0 bound with
$\Delta_\sigma>1/2$ would imply the needed vanishing by the companion
[even-field estimate](even-core-thermal-envelope.md).

## 0. The approximation gap closed here

The preceding scalar-fusion note replaced the actual pair centers by one common source center and bounded the omitted quadratic center term by $O(\mathfrak M^2a^5/b_a^2)$. At exact variance normalization in the actual critical model, the infrared bound supplies only an $O(1)$ bound for that error.

This note retains that quadratic term explicitly. Its new remainder is

$$
O\!\left(\mathfrak M^2\frac{a^7}{b_a^2}\right),
$$

which is unconditionally $O(a^2)$ at the same critical variance normalization, on all small real meshes. The retained quadratic term itself is not proved to vanish.

Two equivalent interfaces with the original scalar response are given:

* A common source-center formula, with the complete second center derivative of the actual local pair response retained.
* An exact formula on the actual vertex and plaquette midpoint grids. Here the center offsets can be moved onto the weight exactly, before approximation. Expanding that explicit weight average through second order also has an unconditional $O(a^2)$ remainder.

The common repeated-label profile cancels from both the zeroth and second center terms. Its exact remaining contribution is the square of a half-step deterministic filter and is covered by the same vanishing error. The quantities left in the formulas are specified local pair covariances, including an explicit interface with the inherited raw offdiagonal tensor. No unknown order-one term is renamed as a small remainder.

## 1. Setup and the inherited bounds used

The probability measure remains exactly the zero-field, nearest-neighbor, critical infinite-volume free Ising state. Write

$$
\Phi_a(f)=b_a\sum_y\sigma_y f(ay),\qquad
G(d)=\mu(\sigma_0\sigma_d),
$$

and retain the scalar

$$
P_x=1+\frac13\sum_i\sigma_{x-e_i}\sigma_{x+e_i}
-\frac16\sum_{i<j}\sum_{s,t=\pm1}
\sigma_{x+se_i}\sigma_{x+te_j}.
$$

For a fixed real compact smooth $w$ and real Schwartz $f,g$, the response is

$$
\mathscr B_a(w;f,g)
=\operatorname{Cov}\left(\sum_xw(ax)P_x,\Phi_a(f)\Phi_a(g)\right).
\tag{B3.1}
$$

All sums of raw scalar insertions have no extra $a^3$ factor.

The inherited same-mesh condition M0 bounds one fixed nonnegative bump variance by $\mathfrak M$. Its already established convolution and four-point estimates imply, for every fixed derivative order $m$,

$$
\sup_{z,d}|\partial_z^\gamma U_a(z,d;f,g)|
\le C_{m,f,g}\mathfrak M^2\frac{a^6}{b_a^2},
\qquad |\gamma|\le m,
\tag{B3.2}
$$

where

$$
U_a(z,d;f,g)=b_a^2\sum_{y,t}u_4(0,d,y,t)
f\!\left(z+a(y-d/2)\right)
g\!\left(z+a(t-d/2)\right).
$$

This is B2.29–B2.33 of the committed scalar-fusion note. These derivatives act only on the smooth sources. There is no assumed derivative in the microscopic relative displacement $d$.

At the exact variance normalization

$$
b_a=V_a^{-1/2},\qquad
V_a=\mu\left[\left(\sum_x\rho(ax)\sigma_x\right)^2\right],
\tag{B3.3}
$$

using the same fixed positive compact bump, M0 equals one. The original-model bound $G(d)\le C/(1+|d|)$ gives $V_a\le C_\rho a^{-5}$. Consequently

$$
\mathfrak M^2a^7/b_a^2=O(a^2),\qquad
\mathfrak M^2a^5/b_a^2=O(1).
\tag{B3.4}
$$

These are the same inputs already used in B2.27. Neither a fixed exponent nor convergence of the fields is used in (B3.4).

## 2. Use the actual pair covariance to fix all contacts

Define a source-center interpolation of the actual pair response by

$$
\begin{aligned}
B_a(z,d;f,g)
={}&b_a^2\sum_{y,t}
\operatorname{Cov}(\sigma_0\sigma_d,\sigma_y\sigma_t)\\
&\hspace{5mm}\times
f\!\left(z+a(y-d/2)\right)
g\!\left(z+a(t-d/2)\right).
\end{aligned}
\tag{B3.5}
$$

If $z\in a(\mathbb Z^3+d/2)$ and $u=z/a-d/2\in\mathbb Z^3$, integer translation gives exactly

$$
B_a(z,d;f,g)
=\operatorname{Cov}(\sigma_u\sigma_{u+d},\Phi_a(f)\Phi_a(g)).
\tag{B3.6}
$$

Thus on its actual midpoint grid, $B_a$ is literally a two-spin local observable response in the original model. Off that grid, (B3.5) only changes the smooth source translation; it introduces no spin at a nonlattice point.

Endpoint interchange and translation give

$$
B_a(z,d)=B_a(z,-d),\qquad B_a(z,0)=0.
\tag{B3.7}
$$

The second identity is the exact hard-spin identity $\sigma_0^2=1$. Coinciding external labels are also automatically retained: their covariance with a pair is zero because $\sigma_y^2=1$.

For the deterministic source convolution
$F_{a,f}(z)=b_a\sum_uG(u)f(z-au)$, set

$$
R_a(z,d)=
F_{a,f}(z-ad/2)F_{a,g}(z+ad/2)
+F_{a,g}(z-ad/2)F_{a,f}(z+ad/2).
\tag{B3.8}
$$

The exact cumulant split is

$$
B_a(z,d)=U_a(z,d)+R_a(z,d),\qquad
U_a(z,0)=-R_a(z,0).
\tag{B3.9}
$$

The inherited convolution bound, together with (B3.2), therefore gives

$$
\boxed{
\sup_{z,d}|\partial_z^\gamma B_a(z,d;f,g)|
\le C_{m,f,g}\mathfrak M^2\frac{a^6}{b_a^2},
\qquad |\gamma|\le m.}
\tag{B3.10}
$$

The derivative also has a direct observable interpretation:

$$
\partial_z^\gamma B_a(z,d;f,g)
=\sum_{\eta\le\gamma}\binom{\gamma}{\eta}
B_a(z,d;\partial^\eta f,\partial^{\gamma-\eta}g).
\tag{B3.11}
$$

Thus retaining a center Hessian requires only a finite list of the same local pair responses with differentiated smooth tests. It does not require construction of a new local operator.

## 3. Common-center formula with the full quadratic term

For $i<j$, write

$$
d_{ij}^{-}=e_i-e_j,\qquad d_{ij}^{+}=e_i+e_j,\qquad
D_{ij}^{\pm}=\partial_i\pm\partial_j.
$$

At $z=ax$, the reduced polynomial for $P_x$ gives exactly

$$
\begin{aligned}
\mathcal B_a(x)={}&\frac13\sum_i B_a(z,2e_i)\\
&-\frac16\sum_{i<j}\left[
B_a\!\left(z+\frac a2d_{ij}^{+},d_{ij}^{-}\right)
+B_a\!\left(z-\frac a2d_{ij}^{+},d_{ij}^{-}\right)\right.\\
&\hspace{36mm}\left.
+B_a\!\left(z+\frac a2d_{ij}^{-},d_{ij}^{+}\right)
+B_a\!\left(z-\frac a2d_{ij}^{-},d_{ij}^{+}\right)
\right],
\end{aligned}
\tag{B3.12}
$$

with $\mathscr B_a=\sum_xw(ax)\mathcal B_a(x)$. All four shifted terms are on their actual midpoint grids.

Define

$$
\mathcal H_a^B(z)
=\frac13\sum_iB_a(z,2e_i)
-\frac13\sum_{i<j}
\{B_a(z,d_{ij}^{-})+B_a(z,d_{ij}^{+})\},
\tag{B3.13}
$$

and retain the curvature

$$
\boxed{
\mathcal C_a^B(z)=
-\frac1{24}\sum_{i<j}
\left[
(D_{ij}^{+})^2B_a(z,d_{ij}^{-})
+(D_{ij}^{-})^2B_a(z,d_{ij}^{+})
\right].}
\tag{B3.14}
$$

**Proposition 3.1.** Under M0, on precisely its mesh set,

$$
\boxed{
\mathscr B_a(w;f,g)
=\sum_xw(ax)
\{\mathcal H_a^B(ax)+a^2\mathcal C_a^B(ax)\}
+O_{w,f,g}\!\left(\mathfrak M^2\frac{a^7}{b_a^2}\right).}
\tag{B3.15}
$$

**Proof.** For each paired shift in (B3.12), the ordinary one-variable Taylor formula along its direction gives

$$
B(z+h,d)+B(z-h,d)
=2B(z,d)+(h\cdot\nabla_z)^2B(z,d)
+O\!\left(|h|^4\|B(\cdot,d)\|_{C_b^4}\right).
$$

Here $h=ad_{ij}^{\pm}/2$. Multiplication by $-1/6$ produces exactly $-a^2(D_{ij}^{\pm})^2/24$, including the opposite-diagonal matching in (B3.14). By (B3.10), the pointwise remainder is $O(\mathfrak M^2a^{10}/b_a^2)$. Summing $O(a^{-3})$ weighted centers proves (B3.15). Odd center derivatives cancel within each actual opposite pair. ∎

At (B3.3), the remainder is unconditionally $O(a^2)$ for the specified critical free state. Under a fixed power $b_a=ca^{3-\Delta}$ satisfying M0, it is $O(a^{1+2\Delta})$.

The retained curvature has only the general bound

$$
\left|a^2\sum_xw(ax)\mathcal C_a^B(ax)\right|
\le C_{w,f,g}\mathfrak M^2\frac{a^5}{b_a^2}.
\tag{B3.16}
$$

At variance normalization this is $O(1)$, and the term remains part of the leading physical interface. The new theorem removes an unpaid approximation; it does not prove that the whole response, or its curvature, vanishes.

## 4. Why the common repeated-label profile does not enter the curvature

The equivalent connected-cumulant form uses the old leading stencil

$$
\mathcal H_a^U(z)=U_a(z,0)+\frac13\sum_iU_a(z,2e_i)
-\frac13\sum_{i<j}
\{U_a(z,d_{ij}^{-})+U_a(z,d_{ij}^{+})\}.
$$

Retaining the second center term in the exact lifted formula gives

$$
\mathcal C_a^U(z)
=\frac16\Delta_zU_a(z,0)
-\frac1{24}\sum_{i<j}
\left[(D_{ij}^{+})^2U_a(z,d_{ij}^{-})
+(D_{ij}^{-})^2U_a(z,d_{ij}^{+})\right].
\tag{B3.17}
$$

The operator identity

$$
\sum_{i<j}\{(D_{ij}^{+})^2+(D_{ij}^{-})^2\}=4\Delta_z
\tag{B3.18}
$$

shows exact cancellation of the common repeated-label profile. Writing

$$
J_a(z,d)=U_a(z,d)-U_a(z,0),\qquad J_a(z,0)=0,
$$

both $\mathcal H_a^U$ and $\mathcal C_a^U$ can be written solely in terms of $J_a(z,d)$ at the nonzero displacements:

$$
\begin{aligned}
\mathcal H_a^U
&=\frac13\sum_iJ_a(z,2e_i)
-\frac13\sum_{i<j}\{J_a(z,d_{ij}^{-})+J_a(z,d_{ij}^{+})\},\\
\mathcal C_a^U
&=-\frac1{24}\sum_{i<j}
\{(D_{ij}^{+})^2J_a(z,d_{ij}^{-})
+(D_{ij}^{-})^2J_a(z,d_{ij}^{+})\}.
\end{aligned}
\tag{B3.19}
$$

This is algebraic cancellation, not a bound on these pair differences.

### Exact filter identity for a common profile

There is a stronger exact statement behind the cancellation. Suppose a smooth profile $H(z)$ is added to every relative channel $U_a(z,d)$. In the full unrecentered lifted sum, its contribution at a star is

$$
\sum_{\alpha}\sum_{r,s\in\{\pm e_i\}}
c_\alpha(r)c_\alpha(s)
H\!\left(z+\frac a2(r+s)\right)
=\boxed{\sum_\alpha(L_\alpha^{a/2})^2H(z).}
\tag{B3.20}
$$

The half-step here acts on a deterministic smooth source-center function; it is not a half-step spin operator. Each filter has zero zeroth and first moments, so its square annihilates all center polynomials of degree at most three. In particular

$$
\left|\sum_\alpha(L_\alpha^{a/2})^2H(z)\right|
\le Ca^4\|H\|_{C_b^4}.
\tag{B3.21}
$$

For $H=U_a(\cdot,0)=-2F_{a,f}F_{a,g}$, its weighted sum is therefore $O(\mathfrak M^2a^7/b_a^2)$, hence $O(a^2)$ at (B3.3). This pays the common-profile contribution without assuming any relative-separation regularity of $U_a(z,d)$.

The remaining differences $J_a(z,d)$ can still be large. The independent-spin example in the preceding note illustrates this: its common profile is negligible through (B3.20), while subtracting that profile from the noncoincident channels leaves the nonzero scalar response. The cancellation does not erase the hard-spin effect.

### Known Wick/contact terms between the two interfaces

By (B3.9),

$$
B_a(z,d)=J_a(z,d)
+\{R_a(z,d)-R_a(z,0)\}.
\tag{B3.22}
$$

The last bracket is even in the relative half-displacement and is $O(\mathfrak M^2a^8/b_a^2)$ for each of the fixed displacements, including two center derivatives. The leading scalar stencil annihilates every quadratic polynomial in that half-displacement, so its action on the bracket is actually $O(\mathfrak M^2a^{10}/b_a^2)$. The curvature action has the same order after multiplication by $a^2$.

Consequently the common-center physical interface in (B3.15) and its connected version with $\mathcal H_a^U+a^2\mathcal C_a^U$ differ only within the stated $O(\mathfrak M^2a^7/b_a^2)$ error. All known repeated-label and Wick terms are thus accounted for. What remains is the declared local pair-response channel, not a free contact parameter.

## 5. An exact formula on the actual midpoint grids

The source-center interpolation is convenient, but it is possible to avoid moving pair centers altogether.

For $i<j$ define the plaquette coset

$$
\Lambda_{ij,a}
=a\left(\mathbb Z^3+\frac{e_i+e_j}{2}\right).
\tag{B3.23}
$$

The midpoint grids for $d_{ij}^{+}$ and $d_{ij}^{-}$ are this same coset: their offsets differ by the integer vector $e_j$. Set
$h_{ij}^{\pm}=ad_{ij}^{\pm}/2$.

An axial distance-two pair has one star center. A diagonal pair has two common nearest-neighbor centers. Their physical positions are the midpoint plus or minus half of the other diagonal. Collecting each unordered pair once in (B3.1) therefore gives the exact identity

$$
\boxed{
\begin{aligned}
\mathscr B_a(w;f,g)
={}&\frac13\sum_i\sum_{z\in a\mathbb Z^3}
w(z)B_a(z,2e_i)\\
&-\frac16\sum_{i<j}\sum_{z\in\Lambda_{ij,a}}
\left[
\{w(z+h_{ij}^{+})+w(z-h_{ij}^{+})\}B_a(z,d_{ij}^{-})\right.\\
&\hspace{40mm}\left.
+\{w(z+h_{ij}^{-})+w(z-h_{ij}^{-})\}B_a(z,d_{ij}^{+})
\right].
\end{aligned}}
\tag{B3.24}
$$

For example, the pair with displacement $e_i+e_j$ has the other-diagonal centers $z\pm a(e_i-e_j)/2$. This fixes the signs and avoids interchanging a pair direction with its center offset. Every $B_a$ in (B3.24) is on its actual midpoint grid, so (B3.6) applies directly.

Equation (B3.24) has no approximation error. In particular, moving offsets from the response to the weight is legitimate here because the entire unordered-pair sum and its midpoint coset were reorganized exactly. Reindexing a half-integer grid as the vertex grid without this bookkeeping would not be legitimate.

### Retain weight curvature instead

For $w\in C_c^\infty$, define

$$
w_{ij,a}^{\pm}(z)
=\frac13w(z)+\frac{a^2}{24}(D_{ij}^{\pm})^2w(z).
\tag{B3.25}
$$

Taylor's even expansion gives

$$
\frac{w(z+h_{ij}^{\pm})+w(z-h_{ij}^{\pm})}{6}
=w_{ij,a}^{\pm}(z)+O(a^4\|w\|_{C^4}),
$$

with support inside a fixed compact collar. Substituting into (B3.24) and using (B3.10) at derivative order zero proves

$$
\boxed{
\begin{aligned}
\mathscr B_a(w;f,g)
={}&\frac13\sum_i\sum_{z\in a\mathbb Z^3}w(z)B_a(z,2e_i)\\
&-\sum_{i<j}\sum_{z\in\Lambda_{ij,a}}
\{w_{ij,a}^{+}(z)B_a(z,d_{ij}^{-})
+w_{ij,a}^{-}(z)B_a(z,d_{ij}^{+})\}\\
&+O_{w,f,g}\!\left(\mathfrak M^2\frac{a^7}{b_a^2}\right).
\end{aligned}}
\tag{B3.26}
$$

This is an unconditional $O(a^2)$ approximation at (B3.3), expressed entirely in actual pair covariances at actual centers. Its quadratic weights are retained. No replacement of the plaquette cosets by the vertex grid is made.

The common-center formula (B3.15) and actual-midpoint formula (B3.26) both approximate the same exact observable with this paid error. Their leading and quadratic pieces need not be identified separately by a formal continuum integration by parts.

## 6. The remaining curvature separates an even pair sum and the actual shear

On the actual plaquette coset, abbreviate

$$
B_{ij}^{\pm}(z)=B_a(z,d_{ij}^{\pm};f,g),\qquad
E_{ij}(z)=\frac12\{B_{ij}^{-}(z)+B_{ij}^{+}(z)\}.
$$

The quadratic-weight combination satisfies exactly

$$
\begin{aligned}
&(D_{ij}^{+})^2w\,B_{ij}^{-}
+(D_{ij}^{-})^2w\,B_{ij}^{+}\\
&\quad=(\partial_i^2+\partial_j^2)w\,
(B_{ij}^{-}+B_{ij}^{+})
+2\partial_i\partial_jw\,(B_{ij}^{-}-B_{ij}^{+}).
\end{aligned}
\tag{B3.27}
$$

Let $z=a(x+(e_i+e_j)/2)$. In exactly the inherited convention,

$$
Q^0_{ij}(z/a)
=\frac{\beta_c}{2}
\{\sigma_{x+e_i}\sigma_{x+e_j}
-\sigma_x\sigma_{x+e_i+e_j}\}.
$$

Thus its actual mixed response is

$$
\mathcal T_{ij}(z;f,g)
:=\operatorname{Cov}(Q^0_{ij}(z/a),\Phi_a(f)\Phi_a(g))
=\frac{\beta_c}{2}(B_{ij}^{-}-B_{ij}^{+}).
\tag{B3.28}
$$

There is no continuum stress identification or change of center in (B3.28).
The retained quadratic correction in (B3.26) is therefore

$$
-\frac{a^2}{12}\sum_{i<j}\sum_{z\in\Lambda_{ij,a}}
\left[
(\partial_i^2+\partial_j^2)w(z)\,E_{ij}(z)
+\frac{2}{\beta_c}\partial_i\partial_jw(z)\,
\mathcal T_{ij}(z;f,g)
\right].
\tag{B3.29}
$$

This isolates the unknown part concretely: the even sum of the two face-diagonal pair responses and the actual raw shear response. The even face-diagonal sum is not automatically an identified thermal operator. The shear difference is not automatically a normalized conserved stress. Their signed weighted estimates remain to be established.

## 7. Consequence and scope

The previous unpaid center error is now replaced by an explicit observable term plus a vanishing error:

| Formula | Retained information | Error under M0 | Critical variance normalization |
|---|---|---|---|
| Previous zeroth common-center truncation | Scalar fusion stencil only | $O(\mathfrak M^2a^5/b_a^2)$ | Only $O(1)$ |
| (B3.15) | Scalar fusion plus complete center curvature | $O(\mathfrak M^2a^7/b_a^2)$ | $O(a^2)$ |
| (B3.24) | Exact opposite-diagonal weight averages on actual grids | Zero | Zero |
| (B3.26) | Actual grids plus complete weight curvature | $O(\mathfrak M^2a^7/b_a^2)$ | $O(a^2)$ |

The common constituent-contact profile contributes only within the paid remainder. All local pairs and all external spin coincidences remain defined by the original covariance. This supplies an actual-model scalar fusion/contact interface at every large real observation scale $R=1/a$.

The interface is not a scalar-response bound: neither the leading signed fusion sum nor the retained curvature is shown small. Constants are for fixed compact weight and bounded Schwartz source families. An expanding physical shell would require its explicit weight/support budgets and is not covered by silently treating these constants as uniform.

The next quantitative question is the original-model signed response of the pair channels in (B3.24) or (B3.29), with a declared composite subtraction if needed. There is no remaining source-recentering approximation to hide that question.

## Sources and proof status

* [Committed scalar-fusion response at baseline 019237b8](https://github.com/TheorySwampland/ising-model-cache/blob/019237b81ace44cb09e2da689831736680094289/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/scalar-fusion-response.md): B2.13–B2.19 fix repeated-label bookkeeping, B2.20–B2.33 supply all smooth source-center bounds, and B2.34–B2.36 identify the previous approximation gap.
* [Committed quadratic anisotropy response at the same baseline](https://github.com/TheorySwampland/ising-model-cache/blob/019237b81ace44cb09e2da689831736680094289/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/quadratic-anisotropy-response.md): the exact reduced polynomial for $P_x$ and its star geometry.
* [Inherited Ward-matching response](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/ward-matching-response.md), WM9–WM10: the actual offdiagonal raw tensor and plaquette centers used in (B3.28).
* [Duminil-Copin–Panis, arXiv:2404.05700v2, equation (1.6)](https://arxiv.org/html/2404.05700v2#S1.E6): the actual critical upper bound already checked in the previous batch and reused in (B3.4).

The new statements are the retained-curvature estimate, exact common-profile filter cancellation, exact opposite-diagonal weight formula with full coset bookkeeping, and the resulting physical pair/shear interface. Their displayed proofs reuse the established unchanged bounds; no duplicate independent review or numerical test is claimed.
