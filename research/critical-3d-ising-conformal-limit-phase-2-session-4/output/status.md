# Research status — Phase 2, session 4

Updated: 2026-10-28 (America/Los_Angeles). Task: exploration.
Direction: magnetic pressure, finite scale, and ordinary FK boundary screening.
Research baseline: main `9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`.

The complete [ENTRY.md](../ENTRY.md), [problem](../input/problem.md),
input README and direction were read. This unit had no work/output batch
at the baseline. Three research branches developed FK/thermal comparison,
pressure-scale matching, and projected boundary response; the lead added
the wired-mass concentration/detection result and integrated the source
dependencies. This record describes written exploratory derivations,
not independent review, formal verification, or literature novelty.

## 1. Strongest conclusion

**The full Physics Atlas #13 proposition remains open.** This batch proves
several estimates in the specified lattice model and reduces the sufficient
screening input to an averaged cost on a prescribed geometric grid. That
averaged bound itself is not proved. No unconditional nonzero pressure
tangent, fixed pure-power normalization, full-sequence limit, or complete
Möbius covariance is claimed.

Keep the original normalization throughout:

\[
V_R=\operatorname{Var}_{\mu}(S_{B_R}),\qquad
m_R=\mathbb E_{B_{2R},+}S_{B_R},\qquad
u_R=m_R/\sqrt{V_R}.
\]

Here `mu` is the infinite-volume critical free state. The plus measure
is the ordinary box law; there is no extra fixed-plus inner shell.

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

The density result extends an existing mechanism. Session 2's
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

The new FK result gives two exact alternatives to the same missing bound:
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

## 3. Response route and a useful exclusion

Fixed Gaussian smoothing now has a complete quantitative role. The
projected Fisher length with noise `4V_R` has the same boundedness problem
as `u_R`; it introduces no additional path-complexity requirement.
The original `V_R`-noise converse remains unproved. The failure of the
particular Gaussian denominator estimate at that endpoint is not a
counterexample.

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

## 6. Continuation and publication

The next batch should prioritize a bound for S4-1 through actual
FK geometry or a target-specific mixed response that retains the
third-cumulant cancellation. A quantitative improvement of TC10 on the
prescribed pressure/spatial scales would be useful. Repeating scalar
equivalences, proving another smoothing statement, or reproducing the
universal complete-cut algorithm will not pay the remaining estimate.

Only this unit's work and status files are part of the publication.
Root instructions, input, other research units and frozen navigation
remain unchanged. Concurrent direction-6 commit
`609dcd27b09e449c92d9cd2d36d73b4b8522454b` was observed and preserved;
its status was read for orientation. No new direction-6 theorem is
required by this batch. Publication uses the current main tree and an
expected-head update, preserving any later concurrent work as well.

The complete original task is still the fixed-model joint proposition
in input/problem.md. The mathematical limit reached here is the unpaid
coupled boundary/bulk estimate, not an absent record-selection argument
or a missing diagnostic concentration estimate.
