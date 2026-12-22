# An explicit growing radius for the complete stress contact collar

Date: 2026-10-29 (America/Los_Angeles). Thirteenth exploration batch.
This continuation adopts a concurrent session-8 author derivation at
`main@1b06ccbc400418ef9e568767ae95ea48c3e18d9f`. It does not provide
an independent review of that source. The new conclusions below are
conditional on precisely the original-Ising estimate specified in
Section 1; no additional model or continuum-limit hypothesis is added.

## 1. The quantitative input and its exact use

Write `R=a^(-1)` and, at sufficiently large real scales,

\[
T_R=\log\log\log R.
\tag{QSC1}
\]

The source [GWR11][GWR] includes the actual critical nearest-neighbor
Ising law directly, as its parameter value `g=infinity`. Its relevant
assertion is: if `O,P` are spin-odd local functions supported on
`B_ell`, with uniformly bounded sup norms, then

\[
\sup_{|x|_\infty\ge N}
\left|\frac{\mu[O\,\tau_xP]}{G(x)}
                 -\lambda_O\lambda_P\right|
 \le C\exp\left(-\frac{cT_N}{D_\ell}\right),
\qquad D_\ell^2\le c_0T_N,
\tag{QSC2}
\]

where `D_ell=1+2|D(B_ell)|<=1+12|B_ell|` and `D(B_ell)` is
the set of ordinary edges incident to that box. The source also
states the corresponding one-insertion/spin estimate. Its constants
are uniform over the bounded functions, their positions within the
box, and the remote endpoint direction. The additional geometric
condition `ell+2<=c(log N)^(1/4)` in GWR6 is automatically satisfied
by the radii used below.

For each fixed record the source coefficient equals the already
adopted `lambda` of CT4: both are identified by the same original-law
far-spin ratio. This identifies them before allowing the record to
vary with `R`; no exchange of a growing-support and endpoint limit
is required.

The inspected proof interfaces are GWR6--GWR11: the complete
endpoint-current total variation estimate has error
`C exp(-c T_N/d)`, the bounded physical insertion costs
`exp(C D_ell)`, and `D_ell^2<=c_0T_N` absorbs that cost. The
companion UQR1--UQR13 supplies its uniform splitting/count inputs.
We adopt the stated result at `g=infinity`, rather than transfer
an estimate from a different prior. No sourced-exterior mixing or
global connectivity-limit statement is included in QSC2.

## 2. The previously qualitative collar modulus is now explicit

Retain all notation and actual midpoint grids of [CT][CT]. For
`d` in its finite axial/plaquette pair array and
`z in K_d(L)=B_L union(d+B_L)`, the source-centered residual is

\[
\widehat O_{d,z}
 =\sigma_{-z}\sigma_{d-z}\sigma_0
       -\lambda_{\sigma_0\sigma_d\sigma_z}\sigma_0.
\tag{QSC3}
\]

It is supported on `B_{L+2}`, is spin odd, has sup norm at most
four, and satisfies `lambda_Ohat=0`. These are exactly CT17's
records, including the repeated-label cases. Apply QSC2 to
`O=P=Ohat_{d,z}` and take the maximum appearing in CT18. It gives

\[
\boxed{\quad
\varepsilon_L(N)
 \le C\exp\left(-\frac{cT_N}{D_{L+2}}\right),
\qquad D_{L+2}^2\le c_0T_N.
\quad}
\tag{QSC4}
\]

The maximum introduces no cardinality factor because the source
bound is already uniform over its bounded observable class. The
sum over collar sites in CT22 still costs `O((L+1)^3)`; that cost
is retained in the next section.

Only GWR11 is needed here. In particular, we do not apply the
source's whole-field theorem GWR14 to an aggregate collar record
whose total influence grows with `L`, nor assume a common bounded
influence array for unrelated records. The existing CT near/far
covariance proof handles each residual and sums the stated costs.

## 3. Complete error and an explicit schedule

Use the unchanged M0 susceptibility budgets of CT3, including
`b_a^2 R^3 chi(R)<=C_M` and `chi(R)>=cR^(4/3)`. Insert QSC4
into CT30 and choose

\[
N=\lfloor R^{1/4}\rfloor.
\tag{QSC5}
\]

For sufficiently large `R`, `T_N` is comparable to `T_R` and
`D_{L+2}<=C(L+3)^3`. If `(L+3)^6<=c_1T_R`, with a sufficiently
small fixed `c_1`, all the source conditions are satisfied. The
complete collar error then has the explicit bound

\[
\boxed{\begin{split}
\delta_a(L)\le C\bigg[&
(L+1)^3\exp\left(-\frac{cT_R}{(L+3)^3}\right)
 +(L+1)^3R^{-7/24}\\
&+(L+3)^4\{R^{-2}+R^{-4/3}\}\bigg].
\end{split}}
\tag{QSC6}
\]

To check the powers, the near-pair term after the square root in
CT22 is
`N^(3/2)/sqrt(chi(R))<=C R^(3/8-2/3)=C R^(-7/24)`.
The symmetric profile error is at most `C R^(-2)(L+3)^4`, and
the complete two-source collar overlap is at most
`C R^(-4/3)(L+3)^4`. Thus QSC6 includes every part of CT30;
it is not only a bound on the far current window.

In particular, choose a sufficiently small constant `kappa>0` and

\[
\boxed{\quad
L(R)=\left\lfloor\kappa T_R^{1/6}\right\rfloor.
\quad}
\tag{QSC7}
\]

Then `L(R)->infinity` and all terms in QSC6 are bounded by

\[
\boxed{\quad \delta_a(L(R))\le C e^{-c\sqrt{T_R}}.\quad}
\tag{QSC8}
\]

The factor `L^3=O(sqrt(T_R))` is absorbed by decreasing the positive
exponential constant. The powers of `R` are smaller still.
More generally, for `0<alpha<=1/6`,
`L(R)=floor(kappa T_R^alpha)` gives
`delta_a(L(R))<=C exp(-c T_R^(1-3alpha))`. At `alpha=1/6`
the constant must be sufficiently small; for `alpha<1/6`, every
fixed positive `kappa` satisfies the source-size condition eventually.

Thus the complete CT29 and CT38 conclusions now hold at the
explicit radius QSC7. In particular,

\[
\begin{split}
\mathcal C^{\rm col}_{a,L(R)}(h;f,g)
 &=-\Theta_{L(R)}B_a(h;f,g)+O(e^{-c\sqrt{T_R}}),\\
\operatorname{Cov}(\mathcal T_a^0(h),\Phi_a(f)\Phi_a(g))
 &=\mathcal E_{a,L(R)}(h;f,g)
       -\Theta_{L(R)}B_a(h;f,g)+O(e^{-c\sqrt{T_R}}).
\end{split}
\tag{QSC9}
\]

The constants are uniform on the fixed bounded test families used
in CT. The second line includes both external-source overlap and
the exact signed axial/plaquette array. For a pointwise tracefree
test, the full collar response vanishes with the displayed rate.

## 4. A finite-separation calibration of the running contact

The same input permits replacing the limiting local amplitudes by
one explicit far-spin experiment. For `|y|>=N`, define

\[
\widehat\Theta_{L,y}
 =\frac\beta2\sum_{z\in K_{2e_1}(L)}
 \frac{\operatorname{Cov}
       (\sigma_0\sigma_{2e_1},\sigma_z\sigma_y)}{G(y)}.
\tag{QSC10}
\]

Every summand is nonnegative. Apply the one-insertion form of
GWR11 to `O_{d,z}=sigma_0 sigma_d sigma_z-G(d)sigma_z`, whose
sup norm is at most two and support is in `B_{L+2}`. Its coefficient
is exactly `c_d(z)`, so

\[
|\widehat\Theta_{L,y}-\Theta_L|
 \le C(L+1)^3
        \exp\left(-\frac{cT_N}{D_{L+2}}\right).
\tag{QSC11}
\]

For example, choose `y_R=ceil(R^(1/4))e_1` and the collar QSC7.
Then the calibration error is `O(exp(-c sqrt(T_R)))`. Since M0
bounds `B_a`, `Theta_{L(R)}` may be replaced by
`Thetahat_{L(R),y_R}` in QSC9 and in CT38 with the same error
form. This is a finite *source-separation* prescription in the
original infinite-volume state; it is not an estimate of finite
simulation-volume error or a numerical evaluation.

## 5. What becomes quantitative, and what remains open

This adoption replaces CT Section 7's unspecified slow diagonal
by QSC7 and pays its complete matching cost. It does not make the
exterior current response vanish. Nor does it remove the running
scalar contact. CT24 gives only
`Theta_{L(R)}<=C T_R^(1/3)` at the maximal radius. The original
finite-mesh quantity `B_a` must remain next to it; convergence of
`C_a` without a rate cannot be multiplied by this growing bound.

The contact-mass divergence in [CG][CG] remains a different result:
the nearest-neighbor mass and the absolute actual tensor-array
mass are nonsummable, while axial `Theta_infinity` alone remains
unresolved. Neither GWR11 nor QSC4 is a statement that the two
rooted current clusters connect almost surely. Quantitative local
current records do not supply convergence of a global avoidance
event.

Finally, the error `exp(-c sqrt(log log log R))` does not survive
an additional factor `R` or `R^2`. Thus this result cannot be used
to erase the derivative-enhanced vector or a signed raw Ward
remainder by multiplying the local projection estimate. It supplies
the stated growing collar, its contact calibration and its complete
source-overlap budget only.

### Source pins

The adopted [growing-window source][GWR] has blob
`91f0253db453246f05d0278bad2f19cdb0781778`; Sections 2--7 were
read at commit `1b06ccbc400418ef9e568767ae95ea48c3e18d9f`, with
GWR6--GWR11 the operative theorem/proof interface. Its companion
[uniform-rates source][UQR] has blob
`5001b874462b8182ef12fff8ac77803ac94587b7`; its parameter corridor,
count budgets and original-Ising endpoint scope were read. Their
unchanged underlying current and deconvolution proofs were adopted,
not independently re-audited. These are repository author derivations,
not a claim that a public theorem already states QSC8 or QSC9.

[CT]: current-stress-local-transport.md
[CG]: current-contact-growth.md
[GWR]: https://github.com/TheorySwampland/ising-model-cache/blob/1b06ccbc400418ef9e568767ae95ea48c3e18d9f/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/growing-window-current-projection.md
[UQR]: https://github.com/TheorySwampland/ising-model-cache/blob/1b06ccbc400418ef9e568767ae95ea48c3e18d9f/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/uniform-quartic-rates.md

## Fourteenth-batch continuation: an unbounded contact at the paid radius

The statement in Section 5 that axial growth is unresolved is
superseded by [AC1--AC14b](axial-contact-response.md). Its
two-sided comparison for all fixed nonzero pair contact densities
proves **`Theta_L->infinity`**. Consequently both `Theta_(L(R))`
and its QSC10 finite-separation calibration diverge at the explicit
QSC7 radius, while QSC8/QSC11 still pay their absolute errors.
This does not supply an effective rate of divergence in `R`.

[TR1/TR9](trace-contact-renormalization.md) prove negative-infinite
bare trace magnetic responses for the specified nonnegative
compact source and trace profile at exact variance normalization.
Those divergences already follow by taking fixed-collar limits;
the present quantitative adoption additionally gives TR7's
explicit growing-collar bound.

TR20--TR27 apply the same bounded-odd and overlap budgets to
nearest-neighbor energy and construct the bounded running
coefficient `kappa_L=Theta_L/S_L^nn`. Its leading thermal collar
cancels the axial scalar collar with error `O(exp(-c sqrt(T_R)))`
at the historical QSC7 radius. The new adoption below improves
both that radius and its error.
TR24--TR25 also pay the finite-separation coefficient calibration,
provided the identical coefficient is retained in the observable
and its exterior sum. No amplified error is discarded. Collar
cancellation does not estimate that signed exterior Ward term,
and no limit of `kappa_L` is established. The source pins and
conditional scope of QSC2 remain unchanged.

## New fourteenth-batch quantitative adoption: a larger complete collar

This continuation adopts session 8's [global growing odd projection][GOP]
at `main@fda7cbce9b472820753016f19dd642be9f3b9b9c`, blob
`2a0cd8a8d852e5859b06fc4aa0be5629fd021f31`. Sections 1--4,
including the original-Ising endpoint and GOP7, were read directly.
This is a new repository-author input, not an independent review
of its proof or a claim of a previously published theorem.
QSC1--QSC11 remain valid historical estimates with their original
source pin. The improvement here uses the distinct GOP7 estimate.

### Individual bounded odd records

Fix an accuracy exponent `0<gamma<1/2`, independently of the mesh.
At the source's parameter `g=infinity`, the spin law is exactly
the prescribed critical nearest-neighbor Ising law. For bounded
odd records `O,P` supported on `B_ell`, with fixed sup-norm bound,
GOP7 gives

\[
\sup_{|x|_\infty\ge N}
\left|\frac{\mu[O\,\tau_xP]}{G(x)}
                         -\lambda_O\lambda_P\right|
 \le C\exp(C_\gamma D_\ell-\gamma T_N),
\qquad
\ell+2\le c(\log N)^{1/4}.
\tag{QSC12}
\]

The corresponding one-insertion/spin estimate has the same form.
The source coefficient agrees with the inherited `lambda` by the
uniqueness of the fixed-record far-spin ratio. The old condition
`D_ell^2<=c_0 T_N` is not required by QSC12. A small linear budget
`D_ell<=c_gamma T_N` suffices to make this new error small.

Apply QSC12 separately to the residuals QSC3. Their supports are
`B_(L+2)`, their norms are at most four, and their coefficients
vanish. The maximum in CT18 therefore satisfies

\[
\boxed{\quad
\varepsilon_L(N)
 \le C\exp(C_\gamma D_{L+2}-\gamma T_N),
\qquad L+4\le c(\log N)^{1/4}.
\quad}
\tag{QSC13}
\]

Uniformity over individual bounded records pays this maximum.
The collar sum still costs `O((L+1)^3)` below. GOP8's common
influence-envelope condition concerns whole fields and is not
needed for this application to individual CT residuals.

### Full error, including the collar sum and overlap

Keep M0 and `N=floor(R^(1/4))` exactly as in QSC5. At large `R`,
`T_N=T_R+o(1)` and `D_(L+2)<=C(L+3)^3`. The square root in CT22
only changes the fixed positive constants in the exponential.
Inserting QSC13 in the complete CT30 budget gives

\[
\boxed{\begin{split}
\delta_a(L)\le C\big[&
(L+1)^3\exp\{C(L+3)^3-cT_R\}
 +(L+1)^3R^{-7/24}\\
&+(L+3)^4(R^{-2}+R^{-4/3})\big].
\end{split}}
\tag{QSC14}
\]

The near-pair power is still
`N^(3/2)/sqrt(chi(R))<=C R^(-7/24)`. The last two powers pay
the symmetric profile error and complete two-source overlap.
All constants may depend on the chosen accuracy exponent and the
fixed test families, but not on `L,R` in the displayed geometric
range. No collar-cardinality or matching-amplitude factor is dropped.

Choose a sufficiently small fixed `epsilon>0` and put

\[
\boxed{\quad
L_R=\lfloor\epsilon T_R^{1/3}\rfloor,
\qquad
\delta_a(L_R)\le Ce^{-cT_R},
\qquad T_R=\log\log\log R.
\quad}
\tag{QSC15}
\]

Indeed, the volume contribution `C(L_R+3)^3` is at most a small
fixed fraction of the negative exponent in QSC14 for large `R`.
The factor `(L_R+1)^3=O(T_R)` is absorbed by decreasing that
exponent. The powers of `R` are smaller still. The geometric
condition in QSC13 holds automatically at this radius.

Consequently the actual-grid complete collar and exterior identities
now hold in the stronger form

\[
\begin{split}
\mathcal C^{\rm col}_{a,L_R}(h;f,g)
 &=-\Theta_{L_R}B_a(h;f,g)+O(e^{-cT_R}),\\
\operatorname{Cov}(\mathcal T_a^0(h),\Phi_a(f)\Phi_a(g))
 &=\mathcal E_{a,L_R}(h;f,g)
       -\Theta_{L_R}B_a(h;f,g)+O(e^{-cT_R}).
\end{split}
\tag{QSC16}
\]

The same substitution improves CT38's error to
`O(exp(-c T_R)+a^2)`. AC1 gives `Theta_(L_R)->infinity`, while
the available upper bound is now `Theta_(L_R)<=C T_R^(2/3)`.
There is no effective lower growth rate in `R` here. Its finite-mesh
magnetic factor must still be retained.

### Absolute axial and nearest-neighbor calibration

Use `y_R=ceil(R^(1/4))e_1`, QSC10's axial calibration, and the
nearest-neighbor calibration from TR24:

\[
\widehat S^{\rm nn}_{L,y}
 =\sum_{z\in K_{e_1}(L)}
   \frac{\operatorname{Cov}(\sigma_0\sigma_{e_1},
                              \sigma_z\sigma_y)}{G(y)},
\qquad
S_L^{\rm nn}=\sum_{z\in K_{e_1}(L)}c_{e_1}(z).
\tag{QSC17}
\]

For either pair shape, the one-insertion record
`sigma_0 sigma_d sigma_z-G(d)sigma_z` has norm at most two
and support in `B_(L+2)`. Sum the one-insertion form of GOP7
over the actual collar. Before selecting the radius, its error
is at most `C(L+1)^3 exp(C(L+3)^3-cT_R)`. Thus

\[
\boxed{\quad
|\widehat\Theta_{L_R,y_R}-\Theta_{L_R}|
 +|\widehat S^{\rm nn}_{L_R,y_R}-S^{\rm nn}_{L_R}|
 \le Ce^{-cT_R}.
\quad}
\tag{QSC18}
\]

These are absolute errors for infinite-volume, finite-source-
separation experiments, not finite simulation-volume errors.
Both contact masses diverge by AC1. TR2 bounds
`kappa_L=Theta_L/S_L^nn` above and below, so the denominator
in `kappahat_(L,y)=Thetahat_(L,y)/Shat_(L,y)^nn` is positive
and comparable to `S_L^nn` at large `R`. In particular,

\[
\boxed{\quad
|\widehat\kappa_{L_R,y_R}-\kappa_{L_R}|S_{L_R}^{\rm nn}
 \le Ce^{-cT_R},
\qquad
0<c\le\widehat\kappa_{L_R,y_R}\le C.
\quad}
\tag{QSC19}
\]

To see the weighted error, write the numerator difference as
`(Thetahat-Theta)-kappa(Shat-S)` and multiply by `S/Shat`.
That ratio is bounded and QSC18 pays both differences. No rate
for `S_L^nn` or limit of `kappa_L` is needed.

The nearest-neighbor collar in TR20 has the same residual, support,
profile and overlap budgets as QSC14. Therefore, for either
`k=kappa_(L_R)` or `k=kappahat_(L_R,y_R)`,

\[
\boxed{\begin{split}
&\operatorname{Cov}\bigl(
 \mathcal T_a^0(h)+k\mathcal H_a(\operatorname{tr}h),
                            \Phi_a(f)\Phi_a(g)\bigr)\\
&\qquad=\mathcal E_{a,L_R}(h;f,g)
       +k\mathcal E^{\rm H}_{a,L_R}
                       (\operatorname{tr}h;f,g)+O(e^{-cT_R}).
\end{split}}
\tag{QSC20}
\]

The identical coefficient is retained in the observable and the
exterior. For the calibrated coefficient its remaining collar is
`(kappahat S_L^nn-Theta_L) B_a`, paid by QSC19 and M0.
This does not assert that changing the coefficient in a complete
raw response has small error after multiplication by the thermal
response envelope. For a vector residual the thermal profile stays
the exact `tr S_a(v)`, as in TR26--TR27.

The new rate is `exp(-c T_R)=(log log R)^(-c)`. It does not
survive an additional factor `R` or `R^2`. No full-source theorem,
derivative-enhanced vector estimate, global avoidance limit, or
signed exterior Ward cancellation is obtained from this adoption.

[GOP]: https://github.com/TheorySwampland/ising-model-cache/blob/fda7cbce9b472820753016f19dd642be9f3b9b9c/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/global-growing-odd-projection.md

## Fifteenth-batch continuation: full sources and adaptive radii

[Complete-source stress collars](complete-source-stress-collars.md),
CS2/CS15--CS21, supplies the additional exponential-overlap argument
needed beyond QSC's two-source theorem. The complete complex-source
one-tensor collar, including every fixed source derivative, has the
extra remainder \(C(L+1)^6/\chi(R)\). Its qualitative slow-radius
construction allows the cap \(R^\gamma\), \(0<\gamma<2/9\), with the
matching modulus still paid separately. QSC15's explicit
\(T_R^{1/3}\) radius pays that term without changing the
\(Ce^{-cT_R}\) error.

The bounded running thermal coefficient cancels the complete source
collar; finite-separation calibration retains its identical
coefficient in the exterior. CS29 records the resulting Ward
formula. These are consequences of the added complete-source
argument, not a derivative-scale amplification of GOP7.

[Thermal tangents](thermal-tangent-response.md), TT13--TT16, uses
the uniformly calibrated nearest-neighbor contact masses to select
a collar within \(O((\log M)^2)\) of the admitted cap. The same
error survives, and the selected coefficients satisfy
\(\limsup\kappa_L\le\beta_c\coth(2\beta_c)\), also for their
finite-separation calibration. No coefficient limit, fixed-coefficient
thermal matching, or signed exterior Ward limit is established.
