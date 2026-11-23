# Native-weighted overlap of destroyed vacuum cycles

This advances the independent-vacuum lower bound RC3 in
[native-cycle-response.md](native-cycle-response.md). It proves an
original-law estimate for overlaps between the cycle support destroyed
by two native vertices. The independent vacuum contributes two spin
two-point factors, and the original native two-visit inequality contributes
a third. Their product is summable with one spatial moment on the
bounded-height SQ branch.

The estimate is used twice below. With a growing length cap, all overlaps
between native vertices at distance at least \(\log R\) have total
integrated cost \(O((\log R)^{-1/4})\). A randomly translated partition
into cubes of side \((\log R)^2\) then absorbs the remaining short-distance
overlaps into exact within-cube unions. The cost of **all** duplicate
credit between different cubes is \(O((\log R)^{-3/4})\). This keeps the
actual native law, its source denominator, and the full vacuum exterior.

The resulting block credit is a genuine lower bound, but its size relative
to the retained native edge mass is still unproved. In particular, this
note does not prove SP17 or the signed bound required in OD12.

## Law and temperature

Use the original critical source law \(Q_0\), complete native record
\((S,\xi)\), and deterministic guard \(W_R\) of
[native-one-sided-deletion.md](native-one-sided-deletion.md). The
separated marks satisfy \(|a-c|_\infty\ge d_0R\),
\(G_c(a,c)\asymp h_R\), and \(\operatorname{diam}(W_R)=O(R)\).
All constants below are uniform over those marks and therefore over the
same fixed critical mark prior. On the unbounded bounded-height SQ
subsequence, TS1 gives
\[
 h_R\asymp R^{-3/2},\qquad
 G_c(x,y)\le C(1+|x-y|_\infty)^{-3/2},\qquad
 \sum_{x\in W_R}[G_c(a,x)+G_c(c,x)]\le CR^{3/2}.
 \tag{VL1}
\]
These are the conditional branch inputs already proved in
[native-thermal-score.md](native-thermal-score.md), not an assertion
of the actual three-dimensional critical exponent.

Let \(T\subseteq S\) be any measurable retained set. The particular
choice \(T^{\mathrm{pair}}\) in OD6 is allowed, but its local-mass
envelope is not needed for the estimates in this note. Retention never
assigns a new native law to \(T\). Let
\[
 E_R=\{S\subset W_R,\ |S|\le b_0/h_R\},\quad
 u_R=Lh_R\log R,\quad
 v_R={u_R\over(\log R)^4},\quad
 \tau_R={u_R\over(\log R)^3}.
 \tag{VL2}
\]
The base law \(\widehat Q_{v_R}\) first samples exactly the critical
mark prior and then an ordinary sourced current at \(\beta(v_R)\).
On \(E_R\), TS28 gives
\[
 {d\widehat Q_{v_R}\over dQ_0}=1+O_{L,b_0}((\log R)^{-2})
 \tag{VL3}
\]
uniformly in the complete record and marks. We use VL3 only as a
relative comparison for nonnegative quantities supported on \(E_R\).
There is no claim of a uniform comparison on unrestricted records.

For \(s>0\), put \(t_s=e^{-s}t_c\), and let \(\phi_s\) be free
full-lattice FK with \(q=2\), \(p_s=2t_s/(1+t_s)\). The vacuum FK
sample is independent of the complete native record. Its two-point
spin function is \(G_s=G_{\beta(s)}\le G_c\). At this strictly
subcritical temperature all its clusters are finite. The response
\(D_s(T)\) and its full-exterior meaning are those of TS9–TS12.

## A single deletion and a two-vertex overlap

For an FK graph \(\omega\), let \(\mathscr C(\omega)\) be its set of
open cycle-support edges. For a vertex \(x\), define
\[
 A_x(\omega)=\mathscr C(\omega)
                   \setminus\mathscr C(\omega\setminus\{x\}).
 \tag{VL4}
\]
Edges removed with \(x\) are included in this set. Every edge in
\(A_x\) is in the FK cluster of \(x\), so \(A_x\) is finite at
\(s>0\). For a finite set \(T\),
\[
 \bigcup_{x\in T}A_x(\omega)
 \subseteq\mathscr C(\omega)
                   \setminus\mathscr C(\omega\setminus T).
 \tag{VL5}
\]
There can also be edges lost only after deleting several vertices
together. VL5 does not assume that the displayed inclusion is equality.

There is an exact series-class description of VL4 on a finite graph.
Write \(\lambda_e\) for the edge coordinate on the binary cycle space,
and \(U_x=\operatorname{span}\{\lambda_f:f\ni x\}\). The cycle space
after deleting \(x\) is the common kernel of these star coordinates.
Elementary linear algebra therefore gives
\[
 e\in A_x(\omega)
 \quad\Longleftrightarrow\quad 0\ne\lambda_e\in U_x.
 \tag{VL6}
\]
For deletion of just an edge \(f\), the analogous condition is
\(\lambda_e=\lambda_f\ne0\): exactly its nonzero series class is
destroyed. For a vertex, the even-degree relation at \(x\) gives
\(\dim U_x\le5\) in the cubic lattice. Thus \(A_x\) is a union of
at most \(2^5-1=31\) nonzero series classes, each of which may be long.
VL4 includes all of these classes, rather than just classes represented
by a chosen incident edge.

The useful probabilistic estimate is
\[
 \boxed{\qquad
 \phi_s(A_x\cap A_y\ne\varnothing)
 \le2\,P_s^{\mathrm{ev}}(x\leftrightarrow y)
 \le2G_s(x,y)^2,\qquad x\ne y.
 \qquad}
 \tag{VL7}
\]
Here the middle probability concerns connectivity in a single vacuum
high-temperature parity graph, not FK connectivity.

To prove the first inequality, work first in a finite free graph and
condition on \(\omega\). If \(A_x\cap A_y\) is nonempty, choose one
of its edges \(e\) measurably. In a uniform even subgraph of \(\omega\),
the nonzero coordinate \(\lambda_e\) equals one with probability
\(1/2\). Whenever it equals one, its occupied connected component
must meet \(x\). Otherwise that component is an even subgraph of
\(\omega\setminus\{x\}\) containing \(e\), so \(e\) still lies on
a cycle after deleting \(x\), contradicting \(e\in A_x\). The same
argument applies to \(y\). The component therefore connects \(x\)
to \(y\). Averaging the conditional probability proves the first
inequality.

For the second inequality, take the parity of a sourceless random
current. It has exactly the vacuum even-subgraph law and is contained
in the support of that current plus an independent sourceless current.
The switching identity gives
\[
 P_s^{\varnothing,\varnothing}(x\leftrightarrow y)=G_s(x,y)^2.
\]
This proves VL7 without asserting monotonicity of parity connectivity.
The uniform-even/FK coupling is proved in RC1. The switching identity
is the finite lemma in Duminil-Copin–Tassion, Lemma 2.5,
[the January 2018 author PDF](https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf); applying it with two equal two-point source sets gives the displayed formula.

Pass from finite free graphs at fixed \(s>0\) by localizing in finite
subcritical FK clusters. Both the cycle-space statement and the
selection of \(e\) then stabilize. The event
\(A_x\cap A_y\ne\varnothing\) need not increase when FK edges are
added; monotonicity of this event is not used.

## The third factor from the actual native law

The inherited endpoint-sensitive original-law input is BT4:
\[
 Q_0^{ac}(x,y\in S)
 \le {CG_c(x,y)\over G_c(a,c)}
 \left[G_c(a,x)G_c(c,y)+G_c(a,y)G_c(c,x)\right].
 \tag{VL8}
\]
Choose \(c_0>0\) small compared with the source separation. For
\(|x-y|_\infty\le c_0R\), at least one source leg in each product
in VL8 is \(O(h_R)\). Cancel it against the actual denominator to get
\[
 Q_0^{ac}(x,y\in S)
 \le CG_c(x,y)
 \left[G_c(a,x)+G_c(c,x)+G_c(a,y)+G_c(c,y)\right].
 \tag{VL9}
\]
Independence of the vacuum and original record, VL7, and VL9 give
the following weighted estimate. For every \(0\le\psi\le1\),
\[
\begin{aligned}
 &E_{Q_0\otimes\phi_s}\!\left[
  \mathbf1_{E_R}\sum_{\{x,y\}\subset T}
  \psi(|x-y|_\infty)\mathbf1_{\{A_x\cap A_y\ne\varnothing\}}
                         \right]\\
 &\hspace{8mm}\le
 CR^{3/2}\sum_{z\ne0}\psi(|z|_\infty)
                         (1+|z|_\infty)^{-9/2}+C.
\end{aligned}
 \tag{VL10}
\]
The sum is over unordered distinct native vertices. The constant is
uniform for \(s>0\), so it is also uniform on the complete interval
\([\tau_R,u_R]\).

For the near-separation part of VL10, sum the remaining source leg
over \(W_R\), using VL1, and then sum the displacement. The powers
are precisely one \(G_c\) from VL9 and two \(G_s\le G_c\) from
VL7. For the remaining macroscopic separations,
\(|x-y|_\infty>c_0R\), use
\(G_c(x,y)/G_c(a,c)\le C\) in VL8 and
\(G_s(x,y)^2\le CR^{-3}\) in VL7. Each product of source legs
sums to at most \(CR^3\), giving the final \(C\) in VL10.
Dropping \(\mathbf1_{E_R}\) and enlarging \(T\) to \(S\cap W_R\)
is permitted in this upper bound, so no small-record event has been
used to manufacture a two-visit estimate.

Two consequences of VL10 are
\[
\boxed{\begin{aligned}
 E_{Q_0\otimes\phi_s}\!\left[
  \mathbf1_{E_R}\sum_{\substack{\{x,y\}\subset T\\|x-y|_\infty\ge\ell}}
               \mathbf1_{\{A_x\cap A_y\ne\varnothing\}}\right]
       &\le CR^{3/2}\ell^{-3/2},\\
 E_{Q_0\otimes\phi_s}\!\left[
  \mathbf1_{E_R}\sum_{\{x,y\}\subset T}
   \min\{1,|x-y|_\infty/\ell\}
               \mathbf1_{\{A_x\cap A_y\ne\varnothing\}}\right]
       &\le CR^{3/2}\ell^{-1},
\end{aligned}}
 \tag{VL11}
\]
for \(1\le\ell\le c_0R\). The macroscopic constant is absorbed
in both right sides. For the second estimate, the fact used is
\[
 \sum_{z\ne0}|z|_\infty(1+|z|_\infty)^{-9/2}<\infty;
 \tag{VL12}
\]
the tail beyond \(\ell\) is \(O(\ell^{-3/2})\le O(\ell^{-1})\).

All integrands here are nonnegative and supported on \(E_R\).
The relative density bound VL3 therefore gives VL10–VL11 with
\(Q_0\) replaced by \(\widehat Q_{v_R}\), after a bounded change
of the constant. No difference of two possibly large unrestricted
pair sums is taken. The same estimates hold if the event is further
restricted by any condition on the complete original record.

## A growing cap pays all distant duplicate credit

Fix an integer \(K\ge1\). Order edges relative to a vertex by their
distance from it, followed by lexicographic displacement and direction.
Let \(B_x^{(K)}(\omega)\) be the first
\(\min\{K,|A_x(\omega)|\}\) edges of \(A_x\) in this order.
The selection is translation covariant. Put
\[
 b_s(K)=E_{\phi_s}\min\{K,|A_0|\}.
 \tag{VL13}
\]
This is an actual one-vertex quantity in the independent vacuum law;
no growth or matching lower bound for \(b_s(K)\) is presumed.

The union bound in the direction needed here is the deterministic
Bonferroni lower bound. With \(L_T\) defined in RC2, VL5 gives
\[
\begin{aligned}
 L_T(\omega)
 &\ge\left|\bigcup_{x\in T}B_x^{(K)}\right|\\
 &\ge\sum_{x\in T}\min\{K,|A_x|\}
       -K\sum_{\{x,y\}\subset T}
                         \mathbf1_{\{A_x\cap A_y\ne\varnothing\}}.
\end{aligned}
 \tag{VL14}
\]
Indeed \(|B_x^{(K)}\cap B_y^{(K)}|\le
K\mathbf1_{\{A_x\cap A_y\ne\varnothing\}}\). Conditional on the
native record, the expectation of the first sum is \(b_s(K)|T|\).
Let
\[
 n_{R,s}(\ell)=E_{\widehat Q_{v_R}\otimes\phi_s}\!\left[
 \mathbf1_{E_R}\sum_{\substack{\{x,y\}\subset T\\|x-y|_\infty<\ell}}
                 \mathbf1_{\{A_x\cap A_y\ne\varnothing\}}\right].
\]
Applying RC3 and the first inequality in VL11 to VL14 proves
\[
\begin{aligned}
 E_{\widehat Q_{v_R}}[\mathbf1_{E_R}D_s(T)]
 \ge{}&\tfrac12 b_s(K)
                  E_{\widehat Q_{v_R}}[\mathbf1_{E_R}|T|]\\
 &-\tfrac K2 n_{R,s}(\ell)-CKR^{3/2}\ell^{-3/2}.
\end{aligned}
 \tag{VL15}
\]
The same statement holds under \(Q_0\). The short-distance term is
the actual overlap term; it has not been dropped or replaced by zero.

For any growing \(K_R\) and \(\ell_R\) with
\(K_R\log R\,\ell_R^{-3/2}\to0\), the integrated final error
in VL15 tends to zero. In particular,
\[
 \ell_R=\lceil\log R\rceil,\qquad
 K_R=\max\{1,\lfloor(\log R)^{1/4}\rfloor\}
 \quad\Longrightarrow\quad
 u_RK_RR^{3/2}\ell_R^{-3/2}
       =O_L((\log R)^{-1/4}).
 \tag{VL16}
\]
Thus long-range duplicate credit in this lower response is paid at
the original score scale, even though the retained length per vertex
can grow. An unweighted native near-pair bound by itself does not
give VL16.

## A translated partition absorbs short-distance overlap

There is a stronger use of the first spatial moment in VL12. For an
integer \(\ell\ge1\), choose \(q\) uniformly from
\(\{0,\ldots,\ell-1\}^3\), independently of both laws, and partition
the lattice into cubes
\[
 \mathcal P_{\ell,q}
 =\{q+\ell k+\{0,\ldots,\ell-1\}^3:k\in\mathbb Z^3\}.
\]
For two fixed vertices,
\[
 P_q(x,y\text{ are in different cubes})
 \le3\min\{1,|x-y|_\infty/\ell\}.
 \tag{VL17}
\]
This follows by a union bound over the three coordinate cuts; in one
coordinate the probability is \(\min\{1,|x_j-y_j|/\ell\}\).

For a fixed native set, define its exact within-cube credit by
\[
 J_{s,K,\ell}(T;q)
 =E_{\phi_s}\sum_{Q\in\mathcal P_{\ell,q}}
                \left|\bigcup_{x\in T\cap Q}B_x^{(K)}\right|.
 \tag{VL18}
\]
Every \(B_x^{(K)}\) here is computed in the original full-space vacuum
graph. A cube groups the deletion sites; it neither cuts the vacuum
graph nor imposes a free boundary. In particular, edges receiving
credit may lie outside that cube. The expression is finite and lies
between zero and \(K|T|\).

For each fixed native set, vacuum graph, and shift, a second
Bonferroni bound gives
\[
\begin{aligned}
 L_T(\omega)\ge{}&
 \sum_{Q\in\mathcal P_{\ell,q}}
                \left|\bigcup_{x\in T\cap Q}B_x^{(K)}\right|\\
 &-K\sum_{\substack{\{x,y\}\subset T\\
                    x,y\text{ in different cubes}}}
                     \mathbf1_{\{A_x\cap A_y\ne\varnothing\}}.
\end{aligned}
 \tag{VL19}
\]
To see the precise multiplicity, apply Bonferroni to the unions for
different cubes, then bound an intersection of two such unions by
the sum of \(|B_x^{(K)}\cap B_y^{(K)}|\) over its vertex pairs.
All overlaps inside a cube remain accounted for by its exact union.
They are not assumed to be small.

Average VL19 over the independent shift, the vacuum, and the actual
base law. VL17 and the second inequality of VL11 bound its entire
between-cube error. With RC3 this proves
\[
 \boxed{\quad
 E_{\widehat Q_{v_R}}[\mathbf1_{E_R}D_s(T)]
 \ge\tfrac12E_{\widehat Q_{v_R},q}
              [\mathbf1_{E_R}J_{s,K,\ell}(T;q)]
                -CKR^{3/2}\ell^{-1}.
 \quad}
 \tag{VL20}
\]
Again the same inequality holds under the original critical law.
This is a lower bound for the response averaged under that law, not
a pointwise small-overlap assertion for every retained set.

Take
\[
 \ell_R=\lceil(\log R)^2\rceil,\qquad
 K_R=\max\{1,\lfloor(\log R)^{1/4}\rfloor\}.
 \tag{VL21}
\]
Uniformity in \(s\) now gives the quantitative integrated result
\[
\boxed{\begin{aligned}
 \int_{\tau_R}^{u_R}
 E_{\widehat Q_{v_R}}[\mathbf1_{E_R}D_s(T)]\,ds
 \ge{}&\tfrac12\int_{\tau_R}^{u_R}
 E_{\widehat Q_{v_R},q}
       [\mathbf1_{E_R}J_{s,K_R,\ell_R}(T;q)]\,ds\\
 &-O_L((\log R)^{-3/4}).
\end{aligned}}
 \tag{VL22}
\]
Indeed the error is bounded by
\(Cu_RK_RR^{3/2}/\ell_R=O_L((\log R)^{-3/4})\).
Thus all between-cube duplicate credit is paid with a vanishing
score cost, including nearby vertices lying on opposite sides of
a cube boundary. The original native mass has not been thinned by
a separated-site selection.

All these infinite-volume statements use fixed \(R\), hence a fixed
strictly positive interval \([\tau_R,u_R]\), before increasing \(R\).
Finite-cluster localization justifies each finite-set passage, and
nonnegativity or the bounds \(|J|\le K|T|\), \(|T|\le b_0/h_R\)
justify the displayed averages and integrals. There is no infinite
vacuum edge-count subtraction in VL18–VL22.

## Adding a separate redistribution certificate

[The surviving-plaquette inequality RD11](native-redistribution.md)
provides an additional nonnegative contribution in the other term of
RC2. This can be added to VL22 without counting a cycle loss twice.
Let \(\mathcal Q(T)\) be an edge-disjoint family of complete plaquettes
outside \(T\), selected before the independent vacuum sample, and let
\(\mathcal W_Q(T)\) be its outside-connection event from RD9.
For large \(R\), RD4 gives a fixed \(\lambda_*>0\) throughout
\([\tau_R,u_R]\). The same proof of VL22, applied to the lost-support
part of RD11, gives the valid combined lower bound
\[
\begin{aligned}
 \int_{\tau_R}^{u_R}E_{\widehat Q_{v_R}}
                  [\mathbf1_{E_R}D_s(T)]\,ds
 \ge{}&\frac12\int_{\tau_R}^{u_R}
  E_{\widehat Q_{v_R},q}
        [\mathbf1_{E_R}J_{s,K_R,\ell_R}(T;q)]\,ds\\
 &+\frac{\lambda_*}{2}\int_{\tau_R}^{u_R}
  E_{\widehat Q_{v_R}}\!\left[
     \mathbf1_{E_R}\sum_{Q\in\mathcal Q(T)}
                         \phi_s(\mathcal W_Q(T))\right]ds\\
 &-O_L((\log R)^{-3/4}).
\end{aligned}
 \tag{VL23}
\]
The added events count connections through the deleted set that change
wiring of a surviving plaquette. They do not claim that its own cycle
is destroyed. No independence between the two vacuum contributions is
needed; their expectations come from different nonnegative terms of
RC2. Formula VL23 applies the new block overlap estimate to the new
redistribution lower bound. Its right side has not been shown large
enough to cancel the retained native edge cost.

## What remains in the response estimate

VL7 is a quantitative loop bound for the full star-deletion loss,
including every relevant series class. VL11 supplies actual native
averages rather than a source-conditioned vacuum substitution. VL16
and VL22 use those averages to pay errors at the required temperature
scale. These are the new estimates.

The near-pair bound that follows from VL10 with \(\psi\equiv1\) is
only \(CR^{3/2}\). Paying it directly in VL15 would cost at most
\(CK_R\log R\), which is not a vanishing bound even for fixed
\(K_R=1\). The original native path can have adjacent vertices at
every step, and the mesoscopic pruning OD6 does not remove that
fact. VL18–VL22 deal with this problem by preserving the exact
within-cube union, rather than declaring the near overlap negligible.

There is no proof here that \(b_s(K)\) grows with \(K\), or that the
block credit in VL18 matches twice the retained native edge mass in
the integrated mean. That comparison is the remaining substantive
gap when VL22 is inserted into OD12. The two laws remain distinct:
the native set comes from the physical sourced current, while the
lost cycles come from an independent vacuum FK sample. The
source-conditioned affine identity RC7 cannot supply this missing
comparison.

Nor does VL18 replace the block credit by a finite free-cube thermal
response. The full exterior is part of the definition, and a further
localization or constructive lower certificate would need its own
proof. No target-mass upgrade, constant collision floor, or
non-Gaussian subsequence follows from the estimates established here.
