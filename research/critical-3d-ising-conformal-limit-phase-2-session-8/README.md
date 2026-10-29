# Direction 8: observable renormalization and full-law uniqueness

Research unit for the exact critical nearest-neighbor three-dimensional
Ising problem in [input/problem.md](input/problem.md).
The full task and research rules are in [ENTRY.md](ENTRY.md).

## Current state

**The complete target remains open.** The twelfth batch closes the
actual fixed-g quartic local-current and physical/own-sign scalar
gates. Full scaling convergence of the original Ising model, a fixed
pure-power normalization, and conformal covariance remain separate.
All new conclusions are author derivations with explicit inherited
inputs, without independent review or a literature-priority claim.

For every fixed \(g>0\), the corrected quartic splitting coefficient
inequality now holds for **every finite total current**, with arbitrary
cycles and degrees. A continuous auxiliary-height representation and
an odd-monotone Griffiths argument pay the full parity mixture.
The earlier negative partially conditioned example remains valid;
it does not contradict this unconditioned theorem.

The physical \(G(u,v)^2\) term is retained in the averaged covariance.
Published critical bubble growth, weighted regular-shell selection,
and reciprocal-cost weights give complete total-current splitting
\(\chi^2\le C_g/\log\log N\), uniformly for all remote endpoints
beyond N. Stable finite-window additive deconvolution then gives a
**unique one-fixed-source local current IIC**, with local TV error
\(C_{g,F,a}(\log\log N)^{-a}\) for every \(0<a<1/2\).
Two fixed endpoint windows converge to independent copies of this
limit. This does not claim mixing against an arbitrary full exterior
at a sourced endpoint.

Exact finite current insertions give a single endpoint coefficient
for every fixed local odd physical observable with a subquartic
envelope. In particular, with \(s_x=\operatorname{sign}\phi_x\),
\[
 \ell_s=E_{\mathsf P^{0\infty}}
           \frac{M_{d_0}}{M_{d_0+1}}>0,\qquad c_g=\ell_s^{-1},
 \qquad
 \|\Phi_R^\phi-c_g\Phi_R^s\|_{L^p(\mu;\mathscr H_{-6})}\to0
 \quad(1\le p<\infty).
\]
Both fields use the same actual physical variance normalization.
The scalar is fixed for the model and the comparison holds through
all real radii, for every fixed \(g>0\). It identifies the field with
its **own** sign field; it does not identify different critical priors.
At the large-g scope of the earlier complete-mark construction,
its exact scalar zero atom therefore vanishes and its empirical
mean tends to \(c_g\). A weak limiting excess atom and cluster-walk
ergodicity remain distinct questions.

A finite current shift also improves complete local physical response
from inverse-logarithmic convergence to \(N^{-\eta}\), every
\(\eta<1/3\), for all remote even source packets and all local tests
with a fixed subquartic envelope. This pays local defects, weighted
density derivatives, and compact physical point pins. The ordinary
current specialization covers the **original nearest-neighbor Ising
model directly**. Fixed local defects preserve its complete
variance-normalized field law in every fixed Wasserstein order on
\(\mathscr H_{-7}\), with local/field asymptotic independence and
complete finite magnetic-source comparisons. The same statements
hold for each actual quartic physical model.

The new odd-probe exterior bridge and positive endpoint-migration
identities retain their exact changed radial kernels and endpoint
biases. The latter bias has a strictly positive microscopic TV floor
even though macroscopic scalar matching holds. Earlier uniform
resolvent projection, hardening transport, complete contact actions,
mixed affine magnetic correction, and score-noise conclusions remain
available. Read [output/status.md](output/status.md) for the proof chain,
the precise model boundaries, and the remaining actual-model gates.

## Twelfth-batch proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Unrestricted quartic association](work/quartic-parity-covariance.md) | Positive height/color lift; odd-monotone Griffiths inequality; coefficient association for all finite currents and disjoint mark sets | Every fixed g>0; arbitrary cycle structure and degree; partial parity conditioning remains distinct |
| [Weighted splitting concentration](work/quartic-splitting-concentration.md) | Reciprocal-cost regular shells; complete-law chi-square bound \(C_g/\log\log N\); explicit finite source support | Actual total-current density Y; keeps the physical bubble term and all endpoint directions |
| [Current limits and scalar matching](work/quartic-current-limit-identification.md) | Stable additive deconvolution; unique local IIC; two-window product; complete odd endpoint coefficients; fixed physical/own-sign whole-field scalar | Every fixed g>0; finite endpoint windows; no comparison of different critical priors or different scales |
| [Complete local physical response](work/pinned-current-physical-response.md) | Exact finite current shifts; subquartic weighted variation at every power below 1/3; local packets, defects, derivatives and point pins | Fixed windows and source count; direct original-Ising specialization included |
| [Local defects and complete fields](work/local-defect-field-decoupling.md) | Mixed-moment decoupling, entire finite sources, full-field Wasserstein stability and local/field independence | Original NN Ising and each actual quartic physical law; fixed local defect families |
| [Odd probes and exterior records](work/odd-source-exterior-comparison.md) | Bounded endpoint tilts; all-g physical/sign comparison; complete exterior transfer, even-packet removal and local averaging | Source-free observation regions; exact source radial kernels retained |
| [Pinned-source transport](work/quartic-pinned-exterior.md) | Positive source migration; rooted reversibility; tail restriction for zero energy; nonvanishing microscopic endpoint bias | Unique limit selected by QC/CI; no tail-triviality or full-exterior endpoint-mixing theorem |

The earlier batch tables below record what each note established at
publication. Their former open IIC, unconditioned-association, and
scalar gates are superseded by the twelfth-batch results above; the
original work notes are preserved unchanged.

## Eleventh-batch proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Unrestricted remote sources](work/unrestricted-source-decoupling.md) | Absolute-gradient cancellation; all-direction, all-aspect-ratio local current/amplitude/FK convergence and whole-source-cluster avoidance | Both endpoints must recede; fixed windows; no local-IIC theorem |
| [Complete local physical response](work/local-physical-response.md) | All local monomials, entire magnetic sources, signed local variation convergence, and complete bounded local defects | Power rates for fixed monomials/sources; inverse-logarithmic rates for all bounded physical tests |
| [Multisource and exterior comparison](work/quartic-multisource-comparison.md) | Fixed even source packets, complete exterior factorization in source-free bulk, remote even augmentation, and local-compensator averaging | Exact source multiplicities; global connectivity weights remain outside the local averaging theorem |
| [Cluster-mark spectral constraints](work/cluster-mark-spectral-constraints.md) | Exact scalar zero atom, whole-path walk comparison, Ward/corrector certificate, and excess-atom identity | Fixed sufficiently large g; scalar concentration, amplitude convergence, and spectral decay remain open |
| [Quartic parity mixtures](work/quartic-parity-mixture.md) | Even-tree complement and parallel-path inequalities; exact marginal-FKG and partial-reveal obstructions | Finite-current coefficient statements; no general signed-error or critical frequency bound |

## Tenth-batch proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Complete mark smoothing](work/conditional-amplitude-mark-matching.md) | Configuration-uniform cluster-walk replacement; empirical reversible/unimodular limits; actual Ward constraints; exact invariant-mean criterion | \(t=o(R^2)\); no common mark mean or cluster relaxation theorem |
| [Cyclic quartic association](work/quartic-cycle-association.md) | Arbitrary-graph association within parity sectors, odd-cycle cactus inequality, and exact theta defect | The unfavorable parity-mixture covariance remains; no critical frequency estimate for support classes |
| [Local current/source-cluster comparison](work/quartic-source-cluster-intrusion.md) | Finite-coupling PGF comparison, quantitative local TV, exact amplitude/FK lift, and whole-cluster intrusion/record decoupling | Explicit response budget; arbitrary remote endpoints on the MMS cone; no local-IIC uniqueness |
| [Annular sources and local defects](work/annular-source-decoupling.md) | All-direction annular decay, growing radius disparity, and entire finite local quadratic-source comparison | Fixed observation windows; comparable-radii rate \(\eta<1/3\); no arbitrary exterior-current mixing |

## Ninth-batch proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Complete mean color projection](work/full-mean-color-projection.md) | Exact orthogonal noise budget; all-order first-color representatives; full-field and bounded-source comparison without a logarithmic loss | Deterministic test weights; the complete amplitude-mark determinant still needs scalar matching |
| [Quartic splitting covariance](work/quartic-splitting-covariance.md) | Positive replica covariance, unit-bridge factorization, bridge-chain contraction, and forest association | Finite-volume identities; critical double connections or bridge scarcity remain uncontrolled |
| [Compressed quartic exploration](work/quartic-exploration-compression.md) | Parity-history degree tails, averaged arm cost, exact suppressed FK-cluster complement, and uniform local-current recovery | Full source-cluster avoidance is required; endpoint-uniform intrusion is not paid |
| [Mixed affine score crossover](work/affine-score-magnetic-crossover.md) | Exact finite affine action, variance-selected magnetic crossover, complete physical/sign experiments, mixed cumulants, and a compensating counterterm | Actual fixed-g law; no magnetic uniqueness, non-Gaussianity, or general even-response theorem |

## Eighth-batch proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Common quartic splitting variables](work/augmented-quartic-splitting.md) | Mean-proportional moments, globally uniform degree bounds, total-current density formula, and an exact two-mark obstruction | No spatial covariance decay or local-IIC uniqueness |
| [Quartic path-bias control](work/quartic-path-bias-control.md) | Admissible count exploration, explicit finite-defect arm cost, and remote histories forcing an untouched branch | Rules out history-uniform domination; averaged or less revealing explorations remain possible |
| [Six-neighbor color correction](work/six-neighbor-projection.md) | Annealed distinct-cluster product bound and a quantitatively vanishing higher-color correction on the actual sign space | Finite-record baseline; FC now retains all hardening orders |
| [Moderate quartic score transport](work/moderate-quartic-score-transport.md) | Exact translation, two-sided quadratic Laplace control, complete source transport despite microscopic separation, and an \(O(a^2)\) noise remainder | Actual fixed-g contact sector; the boundary even field and magnetic scalar projection are explicit |

## Seventh-batch proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Uniform resolvent projection](work/uniform-resolvent-projection.md) | Compact-family critical continuity, uniform current IIC/mixing, continuous coefficients, and full physical/sign/label projection | Own-model variance; arbitrary parameter paths; no comparison of different critical priors |
| [Actual quartic currents](work/quartic-current-projection.md) | Local compactness and subsequential IIC, positive endpoint marks, sourceless cluster control, and exact splitting/path-bias obstructions | Full local-IIC uniqueness and separated-end mixing remain open |
| [Static nullity and Poisson cost](work/block-projection-closure.md) | Actual-sign \(R^{4/3}\) susceptibility bound and a null gradient with divergent specific Poisson energy | Obstruction to uniformly cheap exact correctors; no obstruction proved for the scalar nonlinear mean remainder |
| [Continuous score and cubic sources](work/continuous-score-source-flow.md) | Entire score integrability, complete cubic-source experiments, fixed-g white noise with positive intensity, and paid physical-sign faces | A contact sector of the actual quartic law; no magnetic Gaussianity or full infrared uniqueness |

## Sixth-batch proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Fixed-strength proxy odd projection](work/soft-odd-projection.md) | Paid long-range current mixing; projection of quasilocal odd labels and the proxy's actual physical sitewise signs; bounded direct quartic endpoint mark and explicit clone-bound obstruction | Fixed resolvent model; the required quartic tangled-current mixing remains open |
| [Nonlinear block contacts](work/block-contact-source-flow.md) | Block-volume whole-source bounds, growing finite-halo predictors, and actual fixed-g scalar-certificate/source consequences | Complete exterior dependence retained; no block gap; actual certificate convergence still required |
| [Odd projection under changing laws](work/changing-law-odd-projection.md) | Uniform compact-family projection under actual non-FKG/nonstationary laws; entire sources; scalar projection of the complete scaled hardening remainder | Original-IIC coefficient and magnetic conditional-defect window; no fixed-g universality |
| [Complete even free-state stability](work/even-critical-stability.md) | Infinite-volume thermal comparison with its phase cost, an exact four-spin one-sided example, and a necessary zero-mode condition | Selected free-volume limits; all-phase and arbitrary critical-calibration extensions are not asserted |

## Fifth-batch proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Growing-period transport](work/growing-period-transport.md) | Complete relative action from conditional log odds; exact terminal composition; growing-depth actual retained experiments | Moving hardening trajectory; period-dependent constants; actual own-sign sources |
| [Heatbath observable quotient](work/heatbath-observable-quotient.md) | Nonlinear contact-source equivalence, growing local odd representatives, and total-time dynamical source bounds | Linear quotient, not an algebra ideal; temporal smoothing does not give spatial O1 |
| [Actual hardening information and source costs](work/calibrated-source-response.md) | Optimal conditional product KL \(\Theta(|W|/g^2)\), physical Fisher residual, and all-real-source error \(O(g^{-1}\|h_I\|_2^2)\) | Exact same retained prior and exact one-site means for the upper bounds |
| [Magnetic defect window](work/magnetic-defect-window.md) | Sharp uniform full-field modulus, competing-law Gaussian envelopes, moment/source transfer, and retained-law lift | All-record conditional error around the original critical pair reference; threshold stated through M |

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
25ae21286e9a5065ea943f6226ae63ccbe300daf and is committed at
[339bf7d](https://github.com/ACACIA0047/ising-model-cache/commit/339bf7da1f8b61daac12acbd0fdc34834f2660bb).
The fifth started at
1f531937af2adc23b6327716f3c21a77b242da7f and is committed at
[3834f4e](https://github.com/ACACIA0047/ising-model-cache/commit/3834f4e5dcebec5918a7cbb658a7b5bc925a9268).
The sixth started at
c2dee357a8aec69ab20467a588e44bd14622b964 and is committed at
[2b4400e](https://github.com/ACACIA0047/ising-model-cache/commit/2b4400ed76ca5dc281ce0b6d05c7d4be92691549).
The seventh started at
2b4400ed76ca5dc281ce0b6d05c7d4be92691549 and is committed at
[50b67e3](https://github.com/ACACIA0047/ising-model-cache/commit/50b67e305585cae5550b7b66f0e0ae0fdc65c13c).
The eighth started at
d544628bd040d602f735c20fbd9ace3ccf9d4d3a and is committed at
[ee7b125](https://github.com/ACACIA0047/ising-model-cache/commit/ee7b1254488cc5b0127ad6350232ca9352404b52).
The ninth started at
534333a2609094e7afb9df3a50a9d7817a4a6dd9 and is committed at
[632e6fe](https://github.com/ACACIA0047/ising-model-cache/commit/632e6fe8f9c0d4ae3abbbc6af4b4994145f82820).
The tenth started at
cda7b232ea2e2dd6aaf430f2127e4e5f292209d8 and is committed at
[581647a](https://github.com/ACACIA0047/ising-model-cache/commit/581647a3f1438600ed03cb349662f6169a96bf9d).
The eleventh started at
89a25c04e947ccdd0e4eee49ca8d233b15c1842e and is committed at
[5246e07](https://github.com/ACACIA0047/ising-model-cache/commit/5246e077dba8354740739c7d0d27eec7e71ed3ac).
The twelfth started at
b9a2b376ce246b89cb4991a86884643f8e1ee4e7.
Each proof note records its date and timezone.

The complete unit entry was read at the start of each batch.
Other units and shared navigation are read-only. Adopted conclusions
retain their original assumptions and exploratory status. In particular
session 7's hardening bridge, residual/Walsh identities, and structural
clustering of existing limits, and session 2's hidden mass and earlier
unperturbed growing-period diagonal, are credited.

The projections on boundary-source coefficients remain distinct from
the critical projections required by O1. The original fixed-local
and compact quasilocal odd projection is now an adopted theorem;
SO extends it to the resolvent law and UP makes that extension
uniform over its compact parameter interval. CP pays a shrinking
change of actual law. QPC/QC/CI now construct the actual fixed-g
quartic local endpoint coefficients and physical/own-sign scalar.
A compact invariant family of growing observables under rescaling
still requires separate uniform estimates.

An extensive microscopic Fisher norm can coexist with negligible
physical-source response; CR proves this for the complete actual
hardening family. Conversely, evenness and a small interaction
norm do not remove the actual thermal zero mode; EC pays it and
gives a necessity example.

On resumption, reread ENTRY.md in full, then the current status.
Continue from QPC1--QPC41, QC1--QC35, CI1--CI32,
PR1--PR27, LD1--LD24, OS1--OS32, and PE1--PE35.
UD2--UD22, LP5--LP27, QMC14--QMC38, SC12--SC49, and
QPM9--QPM31 remain dependencies with their historical scopes.
Unit 6 GS39--GS46 is newly adopted for the one-source/whole-field
bridge, and unit 7 BD38--BD47 for the complete degree-square
representative. CM, QCA, QSI, AS, FC, QSC, QEC, AF, AQS, PB, SN,
and MS remain paid dependencies, as does unit 7 CC20--CC44.
QCP, PC, UP13--UP40, and CS15--CS37 remain paid dependencies.
SO, BC11--BC30, CP20--CP36, EC9--EC26, and the earlier GP/HO/CR/MD and
QF/TE/RA/RT conclusions remain active dependencies. NF32 remains
paid in the explicit hardening band, and GP supplies the admitted
growing-depth retained comparison.

The next work is quantitative uniformity for evolving physical
observables and critical laws, the thermally projected retained
response, strong-law evolution under spatial rescaling, and a
same-model scale-Cauchy estimate. The fixed-g unconditioned coefficient,
total-current concentration, local-IIC, and fixed scalar gates are
completed dependencies. A globally weighted raw-pair variable is not
identified with its total-current conditional expectation, and SC's
vanishing exact scalar atom is distinct from positive spectral mass
that accumulates near zero. Any finite contact-action quotient must
retain AF's mixed magnetic counterterm. Keep the exact retained
\(Q_R\) response, nonlinear observable, normalization ratio, and
state selection explicit.
The conditional-noise budget, compressed residual laws, finite local
current comparison, uniform proxy theorem, and fixed-g score-noise
theorem are completed dependencies.
Do not repeat completed source-jet composition, anchor-flow,
trace, conditional-noise, or generic observation calculations
without a new mathematical reason.
