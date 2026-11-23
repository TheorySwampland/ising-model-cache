# Forest geometry and its original-law weight

This tests a global geometric way to simplify the signed comparison
JT5. If the induced lattice graph of the deleted set is a forest, a
parent-before-child ordering makes the entire repeated-star term
\(\mathcal A_\beta\) vanish, at every coupling. This is an exact
elimination of one term, not an estimate on its absolute value.

The test does not supply the remaining sign. Moreover, the entire
class in which the **complete original native component** induces a
forest has exponentially small probability under the actual source
law. Even granting it the maximum positive \(\Delta\mathcal U\)
allowed by the already established bound, its contribution to JT5
is \(o(1)\) at the original score scale. The proof of this weight
uses the existing source-trail conditional law; it does not introduce
a local heat-response certificate.

This failure does not cover a forest obtained by pruning a cyclic
native component. No signed lower bound for that remaining case has
been obtained here, and this note stops at the proved weighted failure.

## A forest makes the repeated-star term zero

Keep the edge-star decomposition in
[native-joint-thermal.md, (JT2)](native-joint-thermal.md). For an
ordering \(x_1,\ldots,x_m\) of the finite set \(T\),
\[
 F_i=\{e:e\ni x_i\},\qquad
 P_i=\bigcup_{j<i}F_j,\qquad
 B_i=F_i\setminus P_i,\qquad D_i=F_i\cap P_i.
 \tag{JG1}
\]
Thus \(D_i\) consists precisely of edges joining \(x_i\) to an
earlier vertex of \(T\). Suppose the graph induced by \(T\) is a
forest. Root each of its trees, and order each parent before its
children. Then \(|D_i|\le1\).

In \(H\setminus B_i\), the only remaining edges incident to \(x_i\)
are \(D_i\). If that set is empty, there is no insertion term.
If it contains one edge, that edge is a leaf edge. Every even
subgraph has its coordinate zero, so deleting it leaves the even
partition polynomial unchanged. This argument uses no condition on
the rest of the graph. Therefore, at every \(\beta\),
\[
 \boxed{\qquad
 \mathcal A_\beta^H(T)
   =\sum_i a_\beta^{H\setminus B_i}(D_i)=0,
 \qquad \Delta\mathcal A(T)=0.
 \qquad}
 \tag{JG2}
\]
The identity remains exact in the infinite free exterior, by the
same finite insertion-factor limit as JT2. The forest may be
disconnected, and all retained edges have their original coupling.

For a complete native record \((S,\xi)\) with distinct source marks
\(a,c\), if the lattice graph induced by \(S\) is a forest, it is
actually a single induced path. Indeed \(\xi\) connects all of \(S\),
so that induced forest is a tree. The parity of a tree edge is fixed
by the source parity on either side of its cut: it is occupied
exactly when the cut separates \(a\) from \(c\). Thus \(\xi\) is
the unique \(a\)-to-\(c\) path. Every vertex of \(S\) belongs to
that path, so no extra tree branch or induced chord is present.
In particular \(|E(S)|=M=|S|-1\). Every \(T\subseteq S\) also
induces a forest and admits the ordering in JG2.

## The physical negative overlap remains

The simplification \(\Delta\mathcal A=0\) does not remove the
shared-edge contribution in JD10. These are different decompositions
of the same quantity. For each such forest \(T\), at the unchanged
interval \([\tau_R,u_R]\), JT5 and JD10 give
\[
 \boxed{\quad
 \Delta\mathcal U(T)-\Delta\mathcal W(T)
 =-\kappa_R|E(T)|
   -\int_{\tau_R}^{u_R}\mathscr R_s(T)\,ds
   +\int_{\tau_R}^{u_R}\mathscr H_s(T)\,ds.
 \quad}
 \tag{JG3}
\]
Multiplying every term by the same event indicator and averaging
under \(\widehat Q_{v_R}\) gives the actual native comparison.
There is no change of the source prior.
For \(T=S\) on a native induced path, the shared-edge count is the
entire native edge mass \(M\). Parent-before-child ordering has
reallocated this cost into the difference of the two non-overlap
terms; it has not canceled a physical negative contribution.
Nothing in forest geometry proves
\(\Delta\mathcal U>\Delta\mathcal W\).

## The weight of the complete-forest candidate

Use exactly the base temperature and prior of SP14/JT5:
\[
 u_R=Lh_R\log R,\qquad
 v_R=u_R/(\log R)^4,\qquad
 \tau_R=u_R/(\log R)^3,
\]
with \(h_R\asymp R^{-3/2}\). Conditional on the original source
marks, the current is ordinary homogeneous current at
\(t_v=e^{-v_R}t_c\). The marks satisfy
\(|a-c|_\infty\ge d_0R\).

The established scan in
[native-trail-domino.md](native-trail-domino.md) reveals an actual
edge-simple source trail \(\gamma\), including its scanned zero
edges. Conditional on that exact record, the uninspected graph
\(D_\gamma\) has the free sourceless parity law at the same \(t_v\).
The conditional statement holds in the full infinite free model.
Its exact partition consequence, proved in the appendix below, is
\[
 P_{t_v}^{ac}(\xi\text{ is a tree})
 \le(1+t_v^4)^{-(|a_j-c_j|-1)},
 \quad |a_j-c_j|=|a-c|_\infty.
\]
For large \(R\), \(t_v\ge t_c/2\). Hence, with constants independent
of the actual marks,
\[
 \boxed{\quad
 \widehat Q_{v_R}\bigl(H[S]\text{ is a forest}\bigr)
 \le\widehat Q_{v_R}(\xi\text{ is a tree})
 \le Ce^{-cR}.
 \quad}
 \tag{JG4}
\]
This is an average over the **actual** source-trail law. There is no
enumeration of possible paths, no artificial free subgraph used in
place of the original model, and no missing source denominator.
The unchanged critical mark prior is integrated only after the
uniform fixed-mark estimate.

Let \(\mathcal F_R=\{H[S]\text{ is a forest}\}\), and keep the
same cutoff
\(E_R\subseteq\{S\subset W_R,\ |S|\le b_0/h_R\}\).
Equation JT9, already established at the original hard-deletion
strength, gives the coarse per-record envelope
\(\Delta\mathcal U(T)\le C u_R\log R\,|T|^2\).
Only this existing bound is used to evaluate the rare class; no
thermal modulus is improved here. Since \(T\subseteq S\), JG4 gives
\[
\boxed{\begin{aligned}
 0\le E\!\left[
  \mathbf1_{E_R\cap\mathcal F_R}
  (\Delta\mathcal U-\Delta\mathcal W-\Delta\mathcal A)_+\right]
 &\le E[\mathbf1_{E_R\cap\mathcal F_R}\Delta\mathcal U]\\
 &\le C_{L,b_0}R^{3/2}(\log R)^2e^{-cR}=o(1),\\
 E\!\left[\mathbf1_{E_R\cap\mathcal F_R}
           (u_RM_T-C_{\tau_R,u_R}(T))_+\right]
 &\le C_{L,b_0}\log R\,e^{-cR}=o(1).
\end{aligned}}
 \tag{JG5}
\]
The second line uses only \(M_T\le3|S|\) and
\(C_{\tau_R,u_R}(T)\ge0\). These are quantities under the original
\(\widehat Q_{v_R}\) law, with its same event and same \(u_R\).
Here \(C_{\tau_R,u_R}(T)=\int_{\tau_R}^{u_R}D_s(T)\,ds\), exactly
as in SP14. Thus even granting the most favorable allowed sign of
\(\Delta\mathcal U\), the complete-forest class cannot carry a
fixed positive contribution to the JT5/SP17 comparison. Its positive
score contribution is also negligible.

The independent low-turn count in
[native-joint-sign-weight.md](native-joint-sign-weight.md), JW5 and JW9,
supplies a separate source-weight check. It also constructs genuinely
three-dimensional induced-path records in JW10–JW12 passing the current
marked local-mass and thin-layer tests. JG2 applies to those records exactly,
yet their whole low-turn class has negligible original-law weight.
This distinguishes passing the geometric upper tests from carrying
the signed mean required by JT5.

## Appendix: the existing scan gives the exponential bound

Fix the marks before sampling. Choose the coordinate \(j\) of their
largest separation as the axial coordinate, and use the incident-edge
order from the established scan, with the two positive transverse
directions last. For each integer axial level strictly between the
marks, select the lexicographically maximal transverse vertex of
\(\gamma\) on that level. Call it \(v_i\).

The existing trail construction proves the following facts. The
outward square \(Q_i\) based at \(v_i\) has its other three vertices
off \(\gamma\). All four of its edges are uninspected and retain
their original coupling in \(D_\gamma\). Squares on different
levels have disjoint vertex sets. Their number is
\(k=|a_j-c_j|-1\). These are facts about the already sampled trail;
the selector does not change when its uninspected completion changes.

Write \(V_\gamma\) for the trail vertices. In the conditional
sourceless law, the event that all those vertices are isolated has
probability
\[
 {Y_{D_\gamma\setminus V_\gamma}\over Y_{D_\gamma}},
\]
where \(Y\) is the even partition polynomial. To bound this ratio,
start with \(D_\gamma\setminus V_\gamma\). Restore each selected
root \(v_i\) with only its two incident square edges. The opposite
two-edge path between its neighbors \(p_i,q_i\) is already present
at coupling \(t_v\), since all its vertices are off the trail.
The exact even-partition insertion factor is
\[
 1+t_v^2G(p_i,q_i)\ge1+t_v^4.
\]
The inequality is GKS applied to that retained two-edge path. It
remains valid after other selected roots have been restored.
Restoring all the remaining trail vertices and edges only increases
\(Y\). Consequently
\[
 {Y_{D_\gamma}\over Y_{D_\gamma\setminus V_\gamma}}
       \ge(1+t_v^4)^k.
 \tag{JG6}
\]
At fixed finite trail, this is a finite insertion comparison and
passes to the infinite free exterior. It does not require a quiet
spatial boundary or a finite-box replacement.

If the complete original odd source component \(\xi\) is a tree,
it is its unique simple \(a\)-to-\(c\) path. The scan traverses
that path, and every residual vertex on the trail must be isolated;
otherwise a residual occupied edge touching the trail would belong
to the same complete source component. Hence, conditional on each
actual trail record, the tree event has probability at most
\((1+t_v^4)^{-k}\). Averaging over its true trail distribution
proves JG4. The argument is used only to measure a global candidate
class. It assigns no positive thermal credit to these squares.

The scope is essential. JG4 concerns a tree or induced forest of the
**complete original** component. A cyclic \(S\) can become a forest
after deletion of vertices; the event \(H[T]\) is a forest for a
pruned \(T\) is not contained in \(\mathcal F_R\). JG4–JG5 give no
rarity bound for that event and no sign for its remaining
\(\Delta\mathcal U-\Delta\mathcal W\). No further signed tool for
that case has been proved in this attempt.
