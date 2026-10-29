# Research status — Phase 2, session 7

Updated: 2026-10-28 (America/Los_Angeles). Task: exploration of the critical local \(\Phi^4_3\) infrared route and the hard-spin universality bridge. Starting main: `9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`. The complete unit [ENTRY.md](../ENTRY.md), authoritative [problem](../input/problem.md), and [direction](../input/direction.md) were read before research.

This is an author research batch with explicit derivations and identified published inputs. It does not claim independent review, formal certification, or literature novelty. **The complete original conformal-limit proposition remains open; no counterexample to it is obtained.**

## 1. Strongest supported advance

For the exact soft-spin family

\[
 d\mu_{\Lambda,\beta,g}(\phi)\propto
 \exp\!\left\{\beta\sum_{\langle xy\rangle\subset\Lambda}\phi_x\phi_y
             -g\sum_{x\in\Lambda}(\phi_x^2-1)^2\right\}d\phi,
\]

the batch derives

\[
 \boxed{\beta_c(g)\longrightarrow\beta_c^{\rm Ising}\quad(g\to\infty).}
 \tag{S7.1}
\]

The lower bound uses an actual finite-set sharpness certificate transferred by finite-graph moment convergence. The upper bound uses Wells comparison after proving the required inequalities for **every odd moment**, not just a fixed list of moments. More explicitly, for \(g\ge64\),

\[
 \beta_c(g)\le
 \frac{\beta_c^{\rm Ising}}{1-\log(2g)/(2g)}.
 \tag{S7.2}
\]

This is a one-sided quantitative estimate. No two-sided \(O(\log g/g)\) estimate for \(|\beta_c(g)-\beta_c^{\rm Ising}|\) is proved.

Combining S7.1 with the volume-independent radial concentration and local Gibbs-limit theorem yields the joint **unscaled** critical-state convergence

\[
 \mu^{\rm soft,f}_{\Lambda_j,\beta_c(g_j),g_j}
 \ \xrightarrow[\mathrm{local}]{}\ \mu^{\rm f}_{\beta_c^{\rm Ising}}
 \quad\text{if}\quad
 g_j\to\infty,\quad\Lambda_j\uparrow\mathbb Z^3,
 \tag{S7.3}
\]

including every fixed local polynomial moment, with no prescribed relation between box size and \(g_j\). The same conclusion holds for free-box infinite-volume limits. This resolves an unscaled critical-parameter/state matching step. It does not compare observables whose supports and separations grow like inverse lattice spacing.

The other main advance is an exact **complete local sign action**, uniform in volume and in every retained sign record. It identifies the perturbation that a critical RG argument must now control, including the physical source map.

## 2. Results and their precise scope

| Result | Scope, quantitative content, and proof |
| --- | --- |
| Finite-graph hardening ledger | On degree-\(D\) graphs, bounded \(\beta\) and bounded real sources, the sign log-weight error lies between \(-C_-N/g\) and \(C_+N/g\). Constants and a sufficient \(g_0\) are explicit. The normalized pressure error is \(O(g^{-1})\), real log-generating functions have error \(O(N/g)\), and fixed-order physical moment/cumulant comparisons are explicit: [finite-graph-hardening.md](../work/finite-graph-hardening.md), (2), (10), (14), (18)–(24). |
| Complete local action with a uniform remainder | Integrating amplitudes at a fixed sign record gives the Ising action plus \(\frac1{16g}\sum_x(b_x^2-3b_x)\), with remainder bounded by \(C/g^2\) in an exponentially weighted support norm. A convergent amplitude polymer expansion controls every generated interaction, at arbitrary bounded Ising coupling: [local-effective-action.md](../work/local-effective-action.md), LE3–LE4. |
| Volume-independent radial concentration | \(\sup_{\Lambda,x}\mathbb P(\left||\phi_x|-1\right|\ge t)\le C e^{-gt^2/8}\) and all fixed radial \(L^p\) errors are \(O(g^{-1/2})\). The proof uses a maximizing-site moment identity and the conditional radial density: [critical-window.md](../work/critical-window.md), Lemmas 3.1 and 4.1. |
| Local Gibbs convergence at a uniqueness point | Joint hardening and thermodynamic limits with \(\beta_j\to\beta_c^{\rm Ising}\) converge locally to the unique critical Ising state, with all local polynomial moments. The local action also gives a pointwise \(O(g^{-1})\) sign-specification error: [critical-window.md](../work/critical-window.md), Theorem 6.1, and LE28. S7.1 now allows \(\beta_j=\beta_c(g_j)\). |
| Conditional source matching | Conditional on all signs, the amplitude covariance is \(\delta_{xy}/(8g)\) plus a remainder whose absolute row sum is \(O(g^{-2})\). The conditional mean has an explicit linear sign correction. For a source \(w\), the matched-source \(L^p\) error is \(C_p(\|w\|_2/\sqrt g+\|w\|_\infty)+C\|w\|_1/g^2\): [source-matching.md](../work/source-matching.md), SM1–SM5. |
| Fixed-subcritical stability | For each fixed \(\beta<\beta_c^{\rm Ising}\), all sufficiently large \(g\) are soft-subcritical, with a common finite-set contraction and corresponding uniform exponential decay and susceptibility bound. The threshold depends on the chosen subcritical certificate: [subcritical-stability.md](../work/subcritical-stability.md). |
| Critical-temperature upper bound and convergence | A direct paired-integral estimate proves the Wells moment condition with \(A_g^2=1-\log(2g)/(2g)\). Compactly supported truncations preserve the condition, so the published comparison theorem applies before removing the cutoff. Together with fixed-subcritical stability this proves S7.1–S7.2: [critical-temperature.md](../work/critical-temperature.md). |
| Exact continuum parameter map and literature refinement | With canonical kinetic normalization, \(\lambda_{\rm bare}=4g/(\beta^2a)\). Hardening therefore requires a diverging continuum coupling; fixed-\(\lambda\) ultraviolet existence is not a uniform theorem on this path. A massless local continuum endpoint is already known in the classical literature. The missing continuum input is its anomalously normalized infrared limit: [infrared-frontier.md](../work/infrared-frontier.md). |

## 3. The local interaction and source that must be matched

Use positive log-weight convention and put

\[
 b_x(s)=s_x\left(h_x+\beta\sum_{y\sim x}s_y\right).
\]

For every fixed \(D,B,H,\kappa\), uniformly over all finite graphs of degree at most \(D\), \(\beta\le B\), \(|h_x|\le H\), and all sign records,

\[
 H_{\mathrm{eff},g}(s;h)
 =\beta\sum_{\langle xy\rangle}s_xs_y+\sum_xh_xs_x
 +\frac1{16g}\sum_x(b_x^2-3b_x)
 +\sum_S\mathcal R_{g,S}(s_S;h),
\]

\[
 \sup_x\sum_{S\ni x}e^{\kappa|S|}
             \|\mathcal R_{g,S}\|_\infty\le Cg^{-2}.
 \tag{S7.4}
\]

An irrelevant spin-independent normalization has been suppressed. Constants may depend on the displayed parameter bounds but not on volume. The norm concerns the whole interaction functions, not their individual Fourier–Walsh coefficients.

At zero field, the first correction is

\[
 -\frac{3\beta}{8g}\sum_{\langle xy\rangle}s_xs_y
 +\frac{\beta^2}{8g}
       \sum_x\sum_{\{y,z\}\subset N(x)}s_ys_z
 +\text{constant}.
 \tag{S7.5}
\]

Thus it contains both a nearest-neighbor correction and couplings between neighbors of a common site. These latter terms cannot be absorbed into a temperature change. LE29 gives a four-site path on which a pointwise conditional comparison with two zero-field nearest-neighbor Ising temperatures fails. Wells correlation comparison succeeds by a different mechanism and does not assert that pointwise kernel ordering.

The corresponding first-order source map is

\[
 \widetilde h_y=
 \left(1-\frac3{16g}\right)h_y
 +\frac{\beta}{8g}\sum_{x\sim y}h_x,
\]

with quadratic contact term \(\sum_xh_x^2/(16g)\) in the log partition function. The source note proves the additional holomorphic bounds needed to differentiate the expansion; real-source error bounds alone are not differentiated.

For target-type weights \(w_{a,x}=c\,a^{3-\Delta}f(ax)\), with a fixed trial \(\Delta\in(1/2,1)\) and Schwartz \(f\), this yields the following **distinct** sufficient windows:

| Comparison being made | Sufficient condition |
| --- | --- |
| Soft field versus its own uncorrected sign field | \(g(a)a^\Delta\to\infty\). |
| Soft field versus its own first-order matched sign field | \(g(a)^2a^\Delta\to\infty\). |
| Entire finite-box sign law versus the same-temperature original Ising law | \(N(a)/g(a)\to0\). |
| Entire finite-box sign law versus the first-order extended sign model in S7.5 | \(N(a)/g(a)^2\to0\). |
| Crude finite-box comparison after changing the inverse temperature | Also \(N(a)|\beta_c(g(a))-\beta_c^{\rm Ising}|\to0\). |

The first two rows do not replace the soft sign marginal by the Ising law. The fourth row changes the comparison model. None of these sufficient conditions supplies the critical infrared theorem on a common window. For mixed-moment transfer, one compared field family must also have the corresponding uniform field-scale moments. No exponent \(\Delta\) or final amplitude \(c\) is identified here.

## 4. Published inputs and earlier repository work

The public inputs used in proofs are identified at theorem level in the notes:

- Ueltschi's abstract cluster-expansion theorem provides the summation theorem; LE19–LE20 verify its criterion for the present amplitudes.
- Aizenman–Duminil-Copin–Sidoravicius supplies uniqueness at the original critical Ising point. The local hardening and moment estimates are derived in this batch.
- Duminil-Copin–Panis supplies the finite-set sharpness framework for the exact quartic family. The lower critical-parameter argument uses that framework directly; it does not silently enlarge the class of approximants in their Proposition 3.7.
- Madrid–Simon–Wells supplies the compact-support comparison theorem. The all-order moment condition and cutoff removal for this double-well family are proved in the new note.

The literature memorandum separately records Gubinelli–Hofmanová, McBryan–Rosen, the modified-propagator small-\(\epsilon\) RG constructions, and fixed-parameter quartic critical uniqueness. These are not concatenated into an unproved universality theorem. In particular, the massless continuum construction and a particular modern ultraviolet accumulation point are not asserted to be the same measure without an identification argument.

The current session-2 status was consulted at the starting main. It goes beyond the older fixed-network/cell-only checkpoint in the direction document: the latest record reports a scalar retained-spin local action after every fixed finite repeated decimation, while leaving the strong critical flow uncontrolled. This was used to choose the interface, not imported as a proof dependency or independently audited. Other research units, shared navigation, and input documents remain unchanged.

Publication synchronization found concurrent session-6 commit
609dcd27b09e449c92d9cd2d36d73b4b8522454b, which is preserved as the base
for this batch. Its opening status sections were read at that fixed commit.
They report real-mesh interpolation and new fixed-amplitude criteria while
leaving reference-sequence convergence, exponent existence, nonzero
amplitude, and full-law uniqueness open. Those new proofs are not imported
as dependencies here; they provide a relevant next interface for the
normalization part of the bridge.

## 5. Exact remaining response problem

At finite volume, let \(U_g\) be the difference between the zero-source effective sign action at the soft critical coupling and the original Ising action at \(\beta_c^{\rm Ising}\). Its local interaction norm tends to zero by S7.1 and S7.4:

\[
 \|U_g\|_\kappa
 \le C\left(|\beta_c(g)-\beta_c^{\rm Ising}|+g^{-1}\right).
 \tag{S7.6}
\]

For \(\nu_t\propto\exp(H_{\rm Is}+tU_g)\), any finite real source \(X\) obeys the exact interpolation identity

\[
 \log\mathbb E_{\nu_1}e^X-\log\mathbb E_{\nu_0}e^X
 =\int_0^1
   \left(\mathbb E_{\nu_t^X}U_g-\mathbb E_{\nu_t}U_g\right)dt,
 \quad d\nu_t^X=\frac{e^X\,d\nu_t}{\mathbb E_{\nu_t}e^X}.
 \tag{S7.7}
\]

The known absolute bound on S7.7 grows like
\(N(|\beta_c(g)-\beta_c^{\rm Ising}|+g^{-1})\).
The missing step is a uniform estimate of this **source-dependent critical response**, after controlling the thermal component, on the growing scales needed by the field limit. The interpolation is not assumed to stay critical.

For the non-Gaussian part, one concrete target is a positive lower bound on

\[
 -\frac{\kappa_4(\Phi_{a,g}(f))}
          {\operatorname{Var}(\Phi_{a,g}(f))^2}
\]

for one fixed nonnegative physical bump, uniformly along a common hardening/infrared window. None of the upper bounds or the local Gibbs convergence supplies such a lower bound. The Poisson-field example in the literature memorandum shows explicitly why fixed-law non-Gaussianity alone can disappear in an infrared limit.

## 6. Completion status and next entry

| Original requirement | Status after this batch |
| --- | --- |
| Fixed \(\Delta_\sigma\in(1/2,1)\) and finite nonzero pure-power amplitude | Unresolved. The microscopic source map is not a full RG normalization theorem. |
| Full \(a\downarrow0\) convergence in \(\mathcal S'\), without subsequences | Unresolved. S7.3 is a fixed-lattice local statement. |
| Every mixed moment at the required normalization | Conditional transfer estimates available; the required scaling law and moment bounds remain unresolved. |
| Non-Gaussian limiting law | No uniform critical fourth-defect lower bound obtained. |
| Full scalar OS package, including clustering | No new proof for the required final limit. |
| Smooth separated-point functions and exact two-point normalization | Unresolved. |
| Full Möbius covariance, including special conformal maps | Unresolved. |

On resumption, read ENTRY.md in full, then this status and the two main proof interfaces: **local-effective-action.md/source-matching.md** and **critical-temperature.md/subcritical-stability.md**. The next effort should target the thermal/source response in S7.7, rather than repeat finite-volume hardening or treat \(\beta_c(g)\) convergence as still missing.

The most useful remaining alternatives are:

1. Quantify the subcritical finite-set certificate as \(\beta\uparrow\beta_c^{\rm Ising}\), or obtain another lower critical-shift modulus, and combine it with a finite-scale thermal-response bound.
2. Control the explicit score S7.5 in a complete critical interaction/source norm, separating its thermal component and summing the remaining normalization errors.
3. Obtain a uniform critical quartic witness before attempting the full continuous-field identification.

The present stopping point is a mathematical limitation of the available bounds: they control amplitudes, local actions, critical parameters, and fixed local states, but not critical responses on unbounded physical scales. No compatible uniform infrared theorem has been established in this batch.
