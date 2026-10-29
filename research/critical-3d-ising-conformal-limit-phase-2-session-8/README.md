# Direction 8: observable renormalization and full-law uniqueness

Research unit for the exact critical nearest-neighbor three-dimensional
Ising problem in [input/problem.md](input/problem.md).
The full task and research rules are in [ENTRY.md](ENTRY.md).

## Current state

**The complete target remains open.** The first exploration batch derives
local and averaged ways to reuse boundary-response coordinates, and
identifies an exact obstruction to obtaining strict contraction from
source-preserving elimination alone. These are written exploratory
proofs, not independently reviewed results or a claim of literature
novelty.

Read [output/status.md](output/status.md) for the strongest conclusions,
their quantifiers, and the next actual-model estimate.

## Proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Infrared average coordinates](work/infrared-average-coordinates.md) | Credits the existing geometric chart, gives an alternative Fourier proof, and derives full-law entropy-ball stability and weak-source compression | Actual zero-field critical free state; averaged response; outer normalization \(m\) |
| [Actual-record transport](work/record-transport.md) | \(H_m/m\) changes by at most \(C N\log m/\sqrt m\) under changes on \(N\) boundary sites; local bond derivatives and arbitrary small-support weights | Uniform real backgrounds; local changes; no global thermal closure |
| [Common coordinates under changes of law](work/adaptive-mode-budget.md) | One reference projection works under a full-law \(L^2\) likelihood budget; a nonlinear relative-entropy cost for weak conditional source compression | Both records and conditional laws may change; information budget explicit |
| [Entropy-ball record transport](work/entropy-mode-transport.md) | One projection works for every record law in a prescribed entropy ball; exact Bernoulli entropy modulus; linear density-score response | Conditional kernel at a given record held fixed |
| [Observable quotient and elimination](work/observable-quotient.md) | Exact cross-law isometry, fiber-score correction, quotient descent criterion, and finite-rank obstruction to a naive O1 | Same physical source family; genuine source-changing rescaling is a separate question |

## Source and completion discipline

This batch started from cache main
9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5 on 2026-10-28
(America/Los_Angeles). The complete unit entry and fixed problem were
read. Existing work in other units and the Phase 1 navigation was used
read-only. The adopted boundary spectral and source-composition inputs
retain the scopes and exploratory status stated in those manuscripts.
Primary correlation and infrared inputs are identified in the notes.

Publication synchronization also read the newer session-2 boundary-mode
and exceptional-response work. The geometric patch bound, its control of
total covariance, multiresolution source charts, and bounded-source-tilt
extensions were already present there. They are credited as prior input,
not claimed as new results of this unit. The final handoff also records
the concurrent session-6 and session-7 progress preserved on main.

The projections on boundary-source coefficient vectors in these notes
are not the critical projections on density perturbations required in
O1. No identification of those two spaces is assumed.

On resumption, reread ENTRY.md in full, then the current status. Do not
repeat the fixed-record cubic trace calculation, exact source-jet
composition, or the information-class sharpness examples without a new
specific reason. The outstanding step is a genuine rescaled estimate
for the retained-law/predictor sector on a closed physical tangent class.
