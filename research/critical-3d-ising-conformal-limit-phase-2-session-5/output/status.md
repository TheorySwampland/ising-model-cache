# Research status — Phase 2, session 5

Updated: 2026-10-28 (America/Los_Angeles). Lead: Lacia. Task: exploration of the exact critical nearest-neighbor three-dimensional Ising model. The complete [ENTRY.md](../ENTRY.md), [problem](../input/problem.md), [input guide](../input/README.md), and [direction](../input/direction.md) were read before research. The root guide was read. This record reports author derivations, not an independent review, formal verification, or a literature-priority claim.

## Current verdict

The original joint non-Gaussian conformal-limit proposition remains open. This first batch establishes a restricted strong-core integration theorem for the complete action, including a controlled linearization and an increasing finite-depth budget. It also proves that the already constructed raw single-spin decimation orbit cannot occupy a bounded, fixed-exponent local interaction class. The two conclusions concern different retained variables and are compatible.

The result advances direction 5's target A at the level of the complete distant remainder. It does not close the strong core in a compact finite-coordinate class, identify the critical spectrum, or prove an attracting fixed point. The exact inequalities and the unproved next input are recorded below.

## Input checkpoint

Research started from main `9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`. At this snapshot the unit contained its entry and input only. The latest session-2 status already went beyond the earlier direction-5 baseline:

- BIL27–BIL32 give a complete full-cell action `H_core,m + W_m`, coarse range of the core at most one, and `||W_m||_a <= C_0 m^3 exp(-c m)` for fixed positive `a,c`.
- HF13–HF16 and SD19–SD25 already give fixed-period scalar locality, exact finite decimation composition, and a slow full-mesh locality diagonal. A new proof of fixed-period two-step scalar locality would duplicate that work.
- SD9–SD12 and BDP3–BDP18 give exact single-anchor source and pressure comparisons. Their source information is not a bound on the full zero-source interaction norm.

These manuscripts were used read only at the stated snapshot. Their hypotheses and the relevant derivations were read; previously completed numerical certificates were not rerun. The main new scalar obstruction below uses public original-model inequalities and does not depend on the current-surgery step in HF's periodic critical-gap argument. HF13 is used only for a separately labelled consequence for its mass constants.

## Result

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

One crude core bound is `||Phi_j||_0 <= (55 b^3)^j ||Phi_0||_0`. The remainder amplification factor `K` is greater than one, and the new linear map depends on the evolving strong core. The depth theorem is therefore a finite-budget stability result, not transverse contraction or an infinite RG fixed-point construction.

## Why the scalar route needs another coordinate

The scalar obstruction is representation independent. Ding–Song–Sun's boundary-influence theorem bounds each individual coarse influence by the original two-point function. Critical susceptibility forces the total influence budget to stay at least one. The pointwise infrared bound makes the sum inside radius `R` only `O(R^2/L)`. Hence a nonvanishing budget must move to coarse distances at least of order `sqrt(L)`, or original distances of order `L^(3/2)`.

This is stronger than simply observing growth of an inconvenient potential representation. No choice of potential gauge can restore a uniformly bounded fixed-exponent diameter norm; a strong short-range core cannot absorb the distant influence either. At the same time the actual raw-spin law approaches the independent Rademacher law locally and in entropy per spin. CS23 shows within the original model that this local approximation still loses all leading singular pressure in the proven source-preserving window.

The Gaussian result uses a distinct triangular normalization. It does not give a Gaussian limit for the original field in the problem statement, and it does not disprove its requested non-Gaussian limit. The independent Rademacher one-site limit is itself non-Gaussian; the obstruction is to an interacting critical fixed point in this local raw-spin coordinate, not to that literal single-site property.

## Next target

The next useful question is controlled compression of the strong full-cell variable. A concrete candidate must specify a collective retained variable and its reconstruction kernel, then bound the complete residual interaction under every record required by the proposed action class. A source approximation or an averaged covariance projection alone does not supply that bound.

A sufficient new input would decompose the conditioned strong action, after the proposed compression, into local independent hidden factors plus a uniformly small complete interaction in a diameter norm. ST21 and ST35 would then provide the integration and nonlinear-error step. That decomposition has not been proved for a fixed-dimensional collective coordinate of the actual critical trajectory. Any successful replacement must also retain the singular pressure and account for the influence scale exposed by GE9; raw sparse anchors and their local product approximation cannot meet these requirements with a fixed coarse range.

The subsequent obligations remain: identify and control thermal/magnetic/normalization coordinates, obtain transverse contraction and original-model entry, retain a nonzero macroscopic nonlinear response, prove a fixed pure-power amplitude and full-mesh uniqueness, and establish the full OS and Möbius conclusions of the original problem. No result in this batch is recorded as closing those obligations.

## Source and publication record

Public sources were consulted at the needed scope: Ding–Song–Sun Theorem 1.1 and Corollary 1.3; Aizenman–Duminil-Copin–Sidoravicius Theorem 1.2 and Corollary 1.5; Duminil-Copin–Panis equation (1.6); and Duminil-Copin–Tassion's critical finite-size criterion, susceptibility divergence and magnetic lower bound. Each proof note contains its precise link and separates these inputs from the new derivations. The restricted hidden comparison theorem is proved directly in ST13.

Publication synchronization found main `17bfe834bde303a3e7160783bdd00bc489076071`, which contains concurrent session-6 and session-7 batches. Their status records and the opening susceptibility-transfer derivation were consulted. Session 6 transfers positive-field susceptibility drift through the exact scalar description; it does not claim that its fixed-coarse-field product limit captures the singular window. Session 7 supplies a complete local hardening action and unscaled critical-state convergence, with growing-scale critical response left open. These are complementary future interfaces, not new assumptions in ST, GE, or CS. Their files are preserved, and no priority claim is made for related elementary ingredients.

The batch consists only of the three proof notes in this unit's `work/` and this status file. Its publication base is the current remote main; concurrent files and other research units are preserved. No original entry, direction document, root guide, or other unit is modified.
