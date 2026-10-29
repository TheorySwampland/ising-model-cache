# Research status — Phase 2, session 5

Updated: 2026-10-29 (UTC). Lead: Lacia. Task: exploration of the exact critical nearest-neighbor three-dimensional Ising model. The complete [ENTRY.md](../ENTRY.md), [problem](../input/problem.md), [input guide](../input/README.md), and [direction](../input/direction.md) were read before research; the complete entry was reread on continuation. The root guide was read. This record reports author derivations, not an independent review, formal verification, or a literature-priority claim.

## Current verdict

The original joint non-Gaussian conformal-limit proposition remains open. The second batch removes the previous finite-depth restriction on the complete distant interaction: after exactly assigning every generated range-one term to the strong core, the distant remainder can contract at every finite iteration. A stronger constructive variant retains a block collar and its exact total magnetization, integrates the other variables, and preserves all generated terms. Its logarithmic alphabet size is bounded by `O(L^(2+eta))` for any prescribed `eta>0`, using a sufficiently large fixed blocking factor.

The same batch proves an area lower bound on the information needed to reconstruct an entire microscopic boundary-conditioned Ising block law. Thus the near-surface record in the constructive theorem is not interchangeable with the subarea source-response code of session 2. A separate positive-channel analysis identifies the limitations of Gaussian or other magnetization observations in all-record attractive-action classes.

This gives a restricted, repeatedly stable version of direction 5's target A for the complete action and an exact bulk source coordinate. The strong reference and the alphabet remain unbounded. No compact critical action class, relevant-coordinate decomposition, non-Gaussian fixed point, or full conformal limit has been established.

## Current continuation: local absorption, surface fibers, and information

This continuation started from `main@56d8b6748f6528c962bb6f63b45124b61c485f04`, with the first batch already published as `58105300a564e510f0c6b886427984dad81a4368`. The unit entry and its current record were read in full. The recent session-2 local-fiber and response-code notes were consulted at their stated scope. Their strong reference, hard support, surface oscillation and source-code results are prior inputs or comparisons, not claims of this batch.

| New result | Exact scope and location |
| --- | --- |
| Complete distant remainder contracts for arbitrarily many finite stages | The ST localization estimate holds for every output exponent `0<s<a/4`. For `s=3a/16`, exact local absorption after fixed `b`-blocking gives `epsilon_new <= e^a b^3 exp[-a(b+1)/16] C_a epsilon`. A fixed sufficiently large even `b` makes this at most `epsilon/2`. A dense independent color of the old core can be integrated at every step: [LA1–LA20](../work/local-core-absorption.md). |
| A genuine surface-fiber compression closes the same weak-tail class | Retain the old boundary collar and an additive block observable. The conditional strong reference is a product over nonempty local fibers; each fiber itself can be arbitrarily constrained and strongly interacting. For `D_b=e^(8a)b^3`, exact integration and local absorption give `epsilon_new <= kappa_b epsilon + C_fib D_b^2 epsilon^2`, with `kappa_b=e^a b^3 exp[-(a-a/b)(b+1)]`. Explicit fixed choices give `epsilon_j<=2^(-j)epsilon_0`: [SF1–SF28](../work/surface-fiber-renormalization.md). |
| The state information and the physical source are both explicit | With `s_b=6b^2-12b+8`, `q_(j+1)<=q_j^(s_b)(2N_0 b^(3(j+1))+1)` and `log q_j=O(L_j^(log_b s_b))`. Choose `log_b s_b<=2+eta`. Block total magnetization, normalized partition functions for block-constant sources, and their mixed moments are preserved exactly. The unperturbed nearest-neighbor orbit has the sharper direct benchmark `log q_L=O(L^2)`: SF29–SF35. |
| The actual separator action enters this compressed class | All sufficiently large initial separator lengths have `epsilon_0<=C_0 m^3 exp(-cm)<=epsilon_*`, so the compression iterates for every finite depth. Its initial full-cell state can first be reduced exactly to its inner boundary and interior magnetization. This BIL variant preserves interior magnetization; the direct microscopic variant preserves all original spins' magnetization: SF36–SF38. |
| Exact complete-kernel reconstruction needs surface information | For an original `n`-cube, the matrix of all exterior-conditioned block laws has rank `2^s`, `s=6n^2-12n+8`. The complete inner boundary attains that minimum latent alphabet. A sufficient internal record must determine those boundary spins. A uniform complete-action error `o(n^2)` still forces actual record entropy of order `n^2`: [BI1–BI21](../work/boundary-information-barrier.md). |
| The information obstruction also holds under the actual law | Independent crossing dimers after conditioning and the full chain identity give `I(block;exterior)>=c_beta floor(n^2/2)>0`. A subarea exterior code has average full-kernel KL loss of area order. For arbitrary decoders, even the average inner-boundary TV error has a fixed positive lower bound if record entropy is `o(n^2)`: BI22–BI35. |
| A positive collective channel does not automatically preserve the needed action structure | A normalized positive channel depending only on total magnetization cannot be informative while preserving the FKG lattice condition at every record. Gaussian observations have an explicit negative quadratic block term, and extreme records retain an area lower bound on any bounded non-singleton interaction budget. Actual-law score and entropy estimates are weaker and remain compatible with this obstruction: [collective-channel-curvature.md](../work/collective-channel-curvature.md). |

The Gaussian coordinate also gives a concrete alternative topology: after normalization by the actual block variance, each fixed finite-window complete action is precompact in `C^infinity_loc`; its exact score has per-coordinate `L^p` control and a square-summable spatial telescope (PC18–PC26). The telescope has no radius decay estimate and is not a Gibbs-potential representation. Nonlinear cumulants of order at least three are preserved exactly under fixed Gaussian addition, with the known diagonal covariance correction (PC38–PC41). Thus positive smoothing is a legitimate source coordinate, but its spatial action closure is still missing. PC27–PC37 prove the area interaction lower bound with an explicit finite-output estimate and a conditional-ratio argument that survives marginalization; they do not apply ferromagnetic comparison to a Gaussian-conditioned exterior.

The contraction is deliberately confined to the distant component. The generated short-range terms are retained in the strong action, and strong one-site weights are retained in the positive product reference. Both can grow. There is no projection onto a pair Hamiltonian, no missing exceptional-record branch, and no assumed mixing of the full critical retained law.

The source statement is exact for sums measurable in the retained mark. It does not establish a field normalization, arbitrary Schwartz-source approximation, or non-Gaussian response at macroscopic scales. The area information lower bound detects ordinary microscopic crossing bonds and also holds away from criticality; it is not a critical exponent and does not forbid irreversible finite-dimensional observable renormalization.

## First-batch input checkpoint

Research started from main `9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`. At this snapshot the unit contained its entry and input only. The latest session-2 status already went beyond the earlier direction-5 baseline:

- BIL27–BIL32 give a complete full-cell action `H_core,m + W_m`, coarse range of the core at most one, and `||W_m||_a <= C_0 m^3 exp(-c m)` for fixed positive `a,c`.
- HF13–HF16 and SD19–SD25 already give fixed-period scalar locality, exact finite decimation composition, and a slow full-mesh locality diagonal. A new proof of fixed-period two-step scalar locality would duplicate that work.
- SD9–SD12 and BDP3–BDP18 give exact single-anchor source and pressure comparisons. Their source information is not a bound on the full zero-source interaction norm.

These manuscripts were used read only at the stated snapshot. Their hypotheses and the relevant derivations were read; previously completed numerical certificates were not rerun. The main new scalar obstruction below uses public original-model inequalities and does not depend on the current-surgery step in HF's periodic critical-gap argument. HF13 is used only for a separately labelled consequence for its mass constants.

## First-batch results retained

The finite-depth theorem in the third row below is the original result for the original split. LA and SF now replace that depth restriction when the new exact split and compression are used. The scalar influence and pressure statements are unchanged.

| Result | Exact scope and location |
| --- | --- |
| Complete many-spin remainder survives a new strong-core integration | For any finite alphabet and arbitrary core of range `R`, choose hidden sites at mutual distance greater than `R`. If `||W||_a=epsilon` and `2 K_(a/2) epsilon <= 1/2`, exact integration yields core range at most `2R` and `||W'||_(a/8) <= C(a,R) epsilon`. Constants are independent of core strength, alphabet, retained record and volume: [ST1–ST21](../work/strong-core-decimation.md). |
| Explicit nonlinear error | With the core fixed, the derivative in the weak-remainder direction is the actual conditional product average `L(W)`. The complete remainder satisfies `||F(W)-L(W)||_(a/8) <= C_nl epsilon^2`, with an `O(epsilon ||Delta W||)` difference estimate: ST31–ST37. |
| A fixed rescaled map and a growing depth budget | Eliminate `b Z^3` and regroup into `b`-cubes, with any fixed integer `b>=8`. The same exponent and range-one core return; `epsilon_(j+1) <= K epsilon_j`. Starting from BIL32, all `j <= floor(c m/(2 log K))` have `epsilon_j <= C_0 m^3 exp(-c m/2)`: ST22–ST30. Every generated term is retained. |
| Quantitative escape of raw scalar influence | For the true one-spin specification, `c_L(z) <= G(Lz) <= C_IR/(L |z|_infinity)` while its total influence sum is at least one. Hence `T_L(R) >= 1-26 C_IR R^2/L`; at `R_L=floor(sqrt(L/(52 C_IR)))`, at least an absolute influence budget `1/2` lies farther away: [GE1–GE11](../work/scalar-influence-escape.md). |
| An obstruction to a fixed-range scalar core plus small tail | Every representing scalar interaction has `||Phi_L||_a >= exp(a(R_L+1))/(2(2R_L+3)^3)` for large `L`. The same lower bound applies to the remainder of any core of range at most `R_L`: GE12–GE16. This excludes a uniform exponential-diameter class for the raw-spin orbit. |
| A necessary hidden-mass tradeoff | Any HF13-type row-tail constants must satisfy `xi_L log(12 beta_c^2 chi_L) >= L(R_L+1)-2`, of order `L^(3/2)`. Also `chi_L >= 1+(floor(L/2)-1)/(6 tanh(beta_c))`: GE17–GE21. These are lower constraints, not upper estimates. |
| Local product convergence does not preserve critical pressure | With `delta_L=m^+_(B_floor(L/2))(0) -> 0`, finite-window symmetric entropy is at most `N delta_L arctanh(delta_L)`, and `0 <= p_L(t)-log cosh(t) <= log(1+delta_L tanh(abs(t)))` for every real `t`. Yet `p_L(t)/t^2 -> infinity` at every fixed `L`: [CS4–CS20](../work/scalar-pressure-window.md). |
| The singular pressure window is identified | Whenever `h^2 L(h)^3/P(h) -> 0`, the existing exact pressure comparison and the new bound imply `p_L(L^3h) ~ L^3 P(h)` while the independent-product pressure divided by that pressure tends to zero. The window has `L^3h/delta_L -> 0`: CS21–CS25. |
| An actual Gaussian regime for sparse critical spins | If `R -> infinity` and `R^2/L -> 0`, then `R^(-3/2) sum_(z in C_R) sigma_(Lz)` converges to a standard Gaussian with all moments. Signed Schwartz probes give Gaussian white-noise finite-dimensional laws and mixed moments. An explicit fourth-defect bound is given: CS26–CS35. This is a sufficient regime, not a proof of a crossover at `sqrt(L)`. |

## Strong-core mechanism and its limit

The core may contain arbitrarily strong many-spin terms. The selected hidden sites never share a core support, so their conditional core law is an exact product of arbitrary finite-state kernels. Only the weak many-spin remainder enters the hidden interdependence matrix. A weighted comparison bound localizes each interaction expectation; interpolation and a radius telescope then reconstruct the entire effective action, including all generated terms.

The new hidden set contains whole original interiors outside the original separator. Thus this is an actual subsequent integration of the strong core, not a reordering inside the old massive graph. It also permits arbitrary small real many-spin perturbations that need not possess a ferromagnetic latent representation. Infinite volume is treated through the exact conditional specification and finite relative energies; no infinite-volume total-variation stability of critical states is claimed.

The price is explicit. If the initial alphabet is `q_0=2^((m-1)^3)`, then after `j` steps it is

\[
q_j=q_0^{(b^3-1)^j}.
\]

For that original split, one crude core bound is `||Phi_j||_0 <= (55 b^3)^j ||Phi_0||_0`, and its remainder amplification factor `K` is greater than one. LA now absorbs every new coarse range-one correction into the core and proves a uniform tail contraction. SF goes further by replacing the uncompressed grouped state with a collar and exact additive mark. The new bounds do not make the evolving strong reference compact or establish a limiting critical action; the difference between contraction of a distant component and a critical RG fixed point remains essential.

## Why the scalar route needs another coordinate

The scalar obstruction is representation independent. Ding–Song–Sun's boundary-influence theorem bounds each individual coarse influence by the original two-point function. Critical susceptibility forces the total influence budget to stay at least one. The pointwise infrared bound makes the sum inside radius `R` only `O(R^2/L)`. Hence a nonvanishing budget must move to coarse distances at least of order `sqrt(L)`, or original distances of order `L^(3/2)`.

This is stronger than simply observing growth of an inconvenient potential representation. No choice of potential gauge can restore a uniformly bounded fixed-exponent diameter norm; a strong short-range core cannot absorb the distant influence either. At the same time the actual raw-spin law approaches the independent Rademacher law locally and in entropy per spin. CS23 shows within the original model that this local approximation still loses all leading singular pressure in the proven source-preserving window.

The Gaussian result uses a distinct triangular normalization. It does not give a Gaussian limit for the original field in the problem statement, and it does not disprove its requested non-Gaussian limit. The independent Rademacher one-site limit is itself non-Gaussian; the obstruction is to an interacting critical fixed point in this local raw-spin coordinate, not to that literal single-site property.

## Next target

The previously requested product-fiber decomposition now exists for a surface collar plus an exact bulk coordinate, with a complete interaction estimate uniform in the fiber size and strength. Its cost is the unbounded surface record and arbitrary strong local reference. The next task is to identify the critical response carried by that reference, or to integrate microscopic boundary information in a weaker norm that still controls the relevant complete action and physical sources.

A compact code cannot be justified by requiring it to reconstruct every microscopic boundary experiment: BI proves that this demand has an unavoidable area cost, including under the actual law. Conversely the BI bound does not constrain the effective action of an irreversible low-dimensional pushforward by itself. Such a pushforward needs its own locality, source and iteration estimates. The positive-channel result rules out obtaining those estimates merely by replacing a hard constraint with Gaussian noise and then applying the original ferromagnetic comparison theorem to every posterior.

A concrete next input would separate an explicitly retained strong boundary reference from a bounded set of collective source coordinates and bound their coupling after microscopic boundary fluctuations are integrated. The approximation metric must state which joint law or source algebra it controls; volume-normalized entropy alone can miss the area information in BI and the singular pressure loss in CS. Neither an appropriate stable quotient norm nor the required critical spectral estimates have yet been proved.

The subsequent obligations remain: identify and control thermal/magnetic/normalization coordinates, obtain contraction away from those coordinates and a non-Gaussian fixed point, retain a nonzero macroscopic nonlinear response, prove a fixed pure-power amplitude and full-mesh uniqueness, and establish the full OS and Möbius conclusions of the original problem. Entry into the weak-tail class is available, including directly from the nearest-neighbor model; entry into a compact critical fixed-point neighborhood is still unproved.

## Source and publication record

Public sources were consulted at the needed scope: Ding–Song–Sun Theorem 1.1 and Corollary 1.3; Aizenman–Duminil-Copin–Sidoravicius Theorem 1.2 and Corollary 1.5; Duminil-Copin–Panis equation (1.6); and Duminil-Copin–Tassion's critical finite-size criterion, susceptibility divergence and magnetic lower bound. Each proof note contains its precise link and separates these inputs from the new derivations. The restricted hidden comparison theorem is proved directly in ST13.

Publication synchronization found main `17bfe834bde303a3e7160783bdd00bc489076071`, which contains concurrent session-6 and session-7 batches. Their status records and the opening susceptibility-transfer derivation were consulted. Session 6 transfers positive-field susceptibility drift through the exact scalar description; it does not claim that its fixed-coarse-field product limit captures the singular window. Session 7 supplies a complete local hardening action and unscaled critical-state convergence, with growing-scale critical response left open. These are complementary future interfaces, not new assumptions in ST, GE, or CS. Their files are preserved, and no priority claim is made for related elementary ingredients.

The batch consists only of the three proof notes in this unit's `work/` and this status file. Its publication base is the current remote main; concurrent files and other research units are preserved. No original entry, direction document, root guide, or other unit is modified.

The first batch was published as `58105300a564e510f0c6b886427984dad81a4368`. The present continuation adds four proof notes (LA, SF, BI, and the collective-channel note), adds a continuation pointer to ST, and updates this record. The primary Wolf–Verstraete–Hastings–Cirac paper was consulted for the classical boundary-information identity and covariance/MI bound; BI includes the complete new finite derivations and distinguishes them from those standard inputs. Other units remain read only. Publication uses the latest remote tree and an expected-head update so that concurrent work is retained.
