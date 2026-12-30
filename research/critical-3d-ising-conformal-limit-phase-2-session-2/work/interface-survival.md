# Weighted interface survival: paid weak-coupling and small-field regions

Date: 2026-10-27 (UTC). Forward exploration from main `f307c1393ebfc9eb2462b236aa8788f599befbc0`. The repository `AGENTS.md` and the complete unit `ENTRY.md` were read at the start of this continuation. Only this new note was written. The derivations concern the original critical nearest-neighbor model and explicit finite gluing graphs. They are exploratory written proofs, not an independent audit or a literature-priority claim.

## 1. Actual progress beyond the survival criterion

This note retains the covariance-weighted far-current sum from [interface-current.md](interface-current.md), rather than replacing it by a supremum over insertion sites. It uses the finite paired rectangles of [interface-allocation.md](interface-allocation.md).

Three previously problematic regions can be paid without a survival assumption:

* All weak gluing couplings s<=kappa/ell, summed over every dyadic scale ell>=L, cost at most
  \[
  C\kappa\min\{hM(h),M(h)^2/L^2\}\le C'\kappa P(h).
  \tag{IS1}
  \]
  The constants are uniform for 0<kappa<=kappa_0. This uses a genuine boundary-magnetization estimate, derived below from the Ding--Song--Sun arbitrary-field covariance inequality.
* At each scale ell, the entire field interval with P(t)<=ell^(-3) costs at most ell^(-3) per gluing step. Its sum is O(L^(-3)). In particular the far-current problem no longer needs an estimate at fields whose pressure length exceeds the active rectangle size.
* Near insertions, a narrow interval adjacent to s=1, and sufficiently large gluing scales have explicit summable costs. The remaining weighted current integral is restricted to a finite range of scales, fields above the scale's pressure threshold, and couplings separated from both endpoints.

The quantitative remainder statement is (IS24). It does not bound the remaining middle-coupling far integral. It supplies an actual reduction with controlled errors, and an either-or statement: either the pressure-scale free box already carries a fixed bulk-pressure fraction, or a positive pressure fraction survives in this precisely localized current integral.

Concurrent attribution: Sections 8.2--8.3 of session 1's [magnetic-interface-01.md at main c0d38e2](https://github.com/TheorySwampland/ising-model-cache/blob/c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/magnetic-interface-01.md) were read without modifying that unit. Its (RC39)--(RC42) apply the previously paid near-insertion estimate to finite dyadic reflection cuts and retain a field-integrated supremal survival quantity, including the unresolved small fields whose pressure length exceeds L. Here (IS14) additionally pays the weak-coupling intervals across all scales, (IS16) pays the entire small-field interval P(t)<=ell^(-3) at each active scale, and (IS22) preserves the covariance weights in the remaining finite middle region. Neither argument supplies the remaining middle-region survival upper bound.

## 2. Finite gluing graphs and positive response measures

For ell>=1 and j=0,1,2,3 let

\[
Q_{\ell,j}=\{0,\ldots,2\ell-1\}^{j}
             \times\{0,\ldots,\ell-1\}^{3-j}.
\tag{IS2}
\]

At step j>=1, join two identical free children, each a translate of Q_(ell,j-1), along their common middle face. Internal couplings equal beta_c; the joining edges Pi_(ell,j) have coupling s beta_c. There are no edges to the exterior of Q_(ell,j). Write G_(ell,j,s) for this graph. Then

\[
\frac{|\Pi_{\ell,j}|}{|Q_{\ell,j}|}=\frac1{2\ell}.
\tag{IS3}
\]

Let E_e(s,h) be the field-induced energy increment of an active edge. Put p_Q^f(h)=|Q|^(-1) log[Z_Q^f(h)/Z_Q^f(0)]. The finite-step pressure gain is

\[
g_{\ell,j}(h)
=p_{Q_{\ell,j}}^f(h)-p_{Q_{\ell,j-1}}^f(h)
=\frac{\beta_c}{|Q_{\ell,j}|}
  \int_0^1\sum_{e\in\Pi_{\ell,j}}E_e(s,h)\,ds.
\tag{IS4}
\]

Every gain is nonnegative. At fixed L,h, telescoping over ell_k=2^kL and j=1,2,3 gives

\[
P(h)-p_L^f(h)=\sum_{k\ge0}\sum_{j=1}^3g_{2^kL,j}(h).
\tag{IS5}
\]

This is the same finite-component gluing path as IA17--IA19. We use its scalar pressure identity, without requiring a signed covariance decomposition.

For e={x,y}, let

\[
R_{e,z}(s,t)
=\operatorname{Cov}_{G_{\ell,j,s},t}(\sigma_x\sigma_y,\sigma_z)\ge0.
\tag{IS6}
\]

The field derivative of E_e is sum_z R_(e,z). For z distinct from x,y, IC6 expresses this weight exactly as

\[
R_{e,z}(s,t)
=m_y(s,t)C_{s,t}(x,z)a_{s,t}(x,z;y)
 +m_x(s,t)C_{s,t}(y,z)a_{s,t}(y,z;x).
\tag{IS7}
\]

Here a is the actual conditional current-deletion survival ratio IC5. The covariance C, the site means, and the current laws all belong to G_(ell,j,s). None is replaced by its homogeneous counterpart except in explicitly stated upper bounds. Every contribution below is a restriction of the nonnegative measure

\[
\frac{\beta_c}{|Q_{\ell,j}|}
  R_{e,z}(s,t)\,ds\,dt
\quad(e\in\Pi_{\ell,j},\ 0<t<h).
\tag{IS8}
\]

Consequently sums, field integrals, and finite restrictions can be arranged by Tonelli. The full infinite scale sum is bounded by P(h), through (IS5).

## 3. A paid boundary estimate for the weak-coupling interval

The additional public input is Ding--Song--Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Corollary 1.3/(1.4): on a fixed finite ferromagnetic graph, the connected covariance under any real site fields is bounded entrywise by the zero-field free covariance. The fields may have mixed signs. This is used only as an entrywise inequality.

Let A and B be the two children at a gluing step, and let theta pair their active face sites. Conditional on spins tau in B, the mean of a spin x in A is a function F_x(tau;t), with internal field t and extra boundary fields s beta_c tau_(theta u). DSS gives

\[
\begin{aligned}
|F_x(\tau;t)-F_x(\tau;0)|
 &\le t\sum_{v\in A}G_{A,0}^f(x,v),\\
0\le F_x(\tau';0)-F_x(\tau;0)
 &\le s\beta_c\sum_{u\in\partial_*A}
       G_{A,0}^f(x,u)(\tau'_{\theta u}-\tau_{\theta u})
       \quad(\tau'\ge\tau).
\end{aligned}
\tag{IS9}
\]

For the second bound, interpolate the changed boundary fields coordinate by coordinate. The mean is increasing by FKG, and its derivative is the covariance bounded by DSS. For the first, interpolate all internal fields from 0 to t while keeping the same possibly signed boundary fields. Thus the conditional boundary signs cause no missing GHS assumption.

Couple the full graph's field-t and field-0 spin laws monotonically. Their B-marginals satisfy tau_t>=tau_0. Spin-flip symmetry gives E tau_0=0 and E F_x(tau_0;0)=0. Taking expectations in (IS9) therefore yields the actual block inequality

\[
\boxed{
m_x(s,t)
\le t\chi_{A,0}^f(x)
 +s\beta_c\sum_{u\in\partial_*A}
                G_{A,0}^f(x,u)m_{\theta u}(s,t).
}
\tag{IS10}
\]

The corresponding inequality holds in B. This argument uses the coupled boundary marginal means, not a replacement of their entire distribution by a constant field.

All children have side lengths between ell and 2 ell. GKS and the actual three-dimensional infrared bound give, uniformly in the child and its face sites,

\[
\sup_{x\in A}\chi_{A,0}^f(x)\le C\ell^2,
\qquad
\sup_{x\in\partial_*A}
 \sum_{u\in\partial_*A}G_{A,0}^f(x,u)\le C\ell.
\tag{IS11}
\]

The first is a three-dimensional sum of C/(1+|x-u|); the second is its two-dimensional face sum. Let m_* be the largest mean on the two active faces. Equations (IS10)--(IS11) imply

\[
m_*\le C t\ell^2+C s\ell m_*.
\]

Choose kappa_0>0 so that C kappa_0<=1/2. For every 0<kappa<=kappa_0 and every s<=kappa/ell,

\[
\boxed{m_*(s,t)\le\min\{M(t),C t\ell^2\}.}
\tag{IS12}
\]

The constant C is uniform in kappa in this range. In particular the bound holds for every 0<t<=h, with no comparison between the field's pressure length and ell.

## 4. The entire weak-coupling part is summable

Ordinary GHS gives E_e(s,h)<=m_x(s,h)m_y(s,h). Define the weak-coupling part of a step by restricting (IS4) to s<=kappa/ell. From (IS3) and (IS12),

\[
\begin{aligned}
g_{\ell,j}^{\rm weak}(h)
&\le\frac{\beta_c}{2\ell}\frac\kappa\ell
              \min\{M(h)^2,C h^2\ell^4\}\\
&\le C\kappa\min\{M(h)^2/\ell^2,h^2\ell^2\}.
\end{aligned}
\tag{IS13}
\]

This controls its whole magnetic response, including all far insertions, without bounding a by a decaying function.

Put lambda(h)=sqrt(M(h)/h). Below lambda, the second term in (IS13) increases geometrically along the dyadic scales; above lambda, the first decreases geometrically. Summing both ranges proves

\[
\boxed{
\sum_{k\ge0}\sum_{j=1}^3g_{2^kL,j}^{\rm weak}(h)
\le C\kappa\min\{hM(h),M(h)^2/L^2\}
\le C'\kappa P(h).
}
\tag{IS14}
\]

We used only 1<=hM/P<=2 in the last inequality. The weak-coupling portion is therefore arbitrarily small compared with P when kappa is chosen sufficiently small. Its sufficient spatial attenuation length is sqrt(M/h), shorter than the M/h length in the original crude box localization estimate. This statement concerns the weak-coupling portion, not the full pressure error.

## 5. Other parts that can be removed without a far-survival estimate

Fix a small final h, and take L>=R(h):=P(h)^(-1/3). Keep h fixed throughout the definitions in this section.

### 5.1 Very small fields at each scale

For ell=2^kL define

\[
t_\ell=P^{-1}(\ell^{-3})\le h.
\tag{IS15}
\]

The entire part of a step with 0<t<=t_ell is exactly g_(ell,j)(t_ell). Positivity and p_Q^f(t)<=P(t) give

\[
0\le g_{\ell,j}(t_\ell)\le P(t_\ell)=\ell^{-3},\qquad
\sum_{k,j}g_{2^kL,j}(t_{2^kL})\le C L^{-3}.
\tag{IS16}
\]

This estimate improves on using M(t_ell)^2 for that endpoint. On the surviving field range t>=t_ell one has R(t)<=ell. Thus no remaining current estimate needs to cover a pressure length larger than the finite gluing component.

For the first scale L=qR(h), the scalar inequalities P(t)/P(h) between (t/h)^2 and t/h place t_L/h between q^(-3) and q^(-3/2), up to rounding constants. At larger scales the thresholds are still exact, as in (IS15); no fixed field-ratio bound is claimed for every scale.

### 5.2 Near magnetic insertions

Let r(t)=ceil(P(t)^(-1/6)) as in IC1. The paid near-insertion response per active edge is at most C P(h)^(2/3), uniformly on all finite gluing graphs. The active area/volume factor and the dyadic sum give

\[
\sum_{k,j}g_{2^kL,j}^{\rm near}(h)
\le C\frac{P(h)^{2/3}}{L}.
\tag{IS17}
\]

This is IC14--IC15 applied to each finite rectangle. On the retained field interval, r(t)<=1+sqrt(ell), while the component diameter is O(ell).

### 5.3 A strip adjacent to the complete interface

Set

\[
\varepsilon_h=
\min\left\{\tfrac12,\frac{P(h)^{2/3}}{M(h)^2}\right\}.
\tag{IS18}
\]

Restricting s to [1-epsilon_h,1] and using E_e(s,h)<=M(h)^2 gives

\[
\sum_{k,j}g_{2^kL,j}^{\rm strong}(h)
\le C\frac{\varepsilon_h M(h)^2}{L}
\le C\frac{P(h)^{2/3}}L.
\tag{IS19}
\]

The width is defined using the fixed final field h. This bounds the whole integral 0<t<=h on that strip; no assumption about a field-dependent strip at smaller t is inserted.

### 5.4 Very large gluing components

For any H>=L, the same crude estimate, now summing only ell>H, gives

\[
\sum_{\substack{k:\,2^kL>H}}\sum_{j=1}^3
g_{2^kL,j}(h)\le C\frac{M(h)^2}{H}.
\tag{IS20}
\]

For example H>=Q M(h)^2/P(h) makes this at most C P(h)/Q. This is a tail bound for the gluing series, not a claimed magnetic correlation length.

## 6. A finite weighted-current region carries every remaining deficit

For each active edge e={x,y}, write N_e(r)=B_r(x) union B_r(y). Define the following actual finite sum of current integrals:

\[
\begin{aligned}
\mathcal W_{L,h}^{\kappa,H}
=\sum_{\substack{k:\,L\le\ell=2^kL\le H}}
\sum_{j=1}^3\frac{\beta_c}{|Q_{\ell,j}|}
\int_{t_\ell}^{h}dt
\int_{\kappa/\ell}^{\,1-\varepsilon_h}ds
\sum_{e=\{x,y\}\in\Pi_{\ell,j}}
\sum_{z\notin N_e(r(t))}
\bigl[&m_y C(x,z)a(x,z;y)\\
 &+m_x C(y,z)a(y,z;x)\bigr].
\end{aligned}
\tag{IS21}
\]

An integral with lower s endpoint greater than the upper endpoint is taken to be zero. Every factor is evaluated on G_(ell,j,s) at the integration field t. In particular the sum over z retains its actual covariance weight; no supremum survival factor appears.

This is a restriction of the positive measure (IS8), so it lies between zero and P(h)-p_L^f(h). The omitted regions are covered by (IS14), (IS16), (IS17), (IS19), and (IS20). Overlaps only increase their upper bound. Hence the unconditional reduction is

\[
\boxed{
\begin{aligned}
0\le P(h)-p_L^f(h)-\mathcal W_{L,h}^{\kappa,H}
\le C\left[
L^{-3}
+\kappa\min\{hM(h),M(h)^2/L^2\}
+\frac{P(h)^{2/3}}L
+\frac{M(h)^2}H\right].
\end{aligned}
}
\tag{IS22}
\]

This estimates the discarded part itself. It is stronger than introducing another sufficient upper-bound hypothesis for W.

Take fixed q,Q>=2 and

\[
L=\lceil qP(h)^{-1/3}\rceil,
\qquad H=Q\max\{L,M(h)^2/P(h)\}.
\tag{IS23}
\]

For small h, (IS22) yields the uniform statement

\[
\boxed{
0\le1-\frac{p_L^f(h)}{P(h)}
       -\frac{\mathcal W_{L,h}^{\kappa,H}}{P(h)}
\le C(q^{-3}+\kappa+q^{-1}+Q^{-1}).
}
\tag{IS24}
\]

Choose q,Q large and kappa small, in that order or jointly, so that the right side is at most 1/4. Then at every sufficiently small h there is the concrete alternative

\[
\boxed{
p_L^f(h)\ge\tfrac12P(h)
\quad\text{or}\quad
\mathcal W_{L,h}^{\kappa,H}\ge\tfrac14P(h).
}
\tag{IS25}
\]

The first alternative gives the pressure-normalized variance floor by the existing GHS/local-source argument. If it fails, the second localizes a nonzero weighted current response to finite rectangles, intermediate couplings, fields with R(t)<=ell, and insertions beyond sqrt(R(t)). A hypothetical collapsed pressure family cannot hide its entire response at t=0, at arbitrarily weak interface coupling, in the strip next to s=1, or at arbitrarily large gluing scales.

The order of limits is explicit: all component identities and estimates are finite; h,L are fixed when the positive dyadic series is exhausted. In (IS21) the scale sum is already finite. Parameters q,Q,kappa are fixed before h tends to zero. The thermodynamic endpoint is the unchanged P(h), as in (IS5).

## 7. A concrete obstruction to pointwise survival decay

At s=0 the physical children are disconnected. Choose x on the left active face, y its right partner, and z in the left child. Under the conditioned current law in IC5, the cluster T of x cannot use the ghost and therefore remains wholly in the left child. Deleting T leaves the right child's magnetization unchanged. Thus

\[
\boxed{a_{G_{\ell,j,0},t}(x,z;y)=1}
\tag{IS26}
\]

whenever C(x,z)>0. Such z can be arbitrarily far from the active edge as ell grows. Therefore a survival estimate C(1+r)^(-theta), theta>0, imposed separately at every s including s=0 is false. This does not refute IC23, which retained both magnetization weights and the s-average. It shows why those weights are necessary. The proof of (IS14) pays this region through boundary attenuation instead of requesting nonexistent pointwise survival decay.

Nor may the positive-field cavity magnetization be replaced by a finite infinite-volume zero-field cavity susceptibility. The finite gluing components make that susceptibility finite at each stage, but its elementary bound is O(ell^2), not a uniform mass bound. The current deletion in the remaining regime must still supply additional information if it is to prove an upper bound for W.

## 8. Pressure amplitude and an actual collapse obstruction

There is a useful scalar diagnostic for interpreting the remaining region. Define

\[
B(h)=\frac{P(h)}{h^{6/5}}.
\tag{IS27}
\]

The actual homogeneous infrared estimate gives, for every fixed compact smooth test f and R=P(h)^(-1/3),

\[
\operatorname{Var}\!\left(h\sum_x f(x/R)\sigma_x\right)
\le C_f h^2R^5
=C_f B(h)^{-5/3}.
\tag{IS28}
\]

This follows by summing G(x-y)<=C/(1+|x-y|) over the source support. The same estimate holds with a fixed weighted Schwartz seminorm for Schwartz tests. Gaussian moment domination transfers its decay to every fixed smeared moment. Hence along any sequence with B(h)->infinity the pressure-normalized fields converge to zero on all such tests; no nonzero pressure tangent occurs along that sequence.

On the other hand the free-box version of the same estimate gives, at L in (IS23),

\[
\frac{p_L^f(h)}{P(h)}
\le C\frac{h^2L^2}{P(h)}
\le C q^2 B(h)^{-5/3}.
\tag{IS29}
\]

Thus whenever B(h) exceeds a sufficiently large fixed multiple of q^(6/5), the second alternative in (IS25) necessarily holds. In that regime the note gives an actual positive weighted middle-coupling far-current budget at the same time that the pressure-normalized finite-support field is small. This is a concrete obstruction to expecting pressure noncollapse from algebraic current identities alone.

If B stays bounded on a sequence, the sharper weak-coupling estimate also reads

\[
\frac{\text{weak-coupling pressure cost}}{P(h)}
\le C\kappa\min\{1,q^{-2}B(h)^{5/3}\},
\tag{IS30}
\]

using M<=2P/h. No bound on B is assumed in (IS14) or (IS24); this is an additional interpretation of their actual estimates.

The note proves no pressure upper bound P(h)<=C h^(6/5). It also makes no inference that collapse of one adaptive pressure normalization negates the original fixed-power conformal-limit proposition. The remaining task is an actual upper estimate, or another structural consequence, for the finite weighted integral (IS21). The weak-coupling and small-field regions have now been removed with explicit costs.
