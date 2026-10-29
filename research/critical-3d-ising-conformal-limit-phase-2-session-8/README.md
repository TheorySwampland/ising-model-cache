# Direction 8: observable renormalization and full-law uniqueness

Research unit for the exact critical nearest-neighbor three-dimensional
Ising problem in [input/problem.md](input/problem.md).
The full task and research rules are in [ENTRY.md](ENTRY.md).

## Current state

**The complete target remains open.** The fourteenth batch gives
parameter-uniform quantitative projection, explicit growing-window
budgets, and a special mesoscopic nonlinear observation theorem
with algebraic error. It also proves that the raw conditional
observable of terminal decimation escapes every fixed positive
weighted influence class. Covariance and complete source
comparisons survive that obstruction. The strong critical action
and same-model scale convergence remain unresolved.

The results are author derivations with explicit inherited inputs,
without independent review or a literature-priority claim.

For every \(g_0>0\), the actual current, local odd-observable and
controlled-source rates are now uniform over \([g_0,\infty]\).
Tracking the two inverse-temperature factors in the published
reflected-current argument supplies a common strong bubble lower
bound. QC's weighted splitting experiment therefore has
\(\chi^2\le C_{g_0}/\log\log N\); fixed endpoint TV has every
inverse-double-logarithmic exponent below \(1/2\). Whole-field
\(L^p(\mathscr H_{-6})\) errors have every exponent
\(b<1/[2\max\{p,2\}]\). This also quantifies session 6's
hardening-amplitude comparison:
\[
 \|\Phi_{R,g}^{\phi}-(1+A_I/g)\Phi_{R,g}^{s}\|_{L^p}
 \le C_{p,b}\big[(\log\log R)^{-b}+g^{-2}\big],
 \qquad A_I=(6\beta_c^I-3/2)/8.
\]
The amplitude coefficient is credited to session 6. The comparison
still uses each model's own sign law and actual variance.

Finite current records can now grow explicitly. With
\(T_N=\log\log\log N\), \(d\le c\sqrt{T_N}\) tested edges
have endpoint TV error \(Ce^{-cT_N/d}\). Keeping both endpoint
marginals convolved until the final inversion avoids a second
dimension loss. Tree T-joins bound physical insertion costs by
\(e^{C_qL^3}\), paying bounded odd observables on boxes of radius
\(cT_N^{1/6}\). A common bounded influence envelope additionally
pays whole-field and complete source comparison for deterministic
site- and scale-dependent arrays.

Source-free physical response has a larger budget:
\(e^{CD_L}N^{-\eta}\), every \(\eta<1/3\), with
\(D_L=O(L^3)\). Thus a bounded defect supported on
\(B_{L_R}\), \(L_R=o((\log R)^{1/3})\), preserves the complete
normalized physical field in every fixed Wasserstein order.
The bound is on the **whole** defect potential, not on each
term of an extensive interaction. This applies directly to
original critical Ising as well as uniformly to the quartic family.

A separate mechanism allows polynomially growing blocks for
specified analytic observations. Let \(M_{L,x}\) be the symmetric
box average of the actual field. For
\[
 \psi_\lambda(t)=\frac{\sin(\lambda t)}{\lambda}
 \quad\hbox{or}\quad
 \psi_\lambda(t)=\int_0^t e^{-\lambda^2u^2}\,du ,
\]
the positive-kernel Wick bound and an elementary Gaussian rotation
estimate give whole-field error
\(C_p[\lambda^2\operatorname{Var}(M_{L,0})+(L/R)^2]\).
The real derivative bound separately controls complete sources.
For bounded \(\lambda\), \(L\asymp R^{2/3}\) yields
\(O(R^{-2/3})\) field and full tilted-law TV errors, and
\(O(R^{-4/3})\) symmetric relative entropy. No scaling exponent
is assumed. Sharp majority and nonlinearities at standardized
block strength remain outside this theorem.

The spatial closure obstruction concerns the original Ising prior
itself. Retain \(L\mathbb Z^3\) and let \(B_L\) be the actual
conditional cell-average predictor. Critical plus-boundary
magnetization gives \(\|B_L\|_\infty\le\epsilon_L\to0\), while
the tower identity gives its endpoint coefficient exactly one.
In already-rescaled coarse coordinates,
\[
 \sum_{|z|>r}\delta_z(B_L)
       \ge2-2\epsilon_L(2r+1)^3,\qquad
 \Omega_s^{\rm c}(B_L)\ge c_s\epsilon_L^{-s/3}\to\infty
 \quad(s>0).
\]
Its prescribed coarse-source normalization cannot cancel this
growth. Nevertheless conditional projection remains a contraction
for the actual covariance form. With the inherited terminal
noise budget \(v=H_L\|h_{\rm hid}\|_2^2\), exact full-source
symmetric entropy is at most v, and retained-source symmetric
entropy is at most \(v^2/16\). The conditional covariance constant
itself must diverge with the terminal period.

The preceding general subquartic odd projection, fixed weighted
quasilocal completion, compact actual critical laws, local-defect
stability and contact-source identities remain dependencies.
General subquartic observables can have infinite real Laplace
transforms; unweighted quasilocal field coefficients need not
have pointwise endpoint ratios. Full sourced-exterior mixing,
tail triviality and SC's weak limiting excess atom remain distinct.
Read [output/status.md](output/status.md) for the proof chain and
the remaining action, thermal-response and scale-convergence gates.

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
b9a2b376ce246b89cb4991a86884643f8e1ee4e7 and is committed at
[40a552f](https://github.com/ACACIA0047/ising-model-cache/commit/40a552f42f1e9cab3f39244c310d57bcc18f3796).
The thirteenth started at
40a552f42f1e9cab3f39244c310d57bcc18f3796 and is committed at
[fc79a57](https://github.com/ACACIA0047/ising-model-cache/commit/fc79a57bdfffa2f19744fa361ed6b80da2e63ecf).
The fourteenth started at
2b532354e5aa6f78bc9cc850e06634421e28062e.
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
through the hard Ising endpoint. Showing that spatial rescaling
preserves such a controlled observable class and its evolving
critical action remains separate.

An extensive microscopic Fisher norm can coexist with negligible
physical-source response; CR proves this for the complete actual
hardening family. Conversely, evenness and a small interaction
norm do not remove the actual thermal zero mode; EC pays it and
gives a necessity example.

On resumption, reread ENTRY.md in full, then the current status.
Continue from UQR1--UQR26, GWR1--GWR20, MBO1--MBO26
and TPI1--TPI32. QE1--QE28, AO1--AO41, OSC1--OSC39 and
CQ1--CQ34 remain dependencies.
QPC1--QPC41, QC1--QC35, CI1--CI32,
PR1--PR27, LD1--LD24, OS1--OS32, and PE1--PE35 remain dependencies.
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

The next work is closure of controlled observable and action classes
under spatial rescaling, the thermally projected retained response,
comparison of distinct critical priors, and a same-model scale-Cauchy
estimate. Uniform rates on compactified positive-g half-lines and
the stated growing-window regimes are now paid. The raw terminal
predictor fails every fixed positive weighted influence class;
covariance-adapted control of the evolving action remains separate.
Fixed-g coefficients, total-current
concentration, local IIC, fixed-support quantitative projection,
the stated quasilocal completions, and quantitative actual-parameter
uniformity on compactified positive-g half-lines are completed
dependencies. A globally weighted raw-pair variable is not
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
