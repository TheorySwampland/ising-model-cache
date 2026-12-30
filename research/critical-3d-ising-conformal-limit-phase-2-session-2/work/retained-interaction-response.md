# Positive separator sources and the response of the retained interaction

Date: 2026-10-27. Forward exploration from main f307c1393ebfc9eb2462b236aa8788f599befbc0. The root AGENTS.md and the complete unit ENTRY.md were read. This note develops the actual separator interaction and an explicit linear source on its state space. It does not re-audit the existing source reconstruction notes.

## 1. Outcome and scope

The exact separator law can carry a positive linear source that approximates the full bulk source. A nonlinear conditional predictor is not necessary for this original-law source experiment.

Keep the coordinate separator grid of side m, and use the plane family
\(Q_m=\{x:x_1\in m\mathbb Z\}\) within that grid. For each anchor z in \(Q_m\), add up the source coefficients in its length-m column and put that total coefficient on \(\sigma_z\):

\[
\Psi_{a,m}(f)
=b_a\sum_{z\in Q_m}
   \left(\sum_{k=0}^{m-1}f(a(z+ke_1))\right)\sigma_z.
\tag{RI1}
\]

The coefficient map is positive, mass preserving, local, and exactly nested under dyadic coarsening. A deterministic nearest-neighbor flow gives

\[
E_\mu e^{t[X_a(f)-\Psi_{a,m}(f)]}
\le
\exp\!\left\{C t^2\|f\|_{\mathcal H}^2
                     b_a^2a^{-5}\ell^2\right\},
\qquad \ell=am.
\tag{RI2}
\]

The source on the retained spins has typical coefficient \(m b_a f\), rather than \(b_a f\). This amplification compensates for the retained density. The smallness of the unamplified separator field in separator-observables.md does not conflict with (RI2).

The original pressure envelope transfers all fixed connected source responses to this explicit linear retained source. Its full-spin source tilt has relative entropy \(O_R(b_a^2a^{-5}\ell^2)\) from the original source tilt, on each fixed source ball. At pressure normalization the error vanishes for \(\ell\asymp a^\theta\), \(\theta>1/4\). Positive-source GKS, GHS, and Lee--Yang are inherited directly because (RI1) is a positive linear image of the original spins.

For the retained zero-source interaction itself, the new Ding--Song--Sun input identified by the parent task gives uniform boundary-response estimates, even for signed boundary backgrounds. The log partition function of a block has boundary Hessian norm \(O(m)\), with an explicit inverse-distance kernel. The exact conditional pair interaction of any two retained spins satisfies

\[
0\le \tanh J_{uv}(s)
\le G_{D_{uv},0}(u,v)
\le G(u-v),
\tag{RI3}
\]

where \(D_{uv}\) is a finite original subgraph, and s denotes all other separator spins. This is a statement about the actual context-dependent interaction, not its pair coefficient in a Walsh expansion.

These upper bounds do not give a strictly contracting retained specification. In fact the exact retained Dobrushin matrix has spectral radius at least one after its m-periodic types are summed. A direct monotone-coupling argument proves this from the original model's divergent susceptibility. Thus a concrete critical obstruction remains even though the retained action is local and its one-spin field is uniformly bounded.

No pressure noncollapse, nonzero fourth-cumulant defect, or conformal limit is proved.

## 2. Inputs and notation

Let \(\mu\) be the prescribed infinite free critical nearest-neighbor Ising state on \(\mathbb Z^3\), with coupling \(\beta_c\). Write

\[
G(x-y)=E_\mu\sigma_x\sigma_y,\quad
0\le G(z)\le C(1+|z|)^{-1},\quad
b_a=P^{-1}(a^3)\le C a^{9/4}.
\tag{RI4}
\]

Use the source space from separator-response.md,

\[
\|f\|_{\mathcal H}
=\|(1+|x|^2)^3 f(x)\|_{H^4(\mathbb R^3)},\qquad
X_a(f)=b_a\sum_x f(ax)\sigma_x.
\tag{RI5}
\]

The weighted uniform bound supplied by this norm implies
\(\sum_x f(ax)^2\le C a^{-3}\|f\|_{\mathcal H}^2\).
The actual-model pressure envelope from [source-growth.md](source-growth.md) is

\[
\log E_\mu e^{tX_a(f)}
\le C\bigl(|t|\|f\|_{\mathcal H}
                 +t^2\|f\|_{\mathcal H}^2\bigr),
\qquad t\in\mathbb R.
\tag{RI6}
\]

We also use the original Gaussian edge-flow domination from
[conditional-fluctuation.md](conditional-fluctuation.md). In the normalization needed here it states that

\[
E_\mu\exp\!\left\{t\sum_e q_e(\sigma_{e^-}-\sigma_{e^+})\right\}
\le \exp\!\left\{C t^2\sum_e q_e^2\right\}.
\tag{RI7}
\]

Finite flows suffice initially. Absolutely convergent spin sums and square-summable flows give the extensions used below. This is the previously sourced Gaussian-domination theorem, not a new conditional-fiber assertion.

### New published input and its precise use

The parent task identified Corollary 1.3, equation (1.4), of
[Ding, Song and Sun, A New Correlation Inequality for Ising Models with External Fields, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3). The theorem statement and its surrounding finite-graph setup were read for this note. For a finite ferromagnetic Ising graph D and any real external field h,

\[
0\le\operatorname{Cov}_{D,h}(\sigma_x,\sigma_y)
\le G_{D,0}(x,y).
\tag{RI8}
\]

The lower inequality is FKG; the upper inequality is the cited corollary. Fixed signed boundary spins contribute ordinary fields on the interior, so they are covered. On an original lattice subgraph, GKS also gives
\(G_{D,0}(x,y)\le G(x-y)\).

Equation (RI8) is an entrywise statement. We do not replace it by a signed Loewner inequality between the two covariance matrices. Hard magnetization or higher-moment constraints are not external fields, and are outside this input.

The companion [uniform-fiber-source.md](uniform-fiber-source.md) develops the different consequence of (RI8) for all-record conditional source errors and arbitrary terminal separator weights. The present note concerns an explicit positive retained source, local interaction derivatives, and a zero-source noncontraction obstruction.

## 3. A positive nested source map onto the planes

For \(z=(nm,z_2,z_3)\in Q_m\), let
\[
C_z=\{z+ke_1:0\le k<m\}.
\]
These columns partition the lattice. Define the linear coefficient map

\[
(\mathcal A_m q)_z=\sum_{k=0}^{m-1}q_{z+ke_1}
\quad(z\in Q_m),\qquad
(\mathcal A_mq)_x=0\quad(x\notin Q_m).
\tag{RI9}
\]

It preserves the coefficient sum and sends nonnegative coefficients to nonnegative coefficients. If M is a multiple of m, the length-M columns are unions of length-m columns with aligned left endpoints, so

\[
\mathcal A_M\mathcal A_m
=\mathcal A_m\mathcal A_M
=\mathcal A_M.
\tag{RI10}
\]

Thus the deterministic source maps are nested exactly. Intermediate aggregation does not change the final source.

For \(q_x=f(ax)\), the source (RI1) is \(b_a\sum_x(\mathcal A_mq)_x\sigma_x\). It is measurable with respect to the full separator record

\[
\Sigma_m=\{x:\text{ some }x_i\in m\mathbb Z\},\qquad
\mathcal S_m=\sigma(\sigma_x:x\in\Sigma_m).
\]

The full separator grid, rather than the single plane family alone, is kept in the zero-source law. Its complement consists of finite cubes, which is what preserves exact locality of the conditional kernels.

### Explicit divergence flow

In one column write \(f_k=f(a(z+ke_1))\), and put

\[
t_{z,k}=-\sum_{j=k+1}^{m-1}f_j,\qquad 0\le k<m-1.
\tag{RI11}
\]

The coefficient identity is

\[
\sum_{k=0}^{m-1}f_k\sigma_{z+ke_1}
-\left(\sum_{k=0}^{m-1}f_k\right)\sigma_z
=\sum_{k=0}^{m-2}
 t_{z,k}(\sigma_{z+ke_1}-\sigma_{z+(k+1)e_1}).
\tag{RI12}
\]

At the left endpoint the coefficient is \(-\sum_{j\ge1}f_j\); at every other site it is \(f_k\). This verifies the identity including the column endpoints.

Cauchy--Schwarz gives

\[
\sum_{k=0}^{m-2}t_{z,k}^2
\le C m^2\sum_{k=0}^{m-1}f_k^2.
\]

Summing over the columns,

\[
\sum_{z,k}t_{z,k}^2
\le C m^2 a^{-3}\|f\|_{\mathcal H}^2.
\tag{RI13}
\]

Equations (RI7) and (RI12)--(RI13) prove (RI2). Write

\[
D_a(f)=X_a(f)-\Psi_{a,m}(f),\qquad
\varepsilon_{a,m}=b_a a^{-3/2}m=b_a a^{-5/2}\ell.
\tag{RI14}
\]

For every fixed finite p,
\[
\|D_a(f)\|_{L^p(\mu)}
\le C_p\varepsilon_{a,m}\|f\|_{\mathcal H}.
\tag{RI15}
\]

Only a deterministic flow in the original zero-source model has been used. No conditioning argument is needed to identify the retained observable.

## 4. Source pressure, connected responses, and source-law transfer

### 4.1 The envelope survives the amplified coefficients

One should not apply the raw local pressure envelope to the amplified coefficient \(m f\) and accept its growing constant. Use the identity \(\Psi=X-D\) instead. Cauchy--Schwarz, (RI6), and the subGaussian bound for D give

\[
\log E_\mu e^{t\Psi_{a,m}(f)}
\le C\bigl(|t|R+t^2R^2
                    +t^2R^2\varepsilon_{a,m}^2\bigr),
\qquad \|f\|_{\mathcal H}\le R.
\tag{RI16}
\]

The same envelope holds for every interpolating linear source
\[
L_u=(1-u)X_a(f)+u\Psi_{a,m}(f)=X_a(f)-uD_a(f),
\qquad 0\le u\le1.
\]

In particular, when \(\varepsilon_{a,m}\le1\), the original and retained source families have uniform exponential moments on every fixed source ball.

### 4.2 All fixed connected responses

For any fixed finite list \(f_1,\ldots,f_n\) in a bounded \(\mathcal H\) ball, (RI15)--(RI16) and a telescoping product show

\[
\left|
E_\mu\prod_{j=1}^nX_a(f_j)
-E_\mu\prod_{j=1}^n\Psi_{a,m}(f_j)
\right|
\le C_{n,R}\varepsilon_{a,m},
\qquad \varepsilon_{a,m}\le1.
\tag{RI17}
\]

Every fixed cumulant is a finite polynomial in such moments, so the same order holds for the difference of every fixed joint cumulant.

The transfer also holds for connected responses at bounded real source backgrounds. To see this, let \(F=\sum_i t_if_i\), with the parameter vector in a fixed compact set. A tilted mixed moment has numerator
\[
E_\mu\left[e^{X_a(F)}\prod_jX_a(g_j)\right]
\]
or its version with every X replaced by \(\Psi\). For the polynomial difference, use the same telescoping argument. For the exponential difference use
\[
|e^{X_a(F)}-e^{\Psi_{a,m}(F)}|
\le |D_a(F)|
     \bigl(e^{X_a(F)}+e^{\Psi_{a,m}(F)}\bigr).
\]
Holder, (RI15), and the envelopes at larger fixed source strengths bound both numerator differences by \(C\varepsilon_{a,m}\). Both partition functions are at least one by spin flip and Jensen, and their difference obeys the same estimate. Dividing and then applying the moment-to-cumulant formulas proves the claim.

Equivalently, every fixed mixed derivative of the real source log partition function transfers with error \(O(\varepsilon_{a,m})\), uniformly on compact real source-parameter sets. A quadratic rate for these connected responses is not claimed: the deterministic plane source is not the conditional expectation of the bulk source.

### 4.3 Relative entropy of the full-spin source laws

Let \(\mu_X=e^{X_a(f)}\mu/Ee^{X_a(f)}\) and
\(\mu_\Psi=e^{\Psi_{a,m}(f)}\mu/Ee^{\Psi_{a,m}(f)}\).
For \(H(u)=\log E_\mu e^{L_u}\),
\[
H''(u)=\operatorname{Var}_{L_u}(D_a(f)).
\]

The fourth moment of D is at most \(C R^4\varepsilon_{a,m}^4\). Cauchy--Schwarz, (RI16) for the interpolating source, and \(Ee^{L_u}\ge1\) yield

\[
\sup_{0\le u\le1}H''(u)
\le C R^2\varepsilon_{a,m}^2
 \exp\{C(R+R^2+R^2\varepsilon_{a,m}^2)\}.
\tag{RI18}
\]

The two Bregman identities therefore give

\[
\boxed{
D(\mu_X\|\mu_\Psi)+D(\mu_\Psi\|\mu_X)
\le
C R^2\varepsilon_{a,m}^2
 \exp\{C(R+R^2+R^2\varepsilon_{a,m}^2)\}.
}
\tag{RI19}
\]

For fixed R and \(\varepsilon_{a,m}\le1\), the bound is \(C_R\varepsilon_{a,m}^2\), and total variation is \(O_R(\varepsilon_{a,m})\).

The law \(\mu_\Psi\), conditioned on \(\mathcal S_m\), is exactly the original zero-source product of finite interior Ising measures. Hence it is reconstructed from the explicit retained law

\[
\frac{d\nu_{m,f}^{\rm lin}}{d\nu_{m,0}}(s)
=\frac{e^{\Psi_{a,m}(f)(s)}}
       {E_{\nu_{m,0}}e^{\Psi_{a,m}(f)}}
\tag{RI20}
\]

by the same local zero-source kernel for every f. The exact source-dependent separator marginal is close to (RI20) in both relative entropy directions by data processing.

The original-law nature of this assertion matters. An arbitrary additional weight on separator configurations need not preserve the smallness of the difference between this linear plane source and the nonlinear conditional predictor. The all-record and arbitrary-terminal-weight statement in uniform-fiber-source.md uses its actual conditional predictor and is a different result.

### 4.4 Pressure normalization and positive-source structure

For \(\ell\asymp a^\theta\),
\[
\varepsilon_{a,m}\le C a^{\theta-1/4}.
\tag{RI21}
\]

Thus every \(\theta>1/4\), with \(m\to\infty\) and \(\ell\to0\), gives a vanishing error. The source map remains local and nested, and its terminal error is computed directly by (RI13); summing errors over intermediate scales is unnecessary.

For nonnegative tests, the coefficients in (RI1) are nonnegative. All GKS/GHS inequalities and the Lee--Yang property for the corresponding linear source directions are therefore the original spin-source statements applied to these coefficients. This conclusion concerns the actual retained law (RI20); it does not require a ferromagnetic pair-only representation of that law.

## 5. Exact retained interaction and its bounded one-spin field

Write the cell interiors as
\[
I_z=mz+\{1,\ldots,m-1\}^3.
\]
By the original DLR specification, conditioned on \(\Sigma_m\), the interiors are independent finite Ising systems. The exact zero-source retained specification has formal exponent

\[
U_m(s)
=\beta_c\sum_{\substack{u\sim v\\u,v\in\Sigma_m}}s_us_v
 +\sum_z F_z(s_{\partial I_z}),\qquad
F_z(t)=\log Z_{I_z}(t).
\tag{RI22}
\]

As in separator-flow.md and retained-entropy-flow.md, this means the finite conditional weights generated by finite changes of separator spins. No normalization of an infinite product is asserted. The retained source in (RI20) is simply added linearly to this same action.

Extend the boundary amplitudes t in a single cell to real values. More generally, permit an arbitrary real interior background h and set

\[
F_I(t;h)=
\log\sum_{\sigma_I}
\exp\!\left\{
\beta_c\sum_{\substack{x\sim y\\x,y\in I}}\sigma_x\sigma_y
+\sum_{x\in I}h_x\sigma_x
+\beta_c\sum_{\substack{u\in\partial I,\ x\in I\\u\sim x}}
 t_u\sigma_x
\right\}.
\tag{RI23}
\]

Let \(N_I(u)=\{x\in I:x\sim u\}\). The first derivative is
\[
\partial_{t_u}F_I
=\beta_c E_{t,h}\sum_{x\in N_I(u)}\sigma_x,
\qquad
|\partial_{t_u}F_I|\le\beta_c|N_I(u)|.
\tag{RI24}
\]

For the full retained action, each original neighbor of u is either another retained spin or an integrated spin. On the cube \([-1,1]^{\Sigma_m}\), (RI24) therefore gives

\[
|\partial_{s_u}U_m|\le6\beta_c.
\tag{RI25}
\]

In particular, the exact conditional one-spin field
\[
h_u^{\rm eff}(s_{\ne u})
=\frac{U_m(s_u=+1)-U_m(s_u=-1)}2
\]
obeys \(|h_u^{\rm eff}|\le6\beta_c\), uniformly in m and in the other separator spins. The retained single-spin conditional probabilities are bounded away from zero and one by the original finite-energy constant.

The block potential itself can have surface-order oscillation and exponentially many boundary states. Equation (RI25) is a bound on its local one-spin variation, which is a different quantity.

## 6. Uniform boundary Hessians and local kernel response

Differentiating (RI23) again gives the exact mixed boundary response

\[
\partial_{t_u}\partial_{t_v}F_I(t;h)
=\beta_c^2
 \sum_{x\in N_I(u)}\sum_{y\in N_I(v)}
 \operatorname{Cov}_{t,h}(\sigma_x,\sigma_y).
\tag{RI26}
\]

By (RI8), uniformly over every real t and h,

\[
0\le
\partial_{t_u}\partial_{t_v}F_I(t;h)
\le
\beta_c^2\sum_{x\in N_I(u),\,y\in N_I(v)}G_{I,0}(x,y)
\le \frac C{1+|u-v|}.
\tag{RI27}
\]

The boundary of a cube has two-dimensional growth:
\[
|\partial I\cap B_r(x)|\le C(1+r)^2.
\]
Dyadic shells then give
\[
\sup_{u\in\partial I}
\sum_{v\in\partial I}\frac1{1+|u-v|}
\le Cm.
\]

For every real boundary vector q, taking absolute coefficients in (RI27) proves

\[
0\le q^{\mathsf T}\nabla_t^2F_I(t;h)q
\le C m\|q\|_2^2.
\tag{RI28}
\]

The positivity on the left follows because this Hessian is a covariance matrix. The upper bound is obtained by Schur summation after taking absolute values; it is not a signed comparison to the original covariance matrix.

There is also a useful alternative bound without an explicit m. Split the inverse-distance kernel at radius L. Its near part has row sum at most \(CL\); its far part is at most \(1/L\). Choosing \(L=\|q\|_1/\|q\|_2\), for nonzero q, yields

\[
\sum_{u,v\in\partial I}
\frac{|q_uq_v|}{1+|u-v|}
\le C\|q\|_1\|q\|_2.
\tag{RI29}
\]

This choice has \(L\ge1\); allowing \(L\) larger than the cube only makes the near bound weaker. Thus it is valid without a support-size restriction.

### Conditional relative entropy for a change of boundary amplitudes

Let \(\pi_{t,h}\) be the actual finite-interior law in (RI23). Its relative entropies to \(\pi_{t+q,h}\) are the two Bregman remainders of \(F_I(t+u q;h)\). Equations (RI24), (RI28), and (RI29) prove

\[
\boxed{
D(\pi_{t+q,h}\|\pi_{t,h})
+D(\pi_{t,h}\|\pi_{t+q,h})
\le C\min\left\{
\|q\|_1,\ m\|q\|_2^2,\ \|q\|_1\|q\|_2
\right\}.
}
\tag{RI30}
\]

The linear bound follows directly from the bounded gradient; the other two follow by integrating the Hessian. Constants include \(\beta_c\) and the bounded incidence multiplicities. The estimate is uniform over the boundary and over every signed interior background.

For a product of interior kernels, with the same retained marginal in the two constructions, conditional relative entropies add. Therefore (RI30) is an explicit norm bound for perturbations of the actual local transfer kernels, valid also under arbitrary retained-record weights. It does not control changes of that retained marginal itself.

### Mixed boundary--bulk response

With interior fields as independent parameters,
\[
\partial_{t_u}\partial_{h_x}F_I
=\beta_c\sum_{y\in N_I(u)}
                  \operatorname{Cov}_{t,h}(\sigma_y,\sigma_x).
\tag{RI31}
\]

The same kernel bound gives row sums \(O(m^2)\) over interior x and column sums \(O(m)\) over boundary u. Consequently the boundary-to-bulk Hessian has \(\ell^2\) operator norm at most \(C m^{3/2}\). The bulk-to-bulk norm is at most \(C m^2\), while the boundary-to-boundary norm is at most \(Cm\).

These are dimension-sensitive response estimates for the actual local action. Summing the block boundary Hessians in (RI22), and adding the bounded-degree direct separator bonds, gives
\[
\|\nabla^2U_m(t)\|_{\ell^2\to\ell^2}\le Cm
\tag{RI32}
\]
for finitely supported variations, uniformly in real boundary backgrounds. Each retained site belongs to only a bounded number of block boundaries. The full action need not be convex, since its direct pair term is not a positive semidefinite quadratic form; (RI32) bounds the operator norm, not its sign.

## 7. Exact context-dependent pair interactions

Fix distinct retained sites u and v and condition on every other separator spin. Only the finitely many interiors adjacent to u or v can affect their joint conditional law. Include those interiors and u,v in a finite original subgraph \(D_{uv}\); the remaining fixed separator spins contribute external fields on that graph.

Its two-spin marginal has a unique representation
\[
p(\sigma_u,\sigma_v)
\propto
\exp\{A\sigma_u+B\sigma_v+J_{uv}(s)\sigma_u\sigma_v\}.
\tag{RI33}
\]

The interaction is the conditional log odds ratio,
\[
J_{uv}(s)=\frac14\log
\frac{p(+,+)p(-,-)}{p(+,-)p(-,+)}.
\tag{RI34}
\]

Marginal ferromagnetic lattice positivity gives \(J_{uv}(s)\ge0\). Equivalently this follows from the nonnegative mixed derivatives of each block log partition function and the nonnegative original direct pair term.

Now add external fields \(-A\) and \(-B\) at u and v inside \(D_{uv}\). These additions leave \(J_{uv}(s)\) unchanged and make the effective two-spin marginal have zero individual fields. Its covariance is exactly \(\tanh J_{uv}(s)\). Applying (RI8) on that same finite graph proves

\[
\boxed{
0\le\tanh J_{uv}(s)
\le G_{D_{uv},0}(u,v)
\le G(u-v).
}
\tag{RI35}
\]

The compensation fields may have either sign; this is precisely why the all-field theorem is useful. This argument neither changes the graph nor assumes that a mixed-boundary conditional covariance is monotone along a field ray.

For \(u\ne v\), original finite energy gives
\(G(u-v)\le\tanh(6\beta_c)<1\). Thus

\[
0\le J_{uv}(s)\le C G(u-v)\le C(1+|u-v|)^{-1}.
\tag{RI36}
\]

The coefficient vanishes unless u and v share an interior block or are original neighbors. Hence it has range \(O(m)\) on the retained grid. Uniformly over all conditioning states, its row sum is \(O(m)\), by the same two-dimensional counting used in Section 6.

The conditional coefficient \(J_{uv}(s)\) is not the fixed pair coefficient of a many-spin expansion of \(U_m\). It includes the effects of all higher interactions evaluated at the other spins. Its nonnegativity is compatible with the negative four-spin Walsh coefficient exhibited in [checkerboard-noise.md](checkerboard-noise.md).

### The exact single-site influence matrix

Define
\[
c_{uv}^{(m)}
=\sup_{s_{\ne u,v}}
\left|
\nu_{m,0}(\sigma_u=+1\mid s,\sigma_v=+1)
-\nu_{m,0}(\sigma_u=+1\mid s,\sigma_v=-1)
\right|,
\quad c_{uu}^{(m)}=0.
\tag{RI37}
\]

For the two-spin law (RI33), the difference is
\[
\frac12\bigl[\tanh(A+J_{uv})-\tanh(A-J_{uv})\bigr]
\le \tanh J_{uv}.
\]

Therefore
\[
0\le c_{uv}^{(m)}
\le G_{D_{uv},0}(u,v)\le G(u-v),
\qquad
\sup_u\sum_v c_{uv}^{(m)}\le Cm.
\tag{RI38}
\]

These are uniform bounds on the actual retained conditional probabilities. They do not imply a contraction constant smaller than one.

## 8. A paid critical obstruction to strict contraction

### 8.1 Divergent susceptibility survives on every fixed separator grid

The actual lower bound
\[
\chi_R=\sum_{|x|_\infty\le R}G(x)\ge c R^{4/3}
\tag{RI39}
\]
was derived from the published reflected-current input in
[boundary-load.md, BL2](boundary-load.md). In particular the full susceptibility is infinite.

Fix m. Map each lattice vertex x to a vertex \(z(x)\in Q_m\) by moving its first coordinate down to the preceding multiple of m. The displacement has length at most \(m-1\), and each anchor has at most m preimages.

Let \(t_c=\tanh\beta_c>0\). GKS and a nearest-neighbor path give, for any retained starting point u,
\[
G(u-z(x))
\ge G(u-x)G(x-z(x))
\ge t_c^{\,m-1}G(u-x).
\tag{RI40}
\]

Consequently
\[
\sum_xG(u-x)
\le m t_c^{-(m-1)}
          \sum_{z\in Q_m}G(u-z).
\]
The left-hand side is infinite, so the retained susceptibility is infinite at every retained u. The constant in this comparison is allowed to depend on fixed m; no useful uniform-in-m amplitude lower bound is inferred from it.

### 8.2 A direct covariance influence inequality

Let \(C_m=(c_{uv}^{(m)})\), and write
\(G_\Sigma(u,v)=G(u-v)\) for retained sites. The retained law is ferromagnetically ordered under a pin at v. Couple its laws conditioned on \(\sigma_v=+1\) and \(\sigma_v=-1\) monotonically.

For \(u\ne v\), the conditional mean
\(\phi_u(s_{\ne u})=E[\sigma_u\mid s_{\ne u}]\)
is increasing and changes by at most \(2c_{uw}^{(m)}\) when coordinate w is flipped. It depends on only finitely many retained coordinates. Telescoping between the coupled configurations yields
\[
G_\Sigma(u,v)
\le\sum_w c_{uw}^{(m)}G_\Sigma(w,v).
\tag{RI41}
\]

Here spin flip gives
\(E[\sigma_w\mid\sigma_v=\pm1]=\pm G_\Sigma(w,v)\);
the disagreement probability at w in a monotone coupling is therefore \(G_\Sigma(w,v)\). At u=v, the diagonal value is one. Together these observations give the entrywise matrix inequality

\[
G_\Sigma\le I+C_mG_\Sigma.
\tag{RI42}
\]

If \(\sup_u\sum_v c_{uv}^{(m)}=q<1\), iteration gives
\[
G_\Sigma\le\sum_{n\ge0}C_m^n,\qquad
\sup_u\sum_vG_\Sigma(u,v)\le(1-q)^{-1},
\]
contradicting Section 8.1. The iteration is justified directly: the remainder \(C_m^nG_\Sigma\) is at most \(q^n\) entrywise because \(0\le G_\Sigma\le1\).

The same argument works with any positive bounded weight w bounded away from zero. If
\[
\sup_u\frac1{w_u}\sum_v c_{uv}^{(m)}w_v<1,
\tag{RI43}
\]
the geometric iteration again gives finite retained susceptibility. Therefore (RI43) is impossible for the exact critical retained specification.

### 8.3 A finite matrix at each scale

There are \(m^3-(m-1)^3\) retained site types in a period cell. Let
\[
\overline C_m(r,s)=
\sum_{z\in\mathbb Z^3}c_{r,s+mz}^{(m)}
\tag{RI44}
\]
for those types, with the diagonal convention inherited from (RI37). The sum is finite because the interaction range is \(O(m)\).

If the spectral radius of this finite nonnegative matrix were smaller than one, the positive vector
\[
w=(I-\overline C_m)^{-1}{\bf1}
\]
would produce a bounded periodic weight satisfying (RI43). Thus

\[
\boxed{\qquad \rho(\overline C_m)\ge1
\quad\text{for every fixed }m.\qquad}
\tag{RI45}
\]

This is a concrete obstruction to a strictly contracting Dobrushin norm for the actual retained interaction. It does not locate a physical long-wavelength eigenvector or provide its covariance amplitude: the matrix uses worst conditional single-site influences.

## 9. A short relative-fluctuation corollary

The linear source construction also shows that an actual, known supervolume fluctuation is present in a linear observable of the retained spins.

Let \(S_R=\sum_{x\in B_R}\sigma_x\), and apply the coefficient map \(\mathcal A_m\) to the indicator of \(B_R\). Call the resulting positive retained observable \(T_{R,m}\). The same flow proof gives
\[
\|S_R-T_{R,m}\|_{L^2(\mu)}\le C m R^{3/2}.
\tag{RI46}
\]

Boundary-load.md, BL2, supplies
\[
V_R=\operatorname{Var}S_R\ge cR^{13/3}.
\]
Hence
\[
\left|
\frac{\sqrt{\operatorname{Var}T_{R,m}}}{\sqrt{V_R}}-1
\right|
\le C\frac m{R^{2/3}}.
\tag{RI47}
\]

In particular, if \(m=o(R^{2/3})\), the linear retained observable has variance \((1+o(1))V_R\). This is relative preservation of a known actual response and is independent of the pressure normalization b. At \(R\asymp a^{-1}\), it is paid for \(\theta>1/3\).

For every fixed p, the residual in (RI46), divided by \(\sqrt{V_R}\), has \(L^p\) norm \(O_p(m/R^{2/3})\). GHS supplies Gaussian moment bounds for \(S_R/\sqrt{V_R}\); the triangle inequality supplies corresponding bounds for \(T_{R,m}/\sqrt{V_R}\). The same telescoping argument as in (RI17) therefore transfers all fixed standardized moments and cumulants with error \(O_p(m/R^{2/3})\).

This does not prove a positive standardized fourth-cumulant defect, and it does not show that \(b_a^2V_{1/a}\) stays bounded below. Those are separate lower bounds not supplied by the construction.

## 10. Concurrent synthesis: a one-sided relative nonlinear budget

This section was added after reading the relevant new results at concurrent main c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9. The positive convolution envelope and whole-strength relative source transfer belong to session-1's [normalization-07.md](https://github.com/TheorySwampland/ising-model-cache/blob/c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/normalization-07.md), especially RS6--RS22. The distinct [retained-response-07.md](https://github.com/TheorySwampland/ising-model-cache/blob/c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-07.md) proves improved Gaussian-smoothed observation-channel accuracy for the true conditional predictor. That conditional-centering result is not an assertion about the present linear plane source.

The deterministic argument below adapts the positive-core cover in normalization-07 to translations preserving the plane grid. Its applications to the fourth defect, fractional functionals, and whole-strength pressure deficit additionally adopt that manuscript's explicitly inherited positive-source gauge theorems. In particular, convexity of the pressure-deficit sublevel sets uses its inherited signed positive-field covariance comparison. That is stronger than the public entrywise DSS theorem used in Sections 5--8. None of RI9--RI47 depends on these additional source-gauge inputs.

### 10.1 A cover using only plane-preserving translations

Let
\[
w_x=b f((x-c)/R),\qquad v=\mathcal A_mw,\qquad \ell=m/R,
\]
where f is a fixed nonzero nonnegative \(C^1\) profile and
\[
|f(u)|+|\nabla f(u)|\le C_f(1+|u|)^{-\eta},
\qquad \eta>3.
\]
The amplitude b is arbitrary and positive, and c may be any real center.

Put
\[
\Gamma_m=m\mathbb Ze_1+\mathbb Ze_2+\mathbb Ze_3,\qquad
(T_kq)_x=q_{x-k}.
\]
The coefficient map \(\mathcal A_m\) commutes with \(T_k\) for \(k\in\Gamma_m\).

For \(0\le r<m\), the mean value theorem gives
\[
|T_{-re_1}w-w|_x
\le b\ell\,h((x-c)/R),\qquad
h(u)=\sup_{|z-u|\le1}|\nabla f(z)|.
\]
The fixed function h has the same integrable polynomial decay.

Choose a ball \(B(u_0,\rho)\) on which \(f\ge q_0>0\), and partition physical space into cubes \(C_j\) of diameter at most \(\rho/4\), with centers \(y_j\). Put
\[
a_j=q_0^{-1}\sup_{u\in C_j}h(u),\qquad A=\sum_j a_j<\infty.
\]
For each j choose \(k_j\in\Gamma_m\) nearest to \(R(y_j-u_0)\). Its physical rounding error is at most
\(\sqrt{m^2+2}/(2R)\le C\ell\). For sufficiently small ell, depending only on f, every \(u\in C_j\) therefore obeys
\[
f(u-k_j/R)\ge q_0.
\]
It follows that \(h(u)\le\sum_j a_j f(u-k_j/R)\).
Normalize the \(a_j\)'s and combine coincident translations to obtain a probability \(\pi_{R,m}\) supported on \(\Gamma_m\). Thus, with \(\epsilon=C_f\ell\),
\[
\boxed{
|T_{-re_1}w-w|\le\epsilon\,(\pi_{R,m}*w)
\quad\text{for every }0\le r<m.
}
\tag{RI48}
\]

The same cover works for all r, all real centers c, and all amplitudes b. All sums converge in \(\ell^1\). Since \(\mathcal A_m\) is positive and commutes with the translations in the cover,
\[
|\mathcal A_mT_{-re_1}w-v|
\le\epsilon\,(\pi_{R,m}*v).
\tag{RI49}
\]

This is a small envelope for changing the plane-source offset after the compensating translation. It is not a small envelope for \(|v-w|\).

### 10.2 Averaging the offsets gives a full positive convolution

For offset r let
\[
v^{(r)}=T_{re_1}\mathcal A_mT_{-re_1}w.
\]
It is the column aggregation on the shifted plane family
\(\{x:x_1\in r+m\mathbb Z\}\).
At every lattice site, exactly one of the m offset sources has that site as an anchor, so
\[
\bar v:=\frac1m\sum_{r=0}^{m-1}v^{(r)}
=\frac1m\sum_{k=0}^{m-1}T_{-ke_1}w.
\tag{RI50}
\]

The right-hand side is a positive one-sided box convolution of the original source. By (RI48),
\(|\bar v-w|\le\epsilon\,\pi_{R,m}*w\).

Let N be any degree-one positive-source functional which is subadditive, coordinatewise increasing, invariant under integer translations, and continuous in \(\ell^1\). As in normalization-07, RS10--RS11, these properties imply
\[
N(\pi*q)\le N(q),\qquad
|N(q)-N(q')|\le N(|q-q'|).
\]

Apply these inequalities to (RI49) and use translation invariance. For every offset,
\[
N(v^{(r)})\le(1+\epsilon)N(v).
\]
On the other hand \(N(\bar v)\ge(1-\epsilon)N(w)\). Convexity through (RI50) consequently gives
\[
\boxed{
N(v)\ge\lambda\,N(w),\qquad
\lambda=\frac{1-\epsilon}{1+\epsilon},
\quad \epsilon=C_f\ell<1/4.
}
\tag{RI51}
\]

The bound is uniform over all functionals having the stated properties. The shifted plane sources in the proof are original-lattice translated sources; they are not asserted to be observable on the same fixed separator record. Translation invariance is used to compare their functionals, while the final v is measurable on the fixed record.

### 10.3 The resulting lower bounds, with their adopted premises

Apply (RI51) to the positive-source gauges adopted in normalization-07:
\[
N=V^{1/2},\quad K^{1/4},\quad F_p^{1/p},
\qquad 2<p<4,
\]
where \(V(w)=\operatorname{Var}W_w\) and \(K(w)=-\kappa_4(W_w)\).
The variance gauge has its ordinary covariance proof; the other gauges use that manuscript's inherited source theorems. The conclusion is
\[
\mathcal F(v)\ge\lambda^d\mathcal F(w),
\qquad
(\mathcal F,d)=(V,2),(K,4),(F_p,p).
\tag{RI52}
\]

For the whole-strength pressure deficit
\[
\mathscr H_w(t)=t^2V(w)/2-\log E e^{tW_w},
\]
use the convex sublevel gauge in normalization-07, RS14, with level
\(h=\mathscr H_w(t)\). Its radial elasticity lies between two and four by that manuscript's scalar Lee--Yang argument. Since the gauge of w is one and that of v is at least lambda, the attained-level identity gives
\[
\boxed{
\mathscr H_v(t)\ge\lambda^4\mathscr H_w(t)
\qquad\text{for every }t>0.
}
\tag{RI53}
\]

For clarity, if the gauge of v is between lambda and one, use the fourth power in the downward radial scaling bound. If it is above one, radial monotonicity already gives \(\mathscr H_v(t)\ge\mathscr H_w(t)\). The constant in the cover does not depend on t, which is what permits the entire strength axis.

These are one-sided relative statements with no division by a small fourth defect. They show that the sparse plane source does not lose the original positive-source nonlinear budget to leading relative order. They allow it to have a larger budget.

### 10.4 After the two actual variance normalizations

A fixed positive core of f and BL2 give, uniformly in real c,
\[
V(w)\ge c_f b^2R^{13/3}.
\]
Indeed a lattice box of side comparable to R lies in the scaled positive core, and GKS bounds the variance below by the corresponding positive multiple of that box's variance.
The column flow gives
\[
\delta:=\frac{\|W_v-W_w\|_2}{\sqrt{V(w)}}
\le C_fmR^{-2/3}.
\tag{RI54}
\]
Hence \(\sqrt{V(v)/V(w)}\le1+\delta\).

Let \(U=W_w/\sqrt{V(w)}\), \(Y=W_v/\sqrt{V(v)}\), and
\(\lambda_*=\lambda/(1+\delta)\). Homogeneity of the gauges, and the same attained-level argument for the pressure gauge, prove
\[
\begin{aligned}
\mathcal F(Y)&\ge\lambda_*^d\mathcal F(U),
 &&(\mathcal F,d)=(K,4),(F_p,p),\\
\mathscr H_Y(t)&\ge\lambda_*^4\mathscr H_U(t),
 &&t>0.
\end{aligned}
\tag{RI55}
\]

If \(m=o(R^{2/3})\), the multiplicative lower factor is
\(1-O_f(m/R+mR^{-2/3})\). At \(R=a^{-1}\) and
\(\ell\asymp a^\theta\), this holds for every \(\theta>1/3\), with lower-factor loss \(O_f(a^{\theta-1/3})\). No Binder-growth input is needed for this one-sided conclusion.

### 10.5 Why this does not become the two-sided block theorem

The sparse source v vanishes off \(Q_m\), while w is positive on a macroscopic region. In fact
\[
\sum_x|v_x-w_x|
=2\sum_{x\notin Q_m}w_x.
\]
For a fixed smooth positive profile and \(m\to\infty\), this is of order \(\sum_xw_x\), not of order \(\ell\sum_xw_x\). Thus a small coefficientwise absolute convolution envelope of the type used for full block averages in normalization-07 cannot hold for the plane aggregation itself.

Equation (RI51) uses a small envelope only for the offset comparison and for the averaged convolution. Convexity supplies the lower bound; it supplies no matching upper bound for the sparse source. In particular, neither a two-sided relative fourth-defect approximation nor a two-sided whole-strength pressure comparison has been deduced.

One-sided pressure inequalities also cannot be differentiated to infer corresponding covariance-deficit inequalities. The pin-budget and defect-normalized root-law conclusions of normalization-07 are therefore not imported for the plane source. Nor does the conditionally centered noisy-channel theorem of retained-response-07 automatically apply with the linear source substituted for its true predictor.

## 11. What the interaction problem now looks like

The retained model has an explicit, local zero-source action and a positive linear source class that is nested and quantitatively equivalent to the original smooth-source experiment. Its local interior transfer kernels have uniform inverse-distance boundary Hessian bounds and the boundary-amplitude entropy estimate (RI30). Its effective conditional pair interactions obey the sharper finite-graph comparison (RI35), even under arbitrary remaining separator states.

At the same time, the action's boundary response norm grows like the available \(O(m)\) estimate, its alphabet grows with the interface area, and its exact influence matrix cannot be made strictly contracting by a bounded periodic weight. Thus preserving the source inequalities and paying the source approximation do not produce a small-coupling constructive class.

The remaining mathematical issue is to control the collective critical fluctuations of the exact separator law, in a class that permits its necessary noncontracting direction and quantitatively couples that direction to the retained linear sources. The results above do not supply that lower response bound. They do remove the need to infer positive-source inequalities for a nonlinear predictor: the explicitly aggregated plane source has them by construction.

The results through Section 9 use the original Gaussian-flow and pressure inputs, the cited actual susceptibility lower bound, and the finite-graph Ding--Song--Sun theorem. Section 10 additionally and explicitly adopts the concurrent manuscript's positive-source gauge results for its nonlinear-budget applications; it does not derive those stronger premises from entrywise DSS. No weak-graph infrared bound, pair-only retained Hamiltonian, hard-moment conditional comparison, or pressure noncollapse has been assumed.
