# Joint deletion and the thermal change of its partition interaction

This note compares the true vacuum response of one retained native set
with the sum of its block responses, in the same infinite free exterior
and over exactly the interval \([\tau_R,u_R]\) used in SP17 and OD12.
No individual-vertex cap or local plaquette certificate is added.

The static deletion interaction is nonnegative, but the signed thermal
joint excess is its **temperature change**, not the interaction itself.
The note proves a uniform spatial upper bound for the static interaction,
passes the identity to the infinite exterior, and computes the resulting
budget under the actual critical-prior-preserving native law. That budget
does not close SP17. An exact nonlocal theta-graph calculation also shows
why static positivity does not give a thermal sign; at the actual
three-dimensional temperature range, every simple-path theta gives
negative joint excess, regardless of path subdivision.

## The finite interaction and the exact thermal sign

For a finite free nearest-neighbor graph \(H\), let
\[
 Y_H(t)=\sum_{\partial\eta=\varnothing}t^{|\eta|},\qquad
 q_{H,s}(U)=\log\frac{Y_H(t_s)}{Y_{H\setminus U}(t_s)},\qquad
 t_s=t_ce^{-s}.
 \tag{JR1}
\]
Deleted vertices may instead be kept as isolated vertices; the even
polynomial is unchanged. The vacuum heat-loss rate is
\[
 D_s^H(U)=-\partial_s q_{H,s}(U).
\]

For disjoint vertex sets \(A,B\), define
\[
 I_{H,s}(A,B)
 =q_{H,s}(A)+q_{H,s}(B)-q_{H,s}(A\cup B)
 =\log\frac{Y_HY_{H\setminus(A\cup B)}}
                {Y_{H\setminus A}Y_{H\setminus B}}.
 \tag{JR2}
\]
All four polynomials in the last ratio are at the same \(t_s\).
Vertex log-supermodularity gives \(I_{H,s}(A,B)\ge0\); this static
positivity is an inherited input, also discussed in
[ope-current.md](ope-current.md#collective-revelation-of-complete-odd-components).
A direct proof that also yields a quantitative bound is given below.

For a finite partition \(\mathcal P=\{T_1,\ldots,T_k\}\) of \(T\), put
\[
 \mathcal I_{H,s}(T;\mathcal P)
 =\sum_iq_{H,s}(T_i)-q_{H,s}(T)\ge0.
 \tag{JR3}
\]
The partition must be kept fixed as \(s\) varies. Telescoping over the
blocks expresses JR3 as
\(\sum_{i\ge2}I_{H,s}(T_i,\bigcup_{j<i}T_j)\).
Differentiating gives the exact signed excess
\[
 \boxed{\quad
 D_s^H(T)-\sum_iD_s^H(T_i)
        =\partial_s\mathcal I_{H,s}(T;\mathcal P).
 \quad}
 \tag{JR4}
\]
Consequently,
\[
 \boxed{\quad
 \int_\tau^u\left[D_s^H(T)-\sum_iD_s^H(T_i)\right]ds
 =\mathcal I_{H,u}(T;\mathcal P)
       -\mathcal I_{H,\tau}(T;\mathcal P).
 \quad}
 \tag{JR5}
\]
Nonnegativity of each endpoint in JR5 gives no sign for their
difference. In particular, subadditivity of the **static** insertion
cost \(q_{H,s}\) cannot be differentiated as an inequality.

## A spatial bound for the static interaction

Fix a small \(u_*>0\). Uniformly for \(0\le s\le u_*\), arbitrary
finite free lattice subgraphs \(H\), and disjoint finite \(A,B\),
\[
 \boxed{\quad
 0\le I_{H,s}(A,B)
 \le C\sum_{x\in A,\ y\in B}G_s(x,y)^2.
 \quad}
 \tag{JR6}
\]
Here \(G_s\) is the full-lattice free spin correlation at the same
temperature \(\beta(s)=\operatorname{arctanh}t_s\). The constant
depends on the fixed interval through \(t_ce^{-u_*}>0\), and not on
the outer graph or the shapes of the two deleted sets. The same
bound therefore permits an already deleted deterministic background.

To prove this, let \(F_A,F_B\) be the sets of edges incident to
\(A,B\), respectively. Their common part \(C_{AB}=F_A\cap F_B\)
consists exactly of the edges joining \(A\) to \(B\). Put
\(L_A=F_A\setminus C_{AB}\), \(L_B=F_B\setminus C_{AB}\), and let
\(H_0\) contain none of these three edge sets. Then the logarithm
in JR2 splits into
\[
 \begin{aligned}
 I_{H,s}(A,B)
 ={}&\log Y_{H_0+L_A+L_B+C_{AB}}
                  -\log Y_{H_0+L_A+L_B}\\
 &+\log Y_{H_0+L_A+L_B}+\log Y_{H_0}
                  -\log Y_{H_0+L_A}-\log Y_{H_0+L_B}.
 \end{aligned}
 \tag{JR7}
\]
The first line is nonnegative and at most
\(|C_{AB}|\log(1+t_s)\), by restoring one edge at a time and using
the factor \(1+t_sG\).

For the second line, put coupling \(\alpha\beta(s)\) on \(L_A\)
and \(\zeta\beta(s)\) on \(L_B\), while leaving every other present
edge at \(\beta(s)\). The sets \(L_A,L_B\) are disjoint. Thus the
mixed derivative of \(\log Y\) equals that of the normalized spin
log partition: the separate \(\log\cosh\) terms have zero mixed
derivative. The second line is exactly
\[
 \beta(s)^2\int_0^1\!\!\int_0^1
   \sum_{e\in L_A,\ f\in L_B}
    \operatorname{Cov}_{\alpha,\zeta}
       (\sigma_{e^-}\sigma_{e^+},
        \sigma_{f^-}\sigma_{f^+})\,d\alpha\,d\zeta .
 \tag{JR8}
\]
GKS makes this nonnegative. Lebowitz and domain monotonicity bound
each integrand by
\[
 G_s(e^-,f^-)G_s(e^+,f^+)
       +G_s(e^-,f^+)G_s(e^+,f^-).
\]
Each edge in \(L_A\) can be assigned to one of its endpoints in
\(A\), with at most six assigned edges per vertex; similarly for
\(B\). Nearest-neighbor GKS comparison gives
\(G_s(x,y)\ge t_sG_s(x',y)\) when \(x'\) is a neighbor of \(x\).
Every displayed product is therefore at most
\(C G_s(x,y)^2\) for the assigned vertices \(x,y\). The common-edge
term is absorbed too, because \(G_s(x,y)\ge t_s\) on an edge.
This proves JR6, including cases where interpolation edges share
an endpoint.

Applying JR6 to the telescoping sum in JR3 counts each pair of
vertices in different blocks once:
\[
 \boxed{\quad
 0\le\mathcal I_{H,s}(T;\mathcal P)
 \le C\sum_{i<j}\sum_{x\in T_i,\ y\in T_j}G_s(x,y)^2.
 \quad}
 \tag{JR9}
\]
Also \(\mathcal I_{H,s}\le\sum_iq_{H,s}(T_i)\le C|T|\), by
the finite insertion-product bound. This latter estimate does not
imply a bound on its thermal derivative.

## The genuine infinite exterior

For each fixed finite set \(U\), define \(q_{\infty,s}(U)\) by
the finite crossing product in TS8. It is the free-exhaustion
limit of JR1; no ratio of two separately infinite partition
functions is taken. The finite product converges at criticality
as well as at positive \(s\).

Fix \(T,\mathcal P\) first. Taking the free-volume limit in JR3
and JR9 gives \(\mathcal I_{\infty,s}(T;\mathcal P)\), its
nonnegativity, and the same spatial bound. On the bounded-height
SQ branch, TS11--TS13 give, in every deleted background,
\[
 0\le D_s^D(U)\le C|U|\log(2/s).
 \tag{JR10}
\]
For \(0<\tau<u\le u_*\), the finitely many block responses and
the whole-set response are integrable. Their finite-volume
identities converge by the covariance domination used in TS12.
Hence JR4 holds almost everywhere and JR5 holds exactly in the
infinite free exterior.

The same reasoning permits \(\tau=0\), using the integrable bound
in JR10, although the present comparison retains the prescribed
\([\tau_R,u_R]\). No absolute infinite occupation total occurs
in this passage.

## The static budget under the actual native law

Use the bounded-height branch, the exact mark prior and base law
of SP14/OD12, and any event
\[
 E_R\subseteq\{S\subset W_R,\ N\le b_0/h_R\}.
\]
Let \(T\subseteq S\) be a measurable retained set of that same
complete record. The sets from the existing paid deletions are
allowed; \(T\) is not resampled. Set, as before,
\[
 h_R\asymp R^{-3/2},\qquad
 u_R=Lh_R\log R,\qquad
 \tau_R=\frac{u_R}{(\log R)^3},\qquad
 v_R=\frac{u_R}{(\log R)^4}.
 \tag{JR11}
\]

Independently choose a uniform translate \(q\) of the partition
into cubes of integer side \(\ell\), and use the nonempty sets
\(T\cap Q\) as the blocks \(\mathcal P_{\ell,q}(T)\). This is a
partition of the existing retained set. It imposes no free
boundary on the vacuum. For two fixed vertices,
\[
 P_q(x,y\hbox{ lie in different cubes})
 \le3\min\{1,|x-y|_\infty/\ell\}.
\]

The inherited native two-visit bound and the independent same-
temperature factor \(G_s(x,y)^2\) give the summable product
\(G_c(x,y)^3\), exactly as in VL8--VL12 of
[native-cycle-overlap.md](native-cycle-overlap.md). The use here
is a static partition interaction, not a capped individual-cycle
credit. Applying that input to JR9 yields, uniformly in \(s>0\),
\[
 \begin{aligned}
 E_{q,Q_0}\!\left[
  \mathbf1_{E_R}\mathcal I_{\infty,s}
            (T;\mathcal P_{\ell,q})\right]
 &\le C R^{3/2}
    \sum_{z\ne0}\min\{1,|z|_\infty/\ell\}
                     (1+|z|_\infty)^{-9/2}
       +C\min\{1,R/\ell\}\\
 &\le \frac{C R^{3/2}}{\ell}.
 \end{aligned}
 \tag{JR12}
\]
The finite first spatial moment of the displayed kernel is used
in the last line. Macroscopic pairs contribute the second term
in the first line. The proof can enlarge \(T\) to \(S\cap W_R\)
and drop \(\mathbf1_{E_R}\), so it does not derive the visit
bound from a conditioned small-record law.

On \(E_R\), the exact density of \(\widehat Q_{v_R}\) relative to
\(Q_0\) is \(1+O((\log R)^{-2})\). Since the integrand in JR12 is
nonnegative, JR12 holds with \(Q_0\) replaced by
\(\widehat Q_{v_R}\). The source marks are still sampled from
\[
 \pi_0(a,c)=\frac{f(a)g(c)G_c(a,c)}{V_c(f,g)}.
\]
In particular, there is no normalization by an auxiliary
vacuum connectivity probability.

Define the actual integrated joint excess
\[
 \mathcal S_R(T;\mathcal P)
 =\mathcal I_{\infty,u_R}(T;\mathcal P)
          -\mathcal I_{\infty,\tau_R}(T;\mathcal P).
 \tag{JR13}
\]
The two nonnegative endpoint bounds, together with JR10, prove
\[
 \boxed{\quad
 E_{q,\widehat Q_{v_R}}
       [\mathbf1_{E_R}|\mathcal S_R|]
 \le C_{L,b_0}
       \min\left\{\frac{R^{3/2}}{\ell},(\log R)^2\right\}.
 \quad}
 \tag{JR14}
\]
For the thermal bound, use
\[
 |\mathcal S_R|
 \le\int_{\tau_R}^{u_R}
       \left[D_s(T)+\sum_iD_s(T_i)\right]ds
 \le C N u_R\log(2/u_R).
\]
The sum of block sizes is exactly \(|T|\), independent of their
number.

There is a sharper one-sided budget that uses the actual source
normalization. By JR5 and nonnegativity of each response,
\[
 (\mathcal S_R)_+
 \le C_{u_R}(T)\le C_{u_R}(S).
\]
The original complete-record likelihood gives
\[
 E_{Q_0}[\mathbf1_{E_R}C_{u_R}(S)]
 \le u_RE_{Q_0}[\mathbf1_{E_R}M]+r_R/e
 \le3Lb_0\log R+r_R/e,
 \qquad r_R=\frac{V_{\beta(u_R)}(f,g)}{V_c(f,g)}.
\]
The same nonnegative density comparison then yields
\[
 \boxed{\quad
 E_{q,\widehat Q_{v_R}}
       [\mathbf1_{E_R}(\mathcal S_R)_+]
 \le C_{L,b_0}
       \min\left\{\frac{R^{3/2}}{\ell},\log R\right\}.
 \quad}
 \tag{JR15}
\]
This is an upper bound on potentially helpful synergy, not a
positive lower bound. No estimate in JR14--JR15 says that this
helpful part cancels the native edge cost.

## Substitution into the exact SP17 score

Let \(M_i\) count the retained original odd edges with both
endpoints in \(T_i\), and let
\(M_\times=M_T-\sum_iM_i\). Define the block score
\[
 \mathcal K_R^{\mathcal P}
 =E_{q,\widehat Q_{v_R}}\!\left[
  \mathbf1_{E_R}\sum_i
   \left(u_RM_i-\int_{\tau_R}^{u_R}D_s(T_i)\,ds\right)\right].
\]
Applying JR5 to this same record and then averaging gives
\[
 \boxed{\quad
 \mathcal K_R(T)
 =\mathcal K_R^{\mathcal P}
     +u_RE_{q,\widehat Q_{v_R}}[\mathbf1_{E_R}M_\times]
     -E_{q,\widehat Q_{v_R}}[\mathbf1_{E_R}\mathcal S_R].
 \quad}
 \tag{JR16}
\]
Every response in JR16 is in the full infinite free exterior.
No block is assigned its isolated-graph response.

A nearest-neighbor edge crosses the independent translated
partition with probability \(1/\ell\). Consequently,
\[
 0\le u_RE_{q,\widehat Q_{v_R}}[\mathbf1_{E_R}M_\times]
 \le \frac{3Lb_0\log R}{\ell}.
 \tag{JR17}
\]
For example, \(\ell=(\log R)^2\) pays this mass bookkeeping
error by \(O(1/\log R)\). In contrast, JR14 still gives only
\(O((\log R)^2)\) for the thermal joint correction, and JR15
only \(O(\log R)\) for its positive part.

For the event and retained set of SP14, the sufficient threshold
remains exactly
\[
 \limsup_R\mathcal K_R(T)
 <p_0\log(p_0/r_0)-r_0/e.
\]
The signed interaction in JR16 would have to cancel the relevant
block score to that fixed constant budget. Its static positivity,
or even positivity of the signed interaction on some class, does
not establish the required magnitude. The estimates above do not
supply a lower bound of that strength.

The static endpoint method would require \(\ell\gg R^{3/2}\)
to make its own error \(o(1)\). Such a translated partition has
only one block intersecting the \(O(R)\) guard with probability
at least \(1-O(R/\ell)\); it returns the original whole-set
response instead of resolving it into useful pieces. A thermal modulus strong enough for the fixed SP17 budget, or an
original-law lower bound for the signed interaction itself, is still
needed. The later [native-joint-thermal.md](native-joint-thermal.md)
proves a two-sided three-energy bound and a hard thermal modulus that
improves JR14 for large spatial blocks. Its JT15--JT16 apply that
improvement to this same score, but it still gives neither an adequate
point-to-whole error nor a paying positive lower bound.

## An exact nonlocal thermal sign test

In this section \(D_t(U)=t\partial_t\log(Y_H/Y_{H\setminus U})\);
it is \(D_s^H(U)\) when \(t=t_s\).

Take a theta graph consisting of three internally vertex-disjoint
paths between two terminals. Their lengths are \(m,n,k\ge1\).
Delete an internal vertex of the first path as \(A\), and one of
the second as \(B\); for vertex deletion these two path lengths
are at least two. Write
\[
 a=t^m,\qquad b=t^n,\qquad c=t^k.
\]
Dangling pieces left after deletion do not affect the even
polynomial, so
\[
 Y_H=1+ab+ac+bc,\qquad
 Y_{H\setminus A}=1+bc,\qquad
 Y_{H\setminus B}=1+ac,\qquad
 Y_{H\setminus(A\cup B)}=1.
\]
The exact interaction is therefore
\[
 \boxed{\quad
 I_t(A,B)=\log(1+r(t)),\qquad
 r(t)=\frac{ab(1-c^2)}{(1+ac)(1+bc)}>0.
 \quad}
 \tag{JR18}
\]
It vanishes as \(t\downarrow0\) and as \(t\uparrow1\).
For equal lengths \(m=n=k=d\),
\[
 t\partial_t I_t
 =\frac{2d\,t^{2d}(1-3t^{2d})}
          {(1+3t^{2d})(1+t^{2d})}.
 \tag{JR19}
\]
Thus \(D_t(A\cup B)-D_t(A)-D_t(B)=-t\partial_t I_t\)
is negative below \(t=3^{-1/(2d)}\) and positive above it.
This is a precise failure of an all-temperature thermal-sign
claim derived solely from static log-supermodularity.

There is a stronger relevant restriction at the actual
three-dimensional parameter: **path subdivision cannot turn this
theta mechanism into positive joint excess anywhere in the
specified auxiliary interval.** Indeed,
\[
 \begin{aligned}
 t\partial_t\log r(t)
 ={}&m+n-\frac{2kc^2}{1-c^2}
       -\frac{(m+k)ac}{1+ac}
       -\frac{(n+k)bc}{1+bc}\\
 \ge{}&m+n-\frac{2t^2}{1-t^2}-4t^2
 \ge\frac13,\qquad 0<t\le\frac12.
 \end{aligned}
 \tag{JR20}
\]
For the first inequality, use
\(k t^{2k}/(1-t^{2k})\le t^2/(1-t^2)\) and
\(j t^j/(1+t^j)\le j t^j\le2t^2\) for \(j\ge2\) and
\(t\le1/2\). Hence
\[
 D_t(A\cup B)-D_t(A)-D_t(B)
 \le-\frac{r(t)}{3(1+r(t))}<0.
 \tag{JR21}
\]
The inherited planar comparison \(t_c\le\sqrt2-1<1/2\), already
used in [native-vacuum-exterior.md](native-vacuum-exterior.md),
places every \(t_s\) in JR21's range. Arbitrarily long paths
therefore preserve the unfavorable sign on \([\tau_R,u_R]\).
The positive-sign regime in JR19 must not be advertised as a
counterexample at the physical three-dimensional critical point.

This graph can be a literal nonlocal nearest-neighbor subgraph.
For example, terminals \((0,0,0)\) and \((R,0,0)\) can be joined
by the axis path and two paths running at offsets \(y=2\) and
\(z=2\), with their two-edge connectors at the terminals. The
lengths are \(R,R+4,R+4\), and the induced graph on these vertices
has exactly the three paths for \(R\ge2\).

The calculation concerns the vacuum on this subgraph. Adding the
full lattice exterior changes all four partition functions in
JR18. No sign transfer to the full lattice follows from GKS.
Nor is the subgraph's sourced law substituted for the original
law. The all-three-path odd record is admissible with these
terminals as its two sources; if it is embedded as one prescribed
complete record \(S,\xi\) in the full lattice, its exact original
probability is
\[
 \frac{t_c^{|\xi|}}
       {G_c(a,c)\,A_{\infty,S}(0)}
 \le \frac{t_c^{|\xi|}}{G_c(a,c)}
 \le C R^{3/2}t_c^{3R+8}
 \tag{JR22}
\]
on the separated bounded-height sector. This is exponentially
small for this fixed record, as is any polynomial-sized catalog
of these prescribed records. Nothing here sums the entropy of
an unrestricted family of possible paths. JR18--JR21 are a
thermal-sign test, not an averaged counterexample to SP17.

## Conclusion of this attempt

The whole-set versus block comparison is JR16, and its only
genuine synergy is the signed endpoint difference JR13.
JR6--JR15 give its first explicit static spatial ledger in the
same infinite-exterior, same-prior experiment. That ledger does
not yield a sufficiently large positive correction or an
\(O(1)\) signed error.

The theta calculation shows that static interaction positivity
cannot be promoted to an all-temperature thermal sign, while
also excluding simple path subdivision as a source of helpful
synergy in the actual parameter interval. The outstanding
quantity is the thermal change of the full-lattice block
interaction on the actual retained records. No critical
fixed-ratio Wick gap, mass upgrade, or non-Gaussian subsequence
is established here.
