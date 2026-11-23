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
