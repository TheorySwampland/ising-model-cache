# The signed forcing with a common Green walk

This is a test of [Astra's stopped-scale comparison, N8–N18](https://github.com/ACACIA0047/ising-model-cache/blob/53a5b50ad5299b3499fca139a1bb3eb42612c0aa/research/critical-3d-ising-ope-scale/work/stopped-scale-response.md), in the original critical law at fixed \(\rho=r/R>0\). Its nonlinear source can be eliminated from the **averaged** target up to a signed \(O(1/r)\) error. The resulting comparison is a critical Gram boundary condition, or exactly a *difference* of two cooperative block thermal derivatives. The usual positive local edge derivative does not supply its sign.

Fix one cell and its \(3r\) buffer \(\Omega\), and use Astra's \(\mu\), \(P(x,z)=F_z/\sum_{w\sim x}F_w\), and fixed far \(M_R\). In the unit-response DSS space write \(v_x\) for \(\sigma_x/F_x\), \(K_{xy}=\langle v_x,v_y\rangle\). Let \(\tau_\partial\) be first exit from \(\Omega\) **without** killing at \(y\), set \(\nu_z=\mathbb P_\mu(X_{\tau_\partial}=z)\), and write
\[
 U=\sum_x\mu_x v_x,\qquad V=\sum_z\nu_z v_z,\qquad
 D_\mu=\|U\|^2,\quad D_\nu=\|V\|^2 .
\]
If instead the walk is stopped on hitting \(y\) or exiting, let \(H_y(x)=\mathbb P_x(\tau_y<\tau_\partial)\), \(H=\sum\mu_x\mu_y H_y(x)=O(1/r)\), and let \(N\) be the original nonlinear stopped potential of N11. The strong Markov property gives
\[
 \begin{aligned}
  \mathbb E_x K_{X_{\tau_\partial},y}
   &= \mathbb E_x[K_{X_{\tau_\partial},y};\tau_\partial<\tau_y]
       +H_y(x)\mathbb E_y K_{X_{\tau_\partial},y},\\
  N&=\langle U-V,U\rangle-\mathfrak e,\\
  \mathfrak e &=\sum_{x,y}\mu_x\mu_y H_y(x)
                   [1-\mathbb E_y K_{X_{\tau_\partial},y}]
             \in [0,H] .
 \end{aligned}
\tag{1}
\]
The contact \(K_{yy}=1\) is essential for the signed range of \(\mathfrak e\). In particular,
\[
 \boxed{\quad
 2N=D_\mu-D_\nu+\|U-V\|^2-2\mathfrak e .
 \quad}
\tag{2}
\]
All quantities use the same crossed far normalization. Equations (1)–(2) can be averaged over cells, keeping \(\nu\) specific to each cell: replacing that average of squares by a square of an average would lose the identity. The output in these formulas is a one-exit marginal paired with the original near law; \(D_\nu\) is only an auxiliary squared Gram norm and is not itself the original stopped output.

The mixed contraction \(N\ge\delta(1-D_\mu)\) would follow, for example, from the signed boundary input
\[
 D_\nu\le D_\mu+\|U-V\|^2-2\delta(1-D_\mu)+o(1),
\]
which gives the contraction with additive \(o(1)\); a fixed positive margin suffices to absorb the contact for the strict inequality. Mere positivity of \(\|U-V\|^2\), or DSS Cauchy–Schwarz, does not give a fixed positive gain: no upper \(D_\nu\le D_\mu\) is paid by the Markov walk. Even that upper alone would only give \(N\ge-O(1/r)\).

## Exact thermal meaning and the missing alignment

Let \(S_\alpha=\sum_x\alpha_x\sigma_x/F_x\) for \(\alpha=\mu,\nu\), so both have crossed gain one. The signed square relation gives
\[
 2(N+\mathfrak e)
  =\operatorname{Cov}(S_\mu S_\nu,M_R^2)
    -\operatorname{Cov}(S_\mu^2,M_R^2).
\tag{3}
\]
Each term is independently the derivative of \(\mathbb E[M_R^2]\) in the indicated nonnegative finite block-pair coupling (constant diagonal pieces have zero derivative). The difference, not either derivative separately, would need a strict lower bound at the physical critical point. These block-pair perturbations are defined as derivative probes of the actual measure; they are not existing nearest-neighbor couplings.

The nearest-neighbor Dirichlet form also identifies the exact gap in an edge argument. Set \(g_x=\mathbb E_\mu[\sum_{n<\tau_\partial}{\bf1}_{X_n=x}]\), \(m_x=F_x\sum_{w\sim x}F_w\), \(q_x=g_x/m_x\) in \(\Omega\) and zero on its outside boundary. For original unordered edges \(e=\{x,z\}\) incident to \(\Omega\), with \(c_{xz}=F_xF_z\), summation by parts gives
\[
 N+\mathfrak e
   =\sum_{\{x,z\}} c_{xz}(q_x-q_z)\langle v_x-v_z,U\rangle .
\tag{4}
\]
The orientation of each edge is immaterial. Indeed the coefficient of \(v_x\) in the divergence is \(m_x q_x-\sum_z c_{xz}q_z\), which is \(\mu_x\) inside \(\Omega\), and \(-\nu_x\) on the outside boundary. The actual N14 edge derivative is \(c_{xz}\|v_x-v_z\|^2\), not the sign-sensitive projection \(\langle v_x-v_z,U\rangle\). It would control (4) by an unsigned Cauchy–Schwarz **upper** bound. A lower bound needs an original-model correlation of the projected DSS gradients with the deterministic Green gradient, or directly the boundary comparison (2)/(3). The conditional equation and local thermal derivative do not provide that alignment. This leaves the critical signed estimate open even with SQ weight and finite-set spin flux.
