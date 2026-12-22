# A cubic conditional score removes the sextic Ward defect

**Result.** In the original critical free state a mesoscopically averaged translation gives the same contacts in every fixed magnetic order. Its native breaking polynomial after subtraction of a bilinear flux has Wick degree four only. The candidate is the same for all tests on every magnetic moment subsequence. Its microscopic range grows, and its physical range tends to zero. The signed quartic response and the distributional bound for this same flux remain open.

## A conditionally centered cubic

Use the normalization and hypotheses of [the unit problem](../input/problem.md). Write $s_x=\sum_{|e|=1}\sigma_{x+e}$, $u=\tanh(2\beta_c)$, and
$$
c=\frac{u^2}{2(5-3u^2)},\quad p=\frac{u(15-4u^2)}{6(5-3u^2)},\quad
q=\frac{u^3}{24(5-3u^2)}.
$$
Substitution at $s=2,4,6$, oddness, and the value at zero give $(1+cs^2)\tanh(\beta_c s)=ps+qs^3$ on the entire local-field alphabet. Set
$$
P_x=(1+cs_x^2)\sigma_x-ps_x-qs_x^3,\qquad
w_x=(1+cs_x^2)\operatorname{sech}^2(\beta_c s_x),\qquad \bar w=\mathbb E w_x>0.
$$
For $A,B$ independent of the coordinate $\sigma_x$, the nearest-neighbor specification gives
$\mathbb E[P_x(A+\sigma_xB)\mid\sigma_{\ne x}]=w_x B$.

Choose a nonnegative, compactly supported smooth even bump on $\mathbb R^3$, invariant under the cubic group and with positive integral. Normalize its samples at $v/b$ to an even lattice probability $J_b(v)$. For index $\nu$ define
$$
k_b(v)=\tfrac12[J_b(v+e_\nu)-J_b(v-e_\nu)],\qquad
d_{b,x}=\sum_v k_b(v)\sigma_{x+v},\qquad L_x=\bar w^{-1}P_xd_{b,x}.
$$
Here $k_b(0)=0$, $\sum|k_b|\le C/b$, $\|k_b\|_\infty\le Cb^{-4}$, and its discrete first spatial differences are $O(b^{-5})$. Fix $b=\lfloor R^{27/29}\rfloor$ at large $R$. Moving the kernel onto a test function in the $x$ sum gives the **positive** centered derivative after division by $a=1/R$.

## Replacing the contact weight at the required normalization

Write $F_i=X_a(f_i)$, $u_R=A_R/R^3$, and $Z_x=Rd_{b,x}/u_R$. The finite-order Ising pairing bound from the [pinned multipole calculation](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/native-ward-multipole.md) gives, for fixed finite $t\ge 2$ and $|z|\le b$,
$$
\|Z_x\|_t\le C_t(R/b)^{5/2},\qquad
\|Z_{x+z}-Z_x\|_t\le C_t (|z|/b)(R/b)^{5/2}.
$$
In fact the variance upper bound for $d$ with absolute kernel is $C b^{-8} b^3 \chi_{Cb}$; use $Cb\le R$ eventually and monotonicity of the two-point mass (or fixed-factor box comparison). For increments replace the sup bound on the kernel by $C|z| b^{-5}$. The moments of each fixed smooth magnetic probe are uniformly bounded.

Choose $M$ so that $V_x=M\sum_{|e|=1}\sigma_{x+e}$ has $V_x\pm w_x$ increasing. FKG applied to pairs of these functions, with equal and opposite signs, gives
$|\operatorname{Cov}(w_x,w_y)|\le\operatorname{Cov}(V_x,V_y)$. Thus for a cube $D$ of side $\ell$, the normalized centered block mean obeys
$$
\big\||D|^{-1}\sum_{x\in D}(w_x-\bar w)\big\|_2\le
 C\sqrt{\chi_{C\ell}/\ell^3}\le C\ell^{-1/2}
$$
by the infrared susceptibility bound. This argument uses the full Gibbs law, also for overlapping supports.

For a smooth weight $H$ of fixed compact support, freeze $H(ax) Z_x$ at one representative per such block in
$$
R^{-3}\sum_x H(ax)\mathbb E[(w_x-\bar w) Z_x\prod_{j\in I}F_j].
$$
The fixed source product is the same on every site. Hölder, boundedness of $w$, and the increment estimate bound the freezing error by $C(R/b)^{5/2}(\ell/b+\ell/R)$. The block-mean bound and Cauchy–Schwarz bound the frozen term by $C(R/b)^{5/2}\ell^{-1/2}$. Use whole cubes covering the support, extending $H$ by zero. Taking $\ell=\lfloor b^{2/3}\rfloor$ gives $O(R^{5/2} b^{-17/6})$.

Now expand $\prod F_i$ at $x$ as in the [pinned contact identity](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/exact-spin-ward-contact.md). Replacing the omitted-site products with the full ones, including higher collisions, costs at most $C R/\chi_R$ after $R\sum_x$ because $d,w$ are uniformly bounded. The singleton contribution has $H=hf_i$ and exact prefactor $R/A_R$ for $d$, i.e. $R^{-3}$ for $Z$. The preceding bound replaces $w$ by its mean. For the constant weight the shift of $d$ onto $H$ gives $D_a(J_b*H)$ with samples at physical offsets $av$. Its error from $\partial_\nu H$ in sup norm on a fixed compact is $O((b/R)^2+R^{-2})$ by symmetry and Taylor expansion. Apply the magnetic pairing bound for this last replacement. Consequently
$$
R\sum_x h(ax)\,\mathbb E[L_x\prod_i F_i]
=\sum_i\mathbb E[X_a(\partial_\nu(h f_i))\prod_{j\ne i}F_j]
+O(R^{-4/29}+R/\chi_R).
$$
The constants may depend on the fixed probes and their number. The collision error vanishes for disjoint probes. The original lower susceptibility bound makes the general error vanish. Any fixed power $15/17<\alpha<1$ also works with $b\asymp R^\alpha$ and the corresponding two explicit errors. This contact argument does not impose scale invariance or an anomalous dimension.

## The same flux and its signed residual

Reduce spin squares before ordering. The degree of $P_xd_{b,x}$ is at most four, its spin parity is even, and it is odd under central inversion about $x$. Expand in the cumulant-Wick ordering of the original state; translations and inversion commute with it. Constants cancel. The homogeneous bilinear is an exact divergence. Indeed pair each centered pair $\{s,t\}$ with its inverse $\{-s,-t\}$, a translate by $-(s+t)$. Telescope along a coordinate path between their centers; the difference of the two Wick monomials is an explicit discrete divergence. Averaging paths under the little group of the displacement provides the associated cubic covariance. The coefficient $\ell^1$ sum of the bilinear is $O(1/b)$ since there are finitely many local cubic slots per displaced spin, contraction coefficients are bounded, and $\sum |k_b|=O(1/b)$. The telescoping costs at most $Cb$ in length. This gives an $O(1)$ coefficient budget per stress component, with support in a ball of radius $Cb$ lattice units. Ward scaling of the mixed flux itself still requires a bound on the **summed** insertion. Trace/mixing, full tensor symmetry, and compactness have not been concluded by this estimate.

For an explicit convention write $L_x=\sum_\mu(T_{x,\mu\nu}-T_{x-e_\mu,\mu\nu})+B_x$. With this choice one may fix the final stress sign when pairing the divergence with $h$ according to problem.md. $B_x$ is homogeneous Wick degree four, with coefficients inherited from the same $P,d$. For two magnetic probes its response is exactly a sum of the connected six-point cumulant and the two split terms $G\kappa_4$ for each possible singleton among four local slots (some displaced by up to $Cb$). The discrete Ward step now requires $R\sum h\,\mathbb E[B_x F G]=o(1)$ together with the mixed insertion bounds for this flux. No connected octic, $\kappa_6 G$, or $\kappa_4\kappa_4$ sector survives for this construction. The previous fixed-stencil split obstruction motivates testing differences at the actual point-splitting scale. It does not estimate this new signed quartic response.

The powered support is an analytic upper choice for a proven error estimate and can be optimized further. The method trades a growing microscopic support for the paid source contact at lower polynomial degree.
