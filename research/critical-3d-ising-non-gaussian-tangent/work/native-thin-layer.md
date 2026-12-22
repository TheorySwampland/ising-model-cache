# Original-law mean payment for thin native records

This note proves an original-source weighted estimate for a geometric part
of the positive compensation score. On the bounded-height SQ branch, a
native component confined to any slab of width \(w\) has a confinement
cost \(\exp[-cR/(w+1)^2]\). The slab direction may be chosen after seeing
the component. The actual physical source marks reduce that choice to a
one-dimensional deterministic directory, and the same critical source
denominator cancels the terminal two-point prefactor. This pays the full
positive-score mean of such thin records, rather than only exhibiting a
record with a large score.

The result concerns containment of the **complete original component**.
It does not assert a bound on the mass outside a slab, or on the thinness of
only a retained component after pruning. That distinction is essential for
the remaining lower-response problem.

## Setup and result

Use the same separated source sectors and bounded-height SQ subsequence as
in [native-source-attenuation.md, (SA1)–(SA5)](native-source-attenuation.md).
Thus, uniformly in the actual source marks,
\[
 cR\le |a-c|_2\le CR,\qquad
 G_c(a,c)\asymp h_R\asymp R^{-3/2}.
 \tag{WR1}
\]
The global consequence of the SQ past envelope is
\[
 G_c(x,y)\le C_0(1+|x-y|_2)^{-3/2}.
 \tag{WR2}
\]
See [native-vacuum-exterior.md](native-vacuum-exterior.md) for the passage
from an unbounded bounded-height subsequence to this bound at every fixed
distance. In particular (WR2), by GKS, bounds every two-point function in
any deterministic subgraph with free boundary and couplings at most
\(\beta_c\).

Let \(Q_0\) be either the fixed-pair original critical native law, or its
mixture with the unchanged mark prior
\(f(a)g(c)G_c(a,c)/V_c(f,g)\), where \(f,g\ge0\) have support in these
sectors. Write \(\mathscr N=(a,c,S,\xi)\), \(N=|S|\), \(M=|\xi|\), and
\[
 u_R=Lh_R\log R,\qquad
 X_R=u_RM-C_{u_R}^{\infty}(S),\qquad
 E_R=\{S\subset W_R,\ N\le b_0/h_R\},
 \tag{WR3}
\]
with fixed \(L,b_0>0\) and a deterministic guard \(W_R\) of diameter at
most \(C_WR\). Since the vacuum compensator is nonnegative and
\(M\le3N\),
\[
 \mathbf1_{E_R}(X_R)_+\le 3Lb_0\log R.
 \tag{WR4}
\]
For \(w\ge1\), define the after-sample thinness event
\[
 \operatorname{Thin}_w(S)=
 \left\{\inf_{\nu\in\mathbb S^2}
       \left(\max_{x\in S}\nu\cdot x-
             \min_{x\in S}\nu\cdot x\right)\le w\right\}.
 \tag{WR5}
\]
There are constants \(c,C>0\), depending only on the constants in
(WR1)–(WR2) and the guard, such that for \(1\le w\le c_1R\),
\[
 \boxed{\quad
 Q_0\big(S\subset W_R,\operatorname{Thin}_w(S)\big)
 \le \min\left\{1,\ C(1+R/w)
               \exp\left[-\frac{cR}{(w+1)^2}\right]\right\}.
 \quad}
 \tag{WR6}
\]
Consequently the requested original-law mean is paid on this whole class:
\[
 \boxed{\quad
 E_{Q_0}\!\left[
   \mathbf1_{E_R}\mathbf1_{\operatorname{Thin}_w(S)}(X_R)_+
             \right]
 \le C_{L,b_0}\log R\,
      \min\left\{1,(1+R/w)
                \exp\left[-\frac{cR}{(w+1)^2}\right]\right\}.
 \quad}
 \tag{WR7}
\]
In particular this is \(o(1)\) whenever
\(w=w_R\le\sqrt{R/(K\log R)}\), with a sufficiently large fixed \(K\).
Every polylogarithmic width satisfies this condition. Constants in \(K\)
include the fixed enlargement of width needed for the directional
directory; no unrecorded choice of a slab remains in (WR6).

## Whole-component deletion comparison

The comparison itself is inherited from
[native-energy.md](native-energy.md), section “单尺度覆盖尝试”, and its
reference to the complete native-component deletion law. Here is a short
finite proof so that the source normalization in this application is
explicit.

For a finite graph \(H\), let
\(A_{H,c,S}=Z_H^{\rm ev}(t_c)/Z_{H\setminus S}^{\rm ev}(t_c)\).
For every finite admissible complete native record, (CL3) gives
\[
 Q_{H,c}^{ac}(S,\xi)
   =\frac{t_c^{|\xi|}}{G_{H,c}(a,c)A_{H,c,S}}.
 \tag{WR8}
\]
If \(D\subset H\) is a deterministic induced subgraph and \(S\subset D\),
then \(A_{H,c,S}\ge A_{D,c,S}\). Indeed embed both graphs on the same
vertex set, with unused vertices isolated, and increase the missing edge
couplings from zero. If an added edge \(e\) is disjoint from \(S\),
\[
 \partial_{\beta_e}\log A_{H,S}
       =G_H(e)-G_{H\setminus S}(e)\ge0.
\]
If \(e\) meets \(S\), the derivative is
\(G_H(e)-\tanh\beta_e\ge0\), by comparison with the isolated edge.
These formulas follow by differentiating
\(Z^{\rm ev}=Z^{\rm spin}/(2^{|V|}\prod_e\cosh\beta_e)\).
Hence (WR8), summed over the complete records contained in \(D\), yields
\[
 Q_{H,c}^{ac}(S\subset D)
       \le\frac{G_{D,c}(a,c)}{G_{H,c}(a,c)}.
 \tag{WR9}
\]
If no sourced configuration exists in \(D\), both the event and its
numerator vanish. With the same nonnegative source arrays the identical
argument gives \(V_{D,c}(f,g)/V_{H,c}(f,g)\); it does not replace the
physical source denominator by a conditional one.

For any fixed infinite deterministic \(D\subset\mathbb Z^3\), apply
(WR9) to \(D\cap H\). Send free \(H\uparrow\mathbb Z^3\) at fixed
\(R,a,c,D\). The inherited total-variation convergence of the original
complete critical record, and monotone free convergence of the two spin
correlations, give
\[
 Q_c^{ac}(S\subset D)
       \le\frac{G_{D,c}(a,c)}{G_c(a,c)}.
 \tag{WR10}
\]
This passage does not need a new native probability law in the infinite
domain \(D\). For the later application one can first intersect the event
with \(S\subset W_R\); the stronger full-containment bound (WR10) remains
valid.

## A slab contracts on the squared-width scale

Fix an arbitrary unit normal \(\nu\), offset \(s\), and width \(v\ge1\).
Let
\[
 D=\{x\in\mathbb Z^3:s\le\nu\cdot x\le s+v\}.
\]
We prove, uniformly in its direction and offset,
\[
 G_{D,c}(a,c)
 \le C(1+|a-c|_2)^{-3/2}
       \exp\left[-\frac{c|a-c|_2}{(v+1)^2}\right].
 \tag{WR11}
\]
All steps first take place in a finite free subgraph \(D\cap H\); missing
edges at the exterior of \(H\) only reduce the transfer sum.

Let \(z\in D\cap H\), put
\(B=(D\cap H)\cap\{x:|x-z|_2\le\ell\}\), and suppose the target is
outside \(B\). The finite zero-field Simon–Lieb inequality is
\[
 G_{D\cap H,c}(z,c)
 \le \sum_{\substack{x\in B,\ y\in(D\cap H)\setminus B\\x\sim y}}
      t_c\,G_{B,c}(z,x)G_{D\cap H,c}(y,c).
 \tag{WR12}
\]
For example, this is the finite inequality in the proof of Lemma 2.7,
Section 2.5, pp. 19–20 of Duminil-Copin–Tassion,
[their January 2018 author PDF](https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf) (arXiv:1502.03050v3), with field zero.
No translation invariance of \(D\) is needed in that finite inequality.

The number of crossing edges in (WR12) is at most
\(C(v+1)(\ell+1)\), with a constant independent of \(\nu,s,z\).
To see this, put a disjoint unit cube at every possible inner endpoint
\(x\). These cubes lie in a spherical shell about \(z\) with radii
\(\ell\pm C\), intersected with a slab of width at most \(v+C\).
Each section perpendicular to \(\nu\) of this shell has area at most
\(C(\ell+1)\): the area difference of the two concentric disk sections
is bounded by the difference of their squared radii, and the same bound
holds in the polar caps where the inner disk is absent. Integrating over
the enlarged slab proves the count. At most six crossing edges have a
given inner endpoint.

Every such \(x\) satisfies \(|x-z|_2\ge\ell-1\). Therefore (WR2) bounds
the total transfer coefficient in (WR12) by
\[
 \sum_{x\sim y\text{ crossing }B} t_cG_{B,c}(z,x)
       \le C\frac{v+1}{\sqrt\ell}.
 \tag{WR13}
\]
Choose once and for all
\(\ell=\lceil K_0(v+1)^2\rceil\), with \(K_0\) large enough to make
this coefficient at most \(1/2\). The same choice works for every current
center \(z\), every finite free ambient graph, and every slab direction.

Write \(d=|a-c|_2\). Iterate (WR12) only
\(k=\lfloor d/[2(\ell+1)]\rfloor\) times. Each new center is at distance
at most \(\ell+1\) from the preceding center, so all terminal centers
remain at least \(d/2\) from \(c\). Every intermediate target lies outside
the ball to which (WR12) is applied. The total weight of all length-\(k\)
transfer sequences is at most \(2^{-k}\); by (WR2) the last factor is at
most \(C(1+d)^{-3/2}\). This proves (WR11), including \(k=0\) after
adjusting the constant. Then let \(H\) increase to the full lattice.

Keeping the terminal critical factor is useful here. In the source sector
(WR1), dividing (WR11) by the **same** critical \(G_c(a,c)\) gives
\[
 Q_c^{ac}(S\subset D)
   \le C\exp\left[-\frac{cR}{(v+1)^2}\right].
 \tag{WR14}
\]
No factor \(h_R^{-1}\) remains. The squared width arises from the actual
boundary count \(O(v\ell)\) and critical decay \(\ell^{-3/2}\), not from
an assumed correlation-length exponent for an Ising slab.

## A direction chosen from the sampled record

Fix the physical marks \(a,c\), before sampling their native component,
and put \(e=(c-a)/|c-a|_2\). On (WR5), select any normal \(\nu\)
realizing a width at most \(w\); since \(a,c\in S\),
\[
 |\nu\cdot(x-a)|\le w\quad(x\in S),\qquad
 |\nu\cdot e|\le w/|c-a|_2.
 \tag{WR15}
\]
For \(w\le c_1R\), its normalized projection \(\nu_0\) to the great
circle \(\mathbb S^2\cap e^\perp\) is defined and satisfies
\(|\nu-\nu_0|\le Cw/R\). Take a deterministic \(w/R\)-net
\(\{\nu_j\}_{j\le J}\) on this circle, where
\(J\le C(1+R/w)\). This directory depends only on the two marks, not on
the sampled record. For an appropriate member,
\(|\nu-\nu_j|\le Cw/R\). If also \(S\subset W_R\), then
\[
 |\nu_j\cdot(x-a)|
    \le |\nu\cdot(x-a)|+|\nu_j-\nu|\,|x-a|_2
    \le K_Ww\qquad(x\in S).
 \tag{WR16}
\]
Thus the whole component lies in one of the deterministic slabs
\(D_j=\{x:|\nu_j\cdot(x-a)|\le K_Ww\}\).
There is no offset directory: all slabs can be centered at the actual
source \(a\). There is no full two-dimensional sphere directory either:
the other source restricts the normal to within \(O(w/R)\) of its
perpendicular great circle.

Apply (WR14), with width \(2K_Ww\), to each \(D_j\) and sum. This proves
(WR6) for each fixed pair. Average this uniform bound against exactly
\(f(a)g(c)G_c(a,c)/V_c(f,g)\) to obtain the same result for the original
source mixture. Finally (WR4) proves (WR7). All free-volume limits in this
argument occur at fixed \(R,w,a,c\), before the SQ limit.

For a prescribed normal, no directional directory is needed: thinness in
that normal implies containment in the width-\(2w\) slab centered at
\(a\). A fixed finite list of normals therefore obeys (WR6)–(WR7) without
the factor \(1+R/w\), up to the fixed size of the list. In that case
\(w_R\le\sqrt{R/(K\log\log R)}\), for sufficiently large fixed \(K\),
already makes the positive-score contribution \(o(1)\).

## What this pays and what it leaves

The new estimate removes from the remaining positive-score mean every
small original record localized in \(W_R\) whose full spatial support has
width at most \(\sqrt{R/(K\log R)}\) in some direction. It does so under
the original critical source prior and includes the complete after-sample
directional entropy. A pointwise compensation deficit of order \(\log R\)
on such a record is therefore harmless in that mean.

This conclusion uses neither an asserted heat-response lower bound nor
the replacement of the original component by an augmented current.
It is an additional original-law payment available alongside the
near-pair payment in
[native-one-sided-deletion.md, (OD5)–(OD8)](native-one-sided-deletion.md).
The near-pair bound alone does not give a containing slab, so neither
result supplies the other automatically.

Two boundaries are explicit. First, \(T=S\setminus D\) being thin after
pair pruning does not make \(S\) thin: the deleted set may leave every slab
containing \(T\). Second, (WR10) controls zero original edges outside the
domain; it does not control the event that only a small number of edges
lie outside. The latter requires the partial-cooling two-point comparison
identified in the inherited
[native-energy.md](native-energy.md). The specified-layer partial-cooling and near-containment estimate is
proved separately in [native-partial-cooling.md](native-partial-cooling.md).
It does not inherit the after-sample direction choice in WR6. Consequently this note improves the original-law mean
bound on an explicitly defined class, but does not close (SP17)/(OD12)
for the full sparse retained law.

## Source record

The contained-record comparison and its mass-concentration limitation were
read through the GitHub connector from
[native-energy.md at 861c981867f118e95c3e7448ed4e1948f3f7e4f2](https://github.com/TheorySwampland/ising-model-cache/blob/861c981867f118e95c3e7448ed4e1948f3f7e4f2/research/critical-3d-ising-non-gaussian-tangent/work/native-energy.md)
(blob `e48158abb64339527b9869dcce402f722e72e3f7`).
The finite Simon–Lieb inequality is the external input cited after
(WR12). The uniform squared-width contraction, half-distance terminal
factor, marked great-circle directory, and weighted conclusion
(WR6)–(WR7) are derived in this note.
