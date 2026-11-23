# The critical flux response retains a Wick covariance of the same order

Status: an exact response identity and a uniform critical lower bound for the magnetic transfer slack. This tests using the critical finite-set criterion to close the signed target. The test identifies a required excess over an explicitly retained covariance; it does not prove that excess. No coupling-monotonicity claim for the fourth Ursell function is used.

## 1. Perturb only the same far square

Fix the same smooth nonnegative unit-mass far source \(M=M_R\), unperturbed critical state, and near geometry as in [smooth-readout-response](smooth-readout-response.md). For each fixed lattice scale, define
\[
\langle f\rangle_s
=\frac{\langle f\exp(s M^2/2)\rangle}
       {\langle\exp(s M^2/2)\rangle},\qquad s\ge0.
\tag{F1}
\]
Because \(M\) has finite support and \(|M|\le1\), this is a well-defined differentiable finite perturbation after the free thermodynamic limit. It adds only ferromagnetic dimensionless couplings \(s w_aw_b\) between distinct sites in the far support; the diagonal part is a constant. All near couplings stay at the prescribed \(\beta\).

Write \(t=\tanh\beta\). For \(x\) outside the far support and \(y\ne x\), the singleton version of the modified Simon inequality gives
\[
d_{xy}(s):=t\sum_{z\sim x}\langle\sigma_z\sigma_y\rangle_s
                 -\langle\sigma_x\sigma_y\rangle_s\ge0.
\tag{F2}
\]
The underlying finite-graph inequality is the one used in [Duminil-Copin–Tassion, Lemma 2.7](https://arxiv.org/pdf/1502.03050): its backbone proof uses nonnegative couplings and a cut around the root. For a singleton, its inner correlation is one. Adding bonds wholly outside that singleton leaves the six crossing coefficients exactly \(t\). Transitivity is needed for the global critical criterion, not for this finite-graph cut inequality. Passing through finite free volumes proves (F2) under (F1).

Let
\[
C_{xy}=\operatorname{Cov}(\sigma_x\sigma_y,M^2),\qquad
D_x^0=\tanh\!\left(\beta\sum_{z\sim x}\sigma_z\right)
                 -\frac16\sum_{z\sim x}\sigma_z,
\]
and put \(t_x^{\rm loc}=\operatorname{Cov}(A_x,M^2)\), where
\(A_x=1-\tanh^2(\beta\sum_{z\sim x}\sigma_z)\).
Direct differentiation, with the far source and all averaging coefficients held fixed, gives
\[
d'_{xy}(0)=\frac12\left[t\sum_{z\sim x}C_{zy}-C_{xy}\right].
\tag{F3}
\]
The conditional-spin identity, including its repeated-site term, is
\[
\left(I-\frac16\sum_{z\sim x}\right)C_{xy}
=\operatorname{Cov}(D_x^0\sigma_y,M^2)+{f1}_{\{x=y\}}t_x^{\rm loc}.
\]
Consequently
\[
\boxed{\displaystyle
-\frac12\operatorname{Cov}(D_x^0\sigma_y,M^2)
=\frac{d'_{xy}(0)-(6t-1)C_{xy}/2}{6t}
 +\frac12{f1}_{\{x=y\}}t_x^{\rm loc}.}
\tag{F4}
\]
For \(x=y\), (F3) remains a differentiation identity although the sign assertion (F2) is not made; \(C_{xx}=0\). This is the only diagonal exception.

## 2. The Green-weighted excess and its paid contact error

Use the unperturbed simple-walk weights of (S7) in the smooth-readout note:
\[
a_z=\sum_x\frac{\mu_x}{F_x}G_0(x,z),\qquad
F_y=\langle\sigma_yM\rangle,
\]
where \(\mu\) is uniform on the inner \(r\)-cell and \(G_0\) is killed at its threefold buffer. Define
\[
\mathcal C_R=\sum_{z,y}a_z\frac{\mu_y}{F_y}C_{zy}\ge0,
\]
\[
\mathcal F_R^\circ(s)
=\sum_{z\ne y}a_z\frac{\mu_y}{F_y}d_{zy}(s)\ge0.
\tag{F5}
\]
In (F5), \(a_z,F_y,\mu_y\) are frozen at \(s=0\). Differentiating them as well would add a different normalization response.

Summing (F4) proves the exact identity
\[
\boxed{\displaystyle
N_D^0
=\frac{(\mathcal F_R^\circ)'(0)-(6t-1)\mathcal C_R/2}{6t}
 +\mathcal E_R,}
\tag{F6}
\]
with
\[
\mathcal E_R
=\frac12\sum_y a_y\frac{\mu_y}{F_y}
\left[t_y^{\rm loc}+\frac16\sum_{w\sim y}C_{wy}\right].
\tag{F7}
\]
Indeed the omitted diagonal flux derivative is
\(d'_{yy}(0)=t\sum_{w\sim y}C_{wy}/2\). Adding it to the contact term gives exactly (F7).

Every term in the error is already controlled. The local-even bound from [common-green-response](common-green-response.md) gives
\(|t_y^{\rm loc}|\le C F_y^2\); GKS and Lebowitz give
\(0\le C_{wy}\le2F_wF_y\). On the SQ geometry \(F_w\asymp F_y\), hence
\[
|\mathcal E_R|
\le C\sum_{x,y}\mu_x\mu_yG_0(x,y)\le C/r.
\tag{F8}
\]
Thus both the repeated-site correction and deletion of the diagonal from the nonnegative Simon sum have been paid. All formulas hold under the same cell average used in the target.

The ordinary bounds give
\[
0\le\mathcal C_R\le2\sum_z a_zF_z\le Cr^2,
\qquad |(\mathcal F_R^\circ)'(0)|\le Cr^2.
\tag{F9}
\]
The last inequality follows from (F3), the same bound on \(C\), and uniform comparability of adjacent \(F\)'s. The response identity (S15) already bounds their difference in (F6) by a constant, up to its paid \(O(\rho^2)+O(r^{-1})\) error. Replacing the two terms separately by their positive or absolute bounds loses this cancellation.

In particular, a nonnegative derivative of the tilted flux, even if separately proved, would not give \(N_D^0>0\). A positive Green response requires the strict excess
\[
(\mathcal F_R^\circ)'(0)
>\frac{6t-1}{2}\mathcal C_R
\tag{F10}
\]
by an amount that remains positive in the desired fixed-ratio normalization. The covariance subtracted in (F10) cannot be discarded as an identity-channel term: \(C\) has already subtracted the same-pair identity, and contains the crossed Wick response itself.

## 3. A uniform positive magnetic slack in the actual critical model

The critical finite-set input is
\[
\varphi_{\beta_c}(S)=\sum_{u\in S,v\notin S}
\tanh(\beta_cJ_{uv})\langle\sigma_x\sigma_u\rangle_{S,\beta_c,0}\ge1
\]
for every finite \(S\ni x\); see [Duminil-Copin–Tassion, §2.2](https://arxiv.org/pdf/1502.03050). If the far support lies outside \(S\), the restricted free measure and every crossing coupling in this expression are unchanged by (F1). Therefore the free-set quantity itself has zero derivative with respect to \(s\). A nonzero response must come from a full-state quantity such as (F2), whose slack must be retained.

For the singleton this slack is uniformly positive, even at exact criticality. First,
\[
\tanh\beta_c\ge\frac15.
\tag{F11}
\]
An elementary proof is included to avoid any numerical critical input. In a finite free nearest-neighbor graph, remove a chosen self-avoiding source path from each high-temperature subgraph with odd boundary \(\{0,x\}\). The remaining edge set has even boundary and is disjoint from that path. Dropping the disjointness restriction bounds the correlation by the sum of path weights \(t^{|\gamma|}\). There are at most \(6\cdot5^{n-1}\) self-avoiding paths of length \(n\ge1\) from a lattice site, so for \(5t<1\), uniformly in the free volume,
\[
\chi\le1+\frac{6t}{1-5t}<\infty.
\]
GHS concavity bounds the finite-volume magnetization in a uniform positive field by that field times this zero-field susceptibility. Taking the volume limit, then the field to zero, gives no spontaneous magnetization whenever \(t<1/5\), proving (F11).

Define the full magnetic transfer gain for the **same smooth far source** by
\[
b_x=\frac{t_c\sum_{z\sim x}F_z}{F_x}.
\]
The proved smooth-readout estimate \(|L_0F_x|/F_x\le C/R^2\) now yields, uniformly on the actual critical SQ window,
\[
\boxed{\displaystyle
b_x=6t_c+O(R^{-2}),\qquad
b_x-1\ge\frac15-O(R^{-2}).}
\tag{F12}
\]
Thus the singleton magnetic comparison is not approaching equality as the observation scale grows. This is a statement about the actual prescribed critical model, not about a finite-graph example or a Coulomb-amplitude branch.

For an explicit normalized reading of (F3), put
\(\eta_{xy}=C_{xy}/(2F_xF_y)\) and
\(\pi_x(z)=F_z/\sum_{w\sim x}F_w\). Then
\[
\frac{d'_{xy}(0)}{F_xF_y}
=b_x\sum_{z\sim x}\pi_x(z)\eta_{zy}-\eta_{xy}.
\tag{F13}
\]
If the displayed even responses were to approach their crossed Wick upper endpoint one, the right side would approach \(b_x-1\), which stays strictly positive by (F12), while the desired Wick gap would vanish. Equation (F13) identifies this possibility algebraically; it does not assume a Gaussian scaling limit. A positive flux response can be supplied entirely by the crossed Wick part.

## 4. The attempted use of criticality and its exact failure

The attempt was to differentiate the critical finite-set criterion through the same distant square and use the resulting positive thermal response as a strict even-channel loss. For a free set avoiding the far support, that criterion is unchanged by the perturbation. For the full-state Simon comparison, differentiating the inequality without its slack is invalid: a nonnegative function with a positive value at zero need not have a nonnegative derivative there. Even granting such a derivative sign would leave the explicitly positive covariance term in (F6), with a coefficient bounded away from zero at criticality.

The remaining estimate on this line is precisely a lower bound for the **excess** in (F6), large enough for the fixed-ratio signed target. The thermodynamic limit, same-readout normalization, diagonal error, and critical magnetic slack have all been specified. The finite-response estimate in [quadratic-tilt-response](quadratic-tilt-response.md) controls a finite perturbation after first combining the common-Green endpoint identity; it does not give a sign to this excess. The numerical-free lower bound on the singleton slack is not itself a critical-only phenomenon: similar slack occurs at subcritical parameters with sufficiently large coupling. Exact criticality is needed for the uniform SQ comparison on arbitrarily large windows and for its physical weight. No new small error arises from choosing \(r/R\to0\); \(\rho>0\) is fixed before \(R\to\infty\). Below criticality the identities still hold, while the variance-normalized physical weight at \(R\gg\xi_\beta\) is cut off as in the prior note. Simultaneously changing \((r,R)\) changes the far source and has not been turned into an iteration.
