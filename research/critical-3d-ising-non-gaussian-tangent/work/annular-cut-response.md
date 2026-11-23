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
The fixed-\(\beta_c\) [native first-exit result, PF3–PF7](https://github.com/ACACIA0047/ising-model/blob/4883f0d3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/first-exit-flux-history.md) in fact gives a uniform **strict** bare flux surplus on every finite \(D\): \(\varphi_{\beta_c}(D;x)\ge(1-t_cG_c(e_0))/(1-t_c)>1\). At subcriticality some finite set has bare flux below one. But the scalar \(\varphi_\beta\) divides out of each normalized probability \(p_x\) in (2); an additional comparison would be needed for the exterior profile \(F^E\) or for correlated boundary transmission. The same antecedent already shows in the one-leg first-exit law that critical bare surplus is balanced by actual deleted-graph continuation factors, producing a probability, not a gain that can simply be multiplied over octaves. A finite local deletion does not inherit the homogeneous all-finite-set criterion at its affected root (isolating that root is an immediate extreme case while the ambient critical bulk remains). Thus applying the criterion anew to every deleted continuation is not a valid renewal argument.

The physical high-temperature cutoff remains the weighted statement of the companion note, and the critical SQ leverage remains positive for both fixed relative inner widths. Equation (2) isolates a possible signed route between them: prove a stable comparison of the many-portal physical response to its split interface, or bound its exact correction with actual critical scale information, then apply the resulting recurrence at the **same** far readout. Neither the one-leg mass lower nor the two-portal exactness pays that many-portal critical input.
