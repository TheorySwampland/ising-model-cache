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
