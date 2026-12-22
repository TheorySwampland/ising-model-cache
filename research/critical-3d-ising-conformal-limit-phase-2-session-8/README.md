# Direction 8: observable renormalization and full-law uniqueness

Research unit for the exact critical nearest-neighbor three-dimensional
Ising problem in [input/problem.md](input/problem.md).
The full task and research rules are in [ENTRY.md](ENTRY.md).

## Current state

**The complete target remains open.** The nineteenth batch extends
spatial conditional stability to a complete small multispin
interaction, reconstructs complete non-Gaussian latent actions,
proves an extensive convex-conditioning obstruction for the
specified checkerboard lift, and resolves fixed atomic clipping
thresholds for explicit sparse critical-Ising kernels.

These are forward author derivations with explicit inherited
inputs, without independent certification or a literature-priority
claim. Sparse-terminal applications retain RT/HF's exploratory
all-field/further-pin covariance and locality premises. The
checkerboard conditioning obstruction and the original-Ising
clipping results do not use that hidden-mass premise.

CSA strengthens the signed-pair resolvent to a simultaneous
coordinate coupling. It then admits every term of a multispin
family in the weighted norm
\[
 \|\Phi\|_{\lambda,\sharp}
  =\sup_x\sum_{S\ni x}|S|e^{\lambda\operatorname{diam}_1S}
                                  \|\Phi_S\|_\infty .
\]
Under its explicit smallness budget, overlapping-block coupling
pays hidden uniqueness, full pin response, retained log-odds
locality and local comparison of complete actions. The resulting
all-field covariance costs at most three times the signed-pair
bound, with no block-volume loss. Growing geometric schedules
allow multispin actions whose total oscillation diverges.
Membership of the actual generated critical remainder in this
class has not been established.

For a strongly convex latent action, CLA uses one fixed
self-consistent linear reference and scales its centered latent
coupling. With operator budget \(q\le q_0<1\) and trace \(\delta\),
k exact sweeps and N integration points give
\[
 e_k=\frac{\delta q^k}{2(1-q_0)},\qquad
 \alpha_{k,N}\le
 C\delta(\sqrt{e_k}+e_k)+C(\delta+\delta^2)/N.
\]
The complete retained action is approximated uniformly by
\(\alpha_{k,N}\). Keeping that action in the changed retained
prior gives full-law directed entropy at most
\(\alpha_{k,N}^2/2+e_k\) and TV at most
\(\alpha_{k,N}/2+\sqrt{e_k/2}\). Large trace is allowed.
Every polynomial block radius \(R^\theta\), \(0<\theta<1\),
has a finite-sweep polynomial-accuracy schedule; a more costly
schedule pays one surrogate's complete compact source experiments.
This is an exact-expectation construction, without a computational
efficiency claim or control of the original critical retained law.

LCI analyzes the exact Gaussian-smoothed checkerboard-star
representation. On a regular torus with N retained spins,
its isotropically smoothed auxiliary posterior has exactly N
negative Hessian directions at zero. Conditioning on fewer
than N linear features leaves nonconvex conditional fibers on
a positive-probability set of records; conditioning on all N
effective fields is sufficient for convex fibers, but retains
an unresolved extensive critical field law. Arbitrary admissible
diagonal anisotropic smoothing still leaves at least N/6
negative directions. This obstruction is confined to the stated
representation and linear conditioning.

DRA proves the actual endpoint-response density bound
\(\|f_D\|_\infty\le C\sqrt{|D|}\) for a uniform sampled average,
also with a fixed aligned anchor. For every prescribed \(K>1\),
an explicit sparse anchored family has fixed-threshold coefficient
\(1-(1-a)\pi_r\), assigning exactly half the boundary-atom jump.
The anchored field/source theorem uses \(k_R^9=o(T_R)\).
Separately, unanchored sparse kernels with
\(|D|\operatorname{Var}(B_D)\le C\) satisfy fixed sharp-clipping
projection on SOC's larger radius range \(L_R=o(T_R)\);
the explicit family needs only \(k_R^3=o(T_R)\).
Solid cubes still require the stated response-biased
root-cluster/many-large-clusters estimate.

Read [output/status.md](output/status.md) for statements,
assumptions, provenance and the remaining generated-action,
critical-retained-law, calibrated-response and scale-Cauchy gates.

## Nineteenth-batch proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Coupled spatial action stability](work/coupled-spatial-action-stability.md) | Simultaneous signed-pair coupling; complete multispin stability; full pin and retained-response locality; covariance without a block-volume loss | Explicit weighted complete-action norm and inherited base bounds; no membership theorem for the actual generated critical remainder |
| [Convex latent action reconstruction](work/convex-latent-action-reconstruction.md) | Fixed-center non-Gaussian coupling path; complete retained action, full-law directed entropy/TV and complete sources at large trace | Strongly convex latent class; exact base and retained law remain; arbitrary fractional powers and physical quartics are not assumed representable |
| [Latent conditioning index](work/latent-conditioning-index.md) | Exact negative index, sharp isotropic linear-conditioning threshold and anisotropic extensive obstruction | Specified Gaussian-smoothed checkerboard stars; no exclusion of nonlinear conditioning or other representations |
| [Diffuse response anti-concentration](work/diffuse-response-anti-concentration.md) | Endpoint-response density; every fixed atomic threshold above one for sparse anchors; larger unanchored sharp-clipping radius; solid-cube FK criterion | Anchored and unanchored schedules are distinct; solid-cube cluster geometry and full critical limit remain open |

## Eighteenth-batch proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Auxiliary functional inequalities](work/auxiliary-functional-inequalities.md) | Conditional entropy/variance factorization, exact sweep contraction, actual spectral gap and checkerboard entropy tensorization | All-field covariance premise; retained entropy persists; sparse-period tensorization and critical dynamics remain separate |
| [Finite-sweep action reconstruction](work/finite-sweep-action-reconstruction.md) | Trace-scaled remainder moments, full retained action, full-law TV/one-way entropy and complete sources; exact generated-star lift and budget failure | Large trace allowed; exact linear base kernels and retained law remain; no efficiency, critical calibration or general multispin closure |
| [Quadratic spatial locality](work/quadratic-spatial-locality.md) | Entrywise spatial resolvent, complete pin response, retained quasilocality and mesoscopic halo predictor | Weighted absolute budget; geometric graph condition; no retained contraction |
| [Clipping response boundary layer](work/clipping-response-boundary-layer.md) | Positive FK kink bound, exact centered half jump and fixed-threshold diffuse central-response formula | Centered theorem; fixed standardized scalar needs a remaining central-mass estimate; field path \(n_R^3=o(T_R)\) |

## Seventeenth-batch proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Auxiliary Gaussian actions](work/auxiliary-gaussian-actions.md) | Exact positive quadratic and convex latent-integral action closure under a dimension-independent covariance operator budget | RT/HF premise; full auxiliary and retained integrals; no small-TV tangent approximation when trace is large |
| [Microscopic pair action closure](work/microscopic-pair-action-closure.md) | Signed microscopic pairs, actual thermal perturbations, optimized diagonal completion and signed block quadratic networks | Exact Ising diagonal identity; every positive polynomial block-radius exponent for conditional covariance/source reconstruction; no critical calibration |
| [Thermal block semigroup](work/thermal-block-semigroup.md) | Growing block/time generator quotient with explicit interaction, drift and source-contact costs | Translation-covariant bulk score; actual complete critical law; ordered response; remaining block-dynamical slow sector unpaid |
| [Endpoint response regularity](work/endpoint-response-regularity.md) | Actual-Ising anchored/diffuse response limit and atoms at any prescribed threshold above one | Refutes uniform no-atom/density input over positive kernels; does not refute fixed-clipping projection or the target |

## Sixteenth-batch proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Self-consistent terminal actions](work/self-consistent-terminal-actions.md) | Gradient-independent all-field covariance closure; complete variational action; full tangent-surrogate TV/entropy; active-feature and real-source bounds | Small conditional curvature trace; inherited RT/HF kernels; global changed-law moments and arbitrary nonlinear score sizes are not assumed |
| [Mesoscopic interaction actions](work/mesoscopic-interaction-actions.md) | Growing networks of actual variance-normalized block interactions; \(9/13<\theta<1\) radius schedule; joint physical field/source transport | Original Ising base; increasingly many specified mesoscopic interactions; full record-dependent retained prior; no critical-action identification |
| [Standardized observable completion](work/standardized-observable-completion.md) | Odd \(C^1\) Lipschitz completion; response-weighted martingale domination; averaged sharp clipping and deterministic threshold selections | Radius \(o(\log\log\log R)\); fixed sharp threshold needs response regularity; no majority or polynomial-radius theorem |
| [Thermal response quotient](work/thermal-response-quotient.md) | Uniform interaction norm for a temporal corrector; growing-time removal from complete normalized even response; actual hardening-path application | Frozen actual heatbath; source response quotient; ordered limits; the filtered low-frequency response remains unpaid |

## Fifteenth-batch proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Global growing odd projection](work/global-growing-odd-projection.md) | Positive-cube recovery for physical observations; full-hardness growing windows; quadratic correlation-shift bound and effective quasilocal rates | Same-model normalized units; common influence envelope for the stronger array conclusions |
| [Standardized block response](work/standardized-block-response.md) | Canonical positive endpoint response measure; nonzero erf/clipped coefficients; sparse polynomial insertion and complete standardized-erf field/source projection | Erf radius \(o(\log\log\log R)\); bounded strength; exact evolving coefficient or own variance |
| [Nonlinear macroscopic tilts](work/nonlinear-macroscopic-tilts.md) | Actual changed-kernel covariance stability; complete nonlinear terminal action, density-score response and full/retained entropy budgets | Original Ising; globally controlled macro potentials; inherited fixed-period hidden kernels; extensive critical-action closure still open |

The older tables retain their publication scopes. GOP improves
the generic endpoint radius and localization weights; SBR pays
the stated standardized-strength regime; NMT supplies a controlled
nonlinear change-of-prior class beyond TPI's unperturbed
covariance identity. None identifies distinct critical priors
or supplies same-model scale convergence.

## Fourteenth-batch proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Uniform actual quartic rates](work/uniform-quartic-rates.md) | Common reflected-current/bubble constants; uniform endpoint, field and complete-source rates; quantitative hardening-amplitude comparison | Actual \(g\in[g_0,\infty]\); fixed windows; own-model variance and sign law |
| [Growing current and physical windows](work/growing-window-current-projection.md) | Linear-volume count budget; one final dimension-explicit deconvolution; physical T-join costs; growing bounded-defect field stability | Endpoint radius \(c(\log\log\log N)^{1/6}\); larger source-free radius \(o((\log N)^{1/3})\); bounded total defect |
| [Mesoscopic odd observations](work/mesoscopic-odd-observations.md) | Positive-average Wick majorant and Gaussian rotation; sine/erf whole-field and source comparison at algebraic rates | Weak nonlinear block input; symmetric averaging; no standardized-block or sharp-majority theorem |
| [Terminal predictor influence](work/terminal-predictor-influence.md) | Canonical conditional records escape weighted influence classes; exact full/retained entropy identities; conditional covariance growth | Original Ising prior; inherited fixed-period hidden kernel; failure of a specific closure proposal |

The earlier tables record their publication scopes. UQR supersedes
the thirteenth batch's qualitative-only parameter conclusions;
GWR and MBO pay the stated growing-support regimes. TPI explains
why these results do not automatically close spatial decimation.

## Thirteenth-batch proof notes

| Note | Main contribution | Essential scope |
| --- | --- | --- |
| [Quantitative endpoint mixing](work/quartic-endpoint-mixing.md) | Source-correct two-window comparison; endpoint-product TV and odd-coefficient rates; IIC bulk averaging at every power below one | Fixed finite windows/source count; all endpoint directions; no full sourced-exterior theorem |
| [Actual local odd projection](work/actual-local-odd-projection.md) | Overlapping odd-block Wick bound; uniform subquartic-envelope field projection; tilted-law stability; summable unbounded completion and two counterexamples | Every fixed g>0 and finite moment order; unrestricted real Laplace sources can diverge |
| [Odd source contraction](work/odd-source-contraction.md) | FK-color product-cosh bound; complete tilted-law TV and symmetric entropy; weighted quasilocal arrays and endpoint interpretation | Controlled spin-flip influences; weighted localization budgets; equation prefix OSC |
| [Compact actual quartic projection](work/compact-quartic-projection.md) | Actual critical-curve continuity; finite-cover splitting; continuous local IIC and coefficients; uniform physical/own-sign comparison through Ising hardening | Qualitative parameter uniformity; no cross-prior macroscopic universality or effective uniform rate |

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

The earlier batch tables record what each note established at
publication. Their former open IIC, unconditioned-association and
scalar gates are superseded by the twelfth batch; the thirteenth
adds the quantitative and uniform extensions above. Prior work
notes are preserved, apart from the thirteenth batch's
literal-carriage-return correction in PR18's LaTeX for “even.”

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
[05897c0](https://github.com/TheorySwampland/ising-model-cache/commit/05897c0494ea356df13b8359859bce37649d4ac5).
The second started at
b5775d1ec486153a2fba37a7ec23cbb7b6e922b5 and is committed at
[59bf22b](https://github.com/TheorySwampland/ising-model-cache/commit/59bf22b6ffe6094164139cc7beddfd8183d5ab34).
The third started at
b83eb6c751a756325e393432cc83e0efe33dc5e1 and is committed at
[f6a4090](https://github.com/TheorySwampland/ising-model-cache/commit/f6a4090f4d374749c4c7fc8757a9da56e3d029e4).
The fourth started at
25ae21286e9a5065ea943f6226ae63ccbe300daf and is committed at
[339bf7d](https://github.com/TheorySwampland/ising-model-cache/commit/339bf7da1f8b61daac12acbd0fdc34834f2660bb).
The fifth started at
1f531937af2adc23b6327716f3c21a77b242da7f and is committed at
[3834f4e](https://github.com/TheorySwampland/ising-model-cache/commit/3834f4e5dcebec5918a7cbb658a7b5bc925a9268).
The sixth started at
c2dee357a8aec69ab20467a588e44bd14622b964 and is committed at
[2b4400e](https://github.com/TheorySwampland/ising-model-cache/commit/2b4400ed76ca5dc281ce0b6d05c7d4be92691549).
The seventh started at
2b4400ed76ca5dc281ce0b6d05c7d4be92691549 and is committed at
[50b67e3](https://github.com/TheorySwampland/ising-model-cache/commit/50b67e305585cae5550b7b66f0e0ae0fdc65c13c).
The eighth started at
d544628bd040d602f735c20fbd9ace3ccf9d4d3a and is committed at
[ee7b125](https://github.com/TheorySwampland/ising-model-cache/commit/ee7b1254488cc5b0127ad6350232ca9352404b52).
The ninth started at
534333a2609094e7afb9df3a50a9d7817a4a6dd9 and is committed at
[632e6fe](https://github.com/TheorySwampland/ising-model-cache/commit/632e6fe8f9c0d4ae3abbbc6af4b4994145f82820).
The tenth started at
cda7b232ea2e2dd6aaf430f2127e4e5f292209d8 and is committed at
[581647a](https://github.com/TheorySwampland/ising-model-cache/commit/581647a3f1438600ed03cb349662f6169a96bf9d).
The eleventh started at
89a25c04e947ccdd0e4eee49ca8d233b15c1842e and is committed at
[5246e07](https://github.com/TheorySwampland/ising-model-cache/commit/5246e077dba8354740739c7d0d27eec7e71ed3ac).
The twelfth started at
b9a2b376ce246b89cb4991a86884643f8e1ee4e7 and is committed at
[40a552f](https://github.com/TheorySwampland/ising-model-cache/commit/40a552f42f1e9cab3f39244c310d57bcc18f3796).
The thirteenth started at
40a552f42f1e9cab3f39244c310d57bcc18f3796 and is committed at
[fc79a57](https://github.com/TheorySwampland/ising-model-cache/commit/fc79a57bdfffa2f19744fa361ed6b80da2e63ecf).
The fourteenth started at
2b532354e5aa6f78bc9cc850e06634421e28062e and is committed at
[1b06ccb](https://github.com/TheorySwampland/ising-model-cache/commit/1b06ccbc400418ef9e568767ae95ea48c3e18d9f).
The fifteenth started at
72fac8dfd3ce22046613bbb7708529c565556f4f and is committed at
[b488475](https://github.com/TheorySwampland/ising-model-cache/commit/b488475ddcf8af3bd41010a646d909d8e4ab5515).
The sixteenth started at
63f1f2ecbcafe84f1d4dcbc75f06dc486e6cc676 and is committed at
[6aa997d](https://github.com/TheorySwampland/ising-model-cache/commit/6aa997da88f5d52d99ed8c0cf85285baad8deb34).
The seventeenth started at
6a41cfee1244e2ca767db896370cc0484056e14f and is committed at
[14498d1](https://github.com/TheorySwampland/ising-model-cache/commit/14498d1dd732da587d4f1fb170b9e32a9ef8da6e).
The eighteenth started at
14498d1dd732da587d4f1fb170b9e32a9ef8da6e and is committed at
[be6c1ea](https://github.com/TheorySwampland/ising-model-cache/commit/be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1).
The nineteenth started at
be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1.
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
AO and OSC now pay actual local odd projection and explicit bounded
quasilocal localization classes. CQ pays parameter uniformity
through the hard Ising endpoint; CIP and GOP extend the normalized
current/observable package through the pure-quartic endpoint.
NMT supplies the controlled macro-potential covariance class.
Closure of the evolving extensive critical action under spatial
rescaling remains separate.

An extensive microscopic Fisher norm can coexist with negligible
physical-source response; CR proves this for the complete actual
hardening family. Conversely, evenness and a small interaction
norm do not remove the actual thermal zero mode; EC pays it and
gives a necessity example.

On resumption, reread ENTRY.md in full, then the current status.
Continue from CSA1--CSA35, CLA1--CLA26, LCI1--LCI23 and
DRA1--DRA38. AFI1--AFI30, FSA1--FSA32, QSL1--QSL29 and
CRB1--CRB30 remain dependencies. CSA extends the complete
spatial class; CLA reconstructs non-Gaussian latent actions;
LCI quantifies a specified convex-conditioning obstruction;
DRA pays sparse fixed-threshold clipping and exposes the
remaining solid-cube geometry. AGA1--AGA27, MPA1--MPA27,
TBS1--TBS31, ERR1--ERR26, STA1--STA28, MIA1--MIA28,
SOC1--SOC27 and TQ1--TQ30 retain their stated scopes.
The finite-sweep surrogate does not invalidate STA's
small-trace condition for one tangent kernel. The sparse
fixed-threshold result does not restore SOC19 for the
anchored atomic kernels or prove the solid-cube gate.
GOP1--GOP24, SBR1--SBR29 and NMT1--NMT27 remain dependencies.
Unit 7's MRL and BRB are the adopted complete normalized
local-generator and whole-block response inputs.
UQR1--UQR26, GWR1--GWR20, MBO1--MBO26 and TPI1--TPI32
remain dependencies at their stated scopes.
QE1--QE28, AO1--AO41, OSC1--OSC39 and CQ1--CQ34 remain
dependencies. Session 7 CIP35--CIP37 and QCM12--QCM13 are
the adopted normalized current package and recovery mechanism.
QPC1--QPC41, QC1--QC35, CI1--CI32,
PR1--PR27, LD1--LD24, OS1--OS32, and PE1--PE35 remain dependencies.
UD2--UD22, LP5--LP27, QMC14--QMC38, SC12--SC49, and
QPM9--QPM31 remain dependencies with their historical scopes.
Unit 6 GS39--GS46 remains adopted for the one-source/whole-field
bridge, and unit 7 BD38--BD47 for the complete degree-square
representative. CM, QCA, QSI, AS, FC, QSC, QEC, AF, AQS, PB, SN,
and MS remain paid dependencies, as does unit 7 CC20--CC44.
QCP, PC, UP13--UP40, and CS15--CS37 remain paid dependencies.
SO, BC11--BC30, CP20--CP36, EC9--EC26, and the earlier GP/HO/CR/MD and
QF/TE/RA/RT conclusions remain active dependencies. NF32 remains
paid in the explicit hardening band, and GP supplies the admitted
growing-depth retained comparison.

The next work is a paid decomposition of the actual generated
critical action into the admitted complete spatial class, control
of its critical retained law, a bound on the block/time-filtered
thermally calibrated response, comparison of distinct critical
priors, and same-model scale Cauchy convergence. CSA/CLA provide
conditional tools and complete-action approximations. They do
not pay actual critical membership or compare the retained
laws. LCI shows why subextensive linear conditioning cannot
convexify the specified smooth checkerboard lift. TQ/TBS still
leave genuine slow responses. Exact priors, normalization,
thermal calibration and state selection remain explicit.

GOP pays full-hardness quantitative projection in normalized
units and the stated larger growing/quasilocal regimes. SBR/SOC
pay standardized smooth Lipschitz blocks and the stated clipping
completion on a slowly growing radius. SBR29's relative fixed-degree
packet input is still needed for polynomial radius. The exact
coefficient and endpoint response measure need not have a general
limit. ERR constructs an explicit response limit with atoms;
CRB resolves its centered kink. DRA now controls the shrinking
central mass for sparse receding kernels and proves the fixed
half jump for every prescribed K>1. Its unanchored sparse class
also admits SOC's larger sharp-clipping radius. Solid cubes
still require the response-biased cluster-volume estimate;
the anchored larger-radius path and polynomial relative-packet
gate remain open. The raw terminal predictor still fails every
fixed positive weighted
influence class, and an endpoint functional cannot be uniformly
bounded by the microscopic sup norm on growing blocks.

Fixed-g coefficients, total-current concentration, local IIC,
fixed-support projection and the stated quasilocal completions
are completed dependencies. A globally weighted raw-pair
variable is not identified with its total-current conditional
expectation, and SC's vanishing exact scalar atom is distinct
from positive spectral mass accumulating near zero. Any finite
contact-action quotient must retain AF's mixed magnetic
counterterm. Keep the actual retained response, nonlinear
observable, normalization ratio and state selection explicit.
Do not repeat completed source-jet composition, anchor-flow,
trace, conditional-noise or generic observation calculations
without a new mathematical reason.
