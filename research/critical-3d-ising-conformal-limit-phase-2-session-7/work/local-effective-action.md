# A uniformly local hardening expansion for the complete sign action

Date: 2026-10-28 (America/Los_Angeles). Status: author exploration with a complete derivation below, using the stated published abstract cluster-expansion theorem. This is not an independent review, a formal certification, or a literature-novelty claim. The original conformal-limit problem remains open.

**Continuation interfaces.** [localized-response.md](localized-response.md) controls the first-order pair action through a finite-volume susceptibility and keeps the complete remainder's \(N/g^2\) cost explicit. [quartic-transfer.md](quartic-transfer.md) uses the source-derivative remainder's sign oscillations to obtain relative source and Binder comparisons in symmetric translation-invariant states. Neither result discards any generated interaction or proves critical infinite-volume stability of the sign law.

**Fifth-batch continuation.** [critical-hardening-flow.md](critical-hardening-flow.md) resolves the exact first tangent into an explicit thermal term, scalar source factor and squared Dirichlet-lattice-Laplacian score, and constructs finite-volume variance-calibrated curves without differentiating the critical surface. Concurrent session 6 [WE30–WE35 at 756b875](https://github.com/TheorySwampland/ising-model-cache/blob/756b8757d63a79329b7747cb19a0de676afe130b/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/weak-even-fk-comparison.md) pays the complete remainder through pair envelopes and gives \(O(g^{-2})\) critical matching to the entire first-order pair family. [pair-truncation-reflection.md](pair-truncation-reflection.md) shows that this pair truncation nevertheless fails bond reflection positivity at that same order; its structural properties cannot all be substituted for those of the exact soft sign law.

## 1. Result and scope

Let \(G=(V,E)\) be any finite simple graph of maximum degree \(D\ge1\), let \(0\le J_{xy}\le B\), and let \(|h_x|\le H\). Use free boundary conditions and the **positive log-weight** convention

\[
 d\mu_{g,J,h}(\phi)\propto
 \exp\left\{\sum_{xy\in E}J_{xy}\phi_x\phi_y+
 \sum_xh_x\phi_x-g\sum_x(\phi_x^2-1)^2\right\}d\phi.
 \tag{LE1}
\]

Put \(s_x=\operatorname{sign}\phi_x\), with the value at zero immaterial, and

\[
 b_x(s)=s_x\left(h_x+\sum_{y\sim x}J_{xy}s_y\right),\qquad A=H+DB.
 \tag{LE2}
\]

**Local hardening theorem.** For every fixed \(D,B,H\) and \(\kappa>0\), there are finite constants \(g_0,C\), independent of the graph, its volume, and its sign record, such that for \(g\ge g_0\) the exact sign weight is

\[
 w_g(s)=z_g^{|V|}\exp\left\{
 \sum_{xy\in E}J_{xy}s_xs_y+\sum_xh_xs_x
 +\frac1{16g}\sum_x\bigl(b_x(s)^2-3b_x(s)\bigr)
 +\sum_{S\subseteq V}\mathcal R_{g,S}(s_S;h)\right\},
 \tag{LE3}
\]

where \(z_g=\int_0^\infty e^{-g(r^2-1)^2}dr\), every support \(S\) can be chosen connected in \(G\), and

\[
 \sup_{x\in V}\sum_{S\ni x}e^{\kappa|S|}
       \|\mathcal R_{g,S}\|_\infty\le\frac C{g^2}.
 \tag{LE4}
\]

For disconnected graphs the construction operates componentwise. Isolated vertices have only the one-site term. The norm in LE4 controls the full interaction as functions of the retained signs; it is **not** a claim about the absolute sum of their Walsh coefficients. There is no small-temperature hypothesis: bounded \(B\) can include the critical Ising coupling. The small variable is the radial fluctuation about \(|\phi|=1\).

In particular the complete sign interaction differs from the original Ising interaction by \(O(g^{-1})\) in this norm. The first correction has range two; all omitted interactions are included in the \(O(g^{-2})\) remainder. This gives a local matching input, not stability of a critical scaling limit under that perturbation.

## 2. One-site estimates with uniform constants

Write \(u=r-1>-1\) and \(V(u)=u^2(u+2)^2\). For real \(|b|\le A\), define

\[
 z_g(b)=\int_{-1}^{\infty}e^{-gV(u)+bu}du,
 \qquad d\nu_{g,b}(u)=z_g(b)^{-1}e^{-gV(u)+bu}du.
 \tag{LE5}
\]

Since \(V(u)\ge u^2\) on this half-line, while \(V(u)\le9u^2\) for \(0\le u\le1\),

\[
 z_g(b)\ge g^{-1/2}e^{-(9+A)}\quad(g\ge1).
 \tag{LE6}
\]

Fix \(K=BD/2\). If \(g\ge\max(1,A^2,4K)\), then
\(A|u|\le gu^2/4+A^2/g\) and hence, for every integer \(k\ge0\),

\[
 \mathbb E_{\nu_{g,b}}[|u|^k e^{Ku^2}]
 \le C_k g^{-k/2},\qquad
 C_k=e^{10+A}2^{(k+1)/2}\Gamma((k+1)/2).
 \tag{LE7}
\]

These constants are deliberately coarse. They follow by bounding the numerator by \(e\int_{\mathbb R}|u|^ke^{-gu^2/2}du\) and using LE6.

The signed first moment is smaller than its absolute counterpart. Integration by parts, including the endpoint \(u=-1\), gives

\[
 8g\mathbb Eu+12g\mathbb Eu^2+4g\mathbb Eu^3
   =b+\frac{e^{-g-b}}{z_g(b)}.
 \tag{LE8}
\]

Consequently

\[
 |\mathbb E_{\nu_{g,b}}u|\le L/g,
 \quad
 L=\frac{A+e^{9+2A}}8+\frac32C_2+\frac12C_3.
 \tag{LE9}
\]

Here \(\sqrt g e^{-g}\le1\) and \(g\ge1\) were used. All later constants can therefore be specified in terms of \(D,B,H,\kappa\) and elementary one-dimensional integrals, without volume dependence.

### The first correction

Uniformly for \(|b|\le A\), one-dimensional Laplace expansion gives

\[
 F_g(b):=\log\frac{z_g(b)}{z_g(0)}
   =\frac{b^2-3b}{16g}+O_A(g^{-2}).
 \tag{LE10}
\]

Here is a remainder argument to specify the meaning of this expansion. Set \(t=g^{-1/2}\) and \(v=u/t\). On \(|u|\le1/2\), the integrand becomes

\[
 e^{-4v^2}\exp\{t(bv-4v^3)-t^2v^4\}.
 \tag{LE11}
\]

Taylor expansion through degree three in \(t\) has an integrated remainder bounded by \(C_A t^4\): for every intermediate parameter \(\theta t\), \(|\theta tv|\le1/2\), so the four derivatives are bounded by a fixed polynomial in \(|v|\) times \(e^{-9v^2/4+A/2}\). The integration interval is symmetric. The degree-one and degree-three coefficients are odd and integrate to zero. Replacing this interval by the real line in the degree-zero and degree-two terms costs an exponentially small tail. The original integral outside \(|u|\le1/2\) is also exponentially small, by \(V\ge u^2\) and completing the square. These bounds define a finite computable \(C_A\), uniformly on the indicated compact interval of \(b\).

Under the Gaussian density proportional to \(e^{-4v^2}\),
\(\mathbb Ev^2=1/8\), \(\mathbb Ev^4=3/64\), and \(\mathbb Ev^6=15/512\).
The coefficient of \(t^2\) in \(z_g(b)/(t\int e^{-4v^2}dv)\) is therefore

\[
 \frac12\mathbb E(bv-4v^3)^2-\mathbb Ev^4
   =\frac{b^2-3b+3}{16}.
 \tag{LE12}
\]

Dividing by its value at \(b=0\) and taking a logarithm proves LE10 with its uniform remainder. In particular, the \(-3b\) term comes from radial asymmetry and cannot be discarded by assuming \(u\) is centered.

## 3. Exact polymer representation of the radial remainder

At a fixed sign record, expand the interaction exactly:

\[
 \sum_{xy}J_{xy}s_xs_y(1+u_x)(1+u_y)
  +\sum_xh_xs_x(1+u_x)
 =H_{\rm Is}(s)+\sum_xb_x(s)u_x
  +\sum_{xy}J_{xy}s_xs_yu_xu_y.
 \tag{LE13}
\]

Factoring the one-site tilted measures gives

\[
 w_g(s)=z_g(0)^{|V|}
       e^{H_{\rm Is}(s)+\sum_xF_g(b_x(s))}\,\Xi_g(s),
 \quad
 \Xi_g(s)=\mathbb E_{\otimes_x\nu_{g,b_x(s)}}
            \prod_{xy\in E}(1+f_{xy}),
 \tag{LE14}
\]

where \(f_{xy}=e^{J_{xy}s_xs_yu_xu_y}-1\). Expanding the finite product and grouping edge sets by their connected components is exact. The resulting hard-core polymer gas has polymers \(Q\subseteq V\), \(|Q|\ge2\), compatibility \(Q\cap Q'=\varnothing\), and activities

\[
 \zeta_Q(s)=\sum_{\substack{F\subseteq E\text{ connected}\\V(F)=Q}}
       \mathbb E_{\otimes_{x\in Q}\nu_{g,b_x(s)}}\prod_{e\in F}f_e.
 \tag{LE15}
\]

A polymer activity depends on signs in the closed neighborhood \(N_G[Q]\), because the one-site tilts \(b_x\) depend on neighboring signs. Polymer compatibility, however, concerns amplitude variables in \(Q\), not these enlarged sign supports. The factorization in LE15 remains valid even when enlarged sign supports overlap.

### Absolute activity estimates

For a connected edge set \(F\) with \(m\) edges and degrees \(d_F(x)\),

\[
 \left|\prod_{xy\in F}f_{xy}\right|
 \le B^m\prod_{x\in V(F)}|u_x|^{d_F(x)}
       \exp\left\{\frac{BD}2\sum_{x\in V(F)}u_x^2\right\}.
 \tag{LE16}
\]

This follows from \(|e^v-1|\le|v|e^{|v|}\) and
\(|u_xu_y|\le(u_x^2+u_y^2)/2\). Define

\[
 M=\max\left(1,\max_{1\le k\le\max(D,3)}C_k^{1/k}\right),
 \qquad q=BM^2/g.
 \tag{LE17}
\]

Taking expectations in LE16 bounds each connected-edge contribution by \(q^m\).

For a single edge there is an additional cancellation. Independence of the tilted amplitudes, LE9, and
\(|e^v-1-v|\le v^2e^{|v|}/2\) imply

\[
 |\zeta_{\{x,y\}}|
 \le\frac{C_e}{g^2},\qquad
 C_e=BL^2+\frac{B^2}{2}C_2^2.
 \tag{LE18}
\]

The exponential moment in this estimate uses \(B/2\le K\). Thus even the smallest polymer starts at order \(g^{-2}\). For larger polymers the absolute bound \(q^m\), with \(m\ge2\), already has that order.

For a specified vertex \(x\), the number of connected \(m\)-edge sets containing it is at most \(D^{2m}\). To see this, double every edge and choose a deterministic Euler tour starting at \(x\); its length is \(2m\), its sequence determines the edge set, and there are at most \(D^{2m}\) such walks. Also \(|V(F)|\le m+1\).

For any fixed \(t>0\), put \(Q_t=D^2BM^2e^t/g\). If \(Q_t<1\), then

\[
 \sup_x\sum_{Q\ni x}e^{t|Q|}\sup_s|\zeta_Q(s)|
 \le\delta_t(g):=
       \frac{D e^{2t}C_e}{g^2}
       +e^t\frac{Q_t^2}{1-Q_t}.
 \tag{LE19}
\]

All terms are nonnegative bounds, so taking the supremum over sign records before summing is valid. In particular \(\delta_t(g)=O(g^{-2})\).

## 4. Cluster expansion and the interaction norm

Use \(t=\kappa(D+1)+1\) and increase \(g_0\) until \(Q_t\le1/2\) and \(\delta_t(g)\le1\). For the weighted activities
\(v_Q=e^{\kappa(D+1)|Q|}\sup_s|\zeta_Q(s)|\),

\[
 \sum_{Q':Q'\cap Q\ne\varnothing}v_{Q'}e^{|Q'|}
       \le |Q|\delta_t(g)\le |Q|.
 \tag{LE20}
\]

This is the abstract hard-core cluster criterion with control function \(a(Q)=|Q|\). Apply Ueltschi [U], Theorem 1, equations (3)–(4), with incompatibility factor \(-1\) for intersecting polymers and zero otherwise. That theorem permits complex activities, so the signs of the real activities cause no difficulty. Its rooted absolute bound gives an absolutely convergent connected-cluster expansion for \(\log\Xi_g\).

For clarity, one elementary consequence of the rooted bound is

\[
 \sum_{\text{clusters }\mathcal C:\,x\in U(\mathcal C)}
   |c(\mathcal C)|\prod_{Q\in\mathcal C}\sup_s|\zeta_Q(s)|
          e^{\kappa(D+1)\sum_{Q\in\mathcal C}|Q|}
 \le\delta_t(g),
 \tag{LE21}
\]

where \(U(\mathcal C)\) is the union of the amplitude supports. One obtains LE21 by marking a polymer containing \(x\) and applying the rooted theorem; multiple markings only increase the upper bound. Cluster multiplicities and factorials are the usual ones in the logarithm of a hard-core gas, as in [U].

Assign each cluster contribution to its enlarged sign support
\(S=N_G[U(\mathcal C)]\). A connected incompatibility cluster has connected \(U\), hence connected \(S\), and

\[
 |S|\le(D+1)\sum_{Q\in\mathcal C}|Q|.
 \tag{LE22}
\]

If \(x\in S\), some vertex of \(U\) lies in \(N_G[x]\). Summing LE21 over these at most \(D+1\) possibilities proves that the cluster part of the interaction has norm at most \((D+1)\delta_t(g)\).

Finally assign each one-site remainder in LE10 to \(N_G[x]\). Its norm is at most
\((D+1)e^{\kappa(D+1)}C_A/g^2\). Combining this with LE19 proves LE3–LE4. The construction is uniform over finite graphs, source records, and sign records. There is no expansion of the Ising sign partition function and no claim that the retained signs are in a high-temperature phase.

For exhausting subgraphs of an infinite bounded-degree graph with convergent local couplings and fields, the same connected-cluster expressions define a summable infinite interaction. Interior coefficients converge as the boundary recedes; clusters reaching the boundary are bounded by the weighted tails above. This observation supplies local specifications, not uniqueness of their Gibbs state.

## 5. What the first correction actually contains

For a constant coupling \(J_{xy}=\beta\), zero source gives

\[
 \frac1{16g}\sum_x(b_x^2-3b_x)
 =\text{constant}
  -\frac{3\beta}{8g}\sum_{xy\in E}s_xs_y
  +\frac{\beta^2}{8g}
      \sum_x\sum_{\{y,z\}\subset N(x)}s_ys_z.
 \tag{LE23}
\]

On the cubic lattice the last sum runs over pairs at graph distance two, with multiplicity equal to their number of common neighbors. A temperature change alone therefore does not reproduce the first complete sign action. The extra couplings are positive at this order. Nothing in the expansion determines their thermal projection at the critical Ising fixed point.

For general symmetric \(J\), the first-order source terms are

\[
 \sum_xh_x\left[\left(1-\frac3{16g}\right)s_x
          +\frac1{8g}\sum_{y\sim x}J_{xy}s_y\right]
      +\frac1{16g}\sum_xh_x^2.
 \tag{LE24}
\]

Thus source matching includes a local averaging correction and a quadratic contact term, in addition to action matching. Let \(\nu^{(1)}_{g,J}\) be the finite sign model whose log-weight is the zero-source Ising weight plus the entire zero-source correction in LE3. With

\[
 \widetilde h_y=\left(1-\frac3{16g}\right)h_y
                   +\frac1{8g}\sum_{x\sim y}J_{xy}h_x,
 \tag{LE25}
\]

the true soft-spin generating function satisfies, for real \(\|h\|_\infty\le H\),

\[
 \left|\log\mathbb E_{\mu_{g,J,0}}e^{\sum h_x\phi_x}
 -\frac1{16g}\sum_xh_x^2
 -\log\mathbb E_{\nu^{(1)}_{g,J}}e^{\sum\widetilde h_xs_x}\right|
 \le \frac{2C|V|}{g^2}.
 \tag{LE26}
\]

The proof compares the two partition functions using LE4 at \(h\) and at zero. LE26 is an estimate of real generating functions; differentiating its absolute error without a derivative or analytic bound is not justified. The finite-graph and critical-window notes provide separate moment estimates.

For slowly varying sources in the bulk of \(\mathbb Z^3\), LE25 has leading multiplier
\(1+(12\beta-3)/(16g)\), with the discrete-Laplacian part still visible in the exact formula. This is a **microscopic source-matching coefficient**. It does not identify the final critical amplitude \(c\), the anomalous exponent, or the sum of later RG corrections.

## 6. Uniform local specification, and a failed temperature sandwich

Let \(\Psi_g\) denote the complete correction to the Ising log-interaction in LE3. Equations LE3–LE4 imply

\[
 \sup_x\sum_{S\ni x}\|\Psi_{g,S}\|_\infty\le C'/g.
 \tag{LE27}
\]

Condition on every sign except \(s_x\). Half the logarithmic odds differs from
\(h_x+\sum_yJ_{xy}s_y\) by at most the left-hand side of LE27. Since \(\tanh\) is 1-Lipschitz,

\[
 \sup_{s_{V\setminus\{x\}}}
 \left|\mathbb E_{\mu_{g,J,h}}[s_x\mid s_{V\setminus\{x\}}]
       -\tanh\left(h_x+\sum_yJ_{xy}s_y\right)\right|
       \le C'/g.
 \tag{LE28}
\]

This strengthens the expectation-level \(O(g^{-1/2})\) estimate obtained directly from amplitudes in [critical-window.md](critical-window.md). It holds at every sign record and is independent of volume. With uniqueness of the limiting Ising Gibbs state, it implies unscaled local convergence in a joint thermodynamic/hardening limit at any coupling tending to that state's coupling. It provides no quantitative comparison at separations of order \(a^{-1}\).

A concrete obstruction explains why LE28 cannot simply be replaced by a zero-field temperature sandwich. Consider the four-vertex path \(y-x-z-w\), set \(h=0\), and condition on \(s_y=+1,s_z=-1\). The ordinary nearest-neighbor Ising conditional log odds at \(x\) is zero at **every** temperature. LE23 gives instead for the exact soft sign law

\[
 \log\frac{\mathbb P_g(s_x=+1\mid s_y,s_z,s_w)}
                  {\mathbb P_g(s_x=-1\mid s_y,s_z,s_w)}
      =\frac{\beta^2}{4g}s_w+O_\beta(g^{-2}).
 \tag{LE29}
\]

For fixed \(\beta>0\) and sufficiently large \(g\), either sign of the bias occurs as \(s_w\) changes. Hence pointwise ordering of all single-site kernels between two zero-field nearest-neighbor Ising kernels, obtained only by changing temperature, is impossible even on this small graph. This rules out that particular comparison mechanism; it does not rule out correlation inequalities, a more elaborate stochastic representation, or convergence of critical temperatures.

## 7. Joint windows and the remaining critical task

From LE3, the direct sign-to-Ising finite-volume log-density error is \(O(|V|/g)\). After retaining the complete first correction, the sign-to-\(\nu^{(1)}\) error is \(O(|V|/g^2)\). For a box of physical side \(L\) and mesh \(a\), these sufficient windows are respectively

\[
 g\gg(L/a)^3,
 \qquad g^2\gg(L/a)^3.
 \tag{LE30}
\]

The second window compares with the extended interaction in LE23, not with the original nearest-neighbor Ising model. It does not remove the first-order critical universality problem. Neither window controls the cost of replacing a large free box by the prescribed infinite-volume critical state.

The proof also shows exactly which perturbation a subsequent RG argument must handle: the complete local score
\(\frac1{16}\sum_x(b_x^2-3b_x)\), its source response LE24, and an interaction-norm remainder of order \(g^{-2}\). A useful next theorem would decompose this score into a controllable thermal shift and a perturbation whose source-normalization errors are summable along the actual critical flow. This note does not assume that decomposition, a differentiable critical manifold, or \(\beta_c(g)-\beta_c=O(g^{-1})\).

The existing session-2 scalar decimation results concern a different integration of the original Ising spins. They are useful context for a future matching step, but none of their estimates is used in this proof. The present amplitude elimination leaves the near-critical sign system intact, including its strong leading interaction.

## Sources and related notes

- [U] Daniel Ueltschi, *Cluster expansions and correlation functions*, Moscow Mathematical Journal 4 (2004), 511–522; [arXiv:math-ph/0304003v3](https://arxiv.org/pdf/math-ph/0304003), Theorem 1 and equations (3)–(4). This is the sole published theorem used in the local-action proof. Its criterion is verified explicitly in LE19–LE20.
- [finite-graph-hardening.md](finite-graph-hardening.md): elementary quantitative hardening, pressure and moment bounds without a cluster expansion.
- [critical-window.md](critical-window.md): volume-independent radial moments, joint local Gibbs limits, and the distinct scaling obligations.
- [source-matching.md](source-matching.md): holomorphic extension of this amplitude expansion, conditional covariance bounds, and improved physical-source windows.
- [critical-temperature.md](critical-temperature.md): qualitative critical-parameter convergence and a one-sided quantitative Wells comparison.
- [infrared-frontier.md](infrared-frontier.md): primary-source scope of the continuum critical and ultraviolet constructions.

The historical existence of strong-coupling expansions about the Ising limit is not a novelty claim here. The deliverable is the stated proof and its exact parameter/volume/source scope for this research unit.

## Sixth-batch continuation: second order and positive completion

[reflection-positive-completion.md](reflection-positive-completion.md),
RC23–RC27, gives the complete second-order action, physical mean and
covariance, with a connected-norm \(O(g^{-3})\) remainder. Its positive
\(N\)-amplitude quadrature matches the entire bounded-source action to
\(O(g^{-N})\) at each fixed \(N\), while retaining exact bond RP.
This does not by itself imply a critical-temperature error of the same
order. The separate
[reflection-positive-pair-family.md](reflection-positive-pair-family.md)
constructs an exactly RP ferromagnetic pair reference and proves
\(O(g^{-2})\) critical matching through one legitimate weak-even envelope.
