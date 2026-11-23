# Testing local thermal cancellation after revealing a native component

This is a direct test of a proposed input for SP17: pay a retained native
edge by the vacuum heat loss of the domain left by a local revelation.
The exact edge identity leaves a positive source increment. An explicit
nearest-neighbor graph with a short cycle through every non-bridge edge
shows that this increment can account for more than ninety-four percent
of the native mass. Its complete native law is exactly the
same at every temperature, so moving to the already paid subcritical base
does not remove this obstruction.

The counterexample is to a **domain-uniform local cancellation step**, not
to SP17 in the original infinite critical lattice. A final calculation
retains the original full-lattice law and shows that the particular
counterexample family is exponentially rare there. Thus the finite
conditional law cannot replace the actual source-weighted experiment.
No ambient critical heat-loss lower bound is established. The complementary
[cycle-space calculation](native-cycle-response.md) tests the difference
between source-conditioned and independent vacuum cycle support.

## The positive source increment in the exact edge identity

Fix a finite free graph \(H\), a coupling \(\beta>0\), \(t=\tanh\beta\),
and distinct sources \(a,c\). Write \(p_H^{ac}(e)\) and \(p_H^0(e)\)
for the probabilities that edge \(e=\{p,q\}\) is odd in the sourced and
vacuum parity graphs, respectively.

Let \(Z_A\) be the parity partition function with source set \(A\).
Separating the parity of \(e\), with \(H'=H\setminus e\), gives
\[
 Z_A^H=Z_A^{H'}+tZ_{A\triangle\{p,q\}}^{H'},\qquad
 Z_{A\triangle\{p,q\}}^H
       =Z_{A\triangle\{p,q\}}^{H'}+tZ_A^{H'}.
\]
Solving these two equalities and using
\(Z_A^H/Z_0^H=\langle\sigma_A\rangle_H\) proves
\[
 \begin{aligned}
 p_H^{ac}(e)
 &=\frac{t}{1-t^2}
  \left[
   \frac{\langle\sigma_a\sigma_c\sigma_p\sigma_q\rangle_H}
        {G_H(a,c)}-t
  \right],\\
 p_H^0(e)&=\frac{t}{1-t^2}[G_H(p,q)-t].
 \end{aligned}
 \tag{TA1}
\]
Repeated indices are cancelled in the spin products, so the formula
also covers edges incident to a source. Subtracting,
\[
 \boxed{\quad
 p_H^{ac}(e)-p_H^0(e)
 =\frac{t}{1-t^2}
   \frac{\operatorname{Cov}_H
       (\sigma_a\sigma_c,\sigma_p\sigma_q)}
        {G_H(a,c)}
 \ge0.
 \quad}
 \tag{TA2}
\]
The last sign is GKS. It does not give an upper bound small compared to
the native occupation.

Let \((S,\xi)\) be the complete native odd source component of this
single sourced current. Its unrevealed exterior is the vacuum parity
law on \(H\setminus S\). Define the actual edge loss
\[
 L_H(e,S)
  =p_H^0(e)
    -\mathbf1_{\{e^-,e^+\notin S\}}p_{H\setminus S}^0(e)\ge0.
 \tag{TA3}
\]
The inequality uses the sourceless deleted-domain comparison. Conditional
on the complete native record, every exterior edge has precisely the
second parity law in (TA3); all crossing odd edges are absent. Therefore
\[
 \boxed{\quad
 E_H^{ac}\bigl[\mathbf1_{\{e\in\xi\}}-L_H(e,S)\bigr]
   =p_H^{ac}(e)-p_H^0(e).
 \quad}
 \tag{TA4}
\]
Summing over edges recovers the finite graph thermal decomposition:
\[
 E_H^{ac}[M-D^H(S)]
  =\frac{t}{1-t^2}\,\partial_\beta\log G_H(a,c),
 \qquad
 D^H(S)=\sum_{e\in E(H)}L_H(e,S).
 \tag{TA5}
\]
These identities are the edge-resolved form of the inherited native
thermal decomposition; they are not a new source-response identity.

For a native event \(A\), one may of course insert \(\mathbf1_A\) on the
left, but the right then acquires its covariance with the revealed
native record. There is no conditional GKS assertion for an arbitrary
mass/density event. More strongly, the following example fails to give
near-unit cancellation even with \(A\) the whole sample space.

## Exact calculation on a chain of plaquettes

Take \(k\) unit squares connected in series by sharing one corner between
consecutive squares. The entry and exit corners of each square are
opposite corners. There are no other graph edges. One explicit
nearest-neighbor embedding uses
\[
 p_j=(j,j,0),\quad
 q_j=(j+1,j,0),\quad r_j=(j,j+1,0),
 \qquad 0\le j<k,
\]
with the four square edges
\[
 p_jq_j,\quad q_jp_{j+1},\quad
 p_jr_j,\quad r_jp_{j+1}.
\]
The sources are \(p_0,p_k\). Every edge belongs to a plaquette; there are
no bridge edges. Shared corners are articulation vertices.

A vacuum parity graph independently either occupies all four edges of
each square or occupies none. Thus
\[
 Z_H^0(t)=(1+t^4)^k.
\]
In a sourced parity graph, the degree-two intermediate vertices force
each branch to be either fully present or absent. The source parity at
the first port and then at each successive shared port forces exactly
one of the two length-two branches to be present in every square.
Consequently
\[
 Z_H^{ac}(t)=2^kt^{2k},\qquad
 G_H(a,c)=\left(\frac{2t^2}{1+t^4}\right)^k.
 \tag{TA6}
\]
Each of the \(2^k\) records is one simple source path. They have
\[
 M=2k,\qquad N=2k+1,
\]
and have identical weight. In particular,
\[
 Q_{H,\beta}^{ac}(\xi)=2^{-k}
 \quad\text{for every }\beta>0.
 \tag{TA7}
\]
The complete native law, including its vertex set, is independent of
temperature, although the spin correlation is not.

Deleting the native set leaves one isolated unused intermediate vertex
per square. The exterior has no nonempty even graph. The compensator
and its rate are therefore deterministic functions of \(k\):
\[
 \begin{aligned}
 C_u^H(S)
    &=k\log\frac{1+t_c^4}{1+t_c^4e^{-4u}},\\
 D_s^H(S)
    &=\frac{4k\,t_s^4}{1+t_s^4},
       \qquad t_s=e^{-s}t_c.
 \end{aligned}
 \tag{TA8}
\]
For every \(u>0\),
\[
 \boxed{\quad
 C_u^H(S)\le
       \frac{2t_c^4}{1+t_c^4}\,uM,\qquad
 uM-C_u^H(S)\ge
       \left(1-\frac{2t_c^4}{1+t_c^4}\right)uM .
 \quad}
 \tag{TA9}
\]
At the actual three-dimensional critical coupling, the inherited
comparison \(t_c\le\sqrt2-1\) already gives
\[
 \frac{2t_c^4}{1+t_c^4}
 \le
 \frac{2(\sqrt2-1)^4}{1+(\sqrt2-1)^4}<0.058.
 \tag{TA10}
\]
No numerical estimate of \(\beta_c\) is used.

The edge identity is also explicit: each sourced edge has odd
occupation probability \(1/2\), while each vacuum edge has probability
\(p_s=t_s^4/(1+t_s^4)\). Thus the positive source increment is
\(1/2-p_s\) on every edge. Summed over the \(4k\) edges, it is exactly
\(2k-4kp_s=M-D_s^H(S)\). This is the term that a near-unit local
cancellation inequality would incorrectly discard.

In particular the following proposed general step is false:
a sparse native path, with a uniformly bounded short alternative route
through every edge, has vacuum heat loss
\(E C_u(S)\ge uE M-O(1)\) in its actual revealed domain.
Taking \(uM\to\infty\) in (TA9) disproves it. The failure persists under
every conditioning on the branch choices, since both \(M\) and \(C_u^H\)
are deterministic. It also persists after any lowering of the base
temperature: (TA7) makes that change of native averaging law exact with
zero error.

This does not use or contradict any source monotonicity assertion.
It is a literal parity partition calculation in a ferromagnetic Ising
model.

## Folding the example below the sparse-test density

The geometric failure is not tied to a straight path of only order-\(R\)
mass. It can be placed in a guard of diameter \(O(R)\), with source gap
of order \(R\), while its native mass is of order \(R^{3/2}\) and it
passes the sublogarithmic volume-density test.

Here is a precise subgraph construction. Take
\[
 m=\lfloor R/20\rfloor,\qquad
 J\asymp\alpha R^{1/2},\qquad d_R=\lceil\log R\rceil,
 \qquad k=mJ,
 \tag{TA11}
\]
where \(J\) is an even integer and \(\alpha>0\) is fixed.
Place \(J\) disjoint rows of the above \(m\)-square chain in the plane
\(z=0\), translating row \(j\) by \(jd_R(1,-1,0)\).
Traverse consecutive rows in opposite directions. Join the required
successive row endpoints by paths that rise to \(z=2\), follow a
coordinate staircase in the \((1,-1,0)\) direction, and descend to the
next endpoint. Include only the listed graph edges. The connectors can
be chosen disjoint: their row intervals are disjoint, and consecutive
connectors lie at opposite ends of the rows. Each has length
\(2d_R+4\).

Add two disjoint stems in the negative \(z\) direction, of lengths
\(R\) and \(2R\), at the two remaining end ports. Their outer tips are
the sources. Their sup-norm gap is \(R\) for all large \(R\), since
\(Jd_R=o(R)\). All vertices lie in a deterministic \(O(R)\) guard.
Let \(B_R=O(Jd_R+R)=o(k)\) be the total number of bridge edges in the
connectors and stems.

A vacuum even graph occupies no bridge. In a sourced graph all bridges
are forced, and every plaquette again selects exactly one branch.
Thus, still for every temperature,
\[
 Z_H^0=(1+t^4)^k,\qquad
 Z_H^{ac}=2^kt^{2k+B_R},\qquad
 M=2k+B_R,\quad N=M+1.
 \tag{TA12}
\]
The native branch law is again uniform, and (TA8) is unchanged.
In particular \(C_u^H(S)/(uM)<0.058\).

For every branch choice, every lattice cube of radius \(r\ge1\) meets at
most \(C(1+r/d_R)\) rows, with at most \(Cr\) native vertices per row.
At either end of the rows, the union of the connecting staircases has
at most \(Cr\) vertices in that cube. The stems have the same bound.
Consequently, uniformly over all records and cube locations,
\[
 |S\cap Q_r(x)|\le C\left(r+\frac{r^2}{d_R}\right).
 \tag{TA13}
\]
This holds also for cubes larger than the row array by the same counting
bound. If the density test starts at
\(\ell_R=(\log R)^a\) with \(a>0\), and uses
\(\theta_R=(\log R)^{-b}\) with \(0<b<2a\), then
\[
 \sup_{r\ge\ell_R}
 \frac{|S\cap Q_r(x)|}{(2r+1)^3}
 \le C\left((\log R)^{-2a}
          +(\log R)^{-(1+a)}\right)
 =o(\theta_R)
 \tag{TA14}
\]
provided also \(b<1+a\). This includes the proposed
\(2/3<a<1\) test with a sufficiently slowly decreasing \(\theta_R\).
No native vertex is removed by that test, so \(T=S\) and \(M_T=M\).

Most native vertices lie in the plaquette rows in \(z=0\). Their two
vertical neighbors are absent except at \(O(J)\) connector ports.
Thus the full-lattice edge boundary obeys \(b(S)\ge cN\); it is not a
small-boundary example. Choosing \(\alpha\) sufficiently small also
makes \(N\le b_0/h_R\) on any bounded-height SQ sequence
\(h_R\asymp R^{-3/2}\), while \(N\ge a_0/h_R\) for a fixed \(a_0>0\)
depending on that choice. At \(u_R=Lh_R\log R\),
\[
 u_RM-C_{u_R}^H(S)\ge c_{\alpha,L}\log R
 \tag{TA15}
\]
for every record in this finite-domain experiment. Its event has
probability one under its actual sourced law.

The local cycles, mass, large geometric boundary, density test, and
perfect temperature stability of the native law therefore do not imply
the desired cancellation in a general revealed subgraph. The omitted
hypothesis is the quantitative effect of the **full critical exterior**,
together with its original source normalization.

## What this family weighs in the original critical lattice

The last distinction can be checked, rather than left implicit.
For any one of the above \(2^k\) branch records, now regarded as a
complete native record in the original full lattice, the exact
probability is
\[
 Q_c^{ac}(S,\xi)
  =\frac{t_c^{\,2k+B_R}}
         {G_c(a,c)A_{c,S}}
  \le\frac{t_c^{\,2k+B_R}}{G_c(a,c)},
 \tag{TA16}
\]
because \(A_{c,S}\ge1\). Each such finite record has positive probability
at each fixed scale by the finite insertion product. Summing the
actual probabilities over the branch choices gives the useful upper
\[
 \boxed{\quad
 Q_c^{ac}(\text{one of these branch records})
 \le\frac{(2t_c^2)^k\,t_c^{B_R}}{G_c(a,c)}.
 \quad}
 \tag{TA17}
\]
The supplied source pair can lie in the fixed separated SQ windows, so
\(G_c(a,c)\ge ch_R\). Since
\(2t_c^2\le2(\sqrt2-1)^2<1\), the right side is at most
\[
 C h_R^{-1}e^{-c k}.
\]
On this event \((X_{u_R})_+\le u_RM=O(\log R)\), independently of
whether the full exterior improves its compensator. Thus
\[
 E_{Q_c^{ac}}\!
 \left[\mathbf1_{\{\text{these branch records}\}}(X_{u_R})_+\right]
 \le C h_R^{-1}(\log R)e^{-c k}=o(1).
 \tag{TA18}
\]
Uniformity extends to positive mixtures of such actual pairs, with the
same sector comparison. A polynomial number of predetermined placements
or orientations can also be included without changing the conclusion.

This is a paid original-law estimate for this explicit low-entropy
family. It does not exclude all thin sparse native records: unrestricted
path entropy cannot be replaced by the \(2^k\) count used here.
Conversely, conditioning the original experiment onto this exponentially
rare family and replacing its exterior by the finite graph would erase
exactly the weight in (TA17).

The existing tools can now check a proposed local proof at two separate
places. Formula (TA2) gives the positive source increment that must be
controlled; the plaquette calculation shows it need not be small even
when the native law is perfectly stable under temperature change.
Formula (TA17) checks whether the asserted conditional graph retains
nonvanishing original source weight. A successful SP17 argument must
use additional critical exterior response, or a quantitative statement
about the entropy and physical weight of the genuinely remaining native
records. Neither has been proved in this attempt.

## Checking the inherited containment bound on this example

The full-record deleted-domain comparison is already an input in
[native-energy.md, “单尺度覆盖尝试”](native-energy.md), credited there to
the upstream native-current-geometry note. It states, for a predetermined
subgraph \(H\), that
\[
 Q_c^{ac}(\mathcal R(H))
       \le\frac{G_{H,c}(a,c)}{G_c(a,c)},
 \tag{TA19, inherited}
\]
where \(\mathcal R(H)\) means that the complete native record uses only
the vertices and edges of \(H\). For induced \(H\) this is \(S\subseteq H\).

The comparison follows directly at record level:
\(A_{\mathbb Z^3,S}\ge A_{H,S}\). The derivative of \(\log A_{D,S}\)
with respect to the logarithm of any edge parameter is the full vacuum
occupation minus the deleted-domain occupation, a nonnegative quantity
by GKS (the latter term is zero for an edge incident to \(S\)).
Adding the missing edges proves the insertion-factor comparison.
The exact record weights can then be summed over every finite-domain
record. This brief argument records the inherited input used here; it
does not claim a new domain-comparison lemma.

For the present folded plaquette chain, (TA12) gives its exact numerator.
Thus the inherited comparison evaluates to
\[
 \begin{aligned}
 Q_c^{ac}(\mathcal R(H_R))
 &\le \frac{t_c^{B_R}}{G_c(a,c)}
       \left(\frac{2t_c^2}{1+t_c^4}\right)^k,\\
 E_{Q_c^{ac}}\!
   [\mathbf1_{\mathcal R(H_R)}(X_{u_R})_+]
 &\le C_{L,b_0}\frac{\log R}{h_R}
       \left(\frac{2t_c^2}{1+t_c^4}\right)^k
   =o(1).
 \end{aligned}
 \tag{TA20}
\]
Here every native record in \(H_R\) has the same mass from (TA12), and
the entire branch entropy \(2^k\) and vacuum factor \((1+t_c^4)^k\)
are retained. This is the concrete original-model application in this
attempt; no new serial-cut or arbitrary adaptive-corridor theorem is
being claimed.

The available inequality would require a predetermined counting budget
before taking a union over graph masks chosen from the observed record,
as already explained in native-energy.md. It cannot be applied to an
unrestricted adaptively chosen sparse graph while omitting that cost.

## Scope

The only new counterexample claim is the explicit local cancellation
failure (TA6)--(TA15), including its persistence under exact
temperature-stable native laws and sublogarithmic volume-density geometry.
The original-law exclusion of this explicit family is (TA17)--(TA18),
sharpened by the application (TA20) of the inherited containment bound. The full
three-dimensional infinite-volume SP17 inequality remains open.

All full-lattice probabilities in the last section use the complete
single native record and the original critical source weights.
At each fixed scale, pass to the free infinite exterior before increasing
\(R\). No independently augmented arm is used for a native lower bound.

