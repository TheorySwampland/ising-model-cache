# Exact local integration with retained separator spins

Date: 2026-10-27 (America/Los_Angeles). Forward exploration from main 9511aeb7d09e57e4bb755330e9caa0b088659833. The root AGENTS.md and this unit's complete ENTRY.md were reread. This note enlarges the retained record in [retained-flow.md](retained-flow.md); it does not re-audit that note.

## 1. Result and scope

Retaining the spins on a deterministic coordinate separator grid, in addition to finitely many moments in each block, pays an exact locality obligation that was unpaid for the moment-only record:

* the conditional laws of different open block interiors are independent constrained finite Ising laws;
* the true conditional predictor is a sum of local functions of one block record and its boundary separator spins;
* the exact backward kernel from a coarse record to the next finer record factors over coarse interiors;
* the zero-source retained law has an explicit finite-range Gibbs representation by constrained block partition functions and the original bonds between separator spins.

The records are nested under dyadic blocking. Thus the controlled multiscale reconstruction RF21--RF28 now uses exact local kernels, not an abstract nonlocal conditional projection.

There is also a stronger, uniform source estimate. At terminal physical block side ell, with polynomial moments through fixed degree k, conditional independence and bounded-spin Taylor remainders give

\[
\Lambda_{a,m,k}
\le C_{k,f}\,b_a^2a^{-6}\ell^{2k+5}.
\tag{SF1}
\]

For the entire multiscale reconstruction the accumulated correction S satisfies

\[
0\le S\le\Lambda_{a,m,k}
\quad\hbox{for every feasible retained configuration}.
\tag{SF2}
\]

At pressure normalization b_a=P inverse(a cubed),

\[
\Lambda_{a,m,k}\le C a^{-3/2}\ell^{2k+5}.
\]

Whenever this tends to zero, the complete reconstructed and true source-tilted spin laws have pointwise log likelihood ratio at most Lambda in absolute value, total variation O(Lambda), and both relative entropies O(Lambda squared). These assertions survive an arbitrary integrable nonnegative weight depending on the terminal retained record.

The separator contribution to a smooth field itself is bounded deterministically by

\[
\delta_{\rm sep}(a,m)\le C_f\frac{b_a a^{-3}}m
\le C_f\frac{a^{1/4}}{\ell}.
\tag{SF3}
\]

For example, degree k=1 and ell comparable to a^(2/9) give Lambda=O(a^(1/18)) and delta_sep=O(a^(1/36)). The complete source reconstruction has uniform total variation O(a^(1/18)) and KL O(a^(1/9)); its source still includes the separator spins. Removing their direct source contribution has the separate, slower error O(a^(1/36)).

The resulting finite-range representation has an increasing interface state space, exact feasibility constraints, and interaction norms which are not uniformly small. This is an exact local integration framework with controlled smooth-source errors. It is not a closed small-potential critical RG, nondegeneracy proof, or conformal-limit construction.

## 2. Record, cells, and nesting

For an integer m>=1, partition the fine lattice into half-open cells

\[
B_z^{(m)}=mz+\{0,\ldots,m-1\}^3,\qquad z\in\mathbb Z^3.
\]

Define the retained separator set and open interior by

\[
\Sigma_m=\{x:\hbox{some }x_i\in m\mathbb Z\},\qquad
I_z^{(m)}=mz+\{1,\ldots,m-1\}^3.
\tag{SF4}
\]

For m=1 the interiors are empty and every spin is retained. The interiors are precisely the connected components of the nearest-neighbor graph after deleting Sigma_m. The external nearest-neighbor boundary of each interior lies in Sigma_m and is contained in the closed physical cell.

Retain all spins s_x=sigma_x on Sigma_m and the full-cell polynomial moments

\[
Y_{z,\alpha}^{(m)}
=\sum_{x\in B_z^{(m)}}(x-mz)^\alpha\sigma_x,
\qquad |\alpha|\le k.
\tag{SF5}
\]

Let Q_m be the sigma-field of this record. For dyadic m, Sigma_(2m) is contained in Sigma_m. Moreover, if C is a cell of side 2m and B ranges over its eight subcells of side m, then

\[
Y_{C,\alpha}
=\sum_{B\subset C}\sum_{\gamma\le\alpha}
 \binom{\alpha}{\gamma}
 (x_B-x_C)^{\alpha-\gamma}Y_{B,\gamma}.
\tag{SF6}
\]

Consequently Q_(2m) is contained in Q_m exactly. No approximation of the record map is involved.

### Equivalent interior-moment coordinates

It is convenient for the retained Gibbs law to replace Y by

\[
t_{z,\alpha}
=\sum_{x\in I_z^{(m)}}(x-mz)^\alpha\sigma_x
=Y_{z,\alpha}^{(m)}
 -\sum_{x\in B_z^{(m)}\cap\Sigma_m}
       (x-mz)^\alpha s_x.
\tag{SF7}
\]

This is a local invertible change of record coordinates once the separator spins are known. It does not change Q_m. The interior-moment vector t_z belongs to a finite feasible set T_(m,k), defined by the existence of an assignment of plus/minus spins on I_z. Feasibility is independent of the boundary spins.

In these coordinates a coarser interior moment is obtained by combining finer interior moments and the additionally retained fine separator spins inside the coarse interior. Those spins are present in the finer record. The nesting in (SF6) is therefore preserved.

## 3. Exact posterior factorization, including the infinite state

For a feasible interior moment t and boundary assignment s, put

\[
Z_I(s,t)=
\sum_{\xi\in\{-1,1\}^{I}}
\mathbf1_{\{\mathsf T_I(\xi)=t\}}
\exp\left\{
\beta_c\sum_{\{x,y\}\subset I:x\sim y}\xi_x\xi_y
+\beta_c\sum_{\substack{x\in I,\ y\in\partial I\\x\sim y}}
             \xi_xs_y\right\}.
\tag{SF8}
\]

Here T_I lists the degree-at-most-k moments, with the cell's fixed coordinate origin. Every feasible t has Z_I(s,t)>0 for every boundary assignment s. Let pi_I^(s,t) be the normalized law in this finite sum.

Then the actual conditional law is

\[
\boxed{\quad
\mu\bigl(d\sigma_{\Sigma_m^c}\mid Q_m\bigr)
=\bigotimes_z\pi_{I_z^{(m)}}^{\,s_{\partial I_z},t_z}.
\quad}
\tag{SF9}
\]

This is an actual infinite-state posterior identity, not a conjectured limit of the entire-record finite posterior.

To prove it, first condition the original Gibbs state on the spins outside a finite union of open interiors. The DLR kernel is a product over those interiors, since there is no edge between two distinct interiors. Each factor depends on the exterior only through its separator boundary. Conditional expectation therefore gives the same product when only the full separator spin record is retained. Adding all moment labels conditions each independent factor by its own local event. Moments of other interiors are exterior information and cause no coupling. This proves the identity for every finite collection of interior cylinder tests, which determines the product conditional law.

The finite formula defines a version of the right side for every feasible record, including records of zero probability in the infinite state. All subsequent uniform-record estimates refer to this explicit version. There is no infinite interacting component left inside an individual conditional factor at fixed m.

Exact constraints need not preserve FKG or Lee--Yang structure. Neither property of the constrained factors is used below.

## 4. A local zero-source retained Gibbs law

On a compatible finite torus, split the original Hamiltonian into bonds wholly in Sigma_m and the internal/boundary bonds in (SF8). Summing independently over the open interiors gives the exact retained weight

\[
\boxed{\quad
\nu_m(s,t)
=\frac1{Z_{\rm fine}}\,
\exp\left\{\beta_c
 \sum_{\{x,y\}\subset\Sigma_m:x\sim y}s_xs_y\right\}
\prod_z Z_{I_z^{(m)}}(s_{\partial I_z},t_z).
\quad}
\tag{SF10}
\]

The formula permits all separator assignments and every locally feasible moment label. Labels outside T_(m,k) are forbidden. In full-cell Y coordinates the same restrictions become local compatibility constraints with the lower separator faces.

Assign each separator spin to its unique half-open cell B_z and define the cell state

\[
\zeta_z=(s|_{\Sigma_m\cap B_z},t_z).
\]

Each partition factor in (SF10) depends only on its own cell state and the separator faces in the positive coordinate-neighbor cells. Each remaining separator bond joins sites in the same or neighboring cells. Thus (SF10) is a finite-range Gibbs representation, of range at most one in coarse sup distance.

For the infinite prescribed state the same factors specify its retained DLR law. This follows directly by applying the original DLR rule to the finite union of interiors and separator sites affected by a finite record change, then summing the unchanged moment-constrained interiors. Equivalently, at fixed m one may pass the exact finite-torus formula to the original critical state: the cell alphabet is finite, the local feasible alphabet is fixed, and the factors are strictly positive and finite on that alphabet. No infinite-volume product normalization is asserted.

### Size of the retained state and potential

There are

\[
s_m=|B_z\cap\Sigma_m|=m^3-(m-1)^3=3m^2-3m+1
\tag{SF11}
\]

separator spins per cell. If d_k=binomial(k+3,3), then

\[
2^{s_m}\le|\Omega_{m,k}|
\le 2^{s_m}C_km^{c_k},
\qquad
c_k=\sum_{|\alpha|\le k}(3+|\alpha|)
=3\binom{k+3}{3}+3\binom{k+3}{4}.
\tag{SF12}
\]

The lower bound counts arbitrary separator assignments, each admitting interior labels; the upper bound bounds each integer moment by a constant times m^(3+degree). Hence the alphabet grows at least exponentially in the interface area even when k is fixed.

Let Z_I^0(t) be the same constrained partition function with boundary couplings removed. Then

\[
|\log Z_I(s,t)-\log Z_I^0(t)|
\le\beta_c|\partial_e I|
\le6\beta_c(m-1)^2.
\tag{SF13}
\]

Thus one can separate an on-site constrained free energy from an interface interaction bounded by an area-order quantity. The separator bond energy per cell is also of order m squared. These are bounds which grow with scale, not a small interaction norm. The on-site constrained free energy can have volume-order size and the feasible label set changes with m.

There is nevertheless a uniform single-bit finite-energy statement in the interior-moment coordinates. Flipping one separator spin changes at most six original bonds, while every interior constraint is unchanged. Summing over the constrained interiors preserves the resulting likelihood-ratio bound. Therefore its conditional odds, given every other retained variable, lie between exp(-12 beta_c) and exp(12 beta_c). This does not bound the total long-range response of all interface bits or establish a Dobrushin contraction.

## 5. True local predictors and product backward kernels

For a real Schwartz source f, write X_a(f)=b_a sum_x f(ax) sigma_x. From (SF9),

\[
\boxed{\quad
M_m(f):=E[X_a(f)\mid Q_m]
=b_a\sum_{x\in\Sigma_m}f(ax)s_x
+b_a\sum_z\sum_{x\in I_z}
      f(ax)\,\pi_{I_z}^{s_{\partial I_z},t_z}(\sigma_x).
\quad}
\tag{SF14}
\]

Each term is a genuine local function of one interior moment label and its adjacent separator boundary. Its dependence range is O(m) fine sites, or O(ell) in physical units. The Schwartz sums converge absolutely. The formula identifies the true nonlinear predictor; no linear regression is substituted.

Now let M=2m and fix a coarse cell C. Its coarse interior I_C is partitioned by the extra fine separator spins

\[
(\Sigma_m\setminus\Sigma_M)\cap I_C
\]

and the fine open interiors I_B for B contained in C. Every new finer-record variable inside this parent cell is a function of spins in I_C and of the already fixed coarse separator boundary. Given Q_M, different parent interiors are independent by (SF9). Hence

\[
\boxed{\quad
K_{m\leftarrow M}(dr_m\mid r_M)
=\bigotimes_C K_C(dr_m^{\,C}\mid
                    s_{\partial I_C},t_C).
\quad}
\tag{SF15}
\]

Each K_C is explicitly the pushforward of the finite law pi_(I_C)^(s,t) to its fine internal separator spins and fine moment labels.

There is also an explicit partition-function form. Let E_sep^C be the sum of fine separator bonds having at least one endpoint in I_C; both endpoints must lie in I_C union its coarse separator boundary. Then a compatible fine internal record has weight

\[
K_C(r_m^C\mid s,t_C)
=\frac{
\mathbf1_{\{\mathsf T_{m\to M}(r_m^C,s)=t_C\}}
\exp\{\beta_c E_{\rm sep}^C\}
\prod_{B\subset C}Z_{I_B}(s_{\partial I_B},t_B)}
{Z_{I_C}(s_{\partial I_C},t_C)}.
\tag{SF16}
\]

The indicator is the exact coarse-moment compatibility relation. Bonds with both endpoints on the already fixed coarse separator are not included in E_sep^C. Decomposing the coarse constrained partition sum proves that the numerator sums to the denominator. Formula (SF16) is an exact contraction of local partition tensors; the growing tensor dimensions are retained.

### Factorization of the source reconstruction at each layer

The increment D_j=M_(m_j)(f)-M_(m_(j+1))(f) splits as

\[
D_j=\sum_C d_{j,C}.
\tag{SF17}
\]

In each parent C, d_(j,C) is the fine-record conditional prediction of the source on I_C minus its coarse-record prediction. The source on the coarse separator cancels exactly. The local tower identity gives E[d_(j,C)|Q_(m_(j+1))]=0. Given the coarse record these increments are independent over C. Thus

\[
w_j=\log E[e^{D_j}\mid Q_{m_{j+1}}]
=\sum_C w_{j,C},\qquad
w_{j,C}=\log E_{K_C}e^{d_{j,C}}\ge0,
\tag{SF18}
\]

and the RF reconstruction kernel is itself a product of finite local kernels

\[
\widetilde K_j
=\bigotimes_C e^{d_{j,C}-w_{j,C}}K_C.
\tag{SF19}
\]

Infinite sums and products can be obtained by truncating whole parent cells; the source is absolutely summable at fixed a, and the summable bounds below give the same identities directly.

## 6. The direct separator contribution is small at suitable scales

For 0<a<=1 and am<=1, a Schwartz seminorm gives

\[
\sum_{x\in\Sigma_m}|f(ax)|
\le C_f\frac{a^{-3}}m .
\tag{SF20}
\]

To prove it, bound the union by its three coordinate plane families. In one family the sampling spacings are am in the normal direction and a in each tangential direction. A summable Schwartz weight has lattice sum at most C (am)^(-1) a^(-2). This also includes the plane through the origin; the condition am<=1 is relevant.

Consequently

\[
A_{a,m}(f)=b_a\sum_{x\in\Sigma_m}f(ax)\sigma_x
\quad\hbox{satisfies}\quad
|A_{a,m}(f)|\le\delta_{\rm sep}(a,m)
\le C_f\frac{b_a a^{-3}}m.
\tag{SF21}
\]

The same deterministic bound, with factor two, controls arbitrary bounded changes of separator spins in this observable. At pressure normalization and ell comparable to a^theta it is O(a^(1/4-theta)); it tends to zero for theta<1/4.

This small direct field contribution is not a statement that separator information can be discarded from the conditional kernels. It is precisely that information which separates the interiors and carries the remaining dependence between them.

## 7. Stronger averaged rates from the existing flow

Q_m contains the moment-only record. The deterministic Taylor-plus-Neumann flow used in RG32--RG36 therefore remains available, with exactly the same terminal energy bound:

\[
E e^{s(X_a-M_m)}
\le e^{s^2\epsilon_{\rm av}^2/2},
\qquad
\epsilon_{\rm av}^2
\le C_{k,f}b_a^2a^{-5}\ell^{2k+4}
\le C_{k,f}a^{-1/2}\ell^{2k+4}.
\tag{SF22}
\]

The centering step works for this larger conditioning sigma-field because the polynomial source is still measurable. No Gaussian domination of an individual constrained interior law is claimed.

RF3 and RF19--RF28 now apply to the exact local kernels in (SF15)--(SF19). In the original state and under fixed original smooth-source tilts, the reconstructed full-spin law has KL O(epsilon_av to the fourth power) and total variation O(epsilon_av squared), uniformly through the growing number of dyadic stages.

There is a useful balanced choice:

\[
k=1,\qquad \ell\asymp a^{1/8}.
\tag{SF23}
\]

The predictor residual has every fixed Lp norm O(a^(1/8)), the direct separator contribution is O(a^(1/8)), and each predictor's physical dependence range is O(a^(1/8)). Thus the original field is approximated, in all fixed smeared moments, by the sum of the local interior predictors after dropping their explicit separator source term, with field error O(a^(1/8)). The complete source reconstruction, which still includes that term, has

\[
D_{\rm both}=O(a^{1/2}),\qquad
\mathrm{TV}=O(a^{1/4}).
\tag{SF24}
\]

These faster averaged conclusions do not hold uniformly under an arbitrary terminal-record reweighting. The next section provides a slower bound with that stronger quantifier.

## 8. A uniform bound for every constrained fiber

Fix a parent cell C of side m and physical size ell. Let P_(C,k) be the physical Taylor polynomial of f through degree k about its center and put

\[
r_{C,x}=f(ax)-P_{C,k}(ax),\qquad
F_C=b_a\sum_{x\in I_C}r_{C,x}\sigma_x,\qquad
\rho_C=b_a\sum_{x\in I_C}|r_{C,x}|.
\tag{SF25}
\]

The polynomial source on I_C is a function of the retained interior moments. Therefore it cancels both from the terminal residual and from the difference between fine and coarse conditional predictions in this parent.

The finite variable F_C lies in [-rho_C,rho_C] for every boundary and every feasible moment label. A conditional prediction of F_C also lies in that interval. After centering by its coarse conditional mean, its range still has width at most 2 rho_C.

For completeness, if Y has range width at most 2 rho and E Y=0, its log-mgf psi has psi(0)=psi'(0)=0 and

\[
\psi''(t)=\operatorname{Var}_t(Y)\le\rho^2.
\]

The variance bound follows from (Y-l)(u-Y)>=0 and (E Y-l)(u-E Y)<=(u-l) squared/4, and remains true under any exponential tilt. Integrating twice gives

\[
\log Ee^{tY}\le\tfrac12t^2\rho^2,
\qquad t\in\mathbb R.
\tag{SF26}
\]

Thus no mixing, association, Lee--Yang property, or variance estimate for the constrained finite system is needed.

### Uniform terminal residual and one-layer correction

Independence of parent interiors gives the full conditional bound

\[
E[e^{t(X_a-M_m)}\mid Q_m]
\le \exp\left\{\tfrac12t^2\sum_C\rho_C^2\right\}
\quad\hbox{for every feasible record}.
\tag{SF27}
\]

Likewise, for one reconstruction layer with parent side m,

\[
0\le w_j=\sum_Cw_{j,C}\le\tfrac12\sum_C\rho_C^2.
\tag{SF28}
\]

Taylor's remainder and a fixed summable derivative seminorm give

\[
\sum_{C,x\in I_C}r_{C,x}^2
\le C_{k,f}a^{-3}\ell^{2k+2}.
\]

Cauchy--Schwarz within each parent, whose interior contains at most m cubed sites, therefore yields

\[
\boxed{\quad
\sum_C\rho_C^2
\le C_{k,f}b_a^2a^{-6}\ell^{2k+5},
\qquad
\max_C\rho_C\le C_{k,f}b_a a^{-3}\ell^{k+4}.
\quad}
\tag{SF29}
\]

The first is a uniform conditional Gaussian proxy. It is weaker than the averaged flow estimate (SF22), but its quantifier covers all boundary records and all feasible exact constraints.

### Deterministic sum through all dyadic layers

At layer j use the parent physical side ell_(j+1)=2^(j+1-J) ell_J. Put s=2k+5. Equations (SF28)--(SF29) give

\[
0\le w_j\le C_{k,f}b_a^2a^{-6}\ell_{j+1}^{s}.
\]

Consequently

\[
\boxed{\quad
0\le S=\sum_{j=0}^{J-1}w_j
\le
\frac{C_{k,f}}{1-2^{-s}}\,
 b_a^2a^{-6}\ell_J^s
=:\Lambda_{a,m_J,k}.
\quad}
\tag{SF30}
\]

This is a pointwise bound on the entire accumulated source correction. Its constant has no dependence on J or on the retained values. The argument also covers a subsequence of dyadic levels; replacing it by every dyadic level only increases the positive geometric sum.

## 9. Pointwise likelihood control under arbitrary terminal reweighting

Let F(Q_(m_J)) be any nonnegative terminal-record weight such that 0<E F<infinity. At each fixed mesh X_a is bounded by the absolutely convergent deterministic sum b_a sum_x|f(ax)|, so the normalizers below are finite and positive.

Define the true weighted source law and the local multiscale reconstruction by

\[
\frac{d\mu_{X,F}}{d\mu}
=\frac{F e^X}{Z_{X,F}},\qquad
\frac{d\widetilde\mu_{X,F}}{d\mu}
=\frac{F e^{X-S}}{Z_{M_J,F}},
\tag{SF31}
\]

where Z_(M_J,F)=E[F exp(M_J)]. The second density is exactly normalized by the RF tower argument or the product kernels in (SF19). The weight F is present only in the coarsest marginal; it changes none of the conditional backward kernels or predictors, since it is measurable with respect to every retained sigma-field.

On their common support,

\[
\frac{d\widetilde\mu_{X,F}}{d\mu_{X,F}}
=e^{d_F-S},
\qquad
d_F=-\log E_{\mu_{X,F}}e^{-S}.
\]

Since 0<=S<=Lambda,

\[
\boxed{\quad
0\le d_F\le\Lambda,\qquad
e^{-\Lambda}\le
\frac{d\widetilde\mu_{X,F}}{d\mu_{X,F}}
\le e^\Lambda.
\quad}
\tag{SF32}
\]

The elementary entropy argument RF24--RF25 uses only S>=0 and therefore applies with this arbitrary F:

\[
\boxed{\quad
D(\mu_{X,F}\|\widetilde\mu_{X,F})
\le\tfrac12\Lambda^2,\qquad
D(\widetilde\mu_{X,F}\|\mu_{X,F})
\le\Lambda^2,\qquad
\|\mu_{X,F}-\widetilde\mu_{X,F}\|_{\rm TV}
\le C\Lambda.
\quad}
\tag{SF33}
\]

No original-law exponential moment is borrowed to control the reweighting. The pointwise geometric estimate (SF30) supplies the needed uniformity. In particular the estimate permits highly concentrated weights on rare feasible terminal records.

### Source radius and conditional analyticity

For a fixed source direction the local increment d_(j,C) is linear in its real coefficient and has absolute value at most 2 rho_C. When |z| rho_C is below a fixed small constant, conditional centering gives

\[
|E[e^{z d_{j,C}}\mid Q_{\rm coarse}]-1|
\le C|z|^2\rho_C^2<1/2.
\]

The branch of its logarithm vanishing at zero is then analytic, uniformly over the record, and bounded by C|z| squared rho_C squared. Summing cells and layers yields an absolutely convergent analytic correction with

\[
|S(z)|\le C|z|^2 b_a^2a^{-6}\ell_J^{2k+5}
\tag{SF34}
\]

on the guaranteed disk |z| max_(j,C) rho_C<c. The same argument applies to a fixed finite set of complex source coefficients with the sum of their absolute profile bounds. This is a source-domain statement; it is not analyticity of the retained interaction as a function of all moment labels.

## 10. A window with both uniform fibers and negligible separator source

Put ell_J comparable to a^theta. At actual pressure normalization,

\[
\Lambda=O(a^\eta),\qquad
\eta=(2k+5)\theta-\tfrac32,
\qquad
\delta_{\rm sep}=O(a^{1/4-\theta}).
\tag{SF35}
\]

Both quantities vanish if

\[
\frac{3}{4k+10}<\theta<\frac14.
\tag{SF36}
\]

This interval is nonempty for every k>=1. It is empty for k=0 with the present uniform bound; that is a limitation of this estimate, not a claim that moment-free separator fibers are intrinsically uncontrolled.

For the concrete choice

\[
k=1,\qquad \theta=\frac29,
\]

one obtains

\[
\begin{array}{ll}
\Lambda=O(a^{1/18}),&
D_{\rm both}=O(a^{1/9}),\quad \mathrm{TV}=O(a^{1/18}),\\
\delta_{\rm sep}=O(a^{1/36}),&
\|X_a-M_{m_J}\|_{L^p(\mu(\cdot\mid Q_{m_J}))}
       \le C_p a^{1/36},\\
\operatorname{range}_{\rm physical}=O(a^{2/9}),&
\max_{j,C}\rho_C=O(a^{13/36}).
\end{array}
\tag{SF37}
\]

The conditional residual moment bound is uniform over all feasible terminal records, by (SF27). The guaranteed complex source radius in (SF34) grows at least as a constant times a^(-13/36).

The reconstructed full-source likelihood estimates in (SF37) include the original source on Sigma_(m_J). If that source is removed, its deterministic difference is at most delta_sep. The induced source-tilted laws then differ in total variation by O(delta_sep), by their bounded likelihood ratio, and the logarithmic generating functions differ by at most delta_sep. This is a separate comparison; it must not be folded into the faster O(a^(1/18)) full-source reconstruction claim.

At this same terminal size the stronger averaged Gaussian flow still gives

\[
\epsilon_{\rm av}^2=O(a^{5/6}).
\]

Thus for the original state and fixed original smooth-source tilts, RF yields KL O(a^(5/3)) and total variation O(a^(5/6)). Those faster powers and the slower uniform powers concern different quantifiers. Arbitrary terminal-record reweighting uses (SF33), not these averaged rates.

For reference, the two useful choices are:

| Retained degree and block size | Averaged residual squared | Uniform accumulated correction | Direct separator source | Complete source-reconstruction error |
|---|---|---|---|---|
| k=1, ell comparable to a^(1/8) | O(a^(1/4)) | No vanishing bound from SF30 | O(a^(1/8)) | Averaged KL O(a^(1/2)), TV O(a^(1/4)) |
| k=1, ell comparable to a^(2/9) | O(a^(5/6)) | O(a^(1/18)) | O(a^(1/36)) | Uniform KL O(a^(1/9)), TV O(a^(1/18)); faster averaged rates as above |

The separator density itself is of order 1/m and tends to zero in both choices. Its number of bits per retained cell still grows like m squared.

### A stronger original-law separator estimate

The companion [separator-observables.md](separator-observables.md) develops a different bound using the original covariance and moment inequalities:

\[
\|A_{a,m}(f)\|_{L^p(\mu)}
\le C_{p,f}\frac{b_a a^{-5/2}}m
\le C_{p,f}\frac{a^{3/4}}{\ell}.
\tag{SF38}
\]

Its proof and source-tilt consequences belong to that companion note. It is stronger than the deterministic (SF21) for the original law, but it does not hold uniformly under an arbitrary concentrated terminal-record reweighting.

Combining that original-law interface estimate with the uniform fiber bound (SF30) permits k=0 and 3/10<theta<3/4. At theta=3/8, both the original-law separator moment scale and Lambda are O(a^(3/8)); the reconstruction itself has pointwise likelihood control, KL O(a^(3/4)), and total variation O(a^(3/8)). Thus only block sums are needed for that combined original-law regime. The deterministic all-record separator regime in (SF36)--(SF37) remains useful for its stronger quantifier. These two regimes must not be conflated.

The same companion develops the simpler observable obtained by weighting each interior block sum by the block average of f. At k=0 and theta=1/3 its original-law field error is O(a^(5/12)) and its source-tilt KL error is O(a^(5/6)); the uniform reconstruction bound here also vanishes, with Lambda=O(a^(1/6)). The companion additionally records the global GKS/GHS/Lee--Yang inheritance for the degree-zero retained vector, which is a positive linear image of the original spins. That global retained-law property is distinct from, and does not assert, those inequalities for individual constrained posterior fibers.

## 11. What has changed in the constructive obligation

For this enlarged record, the exact predictor and backward kernels are now local in a precise finite-cell sense. Conditional independence supplies a uniform smooth-source fiber estimate after retaining only a vanishing-density separator set and finitely many polynomial moments per block. The zero-source retained law also has an exact finite-range representation at every stage. These conclusions do not require a good-record/bad-record assertion or the old disagreement-cluster uniform-integrability target.

The remaining difficulty is quantitative control of the local retained model as its block size grows:

* the interface alphabet grows exponentially in m squared;
* constrained interior partition functions carry nontrivial critical information, with possible large changes across feasible moment labels;
* the available interface interaction bound is area-order, and not a uniform small-potential norm;
* exact moment constraints can destroy familiar ferromagnetic moment inequalities inside each fiber;
* no contraction to a fixed effective law, variance nondegeneracy, pure-power amplitude, higher-moment uniqueness, or special conformal covariance follows.

The algebraic partition-tensor contraction in (SF16) is closed if its boundary state space is allowed to grow. It is not the fixed-state-space, uniformly controlled effective-density class needed for a complete critical RG argument. Shrinking the direct field contribution of the separators also does not shrink their conditional-information role.

The previous original dimer-record locality target CP14 is neither proved nor disproved here. The record has deliberately been enlarged, and the claims are specific to that enlarged exact representation of the same original Ising state.

## Source and derivation record

* [retained-flow.md](retained-flow.md), RF1--RF28: the source reconstruction, its terminal Gaussian estimate, and the averaged multiscale entropy bounds. Those unchanged inputs are used at the scope explicitly stated in Section 7.
* [replica-geometry.md](replica-geometry.md), RG31--RG39: the deterministic multipole Taylor source and block-Neumann flow.
* [conditional-fluctuation.md](conditional-fluctuation.md), CF13--CF16, and [pressure-record-selection.md](pressure-record-selection.md), RS3: original Gaussian domination, centering under an enlarged record, and the actual pressure lower bound.

The separator posterior factorization, finite-range retained weight, local backward tensor, separator count, uniform bounded-range source estimate, pointwise accumulated correction, and arbitrary-record-reweighting bounds are proved above. They use the original nearest-neighbor DLR specification and finite algebra, with no additional imported critical estimate. No independent audit, formal verification, numerical experiment, or claim of literature novelty is made.
