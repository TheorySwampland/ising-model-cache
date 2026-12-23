# Invariant dominoes along an actual source trail

There is a deterministic supply of local *positions* plus a guarded attachment mechanism for them in the original fixed-source odd law. This does not use an exposed-site distribution or assume that the lexicographic maximum of the full native cluster stays fixed after attachment.

For comparison, on an already sampled complete native component \(S\), take the lexicographically maximal \((x_1,x_2)\) among its vertices at any prescribed attained \(x_3\) level. Call it \(v\). The square based at \(v\) in directions \(+e_1,+e_2\) has only \(v\) in \(S\), and the adjacent square further in direction \(+e_1\) has its outer two sites outside \(S\) as well. Conditional on the actual native record, make the three non-\(v\) sites of the first square singleton odd components in the sourceless complement. The probability is bounded below uniformly by the high-temperature partition ratio for deleting three vertices: each vertex insertion increases \(Y\) by at most \((1+t)^6\). Toggle the first square. Its weight ratio is exactly \(t^4\); the resulting native graph is \(S\) plus this pendant cycle, and its new slice maximum is \(v+e_1+e_2\). For the given level, the map is injective by recovering \(v\) from the new maximum and inverting the toggle. Thus each prescribed level between the two source coordinates has a constant probability in the original law of giving this recognizable pendant anchor with an unused outward opposite edge. The bounded count implies a fixed probability of a positive fraction of such anchors on any deterministic spaced list of levels. Distinct levels give distinct pendant cycles with degree-two nonroot sites, so their outward edges can be simultaneously removed without disconnecting the core. This is a supply statement for the actual record, but the lexicographic maximum of \(S\) can change after a further attachment; it cannot directly serve as an invariant selector for the [doubled matching fibre](ope-current.md#protected-plaquette-fibre-the-exact-exterior-law).

One can avoid that invariance issue by revealing a source trail instead. Choose the axial coordinate \(x_3\) from the fixed marks, and put \(+e_1,+e_2\) last in a fixed incident-edge order at every vertex. Starting from the first mark \(a\), scan the untested edges at the current tip in this order until the first odd edge, record all preceding zero edges, remove them and the selected odd edge from the untested graph, and advance along that edge. Stop at the other mark \(x\). At each prior step the remaining parity sources are the current tip and \(x\), so at a tip different from \(x\) there is an odd incident edge. In a finite graph this terminates and gives an edge-simple trail \(\gamma\) (vertices can repeat), including all scanned zeros as a record. Conditional on \(\gamma\) the uninspected graph \(D_\gamma\) has exactly the free sourceless parity law: this follows by factoring the known \(t\)-weights and the remaining empty boundary, and every completion of the record replays the same scan. In the infinite fixed-source state the full native odd component is almost surely finite by the [old finite-source localization](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md); the same argument applies to each fixed finite trail record by the free exhaustion. The following finite proof is used on interior slices with both squares in the underlying box, or after passage to the target full lattice at fixed marks.

On each predetermined axial level between the two marks, now take the lexicographic maximum \(v_i\) of the **trail** in its slice. Form the two-square domino described above, denoting by \(Q_i\) the square touching \(v_i\), by \(R_i\) the outer square sharing the outward edge of \(Q_i\), by \(p_i\) one of the two outer ear sites, and by \(V_i\) its six vertices. Every site of \(V_i\setminus\{v_i\}\) is off the trail. At \(v_i\), neither of the two \(Q_i\) edges has been scanned: they are last in order and never traversed (their other endpoints are off the trail), whereas every nonterminal visit finds an odd edge earlier. All other domino edges have both endpoints off the trail. Hence the whole domino is untested, and predetermined distinct levels give disjoint dominoes already determined by \(\gamma\). Their parities can be varied without changing the trail record.

Use a good complete odd component test \(B_i(C_{p_i})\) for the desired capacity or geometry in the true conditional graph \(D_\gamma\). Here and below the covariance in a capacity test is the same fixed full-space \(G\). Put \(U_i=V_i\setminus\{p_i\}\). Ask that all five sites of \(U_i\) be isolated in the residual parity, and that the good \(C_{p_i}\) avoid the vertices of every other domino. If \(q_i^{\rm hole}\) is the unconditioned probability of \(B_i\) on \(D_\gamma\setminus U_i\), the probability \(q_i^{\rm guard}\) of this joint test in the original residual law satisfies, for axial levels separated by \(\ell\),
\[
 q_i^{\rm guard}
 =\frac{Y_{D_\gamma\setminus U_i}}{Y_{D_\gamma}}\,
   P_{D_\gamma\setminus U_i}\!\left(B_i,\
                   C_{p_i}\cap\bigcup_{j\ne i}V_j=\varnothing\right)
 \ \ge\ c\,(q_i^{\rm hole}-C/\ell^2)_+ .
 \tag{20}
\]
The constant deletion price is the same bounded vertex insertion. All extra avoidance costs use the squared two-vacuum connectivity upper bound, the ambient infrared estimate on the actual deleted graph, and \(\sum_{k\ge1}(k\ell)^{-2}\); no local bound on the geometry at the five nearby sites was assumed. The two-point condition \(q_i^{\rm hole}\) is for the actual scan-deleted graph plus these five removed sites, not the translation-invariant infinite model.

The [guarded first-success inequality (15)](ope-current.md#collective-revelation-of-complete-odd-components) applies to the ordered **groups** \(V_i\), with \(q_i=q_i^{\rm guard}\) and overlap sum \(\sum_{j<i}\sum_{u\in V_i,v\in V_j}\Xi_{D_\gamma}(u,v)\). To see this, replace the one rooted component record by the union of all complete records at the six group sites. Its probability has the same factor \(t^{|\zeta|}Y_{D_\gamma\setminus W}/Y_{D_\gamma}\) for its union \(W\). Early revealed groups are completely exposed in the single original residual sample, including any newly revealed components on a skipped group. Set that group's success hazard to zero if a group seed was already deleted. The fresh good-record overlap error (13) of the same argument is bounded by the sum over its six seeds, and the averaging in (14) uses the union of all previous group components. The same supermartingale then proves (15). In fact any successful guarded record in the original sample is disjoint from all earlier group records, by its exclusion of all other group sites and the five isolated singletons. The size-six grouping changes the radial \(O(n\log(2+n)/\ell)\) loss only by a constant.

For retention, reveal only the residual parity edges **outside all the dominoes** after \(\gamma\). A successful guarded record above ensures that an observable certificate is present in this outside record: the five guard sites have no incident odd outside edges, and the outside component at \(p_i\) is good, is a complete even component in the outside graph, and avoids all the other gadget sites. Indeed in the original guarded record no occupied gadget edge met it. Choose a certified index using this outside record alone. At its six sites the parity of the outside record is zero, so its remaining local parity, independently of other disjoint domino choices conditional on the outside record, ranges exactly over \(\varnothing,Q_i,R_i,Q_i\triangle R_i\). Its weights are \(1,t^4,t^4,t^6\) respectively. Choosing \(Q_i\triangle R_i\), of probability \(t^6/(1+2t^4+t^6)>0\), connects \(p_i\) to \(v_i\) and hence to the original source trail. The good exterior component is unchanged because it avoids all other modified vertices. This proves that the probability under the original current of attaining the tested native capacity is at least this constant times the group first-success lower bound, conditionally on the trail. It never requires an already-protected core stratum, and the square selector remains fixed over the entire tested fibre. No tilt to the doubled matching law is used here: a valid outside certificate intentionally has the opposite edge absent in its empty-gadget reference.

There are \(\asymp |a_3-x_3|/\ell\) available distinct slice positions without a geometric law for the exposed sites. What remains is a lower bound on \(q_i^{\rm hole}\) for a useful fixed-ratio capacity in (20), on a positive set of the actual source-trail histories. The constructed positions need not be at the required OPE distance from the remote anchor, and the scan deletes a random set of edges. Mere existence of the dominoes or uniform local finite energy is not a proof of that conditional macroscopic hazard.

## Clean outer guard and the price of changing the domain

One band version of the construction removes the random deleted graph from a **confined-record** lower test for (20). In a predetermined axial band of width at least \(2s\) between the source coordinates, choose the trail vertex \(v\) maximizing the transverse first coordinate \(M=v_1\), then the transverse second coordinate (break remaining ties deterministically). Its domino is untouched for the same local-order reason as above. Every inspected edge in the trail scan is incident to a visited trail vertex; thus all edges *within* the band and the open side \(x_1>M\) are uninspected. Take the lower-\(x_2\) ear tip \(p=v+2e_1\), and choose the axial sign \(\sigma\) with at least \(s\) levels of the band in that direction from \(v\). The corner cube
\[
 W_s=p+[0,s]e_1-[0,s]e_2+\sigma[0,s]e_3
\]
has neither a trail vertex nor any of the five sites \(U_i\); the other outer tip has \(x_2=p_2+1\), and the remaining sites have smaller \(x_1\). Its internal edges are therefore present at the original coupling in \(D_\gamma\setminus U_i\). Bands separated by a prescribed axial gap keep the dominoes sparse. This only gives a clean corner region, not a distributional hypothesis about loops in it or a guarantee that the corner is at the desired OPE shell of the remote anchor.

### Lossless deletion of edges outside the occupied record

For graphs \(J\subseteq H\) with the same couplings on retained edges, compare a specified **complete** sourceless component record \((T,\zeta)\) with its occupied edges all retained in \(J\). Vertex removal is allowed provided it does not remove the vertices of the record; isolated vertices can be retained formally. Its weight is \(t^{|\zeta|}Y_{J\setminus T}/Y_J\). The high-temperature vacuum polynomial is log-supermodular also in edge sets: adding an edge \(e=uv\) has insertion ratio \(1+t_eG(u,v)\), increasing by GKS in the previously retained graph. Apply log-supermodularity to \(E(J)\) and \(E(H\setminus T)\), their intersection \(E(J\setminus T)\), and their union, a subset of \(E(H)\). Monotonicity of \(Y\) gives
\[
 \boxed{\quad
 P_J(C_p=T,\eta_T=\zeta)
   \ \ge\ P_H(C_p=T,\eta_T=\zeta)
 \quad\text{if the occupied record survives.}\quad}
 \tag{21}
\]
This does not assert monotonicity of parity connectivity. It is about complete records that survive as specified; deleting an occupied edge can instead destroy a record. In particular no loss is charged just for absent edges of that record removed by the scan.

Conditional on the actual fixed-source trail, the residual boundary is exactly empty, and removing the five guard sites by their isolation uses the same sourceless law on the remaining graph. Thus (21) can use the **unscanned homogeneous whole lattice** \(H\) as reference, not a finite free cube with a newly quiet boundary. Any complete homogeneous component wholly contained in \(W_s\) keeps all its occupied edges in \(D_\gamma\setminus U_i\). Summing (21) over the disjoint complete records meeting the target test gives
\[
 q_i^{\rm hole}
 \ \ge\
 P_{\mathbb Z^3}^{\rm odd}\!\left(
     C_0\subset[0,s]^3,\ \text{translated/reflected }C_0
                       \text{ satisfies }B_i\text{ at }p\right).
 \tag{22}
\]
Here for a shape-only capacity test the law and energy kernel are invariant under the indicated cubic symmetries; for an OPE shell-specific test its translated placement still has to be checked. First fix the finite trail and guard, then exhaust. The complete-record probabilities pass by the same uniform fixed-radius FK arm bound used in (10), including finite domain deletions; no edge comparison for a moving window under conditioning on an IIC is used. Equation (22) replaces an arbitrary scan-depleted environment by a single deterministic confined full-space vacuum test, *without* a surface partition cost. The needed lower tail for that homogeneous complete-component event is not established. In particular a lower bound under a free isolated cube is not a lower bound for the right side of (22).

### Free guard to actual exterior: an interface cost

The latter distinction is quantitative. Let \(W\) be an induced guard in a finite deleted graph \(D\), and \(T\subseteq W\). The transfer of an exact record from the free law on \(W\) to \(D\) is
\[
 \frac{P_D(T,\zeta)}{P_W(T,\zeta)}
 =e^{-\mathcal J_D(W,T)},\qquad
 \mathcal J_D(W,T)=
        \log\frac{Y_D/Y_W}{Y_{D\setminus T}/Y_{W\setminus T}}\ge0.
 \tag{23}
\]
Restore the interface \(\partial_D E(W)\) between \(W\) and its exterior, starting with both sides individually free and all their internal couplings unchanged. For an interface edge surviving the deletion of \(T\), the contribution to \(\mathcal J\) is the integral of the difference of its two spin correlations, with and without deleting \(T\); the \(\tanh\) terms of the high-temperature derivative cancel. For an interface edge lost by deleting \(T\), the contribution is the integral of \(G_s(u,v)-\tanh J_s(e)\) on that same interpolation. Both are nonnegative by GKS and the bare-edge lower bound. Each integrand is at most one, hence \(\mathcal J\le \beta_c|\partial_D E(W)|\). Applying the same split first to the interface of \(T\) instead, the internal \(Y_T\) terms cancel in (23), so also \(\mathcal J\le\beta_c|\partial_D E(T)|\). For an interface edge \(uv\) outside \(T\), a more local but still only upper control of its integrand is
\[
 G_s(u,v)-G_{s,D\setminus T}(u,v)
 \le C\min\!\left(1,\sum_{z\in T}(1+|u-z|_\infty)^{-2}\right).
\]
Indeed delete the edges incident to \(T\), use the Lebowitz derivative upper bound by two products of ambient infrared kernels, and group at most six deleted bonds per \(z\); \(u\) and \(v\) are nearest neighbors. For a regular three-dimensional guard of width \(s\), the elementary guaranteed loss in (23) is a factor \(e^{-O(s^2)}\), not an inverse power of \(s\). Improving it would require a bound on the **coupled interface deletion response** in (23), not merely that no trail edge enters the guard.

This partition loss can really be exponential in the interface for *exact* records. In a finite cubic edge-deleted graph take \(W\) to be a long simple rectangular cycle and graft \(m\) unit-square cycles at different vertices of one rail, each sharing only its articulation vertex with the rest. Take \(T=W\) and the fully odd base cycle as its record. The even partition factors over the cycle blocks. Its probability in \(D\) divided by that in \(W\) is exactly \((1+t^4)^{-m}\), with \(m\) of order the interface edge count. If the test merely requires a set of vertices in the component and permits exterior additions, these particular grafts need not harm it; this is a warning for confined-record transfer, not a general comparison of the unguarded capacity events.

One might instead impose only an *even internal boundary charge*, allowing exterior attachments. If \(F=E(D)\setminus E(W)\), on the same vertex set, exact parity splitting gives
\[
 P_D(\partial(\eta\cap E(W))=\varnothing)=Y_WY_F/Y_D,
 \qquad
 \mathcal L(\eta\cap E(W)\mid\partial(\eta\cap E(W))=\varnothing)
                          =P_W^{\rm odd}.
 \tag{24}
\]
This keeps any component seen inside \(W\) as a subset of the actual component, but the conditioning can still cost an exponential in the interface. In a full two-rail ladder take \(W\) to be the bottom rail, so \(E(W)\) and \(F\) are both trees. The denominator is at least \((1+t^4)^{\lfloor m/2\rfloor}\) using the disjoint alternate plaquettes of a ladder of length \(m\); both numerator polynomials equal one. The examples only test the domain-transfer tools; they are not asserted to describe a typical scanned domain. The unpaid quantity for the corner construction is the original homogeneous confined good-record probability in (22), or a targeted estimate strong enough to control the actual response loss in (23) without conditioning a macroscopic boundary.
