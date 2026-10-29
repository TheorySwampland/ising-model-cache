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
[GWR]: https://github.com/ACACIA0047/ising-model-cache/blob/1b06ccbc400418ef9e568767ae95ea48c3e18d9f/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/growing-window-current-projection.md
[UQR]: https://github.com/ACACIA0047/ising-model-cache/blob/1b06ccbc400418ef9e568767ae95ea48c3e18d9f/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/uniform-quartic-rates.md
