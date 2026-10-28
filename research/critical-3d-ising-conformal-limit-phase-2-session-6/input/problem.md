# 研究问题

以下完整命题、精度说明与范围沿用[原题固定版本](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/d0c8131eb9f51453042d264498160cf9bb410486/research/problems/13-three-dimensional-ising-limit.md)。

Let \(\mu_{\beta_c}^{\mathrm f}\) be the infinite-volume limit of free-boundary box measures for the ferromagnetic nearest-neighbor Ising model on \(\mathbb Z^3\), with spins \(\sigma_x\in\{-1,1\}\), unit coupling, zero magnetic field, and critical inverse temperature \(\beta_c\). Prove that there exist \(\Delta_\sigma\in(1/2,1)\) and \(c>0\) such that the random tempered distributions
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
converge in law as \(a\downarrow0\), without subsequence extraction, in \(\mathcal S'(\mathbb R^3)\) to a real random distribution \(\Phi\). For every \(n\ge1\) and real Schwartz functions \(f_1,\ldots,f_n\), require convergence of \(\mathbb E\prod_i\Phi_a(f_i)\) to the corresponding finite moment of \(\Phi\). The limiting Schwinger functions must satisfy the scalar Osterwalder–Schrader reconstruction axioms, including regularity, Euclidean invariance, symmetry, reflection positivity, and clustering. Require a non-Gaussian law, meaning that \(\Phi(f)\) is not Gaussian for at least one real Schwartz function \(f\). Away from coincident points, require smooth \(n\)-point functions \(S_n\), normalized by \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\), with
\[
S_n(gx_1,\ldots,gx_n)=
\prod_{i=1}^n\Omega_g(x_i)^{-\Delta_\sigma}S_n(x_1,\ldots,x_n).
\]
This must hold for every Möbius conformal transformation \(g\) of \(\mathbb R^3\cup\{\infty\}\) and every tuple of distinct finite points for which every \(gx_i\) is finite, where \(g^*\delta=\Omega_g^2\delta\) on its finite domain.

**Precision A.** The critical Gibbs-state prescription, test-function class, full scaling limit, moment quantifiers, two-point normalization, non-Gaussian criterion, and conformal transformation domains are explicit. The Möbius-domain condition includes special conformal transformations; restricting to globally defined conformal diffeomorphisms of ordinary R³ would test only similarities. The unknown exponent and normalization constant are existential conclusions.

**Scope: candidate formalization.** A formulation for a fixed lattice model.
