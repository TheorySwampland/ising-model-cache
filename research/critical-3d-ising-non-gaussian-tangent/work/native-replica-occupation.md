# Native occupation from a two-layer perturbation

The positive matrix series used for partial cooling also gives a different
estimate: a positive exponential moment of the original native occupation
in a finite region. A vertical coupling between two Ising copies has no
linear vacuum cost. Its logarithmic partition cost is bounded by a
quadratic form with kernel \(G_c^2\), while its same-source correlation
stays within a fixed multiple of the original critical value.

This proves concentration bounds strong enough to pay the complete entropy
of a thin layer chosen after seeing the native record, with arbitrary
direction and offset. It gives both actual mass dispersion and an
\(o(1)\) payment for the positive effective score of every retained set
whose mass is substantially concentrated in such a layer. No higher-order
random-current visiting inequality is assumed.

## A positive occupation moment

Use the bounded-height SQ branch and the same separated physical source
sectors as in [native-partial-cooling.md, (PC1)–(PC2)](native-partial-cooling.md):
\[
 G_c(x,y)\le C_0(1+|x-y|)^{-3/2},\qquad
 |a-c|\asymp R,\qquad G_c(a,c)\asymp h_R\asymp R^{-3/2}.
 \tag{PCX1}
\]
Let \(Q_0^{ac}\) be the original single-current native law, with complete
odd component \(S\). A nonnegative finitely supported function \(v\) is
chosen before that component is sampled. Put
\[
 q(v)=\sup_z\sum_xG_c(z,x)v(x),\qquad
 \mathcal B(v)=\sum_{x,y}v(x)G_c(x,y)^2v(y).
 \tag{PCX2}
\]
For every fixed \(q_0<1\),
\[
 \boxed{\qquad
 q(v)\le q_0
 \quad\Longrightarrow\quad
 E_{Q_0^{ac}}\exp\!\left(\sum_{x\in S}v(x)\right)
       \le C_{q_0}\exp\!\left(C_{q_0}\mathcal B(v)\right).
 \qquad}
 \tag{PCX3}
\]
The constants are uniform over the actual marks in the sector. Thus (PCX3)
also holds for the original critical mixture with mark weights
\(f(a)g(c)G_c(a,c)/V_c(f,g)\), for the same nonnegative source arrays.
The function \(v\) may depend on the prescribed marks, but the moment
inequality is first proved conditional on those marks. Record-adaptive
choices below are made only after a deterministic covering and its full
entropy have been paid.

### Exact two-layer identity

First work in a finite free graph \(H\) containing \(a,c\) and
\(A=\operatorname{supp}v\). Take two independent copies of the critical
Ising system and add a vertical coupling \(v(x)\) between their two
copies of each \(x\in A\). Let
\[
 R_H(v)=\frac{Z_H^{\rm two\ layer}(v)}{Z_H^2}
       =\left\langle\exp\sum_xv(x)\sigma_x^{(1)}\sigma_x^{(2)}
                                                    \right\rangle_{H,c}^{\otimes2},
\]
and denote the two-layer correlation by
\(G_H^v(a^{(1)},c^{(1)})\).

For two currents with source sets \(\{a,c\}\) and \(\varnothing\), let
\(\mathscr C\) be all connected components of their total support. The
switching lemma gives the exact finite identity
\[
 \boxed{\quad
 R_H(v)\frac{G_H^v(a^{(1)},c^{(1)})}{G_{H,c}(a,c)}
   =E_{H,c}^{ac,\varnothing}
          \prod_{C\in\mathscr C}\cosh\!\left(\sum_{x\in C}v(x)\right).
 \quad}
 \tag{PCX4}
\]
Indeed expand the vertical interaction as a product of \(\cosh v(x)\)
times a sum over subsets \(B\subset A\). The spin expectation of the
term indexed by \(B\) is
\(G_H(B\mathbin\triangle\{a,c\})G_H(B)\). Dividing by
\(G_{H,c}(a,c)\), switching identifies it with the probability that
every total-current component contains an even number of vertices of
\(B\). On each component the resulting even-subset sum is exactly
\(\cosh(\sum_{x\in C}v(x))\). This proves (PCX4), including sets
\(B\) that contain one or both physical marks.

Let \(K\) be the total-current component containing \(a,c\). Adding the
independent vacuum current is used only for the upper comparison
\(S\subset K\). Positivity of \(v\), \(e^t\le2\cosh t\), and
\(\cosh t\ge1\) give
\[
 E_{Q_{H,c}^{ac}}e^{\sum_{x\in S}v(x)}
 \le 2R_H(v)\frac{G_H^v(a^{(1)},c^{(1)})}{G_{H,c}(a,c)}.
 \tag{PCX5}
\]
In particular this is an upper moment for the original native component;
the target component has not been replaced by the augmented one.

### The vacuum partition cost is quadratic

Interpolate the vertical couplings by \(\lambda v(x)\),
\(0\le\lambda\le1\). Write \(G_H\) for the original critical spin
matrix and
\[
 \mathcal G_0=\begin{pmatrix}G_H&0\\0&G_H\end{pmatrix},\qquad
 \mathcal V=\begin{pmatrix}0&D_v\\D_v&0\end{pmatrix},
 \qquad D_v=\operatorname{diag}(v(x)).
\]
The finite Lebowitz differential inequality and its nonnegative matrix
comparison, exactly as in (PC4)–(PC6), give the entrywise bound
\[
 \mathcal G_\lambda
 \le\sum_{n\ge0}\lambda^n\mathcal G_0(\mathcal V\mathcal G_0)^n.
 \tag{PCX6}
\]
All nontrivial powers live on the finite support of \(v\). Their row sums
are controlled by \(q(v)^n\), so the series converges uniformly over
the outer free graph under the hypothesis of (PCX3).

Let \(G_{H,A}\) be the correlation matrix restricted to \(A\), and set
\(K_H=D_v^{1/2}G_{H,A}D_v^{1/2}\), omitting zero weights if necessary.
It is symmetric positive semidefinite. It is similar to
\(G_{H,A}D_v\), whose row sums are at most \(q(v)\); hence
\(\|K_H\|\le q(v)\). Only odd powers in (PCX6) connect different layers.
It follows that
\[
 \frac{d}{d\lambda}\log R_H(\lambda v)
  =\sum_xv(x)G_H^{\lambda v}(x^{(1)},x^{(2)})
  \le\sum_{m\ge1}\lambda^{2m-1}\operatorname{Tr}K_H^{2m}.
 \tag{PCX7}
\]
The unperturbed cross-layer correlation is zero. Integrating the positive
series therefore gives
\[
\begin{aligned}
 \log R_H(v)
 &\le\sum_{m\ge1}\frac{\operatorname{Tr}K_H^{2m}}{2m}
   =-\frac12\log\det(I-K_H^2)\\
 &\le\frac{\operatorname{Tr}K_H^2}{2(1-q_0^2)}
 \le\frac{\mathcal B(v)}{2(1-q_0^2)}.
\end{aligned}
 \tag{PCX8}
\]
The determinant is a finite-dimensional way of summing the proven
nonnegative majorant. No Gaussian identification of the Ising law is used.

### The original source denominator is preserved

A word in (PCX6) with \(n\) vertical edges has \(n+1\) homogeneous
correlation jumps. Vertical edges have zero displacement in
\(\mathbb Z^3\). Thus some homogeneous jump has length at least
\(|a-c|/(n+1)\), even when \(n>|a-c|\). By (PCX1), this factor is at most
\[
 C(n+1)^{3/2}(1+|a-c|)^{-3/2}.
\]
Cut the word at this factor. Summing the weighted chains on its two sides
costs at most \(q(v)^n\). Summing over the \(n+1\) possible long jumps
shows
\[
 G_H^v(a^{(1)},c^{(1)})
 \le C(1+|a-c|)^{-3/2}
            \sum_{n\ge0}(n+1)^{5/2}q(v)^n
 \le C_{q_0}R^{-3/2}.
 \tag{PCX9}
\]
The same estimate holds for either choice of the terminal layer. For
fixed \(R,a,c\), the free denominator \(G_{H,c}(a,c)\) tends to the
unchanged critical \(G_c(a,c)\asymp R^{-3/2}\). Thus the ratio in
(PCX5) is uniformly bounded once the outer graph is sufficiently large.

Combining (PCX5), (PCX8), and (PCX9) proves (PCX3). The limit is taken at
fixed \(R,v,a,c\). The native complete-record laws converge in total
variation by the inherited free-exhaustion result; the observable in
(PCX5) is bounded by \(e^{\sum_xv(x)}\), since \(v\) has finite support.
There is no interchange of an unbounded record tilt with that limit.

## A regional occupation tail

For a finite nonempty region \(A\), put
\[
 \Sigma(A)=\sup_z\sum_{x\in A}G_c(z,x),\qquad
 B(A)=\sum_{x,y\in A}G_c(x,y)^2,\qquad N_A=|S\cap A|.
\]
Apply (PCX3) with \(v=\varepsilon\mathbf1_A\). Optimizing the exponential
Markov bound over
\(0\le\varepsilon\le q_0/\Sigma(A)\) yields
\[
 \boxed{\quad
 Q_0(N_A\ge n)
 \le C\exp\!\left[-c\min\left\{
                   \frac{n^2}{B(A)},\frac{n}{\Sigma(A)}\right\}\right]
 \qquad(n>0).
 \quad}
 \tag{PCX10}
\]
For example take \(\varepsilon\) to be a sufficiently small fixed
multiple of
\(\min\{n/B(A),1/\Sigma(A)\}\). In the first case its quadratic
partition cost is at most half the linear Markov gain; the same is true
in the second case by the inequality selecting that case. The empty-region
case is immediate. The bound remains uniform in the same source marks
and hence in their unchanged critical mixture.

## A layer selected after sampling

Let \(W_R\) be the fixed guard of diameter at most \(C_WR\), and let
\[
 A(\nu,b,w)=W_R\cap\{x:|\nu\cdot x-b|\le w\},\qquad
 |\nu|=1,\quad1\le w\le R.
\]
The radial shell count used in (PC8) is uniform in the center, offset,
and direction. Together with (PCX1) it gives
\[
 \Sigma(A)\le C(w+1)\sqrt R,\qquad
 B(A)\le CR^2(w+1)\log(w+2).
 \tag{PCX11}
\]
For the second bound, the squared kernel sums to \(O(\log(w+2))\)
over a layer: up to radius \(w+1\) use full three-dimensional shells,
and above that radius use the count \(C(w+1)(r+1)\). The tail is
\(C(w+1)\sum_{r>w+1}r^{-2}=O(1)\). Also
\(|A|\le CR^2(w+1)\). For the first bound the unsquared shell sum inside
distance \(O(R)\) is \(O((w+1)\sqrt R)\); centers farther from the guard
satisfy the same estimate by the total volume and the decay in (PCX1).

Choose a deterministic \(cw/R\)-net of the unit sphere and an offset grid
of mesh \(cw\) through the guard. It has at most
\(C(1+R/w)^3\) entries. Every layer of half-width \(w\), intersected with
the guard, is contained in a catalog layer of half-width \(Cw\). Both
direction and offset may therefore be selected from the sampled record,
provided this actual catalog cost is retained. Equations (PCX10)–(PCX11)
give
\[
\boxed{\quad
 Q_0\left(\sup_{\nu,b}|S\cap A(\nu,b,w)|\ge n\right)
 \le C(1+R/w)^3
 \exp\!\left[-c\min\left\{
 \frac{n^2}{R^2(w+1)\log(w+2)},
 \frac{n}{(w+1)\sqrt R}\right\}\right].
 \quad}
 \tag{PCX12}
\]
The displayed upper bound may always be capped at one. Neither source is
required to lie in the selected layer. This controls how much actual
native mass the layer contains, with arbitrary excursions allowed.

Write \(\Lambda_R=\log R\) and \(\lambda_R=\log\log R\), for large
\(R\). For any fixed \(a>0\) and \(p>0\), choose a sufficiently small
fixed \(c=c(a,p)>0\). Then
\[
 n_R=\frac{a}{h_R\Lambda_R},\qquad
 w_R=c\frac{R}{\Lambda_R^3\lambda_R}
 \quad\Longrightarrow\quad
 Q_0\left(\sup_{\nu,b}|S\cap A(\nu,b,w_R)|\ge n_R\right)
     \le C\Lambda_R^{-p}.
 \tag{PCX13}
\]
Indeed the quadratic exponent is at least
\(c'a^2c^{-1}\lambda_R\), whereas the logarithm of the whole catalog is
\((9+o(1))\lambda_R+O_c(1)\). The linear exponent in (PCX12) is larger
by order \(\Lambda_R^2\). The simpler choice
\(w_R=R/\Lambda_R^4\) gives a polynomially small tail in \(R\).

On the complementary high-probability event, **every** measurable retained
set \(T\subset S\) with \(T\subset W_R\) and \(|T|\ge4n_R\) has at
least \(3|T|/4\) vertices outside every one of these layers. This is a
simultaneous statement: no law of \(T\), stopping rule, or selected
direction is changed. If a native mass/localization event has probability
\(p_*\), the intersection with this new event loses at most
\(C\Lambda_R^{-p}\). A lower bound on \(|T|\) obtained by the existing
small mean deletion budget can be used with this statement in the same
way. No new localization lower bound is presumed.

For the original odd graph there is also a direct edge statement. All
vertices except \(a,c\) have positive even native degree. Thus
\[
 |S\setminus A|\le M_{\rm out}^{A}+1,
 \tag{PCX14}
\]
where \(M_{\rm out}^{A}\) counts native edges with at least one endpoint
outside \(A\). This follows by summing degrees outside \(A\): their sum
is at least \(2|S\setminus A|-2\) and at most \(2M_{\rm out}^{A}\).
Consequently (PCX13), on the corresponding actual mass event, forces a
fixed fraction of the native vertices, and at least that many native
edges up to one, outside **any** adaptively chosen layer of the stated
width. The restriction \(S\subset W_R\) identifies this finite-region
statement with mass outside the full infinite layer.

## Direct payment in the sparse effective score

Let \(T=T(\mathscr N)\subset S\) be any measurable retained set. Use
exactly its retained original odd edges \(M_T\), its actual vacuum
insertion compensator, and the original attenuation:
\[
 u_R=Lh_R\Lambda_R,\qquad
 Y_R=u_RM_T-C_{u_R}^{\infty}(T),\qquad
 E_R=\{S\subset W_R,\ |S|\le b_0/h_R\}.
\]
Since \(C\ge0\) and \(M_T\le3|T|\),
\[
 (Y_R)_+\le3u_R|T|.
 \tag{PCX15}
\]
Fix a fraction \(0<\theta<1\), and define the actual retained-mass
concentration event
\[
 \mathcal L_R(T)=\left\{
       \exists\nu,b:\ |T\cap A(\nu,b,\widetilde w_R)|
                                       \ge\theta|T|\right\},\qquad
 \widetilde w_R=c_{\theta}\frac{R}{\Lambda_R^5\lambda_R}.
 \tag{PCX16}
\]
For sufficiently small fixed \(c_\theta\),
\[
 \boxed{\quad
 E_0\big[\mathbf1_{E_R}\mathbf1_{\mathcal L_R(T)}(Y_R)_+\big]
       \le \frac{C_{L,b_0,\theta}}{\log R}.
 \quad}
 \tag{PCX17}
\]
This estimate is uniform over the rule selecting \(T\); in particular it
applies to the pair-pruned retained set in (OD12).

To prove it, put \(m_R=(h_R\Lambda_R^2)^{-1}\). Apply (PCX12) with
\(n=\theta m_R\), \(w=\widetilde w_R\), choosing the width constant so
that the exceptional probability is at most \(C\Lambda_R^{-3}\).
Its quadratic exponent is now again a sufficiently large multiple of
\(\lambda_R\), and the logarithm of the catalog is
\((15+o(1))\lambda_R\). If \(\mathcal L_R(T)\) occurs outside that
exception, then \(|T|\le m_R\), because \(T\cap A\subset S\cap A\).
Hence (PCX15) gives
\[
 E_0\big[\mathbf1_{E_R}\mathbf1_{\mathcal L_R(T)}(Y_R)_+\big]
 \le 3u_Rm_R+3Lb_0\Lambda_R\,C\Lambda_R^{-3}
 \le C_{L,b_0,\theta}\Lambda_R^{-1}.
\]
No estimate of the deleted mass is needed for this effective-score
payment. Small retained mass has small positive score; otherwise actual
occupation in one catalog region is large enough to use (PCX12).

Taking \(T=S\) proves the same result for the original
\(X_R=u_RM-C_{u_R}^{\infty}(S)\). For example, by (PCX14) a layer
containing all but at most \(|S|/4\) native exterior edges has at least
half the native vertices inside, once \(|S|\ge4\), so this much broader
near-containment class has vanishing original positive-score cost.

The exact critical-prior base-law comparison
[native-thermal-score.md, (TS28)–(TS29)](native-thermal-score.md) transfers
(PCX17) to \(\widehat Q_{v_R}\), where
\(v_R=u_R/(\log R)^4\), with a relative \(1+O((\log R)^{-2})\) change.
Thus the layer-concentrated class may be omitted at \(o(1)\) upper cost
from the signed effective-score mean in (SP17)/(OD12), keeping the same
source prior, positive coefficients, and attenuation. This is an actual
payment in that mean, not a pointwise replacement of its heat response.

## Several selected layers

The same proof pays a finite family of layers selected together. If
\(A\) is the part in the guard of a union of at most \(k\) layers of
half-width \(w\), put \(W=k(w+1)\), and suppose \(W\le R\).
The shell count is bounded by \(C\min\{r^2,Wr\}\), so
\[
 \Sigma(A)\le CW\sqrt R,\qquad
 B(A)\le CR^2W\log(2+W).
\]
The complete catalog has size at most
\([C(1+R/w)^3]^k\). Therefore
\[
\begin{aligned}
 &Q_0\left(\exists\text{ at most }k\text{ layers}:|S\cap A|\ge n\right)\\
 &\quad\le C\exp\!\left[
 Ck\log(2+R/w)-c\min\left\{
       \frac{n^2}{R^2k(w+1)\log(2+k(w+1))},
       \frac{n}{k(w+1)\sqrt R}\right\}\right].
\end{aligned}
 \tag{PCX18}
\]
For every fixed \(k\), (PCX13) and (PCX17) consequently remain valid for
concentration in such a union after decreasing the width by a factor
\(k^2\) and choosing its fixed constant small enough. The first
factor of \(k\) pays the larger quadratic partition cost and the second
pays the actual directional and offset entropy. Formula (PCX18), rather
than a claim of free adaptive choice, is the bound available when \(k\)
also grows with \(R\).

## Failure of the direct partial-cooling entropy budget

The new moment estimate resolves a real limitation of applying PC11 to a
catalog. In that earlier bound put
\(s=h_R(\log R)^p\) and \(m=s^{-1}\). Its largest perturbatively allowed
layer width has order
\(w=R/(\log R)^{(2p+1)/3}\). For one prescribed layer the upper tail is
only \(C(\log R)^{1-p}\). The full directional and offset catalog has
order \((R/w)^3=(\log R)^{2p+1}\). Multiplication therefore gives
\((\log R)^{p+2}\), which does not decay for any \(p>0\).
This is a failure of that explicit estimate, not a lower bound on the
actual exceptional probability.

Connectivity alone does not repair this at the desired mass scale.
If a connected native record has at most \(m\) cold edges outside a layer
that it meets, then both marks are within distance \(m\) of the layer.
When \(m+w\ll R\), a source-based covering has size at most
\[
 C(R/w)(1+m/w)^2.
 \tag{PCX19}
\]
The normal lies in a belt of angular width \(O((m+w)/R)\) about the
great circle perpendicular to \(c-a\), and the offset lies in an
interval of length \(O(m+w)\) around the projection of \(a\). Both
directions of this remaining freedom have to be discretized at resolution
\(w/R\) and \(w\), respectively.

At \(m=s^{-1}\) and the maximal PC width
\(w\asymp s^{-2/3}[\log(2/s)]^{-1/3}\), with \(m\gg w\) and \(m\ll R\),
(PCX19) is of order \(R\log(2/s)\). The resulting PC11 upper bound has
order
\[
 R h_R m[\log(2/s)]^2
       \asymp R^{-1/2}m[\log(2/s)]^2.
 \tag{PCX20}
\]
It can decay only for \(m\ll\sqrt R/(\log R)^2\) in the relevant
polynomial range. Moreover, in this range every vertex of the native
record is within distance \(m\) of the warm layer, so the whole record
lies in its \(O(w+m)\)-width enlargement. This is already covered by the
stronger whole-containment result (WR6). If the record never meets the
warm layer, all its edges are cold; \(m\ll R\) is incompatible with the
separated source marks. Thus this connectivity repair gives no new mass
dispersion at the target scale. The two-layer occupation estimate avoids
that failure by charging the **upper** tail of the actual mass inside the
selected region, with its quadratic vacuum cost included.

## Scope and source

The finite switching lemma and Lebowitz inequality are the external
inputs. The former can be read in Section 3 of Aizenman–Duminil-Copin,
[arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973), and the latter's
entrywise matrix use is proved in (PC4)–(PC6). Appendix A.2 of that paper
also distinguishes its proved two-visit bound from the unproved
higher-step extension; none of that extension is needed above.

The inequalities (PCX3), (PCX10), (PCX12), and (PCX17) are derived here.
They preserve the exact critical native target and its physical source
normalization. The temporary two-layer system supplies an upper moment;
it is neither the target field nor a replacement source prior. The result
removes a new family of adaptively concentrated records from the sparse
effective-score problem. It does not prove the missing vacuum heat lower
bound for all records outside that family, and does not assert that the
non-Gaussian criterion is closed.
