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
The last two equalities are the usual one-mark switching relations. The underlying product-ratio argument is the equal-source case of the [older two-visit comparison](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/growing-window-pair-source-iic.md). Keeping the correction makes explicit what the law has switched to. If \(G(x,y)=0\), actual \(x,y\) co-membership has zero probability anyway by switching in the dominating two-current union. The case \(y\in C_z\) with \(x\notin C_z\) is assigned zero relative density under either sourced law because a component cannot carry just one of its two sources. Repeated vertices in (34) reduce to the two-mark upper \(G(u,v)^2\) for the two distinct sites \(u,v\), or the trivial all-coincident event, and do not require dividing by a zero normalizer.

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

## The small-cut part is summable; a double-large tilted loss remains

Here is a direct test of the remaining term in (41). Work in the Coulomb geometry of (36): \(|x-y|_\infty\asymp R\), all distances from either source to either observer are \(\asymp R\), and \(u=|z-w|_\infty\lesssim R\). For now take \(u\ge8\) and \(1\le h\le u/4\), with \(h\) also a sufficiently small fraction of the source-observer distances. Use the finite reference graph \(D\) and actual double-vacuum records before taking fixed-mark free exhaustion. The denominator \(G_D(x,y)\gtrsim R^{-1}\) is ensured for sufficiently large free boxes at those fixed marks on the positive Coulomb branch. Write \(\operatorname{rad}_z(C_z)=\max_{v\in C_z}|v-z|_\infty\), and \(\alpha_D(z,h)=Q^{0,0}_D(\operatorname{rad}_z(C_z)>h)\). On the separate double-miss event abbreviate \(Y=R_{C_z}\widetilde D_w\) and \(b=D_{C_w}\) from (41). Instead of replacing \(Y^2-b^2\) by \(2\mathcal I_+\), keep its factor \(Y+b\).

The [previous spatial three-energy theorem, (2) and (4)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-defect/work/spatial-energy-response.md) bounds the absolute mixed edge derivative \(\partial_e\partial_f G(x,y)\) by eight triangle contractions of two-point functions. It applies to arbitrary **nonnegative** couplings along an interpolation that weakens either edge family, including zero endpoints. If both missed components have radius at most \(h\) around their respective marks, the two incident bond sets are disjoint, and their intervening distance is at least \(u-2h-2\). The deletion difference \(\mathcal I\) is the negative rectangular integral of that mixed derivative, divided by \(G_D(x,y)\). Each triangle has its two source legs \(O(1/R)\) and its intervening leg \(O((1+u)^{-1})\). Griffiths monotonicity bounds all interpolated two-point functions by the original full-space kernel. Thus
\[
 \mathcal I_+\le C\frac{|C_z||C_w|}{R(1+u)}\quad
       \text{on the two small-radius records}.
 \tag{42}
\]
First derivatives (Lebowitz with a single weakened coupling) give \(Y+b\le C|C_w|/R\) whenever **\(C_w\) alone** has radius at most \(h\), irrespective of the size of \(C_z\). The bound for \(Y\) integrates deletion of \(C_w\) in the actual \(D\setminus C_z\) and divides by \(G_D(x,y)\), not by a possibly small deleted-domain correlation. Both integrations delete at most six incident bonds per component vertex. Source removal is excluded for small components by the macroscopic gaps; if \(y\in C_z\) on a large record then \(Y=0\) and no positive square term arises.

Conditioned on complete \(C_z\) with \(w\) outside it, the remaining law is the genuine double vacuum on the deleted graph. The switching two-mark bound gives \(E|C_z\cap B_h(z)|\lesssim h\). The three-mark upper in (32)–(34) for the double union itself gives a uniform \(O(h^3)\) upper on \(E|C_w\cap B_h(w)|^2\), even in that deleted graph. In fact the diagram, allowing repeats by the two-mark bound, is at most
\(\sum_{v,v'\in B_h(w)}C k(w-v)k(w-v')k(v-v')\) with \(k(v)=(1+|v|_\infty)^{-1}\). For fixed \(v\) the sum over \(v'\) is \(O(h)\) by Cauchy–Schwarz of the two squared kernels, and \(\sum_v k(w-v)=O(h^2)\). Together with (42) this proves the small-record bound
\[
 E_{00}\left[\mathbf1_{\rm sep,both\ small}(Y^2-b^2)_+\right]
      \le C\frac{h^4}{R^2(1+u)},
 \tag{43}
\]
where \({\rm sep}=M_zM_w\cap\{C_z\ne C_w\}\). Keeping the square rather than only \(\mathcal I_+\) is what yields the extra factor of \(R^{-1}\).

For exactly one large component, orient the expansion so \(C_w\) denotes the small one. The term \(2D_{C_z}Y\) in either orientation is bounded as before by \(2p_1(z)p_1(w)\), so the switch of orientation costs only an extra copy of this paid product. For the square term use \(Y^2\le C h^3Y/R\) and condition on the large \(C_z\). The exact one-mark identity in \(D\setminus C_z\) cancels its two-point denominator after multiplication by \(R_{C_z}\). Hence the one-large contribution, summed over orientations, is at most
\[
 C\frac{h^3}{R^2}\{\alpha_D(z,h)+\alpha_D(w,h)\},
 \tag{44}
\]
since \(p_1(z),p_1(w)=O(1/R)\).

For two large components the remaining nonnegative bound is the actual marked quantity
\[
 \Lambda_D(R;z,w,h)=
 E_{00,D}\!\left[
 \mathbf1_{\{M_z,w\notin C_z,\operatorname{rad}_z(C_z)>h\}}R_{C_z}\,
 E_{00,D\setminus C_z}\!\left[
   \mathbf1_{\{M_w,\operatorname{rad}_w(C_w)>h\}}\widetilde D_w\right]\right] .
 \tag{45}
\]
Here \(M_w\) in the inner law is defined by its actual deleted union. This bounds the positive square residual because \(0\le Y\le1\) and \(Y^2\le Y\). The one-mark cancellation only gives \(\Lambda_D\le p_1(w)\alpha_D(z,h)\), without a relative \(z,w\) separation factor; it does not bound the **tilted** second-large tail in (45) by an independent vacuum arm. For fixed \(h\) the homogeneous outer limit of \(\alpha_D\) exists since reaching its fixed radius is local. Its qualitative vanishing as \(h\to\infty\) follows from critical absence of an infinite double-current component. Use at-most-one infinite component for the free double law, as stated in [Hansen–Klausen, Lemma 2.1](https://arxiv.org/html/2607.07616#S2.SS1), and the density-square argument of [Aizenman–Duminil-Copin–Sidoravicius, (3.5)](https://arxiv.org/html/1311.1937v3#S3) with the double-vacuum \(G^2\) connection upper bound. The average of \(G^2\) over a growing box tends to zero, so the infinite-cluster density is zero. This imports no rate, nor a monotonicity of the double-vacuum arm under the random deletion in (45).

For genuinely mesoscopic \(1\ll u=o(R)\), choose
\[
 h\asymp \min\!\left\{u,\ R^{1/4},\ (R/(1+u))^{1/3}\right\}
\]
with a small constant and integer rounding. It tends to infinity, respects \(h\le u/4\), and makes (43)–(44) at most \(C/[R(1+u)]\). For bounded \(u\), use the old triple bound instead; for \(u\asymp R\), \(h\) may stay bounded and the old (36) already pays that coarse shell. Thus only the double-large contribution (45) remains in the near-pair energy. After switching and division by the true single-hit \(q\), this residual enters the conditional pair kernel as \(\varepsilon^{-1}\Lambda_D\), where \(\varepsilon=q/G_D(x,y)^2\). Taking the minimum with the old \(G(z,w)^2\) upper, the remaining dyadic energy budget per macroscopic volume is bounded by
\[
 C\varepsilon^{-1}\sum_{\substack{u\ {\rm dyadic}\\1\le u\le CR}}
      \min\{1,\ u^2\sup_{u\le|z-w|<2u}\Lambda_D(R;z,w,h)\}.
\]
A relative \(O(1/[R(1+u)])\) upper in (45), or an energy-summed substitute, would pay the fixed-ratio charge. The available \(\alpha_D(z,h)/R\) upper, even with a qualitative vanishing tail, is not enough: the earlier \(G(z,w)^2\) term can remain the better estimate for logarithmically many separations. No arm-rate project is needed to state this missing marked estimate, and neither the conditional mass nor the one-component hit normalization has been paid.

## Subcritical cutoff in the same marked normalization

Write \(G_{D,\beta}\) and \(p_{1,D,\beta}(w)=G_{D,\beta}(x,w)G_{D,\beta}(y,w)/G_{D,\beta}(x,y)\), with all correlations in their actual graph. For \(D'=D\setminus C_z\), let \(\nu_{D',\beta,w}\) be the law on \(C_w\) with density proportional to \(\mathbf1_{M_w}\widetilde D_w\) relative to the deleted double vacuum. Its normalizer is \(p_{1,D',\beta}(w)-p_{0,D',\beta}(w)\). Vanishing deleted denominators or normalizers give zero contribution before taking ratios. With positive original \(p_{1,D,\beta}(w)\), exact cancellation gives
\[
\begin{split}
\frac{\Lambda_{D,\beta}}{p_{1,D,\beta}(w)}
  &=E_{00,D,\beta}\!\left[
      \mathbf1_{\{M_z,w\notin C_z,\operatorname{rad}_z C_z>h\}}
      \frac{G_{D',\beta}(x,w)G_{D',\beta}(y,w)}
           {G_{D,\beta}(x,w)G_{D,\beta}(y,w)}
      \left(1-\frac{p_{0,D',\beta}(w)}{p_{1,D',\beta}(w)}\right)
      \nu_{D',\beta,w}(\operatorname{rad}_w C_w>h)
     \right].
\end{split}
\tag{46}
\]
The deleted source-to-observer legs and tilt both matter; the \(\nu\) tail is not an ordinary vacuum tail. Dropping the three factors in \([0,1]\) and applying two-vacuum switching on the first crossed cubic shell gives
\[
 \frac{\Lambda_{D,\beta}}{p_{1,D,\beta}(w)}
 \le A_\beta(h):=\min\left\{1,\sum_{|a-z|_\infty=h+1} G_{\infty,\beta}(z,a)^2\right\}
 \le \min\left\{1,C C_\beta^2 (1+h)^2 e^{-2m_\beta(h+1)}\right\}.
\tag{47}
\]
Here \(G_{\infty,\beta}(z,a)\le C_\beta e^{-m_\beta|a-z|_\infty}\) is any subcritical exponential bound, with inverse length \(m_\beta>0\); no uniform prefactor as \(\beta\uparrow\beta_c\) is used. Also \(\Lambda_{D,\beta}\le A_\beta(h)^2\): bound both densities by one and apply the shell bound in the actual deleted graph inside the first record. On a fixed-ratio shell with \(h=\lfloor cu\rfloor\asymp R\), (47) cuts off the term beyond the correlation length **relative to a visit**. The bound in the original conditioned single-component kernel is instead \(\varepsilon_\beta^{-1}\min\{p_{1,D,\beta}(w)A_\beta(h),A_\beta(h)^2\}\), with \(\varepsilon_\beta=q_\beta/G_{D,\beta}(x,y)^2\). There is no implied uniform lower bound on \(\varepsilon_\beta\).

One can remove the polynomial shell prefactor by using the actual axial inverse length \(m_\beta=-\lim_{n\to\infty}n^{-1}\log G_{\infty,\beta}(ne_1)\). In the positive normal spin transfer measure this is the bottom of the spectral support. Therefore \(G_{\infty,\beta}(ne_1)\le e^{-m_\beta(n-\lfloor n/2\rfloor)}G_{\infty,\beta}(\lfloor n/2\rfloor e_1)\). Monotonicity in \(\beta\) and the critical pointwise infrared bound bound the last factor by \(C/(1+n)\), and the Messager–Miracle-Solé inequality extends the estimate to sites at sup-norm distance \(n\). Squaring and summing over the shell gives \(A_\beta(h)\le \min\{1,C e^{-m_\beta h}\}\) with \(C\) independent of \(\beta\le\beta_c\). This cutoff is still relative to \(p_1\), not to the actual hit probability \(q_\beta\).

At exact criticality on the Coulomb branch the shell sum is only \(O(1)\): the \(h^2\) shell count cancels the squared \(h^{-1}\) kernel. For the mesoscopic contribution in (43)–(45), use the smaller \(h\) optimized there, not a fixed fraction of \(u\). The missing critical counterpart is \(O((1+u)^{-1})\) on the expectation in (46), or its energy-summed version, since \(p_{1,D,\beta_c}(w)\asymp R^{-1}\) on that branch. This requires the joint large-radius cost after source-route attenuation and the one-mark miss tilt, in the genuine critical deleted law. The subcritical bound gives no such power at \(m_{\beta_c}=0\).

## An annular screen is too sparse in the reference law

Test a finite-annulus way to pay the source-leg factors of (46), at exact \(\beta_c\) on the same positive Coulomb branch. Use full boxes \(D\) large enough for both original source–observer legs to be bounded below by \(c/R\), and for the shells below to lie in \(D\). For \(u=|z-w|_\infty\) well below the source–observer distances, fix an integer \(a\in[u/8,u/4]\) and let \(N_a\) count edges of \(D\setminus C_z\) crossing from \(B_a(w)\) to its complement. For either source \(s=x,y\), the finite-volume Simon–Lieb inequality on the **actual** deleted graph, with the interior correlation in \(D'\cap B_a(w)\), gives
\[
 \frac{G_{D'}(w,s)}{G_D(w,s)}
 \le \min\{1, C N_a/a\}.
 \tag{48}
\]
Indeed every crossing term has an interior leg at distance \(a\) and an exterior leg at distance \(\asymp R\), both bounded by the full-space critical Coulomb kernel. The crossing couplings are at most \(\beta_c\). If \(w\) or \(s\) is removed, the corresponding numerator is zero. The two-leg product in (46) is thus at most \(C/u\) if any such shell has \(N_a\le\sqrt{a}\).

This favorable annular restriction is not typical in the sampling law of (46). For each \(a\) there are \(\asymp u^2\) crossing edges before deletion; their endpoints are at distance \(\asymp u\) from \(z\). By the exact double-vacuum switching identity, every such endpoint belongs to \(C_z\) with probability \(G_D(z,v)^2\le C/u^2\). The expected number of deleted crossing edges is therefore \(O(1)\), uniformly over all these shells. Markov gives probability \(O(u^{-2})\) that a given shell has \(N_a\le\sqrt a\); even choosing the shell adaptively among the \(O(u)\) radii costs only a union bound \(O(u^{-1})\). Since the complete integrand of (46) is bounded by one, this shows the screened records already contribute at most \(O(u^{-1})\) to \(\Lambda/p_1\), and hence are energy-summable in the Coulomb geometry. It gives no bound on the unscreened records. In particular, replacing the deleted annulus by an imposed sparse-port boundary would be a change of law unless its complement is independently controlled. The true \(q\) normalization is untouched.

## Weighted annular flux and its interior loss

Let \(B=B_a(w)\), \(t_c=\tanh\beta_c\), and \(\phi_T=t_c\sum_{b\in B,c\notin B:b\sim c,\ b,c\notin T}G_{B\setminus T}(w,b)\), where \(T=C_z\). Let \(\phi_\varnothing\) be the homogeneous free-interior flux. Simon–Lieb gives the upper \(\min(1,C\phi_T)^2\) for the two-leg attenuation in (46), with no replacement of its actual exterior. A true \(\phi_T\lesssim u^{-1/2}\) would suffice. The decomposition
\[
 \phi_\varnothing-\phi_T =
 t_c\sum_{\substack{b\in B,c\notin B:b\sim c\\ b\in T\ {\rm or}\ c\in T}}G_B(w,b)
 +t_c\sum_{\substack{b\in B,c\notin B:b\sim c\\ b,c\notin T}}
       [G_B(w,b)-G_{B\setminus T}(w,b)]
 \tag{49}
\]
separates the bare weighted crossing loss from the interior change of boundary weights. For \(1\ll a\le u/4\), switching bounds the expectation of the first term by \(C\phi_\varnothing/u^2\), regardless of how concentrated the original boundary weights are. This is an unconditioned bound under the exact outer law in (46), hence also an upper after multiplying by any of its factors in \([0,1]\). Bare degree- or flux-weighting of the surface count cannot make the removed boundary weight a substantial fraction on a typical outer record.

In the second term, weaken bonds incident to \(T\cap B\) and apply first-derivative Lebowitz with the full-space Coulomb envelope \(k(v)=(1+|v|_\infty)^{-1}\). For fixed \(b\),
\[
 E_{00,D}[G_B(w,b)-G_{B\setminus T}(w,b)]
 \le \frac{C}{u^2}\sum_{v\in B} k(w-v)k(v-b)
 \le C a/u^2 .
\]
The first inequality uses \(P(v\in T)=G_D(z,v)^2\le C/u^2\) and comparability for neighboring bond endpoints; the second uses Cauchy–Schwarz over the two squared kernels. It also covers removal of \(w\) by weakening its incident bonds. Hence the available averaged interior-loss upper is \(C a^3/u^2\) after summing over the surface. At \(a\asymp u\) this is \(O(u)\), not a small comparison with \(\phi_\varnothing\), for which critical Simon–Lieb guarantees only \(\phi_\varnothing\ge1\).

There is a related control that does not count boundary weights at all. Put \(T_a=T\cap B_a(w)\). Applying the same deletion estimate directly to the original full-box leg with \(s=x\) or \(y\), its second leg is \(O(1/R)\) from every deleted vertex, which cancels against \(G_D(w,s)\gtrsim1/R\):
\[
 E_{00,D}\left[1-\frac{G_{D\setminus T_a}(w,s)}{G_D(w,s)}\right]
 \le \frac{C}{u^2}\sum_{v\in B_a(w)} k(w-v)
 \le C(a/u)^2 .
 \tag{50}
\]
Thus inside \(a=\lfloor\sqrt u\rfloor\) a loss of order one has outer probability \(O(u^{-1})\), and those exceptional records are already summable in (46). This says nothing comparable about deleting **all** of \(T\); at proportionate radii even (50) gives only order one. Equations (49)–(50) do not imply a flux lower on the tilted double-large records or an attenuation upper for them. The outstanding mechanism would have to couple the interior correlation loss (or the remainder of the full deletion) to the other component's miss tilt at \(h=h(u,R)\). Neither a bound on removed boundary mass nor the critical \(\phi_\varnothing\ge1\) supplies that coupling.

## Product-record comparison and its marked cost

Work on finite \(D\) with disjoint complete missed double-current records \(S,T\) at \(z,w\); deleting a set removes all incident edges. Write \(Z_j(H)\) for the single-current partition with sources \(j=0\) or \(j=1=xy\), and
\[
 J_j(S,T)=
 \frac{Z_j(D\setminus(S\cup T))Z_j(D)}
 {Z_j(D\setminus S)Z_j(D\setminus T)} .
\]
For fixed complete current records, all their occupied edges and individual local weights cancel in the ratio of the true joint **vacuum** record law to the product of the two original vacuum marginals. The ratio is \(J_0^2\) on the disjoint record set. The vacuum log-supermodularity follows by \(\partial_e\partial_f\log Z_{\mathrm{Ising}}\ge0\) (GKS), subtracting edge-additive normalization terms before taking the mixed difference. Thus \(J_0\ge1\), including when the two incident edge sets overlap: write the comparison as set log-supermodularity for the two retained graphs. Zero contributions are omitted. For source-containing components one still uses the vacuum ratio; the source factor is invoked only for records avoiding both sources.

The positive excess mass of the joint disjoint law over independent disjoint vacuum records is exactly
\[
 E_{\rm prod}[1_{\{S\cap T=\varnothing\}}(J_0^2-1)]
 = P_{\rm prod}(S\cap T\ne\varnothing)-Q^{00}_D(z\leftrightarrow w)
 \le \sum_v G_D(z,v)^2G_D(w,v)^2.
 \tag{51}
\]
The equality sums over *all* disjoint vacuum records, not just those missing the sources, and uses that distinct actual components are disjoint. On the critical Coulomb branch the last convolution is \(O((1+u)^{-1})\), by splitting around \(z,w\) and dyadic summation farther out. The upper extends to any subevent by positivity.

On the both-source-missing records, \(R_{S\cup T}=R_SR_TJ_1/J_0\) if the individual source partitions do not vanish. Thus \(Y=R_S-R_{S\cup T}\), the weight in (45), splits as
\[
 Y=R_S(1-R_T)+R_SR_T(1-J_1/J_0).
 \tag{52}
\]
There is no general log-supermodular sign for the **relative** \(J_1/J_0\); deleting different branches of a two-path cycle can make \(R_{S\cup T}=0<R_SR_T\), whereas deleting two distinct sites on the same branch gives \(0<R_{S\cup T}=R_S=R_T<1\), hence \(R_{S\cup T}>R_SR_T\). Inserting only (51) when comparing the first term to independent records costs \(O((1+u)^{-1})\) in unnormalized \(\Lambda\), rather than \(p_1(w)O((1+u)^{-1})\): the needed stronger overlap error is weighted by a source miss loss. The second term requires an additional source-relative partition interaction, not the vacuum excess itself. These facts prevent replacing the actual marked law by independent complete records.

One part can be discarded without a decoupling argument. For any fixed \(\delta>0\), the contribution to (45) from \(M_z\) with \(1-R_S\ge\delta\) is at most \(\delta^{-1}p_1(z)p_1(w)\). Indeed \(E_{00}1_{M_z}(1-R_S)=p_1(z)-p_0(z)\), and the conditional expectation of \(Y\) in the true deleted graph is at most \(p_1(w)\) by (41). In the critical Coulomb geometry this part costs \(O_\delta(R^{-2})\) in \(\Lambda\); it is already energy-summable. The part with little individual effect is where joint deletion of alternative routes can dominate, exactly the source-relative term of (52). The product comparison has not paid that term or a marked version of (51), and all contributions to the original conditioned pair still carry \(G_D(x,y)^2/q\).

## The marked overlap retains a four-point subtraction

On finite \(D\) define the positive measure \(d\mu_w=1_{\{x\notin C_w\}}(1-R_{C_w})\,dQ^{00}\) on the complete vacuum record and write \(\mu_w(v)=\mu_w(v\in C_w)\). Its total mass is \(p_1(w)-p_0(w)\). For distinct marks \(x,y,w,v\), switching the pair \(w,v\) gives
\[
 Q^{xy,0}(w\leftrightarrow v)=
 \frac{G(w,v)}{G(x,y)}\langle\sigma_x\sigma_y\sigma_w\sigma_v\rangle .
\]
Indeed the connectivity constraint transfers the sources \(wv\) to the vacuum color; in the switched law that color already connects \(w,v\). Subtracting the visits in records missing \(x\) thus gives the exact identity
\[
 \mu_w(v)=Q^{xy,0}(x,w,v\text{ common})-Q^{00}(x,w,v\text{ common})
 -\frac{G(w,v)}{G(x,y)}
    \operatorname{Cov}(\sigma_x\sigma_y,\sigma_w\sigma_v).
 \tag{53}
\]
The covariance is nonnegative by GKS. More sharply, [Aizenman–Duminil-Copin (A.12)–(A.13)](https://arxiv.org/html/1912.07973v4#S5.SS2) bounds the sourced triple by the sum of the two visit-chain products, each with coefficient one, minus \(p_1(w)G(w,v)^2\). Those two products cancel the crossed Wick products of the covariance in (53). Writing \(U_4\) for the fourth cumulant, Wick switching yields
\[
 0\le \mu_w(v)\le
 \frac{G(w,v)(-U_4(x,y,w,v))}{G(x,y)}
 -p_1(w)G(w,v)^2-Q^{00}(x,w,v\text{ common}),
 \qquad
 \frac{G(w,v)(-U_4)}{G(x,y)}
 =2G(w,v)^2Q^{xy,wv}(x\leftrightarrow w).
 \tag{54}
\]
All terms use the same finite graph; no augmentation or change to the final \(q\) is used. The identity shows the precise remaining proximity gain is itself a crossed four-point restriction, not a factor coming for free from the vacuum margin.

For an independent vacuum \(z\)-record and marked \(w\)-record, the overlap cost is at most \(\sum_v G(z,v)^2\mu_w(v)\). On a macroscopic guard where \(v\) remains distance \(\asymp R\) from the sources, dropping the covariance in (53) gives \(\mu_w(v)\lesssim p_1(w)k(w-v)\). Its convolution on scales \(u\lesssim |v-w|\lesssim R\) has the bound \(C p_1(w)[1+\log(R/(1+u))]\), not \(C p_1(w)/(1+u)\). This is a marginal logarithm in the **upper bound**, not a proved lower or divergence of the actual overlap. On the unrestricted sum, the omitted \(O(R)\)-balls near either source pay \(O(R^{-1})\): \(G(z,v)^2\lesssim R^{-2}\), and (A.11) bounds the marked occupation by \(C R^{-1}[k(x-v)+k(y-v)]\). Beyond a sufficiently large \(O(R)\)-ball use instead \(\mu_w(v)\le G(w,v)^2\); the squared-kernel product has total tail \(O(R^{-1})\). Repeated labels do not alter this estimate: \(\mu_w(x)=0\); \(y\) lies in the source ball and the two-mark bound there is \(O(R^{-2})\); \(\mu_w(w)=p_1(w)-p_0(w)\). Since \(p_1(w)\asymp R^{-1}\) on the Coulomb branch, the unrestricted upper has the same order as the guarded logarithmic upper.

Keeping (54) would pay the desired \(p_1(w)/(1+u)\) if its \(G(z,v)^2 G(w,v)^2\)-weighted crossing average were \(O(p_1(w))\), or if the signed subtractions achieved that bound after summation. Neither follows from the present four-point inequalities: the crossed Wick products used to bound \(-U_4\) reproduce the same marginal convolution. This calculation controls an independent marked overlap **input**, not the true disjoint-record multiplier or the source-relative term of (52), and does not establish marked decorrelation.

## Averaging the four-point subtraction at fixed shape

Let \(x,y,w\) be averaged with joint weights bounded by \(C R^{-9}\) in a fixed \(O(R)\) box, keeping the source and port gaps \(\asymp R\). Then average \(z\), conditionally on \(x,y,w\), with weights bounded by \(C_\rho R^{-3}\), enforcing gaps to both sources \(\asymp R\) and \(|z-w|\asymp\rho R\) for fixed \(\rho>0\). These weights are nonnegative; no cancellation between source geometries is used. Restrict \(v\) to a fixed \(O(R)\) guard, and let \(B_R\) be the normalized Wick deficit of a positive block test which is bounded below on the entire source and guard box. On the Coulomb branch its variance is \(O(R^5)\), so by the sign \(U_4\le0\) the sum of \(-U_4\) over the four guarded positions is \(O(R^{10}B_R)\).

The \(z\) average of \(G(z,v)^2\) is at most \(C_\rho R^{-2}\), uniformly for all guarded \(v\), by the three-dimensional squared Coulomb sum. Outside the three balls of radius \(\eta R\) around \(x,y,w\), the factor \(G(w,v)/G(x,y)\) in (54) is at most \(C/\eta\). Accordingly the guarded average overlap from those \(v\) is at most \(C_\rho B_R/(\eta R)\): the four-point sum is multiplied by the three-source density \(O(R^{-9})\) and the averaged \(z\) factor \(O(R^{-2})\). Within the three \(\eta R\)-balls, for \(\eta\) below the fixed gap constants, (A.11) instead gives \(\mu_w(v)\le C R^{-1} k(v-s)\) for the respective center \(s\in\{x,y,w\}\), including repeats by the bounds after (54). Summing radially gives \(C_\rho(\eta+R^{-1})^2/R\) after the same \(z\) average. Thus, for the guarded overlap \(\mathcal O^{\rm guard}_R\),
\[
 \mathbb E_{\rm geom}\mathcal O^{\rm guard}_R
 \le C_\rho R^{-1}\left(\frac{B_R}{\eta}+(\eta+R^{-1})^2\right).
 \tag{55}
\]
Along a vanishing-Binder branch, choosing \(\eta=\max(B_R^{1/3},R^{-1})\) eventually within the gap constants proves \(O_\rho(R^{-1}(B_R^{2/3}+R^{-2}))\). This gives \(o(R^{-1})\) on the fixed guard, whereas \(p_1(w)/(1+u)\) at fixed \(\rho\) is of order \(R^{-2}\). Formula (55) would need a quantitative Binder upper \(B_R=O(R^{-3/2})\) to force that order by this estimate alone. No such rate follows from Wick convergence along a subsequence. The unguarded far tail is not controlled by this fixed-box Binder; the old squared-kernel bound beyond \(LR\) is \(O((LR)^{-1})\). Nor does the calculation give uniformity as \(\rho\downarrow0\), or control the actual disjoint-record multiplier or source-relative cut term. The conditional normalization of those terms remains \(G_D(x,y)^2/q\).

## Staggered chronology leaves a symmetric cut term

For actual disjoint complete missed records \(S,T\), put \(U=S\cup T\) and \(\mathcal I=R_S+R_T-R_U-1\), using the original \(G_D(x,y)\) in all three denominators. The residual squared-loss contribution when \(S\) is deleted first is \(H_S=(R_S-R_U)^2-(1-R_T)^2\); define \(H_T\) in reversed order. Exactly,
\[
 \frac{H_S+H_T}{2}=\mathcal I(1-R_U),\qquad
 H_S-H_T=2(R_S-R_T)\mathcal I .
 \tag{56}
\]
Both \(H_S\) and \(H_T\) have the sign of \(\mathcal I\), since their other factors are sums of nonnegative losses. In particular, for same-record staggered indicators \(F_S,F_T\) on the two shell orders,
\[
 \frac{F_SH_S+F_TH_T}{2}
 =\frac{F_S+F_T}{2}\mathcal I(1-R_U)
   +\frac{F_S-F_T}{2}(R_S-R_T)\mathcal I .
\]
Controlling the chronological difference, even exactly, does not bound the first symmetric term. For example, retain two equal-length paths between \(x,y\), with \(S,T\) each cutting the interior of a different branch. If their common serial transmission is \(b=t_c^m\), then \(R_S=R_T=(1+b^2)/2\) and \(R_U=0\), so the chronological difference vanishes while \(\mathcal I(1-R_U)=b^2>0\). This is an algebraic check, not a lower bound for the homogeneous critical average.

An annular restriction measurable on both **complete** records can be included in the missed-record Radon–Nikodym identity. It does not, however, commute with the further step turning the one-mark miss loss into a difference of hit probabilities. In the actual exterior graph and for any event \(F\) of the rooted union component, with \(H=\{x\leftrightarrow w\}\), the restricted identity reads
\[
 E_{00}[1_{F\cap H^c}(1-R_{C_w})]
  = (Q^{xy,0}-Q^{00})(F\cap H)+(Q^{00}-Q^{xy,0})(F).
 \tag{57}
\]
The second term vanishes for \(F\) identically true, but no sign or zero cancellation has been proved for the annular shape constraint. Classical switching on a fixed graph can retain a total-union restriction; it does not erase this change in the unrestricted probability of \(F\). If a staggered exploration stops *within* a component instead, exposing edge values but not the complete record, the conditional remaining current in each color has source set equal to its original sources XOR the boundary of the already exposed odd edges in that color. Already occupied crossings can leave nonempty residual sources, so the next law cannot simply be taken as a double vacuum on the shell-deleted graph. These two issues rule out cancellation by commuting shell restriction with the unmarked difference or swapping the reveal order. They do not rule out an estimate of the actual symmetric term \(\mathcal I(1-R_U)\), and do not alter the actual \(q\) in conditional normalization.

## Reflection positivity fails after the distinct-record compensator on a seam fibre

Use a reflection-symmetric full nearest-neighbor box, free boundary, exact \(\beta_c\), and a plane bisecting bonds. Give each crossing bond its two actual current counts as shared seam variables. Conditional on those counts, the two half laws factor into two reflected copies: the seam parity prescribes the extra sources at the endpoints in each half and color. Thus before any distinct-component restriction, a conditional expectation of a product of reflected half observables is a square. This argument applies in particular to the double vacuum.

Now fix the positive-probability seam record having count 2 in one color on one crossing edge and zero elsewhere in both colors. Both halves still have vacuum sources because the count is even. For mirrored roots \(z,w\), let \(A_L,A_R\) be the indicators that each root connects inside its own half-union to its endpoint of that crossing bond. They are independent with the same probability \(p\in(0,1)\), since zero counts and prescribed even-count paths on each side are admissible. In the full union the roots belong to the same component if and only if \(A_LA_R=1\).

Condition on distinct components, as required in (40)–(46). On this seam fibre the conditional marginal is \(m=p/(1+p)\) on each side and the joint hit probability is zero. Consequently the centered reflected half test gives
\[
 E[(A_L-m)(A_R-m)\mid\text{seam record},\ C_z\ne C_w]=-m^2<0 .
 \tag{58}
\]
The same check can impose a reflected product guard before the distinct restriction: each half root's internal component reaches radius \(h\), and each far reflected source vertex is isolated in its own half. In boxes with room for the two choices, choose internal even-count paths that reach radius \(h\) while respectively reaching or avoiding the crossing endpoint; the internal guard still allows \(0<p<1\). On that guard, both full records are large and miss the sources. Thus the obstruction arises on the homogeneous critical graph and with genuine positive-probability records, not by changing couplings to a retained graph. The chosen seam record can be very rare; (58) is not an averaged lower or upper at OPE scale.

In particular, a reflection-factorization proof that conditions on the seam and then treats distinct complete components as two separately reflected observables fails at this precise step. If observables may also depend on the shared seam variables, they can localize to the displayed fibre. The countertest does not exclude positivity for a different, specifically identified annealed combination of seam states and cut weights. No such combination, nor an \(R^{-2}\) estimate for the symmetric term in (56), follows from the conditional square.
