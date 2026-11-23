# A cycle-space lower bound for the vacuum response

This attempts the actual lower response in [SP17](native-sparse-compensator.md), using FK and the affine cycle space of a sourced parity configuration. It proves a lower bound by the length of cycle support destroyed by deletion, and evaluates that bound exactly on a homogeneous cactus graph. The calculation also gives a strict obstruction to two proposed shortcuts: counting entire vacuum components that touch the native set, and identifying all native nonbridge mass in a source-conditioned FK graph with response of an independent vacuum graph.

The resulting estimate does not prove SP17 for the full cubic lattice. The cactus calculation below is a genuine sourced-law counterexample to a graph-uniform sparse-set compensation lemma; its source weight is exponentially smaller than the actual critical SQ source weight. It therefore diagnoses exactly a comparison that cannot be inserted in the full-lattice proof.

## The lower bound counts destroyed cycle support

First fix a finite graph \(H\), with common high-temperature edge parameter \(t=\tanh\beta\in(0,1)\). Its free FK parameter is
\[
 p={2t\over1+t},\qquad q=2.
\]
For an FK support \(\omega\), let \(c(\omega)\) count its open edges lying on a cycle, equivalently its open nonbridges. Conditional on \(\omega\), sample a uniform element of its binary cycle space. The resulting even graph \(\eta\) has weight proportional to \(t^{|\eta|}\).

For clarity, this coupling follows by direct counting. The cycle space has \(2^{|\omega|-|V|+k(\omega)}\) elements. Dividing the free FK weight by this number leaves a joint weight proportional to
\[
 (p/2)^{|\omega|}(1-p)^{|E|-|\omega|}
       \mathbf1_{\{\eta\subseteq\omega,\ \partial\eta=\varnothing\}}.
\]
Summing over \(\omega\supseteq\eta\) gives the ratio \(p/(2-p)=t\) for each occupied parity edge. A nonzero coordinate functional on a binary vector space is one with probability \(1/2\); the functional of an edge is nonzero precisely when that edge is an open nonbridge. Hence
\[
 E_{H,t}^{\rm ev}|\eta|={1\over2}E_{\phi_{H,t}}c(\omega).
 \tag{RC1}
\]

For a deterministic vertex set \(T\), put
\[
 L_T(\omega)=c(\omega)-c(\omega\setminus T)\ge0.
\]
This counts all open cycle edges that cease to lie on any cycle when \(T\) and its incident edges are removed, including removed edges themselves. It does not count an exterior edge whose original cycle touches \(T\) if that edge still lies on a different exterior cycle.

The restriction of free FK on \(H\) to \(H\setminus T\) stochastically dominates free FK on \(H\setminus T\). Indeed, conditioning on the deleted part leaves an FK law with an induced boundary wiring, and every such wiring dominates the free law for \(q\ge1\). The function \(c\) increases when edges are added. Applying RC1 before and after deletion gives the exact decomposition
\[
\begin{aligned}
 D_t^H(T)
 &:={E}_{H,t}^{\rm ev}|\eta|
                   -{E}_{H\setminus T,t}^{\rm ev}|\eta|\\
 &=\tfrac12E_{\phi_{H,t}}L_T(\omega)\\
 &\quad+\tfrac12\left[
     E_{\phi_{H,t}}c(\omega\setminus T)
             -E_{\phi_{H\setminus T,t}}c(\omega)\right]\\
 &\ge\boxed{\ \tfrac12E_{\phi_{H,t}}L_T(\omega)\ }.
\end{aligned}
 \tag{RC2}
\]
The second line in brackets is nonnegative. This is a lower response comparison with the correct sign; no monotone coupling of the parity edge sets is asserted.

At each strictly subcritical \(t_s=e^{-s}t_c\), the left side has the legitimate infinite-volume meaning proved in [TS9–TS12](native-thermal-score.md). For every finite family of tested edges, cycle and connection events on the right can first be localized and then passed by free exhaustion. The lost-cycle indicator need not increase when edges are added; its convergence here follows instead by localization in the finite subcritical FK clusters. After this fixed-family passage, increasing the family and using monotone convergence gives RC2 in the full lattice. Consequently, under the exact base law \(\widehat Q_{v_R}\) of SP14,
\[
 E_{\widehat Q_{v_R}}[\mathbf1_{A_R^*}D_s^{\mathbb Z^3}(T)]
 \ge\tfrac12
 E_{\widehat Q_{v_R}\otimes\phi_s}
            [\mathbf1_{A_R^*}L_T(\omega)] .
 \tag{RC3}
\]
The two factors on the right are independent after the original record is sampled; the native prior, event, and temperature \(v_R\) remain unchanged. Integrating RC3 over the specified \([\tau_R,u_R]\) is valid by Tonelli. The resulting right side is a usable lower estimate whenever actual destroyed-cycle events are supplied.

For example, suppose \(\gamma_i\) are deterministic edge-disjoint cycles and \(F_i\) are events on which every edge of \(\gamma_i\) belongs to the lost cycle support. Then, without any independence assumption on \(F_i\),
\[
 D_t^H(T)\ge\tfrac12\sum_i|\gamma_i|\phi_{H,t}(F_i).
 \tag{RC4}
\]
The disjointness is of counted edges, so the whole cycle length can be accumulated without double counting. Mere intersection of an open cycle with \(T\) is not enough to certify \(F_i\) on a general graph: alternative exterior cycles must also be excluded.

## Why complete vacuum-component contact is not a lower certificate

Let \(U_T\) be the union of \(T\) and all vertices of vacuum odd components meeting \(T\). Let \(m_T\) count occupied odd edges in those components. Revealing these complete components leaves exactly the vacuum law on \(H\setminus U_T\). Thus
\[
 D_t^H(T)
 =E_{H,t}^{\rm ev}m_T
   -E_{H,t}^{\rm ev}\!left[
          D_t^{H\setminus T}(U_T\setminus T)\right]
 \le E_{H,t}^{\rm ev}m_T.
 \tag{RC5}
\]
The subtracted term is nonnegative by the vacuum domain comparison. This is the aggregate version of the deletion remainder in [odd-component-thermal.md, (26)](odd-component-thermal.md); it is not a new claim that the contact law is monotone.

The subtraction is strict even for two elementary squares sharing one vertex. Let \(T\) be a vertex on the first square other than the shared vertex, and put \(a=t^4/(1+t^4)\). The two parity cycle bits are independent Bernoulli variables with parameter \(a\). Deleting \(T\) breaks the first square but leaves the second, so
\[
 D_t^H(T)=4a.
\]
The odd component meeting \(T\) contains the first square when its bit is one and additionally contains the second square when both bits are one. Therefore
\[
 E m_T=4a+4a^2,
 \qquad E D_t^{H\setminus T}(U_T\setminus T)=4a^2>0.
 \tag{RC6}
\]
Both squares are homogeneous nearest-neighbor subgraphs of \(\mathbb Z^3\). Thus even this local contact cannot be credited at full length without its exterior deletion subtraction. RC2 avoids that error by counting loss of cycle support, not the length of the touched parity component.

## What the source affine space pays, and what it does not

At the same parameter \(t\), the joint coupling of a sourced parity graph with \(\partial\eta=\{a,c\}\) has FK marginal \(\phi_{H,t}(\cdot\mid a\leftrightarrow c)\). Given its support \(\omega\), the parity graph is uniform on the affine space with that boundary. The same counting argument as for RC1 proves this statement, including its source normalizer.

Let \(b_{ac}(\omega)\) count open bridges separating \(a\) from \(c\). In the affine space, these bridges are always occupied, all other bridges are vacant, and every open nonbridge has occupation probability \(1/2\). If \(S\) is the native source component and \(M\) its odd-edge mass, revealing it leaves a uniform even graph on \(\omega\setminus S\). It follows exactly, for each fixed \(\omega\), that
\[
 E[M\mid\omega]
   =b_{ac}(\omega)
       +\tfrac12E[L_S(\omega)\mid\omega].
 \tag{RC7}
\]
This identity gives full length credit to the nonbridge part of the native mass, but its FK graph is conditioned to connect the physical source marks. It is not the independent vacuum graph in RC3.

One can quantify the distinction after unrestricted same-temperature averaging. Conditional on a complete sourced parity record, the unobserved parity on \(H\setminus S\) is its vacuum law. The FK coupling adds each absent parity edge independently with probability \(t\); hence the FK restriction to \(H\setminus S\), conditional on that record, is exactly free FK on that graph. Combining this fact, RC1, and RC7 gives
\[
\begin{aligned}
 E_{Q_t^{ac}}[M-D_t^H(S)]
 ={}&E_{\phi_{H,t}(\cdot\mid a\leftrightarrow c)}b_{ac}(\omega)\\
 &+\tfrac12\left[
 E_{\phi_{H,t}(\cdot\mid a\leftrightarrow c)}c(\omega)
                          -E_{\phi_{H,t}}c(\omega)\right].
\end{aligned}
 \tag{RC8}
\]
Both terms on the right are nonnegative. For the second, use FK positive association: connectivity and \(c(\omega)\) are increasing. It is therefore not valid to substitute the source-conditioned cycle support from RC7 for vacuum response and omit the bridge term or the source-induced increase of cycle support.

RC8 is an unrestricted, matching-temperature identity. The record event \(A_R^*\) in SP14 and its distinct temperatures are not silently inserted into it. Their insertion requires an additional estimate; the next exactly solvable example keeps the temperature distinction explicitly.

The law discrepancy in RC7 can be arbitrarily large even after all source bridges have been charged. Take a homogeneous simple cycle with \(2m\) edges and antipodal source marks. Put \(y=t^m\). There are exactly two source parity records, the two arcs, each of length \(m\); thus \(M=m\). Deleting either native set breaks the vacuum cycle, whose occupation probability is \(y^2/(1+y^2)\). Therefore
\[
 D_t^H(S)={2m y^2\over1+y^2}.
 \tag{RC8a}
\]
Given either source parity arc, the FK coupling adds the \(m\) missing edges independently with probability \(t\). Its source-conditioned FK graph is the full cycle with probability \(y\). Only that event contributes cycle support, and deletion of \(S\) destroys all of it. Hence
\[
 \tfrac12E_{\rm source\ joint}L_S(\omega)=m y,
 \qquad E_{\phi(\cdot\mid a\leftrightarrow c)}b_{ac}=m(1-y).
 \tag{RC8b}
\]
The ratio between the source-conditioned cycle credit in RC8b and the true response in RC8a is \((1+y^2)/(2y)\), which diverges as \(m\to\infty\) at fixed \(t<1\). The nonnegative cycle-bias term in RC8 is exactly
\[
 m\left[y-{2y^2\over1+y^2}\right]
      ={m y(1-y)^2\over1+y^2}>0.
 \tag{RC8c}
\]
Thus subtracting the entire source-bridge cost still does not justify substituting the correlated source-conditioned FK cycle count for independent vacuum response. This example is a nearest-neighbor lattice cycle at a common coupling; it requires no numerical approximation or change in an edge weight.

## An exact length-weighted estimate and a sparse-law obstruction

Consider a finite cactus graph: distinct simple cycles have disjoint edges and share at most one articulation vertex. Its even polynomial factorizes as
\[
 Z_H^{\rm ev}(t)=\prod_{\gamma}(1+t^{|\gamma|}).
\]
Deleting \(T\) breaks precisely the cycles whose vertex set meets \(T\). Therefore the full response is
\[
 \boxed{\quad
 D_s^H(T)=\sum_{\gamma:\gamma\cap T\ne\varnothing}
       |\gamma|\,{t_s^{|\gamma|}\over1+t_s^{|\gamma|}}.
 \quad}
 \tag{RC9}
\]
This is an exact application of the length count in RC4. In FK, a cactus cycle contributes cycle support only when the entire cycle is open; that probability is \(2t_s^{|\gamma|}/(1+t_s^{|\gamma|})\), as also follows from RC1. There are no alternative exterior cycles to preserve a counted edge. Thus RC2 is an equality here. Tree attachments make no contribution.

Now take a bridge path \(B\) of \(m\) edges from \(a\) to \(c\), with \(k\le m/4\) pendant squares attached at distinct path vertices. A pendant square shares only its attachment vertex with the rest of the graph. Every present edge has the actual parameter \(t_v=e^{-v}t_c\). In the original sourced parity law the path is forced, and the square bits are independent Bernoulli variables with
\[
 a_v={t_v^4\over1+t_v^4}.
\]
If these bits are \(B_1,\ldots,B_k\), its actual complete native record satisfies
\[
 M=m+4\sum_iB_i,\qquad
 N=m+1+3\sum_iB_i\le \tfrac74m+1.
 \tag{RC10}
\]
Every square meets the native set at its attachment vertex, including a square whose parity bit is zero. RC9 consequently gives the deterministic response
\[
 D_s^H(S)=4k a_s,\qquad
 a_s={t_s^4\over1+t_s^4},
 \tag{RC11}
\]
for every record. At matching temperature \(s=v\),
\[
 E_{Q_v^{ac}}D_v^H(S)=4ka_v=E_{Q_v^{ac}}M-m.
 \tag{RC12}
\]
Thus all native mass from the attached vacuum loops is compensated exactly after averaging; the genuine source-path mass is not compensated.

In the decomposition RC8, this cactus has exactly \(m\) separating bridges on the source-connection event. The FK cycle variables are independent of that event, so the cycle-bias term is zero. Thus RC12 tests the bridge part of the decomposition, while RC8a–RC8c independently test its cycle-bias part.

More strongly, keep the exact SP14 temperature order \(0<v<\tau<u\). Since \(a_s\le a_v<1/2\) for \(s\ge v\), every record satisfies
\[
 \boxed{\quad
 uM-\int_\tau^uD_s^H(S)\,ds
 \ge um-4k(u-\tau)a_v
 \ge(1-a_v)um\ge\tfrac12um.
 \quad}
 \tag{RC13}
\]
This is a pointwise estimate, so it survives every subsequent record restriction. The unmatched score is not an artifact of replacing a conditional mass by its mean.

The example can be embedded as a homogeneous nearest-neighbor subgraph in a box of diameter \(O(R)\), with \(m\asymp R^{3/2}\), while all its possible native records have vanishing local density at every growing radius. One explicit bridge path is a serpentine collection of parallel line segments of length \(\asymp R\), spaced \(\asymp\sqrt R\) apart, joined at alternating ends. There are \(\asymp\sqrt R\) such segments. Attach squares at separated vertices, using the transverse direction, and retain only the designated path and square edges in \(H\). A radius-\(r\) cube contains at most
\[
 C\left(r+{r^2\over\sqrt R}\right)
\]
vertices of this graph; the estimate also covers the connectors at the ends. Dividing by \((2r+1)^3\) tends uniformly to zero for all \(r\ge\ell_R\to\infty\). In particular these records pass the density test defining \(T\) in SP14, with \(T=S\), for either the original polylogarithmic cutoff or any slower growing cutoff with the stated vanishing density threshold dominated by this bound.

These sparse cactus records also pass the stronger original-law pair-mass
check OD6 in [native-one-sided-deletion.md](native-one-sided-deletion.md).
Indeed for \(1\le r\le cR\), their displayed count is at most
\(C_c r^{3/2}\), while the OD6 threshold is
\(q_R\log R(1+j)^2r^{3/2}\). Thus no vertex is deleted for large \(R\).
This is a test of an attempted graph-uniform response theorem even after
the new pruning; the cactus still lacks the full-space critical source weight.

Choose \(m\asymp b_0/(2h_R)\), with the numerical prefactor adjusted downward if necessary. Then every native record has \(N\le b_0/h_R\), its support lies inside the guard, and its full lattice boundary is proportional to \(N\). At \(u=Lh_R\log R\), RC13 is at least \(c_{L,b_0}\log R\) under its actual sourced law. Sparsity, fixed couplings, complete source-component sampling, and exact loop renewal therefore do not by themselves imply a bounded SP14-type score uniformly over nearest-neighbor subgraphs.

The physical distinction from SP17 on the full cubic lattice is explicit. The pendant cycles cancel out of the source correlation on this graph:
\[
 G_{H,t_v}(a,c)=t_v^m.
 \tag{RC14}
\]
This is exponentially small in \(R^{3/2}\), whereas the original critical SQ sector has \(G_c(a,c)\asymp h_R\asymp R^{-3/2}\). The example is not a counterexample to SP17 for the actual full-space source law. It rules out transferring a response lemma uniformly into such deleted backgrounds without paying the original source denominator or an equivalent geometric restriction.

## What the lower comparison establishes

RC2–RC4 give a genuine lower response from independently sampled vacuum FK cycle support, with length weights and an explicit rule preventing double counting. RC9 evaluates it exactly on a multi-cycle graph. RC12 shows that actual attached-loop mass can cancel exactly, while RC13 proves that source transport cost remains even for sparse native records with the correct temperature ordering. RC6 and RC8 identify two incorrect stronger lower comparisons and their strictly positive missing terms.

For the full-space SP17 problem, none of these calculations gives the needed probability or total length of cycle support destroyed by the actual sparse retained set. In particular RC7 cannot supply it from the native affine space: its FK law is source-conditioned, and RC8 displays the bridge and cycle-bias costs of that substitution. No bound on the required signed moment, no target-mass upgrade, and no constant collision floor is claimed.
