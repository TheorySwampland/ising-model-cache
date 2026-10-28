# A scalar decimation orbit with vanishing source-experiment error

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
c394e0d3b62d4cf01af7377e8dff2867598377a1. The complete unit ENTRY.md
was reread. This note combines the new fixed-period hidden mass
theorem with an explicit original-state charge flow. All formulas
refer to the prescribed critical nearest-neighbor Ising free state.

## 1. Outcome and scope

At each fixed integer period L, retain just one original Ising spin
per L-cube. The exact retained law has a complete exponentially
local interaction, including all generated many-spin terms, and
every finite repeated decimation has the same property with its
own accumulated-period constants. This uses (HF13)--(HF16) of
[balaban-hidden-flow.md](balaban-hidden-flow.md).

A separate explicit charge-flow construction proves that the
cell-integrated source on these single retained spins approximates
the original smeared source in every fixed moment. It also
approximates the full-spin source experiment in symmetric relative
entropy, using the exact **zero-source** hidden reconstruction.
The bound does not contain the hidden susceptibility or correlation
length. At the pressure normalization its error tends to zero for
any integer schedule L(a)=o(a^(-1/2)).

The two results have distinct quantifiers. Source approximation
allows the explicit schedule just stated. Uniformly local action
truncation at a vanishing physical range is presently obtained for
an implicit, slower schedule. No period-uniform RG norm, uniform
contraction of the strong action, or non-Gaussian fixed point follows.
The same source flow also preserves the leading magnetic pressure
at every fixed period, with the explicit comparison in Section 8.

## 2. Exact scalar map and source map

Let mu be the original critical free state. For L>=1 partition the
lattice into half-open discrete cubes
\[
 B_z=Lz+\{0,\ldots,L-1\}^3,\qquad o_z=Lz.
\]
Define the coarse spin and its exact law on the rescaled lattice by
\[
 \eta_z=\sigma_{Lz},\qquad
 \nu_L=(\sigma\mapsto\eta)_*\mu .
 \tag{SD1}
\]
The coarse state space at each site is exactly {-1,+1}.

For real absolutely summable microscopic coefficients w, define
\[
 X(w)=\sum_xw_x\sigma_x,\qquad
 W_z=\sum_{x\in B_z}w_x,\qquad
 Y_L(w)=\sum_zW_z\sigma_{o_z}.
 \tag{SD2}
\]
The coefficients are integrated over the cell; a point-sampled
approximation to W_z is unnecessary. The discrepancy is a
cell-neutral linear source:
\[
 D_L(w)=X(w)-Y_L(w)=\sum_z\sum_{x\in B_z}r_x\sigma_x,
 \quad
 r_x=w_x-W_z\mathbf1_{\{x=o_z\}},
 \quad \sum_{x\in B_z}r_x=0.
 \tag{SD3}
\]
All quantities in (SD2)--(SD3) are defined on the same original spin
space. No approximation of the zero-source marginal is made.

## 3. A finite cell flow with an explicit energy bound

On the induced nearest-neighbor graph of B={0,...,L-1}^3, let
Delta_B be the positive graph Laplacian and G_B its inverse on
the mean-zero subspace, extended by zero on constants. The
minimum edge-flow energy for a mean-zero charge r is
\[
 \inf_{\operatorname{div}F=r}\sum_eF_e^2
   =r^TG_Br .
 \tag{SD4}
\]
Only the internal unordered edges of B occur. The equality follows
by taking F to be the gradient of G_B r and using discrete summation
by parts; adding a divergence-free flow increases the energy.

For L>=2 the Neumann eigenvalues and normalized tensor-product
eigenfunctions obey
\[
 \lambda_k=4\sum_{i=1}^3
          \sin^2\!\left(\frac{\pi k_i}{2L}\right)
       \ge \frac{4|k|^2}{L^2},
 \qquad
 \|\phi_k\|_\infty^2\le\frac8{L^3},
 \quad k_i\in\{0,\ldots,L-1\}.
 \tag{SD5}
\]
Consequently
\[
 \|G_B\|_{\rm op}\le\frac{L^2}{4},\qquad
 G_B(x,x)\le
  \frac2L\sum_{k\ne0}\frac1{|k|^2}\le14.
 \tag{SD6}
\]
For the last inequality group the nonnegative integer k by
max_i k_i=j. The shell has
(j+1)^3-j^3<=7j^2 members, each with |k|^2>=j^2.
This finite three-dimensional diagonal bound is the reason a
single anchor spin can carry the integrated cell charge.

For r=w-W delta_o and W=sum_B w, PSD Cauchy--Schwarz gives
\[
 \begin{aligned}
 r^TG_Br
 &\le2w^TG_Bw+2W^2G_B(o,o)\\
 &\le\frac{L^2}{2}\|w\|_2^2+28W^2\\
 &\le29L^3\|w\|_2^2 .
 \end{aligned}
 \tag{SD7}
\]
Here W^2<=L^3||w||_2^2; neither positivity nor regularity of w is
needed. The constant 29 is intentionally loose.

Choose this minimum flow in every cell. Different cells use
disjoint internal edge sets. Their sum has divergence equal to
the discrepancy in (SD3) and total energy at most
\[
 \sum_eF_e^2\le29L^3\sum_xw_x^2.
 \tag{SD8}
\]
For L=1 the discrepancy is identically zero. For infinite
absolutely summable w, first use finitely many complete cells and
then pass to the limit. The discrepancies converge absolutely as
spin functions, while the energy bounds increase to the right
side of (SD8).

## 4. Source and moment approximation under the original law

The original-state Gaussian domination used in
[conditional-fluctuation.md](conditional-fluctuation.md), CF13,
states
\[
 E_\mu\exp\!\left\{
 t\sum_eF_e(\sigma_{\operatorname{tail}e}
                 -\sigma_{\operatorname{head}e})\right\}
 \le
 \exp\!\left\{\frac{t^2}{2\beta_c}\sum_eF_e^2\right\}.
\]
Its published input is Fröhlich--Simon--Spencer Theorem 2.1
with the unordered-bond convention. Its passage to the prescribed
critical free state is already recorded there. It is used only
under the original law, never asserted for a constrained posterior.

Apply it to (SD8):
\[
 \boxed{
 E_\mu e^{tD_L(w)}
 \le e^{t^2d_L(w)^2/2},
 \qquad
 d_L(w)^2=\frac{29}{\beta_c}L^3\sum_xw_x^2 .
 }
 \tag{SD9}
\]
Spin-flip symmetry centers D_L. Integration of the resulting
Gaussian tail gives, for every fixed p>=1,
\[
 \|X(w)-Y_L(w)\|_{L^p(\mu)}
 \le C_p d_L(w).
 \tag{SD10}
\]
This holds for signed w. It uses no signed Loewner comparison.

For w_x=b_a f(ax) with f a fixed Schwartz test, lattice summation
gives
\[
 d_L(w)\le C_f b_a a^{-3/2}L^{3/2}.
 \tag{SD11}
\]
At the pressure normalization b_a=P^{-1}(a^3), the already
adopted critical pressure bound gives b_a<=C a^(9/4). Therefore
\[
 \boxed{
 \|X_a(f)-Y_{a,L}(f)\|_{L^p(\mu)}
 \le C_{p,f}a^{3/4}L^{3/2}=o(1)
 \quad\text{if }L=o(a^{-1/2}).
 }
 \tag{SD12}
\]
The family of such estimates is uniform when f ranges over a
set with a uniform lattice L2 summation bound. For a proposed
fixed power normalization b_a=c a^(3-Delta), the corresponding
bound is C a^(3/2-Delta)L^(3/2). This last assertion is a bound
on the coupled difference; it does not assert tightness of the
original field at that candidate normalization.

For every finite collection f_1,...,f_k and every fixed mixed
moment, (SD10), Hölder, and the already established pressure-source
moment bounds show that replacement of all X_a(f_i) by Y_(a,L)(f_i)
changes the mixed moment by o(1) under the schedule in (SD12).
Indeed telescope the product one factor at a time; each new
Y-factor is X minus a discrepancy with bounded fixed moments.
Thus all actual finite-dimensional pressure tangents and their
mixed moments are preserved by this scalar map.

## 5. A source-independent exact decoder and symmetric entropy

Let R_L be the sigma-algebra of all retained anchor spins and
let K_L^0 be the exact conditional law of the original full spin
configuration given R_L under mu. For L>=2, HF13 supplies its
unique hidden-kernel version for every retained record; the
following entropy calculation only needs the actual conditional
law almost surely.

Write X=X(w), Y=Y_L(w), D=X-Y, d=d_L(w), and define
\[
 d\mu_X=\frac{e^X}{E_\mu e^X}\,d\mu,\qquad
 d\mu_Y=\frac{e^Y}{E_\mu e^Y}\,d\mu.
 \tag{SD13}
\]
Because Y is R_L-measurable,
\[
 \mu_Y=\nu_L^Y K_L^0,\qquad
 d\nu_L^Y=\frac{e^Y}{E_{\nu_L}e^Y}\,d\nu_L .
 \tag{SD14}
\]
The decoder K_L^0 is the same for every source w. Thus (SD14)
is a precise coarse source experiment followed by zero-source
reconstruction.

Set S_t=Y+tD=X-(1-t)D and psi(t)=log E exp(S_t). The exact
relative-entropy identity is
\[
 D_{\rm KL}(\mu_X\Vert\mu_Y)
 +D_{\rm KL}(\mu_Y\Vert\mu_X)
 =\psi'(1)-\psi'(0)
 =\int_0^1\operatorname{Var}_{\mu_{S_t}}(D)\,dt .
 \tag{SD15}
\]
All sources here are linear and centered under mu, so Jensen
gives E exp(S_t)>=1. From (SD9),
E D^4<=16d^4. Cauchy--Schwarz, applied twice, gives
\[
 \begin{aligned}
 E_{\mu_{S_t}}D^2
 &\le(E_\mu D^4)^{1/2}
           (E_\mu e^{2S_t})^{1/2}\\
 &\le4d^2(E_\mu e^{4X})^{1/4}e^{2d^2}.
 \end{aligned}
 \tag{SD16}
\]
For the last step, Hölder gives
\[
 E_\mu e^{2S_t}
 \le (E_\mu e^{4X})^{1/2}
       (E_\mu e^{-4(1-t)D})^{1/2}
 \le (E_\mu e^{4X})^{1/2}e^{4d^2}.
\]

Combining (SD15)--(SD16) yields
\[
 \boxed{
 \begin{aligned}
 D_{\rm sym}(\mu_X,\nu_L^Y K_L^0)
   &\le4d^2(E_\mu e^{4X})^{1/4}e^{2d^2},\\
 \|\mu_X-\nu_L^Y K_L^0\|_{\rm TV}
   &\le d(E_\mu e^{4X})^{1/8}e^{d^2}.
 \end{aligned}}
 \tag{SD17}
\]
The TV inequality follows by applying Pinsker in both directions.
At a bounded pressure-source class, the Laplace factor is uniform
by [source-growth.md](source-growth.md). If d<=1, the symmetric
entropy is O(d^2) and TV is O(d), hence
\[
 D_{\rm sym}=O_f(a^{3/2}L^3),\qquad
 {\rm TV}=O_f(a^{3/4}L^{3/2}).
 \tag{SD18}
\]
Projection by any measurable observable only decreases each
relative entropy. The same bounds therefore hold for the retained
experiments themselves and for their continuum observables.

This is stronger in decoder scope than an approximation using a
different source-dependent conditional law for each source. The
decoder is exact and potentially costly; no finite-dimensional
description of K_L^0 or efficient sampling procedure is asserted.

## 6. Complete local actions and exact repeated composition

For every fixed L>=2, HF13 gives finite constants chi_L,xi_L
such that all finite hidden subgraphs of
Omega_L=Z^3\L Z^3 have arbitrary-real-field covariance row tails
chi_L exp(-r/xi_L) in ambient distance. The proof in the linked
note explicitly adopts the local current-surgery assertion
preceding Aizenman--Grimmett (4.7), extends its local weight
comparison to bounded inhomogeneous positive couplings, derives
a periodic critical gap, and then uses Aizenman--Barsky--Fernandez
Section 5.2 for periodic sharpness. This dependency is part of
the claim.

Applying the coupling-interpolation construction BIL9--BIL19
with ambient balls gives an exact potential for nu_L with a
finite exponentially weighted diameter norm. In schematic form,
\[
 \sum_{A\ni z}e^{\alpha_L\operatorname{diam}(A)}
                    \|\Phi_{L,A}\|_\infty<\infty
 \tag{SD19}
\]
uniformly in the coarse site z, for some alpha_L>0. Translation
periodicity of the construction gives a translation-covariant
potential on the rescaled coarse lattice. Its complete many-spin
dependence is retained. A small interaction, a volume-weighted
polymer norm, and preservation of every ferromagnetic inequality
by finite-range truncation are not consequences of (SD19).

If D_L denotes restriction to L Z^3 followed by relabeling, then
\[
 \boxed{
 D_M(D_L\mu)=D_{LM}\mu .
 }
 \tag{SD20}
\]
Likewise summing the source coefficients over an M-cube of
L-cells gives exactly the LM-cell coefficient in (SD2).
The tower property composes the exact zero-source conditional
kernels. Every finite chain L_1,...,L_k can be recanonicalized
using the terminal hidden set Omega_(L_1...L_k) and its complete
potential (SD19).

Thus the local scalar orbit exists at every finite depth, and
(SD9), (SD17) depend on the terminal period, not on the number
or order of intermediate integrations. The earlier restriction
to eliminations inside a single fixed separator network is
removed. The constants need not stay bounded with the terminal
period; HF17 proves that a uniform hidden susceptibility over
all periods would contradict the original critical divergence.

## 7. A full-mesh slow diagonal with local finite-volume actions

There is also an existence construction that simultaneously
loses a fraction tending to one of the spins, preserves sources,
and makes the action range vanish in physical units.

Choose nested periods L_j=3^j. Since chi_(L_j),xi_(L_j) are finite,
choose a decreasing sequence a_j->0 sufficiently small that
\[
 L_j+\chi_{L_j}+\xi_{L_j}\le a_j^{-1/4}.
\]
One can also require a_j<=2^(-j). Set L(a)=L_j on
(a_(j+1),a_j]. This defines a schedule for every sufficiently
small real mesh a, with
\[
 L(a)\to\infty,\qquad
 L(a)+\chi_{L(a)}+\xi_{L(a)}\le a^{-1/4}.
 \tag{SD21}
\]
No explicit estimate of the best allowable a_j is supplied.

With this schedule the direct anchor-source bounds become
\[
 d_{L(a)}=O_f(a^{3/8}),\qquad
 D_{\rm sym}=O_f(a^{3/4}).
 \tag{SD22}
\]
Separately, HF14 gives a hidden centered-source proxy
b_a a^(-3/2) sqrt(chi_L)=O_f(a^(5/8)); that sharper centered
estimate concerns the exact conditional predictor, not the
single-anchor expression in (SD2).

For a fixed physical box, let Lambda_a be its lattice
approximation, with |Lambda_a|<=C a^(-3). Condition on any full
original-spin exterior record and integrate the hidden spins
inside Lambda_a. The exact retained density is positive and
has the BIL coupling-interpolation representation. Set
\[
 r(a)=\left\lceil5\xi_{L(a)}\log(1/a)\right\rceil .
 \tag{SD23}
\]
The uniform complete-action truncation BIL21, with maximum
degree six and ambient balls, gives
\[
 \begin{aligned}
 \sup_\eta|\log W(\eta)-\log W^{(r)}(\eta)|
 &\le C\chi_{L(a)}|\Lambda_a|e^{-r(a)/\xi_{L(a)}}\\
 &\le C a^{7/4}.
 \end{aligned}
 \tag{SD24}
\]
Consequently
\[
 \boxed{
 \|\nu_{L,\Lambda_a}-\nu^{(r)}_{L,\Lambda_a}\|_{\rm TV}
 \le e^{C a^{7/4}}-1=O(a^{7/4}),\qquad
 a(2r(a)+3)=O(a^{3/4}\log(1/a))\to0.
 }
 \tag{SD25}
\]
The constants are independent of the exterior record and real
source backgrounds. This is a comparison of the entire retained
law in the finite original-spin volume. Mixing both conditional
laws against the same actual distribution of the full exterior
record preserves the estimate. Attaching the same exact hidden
conditional kernel to both also preserves TV.

The boundary and volume qualifiers are essential. Formula
(SD25) does not assert TV control on an infinite spin system or
stability of the zero-field infinite-volume critical state under
arbitrary small changes of its effective interaction. It also
does not replace the true exterior law by an independent one.
The explicit-power source schedule in (SD12) remains stronger
than the implicit schedule needed here for action locality.

## 8. Leading magnetic pressure is preserved

The separate derivation
[balaban-decimation-pressure.md](balaban-decimation-pressure.md)
applies (SD9) to constant sources in unions of complete cells.
If P_(dec,L)(t) denotes pressure increment per retained site, put
Q_L(h)=L^(-3)P_(dec,L)(L^3h). Translation averaging of the L^3
anchor offsets gives the lower bound, while Hölder and the GHS
source-dilation inequality give the upper bound
\[
 \boxed{
 P(h)\le Q_L(h)
 \le\left(\sqrt{P(h)}
       +\sqrt{\frac{29}{2\beta_c}}\,|h|L^{3/2}\right)^2.
 }
 \tag{SD26}
\]
The boundary convention and thermodynamic limit are paid directly
in the original nearest-neighbor model, with a boundary error
at most 2 beta_c times the number of crossing bonds. No effective
interaction-norm estimate is needed for this pressure comparison.

Since the already established critical lower bound is
P(h)>=c |h|^(4/3), h^2/P(h)->0, and therefore
\[
 L^{-3}P_{\mathrm{dec},L}(L^3h)\sim P(h)
 \quad\text{for every fixed }L.
 \tag{SD27}
\]
The same conclusion holds for increasing periods whenever
h^2L(h)^3/P(h)->0; L=o(|h|^(-2/9)) is a sufficient explicit
window from the available lower bound. This is relative
equivalence of leading pressures, not a proof that their
difference is an analytic quadratic term. It neither determines
a pressure exponent nor supplies pressure-tangent noncollapse.

## 9. What remains after scalar locality and source sufficiency

The decimated law nu_L is the actual marginal of the original
critical system. Its coarse variables can now be scalar, its
complete action is local at every fixed stage, and no source
information is lost at the stated continuum precision. These
statements remove two structural obstacles to a Bałaban-style
construction.

They do not estimate the critical strong part of Phi_L in a
period-independent norm. The missing step is a quantitative
flow of that strong interaction and its relevant source
responses as L grows. A slow diagonal cannot replace such
control or establish uniqueness of the full-mesh field law.

[balaban-nonlinear-flow.md](balaban-nonlinear-flow.md) supplies
complementary scalar-magnetization statements: relative
preservation of the entire nonlinear Laplace deficit and a
positive soft-pin third-cumulant identity. Those results concern
cell sums, whereas (SD1) retains single anchor spins. No relative
Binder bound for an arbitrarily sparse anchor mask is inferred
by interchanging these two maps.

The deterministic boundary chart and joint exceptional-response
bounds provide a different way to organize the remaining local
source dependence. A positive non-Gaussian lower budget, a
fixed-amplitude pure-power normalization, a unique full-mesh
limit, and full conformal covariance all remain unresolved.
This is a written exploratory derivation; no independent
mathematical audit or formal proof verification is claimed.

