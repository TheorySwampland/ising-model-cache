# Research status — Phase 2, session 4

Updated: 2026-10-29 (UTC). Task: exploration.
Direction: magnetic pressure, finite scale, and ordinary FK boundary screening.
Current continuation baseline: main `56d8b6748f6528c962bb6f63b45124b61c485f04`.
Previous unit publication: `1eb48607eeafe7302b145202638ba8c48e80ed48`.

The complete [ENTRY.md](../ENTRY.md), [problem](../input/problem.md),
input README and direction were read; ENTRY was reread in full for this
continuation. The first batch developed concentration, thermal comparison,
pressure matching and projected boundary response. The present batch
connects actual boundary response to bulk fourth cumulants, pays an
annular two-point premise on positive-density scales, and quantifies
pressure collapse and the cost of localizing a homogeneous response.
This record describes written exploratory derivations, not independent
review, formal verification, or literature novelty.

## 1. Strongest conclusion

**The full Physics Atlas #13 proposition remains open.** There are now
quantitative original-model links between boundary load and a surviving
fourth-cumulant deficit. A positive-density annular covariance estimate is
proved unconditionally, while the required averaged upper bound on boundary
load remains open. A separate pressure--Binder theorem quantifies what a
Gaussianizing record family would force: pressure-field collapse and a
diverging physical region needed to capture homogeneous response or free-box
pressure. No unconditional non-Gaussian tangent, nonzero pressure tangent,
fixed pure-power normalization, full-sequence limit, or complete Möbius
covariance is claimed.

Keep the original normalization throughout:

\[
V_R=\operatorname{Var}_{\mu}(S_{B_R}),\qquad
m_R=\mathbb E_{B_{2R},+}S_{B_R},\qquad
u_R=m_R/\sqrt{V_R}.
\]

Here `mu` is the infinite-volume critical free state. The plus measure
is the ordinary box law; there is no extra fixed-plus inner shell.

### Current batch

| Result | Status and exact scope | Derivation |
| --- | --- | --- |
| Mixed-source response lower bound | For finite nonnegative coefficient sources, `C=Cov(F,G)>0`, `D=-kappa(F,G,G,G)`, the original zero-field response obeys `m_F(t)>=Ct/(1+Dt^2/(6C))` for every `t>0`. Full multivariate Lee--Yang and a positive-real representation pay the global source range. | [mixed-source-response.md](../work/mixed-source-response.md) |
| Boundary cap forces an interaction deficit | If `F` is inside a box and `G` outside, `M=E_plus F` gives `D>=3 C^3/(2M^2)`. The full fourth deficit of `F+G` is at least `6 C^3/M^2`, or `12 C^3/M^2` for the symmetric translated-block experiment. | mixed-source-response; [boundary-cumulant.md](../work/boundary-cumulant.md) retains an elementary scalar Lee--Yang route with coefficient `32/9` |
| Annular covariance is large at a positive density of radii | On the specified factor-64 grid, an actual finite exterior annulus has `Cov(S_R,G_R)>V_R` on lower index density at least `0.2236`, with an explicit finite-prefix error. It uses `V_R>=cR^(13/3)` and a block tiling. | [annular-variance.md](../work/annular-variance.md), AV9--AV15 |
| Direct boundary-to-Binder transfer | On those same radii one fixed smooth bump has Binder deficit at least `c/(1+u_R)^2`. A bounded prefix-liminf average of `log(1+u_R)` supplies a positive Binder floor on an unbounded set and a non-Gaussian variance-normalized field tangent. The average is still a premise. | AV19--AV24; session-3 FI2--FI9 for the adopted field interface |
| Finite pressure--Binder comparison | At any `p`-pressure record, `1<p<2`, `z_R=h^2 Var(M_R(f)) <= C B_R^((2-p)/p)`. Repeated source marks pay the growing source used in the proof. It gives whole-field collapse rates and the same-scale separated-current estimate. | [pressure-binder.md](../work/pressure-binder.md), PB7--PB24 |
| Actual finite-source and free-box localization obstruction | Capturing a fixed homogeneous-response fraction requires source charge at least `c B_R^(-(2-p)/p)`. Capturing a fixed pressure fraction in a free box requires physical radius at least `c B_R^(-(2-p)/(3p))`. These are necessary bounds on a Gaussianizing record family, not a proof that it occurs. | PB30--PB38 |

### Retained first-batch results

| Result | Status and exact scope | Derivation |
| --- | --- | --- |
| Full concentration of ordinary wired mass | For every radius and every real source, `log E exp(lambda(W_R-m_R))<=V_R lambda^2/2`. Applies also to finite nonnegative weighted observations. | [wired-mass.md](../work/wired-mass.md), WM2--WM9 |
| One sparse detection probability determines the mean | For `Q_R(t)=E exp(-tW_R/sqrt(V_R))`, the cost `c_R(t)=-log Q_R(t)/t` lies between `max(0,u_R-t/2)` and `u_R`. It is an independent-mark avoidance probability in the unchanged original FK law. | WM3--WM4, WM11--WM16 |
| Projected Fisher criterion has a converse after fixed smoothing | For noise variance `4V_R`, both a finite boundary-field path and the actual hard exterior-source path have length `u_R/sqrt(5)<=L_R<=10(1+u_R)`. | [boundary-response.md](../work/boundary-response.md), BR1--BR22 |
| Exact plus-pin variance budget | In any ordering of the real outer-layer pins, the sum of squared block-mean increments plus a nonnegative third-cumulant remainder equals the block variance loss. | BR23--BR25 |
| Discrete pressure-record matching | Finite-prefix record counts are explicit on magnetic and spatial grids. Upper density of bounded-`u` scales greater than `1/3` on the magnetic grid, or `1/2` on the spatial grid, suffices for a nonzero non-Gaussian pressure tangent. The boundary-density premise is open. | [pressure-scale.md](../work/pressure-scale.md), PS7--PS22 |
| Averaged boundary criterion | A finite prefix-liminf average of `log(1+u_R)` on the exact spatial dyadic grid suffices; no pointwise bound is required. The average remains unpaid. | PS23--PS30; WM14--WM16 |
| Thermal comparison with the full source cost | A prescribed subcritical cutset gives `m_(2R)(h)<=q m_R(h')+M(h')+chi_R[6 delta m_R(h')-(h'-h)]_+`. The exact mixed energy-spin quotient can replace this coarse error. | [thermal-compensation.md](../work/thermal-compensation.md), TC4--TC15 |
| A specific complete-cut algorithm is too expensive | Universal local GHS compensation of any full separating cut costs at least `cR` in total field. With the adopted reflected-current variance lower bound, its bulk-fluctuation charge is at least `cR^(1/6)`. This excludes that algorithm, not all deformations. | [cut-compensation.md](../work/cut-compensation.md), NC12 onward |
| Original positive-source profile optimization has only a constant gain | `Cov_mu(S_(B_R),sigma_x)<=8V_R/|B_R|` for every lattice site. Optimizing an interior nonnegative `ell^p` profile improves linear efficiency over uniform source by at most `8^(1/p)`. | NC1--NC9 |

The first batch's pressure-record density result extends an existing
mechanism. Session 2's
[magnetic-scale.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/magnetic-scale.md),
MS7--MS19, already established continuous record occupation and an
intersection with a lower-density noncollapse set. The additions here are
the prescribed discrete grids, finite-prefix certificates, upper-density
boundary matching, endpoint exponent selection, and averaged boundary cost.
Continuous record occupation is not claimed as a new result of this unit.

## 2. The reduced geometric target

Fix a sufficiently large starting index `j_0` and set

\[
r_j=\left\lfloor\frac{2^{j+j_0}}3\right\rfloor.
\]

A sufficient next estimate is

\[
\boxed{
\liminf_{N\to\infty}\frac1N
\sum_{j=1}^N\log(1+u_{r_j})<\infty.
}
\tag{S4-1}
\]

This permits arbitrarily bad individual radii. More generally any
increasing unbounded cost can replace the logarithm if its displayed
average is finite. Markov's inequality supplies sufficiently many
bounded-`u` indices, and the proved record count matches those same
indices to pressure scales. Mere existence of an unrelated good
subsequence is still insufficient.

The first batch's FK result gives two exact alternatives to the same missing bound:
replace each summand by
`E_FK log(1+W_(r_j)/sqrt(V_(r_j)))`, at an additive error at most `1/2`,
or by `log(1-log Q_(r_j)(1))`, at an additive error at most `log(3/2)`.
The probability `Q_R(1)` marks each interior vertex independently with
probability `1-exp(-1/sqrt(V_R))` and asks that no mark belong to an
exterior-connected cluster. These reformulations preserve the original
FK law and the original free-state variance.

If bounded `u` has upper spatial index density `theta>1/2`, the selected
tangent has the explicit source envelope

\[
\log\mathbb E e^{tX(f)}
\le |t|\|f\|_1+8|t|^{p_*}\|f\|_{p_*}^{p_*},\qquad
p_*=\frac{4\theta}{4\theta-1}<2.
\tag{S4-2}
\]

One fixed nonnegative compact smooth bump has an explicit positive
variance, and the adopted finite-mesh Lee--Yang inequality gives a strictly
negative fourth cumulant. All mixed Schwartz moments converge along the
same field subsequence. Removing a covariance contact term additionally
uses the separately identified frozen covariance decomposition. No new
OS, rotation, full-law uniqueness, or special-conformal theorem is supplied
by this conditional statement.

There is now a second route from S4-1 that does not use pressure records.
Let `R_j=r_(6j)` and use the explicit annulus in AV5. The new finite tiling
certificate gives a fixed positive lower density of indices with
`Cov_mu(S_(R_j),G_(R_j))>V_(R_j)`. On them the boundary cumulant theorem
gives a Binder lower bound of order `(1+u_(R_j))^(-2)` for one fixed smooth
source. Nonnegativity of the costs transfers S4-1 to this subgrid; it
does not require taking a liminf along an arbitrary subsequence.

If a prefix average on the subgrid is at most `C`, AV22 bounds the average
Binder deficit below by `c_phi(theta/2)exp(-4C/theta)`, where `theta` is
the proved annular density. This supplies a fixed positive Binder floor
on an unbounded set. The adopted session-3 variance-normalized compactness
then gives a nonzero non-Gaussian field tangent with every mixed Schwartz
moment. Its normalization is adaptive. This argument does not identify
that variance scale with the pressure scale or a fixed pure power.

## 3. Response route and a useful exclusion

Fixed Gaussian smoothing now has a complete quantitative role. The
projected Fisher length with noise `4V_R` has the same boundedness problem
as `u_R`; it introduces no additional path-complexity requirement.
The original `V_R`-noise converse remains unproved. The failure of the
particular Gaussian denominator estimate at that endpoint is not a
counterexample.

The new response theorem acts directly on the original zero-field model.
For an interior nonnegative coefficient source `F` and a finite exterior
one `G`, write `m_F(t)=mu(F exp(tG))/mu(exp(tG))`. Multivariate Lee--Yang
makes this an analytic function with nonnegative real part in the right
half-plane. Its positive representing measure yields

\[
 m_F(t)\ge
 \frac{t\operatorname{Cov}_\mu(F,G)}
 {1+t^2[-\kappa_\mu(F,G,G,G)]/
       [6\operatorname{Cov}_\mu(F,G)]}.
 \tag{S4-3}
\]

Ordinary exterior DLR domination supplies `m_F(t)<=E_plus F` for all
positive `t`; optimizing S4-3 forces the mixed fourth deficit in the
current table. All cumulants and covariances are in the unchanged free
state. The argument does not assume a sign for a positive-field fourth
cumulant or identify a hard-conditioned response record with an Ising law.

For thermal screening, the useful remaining object is

\[
\alpha_R(t)=
\frac{\operatorname{Cov}_{\rho_t}(\sigma_0,E_{B_R})}
     {\operatorname{Cov}_{\rho_t}(\sigma_0,S_{B_{2R}})},
\]

along the precisely specified cooling/source interpolation. Its numerator
is a linear magnetization-covariance term minus a nonnegative summed
third cumulant. The upper GHS estimate discards that cancellation.
The exact weighted error in TC10, or a target-specific positive-source
compensation based on NC10, remains a possible route.

In contrast, the universal prescription
`dot H_x=sum_y(-dot J_xy)m_y` makes every site mean nondecreasing.
Any complete separator has order `R^2` edges, each retaining an endpoint
mean at least order `1/R`. It therefore forces total generated source
at least order `R`. Session 2's boundary-load BL5--BL11, derived from the
published reflected-current inequality, gives `V_R>=cR^(13/3)`. The
normalized charge is consequently at least `cR^(1/6)`.
Changing cut shape, cooling order, or the undeformed positive-source
profile cannot repair this particular loss. Partial cooling and
target-specific compensation are not excluded.

## 4. Failure record

The following attempts did not close the geometric bound:

- Absolute monotone decay of the plus magnetization does not compare it
  with the bulk standard deviation. It gives no telescope for S4-1.
- An annular nonconnection contraction combined with the one-arm lower
  bound budgets screening strengths in the wrong direction for S4-1.
- A complete cut with no compensation integrates the exact covariance
  loss to the original plus mean. Averaging that identity reproduces the
  unknown quantity rather than bounding it.
- A bound on the number of individually strong pins does not bound the
  sum of many small pin increments. BR25 is a quadratic budget.
- Concentration of `W_R` about its mean does not bound that mean. A large
  `u_R` is compatible with a sharply concentrated boundary load.
- A homogeneous pressure limit at fixed field cannot be exchanged with
  a box of pressure size while the field vanishes. That exchange would
  require the finite-size information being sought.
- The two-ghost FK partition ratio retains a product over free clusters.
  Removing that product drops a real linear source term; symmetrizing
  the two source signs instead cancels the boundary mean being bounded.
  Neither operation pays the averaged load. The exact identity and its
  scope are recorded with the mixed-response exploration.
- The new annular covariance density does not bound `u_R`. Gaussianization
  remains compatible with it only by making the boundary load grow; the
  quantitative mixed-cumulant estimate records that cost, not its exclusion.

These failures do not refute the original Ising proposition or the
averaged criterion. They locate the missing input in a coupled
boundary-versus-bulk estimate with actual annular geometry.

## 5. Source and adoption

The baseline session-2 manuscripts used at their stated scopes are
[source-growth](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md),
[scalar-boundary-entropy](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/scalar-boundary-entropy.md),
[pressure-record-selection](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-record-selection.md),
[magnetic-scale](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/magnetic-scale.md),
and [boundary-load](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/boundary-load.md).
The new concentration, Fisher and source-profile proofs require no
frozen signed-Loewner assertion. The optional contact conclusion retains
the frozen covariance input explicitly; it is not included in the
unconditional boundary estimates.

The present batch additionally adopts session 3's
[field-interface](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md),
FI2--FI9, for variance-normalized compactness and moment convergence,
and its
[source-separation](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/source-separation.md),
SS18, for the optional separated-current conversion. Neither supplies a
positive Binder floor on its own. The new boundary and annular estimates
do not assume those units' unpaid positive-time current estimates.

The concurrent session-6
[susceptibility-escape](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/susceptibility-escape.md)
and
[pressure-boundary-scaling](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/pressure-boundary-scaling.md)
were read in full for overlap. They already establish qualitative spatial
response escape, a retained-spin finite-window pressure obstruction, and
a Gaussian-reference boundary window. The addition in PB is its finite
Binder-controlled estimate and the resulting charge, radius, scalar-law
overlap and actual free-box pressure rates. No extra conditional
susceptibility floor or regular-variation premise is adopted.

Primary sources opened at the necessary scope:

- Ding--Song--Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
  Corollary 1.3/(1.4), for arbitrary-real-field entrywise covariance.
- Duminil-Copin--Tassion,
  [arXiv:1502.03050v3](https://arxiv.org/html/1502.03050v3),
  Proposition 2.3 and Section 2.6, for the critical magnetic lower bound.
- Duminil-Copin--Panis,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
  Theorem 1.3/(1.13), infrared estimate (1.6), and the stated MMS
  comparison. The critical sharp length is infinite. These are the
  explicit inputs behind the adopted BL2 lower variance estimate;
  existence of a critical exponent is not assumed.
- Van Engelenburg--Garban--Panis--Severo,
  [arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2),
  Lemma 2.10 for the finite boundary comparison, Theorem 1.1/Section 3.1
  for the dimension-three-valid one-arm lower bound, and Section 3.2.2
  as the motivation for thermal compensation. Its high-dimensional
  magnetic upper bounds are not imported into dimension three.
- Newman, *Inequalities for Ising Models and Field Theories which Obey
  the Lee--Yang Theorem*, CMP 41 (1975), Theorem 1, Proposition 2 and
  Theorem 4/(2.5): nonnegative weighted sources and the global quartic
  lower bound, not a truncated expansion with an unpaid remainder.
- Froehlich--Rodriguez,
  [arXiv:1205.6643](https://arxiv.org/pdf/1205.6643), Theorem 1/(2.4),
  and Ruelle, *Characterization of Lee--Yang polynomials*, Annals 171
  (2010): full multivariate zero-freeness used in the one-spin disk-root
  argument. The source response result is derived in the new note.
- Luger--Nedic,
  [arXiv:1705.10562](https://arxiv.org/pdf/1705.10562), Theorem 2.2,
  Proposition 2.3 and the one-variable inversion formula: the positive
  analytic-function representation used in that derivation.

## 6. Continuation and publication

The next batch should prioritize the actual upper boundary estimate in
S4-1 or a genuinely uniform finite-size pressure-capture estimate on the
same pressure records. PB37 shows precisely what a free-box estimate
would need to pay: a bounded physical enlargement capturing a fixed
pressure fraction forces a positive pressure variance and Binder floor.
An effective action retaining a strong critical exterior reference is
not automatically the free-box pressure in PB37.

For the direct response route, the global positive-source response bound
and the positive-density exterior covariance premise are now paid. What
remains is to bound the ordinary boundary cap on enough of those scales,
or directly prove a surviving mixed fourth deficit. Partial thermal
deformation retaining the energy-spin cumulant cancellation is still a
possible mechanism. No further diagnostic smoothing or independent
annulus multiplication is needed for the present reduction.

Only this unit's work and status files are part of the publication.
Root instructions, input, other research units and frozen navigation
remain unchanged. Concurrent unit publications through main
`27f53a44528fa7f1f8a1b84f47a8d1e35bcf6bca` were observed and preserved.
Publication uses the current main tree and an expected-head update,
preserving any later concurrent work as well. The four current proof
notes and this status form one natural batch after `1eb4860`.

The complete original task is still the fixed-model joint proposition
in input/problem.md. The mathematical limit reached here is the unpaid
boundary upper bound or finite-size localization input. The new results
make their coupling to bulk non-Gaussian response quantitative; they do
not remove that remaining input.
