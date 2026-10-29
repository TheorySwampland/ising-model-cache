# Direction 8: observable renormalization and full-law uniqueness

Research unit for the exact critical nearest-neighbor three-dimensional
Ising problem in [input/problem.md](input/problem.md).
The full task and research rules are in [ENTRY.md](ENTRY.md).

## Current state

**The complete target remains open.** Four exploration batches now
include a quantitative coupling of the actual critical Ising, physical
quartic, and quartic own-sign fields, with fixed-space error
\(O((a^2g)^{-1/6})\) at pressure or original-variance normalization.
This strengthens the interface to session 7's existing homogeneous
hardening window; the bridge and its boundary/FK inputs are credited.

The fourth batch pays the previously isolated true retained-law source
difference whenever \(a^2g\to\infty\), and compares entire bounded
source experiments in both directions. It also gives a complete
retained-action expansion with an \(O(g^{-2})\) local-norm remainder,
plus a finite nonlinear neighborhood for an actual second conditional
blocking step. Period-uniform strong-law evolution, thermal calibration,
and the strict contraction O1 remain missing.

Read [output/status.md](output/status.md) for the strongest conclusions,
their assumptions, and the next actual-model estimate. All new proofs
are exploratory and have not received independent review.

## Fourth-batch proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Quantitative full-law coupling](work/quantitative-full-law-coupling.md) | Source-independent coupling of actual physical/sign/Ising fields in a fixed Hilbert space at rate \(C d_a(a^2g)^{-1/6}\); moment and fixed-power consequences | Adopts session 7's actual homogeneous bridge; no comparison of different Ising meshes |
| [True-law source experiments](work/true-law-source-experiments.md) | Uniform log-MGF/TV comparison, transported symmetric KL, actual tilted-field \(W_1\), and a bound for the true NF32 retained bracket | Pressure-normalized bounded source balls; \(a^2g\to\infty\); Bayes kernels retain the full priors |
| [Complete retained action](work/complete-retained-action.md) | Convergent complete parity map with quadratic remainder; explicit thermal/\(Q_R\) hardening expansion with \(O(g^{-2})\) remainder | Local interaction norm, not a critical response norm or a thermal projection |
| [Robust terminal kernels](work/robust-terminal-kernels.md) | All-record complete multispin neighborhoods, finite source transport, and exact lifting of the generated action into a second step | Fixed terminal period; HF13 dependencies and nonuniform constants remain explicit |

## Third-batch proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Finite nonlinear conditional neighborhood](work/compensated-thermal-score.md) | Complete small interactions give all-record hidden mixing, a small odd quasilocal mean change, and a source-square remainder; the exact hardening sign action enters this class | One original checkerboard elimination; no iterative strong-action closure |
| [Nonlinear full-field comparison](work/nonlinear-fiber-comparison.md) | Actual-law odd-observable control, two-way source-experiment bounds, fixed-space field coupling, and an improved averaged mesh cost | Same retained marginal; the true hardening retained-law difference remains explicit |
| [Surface-fiber source transport](work/surface-source-transport.md) | Finite weak-tail comparison with a source-gradient gain and exact moment neutrality; a concrete untuned phase obstruction | Shared strong core and fibers; no comparison of different critical retained laws |
| [Sparse positional reveals](work/observable-channel-flow.md) | Subarea capped records reconstruct bounded source experiments; exact two-law near-isometry and critical Fisher obstructions | Bayes decoder depends on the original prior; no random-pinned mass or O1 closure |

## Second-batch proof notes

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
b5775d1ec486153a2fba37a7ec23cbb7b6e922b5 and is committed at
[59bf22b](https://github.com/ACACIA0047/ising-model-cache/commit/59bf22b6ffe6094164139cc7beddfd8183d5ab34).
The third started at
b83eb6c751a756325e393432cc83e0efe33dc5e1 and is committed at
[f6a4090](https://github.com/ACACIA0047/ising-model-cache/commit/f6a4090f4d374749c4c7fc8757a9da56e3d029e4).
The fourth started at
25ae21286e9a5065ea943f6226ae63ccbe300daf.
Dates use 2026-10-28 (America/Los_Angeles).

The complete unit entry was read at the start of each batch.
Other units and shared navigation are read-only. Their adopted
conclusions retain the assumptions and exploratory status of the
source manuscripts. In particular, the geometric patch construction
and prior conditional-noise/source-reconstruction arguments are
credited, not counted again as new results.

The projections on boundary-source coefficients are not the critical
projections on density perturbations required by O1. The retained
action and source densities are not identified with a finite critical
basis merely because they are local and have a specified parity.
Smallness of the conditional perturbation or of a distant tail does
not control the true retained marginal.

On resumption, reread ENTRY.md in full, then the current status.
NF32 is now paid within the explicit hardening band by TE18--TE19.
Read QF22--QF36, TE12/TE18--TE20, RA16/RA21--RA23, and the
terminal contraction/lift in RT. The next task is a growing-period
strong-law estimate and a comparison of successive physical Ising
scales. The retained \(Q_R\) and the even action/odd observable pair
remain explicit objects whose critical calibration is unknown.
Do not repeat completed source-jet composition, trace bounds,
generic entropy examples, conditional-noise calculations, or
observation catalogues without a new mathematical reason.
