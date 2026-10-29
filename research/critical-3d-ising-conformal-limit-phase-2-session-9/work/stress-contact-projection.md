# Heat-bath projection of the actual tensor and its quintic residual contact

Date: 2026-10-28 (America/Los_Angeles). Seventh exploration batch, starting from main d544628bd040d602f735c20fbd9ace3ccf9d4d3a. The unit entry and root guide were read in full. These are author-level exploratory derivations, without independent review or a claim of literature priority.

**Eighth-batch continuation.** [The complete linear stress reduction](stress-linear-reduction.md)
removes every conditional chaos of degree at least two in magnetic source
pairings, with error $O(a^{1/3})$ under M0. It identifies the integrated-center
linear response exactly and leaves an explicit zero-amplitude vector boundary
gate and a score of the actual decimated law. The trace contact and the raw
non-tightness results below remain in force; no signed stress estimate follows
from the reduction alone.


**Twelfth-batch continuation.** [Conditional stress noise](conditional-stress-noise.md)
gives the explicit Gaussian covariance of the complete one-parity
tensor and residual innovations and its next even-field correction.
For fixed nonzero compact tests, SN25--SN26 bounds probabilities
in intervals by \(C(1+r)a^{3/2}\) for the raw tensor and
\(C(1+ar)a^{3/2}\) for the raw residual, even after arbitrary
retained-measurable centering. The enlarged counterterm versions
there require bounded local coefficients; SP10/SP29 remain the
statements for the wider unbounded-strength classes.

## 1. Advance and scope

The preceding [translation-contact note][transport] already controls the complete magnetic-source action of the heat-bath score, including overlaps, with an $O(a^2)$ continuum-transport error. It leaves a specified raw tensor and its divergence residual unestimated. The [quadratic-anisotropy note][quadratic] proves a variance obstruction for a different scalar Hessian contact. Neither supplies the tensor projection below.

Here every symmetric tensor probe is kept on its actual vertex and plaquette grids. The new results are:

- Every nonzero smooth raw tensor probe is non-tight at its unnormalized lattice-sum convention, even after arbitrary nearest-neighbor energy counterterms and deterministic centering. This includes tracefree and nonzero compact strain probes.
- Replacing every spin pair in the tensor by the product of its two conditional means leaves an explicit finite trace contact in the magnetic response. The offdiagonal contact amplitudes cancel at the actual midpoints.
- The original divergence residual has a degree-five conditional chaos with variance of order $a^{-5}$ for a nonzero compact vector field. No conditional-degree-at-most-four counterterm cancels it. Its complete magnetic-source response nevertheless tends to zero, and it can be subtracted explicitly.
- The resulting Ward interface has a specified retained tensor, a specified lower conditional-degree residual, and trace coefficient $\beta_c\lambda_{q_0m_{2e_1}}$.

The remaining signed residual response is **not estimated**. Microscopic non-tightness is not a lower bound on magnetic response. The two explicit contact subtractions make that distinction concrete.

## 2. Actual tensor coefficients

All expectations are in the prescribed critical infinite-volume free state. Set

$$
m_x=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),\qquad
q_x=1-m_x^2,\qquad \xi_x=\sigma_x-m_x,\qquad
q_*=\operatorname{sech}^2(6\beta_c)>0.
\tag{SP1}
$$

For a real symmetric compact smooth tensor $h$, sample diagonals on vertices and offdiagonals on plaquette centers $z_{ij}(x)=a(x+(e_i+e_j)/2)$:

$$
\begin{aligned}
Q^0_{ii}(ax)&=\frac{\beta_c}{2}(1-\sigma_{x-e_i}\sigma_{x+e_i}),\\
Q^0_{ij}(z_{ij}(x))&=\frac{\beta_c}{2}
(\sigma_{x+e_i}\sigma_{x+e_j}-\sigma_x\sigma_{x+e_i+e_j}),\\
\mathcal T_a^0(h)&=\sum_{x,i}h_{ii}(ax)Q^0_{ii}(ax)
+2\sum_{x,i<j}h_{ij}(z_{ij}(x))Q^0_{ij}(z_{ij}(x)).
\end{aligned}
\tag{SP2}
$$

There is no additional $a^3$. Up to its deterministic constant, this is the pair polynomial $\sum_{\{u,v\}}c^h_{uv}\sigma_u\sigma_v$, with

$$
\begin{array}{c|c}
\{u,v\}&c^h_{uv}\\ \hline
\{x-e_i,x+e_i\}&-\beta_c h_{ii}(ax)/2\\
\{x+e_i,x+e_j\}&+\beta_c h_{ij}(z_{ij}(x))\\
\{x,x+e_i+e_j\}&-\beta_c h_{ij}(z_{ij}(x)).
\end{array}
\tag{SP3}
$$

All pairs have endpoints in one parity class and are nonadjacent. Each axial pair has a unique midpoint and each face diagonal a unique plaquette; there are no repeated pair entries between these rows.

Use the same normalization and magnetic sources as before:

$$
\Phi_a(f)=b_a\sum_xf(ax)\sigma_x,\qquad
H_z=\sum_{\ell=1}^nz_\ell f_\ell,\qquad X_{a,z}=\Phi_a(H_z).
\tag{SP4}
$$

Assume M0, $\mu[\Phi_a(\rho)^2]\le M$, on the declared mesh set, with fixed Schwartz tests. The inherited translated-box moment and entire-source envelopes are used. The previously adopted boundary-load consequence [MT3a][moderate] gives

$$
b_a^2\le C_\rho M a^{13/3}.
\tag{SP5}
$$

The qualitative fixed-local odd matching theorem in [QM3][matching] is another explicit input. No spin scaling limit or critical exponent is assumed.

## 3. Variance and probability obstruction for the raw tensor

Fix a parity $I$ and condition on $I^c$. The spins in $I$ are independent, with centered variables $\xi_u$ and variances $q_u\ge q_*$. The exact degree-two conditional projection is

$$
N^I_{a,2}(h)=\sum_{\{u,v\}\subset I}c^h_{uv}\xi_u\xi_v.
\tag{SP6}
$$

Distinct pair products are orthogonal, even when they share one endpoint. Any finite nearest-neighbor energy polynomial $K=\sum_{u\sim v}k_{uv}\sigma_u\sigma_v$ is affine in the unconditioned spins. Its coefficients may be arbitrary, mesh dependent, and have any finite support. Hence

$$
\operatorname{Var}\{\mathcal T_a^0(h)+K\}
\ge q_*^2\sum_{\{u,v\}\subset I}(c^h_{uv})^2.
\tag{SP7}
$$

The two parities partition the pair array. Choosing the larger squared coefficient sum proves

$$
\boxed{
\begin{aligned}
\operatorname{Var}\{\mathcal T_a^0(h)+K\}
&\ge\frac{q_*^2}{2}\sum_{\{u,v\}}(c^h_{uv})^2\\
&=\frac{\beta_c^2q_*^2}{8}\sum_{x,i}h_{ii}(ax)^2
+\beta_c^2q_*^2\sum_{x,i<j}h_{ij}(z_{ij}(x))^2.
\end{aligned}}
\tag{SP8}
$$

This is a tensor result, not the earlier scalar-Hessian floor. Its right side is positive for pure shear and tracefree diagonal probes.

### Uniform finite-degree fourth moments

For independent centered variance-one standardized spins $\eta_u$ whose original variances are at least $q_*$, any multilinear polynomial $F$ of degree at most $d$ satisfies

$$
\mathbb EF^4\le H_d(\mathbb EF^2)^2,\qquad
H_d=(4/\sqrt{q_*})^{4d}.
\tag{SP9}
$$

Here is a short proof sufficient for the conditional applications. One has $\mathbb E\eta^4\le4/q_*$ and $|\mathbb E\eta^3|^2\le\mathbb E\eta^4$. For $\lambda=\sqrt{q_*}/4$,

$$
\mathbb E(A+\lambda B\eta)^4
\le A^4+8\lambda^2A^2B^2+
\lambda^4\{\mathbb E\eta^4+2|\mathbb E\eta^3|^2\}B^4
\le(A^2+B^2)^2.
$$

This one-coordinate $L^2$ to $L^4$ noise contraction tensorizes by induction: apply it in one coordinate and use the triangle inequality in $L^2$ for the sum of squared coefficient functions before proceeding through the others. For $F=\sum_A f_A\eta_A$, apply the contraction to $\sum_A\lambda^{-|A|}f_A\eta_A$. Orthogonality proves (SP9), uniformly in every conditioned spin configuration.

For deterministic real $c$, the conditional polynomial $\mathcal T_a^0(h)+K-c$ has degree at most two, and its conditional second moment is at least the variance in (SP7). Conditional Paley--Zygmund therefore gives

$$
\boxed{
\mathbb P\!\left\{
|\mathcal T_a^0(h)+K-c|
\ge\frac{q_*}{2}
\left(\sum_{\{u,v\}}(c^h_{uv})^2\right)^{1/2}
\right\}\ge\frac1{4H_2}.}
\tag{SP10}
$$

For fixed nonzero $h$, the threshold is a positive constant times $a^{-3/2}$. Thus the raw observable is not tight, regardless of these counterterms. The statement also applies to the actual discrete strain of a nonzero compact smooth vector field: the sampled strain converges to the ordinary symmetric gradient, which cannot vanish identically for such a vector field. Differentiating the Killing equation gives zero second derivatives, and compact support then forces the vector field to vanish.

Composite contact counterterms and a projected insertion topology remain allowed.

## 4. Exact pairwise heat-bath replacement

Define the explicit finite-range tensor on the same grids:

$$
\begin{aligned}
Q^m_{ii}(ax)&=\frac{\beta_c}{2}(1-m_{x-e_i}m_{x+e_i}),\\
Q^m_{ij}(z_{ij}(x))&=\frac{\beta_c}{2}
(m_{x+e_i}m_{x+e_j}-m_xm_{x+e_i+e_j}).
\end{aligned}
\tag{SP11}
$$

Let $\mathcal T_a^m(h)$ use the contraction in (SP2). This translation-covariant replacement is not conditional expectation onto both parities at once, and it is not claimed to be tight.

The elementary pair expansion gives

$$
\boxed{\mathcal T_a^0(h)=\mathcal T_a^m(h)+L_a(h)+N_{a,2}(h),}
$$
$$
L_a(h)=\sum_{\{u,v\}}c^h_{uv}(m_u\xi_v+m_v\xi_u),\qquad
N_{a,2}(h)=\sum_{\{u,v\}}c^h_{uv}\xi_u\xi_v.
\tag{SP12}
$$

Both innovations have mean zero, so $\mu\mathcal T_a^m(h)=\mu\mathcal T_a^0(h)$ exactly. In one parity, the quadratic summands form the genuine orthogonal projection (SP6). The two parity projections need not be orthogonal. Their simultaneous subtraction is not claimed to remove all higher conditional chaos from $Q^m$.

For $t_u=b_aH_z(au)$, two-site conditional independence gives

$$
\mu[N_{a,2}(h)e^{X_{a,z}}]
=\sum_{\{u,v\}}c^h_{uv}\sinh t_u\sinh t_v\,
\mu[q_uq_v e^{X_{a,z}-t_u\sigma_u-t_v\sigma_v}].
\tag{SP13}
$$

Thus, uniformly on each fixed complex source ball,

$$
\boxed{|\mu[N_{a,2}(h)e^{X_{a,z}}]|
\le C_{h,f,T,M}b_a^2a^{-3}=O(a^{4/3}).}
\tag{SP14}
$$

Cauchy's formula supplies the same rate for every fixed source derivative. The large tensor variance in (SP8) is compatible with this vanishing response.

## 5. The linear innovation leaves only a trace contact

For distinct same-parity $u,v$, the local odd record $q_um_v$ is independent of $\sigma_u$. The exact Boolean identity gives

$$
\mu[m_v\xi_u e^{X_{a,z}}]
=\mu[q_um_v e^{X_{a,z}}
\{\sinh t_u\cosh t_u-\sigma_u\sinh^2t_u\}].
\tag{SP15}
$$

The braces equal $t_u+O(|t_u|^2)$ on bounded source balls. Summing the remainder with the actual coefficients yields

$$
\mu[L_a(h)e^{X_{a,z}}]
=b_a\sum_uH_z(au)\sum_{v:\{u,v\}\ {\rm in}\ (SP3)}
c^h_{uv}\,\mu[q_um_v e^{X_{a,z}}]
+O_{h,f,T,M}(b_a^2a^{-3}).
\tag{SP16}
$$

No coincident magnetic labels have been deleted.

Let $\lambda_O$ be the inherited local-odd projection coefficient, and set

$$
\alpha_{\rm ax}=\lambda_{q_0m_{2e_1}},\qquad
\alpha_{\rm dg}=\lambda_{q_0m_{e_1+e_2}}.
\tag{SP17}
$$

Translations and cubic symmetry give the common coefficients for all axial separations of length two and all face diagonals. Their positivity or explicit values are not assumed.

Apply fixed-local odd matching to the finitely many records in (SP16). The coefficient/source products, including their finitely many $O(a)$ shifts, form precompact Schwartz families. The inherited uniform matching and exponential source bounds give

$$
\mu[L_a(h)e^{X_{a,z}}]
=\mu[\Phi_a(H_zA_a^h)e^{X_{a,z}}]+o(1)+O(b_a^2a^{-3}),
\tag{SP18}
$$

where the projected sampled coefficient is exactly

$$
\begin{aligned}
A_a^h(y)={}&-\frac{\beta_c\alpha_{\rm ax}}2
\sum_i\{h_{ii}(y+ae_i)+h_{ii}(y-ae_i)\}\\
&+\beta_c\alpha_{\rm dg}\sum_{i<j}\big\{
h_{ij}(y+\tfrac a2(e_i-e_j))
+h_{ij}(y-\tfrac a2(e_i-e_j))\\
&\hspace{35mm}
-h_{ij}(y+\tfrac a2(e_i+e_j))
-h_{ij}(y-\tfrac a2(e_i+e_j))\big\}.
\end{aligned}
\tag{SP19}
$$

An endpoint $u$ belongs to two positively signed face diagonals with midpoints $a(u\pm(e_i-e_j)/2)$ and two negatively signed ones with midpoints $a(u\pm(e_i+e_j)/2)$. This proves the second row without moving a plaquette onto a vertex grid.

The symmetric shifts imply

$$
A_a^h=-\beta_c\alpha_{\rm ax}\operatorname{tr}h
-a^2\left\{
\frac{\beta_c\alpha_{\rm ax}}2\sum_i\partial_i^2h_{ii}
+\beta_c\alpha_{\rm dg}\sum_{i<j}\partial_i\partial_jh_{ij}
\right\}+O_{\mathcal S}(a^4).
\tag{SP20}
$$

Every offdiagonal leading amplitude cancels. Combining the identities proves

$$
\boxed{
\begin{aligned}
\mu[\mathcal T_a^0(h)e^{X_{a,z}}]
={}&\mu[\mathcal T_a^m(h)e^{X_{a,z}}]\\
&-\beta_c\alpha_{\rm ax}
\mu[\Phi_a((\operatorname{tr}h)H_z)e^{X_{a,z}}]+o(1).
\end{aligned}}
\tag{SP21}
$$

This is uniform on fixed complex source balls, with every fixed derivative. More explicitly, the error is a qualitative odd-matching error tending to zero plus $C(a^2+b_a^2a^{-3})$. No rate is assigned to odd matching. A diverging tensor normalization cannot multiply its $o(1)$ without new information.

For tracefree probes, the complete limiting magnetic response is represented by $Q^m$. For general probes the trace contact must be retained. It is not a source-independent scalar counterterm, and its coefficient has not been identified with an exponent.

### Uniform conformal cutoffs

For a polynomial vector field $v$ of degree at most two, put $v_R(y)=\chi(y/R)v(y)$, $R\ge1$, and let $h_{a,R}$ be its actual staggered strain. Every source-weighted coefficient in (SP13)--(SP19) lies in a precompact Schwartz family uniformly in $R$: the sources are Schwartz, cutoff derivatives carry nonpositive powers of $R$, and the products converge in all Schwartz seminorms as $R\to\infty$ to the polynomial-strain products. Thus (SP21) holds with an $o(1)$ uniform over all $R\ge1$, including arbitrary schedules $R(a)$. This does not bound an unweighted raw stress annulus observable.

## 6. Degree-five contact in the original residual

Retain the preceding note's exact score and anchoring:

$$
P_j(x)=\frac{\sigma_x-m_x}{q_x}
\frac{\sigma_{x+e_j}-\sigma_{x-e_j}}2,\qquad
\bar v_{j,a}(ax)=\frac12\{v_j(a(x+e_j/2))+v_j(a(x-e_j/2))\},
\tag{SP22}
$$
$$
\mathcal R_a^0(v)=\frac1a\sum_{x,j}\bar v_{j,a}(ax)P_j(x)
-\mathcal T_a^0(\mathcal S_a(v)).
\tag{SP23}
$$

Here $\mathcal S_a$ is the actual staggered symmetric gradient. Formula (SP23) is exactly B6.23--B6.24, not a changed source action.

Condition on $I^c$. At a center $x\in I$, $P_j(x)$ is affine in $\sigma_x$. At $x\in I^c$, it is a polynomial in the six unconditioned neighbors. Write $s=\sinh(2\beta_c)$, $c=\cosh(2\beta_c)$, and $H_x=\sum_{u\sim x}\sigma_u$. Exactly,

$$
P_j(x)=\frac14
[\sigma_x\{1+\cosh(2\beta_cH_x)\}-\sinh(2\beta_cH_x)]
(\sigma_{x+e_j}-\sigma_{x-e_j}).
\tag{SP24}
$$

The Walsh coefficients of the hyperbolic factors are $c^{6-|A|}s^{|A|}$ on even and odd neighbor subsets, respectively. The two degree-six contributions from the $\sinh$ term cancel. The only degree-five subsets that survive in the other term are

$$
A_{x,j}^+=N(x)\setminus\{x+e_j\},\qquad
A_{x,j}^-=N(x)\setminus\{x-e_j\},
$$

with respective coefficients

$$
\frac{\sigma_x}{4}(s^6-c^2s^4)=-\kappa_\beta\sigma_x,\qquad
+\kappa_\beta\sigma_x,\qquad
\kappa_\beta=\frac{\sinh^4(2\beta_c)}4>0.
\tag{SP25}
$$

For a quintet missing another neighbor, its two degree-four contributions cancel. Thus the conditional polynomial has degree at most five, with exactly these highest-degree terms.

Each designated five-neighbor set determines its center and missing neighbor uniquely: two opposite neighbor pairs and the fifth endpoint determine the unique point at distance one from all five. No different center or direction alters (SP25). Passing to centered variables preserves the top-degree coefficients.

For $A$ in one parity write $Z_A=\prod_{u\in A}\xi_u$ and $Q_A=\prod_{u\in A}q_u$. The complete degree-five conditional projection of (SP23) is

$$
\boxed{
N_{a,5}^I(v)=\frac{\kappa_\beta}{a}
\sum_{x\in I^c,j}\bar v_{j,a}(ax)\sigma_x
\{Z_{A_{x,j}^{-}}-Z_{A_{x,j}^{+}}\}.}
\tag{SP26}
$$

The raw tensor is quadratic and contributes nothing at this degree. Formula (SP26) is an explicit finite-range even contact observable.

Let $v_5=\mu Q_{A_{0,1}^+}\ge q_*^5$. Cubic symmetry and translation invariance give the same value for every designated quintet. Conditional orthogonality proves

$$
\operatorname{Var}N_{a,5}^I(v)
=\frac{2\kappa_\beta^2v_5}{a^2}
\sum_{x\in I^c,j}|\bar v_{j,a}(ax)|^2.
\tag{SP27}
$$

Moreover $\mathcal R_a^0(v)-N_{a,5}^I(v)$ has conditional degree at most four and is orthogonal to $N_{a,5}^I(v)$.

### Obstruction beyond quadratic counterterms

Let $K_a$ be any finite spin polynomial whose conditional degree is at most four for both choices of parity conditioning. Every global spin polynomial of degree at most four is included. Choosing the parity with at least half the squared vector weight gives

$$
\boxed{
\operatorname{Var}\{\mathcal R_a^0(v)+K_a\}
\ge\frac{\kappa_\beta^2q_*^5}{a^2}
\sum_{x,j}|\bar v_{j,a}(ax)|^2.}
\tag{SP28}
$$

The conditional degree after adding $K_a$ is at most five. Apply (SP9) and conditional Paley--Zygmund. For every deterministic centering $c_a$,

$$
\boxed{
\mathbb P\!\left\{
|\mathcal R_a^0(v)+K_a-c_a|
\ge\frac{\kappa_\beta q_*^{5/2}}{\sqrt2\,a}
\left(\sum_{x,j}|\bar v_{j,a}(ax)|^2\right)^{1/2}
\right\}\ge\frac1{4H_5}.}
\tag{SP29}
$$

For fixed nonzero $v$, the threshold has order $a^{-5/2}$. This is genuine non-tightness for the specified raw residual and counterterm class. The already proved pointwise invariance under divergence-free scalar improvements still holds without any degree restriction. Neither fact excludes contact subtraction or a response topology.

## 7. Its magnetic response vanishes and can be subtracted

Conditional independence gives exactly

$$
\mu[\sigma_xZ_Ae^{X_{a,z}}]
=\left(\prod_{u\in A}\sinh t_u\right)
\mu[\sigma_xQ_Ae^{X_{a,z}-\sum_{u\in A}t_u\sigma_u}],
\qquad A=A_{x,j}^{\pm}.
\tag{SP30}
$$

The center lies outside $A$, and both $\sigma_x$ and $Q_A$ are measurable under the conditioning. Boundedness, the original spin exponential envelope, and Schwartz coefficient sums give

$$
\boxed{
|\mu[N_{a,5}^I(v)e^{X_{a,z}}]|
\le C_{v,f,T,M}b_a^5a^{-4}=O(a^{41/6}).}
\tag{SP31}
$$

The exponent is $(5/2)(13/3)-4=41/6$, by (SP5). Every fixed source derivative has this rate. All magnetic polynomials of degree at most four are annihilated exactly by five Boolean derivatives; degree five also vanishes because the remaining expectation $\mu[\sigma_xQ_A]$ is odd. There is no assertion for arbitrary even-core probes.

For the conformal cutoffs above, the bound is uniform in $R\ge1$, since its coefficients contain $v_R$ times five Schwartz source factors. Define

$$
\widehat{\mathcal R}^{\,I}_a(v)=\mathcal R_a^0(v)-N_{a,5}^I(v).
\tag{SP32}
$$

This has conditional degree at most four for the chosen parity and the same limiting magnetic-source action as the original residual. Subtracting the other parity's projection as well is not claimed to preserve the degree reduction or define commuting projections. No estimate on the remaining signed response follows merely from its lower degree.

## 8. Projected Ward interface and remaining scalar coefficient

Apply (SP21) to the actual strain $h=\mathcal S_a(v)$. These sampled strains are precompact, and their trace is $\operatorname{div}v+O(a^2)$ in the source-weighted seminorms. Combining the inherited translation-source theorem, (SP23), and (SP31) gives

$$
\boxed{
\begin{aligned}
&\mu[\mathcal T_a^m(\mathcal S_a(v))e^{X_{a,z}}]
+\mu[\widehat{\mathcal R}^{\,I}_a(v)e^{X_{a,z}}]\\
&\quad=-\mu\!\left[
\Phi_a\!\left(v\cdot\nabla H_z+
(1-\beta_c\alpha_{\rm ax})(\operatorname{div}v)H_z\right)
e^{X_{a,z}}\right]+o(1).
\end{aligned}}
\tag{SP33}
$$

The formula keeps all collisions, every fixed source derivative, and uniform conformal cutoffs. Its error includes qualitative odd matching and is not assigned a new power rate.

This identifies the retained local tensor $Q^m$, the explicit residual (SP32), and the finite trace contact. One still has to control their signed responses and construct the tensor distribution. The coefficient cannot be omitted or equated with a dimension without proof.

There is a conditional normalization diagnostic. Suppose, for this exact ansatz with no additional contact-carrying counterterms, that the projected residual vanishes in the required response topology, that the limiting $Q^m$ tensor has zero trace and negligible conformal cutoff flux, and that the nonzero two-point function is homogeneous of degree $-2\Delta_\sigma$. Dilation applied to (SP33) with two magnetic fields then requires

$$
\Delta_\sigma=3\beta_c\alpha_{\rm ax}.
\tag{SP34}
$$

Indeed the two occurrences of $\operatorname{div}(y f)$ contribute $2\Delta_\sigma S_2$ by integration by parts against the homogeneous kernel; the trace contacts subtract $6\beta_c\alpha_{\rm ax}S_2$. With a fixed tensor normalization $Z$ and residual defined using $ZQ^0$, the same calculation requires $\Delta_\sigma=3Z\beta_c\alpha_{\rm ax}$. These extra assumptions are not established, and the diagnostic is not asserted for arbitrary counterterm schemes.

The advance is the projected interface and the two quantified microscopic noise sectors. The signed thermal/stress estimate, stress convergence and trace control, and the full original conformal-limit problem remain open.

## Sources and scope

- [Translation contact transport][transport], B6.19--B6.26: actual grids, score, original residual, and inherited entire-source Ward comparison.
- [Quadratic anisotropy response][quadratic], Sections 2--4 and 7: the earlier scalar-Hessian noise method. The tensor array, trace-contact projection, and residual quintets here are different specified observables.
- [Odd matching][matching], QM3 and its uniform compact-family extension: the local-odd projection used in (SP17)--(SP21), without a quantitative rate.
- [Moderate contact tilts][moderate], MT3a: the previously adopted original-lattice boundary-load normalization bound, used for the displayed powers in (SP14) and (SP31).
- [Contact Gaussian sector][gaussian]: contextual comparison with the established general contact-noise theorem. No new Gaussian limit is needed or claimed here.

[transport]: translation-contact-transport.md
[quadratic]: quadratic-anisotropy-response.md
[matching]: quasilocal-odd-matching.md
[moderate]: moderate-contact-tilts.md
[gaussian]: contact-gaussian-sector.md

