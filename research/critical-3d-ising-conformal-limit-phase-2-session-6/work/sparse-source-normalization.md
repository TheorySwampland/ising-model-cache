# Sparse source interfaces: relative normalization, full moments, and entropy-controlled masks

Date: 2026-10-28, America/Los_Angeles. Continuation from main
`019237b81ace44cb09e2da689831736680094289`.
The unit `ENTRY.md` was reread in full. Other units were used read-only.
This note pays a concrete source-interface error; it does not prove the
intrinsic pressure exponent, amplitude drift, boundary-screening estimate,
or full scaling-limit proposition.

## 0. Results and ancestry

The central result is an **unconditional relative estimate**, so it
continues to be useful if the pressure-normalized Gaussian variance is
small. Removing a deterministic fraction of a Gaussian source, measured
by its weighted spatial volume, changes its variance and every fixed
even mixed moment by that same fraction in the original Gaussian variance
units. A power-decaying interface fraction therefore gives a summable
error in the variance normalizer's logarithmic scale increments.

The construction extends the translation argument in session 4's
[cut-compensation, NC1--NC3][cut], which already controls the one-spin
covariance profile of a box source by its total variance. The additions
here are the Gaussian autocorrelation constant, arbitrary weighted masks,
the relative full-moment/normalizer conclusions, and their entropy and
code-adaptive consequences. No broader priority claim is made.

For a record-adaptive mask, the relative mean-square error is bounded by
the removed volume fraction times the **paid full-law entropy plus
selector information**. The entropy calculation follows the mechanism in
session 10's [entropy-controlled-boundary-stencils, ES24a--ES24f][stencils],
now with a Gaussian source's actual variance as proxy. Combining its
already established local response-code entropy with a sparse-interface
geometry gives the explicit mesoscopic window

\[
                    \frac34<\alpha<1,
 \qquad \ell_R\asymp R^\alpha.
 \tag{GM1}
\]

In that window, any code-measurable interface mask satisfying the stated
per-output sparsity has a summable relative source error on geometric
scales. The statement does not assert that the complete nonlinear RG
error, or a hard-plus boundary change, is such a mask.

## 1. A relative one-spin influence bound for the actual Gaussian source

Use the prescribed critical nearest-neighbor infinite-volume free state
`mu`, its translation-invariant two-point function `G>=0`, and

\[
 \psi_R(x)=e^{-|x|^2/(2R^2)},\qquad
 Y_R=\sum_{x\in\mathbb Z^3}\psi_R(x)\sigma_x,
 \quad V_R^{\rm G}=\mathbb E_\mu Y_R^2>0,
 \quad c_R(x)=\mathbb E_\mu[\sigma_xY_R],\qquad R\geq1.
 \tag{GM2}
\]

These sums are absolutely convergent at each fixed `R`. The superscript
`G` distinguishes this Gaussian-source variance from the box variance
in the boundary-screening problem.

Let `Theta` be the theta error already derived in [Gaussian phase,
GP11--GP13][phase]:

\[
 \Theta(a)=\sum_{k\ne0}e^{-\pi^2|k|^2/a^2},\qquad
 \kappa_R=\pi^{3/2}[1-\Theta(1/R)]\geq\kappa_*>0,
 \quad \kappa_*:=\pi^{3/2}[1-\Theta(1)].
 \tag{GM3}
\]

Completing the square gives the Gaussian autocorrelation

\[
 A_R(z):=\sum_y\psi_R(y)\psi_R(y+z)
 =e^{-|z|^2/(4R^2)}
       \sum_y e^{-|y+z/2|^2/R^2}
 \geq\kappa_R R^3\psi_R(z).
 \tag{GM4}
\]

The theta bound is uniform in the parity of `z`; the last step also
uses `exp(-|z|^2/(4R^2))>=psi_R(z)`.

Translate the Gaussian source by a lattice vector `x`. Positivity of
every covariance summand and (GM4) imply

\[
 \operatorname{Cov}_\mu(Y_R,\tau_xY_R)
 =\sum_z A_R(z)G(x-z)
 \geq\kappa_R R^3 c_R(x).
 \tag{GM5}
\]

The two translated sources have the same variance. Cauchy--Schwarz
bounds the left side by `V_R^G`. Hence

\[
 \boxed{
 0\leq c_R(x)\leq\frac{V_R^{\rm G}}{\kappa_R R^3}
 \qquad(x\in\mathbb Z^3).
 }
 \tag{GM6}
\]

This is a relative bound in the *actual* source variance. It uses no
noncollapse assumption, pressure exponent, pointwise power law for `G`,
or continuum rotation theorem. It is the Gaussian version of the
already credited box translation argument.

## 2. Deterministic masks preserve the variance normalization

Let a deterministic removal mask satisfy `0<=eta_x<=1`, and put

\[
 D_{R,\eta}=\sum_x\eta_x\psi_R(x)\sigma_x,
 \quad \widetilde Y_{R,\eta}=Y_R-D_{R,\eta},
 \quad
 \rho_R(\eta)=R^{-3}\sum_x\eta_x\psi_R(x),
 \quad q_R(\eta)=\rho_R(\eta)/\kappa_R.
 \tag{GM7}
\]

The mask may have infinite support; the Gaussian weighted sum is finite.
It describes omission or attenuation of source weights, not deletion of
spins or bonds from the Gibbs measure.

Equation (GM6) gives

\[
 0\leq\operatorname{Cov}(D_{R,\eta},Y_R)
       \leq q_R(\eta)V_R^{\rm G}.
 \tag{GM8}
\]

Since both the removed and remaining sources have nonnegative weights,
`Var(D)<=Cov(D,Y_R)`. Expanding the remaining variance therefore proves

\[
 \boxed{
 \mathbb E D_{R,\eta}^2\leq q_R(\eta)V_R^{\rm G},\qquad
 0\leq1-
 \frac{\operatorname{Var}\widetilde Y_{R,\eta}}{V_R^{\rm G}}
 \leq2q_R(\eta).
 }
 \tag{GM9}
\]

For large masks the second upper bound is simply capped by one.

Let

\[
 \mathfrak b_R=(V_R^{\rm G})^{-1/2},\qquad
 \widetilde{\mathfrak b}_{R,\eta}
   =(\operatorname{Var}\widetilde Y_{R,\eta})^{-1/2}.
 \tag{GM10}
\]

Whenever `q_R(eta)<=1/4`, the remaining variance is positive and

\[
 \boxed{
 0\leq\log\frac{\widetilde{\mathfrak b}_{R,\eta}}
                      {\mathfrak b_R}
 \leq-\tfrac12\log[1-2q_R(\eta)]
 \leq2q_R(\eta).
 }
 \tag{GM11}
\]

Thus a disappearing interface fraction preserves any existing
pure-power amplitude of this variance normalizer, with ratio tending
to one, and also preserves failure of such an amplitude. It does not
select which alternative occurs in the original model.

More quantitatively, on any geometric sequence `R_j`, suppose
`sum_j rho_(R_j)(eta_j)<infinity`. Write
`d_j=log(tilde mathfrak b_j/mathfrak b_j)`. Then

\[
 \sum_j|d_{j+1}-d_j|
 \leq\sum_j(|d_{j+1}|+|d_j|)<\infty.
 \tag{GM12}
\]

Consequently replacing the Gaussian source by these masked sources
introduces only an absolutely summable difference in its logarithmic
normalization increments. This pays a representation-induced drift,
not the intrinsic signed drift of `b(a)/a^q` in the original problem.

## 3. Every fixed mixed moment has the same relative error scale

Let `a_(i,x)` be real deterministic source coefficients satisfying

\[
 |a_{i,x}|\leq A_i\psi_R(x),\qquad
 X_i=\sum_xa_{i,x}\sigma_x,
 \qquad
 \widetilde X_i=\sum_x(1-\eta_{i,x})a_{i,x}\sigma_x.
 \tag{GM13}
\]

Use a possibly different deterministic mask for each source, and set
`rho_i=rho_R(eta_i)`. For `n=2m`, the zero-field Ising pairing bound
and (GM8) give

\[
 \boxed{
 \left|\mathbb E\prod_{i=1}^{2m}X_i
            -\mathbb E\prod_{i=1}^{2m}\widetilde X_i\right|
 \leq(2m-1)!!\left(\prod_iA_i\right)
       \frac{\sum_i\rho_i}{\kappa_R}(V_R^{\rm G})^m.
 }
 \tag{GM14}
\]

All odd mixed moments vanish for both families by spin flip.

**Proof.** Telescope the difference of the two products, leaving one
removed-source factor in each term. Expand the deterministic coefficients
and take their absolute values. The Ising pairing inequality bounds the
even spin moment by the sum over its `(2m-1)!!` pairings. The removed
factor in the `i`th telescoping term is paired with some other factor.
That pair's covariance is at most

\[
 A_iA_j\operatorname{Cov}(D_{R,\eta_i},Y_R)
 \leq A_iA_j(\rho_i/\kappa_R)V_R^{\rm G}.
 \tag{GM15}
\]

Every remaining pair is bounded by `A_p A_q V_R^G`. Sum the pairings
and the telescoping terms. Absolute summability justifies the source
expansions, or they may first be made for finite sources and then
passed by truncation. Repeated lattice indices are allowed in the
standard pairing inequality. This proves (GM14).

Fixed joint cumulants are finite polynomials in these moments, so they
obey corresponding bounds of order
`(sum_i rho_i)(V_R^G)^m`, with constants depending on the fixed order
and the `A_i`. If one also normalizes the masked Gaussian by its own
variance, (GM9)--(GM11) give the same `O(rho)` comparison for every
fixed standardized even moment when `rho` is small.

At the actual pressure normalization

\[
 b_R=P^{-1}(R^{-3}),\qquad
 v_R=b_R^2V_R^{\rm G},
 \tag{GM16}
\]

the known source bound gives `sup_R v_R<infinity`. Multiplying (GM14)
by `b_R^(2m)` therefore yields an absolute `O(sum_i rho_i)`
pressure-field mixed-moment error, as well as the relative one.
No lower bound for `v_R` is needed.

This covers every fixed compactly supported smooth source family, since
each can be dominated by a constant times a fixed physical Gaussian,
and also fixed Gaussian dilates after taking a common wider envelope.
The constants depend on that envelope. An arbitrary Schwartz function
need not be Gaussian-dominated; a relative Gaussian-unit tail statement
for every Schwartz profile is not inferred without an additional
majorization argument.

## 4. A paid entropy budget for actual sparse source changes

The preceding variance proxy also controls a change of source law.
Let `mu_g` be the original Ising law with a fixed finite real spin
source `g`, and let `mu_(g+delta)` have the same couplings and source
increment satisfying

\[
 |\delta_x|\leq A b_R\eta_x\psi_R(x).
 \tag{GM17}
\]

Finite support can be replaced by absolutely summable sources by
truncation. The background `g` can have either sign.

The actual arbitrary-real-field covariance comparison of
Ding--Song--Sun, used at exactly the entrywise scope recorded in
[entropy-mode-transport, EM19--EM20][entropy], gives along the source path

\[
 \operatorname{Var}_{\mu_{g+s\delta}}
          \left(\sum_x\delta_x\sigma_x\right)
 \leq\sum_{x,y}|\delta_x|G(x-y)|\delta_y|
 \leq A^2 b_R^2\operatorname{Var}_\mu(D_{R,\eta})
 \leq A^2q_R(\eta)v_R.
 \tag{GM18}
\]

Only entrywise comparison is used; no signed Loewner inequality is
assumed. Twice integrating the logarithmic partition function along
`0<=s<=1` proves both orientations of the entropy bound:

\[
 \boxed{
 D(\mu_{g+\delta}\Vert\mu_g),\quad
 D(\mu_g\Vert\mu_{g+\delta})
 \leq\frac{A^2}{2\kappa_R}\rho_R(\eta)v_R.
 }
 \tag{GM19}
\]

For the forward orientation the integral is
`integral_0^1 s Var_s(delta dot sigma) ds`; for the reverse it is
`integral_0^1 (1-s) Var_s(delta dot sigma) ds`. The background need
not have bounded entropy for this pairwise comparison. In particular,
the actual pressure family gives an `O(rho)` bound, and Pinsker gives
an `O(sqrt(rho))` full-law total-variation bound.

### 4.1 Logarithmic generating functionals in the pressure-source ball

For the partition-function difference itself, impose the natural
additional bound `|g_x|,|g_x+delta_x|<=A_0 b_R`, with fixed `A_0>=1`.
Ferromagnetic field comparison yields, all along the path,

\[
 |\mathbb E_{\mu_{g+s\delta}}\sigma_x|
 \leq M(A_0b_R).
 \tag{GM20}
\]

Consequently, writing `K(g)=log mu(exp(sum g_x sigma_x))`,

\[
 \begin{split}
 |K(g+\delta)-K(g)|
 &\leq M(A_0b_R)\sum_x|\delta_x|\\
 &\leq A b_R R^3\rho_R(\eta) M(A_0b_R)
 \leq C_{A,A_0}\rho_R(\eta).
 \end{split}
 \tag{GM21}
\]

The last step uses the actual inequalities `hM(h)<=2P(h)`,
`P(A_0b_R)<=A_0^2P(b_R)`, and `P(b_R)=R^-3`.
This is a complete paid generating-functional error at fixed source
amplitudes, not a derivative inferred from a pressure upper bound.

### 4.2 The actual entropy-mode interface

If `delta` is supported on the retained exterior record of an
integration cube, it leaves the conditional interior Ising kernel
unchanged. Marginalization then transfers (GM19) to its actual record
laws. The premise of [EM10][entropy] is therefore paid for this class
of sparse pressure-scale record-source changes.

More directly, if that conditional boundary Hessian satisfies the
adopted bound `0<=H(r)<=C m I`, its averaged response changes by at
most

\[
 \frac1m\left\|
 E_{\mu_{g+\delta}}H-E_{\mu_g}H\right\|_{\rm op}
 \leq C\|\mu_{g+\delta}-\mu_g\|_{\rm TV}
 \leq C_A\sqrt{\rho_R(\eta)v_R}.
 \tag{GM22}
\]

For a quadratic form, its normalized value lies in a fixed bounded
interval, which proves the first inequality. This controls the averaged
conditional response with the same kernel; it does not absorb the
covariance of conditional means into that matrix. Source changes inside
the integrated region change the kernel and need their own comparison.

## 5. Record-adaptive masks with a paid information cost

For a deterministic mask of cost at most `rho`, directional GHS and
spin flip give the stronger source estimate

\[
 E_\mu e^{tD_{R,\eta}}
 \leq\exp\left\{\frac{t^2}{2}
            \frac{\rho}{\kappa_R}V_R^{\rm G}\right\},
 \qquad t\in\mathbb R.
 \tag{GM23}
\]

The same bound, multiplied by `A^2` in its proxy, holds for a signed
fixed source dominated by `A psi_R` and then removed by that mask.
For signed coefficients, expand the zero-field exponential and bound
by the absolute-coefficient source before applying GHS.

Let `nu<<mu` be any full-spin law with `D(nu||mu)<=D`, and select a
mask `Q` by a probability kernel seeing only an exterior record `G`.
Every possible selected mask is required to have `rho_R(Q)<=rho`.
Write `Xi` for the joint spin-mask law and `pi` for its mask marginal.
Assume the selector information `I_Xi(Q;G)` is finite.

The entropy chain rule and the selection restriction give

\[
 D(\Xi\Vert\mu\otimes\pi)
 =D(\nu\Vert\mu)+I_\Xi(Q;\sigma)
 =D(\nu\Vert\mu)+I_\Xi(Q;G).
 \tag{GM24}
\]

Under the product reference, the mask is independent of the original
spins. Gaussian integration of (GM23) gives

\[
 E_{\mu\otimes\pi}
 \exp\left\{\frac{D_{R,Q}^2}
                  {4(\rho/\kappa_R)V_R^{\rm G}}\right\}
 \leq\sqrt2.
 \tag{GM25}
\]

The entropy variational inequality now proves

\[
 \boxed{
 \frac{E_\Xi D_{R,Q}^2}{V_R^{\rm G}}
 \leq\frac{4\rho}{\kappa_R}
       \left[D+I_\Xi(Q;G)+\tfrac12\log2\right].
 }
 \tag{GM26}
\]

For a signed source dominated by `A psi_R`, multiply the right side
by `A^2`. A zero mask cost is interpreted directly, with zero error.
This estimates the actual removed-source random variable even though
the mask is record-adaptive. It does not apply the deterministic
pairing argument of Section 3 to a random coefficient field.

### 5.1 Pressure-source laws pay the full-law entropy

If `nu=mu_X=e^X mu/mu(e^X)` and `X=b_R sum f(x/R)sigma_x` is a
fixed Gaussian-dominated or compact smooth source, then the actual
source-pressure bound gives `log mu(e^(2X))<=C_f`. Convexity and
`mu(X)=0` give

\[
 D(\mu_X\Vert\mu)\leq\log\mu(e^{2X})\leq C_f,
 \qquad
 A_X:=\frac{\mu(e^{2X})^{1/2}}{\mu(e^X)}\leq e^{C_f/2}.
 \tag{GM27}
\]

These are the full-spin laws required by ES24d--ES24f, not arbitrarily
postulated record marginals.

### 5.2 A concrete mesoscopic window using the actual response codes

The response-code result quoted in [ES24d][stencils] states that a
cell of side `ell`, with its specified source ball and logarithmic
accuracy schedule, has a finite local record code `T` satisfying

\[
                  H_{\mu_X}(T)=\ell^{o(1)},
 \tag{GM28}
\]

uniformly for fixed `A_X`. The exceptional branch pays the exact
boundary record; (GM28) does not claim small entropy of the raw record.

Consider `O((R/ell_R)^3)` such cells in one fixed physical observation
box, and let `T_R` be their joint code. Shannon subadditivity gives

\[
 H_{\mu_X}(T_R)
 \leq O((R/\ell_R)^3)\,\ell_R^{o(1)}.
 \tag{GM29}
\]

Suppose a mask is selected solely from this joint code, or from a
random kernel seeing only it, and **every possible output removes at
most `C R^3/ell_R` sites** within that observation box. Since
`psi_R<=1`, its weighted cost is at most `C/ell_R`. Fixed-width cell
interfaces have exactly this sparsity; the assumption also permits
code-adaptive choices of a set with the same cardinality bound.
Data processing gives `I(Q;G)<=H(T_R)`. Equations (GM26)--(GM29) yield

\[
 \frac{\|D_{R,Q}\|_{L^2(\mu_X\otimes K)}}{\sqrt{V_R^{\rm G}}}
 \leq C_f\left[
 \ell_R^{-1}\left(1+(R/\ell_R)^3\ell_R^{o(1)}\right)
                    \right]^{1/2}.
 \tag{GM30}
\]

Taking an integer or dyadic `ell_R` comparable to `R^alpha`, with
`0<alpha<1`, gives

\[
 \boxed{
 \frac{\|D_{R,Q}\|_{L^2(\mu_X\otimes K)}}{\sqrt{V_R^{\rm G}}}
 \leq R^{3/2-2\alpha+o(1)}.
 }
 \tag{GM31}
\]

Hence every fixed `3/4<alpha<1` pays a summable relative error on
dyadic `R`. Multiplying numerator and denominator by `b_R` gives the
same relative estimate for the pressure-normalized source, even if
its variance tends to zero. With the known uniform variance upper
bound, the corresponding absolute `L^2` error is also summable.

This is an explicit class of allowed code-adaptive source-interface
operations. A separate construction must show that any particular RG
error is representable by such a mask and is selected by those codes.
The estimate does not establish code-measurability of a strong
eigenvector, compression of the full retained interaction, or a
contraction between distinct field laws.

## 6. Geometric applications and the exact remaining boundary obstruction

### 6.1 Deterministic source interfaces

An outer layer of thickness `1<=w<=R` around a cube of side comparable
to `R` has `O(R^2 w)` sites and therefore `rho=O(w/R)`. All deterministic
relative normalizer and moment conclusions hold with that error.

Likewise, fixed-width separators for cells of side `ell_R` inside
a fixed physical observation box have `rho=O(1/ell_R)`. On geometric
scales, any power growth `ell_R~R^alpha`, `alpha>0`, makes their
deterministic errors summable. The stronger restriction `alpha>3/4`
in (GM31) pays the information cost of the stated *joint adaptive*
selection; it is not required for a prescribed deterministic grid.

The same argument controls relative Gaussian-source truncation:
remove weights outside a large fixed physical box and use the small
Gaussian weighted tail in (GM7). This remains a relative statement
even before pressure noncollapse is known.

### 6.2 Hard plus is a different operation

The physical plus boundary is represented by order-one boundary
couplings or by conditioning an actual exterior layer `T_R` to all
plus. It is not a pressure-amplitude source deletion. If
`E_R={sigma_x=+ for every x in T_R}`, finite energy gives an explicit
full-law entropy scale. Set

\[
 \delta_\beta=(1+e^{12\beta_c})^{-1}>0.
 \tag{GM32}
\]

Conditioning on all other spins puts each one-spin plus probability
between `delta_beta` and `1-delta_beta`; conditioning only on a
subset preserves these bounds by averaging. Sequential conditioning
therefore gives

\[
 \delta_\beta^{|T_R|}\leq\mu(E_R)
       \leq(1-\delta_\beta)^{|T_R|},
 \qquad
 D(\mu(\cdot\mid E_R)\Vert\mu)=-\log\mu(E_R)=\Theta(R^2).
 \tag{GM33}
\]

This concerns the full hard-conditioning law. It does not assert that
the entropy of its interior or scalar marginal has order `R^2`.
It shows why the bounded full-law entropy hypothesis for ordinary
pressure-source experiments cannot silently be applied to hard plus.

There is also an exact geometric distinction in the neutral-tile
method. The all-ones boundary vector lies in the range of every
projection onto tile constants used in ES10. The constant positive
boundary path therefore has **zero discarded component** in that
decomposition. Small errors in neutral discarded modes do not estimate
its retained coherent response.

Thus the unpaid standardized boundary mean
`u_R=nu_R(S_(B_R))/sqrt(Var_mu S_(B_R))` remains a problem about that
coherent boundary influence. Equations (GM19)--(GM31) pay sparse
source bookkeeping and its code-adaptivity; they neither bound `u_R`
nor its prefix averages. No conditional boundary-screening hypothesis
from [pressure-boundary-scaling.md][boundary] is used in proving the
new relative normalization estimate.

## 7. Source and claim ledger

* [Unit problem](../input/problem.md) and [entry](../ENTRY.md): exact
  original state, normalization target, and exploration scope.
* [Session-4 cut-compensation, NC1--NC3][cut], read at the continuation
  snapshot: the preexisting box covariance-profile translation argument.
  GM4--GM6 adapt it to the Gaussian autocorrelation and weighted masks.
* [Gaussian phase, GP11--GP13][phase]: the exact Gaussian autocorrelation
  theta bound. The unchanged baseline was not independently audited.
* [Source growth][growth]: actual arbitrary-source pressure bound,
  pressure-inverse normalization, and uniform fixed-source moments.
* [Pressure boundary scaling, BS5][boundary]: an explicit uniform upper
  bound for the pressure-normalized Gaussian variance, if a numerical
  constant is desired. Its conditional boundary conclusions are not used.
* [Session-8 entropy-mode-transport, EM19--EM20][entropy]: the precise
  arbitrary-real-field DSS covariance scope and source entropy identity;
  EM10 distinguishes a common averaged-response space from full-law
  contraction and from conditional-mean covariance.
* [Session-10 entropy-controlled-boundary-stencils, ES24a--ES24f][stencils],
  same snapshot: entropy plus selector-information mechanism, and the
  quoted actual local response-code entropy at fixed `A_X`. The original
  code is session 2's `balaban-response-code.md`, BRQ17--BRQ23, explicitly
  credited by that source. We use its stated entropy result, not an
  unproved eigenvector approximation.
* The standard zero-field Ising pairing bound is used at its full
  deterministic-source scope in GM14; it is the same pairing input used
  in the prior pressure-dilation and source notes. No pairing property
  is asserted for arbitrary entropy tilts or adaptive coefficient fields.

The new deductions are GM6--GM14, the sparse-source budget at the actual
relative variance scale, and its code-adaptive consequence GM31. They
remove a summable source-interface contribution from normalization
bookkeeping. Intrinsic amplitude convergence, noncollapse, higher-law
uniqueness, and special conformal covariance remain open.

[cut]: ../../critical-3d-ising-conformal-limit-phase-2-session-4/work/cut-compensation.md
[phase]: gaussian-variance-phase.md
[growth]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md
[boundary]: pressure-boundary-scaling.md
[entropy]: ../../critical-3d-ising-conformal-limit-phase-2-session-8/work/entropy-mode-transport.md
[stencils]: ../../critical-3d-ising-conformal-limit-phase-2-session-10/work/entropy-controlled-boundary-stencils.md

## Twelfth-batch continuation: sparse changes of the spin law

[Local normalization drift](local-normalization-drift.md),
ND1--ND37, treats a different operation from source omission:
an arbitrary normalized nonnegative likelihood on \(N_R\)
original spins. A monotone coupling gives whole-field cost
\(O(N_R\sqrt{\chi_R/R^3})\), without a likelihood-strength
or conditioning-probability denominator.
Fixed finite defects have centered Gaussian variance ratio
\(1+O(R^{-1})\), every fixed logarithmic derivative has the
same error, and their normalizer drift is absolutely integrable.
An explicit bounded one-site oscillatory prior shows why a
changing defect needs a paid speed for absolute drift.
The source-omission results above and the new law-perturbation
results retain their distinct definitions and scope.
