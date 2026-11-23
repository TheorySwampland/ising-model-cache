# Partial cooling outside a prescribed thin layer

This proves a partial-cooling estimate in the actual source law. A
prescribed layer is kept at the original critical coupling while only its
exterior edges are cooled. The correlation in this inhomogeneous model
still has a controlled same-source attenuation. It gives both a lower
tail for native mass outside the layer and a vanishing positive-score
cost for an explicit near-containment class.

This addresses a concrete case of the partial-cooling obstruction in
[native-energy.md](native-energy.md). Whole-component containment is not
substituted for outside mass. The new tool is an entrywise positive
resolvent bound obtained from the Lebowitz differential inequality;
it is proved and used below. No reflection positivity or MMS monotonicity
is assumed for the inhomogeneous model.

## Parameters and homogeneous input

Work on the bounded-height SQ branch, with \(0<s\le s_*\) for a fixed sufficiently small \(s_*>0\). Write \(G_s\) and \(\chi_s\) for the
homogeneous free correlations and susceptibility at
\[
 t_s=e^{-s}t_c,\qquad \beta(s)=\operatorname{arctanh}t_s,\qquad
 \delta_s=\beta_c-\beta(s)\asymp s.
\]
The already proved inputs are TS1/TS6 and the homogeneous MMS estimate
used in [native-source-attenuation.md](native-source-attenuation.md):
\[
\begin{aligned}
 G_s(x,y)&\le
 C\min\{(1+|x-y|)^{-3/2},
                   \chi_s(1+|x-y|)^{-3}\},\\
 \chi_s&\le C s^{-1}\log(2/s).
\end{aligned}
 \tag{PC1}
\]
All norms below can be Euclidean or sup norm, with fixed changes in
constants. The sources remain in the original separated sector,
\[
 |a-c|\asymp R,\qquad G_c(a,c)\asymp h_R\asymp R^{-3/2}.
 \tag{PC2}
\]

Let \(A\) be a predetermined set of vertices. Define the warm-edge set
\(F_A\) to consist of edges with both endpoints in \(A\). Keep their
coupling at \(\beta_c\), and set all other couplings to \(\beta(s)\).
Denote the resulting free two-point function by \(G^{A,s}\).
For a complete original native record \((S,\xi)\), put
\[
 M_{\rm out}^{A}=|\xi\setminus F_A|.
 \tag{PC3}
\]
This counts crossing edges as cold edges as well as edges entirely
outside \(A\). The set \(A\) can depend on the prescribed source marks;
it must not be selected after seeing the native record without a
separate counting argument.

## A positive matrix comparison for warming selected edges

First use a finite free graph \(H\). Let \(G_\lambda^H\) have coupling
\(\beta(s)+\lambda\delta_s\) on \(F_A\cap E(H)\) and \(\beta(s)\)
elsewhere. Set the symmetric matrix
\[
 B_{xy}=\delta_s\,\mathbf1_{\{\{x,y\}\in F_A\cap E(H)\}}.
\]
The zero-field Lebowitz inequality gives, entrywise,
\[
 \frac{d}{d\lambda}G_\lambda^H
 \le G_\lambda^H B G_\lambda^H.
 \tag{PC4}
\]
Indeed differentiation sums the bond covariances and the two crossed
products are exactly the two orientations in the matrix product.
The diagonal derivative is zero and also satisfies this upper bound.

Let \(K_0=G_0^H\). Whenever the following series converges, define
\[
 K_\lambda=K_0+\sum_{n\ge1}\lambda^n
                 K_0(BK_0)^n.
\]
It solves \(K_\lambda'=K_\lambda B K_\lambda\) and has nonnegative
entries. The map \(K\mapsto KBK\) is order preserving on nonnegative
matrices. The finite-dimensional differential comparison therefore gives
\(G_\lambda^H\le K_\lambda\). One can justify the comparison directly by
applying Gronwall to the positive parts of the entries of
\(G_\lambda^H-K_\lambda\) on any compact interval where \(K_\lambda\)
exists. This also handles entries initially equal to zero.

Define
\[
 \Sigma_s(A)=\sup_x\sum_{y\in A}G_s(x,y),\qquad
 q=6\delta_s\Sigma_s(A).
 \tag{PC5}
\]
For \(q<1\), every term with \(n\) warming edges has a row-sum bound
\(q^n\) when its final homogeneous correlation is bounded by one.
The relevant matrix powers live on \(A\); the global row sum
\(\delta_s\chi_s\) is not required to be small.
Thus the series is finite at \(\lambda=1\), uniformly in the outer graph.
GKS bounds \(G_0^H\) by the homogeneous \(G_s\). Passing to free volume
gives
\[
 \boxed{\quad
 G^{A,s}(a,c)\le
 G_s(a,c)+\sum_{n\ge1}
     [G_s(B_sG_s)^n](a,c),\qquad
 (B_s)_{xy}=\delta_s\mathbf1_{\{\{x,y\}\in F_A\}},
 \quad}
 \tag{PC6}
\]
where all the infinite sums converge as nonnegative series.
Summing the last endpoint also gives
\(\sup_a\sum_cG^{A,s}(a,c)\le\chi_s/(1-q)\).
The warm layer therefore does not create an infinite susceptibility
in the parameter range used here.

There is a useful spatial bound that does not assume translation
invariance of \(G^{A,s}\). Fix \(q\le q_0<1\) and let \(d=|a-c|\).
A word with \(n\) warming edges contains \(n+1\) homogeneous
correlation jumps. If \(n\le d/2\), some jump has length at least
\(d/[2(n+1)]\). PC1 bounds that factor by
\(C\chi_s(n+1)^3/(1+d)^3\).
After cutting the word at that factor, summing the two remaining
chains costs at most \(q^n\). Summing over the \(n+1\) choices of
the long jump gives
\[
 [G_s(B_sG_s)^n](a,c)
 \le \frac{C\chi_s}{(1+d)^3}(n+1)^4q^n
 \qquad(n\le d/2).
\]
For \(n>d/2\) the bound \(q^n\) suffices. Its total is exponentially
small in \(d\) and is bounded by \(C_{q_0}\chi_s/(1+d)^3\).
Consequently
\[
 \boxed{\quad
 G^{A,s}(a,c)\le
        \frac{C_{q_0}\chi_s}{(1+|a-c|)^3},
 \qquad 6\delta_s\Sigma_s(A)\le q_0<1.
 \quad}
 \tag{PC7}
\]
This is the pointwise estimate needed for the actual source denominator.

## The warm layer satisfies the perturbative condition

Let
\[
 A=\{x\in\mathbb Z^3:|\nu\cdot x-b|\le w\},\qquad
 |\nu|=1,\quad w\ge1.
\]
The orientation and offset are arbitrary. A unit radial shell of radius
\(r\) meets this layer in at most \(C(w+1)(r+1)\) lattice vertices,
uniformly in its center. To see the count, cover the vertices by unit
cubes and enlarge the shell and the layer by fixed constants. The
volume of a spherical shell intersected with a layer of thickness
\(O(w+1)\) has the claimed bound; for \(r\lesssim w+1\) the full-shell
bound is even smaller.

Combining this count with PC1, and splitting at
\(r=\chi_s^{2/3}\), gives
\[
\begin{aligned}
 \Sigma_s(A)
 &\le C(w+1)\left[
       \sum_{r\le\chi_s^{2/3}}r^{-1/2}
       +\chi_s\sum_{r>\chi_s^{2/3}}r^{-2}\right]\\
 &\le C(w+1)\chi_s^{1/3}.
\end{aligned}
 \tag{PC8}
\]
The on-site contribution is absorbed since \(\chi_s\ge1\).
The same bound holds for any subset of this layer.
For a prescribed union of layers one can replace \(w+1\) by
the sum of their widths plus one for each layer.

Equations PC1, PC5 and PC8 show that PC7 applies whenever
\[
 C(w+1)s^{2/3}[\log(2/s)]^{1/3}\le q_0.
 \tag{PC9}
\]
This is a smallness condition for the actual warming perturbation,
not for a fictitious uniformly cooled replacement of the original model.

## Native mass outside the warm layer

The inhomogeneous native Laplace comparison also retains the original
source normalization. In a finite free graph, the probability ratio
of a complete record at the warm-layer model and at criticality is
\[
 \frac{Q^{A,s}(S,\xi)}{Q_0(S,\xi)}
 =\frac{G_c(a,c)}{G^{A,s}(a,c)}
   e^{-sM_{\rm out}^{A}}\,
       \frac{A_{c,S}}{A_{A,s,S}}.
\]
Insertion factors increase with each edge coupling, so the last ratio
is at least one. This is the same vacuum-domain comparison used for
complete-record containment, now applied to partial cooling.
Summing the ratio yields
\[
 \boxed{\quad
 E_0^{ac}e^{-sM_{\rm out}^{A}}
       \le\frac{G^{A,s}(a,c)}{G_c(a,c)}.
 \quad}
 \tag{PC10}
\]
For fixed \(R,A,s\), the original complete native laws converge in total
variation by the inherited free-exhaustion result. The exponential is
bounded, so PC10 passes to the infinite exterior. No unbounded
exponential change of measure is interchanged with that limit.

From PC1, PC2 and PC7,
\[
 \boxed{\quad
 Q_0^{ac}(M_{\rm out}^{A}\le m)
 \le
 \min\left\{1,\,
 C e^{sm}\frac{h_R\log(2/s)}{s}\right\}
 \quad\hbox{under PC9}.
 \quad}
 \tag{PC11}
\]
Uniformity in the marks gives the same estimate for the fixed original
source mixture. If \(A=A(a,c)\), choose it after the marks are fixed and
before the native record is sampled. The critical mark prior remains
unchanged.

Apply PC11 at precisely the main attenuation
\(s=u_R=Lh_R\log R\). For a sufficiently small fixed \(c_L>0\), PC9
holds for every
\[
 w+1\le c_L\frac{R}{\log R}.
\]
The resulting estimate is
\[
 Q_0^{ac}\left(
 M_{\rm out}^{A}\le\frac{a}{h_R\log R}\right)
       \le \frac{C}{L}e^{La}.
 \tag{PC12}
\]
Choose \(L\) large and then \(a>0\) small. This gives a fixed positive
probability, as close to one as desired by these fixed choices, of
at least \(a/(h_R\log R)\) native edges outside the prescribed warm layer.
The estimate permits arbitrary excursions; it is not an event that the
whole component stays in a graph mask.

Each cold native edge touches \(S\setminus A\), so
\(M_{\rm out}^{A}\le6|S\setminus A|\).
Moreover, OD7 gives
\[
 Q_0\!\left(|D^{\rm pair}|
       \ge\frac{a}{12h_R\log R}\right)
       \le C_a q_R^{-1}=o(1).
\]
Thus on the event in PC12's complement, except for an \(o(1)\)
probability loss, the retained \(T^{\rm pair}\) still has at least
\(a/(12h_R\log R)\) vertices outside \(A\).
This applies the new partial-cooling tool to the actual retained set
used in OD12. To add a localization event of probability \(p_*\),
subtract the upper probability in PC12 and the \(o(1)\) loss; no
unproved localization probability is asserted.

## A near-containment class has vanishing original score cost

Keep the target score at its original value
\(X_R=u_RM-C_{u_R}(S)\), \(u_R=Lh_R\log R\).
For this probability test only, choose the auxiliary partial cooling
\[
 s_R=h_R(\log R)^3,\qquad m_R=s_R^{-1},\qquad
 w_R+1\le c\,\frac{R}{(\log R)^{7/3}},
 \tag{PC13}
\]
with fixed sufficiently small \(c\). PC9 holds, and PC11 gives
\[
 Q_0(M_{\rm out}^{A}\le m_R)\le C(\log R)^{-2}.
\]
On \(E_R=\{S\subset W_R,N\le b_0/h_R\}\),
\((X_R)_+\le3Lb_0\log R\). Therefore
\[
 \boxed{\quad
 E_0\!\left[\mathbf1_{E_R}
           \mathbf1_{\{M_{\rm out}^{A}\le m_R\}}(X_R)_+\right]
       \le \frac{C_{L,b_0}}{\log R}\longrightarrow0.
 \quad}
 \tag{PC14}
\]
The same is true for any fixed finite number of prescribed layers,
including source-dependent choices made before sampling the record.
This pays a class with as many as \(R^{3/2}/(\log R)^3\) exterior
native edges, not only records completely contained in a layer.
The auxiliary \(s_R\) bounds the probability of that class; it does
not replace \(u_R\) or the critical source ratio in SP17 or OD12.

For a larger predetermined catalog, PC11 can be summed with its full
catalog size. No uniform bound over record-adaptive directions follows
from PC14 without that cost. In particular the source-based direction
net for whole containment in
[native-thin-layer.md](native-thin-layer.md) cannot be reused when the
sources may themselves lie outside the layer. Likewise, PC14 is about
the complete \(S\), not a near-containment event imposed only on \(T\).

The results give a new partial-cooling lower tail, retained mass away
from a prescribed plane, and an actual vanishing mean payment.
They do not raise the paid mass scale to \(h_R^{-1}\), prove the
required vacuum heat lower bound, or close the non-Gaussian criterion.

