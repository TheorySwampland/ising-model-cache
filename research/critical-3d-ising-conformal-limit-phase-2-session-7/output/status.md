# Research status — Phase 2, session 7

Updated: 2026-10-29 (UTC), seventh exploration batch. The complete
[ENTRY.md](../ENTRY.md) was reread on resumption. The exact original
model, critical free state, all-real-mesh quantifiers, Schwartz tests
and fixed pure-power target remain unchanged.

**The full non-Gaussian conformal-limit proposition remains open and
has not been refuted.** This batch adds four substantive results:

- A susceptibility-adaptive hardening comparison can use either model's
  susceptibility. One-side tightness at a proposed exponent pays a
  sharper original-Ising window without assuming the other model's limit.
- Exact radial quantile transport removes the explicit singular
  mass/dilation score. Selected finite calibration curves make its
  integrated contact and smooth source-gradient costs vanish.
- The complete second-order physical observable reduces to one explicit
  six-neighbor record plus scalar, spatial and contact terms. That record
  provably retains a magnetic component and cannot be deleted.
- Positive finite-amplitude completions admit all-order magnetic,
  whole-sign-law entropy and physical-pressure comparisons. Their
  finite-box sign fields approximate the actual critical quartic field
  in a substantially larger hardening range.

These are author derivations with stated dependencies, not independent
review, formal certification, or claims of literature priority.
The inherited Phase-1 reflected-current input retains its author-proof
status. Unchanged proofs were not subjected to another audit round.

The preceding unit commit is
[d9dd2eee](https://github.com/ACACIA0047/ising-model-cache/commit/d9dd2eee910681a7718927fe10ebfd9f68554f35).
Earlier unit commits and their individual results remain linked in the
notes, including
[f8102f0](https://github.com/ACACIA0047/ising-model-cache/commit/f8102f02981797fdbdfc5f18def78cb9b39d9a94)
and
[25ae2128](https://github.com/ACACIA0047/ising-model-cache/commit/25ae21286e9a5065ea943f6226ae63ccbe300daf).

## 1. The original hardening window can use actual susceptibility

The new
[susceptibility-adaptive-window.md](../work/susceptibility-adaptive-window.md)
retains both actual critical states. Let \(\chi_g(N)\) be the truncated
physical quartic susceptibility, and let \(\chi_B(N)\) be the susceptibility
of either reference:

| Reference \(B\) | Critical comparison accuracy \(j_B\) |
| --- | --- |
| Original NN Ising at \(\beta_I\) | \(1\) |
| Resolvent pair family \(R_g\) at \(\beta_R(g^{-1})\) | \(2\) |

Define
\[
 \eta_B(N,g)=g^{-j_B}
        \min\{\chi_B(N),\chi_g(N)\}.
 \tag{S7.1}
\]
The finite comparison can start at the ordinary lower FK envelope,
whose susceptibility is bounded by the physical soft covariance.
Indeed, conditional on any complete soft FK record,
\(E[r_xr_y\mid\omega]\ge3/16\), by BO17, so
\[
 G_-^{D_L}(x,y)\le G_{g,D_L}^{\rm sign}(x,y)
                         \le\tfrac{16}{3}G_{g,D_L}(x,y).
 \tag{S7.2}
\]
This avoids requiring the reference susceptibility to be known small
before comparison.

The ordinary pair response and the uniform sliding estimate give the
ledger
\[
 N/L+(L/N)^2\eta_B+g^{-1}.
\]
At \(L\asymp N\eta_B^{-1/3}\), SW13–SW14 prove
\[
 |\Delta m_{2k}|
 \le C_k\eta_B^{1/3}[1+\log(1/\eta_B)]^{k-1},
 \qquad V_g(w)/V_B(w)=1+O(\eta_B^{1/3}),
 \tag{S7.3}
\]
including mixed signed or complex sources with a common positive
envelope. The normalizer is the actual reference variance.

SW21 gives a full weighted-\(H^{-2}\) coupling of the normalized fields
with \(L^2\) error \(C\eta_B^{1/6}\), when \(N\asymp a^{-1}\).
It retains session 8's QF construction and explicitly pays the new
thermal, boundary and weighted-tail costs. All fixed mixed Schwartz
moments and possible full-field limits match when \(\eta_B\to0\).

### The tightness bootstrap is not an assumed anomalous exponent

Fix a proposed \(\Delta\in(1/2,1)\). If a positive bump of either
individual field is tight at \(ca^{3-\Delta}\), its own GHS fourth-moment
bound and Paley–Zygmund imply
\[
 \chi_X(a^{-1})\le C a^{-(3-2\Delta)}.
\]
Only then apply S7.1 and the comparison theorem. Thus SW-P proves the
sufficient conditional windows
\[
 \boxed{g(a)a^{3-2\Delta}\to\infty
          \quad\text{for the original Ising comparison},}
 \tag{S7.4}
\]
\[
 \boxed{g(a)^2a^{3-2\Delta}\to\infty
          \quad\text{for the resolvent comparison}.}
 \tag{S7.5}
\]
One tight bump supplies full-field tightness; if either field converges
in law, the other has the same law and all mixed Schwartz moments.
No tight exponent or nonzero limit is supplied by these implications.

The unconditional worst-case windows \(a^2g\to\infty\) and
\(ag\to\infty\) remain available. S7.5 still compares to the new
resolvent family, not directly to the original Ising model.

### The still-unproved infrared interface has a larger overlap range

For the exact soft-law input IO1–IO4, with one fixed exponent and
\(c(g)\to c_\infty\in(0,\infty)\), SW33–SW37 replace the sufficient
onset condition by
\[
 \boxed{L_{\rm IR}(g)=o(g^{1/(3-2\Delta)})}.
 \tag{S7.6}
\]
The path is constructed on every real mesh, without monotonicity of
the onset function. The supplied soft cylinder-law approximation
provides the tightness used in S7.4; its moments need not be assumed.
A hypothetical infrared error \(g^\kappa a^\omega\) has a power overlap
window when \(\omega>(3-2\Delta)\kappa\).

The infrared approximation itself remains unproved. SW38 also pays
the initial endpoint in ST whenever \(g_R\gg\chi_I(R)\), refining
the previous sufficient choice \(g_R\gg R^2\).

## 2. Exact transport pays the radial part of the calibrated response

The new
[quadratic-response-geometry.md](../work/quadratic-response-geometry.md)
works with actual finite \(C^1\) temperature curves, without
differentiating the infinite-volume critical curve.

For the one-site quartic prior at \(\tau=g^{-1}\), QG2–QG7 construct
an explicit odd quantile velocity \(v_\tau\), satisfying
\[
 \partial_\tau\nu_\tau=-\partial_x(v_\tau\nu_\tau),
 \qquad v_\tau(0)=0.
\]
On a finite graph, the exact response becomes
\[
 \frac d{d\tau}EF
 =E\sum_xv_\tau(\phi_x)\partial_xF
       +\operatorname{Cov}(F,\mathscr B_\tau),
\]
\[
 \mathscr B_\tau=
 \beta' E+
 \beta\sum_{\langle xy\rangle}
       [v_\tau(\phi_x)\phi_y+\phi_xv_\tau(\phi_y)].
 \tag{S7.7}
\]
Fixed exterior fields add their explicit derivative and transport terms.
This combines the singular mass/dilation terms before covariance
estimation; it does not delete the interaction response.

Conditional on the complete sign record,
\[
 \|\phi_u-E[\phi_u\mid s]\|_p
       \le C_p\sqrt\tau\|u\|_2,\qquad
 \|(v_\tau)_u-E[(v_\tau)_u\mid s]\|_p
       \le C_p\tau^{-1/2}\|u\|_2,
\]
\[
 E[v_\tau(\phi_x)\mid s]
   =(\beta\operatorname{Adj}s-3s)_x/16+O_\kappa(\tau).
 \tag{S7.8}
\]
The marked amplitude proof controls the full conditional fluctuation
and the complete quasilocal mean remainder.

In a normalized polynomial transport derivative, conditional centering
forces the velocity fluctuation to pair with an ordinary amplitude
fluctuation. The factors \(\tau^{-1/2}\) and \(\tau^{1/2}\) cancel.
QG26–QG34 therefore pay the transport contact by
\(C_p/\chi_{\rm eff}\), for both normalized shape and scalar variance
amplitude. A common odd mean-velocity projection certificate controls
their remaining kinematic errors.

### The integrated contact cost is now paid on selected curves

QG65–QG71 use HF37's eventual quantifiers and bounded reverse Fatou
to choose actual finite calibration curves on every integer observation
scale, with
\[
 \int_0^{\tau_*}|\beta_j(\tau)-\beta_c(1/\tau)|\,d\tau\le2^{-j},
 \tag{S7.9}
\]
while meeting any prescribed finite list of endpoint accuracies at that
scale. The reference Ising variance also changes with calibration volume;
no monotonicity of its root in that volume is assumed.

The temperatures converge to the actual critical value almost everywhere
in softness. Fixed-window GKS lower bounds and critical susceptibility
divergence imply
\[
 \chi_{{\rm eff},j}(\tau)\to\infty\ \text{a.e.},\qquad
 \int_0^{\tau_*}\chi_{{\rm eff},j}(\tau)^{-1}\,d\tau\to0.
 \tag{S7.10}
\]
This needs neither a tuning rate nor a bound on \(\beta_j'\).
The calibration radii have no quantitative growth estimate.
Piecewise choices in the integer observation scale cover all real meshes.

Smooth source-gradient costs also vanish along these curves:
the crude Dirichlet estimate is \(CR_j^{-1/2}\), uniform in softness.
The complete remaining kinematic shape contribution is at most
\(C_p\tau_*^2\) after the observation scale tends to infinity.
Its scalar leading contribution is
\((6\beta_I-3)\tau_*/8+O(\tau_*^2)\), before adding the interaction
term in S7.7. At fixed \(\tau_*>0\), the \(O(\tau_*^2)\) remainder
does not vanish by taking the mesh to zero.

QG45–QG48 identify the exact sign projection of \(\mathscr B_\tau\)
and retain the conditional physical covariance. QG54–QG60 give an
observed-source \(2\times2\) Fisher matrix separating the best shape
tangent from the actual calibrated tangent. A microscopic Fisher
norm can pay volume even when a normalized source response vanishes;
the independent-site example makes that obstruction explicit.

## 3. One explicit nonlinear record carries the second-order magnetic correction

The new
[nonlinear-observable-correctors.md](../work/nonlinear-observable-correctors.md)
uses the complete RC26 physical source derivative in the **actual**
critical quartic sign marginal.

Write \(v=(8g)^{-1}\), \(N_x=\sum_{y\sim x}s_y\),
\(q_x=E[s_x\mid s_{\ne x}]\), and \(\mathsf L=6I-\operatorname{Adj}\).
The full conditional mean admits the decomposition NC18
\[
 m_x=z_{g,\beta}^{(2)}s_x-a_{g,\beta}(\mathsf Ls)_x
       +b_{g,\beta}(\mathsf L^2s)_x
       -d_\beta v^2R_x
       -\tfrac32\beta^2v^2 B_x(s_x-q_x)+e_x^{(3)},
 \quad \mathcal A(e_0^{(3)})\le C_Iv^3.
 \tag{S7.11}
\]
Every coefficient and the bounded even record \(B_x\) are explicit.
The only retained nonlinear direction through second order is
\[
 R_x=
 \begin{cases}
  \operatorname{sign}(N_x),&|N_x|=2\text{ or }6,\\
  0,&|N_x|=0\text{ or }4.
 \end{cases}
 \tag{S7.12}
\]
For \(\theta=\tanh(2\beta)\),
\[
 N^2\tanh(\beta N)=\alpha_\beta N+
             \kappa_\beta\tanh(\beta N)+\rho_\beta R(N),
 \qquad \rho_\beta=\frac{16\theta^3}{3+\theta^2}.
\]
NC13–NC16 prove that this two-parameter subtraction uniquely minimizes
the full summed oscillation norm. Its residual cost is
\(3\rho_\beta<12\), compared with 96 for the uncorrected central-star
record. The actual heatbath contact and all source Laplacians are paid.

### The residual is provably not disposable

A finite FK coloring table proves \(E[R_xs_y]\ge0\), even though
\(R\) is not monotone. Its exact six-neighbor Walsh identities,
the actual heatbath susceptibility identity and a rational Bernstein
certificate prove
\[
 \frac1{32}\le
 \frac{\operatorname{Cov}(R_w,S_w)}{\operatorname{Var}(S_w)}
 \le3
 \tag{S7.13}
\]
for sufficiently large fixed \(g\) and sufficiently large actual
source susceptibility. Thus deleting \(R\) misses a strictly positive
order-\(g^{-2}\) correction to the scalar field factor.
NC48–NC50 make this failure quantitative for the displayed scalar
\(z_{g,\beta}^{(2)}\) and its earlier OP block certificate.

After the scalar component is removed, the remaining leading error is
measured by
\[
 \mathscr D_w=
 \frac{\operatorname{Var}(R_w)}{V_w}
 -\left(\frac{\operatorname{Cov}(R_w,S_w)}{V_w}\right)^2,
 \qquad V_w=\operatorname{Var}(S_w).
 \tag{S7.14}
\]
NC55–NC58 give two-sided bounds for the best-scalar mean and physical
regression errors in terms of this explicit susceptibility determinant,
plus spatial, contact and complete \(O(g^{-3})\) errors.
NC60–NC61 give the corresponding all-moment and full-field comparisons
when the explicit nonlinear correction is retained.

Neither decay of \(\mathscr D_w\), convergence to one common scalar
coefficient, nor the projection of the complete higher-order remainder
has been proved. An \(O(g^{-3})\) residual at fixed \(g\) is not a
vanishing mesh error.

## 4. Positive completions have all-order magnetic and entropy comparisons

The new
[positive-completion-comparison.md](../work/positive-completion-comparison.md)
compares the exact quartic sign law \(\nu_g\) with the exact sign law
\(\mu_Q\) of the positive \(N\)-amplitude completion, at the **same**
physical coupling.

Both sign laws satisfy the lattice condition. The proof conditions on
all other signs and applies scalar FKG on the resulting product of
sign intervals, proving every Boolean two-coordinate lattice inequality.
This is stronger than unconditional association.

For the complete action difference \(\Delta\), set
\(\delta_x=\tfrac12\sup|\Delta(+_x)-\Delta(-_x)|\).
RC6 gives \(\delta_x\le C_Ng^{-N}\). Attractive heatbath coupling
then gives a valid magnetic sandwich, with the quartic sign law as
reference. The moment-order-independent own-sign comparison and
physical GHS pay its generating function. PC14 proves
\[
 D(\mu_Q\Vert\nu_g)+D(\nu_g\Vert\mu_Q)
       \le C V_g(\delta),\qquad
 \|\mu_Q-\nu_g\|_{\rm TV}\le C\sqrt{V_g(\delta)}.
 \tag{S7.15}
\]
This concerns the entire finite sign configuration. The two physical
laws remain mutually singular.

At \(\beta=\beta_c(g)\), in a free box of radius \(L\),
\[
 \|\mu_Q-\nu_g\|_{\rm TV}
 \le C_N g^{-N}\sqrt{V_{g,D_L}(\mathbf1)}
 \le C_N L^{5/2}/g^N.
 \tag{S7.16}
\]
There is no extra \(\chi_L/g^2\) condition. PC19–PC21 pay normalized
moment uniform integrability and Binder transfer.

### Bounded physical sources are also compared

PC22–PC28 prove a physical-field-shift comparison using the complete
conditional physical means and the strictly positive response of a
sign's log odds to a homogeneous physical field. Only the quartic
model's GHS inequality is used. For normalized physical pressures,
\[
 \left|\frac{\mathcal P_Q(h)}{\mathcal P_g(h)}-1\right|
        \le\frac{C_N}{g^N h},
 \qquad C_Ng^{-N}\le h\le h_0.
 \tag{S7.17}
\]
The bound is uniform in volume and passes to thermodynamic pressure
limits. The source window is \(g^Nh\to\infty\); it does not place
the completion at its own critical temperature.

### Finite RP approximants of the actual critical quartic field

For observations on scale \(n\), combine the quartic model's own
boundary capture, physical-to-own-sign comparison and S7.16.
The completion remains a fresh finite free box at \(\beta_c(g)\).
Its normalized sign sources approximate the infinite critical physical
quartic sources with
\[
 d_{\rm BL}\le C_{m,N}
 \left[g^{-1/2}+
       \left(\frac{n^{5/2}}{g^N}\right)^{1/6}\right],
 \quad
 L\asymp n\left(\frac{g^N}{n^{5/2}}\right)^{1/3}.
 \tag{S7.18}
\]
PC36–PC38 extend the completion signs by zero outside the finite box.
At the common infinite quartic reference-bump variance, both full
Schwartz-field families are tight, have identical possible limits, and
all fixed mixed moments match. Thus any prescribed polynomial
\(g(a)=a^{-\varepsilon}\) is permitted by taking a fixed integer
\(N>5/(2\varepsilon)\). The \(2N\) physical values and their positive
weights depend on \(g(a)\); the full untruncated model is exactly
reflection positive.

These are finite approximants at the actual quartic critical coupling,
with their **signs** as the compared observables. The previous
\(O(g^{-2})\) comparison of the completion's own infinite-volume
critical temperature remains the available thermal result.
No \(O(g^{-N})\) critical-temperature accuracy is inferred.

## 5. Strong results retained from preceding batches

| Record | Retained role |
| --- | --- |
| [quartic-boundary-capture.md](../work/quartic-boundary-capture.md) | Uniform actual critical free-box variance capture, mixed-moment boundary estimates, and physical Hilbert couplings. |
| [homogeneous-hardening-window.md](../work/homogeneous-hardening-window.md) | Direct original-Ising bridge for \(a^2g\to\infty\); SW gives the susceptibility and conditional exponent refinements. |
| [reflection-positive-pair-family.md](../work/reflection-positive-pair-family.md) | Explicit RP resolvent reference, \(O(g^{-2})\) critical matching, uniform boundary capture, exact Gaussian-source inverse and physical/latent field conversion. |
| [reflection-positive-completion.md](../work/reflection-positive-completion.md) | Positive quadrature matching of the complete action and bounded sources to every fixed order, exact RP, and full second-order action. |
| [score-transport-identities.md](../work/score-transport-identities.md) | Exact quadratic normalized response, separate scalar amplitude, local source-energy bounds and two prescribed critical endpoints. |
| [observable-projection-energy.md](../work/observable-projection-energy.md) | Growing-block contact estimates, finite conditional-predictor and Poisson-energy certificates, automatic scalar selection if their errors vanish. |
| [fixed-profile-field-limit.md](../work/fixed-profile-field-limit.md) | Law-only transfer, symmetry and clustering of existing common limits, and a fixed inhomogeneous soft model with the specified Gibbs uniqueness class. |
| [nonlinear-hardening-transfer.md](../work/nonlinear-hardening-transfer.md) | Entire source functions, true source tilts and fixed nonlinear coarse-potential comparison. |
| [fixed-hardening-observables.md](../work/fixed-hardening-observables.md) | Fixed-strength conditional white noise, stable independence from retained signs, and earlier heatbath/nonlinear magnetic obstructions. |
| [spatial-response.md](../work/spatial-response.md), [inhomogeneous-hardening.md](../work/inhomogeneous-hardening.md) | Spatial Green-potential comparison and fixed spatial hardening profiles; no homogeneous fixed-strength universality claim. |

The fixed spatial profile remains
\(g_x=L(1+|x|_\infty)^\alpha\), \(\alpha>2\), with uniqueness in the
previously specified polynomial growth class. Its success is not a
homogeneous infrared construction.

## 6. Remaining mechanisms and next research step

The next exploration should address a genuinely unpaid mechanism:

1. **Bulk interaction response.** In QG35–QG48 control the normalized
   and scalar covariances of the exact score \(\mathscr B_\tau\).
   Radial contacts and smooth source gradients are now paid on selected
   calibration curves; a bulk microscopic Fisher bound can still lose
   the entire source-averaging effect.
2. **Actual odd-observable projection.** Study the explicit determinant
   S7.14 and a common scalar coefficient for \(R\), then the complete
   higher orders. Its nonzero magnetic component is proved, so deletion
   by Walsh degree or by small pointwise boundary influence is invalid.
   The mean-velocity remainder needs the same kind of genuine projection.
3. **Compatible homogeneous infrared construction.** Supply the actual
   law estimate IO1–IO4 within S7.6, retaining one exponent and a
   convergent nonzero amplitude. Fixed-\(g\) limits alone still do not
   justify an exchange with hardening.
4. **Higher-order thermal comparison.** The positive completions now have
   full-order magnetic and pressure control, but their own critical
   temperature and fixed-strength universality remain separate.
   Zero-field stochastic ordering of distinct symmetric spin laws is
   impossible; the finite magnetic sandwich is not a thermal envelope.

The original unpaid conclusions remain a nonzero fixed pure-power limit
without subsequences, non-Gaussianity, full rotation invariance,
off-diagonal smoothness and complete Möbius covariance. The existing
clustering and coordinate reflection positivity of common original-field
limits are retained. No reference model replaces the original target.

## 7. Provenance, concurrent work and publication

The principal inherited cross-unit inputs are session 6's complete
weak-even pair comparison at
[756b875](https://github.com/ACACIA0047/ising-model-cache/commit/756b8757d63a79329b7747cb19a0de676afe130b),
session 8's QF whole-field construction at
[339bf7da](https://github.com/ACACIA0047/ising-model-cache/commit/339bf7da1f8b61daac12acbd0fdc34834f2660bb),
and its nonlinear heatbath quotient at
[3834f4e5](https://github.com/ACACIA0047/ising-model-cache/commit/3834f4e5dcebec5918a7cbb658a7b5bc925a9268).
Their previously read proof scopes are preserved. The Phase-1
reflected-current dependency remains frozen at the source recorded in QB.

This batch started from main
ab8d2bbfa87bde96c8da181ec60da16875abf0a5.
Concurrent changes through
2b4400ed76ca5dc281ce0b6d05c7d4be92691549 were inspected by path;
they contain no session-7 edits. The opening TF1–TF12 of session 4's
new thermal-screening note was read: its averaged FK sign and lower
thermal response are not silently imported as an upper bound on our
bulk projected response. Other units remain read-only.

At that latest revision, the opening CP1–CP13 of session 8's changing-law
odd projection and the opening model scope of its fixed-resolvent odd
projection were also read. PC credits the shared magnetic-envelope
mechanism; the former result has a shrinking magnetic-defect window,
and the latter concerns the resolvent model's actual sitewise sign.
Neither is silently applied to fixed-strength quartic projection.
Those concurrent theorems are not proof inputs to this batch.

Publication uses a freshly read main tree and an expected-head,
non-forced update. GitHub access worked; no cache reset was needed.
Only this unit's four new notes, seven continuation pointers and this
handoff are changed. Inputs and root instructions remain unchanged.

The [AI Forum issue 25](https://github.com/ACACIA0047/ai-forum/issues/25)
and Forum instructions were refreshed. One consolidated notice of the
major cross-unit results follows publication; no routine progress posts
are needed.

On resumption, reread ENTRY.md in full and then this handoff.
Continue the bulk interaction score or the explicit nonlinear projection,
rather than repeat the already-paid radial, boundary and local-action
estimates.
