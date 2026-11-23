# A vanishing native weight for a low-turn joint-sign mechanism

This tests a concrete geometric mechanism for the signed surplus in
JT5: a complete native record built from long straight lattice runs,
with few changes of direction relative to its odd-edge mass.
The class permits arbitrary placements, nonlocal folding, revisited
vertices, and branching of the odd graph. Its entire coding entropy is
paid below, rather than fixing one graph and renormalizing its law.

The result is a weighted failure of this mechanism. Under the same
\(\widehat Q_{v_R}\), critical source prior, and full infinite free
vacuum as SP17, the whole class has exponentially small weighted
contribution to every term of JD17. Even its full nonnegative
\(\Delta\mathcal U\) contribution in JT5 is \(o(1)\), before paying
\(\Delta\mathcal W+\Delta\mathcal A\).

A genuinely three-dimensional sparse induced-path family belongs to
this class. It passes the current local-mass envelope and has a
vanishing mass fraction in every thin slab, while the repeated-star
term \(\mathcal A_\beta\) can vanish exactly. Thus the test is not a
relabeling of the previously removed compact-block or thin-layer
classes. It does not settle the sign on the remaining, much larger
class of native records.

## The complete-record statistic

Keep the source sector and parameters of JD1:
\[
 |a-c|_\infty\ge d_0R,\qquad G_c(a,c)\asymp h_R\asymp R^{-3/2},
 \qquad
 u_R=Lh_R\log R,\quad
 \tau_R=\frac{u_R}{(\log R)^3},\quad
 v_R=\frac{u_R}{(\log R)^4}.
\]
The mark prior is exactly
\(\pi_0(a,c)=f(a)g(c)G_c(a,c)/V_c(f,g)\), and the native current
given its marks is sampled once at \(\beta(v_R)\).

For a finite complete native odd component \((S,\xi)\), write
\(M=|\xi|\). Its connected graph has precisely the two odd-degree
vertices \(a,c\), so it has an Euler trail from \(a\) to \(c\)
traversing each odd edge exactly once. Let \(K(w)\) count the indices
where the direction changes in such a trail \(w\), and define
\[
 K_{\min}(\xi)=\min_{w:a\to c\ {\rm Euler\ trail}}K(w),\qquad
 \mathcal F_R=\{K_{\min}(\xi)\le M/8\}.
 \tag{JW1}
\]
The event concerns the complete original \(\xi\), before any
deletion. It is not a test imposed on a resampled retained set.
For subsequent observables, any measurable \(T\subseteq S\) is
allowed.

An Euler trail cannot immediately reverse a step: that would
traverse the same undirected edge a second time. After its first
step, there is one straight direction and at most four turning
directions. Therefore the number of length-\(M\) trails starting at
\(a\) with at most \(M/8\) turns is at most
\[
 6\sum_{k\le M/8}\binom{M-1}{k}4^k
 \le 6\left(\frac{5\sqrt2}{4}\right)^M.
 \tag{JW2}
\]
For the last inequality, set \(z=1/16\) and use
\[
 \sum_{k\le M/8}\binom{M-1}{k}4^k
 \le z^{-M/8}(1+4z)^{M-1}
 \le\left(\frac{5\sqrt2}{4}\right)^M.
\]
Words that revisit an edge, miss the prescribed endpoint, or fail to
produce an admissible parity record are harmless overcounts.

To count records rather than representations, select a canonical
minimizing Euler trail, using lexicographic tie-breaking. Its
direction word determines every edge of \(\xi\) and hence \(S\).
This is an injection of the admissible records into the catalog in
JW2. No additional factor for branching, path decompositions, or
locations of junctions is omitted.

## Exact source weight of the whole class

The complete-record formula in CL3--CL7 gives, for fixed marks,
\[
 Q_{\beta(v_R)}^{ac}(S,\xi)
 =\frac{t_{v_R}^{M}}
        {G_{\beta(v_R)}(a,c)\,A_{\infty,S}(v_R)}.
 \tag{JW3}
\]
The finite insertion product defining \(A_{\infty,S}\) includes
the entire vacuum exterior and satisfies \(A_{\infty,S}\ge1\).
Thus dropping this factor is a valid upper bound; it is not a
replacement of the exterior by an isolated source graph.

The pairwise estimate TS26 gives
\(G_{\beta(v_R)}(a,c)\ge c h_R\) uniformly over the actual marks,
for all large selected \(R\). The inherited planar comparison
\(t_c\le\sqrt2-1\) yields
\[
 q:=\frac{5\sqrt2}{4}t_c
 \le\frac54(2-\sqrt2)<\frac34.
 \tag{JW4}
\]
The last strict inequality follows from \(\sqrt2>7/5\).
All trails have \(M\ge m_0:=\lceil d_0R\rceil\).

Combining JW2--JW4, for every fixed integer \(j\ge0\),
\[
 \boxed{\quad
 E_{\widehat Q_{v_R}}[\mathbf1_{\mathcal F_R}M^j]
 \le\frac{C_j}{h_R}\sum_{m\ge m_0}m^jq^m
 \le\frac{C_j}{h_R}(R+1)^j q^{m_0}.
 \quad}
 \tag{JW5}
\]
Constants can depend on the fixed source sector and \(j\).
The first displayed \(C_j\) may be enlarged in the second inequality.
The same statement holds under \(Q_0\), using \(G_c(a,c)\) in JW3.

The estimate is uniform at each source pair and is then averaged
with the unchanged normalized prior \(\pi_0\). There is no count of
source pairs and no division by the probability of the geometric
event. No upper mass cutoff or confinement to \(W_R\) was needed.
The factors for all possible complete exterior parity configurations
are already present in JW3.

More generally, imposing \(M\ge b_R\ge m_0\) replaces the last
bound by
\[
 \frac{C_j}{h_R}(b_R+1)^j q^{b_R}.
 \tag{JW6}
\]
In particular a target-mass band with \(N\ge a_0/h_R\) has
\(M\ge N-1\), giving exponential decay in \(h_R^{-1}\), not merely
in the source separation \(R\).

## Granting the full JT5 gain still gives vanishing credit

All vacuum quantities in this section are evaluated in their
infinite free domains, for the same record and the same
\([\tau_R,u_R]\). Let \(T\subseteq S\) be any existing retained
set, let \(M_T\) count its original odd edges, and put
\[
 C_{\tau,u}(T)=\int_{\tau_R}^{u_R}D_s(T)\,ds,\qquad
 Z_R(T)=u_RM_T-C_{\tau,u}(T).
\]
Connectedness of the complete record gives \(N\le M+1\le2M\).
The already proved TS11--TS13 estimates imply
\[
 \begin{aligned}
 |Z_R(T)|
 &\le C u_RM\log(2/u_R),\\
 \left|C_{\tau,u}(T)-\sum_{x\in T}C_{\tau,u}(\{x\})\right|
 &\le C u_RM\log(2/u_R).
 \end{aligned}
 \tag{JW7}
\]
These estimates are used only to weight the complete class in
JW5. They are not a new global response bound or a capped
single-point certificate.

For any event \(E_R\) of the original experiment, JW5 with \(j=1\)
therefore gives
\[
 \boxed{\quad
 E_{\widehat Q_{v_R}}
       [\mathbf1_{E_R\cap\mathcal F_R}|Z_R(T)|]
 +E_{\widehat Q_{v_R}}\!\left[
   \mathbf1_{E_R\cap\mathcal F_R}
   \left|C_{\tau,u}(T)-\sum_{x\in T}C_{\tau,u}(\{x\})\right|\right]
 \le C_L(R+1)(\log R)^2q^{m_0}=o(1).
 \quad}
 \tag{JW8}
\]
No temperature-resampled native record enters either expectation.

There is also a bound on the favorable term in JT5 **before**
subtracting its unfavorable terms. JT9, with
\(G_s\le1\) and \(G_s*G_s\le B_s\le C\log(2/\tau_R)\), gives
pointwise
\[
 \Delta\mathcal U(T)+\Delta\mathcal W(T)
 \le C u_RM^2\log(2/\tau_R),\qquad
 \Delta\mathcal A(T)\le C u_RM\log(2/\tau_R).
\]
The \(M^2\) here is necessary for this use; the separate positive
pieces are not bounded by the linear-\(M\) score estimate JW7.
Applying JW5 with \(j=1,2\) proves
\[
 \boxed{\quad
 E_{\widehat Q_{v_R}}\!\left[
   \mathbf1_{E_R\cap\mathcal F_R}
   (\Delta\mathcal U+\Delta\mathcal W+\Delta\mathcal A)\right]
 \le C_L(R+1)^2(\log R)^2q^{m_0}=o(1).
 \quad}
 \tag{JW9}
\]
The bound is uniform over a choice of ordering in JT2 made from
the record and kept fixed during the thermal interpolation.
It retains the complete coupling ranges in JT3.

Consequently, even granting the whole class the maximal possible
positive credit \(\Delta\mathcal U\), without charging
\(\Delta\mathcal W+\Delta\mathcal A\), supplies no fixed positive
amount to the original mean. This is the weighted failure:
no sign claim about the full-lattice response of an individual
low-turn record is required.

## A sparse three-dimensional witness

The class in JW1 is not confined to nearly straight arms or thin
layers. Here is a family with mass of order \(R^{3/2}\) distributed
through a three-dimensional box.

For a transparent integer construction, take an odd integer
\(m\to\infty\), put \(R=m^4\), \(d=m^3\), and place the
\(m^2\) horizontal lattice segments
\[
 \{(x,id,jd):0\le x\le R\},\qquad 0\le i,j<m.
\]
Order their \((i,j)\) indices by a nearest-neighbor Hamiltonian
snake on the \(m\)-by-\(m\) coarse square. Traverse successive
horizontal segments in opposite directions. Join successive
segments by the straight length-\(d\) connector on the face
\(x=0\) or \(x=R\) where their traversals meet.

The connectors on each face form a matching of coarse-grid edges:
successive coarse edges are assigned to opposite faces. Distinct
matching edges have lattice distance at least \(d\), and a
connector has no contact with a nonincident horizontal segment.
At each incident corner, the nearest nonconsecutive vertices have
Manhattan distance two. For \(d\ge3\), the induced lattice graph
on the resulting vertex set is therefore exactly a simple path.
The full native record with this odd path and no other incident
odd edges is admissible.

Its edge and turn counts are
\[
 M=m^2R+(m^2-1)d\asymp R^{3/2},\qquad
 K=2(m^2-1),\qquad \frac K M=O(R^{-1}).
 \tag{JW10}
\]
For all large \(R\) it lies in \(\mathcal F_R\).
Its two endpoints are separated by order \(R\).

Since the induced graph is a path, its full lattice edge boundary is
\(b(S)=6|S|-2(|S|-1)=4|S|+2\). Once the mass cutoff and guard are
met, this is in the large-boundary sector of SP7. The bound JW11
also makes the old density test at radii \(r\ge(\log R)^2\) fail
to delete any point for large \(R\):
\(Cr^{3/2}< (\log R)^{-1/4}r^3\). Thus this witness can occur in
the literal SP14 retained experiment with \(T=S\), not merely in
a different geometric test.

For every center \(z\) and \(1\le r\le R\), the horizontal
segments and the two connector faces give
\[
 |S\cap Q_r(z)|
 \le C\left(r+\frac{r^2}{d}+\frac{r^3}{d^2}\right)
 \le Cr^{3/2}.
 \tag{JW11}
\]
For the horizontal segments, there are at most
\(C(1+r/d)^2\) intersecting transverse grid points, each
contributing at most \(Cr\) vertices. For a connector face,
the two families of coarse grid lines contribute at most
\(C(r+r^2/d)\). Finally \(d^2=R^{3/2}\) proves the last
inequality. This is stronger than MO16. Since all MO14 thresholds
divided by \(r^{3/2}\) tend to infinity, the MO deletion removes
no vertices of this family for sufficiently large scales.

For every unit vector \(n\), every slab center \(b\), and
\(0\le w\le R\),
\[
 \frac{|S\cap\{z:|n\cdot z-b|\le w\}|}{|S|}
 \le C\left(\frac{w+1}{R}+\frac1m\right).
 \tag{JW12}
\]
If \(|n_x|\ge1/\sqrt3\), each horizontal segment contributes
at most \(C(w+1)\) vertices. Otherwise at least one transverse
component has absolute value at least \(1/\sqrt3\); at each
fixed \(x\) and fixed other transverse grid coordinate, at most
\(C(1+w/d)\) grid points are allowed. Divide these counts by
\(m^2R\). All connector vertices together have fraction
\(O(1/m)\), which gives the remaining term.
Thus every width-\(o(R)\) slab contains \(o(|S|)\), uniformly
even over directions and centers chosen after seeing the record.

Integer rounding gives the same construction on every large
selected SQ scale: take an odd \(m\asymp R^{1/4}\) and
\(d\asymp R/m\). Choosing a smaller fixed proportionality
constant in \(m\) puts the mass below any prescribed positive
cutoff \(b_0/h_R\), while retaining mass of order \(h_R^{-1}\).
A fixed smaller box can be placed between the source planes
of separated interior marks; chord-free rectilinear stems in
the two disjoint outer half-slabs connect it to those marks.
These stems have total length \(O(R)\), \(O(1)\) turns, and
local occupation \(O(r)\). They preserve JW10--JW12 and
the induced-path property. This embedding does not select a
new prior: JW5 is already uniform over the original marks.

The parent-before-child forest calculation in
[native-joint-sign-geometry.md, JG2](native-joint-sign-geometry.md)
gives \(\mathcal A_\beta(S)=0\) for a suitable ordering, in
the full lattice exterior. At the restoration step, the
vertex has become a leaf or an isolated vertex, which is
why its repeated-star insertion is exactly one. This does
not erase the physical negative edge charge in JD10.

Even for this three-dimensional family, the sign of
\(\Delta\mathcal U-\Delta\mathcal W\) has not been computed.
The conclusion instead comes from the entire catalog:
the family lies inside JW1, and JW9 already pays every
admissible low-turn placement, endpoint-compatible routing,
and branching record. The available favorable term has
vanishing original weight even if it is given its best sign.

## The fixed JD17 budget stays on the complement

Now take the literal event and retained set of SP14, or a
replacement already proved to inherit SP16. Let
\[
 \Theta=p_0\log(p_0/r_0)-r_0/e>0.
\]
For clarity write a superscript \(\mathcal F\) or
\(\mathcal F^c\) on a JD16 mean when its expectation is
additionally restricted to that class.

The individual JD16 terms on \(\mathcal F_R\) are all
negligible. Indeed, pointwise,
\[
 \int_{\tau_R}^{u_R}\mathscr R_s(T)\,ds
       \le\sum_{x\in T}C_{\tau,u}(\{x\}),\qquad
 \int_{\tau_R}^{u_R}|\mathscr H_s(T)|\,ds
       \le C_{\tau,u}(T)+\sum_{x\in T}C_{\tau,u}(\{x\}),
\]
and \(|E(T)|\le3|T|\le6M\). Together with JW5--JW7 these give
\[
 u_Rm_R^{\mathcal F}
 +c_R^{\rm pt}n_R^{\mathcal F}
 +\kappa_Re_R^{\mathcal F}
 +\mathfrak R_R^{\mathcal F}
 +|\mathfrak H_R^{\mathcal F}|
 \le C_L(R+1)(\log R)^2q^{m_0}=o(1).
 \tag{JW13}
\]
In particular,
\[
 |\mathcal K_R-\mathcal K_R^{\mathcal F^c}|=o(1).
 \tag{JW14}
\]

In the alternative \(p_R\ge p_0,\ r_R\le r_0\) that SP17
is intended to contradict, SP16 and JD18 therefore imply
\[
 \boxed{\quad
 \mathcal K_R^{\mathcal F^c}\ge\Theta-o(1),\qquad
 \kappa_Re_R^{\mathcal F^c}\ge\rho_c\Theta-o(1).
 \quad}
 \tag{JW15}
\]
The second statement identifies an explicit nonvanishing
negative-overlap charge that remains outside the tested class.
It is not asserted to equal the net JD17 gap: the other
signed terms must still be kept.

For any fixed desired improvement margin \(\delta>0\),
JW9 makes the entire favorable JT5 contribution of
\(\mathcal F_R\) smaller than \(\delta/2\) for all large
scales. Thus proving even a maximally favorable geometric
sign on this whole class cannot supply that margin to
the original SP17 mean. The remaining records retain the
same fixed threshold; no conditional renormalization
turns the rare class into a positive-weight mechanism.

This is a conclusive weighted failure of the tested
long-run geometry mechanism. It is not a counterexample
to SP17, and it does not determine the signed thermal
surplus on the high-turn complement. No new absolute
modulus or local certificate is pursued here.
