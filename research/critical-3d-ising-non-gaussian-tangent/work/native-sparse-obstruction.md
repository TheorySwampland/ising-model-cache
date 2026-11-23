# Sparse native records with an uncompensated logarithmic score

This is a counterexample to a **deterministic** compensation lower bound from
the specific sparsity condition DT9. It is an actual complete native record
in the infinite free two-source law, has \(N\asymp h_R^{-1}\), has full boundary
\(b(S)\asymp N\), and survives the entire density deletion DT3–DT4 with
\(D=\varnothing\). Nevertheless
\(u_R|\xi|-C_{u_R}^{\infty}(S)\ge c\log R\).

Neither example below is a counterexample to the averaged inequality SP17.
Sections 1–5 give a separated-block example, whose short-scale dense class
has a vanishing weighted cost and is removed by a lower density-test cutoff.
Sections 6–9 give a stronger parallel-slab example that **also passes the
sublogarithmic cutoff**. Its heat-loss upper bound uses the finite width of
the complementary slabs. A different local pair count still pays its
positive-score mean. These are quantitative tests of the pointwise inference;
the original-law mean inequality SP17 remains open.

All estimates below are on the bounded-height SQ subsequence. Thus
\(h_R\asymp R^{-3/2}\), the global critical upper is
\(G_c(x)\le C(1+|x|)^{-3/2}\), and the existing infinite-exterior estimate is
\[
 C_u^\infty(F)
 \le3p_*u|F|+C b(F)u\log(2/u),
 \qquad p_*={t_c\over1+t_c},\qquad 3p_*<1.
 \tag{SG1}
\]
The sharper coefficient needed below also holds:
\(3p_*<23/24\), by \(t_c\le\sqrt2-1\).

## 1. Size and placement of the blocks

Keep exactly the test from DT3,
\[
 \ell_R=\lceil(\log R)^2\rceil,\qquad
 \theta_R=(\log R)^{-1/4},\qquad u_R=Lh_R\log R.
 \tag{SG2}
\]
Choose the deterministic integers
\[
 w=12\left\lfloor{(\log R)^{3/2}\over12}\right\rfloor,
 \qquad d=8\ell_R,
 \qquad m=\left\lfloor{\alpha R^{3/4}\over w^{3/2}}\right\rfloor,
 \qquad K=m^2,
 \tag{SG3}
\]
where \(\alpha>0\) is fixed and \(R\) is sufficiently large that \(w\ge12\)
and \(m\ge2\). Rounding changes no asymptotic estimate. Place copies of the
cube \(\{0,\ldots,w-1\}^3\) at origins \((id,0,jd)\),
\(0\le i,j<m\). Their total horizontal span satisfies
\[
 md=O_\alpha(R^{3/4}(\log R)^{-1/4})=o(R).
 \tag{SG4}
\]
In every cube use the dimer-cavity Hamiltonian cycle of
[native-vacuum-cavity.md, CV5–CV7](native-vacuum-cavity.md), before its final
edge is cut. This deletes exactly \(w^3/24\) vertices in \(w^3/48\) isolated
dimer cavities and retains \(23w^3/24\) vertices. The construction leaves
both bottom-face horizontal edges
\[
 A=\{(6,0,0),(7,0,0)\},\qquad
 B=\{(8,0,0),(9,0,0)\}
 \tag{SG5}
\]
untouched. Their translates will be the two ports of each block. The same
cycle construction is used in every block; no unproved Hamiltonian property
of a perforated region is assumed.

## 2. An explicit single native path through every block

All connecting vertices have negative \(y\), so they are outside the blocks.
First merge the blocks within every row \(j\). For horizontally neighboring
blocks \((i,j)\), \((i+1,j)\), remove port \(B\) from the left cycle and port
\(A\) from the right cycle. Write their endpoint coordinates along \(x\) as
\[
 a_0=id+8,\quad a_1=id+9,\quad
 b_0=(i+1)d+6,\quad b_1=(i+1)d+7,
 \qquad z=jd.
\]
Join \(a_0\) to \(b_1\) by descending to \(y=-2\), moving horizontally in
\(x\), and ascending to \(y=0\). Join \(a_1\) to \(b_0\) in the same way at
\(y=-1\). The deep path has its vertical legs outside the \(x\)-interval
of the shallow path, so these paths are disjoint. Their lengths are
\(d+3\) and \(d-1\), hence together they introduce exactly \(2d\) new
vertices. Each splice merges two disjoint cycles into one.

The resulting row cycles are joined in a serpentine order. Between rows
\(j\) and \(j+1\), use the rightmost blocks if \(j\) is even and the
leftmost blocks if \(j\) is odd. In the rightmost blocks the unused port is
\(B\); in the leftmost blocks it is \(A\). Remove these two matching ports,
descend from their four endpoints to \(y=-3\), and connect matching
\(x\)-coordinates by two straight paths in \(z\). These two paths each
have length \(d+6\) and together introduce \(2d+10\) vertices. Their
vertical legs are at the unused side of the row endpoint, outside its
horizontal connector interval. They therefore meet neither a row connector
nor another inter-row connector. Every port is used at most once.

After these \(K-1\) splices there is one Hamiltonian cycle through all
retained block vertices and connecting vertices. Its number of connecting
vertices is exactly
\[
 n_{\rm con}=2d(K-1)+10(m-1).
 \tag{SG6}
\]
The port \(A\) of the first block \((0,0)\) is still unused. Cut it and
attach the two disjoint stems
\[
 \{(6,-k,0):1\le k\le R\},\qquad
 \{(7,-k,0):1\le k\le2R\}.
 \tag{SG7}
\]
They do not meet any connector: horizontal connectors at \(z=0\) start at
\(x=8\), and inter-row connectors using \(x=6,7\) begin only in later rows.
The result is a simple Hamiltonian path \(\xi\) with sources
\(a=(6,-R,0)\), \(c=(7,-2R,0)\). Declare every other odd edge incident to its
vertex set \(S\) absent. Thus \((S,\xi)\) is a complete admissible native
record, with every interior path vertex of odd-support degree two and its
two source vertices of degree one. In particular
\[
 N=|S|=\frac{23}{24}Kw^3+n_{\rm con}+3R,\qquad
 M=|\xi|=N-1.
 \tag{SG8}
\]
Its two source marks are separated by exactly \(R\) in sup norm. Equations
(SG4) and (SG7) place the whole record in a fixed \(O(R)\) guard inside the
SQ margins, after the same fixed rescaling used for the source sector.

## 3. The entire DT9 test is passed

Assign each block and its adjacent connecting paths to a bounded number of
the coarse \(d\)-by-\(d\) cells in the \(x,z\) plane. Each such cell contains
at most \(C(w^3+d)\) record vertices outside the two long stems. A cube of
radius \(r\) intersects at most \(C(1+r/d)^2\) cells. The stems contribute
at most \(C(r+1)\) additional vertices. Therefore, uniformly in every lattice
center \(x\),
\[
 |S\cap Q_r(x)|
 \le C(w^3+d)(1+r/d)^2+C(r+1).
 \tag{SG9}
\]
This upper remains valid when the observation cube is larger than the whole
array. Since \(d=8\ell_R\), for every \(r\ge\ell_R\),
\[
 \frac{|S\cap Q_r(x)|}{(2r+1)^3}
 \le C\frac{w^3+d}{\ell_R^3}+C\ell_R^{-2}
 \le C(\log R)^{-3/2}.
 \tag{SG10}
\]
The right side is eventually strictly less than
\(\theta_R=(\log R)^{-1/4}\). Thus **every tested density event is empty**:
\[
 D_{r_j}(S)=\varnothing\quad\hbox{for all DT3 radii},\qquad
 D(S)=\varnothing,\qquad T(S)=S,\qquad M_T=M.
 \tag{SG11}
\]
This is stronger than DT9, and does not rely on clipping the record at the
guard boundary. The remaining set is sparse at every radius required by the
published density test, although it contains dense blocks at the smaller
radius \(w=(\log R)^{3/2}\).

## 4. A positive logarithmic exponent in the sparse large-boundary class

Let \(F\) fill just the specified dimer cavities in every block and retain
all connecting vertices and stems. Every such dimer is an isolated
complementary component of \(S\), unaffected by the connectors. The exact
forest-cavity identity CV4 therefore gives
\(C_u^\infty(S)=C_u^\infty(F)\). This identity does not require any assertion
about possible additional complementary components of \(F\).

The counts and a boundary upper bound are
\[
\begin{gathered}
 |F|=Kw^3+n_{\rm con}+3R,\\
 b(F)\le C(Kw^2+Kd+R),\qquad
 b(S)=b(F)+10\,\frac{Kw^3}{48}.
\end{gathered}
 \tag{SG12}
\]
Here each dimer contributes exactly ten crossing edges. From (SG3),
\[
\begin{gathered}
 Kw^3\asymp\alpha^2R^{3/2},\qquad
 \frac{n_{\rm con}+3R}{Kw^3}=O(d/w^3+R^{-1/2})=o(1),\\
 \frac{b(F)\log R}{Kw^3}
 =O\!\left(\frac{\log R}{w}
       +\frac{d\log R}{w^3}+\frac{\log R}{\sqrt R}\right)=o(1),\\
 \frac{b(S)}N\longrightarrow\frac5{23}.
\end{gathered}
 \tag{SG13}
\]
Combining (SG1), the forest identity, and \(M=N-1\) yields
\[
\begin{aligned}
 X_R&=u_RM-C_{u_R}^\infty(S)\\
 &\ge\left(\frac{23}{24}-3p_*\right)u_RKw^3
       +(1-3p_*)u_R(n_{\rm con}+3R)-u_R
       -C b(F)u_R\log(2/u_R)\\
 &\ge c_{\alpha,L}\log R
 \qquad\hbox{for all sufficiently large selected }R.
\end{aligned}
 \tag{SG14}
\]
The last error is \(o(\log R)\), not asserted to be \(o(1)\). The strict
coefficient follows from \(23/24>3p_*\), and the lower bound on
\(R^{3/2}h_R\) pays the final positive constant. Taking fixed \(\alpha\)
sufficiently small ensures \(N\le b_0/h_R\) for any prescribed fixed
\(b_0>0\), while preserving \(N\asymp h_R^{-1}\).

Thus for every fixed \(\varepsilon>0\), the record eventually belongs to
\[
 \{S\subset W_R,\ N\le b_0/h_R,
             b(S)>\varepsilon N/\log R,\ |D|<N/4\}=A_R^*.
 \tag{SG15}
\]
It is not a member of the earlier small-boundary class or of the class
discarded by DT8. Since \(T=S\), its sparse exponent \(Z_R\) equals the full
exponent \(X_R\). In particular DT9 cannot imply a pointwise
\(C_{u_R}(T)\ge u_RM_T-O(1)\) on this remaining event.

For every fixed \(R\), the record has positive probability in the actual
infinite source law. The finite parity count is
\(t_c^M/[G_{H,c}(a,c)A_{H,c,S}]\), and the finite crossing product bounds
and limits \(A_{H,c,S}\) exactly as in IT18. The same support statement holds
at every fixed auxiliary subcritical temperature. This positivity is not
uniform in \(R\). The order is always: fix the record, the sources, \(R\),
and \(u_R\), take free exhaustion, then take the SQ scale limit.

## 5. Its whole short-scale dense class has a vanishing mean cost

The preceding counterexample does not contradict the desired SP17 mean.
For clarity, one can pay the associated actual-law class directly. Fix
constants \(c_1,\eta>0\), and define \(H_R(w)\) to be the event of localized
records for which at least \(\eta N\) vertices \(x\in S\) satisfy
\(|S\cap Q_w(x)|\ge c_1w^3\). The event can include an upper mass cutoff,
but none is needed for the estimate. Its ordered near-pair count obeys
\[
 \mathbf1_{H_R(w)}N
 \le\frac1{c_1\eta w^3}
        \sum_{x,y\in S\cap W_R}
                  \mathbf1_{\{|x-y|_\infty\le w\}}.
 \tag{SG16}
\]
The original-law two-visit bound DT2 and
\((X_R)_+\le3u_RN\) therefore give
\[
 \boxed{\quad
 E_{Q_0}[\mathbf1_{H_R(w)}(X_R)_+]
 \le C_{L,c_1,\eta}\frac{\log R}{w^{3/2}}
 =O((\log R)^{-5/4})\longrightarrow0.
 \quad}
 \tag{SG17}
\]
This estimate is uniform in the separated actual marks, hence valid under
the same fixed source mixture. It charges every arrangement in this class
to one near-pair count; it does not sum separately over paths or block
placements. Almost all vertices of the constructed record are in its blocks,
and \(Q_w(x)\) contains the whole block for each block vertex. Thus (SG16)
applies to the construction for fixed \(c_1,\eta>0\).

Any density deletion whose minimum radius is at most \(w/2\), whose tested
radii are dyadic, and whose density threshold tends to zero, also detects
all those block vertices. Choose a tested radius between \(w\) and \(2w\);
the density around each block vertex is bounded below by a fixed positive
constant at that radius. In particular a proposed minimum
\((\log R)^a\), \(2/3<a<1\), removes a fraction \(1-o(1)\) of this record's
vertices. Equation (SG17) independently verifies a vanishing positive-score
cost for this class.

The constructive failure mechanism certified by (SG14) uses
\(w/\log R\to\infty\): this makes the filled-block boundary term in (SG1)
small relative to \(u_RN\). If the block width is forced below \(\log R\),
the same upper bound no longer proves a positive residual score. It does
not prove that such a residual is absent. The next construction uses a
different geometric estimate and does survive the sublogarithmic test.

## 6. A vacuum heat-loss upper bound inside a thin complementary region

Let \(C\) be any rectangular lattice box whose width in one coordinate is
at most \(w\); its other two lengths can be arbitrarily large. Let \(H\)
be a finite free outer graph containing \(C\) and its incident edges.
At \(t_s=e^{-s}t_c\), write \(p_{D,s}(e)\) for the sourceless odd occupation
of a present edge in \(D\). Then, uniformly for small \(s\ge0\),
\[
 \boxed{\quad
 \sum_{e\in E(C)}[p_{H,s}(e)-p_{C,s}(e)]
       \le C_0 b(C)\log(2+w).
 \quad}
 \tag{SG18}
\]
The bound is independent of the two long side lengths and of the size of
the exterior graph.

Indeed, delete the edges crossing \(C\) in any order. For a surviving
\(e\in E(C)\) and the currently deleted edge \(f\), the exact one-edge
formula and the parity occupation identity give
\[
 p_{D,s}(e)-p_{D\setminus f,s}(e)
  =\frac{t_s^2}{(1-t_s^2)[1-t_sG_{D,s}(f)]}
       \operatorname{Cov}_{D,s}(\sigma_e,\sigma_f).
 \tag{SG19}
\]
The coefficient is uniformly bounded. Lebowitz and GKS bound the covariance
by the two crossed products of the original critical correlations, hence
by \(C(1+\operatorname{dist}(e,f))^{-3}\) using the global bounded-height
upper. For each fixed boundary edge \(f\),
\[
 \sum_{e\in E(C)}(1+\operatorname{dist}(e,f))^{-3}
       \le C\log(2+w).
 \tag{SG20}
\]
To verify this explicitly, the shells up to radius \(w+2\) contain at most
\(Cr^2\) relevant vertices and give a harmonic sum. Above that radius, the
intersection of a shell with a width-\(w\) slab has at most \(Cwr\)
vertices, so its remaining sum is at most
\(Cw\sum_{r>w}r^{-2}=O(1)\). Endpoint shifts and edge multiplicities only
change the constant. Summing (SG19) first over \(e\), then over the deleted
boundary edges, proves (SG18). There is no random-domain reflection
positivity and no assumption of independent responses.

The important distinction is that (SG18) contains \(\log w\), even when
the tangential side lengths are of order \(R^{1/2}\) or larger. A full-box
bubble bound would incorrectly lose that geometric improvement.

## 7. Parallel slabs give a genuine sublogarithmic sparse record

Choose the even integers
\[
\begin{gathered}
 k=2\lceil(\log\log R)^2\rceil,\qquad
 w=2\lceil(\log R)^2/2\rceil,\\
 B=2\left\lfloor{\alpha R^{1/2}(w/k)^{1/3}\over2}\right\rfloor,
 \qquad n=\lfloor B/(k+w)\rfloor,
 \qquad H=nk+(n-1)w.
\end{gathered}
 \tag{SG21}
\]
For large \(R\), \(n\ge2\), \(B\ge12\), and \(H\asymp B=o(R)\).
Let
\[
 S_j=\{0,\ldots,B-1\}\times
       \{j(k+w),\ldots,j(k+w)+k-1\}\times
       \{0,\ldots,B-1\},\qquad 0\le j<n.
 \tag{SG22}
\]
These are solid slabs of thickness \(k\), separated by gaps of width \(w\).

There is an explicit Hamiltonian cycle in each slab with retained ports
\(\{(6,y_j,0),(7,y_j,0)\}\) and
\(\{(6,y_j+k-1,0),(7,y_j+k-1,0)\}\), where \(y_j=j(k+w)\).
For completeness, in each plane of fixed \(z\), traverse the bottom
\(y\)-row in increasing \(x\), then snake in decreasing \(x\) through the
remaining \(k-1\) rows, ascending in odd columns and descending in even
columns. This gives a Hamiltonian cycle of the \(B\)-by-\(k\) rectangle.
Merge consecutive plane cycles using alternating bottom-row edges
\(x=2\)--\(3\) and \(x=4\)--\(5\), exactly as in the earlier cycle
construction. The two stated ports at \(x=6\)--\(7\) remain present.

Merge successive slab cycles by removing the top port of \(S_j\) and
the bottom port of \(S_{j+1}\). For each of their two matching
\(x\)-coordinates, step from \(z=0\) to \(z=-1\), traverse the gap in
\(y\), and step back to \(z=0\). The two connecting paths are disjoint;
each has length \(w+3\). Distinct gap connectors use disjoint \(y\)
intervals. They introduce exactly \(2(n-1)(w+2)\) new vertices, all
outside the bounding box
\[
 F_0=\{0,\ldots,B-1\}\times\{0,\ldots,H-1\}
                         \times\{0,\ldots,B-1\}.
\]
Cut the unused bottom port of \(S_0\) and add the stems (SG7). They meet
no gap connector. The resulting single Hamiltonian path is a complete
admissible native record \((S,\xi)\), with the same separated source
marks \(a,c\) as before and
\[
 N=nkB^2+2(n-1)(w+2)+3R\asymp\alpha^3R^{3/2},
 \qquad M=N-1.
 \tag{SG23}
\]
Let \(F\) be \(F_0\) together with the gap connectors and the long stems.
Basic boundary counting gives
\[
 b(S)=2nB^2+4nkB+O(B+R)\sim 2N/k,
 \qquad b(F)\le C(B^2+R).
 \tag{SG24}
\]
In particular \(b(S)\gg N/\log R\). The record is not in the already
paid small-boundary class.

For any radius \(r\ge k\), the number of intersected slabs is at most
\(C(1+r/w)\), and each contributes at most \(Ckr^2\) vertices. The
connectors and stems lie on four lines parallel to the \(y\)-axis and
contribute at most \(C(r+1)\). Hence, uniformly in the center,
\[
 \frac{|S\cap Q_r(x)|}{(2r+1)^3}
       \le C\left(\frac{k}{r}+\frac{k}{w}+r^{-2}\right).
 \tag{SG25}
\]
For every fixed \(a>1/4\), the right side is
\(o((\log R)^{-1/4})\), uniformly over \(r\ge(\log R)^a\). Thus both
the published DT3–DT4 deletion and a deletion beginning at
\((\log R)^a\), \(2/3<a<1\), with the same or any more slowly vanishing
density threshold, leave \(D=\varnothing\) and \(T=S\). The original
record itself is sparse, not merely its intersection with the guard.

## 8. Its compensation is strictly smaller than its native cost

Write \(C_j\), \(0\le j<n-1\), for the full gap boxes inside \(F_0\).
Each has dimensions \(B\)-by-\(w\)-by-\(B\). We prove
\[
 \boxed{\quad
 C_u^\infty(S)
 \le3p_*uN+C u\frac{N}{k}\log(2+w)
                  +C u(B^2+R)\log(2/u).
 \quad}
 \tag{SG26}
\]
This estimate is taken at the original \(u\); there is no change of source
law or temperature parameter.

Work first in a finite free outer graph containing \(F\) and its incident
edges. The derivative of the compensator is the sum of the occupations of
removed edges and the occupation losses on surviving edges. All terms are
nonnegative. The removed edge count is exactly \(3N+b(S)/2\), so their
integrated contribution is at most
\(up_*[3N+b(S)/2]\).

For edges wholly inside a gap box \(C_j\), the actual graph
\(H\setminus S\) contains the free graph \(C_j\). GKS therefore gives
\(p_{H\setminus S,s}(e)\ge p_{C_j,s}(e)\). Equation (SG18), integrated
over \(0\le s\le u\), bounds the contribution of all these gap edges by
\[
 C u\sum_j b(C_j)\log(2+w)
       \le C u nB^2\log(2+w).
 \tag{SG27}
\]
Every surviving edge meeting the boundary of \(F_0\) but not wholly inside
or outside it can be bounded by its full occupation; there are at most
\(b(F_0)=O(B^2)\) such edges.

All remaining surviving edges have both endpoints outside \(F\).
Since \(S\subset F\), their losses are at most the losses obtained by
deleting \(F\). For this exterior part alone, the crossing-factor proof
of (IT21b) gives
\[
 \int_0^u\sum_{e\in E(H\setminus F)}
      [p_{H,s}(e)-p_{H\setminus F,s}(e)]\,ds
       \le C u b(F)\log(2/u).
 \tag{SG28}
\]
To justify use of the crossing part, subtract the internal even-partition
factor from the exact factorization IT9. Its derivative is the sum of:
the crossing-edge occupations, the enhancement of internal occupations over
their isolated \(F\) values, and the displayed exterior losses. Each term
is nonnegative by GKS. Thus the exterior integral is bounded by the full
crossing-factor contribution; the coefficient \(3p_*u|F|\) is not needed
here. That contribution is bounded by the previously proved uniform local
thermal modulus, separately for each of the \(b(F)\) crossing factors.

These edge categories exhaust all surviving edges, including edges at gap
caps and near connectors. Combining their bounds, using (SG24) and
\(nB^2\le N/k\), proves (SG26), uniformly in the finite outer graph.
Pass to the exact finite-product infinite compensator at fixed \(R,S,u\).
This avoids subtracting two infinite total occupations at \(s=0\).

For the parameters (SG21),
\[
 \frac{\log(2+w)}k\longrightarrow0,\qquad
 \frac{(B^2+R)\log(2/u_R)}N
       =O\left[R^{-1/2}\log R
                         \bigl((w/k)^{2/3}+1\bigr)\right]
       \longrightarrow0.
 \tag{SG29}
\]
Let \(\delta=1-3p_*>0\). Equation (SG26) implies for all sufficiently
large selected scales
\[
 C_{u_R}^\infty(S)\le(1-\delta/2)u_RN,
 \qquad
 \boxed{\quad
 X_R=u_R(N-1)-C_{u_R}^\infty(S)
       \ge\tfrac12\delta u_RN-u_R
       \ge c_{\alpha,L}\log R.
 \quad}
 \tag{SG30}
\]
The same lower bound holds if the compensator is replaced by its integral
over \([\tau_R,u_R]\), since the omitted initial heat loss is nonnegative.
As before, \(\alpha\) can be chosen so that \(N\le b_0/h_R\), the record
has strictly positive probability at every fixed scale in both the critical
law and the subcritical base law of SP14, and no uniform probability is
asserted. This is a pointwise obstruction that survives the sublogarithmic
volume-density test.

## 9. A quantitative original-law test still pays the slab class

This stronger example is also not a counterexample to the averaged SP17.
Set \(r=\lfloor w/4\rfloor\). Every slab vertex has at least \(c k r^2\)
native vertices within \(Q_r(x)\): the ball contains the slab's full
thickness and at least one \(r\)-by-\(r\) tangential quadrant, even at a
corner. Slab vertices comprise \(1-o(1)\) of \(N\).

More generally, let \(P_R(k,r)\) be the original-law event of localized
records for which at least \(\eta N\) vertices have local mass at least
\(c_1kr^2\), with fixed \(c_1,\eta>0\). The same ordered near-pair count
as DT2 gives
\[
 E_{Q_0}[N\mathbf1_{P_R(k,r)}]
       \le\frac{C R^{3/2}}{k\sqrt r}.
 \tag{SG31}
\]
Consequently
\[
 \boxed{\quad
 E_{Q_0}[\mathbf1_{P_R(k,r)}(X_R)_+]
       \le C\frac{\log R}{k\sqrt r}
       \le\frac{C}{k}
       =O((\log\log R)^{-2})\longrightarrow0.
 \quad}
 \tag{SG32}
\]
This estimate applies to all arrangements in the specified local-mass class,
not only the displayed deterministic slab array. No counting of possible
paths, translations, or slab placements is needed. It uses the original
unconditioned source law, and therefore supplies an actual probability
weight for the failure mechanism rather than asserting that pointwise
admissibility obstructs the average.

The successful negative test is precise: neither DT9 nor its stated
sublogarithmic volume-density refinement can imply the needed pointwise
vacuum response, because (SG30) disproves that implication. The successful
mean test is (SG32), which removes this whole additional class by its
two-dimensional local mass growth. A lower heat-loss estimate on the
remaining actual records, and hence SP17 itself, has not been proved.
