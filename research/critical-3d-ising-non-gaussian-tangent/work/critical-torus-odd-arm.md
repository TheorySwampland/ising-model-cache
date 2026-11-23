# A polynomial odd arm on the critical torus

This is a critical finite-volume topology result for the **single** sourceless high-temperature parity law. It does not compare the torus to the full-space confined component in [the native-trail test (22)](native-trail-domino.md#lossless-deletion-of-edges-outside-the-occupied-record).

Let \(L\ge5\) and \(m=\lfloor L/2\rfloor\), and let \(\mathbb T_L^3\) be the nearest-neighbor cubic torus with this side length. All edges have the original three-dimensional critical coupling \(\beta_c\), and \(t=\tanh\beta_c\). Let \(\ell_{\beta_c,\mathbb T_L^3}\) be the even-parity law with weight \(t^{|\eta|}\). Write \(C_v\) for the odd component of \(v\), and measure distance by the periodic sup norm. Then
\[
 \ell_{\beta_c,\mathbb T_L^3}
  \big(C_0\text{ reaches periodic distance }m\big)\ge cL^{-6},
 \qquad
 \ell_{\beta_c,\mathbb T_L^3}
  \big(\eta\text{ has odd first-direction homology}\big)\ge cL^{-4}.
 \tag{T1}
\]
The argument works in dimension \(d\ge2\) with exponents \(3(d-1)\) and \(2(d-1)\), respectively, using the corresponding critical coupling.

## One winding cycle in critical FK

First take \(L=2m+1\). In the genuine **free** box \(B_m=[-m,m]^3\), the critical finite-set criterion of [Duminil-Copin–Tassion, (2.1) and §2.2 item 4](https://arxiv.org/html/1502.03050#S2.SS2) gives
\[
 t\sum_{\substack{u\in B_m,\ v\notin B_m\\ u\sim v}}
            G_{B_m}(0,u)\ge1.
\]
The finite-set criterion follows from the equality of their threshold \(\widetilde\beta_c\) with \(\beta_c\); strict inequality \(<1\) at criticality for a fixed finite set would persist at some larger inverse temperature. At the box, the sum is exactly the sum over the six oriented faces, counting an edge or corner once for each direction it exits. Symmetry makes each oriented-face sum at least \(1/(6t)\). Consequently there is a deterministic \(x=(m,x_2,x_3)\) on the positive first face with \(G_{B_m}(0,x)\ge cL^{-2}\). Put \(y=(-m,x_2,x_3)\). Reflection gives the same lower bound for \(G_{B_m}(0,y)\), and Griffiths' inequality for the two products \(\sigma_x\sigma_0,\sigma_0\sigma_y\) yields
\[
 G_{B_m}(x,y)\ge G_{B_m}(0,x)G_{B_m}(0,y)\ge cL^{-4}.
 \tag{T2}
\]

Identify the vertices of this box with the torus vertices, so all nonperiodic edges of \(B_m\) form a subgraph. Under torus FK (\(q=2\), \(p=1-e^{-2\beta_c}\)), the event of an open \(x\)-to-\(y\) path using **only box edges** has probability at least (T2), by FK monotonicity from the free box and the Edwards–Sokal connection identity. There is one wrapping nearest-neighbor edge \(e=\{x,y\}\) because the transverse coordinates match. The path event is measurable off \(e\); random-cluster finite energy bounds the conditional probability that \(e\) is open below by \(p/[p+2(1-p)]>0\). Thus the torus FK contains an open cycle with first-direction winding number one modulo two with probability at least \(cL^{-4}\): take a simple open \(x\)-to-\(y\) box path and close it by \(e\). No other periodic seam is used by this box path.

For \(L=2m\), use the nonperiodic fundamental box \([-m,m-1]^3\), and apply the same finite-set argument on its centered subbox \([-(m-1),m-1]^3\). This yields ports \(x=(m-1,x_2,x_3)\), \(y=(-(m-1),x_2,x_3)\) with the same \(cL^{-4}\) two-point lower bound. The actual opposite seam port is \(y'=(-m,x_2,x_3)\). In the fundamental box, GKS gives \(G(x,y')\ge G(x,y)G(y,y')\ge t\,G(x,y)\) since \(y,y'\) share a retained unit-coupling edge. Then use the seam \(xy'\) exactly as before. Thus both parities of \(L\) give the same torus statement.

## From winding to an odd arm

Conditional on FK, the sourceless parity is uniform on its even cycle space, as in [Hansen–Kjær–Klausen, Theorem 2.5](https://arxiv.org/html/2306.05130v3#S2.SS1.SSS7). One can see this directly by adding independent Bernoulli\((t)\) edges to parity: for an even \(\eta\subseteq\omega\) the joint weight is proportional to \(t^{|\omega|}(1-t)^{|E\setminus\omega|}\), and the number of compatible even subgraphs is \(2^{|\omega|-|V|+k(\omega)}\), with \(k\) the number of components. The mod-two number of used first-direction seam edges is a linear functional on the cycle space. On the FK event just proved this functional is not identically zero; toggling the open winding cycle interchanges its two equal-mass classes. Thus the parity itself has nonzero first-direction homology with probability at least \(cL^{-4}\).

Every finite even graph decomposes into cycles. If the sum of the first-direction winding parities is nonzero, some cycle has odd winding. Lifting that cycle to the cubic cover changes the first coordinate by a nonzero odd multiple of \(L\), so its projection visits all \(L\) first-coordinate residues. Its component has at least \(L\) vertices, and every one of those vertices has another vertex in the same component at periodic sup distance \(m\), by using the first-coordinate residue \(m\) away. On the winding event there are therefore at least \(L\) roots with the arm. Torus translation invariance and division by \(L^3\) give the rooted bound in (T1). The general-dimensional exponents follow from the face size \(O(L^{d-1})\) and the ratio \(L/L^d\), with exactly the same proof.

As a finite-volume consequence, an antiperiodic twist along the first seam has
\[
 Z_{\rm ap}/Z_{\rm per}
   = E_\ell (-1)^{|\eta\cap\text{first seam}|},
 \qquad
 -\log(Z_{\rm ap}/Z_{\rm per})\ge c L^{-4}.
\]
The sign identity follows by the finite high-temperature expansion with negative couplings on precisely that seam; all \(\cosh\) factors cancel. This is a polynomial lower bound for the twist free-energy difference, not its expected critical order.

## Limitation for the fixed-ratio OPE test

[Hansen–Kjær–Klausen, §6.2](https://arxiv.org/html/2306.05130v3#S6.SS2) discuss a polynomial critical torus bound and distinguish it from the considerably harder critical bulk inference. Their Theorems 1.3–1.5 use strict supercriticality for the boundary comparison and stronger \(1/r\) conclusion. The estimate here pays a polynomial **torus arm**, not a two-point bound at every prescribed far vertex. For example, summing over the torus boundary yields a polynomial connection lower bound to at least one distant vertex, which can depend on \(L\).

The torus cycle has no reason to produce a complete component confined to a specific Euclidean corner when the torus seam is cut. Likewise, a winding circuit detected by a cut sheet in a punctured free guard need not give an ambient certificate after restoring the puncture: short loops crossing that sheet near its former boundary can have the same cut parity. The quotient homology is not a stable certificate for full-space complete odd components. A winding path alone also does not imply order-\(L\) Coulomb capacity; the deterministic path certificate discussed in [annular collision](ope-current.md#path-payoff-at-mesoscopic-separation-on-the-coulomb-branch) retains a logarithmic loss. Even a hypothetical transfer of (T1) to the unconfined full-space arm would not pay confinement, capacity, or the original isolated-good-hazard threshold in (20). No such transfer, no use of a supercritical constant at \(\beta_c\), and no Binder floor are asserted.

## What cutting the seam preserves, and what it costs

Cut only the first-direction periodic seam \(E_{\rm s}\), leaving the transverse directions periodic. The cut graph \(D\) is a cylinder, and the deleted seam edges form a matching on its two end faces. For \(F=\eta\cap E_{\rm s}\), the exact conditional law of the retained parity is
\[
 \mathcal L(\eta|_D\mid F)=\ell_D^{\partial F}.
 \tag{T3}
\]
The weights factor into \(t^{|F|}\) times the same weight for each compatible interior graph, and the removed edge set fixes the residual parity boundary. Since \(E_{\rm s}\) is a matching, \(\partial F=\varnothing\) holds only for \(F=\varnothing\). In the odd first-homology sector this is impossible. Cutting a single winding cycle does retain a strand across the cylinder: successive seam crossings of a lifted traversal would have to alternate signs if every between-crossing segment stayed on the same end face, forcing zero signed winding. A retained cross-cylinder strand is, however, in a *sourced* parity law, not a complete vacuum component.

There is an area-order bound on conditioning on any specified complete cut charge, at the original critical coupling and even conditional on a specified global mod-two homology sector of positive probability:
\[
 \sup_{A}P_\ell(\partial F=A\mid\hbox{homology sector})
 \le (1+t^4)^{-cL^2}\le e^{-c' L^2}.
 \tag{T4}
\]
Pack \(cL^2\) vertex-disjoint unit plaquettes crossing the seam twice, by pairing transverse nearest neighbors on one coordinate and taking all sites of the other. Reveal all parity edges outside those plaquettes. On each feasible fibre the two local patterns differ by the full plaquette cycle. Because the squares are vertex-disjoint their conditional bits are independent. Each pattern has conditional probability at most \(1/(1+t^4)\) since the difference in occupied edge count is at most four. Each such plaquette flip changes the seam charge at its four distinct vertices. Thus the charge determines the whole bit vector on a fixed outside record. The local cycles are contractible and their flips change none of the global mod-two homology coordinates, so specifying that sector neither changes the product nor the estimate. Averaging over the outside records proves (T4), also without a homology condition.

Consequently the total variation distance between the **whole retained cylinder edge record** and free vacuum on that cylinder is at least \(1-e^{-c'L^2}\), by testing empty boundary charge. It is exactly one if the torus law is restricted to odd first homology. This is not a claim about the total variation of an inner window, nor does it preclude an event-specific comparison that is insensitive to most of the seam charge. It rules out making the *complete* cut parity source-free by conditioning at polynomial cost.

Even abundance of winding strands does not deterministically repair this loss. As a possible FK support, take disjoint straight first-direction circuits with transverse coordinates separated by \(\ell\); each circuit is a winding rail. Conditional on this support, a uniform even parity independently includes the whole of each rail with probability \(1/2\). Thus there can be many disjoint winding components, but after the seam cut the retained support is a forest of disjoint long paths, with no nonempty even subgraph. If a nonempty collection of whole cut strands is to be retained by an edge-addition sewing operation, the added parity must carry their endpoint charges. Its support contains a path between two distinct such endpoints. With \(\ell\le L/4\) their minimal cylinder distance is at least \(\ell\), so any such prescribed insertion uses at least \(\ell\) extra edges and has weight ratio at most \(t^\ell\). With \(\ell\) a positive power of \(L\) the configuration can still have a growing number of winding rails, whereas this prescribed insertion cannot pay polynomial cost without more near-endpoint geometry or entropy. This is a support-uniform obstruction, not a statement of typical critical FK geometry or of every possible surgery.

### The local sealed-cluster comparison

For an embedded box \(B_N\) not meeting a torus seam, and a vertex window \(W\subset B_N\), the standard FK boundary exploration couples arbitrary two induced boundary partitions to the same wired upper process. Explore the entire wired boundary component, revealing its incident closed edges as well. Lower boundary partitions can be coupled by the ordered conditional single-edge probabilities since the boundary-partition comparison is monotone. Once the wired exploration ends, all edges crossing from it to the untouched vertices are closed in both lower processes. Their laws on the untouched graph are then the same free FK law by domain Markov; couple them identically there. For any FK cluster meeting \(W\) in the untouched region, its uniform even subgraph is also exactly the same in the coupling, since no boundary vertices belong to that cluster. This gives an upper comparison on inner parity total variation, also for the torus versus homogeneous full space after conditioning on their outer FK records:
\[
 \big\|\ell_{\rm torus}|_{E(W)}-\ell_{\mathbb Z^3}|_{E(W)}
       \big\|_{\rm TV}
 \le \phi^{\rm w}_{B_N}(W\leftrightarrow\partial B_N).
 \tag{T5}
\]
It gives fixed-window convergence as the guard grows at criticality, using the vanishing wired one-arm probability, but no sufficient error relative to (T1). Indeed for \(0\in W\) the right side itself is at least \(cN^{-2}\) by the critical Simon–Lieb face-sum lower bound and the free-to-wired comparison. For an embeddable guard \(N=O(L)\), this *upper comparison quantity* is much larger than the proved \(L^{-6}\) witness. This is not a lower bound on the true inner total variation. More pointedly, any rooted certificate **from the winding components used to prove (T1)** has an FK path out of every guard of radius \(N<L/2\) around that root. Even if one observes a shorter segment of that odd arm, the proof of its probability lives on the bad region of the sealed-cluster coupling. No local FK arm estimate of this form provides the missing homogeneous corner-confined record, and no critical replacement for the supercritical boundary comparison was obtained here.
