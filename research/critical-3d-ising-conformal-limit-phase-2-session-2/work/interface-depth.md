# Whole-interface summation and a bulk insertion core

Date: 2026-10-27 (America/Los_Angeles). Forward exploration from main `6dac6b3e2dbe314e1fee6ca8ca0a2b71496d0434`. The repository `AGENTS.md` and the full unit `ENTRY.md` were read at the start. Only this new note was written. The statements below are exploratory written derivations on the original model and its specified finite cutting graphs; they have not undergone an independent audit.

## 1. Result and the change in summation order

The remaining weighted-current integral in [interface-survival.md](interface-survival.md), (IS21), was restricted to insertion sites outside balls of radius approximately \(P(t)^{-1/6}\) around individual interface edges. Here an exact identity pays a substantially larger region: sum all active interface edges first, then integrate their common coupling parameter. For each insertion site this gives an actual magnetization increment, bounded by the homogeneous magnetization.

As a consequence, the entire layer within normal distance
\[
R(t)=P(t)^{-1/3}
\]
of the interface, with all tangential locations included, costs at most
\[
\boxed{C P(h)^{2/3}/L}
\tag{ID1}
\]
after summing every dyadic gluing scale starting at \(L\). The same estimate covers the union of the boundary layers of both children, including their exterior free faces. Thus retained insertions have a full homogeneous neighborhood of radius \(R(t)\) inside one child. No insertion-site supremum replaces the current covariance weights.

There is a second useful length,
\[
u(t)=\frac{\sqrt{P(t)}}t.
\tag{ID2}
\]
Finite-volume GHS and the critical infrared bound show that all child-boundary layers of thickness \(\eta u(t)\), summed over every gluing scale and every \(0<t\le h\), cost at most \(C\eta P(h)\). This holds for any fixed \(0<\eta\le1\). In particular it pays, with the same bound, all scales too small to contain such a bulk insertion.

Combining these estimates with the previous weak-coupling bound and a direct moving upper scale cutoff produces the finite bulk-current integral in Section 6. Its complement has relative cost
\[
C\bigl(q^{-1}+\kappa+\eta+\delta+Q^{-1}\bigr)
\quad\text{when }L=\lceil qR(h)\rceil.
\tag{ID3}
\]
The former separate \(CL^{-3}\) small-field error is unnecessary: the new bulk-core condition itself excludes fields whose pressure length exceeds the active component size.

These are actual bounds on discarded response regions. An upper bound on the retained bulk-current integral is still missing. In particular a small cost for a boundary layer is not an exponential-decay statement for the response beyond that layer.

## 2. Finite graphs and the exact summed response

Use precisely the finite paired rectangles of (IS2)--(IS5). At scale \(\ell=2^kL\), the step \(j\in\{1,2,3\}\) joins two identical free children \(A\) and \(B\) into
\[
Q_{\ell,j}=\{0,\ldots,2\ell-1\}^{j}
             \times\{0,\ldots,\ell-1\}^{3-j}.
\]
The active face is \(\Pi_{\ell,j}\). Internal edges of each child have coupling \(\beta_c\); active edges have coupling \(s\beta_c\), \(0\le s\le1\); exterior edges are absent. Every child side length is between \(\ell\) and \(2\ell\), and
\[
|\Pi_{\ell,j}|/|Q_{\ell,j}|=1/(2\ell).
\]

All site means and covariances below belong to this actual finite graph at uniform field \(t\). For an active edge \(e=\{x,y\}\), write
\[
R_{e,z}(s,t)
=\operatorname{Cov}_{s,t}(\sigma_x\sigma_y,\sigma_z)\ge0.
\]
The inequality is ordinary GKS. Differentiation of a finite partition function gives, for every site \(z\),
\[
\boxed{
\beta_c\sum_{e\in\Pi_{\ell,j}}R_{e,z}(s,t)
=\partial_s m_z(s,t),\qquad
\beta_c\int_0^1\sum_eR_{e,z}(s,t)\,ds
=m_z(1,t)-m_z(0,t).
}
\tag{ID4}
\]
At \(s=0\), \(m_z(0,t)\) is the mean in the isolated child containing \(z\); it is not set to zero. The difference in (ID4) is nonnegative. Adding ferromagnetic edges and enlarging to the original homogeneous lattice gives
\[
0\le m_z(1,t)-m_z(0,t)\le M(t).
\tag{ID5}
\]

There is also a uniform finite-size bound. GHS along the uniform field and the zero-field infrared estimate give
\[
m_z(1,t)
\le t\sum_{w\in Q_{\ell,j}}G_{Q_{\ell,j},0}^{\rm f}(z,w)
\le C t\ell^2.
\]
The last inequality follows by GKS comparison with the original critical covariance \(G(w-z)\le C/(1+|w-z|)\), summed over a set of diameter \(O(\ell)\). Hence
\[
\boxed{
0\le m_z(1,t)-m_z(0,t)
\le\min\{M(t),Ct\ell^2\}.
}
\tag{ID6}
\]
No covariance of a weakened graph has been assigned a translation-invariant Fourier multiplier.

For the step pressure gain \(g_{\ell,j}\) defined in (IS4), the same identities yield
\[
g'_{\ell,j}(t)
=\frac1{|Q_{\ell,j}|}\sum_z
       [m_z(1,t)-m_z(0,t)]\ge0,
\qquad
g_{\ell,j}(0)=0.
\tag{ID7}
\]
At fixed \(h,L\), the already established nonnegative telescoping series is
\[
P(h)-p_L^{\rm f}(h)
=\sum_{k\ge0}\sum_{j=1}^3g_{2^kL,j}(h).
\tag{ID8}
\]
Thus all restrictions below are restrictions of the positive response measure
\[
\frac{\beta_c}{|Q_{\ell,j}|}
 R_{e,z}(s,t)\,ds\,dt.
\tag{ID9}
\]
This supplies the needed Tonelli justification for sums depending on the integration field.

## 3. A boundary-layer response estimate

For each child let its depth function be the lattice \(\ell^\infty\)-distance to its complement. For \(z\in A\cup B\), write \(d(z)\) for the depth in its own child. A site with \(d(z)>a\) has its \(\ell^\infty\)-ball of radius \(a\) inside that child. Define
\[
Z_{\ell,j}(a)=\{z:d(z)\le a\},\qquad a>0.
\]
Counting rectangular layers gives
\[
\frac{|Z_{\ell,j}(a)|}{|Q_{\ell,j}|}
\le C\min\{1,a/\ell\}.
\tag{ID10}
\]
For 0<a<1 the set is empty, so the same bound holds. One may instead use only the layers adjacent to the active plane; (ID10) still holds. The union of all child faces is useful because it leaves bulk insertion sites. All tangential coordinates are counted in (ID10).

Let \(a(t)>0\) be any measurable thickness, independent of \(s\), and let \(\mathcal B_L[a](h)\) denote the response (ID9), summed over all \(\ell=2^kL\), all three steps, all active edges, all \(s\in[0,1]\), all \(0<t\le h\), and insertions in \(Z_{\ell,j}(a(t))\). Equations (ID4), (ID6), and (ID10) imply
\[
\mathcal B_L[a](h)
\le C\int_0^h a(t)
   \sum_{k\ge0}
   \min\left\{\frac{M(t)}{2^kL},\ t\,2^kL\right\}\,dt.
\tag{ID11}
\]
The factor \(a/\ell\) may exceed one; using it only enlarges this upper bound. For fixed \(t\), split the geometric sum at
\(\lambda(t)=\sqrt{M(t)/t}\). Below \(\lambda\), sum \(t\ell\); above it, sum \(M/\ell\). If the initial \(L\) already exceeds \(\lambda\), only the decreasing sum is needed. This proves
\[
\boxed{
\mathcal B_L[a](h)
\le C\int_0^h a(t)
       \min\left\{\frac{M(t)}L,\sqrt{tM(t)}\right\}\,dt.
}
\tag{ID12}
\]
Uniform constants absorb the fixed infrared constant in (ID6). No assertion about current intersections is used.

Choose a small fixed \(h_0\) such that \(P(t)\le1\) for \(0<t\le h_0\). Then \(R(t)\ge1\). Taking \(a(t)=1+\lceil R(t)\rceil\), its integer shifts are bounded by a constant times \(R(t)\). The first part of (ID12) gives
\[
\begin{aligned}
\mathcal B_L[1+\lceil R\rceil](h)
&\le\frac C L\int_0^h M(t)P(t)^{-1/3}\,dt\\
&=\frac{3C}{2L}P(h)^{2/3}.
\end{aligned}
\tag{ID13}
\]
The integral is improper at zero and converges by the displayed substitution \(dP=M\,dt\). This proves (ID1) on the full field range. It does not require a separate estimate for \(R(t)>\ell\); in that case the boundary layer covers the whole component, and the same positive bound applies.

The retained insertion-to-edge distance is now at least the pressure length, up to the explicit integer convention, rather than its square root. In addition, the retained insertion has an unchanged homogeneous neighborhood of that radius in every spatial direction.

## 4. A second paid thickness, and an optional scale-dependent one

The scalar GHS consequences already used in this unit are
\[
P(t)\le tM(t)\le2P(t).
\tag{ID14}
\]
In particular \(u(t)\le\lambda(t)\le\sqrt2u(t)\). Apply the second part of (ID12) to the additional thickness \(\eta u(t)\). Since
\[
\eta u(t)\sqrt{tM(t)}
=\eta\sqrt{\frac{P(t)M(t)}t}\le\eta M(t),
\]
the added response costs at most \(C\eta P(h)\). To absorb integer shifts and combine the two bounds, set
\[
a_\eta(t)=1+\left\lceil\max\{R(t),\eta u(t)\}\right\rceil.
\]
It is bounded by a constant times \(R(t)+\eta u(t)\). By (ID12), or by a union of the two layers,
\[
\boxed{
\mathcal B_L[a_\eta](h)
\le C\left[\frac{P(h)^{2/3}}L+\eta P(h)\right].
}
\tag{ID15}
\]
The constants are uniform for \(0<\eta\le1\). In particular every retained insertion satisfies \(d(z)>\eta u(t)\), and hence the active scale must exceed \(\eta u(t)\). This is stronger than excluding only the small component sizes.

For comparison, the component-size exclusion also follows directly from (ID7):
\[
\begin{aligned}
\int_0^h\sum_{\substack{k,j:\,2^kL\le\eta u(t)}}
g'_{2^kL,j}(t)\,dt
&\le C\int_0^h t\,\eta^2u(t)^2\,dt\\
&\le C\eta^2P(h).
\end{aligned}
\tag{ID16}
\]
The first line uses the increasing geometric sum of \(t\ell^2\); the second uses \(P(t)/t\le M(t)\). This pays the actual mixed scale/field region, not just a bound at the final field.

A related scale-dependent version can force the insertion farther into large components. For fixed \(0\le\theta<1\), take
\[
a_{\ell,\theta}(t)=1+\left\lceil
\ell^\theta R(t)^{1-\theta}\right\rceil.
\]
Equations (ID4)--(ID5) and layer counting, followed by the convergent sum of \(\ell^{\theta-1}\), give
\[
\boxed{
\mathcal B_L[a_{\ell,\theta}](h)
\le C_\theta L^{\theta-1}P(h)^{(2+\theta)/3}
=C_\theta P(h)
       \left(\frac{R(h)}L\right)^{1-\theta}.
}
\tag{ID17}
\]
Indeed the field integral is
\(\int_0^h M(t)P(t)^{-(1-\theta)/3}dt
 =3P(h)^{(2+\theta)/3}/(2+\theta)\).
The constants need not remain bounded as \(\theta\uparrow1\). We use \(\theta=0\), together with (ID15), in the main finite reduction below.

## 5. Two more direct restrictions of the positive response

### 5.1 A moving upper scale cutoff

GHS gives, including repeated labels,
\[
R_{e,z}(s,t)
\le m_y(s,t)C_{s,t}(x,z)
    +m_x(s,t)C_{s,t}(y,z).
\]
Concavity of each finite-graph mean along the uniform field, with its zero-field mean zero, gives
\(t\sum_z C_{s,t}(x,z)\le m_x(s,t)\).
Consequently
\[
\sum_z R_{e,z}(s,t)
\le\frac{2m_x(s,t)m_y(s,t)}t
\le\frac{2M(t)^2}t,
\qquad
g'_{\ell,j}(t)\le C\frac{M(t)^2}{t\ell}.
\tag{ID18}
\]
The face-to-volume ratio is essential in the second bound. At any fixed \(t\), sum only over \(\ell>Q u(t)^2\). The decreasing dyadic sum and (ID14) give
\[
\sum_{\substack{k,j:\,2^kL>Q u(t)^2}}
g'_{2^kL,j}(t)
\le C\frac{M(t)^2}{tQ u(t)^2}
=C\frac{tM(t)^2}{QP(t)}
\le\frac{C}{Q}M(t).
\]
Thus
\[
\boxed{
\int_0^h\sum_{\substack{k,j:\,2^kL>Q u(t)^2}}
g'_{2^kL,j}(t)\,dt\le C P(h)/Q.
}
\tag{ID19}
\]
This is a bound on the actual moving scale region. It uses neither a homogeneous endpoint replacement for an energy derivative nor the signed inverse decomposition.

### 5.2 A common lower field cutoff

For \(0<\delta<1\), positivity and (ID8), now evaluated at \(\delta h\), give the exact bound
\[
\boxed{
\int_0^{\delta h}\sum_{k,j}g'_{2^kL,j}(t)\,dt
=P(\delta h)-p_L^{\rm f}(\delta h)
\le P(\delta h)\le\delta P(h).
}
\tag{ID20}
\]
This removes the same small relative field interval at every scale simultaneously. The last inequality is convexity of \(P\) and \(P(0)=0\).

The remaining scale set is finite at fixed \(h\). Indeed (ID14) implies that \(P(t)/t^2\) is nonincreasing in \(t\). For \(\delta h\le t\le h\), convexity also gives
\[
u(h)\le u(t)\le\delta^{-1/2}u(h).
\tag{ID21}
\]
Therefore the retained upper bound \(\ell\le Q u(t)^2\) implies
\(\ell\le H_{h,\delta,Q}:=Q\delta^{-1}u(h)^2<\infty\).

## 6. The improved finite bulk-current integral

Keep the weak-coupling parameter \(0<\kappa\le\kappa_0\) from (IS12)--(IS14). Keep also the final-field strip width from (IS18),
\[
\varepsilon_h=
\min\left\{\tfrac12,\frac{P(h)^{2/3}}{M(h)^2}\right\}.
\]
The old estimates pay all responses with \(s\le\kappa/\ell\), over all fields and scales, at cost \(C\kappa P(h)\), and all responses with \(s\ge1-\varepsilon_h\) at cost \(CP(h)^{2/3}/L\). For these finite rectangles the scalar weak-band estimate also follows directly from (ID6), as independently recorded in the concurrent (TF41) cited in Section 8: GKS gives \(m_e(s,h)\le\min\{M(h),Ch\ell^2\}\) for every \(s\), so the coupling width and face-to-volume factor bound one step by \(C\kappa\min\{M(h)^2/\ell^2,h^2\ell^2\}\). Its geometric sum, split at \(\sqrt{M(h)/h}\), is at most \(C\kappa hM(h)\le C'\kappa P(h)\). Thus the scalar payment used here requires no additional DSS input; the stronger half-graph boundary inequality (IS10) retains its own DSS-based proof.

For \(z\) distinct from the edge endpoints, retain the exact current identity (IC6)/(IS7):
\[
\mathcal R_{e,z}(s,t)
=m_y C(x,z)a(x,z;y)+m_x C(y,z)a(y,z;x)
=R_{e,z}(s,t).
\tag{ID22}
\]
The factor \(a\in[0,1]\) is the original ghost-free current-deletion magnetization ratio. Every factor here is evaluated on \(G_{\ell,j,s}\) at field \(t\). Define
\[
\begin{aligned}
\mathcal W^{\rm bulk}_{L,h}
=\sum_{\substack{k\ge0:\,\ell=2^kL\le H_{h,\delta,Q}}}
\sum_{j=1}^3\frac{\beta_c}{|Q_{\ell,j}|}
\int_{\delta h}^{h}dt\;
\mathbf1_{\{\ell\le Q u(t)^2\}}
\int_{\kappa/\ell}^{1-\varepsilon_h}ds
\sum_{e\in\Pi_{\ell,j}}
\sum_{\substack{z\in Q_{\ell,j}:\,d(z)>a_\eta(t)}}
\mathcal R_{e,z}(s,t).
\end{aligned}
\tag{ID23}
\]
An empty coupling interval contributes zero. The insertion condition ensures distinct endpoints and a full homogeneous lattice neighborhood inside one child. In particular it removes all earlier near-edge insertions, while retaining the actual covariance weights for every surviving site.

There is no separate lower integration endpoint \(P^{-1}(\ell^{-3})\). If \(R(t)\ge\ell\), every site lies in the removed layer, so (ID23) is empty at that scale and field. The same applies if \(\eta u(t)\ge\ell\). Thus the earlier small-field condition and the lower mixed scale cutoff are automatic geometric consequences.

Cover the complement of (ID23) in the positive measure (ID9) by the boundary layers, weak couplings, final strong strip, low fields, and moving upper scales. Overlaps only enlarge the bound. Equations (ID15), (ID19), (ID20), and the cited weak/strong bounds prove
\[
\boxed{
0\le P(h)-p_L^{\rm f}(h)-\mathcal W^{\rm bulk}_{L,h}
\le C\left[
\frac{P(h)^{2/3}}L
 +(\kappa+\eta+\delta+Q^{-1})P(h)
\right].
}
\tag{ID24}
\]
This controls the discarded part itself. It has no independent \(L^{-3}\) error and no unpaid small-field survival assumption.

For \(L=\lceil qR(h)\rceil\), choose \(q,Q\) sufficiently large and \(\kappa,\eta,\delta\) sufficiently small, all fixed before \(h\downarrow0\), so that the relative right side is at most \(1/4\). Then
\[
\boxed{
p_L^{\rm f}(h)\ge\tfrac12P(h)
\quad\text{or}\quad
\mathcal W^{\rm bulk}_{L,h}\ge\tfrac14P(h).
}
\tag{ID25}
\]
As before, the first alternative pays a pressure-normalized variance floor through the actual local-source/GHS comparison. If it fails, the second alternative now locates the missing pressure in genuinely bulk source insertions, at fields comparable to \(h\), in a finite family of explicitly specified rectangles.

All statements were finite before the positive dyadic series was exhausted. The exhaustion is at fixed \(h,L\). Formula (ID23) is already a finite scale sum. Its parameters are held fixed before taking any small-field limit.

## 7. What the improvement does and does not screen

The new mechanism is collective: for one insertion site, summing all interface bonds and integrating their coupling pays the response by a single magnetization increment. A per-edge covariance bound loses that budget. This accounts for the enlargement from the earlier radius \(\sqrt{R(t)}\) to a full pressure-length layer with unrestricted tangential coordinates. The strengthened form also creates a homogeneous bulk neighborhood of radius \(\eta u(t)\).

The two radii have an exact amplitude comparison. For the diagnostic \(B(t)=P(t)/t^{6/5}\) from (IS27),
\[
\boxed{\frac{u(t)}{R(t)}=B(t)^{5/6}.}
\tag{ID26}
\]
Thus when \(B\) is large, (ID15) removes a layer much thicker than the pressure length while keeping an arbitrarily small fixed pressure cost through the choice of \(\eta\). This is consistent with the actual infrared collapse diagnostic (IS28): it locates the residual response at longer spatial separations; it does not disprove such collapse.

For surviving terms, the finite rectangle size and the source depth satisfy
\[
\eta u(t)<\ell\le Q u(t)^2,
\qquad
d(z)>\max\{R(t),\eta u(t)\},
\qquad \delta h\le t\le h,
\tag{ID27}
\]
with harmless integer strengthening in the actual definition. This is useful geometry for a subsequent current-intersection or boundary-propagation estimate. It does not provide a uniform bound on \(\ell/R(h)\), since neither \(u(h)/R(h)\) nor the remaining upper-to-lower scale ratio is known to stay bounded. The number of retained dyadic scales may still diverge.

In particular, nothing above bounds the deletion survival ratio at every intermediate coupling, and it does not replace the covariance-weighted current sum by a supremum. The obstruction at \(s=0\) in (IS26) retains its stated scope. The new bounds are compatible with a positive bulk-current budget and therefore stop short of the desired pressure noncollapse or scale-tightness theorem.

The concrete next geometric problem is narrower: estimate the actual weighted survival contribution when the distant source sits in an unchanged bulk box of radius at least \(\max\{R(t),\eta u(t)\}\), the field is comparable to the final field, and only the specified intermediate interface couplings remain. This note pays the reduction to that regime; the survival estimate inside it is still open.

## 8. Inputs and attribution

The finite gluing path and pressure telescope are from [interface-allocation.md](interface-allocation.md) and (IS2)--(IS5). The exact ghost-current representation is (IC5)--(IC6) of [interface-current.md](interface-current.md). The actual weak-coupling boundary estimate, the strong-strip bound, and the earlier finite-region comparison are (IS9)--(IS25) of [interface-survival.md](interface-survival.md). Its public input is Ding--Song--Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Corollary 1.3; no stronger covariance-ordering statement is used here.

Concurrent comparison: session 1's [magnetic-interface-02.md at main 938e0e7](https://github.com/TheorySwampland/ising-model-cache/blob/938e0e7dfd1dc2bce65dcb9296a7456289573e51/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/magnetic-interface-02.md) was read in full without modifying that unit. Its (TF5)--(TF9) gives the exact joint field/scale production law and the same terminal-field removal as (ID20); its (TF23)--(TF27) retains the actual susceptibility weights in an exact magnetization-square clock. This clock also represents (ID23) after replacing the far-site indicator by the bulk-core indicator and keeping its field, scale, and coupling restrictions. The additional estimates here are the whole-interface boundary-layer budget (ID12)--(ID15) and the moving upper scale bound (ID19), which sharpen the spatial restrictions of its finite truncations while preserving those weights. Its (TF41) also records the scalar finite-rectangle weak-band proof used above. Neither note proves the remaining weighted survival upper bound; no priority claim is made for overlapping reductions.

The new whole-interface and layer estimates use only finite differentiation, GKS/GHS, elementary rectangular counting, the previously adopted critical infrared bound, and nonnegative summation. The moving upper scale estimate (ID18)--(ID19) was supplied by the research lead during this continuation and is derived explicitly above. No other unit or frozen source was modified, and no new specialized literature theorem is assumed for the remaining far-current geometry.
