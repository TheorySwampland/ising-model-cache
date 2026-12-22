# The scalar Hessian channel: enhanced Wick suppression and the remaining fusion

Date: 2026-10-28 (America/Los_Angeles). Session 9, second exploration batch, starting from `main@56d8b6748f6528c962bb6f63b45124b61c485f04`. The unit's full ENTRY.md was reread before this continuation.

**Third-batch continuation.** [Scalar center curvature](scalar-center-curvature.md) retains the quadratic source-center correction that was part of the recentering error below. The remaining error is $O(M^2a^7/b_a^2)$, hence $O(R^{-2})$ at actual variance normalization, while the retained curvature itself is only bounded by $O(1)$ there. An exact formula on the actual vertex and plaquette midpoint grids separates this correction into an even pair channel and the original plaquette shear response. No scalar irrelevance or stress matching follows from this improvement.

## 0. Results and proof boundary

The quadratic scalar already constructed in this unit has a useful exact factorization:

$$
P_x=1+\frac13A_x-\frac16D_x
=\sum_{\alpha=1}^2(L_\alpha\sigma(x))^2.
$$

Its response to two smooth spin fields admits an exact fourth-cumulant decomposition. Keeping repeated stress labels in that decomposition, its Wick term is

$$
\mathsf W_a(w;f,g)
=2\sum_xw_x\sum_\alpha
(L_\alpha^aF_{a,f})(ax)(L_\alpha^aF_{a,g})(ax).
\tag{B2.1}
$$

Under the inherited same-mesh one-positive-bump second-moment premise M0, each leg has two powers of the mesh from the filter. Consequently, for a fixed compact weight,

$$
\boxed{|\mathsf W_a(w;f,g)|
\le C_{w,f,g}\mathfrak M^2\frac{a^7}{b_a^2}.}
\tag{B2.2}
$$

This improves the inherited raw-stress Wick budget $a^5/b_a^2$ by two powers of $a$. It holds for arbitrary bounded weight arrays in a common compact physical set; no derivatives of the weight are required.

There is also an unconditional statement about the exact model. With normalization by the variance of the same positive bump, M0 equals one. The actual critical infrared bound then gives

$$
\boxed{\mathsf W_a=O(a^2)}
\tag{B2.3}
$$

on all sufficiently small real meshes, without assuming a critical exponent or a field limit. This is only the displayed Wick term, not the whole scalar response.

Three qualifications are central.

1. This decomposition keeps the quadratic expression before reducing repeated spins. Reducing $\sigma_r^2=1$ first produces a different Wick part. An explicit compensating cumulant is retained below.
2. The remaining connected response contains scalar radial fusion. Unlike the inherited traceless tensor, it does not cancel an arbitrary radial contribution. A precisely recentered stencil is derived with its own error budget.
3. An independent-spin example has a quartically vanishing filter symbol, vanishing lifted Wick term, and a nonzero variance-normalized scalar response. Thus Fourier cancellation alone does not imply continuum irrelevance or a non-Gaussian field limit.

No continuum stress, thermal operator identification, virial exclusion, or fixed pure-power scaling limit is constructed here.

## 1. The original scalar and its finite filters

The probability measure in the main statements is exactly the critical, zero-field, nearest-neighbor infinite-volume free Ising state in the problem. Write $\mu$ for expectation, $G(u)=\mu(\sigma_0\sigma_u)$, and

$$
\Phi_a(f)=b_a\sum_y\sigma_yf(ay),\qquad b_a\ne0.
$$

Zero-field spin symmetry gives zero means, and the actual ferromagnetic state has $G(u)\ge0$. Translation invariance and $G(-u)=G(u)$ will be used. At each fixed mesh all Schwartz-weighted sums converge absolutely because spins are bounded.

For $i=1,2,3$, define

$$
S_i\sigma(x)=\frac{\sigma_{x+e_i}+\sigma_{x-e_i}}2,\qquad
L_\alpha=\sum_iq_i^\alpha S_i,
$$

$$
q^1=\frac{(1,-1,0)}{\sqrt2},\qquad
q^2=\frac{(1,1,-2)}{\sqrt6}.
\tag{B2.4}
$$

Thus $\sum_iq_i^\alpha=0$ and
$\sum_\alpha q_i^\alpha q_j^\alpha=\delta_{ij}-1/3$.
Let $\mathcal N=\{\pm e_1,\pm e_2,\pm e_3\}$ and

$$
c_\alpha(\pm e_i)=q_i^\alpha/2.
$$

The filter coefficients satisfy

$$
\sum_{r\in\mathcal N}c_\alpha(r)=0,\qquad
\sum_rc_\alpha(r)r_j=0,\qquad
\sum_rc_\alpha(r)r_jr_k=q_j^\alpha\delta_{jk}.
\tag{B2.5}
$$

In the existing anisotropy probe, $Q_\alpha(x)=\sigma_xL_\alpha\sigma(x)$, so $\sigma_x^2=1$ gives exactly

$$
P_x=\sum_\alpha Q_\alpha(x)^2
=\sum_\alpha(L_\alpha\sigma(x))^2.
\tag{B2.6}
$$

Its reduced polynomial is

$$
P_x=1+\frac13\sum_i\sigma_{x-e_i}\sigma_{x+e_i}
-\frac16\sum_{i<j}\sum_{s,t=\pm1}
\sigma_{x+se_i}\sigma_{x+te_j}.
\tag{B2.7}
$$

For a finite real weight array, set $P_w=\sum_xw_xP_x$ and

$$
\mathscr B_a(w;f,g)
=\operatorname{Cov}_\mu(P_w,\Phi_a(f)\Phi_a(g)).
\tag{B2.8}
$$

This is the first response to the explicit finite source $tP_w$. For the unit's affine local anisotropy family, it is also the diagonal Hessian trace of the two-field expectation in the homogeneous cubic state, where $\mu Q_\alpha(x)=0$. A nonzero coupling Hessian adds its separate response and is not estimated by (B2.2).

For a constant spatial weight on a periodic lattice, the uniform quadratic form has Fourier symbol

$$
p(k)=\sum_i\cos^2k_i-\frac13\left(\sum_i\cos k_i\right)^2
=\frac14\left\{\sum_i k_i^4-\frac13\left(\sum_i k_i^2\right)^2\right\}
+O(|k|^6).
\tag{B2.9}
$$

The quartic term has angular zeros; for example $p(t,t,t)=0$ exactly. No elliptic comparison $p(k)\asymp|k|^4$ is asserted. More importantly, the response estimates below use the local factorization (B2.6), which remains valid for inhomogeneous $w$, rather than interpreting (B2.9) as a renormalization theorem.

## 2. Exact cumulant decomposition, including repeated labels

Define the deterministic smooth convolution

$$
F_{a,f}(z)=b_a\sum_uG(u)f(z-au).
\tag{B2.10}
$$

At a lattice vertex $z=ax$, this is exactly $\mu[\sigma_x\Phi_a(f)]$. At other $z$ it is a source convolution, not a spin field evaluated off the lattice.

For the fourth cumulant of the original spins, with repeated formal labels allowed, write

$$
u_4(r,s,y,t)
=\mu(\sigma_r\sigma_s\sigma_y\sigma_t)
-G(s-r)G(t-y)-G(y-r)G(t-s)-G(t-r)G(y-s).
$$

Let

$$
\begin{aligned}
C_a(r,s;f,g)
&=\kappa(\sigma_r,\sigma_s,\Phi_a(f),\Phi_a(g))\\
&=b_a^2\sum_{y,t}u_4(r,s,y,t)f(ay)g(at).
\end{aligned}
\tag{B2.11}
$$

For every $r,s$, including $r=s$,

$$
\begin{aligned}
\operatorname{Cov}(\sigma_r\sigma_s,\Phi_a(f)\Phi_a(g))
={}&C_a(r,s;f,g)\\
&+F_{a,f}(ar)F_{a,g}(as)
+F_{a,g}(ar)F_{a,f}(as).
\end{aligned}
\tag{B2.12}
$$

By multilinearity, substituting (B2.6) yields the exact identity

$$
\boxed{\mathscr B_a=\mathsf W_a+\mathsf K_a,}
\tag{B2.13}
$$

where $\mathsf W_a$ is (B2.1), with

$$
L_\alpha^aF(z)=\frac12\sum_iq_i^\alpha
\{F(z+ae_i)+F(z-ae_i)\},
$$

and

$$
\boxed{
\mathsf K_a(w;f,g)=
\sum_xw_x\sum_\alpha\sum_{r,s\in\mathcal N}
c_\alpha(r)c_\alpha(s)C_a(x+r,x+s;f,g).}
\tag{B2.14}
$$

All vacuum products have already been removed by the covariance in (B2.8). No Gaussian law is assumed. The adjective “Wick” identifies the two cross-pair products in the cumulant identity.

### Internal repeated spins

Hard spins imply the exact contact identities

$$
u_4(r,r,y,t)=-2G(y-r)G(t-r),
\qquad
C_a(r,r;f,g)=-2F_{a,f}(ar)F_{a,g}(ar).
\tag{B2.15}
$$

Because $\sum_\alpha c_\alpha(r)^2=1/6$ for each of the six $r$, the repeated-stress contribution to (B2.14) is exactly $-\mathsf D_a$, where

$$
\mathsf D_a=
\frac13\sum_xw_x\sum_{r\in\mathcal N}
F_{a,f}(a(x+r))F_{a,g}(a(x+r)).
\tag{B2.16}
$$

If one instead starts from the reduced polynomial (B2.7), let
$\mathsf W_a^{\rm red}$ and $\mathsf K_a^{\rm red}$ be its pair-only Wick and cumulant terms. Then

$$
\boxed{
\mathsf W_a^{\rm red}=\mathsf W_a-\mathsf D_a,
\qquad
\mathsf K_a^{\rm red}=\mathsf K_a+\mathsf D_a.}
\tag{B2.17}
$$

Their sum is unchanged. The stronger estimate (B2.2) concerns $\mathsf W_a$, not $\mathsf W_a^{\rm red}$. The difference is not generally small: M0 alone gives a bound of order $a^3/b_a^2$ for $\mathsf D_a$ on a fixed compact weight. Physical separation of the external sources from the star does not justify dropping this term; the coincidence here is between the two constituent stress spins.

### Coinciding external labels

Likewise,

$$
u_4(r,s,y,y)=-2G(y-r)G(y-s).
\tag{B2.18}
$$

At the level of (B2.12), the two pair products for coinciding external labels are therefore canceled exactly. This is required by
$\operatorname{Cov}(\sigma_r\sigma_s,\sigma_y^2)=0$.
For example, the external-diagonal part of the lifted connected sum is

$$
-2b_a^2\sum_xw_x\sum_y f(ay)g(ay)
\sum_\alpha\left[\sum_rc_\alpha(r)G(y-x-r)\right]^2.
\tag{B2.19}
$$

The corresponding external-diagonal Wick contribution is its negative. Equations (B2.15) and (B2.18) describe overlapping label sets; they must not be added as disjoint corrections. In particular $u_4(r,r,r,r)=-2$, rather than zero. All terms are already present once in (B2.11)–(B2.14).

## 3. Same-mesh M0 estimate and the two-leg improvement

Fix a mesh set $\mathcal A\subset(0,1/4]$ and a nonnegative
$\rho\in C_c^\infty(\mathbb R^3)$ with $\rho\ge1$ on $[-2,2]^3$. The only unknown critical input in this section is

$$
\mathfrak M=\sup_{a\in\mathcal A}
\mu[\Phi_a(\rho)^2]<\infty.
\tag{M0}
$$

The argument below is the inherited translated-box estimate WM3–WM7, included to specify exactly what is used. Let $N=\lfloor1/a\rfloor$ and $I_a=[-N,N]^3\cap\mathbb Z^3$. Positivity and M0 bound the variance of $b_a\sum_{I_a}\sigma$ by $\mathfrak M$. Its integer translate has the same variance. Cauchy–Schwarz bounds their covariance by $\mathfrak M$. Every displacement $u$ with $\|u-v\|_\infty\le N$ occurs at least $a^{-3}$ times in this double sum. Hence

$$
\sup_{v\in\mathbb Z^3}
\sum_{\|u-v\|_\infty\le N}G(u)
\le\mathfrak M\,\frac{a^3}{b_a^2}.
\tag{B2.20}
$$

Partitioning the source values in (B2.10) into unit physical cubes gives, for every fixed multi-index $\gamma$,

$$
\|\partial^\gamma F_{a,f}\|_\infty
\le\mathfrak M\frac{a^3}{|b_a|}
\mathcal W(\partial^\gamma f),\qquad
\mathcal W(h)=\sum_{k\in\mathbb Z^3}
\sup_{z\in k+[0,1)^3}|h(z)|.
\tag{B2.21}
$$

These seminorms are finite and bounded by Schwartz seminorms. The estimate is on precisely the original mesh set; no neighboring scales, pointwise power law, or field-limit regularity is borrowed.

Because $\sum_iq_i^\alpha=0$,

$$
L_\alpha^aF(z)
=\frac12\sum_iq_i^\alpha
\{F(z+ae_i)-2F(z)+F(z-ae_i)\}.
$$

Taylor's integral remainder therefore gives

$$
\boxed{
\|L_\alpha^aF_{a,f}\|_\infty
\le C_q\mathfrak M\frac{a^5}{|b_a|}
\sum_i\mathcal W(\partial_i^2f).}
\tag{B2.22}
$$

Applying this separately to the two factors in (B2.1) proves

$$
|\mathsf W_a(w;f,g)|
\le C_{f,g}\mathfrak M^2
\frac{a^{10}}{b_a^2}\sum_x|w_x|.
\tag{B2.23}
$$

For $w_x=w(ax)$ with a fixed compact smooth $w$, or any uniformly bounded array supported in one fixed physical compact set, the last sum is $O(a^{-3})$. This proves (B2.2). All constants can be common for bounded Schwartz families of $f,g$.

For the target normalization $b_a=ca^{3-\Delta}$,

$$
\boxed{\mathsf W_a=O(a^{1+2\Delta})}
\tag{B2.24}
$$

under M0. The two additional powers compared with the inherited raw-tensor result come from two independently filtered covariance legs. No finite difference of a random microscopic spin has been declared small.

## 4. An all-scale original-model corollary at variance normalization

Choose the same bump $\rho$ and let

$$
V_a=\mu\left[\left(\sum_x\rho(ax)\sigma_x\right)^2\right],
\qquad b_a=V_a^{-1/2}.
\tag{B2.25}
$$

This is the normalization used in the session-3 field interface, with $R=1/a$. It is an adaptive variance normalization, not the existential fixed pure power required by the full problem. Here M0 equals one exactly, on all sufficiently small real meshes.

Bounded spins alone give $V_a\le C_\rho a^{-6}$, which already proves $\mathsf W_a=O(a)$. For the actual critical nearest-neighbor model in three dimensions, the standard infrared/MMS bound is

$$
G(u)\le \frac C{1+|u|}.
\tag{B2.26}
$$

The free-state convention and this bound are stated explicitly in Duminil-Copin–Panis, equations (1.1)–(1.3) and (1.6). Since $\rho$ is compact, there are $O(a^{-3})$ choices of its first site, and the sum of $(1+|u|)^{-1}$ over a displacement ball of radius $O(a^{-1})$ is $O(a^{-2})$. Thus

$$
V_a\le C_\rho a^{-5},
\qquad
|\mathsf W_a|\le C_{w,f,g}a^7V_a\le C_{w,f,g}a^2.
\tag{B2.27}
$$

This is an unconditional vanishing statement for the lifted Wick contribution in the prescribed critical free state. It requires neither field tightness nor a subsequence. It does not estimate $\mathsf K_a$, identify a thermal counterterm, or convert (B2.25) into a fixed power.

## 5. A common-center scalar fusion stencil

This section additionally uses the standard original-model four-point bound, retained with repeated labels,

$$
|u_4(r,s,y,t)|=-u_4(r,s,y,t)
\le2G(y-r)G(t-s).
\tag{B2.28}
$$

It is the switched-current/Lebowitz bound recorded as FI10 in the pinned session-3 interface. No new critical estimate is assumed in it. Together with M0 it supplies the smooth-center bounds below, but it does not supply regularity in the relative separation of the two stress spins.

For an integer displacement $d$ and arbitrary physical $z$, define

$$
U_a(z,d;f,g)=b_a^2\sum_{y,t}
u_4(0,d,y,t)\,
f\!\left(z+a(y-d/2)\right)
g\!\left(z+a(t-d/2)\right).
\tag{B2.29}
$$

This interpolates only the smooth source center. In particular,

$$
C_a(r,s;f,g)=U_a\!\left(\frac{a(r+s)}2,s-r;f,g\right).
\tag{B2.30}
$$

No spin at a half-lattice point is introduced. Endpoint interchange and integer translation give exactly

$$
U_a(z,d)=U_a(z,-d),\qquad
U_a(z,0)=-2F_{a,f}(z)F_{a,g}(z).
\tag{B2.31}
$$

The signed sum (B2.14), at center $z=ax$, is exactly the weight sum of

$$
\begin{aligned}
\mathcal K_a(x)={}&
\frac16\sum_i\{U_a(z+ae_i,0)+U_a(z-ae_i,0)\}\\
&+\frac13\sum_iU_a(z,2e_i)\\
&-\frac16\sum_{i<j}\sum_{s,t=\pm1}
U_a\!\left(z+\frac a2(se_i+te_j),\,te_j-se_i\right).
\end{aligned}
\tag{B2.32}
$$

The first line is the repeated-stress term, not a freely chosen contact.

Using (B2.28) and (B2.21) on its two factors gives, for every fixed multi-index $\gamma$,

$$
\sup_{z,d}|\partial_z^\gamma U_a(z,d;f,g)|
\le C_{\gamma,f,g}\mathfrak M^2\frac{a^6}{b_a^2}.
\tag{B2.33}
$$

The derivatives here act only on the displayed smooth sources. For example, each product from differentiating $f\,g$ is bounded by the two positive source convolutions with kernel $G$. This proves (B2.33) without differentiating an unsmeared spin correlation.

Pair $(s,t)$ with $(-s,-t)$ in the last line of (B2.32). Equation (B2.31) makes their relative displacement identical after reversing its sign, while their source-center shifts are opposite. Taylor's second-difference formula and (B2.33) now yield

$$
\mathcal K_a(x)=\mathcal H_a(ax)+\varepsilon_a(x),
\qquad
|\varepsilon_a(x)|\le C_{f,g}\mathfrak M^2\frac{a^8}{b_a^2},
\tag{B2.34}
$$

with the explicitly centered scalar stencil

$$
\boxed{
\mathcal H_a(z)=
U_a(z,0)+\frac13\sum_iU_a(z,2e_i)
-\frac13\sum_{i<j}
\{U_a(z,e_i-e_j)+U_a(z,e_i+e_j)\}.}
\tag{B2.35}
$$

Thus for a fixed compact weight,

$$
\boxed{
\mathscr B_a(w;f,g)
=\sum_xw(ax)\mathcal H_a(ax)
+O_{w,f,g}\!\left(\mathfrak M^2\frac{a^5}{b_a^2}\right),}
\tag{B2.36}
$$

where the smaller Wick error $O(\mathfrak M^2a^7/b_a^2)$ is included. The sharper exact decomposition remains (B2.13); (B2.36) is a useful recentering, not an assertion that $\mathcal H_a$ converges.

**Normalization boundary.** Under fixed pure-power normalization and M0, the recentering error is $O(a^{2\Delta-1})$, which vanishes for the target $\Delta>1/2$. Under variance normalization alone, the actual infrared estimate gives only
$a^5/b_a^2=a^5V_a=O(1)$ for this error. The unconditional $O(a^2)$ Wick corollary must not be extended to (B2.36) without an additional estimate.

### What scalar radial fusion survives

The relative physical half-displacement is $h=ad/2$. Consequently the three radii in (B2.35) are $0$, $a$, and $a/\sqrt2$. If a contribution is radial at this common source center, say $U_a(z,d)=R_a(z,|ad/2|)$ for that contribution, its stencil is precisely

$$
\boxed{R_a(z,0)+R_a(z,a)-2R_a(z,a/\sqrt2).}
\tag{B2.37}
$$

Constants and a common quadratic radial term cancel. For a term $c_a(z)r^\gamma$ with $\gamma>0$, its contribution is

$$
c_a(z)a^\gamma\{1-2^{\,1-\gamma/2}\}.
\tag{B2.38}
$$

The coefficient is zero at $\gamma=2$ and otherwise need not vanish. More generally the stencil annihilates every quadratic polynomial in $h$, not only its radial trace; this follows by summing the coordinate and diagonal directions in (B2.35).

The inherited traceless stress compares equal relative radii and therefore annihilates every common radial term. The present scalar compares different radii. This is an explicit reason that thermal or other scalar fusion cannot be discarded using the old angular cancellation. No existence or exponent of such a scalar component is assumed here. The value at $h=0$ is fixed by the hard-spin identity in (B2.31); it cannot be independently altered while retaining (B2.13).

## 6. A hard-spin example forbids an irrelevance inference

For this example only, take the independent zero-field spin law $\beta=0$, rather than the critical law. This is a counterexample to an algebraic inference about the filter, not a counterexample to the research problem.

Now $G(u)=\mathbf1_{\{u=0\}}$ and
$F_{a,f}(z)=b_af(z)$. The only nonzero fourth spin cumulants occur when all four labels coincide, where their value is $-2$. Therefore

$$
\mathsf K_a=-\mathsf D_a,\qquad
\mathscr B_a=\mathsf W_a-\mathsf D_a
\tag{B2.39}
$$

exactly. At variance normalization,

$$
b_a^{-2}=\sum_x\rho(ax)^2
=a^{-3}\int\rho^2\,(1+o(1)).
$$

For compact smooth $w$ and Schwartz $f,g$,

$$
\mathsf W_a=O(b_a^2a)=O(a^4),\qquad
\boxed{\mathscr B_a(w;f,g)\longrightarrow
-\,\frac{2\int wfg}{\int\rho^2}.}
\tag{B2.40}
$$

Indeed the six shifted terms in (B2.16) have the same Riemann limit and their coefficient is $6/3=2$. For nonzero nonnegative $w$ and $f=g$ overlapping its support, the limit is strictly negative.

Meanwhile every fixed four-test field cumulant satisfies

$$
\kappa(\Phi_a(f_1),\Phi_a(f_2),\Phi_a(f_3),\Phi_a(f_4))
=-2b_a^4\sum_x\prod_jf_j(ax)=O(a^3)\longrightarrow0.
\tag{B2.41}
$$

The fixed smooth fields have the usual Gaussian finite-dimensional limit, as also follows directly by expanding their product characteristic function. The nonzero fused scalar response in (B2.40) is therefore compatible with disappearance of all fixed four-test cumulants. It is carried here by the exact repeated-label term. This concrete example rules out promoting the filter's quartic Fourier zero, or the smallness of (B2.1), into scalar irrelevance or a non-Gaussian field certificate.

## 7. The remaining estimate

The new paid part is the enhanced Wick term (B2.2), including its all-scale variance-normalized critical corollary (B2.27). It improves an inherited mechanism for this particular scalar filter. The exact cumulant/contact identities identify which residual must actually be controlled.

Under a fixed pure power satisfying M0, (B2.36) further reduces the unresolved scalar two-field response to the common-center signed fusion stencil (B2.35), with a vanishing source-recentering error. Establishing its size, limit, or a subtraction compatible with the thermal and stress sources is new critical information. Positivity of $G$, nonnegativity of $P_x$, and the sign of the uncontracted $u_4$ do not give a signed bound for this stencil.

At the unconditional variance normalization, the exact formula (B2.13) is the available statement: its Wick term vanishes, while its connected term is not estimated. The center-shift budget has not been paid there. This distinction preserves the all-real-mesh conclusion that is actually established without importing a fixed exponent.

## Sources and attribution

* [Session-9 quadratic anisotropy response, pinned at 56d8b674](https://github.com/TheorySwampland/ising-model-cache/blob/56d8b6748f6528c962bb6f63b45124b61c485f04/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/quadratic-anisotropy-response.md). Source of $P_x$, the diagonal Hessian interpretation, and the microscopic nonclosure results. Its local current version was read in full; the pinned header was checked for attribution.
* [Inherited Wick suppression and Ward matching](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/ward-matching-response.md), read in full. WM3–WM7 supply the same-mesh translated-box/source-convolution argument; WM12–WM20 supply the earlier raw-tensor split with repeated labels and the weaker $a^5/b_a^2$ budget. Those foundations are not claimed as new.
* [Session-3 variance-normalized field interface, pinned at 56d8b674](https://github.com/TheorySwampland/ising-model-cache/blob/56d8b6748f6528c962bb6f63b45124b61c485f04/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md), read in full. FI1–FI7 identify the compatible original-model normalization and uniform field bounds; FI10 records the repeated-label four-point inequality used in (B2.28). No non-Gaussian floor from that unit is assumed.
* [Duminil-Copin–Panis, New lower bounds for the (near) critical Ising and phi-four models' two-point functions, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2#S1.E6). The model/free-state conventions in (1.1)–(1.3) and the upper bound (1.6) were read directly. Only that upper bound is used for (B2.27); its derivation from infrared and MMS inequalities is identified in the source.

The strengthened filter estimate, explicit split-convention correction, adaptive-normalization corollary, centered scalar stencil with its stated error, and independent-spin example are author derivations in this continuation. They are not independently reviewed or formally certified.
