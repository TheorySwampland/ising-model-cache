# Two observation scales on one ferromagnetic graph

Fix an integer \(k\ge2\) (in particular \(k=2,3\)) and real \(R\to\infty\). Use all fine-lattice spins with the **same** physical source
\[
 W_f=\sum_{x\in\mathbb Z^3} f(x/(kR))\sigma_x .
\]
For a coupling \(J\) write \(V_J=\mathbb E_J W_\psi^2\) and \(Y_J(f)=W_f/\sqrt{V_J}\). Each endpoint uses its own fixed-window variance. The arguments apply to compact smooth probes and extend by the existing Schwartz envelope bound. All differentiations below take place in finite free boxes. For each \(R\), free exhaustion then gives the two critical endpoints. No interchange with an infinite-volume derivative is needed.

## Exact endpoints and normalization

The fine endpoint \(F\) has coupling \(\beta_c\) on every edge, so \(Y_F(f)=X_{1/(kR)}(f)\). For the coarse endpoint \(C_\theta\), fix a phase \(\theta\in\{0,\ldots,k-1\}^3\), put anchors at \(\theta+k\mathbb Z^3\), and join neighboring anchors by their straight length-\(k\) paths. Distinct chains have disjoint interiors. Give every chain edge the coupling
\[
 J_*=\operatorname{arctanh}\bigl((\tanh\beta_c)^{1/k}\bigr),
\]
and all other edges zero. Summing over the interior spins of one chain gives a constant times \(1+(\tanh J_*)^k st\) for its two endpoint signs \(s,t\). Hence the joint law of anchors is exactly the critical nearest-neighbor free Ising law on the coarse lattice. In a finite coordinate box every path between adjacent surviving anchors is complete, while a truncated tail joins at most one anchor and contributes a spin-independent factor. Isolated spins contribute constant factors too.

The full-window probe is equivalent to the anchor spin probe with a deterministic coefficient. Write \(u=\tanh J_*\). The conditional mean of the spin at site \(l\), \(1\le l<k\), along a chain with endpoint signs \(s,t\) is
\[
 \frac{u^l s+u^{k-l}t}{1+u^k st}=A_l s+B_l t,\qquad
 A_l=\frac{u^l-u^{2k-l}}{1-u^{2k}},\quad
 B_l=\frac{u^{k-l}-u^{k+l}}{1-u^{2k}}.
\]
Both coefficients are positive. Each anchor receives a deterministic total source factor
\[
 c_k=1+3\sum_{l=1}^{k-1}(A_l+B_l)
\]
for a spatially constant source. At the anchor with index \(z\), the coefficient in \(\mathbb E[W_f\mid\text{anchors}]\) differs from \(c_k f(z/R)\) by \(O_{f,k}(R^{-1}g(z/R))\) for a fixed rapidly decreasing positive envelope \(g\). This accounts for the possible phase shift \(\theta\) and for offsets of at most \(k\) lattice steps in sampling \(f\). The original Ising pairing and envelope bounds control the \(L^p\) norm of the resulting error by \(C_{f,k,p}R^{-1}\sqrt{V(1/R)}\) for every fixed finite \(p\). Conditional on the anchors, the centered contributions from different chain interiors and the other isolated spins are independent. Their ranges have squares summing to at most \(C_{f,k} R^3\) by bounded chain size and Schwartz decay. The exponential bound for a sum of independent centered bounded variables gives \(L^p\) error \(C_{f,k,p}R^{3/2}\), uniformly in the anchor signs. These statements can first be used for compact probes far inside a finite box and then in the infinite-volume coupling.

Using \(V(1/R)\asymp R^3\chi_{\lfloor R\rfloor}\) from [BC5–6](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/block-mechanism.md), put \(e_R=R^{-1}+\chi_{\lfloor R\rfloor}^{-1/2}\). The common coupling with the actual anchor signs implies
\[
 \frac{\sqrt{V_{C_\theta}}}{c_k\sqrt{V(1/R)}}=1+O_k(e_R),
 \qquad \|Y_{C_\theta}(f)-X_{1/R}(f)\|_p\le C_{f,k,p}e_R .
 \tag{1}
\]
In particular the difference of any fixed fourth mixed moments has this error by Hölder and the uniform field moment bounds. Joint characteristic functions on compact parameter sets have the same error by Lipschitz continuity. Equation (1) uses neither a ratio limit for \(V(1/(kR))/V(1/R)\) nor a limiting exponent. It compares the actual adjacent scales using identical probe coefficients at every site on one common graph.

## What an ordered comparison spends

The greatest edgewise lower coupling \(L_\theta=F\wedge C_\theta\) retains only the chain edges, now at \(\beta_c\). Its anchor coupling satisfies
\[
 \tanh J_{\rm low}=(\tanh\beta_c)^k<\tanh\beta_c .
\]
This uniform nearest-neighbor coarse model is strictly subcritical and has finite susceptibility by sharpness (see [Duminil-Copin–Tassion, Theorem 1.1](https://arxiv.org/abs/1502.03050)). The finite chain calculation and independent conditional residual above now give \(V_{L_\theta}\le C_{k,\psi}R^3\). Equivalently, the sum of all anchor-pair terms is \(O(R^3)\) by the summable two-point kernel. For any other common ferromagnetic edgewise lower coupling the same bound holds by monotonicity of the positive-source variance. Hence
\[
 \frac{V_{L_\theta}}{V_{C_\theta}}+\frac{V_{L_\theta}}{V_F}
 =O_k(\chi_{\lfloor R\rfloor}^{-1}).
 \tag{2}
\]
On each ordered leg from the common lower graph to an endpoint, the paid increase of the variance divided by that endpoint's variance is \(1-O_k(\chi_{\lfloor R\rfloor}^{-1})\). A bound summing these unsigned merger costs cannot produce a vanishing comparison, even though the two normalized endpoint variances equal one. Equation (2) only concerns the edgewise sandwich on this representation.

A usable signed comparison on the two increasing legs follows for the full fourth defect of the window. In either finite box increase couplings linearly from \(L_\theta\) to an endpoint. Write \(V=\mathbb E W_\psi^2\), \(D=3V^2-\mathbb E W_\psi^4\). By [Camia–Jiang–Newman, **Erratum**, Theorem 1, equation (4)](https://arxiv.org/html/2611.09151v1), \(dD\ge0\) along the leg, including repeated spin occurrences. The [September audit](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/cumulant-monotonicity-audit.md) documents the counterexample to the auxiliary Proposition 2 of the original proof. The November 6 erratum acknowledges the counterexample and replaces that proof with a two-replica induced-domain identity and induction on Taylor degree. The fourth-order specialization is given below. By GKS, \(d\mathbb E W_\psi^4\ge0\), since the window is nonnegative. Thus \(0\le dD\le3\,d(V^2)\) and the Stieltjes response
\[
 q_J(s)=\frac{d(D/V_J^2)}{ds},\qquad s=(V/V_J)^2,
 \qquad 0\le q_J\le 3
 \tag{3}
\]
is defined almost everywhere on the attained interval; zero-variance-speed pieces contribute zero. Here \(V_J\) denotes the variance at that leg's endpoint. Extend the density by zero below its initial \(s\). With a differentiable bond path and positive speed, set \(E'=\sum_{xy} J'_{xy}\sigma_x\sigma_y\). Then
\[
 q_J=3-\frac{\operatorname{Cov}(W_\psi^4,E')}
                    {2V\,\operatorname{Cov}(W_\psi^2,E')} .
\]
Integration gives the **difference of the actual normalized defects** as \(\int_0^1(q_F-q_{C_\theta})\,ds\) up to the lower-end contributions (at most \(3 V_{L_\theta}^2/V_J^2\) on each leg) and (1). For an infinite-volume statement use the integrals in growing finite free boxes: they converge as integrals because the endpoint moments converge. Convergence of the individual densities is not required. Any set of matched variance fractions of Lebesgue measure \(\delta\) costs at most \(3\delta\) in the signed difference. What remains is the difference of the two order-one responses in this common parameter.

## Positive geometric formula for the fourth-order density

Here is a direct verification of precisely the monotonicity used in (3), also identifying its native response. Work on a finite free graph \(G\) and put \(w_x=\psi(x/(kR))\). For \(H\) an induced subgraph, use \(M_H=\sum_{x\in H}w_x\sigma_x\), \(V_H=\mathbb E_H M_H^2\),
\(a_{v,H}=\mathbb E_H[\sigma_vM_H]\), and
\(b_{v,H}=-\kappa_{4,H}(\sigma_v,M_H,M_H,M_H)\), both zero when \(v\notin H\).
These are nonnegative by Griffiths and the ordinary four-point inequality, respectively. Put \(V=V_G\).

For \(r,x\in G\) let \(p_U^{rx}\ge0\) be the weights in equations (8)–(9) of the erratum, for \(U\supset\{r,x\}\), \(H=G[U^c]\). They sum to \(G(r,x)\). They arise by taking two spin replicas and expanding the difference-spin edges. Their connected component at \(r\) has to contain \(x\). On this component every sum-spin edge has zero count and the source field vanishes. The remaining two replicas give the square of the free partition function in \(H\). This is the induced-domain identity (8) and also covers \(r=x\).

For \(e=uv\), write \(\sum_{(r,s)}\) for its two orientations. Define the positive linear sum
\[
 {\cal I}_e[B_{s,H}]=\sum_{(r,s)}\sum_x w_x
                   \sum_{U\supset\{r,x\}}p_U^{rx} B_{s,G[U^c]} .
\]
Differentiating the edge response in equation (7) of the erratum on the imaginary field ray \(tw\), and symmetrizing as in its (15) and final displayed equation, gives
\[
 \partial_t\partial_{J_e}F_G(tw)
 ={\cal I}_e\!\left[(\partial_{x_s}F_H)(tw)
               \exp\{2(F_G(tw)-F_H(tw))\}\right],
 \qquad F_H(z)=-\log\mathbb E_H e^{i\sum z_j\sigma_j}.
\]
The factor 2 in (15) cancels the \(1/2\) in the oriented-edge symmetrization. For \(t\) near zero, the derivative inside this positive sum is \(t a_{s,H}+t^3 b_{s,H}/6+O(t^5)\). Its exponential factor is \(1+t^2(V-V_H)+O(t^4)\). Comparing terms of degree one and three gives the two exact edge responses
\[
 \partial_{J_e} V={\cal I}_e[a_{s,H}],\qquad
 \partial_{J_e}D={\cal I}_e[b_{s,H}+6a_{s,H}(V-V_H)].
 \tag{3a}
\]
The difference \(V-V_H\) is nonnegative by domain monotonicity. In particular (3a) proves the needed fourth-order sign using the corrected component decomposition and the ordinary four-point sign. On either increasing leg multiply the two responses by \(J'_e\ge0\) and sum over the **actual** varied bonds. This expresses \(q_J\) as the ratio of the second sum to \(2V\) times the first. It retains a local fourth response in the deleted domain together with the full variance it lost. Their integrated difference on the two legs still needs a scale comparison.

## Cancellation of the periodic first variation

For an oriented positive coordinate direction \(i\), exactly a fraction \(k^{-2}\) of the chain edges are present when averaged over phases. Set \(h_\theta=C_\theta-F\) and \(\bar h=J_*/k^2-\beta_c\). For **each** fine edge \(e\), including boundary edges in a fixed free box, \(k^{-3}\sum_\theta(h_\theta(e)-\bar h)=0\). Here the finite box uses the restriction of the infinite periodic bond pattern, including truncated chains.

Let \(O(J)\) be any of the finite-volume, own-window-normalized complete fourth moments or characteristic functions just considered. At \(F\), \(O\) and its differential have the same sitewise observable for each \(\theta\), since the *full* fine-lattice probe is used at every phase. The map \(J\mapsto O(J)\) is smooth wherever \(V_J>0\). Linearity of its differential gives, exactly at every finite volume and real \(R\),
\[
 k^{-3}\sum_\theta \partial_{h_\theta-\bar h}O(F)=0 . \tag{4}
\]
For instance with \(Y=W_f/\sqrt V\) the normalized characteristic derivative in a direction \(h\) is
\[
 \operatorname{Cov}(e^{itY},E_h)
 -\frac{it}{2V}\mathbb E[Y e^{itY}]
             \operatorname{Cov}(W_\psi^2,E_h),
 \qquad E_h=\sum_e h(e)\sigma_{e^-}\sigma_{e^+}.
\]
Thus even the variance compensation cancels in (4). For the *unmodified* straight path only its centered modulation cancels; its homogeneous thermal part is \(\bar h\,\partial_{\bf1}O(F)\). One can realize the fully centered first variation with the same endpoints using \(J_\theta(t)=F+t h_\theta-\bar h\,t\,\zeta(t)\mathbf1\), where \(\zeta=1\) near \(0\) and vanishes past a sufficiently small fixed time. The correction is supported where the original near-\(F\) bonds stay uniformly positive, so the whole path remains ferromagnetic. Its phase-averaged initial derivative is zero. Equation (4) does not control its accumulated response through the rest of the interpolation.

Existing [scalar pressure decimation](https://github.com/TheorySwampland/ising-model-cache/blob/4420b49c6f7c14967434b02254c5b3f5a324e0a8/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/decimation-drift-transfer.md) treats a magnetic pressure of an exact sparse marginal. Existing [relative fourth-defect certificates](https://github.com/TheorySwampland/ising-model-cache/blob/4420b49c6f7c14967434b02254c5b3f5a324e0a8/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/relative-fourth-deficit-certificates.md) concern one observation radius. The construction here places different original radii on one ferromagnetic graph with an order-\(e_R\) error for full normalized probes and identifies the limitation of the associated ordered comparison.

## Subcriticality before the ends of the two ordered legs

Parametrize each ordered leg at the same **bond interpolation fraction** \(t\in[0,1]\). From \(L_\theta\) to \(C_\theta\), only chain edges increase, to \(J(t)=\beta_c+t(J_*-\beta_c)\). At each \(t<1\) the anchor model is exactly homogeneous Ising with \(\operatorname{arctanh}((\tanh J(t))^k)<\beta_c\). Exponential decay in the anchor graph and the bounded chain size give finite uniform site susceptibility.

From \(L_\theta\) to \(F\), the two bond strengths are \((\beta_c,t\beta_c)\) on the chain and complementary edges. Strict subcriticality of this *periodic* perturbation follows from [Grimmett, Theorem 2, equation (3.10)](https://www.statslab.cam.ac.uk/~grg1000/papers/USpotts2.pdf). Use \(q=2\), \(p(J)=1-e^{-2J}\), and take a separate parameter for each nearest-neighbor edge orbit under \(k\mathbb Z^3\). Every orbit is essential in the theorem's sense: the two endpoints of a representative edge start disjoint infinite rays in opposite directions along its axis. For the wired-box probability \(\Theta_n\) of reaching the boundary, the theorem compares the partial derivatives in any two essential orbit parameters by a positive continuous factor on the interior of parameter space, uniformly for sufficiently large boxes. There are finitely many choices of root residue and edge orbit. Hence, in a fixed compact neighborhood of the homogeneous \(p_c=p(\beta_c)\), tying the chain parameters to \(p_S\) and the others to \(p_T\) gives
\[
 0\le \partial_{p_S}\Theta_n\le K_k\,\partial_{p_T}\Theta_n .
\]
Indeed each chain-orbit derivative is bounded by a constant times the derivative of any fixed complementary orbit, and the latter is bounded by their nonnegative sum.

Write \(d=p_c-p(t\beta_c)>0\). For \(t\) sufficiently close to one, follow the line from \((p_c,p_c-d)\) to \((p_c-\epsilon d,p_c-\epsilon d)\). Its derivative of \(\Theta_n\) is nonnegative for \(0<\epsilon\le (1+K_k)^{-1}\). Thus the periodic wired one-arm probability is at most the homogeneous one at \(\beta'=p^{-1}(p_c-\epsilon d)<\beta_c\); the inverse temperature gap is comparable to \(1-t\) in this interval. For each smaller \(t\), compare by ferromagnetic monotonicity with a fixed \(t_0<1\) in the interval just treated.

For completeness, the homogeneous wired one-arm probability equals a plus-boundary magnetization in the interior box. Replace the adjacent fixed plus spins by nonnegative boundary fields, at most \(6\beta'\) per inner boundary site. Integrating the magnetization in these fields, GHS bounds each field derivative by the zero-field free covariance, and domain monotonicity bounds that by the homogeneous infinite-volume \(G_{\beta'}\). This gives at most a constant times the sum of \(G_{\beta'}(0,z)\) on the inner boundary. By [subcritical sharpness](https://arxiv.org/abs/1502.03050) this decays exponentially, with constants that may depend on \(t\). The free periodic probability of connecting two distant points is bounded by the appropriate wired-box arm probability around the first point, by domain Markov and boundary monotonicity. Thus the fine leg too has a finite bound \(\sup_x\sum_y G_t(x,y)\le C_{k,t}\) for each fixed \(t<1\). The comparison here is for arm probabilities; summing the bound incurs boundary-size weights.

Consequently at any fixed \(t<1\), compact or Schwartz probes satisfy \(\mathbb E_t W_f^2\le C_{f,k,t}R^3\) on both legs by the uniform row sum bound. The same estimate holds in finite free boxes by domain monotonicity and the absolute probe envelope. For each fixed \(j\ge1\), the pairing bound gives \(\mathbb E_t|W_f|^{2j}\le C_{f,k,t,j}R^{3j}\). Divide by the corresponding *critical endpoint* \(V_J^j\), \(J=F,C_\theta\), in the whole-model exhaustion. Equations (1)–(2) then give an \(O_{f,k,t,j}(\chi_{\lfloor R\rfloor}^{-j})\) bound. Fixed mixed moments of positive total order vanish by Hölder, and characteristic functions of finite linear combinations tend to one. In particular the variance fraction \(V(t)/V_J\) tends to zero at every fixed \(t<1\); reaching any fixed positive fraction forces \(t\to1\). These bounds need not be uniform as \(t\uparrow1\), precisely the interval relevant for comparing the terminal responses.

There is also a common-temperature parametrization starting from zero instead of \(L_\theta\). Use uniform \(\beta\) on the fine lattice and chain couplings \(\operatorname{arctanh}((\tanh\beta)^{1/k})\) on the coarse graph. Its anchors have coupling exactly \(\beta\), so both paths at each fixed \(\beta<\beta_c\) are subcritical directly. The periodic comparison above applies to the original edgewise-leg interpolation.
