# A logarithmic bound on single-vertex cycle credit

This tests the strength of the independent-vacuum mechanism in
[native-cycle-overlap.md](native-cycle-overlap.md). There is a new
constraint on its single-vertex credit on the bounded-height SQ branch:
\[
 \boxed{\qquad b_s(K)=E_{\phi_s}\min\{K,|A_0|\}
                  \le C\log(2+K),\qquad s>0.\qquad}
 \tag{VS1}
\]
It follows from the actual loop two-point upper, without assuming
integrability of the critical loop component. In particular,
\(\sup_{s,K}b_s(K)^2/K<\infty\). This rules out one proposed way of
increasing the response coefficient: the event-sensitive second-moment
bound below cannot overcome an increasing overlap budget by sending
the cap \(K\) to infinity.

The note also actually removes the cap in a different estimate. A
fractional length weight gives a lower bound with all between-block
overlap errors paid at \(O(1/\log R)\), including the entire length
tail. Its single-vertex expectation is uniformly bounded, however.
Neither result proves a response large enough to cancel the retained
native edge mass in SP17. The full-length attempt is recorded explicitly:
its three-point diagram has an unbounded convolution and does not pay
the error at the required temperature scale.

## The single-vertex distribution

Keep exactly the laws and definitions of VL1–VL7. In particular,
\(t_s=e^{-s}t_c\), \(\phi_s\) is independent vacuum FK, and
\[
 A_x(\omega)=\mathscr C(\omega)
       \setminus\mathscr C(\omega\setminus\{x\})
\]
contains all cycle-support edges destroyed by deleting \(x\).
At \(s>0\) this is a finite set in the FK cluster of \(x\).
The conditional branch gives globally
\[
 G_s(x,y)\le G_c(x,y)\le C(1+|x-y|_\infty)^{-3/2}.
 \tag{VS2}
\]
All constants in this section are uniform in \(s>0\).

Let \(F_r\) be the finite set of lattice edges with both endpoints in
\(Q_r(0)\). For an edge \(e\in A_0\), its coordinate in the uniform
even subgraph of \(\omega\) is occupied with probability \(1/2\).
When it is occupied, its component must contain \(0\), as proved in
VL7. Selecting one endpoint of each tested edge therefore gives
\[
 E_{\phi_s}|A_0\cap F_r|
 \le C\sum_{z\in Q_r(0)}P_s^{\rm ev}(0\leftrightarrow z)
 \le C\sum_{z\in Q_r(0)}G_s(0,z)^2
 \le C\log(2+r).
 \tag{VS3}
\]
The bounded number of edges assigned to an endpoint is included in
the constant.

If \(A_0\not\subset F_r\), select one edge of \(A_0\) having an
endpoint outside \(Q_r(0)\). Conditional on \(\omega\), with
probability \(1/2\) its occupied even component contains both this
endpoint and \(0\). That component crosses the vertex boundary of
\(Q_r\). Thus for integer \(r\ge1\),
\[
\begin{aligned}
 \phi_s(A_0\not\subset F_r)
 &\le2P_s^{\rm ev}(0\leftrightarrow\partial Q_r)\\
 &\le2\sum_{z\in\partial Q_r}G_s(0,z)^2
 \le {C\over r}.
\end{aligned}
 \tag{VS4}
\]
This is an arm of the one vacuum parity component. No monotonicity
of \(A_0\) in the FK edges is asserted or needed.

For every \(K,r\ge1\), pointwise,
\[
 \min\{K,|A_0|\}
 \le |A_0\cap F_r|+K\mathbf1_{\{A_0\not\subset F_r\}}.
\]
Equations VS3–VS4 give
\[
 b_s(K)\le C\log(2+r)+{CK\over r}.
 \tag{VS5}
\]
Taking \(r=\max\{1,\lceil K\rceil\}\) proves VS1. Consequently
\[
 \sup_{s>0}{b_s(K)^2\over K}
 \le C{\log^2(2+K)\over K}\longrightarrow0
 \quad(K\to\infty),
 \qquad
 \sup_{s>0,K\ge1}{b_s(K)^2\over K}<\infty.
 \tag{VS6}
\]
This is a uniform upper on a truncated first moment. It does not
assert a finite untruncated mean at \(s=0\).

It also proves uniform fractional moments. For \(0<\rho<1\),
Markov applied to \(\min\{m,|A_0|\}\) gives
\(\phi_s(|A_0|\ge m)\le C\log(2+m)/m\). Layer integration yields
\[
 \boxed{\qquad
 \sup_{s>0}E_{\phi_s}|A_0|^\rho
                  \le {C\over(1-\rho)^2}<\infty.
 \qquad}
 \tag{VS7}
\]
Finite-volume versions pass by the same finite-cluster localization
as VL7, at each fixed strictly subcritical temperature.

## Retaining the probability of the small-record event

There is a sharper actual-law overlap bound than dropping the event
in VL10. Let \(Q\) be \(Q_0\) or the precise base law
\(\widehat Q_{v_R}\), and retain
\[
 E_R=\{S\subset W_R,\ |S|\le b_0/h_R\},\qquad T\subseteq S.
\]
Define
\[
 q_x=Q(E_R,x\in T),\qquad
 n=\sum_{x\in W_R}q_x=E_Q[\mathbf1_{E_R}|T|].
 \tag{VS8}
\]
For a fixed source pair, take
\(w_x=C_*[G_c(a,x)+G_c(c,x)]\). For the original critical mark
mixture, average this expression against that unchanged prior.
Choose \(C_*\) once sufficiently large. The one-visit upper and source
separation give \(q_x\le w_x\), and
\[
 W:=\sum_{x\in W_R}w_x\le CR^{3/2}.
 \tag{VS9}
\]
For the subcritical base law, the same statements follow on \(E_R\)
from the relative density comparison TS28; the critical prior is
unchanged. The \(q_x\) in VS8 is still its actual subcritical
probability, not a substitute critical probability.

For \(|x-y|_\infty\le c_0R\), VL9 and the elementary one-visit
constraints give
\[
\begin{aligned}
 Q(E_R,x,y\in T)
 &\le\min\{q_x,q_y,G_c(x,y)(w_x+w_y)\}\\
 &\le\min\{q_x,w_xG_c(x,y)\}
       +\min\{q_y,w_yG_c(x,y)\}.
\end{aligned}
 \tag{VS10}
\]
The last inequality follows by three cases: if the first kernel term
is at least \(q_x\), its minimum already pays the left side; likewise
for the second term and \(q_y\); otherwise the two minima sum to
the kernel upper itself.

Multiply VS10 by the independent-vacuum overlap upper
\(2G_s(x,y)^2\). For fixed \(x\), summing the first term over
displacements, using VS2, gives
\[
 \sum_{y\ne x}G_s(x,y)^2
                   \min\{q_x,w_xG_c(x,y)\}
 \le Cq_x[1+\log(w_x/q_x)].
 \tag{VS11}
\]
The expression is zero if \(q_x=0\). For \(q_x>0\), split the
radial sum at \(r_0\asymp(w_x/q_x)^{2/3}\). Below that radius the
summand shells are bounded by \(Cq_x/r\), and above it by
\(Cw_xr^{-5/2}\). These sum to the right side. The second term
in VS10 is symmetric.

For macroscopic separations \(|x-y|_\infty>c_0R\), use
\(G_s(x,y)^2\le CR^{-3}\),
\(Q(E_R,x,y\in T)\le q_x\), and \(|W_R|\le CR^3\).
Their entire contribution is at most \(Cn\). Finally, the log-sum
inequality gives
\[
 \sum_x q_x\log(w_x/q_x)\le n\log(W/n).
\]
Thus, for \(n>0\),
\[
\boxed{\quad
 E_{Q\otimes\phi_s}\!\left[
 \mathbf1_{E_R}\sum_{\{x,y\}\subset T}
                  \mathbf1_{\{A_x\cap A_y\ne\varnothing\}}\right]
 \le CnH_R(n),\qquad
 H_R(n)=1+\log(CR^{3/2}/n).
\quad}
 \tag{VS12}
\]
The fixed constant inside the logarithm is chosen large enough that
\(H_R(n)\ge1\). At \(n=0\) the expectation is zero. This is
an event-sensitive estimate under the original record law, not a
conditional native two-visit formula.

## Applying the sharper overlap, and its strength obstruction

Let \(B_x^{(K)}\) be the capped edge set in VL13–VL14. For each
edge \(e\), let \(r_e=|\{x\in T:e\in B_x^{(K)}\}|\), and put
\[
 U=|\{e:r_e>0\}|,\qquad
 Z=\sum_e r_e,\qquad V=\sum_e r_e^2.
\]
Pointwise \(Z^2\le UV\). Applying Cauchy–Schwarz once more to the
joint law restricted by \(E_R\) gives
\[
 E[\mathbf1_{E_R}U]
 \ge {E[\mathbf1_{E_R}Z]^2\over E[\mathbf1_{E_R}V]}.
\]
The first numerator factor is exactly \(b_s(K)n\), by independence
and translation invariance. Also
\[
 E[\mathbf1_{E_R}V]
 \le b_s(K)n+2K E\!\left[\mathbf1_{E_R}
             \sum_{\{x,y\}\subset T}1_{\{A_x\cap A_y\ne\varnothing\}}
                         \right].
\]
Since \(U\le L_T\), RC3 and VS12 prove the actual lower bound
\[
 \boxed{\quad
 E_Q[\mathbf1_{E_R}D_s(T)]
 \ge {b_s(K)^2\over2[b_s(K)+CKH_R(n)]}\,n.
 \quad}
 \tag{VS13}
\]
This uses all overlaps, including the short ones, and has no omitted
error. It also improves the previous denominator proportional to
\(R^{3/2}\) by retaining the actual mean \(n\).

There is a direct application of the original source attenuation to
its entropy factor. Suppose the small-record alternative being tested
has \(p_R=Q_0(E_R)\ge p_0>r_0\), while
\(r_R\le r_0\). The exact likelihood and Jensen give
\[
 p_0\log(p_0/r_0)
 \le E_0[\mathbf1_{E_R}(u_RM-C_{u_R}(S))]
 \le3u_RE_0[\mathbf1_{E_R}|S|].
\]
For the actual deletion in OD6, \(u_RE_0|S\setminus T|=o(1)\).
Consequently, for all large selected scales,
\[
 n\ge {c\over u_R}\asymp {R^{3/2}\over\log R},
 \qquad H_R(n)\le C+\log\log R.
 \tag{VS14}
\]
This holds for the subcritical base law as well by TS28. It uses no
assumption that every positive-probability event inherits a native
mass lower tail.

However, VS1 now tests and rejects a tempting completion of VS13.
Uniformly over \(s\),
\[
 {b_s(K)^2\over2[b_s(K)+CKH_R(n)]}
 \le {C'\over H_R(n)}
          {\log^2(2+K)\over K}.
 \tag{VS15}
\]
The supremum over \(K\) is \(O(1/H_R(n))\), and the expression
tends to zero for every choice \(K\to\infty\), even if \(H_R(n)\)
stays bounded. Thus the proposed sufficient condition
\(\sup_K b_s(K)^2/K\gg\log\log R\) is **impossible** on the
bounded-height branch. It is not an outstanding lower-bound conjecture.

In the still-allowed small-mean regime
\(n\asymp R^{3/2}/\log R\), the entropy factor is of order
\(\log\log R\), so this particular lower certificate is \(o(n)\).
Meanwhile native connectedness and the degree bound give
\[
 M_T\ge |T|-1-5|S\setminus T|.
\]
Equations OD7 and VS14 therefore imply
\(E_Q[\mathbf1_{E_R}M_T]\ge(1-o(1))n\).
The lower certificate in VS13 cannot cancel that cost in this regime.
This is a failure of the proved cap/second-moment estimate, not an
upper bound on the true response or on the exact within-block credit
of VL18. The latter retains multiplicity information that VS13 loses.

The newer marked occupation estimate gives a better budget on its
retained set \(T^{\exp}\). Equations MO19–MO20 in
[native-marked-occupation.md](native-marked-occupation.md) prove,
pointwise on localized records,
\[
 E_{\phi_s}\sum_{\{x,y\}\subset T^{\exp}}
       1_{\{A_x\cap A_y\ne\varnothing\}}
 \le C|T^{\exp}|\Lambda_R,\qquad
 \Lambda_R=1+\log\bigl(2+\log\log(e^e+R)\bigr).
 \tag{VS15a}
\]
Thus for this set the actual VS13 denominator can use
\(\min\{H_R(n),\Lambda_R\}\) in place of \(H_R(n)\).
This is the current stronger application, compatible with the improved
signed-score inequality MO17. The independent event-sensitive theorem
VS12 is retained because it can be sharper when \(n\) is large.

The marked budget is only \(O(1+\log\log\log R)\) per retained
vertex. Even with this improvement, VS6 prevents a growing cap from
producing growing second-moment strength. In the allowed regime
\(n\asymp R^{3/2}/\log R\), the optimized lower coefficient furnished
by these bounds is still at most \(C/\Lambda_R\to0\).
This statement concerns that explicit certificate with its proved
overlap budget; it is not an upper bound on the actual mean response.

## The untruncated length diagram

There is a direct full-length version of VL7, but it has a different
kernel. Let \(C_x(\eta)\) be the occupied vacuum parity component of
\(x\), empty if \(x\) has no occupied incident edge. For every
\(e\in A_x\cap A_y\), conditional uniform-even occupation of \(e\)
has probability \(1/2\), and its component contains both \(x,y\).
Summing over edges proves
\[
 E_{\phi_s}|A_x\cap A_y|
 \le2 E_s^{\rm ev}\!
       \left[|E(C_x)|\mathbf1_{\{y\in C_x\}}\right].
 \tag{VS16}
\]

A three-point upper for this single-loop quantity follows from the
same finite-graph native two-visit inequality used in VL8. Condition
on an occupied edge \(e=xu\). Removing that edge gives the ordinary
\(x,u\)-source parity law on \(D=H\setminus e\), and
\[
 P_{H,t}^{\rm ev}(\eta_e=1)
       ={tG_{D,t}(x,u)\over1+tG_{D,t}(x,u)}.
\]
The component of \(x\) is exactly that law's native source component,
with \(e\) added back. Apply the two-visit upper for its visits to
\(y,z\); its source denominator cancels the numerator just displayed.
If \(G_{D,t}(x,u)=0\), the occupied-edge term is zero and is omitted.
Domain monotonicity and GKS in the full graph give
\(tG_{H,t}(u,z)\le G_{H,t}(x,z)\). Summing the at most six possible
occupied edges at \(x\) consequently proves
\[
 P_s^{\rm ev}(x,y,z\text{ in the same occupied component})
 \le C G_s(x,y)G_s(x,z)G_s(y,z).
 \tag{VS17}
\]
The source upper here is the finite-graph switching bound, which
allows adjacent source marks and deleted edges. No separated-source
asymptotic is used in this step.

Since \(|E(C_x)|\le3|V(C_x)|\), VS16–VS17 yield
\[
 \boxed{\quad
 E_{\phi_s}|A_x\cap A_y|
 \le C G_s(x,y)(G_s*G_s)(x-y).
 \quad}
 \tag{VS18}
\]
This is a genuine length-weighted overlap upper without a cap.
At \(s>0\), its convolution is at most \(B_s=\sum_zG_s(z)^2\).
For neighboring \(x,y\), GKS also gives
\[
 (G_s*G_s)(x-y)\ge t_sB_s.
 \tag{VS19}
\]
The critical bubble is infinite, and subcritical monotone convergence
gives \(B_s\to\infty\) as \(s\downarrow0\), as already used in
[ope-current.md, the section testing the separated-source mass response](ope-current.md).
Thus the actual two-point diagram in VS18 has an unbounded coefficient
even for a fixed neighboring pair. VS19 is a lower on that diagram,
not on \(E|A_x\cap A_y|\).

Using VS18 to replace the cap in the previous translated-partition
argument gives, by VL9 and the same macroscopic split,
\[
 E_{Q\otimes\phi_s,q}\!\left[
 \mathbf1_{E_R}\sum_{\substack{\{x,y\}\subset T\\
                         x,y\text{ in different }\ell\text{-cubes}}}
                         |A_x\cap A_y|\right]
 \le CR^{3/2}B_s[1+\log(R/\ell)],
 \quad1\le\ell\le c_0R.
 \tag{VS20}
\]
The displacement kernel is now bounded by \(G_c^2\), instead of
the \(G_c^3\) of VL10. Its translated-cut sum is
\(O(1+\log(R/\ell))\). The macroscopic contribution is
\(O(R^{3/2}B_s)\).

On \([\tau_R,u_R]\), TS6 gives \(B_s\le C\log R\), so the
integrated bound furnished by VS20 is only
\[
 C(\log R)^2[1+\log(R/\ell)].
 \tag{VS21}
\]
For polylogarithmic \(\ell\) this is \(O((\log R)^3)\), and even
\(\ell\asymp R\) leaves an \(O((\log R)^2)\) upper. The
untruncated triangle estimate therefore fails to pay the required
\(o(1)\) error. This records the actual calculation and its lost
integrability, rather than asserting that full-length overlap itself
must have this size.

## A cap-free fractional credit

The fractional moment VS7 permits a different, fully controlled
length weight. Fix \(\alpha=1/12\), write \(N_x=|A_x|\), and assign
each edge the weight
\[
 a_x(e)=\begin{cases}
 N_x^{\alpha-1}\mathbf1_{\{e\in A_x\}},&N_x>0,\\
 0,&N_x=0.
 \end{cases}
 \tag{VS22}
\]
Each weight is at most one, and the total credit from \(x\) is
\(N_x^\alpha\). No edge in \(A_x\) is discarded.

For a pair of vertices, its repeated weighted credit satisfies
\[
\begin{aligned}
 I_{xy}&:=\sum_e\min\{a_x(e),a_y(e)\}\\
 &=|A_x\cap A_y|\min\{N_x^{\alpha-1},N_y^{\alpha-1}\}\\
 &\le N_x^\alpha\mathbf1_{\{A_x\cap A_y\ne\varnothing\}}.
\end{aligned}
\]
The expression is zero if either set is empty. Apply Hölder with
exponent eight; \(8\alpha=2/3<1\), so VS7 and VL7 give
\[
 \boxed{\quad
 E_{\phi_s}I_{xy}
 \le(E_{\phi_s}N_x^{2/3})^{1/8}
                \phi_s(A_x\cap A_y\ne\varnothing)^{7/8}
 \le C G_s(x,y)^{7/4}.
 \quad}
 \tag{VS23}
\]
Multiplication by the native two-visit factor gives a displacement
upper \(C(1+r)^{-33/8}\). Its first spatial moment is summable
in three dimensions, since \(33/8>4\).

For the same independent translated \(\ell\)-cube partition as
VL17, define
\[
 J_s^{(\alpha)}(T;q)
 =E_{\phi_s}\sum_{Q\in\mathcal P_{\ell,q}}\sum_e
                  \max_{x\in T\cap Q}a_x(e),
 \tag{VS24}
\]
with maximum zero for an empty block. The edges and their weights
are computed in the full infinite vacuum graph. Since the sum is
at most \(\sum_{x\in T}N_x^\alpha\), its expectation is at most
\(C|T|\), uniformly in temperature.

For numbers \(0\le a_i\le1\),
\(\max_i a_i\ge\sum_i a_i-\sum_{i<j}\min(a_i,a_j)\).
Apply this first to the block maxima at a fixed edge and then sum
over edges. Because \(\bigcup_{x\in T}A_x\) is contained in the
lost cycle support, this proves
\[
 L_T\ge \sum_{Q}\sum_e\max_{x\in T\cap Q}a_x(e)
       -\sum_{\substack{\{x,y\}\subset T\\x,y\text{ in different cubes}}}
                                      I_{xy}.
 \tag{VS25}
\]

The native two-visit upper, VS23, and the translated-cut probability
bound VL17 imply
\[
 E_{Q\otimes\phi_s,q}\!\left[
 \mathbf1_{E_R}\sum_{\substack{\{x,y\}\subset T\\
                              x,y\text{ in different cubes}}}I_{xy}
                         \right]
 \le {CR^{3/2}\over\ell},
 \qquad1\le\ell\le c_0R.
 \tag{VS26}
\]
For completeness, the near-separation part uses the finite first
moment of \((1+r)^{-33/8}\). The macroscopic part is at most
\(CR^3R^{-21/8}=CR^{3/8}\), using VL8 and the separate sums of
the two source legs; this is absorbed by \(CR^{3/2}/\ell\) on
the displayed range. The base-law version uses only TS28 on the
nonnegative event-restricted quantities.

Combining VS25–VS26 with RC3, and now taking
\(\ell_R=\lceil(\log R)^2\rceil\), gives the cap-free lower bound
\[
\boxed{\begin{aligned}
 \int_{\tau_R}^{u_R}E_Q[\mathbf1_{E_R}D_s(T)]\,ds
 \ge{}&\tfrac12\int_{\tau_R}^{u_R}
      E_{Q,q}[\mathbf1_{E_R}J_s^{(\alpha)}(T;q)]\,ds\\
 &-O_L((\log R)^{-1}).
\end{aligned}}
 \tag{VS27}
\]
This pays the entire weighted between-block error, with no growing
cap and no discarded length-tail term. The price is explicit:
the one-vertex credit is the fractional moment \(E|A_0|^{1/12}\),
which VS7 bounds uniformly, rather than its full length. Exact
within-block weights remain in VS24; they have not been added as
if they were disjoint.

All limits in this section first fix \(R\) and the strictly positive
temperature interval. Finite-cluster localization and the uniform
fractional moment justify exhaustion; Tonelli handles the nonnegative
weighted sums. The native set, event, and source prior are unchanged.

## Result and remaining strength

VS1–VS7 are an actual single-vertex strength bound on the selected
branch. VS12–VS14 use the original event and source attenuation to
improve the overlap bookkeeping to a logarithm of the remaining
mass ratio. The latest marked occupation budget VS15a further reduces
it to \(O(1+\log\log\log R)\) on \(T^{\exp}\). Their combination
with VS6 proves that increasing the cap cannot turn that particular
second-moment lower certificate into the missing thermal strength in
the small-mean regime.

VS18 is the full-length overlap estimate and VS20–VS21 record why its
diagram does not pay the error. VS27 supplies a cap-free alternative
with a proved vanishing error, while stating exactly its fractional
length cost. The needed comparison between the actual block credit
and the retained native edge mass remains absent. Cooperative cycle
loss and the redistribution term RD11 are not upper bounded or ruled
out by this note. No conclusion about SP17, a target-mass upgrade,
or a constant collision floor is claimed.
