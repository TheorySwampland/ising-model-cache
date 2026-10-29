# Direction 8 status: actual-law source comparison and finite nonlinear blocking

Updated: 2026-10-28 (America/Los_Angeles), fourth exploration batch.
The complete unit ENTRY.md and root guide were reread on resumption.
Research snapshot: main
25ae21286e9a5065ea943f6226ae63ccbe300daf.

Previous batches:
[05897c0](https://github.com/ACACIA0047/ising-model-cache/commit/05897c0494ea356df13b8359859bce37649d4ac5),
[59bf22b](https://github.com/ACACIA0047/ising-model-cache/commit/59bf22b6ffe6094164139cc7beddfd8183d5ab34),
and
[f6a4090](https://github.com/ACACIA0047/ising-model-cache/commit/f6a4090f4d374749c4c7fc8757a9da56e3d029e4).
Their thirteen proof notes remain available.

## Current verdict

**The full non-Gaussian conformal-limit proposition, full-law uniqueness,
and strict transverse contraction O1 remain open.**

A concrete gap from the third batch is now paid in a specified window.
Using session 7's new actual homogeneous critical hardening bridge,
the two true retained marginals in NF32 have source log-MGF difference
\(O((a^2g)^{-1/6})\) whenever \(a^2g\to\infty\), on the declared
pressure-normalized source balls. The physical/sign source mismatch is
included. This comparison no longer holds one retained law fixed.

The model-comparison window itself and its reflected-boundary/FK
ingredients were proved in session 7. This batch strengthens the
interface to a quantitative coupling of the full fields in a fixed
Hilbert space, two-way comparison of entire bounded source experiments,
and control of the actual retained bracket. It does not claim the
existing hardening bridge as a direction-8 discovery.

There is also progress on a second actual conditional transformation.
A complete retained-action expansion exposes the thermal and \(Q_R\)
coefficients with a local-norm \(O(g^{-2})\) remainder. An overlapping
block-coupling argument gives a finite multispin neighborhood at every
fixed terminal period, including a diameter-norm version that can
accept the generated coarse perturbation. The constants depend on
that period; this is not a uniform infrared invariant class.

All new claims are author derivations with explicit dependencies.
They are exploratory, not independently reviewed or formally
verified, and no literature-priority or numerical-certification claim
is made.

| Fourth-batch note | New result | Essential scope |
| --- | --- | --- |
| [Quantitative full-law coupling](../work/quantitative-full-law-coupling.md) | One source-independent coupling of the actual Ising, physical quartic, and own-sign fields has fixed-space \(L^2\) error \(C d_a(a^2g)^{-1/6}\) | Adopts session 7's critical boundary and finite FK inputs; compares models at one mesh |
| [True-law source experiments](../work/true-law-source-experiments.md) | Uniform source log-MGF/TV bounds, a nearly linear symmetric-KL modulus, tilted-field \(W_1\) control, and the actual NF32 bracket | Pressure normalization and \(a^2g\to\infty\); Bayes kernels retain the full zero-source priors |
| [Complete retained action](../work/complete-retained-action.md) | Complete analytic parity map with a quadratic remainder; actual retained hardening expansion through order \(g^{-1}\) | A local interaction-norm result; no critical response bound for the remainder or calibration of \(Q_R\) |
| [Robust terminal kernels](../work/robust-terminal-kernels.md) | All-record finite multispin neighborhoods at fixed terminal period, finite source transport, and exact second-step lifting | Adopts HF13 for the original pinned graph; thresholds and decay constants depend on period |

## 1. A quantitative coupling of the two actual critical models

Let \(\mu_I\) be the prescribed critical nearest-neighbor Ising free
state. Let \(\mu_g\) be the homogeneous quartic free state at its own
critical coupling \(\beta_c(g)\), for potential \(g(\phi^2-1)^2\).
Fix \(f_0\ge0\), smooth and compactly supported, with \(f_0\ge1\)
on \([-2,2]^3\), and set
\[
 v_a=E_{\mu_I}\left(\sum_x f_0(ax)\sigma_x\right)^2,\qquad
 d_a=c_a\sqrt{v_a},\qquad \tau=a^2g.
 \tag{S4.1}
\]
Here \(c_a>0\) is the same normalization for both models; no
g-dependent amplitude is introduced.

For
\[
 \mathcal H_q=\{f:\langle z\rangle^qf\in H^2(\mathbb R^3)\},
 \qquad q\ge7/2,
\]
QF4--QF6 prove a coupling of full configurations, selected before
a test function, such that
\[
 \boxed{
 \max_{Y\in\{\Phi_{a,g},\Phi_{a,g}^{\rm s}\}}
 \|Y-\Phi_{a,I}\|_{L^2(\mathcal H_q^*)}
 \le C_qd_a\tau^{-1/6}.
 }
 \tag{S4.2}
\]
The own-sign field is the actual sign pushforward of the physical
quartic sample. Its physical/sign discrepancy is at most
\(C_qd_ag^{-1/2}\) in the same \(L^2\) norm. All three marginal
fields have a uniform quadratic exponential norm envelope at scale
\(d_a\). A single coupling works for the whole source space,
every fixed moment order, and all choices of the common scalar
normalization.

### Why the fixed-space rate follows in the original window

The new use of the inherited boundary inequality is explicit.
For Hilbert coefficient envelope
\(u_x=Cc_a\langle ax\rangle^{-q}1_{\Lambda_N}\),
its total mass is \(O(c_aa^{-3})\), independent of N. The reflected
bound costs at most
\[
 12\left(\sum_xu_x\right)^2G_g(2(L-N)e_1).
\]
Normalize the sliding infrared estimate at
\(n=\lfloor a^{-1}\rfloor\), where the fixed \(f_0\) variance is
at least \(c n^3\chi_n(g)\). This gives
\[
 G_g(se_1)\le C\,\frac{V_g(f_0(a\cdot))}{s n^5},\qquad s\ge n.
\]
Using session 7's unit-scale variance ratio, the boundary squared
norm cost is therefore at most \(C d_a^2/[a(L-N)]\).

Choose
\[
 L=\lceil(g/a)^{1/3}\rceil,\qquad N=\lfloor L/2\rfloor .
 \tag{S4.3}
\]
The boundary cost and the finite-box FK comparison cost \(L^2/g\)
are both \(O(\tau^{-1/3})\). The tails in the fixed weighted space
are \(O(d_a(aN)^{3-q})\) in \(L^2\), which are no larger than
\(O(d_a\tau^{-1/6})\) for \(q\ge7/2\).
Gluing the two fresh free-box couplings and the middle comparison
preserves both prescribed infinite critical marginals.

The Hilbert radial extension uses the existing scalar conditional
mean estimate coordinate by coordinate, the conditional covariance
operator, and nonnegative sign correlations. The Gram sum removes
any dimension factor. At pressure normalization, a separate
elementary proof uses the existing one-site radial quadratic
exponential tail and requires no independence of radii.

The reflected boundary mechanism, the finite FK sandwich, and the
critical shift are inherited session-7 inputs with their explicit
Phase-1 and published dependencies. They have not been independently
rechecked or relabeled as new theorems here.

### Normalizations and consequences

At original pressure normalization \(c_a=b_a=P_I^{-1}(a^3)\),
the prior original-law envelope gives \(d_a\le C\). At original
variance normalization \(c_a=v_a^{-1/2}\), \(d_a=1\).
Thus S4.2 gives an unconditional fixed-space rate in both
normalizations, throughout \(a^2g\to\infty\).

QF30 controls every fixed \(L^p\) norm under the same coupling.
Product telescoping and the marginal Gaussian envelopes give
\[
 \left|E\prod_{j=1}^mY(f_j)
       -E\prod_{j=1}^m\Phi_{a,I}(f_j)\right|
 \le C_{m,q}d_a^m\tau^{-1/6}
                  \prod_{j=1}^m\|f_j\|_{\mathcal H_q}.
 \tag{S4.4}
\]
At bounded \(d_a\), compact containment is proved by a stronger
weighted negative Sobolev space, not inferred merely from a bounded
second moment in the stated space.

For trial fixed-power fields \(c_a=c a^{3-\Delta}\),
tightness of either physical field family alone bounds \(d_a\).
Indeed GHS and Paley--Zygmund give
\[
 EX^4\le3(EX^2)^2,\qquad
 P(|X|\ge\sqrt{EX^2/2})\ge1/12
\]
for the nonnegative \(f_0\) evaluation. Tightness forces its variance
to remain bounded, and the proved variance ratio transfers that
bound to the other model. Consequently convergence in law on either
side transfers with all mixed Schwartz moments; a separate
moment-convergence premise is unnecessary. This is conditional on
existence of the fixed-power limit and constructs neither its
exponent nor amplitude.

Without any target-variance premise, \(v_a\le Ca^{-5}\) gives
\[
 \|Y-\Phi_{a,I}\|_{L^2(\mathcal H_4^*)}
 \le C_c[g a^{6\Delta-1}]^{-1/6}.
 \tag{S4.5}
\]
Thus \(g(a)a^{6\Delta-1}\to\infty\) suffices for an unconditional
full-field \(L^2\) comparison; \(g=a^{-5}\) works for every fixed
\(1/2<\Delta<1\). This polynomial-band norm statement does not
by itself force differences of all possibly diverging mixed moments
to vanish. Session 7's faster superalgebraic band retains that
stronger unconditional scope.

## 2. Entire source experiments and the actual retained-law bracket

Use pressure normalization and the canonical source space
\(\mathcal H=\mathcal H_4\), exactly the earlier NF15 space.
The [source-experiment note](../work/true-law-source-experiments.md)
uses the coupling of §1 with
\[
 E\|\Phi_g-\Phi_I\|_{\mathcal H^*}^2\le\delta,\qquad
 \delta=C\tau^{-1/3},
\]
and uniform marginal Gaussian norm envelopes.

For a source f in a fixed \(\mathcal H\) ball, tilt the same
coupling by \(X=\Phi_I(f)\) and \(Y=\Phi_g(f)\).
The inequality
\(|e^X-e^Y|\le|X-Y|(e^X+e^Y)\) immediately gives uniform
log-MGF and joint tilted TV error \(C_r\sqrt\delta\).
The exact identity
\[
 D_{\rm sym}(\rho^X,\rho^Y)
 =\int_0^1\operatorname{Var}_{\rho^{(1-t)X+tY}}(Y-X)\,dt
\]
and a Gaussian-tail split give the stronger entropy modulus
\[
 D_{\rm sym}(\rho^X,\rho^Y)
 \le C_r\delta\exp\{C_r\sqrt{\log(e/\delta)}\}.
 \tag{S4.6}
\]
The logarithmic factor is not needed for the TV estimate.

Disintegrating the zero-source coupling gives kernels in both
directions, fixed before f. Data processing proves
\[
 \begin{aligned}
 |\log\mu_g e^{\Phi_g(f)}-\log\mu_Ie^{\Phi_I(f)}|
    &\le C_r\tau^{-1/6},\\
 \|\mu_I^fK_{a,g}-\mu_g^f\|_{\rm TV}
   +\|\mu_g^fL_{a,g}-\mu_I^f\|_{\rm TV}
    &\le C_r\tau^{-1/6},\\
 D_{\rm sym}(\mu_I^fK_{a,g},\mu_g^f)
   +D_{\rm sym}(\mu_g^fL_{a,g},\mu_I^f)
    &\le C_r\tau^{-1/3}e^{C_r\sqrt{\log\tau}} .
 \end{aligned}
 \tag{S4.7}
\]
These are the actual infinite critical source experiments, on
different microscopic configuration spaces. No small global
microscopic likelihood ratio is assumed. The kernels depend on
the actual priors and have no proved uniformly local description.

TE12a also compares the **actual physically tilted field laws**
in \(W_1(\mathcal H^*)\) at rate \(C_r\tau^{-1/6}\), without
first decoding their field observables. Its proof uses the same
coupling, a Lipschitz test, and the Gaussian marginal bounds.

### Physical versus own-sign sources are explicitly paid

The inherited radial exponential estimate gives a Hilbert
sub-Gaussian discrepancy scale
\[
 \eta_{a,g}=b_a a^{-3}g^{-1/2}
       \le C a^{1/4}\tau^{-1/2}.
 \tag{S4.8}
\]
It pays the physical/sign log-MGF and two-way source TV error
by \(C_r\eta_{a,g}\), and the transported symmetric KL by
\(C_r\eta_{a,g}^2\). The stronger Hilbert radial \(L^2\) estimate
in §1 also yields log-MGF/TV error \(C_rg^{-1/2}\).
The two derivations keep their different dependencies. Relative
entropy is never combined using an invalid triangle inequality.

### The old NF32 difference is controlled on this band

Let \(\nu_g,\nu_I\) be the two actual retained-parity sign laws,
and \(\Gamma_{g,h}\) the common exact conditional sign source,
\(h_x=b_af(ax)\). Let
\(\widehat\mu_g=\nu_IK_g\) be the old hybrid law.
TE18 splits the actual bracket as
\[
 \begin{split}
 B_{a,g}(f)
 &:=\log\nu_g e^{\Gamma_{g,h}}
             -\log\nu_Ie^{\Gamma_{g,h}}\\
 &=[\Lambda_g^{\rm s}-\Lambda_g^\phi]
   +[\Lambda_g^\phi-\Lambda_I]
   -[\widehat\Lambda_g-\Lambda_I].
 \end{split}
 \tag{S4.9}
\]
The three terms are respectively the radial source mismatch,
the actual-law comparison S4.7, and the earlier nonlinear
conditional-sector bound NF31. Therefore
\[
 \boxed{
 \sup_{\|f\|_{\mathcal H}\le r}|B_{a,g}(f)|
 \le C_r[\eta_{a,g}+\tau^{-1/6}+g^{-1}]
 \le C_r\tau^{-1/6}.
 }
 \tag{S4.10}
\]
This closes that specific retained-law gap in the declared window.
It supplies no zero-source global TV/KL comparison of \(\nu_g\)
and \(\nu_I\), and no derivative bound for arbitrary retained
physical perturbations.

Two hardening paths satisfying \(a^2g_i(a)\to\infty\) can also be
compared at the same mesh by composing through Ising; their TV
errors add. A fixed g lies outside this window as \(a\to0\).
None of these estimates compares the Ising field at two
different meshes.

## 3. A complete retained action with its quadratic remainder

The [retained-action note](../work/complete-retained-action.md)
starts with the original parity product kernel \(K_{\beta,\eta}\)
and a complete even connected interaction \(\Phi\), with
\(M=\|\Phi\|_\kappa\) in the CT support-cardinality norm. It
represents the exact correction as
\[
 \mathcal A_\beta(\Phi)
 =\log K_{\beta,\eta}e^{\sum_S\Phi_S}
 =\sum_{n\ge1}\frac1{n!}
       \sum_{S_1,\ldots,S_n}
          \kappa_{K_{\beta,\eta}}(\Phi_{S_1},\ldots,\Phi_{S_n}).
 \tag{S4.11}
\]
The cumulant dependency graph joins supports that share a hidden
site. Each coefficient is a local retained function on its
original connected hull enlarged by hidden nearest neighbors,
of cardinality at most \(7\sum_j|S_j|\). All such permitted
labels and every coefficient are retained.

The published Féray--Méliot--Nikeghbali individual cumulant tree
bound, followed by the written rooted-tree support summation,
gives, for \(M\le\kappa/16\),
\[
 \|\mathcal A_\beta(\Phi)\|_{\kappa/14}\le7M,\qquad
 \|\mathcal A_\beta(\Phi)-K_\beta\sum_S\Phi_S\|_{\kappa/14}
       \le112M^2/\kappa.
 \tag{S4.12}
\]
The estimate is uniform over volume, retained record, and arbitrary
real hidden one-site fields. It proves a complete nonlinear
transformation, not a formal Taylor series. The exponent loss
and constants are explicit; neither is a contraction factor.

Applying it to the full session-7 hardening action gives
\[
 \boxed{
 V_g^{\rm ret}-V_I^{\rm ret}
 =
 \left(\beta_g-\beta_I-\frac{3\beta_I}{8g}\right)T_R
 +\frac{\beta_I^2}{16g}Q_R+\mathcal E_g,\qquad
 \|\mathcal E_g\|_{\kappa/14}\le C_\kappa g^{-2}.
 }
 \tag{S4.13}
\]
The actual local functions \(T_R,Q_R\) are the earlier PS22--PS23
expressions, recalled in RA22. The complete original action
remainder and temperature cross terms are included. The bound
uses the adopted \(O(g^{-1})\) critical shift but no asserted
limit for \(g(\beta_g-\beta_I)\).

A local \(g^{-2}\) action bound is not a volume-free \(g^{-2}\)
critical source-response theorem. In particular S4.13 does not
compute the thermal projection of \(Q_R\), prove its irrelevance,
or identify a finite-dimensional critical tangent space.

## 4. Robust terminal kernels and an actual second conditional step

The [terminal-kernel note](../work/robust-terminal-kernels.md)
adopts session 2's HF13 for the original hidden pair graph
\(\Omega_L=\mathbb Z^3\setminus L\mathbb Z^3\).
Its exponentially weighted covariance sum \(\chi_L\) and decay
length \(\xi_L\) are finite at each fixed L. The all-record,
all-real-field pin comparison is the stated DSS input; no
period-uniform bound is inferred.

The new proof uses every translated cube of side \(\ell\) as
a block update, at rate \(\ell^{-3}\). The reference propagation
cost is of order \(\chi_L/\ell\). A complete small perturbation
is compared to the reference on each finite block; near-boundary
blocks cost a conservative \(\varepsilon\ell^5\), while
long-support terms are summed in the complete exponential norm.
Both weighted row and column bounds are paid.

One explicit majorant has
\[
 q\le\frac{12\chi_L}{\ell}
       +e^{3\alpha\ell}\varepsilon
               (6\ell^5+K_\kappa\ell^3),\qquad q<1,
 \tag{S4.14}
\]
with the choices and norm-specific \(K_\kappa,\alpha\) in the
proof. Taking \(\ell\ge48\chi_L\) and sufficiently small
\(\varepsilon\), explicitly of order \(\ell^{-5}\), gives
\(q\le1/2\). This yields uniform hidden uniqueness, exponential
pin response, all-source conditional Hessian control, and the
local-function/score estimates needed for finite source transport.

The theorem covers both the connected support-cardinality norm
and the complete exponential-diameter norm. In the latter,
\(|S|\le(\operatorname{diam}_\infty S+1)^3\) supplies the
polynomial factor absorbed by the exponent reserve; connectedness
of the permitted labels is unnecessary. Thus a diameter-localized
output is not assumed to have a stronger cardinality norm.

For a complete even perturbation path inside the fixed-period
neighborhood, with total local-norm variation E, its endpoint
conditional sources satisfy
\[
 \Gamma_{1,h}-\Gamma_{0,h}
   =\sum_xh_xd_x+R_h,\qquad
 \|R_h\|_\infty\le C_{L,\kappa}E\|h\|_2^2,
 \tag{S4.15}
\]
where the mean change is odd, of size \(O_{L,\kappa}(E)\),
and has an \(O_{L,\kappa}(E)\) exponential record-oscillation
envelope. This pays a finite complete multispin interpolation,
rather than only the original-law tangent used in RS.

### The generated strong action is treated by an exact lift

For a coarse law which is an exact marginal of the original
Ising model, lift its complete coarse perturbation to the
corresponding original spin sites. The strong reference itself
is left exact. Further retained sites become extra original pins,
so the appropriate original terminal hidden-mass theorem applies.

In particular identify the first retained parity with
\(A\mathbb Z^3\), with columns
\((1,1,0),(1,0,1),(0,1,1)\). Since
\(\|A\|_\infty=2\) and \(2\mathbb Z^3\subset A\mathbb Z^3\),
a second scalar step retaining coarse \(M\mathbb Z^3\) has
original retained set \(AM\mathbb Z^3\) containing
\(2M\mathbb Z^3\). Its hidden graph is a subgraph of
\(\Omega_{2M}\).

Moreover \(\|A^{-1}\|_\infty=3/2\), so the complete
cardinality norm at exponent \(\kappa/14\) in S4.13 controls
the coarse diameter norm at \(\kappa/21\); lifting back uses
exponent \(\kappa/42\). For each fixed M, the actual retained
hardening action therefore enters the proved second-step
conditional neighborhood once \(C_\kappa/g\) is below its
explicit threshold. No high-temperature assumption on the
generated strong retained action is inserted.

This is a finite, period-dependent conditional closure.
It does not give a uniform class as the accumulated period
diverges, a contraction of the strong action, or a comparison
of distinct retained critical laws across scales.

## 5. Earlier results and their current role

| Earlier note | Result retained | Scope after this batch |
| --- | --- | --- |
| [Nonlinear fiber comparison](../work/nonlinear-fiber-comparison.md) | Any \(g(a)\to\infty\) pays the first-parity kernel sector with the original retained marginal; actual-law averaged odd-source mesh cost \(O_L(M[b_a^2a^{-3}+aL])\) | Its true-law NF32 bracket is now paid by S4.10 in the stronger \(a^2g\to\infty\) band |
| [Compensated thermal score](../work/compensated-thermal-score.md) | Complete nonlinear first-parity hidden neighborhood and odd mean-change envelope | Still independent of HF13; later terminal periods use the additional RT input |
| [Surface-source transport](../work/surface-source-transport.md) | Finite weak-tail source-gradient comparison, exact retained-moment neutrality, terminal source approximation | Same core and fibers; its positive-tail phase example still excludes untuned critical stability |
| [Observable channel flow](../work/observable-channel-flow.md) | Subarea capped positional records preserve bounded source experiments; near-isometry and actual Fisher obstructions | Observation sufficiency does not supply O1 or a local prior |
| [Physical score transport](../work/physical-score-transport.md) | Explicit extensive hardening tangent, \(T_R,Q_R\), and source-local changing-kernel estimate | RA now pays a complete action remainder; the thermal projection remains unknown |
| [Rescaled source flow](../work/rescaled-source-flow.md) | Even retained action and odd quasilocal source density, with actual physical mesh change at fixed period | RT extends finite multispin conditional paths; no growing-period strong-law contraction |
| [Local information flow](../work/local-information-flow.md) | Different microscopic laws have equivalent source experiments despite extensive KL | Same original separator law and exact conditional means |
| [Anchor noise threshold](../work/anchor-noise-threshold.md) | Coupled discrepancy vanishes iff \(b_a^2a^{-3}L^3\to0\), under its declared assumptions; positive boundary variance defect | A scalar sampling restriction, not a target counterexample |
| [Record transport](../work/record-transport.md) | Uniform local record derivative and amplitude-independent small-support cost | No extensive thermal closure |
| [Adaptive mode budget](../work/adaptive-mode-budget.md) | One projection under a full-law \(L^2\) likelihood budget | The information hypothesis remains explicit |
| [Entropy mode transport](../work/entropy-mode-transport.md) | Common record-law entropy-ball projection and generic optimal modulus | Conditional kernels held fixed |
| [Infrared average coordinates](../work/infrared-average-coordinates.md) | Credited geometric chart, Fourier proof, entropy stability and source compression | Actual original critical free law; averaged response |
| [Observable quotient](../work/observable-quotient.md) | Exact source-preserving isometry and unrestricted finite-rank obstruction | Physical rescaling and a justified tangent class are still required |

The identities \(d_X(\nu K,\nu'K)=d_\Gamma(\nu,\nu')\) and the
different roles of source projections P and density-tangent
critical projections \(\Pi\) are unchanged. The new results do
not identify those projections.

## 6. The next actual-model gate

1. **Compare successive physical scales of the same critical law.**
   S4.2--S4.10 compare two models at one mesh. Their couplings may
   depend on that mesh, and no consistency across meshes is proved.
   A same-model scale-Cauchy estimate or a strict physical
   rescaling contraction is still required.

2. **Control the growing-period nonlinear class.**
   The second conditional step now has an explicit finite
   neighborhood. Determine whether its period-dependent thresholds
   and source/action constants admit an admissible infinite
   schedule. A statement at every fixed period is not a uniform
   invariant class.

3. **Calibrate the retained thermal direction.**
   S4.13 displays the complete first nonlinear action and its
   leading coefficients. Estimate the critical response of \(Q_R\)
   and determine the required projection or matching condition.
   Small local coefficients alone do not prevent a phase shift.

4. **Transport a closed action/source pair.**
   The even action density and odd observable density remain
   distinct outputs. Control their actual second and later
   rescaled laws, including full nonlinear remainders and the
   entry of the original critical trajectory.

5. **Connect the comparison band to an infrared construction.**
   A fixed-g theorem cannot automatically be used along
   \(g(a)\gg a^{-2}\). Any imported quartic infrared construction
   must have compatible uniformity along that moving critical
   path. Its existence is not assumed here.

The desired O1 still requires constructed critical projections,
a strict \(\rho<1\), nonlinear control, and attraction to a
declared invariant class. None of these is replaced by a Bayes
kernel, conditional uniqueness, or equality of possible limits
of two models.

## 7. Full target ledger

| Required part of input/problem.md | Current status |
| --- | --- |
| Fixed \(\Delta_\sigma\in(1/2,1)\) and fixed nonzero pure-power amplitude | No existence or amplitude theorem |
| Full real-mesh convergence in \(\mathcal S'\), without extraction | No same-model scale-Cauchy or uniqueness mechanism |
| All mixed Schwartz moments at that normalization | Quantitative transfer; tightness supplies the moment premise, but target convergence is not proved |
| Non-Gaussian limiting law | No new positive macroscopic fourth-defect lower bound |
| Full scalar OS axioms including clustering | No completion of the joint requirements |
| Smooth separated-point correlations and exact normalized two-point power | Not identified |
| Full Möbius covariance including special conformal maps | No conformal lifting theorem |

No result here refutes the fixed-model joint proposition.

## 8. Provenance, publication, and resumption

The fourth-batch snapshot is
25ae21286e9a5065ea943f6226ae63ccbe300daf.
GitHub access worked normally. Publication is based on the latest
nonconflicting main tree and preserves other units.

Adopted inputs are traced at their use in the four notes:

- Session 7: its new homogeneous window, degree-independent
  Griffiths--Simon boundary passage, reflected finite-volume
  comparison inherited from Phase 1, exact finite FK sandwich,
  critical shift, original-variance ratio, complete sign action,
  radial source estimates, and Hilbert moment bounds.
- Session 2: HF13 and its stated hidden-graph dependencies,
  together with the DSS arbitrary-field pin/covariance comparison
  used for the reference conditional graph. RT retains this
  premise explicitly.
- Session 5: prior complete-action localization, strong-core
  absorption, and diameter-norm conventions. A complete action
  map is not claimed as a newly discovered mechanism.
- Féray--Méliot--Nikeghbali,
  [arXiv:1304.2934v4](https://arxiv.org/html/1304.2934v4),
  §9.3.2 and §9.4.2 equation (47): the published individual
  cumulant tree bound. The retained support summation and
  application in RA are written out.

This batch adds four proof notes and updates only this unit's
README and status. Root instructions, ENTRY.md, inputs, shared
navigation, and other units remain untouched.

On resumption, reread ENTRY.md in full and this status, then
QF22--QF36, TE12/TE18--TE20, RA16/RA21--RA23, and the explicit
contraction/lifting parts of RT. The immediate problem is now
growing-period, same-model strong-law evolution; NF32 is no
longer an unpaid bracket within the established hardening band.
Do not redo unchanged trace estimates, conditional-noise
calculations, source reconstruction, or generic observation
catalogues without a new mathematical reason.
