# The right-angle split has a strictly signed response in the original law

The fixed-range [split-orbit calculation](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/native-ward-split-orbit.md) singles out two reflected right-angle triples. Here the difference of their **actual four-point cumulants**, including every local subtraction, is comparable to a first difference of the spin two-point function. This holds uniformly in the location of the fourth spin.

## The comparison

Take a site reflection $\theta$ in the plane $H$ through $o$, a transverse nearest neighbor $c$ of $o$ in $H$, and $b=o+e_1$. Set $v=b+c-o$, $d=\sigma_b-\sigma_{\theta b}$. For any $y$ strictly on the $b$ side set $D_y=\langle d\sigma_y\rangle$, $g=\langle\sigma_o\sigma_c\rangle$. At fixed $0<\beta<\infty$ there is $\epsilon_\beta>0$ such that
$$
 \epsilon_\beta D_y\ \le\ -\kappa_4(d,\sigma_o,\sigma_c,\sigma_y)
 \ \le\ g D_y.                                                     \tag{1}
$$
This includes the original infinite-volume critical free state. First take symmetric finite boxes with free boundaries containing the plaquette $o,c,b,v$ and its reflection. All estimates below are uniform in the box. Change both difference signs to use the orientation in the pinned note.

For the site-reflection method and the underlying two-point reflection inequality see the [Percus correlation inequalities](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-40/issue-3/Correlation-inequalities-for-Ising-spin-lattices/cmp/1103860532) and [Aizenman, Appendix D–F](https://arxiv.org/abs/2509.02850). The strict uniform factor in (1) is derived below.

## Fold the spin law and retain the local cost

Fold the two open half boxes onto the $b$ side. Denote by $D$ the sites where the two original signs disagree, and by $A$ its complement on that open side. Conditional on $D$, the positive-side spins are independent zero-field Ising systems on $D$ and $A\cup H$. Couplings in each open half are $2\beta$, agreement-to-plane bonds have coupling $2\beta$, and bonds within $H$ retain $\beta$. The opposite-side spin carries a minus sign on $D$. Denote the two conditional expectations by subscripts $D$ and $A$. The weight of $D$ is proportional to $Z_D Z_{A\cup H}$.

This subset law obeys FKG. For an induced vertex set, extend by isolated spins and divide the partition function by its independent-spin multiplicity. Adding edges increases its logarithm by GKS I. The increments increase when other couplings increase by GKS II. Intersecting two vertex sets intersects their edge sets; their union can add further edges. This proves log-supermodularity. Taking complements preserves it. The independent-spin multiplicities in the two weights have constant product. This also proves FKG after fixing any memberships.

Put $U=\mathbf1_{b,y\in D}\langle\sigma_b\sigma_y\rangle_D$ and $m=\langle\sigma_o\sigma_c\rangle_A$. Then $U$ increases with $D$ and $m$ decreases, and
$$
 D_y=2\mathbb E U,\qquad g=\mathbb E m,\qquad
 \kappa_4(d,\sigma_o,\sigma_c,\sigma_y)=2\operatorname{Cov}(U,m).
$$
Indeed the other two pairings through $d$ vanish by reflection. These identities give the sign and upper bound in (1). Condition on $b\in D$. Association under this conditioning gives $\mathbb E(Um)\le\mathbb E U\,\mathbb E[m\mid b\in D]$. It remains to pay a strictly positive cost for putting $b$ into $D$.

For fixed other memberships compare the two agreement graphs with and without $b$. Adding an isolated $b$ and then its incident edges increases $m$. If $v\in A$, retain just the new edges $ob,bv$. After summing over the spin at $b$, these give an extra $ov$ coupling
$$
 j=\operatorname{artanh}(\tanh^2(2\beta))>0 .
$$
The old graph already contains $cv$. As its extra $ov$ coupling $t$ runs from $0$ to $j$, the derivative of $m$ is
$$
 \langle\sigma_c\sigma_v\rangle-
 \langle\sigma_o\sigma_c\rangle\langle\sigma_o\sigma_v\rangle .
$$
In the zero-field FK representation this is at least the probability that $c$ is connected to $v$ but $o$ is disconnected from them. This follows by adding and subtracting the probability that all three are connected and applying FK association to the two connections from $o$. Opening $cv$ and closing all edges incident to $o$ has probability at least $s_\beta>0$ by single-edge finite energy. The number and strengths of the forced bonds are uniformly bounded. Thus adding $b$ increases $m$ by at least $j s_\beta$ whenever $v\in A$.

There is a constant $p_\beta>0$ such that either membership of an individual folded site has conditional probability at least $p_\beta$ given all other memberships. Indeed, one original spin has both signs with probability at least $(1+e^{12\beta})^{-1}$ even after fixing all other original spins, including its reflected partner. FKG gives stochastic domination of the remaining $D$ memberships under $b\in D$ over their law under $b\in A$. Compare $m$ using the two choices of $b$ under the latter law, then use this domination for the decreasing observable with $b$ forced into $D$. It follows that
$$
 \mathbb E[m\mid b\in A]-\mathbb E[m\mid b\in D]\ge j s_\beta p_\beta,
 \qquad g-\mathbb E[m\mid b\in D]\ge j s_\beta p_\beta^2 .
$$
This proves (1), including $\mathbb E U=0$, and passes to the free-state limit.

## A zero-contact test of this part of the quartic split

Use nonzero nonnegative smooth probes $f,g_0$ in radius-$1/8$ balls centered at $2e_1$ and $4e_1$, and a nonzero nonnegative $h$ in the radius-$1/8$ ball at the origin. Take $o=x$, $c=x+e_2$, and choose any of the three other transverse nearest neighbors $s$ as the singleton of the old star quartic. The paired right-angle contribution before its fixed nonzero stencil coefficient is
$$
 R\sum_x h(ax)\langle\sigma_s X_a(f)\rangle\,
     \kappa_4(d,\sigma_x,\sigma_c,X_a(g_0)) .                      \tag{2}
$$
Here $s$ moves with $x$. Its true singleton profile is retained. Exchanging $f,g_0$ has the same sign. The two orientations have identical singleton site, so (1) applies directly to their difference. The pinned coefficient for these stencils is positive in its chosen orientation, including the contraction from degree six.

On any actual moment subsequence whose normalized displacement covariance $K$ has a nonzero positive radial Yukawa component and otherwise at most a contact term, the absolute value of (2) is between $c_{h,f,g_0}\chi_R$ and $C_{h,f,g_0}\chi_R$ for all sufficiently large cutoffs in the subsequence. To see the normalization, $u_R=A_R/R^3$. Uniformly on the support of $h$, $\langle\sigma_s X_a(f)\rangle/u_R\to(K*f)(ax)>0$ in the sense of uniform difference. Likewise $\langle d X_a(g_0)\rangle/(2a u_R)$ differs uniformly from $\partial_1(K*g_0)(ax)>0$ by $o(1)$. Move the shifts onto the smooth source and use convergence of the normalized two-point measures against translated smooth probes, uniform on a compact translation family by local mass bounds. The Yukawa kernel strictly decreases at every positive radius and the entire source lies on one side. Compactness gives strictly positive minima. The scale in (2) is $R^4 a u_R^2=\chi_R$. The [pinned nonsummable tangent construction](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/nonsummable-tangent.md) supplies such a subsequence under its stated baseline inputs. The finite-lattice inequality (1) uses none of the tangent inputs.

This isolates a genuine order-$\chi_R$ contribution where the requested Ward contact is zero. It is one placement in the old local quartic split, before adding the other placements, stencils, and connected responses. Its size quantifies the cancellation that a termwise estimate loses. It puts no lower bound on the full breaking term or on the new mesoscopic candidate.

## The full two-source kernel on the same fold

The fold also keeps the signs across the original quartic and sextic sectors. For $F=X_a(f)$ write $F=F_D+F_A$ after folding. The $D$ coefficients at $z$ are $(f(az)-f(a\theta z))/A_R$; on $A$ use the sum of these two samples, and on $H$ the single original sample. For $G=X_a(g_0)$ use the same convention. If $M$ is any odd polynomial of plane spins, conditional independence and spin flip give the exact identity
$$
 \langle d M F G\rangle
 =2\mathbb E\Big[\mathbf1_{b\in D}\big(
    \langle\sigma_b F_D\rangle_D\langle M G_A\rangle_A+
    \langle\sigma_b G_D\rangle_D\langle M F_A\rangle_A\big)\Big].       \tag{3}
$$
For the fixed-range centered score take $M=(\sigma_x-m_x^\parallel)/(1-(m_x^\parallel)^2)$, $m_x^\parallel=\tanh(\beta\sum_{c\sim_H x}\sigma_c)$. On $b\in D$, $x$ has precisely its plane neighbors in the agreement graph. Its one-site conditional identity makes $\langle M G_A\rangle_A=g_0(ax)/A_R$. For the bilinear flux divergence $d(\alpha\sigma_x+\gamma\sum_{c\sim_Hx}\sigma_c)$, the second factor is a linear combination of **two-point functions in this same agreement graph**. Thus for the residual of this bilinear candidate replace that factor in (3) by
$$
 \frac{g_0(ax)}{A_R}-\alpha\langle\sigma_x G_A\rangle_A
                  -\gamma\sum_{c\sim_H x}\langle\sigma_c G_A\rangle_A
$$
and exchange $f,g_0$ in the other summand. Signs follow the displayed convention for $d$. This gives one original-law estimate for the *whole* two-source residual of that choice of bilinear flux. The further degree-four/six flux corrections in the pinned multipole note must be included separately if that improved candidate is used. The disagreement and agreement factors share their random geometry; their product cannot be replaced by the product of their averages at Ward precision.
