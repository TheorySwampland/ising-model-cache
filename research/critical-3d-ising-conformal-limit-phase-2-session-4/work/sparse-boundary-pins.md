# A sparse physical face with a smaller exterior response cost

Date: 2026-10-29 UTC. Continuation from `main@97a289a2`. The complete
unit ENTRY was reread. This is an exploratory author derivation, without
an independent-review or literature-priority claim.

## 1. Result and the scope of the improvement

Work in the prescribed infinite critical free nearest-neighbor Ising
state `mu` on `Z^3`. Write

\[
B_R=[-R,R]^3\cap\mathbb Z^3,\quad F_R=\sum_{x\in B_R}\sigma_x,
\quad V_R=\operatorname{Var}_\mu F_R,
\]
\[
G(x)=\mu(\sigma_0\sigma_x),\qquad
\chi_R=\sum_{x\in B_R}G(x),\qquad
T_R=\partial^{\rm ext}B_{2R}.
\tag{SBP1}
\]

There is a positive lower-density set of radii on the fixed grid
`R_j=64^j` with the following properties. On one actual exterior face
of `B_(2R)`, a deterministic set `P_R` has

\[
|P_R|\asymp R^3/\chi_R,\qquad
\min_{x\ne y\in P_R}|x-y|\asymp\sqrt{\chi_R/R}\longrightarrow\infty,
\]
\[
\max_{x\in P_R}\sum_{y\in P_R}G(x-y)\le B_*<\infty.
\tag{SBP2}
\]

For every sufficiently small fixed `h>0`, the original state's finite
tilt by `X_(R,h)=h sum_(y in P_R) sigma_y` satisfies

\[
\boxed{
\operatorname{Var}_{\mu_{X_{R,h}}}F_R
\le(1-\delta(h))V_R,\qquad
\delta(h)=\frac{c_*}{B_*+\sinh^{-2}h}>0.}
\tag{SBP3}
\]

Here `c_*>0` is independent of `R,h`; it can be decreased so that
`delta(h)<1`. For small `h`, the certified loss `delta(h)` is of order
`h^2`. All sites in `P_R` belong to the ordinary exterior neighbor
layer. No inner shell, deletion, or replacement of the original `V_R`
is made.

The source has

\[
\tau_{R,h}:=\sqrt{\operatorname{Var}_\mu X_{R,h}}
\asymp h\sqrt{R^3/\chi_R},\qquad
M_{X_{R,h}}:=\max_{i\in P_R}\operatorname{Cov}_\mu(X_{R,h},\sigma_i)
\le hB_*.
\tag{SBP4}
\]

Thus it fits the proved selection condition `t M_X<1` through time
one when `hB_*<1`. Its normalized source time still diverges: the paid
susceptibility bounds place it between constant multiples of
`h R^(1/2)` and `h R^(5/6)`. This is smaller than the `R^(3/2)` time
of OB28--OB30 in [ordinary-boundary-variance.md](ordinary-boundary-variance.md).
It holds on a new, explicitly paid susceptibility-record set, not on
every radius or automatically on every earlier AV-good radius.

The response comparison itself is inherited from Phase 1's
[schur-pinning-capacity.md, equations (5)--(11)](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/schur-pinning-capacity.md),
whose complete proof was already read and adopted in OB26. The old note
constructs dilute interior pins at all scales. The work here pays the
different physical geometry: a sparse set lying on one actual exterior
face, with a positive-density scale criterion and its full source cost.

The Gaussian regression budget of this experiment is of order `h`,
while the supplied variance-loss certificate is of order `h^2`.
Section 6 proves that distinction, including an exact reason that this
certificate alone cannot make the conditional nonlinear-response lower
bound positive. No nonlinear surplus or Binder floor is inferred.

## 2. Inputs and positive-density susceptibility records

The original-model inputs are the already adopted MMS comparison and
sliding-scale infrared theorem. With `q(n)=G(ne_1)`, MMS gives

\[
q(|x|_1)\le G(x)\le q(|x|_\infty),\qquad
q\text{ nonincreasing}.
\tag{SBP5}
\]

The sliding theorem, with a fixed `C_IR>=1`, gives

\[
\chi_s\le C_{\rm IR}(s/r)^2\chi_r\qquad(s\ge r\ge1).
\tag{SBP6}
\]

These are the precise inputs used in
[spatial-pressure-response.md](spatial-pressure-response.md), SP2--SP7,
from Aizenman--Duminil-Copin, Proposition 5.1 and Theorem 5.6/(5.24).
No critical exponent is inserted.

Elementary pair counting and SBP6 give

\[
c_V R^3\chi_R\le V_R\le C_VR^3\chi_R.
\tag{SBP7}
\]

For the upper bound, sum displacements in `B_(2R)` for every anchor in
`B_R`, and use SBP6. For the lower bound, keep anchors and displacements
in `B_(floor(R/2))`, so their sums stay in `B_R`, and compare the smaller
susceptibility with `chi_R` by SBP6. A finite number of small radii is
absorbed in the constants.

The actual lower variance adopted in AV3 is `V_R>=c R^(13/3)`.
Together with SBP6--SBP7 it yields

\[
c_\chi R^{4/3}\le\chi_R\le C_\chi R^2.
\tag{SBP8}
\]

The upper bound also follows directly by setting `r=1` in SBP6.
The lower bound is a consequence of the paid variance theorem, not
an assumed susceptibility asymptotic.

Fix

\[
b=64,\qquad p=7/6,\qquad
a_n=\log\chi_{b^n}-pn\log b,\quad n\ge0.
\tag{SBP9}
\]

Call `n>=1` a strict record if `a_n>max_(0<=m<n) a_m`. Put

\[
A=\log C_{\rm IR}+(2-p)\log b,
\quad \gamma=(4/3-p)\log b,
\quad D=\log(\chi_1/c_\chi)\ge0.
\tag{SBP10}
\]

Decrease `c_chi` once if needed to ensure `D>=0`. The number of record
indices through `N` obeys

\[
\boxed{\#\{1\le n\le N:n\text{ is a record}\}
\ge\frac{\gamma}{A}N-\frac DA.}
\tag{SBP11}
\]

Indeed, SBP6 bounds each increment `a_n-a_(n-1)` above by `A`.
Each positive increment of the running maximum is no larger than
this increment, and only records increase that maximum. On the other
hand, SBP8 gives `a_N-a_0>=gamma N-D`. Summing the running-maximum
increments proves SBP11. Downward increments need no lower bound.

For a record `n>=2`, set

\[
R=b^{n-2},\qquad L=b^n=b^2R.
\tag{SBP12}
\]

Consequently the good indices `j=n-2` have positive lower density on
`R_j=b^j`. In particular, for every `N`,

\[
\#\{0\le j<N:j+2\text{ is a record}\}
\ge\theta N-C_0,\quad
\theta=\gamma/A>0,\quad C_0=D/A+1.
\tag{SBP13}
\]

Enlarging `C_0` covers any finite exclusions below. These records are
defined by the original susceptibility; no field or boundary law is
used to select them.

At a record, the backward inequality holds for every `1<=s<=L`:

\[
\chi_s\le b^p(s/L)^p\chi_L
\le C_{\rm reg}(s/R)^p\chi_R,
\qquad C_{\rm reg}=C_{\rm IR}b^{4-p}.
\tag{SBP14}
\]

To obtain the first inequality, round `s` up to the next power of `b`
and use the record property. For the second, use `L=b^2R` and SBP6.
This is the additional smaller-scale regularity that will control a
two-dimensional surface row. It is proved on the selected scales, not
assumed at every radius.

## 3. Bulk-to-face covariance and the surface row estimate

Let `a_R(y)=Cov_mu(F_R,sigma_y)` for `y in T_R`. At every good radius,
there are fixed positive constants such that

\[
\boxed{c_a\chi_R\le a_R(y)\le C_a\chi_R
       \quad(y\in T_R),}
\tag{SBP15}
\]
\[
\boxed{G(y-z)\ge c_q\chi_R/R^3
       \quad(y,z\in T_R).}
\tag{SBP16}
\]

Here is the spatial argument. Because `16R-1<=bR=L/b`, the record
property gives `chi_(16R-1)<=b^(-p) chi_L`. For all displacements
outside `B_(16R-1)`, SBP5 bounds the correlation above by `q(16R)`.
Therefore

\[
(1-b^{-p})\chi_L
\le\chi_L-\chi_{16R-1}
\le|B_L|q(16R),
\]
\[
q(16R)\ge\frac{1-b^{-p}}{27b^6}\frac{\chi_R}{R^3}
=:c_q\frac{\chi_R}{R^3}.
\tag{SBP17}
\]

For `x in B_R,y in T_R`, the distance `|x-y|_1` is at most
`9R+1<=16R`. For two sites in `T_R`, it is at most
`12R+2<=16R`. Apply the lower MMS inequality and sum over `x` to
obtain SBP15's lower bound and SBP16. For SBP15's upper bound,
all displacements `x-y` lie in `B_(4R)`, so
`a_R(y)<=chi_(4R)<=16 C_IR chi_R`.

The surface packing needs the weighted axial sum

\[
Q_R=\sum_{r=0}^{2R}(r+1)q(r).
\]

Keeping a cube of radius `floor(r/3)` in `chi_r`, where the lower MMS
bound is at least `q(r)`, gives `q(r)<=C chi_r/r^3` for `r>=1`.
Using SBP14 and `p>1`,

\[
Q_R\le1+
 C\frac{\chi_R}{R^p}\sum_{r=1}^{2R}r^{p-2}
\le1+C_p\frac{\chi_R}{R}
\le C_Q\frac{\chi_R}{R}
\tag{SBP18}
\]

at all sufficiently large good radii. The last step uses SBP8. The
strict inequality `p>1` is precisely what makes the surface sum
controlled by its scale-`R` value; no unproved pointwise power law is
substituted for `G`.

## 4. A sparse set on one actual physical face

Choose the integer spacing and pin set

\[
\ell_R=\left\lceil\sqrt{\chi_R/R}\right\rceil,
\]
\[
P_R=\{(2R+1,\ell_Rm,\ell_Rn):m,n\in\mathbb Z,
                      |\ell_Rm|,|\ell_Rn|\le R\}.
\tag{SBP19}
\]

Every site lies on the actual outer face adjacent to `B_(2R)`.
In particular these are exterior observations for the entire bulk
domain. The pins occupy the central square of that face; the other
five faces are untouched.

SBP8 implies `chi_R/R -> infinity` and `ell_R/R -> 0`. Thus, writing
`k_R=|P_R|`,

\[
\ell_R^2\asymp\chi_R/R,\qquad
k_R=(2\lfloor R/\ell_R\rfloor+1)^2\asymp R^3/\chi_R.
\tag{SBP20}
\]

The spacing diverges and the density within the face tends to zero.
For each `x in P_R`, the square shell at grid distance `j>=1` contains
at most `8j` possible other sites. By the upper MMS bound,

\[
\sum_{y\in P_R}G(x-y)
\le1+8\sum_{j=1}^{\lfloor2R/\ell_R\rfloor}j q(\ell_Rj).
\tag{SBP21}
\]

Monotonicity of `q` gives, for each such `j`,

\[
\sum_{r=(j-1)\ell_R}^{j\ell_R-1}(r+1)q(r)
\ge q(j\ell_R)\int_{(j-1)\ell_R}^{j\ell_R}u\,du
\ge\tfrac12\ell_R^2j q(j\ell_R).
\]

Consequently SBP18--SBP21 imply the uniform row bound

\[
\boxed{\sum_{y\in P_R}G(x-y)
\le1+16\ell_R^{-2}Q_R\le B_*\qquad(x\in P_R).}
\tag{SBP22}
\]

The diagonal term `G(0)=1` is retained. This packing estimate uses
the true infinite critical covariance on a physical face. It does not
replace the complement by a free box or infer independence of the pins.

Put `U_R=sum_(i in P_R) sigma_i` and `W_R=Var_mu U_R`. Positivity,
SBP15, and SBP22 give

\[
k_R\le W_R\le B_*k_R,
\qquad
c_a k_R\chi_R\le\operatorname{Cov}_\mu(F_R,U_R)
                    \le C_a k_R\chi_R.
\tag{SBP23}
\]

## 5. Finite field and its complete source cost

For `h>0` define the exact finite-support tilt

\[
\frac{d\mu_{R,h}}{d\mu}
=\frac{e^{hU_R}}{\mu(e^{hU_R})},\qquad X_{R,h}=hU_R.
\tag{SBP24}
\]

The adopted inverse-covariance theorem, in the trial direction
`1_(P_R)`, gives

\[
V_R-\operatorname{Var}_{\mu_{R,h}}F_R
\ge\frac{\operatorname{Cov}_\mu(F_R,U_R)^2}
             {W_R+k_R\sinh^{-2}h}.
\tag{SBP25}
\]

Insert SBP7, SBP20 and SBP23:

\[
\frac{V_R-\operatorname{Var}_{\mu_{R,h}}F_R}{V_R}
\ge\frac{c_a^2 k_R\chi_R^2}
          {(B_*+\sinh^{-2}h)V_R}
\ge\frac{c_*}{B_*+\sinh^{-2}h}.
\tag{SBP26}
\]

This proves SBP3 on the good radii after the finite exclusions already
allowed in SBP13. The infinite-state use of the comparator fixes `R`
and `h` first: take free outer boxes containing both finite supports,
pass their finite marginals, and use finite-energy positivity for the
finite covariance inverse. The field and the scale are not sent to
their limits in the opposite order.

The ordinary plus endpoint is still the same one. Conditional on
`sigma_(T_R)=+`, the fields on `P_R subset T_R` contribute constants
and the interior law is exactly the ordinary plus law on `B_(2R)`.
The inherited all-pattern covariance minimum and total variance, as
proved in OB7--OB9, give

\[
\operatorname{Var}_{B_{2R},+}F_R
\le\operatorname{Var}_{\mu_{R,h}}F_R
\le(1-\delta(h))V_R.
\tag{SBP26a}
\]

Thus the construction also pays the ordinary boundary endpoint on
this new record set, while using only its displayed sparse face source.

For the source itself, SBP22--SBP23 give

\[
\tau_{R,h}=h\sqrt{W_R}\asymp h\sqrt{k_R}
\asymp h\sqrt{R^3/\chi_R},\qquad
h\le M_{X_{R,h}}\le hB_*.
\tag{SBP27}
\]

Here `tau` is the time multiplying the variance-one source
`U_R/sqrt(W_R)`. If

\[
0<h\le h_0:=\min\{1/2,1/(2B_*)\},
\tag{SBP28}
\]

then the actual unnormalized path `exp(t X_(R,h))`, `0<=t<=1`,
has `t M_X<=1/2`. The selection estimate of
[pin-selection.md](pin-selection.md), PS26, therefore applies.
Nevertheless, for any fixed such `h`,

\[
c h R^{1/2}\le\tau_{R,h}\le C h R^{5/6}
\longrightarrow\infty.
\tag{SBP29}
\]

The source has not become a fixed-time smooth magnetic perturbation.
The new scope is a dilute actual boundary face, a smaller diverging
source cost, and a bounded sufficient selection parameter. Hard-plus
conditioning of all these pins is not silently assigned a typical
probability; SBP24 retains its exact finite-field normalization.

## 6. The regression cost is still present

Keep the unnormalized observed `F_R`. In PS26 the deterministic
regression bound is

\[
M_F\operatorname{Cov}_\mu(F_R,X_{R,h}),\qquad
M_F=\max_{i\in P_R}a_R(i).
\]

SBP7, SBP15 and SBP20 yield, uniformly for `0<h<=h_0`,

\[
\boxed{
\frac{M_F\operatorname{Cov}_\mu(F_R,X_{R,h})}{V_R}
\asymp h,\qquad \delta(h)\asymp h^2\quad(h\downarrow0).}
\tag{SBP30}
\]

The first quantity is the error bound appearing in the integrated
nonlinear-response estimate; its order is not the smaller `h^2`.

There is also an exact limitation of substituting just the Gaussian
comparator into that estimate. Let `G_P` be the original covariance
matrix on `P_R`, let `a=(a_R(i))_(i in P_R)`, and define

\[
\mathcal E_h=a^{\mathsf T}
       [G_P+\sinh^{-2}h\,\mathrm{Id}_P]^{-1}a.
\tag{SBP31}
\]

For `0<h<=1/2`, positive-matrix order and `sinh^2 h<=h` give

\[
\mathcal E_h\le\sinh^2h\sum_i a_R(i)^2
\le h\sum_i a_R(i)^2
\le M_F\operatorname{Cov}_\mu(F_R,X_{R,h}).
\tag{SBP32}
\]

PS26 has the lower bound
`(1-M_X)[V_R-Var_(mu_(R,h)) F_R]-M_F Cov(F_R,X_(R,h))`.
Replacing its actual variance loss by the certified `E_h` therefore
cannot make that lower bound positive. The actual variance loss could
have an additional nonlinear part; SBP32 does not bound that part.

### 6.1 Actual record law, not an unweighted subset law

The Gaussian regression energy is also nonvanishing under the actual
magnetic record. For `p_h=1-e^(-2h)`, let `B_(p_h)` be the product
Bernoulli law on subsets of `P_R`. The exact record law at time one is

\[
\pi_{R,h}(A)=
\frac{B_{p_h}(A)\,\mu(\sigma_A=+)}
     {e^{-hk_R}\mu(e^{hU_R})}.
\tag{SBP33}
\]

The spin law given `A` is the original plus-pin conditional law.
For each site,

\[
\pi_{R,h}(i\in A)
=\frac{p_h}{2}\,[1+\mu_{R,h}(\sigma_i)]
\in[p_h/2,p_h].
\tag{SBP34}
\]

The equality follows either from the one-site expansion or from the
joint record/spin law; the interval uses nonnegative fields. Thus these
marginals are of order `h`, uniformly on `0<h<=h_0`.

The finite-parity estimate IP31 in
[independent-pins.md](independent-pins.md) is

\[
G_A\succeq c_\beta\mathrm{Id}_A,
\qquad c_\beta=\tfrac12\operatorname{sech}^2(6\beta_c)>0.
\tag{SBP35}
\]

For completeness, choose the parity class containing at least half
the squared coefficients of any linear probe on `A`, and condition on
all other spins. Those finitely many spins have no internal edge and
have local fields bounded by `6 beta_c`. Total variance is at least
`sech^2(6 beta_c)` times that half squared mass. This is a finite-set
DLR argument. No inverse of an infinite covariance operator is used.

Every principal matrix `G_A` with `A subset P_R` also has operator
norm at most `B_*` by SBP22. Hence the inherited Gaussian Schur energy

\[
L_A=a_A^{\mathsf T}G_A^{-1}a_A
\]

obeys

\[
B_*^{-1}\sum_{i\in A}a_R(i)^2
\le L_A\le c_\beta^{-1}\sum_{i\in A}a_R(i)^2.
\]

For the empty set take `L_A=0`. Since
`sum_(i in P_R) a_R(i)^2 asymp k_R chi_R^2 asymp V_R`,
SBP34 proves

\[
\boxed{c h\le
\frac{E_{\pi_{R,h}}L_A}{V_R}\le C h,
\qquad 0<h\le h_0.}
\tag{SBP36}
\]

This is a statement about the complete-record Gaussian predictor
energy, not an identification with the integrated single-pin rate.
It shows directly why these particular records are outside the regime
where the Gaussian regression part was proved to vanish at a fixed
normalized smooth-source time. No record likelihood has been dropped.

## 7. Matched lower costs for this covariance certificate

The spatial result permits a corresponding method-specific lower
bound. It concerns what the inherited covariance comparator can
certify, not a lower bound on every possible actual Ising response.

At a good radius take any finite `A subset T_R` and positive field
profile `g=(g_i)_(i in A)`. Omit zero coordinates. Put

\[
X_g=\sum_{i\in A}g_i\sigma_i,\qquad
M_g=\max_{i\in A}\sum_{j\in A}g_jG(i-j),
\]
\[
\mathcal E_R(g)=a_A^{\mathsf T}
 [G_A+\operatorname{diag}_{i\in A}(\sinh^{-2}g_i)]^{-1}a_A.
\tag{SBP37}
\]

The inverse-covariance theorem guarantees actual loss at least
`E_R(g)`. SBP15 and SBP35 bound this certificate above by

\[
\frac{\mathcal E_R(g)}{V_R}
\le C\frac{\chi_R}{R^3}
       \sum_{i\in A}\min\{1,g_i^2\}
\le C'\frac{\chi_R}{R^3}\operatorname{Var}_\mu X_g.
\tag{SBP38}
\]

Indeed, the inverse in SBP37 is at most the diagonal matrix with entries
`[c_beta+sinh^(-2)g_i]^(-1)`, which are at most
`C_beta min(1,g_i^2)`. Also SBP35 gives
`Var X_g>=c_beta sum_i g_i^2`. Use SBP7 and `a_R(i)<=C_a chi_R`
to obtain both inequalities.

There is a second bound using the selection parameter. If `M_g<=1`,
then `g_i<=M_g` because the covariance diagonal is one. SBP16 gives

\[
M_g\ge c_q\frac{\chi_R}{R^3}\sum_{i\in A}g_i,
\quad
\sum_i g_i^2\le M_g\sum_i g_i
\le c_q^{-1}M_g^2 R^3/\chi_R.
\]

Consequently

\[
\boxed{\mathcal E_R(g)/V_R\le C M_g^2
       \qquad(M_g\le1).}
\tag{SBP39}
\]

In particular, a certificate `E_R(g)>=epsilon V_R` requires

\[
|A|\ge c\varepsilon R^3/\chi_R,\qquad
\sqrt{\operatorname{Var}_\mu X_g}
       \ge c\sqrt\varepsilon\sqrt{R^3/\chi_R},
\tag{SBP40}
\]

and, in the `M_g<=1` range, `M_g>=c sqrt(epsilon)`. The sparse-face
construction achieves the same orders in number of sites and normalized
source strength for each fixed `h`. Its small-`h` certificate has the
matching quadratic order in its selection parameter.

Thus this Gaussian-compatible covariance route cannot certify a fixed
loss while `M_g` tends to zero. SBP39 is not an upper bound on the
actual variance loss: a positive nonlinear surplus would evade it.
This distinction is essential when comparing these source budgets with
the nonlinear pin-flow target.

## 8. Remaining task and adoption record

The new geometric theorem puts an actual fixed variance loss on one
sparse physical exterior face, on a positive lower density of scales.
It replaces the previous diverging selection parameter by a small fixed
one and reduces the normalized source cost to
`sqrt(R^3/chi_R)`. The proved regression term still absorbs the supplied
Gaussian response certificate. Neither a fixed normalized-time loss,
nor a positive nonlinear surplus, nor an upper ordinary-boundary mean
bound follows.

The source laws, inverse matrices and record weights all belong to the
original model. The new scale restriction is explicit; the proof does
not assume a susceptibility exponent or transfer a whole-volume pin
construction to a surface without the surface packing estimate.

Sources and exact scopes:

- Aizenman--Duminil-Copin,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
  Proposition 5.1 and Theorem 5.6/(5.24): the already adopted MMS and
  sliding susceptibility inputs SBP5--SBP6, with their `d>2` and
  `beta<=beta_c` scope. The primary statements were read in this unit's
  preceding continuation; their unchanged proofs are not re-audited.
- [annular-variance.md](annular-variance.md), AV3: the adopted actual
  lower variance `V_R>=c R^(13/3)`, with its Duminil-Copin--Panis,
  infrared and MMS derivation recorded there. Only this lower bound,
  not the older AV good-scale criterion, is used in SBP11--SBP13.
- The fixed-commit Phase-1 pinning-capacity proof linked in Section 1:
  adopted finite-field inverse-covariance theorem. Its all-scale
  dilute interior pin result is prior work and is not relabeled here.
- [pin-selection.md](pin-selection.md), PS26: actual record-selection
  and different-observable regression interface. Its premise is paid
  in SBP28; its regression subtraction remains in SBP30--SBP32.
- [independent-pins.md](independent-pins.md), IP31: the already proved
  finite-parity covariance lower bound, reconstructed in SBP35 at its
  original finite-set DLR scope. SBP33--SBP36 use the exact magnetic
  record, not the independent approximation.
- SBP11--SBP23 are the record-density, bulk-to-face and surface-packing
  derivations; SBP26--SBP40 record their finite-source consequences and
  matched method limits. No independent audit, formal certification,
  or complete-history novelty claim is made.
