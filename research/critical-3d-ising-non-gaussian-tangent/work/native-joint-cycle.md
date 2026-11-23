# Joint cycle deletion at the original thermal scale

This compares joint deletion with the sum of its block deletions in
the independent vacuum FK graph. It separates the positive contribution
from edges destroyed only collectively from the negative contribution
of edges counted by several blocks. A cycle-space argument controls the
occurrence of **all orders** of collective destruction by a single
vacuum parity component visiting different blocks. It does not control
the length of the collectively destroyed edge set.

There is also a full-length result at the actual score scale. Keeping
the infinite free vacuum graph unchanged, the contribution of every
joint-deletion term from edges outside a box of side \(O(R\log R)\)
is \(O(\log\log R/\sqrt{\log R})=o(1)\) after the original thermal
integration and native average. The final formula below substitutes
this estimate directly into the SP17 score. The remaining signed
contribution inside that box is retained explicitly.

## The same record and the same parameter

Use the bounded-height SQ branch and exactly the experiment in SP17,
or its improved version MO17 in
[native-marked-occupation.md](native-marked-occupation.md):
\[
 h_R\asymp R^{-3/2},\quad
 u_R=Lh_R\log R,\quad
 v_R={u_R\over(\log R)^4},\quad
 \tau_R={u_R\over(\log R)^3}.
 \tag{JC1}
\]
The native law is \(Q=\widehat Q_{v_R}\), with exactly the original
critical source prior. Its complete record is \((S,\xi)\), and
\[
 E_R\subseteq\{S\subset W_R,\ |S|\le b_0/h_R\},\qquad T\subseteq S.
\]
For literal SP17, take its original event \(E_R=A_R^*\) and retained
set. The retained set may also be the newer \(T^{\exp}\); no law is assigned
to \(T\) itself. Assume \(W_R\subset Q_{c_WR}(0)\), with its fixed
guard constant. Put \(n_R=E_Q[\mathbf1_{E_R}|T|]\le b_0/h_R\).

Independently sample the full-lattice free FK graph \(\omega\) at
\(t_s=e^{-s}t_c\), with \(s\in[\tau_R,u_R]\). Its law is
\(\phi_s\), and \(G_s\) denotes the spin two-point function at
that same temperature. The inherited bounds are
\[
 G_s(z)\le G_c(z)\le C(1+|z|_\infty)^{-3/2},\qquad
 \chi_s=\sum_zG_s(z)\le {C\over s}\log(2/s).
 \tag{JC2}
\]
They are TS1 and the auxiliary susceptibility bound in
[native-thermal-score.md](native-thermal-score.md). The vacuum exterior
in every formula remains infinite and free.

## Positive collective destruction and negative repetition

For a vertex set \(B\), let
\[
 A_B(\omega)=\mathscr C(\omega)
                 \setminus\mathscr C(\omega\setminus B),
 \qquad L_B=|A_B|,
\]
where \(\mathscr C\) is the set of open cycle-support edges. Partition
the retained set into nonempty disjoint blocks
\(T=T_1\cup\cdots\cup T_m\). The partition may depend on the
native record, but is chosen before the independent vacuum sample.
Define
\[
 \begin{aligned}
 J_{\mathcal P}
   &=A_T\setminus\bigcup_iA_{T_i},\\
 k_e&=|\{i:e\in A_{T_i}\}|,\qquad
 B_{\mathcal P}=\sum_e(k_e-1)_+.
 \end{aligned}
 \tag{JC3}
\]
The letter \(B_{\mathcal P}\) denotes an edge-count multiplicity,
not a vertex set. Since \(A_{T_i}\subseteq A_T\), the exact identity is
\[
 \boxed{\qquad
 L_T-\sum_iL_{T_i}=|J_{\mathcal P}|-B_{\mathcal P}.
 \qquad}
 \tag{JC4}
\]
The positive term contains edges destroyed by the whole set and by
none of its blocks. The negative term contains duplicate block credit.
Thus positivity of \(J_{\mathcal P}\), even pointwise, gives no sign
for the difference on the left.

## A cycle-space bound for collective destruction of any order

On a finite FK graph, write \(\lambda_e\) for an edge coordinate on
its binary cycle space. Let \(U_i\) be the span of coordinates of
edges incident to vertices of \(T_i\). As in VL6,
\[
 e\in A_{T_i}\iff0\ne\lambda_e\in U_i,
 \qquad
 e\in A_T\iff0\ne\lambda_e\in\sum_iU_i.
 \tag{JC5}
\]
If \(J_{\mathcal P}\ne\varnothing\), select one of its edges \(e\).
Choose a representation
\(\lambda_e=\sum_{i\in I}a_i\), \(a_i\in U_i\), with the index
set \(I\) minimal. Then \(|I|\ge2\), and the nonzero functionals
\(a_i\) are linearly independent. Indeed, a nonempty subfamily
summing to zero could be removed from the representation; the whole
family cannot sum to zero because \(\lambda_e\ne0\).

In the conditional uniform even subgraph \(\eta\) of \(\omega\),
the values \((a_i(\eta))_{i\in I}\) are independent fair bits.
Therefore
\[
 P\bigl(\lambda_e(\eta)=0,\ (a_i(\eta))_{i\in I}\ne0
                         \mid\omega\bigr)
       ={1\over2}-2^{-|I|}\ge {1\over4}.
\]
On that event decompose \(\eta\) into its complete occupied
components. The selected edge \(e\) is absent, so every component
\(C\) satisfies
\(0=\lambda_e(C)=\sum_{i\in I}a_i(C)\).
At least one component has some \(a_i(C)=1\), because the full
vector is nonzero. That component must then have \(a_j(C)=1\) for
another index \(j\ne i\). Each \(a_i\) is supported on star
coordinates at \(T_i\), so the component visits both blocks.

Consequently the following bound includes cooperative destruction
requiring arbitrarily many blocks:
\[
\boxed{\begin{aligned}
 \phi_s(J_{\mathcal P}\ne\varnothing)
 &\le4P_s^{\rm ev}
       (\text{an occupied component visits two different blocks})\\
 &\le4\sum_{\substack{\{x,y\}\subset T\\x,y\text{ in different blocks}}}
                                      G_s(x,y)^2.
\end{aligned}}
 \tag{JC6}
\]
Use the minimum of the right side and one. The last comparison is
the same sourceless double-current switching upper as in VL7. At
strictly subcritical \(s\), finite-cluster localization proves the
full-space statement, without monotonicity of the lost-edge event.

For example, partition space into independently uniformly translated
cubes of integer side \(\ell\), then take \(T_i=T\cap Q_i\).
The original native two-visit bound contributes the third factor of
\(G_c\), and the cut probability is at most
\(3\min\{1,|x-y|_\infty/\ell\}\). The same first-moment kernel
sum as VL10–VL12 gives
\[
 \boxed{\quad
 E_{Q,q}[\mathbf1_{E_R}\phi_s(J_{\mathcal P}\ne\varnothing)]
 \le\min\left\{Q(E_R),{CR^{3/2}\over\ell}\right\},
 \quad1\le\ell\le c_0R.
 \quad}
 \tag{JC7}
\]
The relative comparison TS28 is used only on the nonnegative
event-restricted quantity. The original critical mark prior stays
unchanged. For polylogarithmic \(\ell\), the displayed probability
upper is generally just its trivial cap. Integrating a probability
over an interval of length \(u_R\to0\) does not pay the integrated
edge count in SP17.

The missing length cannot be inserted into JC6 by counting the same
parity component. Consider a fixed fully open theta support with
three internally disjoint paths between two vertices. Give their
lengths \(m,3,3\), and put one deletion vertex in each of the two
short paths. The long path is exactly \(J_{\mathcal P}\), so its
length is \(m\). Among the four uniform even subgraphs, the only
one connecting the two deletion blocks is the union of the two
short paths, of length six. The two even graphs occupying the long
path each visit only one deletion block. Thus a joint loss of
arbitrarily large length can be certified by an occupied multi-block
component of fixed length while every jointly lost edge is vacant.
This is the structural reason for the zero bit in the proof of JC6.
It is a fixed-support obstruction to that length comparison, not
a statement about its weight in the actual full-space experiment.

## A full-length exterior tail at the same score scale

For \(a\ge2c_W+2\), let \(F_{aR}^{\rm out}\) be the set of edges
not having both endpoints in \(Q_{aR}(0)\). Counts restricted to
this set carry the superscript \({\rm out}\). There is no change
to the FK law or its exterior.

For a deterministic finite \(B\subset W_R\), every edge
\(e\in A_B\) has a nonzero even coordinate. When that coordinate
is one, its complete occupied component must meet \(B\); otherwise
it supplies an even graph containing \(e\) after deletion of \(B\).
Choose an outside endpoint \(z\) of each tested edge. Conditional
uniform-even occupation and the switching upper give
\[
 \phi_s(e\in A_B)
 \le2\sum_{x\in B}P_s^{\rm ev}(x\leftrightarrow z)
 \le2\sum_{x\in B}G_s(x,z)^2.
\]
Each endpoint receives at most six edges, and \(|z-x|_\infty\ge aR/2\).
Using one factor of the global bound in JC2 and summing the other
factor over the whole lattice proves the full-length estimate
\[
 \boxed{\qquad
 E_{\phi_s}L_B^{\rm out}
 \le C|B|(aR)^{-3/2}\chi_s.
 \qquad}
 \tag{JC8}
\]
No cap on the number of lost edges is used.

In particular, applying JC8 to \(T\) and separately to all its
blocks gives
\[
 \begin{aligned}
 E_{\phi_s}|J_{\mathcal P}^{\rm out}|
       &\le C|T|(aR)^{-3/2}\chi_s,\\
 E_{\phi_s}B_{\mathcal P}^{\rm out}
       &\le C|T|(aR)^{-3/2}\chi_s,\\
 E_{\phi_s}\left|
 L_T^{\rm out}-\sum_iL_{T_i}^{\rm out}\right|
       &\le C|T|(aR)^{-3/2}\chi_s.
 \end{aligned}
 \tag{JC9}
\]
The constants do not depend on the number of blocks, since
\(\sum_i|T_i|=|T|\). This controls both signs of the joint
contribution, not merely its occurrence probability.

Average under the same native law and event, and integrate over
the unchanged \([\tau_R,u_R]\). Equation JC2 implies
\[
 \int_{\tau_R}^{u_R}\chi_s\,ds
 \le C\log(2/\tau_R)\log(u_R/\tau_R)
 \le C_L\log R\,\log\log R.
\]
Thus each of the nonnegative quantities in JC8–JC9 has integrated
event-restricted expectation at most
\[
 C_L{n_R\over R^{3/2}}a^{-3/2}\log R\,\log\log R
 \le C_{L,b_0}a^{-3/2}\log R\,\log\log R.
\]
Taking \(a_R=\log R\), enlarged by a fixed constant when necessary,
proves
\[
 \boxed{\quad
 \int_{\tau_R}^{u_R}
 E_{Q\otimes\phi_s}\!\left[
 \mathbf1_{E_R}
 \left|L_T^{\rm out}-\sum_iL_{T_i}^{\rm out}\right|\right]ds
 \le C_{L,b_0}{\log\log R\over\sqrt{\log R}}=o(1).
 \quad}
 \tag{JC10}
\]
The same bound holds for the positive cooperative term and negative
repeat term separately, and for \(L_T^{\rm out}\) itself. Every
graph in this estimate is still the infinite free vacuum graph.
Only the location of the edges whose credit is counted has been
restricted. In particular it is invalid to replace the law inside
the enlarged box by a finite free-box law.

## Direct substitution in the native score

Write \({\rm in}\) for the complementary edge-count restriction
to \(Q_{a_RR}\), and define the actual retained score in MO17 by
\[
 \mathcal K_R
 =u_RE_Q[\mathbf1_{E_R}M_T]
    -\int_{\tau_R}^{u_R}E_Q[\mathbf1_{E_R}D_s(T)]\,ds.
\]
RC3, the exact signed decomposition JC4, and the proved error JC10
give the following upper bound in precisely that experiment:
\[
\boxed{\begin{aligned}
 \mathcal K_R\le{}&
 u_RE_Q[\mathbf1_{E_R}M_T]
 -\tfrac12\int_{\tau_R}^{u_R}
    E_{Q\otimes\phi_s}\!\left[
             \mathbf1_{E_R}\sum_iL_{T_i}\right]ds\\
 &-\tfrac12\int_{\tau_R}^{u_R}
    E_{Q\otimes\phi_s}\!\left[
       \mathbf1_{E_R}(|J_{\mathcal P}^{\rm in}|
                               -B_{\mathcal P}^{\rm in})\right]ds\\
 &+O_{L,b_0}\!\left({\log\log R\over\sqrt{\log R}}\right).
\end{aligned}}
 \tag{JC11}
\]
The blocks are the same functions of the same records throughout.
An independent translated partition, if used, is averaged on both
lines. There is no second cooling scale or source reweighting.
The new error in JC11 is proved to vanish; the interior cooperative
term and the interior duplicate cost remain actual quantities with
their opposite signs.

The duplicate cost already contains a macroscopic obligation when
the blocks are individual vertices. Let \(e_T\) be the number of
lattice edges with both endpoints in \(T\). For each such edge
that is in cycle support, both endpoint deletions count it. Therefore
\[
 E_{\phi_s}B_{\rm point}^{\rm in}
       \ge\nu_s e_T,\qquad
 \nu_s=\phi_s(\text{a fixed edge is open and nonbridge})>0.
 \tag{JC12}
\]
All these edges are inside the enlarged box. Conditional uniform-even
occupation gives \(\nu_s=2\rho_s\), with \(\rho_s\) the full-lattice
vacuum odd-edge occupation used in
[native-joint-response.md, JD3 and JD12](native-joint-response.md).
Thus \(\nu_s\to2\rho_c>0\) uniformly on the shrinking interval.
This identifies a negative repeated charge; no new local lower-bound
certificate is being added. Since \(e_T\ge M_T\),
the repeated-edge contribution to the second line of JC11 costs
at least \(c(u_R-\tau_R)E_Q[\mathbf1_{E_R}M_T]\).
It is already order one on the small-record alternative with the
paid mass \(E[\mathbf1_{E_R}M_T]\gtrsim1/u_R\), and it is of
order \(\log R\) if that mean is of order \(1/h_R\).
No lower probability of the latter mass regime is assumed here.

Thus a new positive collective-loss event cannot simply be added
to the sum of one-point credits. It must also pay the explicit
negative repetition in JC4 and JC12. The all-order probability bound
JC6 does not accomplish this length comparison. What has been paid
is the entire distant full-length contribution, of either sign,
in JC10–JC11. JD4–JD8 of
[native-joint-response.md](native-joint-response.md) prove the stronger
version for the full response, including redistribution. A sufficient interior cooperative contribution, or a
separate contribution from the full thermal redistribution, is still
missing. SP17 remains unproved.
