# Near-white meshes lose their largest FK marks, conditionally on all bonds

Fix the original critical nearest-neighbor free FK–Ising measure on $\mathbb Z^3$. Use $R=1/a$, the fixed $\psi$-variance normalizer $b_R$, and the position-space heat slope $h=h_R$ in [the original-mesh white endpoint estimate](white-endpoint.md). Let $w$ be a fixed bounded compactly supported nonnegative envelope. It may equal $\psi$, or dominate any one fixed finite family of compact smooth tests. Write $u_C=b_R\sum_{x\in C}w(x/R)$, $Q_w=\sum_C u_C^2$ and $Y=\max_C u_C$. Constants may depend on $w,\psi$. All estimates below are for large real $R$ and $0<h\le1/2$, including any hypothetical sequence tending to zero.

## Largest marks in the original geometry

The spatial heat slope controls the largest mark and the probability of any fixed macroscopic mark:
$$
 \mathbb E Y^2\le C h^{3/5}\log(e/h)^{2/5},\qquad
 \mathbb P(Y\ge\eta)\le C_{w,\eta}h\log(e/h)^{2/3}\quad(\eta>0).     \tag{1}
$$
In particular the $W_2$ distance from the vector of the largest $K$ nonnegative marks to zero, for fixed $K$, is at most $C\sqrt K\, h^{3/10}\log(e/h)^{1/5}$; the same bound applies to the distance between two such rank vectors via zero by adding the two mesh bounds. The vector norm is Euclidean. A common dominating envelope controls the marks of signed probes on any choice of $K$ clusters. The same rank bounds hold uniformly in every finite free box (and any finite free induced graph) with the original $b_R$: both covariance estimates below are upper bounds, and free-domain monotonicity gives $G_D(x,y)\le G(x-y)$. The positive-source Wick bounds hold on that domain as well. Thus (1) directly controls the finite-box laws $P_{R,L}^K$ in [the original cross-mesh estimate](ranked-window.md), independently of $L$.

To prove (1), fix $0<\ell<1$ and let $T_\ell$ be the sum of the $b_R^2w(x/R)w(y/R)$ weights of all same-cluster ordered pairs with $|x-y|>\ell R$. Choose $D$ larger than the diameter of the support of $w$. For each displacement $z=y-x$, there are at most $C_w R^3$ contributing positions, and on $\ell R<|z|\le DR$ one has $1\le e^{D^2}|z/R|^2 e^{-|z/R|^2}/\ell^2$. The FK connection probability is $G(z)$. Thus
$$
 \mathbb E T_\ell\le C_w b_R^2 R^3 H_R h/\ell^2\le C'_w h/\ell^2,    \tag{2}
$$
where $H_R=\sum_zG(z)e^{-|z/R|^2}$ and $b_R^2R^3H_R\asymp1$.

Cover the support of $w$ by a grid of $O_w(\ell^{-3})$ cubes of side $\ell$, expanding each by a fixed factor so the ball of radius $\ell$ about any support point belongs to one expanded cube $B$. Put $u_C(B)=m_C(w\mathbf1_B)$, $Q_B=\sum_Cu_C(B)^2$, $v_B=\mathbb E Q_B$. The elementary spatial covariance bound is $v_B\le C_w(\ell+R^{-1})^3=:v_0$: at most $C(\ell R+1)^3$ first sites contribute, and the sum of the covariances from each first site to contributing partners is at most $e^{D^2}H_R$. For the colored block variable $Z_B=X_R(w\mathbf1_B)$, $Q_B=\mathbb E[Z_B^2\mid\omega]$. Positive-source Wick domination gives $\mathbb E Z_B^{2m}\le (2m-1)!!v_B^m$, so Jensen gives $\mathbb E\exp[Q_B/(4v_0)]\le\sqrt{2}$. Summing the exponential tails over this grid gives
$$
 \mathbb E\max_B Q_B\le C v_0\log(e/\ell).
$$
For one FK cluster, the weighted mass of its close pairs is at most $u_C\max_B u_C(B)$, and its far pairs are included in $T_\ell$. Hence $u_C^2\le u_C\sqrt{\max_B Q_B}+T_\ell$, which gives $Y^2\le\max_B Q_B+2T_\ell$ by Young's inequality. Together with (2) this proves
$$
 \mathbb E Y^2\le C\big[(\ell+R^{-1})^3\log(e/\ell)+h/\ell^2\big].
$$
Take $\ell=(h/\log(e/h))^{1/5}$. The original-mesh bound $h\ge cR^{-2/5}$ ensures $R^{-1}\le C\ell$, giving the first inequality in (1).

For the probability bound, $Y\ge\eta$ implies $\max_BQ_B\ge\eta^2/2$ or $T_\ell\ge\eta^2/4$. The two probabilities are at most $C\ell^{-3}\exp[-c\eta^2/(\ell+R^{-1})^3]$ and $C h/(\eta^2\ell^2)$. At small $h$ take $\ell^3=c'\eta^2/\log(e/h)$ with $c'$ small enough for the first term to cost $O_\eta(h)$; the same native floor absorbs $R^{-1}$. Increasing the constant on the remaining bounded range of $h$ proves (1).

## Conditional characteristic functions

For each fixed compact smooth real $f$, write $v_C=m_C(f)$ and $\Phi_\omega(t,f)=\prod_C\cos(t v_C)$. This is the actual characteristic function after fixing every bond of the infinite FK realization. For fixed $t$,
$$
 \mathbb E_\omega\left|
 \Phi_\omega(t,f)-
 \exp\!\left[-\frac{t^2}{2}\frac{\|f\|_2^2}{\|\psi\|_2^2}\right]\right|
 \le C_{f,t} h^{3/10}\log(e/h)^{7/10}.                             \tag{3}
$$
Finite lists of probes use real linear combinations, with a common compact envelope. This yields convergence of their conditional characteristic functions in probability at each fixed frequency along every near-white sequence. It also controls their correlations with bounded arbitrary tests of the original FK configuration.

Choose $w\ge |f|$. The whole $Q_w$ has a uniform exponential moment by the same conditional Jensen proof used above. Since $\sum_Cu_C^4\le Q_wY^2\le Q_w^2$, truncate $Q_w$ at $A\log(e/h)$. For sufficiently large fixed $A$, (1) and its exponential tail imply
$$
 \mathbb E\sum_Cu_C^4\le C h^{3/5}\log(e/h)^{7/5}=:E_h.              \tag{4}
$$
For the random conditional variance $Q_f=\sum_C v_C^2$, the two nonnegative cluster weights $u_C^2$ and $u_C^2-v_C^2$ are superadditive: after merging, the extra contribution in the second is $2(u_Cu_{C'}-v_Cv_{C'})\ge0$. Both weights are bounded by $u_C^2$. Applying [the free FK deletion variance inequality (1)](deterministic-tail.md) to their two sums and taking the $L^2$ triangle inequality gives
$$
                     \operatorname{Var}Q_f\le4E_h.
$$
Finite free-volume approximations suffice at each fixed $R$ for these compact weights, as in the deletion proof. The bound $|\cos x-e^{-x^2/2}|\le C|x|^4$ and telescoping products yield $|\Phi_\omega(t,f)-e^{-t^2 Q_f/2}|\le C t^4\sum_Cu_C^4$. Replacing $Q_f$ in the Gaussian by its mean then costs at most $C_t\sqrt{E_h}$ in $L^1$. Finally [the original covariance estimate](white-endpoint.md) and recanonicalization at $\psi$ replace $\mathbb E Q_f$ by $\|f\|_2^2/\|\psi\|_2^2$ at cost $O_f(h+R^{-3})$ for small $h$; the floor makes the lattice error negligible. The bounded range away from $h=0$ is included by increasing the constant. This proves (3).

In particular, for every bounded continuous real functional $F$ on strong $\mathcal S'$, along $h_R\to0$,
$$
 \mathbb E_\omega\left|
     \mathbb E[F(X_R)\mid\omega]-\mathbb E F(W_\psi)\right|\longrightarrow0,  \tag{5}
$$
where $W_\psi$ denotes normalized white noise. Indeed the [common annealed tightness](../input/foundation.md) and tightness of $W_\psi$ provide a compact set $K$ with arbitrarily small probability outside it. The complex algebra generated by characters of compact smooth real probes contains constants, is closed under conjugation and separates points of $K$. Approximate $F$ uniformly there by the real part of a finite trigonometric polynomial by Stone–Weierstrass. Clip this approximation to $[-\|F\|_\infty,\|F\|_\infty]$; the result is globally bounded and is continuous in finitely many torus coordinates. It can itself be uniformly approximated on that torus by a trigonometric polynomial. For each term the convergence in (3) applies to a compact linear combination of its probes. The error on $K^c$ is bounded in expectation by the annealed tail times a constant depending only on $\|F\|_\infty$. Sending the approximation error and tail probability to zero proves (5).

These estimates are conditional on the mesh statistic being small, not on a change of the original spin or FK law. Existence of arbitrarily late such meshes remains open.
