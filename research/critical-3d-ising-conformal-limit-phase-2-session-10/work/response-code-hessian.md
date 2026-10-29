# What the finite response code determines about the actual Hessian

Date: 2026-10-28 (America/Los_Angeles). Session-10 continuation from
`b5775d1ec486153a2fba37a7ec23cbb7b6e922b5`. The root guide and this
unit's complete `ENTRY.md` were reread. Other units remain read-only.
This is a forward derivation and source synthesis, not an independent
audit, a literature-priority claim, or a solution of the original
conformal-limit problem.

## 1. Result and ancestry

The finite response code in session 2 contains more information than
the displayed uniform log-MGF error alone: its shape label stores
rounded **centered moments**, including the covariance. That explicit
construction yields the following useful additions to session 10's
selector-information interface.

* On the represented low source space, the normalized actual
  conditional Hessian is decoded from the existing code with an
  explicit operator error. At zero source this is a direct second-
  moment calculation; differentiating a small function-value error is
  unnecessary.
* After actually conditioning on the hard code, the extra covariance
  of the mixed conditional means is at most the square of the paid
  mean-rounding error. No correlation inequality is assigned to the
  hard code fiber.
* A covariance-only subcode removes the exceptional raw-boundary
  branch for the task of selecting a Hessian direction. Its alphabet
  has an explicit finite-dimensional matrix count, uniformly under
  every law. It does not preserve the full source function or the
  mean needed for the hard-code mixture statement.
* At a fixed nonzero low boundary source, the uniform conditional
  third/fourth-cumulant bounds and the centered-shape approximation
  give quantitative Hessian recovery and an explicit code-measurable
  near-maximizing direction. Its information cost can then be inserted
  in the already proved selector inequality.

The source-space qualification is essential. The existing code is
constructed for smooth/dyadic source coordinates. Its value accuracy
does not give an unweighted Hessian approximation on the full
Euclidean boundary space. Section 8 gives both the norm conversion
and an exact polynomial-space obstruction to a tempting microscopic-
tile substitution.

The underlying geometric chart, original-state MGF, nonlinear
source approximation, and finite code are inherited. Specifically,
session 2's BM3--BM12, BM37--BM49 and BRQ2--BRQ26 supply them;
session 8's IC18--IC21 supplies the full-law entropy formulation.
The BM, BE, BRQ and IC blob hashes were unchanged at the above
baseline relative to the sources already read during round 1.
The new purpose here is to make the encoder-to-Hessian map and its
losses explicit, including the true hard-code posterior and the
limitations on transferring the result to a different interior law.

Publication-time source synthesis was completed at main
`39a4810d2c907ef780a912477bb43278d53adcad`. Session 2's new stochastic
record already gives exact corrected source reconstruction for the
actual sampled low-coordinate vector (BRR40--BRR41). That is a
different, positive interior-coordinate channel; the present note
extracts covariance from the deterministic exterior-response moment
labels already in BRQ. Session 5's Gaussian collective channel has
its own exact posterior-covariance Hessian identity (PC21). Neither
construction is being renamed as the result here.

The new interface-information results also make the scope restriction
concrete: session 2's BI25/BI35 and session 5's BI29--BI35 require a
surface information or interaction budget for complete microscopic
kernel reconstruction. Recovering a covariance matrix on the fixed
source space in (CH2), even for every exterior record, is a weaker
experiment and is compatible with those bounds. In particular, the
hard-code posterior identities below do not produce independent
neighboring interiors or eliminate the retained coupled decoder.

## 2. Exact finite object and inherited code data

Use session 2's convention

\[
 I_n=\{1,\ldots,n\}^3,\qquad n=2^N,
 \qquad B_u=\beta_c\sigma_{x(u)},
 \tag{CH1}
\]

with six separately indexed outward faces, each of `n^2` sites.
Let `G` be the exterior-spin sigma-field. The conditional law in
`I_n` depends only on its adjacent boundary `S`. The complete
deterministic orthonormal boundary frame is the one in BM13--BM18.
Let `U_J` have the retained low frame vectors as columns and put

\[
 z_L=n^{-1/2}U_J^{\mathsf T}B\in\mathbb R^d,
 \quad d\le6r_p4^J,\quad r_p=(p+1)(p+2)/2.
 \tag{CH2}
\]

All covariance matrices below are therefore **normalized by `n`**
relative to the physical boundary Hessian. An error `e` below means
an error `ne` in the corresponding unnormalized Hessian.

For an actual boundary record define

\[
 m_G=E_\mu[z_L\mid G],\qquad
 C_G=\operatorname{Cov}_\mu(z_L\mid G),
 \quad
 K_G(v)=\log E_\mu[e^{v\cdot(z_L-m_G)}\mid G].
 \tag{CH3}
\]

The all-real-background Schur bound BM37--BM38 gives a fixed `C`
such that

\[
 0\preceq D^2K_G(v)\preceq C I_d
 \quad\text{for every record and every real }v.
 \tag{CH4}
\]

This is the established operator bound by a scalar identity matrix,
not an arbitrary-field comparison with the zero-field covariance.

Fix a source radius `R>0`. On the good branch of the BRQ code, the
following data are available:

1. A rounded mean `m_T` with `||m_G-m_T||_2<=delta` (BRQ6--BRQ8).
2. A centered-moment polynomial

\[
 P_T(v)=1+\sum_{1\le|\alpha|\le M}\widehat c_\alpha v^\alpha,
 \quad
 c_\alpha(G)=\frac{E_\mu[(z_L-m_G)^\alpha\mid G]}{\alpha!},
 \tag{CH5}
\]

where `M>=2`, each coefficient error is at most

\[
 \zeta=\frac{\eta}
 {4\binom{d+M}{M}\max(1,R)^M},
 \tag{CH6}
\]

and

\[
 P_T(v)>0,\qquad
 |K_G(v)-\log P_T(v)|\le\eta
       \quad (\|v\|_2\le R).
 \tag{CH7}
\]

These are BRQ9--BRQ11 and the centered-shape construction BM43--BM44.
The Euclidean ball in (CH7) is part of that construction: it is
stronger than merely taking the low part of a dyadic source ball.
On the bad branch the code retains the entire adjacent boundary `S`,
so the actual finite conditional kernel, its mean, and its covariance
are known exactly as functions of that label. The all-record code is
denoted by `T=T(S)`.

Taking `M` at least two is harmless in the BRQ schedule; this condition
is stated because a covariance cannot be read from a degree-one label.

## 3. Direct zero-source Hessian decoding

On a good label put

\[
 \widehat b_i=\widehat c_{e_i},\qquad
 \widehat D_{ii}=2\widehat c_{2e_i},\qquad
 \widehat D_{ij}=\widehat c_{e_i+e_j}\ (i\ne j),
 \qquad
 \widehat C_T=\widehat D-\widehat b\widehat b^{\mathsf T}.
 \tag{CH8}
\]

Thus `C_hat_T=D^2 log P_T(0)`. The exact centered first moments are
zero, the exact second derivatives are `C_G`, and every diagonal
second-derivative error is at most `2 zeta`. Every off-diagonal error
is at most `zeta`. Therefore

\[
 \boxed{
 \|C_G-\widehat C_T\|_{\rm op}
 \le e_2:=d(2\zeta+\zeta^2).
 }
 \tag{CH9}
\]

The elementary bound used here is the Frobenius norm bounded by `d`
times the largest entry. If the identically zero centered first
moments are kept zero exactly, the `d zeta^2` term is absent.
On bad labels set `C_hat_T=C_G` exactly. The resulting map is
code-measurable on every record.

Since `binomial(d+M,M)>=d`, for `0<eta<=1` the displayed BRQ grid
already gives the dimension-free numerical bound

\[
 e_2\le\frac\eta2+\frac{\eta^2}{16}
       \le\frac{9\eta}{16}.
 \tag{CH10}
\]

The matrix `C_hat_T` is symmetric; rounding need not preserve
positive semidefiniteness. Its distance from the positive matrix
`C_G` is the certified quantity. If desired, clipping its spectrum
to `[0,C]` changes it by at most `e_2` in operator norm and gives
error at most `2e_2`. No assertion of operator-Lipschitzness of
spectral clipping is needed for this elementary estimate.

For the BRQ schedule `eta_n=epsilon_n/4`,
`epsilon_n=(log(n+e))^(-gamma)`, this recovers the actual covariance
on the entire represented low Euclidean space with error
`O((log n)^(-gamma))`. The rounded mean does not enter (CH9).

## 4. The hard code's own posterior: the mean term is paid

Consider first any full law of the form

\[
 d\nu=\frac{w(G)}{E_\mu w(G)}d\mu,
 \qquad w\ge0,\quad0<E_\mu w<\infty.
 \tag{CH11}
\]

The original interior kernel given `G` is unchanged. No entropy,
likelihood, or FKG property of the code fiber is needed in this
section. Exact total covariance gives

\[
 C_T^\nu:=\operatorname{Cov}_\nu(z_L\mid T)
 =E_\nu[C_G\mid T]
   +\operatorname{Cov}_\nu(m_G\mid T).
 \tag{CH12}
\]

On a good code fiber every `m_G` is within `delta` of the same `m_T`.
For any deterministic vector `u`, conditional variance is no larger
than its mean-square error about that fixed center. Hence

\[
 0\preceq\operatorname{Cov}_\nu(m_G\mid T)
 \preceq\delta^2I_d.
 \tag{CH13}
\]

On the bad branch the adjacent boundary is known, so `m_G,C_G` are
constant on the code fiber and the extra term is zero. Combining
(CH9), (CH12), and (CH13) proves the all-record sandwich

\[
 \boxed{
 \widehat C_T-e_2I_d
 \preceq C_T^\nu
 \preceq\widehat C_T+(e_2+\delta^2)I_d,
 \qquad
 \|C_G-C_T^\nu\|_{\rm op}\le2e_2+\delta^2.
 }
 \tag{CH14}
\]

These statements hold `nu`-almost surely for every weight (CH11).
They concern the **true posterior conditioned on the response code**,
including its mixture over old boundary records. They do not replace
that posterior by a ferromagnetic pair model.

There is also a direct predictor consequence. For every `u`,

\[
 \begin{aligned}
 &E_\nu\big(u\cdot z_L-E_\nu[u\cdot z_L\mid T]\big)^2
 -E_\nu\big(u\cdot z_L-E_\nu[u\cdot z_L\mid G]\big)^2\\
 &\qquad=E_\nu\operatorname{Var}_\nu(u\cdot m_G\mid T)
 \le\delta^2\|u\|_2^2.
 \end{aligned}
 \tag{CH15}
\]

Thus the actual loss of represented linear prediction after replacing
the old record by the code is paid by the existing mean quantization.
The code's zero-source law and exact decoder are still part of its
definition; this does not establish locality of that law.

## 5. Nonzero represented sources and finite-difference recovery

### 5.1 Uniform derivative constants

At any real conditional source background, (CH4), integrated along
a unit direction, gives a centered scalar sub-Gaussian proxy `C`.
Its second moment is at most `C`, and its fourth absolute moment
is at most `16C^2`, by integrating the Gaussian Chernoff tail.
Cauchy--Schwarz and the cumulant formulas therefore give the safe
uniform directional bounds

\[
 |D^3K_G(v)[u,u,u]|\le M_3:=4C^{3/2},\qquad
 |D^4K_G(v)[u,u,u,u]|\le M_4:=19C^2,
 \quad\|u\|_2=1.
 \tag{CH16}
\]

Only derivatives of actual finite Ising kernels are bounded here.
A rounded polynomial is not presumed to inherit those bounds.

### 5.2 A code-measurable quadratic-form approximation

Fix `0<=r<R`, a deterministic low source `v` with `||v||_2<=r`,
and `0<h<=rho:=R-r`. On a good label define

\[
 F_{T,h}(v;u)=
 \frac{\log P_T(v+hu)-2\log P_T(v)+\log P_T(v-hu)}{h^2},
 \qquad\|u\|_2=1.
 \tag{CH17}
\]

The exact conditional covariance after the low source is

\[
 C_G(v)=D^2K_G(v)
       =\operatorname{Cov}_{\mu^v}(z_L\mid G),
 \qquad d\mu^v\propto e^{v\cdot z_L}d\mu.
 \tag{CH18}
\]

A centered second difference has fourth-derivative error at most
`M_4 h^2/12`. The four function-value error weights in (CH17)
sum to four. Thus, simultaneously for every unit low direction,

\[
 \boxed{
 |F_{T,h}(v;u)-u^{\mathsf T}C_G(v)u|
 \le r_h:=\frac{4\eta}{h^2}+\frac{M_4h^2}{12}.
 }
 \tag{CH19}
\]

On bad labels use the exact conditional kernel to evaluate its
directional covariance. There is then no approximation error on
that branch. If `(48 eta/M_4)^(1/4)<=rho`, choose that value for `h`;
it gives

\[
 r_h\le2\sqrt{M_4\eta/3}.
 \tag{CH20}
\]

This is an explicit decoder from finite code values. It does not
differentiate the rounded log polynomial and silently assume that
small value error implies small derivative error.

For any deterministic subspace `E` of the represented low coefficient
space, choose a unit `u_T` maximizing (CH17) on its unit sphere, with
a deterministic tie rule. The sphere is compact and the polynomial
is positive on the required source ball, so a maximizer exists.
Since `T` is finite, the selection is measurable. Comparing twice
with (CH19) proves

\[
 \boxed{
 \lambda_{\max}(\Pi_E C_G(v)\Pi_E)
 \le u_T^{\mathsf T}C_G(v)u_T+2r_h.
 }
 \tag{CH21}
\]

At zero source the explicit matrix (CH8) instead gives the sharper
error `2e_2` by taking its top direction on `E`.

### 5.3 A Hessian-valued representative and the mixed posterior

For each good code fiber choose one actual adjacent boundary
`S_T`. Write `C_T^*(v)=C_{S_T}(v)`. Two actual centered log-MGFs in
the same shape fiber differ by at most `2eta` on the entire
Euclidean radius-`R` ball. Central differences, with (CH16), give

\[
 \|C_G(v)-C_T^*(v)\|_{\rm op}\le b_2,
 \quad
 b_2=\inf_{0<h\le\rho}
 \left\{\frac{8\eta}{h^2}+\frac{M_4h^2}{6}\right\}.
 \tag{CH22}
\]

Similarly, the central first difference and the third derivative
give, for any two records in the same shape fiber,

\[
 \|DK_G(v)-DK_{G'}(v)\|_2\le b_1,
 \quad
 b_1=\inf_{0<h\le\rho}
 \left\{\frac{2\eta}{h}+\frac{M_3h^2}{3}\right\}.
 \tag{CH23}
\]

For fixed positive margin `rho`, these are respectively
`O(sqrt(eta))` and `O(eta^(2/3))`. The bounds are dimension-free.

Now consider the precisely specified full-law family

\[
 d\nu_v\propto w(G)e^{v\cdot z_L}d\mu,
 \qquad\|v\|_2\le r,
 \tag{CH24}
\]

with any nonnegative exterior weight for which the law exists.
Its actual interior law given `G` is exactly the source-tilted kernel
in (CH18). The conditional mean is
`m_G(v)=m_G+DK_G(v)`. Within one good code fiber its diameter is at
most `2delta+b_1`. For every scalar projection, variance is at most
one quarter of its squared range. Total covariance therefore gives

\[
 \boxed{
 \begin{aligned}
 \|\operatorname{Cov}_{\nu_v}(z_L\mid T)-C_T^*(v)\|_{\rm op}
 &\le b_2+(\delta+b_1/2)^2,\\
 \|C_G(v)-\operatorname{Cov}_{\nu_v}(z_L\mid T)\|_{\rm op}
 &\le2b_2+(\delta+b_1/2)^2.
 \end{aligned}}
 \tag{CH25}
\]

Bad labels reveal the adjacent boundary, so their mixture error is
zero. The estimates remain valid for every exterior reweighting in
(CH24). Neither FKG nor a uniform covariance inequality for a hard
code fiber is invoked.

### 5.4 What a change of ambient law does not authorize

The same zero-source code does **not** automatically recover
`Cov_{mu_X}(z_L|G)` for an arbitrary full-spin tilt `e^X`. Its shape
table describes the original conditional kernel and the represented
linear boundary source family. The law (CH24) is covered because its
conditional kernel is exactly in that family. A general interior
interaction change, nonlinear source, or unrepresented field change
need not be.

The logical issue is visible already for independent reference
spins `Y,S`. The constant code exactly describes the reference
conditional law of `Y`. A tilt
`exp[h 1_{S=-1}Y]` has finite likelihood and entropy budgets, but
`Var(Y|S)` becomes `1` or `sech(h)^2`. The old constant code cannot
decode these two values with arbitrarily small error. This is an
elementary scope example, not a counterexample for the critical model.

The selector-information inequality itself continues to hold for the
new law's own conditional covariance under its general hypotheses.
What fails in that generality is the assertion that the old BRQ table
already approximates that covariance.

## 6. A covariance-only subcode with a paid alphabet

At zero source fix a deterministic `k`-dimensional subspace `E` of
the represented low space. On good labels project (CH8) to `E`; on
bad labels compute the exact covariance on `E` from the retained
adjacent boundary. These matrices have entries bounded by `C+e_2`.
Round their `k(k+1)/2` independent entries on a grid of spacing
`tau/k`, preserving symmetry. Denote the resulting label and matrix
by `Ccal(T)` and `A_Ccal`.

Entrywise rounding adds at most `tau/2` in operator norm. Thus

\[
 \boxed{
 \|\Pi_E C_G\Pi_E-A_{\mathcal C(T)}\|_{\rm op}
 \le e_H:=e_2+\tau/2,
 \qquad
 \log|\mathcal C|
 \le\frac{k(k+1)}2
     \log\!\left(3+\frac{2k(C+e_2)}\tau\right).
 }
 \tag{CH26}
\]

This is a function of the existing code. Crucially, it has **no raw
boundary branch**: a bad original label is mapped to its rounded
covariance like any other label. Its Shannon entropy is bounded by
the displayed log-alphabet under every probability law, without a
bad-event estimate. This is appropriate for selecting a covariance
direction. It discards the mean information and therefore does not
replace `T` in the mixed-posterior conclusions (CH14)--(CH15).

For a fixed nonzero source `v`, the representative construction
(CH22) gives the same covariance-only code with error
`b_2+tau/2` and entry bound `C`. That code can depend on the fixed
chosen source; it is not asserted to encode all source backgrounds
simultaneously with the same smaller alphabet.

On the BRQ schedule, taking `tau` of order `epsilon_n` gives
`log|Ccal|=O(d_n^2 log log n)` for the whole low space. This is
polynomial in `log n`, in place of the more expensive full response
code's stated `n^{o(1)}` entropy bound. A fixed-dimensional subspace
has only `O(log log n)` log-alphabet. The number of labels itself can
still be large; no efficient computation of an exact bad-record
covariance is claimed.

## 7. A paid selector inequality for the recovered Hessian

Let `P_ell` be the geometric tile-constant projector on physical
boundary coefficients. Let the represented physical subspace
`U_J E` be contained in `ker P_ell`. The inherited BM10 gives,
for every unit physical vector `q` in that complement,

\[
 E_\mu e^{tq\cdot B}\le
 \exp\{t^2c_\beta\ell/2\},\qquad c_\beta=5\beta_c/4.
 \tag{CH27}
\]

For a law `nu` in the kernel-preserving family (CH11), suppose
`D(nu||mu)<=D`. Choose the top direction of the matrix in (CH26).
It is determined by `Ccal(T)`, so its information relative to the
exterior record is at most `H_nu(Ccal)`. The selector-information
inequality ES24b and the pointwise `2e_H` near-maximizer error give

\[
 \boxed{
 E_\nu\lambda_{\max}(\Pi_E C_G\Pi_E)
 \le\frac{4c_\beta\ell}{n}
       \left[D+H_\nu(\mathcal C)+\frac{\log2}{2}\right]
       +2e_H.
 }
 \tag{CH28}
\]

One may use the explicit alphabet bound (CH26). This is an actual
conditional spectral statement on the represented space: the
near-maximizing selector is constructed, rather than assumed to be
code-measurable. For (CH24), use the new law's entropy and conditional
covariance `C_G(v)`, with either the `2r_h` error from (CH21) and
information `H_nu(T)`, or the source-specific covariance subcode
with error `2(b_2+tau/2)`.

If the law is `mu_X=e^X mu/E_mu e^X` in the BRQ class

\[
 A_X=\frac{(E_\mu e^{2X})^{1/2}}{E_\mu e^X}\le A_* ,
\]

then `D(mu_X||mu)<=2log A_*`. BRQ17--BRQ23 give
`H_{mu_X}(T)=n^{o(1)}` for the stated code schedule. Using these
two facts in (CH28) still requires that the conditional kernel be
one recovered above; for example `X=F(G)+v dot z_L` as in (CH24).
The BRQ entropy bound is not automatically a uniform statement for
every full-law relative-entropy ball. The covariance-only alphabet
bound in (CH26), by contrast, is distribution-independent, while
its covariance recovery retains the specified kernel scope.

### A nontrivial represented family, and its limitation

At a detail level `j<J`, take the fixed-dimensional detail spaces
on individual parent patches. Their dimension is at most `3r_p`,
their vectors have zero sum on a patch of side `L=n2^{-j}`, and
there are at most `6 4^j` patches. Use a fixed `rho`-net on each
patch sphere and select the best pair (patch, net direction) from
the decoded covariance. The selector has at most

\[
 N_{j,\rho}\le6\,4^j(1+2/\rho)^{3r_p}
 \tag{CH29}
\]

possible values. The same argument gives

\[
 E_\nu\max_{\text{parent patches }A}
       \lambda_{\max}(C_G|_{E_A})
 \le4c_\beta2^{-j}
      \left[D+\log N_{j,\rho}+\frac{\log2}{2}\right]
      +2e_2+2(C+e_2)\rho.
 \tag{CH30}
\]

Taking `rho=2^{-j}` gives a bound of order
`(D+j+1)2^{-j}+e_2`. The statistical order also follows from the
older finite-probe/exceptional-response estimates; what is made
explicit here is that the existing code selects a near-worst actual
local block with a paid decoding error and a stated information cost.

This does not bound coherent combinations across all patches. A
matrix can have small individual diagonal blocks and a large
collective eigenvalue. The collective orientation is the remaining
problem, not an omitted independence assumption.

## 8. Exact source-space obstruction to full Euclidean recovery

### 8.1 The norm conversion cannot be omitted

The BRQ13 global estimate has error `epsilon` on a fixed ball of the
dyadic source norm from BM16. For a Euclidean unit direction `q`,
write `L_q=||q||_{p,s}`. A second-difference argument along that
physical direction is only allowed to use `h<=R/L_q` at zero source.
Even with the actual fourth-cumulant bound it yields only

\[
 \frac{4\epsilon}{h^2}+\frac{M_4h^2}{12},
 \qquad 0<h\le R/L_q,
 \tag{CH31}
\]

as the error of a code quadratic-form proxy. On the full lattice
frame `L_q` can be of order `n^s`. At the maximal allowed step the
first term can be of order `epsilon n^{2s}`. A logarithmically
vanishing BRQ error therefore does not imply vanishing unweighted
Hessian error on all Euclidean directions. The upper bound becomes
uninformative; it is not a lower-bound counterexample.

On the low space one can have `L_q<=2^{sJ}`. Substituting BRQ's
`J~[(1+2gamma)/(2s-1)] log_2 log n` into this direct global-error
argument still gives a growing power of `log n` when
`epsilon=(log n)^(-gamma)`. Equations (CH9) and (CH19) avoid that
loss by using the stronger centered-shape data on the Euclidean
low-source ball. They do not extend that ball to discarded modes.

### 8.2 A microscopic tile complement can have zero intersection

There is an elementary algebraic obstruction to applying (CH28)
with the entire represented space and an arbitrarily fine tile
complement. On one low parent patch of side `L=n2^{-J}`, the
coefficient vector is the restriction of a polynomial of total degree
at most `p`. Suppose a finer aligned tile grid of side `ell` divides
that patch and has at least `p+1` tiles in each direction. If this
coefficient vector has zero mean on every fine tile, it is zero.

To prove this, write the polynomial as `f(i,j)`. Its tile average

\[
 A(a,b)=\ell^{-2}\sum_{r,t=0}^{\ell-1}
              f(\ell a+r,\ell b+t)
 \tag{CH32}
\]

is a polynomial of degree at most `p` in each tile label. Vanishing
on a `(p+1)` by `(p+1)` Cartesian grid forces it to be identically
zero, by applying the one-variable polynomial fact twice. The
averaging map is invertible on polynomials of total degree at most
`p`: in the monomial basis ordered by degree, it is triangular with
nonzero diagonal entries `ell^(i+j)`. Thus `f=0`. Apply this on
every coarse patch and every face to obtain

\[
 \boxed{
 V_J\cap\ker P_\ell=\{0\}
 \quad\text{if the grids align and }L/\ell\ge p+1.
 }
 \tag{CH33}
\]

For BRQ's `J=O(log log n)` and a dyadic
`ell` comparable to `n^alpha`, `0<alpha<1`, the condition holds
eventually. Consequently the microscopic-selector corollary in
ES24d--ES24f cannot be combined with low-space Hessian recovery as
if the latter already represented a nonzero arbitrary microscopic
top mode. Such a direction might be a more complicated function of
the code, but BRQ's source approximation does not identify it.

## 9. What has been paid and the next precise gate

The encoder-to-response implication is now proved on the represented
low Euclidean space, with explicit zero-source and nonzero-source
losses. The covariance of the hard-code posterior is also controlled:
its extra predictor covariance is paid by the already encoded mean.
A covariance-only subcode gives a smaller, distribution-independent
information bound when only a direction selector is required.

This does not approximate the full Euclidean conditional Hessian, and
it does not prove that the physically relevant strong directions lie
in the represented source space. The algebraic statement (CH33) shows
why a microscopic high-mode claim cannot be obtained merely by
substituting a fine tile size into the existing BRQ schedule.

The next gate is therefore one of two concrete statements: prove a
physical spatial-regularity or source-norm bound for the actual strong
directions, with its scale dependence; or enlarge the encoder to cover
a specified collective direction family while maintaining an
information budget small enough for (CH28). The original critical
law, the actual source normalization, and changes in the conditional
kernel must remain explicit. No full-law contraction, non-Gaussian
lower bound, pure-power normalization, or conformal covariance is
claimed here.

**Third-batch continuation.**
[response-spectral-certificates.md](response-spectral-certificates.md)
turns this gate into explicit finite observables. A bound on
`tr[(Q C Q)^r]` controls every eigenvalue missed by the decoded low
matrix, and `tr(W_s^2 C^r)` controls source norms of the full strong
spectral subspace. Exact conditional replica cycles, paid adaptive
resolution, and a common-physical-law two-scale LP target are given.
No useful uniform bound for the original critical interior kernel has
yet been certified; unweighted mode counts alone do not supply it.

## 10. Sources and scope record

All repository references below were read at their current contents;
the relevant BM/BE/BRQ/IC versions are unchanged at the round-2
baseline stated above. The additional publication-time sources were
read at `39a4810d2c907ef780a912477bb43278d53adcad`; the following
entries identify the relevant equations and the distinct objects
they control. This is attribution and scope synthesis, not a repeated
audit of their derivations.

A final scope check at `ce8456ce4bb8b4bc4b5fe7cc8d3bf561c32e300c`
also consulted session 8's new
[local-information-flow.md](../../critical-3d-ising-conformal-limit-phase-2-session-8/work/local-information-flow.md),
[physical-score-transport.md](../../critical-3d-ising-conformal-limit-phase-2-session-8/work/physical-score-transport.md),
and [rescaled-source-flow.md](../../critical-3d-ising-conformal-limit-phase-2-session-8/work/rescaled-source-flow.md).
LI10 preserves exact conditional means while changing the interior law;
LI28 and its Section 8 leave finite mean quantization as a separate cost.
PS13--PS14 and RS11 retain the changing-kernel term under physical
perturbations, in agreement with the limitation in Section 5.4 here.
Those statements do not supply the centered-moment Hessian decoder or
the covariance-only alphabet constructed in this note. RS9--RS10's
extensive-score estimate has a different fixed-period hidden-graph
scope. These are source-scope comparisons, not independent reviews.

* [Session 2, balaban-boundary-mode.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-boundary-mode.md),
  BM3--BM12: original source normalization and geometric MGF;
  BM13--BM18: the polynomial frame and its norm; BM37--BM44:
  all-real-background centered curvature and shape approximation;
  BM45--BM49: relevant means, actual source response, exact decoder.
* [Session 2, balaban-response-code.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-response-code.md),
  BRQ4--BRQ13: centered moment coefficients, quantization, mean error,
  and all-record source accuracy; BRQ15--BRQ23: the precise full-spin
  source-tilt class and code entropy; BRQ24--BRQ26: exact source and
  zero-source reconstruction scope.
* [Session 2, balaban-exceptional-response.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-exceptional-response.md),
  BE9--BE16 and BE17--BE22: stronger inherited frame and joint-region
  bounds. The local block estimate here does not replace those.
* [Session 8, infrared-average-coordinates.md](../../critical-3d-ising-conformal-limit-phase-2-session-8/work/infrared-average-coordinates.md),
  IC18--IC23: inherited neutral-source MGF, full-law entropy transfer,
  and the separate weak-source comparison.
* [Session 10, entropy-controlled-boundary-stencils.md](entropy-controlled-boundary-stencils.md),
  ES24a--ES24f: the product-reference selector-information bound and
  the stated encoder-to-response gap addressed here in a restricted
  source space.
* [Session 2, balaban-randomized-record.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-randomized-record.md),
  blob `9845a7e62118b975dc8cba5c7d9d9eaaf90c0c06`, BRR40--BRR41:
  subtractive uniform dither of the actual interior low coordinates,
  exact positive corrected source reconstruction, and a quadratic
  joint-entropy budget. Its source-restoration result is stronger
  than a small deterministic source error for that stochastic
  experiment. It retains the true constrained posterior and does not
  assert the deterministic exterior-label Hessian approximation in
  (CH9), the mean-mixture estimate (CH14), or the covariance-only
  matrix alphabet in (CH26).
* [Session 2, balaban-interface-information.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-interface-information.md),
  blob `4b1c13b7aea800a6fe01d3ea6649c118bbd551c6`, BI24--BI25:
  exact product-decoder KL loss; BI30--BI31: a positive TV floor;
  BI35: the remaining surface-order cross-face action; BI36--BI39:
  the extension to independent public randomness. These constrain
  complete neighboring-face reconstruction, beyond the restricted
  source-response matrix considered here.
* [Session 2, balaban-buffered-component.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-buffered-component.md),
  blob `c71b15fc11675cf433c9f9a887f38479e0f3d15b`, BCF22--BCF24:
  growing good buffers compatible with the same BRQ schedule;
  BCF25--BCF28: source errors summed in the actual-law activity norm.
  That construction retains the exact sourced conditional interior
  and common exterior; the present local Hessian decoding does not
  replace them or establish dependence decay across the buffer.
* [Session 5, collective-channel-curvature.md](../../critical-3d-ising-conformal-limit-phase-2-session-5/work/collective-channel-curvature.md),
  blob `82068a52e77426ec9f87b7d1f11817044c213a1f`, PC3--PC11:
  the normalized collective-channel curvature obstruction; PC21:
  the exact Gaussian-output action Hessian as posterior covariance;
  PC24--PC25: its actual-law score telescope; PC37--PC41:
  surface action cost and exact nonlinear-response preservation.
  Its Hessian differentiates a Gaussian output density, whereas
  (CH3)--(CH25) concern source derivatives and conditioning on the
  existing deterministic response label. No FKG-lattice property is
  transferred to either hard-code or collective-channel posteriors.
* [Session 5, surface-fiber-renormalization.md](../../critical-3d-ising-conformal-limit-phase-2-session-5/work/surface-fiber-renormalization.md),
  blob `57c440118957e7741feb138c894bc68da5f0dbb3`, SF32--SF35:
  exact block-source preservation and the complete surface-fiber
  benchmark; SF36--SF38: its separator-generated-action entry.
  Those complete fibers retain a near-surface logarithmic alphabet
  cost. The covariance-only subcode in (CH26) is not a replacement
  for that complete state.
* [Session 5, boundary-information-barrier.md](../../critical-3d-ising-conformal-limit-phase-2-session-5/work/boundary-information-barrier.md),
  blob `4718f83cb30d2bcb7edba6304386cc9cb4febdec`, BI29--BI30:
  the complete boundary-kernel/marked-law KL information loss;
  BI31--BI35: the actual surface-alphabet TV obstruction for arbitrary
  decoder kernels. These equations explicitly distinguish the full
  microscopic experiment from BRQ's smooth source class. The true
  hard-code covariance in (CH14)/(CH25) remains only a second-moment
  statement and does not contradict those lower bounds.

The prefix certificates and earlier model inputs were not rerun.
This note uses finite-dimensional differentiation, conditional
covariance, finite alphabet counts, and polynomial algebra. It does
not claim a new primary correlation theorem or a numerical proof of
the missing continuum conclusions.
