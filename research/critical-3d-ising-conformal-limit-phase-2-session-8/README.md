# Direction 8: observable renormalization and full-law uniqueness

Research unit for the exact critical nearest-neighbor three-dimensional
Ising problem in [input/problem.md](input/problem.md).
The full task and research rules are in [ENTRY.md](ENTRY.md).

## Current state

**The complete target remains open.** Two exploration batches now provide
local and averaged response-coordinate transport, exact observable
quotient obstructions, and actual extensive-score transformations with
explicit source errors. The second batch identifies the retained even
action score and odd source density that remain to be controlled.

A separate comparison changes an extensive number of microscopic
interactions while preserving the smooth-source experiment, and a
sharp scalar-anchor window shows when sampling introduces a real
variance defect. Neither result supplies contraction of the retained
critical law.

Read [output/status.md](output/status.md) for the strongest conclusions,
their assumptions, and the next actual-model estimate. All new proofs
are exploratory and have not received independent review.

## Latest proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Physical score transport](work/physical-score-transport.md) | Explicit checkerboard tangent of the leading hardening action; source-local control of its extensive changing-kernel contribution | Linearized at the original pair law; the explicit retained even score remains |
| [Rescaled source flow](work/rescaled-source-flow.md) | An extensive local score produces an odd quasilocal source density plus a source-square remainder; the actual mesh change is paid | Adopts fixed-period hidden mass with its stated dependencies; constants depend on the period |
| [Local information flow](work/local-information-flow.md) | Different zero-source laws have equivalent smooth-source experiments and a coupled field bound despite microscopic KL of order volume | Same true separator law and exact conditional means; no comparison of different retained laws |
| [Anchor noise threshold](work/anchor-noise-threshold.md) | Necessary and sufficient scalar-source window, a positive marginal variance defect at its boundary, and growing-period conditional Gaussian noise | Exact cell-integrated anchors; centered cells for the variance separation; no critical exponent assumed |

## First-batch proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Infrared average coordinates](work/infrared-average-coordinates.md) | Credits the existing geometric chart, gives an alternative Fourier proof, and derives full-law entropy-ball stability and weak-source compression | Actual zero-field critical free state; averaged response; outer normalization \(m\) |
| [Actual-record transport](work/record-transport.md) | \(H_m/m\) changes by at most \(C N\log m/\sqrt m\) under changes on \(N\) boundary sites; local bond derivatives and arbitrary small-support weights | Uniform real backgrounds; local changes; no global thermal closure |
| [Common coordinates under changes of law](work/adaptive-mode-budget.md) | One reference projection works under a full-law \(L^2\) likelihood budget; nonlinear relative-entropy cost for weak conditional source compression | Both records and conditional laws may change; information budget explicit |
| [Entropy-ball record transport](work/entropy-mode-transport.md) | One projection works for every record law in a prescribed entropy ball; exact Bernoulli entropy modulus; linear density-score response | Conditional kernel at a given record held fixed |
| [Observable quotient and elimination](work/observable-quotient.md) | Exact cross-law isometry, fiber-score correction, quotient descent criterion, and finite-rank obstruction to a naive O1 | Same physical source family; genuine source-changing rescaling is a separate question |

## Provenance and continuation

The first batch started at main
9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5 and is committed at
[05897c0](https://github.com/ACACIA0047/ising-model-cache/commit/05897c0494ea356df13b8359859bce37649d4ac5).
The second started at
b5775d1ec486153a2fba37a7ec23cbb7b6e922b5.
Dates use 2026-10-28 (America/Los_Angeles).

The complete unit entry was read at the start of each batch.
Other units and shared navigation are read-only. Their adopted
conclusions retain the assumptions and exploratory status of the
source manuscripts. In particular, the geometric patch construction
and prior conditional-noise/source-reconstruction arguments are
credited, not counted again as new results.

The projections on boundary-source coefficients are not the critical
projections on density perturbations required by O1. The new retained
action and source densities are not identified with a finite critical
basis merely because they are local and have a specified parity.

On resumption, reread ENTRY.md in full, then the current status.
The next concrete objects are the retained \(Q_R\) in PS23 and the
even action/odd observable pair in RS21. A summable comparison of
their true rescaled laws is still missing. Do not repeat the
completed source-jet composition, fixed-record cubic trace bound,
generic entropy examples, or noise calculation without a new reason.
