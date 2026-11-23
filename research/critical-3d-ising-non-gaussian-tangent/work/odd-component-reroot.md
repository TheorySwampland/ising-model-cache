# Supporting-face rerooting of a complete odd component

The [bulk odd-connectivity estimate](bond-spectral-gap.md#5-bulk-odd-connectivity-has-zero-axial-exponential-rate) gives a subexponential *unconfined* arm in the original homogeneous critical single-vacuum parity. The following yields a genuinely complete half-box-confined record at comparable scales along a subsequence. There is a single invariant domino that preserves this test in every actual scan-deleted exterior. Neither statement gives a polynomial hazard or the fixed-ratio capacity sought in the OPE proof.

## Diameter cutoff and rerooting loss

Let \(C_x\) be the finite odd component of \(x\), including isolated vertices. Finiteness follows from domination by critical FK and absence of an infinite FK component. Set
\[
 a_j=P(\operatorname{diam}_\infty C_0\ge j),\qquad
 d_j=a_j-a_{Kj},\qquad K\ge2\text{ fixed}.
\]
Then \(a_j\to0\), and the bulk axial connection lower gives \(a_j\ge e^{-C F(j)}\) for all sufficiently large \(j\), where \(F(j)=j^{2/3}(\log j)^{2/3}\) unconditionally, and \(F(j)=\sqrt j\) on the hypothetical positive Coulomb branch. There are arbitrarily large \(j\), even along the integer powers of \(K\), such that
\[
 d_j\ge e^{-C'F(j)} .
 \tag{29}
\]
Indeed \(a_j=\sum_{k\ge0}d_{K^k j}\) by telescoping, and \(F(K^k j)\ge K^{k\theta}F(j)\) for the corresponding \(\theta>0\). If all sufficiently large powers of \(K\) violated (29) with \(C'\) chosen larger than \(C\), their tail sum would be \(O(e^{-C'F(j)})\), contradicting the lower for \(a_j\). This selects scales; it does not assert any comparable cutoff at every \(j\).

Write \(w_1(C)=\max_{x\in C}x_1-\min_{x\in C}x_1\). On the diameter-window event of mass \(d_j\), at least one of the three coordinate widths is maximal and equals the sup-norm diameter. By cubic symmetry the subevent \(w_1(C_0)=\operatorname{diam}_\infty C_0\) has probability at least \(d_j/3\) on that window; ties can be counted more than once. Choose the representative \(\rho(C)\) to be the lexicographic minimum \((x_1,x_2,x_3)\) of \(C\). It is translation-covariant. For any translation-invariant event \(\mathcal A(C)\), mass transport by sending \(1/|C|\) from every vertex of a qualifying component to its representative gives
\[
 P(\rho(C_0)=0,\mathcal A(C_0))
     =E\!\left[\frac{\mathbf1_{\mathcal A(C_0)}}{|C_0|}\right].
 \tag{30}
\]
Apply this to the diameter window and maximal first-coordinate width. The size is at most \((Kj+1)^3\). On \(\{\rho(C_0)=0\}\), the complete component is contained in the rectangular half-box
\[
 [0,Kj]e_1+[-Kj,Kj]e_2+[-Kj,Kj]e_3,
 \qquad C_0\cap\{x_1=0,\ x_2<0\}=\varnothing .
\]
It has \(w_1(C_0)\ge j\). Thus the probability of this complete supporting-face record is at least
\[
 \frac{d_j}{3(Kj+1)^3},
 \tag{31}
\]
which is subexponential at the selected comparable scales of (29). The condition on \(x_2\) holds only **on the supporting face**; the same vertex need not minimize two or three coordinates globally. In particular this does not fit a corner guard insisting on \(x_2\ge0\) everywhere. A path crossing the width \(j\) gives capacity at least \(c j/\log(2+j)\) for these records, by choosing one site per first-coordinate level and estimating the uniform-charge energy by the actual infrared upper bound, as in [the annular path test](ope-current.md#path-payoff-at-mesoscopic-separation-on-the-coulomb-branch). That is not an order-\(j\) capacity.

If in addition \(\chi_{\rm odd}=E|C_0|<\infty\), the same mass transport has a different all-scales version. Without any upper diameter cutoff, its right side is at least \(P(\mathcal A(C_0))^2/\chi_{\rm odd}\) by Cauchy–Schwarz. For complete records with an upper cutoff, take \(M_j=\lceil 2\chi_{\rm odd}/a_j\rceil\); size dominates diameter and \(P(\operatorname{diam}\ge M_j)\le a_j/2\). After selecting the maximal first coordinate, mass transport gives probability at least \(a_j^2/(36\chi_{\rm odd})\) for supporting-face rooting with \(j\le\operatorname{diam}<M_j\). This gives an explicit but potentially much larger than comparable cutoff. The finite mean is conjectural at criticality and is not used in (29)–(31).

## A tailored half-space ear in the source-trail law

For fixed finite source marks make the scan of [the invariant domino](native-trail-domino.md) with \(+e_1,-e_2\) as the last two directions instead. Choose \(v\) at the global maximum of \(x_1\) among the finite scanned trail, breaking ties by minimal \(x_2\) and then deterministically. The outgoing edges in these last two directions are off the trail and were never probed at any visit to \(v\). The corresponding two domino squares in \(+e_1,-e_2\) lie otherwise entirely off the trail and are untested. Let \(p=v+2e_1\) and \(q=p-e_2\) be the two outer ear sites. With \(U\) the other five domino sites, every site of \(U\setminus\{q\}\) is strictly behind the plane \(x_1=p_1\).

Since \(v\) is a *global* transverse maximum, every edge whose endpoints lie in the half-space \(x_1\ge p_1\) is untouched by the scan. A copy of the complete component in (31), shifted to \(p\) and using the same first-coordinate orientation, avoids the other four sites of \(U\) geometrically and avoids \(q\) by the supporting-face lexicographic condition. Thus all its occupied edges survive the actual \(D_\gamma\setminus U\). By [the surviving-record comparison (21)](native-trail-domino.md#lossless-deletion-of-edges-outside-the-occupied-record), the isolated homogeneous probability (31) is a lower bound for the same complete-record event there. The actual half-space port test can therefore use both transverse signs and need not have a root minimizing all coordinates.

For a single domino there is no other-gadget taboo. The probability of making \(U\) isolated in the residual sourceless parity is bounded below by the constant vertex-deletion ratio of (20). Conditional on a successful outside certificate the unchanged original two-square fibre attaches the retained component to the source trail with its fixed positive perimeter-cycle probability. Consequently, on the selected scales and conditional on any fixed actual finite trail, the original odd source component contains such an outward subcomponent with probability at least a constant times (31). This is an arm and a log-loss capacity lower for a *subcomponent*, not confinement of the entire sourced graph.

A bandwise transverse maximum only gives a clean outward half-slab inside its band. At its upper or lower axial edge it need not admit both signs of the \(Kj\) axial buffer used above. For example, an ascending staircase can increase its transverse maximum by three each axial level; choosing an interior band's maximum at its last level gives no trail-free outward slab even one level beyond that edge. The global maximum circumvents this but supplies only one guaranteed port and need not be in the desired fixed-ratio OPE geometry relative to the remote anchor. The comparable-scale subsequence, polynomial mass-transport loss, logarithmic charge loss and absence of a supply of aligned ports all remain explicit.

For a deterministic alignment condition, choose the outward coordinate and sign so the distant source \(x\) is at least \(cR\) ahead of the remote anchor \(b\) in that coordinate. If the actual scanned trail lies in a fixed \(O(R)\) box about \(b\), then the global excursion above, with \(j\asymp R\), is entirely at distance \(\asymp R\) from \(b\): its supporting root is ahead of \(x\), and its diameter is \(O(R)\). On the positive Coulomb branch this fits a region in which \(G(\cdot-b)\asymp R^{-1}\), as needed for the [remote-anchor capacity test](ope-heat.md). The lower capacity it supplies is still only \(cR/\log R\), and only with subexponential probability. No fixed-endpoint probability of the trail localization condition is asserted.
