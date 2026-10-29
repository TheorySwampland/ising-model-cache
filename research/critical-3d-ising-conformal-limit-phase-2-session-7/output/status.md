# Research status — Phase 2, session 7

Updated: 2026-10-29 (UTC), sixth exploration batch. The complete
[ENTRY.md](../ENTRY.md) was reread on resumption. The exact original model,
critical free state, all-real-mesh quantifiers, Schwartz tests and fixed
pure-power target are unchanged.

**The full non-Gaussian conformal-limit proposition remains open and has not
been refuted.** This batch makes four substantive advances:

- The homogeneous hardening response has an **exact quadratic representative**
  after variance normalization. Its initial hardening interval is paid, and
  the remaining scalar amplitude obligation is recorded separately.
- An explicit **reflection-positive resolvent pair family** matches the actual
  quartic critical temperature to \(O(g^{-2})\), has uniform critical boundary
  capture, and matches the quartic full field when \(ag(a)\to\infty\).
- Positive finite-amplitude models preserve exact bond reflection positivity
  while matching the **complete** quartic action and bounded physical sources
  to arbitrary fixed order \(O(g^{-N})\).
- Growing block heatbath scores give finite conditional-predictor and
  Poisson-energy tests for the actual fixed-\(g\) observable projection.
  The tests select their scalar coefficient if their errors vanish.

All new results are author derivations with stated inputs, not independent
review, formal certification, or claims of literature priority. The inherited
Phase-1 reflected-current input retains its author-proof status. Unchanged
proofs were not subjected to a new audit round.

The preceding unit commit is
[f8102f0](https://github.com/ACACIA0047/ising-model-cache/commit/f8102f02981797fdbdfc5f18def78cb9b39d9a94).
This batch adds four notes and updates their continuation pointers and this
handoff. Earlier unit commits are
[17bfe834](https://github.com/ACACIA0047/ising-model-cache/commit/17bfe834bde303a3e7160783bdd00bc489076071),
[bd2d5fc0](https://github.com/ACACIA0047/ising-model-cache/commit/bd2d5fc05459b567c170fc01b952ba95698f5e70),
[b83eb6c7](https://github.com/ACACIA0047/ising-model-cache/commit/b83eb6c751a756325e393432cc83e0efe33dc5e1)
and
[25ae2128](https://github.com/ACACIA0047/ising-model-cache/commit/25ae21286e9a5065ea943f6226ae63ccbe300daf).

## 1. Exact quadratic hardening transport and the remaining integrals

The new [score-transport-identities.md](../work/score-transport-identities.md)
continues HF's actual finite calibration curves. On a finite free graph,
write
\[
 \tau=g^{-1},\quad
 E=\sum_{\langle xy\rangle}\phi_x\phi_y,\quad
 M=\sum_x\phi_x^2,\quad
 Q=\sum_x(\phi_x^2-1)^2,\quad H=\tau^{-1}Q-\beta E.
\]
The multiplicative score
\(R=\sum_x\phi_x\partial_xH\) satisfies
\[
 \operatorname{Cov}(F,R)=E\sum_x\phi_x\partial_xF,\qquad
 \tau^{-2}Q=\frac{R}{4\tau}+\frac{\beta}{2\tau}E-\tau^{-2}M
                     +\text{constant}.
 \tag{S7.1}
\]
For a homogeneous degree-\(p\) source polynomial \(F\), normalized by
\(V^{p/2}\), the entire \(R\) contribution cancels exactly. Define
\[
 \mathcal C_{F,w}(A)=\operatorname{Cov}(F,A)
       -\frac p2\frac{EF}{V}\operatorname{Cov}(X_w^2,A),\qquad
 K_\tau=\left(\beta'(\tau)+\frac{\beta(\tau)}{2\tau}\right)E
                                -\tau^{-2}M.
\]
Then
\[
 \boxed{\partial_\tau(EF/V^{p/2})
                       =V^{-p/2}\mathcal C_{F,w}(K_\tau).}
 \tag{S7.2}
\]
This holds for mixed signed/complex source products. ST14–ST15 give its
smooth-cylinder and source-pressure versions. ST16 also represents the
exact sign-law response by \(K_\tau\), since the dilation flux vanishes
on every orthant face. No effective-action truncation is involved.

ST19 computes the calibrated coefficient using only quadratic mass and
energy covariances in the calibration graph. ST22–ST29 retain the exact
Dirichlet, cutoff-interface and external-boundary terms. The observation
and calibration graphs remain distinct where the construction requires it.

### The singular initial interval is now paid

The same finite calibration curve can be chosen to approach the actual
critical temperatures at **two prescribed positive softnesses**:
a moving \(\tau_R\) and one fixed \(\tau_*\). This is a finite intersection
of HF's ambient-first eventual endpoint bounds. It does not approximate
the critical curve uniformly between them.

Use observation box \(D_{L_R}\), \(d_R=R/L_R\), and endpoint errors
\[
 \epsilon_R^{(j)}
 =L_R^2|\beta_R(\tau_j)-\beta_c(1/\tau_j)|,\qquad
 \tau_0=\tau_R,\quad \tau_1=\tau_*.
\]
ST54 bounds the difference of the two actual infinite critical
variance-normalized moments by
\[
 C_k\{d_R[1+\log(1/d_R)]^{k-1}
             +\epsilon_R^{(0)}+\epsilon_R^{(1)}\}
 +\int_{\tau_R}^{\tau_*}
            |\mathscr D_{2k,R}^{\rm quad}(\tau)|\,d\tau .
 \tag{S7.3}
\]
Here \(\mathscr D^{\rm quad}\) is the explicit finite-observation covariance
in S7.2. If
\[
 R^2\tau_R\to0,
 \tag{S7.4}
\]
the established original Ising bridge pays the initial moving quartic
endpoint at cost
\(C_k(R^2\tau_R)^{1/3}[1+\log(1/(R^2\tau_R))]^{k-1}\).
Thus the remaining integral can start at **any** prescribed
\(g_R\gg R^2\). It need not include the singular interval next to zero.
The simpler single-endpoint choice \(L_R=R^2,\ \tau_R=R^{-5}\) remains
available with \(O_k(R^{-1}\log^{k-1}R+R^{-2})\) paid errors.

This bounds endpoint differences directly. It does not claim that the
absolute response integral over the omitted interval is small.

### Amplitude and local insertions

Variance-normalized shape does not identify a fixed-power amplitude.
ST56–ST57 separately give
\[
 \partial_\tau\log V_\tau
 =\frac1{2\tau}
   +\frac{(\beta'+\beta/(2\tau))\operatorname{Cov}(X_w^2,E)
                -\tau^{-2}\operatorname{Cov}(X_w^2,M)}
           {V_\tau}.
 \tag{S7.5}
\]
Its integral equals the logarithm of the actual critical endpoint variance
ratio, up to the paid boundary/temperature errors. Convergence of this
scalar integral remains unproved. It equals the prescribed calibration
slope only for the calibration source in its own graph.

For a quadratic insertion
\(A=\sum a_x\phi_x^2+\sum c_{xy}\phi_x\phi_y\), ST34 proves
\[
 V^{-p/2}|\mathcal C_{F,w}(A)|
 \le \frac{C_p}{V}
       \left[\sum_x|a_x|(Gw)_x^2+
             \sum_{\langle xy\rangle}|c_{xy}|(Gw)_x(Gw)_y\right].
 \tag{S7.6}
\]
It uses finite GKS/GHS and nonnegative source coefficient extraction.
At an actual critical state with a broad scale-\(R\) box source, a bounded
local quadratic insertion has \(O(R^{-1})\) normalized response. Fixed
local hardening insertions have the same decay with their displayed
\(g\)-dependent coefficients. The bound does not control the homogeneous
bulk insertion, whose coefficient mass grows with the volume.

## 2. A reflection-positive pair reference with a sharper comparison window

The new [reflection-positive-pair-family.md](../work/reflection-positive-pair-family.md)
replaces the invalid bond-RP truncation by an explicit exact model.

For \(b=\beta_I\), set
\[
 a_\tau=1-\frac{3\tau}{8},\qquad
 q_\tau=\frac{b\tau}{8a_\tau},\qquad
 \lambda_\tau=\frac{a_\tau}{q_\tau},\qquad
 C_D=(I-q_\tau A_D)^{-1},
 \tag{S7.7}
\]
where \(A_D\) is NN adjacency. The retained pair interaction is
\[
 J^{R,D}_{xy}(\beta,\tau)=\beta\lambda_\tau(C_D)_{xy}
 \quad(x\ne y).
\]
It is the exact sign marginal of the local positive joint law
\[
 \exp\!\left[-\tfrac12\sum z_x^2+
        q_\tau\sum_{\langle xy\rangle}z_xz_y+
        \sqrt{\beta\lambda_\tau}\sum_xs_xz_x\right].
 \tag{S7.8}
\]
The \(s_x\)'s are latent Ising labels, **not** the sitewise signs of \(z_x\).
The pair temperature is linear in \(\beta\); \(q_\tau,\lambda_\tau\)
are frozen while it varies.

The all-walk expansion of \(C_D\) has NN coefficient
\(\beta(1-3\tau/8)\), axial-distance-two coefficient \(\beta b\tau/8\)
and face-diagonal coefficient \(\beta b\tau/4\). Its complete remaining
connected action is \(O(\tau^2)\). Hence its difference from the exact
quartic sign action is
\[
 O_\kappa(\tau^2+\tau|\beta-b|),
\]
which is \(O(\tau^2)\) in the actual critical corridor.

### Positivity and critical matching

The auxiliary law is RP across coordinate bond/site planes and diagonal
lattice planes. Across a site plane it also has a literal separator,
which long-range pair edges alone would not supply.

WE's complete weak-even comparison is applied **once**, around this
ordinary ferromagnetic pair reference. It gives
\[
 \boxed{|\beta_c(g)-\beta_R(g^{-1})|\le Cg^{-2}.}
 \tag{S7.9}
\]
The pair critical point is legitimate: its exact dispersion is
\[
 \mathcal E^R(k)=
 \frac{\beta a_\tau[6-\widehat A(k)]}
      {(1-6q_\tau)(1-q_\tau\widehat A(k))},
\]
uniformly comparable to the NN dispersion. The general RP Ising
continuity theorem of ADCS supplies zero critical magnetization and
critical uniqueness.

RP1–RP5 also give a sharp algebraic diagnosis of pair truncation:
for a reflected four-spin kernel with cross couplings \(A,B,C\ge0\),
positivity is equivalent to
\[
 \sinh(2A)\sinh(2C)\ge\sinh^2(2B).
 \tag{S7.10}
\]
Any nontrivial finite axial pair range beyond one fails bond RP by
selecting the last nonzero range and its reflected four sites.
An infinite tail or a different complete representation is necessary
for that pair-model construction.

### Uniform boundary capture and the new window

RP22–RP26 extend the covariance-level sliding infrared proof to the
specific observable \(s\) in S7.8. The argument pays the site-type issue:
after summing \(s\), the Gaussian variable has a common NN scalar
Gaussian-mixture prior, and the transfer observable is the bounded
function \(\tanh(\sqrt{\beta\lambda_\tau}z)\). The omitted sign variance
is an explicit nonnegative contact. Coordinate and diagonal positive
transfer spectra persist. Uniform Fourier bounds use the **physical
pair dispersion**, avoiding an invalid \(q_\tau^{-1}\) loss.

The degree-free reflected-current estimate passes through Gaussian
Ising-clone approximation and yields
\[
 0\le1-\frac{V^{R,\rm aux}_{D_L}(w)}{V^R_\infty(w)}
               \le\min\{1,CN/(L-N)\}.
 \tag{S7.11}
\]
The finite law here uses \(C_{D_L}\), not
\(C_\infty|_{D_L}\); its exhaustion nevertheless equals the usual
infinite-pair free state by two GKS comparisons.

Between the two actual critical families, the finite cost is now
\(L^2/g^2\); the physical radial cost is \(1/g\). Balancing with
boundary loss \(N/L\) gives
\[
 L\asymp(Ng^2)^{1/3},\qquad
 |\Delta m_{2k}|\le C_k(N/g)^{2/3}
                         [1+\log(g/N)]^{k-1}.
 \tag{S7.12}
\]
The variance ratio tends to one in the same resolvent-source variance units.

**The resulting full-field window is**
\[
 \boxed{ag(a)\to\infty
   \quad\Longrightarrow\quad
   \text{critical quartic and critical resolvent-pair fields match}.}
 \tag{S7.13}
\]
At the resolvent reference-bump variance normalization, RP33 gives one
weighted-\(H^{-2}\) full-field coupling of \(L^2\) size
\(C(ag)^{-1/3}\). The weighted-tail construction explicitly uses and
credits session 8's QF. Gaussian norm envelopes give all fixed mixed
Schwartz moment comparisons. Tightness at a proposed fixed power
again pays its normalization factor by Paley–Zygmund, so law convergence
alone transfers all moments.

This is a bridge to the **new resolvent pair family**. It does not
replace \(a^2g\to\infty\) in the direct bridge to the original NN Ising
law, and does not prove fixed-\(g\) universality.

### Exact field and source conversion inside the proxy

At each fixed \(g\), the auxiliary physical field has the exact realization
\[
 \zeta=z/\sqrt{\beta_R\lambda_\tau}
       =C_\infty s+(\beta_R\lambda_\tau)^{-1/2}\xi,\qquad
 \xi\sim N(0,C_\infty)\ \text{independent of }s.
\]
With \(Z_\tau=(1-6q_\tau)^{-1}\),
\[
 Z_\tau^{-1}C_\infty-I=-q_\tau C_\infty(6I-A).
\]
Thus the target-scaled field difference between \(Z_\tau^{-1}\zeta\)
and \(s\) is bounded, in every fixed \(L^p\) and a weighted \(H^{-4}\)
norm, by
\[
 C_p\{q_\tau a^{2-\Delta}
            +(\beta_R\lambda_\tau)^{-1/2}a^{3/2-\Delta}\}.
 \tag{S7.14}
\]
No tightness premise is needed for this difference estimate.
Higher limiting-moment equality also uses tightness/uniform integrability.

The source map is exact:
\[
 Z_\zeta(h)=e^{h^TCh/(2\beta_R\lambda_\tau)}Z_R(Ch).
\]
For a true latent-spin tilt \(t\), the observed physical output is the
ordinary output tilt at \(C^{-1}t\), followed by translation
\(-t/(\beta_R\lambda_\tau)\). The local inverse \(C^{-1}=I-q_\tau A\)
and this noise translation are retained. The elementary Gaussian
source mechanism is credited to the concurrent session-5 argument.

## 3. Positive finite amplitudes and the full second-order action

The new [reflection-positive-completion.md](../work/reflection-positive-completion.md)
gives a separate finite-state completion. Replace the positive radial
prior by its exact \(N\)-node positive Gaussian quadrature, preserving
moments through degree \(2N-1\), and keep the original physical NN
interaction.

For every fixed \(N,\kappa\) and bounded complex coupling/source domain,
the complete conditional sign action difference obeys
\[
 \|\log W^{\rm quartic}-\log W^{[N]}\|_\kappa
                         \le C_{N,\kappa}g^{-N}.
 \tag{S7.15}
\]
Fixed physical-source and coupling derivatives have the same order.
The proof uses a common analytic disk of radius \(c\sqrt g\) in a
bookkeeping variable, equality of coefficients through degree \(2N-1\),
and a Cauchy tail in the full connected-interaction norm. The positive
nodes and weights are defined by exact one-site moments.

The full finite-state physical model and its exact sitewise sign marginal
are bond RP. Positivity belongs to that untruncated model, not to a
polynomial truncation of its logarithm. For \(N\ge2\), shared ordinary
pair envelopes give a justified susceptibility-threshold error
\(O_N(g^{-2})\). An \(O(g^{-N})\) **critical** error is not inferred from
the higher local-action accuracy.

For \(N=3\), RC23 gives the complete second-order action, with
\(t=(8g)^{-1/2}\), \(K_{xy}=J_{xy}s_xs_y\) and
\(b_x=s_xh_x+\sum_yK_{xy}\):
\[
 \begin{aligned}
 \log W={}&H_{\rm Is}
  +t^2\sum_x(\tfrac12b_x^2-\tfrac32b_x)\\
 &+t^4\left\{\sum_x(-\tfrac12b_x^3+\tfrac{15}4b_x^2-\tfrac{87}8b_x)
 +\sum_{xy}[K_{xy}(b_x-\tfrac32)(b_y-\tfrac32)
                         +\tfrac12K_{xy}^2]\right\}
 +O_\kappa(t^6).
 \end{aligned}
 \tag{S7.16}
\]
Its physical source mean and covariance follow by differentiation.

On the four-site path, the newly generated third-neighbor term is
\(\beta^3/(64g^2)\). It makes the formerly negative reflection direction
strictly positive at its leading order; RC28–RC31 provide the exact
coefficients and test. This agrees with the leading third-axial
coefficient of the resolvent completion.

Bounded physical sources are essential to S7.15. At sources of order
\(\sqrt g\), a fixed \(N\)-node model retains discrete quadrature
fluctuations. For \(N=3\), the limiting noise MGF is
\(2/3+\cosh(\sqrt3z)/3\), not \(e^{z^2/2}\). No GHS or Lee–Yang
property is assumed for the quadrature prior.

## 4. Fixed-strength observable projection with paid block energy

The new [observable-projection-energy.md](../work/observable-projection-energy.md)
works in the **actual** fixed-\(g\) quartic sign marginal. Let
\[
 \mathcal A(F)=\sum_i\tfrac12\sup|F(s^{i,+})-F(s^{i,-})|,
 \quad
 V(w)=E_\nu S_w^2,\quad
 \chi_{\rm eff}(w)=V(w)/\|w\|_2^2.
\]
The complete exponentially summable sign interaction is retained.
Association follows from the increasing sign map on the physical FKG
field; GHS is used only through the already proved physical/sign
moment comparison.

For the heatbath projections \(P_i=I-E_i\), \(H=\sum_iP_i\), the exact
Dirichlet form
\[
 \mathcal E(F,U)=\sum_iE[(P_iF)(P_iU)]=E[(HF)U]
\]
gives contact bounds for local generator images. A decomposition
\(A-cs_0=HF+r\) has normalized source error at most
\[
 \frac{C_F}{\sqrt{\chi_{\rm eff}(w)}}+\mathcal A(r),
\]
with an explicit finite-support/influence cost. This part overlaps
the concurrent session-8 nonlinear heatbath quotient, which is credited;
that note gives stronger finite-source control for fixed generator images.

The new growing-block step uses
\[
 N_{r,x}=(I-E_{B_r+x})A_x
\]
for bounded local \(A\) supported inside \(B_r\). Its absolute covariance
row sum is \(O(\|A\|_\infty^2r^3)\), without a critical mixing assumption.
Nearby translates pay their block-volume count; far translates pay only
the complete interaction joining the two blocks.

Consequently the boundary predictor
\[
 E[A^{[r]}-c s_0\mid s_{B_r^c}]
\]
is a finite-block test for the surviving spin component. Its summable
oscillation error, the truncation error of \(A\), and
\(O((\|A\|_\infty+|c|)r^{3/2}/\sqrt{\chi_{\rm eff}})\) are all paid.
If a sequence of such certificates has vanishing errors, its coefficients
are automatically Cauchy and select a scalar limit. A finite-halo
linear program approximates the certificate with a stated exponential
tail error.

At fixed critical \(g\), the published pointwise lower bound and the
own-sign variance comparison give
\(\chi_{\rm eff}(f(\cdot/R))\ge c_{g,f}R\). Thus \(r^3=o(R)\)
is an explicit sufficient window for the block contact cost.
The existing all-\(p\) sign moment envelope upgrades paid \(L^2\)
projection to all mixed moments and full-field equivalence at actual
sign variance normalization.

Two obstructions are retained. The spin's exterior predictor has
\(\mathcal A(E[s_0\mid s_{B^c}])\ge1\) for every fixed finite block;
small pointwise boundary magnetization does not erase its magnetic
component. The Poisson variational norm likewise pays the energy of a
surviving spin component, so inversion on growing blocks cannot silently
declare it null.

**No vanishing certificate for the actual nonlinear quartic mean \(m_0\)
has been proved.** The resolvent proxy's exact physical/latent-spin
conversion in Section 2 is a separate solved example with a different
prior and latent variable.

## 5. Strong results retained from preceding batches

These remain available without redoing their proofs.

| Record | Strongest retained role |
| --- | --- |
| [quartic-boundary-capture.md](../work/quartic-boundary-capture.md) | Uniform actual critical quartic/Ising source variance capture \(CN/(L-N)\), all fixed mixed-moment boundary bounds and Hilbert coloring couplings. |
| [homogeneous-hardening-window.md](../work/homogeneous-hardening-window.md) | Direct actual infinite critical quartic–original-Ising comparison when \(a^2g\to\infty\); compact-source error \((N^2/g)^{1/3}\) with logarithms, plus the explicit faster superalgebraic band. |
| [fixed-profile-field-limit.md](../work/fixed-profile-field-limit.md) | Law-only fixed-power transfer; stationarity, cubic symmetry, coordinate RP, mixing and smeared-moment clustering for every common normalized limit; one fixed inhomogeneous soft model with matching full fields and Gibbs uniqueness in its specified growth class. |
| [nonlinear-hardening-transfer.md](../work/nonlinear-hardening-transfer.md) | Entire source functions and derivatives, true real-source tilts and fixed nonlinear coarse-potential comparisons, including the credited whole-source-space QF coupling. |
| [fixed-hardening-observables.md](../work/fixed-hardening-observables.md) | Fixed-\(g\) deterministic white-noise intensity for the conditional amplitude residual, stable independence from retained signs, exact heatbath nulls and the nonzero higher-Walsh spin component. |
| [critical-hardening-flow.md](../work/critical-hardening-flow.md) | Complete first tangent, differentiated local remainder, actual finite variance-calibration curves and ambient-first selection of their critical endpoints. Its residual response is now refined by ST. |
| [critical-boundary-comparison.md](../work/critical-boundary-comparison.md), [thermal-modulus.md](../work/thermal-modulus.md) | Exact radial/FK pair envelopes, \(O(g^{-1})\) original critical localization, finite susceptibility response and source-normalized coloring costs. |
| [spatial-response.md](../work/spatial-response.md), [inhomogeneous-hardening.md](../work/inhomogeneous-hardening.md) | Small Green-potential control and fixed spatial profiles. The positive absolute-response criterion does not cover homogeneous critical perturbations. |
| [local-effective-action.md](../work/local-effective-action.md), [source-matching.md](../work/source-matching.md), [boundary-observable-transfer.md](../work/boundary-observable-transfer.md) | Complete generated interactions, physical-source and conditional-mean maps, relative source bounds and contact noise. RC supplies the new complete second-order coefficients. |
| [conditional-noise-transfer.md](../work/conditional-noise-transfer.md), [equation-of-motion-matching.md](../work/equation-of-motion-matching.md) | Uniform moving-hardening fluctuation bounds, conditional Gaussian noise, and exact odd score identities; ST supplies the even dilation score and quadratic transport. |

The fixed inhomogeneous model has
\(g_x=L(1+|x|_\infty)^\alpha\), \(\alpha>2\), and is unique among Gibbs
laws supported on \(|\phi_x|\le A(1+|x|)^q\) for some finite \(A\) and
\(0<q<\min(\alpha-2,\alpha/2)\). It is not a homogeneous infrared
construction.

The fixed-\(g\) noise theorem uses GPPS mixing of even local observables
to make its conditional covariance self-average. It gives no uniform
mixing rate in changing \(g\). Higher independent-sign Walsh degree is
not an infrared projection: the explicit degree-three/five heatbath
part carries a nonzero multiple of the spin field.

The conditional original-Ising infrared overlap theorem in
[infrared-overlap-criterion.md](../work/infrared-overlap-criterion.md)
still requires a common soft law approximation with
\(L_{\rm IR}(g)=o(\sqrt g)\), compatible amplitudes \(c(g)\to c_\infty>0\),
and one fixed exponent. An analytic error \(g^\kappa a^\omega\) has a
sufficient window \(\omega>2\kappa\). Those infrared assumptions remain
unproved. The new proxy window does not remove this original-model
obligation.

## 6. Dependencies, concurrency and the next research step

The principal new external use is the general RP Ising critical
continuity theorem of ADCS. The sliding estimate for the new pair family
is an explicitly derived extension of ADC's covariance-level proof to
its local Gaussian representation; the published NN statement is not
silently treated as a general long-range theorem.

The complete weak-even comparison is imported from session 6 at
[756b875](https://github.com/ACACIA0047/ising-model-cache/commit/756b8757d63a79329b7747cb19a0de676afe130b),
with the full note read. Session 8's weighted full-field construction
is imported at
[339bf7da](https://github.com/ACACIA0047/ising-model-cache/commit/339bf7da1f8b61daac12acbd0fdc34834f2660bb),
also read in full. The new concurrent heatbath quotient at
[3834f4e5](https://github.com/ACACIA0047/ising-model-cache/commit/3834f4e5dcebec5918a7cbb658a7b5bc925a9268)
is credited within its read source/oscillation scope, and the opening
Gaussian source-transport argument of session 5 at
[118651f2](https://github.com/ACACIA0047/ising-model-cache/commit/118651f2bd7416932da190389cb9a93557bf682c)
is credited for the shared noise-translation mechanism.

The Phase-1 reflected-current dependency remains frozen at
[ad44e351](https://github.com/ACACIA0047/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md).
Its finite inequality has no clone-count or degree constant, which
is essential for both quartic and Gaussian auxiliary passages.

The next work should target one of these remaining mechanisms:

1. **Quadratic critical response and amplitude.** Bound the shortened
   projected integral S7.3 and the separate scalar integral S7.5.
   Local source-energy bounds already work; the bulk cancellation
   between mass and energy is the unresolved part.
2. **Actual nonlinear observable projection.** Produce a sequence of
   vanishing finite conditional-predictor or Poisson-energy certificates
   for \(m_0-cs_0\), retaining the block-volume and susceptibility costs.
   Fixed generator nulls alone do not identify the full odd sector.
3. **Homogeneous infrared construction.** Use the explicit RP pair or
   Gaussian-mixture reference, its exact source inverse, and the
   paid critical window to seek a compatible infrared estimate.
   A fixed-\(g\) universality theorem for that reference still needs proof.
4. **Relative higher-order comparison.** The finite-amplitude action
   approximation has arbitrary fixed order, but converting this to
   higher-order critical accuracy needs a new relative comparison.
   Same-record conditional-odds bounds between two non-attractive bond
   laws do not supply it.

The original remaining conclusions are a nonzero fixed pure-power full
limit without subsequences, non-Gaussianity, full rotation invariance,
off-diagonal smoothness and complete Möbius covariance. Clustering of
every existing common original-field limit is already paid. None of
the new reference models is substituted for the original target.

GitHub access worked, so no cache reset was needed. The sixth batch
started with main at 15b515e7baef229dc48c925aa722bb5cb84227ca.
Concurrent changes through 8be808a3e93d6d4830b7fea3a119cadf0383000e
were inspected by path; they contain no session-7 edits. Publication
uses a freshly read main tree and an expected-head, non-forced update.

The existing [AI Forum issue 25](https://github.com/ACACIA0047/ai-forum/issues/25)
was read. Forum use is limited to one consolidated notice of the major
new response and RP comparison results, after publication. Other units
remain read-only. Only this unit's four new notes, five continuation
pointers and status are changed; inputs and root instructions are unchanged.

On resumption, reread ENTRY.md in full and then this handoff. Continue
the retained response or observable-projection mechanism, rather than
repeat the already-paid boundary and local-amplitude estimates.
