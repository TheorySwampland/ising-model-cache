# Magnetization from counts of tile-annulus crossings

Fix the critical infinite-volume free Ising/FK coupling and the smooth-window standardization \(b_R=V(1/R)^{-1/2}\), at all real \(R\to\infty\). Each global FK cluster \(C\) carries its original independent sign. Squared-mass-biased cluster marks and two-endpoint IIC independence in the original Ising model were already established in [IM, §§2–3](https://github.com/TheorySwampland/ising-model-cache/blob/4420b49c6f7c14967434b02254c5b3f5a324e0a8/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/cluster-iic-scalar-identification.md). Here an inverse component-size mark eliminates all internal component volumes. Its mean varies with position inside a tile, a term paid below.

## Boundary observation

Tile the lattice by \(B=mz+\{0,\ldots,m-1\}^3\), \(z\in\mathbb Z^3\). Write \(u_B=mz\). The boundary consists of sites in \(B\) with a neighbor outside. Let \(A_B\) be the concentric tile core obtained by removing the \(\lfloor m/4\rfloor\) outermost layers on each side. Keep the joint partition of \(\partial A_B\cup\partial B\) under connectivity by open edges internal to \(B\), and the states of the edges between tiles. Place one token at \(u_B\) for each partition block hitting **both** surfaces. Such a component traverses the tile annulus of thickness \(\lfloor m/4\rfloor\). Joining **all** blocks across open intertile edges, including blocks carrying no token, groups the tokens exactly by global FK cluster. This follows by decomposing any finite path between boundary sites into internal pieces and intertile edges, in either direction.

For a real Schwartz probe \(f\), define
\[
 S_C(f)=\sum_{x\in C}f(x/R),\qquad T_C(f)=\sum_B f(u_B/R)N_C(B),
\]
where \(N_C(B)\) counts two-surface crossing blocks in \(B\) belonging to \(C\). These are full-lattice records, including paths leaving the support of the probe. Global clusters confined strictly inside tile interiors carry zero tokens.

For \(x\in B\), let \(K_B(x)\) be its internal component and \(s=x-u_B\) its offset. Define
\[
 h_x=\frac{\mathbf1_{\{K_B(x)\cap\partial B\ne\varnothing,\ K_B(x)\cap\partial A_B\ne\varnothing\}}}{|K_B(x)|},
 \qquad p_{m,s}=\mathbb E_{\rm IIC}^{\,x}h_x,\qquad
 p_m=m^{-3}\sum_s p_{m,s}.
\]
The IIC in this formula is rooted at \(x\). Under it the root has an infinite open path, whose initial segment in \(B\) reaches the boundary. For \(x\in A_B\) it also crosses \(\partial A_B\) before reaching \(\partial B\), so \(p_{m,s}\ge m^{-3}\) on this fixed positive fraction of offsets. At any offset a counted component has at least \(1+\lfloor m/4\rfloor\) sites, since it meets both surfaces. Hence \(c m^{-3}\le p_m\le C/m\).

Set \(L(R)=\log\log\log(\exp(\exp(e))+R)\) and
\(m(R)=\max(1,\lfloor L(R)^{1/4}\rfloor)\). At this side length,
\[
 \boxed{b_R^2\mathbb E\sum_C |p_m^{-1}T_C(f)-S_C(f)|^2\longrightarrow0.} \tag{1}
\]
The assertion also holds at each fixed \(m\). It applies simultaneously to finite lists of probes and to radii \(\lambda R\) in a fixed positive compact ratio interval, using the same tiling of side \(m(R)\). This last uniformity refers to the bounds on the errors for individual radii and their finite lists.

## Endpoint estimate

Write \(G(y-x)=\mathbb P(x\leftrightarrow y)\). Conditional on \(x\leftrightarrow y\), the two local FK windows approach independent translated rooted FK IIC laws for each fixed window radius. [Panis, Theorems 1.1, 2.5 and Proposition 2.6](https://arxiv.org/html/2406.15243v2) supply the inputs in dimension three. Proposition 2.6 realizes connection-conditioned FK by the current with sources \(x,y\) and independent Bernoulli sprinkling. This coupling holds on finite free graphs and in its infinite-volume version, with the same source positions. In Theorem 2.5(2.8) put the first window in the inner cube centered at \(x\) and the entire window at \(y\) outside the large concentric cube. The exterior event can observe the window around \(y\). Current decorrelation then passes through independent sprinkling in these disjoint windows. The FK marginal at each end has the rooted IIC limit by Theorem 1.1, translation and exchange of endpoints. This proof fixes the radius before sending the distance to infinity, uniformly in direction.

For growing radii use the original Ising endpoint of [whole cluster-environment transport, CET2](https://github.com/TheorySwampland/ising-model-cache/blob/4420b49c6f7c14967434b02254c5b3f5a324e0a8/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/cluster-environment-transport.md). For separation at least \(D\) and \(m+2\le c(\log D)^{1/4}\), the total variation distance between the joint local law and product IIC is at most
\[
 \epsilon_m(D)=\min\{1,e^{C(m+1)^3}(\log\log D)^{-1/4}\}
\]
at sufficiently large \(D\). The local marks at the ends may differ with their offsets. The argument below also works from the qualitative published input at fixed \(m\), and then at a sufficiently slowly diverging \(m\) by diagonalization.

## Proof

Let \(F_x=f(u_{B(x)}/R)\). For \(m/R\le1\), the quantities \(|F_x|\) and \((R/m)|F_x-f(x/R)|\) have fixed rapidly decreasing envelopes in \(x/R\). The second bound follows by the mean-value theorem. Write \(n=\lfloor R\rfloor\) and \(\chi_n=\sum_{|z|_\infty\le n}G(z)\). Window positivity, a covering by translates of cubes of side \(n\), and [BC5–6](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/block-mechanism.md) give \(V(1/R)\ge cR^3\chi_n\) and \(b_R^2\sum_{xy}|F_xF_y|G(y-x)\le C_f\). For the sum restricted to \(|y-x|_\infty\le d\), translation Cauchy–Schwarz yields \(C_f\chi_{\lceil d\rceil}/\chi_n\le C_f(1+d)^2/\chi_n\) by the infrared upper bound. The same comparisons hold for the envelopes just used. The native lower bound \(\chi_n\ge c n^{4/3}\) suffices here.

Put \(k_x=h_x-p_{m,s(x)}\). Expand the centered mark's squared cluster error as
\[
 b_R^2\mathbb E\sum_C\left|\sum_{x\in C}F_x k_x\right|^2
 = b_R^2\sum_{xy}F_xF_yG(y-x)\mathbb E[k_x k_y\mid x\leftrightarrow y].
\]
The conditional factor has absolute value at most one, and at most \(2\epsilon_m(D)\) for \(|y-x|_\infty\ge D\) since the product-IIC expectation vanishes. The sum costs \(C_f[(1+D)^2/\chi_n+\epsilon_m(D)]\), including the repeated-site case.

The second error has deterministic periodic coefficients \(q_x=p_{m,s(x)}-p_m\), with \(|q_x|\le1\) and \(\sum_{x\in B}q_x=0\). In its quadratic form \(b_R^2\sum_{xy}F_xF_y q_xq_yG(y-x)\), fix \(y\) and group \(x\) by tile. Tiles at distance at most \(D\) from \(y\) only involve pairs at distance at most \(D+2m\) in the supremum norm. In every other tile \(F_x\) is constant, so one may subtract \(G(y-u_B)\) in the sum over \(x\). The [relative bound for translating one endpoint](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/adaptive-spectral-regularity.md) gives
\[
 |G(y-x)-G(y-u_B)|\le C_\kappa mD^{-\kappa}G(y-x)
\]
for \(0<\kappa<1/3\), \(D\gg m\), \(mD^{-\kappa}\le1\). Hence the periodic contribution costs \(C_f[(1+D+2m)^2/\chi_n+mD^{-\kappa}]\).

On each internal component hitting both boundaries, \(\sum_{x\in K}h_x=1\), giving \(T_C(f)=\sum_{x\in C}F_xh_x\). Replacing \(\sum_{x\in C}F_x\) by \(S_C(f)\) has squared normalized cluster error \(O_f(m^2/R^2)\) by the envelope bound. By squared triangle inequality and \(p_m^{-2}\le C m^6\), the left side of (1) is at most
\[
 C_f\left\{ \frac{m^2}{R^2}
 +m^6\left[\frac{(1+D+2m)^2}{\chi_n}+\epsilon_m(D)+mD^{-\kappa}\right]\right\}. \tag{2}
\]
Take \(D=\lfloor R^{1/4}\rfloor\). Since \(m^3=o(L(R))\), \(m^6\epsilon_m(D)\to0\). The remaining terms have polynomial margins. The same estimates apply to \(\lambda R\), uniformly on the stated compact ratio interval.

## Consequence for scale selection

Averaging the independent cluster signs turns (1) into squared same-scale field error. In particular, with \(\varepsilon_C\) the actual sign of \(C\),
\[
 \frac{\sqrt{\mathbb E(\sum_C\varepsilon_C T_C(\psi))^2}}
      {p_m\sqrt{V(1/R)}}\longrightarrow1 .
\]
One can thus standardize the token field by its own smooth-window standard deviation. Every fixed joint characteristic function, including at two observation scales, then differs from the original by \(o(1)\). The full conditional covariance matrix, including its off-diagonal scale entries, differs by \(o(1)\) in \(L^1\) by (1) and Cauchy–Schwarz. The result gives (1) on all real meshes with the same test-independent schedule.

It suffices to select the law of normalized colored counts of tile-annulus crossings for a determining family of probes, for example along the two grids of the foundation theorem. Each tile has at most \(O(m^2)\) boundary blocks. The remaining problem concerns the joint evolution of the actual wiring partitions across tiles, including exterior reconnections, between observation scales.
