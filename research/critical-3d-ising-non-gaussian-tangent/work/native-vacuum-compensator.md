# Native vacuum compensator

Work first in a finite free nearest-neighbor graph \(H\) at the actual critical parameter. For the complete native odd record \((a,c,S,\xi)\), let \(t_s=e^{-s}\tanh\beta_c\), and \(Z_A^{\rm ev}(s)\) be the sourceless parity partition function on \(A\) at this edge parameter. The exact [NMT18](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-mass-lower-tail-and-short-range-energy.md) factor on the record is \(\exp[-u|\xi|+C_u(S)]\), where
\[
 C_u(S)=
 \log\frac{Z^{\rm ev}_{H\setminus S}(u)/Z^{\rm ev}_{H\setminus S}(0)}
 {Z^{\rm ev}_H(u)/Z^{\rm ev}_H(0)}
 =\int_0^u\bigl(E^{\rm ev}_{H,s}|\eta|-E^{\rm ev}_{H\setminus S,s}|\eta|\bigr)\,ds .
\]
It is positive by sourceless Griffiths comparison. The integral splits into the occupancy of removed edges and the occupancy loss on surviving exterior edges.

For an individual deleted edge \(f\ne e\), reweighting the original spin law by \(1-t_s\sigma_f\) gives the exact trailing-graph identity
\[
 G_D(e)-G_{D\setminus f}(e)=
 \frac{t_s\operatorname{Cov}_D(\sigma_e,\sigma_f)}{1-t_sG_D(f)} .
\]
The vacuum occupation \(p_D(e)=t_s[G_D(e)-t_s]/(1-t_s^2)\) turns this into an exact exterior occupation loss. Taking the maximum over one deleted edge gives a nearest-hole lower by GKS. Alternatively, the exact exterior loss telescopes along any ordering of all **crossing** edges between \(S\) and \(H\setminus S\): once those edges are removed, the exterior marginal already equals its value after deleting \(S\). There is no exterior response to the subsequent deletion of internal edges.

## A thick-record obstruction to uniform compensation

Take an actual low-height SQ scale \(R\), with a finite free box \(H\) of side a sufficiently small fixed multiple of \(R\) so all its displacements fit the SQ margins. Choose \(S\) to consist of a cubic block of even side \(\ell\asymp R^{1/2}\) and two disjoint thin stems of total length \(O(R)\) ending at \(a,c\), with gap \(\asymp R\) fitting the box. Choose the odd record to be one Hamiltonian path of the block joined to the stems, with no other occupied incident odd edge. For an explicit path, traverse each two-dimensional slice in serpentine rows, reverse the order of that path on alternate slices, and join consecutive slices at matching corners. Its endpoints lie on opposite exterior faces, so two straight outward stems fit disjointly. Thus \(N=|S|\asymp R^{3/2}\), \(|\xi|=N-1\). This is an admissible positive-probability parity record of the original critical current at separated marks. It need not have nonvanishing probability as \(R\to\infty\).

Uniformly in \(s\ge0\), \(p_D(e)\le t_c/(1+t_c)\) since \(G_D(e)\le1\). Also \(t_c\le\sqrt2-1\) by the two-dimensional critical coupling and Griffiths comparison to stacked two-dimensional layers. The number of removed edges is at most \(3N+O(\ell^2+R)\). The crossing count is \(O(\ell^2+R)\). To bound the **actual** exterior deficit, peel those crossing edges in any order and use the exact bond formula above. The Lebowitz upper is at most two crossed products of spin two-point functions, on any intermediate nonnegative-coupling graph. Both products are dominated by the homogeneous \(G_c\) by GKS, so the sum over all surviving edges \(e\) is \(O(\log R)\) per peeled edge: by Cauchy–Schwarz each shifted two-point squared sum is \(O(\log R)\) in this box by the low-height SQ envelope. This bound is independent of the peeling order. Consequently
\[
 0\le C_u(S)\le
 u\left[3\,\frac{\sqrt2-1}{\sqrt2}\,N
          +C(\ell^2+R)\log R\right].
\]
The coefficient of \(N\) is strictly smaller than one and the error is \(o(N)\). At \(u=Lh_R\log R\) with fixed \(L>0\), even the full compensator leaves the effective exponent \(u|\xi|-C_u(S)\gtrsim_L\log R\), not \(O(1)\). Choosing the prefactor of \(\ell\) small puts this example below any prescribed fixed positive mass threshold \(c/h_R\).

This rules out a uniform bound on the effective exponent over small actual native records in such finite boxes. It does **not** rule out an annealed estimate: the compact block-and-stem records may be rare, and the exterior bound used a finite free box of diameter \(O(R)\), not the fixed-\(R\) limit \(H\uparrow\mathbb Z^3\). A proof for the original law must control probability of compensator-poor records and the true infinite exterior, not assume that monotone peeling uniformly compensates native length. For a same-source variance ratio \(V_{\beta(u)}/V_c\), the precise remaining target is a threshold \(B\) with \(e^B V_{\beta(u)}/V_c\) small at the **same** \(u\), and few small records with \(u|\xi|-C_u(S)>B\).

A weaker target than pointwise compensation follows from conditional Jensen. On the actual small-mass event \(E\), the finite-volume identity gives \(V_{\beta(u)}/V_c\ge P(E)\exp(E[C_u-u|\xi|\mid E])\). The thick-record obstruction does not bound that conditional mean, and the present peeling bound gives no control of the conditional probability of such thick shapes.

## The compact obstruction is atypical in the separated source law

Fix separated \(a,c\) in the SQ sectors from [the actual four-source comparison](ope-current.md#low-sq-height-transfer-of-the-gaussian-native-lower-tail-to-a-separated-window), now in the original infinite free exhaustion. Restrict all observed vertices to a deterministic \(O(R)\) guard inside the SQ margins. For \(1\le \ell\le c_0 R\) with sufficiently small \(c_0\), a pair \(v,v'\) at distance at most \(C\ell\) cannot have \(v\) near \(a\) and \(v'\) near \(c\) simultaneously. In the native two-visit upper from augmentation, at least one source leg of each product is therefore \(O(h_R)\), which cancels the denominator \(G_c(a,c)\asymp h_R\). Let \(T_\ell\) count ordered pairs in the observed native set at max distance at most \(C\ell\), including repeats. Summing the remaining source leg and the pair kernel separately gives
\[
 E^{ac}T_\ell \le
 C\left(\sup_{z=a,c}\sum_{v\ {\rm in\ guard}}G_c(z,v)\right)
  \sum_{|w|_\infty\le C\ell}G_c(0,w)
 \le C R^{3/2}\ell^{3/2}
\]
at bounded SQ height, using its \(3/2\) past envelope. The estimate is uniform in the selected actual marks, hence holds also after broad-source averaging. These are finite-window events; the required two-visit upper passes by free exhaustion for each fixed \(R\).

If any translated cube of side \(\ell\) inside the guard contains at least \(b\ell^3\) original native vertices, then \(T_\ell\ge b^2\ell^6\). Thus the probability of this event, with the cube location chosen after seeing the record, is at most \(C_b R^{3/2}\ell^{-9/2}\). At \(\ell\asymp\sqrt R\) it is \(O_b(R^{-3/4})\) without a union bound on locations. The positive-mass geometry of the finite obstruction is therefore atypical in the original separated law in this observation window. This does not control the signed compensation on the more common dispersed records or after conditioning on a vanishing-probability event. At the prospective \(R^{3/2}\) mass scale the pair bound is still marginal for the Green-energy sum, rather than a summable improvement.

## Sparse tiles pay a fixed fraction of exterior response

At bounded SQ height, fix the separated \(a,c\) sector and a fixed containing box in the SQ margin. Let \(E\) be an event of localized original native records with \(P(E)\ge p>0\) and \(N\ge bR^{3/2}\) on \(E\), where \(p,b\) are fixed. This is a conditional test at the target mass band, **not** an assertion that this band has been paid. Divide the lattice into cubes of fixed even integer side \(L\ge4\) and set \(m_i=|S\cap Q_i|\) in the tiles meeting the containing box. The endpoint-sensitive two-visit upper in [the sector calculation](ope-current.md#low-sq-height-transfer-of-the-gaussian-native-lower-tail-to-a-separated-window) gives
\[
 E_{ac}\sum_i m_i^2
 \le C R^{3/2} L^{3/2}.
\]
Indeed pairs in one tile are within \(O(L)\); one source leg in each ordered product is \(O(h_R)\), the remaining source leg sums to \(O(R^3h_R)\), and the sum of the explicit \(G\) factor over displacements up to \(O(L)\) is \(O(L^{3/2})\) by the low-height SQ envelope. The sum refers only to tiles in a fixed slightly enlarged macro box; constants are uniform over the endpoint sector.

Tiles with \(m_i>L^3/4\) have expected total native mass at most \(CR^{3/2}L^{-3/2}\). Choose a sufficiently large fixed \(L=L(p,b)\) and apply Markov: on a subset of \(E\) of probability at least \(p/2\), at least \(N/2\) native vertices belong to nonempty sparse tiles. There are at least \(N/(2L^3)\) such tiles. Relative isoperimetry within each tile in particular yields an order-\(N\) cut-edge lower (with a constant depending on \(L\)). In fact just one local witness per sparse tile yields a genuine exterior **thermal** loss, as follows.

In each sparse tile choose an edge \(e\) with both endpoints in its exterior \(Q_i\setminus S\). Such an edge exists because the side length is even, the cube has a perfect matching, and the complement has more than half its vertices. Choose a disjoint edge \(f\) incident to a native vertex in the same tile; each vertex has at least three neighbors within the cube. The full cube graph is 2-vertex-connected; subdividing \(e,f\) and using a cycle through the two subdivision vertices shows that \(e,f\) lie in a common simple cycle of length at most \(L^3\). Removing \(e,f\) from that cycle leaves two disjoint arcs. In the switching representation of \(\operatorname{Cov}(\sigma_e,\sigma_f)\) prescribe one source-colored unit current along each arc, no other edges incident to the arc vertices in either color, and independent unrestricted vacuum currents outside. The source set is exactly the four endpoints of \(e,f\), and the two \(e\)-endpoints are disconnected. The prefactor \(G_H(e\mathbin{\triangle}f)=Z_H(e\mathbin{\triangle}f)/Z_H(0)\) in switching cancels the source partition in the probability, leaving \(Z_H(0)^2\) as the denominator. The corresponding finite-volume contribution is at least
\(\beta(s)^{|\mathrm{arcs}|}[Z_{H\setminus U}(0)/Z_H(0)]^2\), with \(U\) the arc vertex set and the partitions at \(\beta(s)\). Since a finite vertex deletion removes at most \(6|U|\) bonds, the partition ratio is bounded below by \(e^{-6\beta(s)|U|}\). Thus the covariance has a positive uniform lower \(c_L\) for \(0\le s\le u\) with \(\beta(s)\ge\beta_c/2\), for all free boxes containing the tile. The exact single-edge response and GKS then give \(p_H(e)-p_{H\setminus S}(e)\ge c'_L\). These edges \(e\) are distinct across tiles, so no response is counted twice. On the event above, this gives an actual exterior compensator contribution at least \(u c'_L N/(2L^3)\). The local comparison is uniform under fixed-\(R\) free exhaustion; it does not use an approximation of the entire exterior by independent tiles.

This witness proves an exterior loss of order \(uN\) on a positive fraction of any such mass-band event. It pays a fixed small coefficient, not the \(1-O(1/\log R)\) comparison of the full compensation to odd length that would make the effective exponent bounded at \(u=L_0h_R\log R\). It also does not cover the rest of \(E\) in the conditional Jensen target. If one substitutes only the already paid mass scale \(R^{3/2}/\log R\), the same discarded-density estimate forces tile side growing at least as \((\log R)^{2/3}\) for this use; the single-cycle finite-energy constant then deteriorates rather than providing a uniform fraction. No mass upgrade follows from this local certificate.
