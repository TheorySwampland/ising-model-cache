# The weak-cut even response at a fixed far readout

This tests the critical-flux route proposed in [the physical OPE cutoff](critical-ope-cutoff.md#3-the-critical-input-paid-so-far-and-the-one-that-is-still-missing). It gives an exact multiplicative interface for the same normalized even response in the weak-cut limit, and at all coupling strengths for two active portals. The actual critical annulus has many portals; the signed correction at physical coupling remains open.

## 1. The exact cut expansion with all original denominators

Work first in a finite free nearest-neighbor volume \(H\), with interior \(D\ni x,y\) and exterior \(E=H\setminus D\) containing the same fixed nonnegative far probe \(M\). Keep internal couplings at their actual value \(\beta\) and multiply every cut-edge coupling by \(0\le\lambda\le1\). In this section \(\langle\cdot\rangle_D,\langle\cdot\rangle_E\) are the exact disconnected-side laws at \(\lambda=0\). Put \(A=\sigma_x\sigma_y\), \(B=M^2\), and \(t=\tanh(\lambda\beta)\); the original cut is at \(t=\tanh\beta\). The near labels \(x,y\) can be chosen from widths \(r,2r\), with \(M\) held unchanged.

Index cut edges by \(e=(u_e,v_e)\), \(u_e\in D,v_e\in E\). For a subset \(I\) of cut edges, let \(U_I=\prod_{e\in I}\sigma_{u_e}\), \(V_I=\prod_{e\in I}\sigma_{v_e}\), with repeats reduced by \(\sigma^2=1\). Write
\[
 g_I=\langle U_I\rangle_D,\quad h_I=\langle V_I\rangle_E,\quad
 c_I=\operatorname{Cov}_D(A,U_I),\quad
 d_I=\operatorname{Cov}_E(B,V_I).
\]
Under the disconnected product measure the exact reweighting is proportional to \(\prod_e(1+t\sigma_{u_e}\sigma_{v_e})\), with the \(\cosh\) factors canceled. Spin parity on each disconnected side gives the following even and odd sums:
\[
 \begin{aligned}
 Z(t)&=\sum_{|I|\ {\rm even}} t^{|I|}g_Ih_I,\\
 P(t)&=\sum_{|I|\ {\rm even}} t^{|I|}c_Ih_I,\qquad
 Q(t)=\sum_{|I|\ {\rm even}} t^{|I|}g_Id_I,\\
 S(t)&=\sum_{|I|\ {\rm even}} t^{|I|}c_Id_I,\qquad
 L_x(t)=\sum_{|I|\ {\rm odd}}t^{|I|}\langle\sigma_xU_I\rangle_D
                                  \langle M V_I\rangle_E .
 \end{aligned}
\]
They have nonnegative coefficients by GKS and positivity of the far weights; \(P,Q,S\) have no empty-set contribution. Center \(A,B\) first by their disconnected means. The original even covariance is \(S/Z-PQ/Z^2\), whereas \(\langle\sigma_x M\rangle_\lambda=L_x(t)/Z(t)\). Thus the normalized fixed-far even ratio is exactly
\[
 \boxed{\displaystyle
 \eta_\lambda(x,y;M)
 =\frac{\operatorname{Cov}_\lambda(A,M^2)}
        {2\langle\sigma_x M\rangle_\lambda\langle\sigma_y M\rangle_\lambda}
 =\frac{Z(t)S(t)-P(t)Q(t)}{2L_x(t)L_y(t)} .
 }
\tag{1}
\]
One may replace the two near spins throughout by any nonnegative linear near probes supported inside \(D\): then \(A\) is their product, and each one-leg term replaces its marked spin by the corresponding probe. GKS and the crossed Wick comparison extend by the same nonnegative coefficient sums. In particular one can use the actual square readouts \(P_{r,R}^2\) and \(P_{2r,R}^2\) with the same far \(M_R\), or apply the formula separately to the windows of a translated average.

This identity contains no resampling of the physical cut at \(\lambda=1\). The two sides are used only as a reference partition expansion. At fixed \(D,x,y,M\) the finitely many terms pass to the actual infinite free exhaustion, since each changed coupling set is finite and the cut-state comparison is by bounded finite-support reweighting. No critical infinite cut is taken.

## 2. An actual multiplicative weak-cut interface

Let \(F^{E}_v=\langle \sigma_v M\rangle_E\) and set
\[
 \ell_x=\sum_e G_D(x,u_e) F^{E}_{v_e},\qquad
 p_x(e)=\frac{G_D(x,u_e) F^{E}_{v_e}}{\ell_x},
\]
assuming \(\ell_x,\ell_y>0\). In particular
\(\partial_\lambda\langle\sigma_x M\rangle_{\lambda=0}=\beta\ell_x\)
is the actual one-leg flux to the fixed far readout through the disconnected interface.

For two cut edges \(e,f\) define the normalized inside and outside even responses
\[
 \eta_D(x,y;e,f)
 =\frac{\operatorname{Cov}_D(A,\sigma_{u_e}\sigma_{u_f})}
        {G_D(x,u_e)G_D(y,u_f)+G_D(x,u_f)G_D(y,u_e)},\qquad
 \eta_E(e,f;M)
 =\frac{\operatorname{Cov}_E(\sigma_{v_e}\sigma_{v_f},M^2)}
        {2F^{E}_{v_e}F^{E}_{v_f}} .
\]
They are in \([0,1]\). A zero denominator has zero numerator by Lebowitz, and the corresponding product is set to zero. In particular equal inside or outside endpoints contribute zero even response, including \(e=f\).

Expanding (1) at \(t=0\), the first nonzero possible term in \(S\) uses **unordered distinct** two-edge subsets, and the first terms of \(L_x,L_y\) are \(t\ell_x,t\ell_y\). Symmetrize the two ordered choices \(e,f\) in the product of \(p_x,p_y\); the two inside crossed Wick products are then exactly the denominator of \(\eta_D\), not twice it. Consequently
\[
 \boxed{\displaystyle
 \lim_{\lambda\downarrow0}\eta_\lambda(x,y;M)
   =\sum_{e,f}p_x(e)p_y(f)\,
          \eta_D(x,y;e,f)\,\eta_E(e,f;M).
 }
\tag{2}
\]
The product of exit probabilities in (2) is a leading-coefficient identity from the disconnected sides, not an assertion that actual critical through clusters or their cut colors are independent at physical strength. A scale recurrence based on it would have to control the normalized even input and the boundary exit laws for successive interior widths while keeping the same outer \(M\).

There is an exact case without a weak-cut remainder. With only one active portal, every even covariance through the interface is zero (only the empty even subset is available). With **two distinct active cut edges of the same strength**, write \(g,h,c,d\) for their two-edge coefficients. Then \(Z=1+t^2gh\), \(P=t^2ch\), \(Q=t^2gd\), \(S=t^2cd\) and \(L_x=t\ell_x\). The \(t^4ghcd\) terms in \(ZS-PQ\) cancel, so (2) equals the physical \(\eta_\lambda\) at **every** \(\lambda>0\) in this cut graph. If the two edges share one of their terminal vertices then \(c\) or \(d\) vanishes, consistently with the one-portal obstruction. For unequal strengths one can make the same statement only with the corresponding relative one-edge weights; common \(\lambda\)-independence here uses equal \(t\).

## 3. The exact signed correction and the role of the critical flux

At an arbitrary cut, let \(z_2,p_2,q_2,s_2,s_4\) denote the coefficients of \(t^2\) in \(Z,P,Q,S\), and \(t^4\) in \(S\), respectively. Let \(u_x,u_y\) be the coefficients of \(t^3\) in \(L_x,L_y\). Direct expansion of (1) gives
\[
 \eta_\lambda(x,y;M)
 =\frac{s_2}{2\ell_x\ell_y}
 +\frac{t^2}{2\ell_x\ell_y}
   \left[s_4+z_2s_2-p_2q_2
       -s_2\left(\frac{u_x}{\ell_x}+\frac{u_y}{\ell_y}\right)\right]
 +O_{H,x,y,M}(t^4).
\tag{3}
\]
This is an exact signed first comparison away from the product rule. New channels of size three in the **one-leg** responses, size four in the **even** response, and a compensation already between distinct two-edge channels all matter. Nonnegativity of each individual coefficient does not determine the sign of the bracket. The remainder is at fixed finite geometry; it is not an upper at physical \(\tanh\beta\) for a cut with order \(r^2\) edges. No uniform monotonic comparison of (1) to (2) is proved.

Finally, in the actual homogeneous state the bare finite-set spin flux is \(\varphi_\beta(D;x)=\tanh\beta\,\sum_e G_D(x,u_e)\). It enters the unnormalized one-leg coefficient by the exact identity
\[
 \ell_x=\frac{\varphi_\beta(D;x)}{\tanh\beta}
     \left[\frac{\sum_eG_D(x,u_e)F^E_{v_e}}
                 {\sum_eG_D(x,u_e)}\right].
\]
The fixed-\(\beta_c\) [native first-exit result, PF3–PF7](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/first-exit-flux-history.md) in fact gives a uniform **strict** bare flux surplus on every finite \(D\): \(\varphi_{\beta_c}(D;x)\ge(1-t_cG_c(e_0))/(1-t_c)>1\). At subcriticality some finite set has bare flux below one. But the scalar \(\varphi_\beta\) divides out of each normalized probability \(p_x\) in (2); an additional comparison would be needed for the exterior profile \(F^E\) or for correlated boundary transmission. The same antecedent already shows in the one-leg first-exit law that critical bare surplus is balanced by actual deleted-graph continuation factors, producing a probability, not a gain that can simply be multiplied over octaves. A finite local deletion does not inherit the homogeneous all-finite-set criterion at its affected root (isolating that root is an immediate extreme case while the ambient critical bulk remains). Thus applying the criterion anew to every deleted continuation is not a valid renewal argument.

The physical high-temperature cutoff remains the weighted statement of the companion note, and the critical SQ leverage remains positive for both fixed relative inner widths. Equation (2) isolates a possible signed route between them: prove a stable comparison of the many-portal physical response to its split interface, or bound its exact correction with actual critical scale information, then apply the resulting recurrence at the **same** far readout. Neither the one-leg mass lower nor the two-portal exactness pays that many-portal critical input.

## 4. Filling one actual seam edge: signed pivotal term and redistribution

Fix the couplings of all other edges at any intermediate seam-fill state, and remove the edge \(e=\{u,v\}\) whose coupling \(J\) is now varied. Let \(t=\tanh J\). In the switched law for \(\eta\), sample the two near labels and two far labels with the probe weights, and take the two sources \(\{x,a\},\{y,b\}\) of the two currents respectively. The labels are ordered, so the other crossed pairing is included by exchanging the two far labels; its total Wick weight is equal, not an extra factor in the probability. With the two-current partition weights on each label choice, \(\eta\) is the probability of **nonconnection** between \(x,y\) in the union. Indeed switching separately on the two crossed pairings in the four-source plus vacuum law gives the two distinct nonconnecting pairings once each, while the remaining pairing is the one subtracted by centering. This also works with repeated labels within a window: if \(x=y\), nonconnection is impossible, and if \(a=b\), the two marked paths necessarily meet.

For \(i,j\in\{0,1\}\), write \(V_{ij}\) for the unnormalized total weight of the two currents on the **deleted** graph with their sources toggled by \(\{u,v\}\) in colors one and two when \(i=1\) and \(j=1\) respectively; include the ordered label weights in this definition. Write \(U_{ij}\) for this same sum restricted to nonconnection **after** putting \(e\) in the support. Let \(H_{00}\ge0\) be the weight in the \(00\) sector for which adding \(e\) joins the two previously disjoint marked components. These are all defined on the same deleted graph, independent of \(J\). In sectors \(10,01,11\), \(e\) is present, its odd factor divided by its even factor is \(t\), and its presence imposes the indicated source toggle. In the \(00\) sector, conditional on both counts being even, the probability of positive total occupancy is \(1-(\cosh J)^{-2}=t^2\), independently of the deleted currents. Consequently, after dividing out \((\cosh J)^2\),
\[
 \boxed{\displaystyle
 \eta_e(t)=
 \frac{U_{00}+(1-t^2)H_{00}+t(U_{10}+U_{01})+t^2U_{11}}
      {V_{00}+t(V_{10}+V_{01})+t^2V_{11}} .}
\tag{4}
\]
The same formula works for positive near squared probes at \(r\) and at \(2r\), with the identical \(M\) for each. Summing the actual logarithmic current-count score is not needed to get a signed term: differentiating with respect to \(t\) gives the exact identity
\[
 \eta_e'(t)=
 \frac{-2tH_{00}
       +(U_{10}+U_{01})-\eta_e(t)(V_{10}+V_{01})
       +2t[U_{11}-\eta_e(t)V_{11}]}
      {V_{00}+t(V_{10}+V_{01})+t^2V_{11}} .
\tag{5}
\]
This holds wherever the denominator is positive; initialize the seam with positive coupling or with sufficient existing portals, not by taking its ratio at the entirely disconnected graph. Conversion to \(\partial_J\) multiplies by \(1-t^2\).

The negative sign on the actual merger term in (5) is rigorous, at every fill step. It is not the sign of the edge derivative. An update of both currents' edge counts is not a Bernoulli insertion on the same underlying sourced graph: the other terms compare nonconnection in changed-source sectors with its current-law mean. In particular the coefficient of \(t^2\) in the numerator is \(U_{11}-H_{00}\), not a nonnegative channel weight obtained from (2). Dropping the positive part of either changed-source correction is therefore not justified; nor does estimating \(H_{00}\) alone compare (5) for the two widths. This is different from the two-edge cancellation in §2.

One can check the size allowed by the elementary denominator budget at the **physical homogeneous tip** of the fill. Take an annular cut of \(O(R^2)\) edges with each terminal a comparable distance from both probe supports; use the critical SQ geometry in the cutoff note, and let \(F=\langle P_{r,R}M_R\rangle_c\asymp h_R\) (positive unit-mass probes, fixed \(r/R\)). For \(e=\{u,v\}\) in that seam, Lebowitz on each summand gives
\[
 0\le\partial_{J_e}F
 \le \sum_{x,a} w_{r,R}(x)w_M(a)
       [G_c(x,u)G_c(a,v)+G_c(x,v)G_c(a,u)]
 \le C h_R^2 .
\]
The identical bound holds at \(2r\). Thus estimating the two one-leg logarithmic derivatives separately yields an upper **budget** of \(C R^2 h_R\), not a vanishing or bounded bound. In this geometry \(h_R\gtrsim R^{-3/2}\); even on the hypothetical Coulomb branch the budget is of order \(R\). This is an estimate at the homogeneous endpoint, not a bound of this size throughout the fill, and does not imply that the actual sum is large. It shows why writing the four signed terms of (5) or the difference of the two logarithmic derivatives, rather than paying each absolute normalization term separately, matters.

For fixed \(\beta<\beta_c\) the normalized response can retain seam dependence; the actual critical distinction is the companion note's exponential cutoff of the mixed test weight beyond \(\xi_\beta\), versus its positive weight for both widths along critical SQ. Neither that weight bound nor the critical bare flux provides an ordering of the source-toggled sector probabilities in (5). A viable seam recurrence would need a **signed** scale comparison of the redistribution and merger pieces together, or their cancellation after summing actual edges/tiles, uniformly at fixed \(r/R\). No such cancellation or attenuation at the physical coupling follows here.

## 5. Filling a seam for the signed sibling energy

Use two child occurrences \(X_1,X_2\), parent \(X_1+X_2\), and the same far \(M\) twice. At each seam state let \(F_i=\langle X_iM\rangle>0\), \(U_i=X_i/F_i\), \(\omega_i=F_i/(F_1+F_2)\), \(Y=U_1-U_2\), \(S=U_1+U_2\), and \(Q=-\kappa_4(\cdot,\cdot,M,M)\). The parent response minus the **current-response-weighted** same-child average is
\[
 \Delta=\eta(X_1+X_2)-\sum_i\omega_i\eta(X_i)
       =\frac{\omega_1\omega_2}{2}Q(Y,Y)\ge0 .
\]
The unweighted average of children does not in general have this sign. This is the two-child form of [the exact Haar identity](ope-even-flow.md#8-a-signed-sibling-comparison-and-where-its-scale-energy-escapes); an entire parent sums these signed pair energies over its child pairs with \(\omega_i\omega_j\).

Let \(a_i=F'_i/F_i\) for any differentiable fill, and take \(Q'\) holding its argument coefficients fixed. Differentiating the contrast and its weights together, with \(\bar a=\omega_1a_1+\omega_2a_2\), gives
\[
 \boxed{\displaystyle
 \Delta'=-2\bar a\,\Delta
 +\frac{\omega_1\omega_2}{2}
 \big[Q'(Y,Y)-(a_1-a_2)Q(Y,S)\big].}
\tag{6}
\]
For example \(Y'=-(a_1+a_2)Y/2-(a_1-a_2)S/2\), while
\((\log(\omega_1\omega_2))'=a_1+a_2-2\bar a\).
The rotation term is \(Q(Y,S)=Q(U_1,U_1)-Q(U_2,U_2)\); it does not contain the positive square itself. By DSS it is bounded in magnitude by \(\sqrt{Q(Y,Y)Q(S,S)}\), and \(Q(S,S)\le 8\), not by a constant times \(Q(Y,Y)\). These are statements about the moving, not frozen, normalization.

For a fill preserving a physical reflection that exchanges the children and fixes \(M\), \(F_1=F_2=F\), and the rotation vanishes exactly. In that symmetry let \(Z=X_1-X_2\) (fixed coefficients), so \(\langle ZM\rangle=0\) and \(8F^2\Delta=N=-\operatorname{Cov}(Z^2,M^2)\). There is a direct test of the remaining numerator under restoration of one reflection-invariant bond \(T=\sigma_u\sigma_v\). Condition on \(T=\pm1\) on the graph with that bond deleted; the conditional laws do not change when its coupling \(J\) is restored. Write \(p=\Pr_J(T=+1)\), so \(p'=2p(1-p)\), and
\[
 q_\pm=-\operatorname{Cov}(Z^2,M^2\mid T=\pm1),\quad
 A_\pm=\mathbb E[Z^2\mid T=\pm1],\quad
 B_\pm=\mathbb E[M^2\mid T=\pm1].
\]
Both conditionals retain the exchange symmetry because \(T\) is invariant. The exact numerator and its edge derivative are
\[
 \begin{aligned}
 N&=p q_+ +(1-p)q_-
    -p(1-p)(A_+-A_-)(B_+-B_-),\\
 \partial_J N&=2p(1-p)
 \big[q_+-q_--(1-2p)(A_+-A_-)(B_+-B_-)\big].
 \end{aligned}
\tag{7}
\]
This is ordinary total covariance with the *same* squared far readout in each component. Conditioning \(T=+1\) identifies \(u,v\), preserving nonnegative couplings (parallel bonds add); DSS and \(\mathbb E[ZM\mid T=+1]=0\) give \(q_+\ge0\). By GKS \(B_+-B_-\ge0\) for the unconditioned graph. Neither argument supplies a sign for \(q_-\) (antialigned identification need not be ferromagnetic) or for the signed \(A_+-A_-\). In particular \(Z^2\) has negative cross-sibling coefficients. Total covariance creates the last term even though the signed one-leg mixed response vanishes in **both** conditional sectors. For a reflected orbit of multiple bonds, the same total-covariance decomposition applies to the full invariant record (or to its reflection orbits of patterns); one must still control its conditional covariance and the between-record covariance. Single-bond (7) does not assume one can fill a general reflection-paired seam one edge at a time while preserving the symmetry.

Thus matching siblings cancels the variation of their *relative one-leg normalization*, but does not remove the between-sector energy in their Hessian of the fourth cumulant. Even under exchange symmetry the needed numerator input for lower transport is a bound on the negative integrated logarithmic variation of \(N\) after comparison with \(2\log F\) (when \(N>0\)), not just \(N\ge0\) and \(q_+\ge0\). Formula (7) gives no such bound by itself, including at a critical seam with positive fixed-ratio mixed weight. The weak-cut gate of §2 therefore has no proved transport for \(\Delta\) to physical coupling by this symmetry cancellation; beyond the subcritical correlation length the physical mixed weight is still cut off as in the companion note.
