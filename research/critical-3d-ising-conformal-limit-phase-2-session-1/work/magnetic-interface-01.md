# Reflection cuts, odd covariance dissipation, and the explicit pressure boundary cost

Date: 2026-10-27 (America/Los_Angeles). Eighth exploration batch, starting from main e6ef4ca8908ab62ccd4ea3d8b1d43c5f9724740e. The root AGENTS.md, the complete unit ENTRY.md, and the two input documents were reread. Other units and frozen Phase 1 remain read-only. This is a forward author derivation, without an independent-review or historical-priority claim.

## 1. Result and relation to the missing pressure-scale bound

Parallel session 2's [bond-response.md](https://github.com/TheorySwampland/ising-model-cache/blob/e6ef4ca8908ab62ccd4ea3d8b1d43c5f9724740e/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/bond-response.md), read in full, separates each reflection-symmetric interface energy response into a positive explicit magnetic-resolvent contribution and a positive collective contribution. Its periodic weakened-plane interpolation leaves two estimates unpaid: a zero-field gradient-row budget for the explicit term, and a positive-field collective interface bound.

Here a different exact cutting path pays the explicit term. We cut free rectangular boxes through their middle reflection planes, one coordinate at a time, and sum the resulting identities over dyadic scales. The inputs are the already proved finite-graph signed fourth-form projection inequality, the magnetic inverse decomposition, ordinary GKS/GHS, and the critical zero-field infrared estimate in the original homogeneous infinite-volume state.

For a rectangular box split into two reflected halves by a face of area \(A\), let its bridge couplings be \(s\beta_c\), \(0\le s\le1\), and let \(G_s\) be its actual zero-field covariance. If \(q_e=\mathbf e_x-\mathbf e_{\theta x}\) for a crossing bond and \(m\) is the half-width in the normal direction, then
\[
\boxed{
\int_0^1\sum_{e\ {\rm crossing}}\|G_sq_e\|_2^2\,ds
\le C A\log(2+m).
}
\tag{RC1}
\]
The norm includes all vertices of the finite box. No translation-invariant infrared multiplier is assigned to \(G_s\).

For the actual critical pressure increment \(P(h)\), and the isolated free cube log partition ratio \(F_L^{\rm f}(h)\), the dyadic construction gives positive quantities \(\mathcal A_L(h)\) and \(\mathcal K_L(h)\) with
\[
\boxed{
P(h)-\frac{F_L^{\rm f}(h)}{L^3}
=\mathcal A_L(h)+\mathcal K_L(h),\qquad
0\le\mathcal A_L(h)
\le C P(h)\frac{\log(2+L)}L.
}
\tag{RC2}
\]
Both are convergent sums of explicitly defined finite-box contributions. The first contains the diagonal magnetic inverse term; the second retains the true collective covariance remainder on the specified cutting graphs. Thus at \(L\) comparable to \(P(h)^{-1/3}\), the explicit term is negligible relative to \(P(h)\).

The remaining collective estimate is not proved here. Section 6 gives a sufficient weighted dyadic bound involving only that term, and Section 7 identifies the scale escape which pressure-normalized collapse would force in its positive budget. This advances one of the two interface estimates without claiming pressure noncollapse or a non-Gaussian limit.

## 2. A finite reflection graph and its odd covariance

Let a finite vertex set be the disjoint union \(H\sqcup\theta H\), where \(\theta\) is an involution without fixed vertices. Internal nonnegative couplings on the two halves are reflected copies. The only bridges are
\[
\{x,\theta x\},\quad x\in F\subset H,\qquad
J_{x,\theta x}(s)=sJ_x,\quad J_x>0.
\]
All other couplings are held fixed as \(s\) changes. Start at zero field, and denote its covariance by \(G_s\). Finite couplings give full spin support, so its restriction to every nonzero coefficient subspace is positive definite.

Let \(\mathcal O\) be the odd coefficient subspace,
\[
r_{\theta x}=-r_x,\qquad
Z_r=\sum_zr_z\sigma_z,\qquad
g_z=\operatorname{Cov}_s(Z_r,\sigma_z).
\]
Reflection invariance gives \(g_{\theta x}=-g_x\). Write
\[
q_x=\mathbf e_x-\mathbf e_{\theta x},\qquad
\rho_x(s)=E_s[\sigma_x\sigma_{\theta x}]\in[0,1).
\]

The frozen signed projection theorem applies to arbitrary signed \(Z_r\):
\[
-\kappa_{4,s}(Z_r,Z_r,\sigma_x,\sigma_{\theta x})
\ge
\frac{2\rho_x}{1-\rho_x^2}
\bigl(g_x^2+g_{\theta x}^2-2\rho_xg_xg_{\theta x}\bigr)
=\frac{4\rho_x}{1-\rho_x}g_x^2.
\tag{RC3}
\]
At \(\rho_x=0\) use the continuous zero value. This is the old theorem, not an extension of entrywise GHS to a signed statement.

Differentiating the actual variance with respect to one bridge coupling gives, at zero field,
\[
\begin{aligned}
\partial_{J_{x,\theta x}}\operatorname{Var}_s Z_r
&=\operatorname{Cov}_s(Z_r^2,\sigma_x\sigma_{\theta x})\\
&=\kappa_{4,s}(Z_r,Z_r,\sigma_x,\sigma_{\theta x})
  +2g_xg_{\theta x}\\
&\le-2\frac{1+\rho_x}{1-\rho_x}g_x^2\\
&=-\frac12\frac{1+\rho_x}{1-\rho_x}
       \operatorname{Cov}_s(Z_r,\sigma_x-\sigma_{\theta x})^2.
\end{aligned}
\tag{RC4}
\]
In particular the derivative is nonpositive on the entire odd subspace. A signed test is essential: its two bridge covariances have opposite signs.

Since \(G_s\) commutes with reflection, \(G_sq_x\in\mathcal O\). Summing (RC4) over the bridges proves the operator inequality on \(\mathcal O\):
\[
\boxed{
-\partial_s(G_s|_{\mathcal O})
\succeq
\frac12\sum_{x\in F}J_x
 \frac{1+\rho_x(s)}{1-\rho_x(s)}
 |G_sq_x\rangle\langle G_sq_x|
\succeq
\frac12\sum_{x\in F}J_x
 |G_sq_x\rangle\langle G_sq_x|.
}
\tag{RC5}
\]
All operators here are on finite Euclidean coefficient spaces. This is a bond interpolation in a reflection-symmetric graph, distinct from the earlier magnetic-field covariance interpolation.

### 2.1 An actual surface resolvent bound

Use the unitary identification \(U:\mathbb R^H\to\mathcal O\) given by
\[
U\mathbf e_x=q_x/\sqrt2,\qquad C_s^-=U^{\mathsf T}G_sU.
\]
Then \(U^{\mathsf T}G_sq_x=\sqrt2C_s^-\mathbf e_x\). Multiplication of (RC5) by the inverse on both sides, together with differentiation of the matrix inverse, gives
\[
\partial_s(C_s^-)^{-1}
\succeq
\sum_{x\in F}J_x
\frac{1+\rho_x(s)}{1-\rho_x(s)}
|\mathbf e_x\rangle\langle\mathbf e_x|.
\]
At \(s=0\) the two halves are independent and \(C_0^-=G_H\), their common covariance. Hence
\[
\boxed{
C_s^-\preceq
\left[
G_H^{-1}
+\sum_{x\in F}
J_x\!\int_0^s\!\frac{1+\rho_x(u)}{1-\rho_x(u)}\,du\,
|\mathbf e_x\rangle\langle\mathbf e_x|
\right]^{-1}
\preceq
\bigl[G_H^{-1}+s\,\operatorname{diag}_F(J_x)\bigr]^{-1}.
}
\tag{RC6}
\]
Here \(\operatorname{diag}_F(J_x)\) is zero off the interface vertices. No inverse of an infinite critical covariance is taken.

### 2.2 The trace pays an integrated gradient budget

Taking the trace of (RC5) and integrating gives
\[
\frac12\int_0^1\sum_{x\in F}J_x\|G_sq_x\|_2^2\,ds
\le\operatorname{Tr}_{\mathcal O}(G_0-G_1).
\]
Let \(\Theta\) be the coefficient permutation induced by \(\theta\).
The odd projection is \((I-\Theta)/2\), while
\(\operatorname{Tr}G_s=|H\sqcup\theta H|\). Therefore
\[
\operatorname{Tr}_{\mathcal O}G_s
=|H|-\sum_{x\in H}G_s(x,\theta x).
\]
The cross-half correlations vanish at \(s=0\). Consequently
\[
\boxed{
\int_0^1\sum_{x\in F}J_x\|G_sq_x\|_2^2\,ds
\le2\sum_{x\in H}G_1(x,\theta x).
}
\tag{RC7}
\]
The trace involves only correlations between a site and its reflection in the fully restored finite graph. This is why an infrared estimate in the original homogeneous model suffices for the rectangular application.

### 2.3 Nonnegative reflection-invariant fields

There is also a finite-field version of (RC5)--(RC6). Give the physical spins nonnegative fields \(h_x=h_{\theta x}\). Add one free ghost spin \(\tau\) with couplings \(h_x\sigma_x\tau\). This is a zero-field ferromagnet, and reflection fixes the ghost. An odd physical source has no ghost coefficient and has mean zero under \(\tau=+1\), by spatial reflection.

For physical vertices, the ghost model's raw covariance is \(E_h[\sigma_x\sigma_y]\). On \(\mathcal O\) it equals the connected covariance \(C_{s,h}\), since the mean vector is reflection even. Also
\[
E_{\rm ghost}[Z_r\sigma_x]
=\operatorname{Cov}_{s,h}(Z_r,\sigma_x).
\]
Thus the same zero-field proof gives (RC5)--(RC6) with the odd restriction of \(C_{s,h}\), with \(G_H\) replaced by the half-graph connected covariance at its specified field, and with \(\rho_x(s)=E_{s,h}[\sigma_x\sigma_{\theta x}]\).

The corresponding trace identity is
\[
\boxed{
\int_0^1\sum_{x\in F}J_x\|C_{s,h}q_x\|_2^2\,ds
\le2\sum_{x\in H}
 \left[E_{1,h}(\sigma_x\sigma_{\theta x})-m_{H,h}(x)^2\right].
}
\tag{RC8}
\]
The initial raw cross correlation is \(m_{H,h}(x)^2\), not zero. The right side is nonnegative. This extension does not compare the field and zero-field bond derivatives with each other, and is not used to replace the collective term below by a diagonal one.

## 3. Critical rectangular boxes: proof of the logarithmic budget

Take
\[
\Lambda=\{1,\ldots,2m\}\times
        \{1,\ldots,n_2\}\times\{1,\ldots,n_3\},
\]
with free boundary, all internal couplings \(\beta_c\), and reflection
\(\theta(x_1,x_2,x_3)=(2m+1-x_1,x_2,x_3)\).
Only the \(A=n_2n_3\) bonds between the two middle layers are varied.
All have \(J_x=\beta_c\).

At \(s=1\) this is the ordinary finite critical free rectangular box. GKS comparison with increasing homogeneous free boxes gives
\[
0\le G_1(x,\theta x)
\le G_\infty(x-\theta x)
\le \frac{C_{\rm IR}}{1+|x-\theta x|}.
\tag{RC9}
\]
Only the last covariance is the translation-invariant original critical covariance. The last inequality is the already adopted pointwise critical infrared bound.

If \(d=m+1-x_1\) is a site's depth measured from the middle plane in the left half, its reflected distance is \(2d-1\). Each layer contains \(A\) sites. Therefore
\[
\sum_{x\in H}G_1(x,\theta x)
\le C_{\rm IR}A\sum_{d=1}^m\frac1{2d}
\le C A\log(2+m).
\]
Insert this in (RC7) to obtain (RC1). There is no requirement that the two tangential side lengths equal \(2m\).

For clarity, the improvement from a volume bound to the displayed logarithm comes from the exact odd trace. A bound by \(\operatorname{Tr}G_0=|\Lambda|\) would give only \(O(Am)\), which would not pay the relative boundary error needed below. The reflected distances in (RC9) preserve the depth dependence.

## 4. Paying the explicit magnetic term on one cut

Fix a uniform physical field \(h>0\). On the same finite interpolation graph let \(C_{s,h}\) be its connected covariance and \(m_x(s,h)\) its means. The inherited magnetic inverse identity is
\[
C_{s,h}^{-1}=G_s^{-1}+\mathsf D_{s,h}+\mathsf R_{s,h},
\qquad \mathsf R_{s,h}\succeq0,
\]
\[
(\mathsf D_{s,h})_{xx}
=\int_0^h\frac{2m_x(s,u)}{1-m_x(s,u)^2}\,du.
\tag{RC10}
\]
GKS compares the finite weakened graph with the homogeneous infinite model:
\(m_x(s,u)\le M(u)\). Thus, putting
\[
\mathfrak d(h)=\int_0^h\frac{2M(u)}{1-M(u)^2}\,du,
\]
one has
\[
0\preceq\mathsf D_{s,h}\preceq\mathfrak d(h)I,\qquad
\mathfrak d(h)\le\frac{2P(h)}{1-M(h)^2}\le C P(h).
\tag{RC11}
\]
The last constant is uniform for all sufficiently small \(h\), by the adopted continuity \(M(h)\to0\). The pressure convention is \(P'(h)=M(h)\), \(P(0)=0\).

Define the two actual covariance losses
\[
\mathsf A_{s,h}
=G_s-(G_s^{-1}+\mathsf D_{s,h})^{-1},\qquad
\mathsf B_{s,h}
=(G_s^{-1}+\mathsf D_{s,h})^{-1}-C_{s,h}.
\tag{RC12}
\]
Both are positive semidefinite. The elementary finite-matrix resolvent inequality gives
\[
0\preceq\mathsf A_{s,h}
\preceq G_s\mathsf D_{s,h}G_s
\preceq\mathfrak d(h)G_s^2.
\tag{RC13}
\]
For example, conjugate by \(G_s^{1/2}\) and use
\(I-(I+T)^{-1}\preceq T\) for \(T\succeq0\).

For each bridge \(e=\{x,\theta x\}\), reflection gives equal means at its endpoints. Hence its pressure derivative is exactly
\[
\begin{aligned}
E_e(s,h)
&=E_{s,h}[\sigma_x\sigma_{\theta x}]
  -E_{s,0}[\sigma_x\sigma_{\theta x}]\\
&=\tfrac12\langle q_e,(G_s-C_{s,h})q_e\rangle\\
&=A_e(s,h)+K_e(s,h),
\end{aligned}
\]
\[
A_e=\tfrac12\langle q_e,\mathsf A_{s,h}q_e\rangle\ge0,\qquad
K_e=\tfrac12\langle q_e,\mathsf B_{s,h}q_e\rangle\ge0.
\tag{RC14}
\]
The equal-mean property is used in this identity. In a graph without it an extra squared mean-difference term would appear.

For a finite box \(D\), let
\(F_D^{\rm f}(h)=\log Z_D^{\rm f}(h)-\log Z_D^{\rm f}(0)\).
The actual one-cut identity is
\[
F_\Lambda^{\rm f}(h)-2F_H^{\rm f}(h)
=a_\Lambda(h)+k_\Lambda(h),
\]
\[
a_\Lambda(h)=\beta_c\int_0^1\sum_{e\ {\rm crossing}}A_e(s,h)\,ds,
\qquad
k_\Lambda(h)=\beta_c\int_0^1\sum_{e\ {\rm crossing}}K_e(s,h)\,ds.
\tag{RC15}
\]
Indeed differentiate the log partition ratio with respect to \(s\), and use independence of the two halves at \(s=0\).

Equations (RC7), (RC9), and (RC13) pay its explicit part:
\[
\boxed{
a_\Lambda(h)
\le\frac{\beta_c\mathfrak d(h)}2
  \int_0^1\sum_e\|G_sq_e\|_2^2\,ds
\le C P(h) A\log(2+m).
}
\tag{RC16}
\]
This is a bound on the actual weakened graph along the entire cut, with its field and zero-field covariance retained.

There is also the earlier coarse bound on the sum of the two parts. Ordinary GKS/GHS imply
\[
0\le E_e(s,h)
=m_x(s,h)^2-[G_s(x,\theta x)-C_{s,h}(x,\theta x)]
\le M(h)^2.
\]
Consequently
\[
0\le a_\Lambda(h)+k_\Lambda(h)
\le \beta_c A M(h)^2.
\tag{RC17}
\]
The improvement in (RC16) is specific to the explicit component. No analogous \(O(P(h))\) upper bound is inferred for \(K_e\).

## 5. An exact dyadic decomposition of the pressure boundary cost

Fix an integer \(L\ge1\), put \(\ell_j=2^jL\), and write
\[
f_L(h)=F_{[1,L]^3}^{\rm f}(h)/L^3.
\]
Inside a cube of side \(\ell_j\), first cut its first coordinate into halves, then cut each resulting rectangle in its second coordinate, and finally cut each of the four resulting rectangles in its third coordinate. Every individual cut satisfies Sections 2--4, with normal half-width \(\ell_j/2\).

The three types of parent rectangles are
\[
D_{j,1}=(\ell_j,\ell_j,\ell_j),\quad
D_{j,2}=(\ell_j/2,\ell_j,\ell_j),\quad
D_{j,3}=(\ell_j/2,\ell_j/2,\ell_j).
\]
Coordinates in this notation denote side lengths. There are respectively \(1,2,4\) copies, and the cut directions are respectively \(1,2,3\). Denote their one-cut quantities by \(a_{j,r},k_{j,r}\), and set
\[
\alpha_j(h)
=\ell_j^{-3}(a_{j,1}+2a_{j,2}+4a_{j,3}),\qquad
\kappa_j(h)
=\ell_j^{-3}(k_{j,1}+2k_{j,2}+4k_{j,3}).
\tag{RC18}
\]
These quantities are nonnegative. The finite free energies telescope exactly:
\[
\boxed{
f_{\ell_j}(h)-f_{\ell_{j-1}}(h)
=\alpha_j(h)+\kappa_j(h).
}
\tag{RC19}
\]
The total crossing area in one parent cube is \(3\ell_j^2\). Equations (RC16)--(RC17) therefore give
\[
\alpha_j(h)\le
C P(h)\frac{\log(2+\ell_j)}{\ell_j},
\qquad
0\le\kappa_j(h)\le\alpha_j(h)+\kappa_j(h)
\le\frac{3\beta_cM(h)^2}{\ell_j}.
\tag{RC20}
\]

At fixed \(h>0\), the thermodynamic free-box pressure limit is
\(f_{\ell_n}(h)\to P(h)\).
Summing (RC19) and passing to that limit defines two separate convergent positive series
\[
\mathcal A_L(h)=\sum_{j\ge1}\alpha_j(h),\qquad
\mathcal K_L(h)=\sum_{j\ge1}\kappa_j(h).
\]
Their individual convergence follows from positivity and the bounded total sum; it does not require extracting two unrelated limsups. We obtain
\[
P(h)-f_L(h)=\mathcal A_L(h)+\mathcal K_L(h).
\tag{RC21}
\]
Moreover
\[
\sum_{j\ge1}\frac{\log(2+2^jL)}{2^jL}
\le C\frac{\log(2+L)}L.
\]
This proves (RC2). For later use the tail also obeys
\[
\boxed{
0\le\sum_{j>J}[\alpha_j(h)+\kappa_j(h)]
=P(h)-f_{2^JL}(h)
\le\frac{3\beta_cM(h)^2}{2^JL},
\qquad J\ge0.
}
\tag{RC22}
\]

The old periodic weakened-plane quantity in BR20 has not been estimated by substitution. We have changed the interpolation path while retaining exactly the same free-box pressure boundary deficit. The gain is that every individual graph on the new path has the reflection needed for the trace identity.

## 6. A sufficient collective bound after the explicit term has been paid

It is useful to retain a concrete interface average. For an even cube side \(\ell\), use the three rectangular cuts of Section 5 and define
\[
\overline K_\ell(h)
=\frac1{3\ell^2}
 \sum_{r=1}^3 n_r
 \int_0^1\sum_{e\in F_r}K^{(r)}_e(s,h)\,ds,
\qquad (n_1,n_2,n_3)=(1,2,4).
\tag{RC23}
\]
The denominator is the total crossing area, and the coupling factor \(\beta_c\) is not included in this definition. Then
\[
\boxed{
\mathcal K_L(h)
=\frac{3\beta_c}{L}
 \sum_{j\ge1}2^{-j}\overline K_{2^jL}(h).
}
\tag{RC24}
\]
These are finite free rectangular graphs with one middle plane being restored. They are not homogeneous infinite graphs and not the periodic multi-plane graphs in BR17.

A sufficient remaining estimate is
\[
\boxed{
\sum_{j\ge1}2^{-j}\overline K_{2^jL}(h)
\le C_*P(h)^{2/3},
\qquad
L\ge P(h)^{-1/3},\quad h\downarrow0.
}
\tag{RC25}
\]
It is enough that this bound hold along the field sequence under consideration. A uniform bound on every individual \(\overline K_\ell\) would imply (RC25), but is stronger than this weighted condition. No assertion that (RC25) holds is made.

To check its consequence, fix \(r\) large and set
\[
R_P(h)=P(h)^{-1/3},\qquad L_r(h)=\lceil rR_P(h)\rceil.
\]
Equations (RC2), (RC24), and (RC25) give
\[
0\le1-\frac{f_{L_r(h)}(h)}{P(h)}
\le C\frac{\log(2+L_r(h))}{L_r(h)}
+\frac{3\beta_cC_*}{L_r(h)P(h)^{1/3}}
\le o(1)+\frac{3\beta_cC_*}{r}.
\tag{RC26}
\]
Choose \(r\) so that the last fixed term is below \(1/4\). Then eventually
\[
F_{[1,L_r(h)]^3}^{\rm f}(h)
\ge\tfrac12 L_r(h)^3P(h).
\tag{RC27}
\]

This gives an actual-state variance lower bound. Adding the exterior ferromagnetic bonds increases the positive-source partition ratio, so if \(S_D=\sum_{x\in D}\sigma_x\) in the prescribed infinite free state,
\[
F_D^{\rm f}(h)
\le\log E_\mu e^{hS_D}
\le\tfrac12h^2\operatorname{Var}_\mu S_D.
\tag{RC28}
\]
The last inequality is the usual zero-field GHS Gaussian bound. Thus (RC27) forces
\[
h^2\operatorname{Var}_\mu S_{[1,L_r(h)]^3}
\ge L_r(h)^3P(h)\ge r^3.
\tag{RC29}
\]
A fixed smooth nonnegative physical bump \(\psi_r\), equal to one on a neighborhood of \([0,r]^3\), dominates this box source for all small \(h\). Covariance nonnegativity therefore transfers (RC29) to
\[
X_{h,r}=h\sum_x\psi_r(x/R_P(h))\sigma_x.
\]

### 6.1 Conditional consequence at the already existing endpoint records

For clarity, the non-Gaussian consequence below still has the unpaid collective hypothesis (RC25). The existing endpoint records satisfy
\[
A(h)=A_*(h),\qquad
A(h)=P(h)/h^{4/3},\qquad
A_*(h)=\sup_{u\ge h}P(u)/u^{4/3}.
\]
Their existence at arbitrarily small fields and the corresponding source pressure bounds are prior session-2 results.

The arbitrary positive-source pressure comparison, already used in pressure-length, gives for the fixed bump
\[
\log E e^{tX_{h,r}}\le C_r|t|^{4/3}
\qquad (|t|\ge1)
\tag{RC30}
\]
at those records. At \(t=1\), the same comparison and
\(E\cosh X\ge1+EX^2/2\) give a uniform upper bound on its variance. Equations (RC27)--(RC29) give a strictly positive lower bound \(v_r\), depending only on the chosen physical bump and the collective bound.

The old Lee--Yang lower inequality is
\[
\log E e^{tX}\ge\tfrac12(\operatorname{Var}X)t^2
-\tfrac1{24}[-\kappa_4(X)]t^4.
\]
Choose once and for all \(t_r\ge1\) such that
\(v_rt_r^2/2\ge2C_rt_r^{4/3}\). Subtraction from (RC30) yields
\[
\boxed{
-\kappa_4(X_{h,r})\ge6v_r/t_r^2>0.
}
\tag{RC31}
\]
Consequently the already bounded source family has a non-Gaussian scalar subsequential limit along those records. Uniform higher moments follow from the same positive-source variance bound and the Ising pairing inequality, so the fourth cumulant passes to a subsequence.

The usual pressure-family tightness can also be recovered directly: cover physical space by unit boxes, bound each positive box source using its pressure comparison and the cosh inequality, and use the \(L^2\) triangle inequality with a summable Schwartz envelope. This bounds the variance of every signed Schwartz test by one fixed Schwartz seminorm. The pairing inequality applied to absolute coefficients gives all higher moment bounds. Nuclear-space tightness and moment passage then produce field subsequences, and (RC31) makes them non-Gaussian on the fixed test \(\psi_r\).

This conditional construction does not select a fixed pure-power normalizer or prove uniqueness, Euclidean rotation invariance, or special conformal covariance. Its purpose is to show exactly what the single remaining collective interface estimate would buy.

## 7. A positive scale budget and the escape forced by collapse

There is an exact positive probability on the dyadic scale index. For fixed \(h,L\), define
\[
\omega_{h,L}
=\frac{f_L(h)}{P(h)}\delta_0
+\sum_{j\ge1}\frac{\alpha_j(h)+\kappa_j(h)}{P(h)}\delta_j.
\tag{RC32}
\]
All coefficients are nonnegative, and (RC21) shows that their sum is one. Its cumulative distribution is particularly simple:
\[
\boxed{
\omega_{h,L}(\{0,\ldots,J\})
=\frac{f_{2^JL}(h)}{P(h)},\qquad J\ge0.
}
\tag{RC33}
\]
The contribution of all explicit magnetic-resolvent terms is at most
\[
\sum_{j\ge1}\frac{\alpha_j(h)}{P(h)}
\le C\frac{\log(2+L)}L.
\tag{RC34}
\]
Thus at \(L=L_r(h)\) it vanishes, uniformly along the small-field tail.

Suppose a sequence of pressure-normalized actual fields collapses in the sense that
\[
\operatorname{Var}_\mu
 \left(h\sum_x f(x/R_P(h))\sigma_x\right)\longrightarrow0
\tag{RC35}
\]
for every fixed nonnegative compact smooth \(f\).
For each fixed \(J\), choose one such \(f\) equal to one on a neighborhood of the physical box \([0,2^Jr]^3\). Equation (RC28) and positive covariance domination imply
\[
\frac{f_{2^JL_r(h)}(h)}{P(h)}\longrightarrow0.
\]
The denominator before dividing by box volume is
\((2^JL_r(h))^3P(h)\to(2^Jr)^3>0\), so no vanishing normalization is hidden here. Hence
\[
\boxed{
\omega_{h,L_r(h)}(\{0,\ldots,J\})\longrightarrow0
\quad\text{for every fixed }J.
}
\tag{RC36}
\]
Together with (RC34), collapse forces essentially all of this scale probability into the collective part and to dyadic indices tending to infinity.

Conversely, any fixed \(J\) and \(\epsilon>0\) for which
\[
\liminf\omega_{h,L_r(h)}(\{0,\ldots,J\})\ge\epsilon
\]
give a positive variance lower bound for a fixed physical bump, by the same calculation. On the endpoint records, (RC30)--(RC31) then give a non-Gaussian scalar tangent. In particular tightness of the probability family \(\omega_{h,L_r(h)}\) on the nonnegative integers would suffice. These are conditional implications, not an established tightness theorem.

The coarse bound (RC22) locates the remaining possible escape range:
\[
\boxed{
\omega_{h,L}(\{J+1,J+2,\ldots\})
\le\frac{3\beta_cM(h)^2}{2^JL\,P(h)}.
}
\tag{RC37}
\]
The known localization length \(M(h)^2/P(h)\) therefore cuts off the tail, but its ratio to the pressure length can diverge. This reproduces the earlier length mismatch with a positive decomposition into actual collective interface responses. It does not replace that mismatch by a fixed physical cutoff.

## 8. Connection to the concurrently published public current estimates

Before publication, main advanced to f307c1393ebfc9eb2462b236aa8788f599befbc0. Its session-2 *interface-gradient.md* and *interface-current.md* were both read in full. They provide two complementary, already proved ingredients which can be used on the finite rectangular path above. The present section credits those ingredients and records their application; it does not reclassify them as new finite-graph theorems.

### 8.1 A public switching proof of the scalar gradient budget

The concurrent interface-gradient note proves, on every finite reflection-symmetric zero-field ferromagnetic graph,
\[
\boxed{
|(G_sq_e)(z)|^2
\le\partial_{J_e}G_s(z,\theta z),
\qquad e=\{x,\theta x\}.
}
\tag{RC38}
\]
Its proof uses the public four-source switching bound
\(-U_4\le2\min\{G_{12}G_{34},G_{13}G_{24},G_{14}G_{23}\}\).
At the reflected tuple, the two crossed products are \(a^2,b^2\), so the bond derivative is at least
\(|a^2-b^2|\ge(a-b)^2\). Repeated labels are handled directly by \(\sigma_x^2=1\).

On the present single-plane interpolation, summing (RC38) over its bridges with weights \(J_x\) gives precisely a bound by
\(\partial_sG_s(z,\theta z)\). Sum over every vertex and integrate. The two halves are disconnected at zero bridge coupling, so this recovers (RC7), and hence (RC1), from public switching alone.

The simultaneous periodic path in that source has an unbounded normal observation range in its thermodynamic passage. Its paid normal window and its remaining far-normal tail were kept separate. The finite rectangular cuts here include their entire observation range at each stage, and the subsequent dyadic sum has the convergent area-to-volume weights in Section 5. Thus this application pays the full scalar gradient cost on our path. It does not prove the unweighted periodic-path condition BR22.

The stronger operator statement (RC5), its surface inverse bound (RC6), and the positive magnetic inverse decomposition still retain their separately stated signed-comparison input. The scalar statement (RC1) now also has the public alternative just described.

### 8.2 Near magnetic insertions have the target surface scale on every cut

The concurrent interface-current note proves on arbitrary finite ferromagnetic graphs the field derivative and its positive current-deletion representation. For our rectangle \(D\), an edge \(e=\{x,y\}\) on the cut, and field \(t>0\), set
\[
r(t)=\lceil P(t)^{-1/6}\rceil,\qquad
N_e(r)=B_r(x)\cup B_r(y).
\]
Split
\[
\partial_t E_e(s,t)
=\sum_z\operatorname{Cov}_{D,s,t}
  (\sigma_x\sigma_y,\sigma_z)
\]
into \(z\in N_e(r(t))\) and its complement. Both parts are nonnegative.

The already proved estimate IC15 applies uniformly to our graphs. To recall its payment, GHS gives the summand upper bound
\(m_y C(x,z)+m_x C(y,z)\), and these finite weakened covariances are bounded by the original critical zero-field covariance. Thus the near sum is at most \(CM(t)(1+r(t))^2\). Integration against the actual \(dP(t)=M(t)\,dt\) gives at most \(CP(h)^{2/3}\) per edge, uniformly in the rectangle and in \(s\). If the insertion radius exceeds the finite graph, the far contribution is simply empty.

Let \(\mathcal N_L(h)\) and \(\mathcal T_L(h)\) be the sums of these near and far positive contributions over the same cuts and the same dyadic volume weights as in Section 5, including the coupling factor \(\beta_c\). Then
\[
\boxed{
P(h)-f_L(h)=\mathcal N_L(h)+\mathcal T_L(h),\qquad
0\le\mathcal N_L(h)\le \frac{C P(h)^{2/3}}L.
}
\tag{RC39}
\]
This is a second positive decomposition of the same pressure boundary deficit. Its near/far classification is by magnetic insertion location, not by the diagonal/collective inverse split. Combining (RC21) and (RC39) gives the exact identity
\[
\mathcal K_L-\mathcal T_L=\mathcal N_L-\mathcal A_L,
\]
and therefore
\[
\boxed{
|\mathcal K_L(h)-\mathcal T_L(h)|
\le \frac{C P(h)^{2/3}}L
 +C P(h)\frac{\log(2+L)}L.
}
\tag{RC40}
\]
At \(L=\lceil rP(h)^{-1/3}\rceil\), these two remaining budgets agree up to a relative error at most \(C/r+o(1)\). In particular, collapse on every fixed physical bump would force the far-insertion budget to carry at least \(1-C/r-o(1)\) of the bulk pressure on this path. The near budget cannot account for that collapse at arbitrarily large fixed physical \(r\).

### 8.3 The remaining field-integrated deletion-survival quantity

We record the concrete positive quantity underlying \(\mathcal T_L\), keeping all field ranges. In the ghost-augmented current representation on a given cut graph \(G=(D,s)\), sample the cluster \(T\) from the two-current law with sources \(xz,\varnothing\), conditional on that cluster not reaching the ghost. The prior exact IC5--IC6 identity uses
\[
a_{G,t}(x,z;y)
=E\!\left[\frac{m_y^{G\setminus T}(t)}{m_y^G(t)}
       \,\middle|\,T\text{ is sampled by that ghost-free law}\right]
\in[0,1].
\]
It is set to zero when the connected covariance vanishes; the ratio is also zero if \(y\) was deleted. Then, for far insertions,
\[
\operatorname{Cov}_{G,t}(\sigma_x\sigma_y,\sigma_z)
=m_y C(x,z)a_{G,t}(x,z;y)
 +m_x C(y,z)a_{G,t}(y,z;x).
\]
All these quantities remain on the same actual finite weakened graph.

For an edge \(e=\{x,y\}\), let \(\delta_{G,t,e,x}(r)\) be the supremum of the first survival factor over \(z\notin N_e(r)\) with \(C(x,z)>0\), and define the reverse orientation similarly. Empty suprema are zero. Form the rectangular-cut average
\[
\overline\Gamma_\ell(r,t)
=\frac1{3\ell^2}\sum_{a=1}^3n_a\int_0^1ds
 \sum_{e=\{x,y\}\in F_a}
 \frac{m_x(s,t)m_y(s,t)}2
 [\delta_{G,t,e,x}(r)+\delta_{G,t,e,y}(r)],
\]
using the three rectangles and multiplicities of Section 5, and put
\[
\Gamma_L^{\rm dyad}(r,t)
=\sum_{j\ge1}2^{-j}\overline\Gamma_{2^jL}(r,t).
\]
The already used finite-graph concavity
\(t\sum_zC(x,z)\le m_x(t)\) and nonnegative Tonelli summation give
\[
\boxed{
\mathcal T_L(h)
\le\frac{6\beta_c}{L}
 \int_0^h\Gamma_L^{\rm dyad}(r(t),t)\,\frac{dt}{t}.
}
\tag{RC41}
\]
The right side is not declared finite without a further estimate; the actual left side is finite by (RC39).

Thus an explicit sufficient remaining target is
\[
\boxed{
\int_0^h
 \Gamma_L^{\rm dyad}(\lceil P(t)^{-1/6}\rceil,t)\,\frac{dt}{t}
\le C_*P(h)^{2/3},
\qquad L\ge P(h)^{-1/3}.
}
\tag{RC42}
\]
It would give the full boundary bound \(P(h)-f_L(h)\le C P(h)^{2/3}/L\), and hence the noncollapse and record non-Gaussian consequences in Section 6. It is weaker than requiring the corresponding pointwise bound at every intermediate field and every individual dyadic interface.

Condition (RC42) is unproved. Its integral includes all \(0<t\le h\), including fields whose pressure lengths exceed \(L\). The attenuation of \(m_xm_y\) near a weakened interface and the deletion-survival factor are both retained; replacing either by its homogeneous maximum would lose the mechanisms to be estimated. The new scalar noisy-channel results in retained-response-07 do not automatically control this growing collection of interface responses.

## 9. Source record and remaining scope

* The complete root guide, unit ENTRY.md, input/problem.md, and input/README.md were read for this batch. The target and its state prescription remain unchanged.
* Frozen Phase 1, [fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), blob 0737ca3d32e3fbb2078b86e61830b2560bdb92c7: the source was read in full in the preceding batch, and its Section 6 was reread for the present signed odd-source use. Formula (6.1), with arbitrary signed coefficients, supplies (RC3). The fixed-pair PSD sign alone already gives the weaker factor-one version of (RC5); the full projection theorem supplies the displayed factor \((1+\rho)/(1-\rho)\).
* [magnetic-inverse-01.md](magnetic-inverse-01.md) and [magnetic-inverse-02.md](magnetic-inverse-02.md): the earlier actual finite-graph magnetic inverse identity and its positive remainder are the input to (RC10)--(RC14). The odd-sector coupling interpolation in Section 2 is a new application in a different parameter.
* Parallel session 2, [bond-response.md](https://github.com/TheorySwampland/ising-model-cache/blob/e6ef4ca8908ab62ccd4ea3d8b1d43c5f9724740e/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/bond-response.md), blob 7afd3beed12515ee47208e273c20b6a7e9ffe489, read in full: BR14--BR23 identify the prior explicit/collective split and the two unproved periodic-interface conditions. We retain its actual finite-matrix split but change the cutting path. Its homogeneous thermal budget is not used as an interface upper bound.
* Parallel session 2, [pressure-length.md](https://github.com/TheorySwampland/ising-model-cache/blob/e6ef4ca8908ab62ccd4ea3d8b1d43c5f9724740e/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-length.md), blob 2a63dbe410b33380718f7dc0e7d8e961fac1d728, and [local-pressure-response.md](https://github.com/TheorySwampland/ising-model-cache/blob/e6ef4ca8908ab62ccd4ea3d8b1d43c5f9724740e/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/local-pressure-response.md), blob c9a104342b6061fb74a041ab988fa6f40a7a9049: read in full in the preceding batch, supplying the pressure-length conventions, arbitrary positive-source pressure comparison, record source bound, and the longer localization length. No new claim is made for these prior ingredients.
* Parallel session 2, [pressure-adaptive-scale.md](https://github.com/TheorySwampland/ising-model-cache/blob/e6ef4ca8908ab62ccd4ea3d8b1d43c5f9724740e/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-adaptive-scale.md), blob 82bbf6941e9dd5c7bf9e2417c7715f38928c8c53, read in full: its quantitative amplitude exclusion and variance-normalized tangents help locate the remaining pressure/variance mismatch. Its new iterated-logarithmic rate is not an input to the reflection-cut proof.

* Concurrent session 2, [interface-gradient.md](https://github.com/TheorySwampland/ising-model-cache/blob/f307c1393ebfc9eb2462b236aa8788f599befbc0/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/interface-gradient.md), blob 606a79065c67e59553b65329075d6984b3411573, and [interface-current.md](https://github.com/TheorySwampland/ising-model-cache/blob/f307c1393ebfc9eb2462b236aa8788f599befbc0/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/interface-current.md), blob 747ec2d6725a20d52edf0047a87ac8f7e7595919, both read in full before publication: IG5 supplies the public reflected-square derivative inequality, while IC5--IC7 and IC15 supply the exact current/cavity identity and the paid near-insertion cost. Section 8 applies these existing results to the present dyadic path. Their original periodic/free-exhaustion statements and unproved far criteria retain their own scopes.

The completed new result is (RC1)--(RC2), with the finite odd covariance dissipation and surface resolvent estimate (RC5)--(RC8) providing its original mechanism. Section 8 additionally pays a public-switching route to its scalar part and combines the concurrently proved near-insertion estimate with our dyadic decomposition. The remaining weighted collective bound (RC25), scale tightness after (RC36), and current-survival budget (RC42) are unproved alternatives for further work. They have not been counted as consequences of the explicit bound.

Reflection of the actual graph, the opposite signs of the odd-source covariances, and the trace over the odd subspace are indispensable to this proof. An arbitrary moving set of weakened bonds does not satisfy the same argument. Likewise no bound for the positive-field collective remainder follows merely by subtracting two inequalities for different fields.

At this stage the original non-Gaussian conformal-limit proposition remains open. The new contribution is a paid boundary component and a concrete residual collective estimate on simpler, fully specified interpolation graphs.
