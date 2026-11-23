# The far-hit normalized multihit test

The question is whether a complete single sourceless odd component, conditioned to contain a distant second mark, admits a sufficiently spread charge. The switching bounds below go only in the legitimate upper-bound direction from two currents to one. In particular the division in a conditional bound always uses the original one-component hit probability.

## Exact three-mark switching above the single parity

Work first in a finite free graph \(D\), with original couplings and \(G=G_D\). Let \(Q^{0,0}\) denote the union of the positive supports of two independent sourceless integer currents, and use e.g. \(Q^{xy,xy}\) for two independent currents each with sources \(x,y\). Write \(C_z\) for the corresponding union component when specifying one of these laws. Ordinary switching, keeping the full union on the event, gives for distinct \(x,y,z\)
\[
 Q^{0,0}(x,y,z\text{ in one component})
       =G(x,y)^2\,Q^{xy,xy}(x\leftrightarrow z).
 \tag{32}
\]
On \(x\notin C_z\) under \(Q^{0,0}\), set \(R(C_z)=G_{D\setminus C_z}(x,y)/G_D(x,y)\), with \(R=0\) if \(y\in C_z\). If \(G_D(x,y)>0\), the exact complete-record densities on the event \(x\notin C_z\) for \(Q^{xy,0}\) and \(Q^{xy,xy}\) relative to \(Q^{0,0}\) are respectively \(R\) and \(R^2\): all crossing currents vanish, and both inside currents are vacuum except that forbidden \(y\)-inside case. Domain GKS gives \(0\le R\le1\). Let \(p_j\) be the \(x\leftrightarrow z\) probability with \(j=0,1,2\) such sourced colors. Expanding the square then gives the exact
\[
 p_2=2p_1-p_0-
 E_{00}\!\left[\mathbf1_{\{x\notin C_z\}}(1-R(C_z))^2\right],
 \qquad
 p_1=\frac{G(x,z)G(y,z)}{G(x,y)},\quad p_0=G(x,z)^2 .
 \tag{33}
\]
The last two equalities are the usual one-mark switching relations. The underlying product-ratio argument is the equal-source case of the [older two-visit comparison](https://github.com/ACACIA0047/ising-model/blob/4883f0d3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/growing-window-pair-source-iic.md). Keeping the correction makes explicit what the law has switched to. If \(G(x,y)=0\), actual \(x,y\) co-membership has zero probability anyway by switching in the dominating two-current union. The case \(y\in C_z\) with \(x\notin C_z\) is assigned zero relative density under either sourced law because a component cannot carry just one of its two sources. Repeated vertices in (34) reduce to the two-mark upper \(G(u,v)^2\) for the two distinct sites \(u,v\), or the trivial all-coincident event, and do not require dividing by a zero normalizer.

The original single sourceless odd graph is contained in the union in \(Q^{0,0}\) by taking the odd support of its first current. Thus (32)–(33) show
\[
 P^{\rm odd}(y,z\in C_x)\le 2G(x,y)G(x,z)G(y,z).
 \tag{34}
\]
For the infinite system, the upper for a single odd event passes first for paths in finite windows, then by increasing the windows; the spin upper converges under ordinary free exhaustion. No global double-current configuration limit is needed for that upper. In particular it is not an equality or a lower in the odd law.

If the actual one-component event \(A\subseteq\{y\in C_x\}\) has probability \(q>0\), the upper in (34) must be divided by \(q\), even when \(A\) includes a supporting-face or confinement test. The switching formula has paid neither a comparison \(q\asymp G(x,y)^2\) nor the actual conditional multi-hit law.

## The first overshoot and close-pair budgets

Let \(|x-y|_\infty=r\) and let \(W=B_s(x)\) with \(s\ge 2(r+1)\). If the hit component exits \(W\), it meets \(\partial B_s(x)\). The union bound using (34) yields
\[
 P^{\rm odd}(y\in C_x,\ C_x\not\subseteq W)
 \le 2G(x,y)\sum_{z\in\partial B_s(x)}G(x,z)G(y,z)
 \le C G(x,y)\,H(s/2)^2,\qquad
 H(t)=\sup_{|u|_\infty\ge t}|u|_\infty G(0,u).
 \tag{35}
\]
At the positive Coulomb scale \(H\asymp1\), this gives no improvement as the guard grows. Even if \(q\asymp G(x,y)^2\), the ratio of this upper budget to \(q\) is larger by order \(1/G(x,y)\). On the zero classical-amplitude branch the proved \(H(t)\to0\) makes (35) useful only at fixed \(x,y\) followed by a sufficiently large guard. It gives no comparison on a fixed relative cutoff \(s/r\). Counting a length-\(s\) segment of the escape path inside a thick shell instead of one surface point gives the same \(G(x,y)\) dimensional budget under the \(1/r\) envelope. An even component can cross a surface at two neighboring edges; parity alone does not supply angularly separated exits.

For distance control in a trial charge, a fourth mark appears even before optimizing the weights. Switching for \(\{x,y,z,w\}\) gives
\[
 Q^{0,0}(x,y,z,w\text{ in one component})
 \ \le\ \big\langle\sigma_x\sigma_y\sigma_z\sigma_w\big\rangle^2 ,
\]
since all four in one component is included in the event that every union component contains an even number of the marked sites. This is again only an upper for the single original odd event. To see exactly what this diagram supplies in the favorable positive Coulomb branch, let \(B\) be a box of side \(\asymp r\) all of whose sites are at distances \(\asymp r\) from both \(x,y\). If \(A\) is any such actual hit event and \(\varepsilon=q/G(x,y)^2\le1\), the pairing bound gives
\[
 P^{\rm odd}(z,w\in C_x\mid A)
 \le C\varepsilon^{-1}\{G(z,w)^2+r^{-2}\},\qquad z,w\in B .
 \tag{36}
\]
For distinct marks the Wick term \(G(x,y)G(z,w)\) supplies the first summand after squaring and dividing, and the two crossed terms are \(O(r^{-2})\) before squaring. The repeated \(z=w\) case follows from \(G(z,z)=1\). In particular, with \(M=|C_x\cap B|\),
\[
 E\!\left[\sum_{z,w\in C_x\cap B}G(z,w)\,\middle|\,A\right]
 \le C\varepsilon^{-1}r^3
       \sum_{|u|_\infty\le Cr}\bigl[G(0,u)^3+r^{-2}G(0,u)\bigr]
 \le C\varepsilon^{-1}r^3\log(2+r).
 \tag{37}
\]
With sum energy \(U\) as in (37), the uniform trial on nonempty visited sites gives \(\operatorname{Cap}\ge M^2/U\); use zero when both vanish. Conditional Cauchy–Schwarz gives \(E[\operatorname{Cap}\mid A]\ge (E[M\mid A])^2/E[U\mid A]\). Thus these diagrams would produce only a lower certificate \(c\varepsilon r/\log(2+r)\) for the conditional expected capacity even **if** an expected mass \(E[M\mid A]\gtrsim r^2\) were first proved. Both that mass input and a lower on \(\varepsilon\) are unpaid. More precisely, if a uniformly distributed charge on this sampled set were to pay order \(r\), the weighted energy budget needed at mass \(r^2\) is \(O(r^3)\), not \(O(r^3\log r)\). Under (36) the expected close-pair count up to radius \(u\) has upper budget \(O(\varepsilon^{-1}r^3u)\) for \(1\le u\le r\), giving a constant logarithmic-scale contribution to energy at each scale. A gain \(O((u/r)^\alpha)\), \(\alpha>0\), in that count for the appropriate trial charge would sum, or an equivalent summable gain could replace it. This is a conditional near-diagonal, same-component estimate, not the unconditioned two-point infrared bound. A truly optimized nonuniform charge could instead circumvent the uniform-contact budget; (37) is not an upper on the true capacity.

## Why a localized derivative after the two-mark hit does not have an automatic sign

For a fixed geometric event \(A\) determined by the complete original \(C_x\) (e.g. \(y\in C_x\) with an extra guard), the same complete-record computation as [the two-bond thermal remainder](odd-component-thermal.md) gives for a new bond \(f\)
\[
 \partial_{\log t_f} P^{\rm odd}(A)
 =\operatorname{Cov}(\mathbf1_A,\eta_f)
 =(1-p_f)P(A,\ f\text{ occupied in }C_x)-\mathcal R_A(f),
 \qquad \mathcal R_A(f)\ge0 .
 \tag{38}
\]
The remainder is the expected \(p_f\) when \(A\) holds and \(f\) touches \(C_x\) but is closed, plus the expected \(p_f(D)-p_f(D\setminus C_x)\) when \(A\) holds and \(f\) is fully outside. The latter sign comes from spin-domain monotonicity for the intact edge. This suggests a genuine three-mark lower only **if** a positive local derivative under the original hit can be shown. It is not a GKS spin derivative in general.

A finite cubic theta graph shows the sign failure for that proposed step. Take three internally disjoint paths between \(a=(0,0,0)\) and \(b=(2,0,0)\): the straight two-edge path and the two four-edge rectangular detours through the planes \(x_2=1\) and \(x_2=-1\), retaining only these edges at the actual coupling. Let \(x\) be internal to the straight path, \(y\) internal to the upper path, and \(f\) an edge of the lower path. The even support can use either no paths or exactly two entire paths, since each internal vertex has degree two. The event \(x\leftrightarrow y\) uses precisely the straight and upper paths; \(\eta_f=1\) is incompatible with it. Both events have positive probability, so the covariance in (38) is strictly negative. This is a counterexample on an allowed finite retained graph, not a statement of a negative derivative at the homogeneous critical instance.

The usable outputs are the exact normalized triple and the quantified overshoot and close-pair gaps. They do not demonstrate a large confined-capacity component after a distant hit. Any advance there must retain the one-component hit normalization and either control the overshoot relative to it, or use a confinement-respecting joint charge estimate in place of the diagrams above.

## The all-four correction is a two-component cut interaction

One can localize the term that blocks an improved four-mark upper, rather than applying the crude \(A\)-even upper in (36). Keep all four vertices distinct and work in a finite free graph with \(G(x,y)>0\). Let \(p_j(z,w)\) be the probability that **both** \(z,w\) attach to \(x\)'s union under \(j=0,1,2\) copies with sources \(xy\) among the two currents. Write \(p_j(z)\), \(p_j(w)\) for the corresponding one-hit probabilities. Ordinary switching, on the event that all four actually share one component, gives
\[
 Q^{0,0}(x,y,z,w\text{ in one component})=G(x,y)^2p_2(z,w).
 \tag{39}
\]
Under the reference \(Q^{0,0}\), let \(M_z,M_w\) be the miss events \(x\notin C_z,x\notin C_w\). For a set \(T\) avoiding \(x\) write \(R_T=G_{D\setminus T}(x,y)/G_D(x,y)\), with zero if \(y\in T\), and \(D_T=1-R_T\) for the normalized two-point loss. On a miss, the complete missed component has density \(R^j\) as before. On a double miss, revealing \(U=C_z\cup C_w\) gives density \(R_U^j\) irrespective of whether the two missed components coincide. All internal currents are vacuum, since \(x\) is outside; if \(y\) is inside the record is simply forbidden under a sourced law. Inclusion–exclusion yields the exact signed correction
\[
 \begin{split}
 p_2(z,w)-2p_1(z,w)+p_0(z,w)
   ={}& E_{00}[\mathbf1_{M_zM_w}D_U^2]\\
      &-E_{00}[\mathbf1_{M_z}D_{C_z}^2]
       -E_{00}[\mathbf1_{M_w}D_{C_w}^2].
 \end{split}
 \tag{40}
\]
For exactly one miss the correction is nonpositive, and it is nonpositive on a double miss with \(C_z=C_w\). Only two *distinct* missed components contribute positively.

The naive subadditive two-hit comparison in (40) fails, even by an unbounded factor at the same coupling \(\beta_c\). Take the retained perimeter of a square of side \(m\), with \(x,y\) its opposite corners and \(z,w\) the midpoints of its two length-\(2m\) paths from \(x\) to \(y\). The two \(xy\)-sourced parity choices are those paths with equal weights, so under \(Q^{xy,xy}\) their odd paths alone give \(p_2(z,w)\ge1/2\). Under \(Q^{xy,0}\), the vacuum parity uses the whole cycle with probability \(t^{4m}/(1+t^{4m})\). Otherwise, the missing midpoint must attach from one end along at least \(m\) consecutive even-parity edges, independently completed with probability \(t^2\) per edge for the two colors. Thus \(p_1(z,w)\le2t^{2m}+t^{4m}\). This is the joint two-mark event, not the one-mark visit. It rules out \(p_2(z,w)\le C p_1(z,w)\) on arbitrary retained graphs. It does not rule out an additional crossed-path product.

Indeed a crossed-path product can already be isolated. On \(M_zM_w\) with \(C_z\ne C_w\), put \(a=D_{C_z}\), \(b=D_{C_w}\). In the real deleted graph \(D'=D\setminus C_z\), let \(\widetilde D_w=1-G_{D'\setminus C_w}(x,y)/G_{D'}(x,y)\) whenever the denominator is positive. Then \(D_U=a+R_{C_z}\widetilde D_w\); set the product to zero if \(R_{C_z}=0\). Hence the contribution in (40) there equals
\[
 2a R_{C_z}\widetilde D_w
     +(R_{C_z}\widetilde D_w)^2-b^2 .
\]
Conditional on the actual complete \(C_z\) under \(Q^{0,0}\), the exterior has two independent vacuum currents in \(D'\). On \(w\notin C_z\), the one-mark density on misses in \(D'\) gives
\[
 E_{00,D'}[\mathbf1_{\{x\notin C_w\}}\widetilde D_w]
     = p_{1,D'}(w)-p_{0,D'}(w)
     \le G_{D'}(x,w)G_{D'}(y,w)/G_{D'}(x,y).
\]
Multiplying by \(R_{C_z}\) cancels the deleted-domain denominator, and GKS bounds the result above by \(p_1(w)\) in \(D\). Averaging \(a\mathbf1_{M_z}\) gives \(p_1(z)-p_0(z)\le p_1(z)\). The first contribution is therefore at most \(2p_1(z)p_1(w)\). The remaining signed difference of squares is bounded above by twice the positive part of the normalized cut interaction
\[
 \mathcal I(C_z,C_w)=
 \frac{G_{D\setminus C_z}(x,y)+G_{D\setminus C_w}(x,y)
             -G_D(x,y)-G_{D\setminus U}(x,y)}{G_D(x,y)},
\]
where every deleted correlation is zero if a mark is removed. This is because \(R_{C_z}\widetilde D_w-b=\mathcal I\), and the two nonnegative terms being squared are at most one. We obtain
\[
 \boxed{\quad
 p_2(z,w)
 \le 2p_1(z,w)-p_0(z,w)+2p_1(z)p_1(w)
   +2E_{00}[\mathbf1_{M_zM_w,\,C_z\ne C_w}\mathcal I_+].
 \quad}
 \tag{41}
\]
This upper retains no dominant \(z,w\) pairing outside the cut-interaction term.

The sign of \(\mathcal I\) is not fixed, and a positive cut interaction need not just be a small \(\tanh\) saturation error at small \(G_D(x,y)\). Here is a finite retained cubic check. Index the \(3\)-by-\(3\) planar sites by \(3i+j\), \((i,j)\in\{0,1,2\}^2\), and retain the edges \(01,03,12,25,34,36,45,47,67\), all at the same \(t\). Choose \(x=6,y=5,z=3,w=7\). For singleton missed components the four two-point coefficients are
\[
 G_D=\frac{2t^3+t^5+t^7}{1+t^4+t^6+t^8},\qquad
 G_{D\setminus z}=t^3,\qquad
 G_{D\setminus w}=\frac{t^3+t^5}{1+t^6},\qquad
 G_{D\setminus\{z,w\}}=0 .
\]
The first denominator is the cycle polynomial of the two basis cycles of lengths \(4,6\), with symmetric difference of length \(8\); toggling them against the length-\(3\) source path gives the displayed numerator. The remaining graphs reduce to the indicated serial and parallel paths. The numerator of
\(\tanh(\operatorname{arctanh}G_{D\setminus z}+\operatorname{arctanh}G_{D\setminus w})-G_D\)
over its positive denominator is \(t^7(1-t^4)(1-t^6)>0\). Thus even passing to effective coupling does not give the needed deterministic sign. Attaching a common bridge tail to \(x\), and making its other end the new source mark, multiplies all four \(G\)'s by the same power of \(t\), leaving the positive normalized \(\mathcal I\) unchanged as \(G_D(x,y)\to0\). Both missed singleton records have fixed positive probability in \(Q^{0,0}\) on the base graph, unaffected by adding that tail. These are tests on retained graphs, not counterexamples to a scale-specific averaged estimate in the homogeneous state.

To see the exact gain still possible in the Coulomb geometry of (36), for \(x,y\) and both observer ports at mutual source-observer separations \(\asymp r\) use [Aizenman–Duminil-Copin, Proposition A.3 (A.11)](https://arxiv.org/html/1912.07973v4#S5.SS2) for \(p_1(z,w)\). It gives \(p_1(z,w)\lesssim G(z,w)/r\), and \(p_1(z)p_1(w)\lesssim r^{-2}\). The first three terms of (41), after switching and dividing by the actual single-component \(q\), then contribute at most \(C\varepsilon^{-1}[G(z,w)/r+r^{-2}]\), with \(\varepsilon=q/G(x,y)^2\). This is summable in the energy calculation (37): \(\sum_{|u|\le Cr}G(u)^2/r=O(1)\). Thus an estimate on the last term of (41) with the same \(\lesssim G(z,w)/r+r^{-2}\) bound (or an energy-summed version) would remove the logarithmic proximity cost without a change of source law. It requires the averaged positive cut interaction of two disjoint **missed** reference components, not the deterministic sign ruled out above. That estimate and the conditional mass and hit-normalization inputs remain open. The upper comparisons for the original single odd events still pass by fixed-window exhaustion as in (34); this localized bound makes no use of a two-current lower.
