# Forest cavities and a large-boundary compensation obstruction

This note stays on the native vacuum-compensation line. It gives an exact
cavity-filling identity and an explicit family of admissible native records
with \(b(S)\asymp |S|\) whose compensated exponent still grows like
\(\log R\). Thus the large-boundary condition defining the remaining moment
in [CL11–CL13](native-compensated-law.md) cannot by itself imply a deterministic
compensation lower bound. The construction is dense on mesoscopic cubes; no
nonvanishing probability or lower bound on that remaining moment is claimed.

## 1. Exact filling of a finite cavity

For a finite set \(S\subset\mathbb Z^3\), let \(F\) be its fill: adjoin every
finite nearest-neighbor connected component \(C_1,\ldots,C_m\) of
\(\mathbb Z^3\setminus S\). All these components lie in the finite bounding
box of \(S\), so \(F\) is finite. For sufficiently large finite free boxes
\(H\), the graph \(H\setminus S\) is the disjoint union of \(H\setminus F\)
and the \(C_i\). Consequently, at every parity edge parameter \(t\),
\[
 Z_{H\setminus S}^{\rm ev}(t)
   =Z_{H\setminus F}^{\rm ev}(t)
             \prod_{i=1}^m Z_{C_i}^{\rm ev}(t).
 \tag{CV1}
\]
Use the finite insertion factor
\(A_{H,t,S}=Z_H^{\rm ev}(t)/Z_{H\setminus S}^{\rm ev}(t)\), whose actual
infinite-exterior limit was proved in
[native-vacuum-exterior.md](native-vacuum-exterior.md). Equation (CV1) gives
\[
 A_{t,S}=A_{t,F}\prod_i[Z_{C_i}^{\rm ev}(t)]^{-1}.
 \tag{CV2}
\]
With \(t_u=e^{-u}t_c\), it follows exactly that
\[
 \boxed{\quad
 C_u^\infty(S)=C_u^\infty(F)
   -\sum_i\log\frac{Z_{C_i}^{\rm ev}(t_c)}
                        {Z_{C_i}^{\rm ev}(t_u)}
 \le C_u^\infty(F).
 \quad}
 \tag{CV3}
\]
The subtracted terms are nonnegative. If every induced cavity graph \(C_i\)
is a forest, its only even edge subset is empty, so
\(Z_{C_i}^{\rm ev}(t)=1\) for every \(t\). In this case
\[
 \boxed{\qquad C_u^\infty(S)=C_u^\infty(F)\qquad}
 \tag{CV4}
\]
for all \(u\ge0\). This concerns the parity partition function; the even
multiplicity factors of an integer current have already been summed out.
It applies to isolated vertices, dimers, and longer finite tree cavities.
No conditional current law, augmentation, or comparison of source priors is
used.

## 2. An explicit Hamiltonian record with many dimer cavities

Take an integer \(\ell\ge12\) divisible by twelve, and the filled cube
\(Q=\{0,\ldots,\ell-1\}^3\). Remove the following pairs of vertices:
\[
 \{(x-1,4j+1,z),(x,4j+1,z)\},
 \quad
 \begin{cases}
    x=2,6,10,\ldots,\ell-2,\\
    j=0,\ldots,\ell/4-1,\\
    z=1,4,7,\ldots,\ell-2.
 \end{cases}
 \tag{CV5}
\]
Every removed pair is strictly inside \(Q\). Different pairs have at least
two retained columns between them in the \(x\) direction, at least three
retained rows in the \(y\) direction, or at least two retained planes in the
\(z\) direction. Thus their induced complementary components are precisely
disjoint dimers. There are \(\ell^3/48\) dimers and \(\ell^3/24\) deleted
vertices. Write \(S_Q\) for the remaining cube.

Here is a complete construction of a Hamiltonian cycle on \(S_Q\).

1. In every plane \(z\), divide the square into horizontal strips
   \(4j\le y\le4j+3\). On each strip begin at \((0,4j,z)\), traverse its
   bottom row in increasing \(x\), then snake through columns
   \(x=\ell-1,\ell-2,\ldots,0\) using the three remaining rows. Odd columns
   are traversed from \(4j+1\) to \(4j+3\), and even columns in the reverse
   direction. The final vertex \((0,4j+1,z)\) closes to the initial vertex.
   This is a Hamiltonian cycle of that \(\ell\)-by-four strip.

2. When \(z\) is one of the selected planes in (CV5), the cycle has, at each
   selected even \(x\), the three-edge segment
   \[
    (x,4j+2,z)\to(x,4j+1,z)\to(x-1,4j+1,z)
                      \to(x-1,4j+2,z).
   \]
   Replace it by the single edge joining its first and last vertices. This
   removes exactly the dimer in (CV5). These replacements are disjoint and
   leave a single cycle through all remaining strip vertices.

3. Join consecutive strip cycles by a two-edge switch. Remove the
   horizontal edges with \(x\)-coordinates \(0,1\) in the upper row of the
   lower strip and the bottom row of the upper strip; add instead the two
   vertical edges across their common boundary at \(x=0\) and \(x=1\).
   These edges are distinct from all ear replacements. Each switch merges
   two disjoint cycles into one. The result is a Hamiltonian cycle on each
   perforated plane.

4. Join consecutive plane cycles in the same way. For the switch between
   planes \(z\) and \(z+1\), use the horizontal edge with endpoints
   \((2,0),(3,0)\) if \(z\) is even, and the edge with endpoints
   \((4,0),(5,0)\) if \(z\) is odd. Delete the matching edge in each plane
   and add the two vertical edges joining their endpoints. All these
   horizontal edges survive the previous steps. Alternation makes the two
   switches incident to any interior plane use distinct edges. Successive
   cycle merging therefore produces one Hamiltonian cycle on \(S_Q\).

The edge from \((6,0,0)\) to \((7,0,0)\) has not been used in a switch.
Delete it to obtain a Hamiltonian path with these two endpoints. Add the
two disjoint stems
\[
 P_1=\{(6,-k,0):1\le k\le R\},\qquad
 P_2=\{(7,-k,0):1\le k\le2R\},
 \tag{CV6}
\]
and let \(S=S_Q\cup P_1\cup P_2\). Declare the Hamiltonian path followed by
these stems to be exactly the native odd-edge record \(\xi\). Its distinct
source marks are \(a=(6,-R,0)\) and \(c=(7,-2R,0)\), with
\(|a-c|_\infty=R\). All other odd edges incident to \(S\) are absent. Every
non-source vertex has odd-support degree two and both sources have degree
one, so this is a literal admissible complete two-source record.

The complement of the full cube with the two stems is connected. For example,
away from the cube every vertex can move first off the plane \(z=0\), where
the stems lie, and then to infinity without meeting the set. Thus the only
finite cavities of \(S\) are the dimers in (CV5), and its fill is
\(F=Q\cup P_1\cup P_2\). The exact counts are
\[
 \begin{gathered}
 |F|=\ell^3+3R,\qquad
 N=|S|=\tfrac{23}{24}\ell^3+3R,\qquad M=|\xi|=N-1,\\
 b(F)=O(\ell^2+R),\qquad
 b(S)=b(F)+10\,\frac{\ell^3}{48}
      =\frac5{24}\ell^3+O(\ell^2+R).
 \end{gathered}
 \tag{CV7}
\]
The factor ten is the number of edges from a dimer to its surrounding retained
vertices. The stems and the selected source geometry fit a deterministic
\(O(R)\) guard inside the SQ margins after choosing fixed scale constants.
The construction is not restricted to the event of two independently
augmented currents meeting.

## 3. The effective exponent remains positive and logarithmic

Use an unbounded bounded-height SQ subsequence, so
\(h_R\asymp R^{-3/2}\), and fix \(u_R=Lh_R\log R\). Set
\(\ell\asymp\alpha\sqrt R\), rounding to a multiple of twelve, with fixed
\(\alpha>0\). The proved infinite-exterior bound (IT21b) and the exact forest
identity (CV4) give
\[
\begin{aligned}
 C_{u_R}^\infty(S)
 &=C_{u_R}^\infty(F)\\
 &\le3p_*u_R(\ell^3+3R)
       +C b(F)u_R\log(2/u_R)\\
 &=3p_*u_R(\ell^3+3R)+o(1),
 \qquad p_*=\frac{t_c}{1+t_c}.
\end{aligned}
 \tag{CV8}
\]
Since \(t_c\le\sqrt2-1\),
\[
 \kappa_{\rm hole}:=\frac{23}{24}-3p_*
 \ge\frac{23}{24}-3\frac{\sqrt2-1}{\sqrt2}>0.
 \tag{CV9}
\]
The actual record therefore satisfies
\[
\begin{aligned}
 X_R=u_RM-C_{u_R}^\infty(S)
 &\ge\kappa_{\rm hole}u_R\ell^3
       +3(1-3p_*)u_RR-u_R-o(1)\\
 &\ge c_{\alpha,L}\log R-o(1).
\end{aligned}
 \tag{CV10}
\]
Its full boundary is large:
\[
 \frac{b(S)}{N}\longrightarrow\frac5{23}>0.
 \tag{CV11}
\]
In particular this record lies on the large-boundary side of CL11 for every
fixed threshold \(\varepsilon N/\log R\), eventually. By taking fixed
\(\alpha\) small enough its mass can also obey \(N\le b_0/h_R\) for any
prescribed fixed \(b_0>0\). The positive lower scale \(N\asymp h_R^{-1}\)
and the coefficient in (CV10) then depend on that fixed choice.

The positive probability of this actual record in the infinite source law
is justified exactly as in IT18: its finite-box probability is
\(t_c^M/[G_{H,c}(a,c)A_{H,c,S}]\); the finite crossing product gives a finite
positive limit of the denominator and a uniform positive lower probability
for this fixed record. First fix \(R,S,\xi,u_R\), take the outer free graph
to infinity, then let the SQ scales grow. No positive probability uniform
in \(R\) is claimed.

Thus finite forest cavities can increase the complete boundary by order
\(N\) without increasing the vacuum compensator at all. Every response
certificate based only on the total number of crossing edges misses this
exact cancellation. The records constructed here still retain fixed positive
density in their \(\ell\asymp\sqrt R\) cube. At the smallest radius
\(\lceil(\log R)^2\rceil\) of
[the multiscale density test](native-sparse-compensator.md), all but an
\(o(1)\) fraction of their vertices lie in the dense set \(D\): the
cube's boundary layer and the two stems have negligible relative mass.
Thus \(|D|/N\to1\), and (DT8) bounds the entire containing dense-mass class
by \(E[\mathbf1_{\{|D|\ge N/4,\ S\subset W_R\}}(X_R)_+]
\le C(\log R)^{-7/4}\). This uses the actual source law and pays a
vanishing mean contribution, while the pointwise lower (CV10) stays true.
It supplies no lower bound on the unresolved moment CL13.

The new content is (CV3)–(CV4) and the explicit large-boundary native family
(CV5)–(CV11). It does not repeat the fixed-source attenuation argument or
the proof of the general infinite-exterior upper bound.
