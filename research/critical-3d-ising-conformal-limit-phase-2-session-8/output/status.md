# Direction 8 status: growing-depth laws and a nonlinear observable quotient

Updated: 2026-10-28 (America/Los_Angeles), fifth exploration batch.
The complete unit ENTRY.md and root guide were reread.
Research snapshot: main
`1f531937af2adc23b6327716f3c21a77b242da7f`.

Previous batches:
[05897c0](https://github.com/ACACIA0047/ising-model-cache/commit/05897c0494ea356df13b8359859bce37649d4ac5),
[59bf22b](https://github.com/ACACIA0047/ising-model-cache/commit/59bf22b6ffe6094164139cc7beddfd8183d5ab34),
[f6a4090](https://github.com/ACACIA0047/ising-model-cache/commit/f6a4090f4d374749c4c7fc8757a9da56e3d029e4),
and
[339bf7d](https://github.com/ACACIA0047/ising-model-cache/commit/339bf7da1f8b61daac12acbd0fdc34834f2660bb).
Their seventeen proof notes remain unchanged.

## Current verdict

**The full non-Gaussian conformal-limit proposition, full-law uniqueness,
and strict physical transverse contraction O1 remain open.**

The fourth batch's separately fixed terminal neighborhoods now support
one growing-depth comparison trajectory. For actual critical hardening
with \(g(a)=a^{-3}\), a nested period \(L(a)\to\infty\), chosen in the
inherited finite-period constants, carries a complete relative retained
action, local nonlinear observables, and both actual retained source
experiments. The complete action is reconstructed at the terminal level;
intermediate exponent losses and source-error factors do not accumulate.
The locality norm still changes with the mesh, and no explicit period
growth rate or invariant class for a fixed perturbation is proved.

Two additional advances clarify which microscopic information matters.
A normed family of heatbath contact terms is negligible for finite
nonlinear source experiments. The actual heatbath dynamics gives
explicit growing local smoothing representatives of the original
critical field. In the complete actual quartic sign family, the
mean-matched conditional product approximation has microscopic KL
of order volume/\(g^2\), even after thermal compensation, while its
smooth-source error vanishes already at fixed large \(g\).

A separate theorem controls **all** laws in an all-record conditional
log-odds neighborhood of the original critical law. Its full-field
\(W_1\) modulus is sharp over that entire class and is expressed through
the actual critical magnetic response. It pays the competing laws'
exponential envelopes and does not keep one retained marginal fixed.
It does not identify a power-law magnetic window.

All new results are author derivations with explicit dependencies, not
independently reviewed or formally verified theorems. No literature
priority or numerical certification is claimed.

| Fifth-batch note | New result | Essential scope |
| --- | --- | --- |
| [Growing-period transport](../work/growing-period-transport.md) | Complete terminal relative action, consistent conditional source, and two-way actual retained-law comparison at growing depth | Moving hardening path; finite-period constants determine the depth; own-sign sources |
| [Heatbath observable quotient](../work/heatbath-observable-quotient.md) | Nonlinear contact-source equivalence, growing local representatives, and actual heatbath source transport with total-time cost | A linear observable quotient; no multiplication closure or spatial RG contraction |
| [Calibrated source response](../work/calibrated-source-response.md) | Sharp conditional product KL scale, complete-family Fisher lower bound, and an all-real-source error with an extra \(g^{-1}\) | Actual sign kernel with the exact retained prior; amplitude sources require the separate radial interface |
| [Magnetic defect window](../work/magnetic-defect-window.md) | Sharp full-field stability for uniform conditional defects, all-moment/source transfer, and a true retained-law application | Original critical pair reference; threshold is stated in its magnetic response M |

## 1. A complete action/source comparison at growing depth

Let \(H_I\) be the original critical nearest-neighbor action and
\(H_g^{\rm s}\) the **complete** sign action of the quartic model at
its own critical coupling. The existing hardening expansion gives
\[
 H_g^{\rm s}=H_I+\Phi_g,\qquad
 \|\Phi_g\|_{\kappa,\mathrm{diam}}\le C_0/g.
 \tag{S5.1}
\]
All remainder terms and the actual critical shift are included.

Take a retained set \(P\supset L\mathbb Z^3\). Removing one or two
specified retained sites still leaves a translate of
\(2L\mathbb Z^3\) pinned. RT's complete multispin comparison on that
hidden graph therefore controls the true retained one-site means.
The finite-energy reserve converts their finite difference into
relative conditional log odds
\[
 \|q_{g,y}-q_{I,y}\|_\infty\le a_L C_0/g,\qquad
 \operatorname{osc}_z(q_{g,y}-q_{I,y})
       \le b_L(C_0/g)e^{-c_L|y-z|_1}.
 \tag{S5.2}
\]
This applies uniformly over every retained record once \(C_0/g\)
is below the explicit RT threshold at period \(2L\).

### Every generated interaction is retained

GP10--GP14 construct the exact relative interaction using a
lexicographic vacuum telescope and all spatial shells. The shell
bounds are summable:
\[
 \|\Psi_{y,r}\|_\infty
 \le b_L(C_0/g)(24r^2+2)e^{-c_Lr},\qquad r\ge1.
\]
There are at most \((2r+1)^3\) anchors whose support contains a
fixed site, and the support diameter is at most \(2r\). Hence
\[
 \boxed{
 \|\Psi_{g,P}\|_{\lambda_L,\mathrm{diam};P}\le D_LC_0/g,
 \qquad \lambda_L=\alpha_L/16>0.
 }
 \tag{S5.3}
\]
Compatibility of the exact log odds identifies every local energy
difference, and spin-flip symmetrization makes the interaction even.
The construction represents the actual relative retained
specification. It does not select a vacuum Gibbs state or infer
uniqueness of the strong retained law.

For \(P=A\mathbb Z^3\), the coarse diameter exponent is
\(\lambda_L/\|A^{-1}\|_{\infty\to\infty}\), with the same norm
bound. Applying the construction directly to the terminal marginal
avoids repeated losses of the intermediate interaction exponent.

### The same terminal level carries the full observable and source

At pressure normalization \(b_a=P_I^{-1}(a^3)\), use
\(\mathcal H=\mathcal H_4=\{f:\langle z\rangle^4f\in H^2\}\).
For the Ising and actual own-sign fields, define
\[
 M_{a,j,P}=E_j[\Phi_{a,j}\mid\sigma_P],\qquad
 \Gamma_{a,j,P}(f)=\log K_{j,P}e^{\Phi_{a,j}(f)}.
\]
The conditional source is retained in its exact nonlinear form:
\[
 \Gamma_{a,j,P}(f)=M_{a,j,P}(f)+R_{a,j,P}(f),\qquad
 0\le R_{a,j,P}(f)\le C H_Lb_a^2a^{-3}\|f\|_{\mathcal H}^2,
 \tag{S5.4}
\]
and
\[
 \|\Phi_{a,j}-M_{a,j,P}\|_{L^p(\mathcal H^*)}
       \le C_p\sqrt{H_L}\,b_a a^{-3/2}.
 \tag{S5.5}
\]
Nested conditional means form a reverse martingale; exponentiated
conditional sources compose by the exact tower identity. These costs
are charged once at the terminal level.

Project the QF coupling onto the two actual retained records. GP24
pays both conditional residuals before comparing the predictors.
The resulting source-independent Bayes channels compare the exact
retained source experiments in both directions, with
\[
 \begin{split}
 t_{a,g,L}&=(a^2g)^{-1/6}
       +\sqrt{H_L}\,b_a a^{-3/2}+H_Lb_a^2a^{-3},\\
 \mathrm{TV\ error}&\le C_rt_{a,g,L},\\
 \mathrm{symmetric\ KL\ error}
     &\le C_rt_{a,g,L}^2
              e^{C_r\sqrt{\log(e/t_{a,g,L})}}.
 \end{split}
 \tag{S5.6}
\]
These are the two true retained priors with their own exact sources,
not a common-prior replacement. The Bayes channels can remain nonlocal.

The common-source actual bracket is also controlled:
\[
 \sup_{\|f\|\le r}
 |\log\nu_{g,P}e^{\Gamma_{g,P}(f)}
             -\log\nu_{I,P}e^{\Gamma_{g,P}(f)}|
 \le C_r[(a^2g)^{-1/6}+(J_L+C_{3,L})C_0/g].
 \tag{S5.7}
\]
This extends TE's first-parity NF32 conclusion to every admitted
terminal depth. The physical-amplitude source correction remains
the separate QF/TE radial estimate, \(O_r(g^{-1/2})\).

### An admissible all-real-mesh schedule

Take \(L_j=2^j\), and a nondecreasing finite envelope \(W_j\ge2^j\)
containing every threshold reciprocal, locality reciprocal, and
action/source constant used up to level j. Set
\[
 g(a)=a^{-3},\qquad
 j(a)=\max\{j:W_j\le a^{-1/4}\},\qquad L(a)=2^{j(a)}.
 \tag{S5.8}
\]
Then \(j(a),L(a)\to\infty\) on all real meshes. GP35 gives:

| Quantity | Bound on this schedule |
| --- | --- |
| Complete relative retained action, in the declared changing norm | \(C a^{11/4}\) |
| Conditional full-field \(L^p\) error | \(C_pa^{5/8}\) |
| Actual retained source TV and common-source bracket | \(C_ra^{1/6}\) |
| Transported symmetric KL | \(C_ra^{1/3}e^{C_r\sqrt{\log(1/a)}}\) |
| Physical range of a localized conditional predictor | \(O(a^{3/4}\log(1/a))\) |
| Actual-law error from regrouping into coarse density, per fixed smooth source | \(O(a^{3/4})\) |

The local predictors are odd bounded functions of the nearby retained
record. Their physical range tends to zero. The coarse observable
contains the exact pressure-normalization ratio and is not identified
with a scalar spin times a fixed amplitude.

HF18--HF19 already supplied a qualitative unperturbed predictor diagonal.
The new work includes the complete nonlinear relative action and actual
cross-model retained experiments. The HF mass constants still lack the
period dependence needed for an explicit formula such as
\(L(a)=c\log(1/a)\). This is a moving comparison trajectory, not a
uniform invariant neighborhood for one fixed nonzero perturbation.

## 2. A nonlinear observable quotient and actual local smoothing

Let \(q_x=E(\sigma_x\mid\sigma_{x^c})\) and
\(\eta_x=\sigma_x-q_x\). For bounded \(B_x\) independent of
\(\sigma_x\), define \(N_x=B_x\eta_x\). HO4 records a uniform
coefficient bound M and both row and column sums of its half-oscillations.
Together with the complete specification's finite influence sums,
these give a finite constant \(C_B\), with no requirement that the
original model satisfy Dobrushin contraction.

Exact conditional integration by parts under an arbitrary finite tilt
gives the nonlinear bounds
\[
 \begin{split}
 |\log\mu e^{S+tN_w}-\log\mu e^S|
   &\le |t|a(S,w)+\tfrac12t^2v(w),\\
 D_{\rm sym}(\mu_S,\mu_{S+tN_w})
   &\le2|t|a(S,w)+t^2v(w),\\
 a(S,w)&=M\sum_x|w_x|\delta_xS,\qquad
 v(w)=MC_B\|w\|_2^2.
 \end{split}
 \tag{S5.9}
\]
For a local-observable source with bounded oscillation sums,
\(a(S_h,w)\le ML_O\|w\|_2\|h\|_2\).

Thus replacing an odd density \(O_x\) by
\(O_x+tB_x\eta_x\), with even \(B_x\), changes a bounded physical
source experiment by \(O(c_a^2a^{-3})\) in log-MGF and symmetric
KL, and changes its full field by \(O(c_a a^{-3/2})\) in \(L^2\).
The law and all-moment transfer retain the stated baseline envelopes.
For bounded translation-covariant coefficients of growing radius
\(R_a\), a sufficient condition is
\[
 c_a^2a^{-3}(1+R_a)^3\to0.
 \tag{S5.10}
\]
At pressure normalization \(R_a=o(a^{-1/2})\) suffices.

This is a **linear** quotient. The exact identity
\[
 C_x\eta_x=(C_x^{(0)}-q_xC_x^{(1)})\eta_x
              +C_x^{(1)}(1-q_x^2)
 \tag{S5.11}
\]
for \(C_x=C_x^{(0)}+\sigma_xC_x^{(1)}\) shows why multiplication
does not preserve it. In particular
\(E(\sigma_x\eta_x)=E(1-q_x^2)>0\). Squaring or multiplying a
null term can create a genuine action or observable contribution.
HO25 keeps the paired action/source Ward identity explicit; a null
pair is not a small microscopic Fisher score.

### A growing smoothing kernel on the actual critical law

For the rate-one heatbath semigroup
\(P_t=e^{t\mathcal L}\), \(\mathcal L=\sum_x(E_x-I)\),
reversibility and its Dirichlet form give
\[
 \begin{split}
 E\big[(X_h(\sigma(t))-X_h(\sigma(0)))^2\big]&\le2t\|h\|_2^2,\\
 D_{\rm sym}(\mu_hP_t,\mu_h)&\le
 2t e^{2\|h\|_\infty}
 \frac{(\mu e^{2X_h})^{1/2}}{\mu e^{X_h}}\|h\|_2^2 .
 \end{split}
 \tag{S5.12}
\]
No spectral gap or critical time-mixing input is assumed.
On pressure-normalized source balls the second line is
\(C_rt b_a^2a^{-3}\). The full-field temporal displacement is
\(C\sqrt t\,b_a a^{-3/2}\).

The nonlinear conditional-mean representative \(Y=P_tX_h\) has
\[
 0\le\log\mu e^{X_h}-\log\mu e^Y\le C_rt b_a^2a^{-3},
 \qquad D(\mu_{X_h}\Vert\mu_Y)\le C_rt b_a^2a^{-3}.
 \tag{S5.13}
\]
Only the displayed KL orientation is asserted for this deterministic
source replacement. The actual dynamical-kernel estimate S5.12 is
symmetric.

Choose \(t(a)=a^{-\gamma}\), \(0<\gamma<1\), and localize
\(P_t\sigma_x\) at radius \(100t\). A Poisson influence-path sum
makes the cutoff error exponentially small. These bounded local odd
densities have vanishing physical range and field error
\(O(a^{3/4-\gamma/2})\); their log-MGF/directed-KL error is
\(O_r(a^{3/2-\gamma})\).

HO37 gives exact arbitrary-depth composition:
\(\mathcal G_t(F)=\log P_te^F\) composes with total time
\(T=\sum t_j\), and \(\mu e^{\mathcal G_T(F)}=\mu e^F\).
All costs depend on T, not the number of stages. The actual prior
stays invariant under this temporal operation. This supplies local
representatives of its observable content, not a comparison across
physical Ising scales or a proof of uniqueness.

The simple heatbath residual, higher-Walsh relation, and one-site
Ward identity were already in session 7 FH and this unit PS.
The finite nonlinear quotient, normed growing family, and dynamical
estimates are the new derivations.

## 3. The actual hardening family separates microscopic and source costs

At any \(\beta\) in a fixed positive compact interval and sufficiently
large g, the complete quartic sign action conditioned on parity has
hidden pair couplings
\[
 J_{ij}=\frac{\beta^2}{8g}n_{ij},
 \tag{S5.14}
\]
where \(n_{ij}\) counts common retained neighbors, and a complete
\(O(g^{-2})\) remainder. Its all-field influence row is \(O(g^{-1})\).
The positive pair reference has conditional distance-two covariance
at least \(c/g\); comparison pays the whole remainder at
\(O(g^{-2})\), so the lower bound survives for the actual kernel.

Let \(K^\eta\) be that true hidden law and
\(Q^\eta=\bigotimes_iK_i^\eta\) the product of its exact one-site
marginals. For a cubic hidden window W with a positive-density
matching \(\mathcal M\) of distance-two pairs,
\[
 \boxed{
 c|\mathcal M|g^{-2}
 \le D(K_W^\eta\Vert Q_W^\eta)
 \le C|W|g^{-2}.
 }
 \tag{S5.15}
\]
The lower bound holds for every conditional product decoder; the
exact means minimize its forward KL. It survives an arbitrary
change of retained prior in the joint comparison by the entropy
chain rule. An explicit centered-pair statistic gives
\[
 \|K_W^\eta-Q_W^\eta\|_{\rm TV}
       \ge1-\frac{Cg^2}{|\mathcal M|}.
 \tag{S5.16}
\]
Thus at fixed large g the complete microscopic conditional laws
are distinguishable on growing windows, and the infinite
mean-matched joint laws are mutually singular.

The same decoder nevertheless obeys the **all-real-source** estimate
\[
 |\log K^\eta e^{h_I\cdot\sigma}
          -\log Q^\eta e^{h_I\cdot\sigma}|
       \le Cg^{-1}\|h_I\|_2^2.
 \tag{S5.17}
\]
CR29--CR32 prove this through effective marginal log odds and
the off-diagonal pin-influence resolvent; no small-source expansion
or source-variance lower bound is used. Its pointwise record scope
allows any common retained prior and any retained source.

For \(h_x=c_af(ax)\), S5.17 is
\(O_f(g^{-1}c_a^2a^{-3})\). A common-record, conditionally independent
coupling has full-field \(L^2(\mathcal H_4^*)\) discrepancy
\(O(c_a a^{-3/2})\). At pressure normalization these rates are
\(O(g^{-1}a^{3/2})\) and \(O(a^{3/4})\). Both vanish even at fixed
large g. The retained prior remains exact and strong.

### Thermal calibration cannot erase this microscopic sector

At the hard endpoint, the conditional innovation expansion of the
actual leading hardening score has a degree-two part
\[
 Z^\eta=\sum_{\{i,j\}}\frac{\beta^2n_{ij}}8
             (\sigma_i-m_i)(\sigma_j-m_j).
\]
The nearest-neighbor energy is only linear in the hidden spins.
Orthogonality of centered monomials under the parity product kernel
therefore gives a positive \(c|\mathcal M|\) squared-norm lower
bound after **any** scalar thermal compensation, retained score,
and conditional linear score have been subtracted. CR44 identifies
one half this norm as the finite-graph entropy curvature of the
optimal product replacement, including the complete remainder.
Expanding about the current \(\beta(g)\) requires no derivative
of \(\beta_c(g)\).

This is an actual physical-family obstruction to treating
microscopic Fisher information as the observable norm. It is not
an obstruction to O1 itself: S5.17 shows that this particular
information sector is negligible for physical smooth sources.
The retained even critical response remains uncontrolled.

## 4. A sharp full-law window for conditional errors

Let \(\nu_a\) be any law with uniformly positive finite-volume
conditionals and
\[
 \left|
 \frac12\log\frac{\nu_a(\sigma_x=+1\mid\eta)}
                      {\nu_a(\sigma_x=-1\mid\eta)}
       -\beta_c\sum_{y\sim x}\eta_y
 \right|\le\epsilon_a
 \tag{S5.18}
\]
for every site and record. Every Gibbs phase of a complete perturbation
with \(\sup_x\sum_{S\ni x}\|\Phi_S\|\le\epsilon_a\) is admitted.
No association, translation invariance, or uniqueness is imposed on
the perturbed law.

A common-uniform heatbath construction puts both \(\nu_a\) and
the original law between the reference pair models at fields
\(-\epsilon_a\) and \(+\epsilon_a\). Consequently the per-site
disagreement is at most \(2M(\epsilon_a)\), and
\[
 \boxed{
 W_1(\Phi_a^{\nu_a},\Phi_a^{\mu_0};\mathcal H_4^*)
 \le C\omega_a,\qquad
 \omega_a=c_a a^{-3}M(\epsilon_a).
 }
 \tag{S5.19}
\]
This is a whole-configuration coupling fixed before the source.

The competing laws' envelopes are proved separately: stochastic
domination, a positive/negative source split, and DSS on the two
reference pair laws give a scalar Gaussian envelope. Summing Hilbert
coordinates yields
\[
 \|\Phi_a^{\nu_a}\|_{L^p(\mathcal H_4^*)}
      \le C\sqrt p(d_a+\omega_a),\qquad
 d_a=c_a\sqrt{v_a}.
 \tag{S5.20}
\]
At bounded \(d_a\) and \(\omega_a\to0\), all mixed moments match.
For bounded sources, log-MGF, two-way transported TV/symmetric KL,
and the naturally tilted fields' \(W_1\) are at most
\[
 C_r\omega_a
           e^{C_r\sqrt{\log(e/\omega_a)}}.
 \tag{S5.21}
\]
The usual Bayes channels retain their actual priors.

At pressure normalization,
\[
 \omega_a\asymp M(\epsilon_a)/M(b_a).
 \tag{S5.22}
\]
The actual model with homogeneous field \(+\epsilon_a\) attains
a matching mean-based \(W_1\) lower bound. Thus
\(\omega_a\to0\) is necessary and sufficient for uniform full-field
\(W_1\) convergence over the **whole** S5.18 class. It is only a
sufficient condition on smaller even, critically retuned classes.
No unproved power law for M is inserted.

An explicit threshold in these quantities is
\(\epsilon_*(a)=M^{-1}(r(a)M(b_a))\), for any chosen
\(r(a)\downarrow0\). It gives a prescribed field error \(O(r(a))\)
on all real meshes. The threshold is not a proved polynomial in a.

MD23--MD26 also cover spatially varying defects and small complete
perturbations of an exact original retained action, lifted to the
same original spins. The latter controls two true retained marginals
with their common exact conditional source. It cannot be applied
using only the difference between two arbitrary strong cores.
For actual hardening, its condition \(M(C/g)/M(b_a)\to0\) does not
replace the stronger explicit QF/TE window \(a^2g\to\infty\).

## 5. Earlier results retained and updated structural inputs

The fourth-batch actual-law result remains
\[
 \max_{Y\in\{\Phi_{a,g},\Phi_{a,g}^{\rm s}\}}
 \|Y-\Phi_{a,I}\|_{L^2(\mathcal H_q^*)}
       \le C_qd_a(a^2g)^{-1/6},\qquad q\ge7/2.
 \tag{S5.23}
\]
Its reflected-boundary and FK bridge inputs are session 7's.
The fixed-space quantitative interface is QF. At pressure
normalization d_a is bounded; at original variance normalization
it equals one. Fixed-power law tightness bounds d_a by GHS and
Paley--Zygmund, so convergence in law alone transfers with all
mixed Schwartz moments. The theorem does not construct that limit.

The complete retained expansion RA also remains:
\[
 V_g^{\rm ret}-V_I^{\rm ret}
 =\left(\beta_g-\beta_I-\frac{3\beta_I}{8g}\right)T_R
       +\frac{\beta_I^2}{16g}Q_R+\mathcal E_g,\qquad
 \|\mathcal E_g\|_{\kappa/14}\le Cg^{-2}.
 \tag{S5.24}
\]
Its local action remainder is not a critical source-response estimate.
The new Fisher result does not determine the thermal projection of
\(Q_R\), the derivative of the range-two critical surface, or O1.

| Earlier proof group | Result still used | Scope retained |
| --- | --- | --- |
| [QF](../work/quantitative-full-law-coupling.md), [TE](../work/true-law-source-experiments.md) | Actual full-field coupling, complete source experiments, and original NF32 bracket | Cross-model at one mesh; no original scale-Cauchy theorem |
| [RA](../work/complete-retained-action.md), [RT](../work/robust-terminal-kernels.md) | Complete nonlinear action map, quadratic remainder, and fixed-period robust kernels | GP extends one moving trajectory; period-uniform strong-law evolution remains open |
| [CT](../work/compensated-thermal-score.md), [NF](../work/nonlinear-fiber-comparison.md), [PS](../work/physical-score-transport.md), [RS](../work/rescaled-source-flow.md) | Complete first-parity neighborhood, explicit physical tangents, odd source density, actual-law averaged mesh estimates | Action and observable are separate outputs; no critical basis is inferred from parity or locality |
| [ST](../work/surface-source-transport.md), [OC](../work/observable-channel-flow.md) | Weak-tail source-gradient gain; untuned phase obstruction; subarea records with source equivalence | Same-core or true-prior hypotheses remain; observation sufficiency is not contraction |
| [LI](../work/local-information-flow.md), [AN](../work/anchor-noise-threshold.md) | Conditional-noise comparison and exact scalar-anchor threshold | Representation results; not a target counterexample |
| [RT-record](../work/record-transport.md), [AM](../work/adaptive-mode-budget.md), [EM](../work/entropy-mode-transport.md), [IA](../work/infrared-average-coordinates.md) | Record derivatives, reference modes under information budgets, credited geometric coordinates | No global thermal closure follows from local or information-budget estimates |
| [OQ](../work/observable-quotient.md) | Exact source-preserving cross-law isometry, changing-kernel term, and unrestricted finite-rank obstruction | Genuine physical rescaling and a closed physical tangent class remain necessary |

### Clustering of existing limits is no longer an entirely open item

Session 7's latest
[fixed-profile-field-limit.md, §6 at the research snapshot](https://github.com/ACACIA0047/ising-model-cache/blob/1f531937af2adc23b6327716f3c21a77b242da7f/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/fixed-profile-field-limit.md)
was read at its full structural-proof scope. FP40--FP46 prove
translation/cubic/spin-flip invariance, translated coordinate reflection
positivity, moment regularity, and spatial mixing of every existing
variance-normalized field limit. A relative \(C/|b|\) covariance bound,
followed by association and cylinder approximation, gives smeared
polynomial clustering. At bounded d_a the same proof covers an existing
fixed-power limit. This is adopted exploratory work with its stated
MMS/sliding-infrared dependencies, not a new session-8 result.

Session 5's latest actual cube-product counterfamily GT27--GT43 was
also read: small entropy/Fisher densities and even eventual exactness
on every fixed window can coexist with collapse of growing critical
fields. The MD hypothesis is a uniform conditional defect with an
explicit magnetic-scale budget, not one of those weak density bounds.
No assertion is made that session 5's actual local-action approximants
satisfy this stronger hypothesis.

## 6. The next actual-model gates

1. **Construct the physical observable projection.** HO supplies a
   finite nonlinear null class and its multiplication correction.
   Determine the spin component and complement of the actual odd
   conditional density modulo this class. High odd polynomial degree
   is not an irrelevance criterion. The dimension and closure of the
   quotient are unknown.

2. **Control the strong rescaled retained law.** GP supplies a complete
   relative action along one shrinking-perturbation trajectory, with
   consistent growing depth. It does not prove a compact invariant
   class for the strong Ising marginal or for a fixed nonzero
   perturbation. A successful estimate must follow the exact pressure
   ratio and nonlinear coarse observable, not silently replace them
   by a scalar coordinate.

3. **Control the thermally projected critical response.** CR proves
   that one microscopic Fisher sector survives all thermal
   compensation and is nevertheless source-negligible. The retained
   even score in S5.24 remains the relevant unresolved response.
   Session 7's calibrated-response integral is not bounded to zero by
   these results.

4. **Quantify the admissible period or magnetic window.** GP's depth is
   chosen in finite HF constants; MD's defect threshold is chosen in
   the actual M. A usable quantitative law for either would strengthen
   the conditional closure. Their currently different hypotheses may
   not be identified.

5. **Compare successive physical scales of the same Ising law.**
   Neither a model comparison at one mesh nor a stationary temporal
   smoothing gives a scale-Cauchy mechanism. O1 still needs constructed
   critical projections, a uniform strict margin, nonlinear control,
   and entry of the original trajectory into the declared class.

The soft infrared construction and its compatibility with a moving
hardening path remain separate tasks. The newer session-7 overlap
criterion states sufficient uniformity; that infrared input is not
assumed here.

## 7. Full target ledger

| Required part of input/problem.md | Current status |
| --- | --- |
| Fixed \(\Delta_\sigma\in(1/2,1)\) and fixed nonzero pure-power amplitude | No existence or amplitude theorem |
| Full real-mesh convergence in \(\mathcal S'\), without extraction | No same-model scale-Cauchy or uniqueness mechanism |
| All mixed Schwartz moments at that normalization | Transfer and uniform-integrability mechanisms are available; target convergence is not proved |
| Non-Gaussian limiting law | No new positive macroscopic fourth-defect lower bound |
| Full scalar OS axioms, including clustering | Existing limits have the adopted symmetry/RP/regularity and smeared clustering properties above; the full joint requirement remains incomplete |
| Smooth separated-point correlations and exact normalized two-point power | Not identified |
| Full Möbius covariance, including special conformal maps | No conformal lifting theorem |

No result here refutes the fixed-model joint proposition.

## 8. Provenance, publication, and resumption

The fifth-batch starting main head is
1f531937af2adc23b6327716f3c21a77b242da7f.
GitHub access worked normally; no cache reset was needed. Publication
uses the latest nonconflicting main tree and an expected-head,
non-forced update, preserving concurrent units.

The new notes record every adopted dependency at its use. In particular:

- GP retains the exploratory HF13 mass input and RT's complete
  multispin comparison, including their period dependence. It credits
  HF's earlier unperturbed diagonal.
- HO credits session 7 FH's simple residual/Walsh result and this
  unit PS's existing source Ward identity.
- CR uses the complete session-7 hardening action and session-6
  restatement, including every second-order remainder term. It does
  not import reflection positivity into the truncated pair family.
- MD uses the published critical uniqueness/continuity theorem of
  Aizenman--Duminil-Copin--Sidoravicius and Ding--Song--Sun's
  reference pair-model comparison. The perturbed-law arguments are
  derived in the note.

Three contributors developed GP, HO, and CR; the lead developed MD
and integrated the actual-law handoff. No inherited proof audit or
numerical certificate was rerun. Scope checks of newly written
arguments do not constitute an independent review.

This batch adds four proof notes and updates only this unit's README
and status. Root instructions, ENTRY, inputs, shared navigation, other
units, and the seventeen earlier notes remain untouched. The AI Forum
is used only for a single update of the existing result thread after
publication, covering consequences relevant to other units.

On resumption, reread ENTRY.md in full and this status. Continue from
GP9--GP15/GP24--GP36, HO10--HO17/HO25--HO37,
CR22--CR44, and MD17--MD26. The paid steps are now the moving
growing-depth comparison, nonlinear null-source control, the actual
conditional entropy/source separation, and a sharp magnetic-defect
criterion. The outstanding issue is a closed physical critical
projection and strong-law evolution under spatial rescaling.
Do not repeat completed conditional-noise, trace, source-jet,
or generic observation calculations without a new mathematical reason.
