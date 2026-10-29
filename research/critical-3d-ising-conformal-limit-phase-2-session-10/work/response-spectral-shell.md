# The actual cube response through a local nonlinear shell predictor

Date: 2026-10-28 (America/Los_Angeles). Fourth exploration batch,
from main `15b515e7baef229dc48c925aa722bb5cb84227ca`. The root guide
and complete unit `ENTRY.md` were reread; other units remain read-only.
This is a constructive derivation, not an independent audit or a
literature-priority claim.

**Fifth-batch continuation.**
[response-core-tilt-obstruction.md](response-core-tilt-obstruction.md)
constructs actual cubic core reweightings preserving this shell
kernel and the original exterior marginal, with a uniform scalar
covariance bound but diverging weighted strong norms. Their exact
local predictors inherit the obstruction; their information cost
is `Theta(n)`. This leaves the present transfer estimates intact
and identifies a physical-core-law constraint needed to use them.

## 1. Result, ancestry and the remaining source-space problem

For the original cube-interior kernel conditional on its actual
exterior record, integrate just the outer vertex shell conditional
on the inner core. This shell has maximum hidden degree four.
The already certified critical-coupling bound and the ordinary
arbitrary-field covariance comparison give a shell covariance row
sum less than five, uniformly in the exterior and core records.

Consequently the actual boundary Hessian, normalized by the cube
side `n`, differs from the covariance of its nonlinear core predictor
by a positive matrix smaller than `I/n`. Each predictor coordinate
can be replaced by a finite surface-patch calculation of radius
`O(log n)`. With an explicit radius, the **full** normalized
covariance differs from the local predictor covariance by at most
`4/n` in operator norm. The estimate survives arbitrary changes of
the core/exterior marginal, including nonlinear core weights, as
long as the shell conditional law remains the declared original
pair kernel.

For `1/2<s<1`, this also transfers the strong source-norm question:
at a fixed spectral threshold gap `g>0`, the loss in the weighted
strong-projector norm is at most
`(4 sqrt(2)/g)n^(s-1)`. Thus the SP source-regularity target can
be tested on explicit local nonlinear core observables with a
vanishing error. Their covariance under the true core marginal
is still a strong object; no uniform regularity bound for it is
proved here.

The conditional-mass, predictor, and source-replacement mechanism
is inherited from session 1's two-layer film note, FL11--FL16,
FL21--FL22 and FL28--FL39. It is not new here. The increment is its
application to this **actual cube-response conditioning**, the
degree-four shell constants, a uniform complete-spectrum estimate
for all core reweightings, and the source-weighted spectral-projector
transfer. This differs from conditioning on all open-cell interiors
and integrating the global separator network.

Section 7 explains why inward peeling does not automatically iterate.
It also gives a valid original-kernel replacement: local heat-bath
evolution for time `O(log n)` has only `O(log n/n)` normalized
spectral loss and has local nonlinear predictors. It retains the
original variables and does not create a contraction of strong modes.

## 2. Geometry and inherited constants

Let `n>=2` be dyadic, and write

\[
 I_n=\{1,\ldots,n\}^3,\qquad
 J_n=\{2,\ldots,n-1\}^3,\qquad
 \Gamma_n=I_n\setminus J_n .
 \tag{SH1}
\]

For `n=2`, the core is empty. Fix the original exterior-spin record
`G`; `K_G` is the finite critical Ising kernel in `I_n`. Fixed
additional real one-spin fields are allowed. Conditional on
`chi=sigma_(J_n)`, the law on `Gamma_n` is an ordinary Ising pair
kernel with the original shell bonds and the fields from `G`,
`chi` and the fixed added fields.

A face-interior shell vertex has four hidden tangential neighbors;
an edge vertex also has four hidden neighbors; a corner has three.
Thus the induced shell graph has degree at most four. These are
the original cubic vertices and bonds, not a flattened or glued
surrogate surface. Deleting vertices or weakening bonds preserves
the bound.

Adopt the unchanged certificate in session 1's
`interface-boundary-02.md`, Section 3/FL10:

\[
 \beta_c<\bar\beta:=1531/6000,\qquad
 4\tanh\beta_c<1199/1200<1.
 \tag{SH2}
\]

That note derives the coupling estimate from FSS and an exact
rational Watson-integral bound. No numerical critical-temperature
value is substituted and no old certificate is rerun. Put
`t=tanh beta_c<1/4`. The zero-field high-temperature expansion,
with each two-source odd subgraph covered by a simple path, gives

\[
 G_{\Gamma,0}(x,y)
 \le\sum_{\gamma:x\to y\ {m simple}}t^{|\gamma|}.
 \tag{SH3}
\]

There are at most `4*3^(k-1)` length-`k` paths starting at a
vertex. The adopted finite-graph DSS comparison at arbitrary
real fields and the path sum therefore imply

\[
 \begin{split}
 &0\le\operatorname{Cov}_{\Gamma,h}(\sigma_x,\sigma_y)
                         \le G_{\Gamma,0}(x,y),\\
 &\sup_x\sum_yG_{\Gamma,0}(x,y)
     \le1+\frac{4t}{1-3t}<5,\\
 &\sup_x\sum_{y:d_\Gamma(x,y)\ge R}G_{\Gamma,0}(x,y)
     \le4(3/4)^{R-1},\qquad R\ge1.
 \end{split}
 \tag{SH4}
\]

The signed quadratic-form conclusion is the scalar bound
`Cov_(Gamma,h)<=5I`, obtained by Schur's inequality. No Loewner
comparison with the zero-field covariance is asserted.

## 3. The whole boundary covariance and source function

Use the preceding CH/SP boundary convention. There are `d_n=6n^2`
face coordinates, with `B_u=beta_c sigma_(x(u))`. Their associated
interior vertices belong to `Gamma_n`. A corner occurs three times,
an edge twice, and a face-interior vertex once. Let `A` be the
incidence matrix from distinct shell spins to these coordinates;
then `||A||^2<=3`. Set

\[
 Z=n^{-1/2}B,\qquad
 C_G=\operatorname{Cov}_{K_G}(Z),\qquad
 M_G(\chi)=E[Z\mid\chi,G],\qquad
 \rho_G=\mathcal L(\chi\mid G).
 \tag{SH5}
\]

By (SH4), every conditional shell covariance of `Z` is bounded
by `15 beta_c^2 I/n`. The rational bound (SH2) gives

\[
 \kappa:=15\beta_c^2
 <\frac{2343961}{2400000}<1.
 \tag{SH6}
\]

Total covariance proves the exact actual-kernel decomposition

\[
 \boxed{\quad
 C_G=\operatorname{Cov}_{\rho_G}(M_G)+R_G,
 \qquad0\preceq R_G\preceq\frac\kappa n I<\frac1nI .\quad}
 \tag{SH7}
\]

It controls every signed direction and the entire ordered spectrum,
uniformly in `G`. In particular the normalized strong spectrum is
within `1/n` of the predictor spectrum. The covariance of the
predictor is not declared small.

The all-real-field shell bound also gives, for every real vector
`a` and every core/exterior record,

\[
 0\le\log E[e^{a\cdot Z}\mid\chi,G]-a\cdot M_G(\chi)
       \le\frac\kappa{2n}\|a\|_2^2 .
 \tag{SH8}
\]

Integrate the same positive weight over the **same** actual core
marginal to obtain

\[
 \boxed{\quad
 0\le\log K_G(e^{a\cdot Z})
       -\log\rho_G(e^{a\cdot M_G})
       \le\frac\kappa{2n}\|a\|_2^2 .\quad}
 \tag{SH9}
\]

Unlike a restriction to a smooth source ball, this covers the entire
Euclidean boundary-source space. The price is retaining a nonlinear
vector of the same dimension and its actual core marginal. It is not
a low-information compression.

### Exact nonlinear-tilt scope

The proofs of (SH7)--(SH9) use only the conditional shell kernel.
They hold for **any** probability measure on `chi` at each fixed
`G`, followed by this same shell kernel. In particular they survive
a nonnegative integrable weight `w(chi,G)` on the original law,
including arbitrary nonlinear core interactions and hard core events
of positive probability. No entropy or likelihood budget is needed.
The predictor function itself is unchanged; its distribution changes.

A nonlinear term involving still-hidden shell spins does not belong
to this class. Fixed additional one-spin fields on the shell are
allowed, but their corresponding predictor must be used. Fields
depending nonlocally on the core can preserve the pair conditional
form while destroying the locality assertion below, and are not
included in that assertion.

## 4. Finite surface-patch coordinates with an explicit error

For a shell vertex `x`, let `Gamma_x(R)` be its intrinsic shell
ball of radius `R`. Keep its induced bonds and the actual fields
from adjacent core/exterior spins, but omit shell bonds crossing
the patch boundary. Let `m_x^(R)(chi,G)` be the central spin mean
in this finite free-shell patch, and let `m_x` be the exact shell
conditional mean.

Condition the complete shell further on spins outside the patch.
Each resulting boundary field differs from the free-patch field by
at most `4 beta_c`, and the changed vertices are at distance `R`
from `x`. Field interpolation and (SH4), followed by averaging
the extra conditioning, give

\[
 |m_x-m_x^{(R)}|
 \le e_R:=\min\{2,16\bar\beta(3/4)^{R-1}\} .
 \tag{SH10}
\]

If the patch fills the shell, its error is zero. This is the film
local-predictor argument FL21--FL22 with the degree-four geometry
and its stronger constants. A patch contains at most
`6(2R+1)^2` shell sites. Its predictor reads only adjacent original
core/exterior spins, at physical distance at most `R+1` from `x`.
At zero added field it is odd under simultaneous reversal of those
spins and generally nonlinear.

Define the normalized coordinate vector
`M_G^(R)=beta_c n^(-1/2) A m^(R)`. The repeated face coordinates
are accounted for directly by their number:

\[
 \sup_{\chi,G}\|M_G-M_G^{(R)}\|_2
 \le d_R:=\bar\beta\sqrt{6n}\,e_R .
 \tag{SH11}
\]

Thus for the same core marginal,

\[
 \left|\log K_G(e^{a\cdot Z})
 -\log\rho_G(e^{a\cdot M_G^{(R)}})\right|
 \le\frac\kappa{2n}\|a\|_2^2+d_R\|a\|_2.
 \tag{SH12}
\]

There is an operator bound for the actual covariance as well.
Let `C_G^(R)=Cov_(rho_G)(M_G^(R))`. For any two vector random
variables `M` and `M-D`, the covariance cross term has norm at
most `sqrt(||Cov M|| ||Cov D||)`, by scalar Cauchy--Schwarz.
Here `||Cov D||<=E||D||^2<=d_R^2`, so (SH7) yields

\[
 \|C_G-C_G^{(R)}\|
 \le\frac\kappa n+2\sqrt{\|C_G\|}\,d_R+d_R^2.
 \tag{SH13}
\]

This is uniform for every core marginal in the preceding tilt
class. The universal bounded-spin estimate is
`||C_G||<=E||Z||^2=6 beta_c^2 n<n`, even when the nonlinear
core weight invalidates the original scale-independent Schur bound.

Choose the integer radius

\[
 R_n=1+\left\lceil\frac{\log(4n^2)}{\log(4/3)}\right\rceil.
 \tag{SH14}
\]

Since `16 bar beta^2 sqrt(6)<4`, equations (SH10)--(SH11) imply
`d_(R_n)<=n^(-3/2)`. Consequently, for all `n>=2`,

\[
 \boxed{\quad
 \|C_G-C_G^{(R_n)}\|\le\frac4n,
 \qquad
 \left|\log K_G(e^{a\cdot Z})
 -\log\rho_G(e^{a\cdot M_G^{(R_n)}})\right|
 \le\frac{\|a\|_2^2}{2n}+\frac{\|a\|_2}{n^{3/2}} .\quad}
 \tag{SH15}
\]

The covariance comparison follows from
`kappa/n+2 sqrt(n)n^(-3/2)+n^(-3)<4/n`.
The same formulas hold under every allowed core reweighting, using
its own `rho_G` and covariance. No rarity assumption on `G` is used.
The physical range is `R_n/n -> 0`; the representation still has
surface-order many local coordinates.

For the original pair law one can use its inherited `||C_G||<=C_0`
in (SH13), allowing a smaller radius with leading term
`(3/2)log n/log(4/3)` for the same `O(1/n)` covariance error.
The larger radius (SH14) was chosen to cover the full nonlinear-core
class without importing that bound.

## 5. Transferring the actual strong source-norm target

Let `W_s` be the SP8 dyadic source weight, so
`||W_s||<=sqrt(2)n^s`. For a positive matrix `C`, define

\[
 \mathcal A_s(C;\tau)
   :=\|W_s\mathbf1_{[\tau,\infty)}(C)\|_{\rm op}.
 \tag{SH16}
\]

This is the maximum source norm of a unit vector in the actual
strong spectral subspace. It is the operative regularity conclusion
of SP11--SP12; a weighted trace certificate is one sufficient way
to bound it.

For self-adjoint `C,D` with `||C-D||<=delta`, thresholds
`tau>g>0`, `E=1_[tau,infinity)(C)` and
`F=1_(-infinity,tau-g)(D)`,

\[
 \|FE\|\le\delta/g.
 \tag{SH17}
\]

A finite proof avoids any unmentioned gap within the strong
eigenvalues. On the two ranges, `X=FE` solves
`(FDF)X-X(ECE)=F(D-C)E`. Shift both operators by `tau-g` and
solve by the convergent exponential integral. The first exponential
has norm at most one and the second at most `exp(-gt)`, so the
integral norm is at most `delta/g`. No simplicity of eigenvalues
is needed.

Split `E=(I-F)E+FE`, multiply by `W_s`, and use (SH15). This gives

\[
 \boxed{\quad
 \mathcal A_s(C_G;\tau)
 \le\mathcal A_s(C_G^{(R_n)};\tau-g)
       +\frac{4\sqrt2}{g}n^{s-1}.\quad}
 \tag{SH18}
\]

The reverse implication holds with `C_G` and `C_G^(R_n)`
interchanged and the same threshold loss. Hence for the relevant
range `1/2<s<1`, regularity of the strong subspaces transfers with
a vanishing weighted error, uniformly in the allowed records and
core reweightings.

This is not a proof that either term on the right is bounded.
It reduces that actual-kernel question to the covariance of an
explicit collection of finite local nonlinear observables. It
also does not imply an equally small error for the full weighted
trace `tr(W_s^2 C^r)`: the number of small modes can amplify a
trace even when every strong-subspace comparison is accurate.

## 6. What the finite bootstrap must now represent

The local predictor values are finite partition-function ratios,
with their core/exterior inputs retained. For a fixed radius and
input pattern, they are rational functions of `t=tanh beta`
with positive normalizers. The beta prefactor of the normalized
coordinate is explicit. A certified numerical use must keep or
bound those normalizers throughout its coupling interval.

To test the predictor covariance at a common exterior record,
sample the original cube replicas conditional on that same record
and evaluate `M_G^(R_n)` on each replica's core. The SP18 covariance
cycle applies to these bounded nonlinear coordinates exactly as
to the original linear coordinates. The physical marginal and
mixed-DLR restrictions remain those of SP16--SP20. Independent
full-state replicas are not substituted.

This does not provide a small computational alphabet for free.
Each patch reads `O(R_n^2)` raw input spins, and its Walsh degree
can grow with that count. A fixed-degree moment comparison for
linear sources therefore does not automatically pay the positive
envelopes of the predictor cycle. The local table size and the
number of surface coordinates remain explicit costs. The useful
new input is that a successful strong-projector certificate for
these exact finite local coordinates transfers to the actual
boundary Hessian by (SH18), at a known vanishing error.

## 7. Iteration: what fails, and a valid local-dynamics alternative

### 7.1 Inward integration does not preserve the hypothesis

After the first shell is integrated out, the core marginal acquires
its complete shell partition function. This is generally a multispin
boundary interaction. Conditioning on the next inner core does not
recover the original degree-four pair shell. Repeating (SH4) on that
marginal would require a separate stability theorem for the generated
interaction and transformed nonlinear observables.

Likewise, integrating several original layers in one step changes
the hidden graph; near bends it can have degree-six vertices. The
one-layer path count is not a width-uniform estimate. Keeping raw
outer spins as extra conditions can restore an original pair graph,
but then those spins have not been eliminated. No free multilayer
or scale iteration is inferred.

### 7.2 Heat-bath evolution keeps the original conditional problem

There is a different controlled composition on the original cube
kernel `K_G`. Let `E_x` be its one-site conditional expectation and
use the rate-one-per-site heat-bath generator and semigroup

\[
 L_G=\sum_{x\in I_n}(E_x-I),\qquad P_t=e^{tL_G}.
 \tag{SH19}
\]

This process is reversible for `K_G`. For the centered linear
boundary observable `F_a=a dot Z-K_G(a dot Z)`, its Dirichlet form is

\[
 \mathcal E_G(F_a,F_a)
 =\sum_x K_G\operatorname{Var}(F_a\mid\sigma_{I_n\setminus\{x\}})
 \le\frac{3\beta_c^2}{n}\|a\|_2^2 .
 \tag{SH20}
\]

The last inequality uses only the coefficient multiplicity at most
three and the variance bound for a sign. In particular it does not
assume a spectral gap of the full critical cube dynamics.

Reversibility and finite spectral calculus give
`Var(P_t F)=<F,P_(2t)F>` for centered `F`. The scalar inequality
`1-exp(-2t lambda)<=2t lambda` therefore proves

\[
 \boxed{\quad
 0\preceq C_G-\operatorname{Cov}_{K_G}(P_t Z)
 \preceq\frac{6\beta_c^2t}{n}I
 <\frac{2t}{5n}I .\quad}
 \tag{SH21}
\]

The Dirichlet calculation and this covariance inequality also hold
for the heat-bath generator of an arbitrary finite spin law. The
**locality** assertion next requires the actual pair/local conditional
dependencies. It is not assigned to arbitrary nonlinear core tilts,
which can introduce long-range dependencies in core updates.

### 7.3 Explicit finite propagation

For a site `x`, evolve only the induced ball of radius `R` in the
original cube, freezing its outside spins at their initial values;
the fixed external record remains `G`. Write `P_t^(x,R) sigma_x`
for the resulting predictor. Couple the local and complete dynamics
with the same clocks and uniforms in that ball. A discrepancy at
`x` requires a time-ordered nearest-neighbor dependency path of at
least `R` steps. There are at most `6^k` candidate length-`k`
paths, and the expected number of ordered clock sequences along
one path is `t^k/k!`. Consequently

\[
 \sup_\sigma|P_t\sigma_x-P_t^{(x,R)}\sigma_x|
 \le2\min\left\{1,\sum_{k\ge R}\frac{(6t)^k}{k!}\right\}.
 \tag{SH22}
\]

For `R>=max{1,36t}`, the factorial bound and the ratio of successive
terms give a sum at most `2*2^(-R)`. For example use `e<3`,
`(6et/R)^R<=2^(-R)`, and the remaining geometric ratio at most
`1/6`. This is a direct graphical finite-propagation bound, not an
assumption about critical mixing.

Build the normalized vector `M_(t,R)` from these site predictors
with the same incidence matrix `A`. Choose

\[
 R_{t,n}=\left\lceil\max\{1,36t,2\log_2 n+2\}\right\rceil.
 \tag{SH23}
\]

Then `sup||P_t Z-M_(t,R)||<=n^(-3/2)`. Using `||C_G||<n`
and the same covariance cross-term estimate as in (SH13),

\[
 \boxed{\quad
 \left\|C_G-\operatorname{Cov}_{K_G}(M_{t,R_{t,n}})\right\|
 \le\frac{6\beta_c^2t+3}{n} .\quad}
 \tag{SH24}
\]

For `t=O(log n)`, the radius is `O(log n)` and the spectral error
is `O(log n/n)`. The weighted-projector comparison (SH18) has
the corresponding error
`sqrt(2)(6 beta_c^2 t+3)n^(s-1)/g`, which still vanishes for
`1/2<s<1`. Unlike the shell predictor, these coordinates are
functions of the original cube spins in three-dimensional balls;
they do not remove a layer or reduce the number of variables.
Only a covariance statement is claimed in (SH21)--(SH24), not an
unproved whole-source log-MGF bound for this stochastic evolution.

### 7.4 The same estimate limits a contraction claim

If an actual unit boundary direction has variance
`Var_(K_G)(a dot Z)>=tau`, then (SH21) gives

\[
 \frac{\operatorname{Var}_{K_G}(P_t(a\cdot Z))}
      {\operatorname{Var}_{K_G}(a\cdot Z)}
 \ge1-\frac{6\beta_c^2t}{n\tau}.
 \tag{SH25}
\]

This is uniform on the entire source subspace where the covariance
is at least `tau`. Thus logarithmic-time local resampling cannot
attenuate an existing order-one normalized strong mode by a fixed
fraction. More generally the obstruction applies whenever
`t=o(n tau)`. The estimate does not prove that an order-one strong
mode exists at every record or scale. It states what follows for
the actual strong modes if present, with the original kernel kept
fixed. Locality and retained response therefore coexist without
giving the missing contraction or spatial regularity.

## 8. Relation to the new response/pin source results

The current session-3 sources provide substantial comparisons for
different experiments, but no omitted premise for the weighted
covariance target here:

* `response-source-transfer.md`, ST4--ST17, controls complete
  positive response-time measures under changes of a deterministic
  nonnegative source in the original zero-field state. Its Section 6
  explicitly excludes treating a spin-record-dependent mask as such
  a deterministic source. A mixed-sign exterior-conditioned cube
  kernel and its adaptive spectral vectors are not that experiment.
* `pin-poissonization.md`, PP2--PP4 and PP24--PP25, controls the
  actual positive pin-record law and its replacement by a specified
  independent record, through the same true plus-pin kernel, in
  its paid time window. It does not make that conditional Ising
  kernel independent or give a uniform bound for arbitrary exterior
  records. Its full-law TV bound cannot be multiplied by an
  unbounded spectral weight without paying the amplitude.
* `response-record.md`, Sections 3, 5 and 6, keeps the actual
  response bias and controls pin counts, profile and mesoscopic
  coverage. `native-separator.md`, NS15--NS17, pays native-current
  occupation of separately selected sets by a surface-content
  budget. These statements do not replace the covariance of the
  true core predictors in (SH7) by a local or independent law.

No positive-source ordering, current-path estimate, or pin-record
independence is applied here to a signed or record-adapted source
outside those theorems' scopes.

## 9. Provenance and the next actual finite target

The entrywise covariance theorem, path expansion, and predictor
mechanism are inherited. The complete new implications for the
declared cube kernel are proved in (SH7), (SH15), and (SH18).
The finite heat-bath calculation supplies a separate valid
composition and its limitation, not an RG closure theorem.

Sources read at the starting main:

* [Session 1, interface-boundary-02.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/interface-boundary-02.md),
  blob `b2830de439cb46cd63cc6053975308c5c79a0162`: FL10's exact
  critical-coupling certificate; FL11--FL16's path/DSS/conditional
  MGF argument; FL21--FL22's finite local predictor; FL28--FL39's
  source replacement and retained-predictor covariance distinction.
  These mechanisms are credited as prior work, not reintroduced
  as discoveries of this batch.
* [Session 2, balaban-separator-mass.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-separator-mass.md),
  Section 2: adoption of the same coupling certificate and finite
  DSS scope. Its global separator geometry is a different graph.
* [Session 2, balaban-boundary-mode.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-boundary-mode.md),
  blob `6b97d4ab3af8edade378ac925538d4fcf13a4053`, BM13--BM18
  and BM37--BM38: source weights and the original scalar covariance
  bound, used only where explicitly stated.
* [response-spectral-certificates.md](response-spectral-certificates.md),
  SP8--SP20: source weights, strong-projector target, and correct
  common-record replicated feasible set. The present result gives
  an actual-kernel local-observable interface to that target.
* [Session 3, response-source-transfer.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/response-source-transfer.md),
  blob `8238f69c98ad9a6a9b75c6b362ddeb0fad94f25e`, ST4--ST17
  and Sections 6--7: deterministic positive-source scope.
* [Session 3, pin-poissonization.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-poissonization.md),
  blob `218bb52320a60fb0a57212e496fe6ab3cb573e70`, PP2--PP4,
  PP21--PP25 and Section 9: actual record approximation, shared
  conditional kernels and its time/amplitude restrictions.
* [Session 3, response-record.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/response-record.md),
  blob `abed231e71178689d5b4f73feb12500fee1d9a0d`, and
  [native-separator.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/native-separator.md),
  blob `28ce83f402dbe8d093fbe97b08802178e490d708`: the distinct
  response-record and native-occupation interfaces summarized above.

The next finite target is a strong-projector or weighted spectral
certificate for the explicit local nonlinear core coordinates,
under the actual common-record core marginal. Its source norm,
table complexity and moment envelope must be paid. The present
result does not bound that strong covariance, eliminate its raw
record law, prove a scale-recursive SP34 inequality, or establish
the original conformal-limit proposition. It identifies the
correct retained observable and supplies a uniform error for
returning its successful certificate to the original boundary
Hessian.

## Publication-time heat-bath and source scope

A bounded source-scope reading at main
`0576d407b26890734014f58d8faff8e5e15fffc7` found direct parallel
overlap with session 8's
[heatbath-observable-quotient.md](../../critical-3d-ising-conformal-limit-phase-2-session-8/work/heatbath-observable-quotient.md),
blob `29267a57924ead8ff4a596bbcb4a517d26c939d6`.
HO26--HO28 and HO34--HO35 already give the Dirichlet/spectral
smoothing and graphical finite-propagation mechanisms used in
Section 7. Those mechanisms are credited to that parallel account;
(SH21)--(SH24) specialize them to the normalized conditional boundary
matrix and its weighted-projector interface. They are not claimed
as a separate dynamical discovery.

HO29--HO33 additionally supplies the whole-source estimate that
Section 7's own proof had left unclaimed. Apply its finite-law
argument to `K_G`, `X=a dot Z`, and the same source-independent
`P_t`. Write

\[
 B_{G,t}(a)=t e^{2\|h\|_\infty}
 \frac{[K_G(e^{2X})]^{1/2}}{K_G(e^X)}\|h\|_2^2,
 \qquad h=\beta_c n^{-1/2}A^{\mathsf T}a.
 \tag{SH26}
\]

That source gives
`0<=log K_G(e^X)-log K_G(e^(P_tX))<=B_(G,t)(a)` and
`D(K_G^X || K_G^(P_tX))<=B_(G,t)(a)`; the natural sourced
endpoint comparison has symmetric KL at most `2B_(G,t)(a)`.
For the original pair kernel, the inherited all-real-source bound
`C_0` controls the displayed likelihood ratio after its mean cancels.
Explicitly,

\[
 B_{G,t}(a)\le\frac{3\beta_c^2t}{n}\|a\|_2^2
 \exp\left\{\frac{2\sqrt3\beta_c}{\sqrt n}\|a\|_2
                         +\frac{C_0}2\|a\|_2^2\right\}.
 \tag{SH27}
\]

Thus the parallel source theorem upgrades this same conditional
pair-kernel smoothing to `O(t/n)` source error on fixed Euclidean
balls. It is not a uniform `C_0` assertion for arbitrary nonlinear
core reweightings. The exact likelihood factor in (SH26) must be
retained outside the pair-kernel bound. This addition does not
control the covariance or source norm of the retained core predictors.

The other new sources concern different interfaces:
[session 5's two-sided heat localization](../../critical-3d-ising-conformal-limit-phase-2-session-5/work/two-sided-heat-localization.md),
blob `d9ff422f99e4267f133f6a42edf461bd4c2a587b`, TH25--TH26,
controls actual-law Gaussian-output score residuals;
[its Gaussian source transport](../../critical-3d-ising-conformal-limit-phase-2-session-5/work/gaussian-source-transport.md),
blob `87d568e55d4ed76645ca316cad24df68d1ce6e95`, GT15--GT22
and Section 9, identifies a stronger source metric and explains why
small information densities do not pay macroscopic response.
[Session 1's retained-response-16.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-16.md),
blob `4ee8d0e54e18ae26c249985b25f3d15872685aac`, KC16--KC20,
keeps an unpaid shared-output posterior normalizer after its
squared-correlation current-cycle bound. None supplies the missing
strong-predictor-law estimate in (SH18), nor converts those current
cycles into the common-record covariance cycle of SP18. This was
source attribution and scope synthesis; no prior proof or numerical
certificate was re-audited.
