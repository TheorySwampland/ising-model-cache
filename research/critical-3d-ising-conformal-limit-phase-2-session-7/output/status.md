# Research status — Phase 2, session 7

Updated: 2026-10-28, America/Los_Angeles. Eleventh exploration batch.
The complete [ENTRY.md](../ENTRY.md), including its current remote
copy, was reread. The original nearest-neighbor Ising model, critical
free state, all-real-mesh quantifiers, Schwartz tests and fixed
pure-power normalization target are unchanged.

**The full non-Gaussian conformal-limit proposition remains open and
has not been refuted.** This batch adds four manuscripts with the
following author derivations:

- A two-sided stochastic parameter comparison makes the actual
  critical hardening curve Lipschitz near the Ising endpoint.
  Separate finite sign-variance calibrations have uniformly bounded
  slopes and select that curve uniformly.
- Positive-completion critical thresholds converge uniformly in
  absolute error over **all positive hardnesses**. A stronger
  qualitative own-critical field diagonal transports entire sources
  and actual tilted full laws, uniformly over **all completion
  critical Gibbs states** on compact hardness intervals.
- Every high-color sign score cancels exactly with its complete
  conditional-kernel partner in the physical response. The full
  remaining evolution can be expressed through a complete bond
  geometry score and a color-linear coefficient drift.
- New edge-excluded bond contacts constrain the remaining degree
  statistic. They sharpen its allowed empirical laws without
  proving scalar concentration; finite Ward and histogram
  closure mechanisms have explicitly recorded limitations.

These are author derivations with published and inherited inputs
identified in each note. They are not independent review, formal
certification or claims of priority. The inherited Phase-1
reflected-current input retains its recorded status. Unchanged
proofs were not re-audited.

The preceding unit commit is
[f9ecdbe4](https://github.com/ACACIA0047/ising-model-cache/commit/f9ecdbe4a859791e71e7ae799a3b9d6b2f78bb2f).
Its tenth-batch handoff, including the full proofs in CS, CV, LT and
BD, remains available there. The preceding ninth commit is
[d6015542](https://github.com/ACACIA0047/ising-model-cache/commit/d601554297f34444d3c2b0f9488324681412e501).

## 1. A genuine two-sided critical parameter comparison

The new
[bond-parameter-comparison.md](../work/bond-parameter-comparison.md)
(BP1–BP39) keeps the actual quartic/FK law. Its complete bond
log weight on a finite free graph is
\[
 H_{\tau,\beta}(\omega)
   =k(\omega)\log2-\beta|E|
      +\log(e^{2\beta}-1)|\omega|
      +\mathcal E_{\tau,\beta}(\omega),
\]
\[
 \|\mathcal E\|_{\kappa,E}\le C\tau,\qquad
 \|\partial_\tau\mathcal E\|_{\kappa,E}\le C,\qquad
 \|\partial_\beta\mathcal E\|_{\kappa,E}\le C\tau .
 \tag{S11.1}
\]
Here \(\tau=1/g\), and the support norm includes all incident
bonds on which a coefficient depends. The full zero-source
radial logarithm is retained. A complex softness disk of radius
\(c\tau\) and a fixed coupling disk pay the derivatives of its
complete remainder; no real error estimate is merely
differentiated.

Opening one bond changes \(\partial_\beta H\) by
\(2/(1-e^{-2\beta})+O(\tau)\), uniformly bounded below, while
the corresponding change of \(\partial_\tau H\) is bounded.
Consequently both
\(L\partial_\beta H+\partial_\tau H\) and
\(L\partial_\beta H-\partial_\tau H\) are increasing bond
functions for a fixed \(L\).

The actual annealed bond law is associated: condition on radii,
use ordinary FK association and monotonicity, then use radial
association. This is also the scope of the directly opened
published GPPP25 Proposition 4.9. It gives
\[
 |\partial_\tau E_{\tau,\beta}F|
       \le L\,\partial_\beta E_{\tau,\beta}F
          \quad\text{for every increasing bond }F.
 \tag{S11.2}
\]
No lattice condition after conditioning on arbitrary outside
bonds is assumed.

Integrating along parameter paths gives the exact finite and
infinite-free stochastic sandwich
\[
 \mathsf P_{\tau_1,\beta-L|\tau_2-\tau_1|}
  \preccurlyeq\mathsf P_{\tau_2,\beta}
  \preccurlyeq\mathsf P_{\tau_1,\beta+L|\tau_2-\tau_1|},
 \tag{S11.3}
\]
provided the paths stay in the fixed coupling interval and
the sufficiently small hardening interval.

The retained conditional radial moment comparison identifies
the sign and physical susceptibility thresholds. Therefore
\[
 \boxed{
 |b(\tau_2)-b(\tau_1)|\le L|\tau_2-\tau_1|,\qquad
 b(\tau)=\beta_c(1/\tau),\quad b(0)=\beta_c^I.}
 \tag{S11.4}
\]
In particular \(db=b'(\tau)d\tau\), with \(|b'|\le L\)
almost everywhere, including integrability at zero.
The previous possible singular critical-temperature measure
is eliminated on this hardening interval.
BP17–BP21 additionally give explicit, generally nonsharp
bounds on the critical slope from the first complete bond
action. They do not establish a derivative at zero or an
exact first-order critical shift.

### New finite calibrations, with a different target

For a broad nonnegative bump \(w_N\) in a free ambient box
\(D_H\), BP defines the unique root
\[
 E_{\tau,\gamma_{N,H}(\tau)}
        \left(\sum_xw_N(x)s_x\right)^2
  =
 E_{0,\beta_c^I}
        \left(\sum_xw_N(x)s_x\right)^2.
 \tag{S11.5}
\]
Its target is the **sign variance**. It is distinct from the
physical HF target and its compensating amplitude.
S11.2 and strict sign thermal response imply
\[
 |\gamma_{N,H}'|\le L,\qquad
 |\gamma_{N,H}(\tau)-\beta_c^I|\le L\tau.
\]
Subcritical susceptibility, the ordered-state variance witness
and the critical Ising infrared upper bound give
\[
 \lim_{N\to\infty}\limsup_{H\to\infty}
       \sup_{\tau\in[0,T]}|\gamma_{N,H}(\tau)-b(\tau)|=0.
 \tag{S11.6}
\]
The ambient-first eventual quantifiers remain explicit.
The uniform slope bounds supply weak-* convergence of the
selected derivatives in \(L^\infty\).

Separate observation graphs and desired accuracies can be
fixed first; sufficiently large calibration boxes then pay
their entire critical tubes. The physical normalizer in a
response identity remains the actual observation variance.
The sign calibration does not identify the eventual
physical amplitude or a pure-power normalization.

### Critical thresholds are uniform over the full hardness range

UQ's centered-radial exponential bound is uniform in the
quadrature order. BP extends the BC conditional-radius and
edge-odds comparison using it, including polynomial one-site
tilts and their signed \(O(g^{-1})\) radial means. The result
is
\[
 \beta_c^I e^{-C/g}\le\beta_c^{[N]}(g)
          \le\beta_c^I e^{C/g}
       \qquad(N\ge1,\ g\ge g_0).
 \tag{S11.7}
\]
Every order is included, even \(N=1\); extreme quadrature
nodes are not bounded uniformly or discarded.

At the opposite endpoint, CT's one-site infrared witness
gives
\[
 \beta_c^{[N]}(g)
 \le\frac{G_{\mathcal L}(0)}{Q_{g,N}r^2}
 \le\frac{G_{\mathcal L}(0)}{m_0^2}\sqrt g,\qquad
 m_0=\Gamma(1/2)/\Gamma(1/4).
 \tag{S11.8}
\]
The last inequality follows by scaling \(z=g^{1/4}r\):
quadrature matches \(E z\), and the mean under
\(e^{-z^4+2\sqrt g\,z^2}\mathbf1_{z>0}\,dz\) is at
least \(m_0\). The same bound for the actual quartic
threshold follows from CS's pointwise order limit.

These two endpoint estimates and CS's compact-hardness
uniform convergence prove
\[
 \boxed{\lim_{N\to\infty}\sup_{g>0}
          |\beta_c^{[N]}(g)-\beta_c(g)|=0.}
 \tag{S11.9}
\]
This is an absolute inverse-temperature statement.
It supplies no relative error near \(g=0\), no effective
rate in \(N\), and no unrestricted simultaneous
hardening/mesh field theorem.

## 2. Entire transport at the completions' own critical points

The new
[completion-entire-transport.md](../work/completion-entire-transport.md)
(ET1–ET57) strengthens the critical-state and field conclusions
of CS. Fix a compact \(I\subset(0,\infty)\).
The new uniform integrability input is
\[
 \boxed{
 E_\nu\exp\left(c\sum_{x\in\Lambda}\phi_x^4\right)
                         \le e^{C|\Lambda|}.}
 \tag{S11.10}
\]
It holds for every finite-alphabet Gibbs state at bounded
couplings and bounded external fields, uniformly in the
alphabet, sites and \(g\in I\). The state need not be
translation invariant.

The proof begins with a one-site conditional quartic
exponential bound with an arbitrarily small neighbor cost.
An exponentially decaying spatial weight permits two
checkerboard conditionings, yielding
\(F\le e^{C\sum w}F^{1/2}\).
The finite alphabet makes \(F<\infty\) before the uniform
bound is established, so no circular moment assumption
enters. The same argument works for finite free quartic
systems and their infinite limits.

This gives \(\|\phi_x\|_p\le Cp^{1/4}\) with one
constant for all \(p\), and exponential volume tails for
empirical quartic averages. Borel–Cantelli supplies the
precise temperedness needed by the GPPS theorem without
using invariance of the chosen completion state.
DLR passage and actual critical quartic uniqueness
therefore identify every local limit. The local convergence
is uniform over all completion critical Gibbs states and
over compact \(g\)-intervals; it does not assert uniqueness
of an individual finite-alphabet critical state.

### A quadratic-exponential coupling, not just fixed moments

Local laws now converge with every fixed quadratic
exponential cost. A stronger qualitative alphabet cutoff
\(N_n(I)\), \(n=\lceil1/a\rceil\), selects one coupling of
the complete infinite configurations. Use the same actual
quartic positive-bump variance \(v_{g,a}\) for both fields.
With the Luxemburg norm
\(\|Y\|_{\psi_2}=\inf\{s:Ee^{|Y|^2/s^2}\le2\}\),
the selected fields satisfy
\[
 \|\Psi_{Q,a}(f)\|_{\psi_2}
       +\|\Psi_{g,a}(f)\|_{\psi_2}\le C P(f),\qquad
 \|\Psi_{Q,a}(f)-\Psi_{g,a}(f)\|_{\psi_2}
                              \le C_f/n.
 \tag{S11.11}
\]
The second constant is uniform on Schwartz-bounded complex
source sets. There are also uniform Gaussian tails in
\(H_{-5}\) and
\[
 \bigl\|\|\Psi_{Q,a}-\Psi_{g,a}\|_{-6}\bigr\|_{\psi_2}
                              \le d_n\longrightarrow0.
 \tag{S11.12}
\]

The decisive cube estimate is uniform over every signed
coefficient vector in \([-1,1]^{\Lambda_n}\). Translates of
an arbitrary completion Gibbs state remain in the same
state class; weighted Jensen and Hölder then pay all
Schwartz tails. No GKS statement for arbitrary
nontranslation-invariant completion states is needed.

It follows that, on every Schwartz-bounded complex source
set \(\mathcal F\),
\[
 \sup_{f\in\mathcal F}
  \left|E e^{\Psi_{Q,a}(f)}-E e^{\Psi_{g,a}(f)}\right|
                         \le C_{\mathcal F}/n.
 \tag{S11.13}
\]
Every fixed complex source derivative and mixed moment
also converges. Actual real magnetic tilts transport
the full field laws, with the normalizing denominators
paid. ET52–ET57 also transport quadratic source
reweightings when their positive quadratic part stays
strictly within the displayed Gaussian integrability
margin.

The choice \(N_n(I)\) remains qualitative. The selected
\(1/n\) accuracy is not a rate in the alphabet size.
No logarithmic alphabet order at own criticality,
fixed-alphabet universality, unique quartic infrared
limit or fixed nonzero pure-power amplitude is proved.

## 3. High colors cancel in the complete physical response

The new
[six-color-response.md](../work/six-color-response.md)
(SX1–SX48) changes the response decomposition left in LT.

Let \(\mathcal U_t\) be the exact physical parameter score,
\(\mathcal A_t(s)=E[\mathcal U_t\mid s]\) the complete sign
score, and
\(\mathcal R_t=\mathcal U_t-\mathcal A_t\) its conditional
radial-kernel score. For every raw physical source
observable, including the variance correction, LT's kernel
derivative equals covariance with \(\mathcal R_t\).

At fixed actual radii and bonds, the softness score
\(\mathcal U_\tau=\tau^{-2}\sum(\phi_x^2-1)^2\) has only
color zero. The thermal score
\(\mathcal U_\beta=\sum_{xy}\phi_x\phi_y\) has only
color zero and two. Hence
\[
 \boxed{
 \Pi_q\mathcal R_\tau=-\Pi_q\mathcal A_\tau\ (q\ge1),
 \qquad
 \Pi_q\mathcal R_\beta=-\Pi_q\mathcal A_\beta\ (q\ge3).}
 \tag{S11.14}
\]
These are pointwise identities before expectation or
integration. All even colors at least four cancel in
the combined physical response, including the signed
leading four-star and its complete remainder.

The earlier standalone sign-sector bounds remain
correct. No standalone sixth-diagram decay is proved.
It is unnecessary for this combined representation.
A separate finite two-radius star illustrates the
distinction with a nonzero sign sixth-color coefficient
and its exact opposite kernel partner; it is explicitly
not a quartic or critical counterexample.

SX15–SX22 give the full physical color-zero/two shape
and amplitude formulas after the inherited dilation
Ward identity. The scalar contact \(d\tau/(2\tau)\),
covariance centering and all variance-normalization
terms remain. The radial color-zero terms change the
cluster geometry and are not deterministic constants.

### The exact retained flow has a geometric score

A conditional bond-score contact moves the thermal
two-color insertion into the joint radii/bond geometry,
with zero pairing against every physical observable.
After integrating radii, the first complete bond
action is BP's S11.1. In the degree-six bulk its first
coefficient is
\[
 \mathsf C_1
  =\frac{B_\beta^2}{2}\sum_xk_x^2
       -[B_\beta(12\beta+3)+h_\beta]|\omega|
       +\text{constant},
 \quad
 B_\beta=2\beta/(1-e^{-2\beta}).
 \tag{S11.15}
\]
The full boundary-degree formula and complete
\(O_\kappa(\tau^2)\) remainder are retained in the
proof. The same quadratic degree statistic appears
in BD's mark, but a bulk covariance against its sum
is a different quantity from one-cluster
concentration.

For a physical source \(X_u=\sum u_x\phi_x\), define
\[
 Z_u=E[X_u\mid\omega,s]
       =\sum_xu_xs_x\rho_x(\omega),\qquad
 \rho_x=E[r_x\mid\omega].
 \tag{S11.16}
\]
This source is exactly color-linear, with every
hardening order kept in \(\rho\).
The conditional radial estimate in CC pays normalized
physical/retained mixed moments and entire source
functions by \(O(\tau/\chi)\), and pays their
log-variance difference at the same order.

The retained law is the complete bond law times
parameter-independent fair cluster coloring. Its
exact response consists of a color-zero bond score
\(\partial_t H\) and a color-one source drift
\(\sum u_xs_x\partial_t\rho_x\).
BP's parameter bounds make this a regular finite
response flow at \(\tau=0\).
SX43–SX45 give the integrated physical endpoint
identity, with \(O(T/\chi_R(T))\) conditional correction
and the retained QB boundary-capture error.

There is no fixed \(O(T^2)\) truncation error in this
identity: the complete geometric score and coefficient
drift remain inside the integral. The integral is not
proved to vanish at a fixed softness. A local norm
bound on its score does not pay its critical bulk
covariance.

## 4. New constraints on the remaining degree channel

The new
[degree-channel-constraints.md](../work/degree-channel-constraints.md)
continues BD's exact ordinary-Ising degree reduction and
reads the concurrent session-8 spectral formulation in
its full stated scope.

### 4.1 Complete contacts and closed-neighbor balance

For any fixed \(f:\{0,\ldots,5\}\to\mathbb R\), the new
edge-excluded independent-bond contact gives the complete mark
\[
 Z_f(x)=k_xf(k_x-1)
 -\frac12\sum_{y\sim x}\bar p_{xy}
       [f(k_x-\omega_{xy})+f(k_y-\omega_{xy})],
 \quad
 \bar p_{xy}=E[1-e^{-2\beta r_xr_y}\mid\omega].
 \tag{S11.17}
\]
The first term is zero when \(k_x=0\).
DG2–DG10 pay its empirical cluster average under the actual
squared-source-mass bias by
\(C_g\|f\|_\infty\delta_R\) in \(L^2\), where
\(\delta_R=\chi_R^{-1/2}+R^{-1}\to0\) for the chosen
critical source. Every hardening order remains in
\(\bar p\). For \(f=1\) this is the old \(k-I\) balance;
the other choices retain both endpoint degrees and give
additional paid inputs to session 8's spectral certificate.

For ordinary Ising let \(p=1-e^{-2\beta}\), \(q=1-p\),
\(P_{j,R}\) be the selected cluster's weighted degree
fraction, and \(\mathcal C_{j,R}\) its weighted number of
closed incident edges ending at degree \(j\). DG17 gives
\[
 \mathcal C_{j,R}
 =\frac{2q}{p}(j+1)P_{j+1,R}
       -(6-j)P_{j,R}+O_{L^2}(\delta_R),
 \qquad j=0,\ldots,5.
 \tag{S11.18}
\]
Closed neighbors may belong to the same cluster through
another path; no connectivity exclusion is imposed.
For actual quartic spins DG15–DG16 retain an exact
bounded \(O(v)\) deformation of this relation,
\(v=(8g)^{-1}\). It is not discarded at fixed \(g\).

### 4.2 Positive frequencies and the precise remaining freedom

The inherited bounded first-color mark produces
\(U_R\in[0,3]\) and explicit affine functions
\(\pi_j(u)=z_j+c_ju\), with
\(P_{j,R}=\pi_j(U_R)+O_{L^2}(\delta_R)\).
DG24's rational polynomial certificate and the rigorous
critical bracket \(2/5\le q_c\le2/3\) prove
\[
 \mathbb Q_R\!\left(
       \min_{1\le j\le6}P_{j,R}<\frac1{194400}
                  \right)\le C\delta_R^2\longrightarrow0 .
 \tag{S11.19}
\]
This is a positive empirical fraction under the actual
critical source-mass bias, stronger than positivity of
an unweighted one-point probability. It does not prove
a deterministic limiting fraction.

Nonnegativity in S11.18 adds the explicit lower bound
DG29 on every limiting \(U_R\). Nevertheless DG30's
second exact polynomial certificate shows that all the
listed histogram normalization, mean-degree and
closed-neighbor positivity conditions still permit
every \(u\in[1,3]\). The quadratic-degree mean has
strictly positive slope along this interval.
This is an insufficiency statement for those constraints;
these formal vectors have not been shown attainable by
actual FK clusters or even full rooted-network laws.

### 4.3 The first Ward orders duplicate these constraints

For each fixed polynomial index \(k\), the complete
radial Ward marks satisfy
\[
 F_k-kF_1+[k-1-2k(k-1)v]F_0
                 =O_{\mathrm{bond},\kappa,k}(v^2).
 \tag{S11.20}
\]
Thus their first nontrivial hardening order has only
two independent rows, and the second is already a
moment of S11.18's complete quartic deformation.
Higher normalized remainders can still contain new
information. No completeness or failure of the full
infinite Ward hierarchy is inferred, and the bounds
are not uniform for polynomial degree increasing
with \(g\).

The actual fixed-hardness quartic representative
from BD41–BD47 remains exact, including its complete
\(O(g^{-3})\) coefficient. Biased concentration and
a common source-independent scalar are still open.

### 4.4 Concurrent progress pays the ambient component

Session 6's new
[connected-mark-concentration.md](https://github.com/ACACIA0047/ising-model-cache/blob/d114c32127d690f96d907e514caf86b5c4925922/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/connected-mark-concentration.md)
uses precisely the same actual quartic squared-source-mass
bias and its sampled-root disintegration. CMC25–CMC33
pay concentration of ambient box averages of the complete
mark at radius \(R^b\), \(5/12<b<1\), under that bias.
This removes the ambient contribution from the limiting
scalar variance and leaves the cluster selection contrast
\[
 \Gamma_{R,C}(q)
      =\eta_{C,R}(q-\overline q_{R^b}).
 \tag{S11.21}
\]
Its variance and common mean remain unpaid. The distinction
is between the averaging operations, not between two measures
or between a complete and a truncated mark.

CMC35–CMC37 exhibit an actual-model reason to retain the
contrast: the cluster average of \(k-I\) tends to zero,
its ordinary mean is strictly negative, and its selection
contrast tends to a nonzero positive constant.
CMC39–CMC40 additionally pay the amplification of an
ordinary-probability Poisson–Ward approximation. DG's
new \(Z_f\) contacts can be included with their displayed
contact costs; no vanishing approximation sequence has
yet been constructed.

## 5. Retained bridges and the remaining infrared interface

| Record | Current use and limitation |
| --- | --- |
| [CS](../work/completion-subcritical-stability.md) | Subcritical susceptibility and summable two-point convergence, own-critical threshold convergence, and the original qualitative field diagonal. ET strengthens state and exponential-source scope; BP strengthens the hardness range for thresholds. |
| [CK](../work/conditional-completion-transport.md) | Explicit logarithmic-alphabet comparisons of finite calibrated boxes, including moving hardness through CV. These are separate from the qualitative infinite own-critical cutoffs in ET. |
| [CC/BD](../work/bond-observable-response.md) | Exact complete physical coefficients, paid conditional noise and contacts, and the remaining quadratic degree channel. Their higher-order coefficient is not discarded at fixed hardness. |
| [SW](../work/susceptibility-adaptive-window.md) | Original-Ising/resolvent comparisons with \(g^{-j}\min(\chi_{\rm ref},\chi_g)\), \(j=1,2\), and full-field coupling under its stated window. |
| [HH](../work/homogeneous-hardening-window.md) | Unconditional original-Ising/actual-quartic window \(a^2g\to\infty\). BP's uniform temperature bracket alone does not extend this field theorem to arbitrary infinite completion states. |
| [RP](../work/reflection-positive-pair-family.md) | Exact Gaussian resolvent reference, \(O(g^{-2})\) critical matching and its separate \(ag\to\infty\) bridge. |
| [QB](../work/quartic-boundary-capture.md) | Actual-critical free-box endpoint capture and physical Hilbert comparison, with its inherited reflected-current proof status retained. |

The homogeneous critical infrared construction remains separate
from all parameter comparisons and approximation theorems.
The retained sufficient interface still requires a common
exponent, a convergent nonzero amplitude and compatible onset,
for example
\[
 L_{\rm IR}(g)=o(g^{1/(3-2\Delta)}),\qquad
 c(g)\to c_\infty\in(0,\infty),
 \quad\Delta\in(1/2,1),
\]
under the stated one-side tightness premise. These hypotheses
have not been constructed.

## 6. Next genuinely unpaid mechanisms

1. **The complete geometric response.** Bound or cancel the
   cluster-mass covariance against the full bond action and
   the complete coefficient drift in SX40–SX44. Independent
   high-color sign diagrams are no longer separate
   obligations for that combined physical formula.
2. **The remaining biased scalar.** Establish concentration
   and a common source-family mean for the complete
   coefficient's cluster selection contrast, beginning
   with its quadratic degree channel. The ambient
   contribution is paid by session 6's CMC. The new
   positivity and Ward constraints do not close the
   remaining contrast.
3. **Quantitative own-critical approximation.** Obtain an
   effective alphabet-versus-scale rate or a logarithmic
   alphabet at own criticality. Global absolute threshold
   convergence and the selected ET source error do not
   supply that rate.
4. **A compatible homogeneous infrared construction.**
   Prove the actual full-law input, fixed amplitude and
   onset control required by the original Ising bridge.

The original outstanding conclusions remain a nonzero fixed
pure-power limit without subsequences, non-Gaussianity, full
rotations, smooth off-diagonal Schwinger functions and complete
Möbius covariance. Retained reflection positivity and
clustering of identified common limits do not establish them.

## 7. Provenance and publication

The batch started at
0b0279a3e709174b94e363dde490f7096df736fb.
The comparison from f9ecdbe4 contained only other-unit changes,
in sessions 1, 3, 6, 8, 9 and 10. A subsequent refresh to
0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12 contained only
sessions 4 and 5. A further refresh to
d114c32127d690f96d907e514caf86b5c4925922 contained only
sessions 2 and 6. Path lists and commit summaries were inspected;
no session-7 overlap was present. Other units remain read-only.

The degree researcher read session 8's
[cluster-mark-spectral-constraints.md](https://github.com/ACACIA0047/ising-model-cache/blob/0b0279a3e709174b94e363dde490f7096df736fb/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/cluster-mark-spectral-constraints.md)
in full. The root read its opening exact scalar/spectral setup.
Its exact zero-mode criterion and distinction between within-law
walk mixing and variation between empirical means remain
unresolved inputs/interfaces, not a claimed scalar theorem.

The root also read the opening AM1–AM15 of session 6's
[annular-scalar-matching.md](https://github.com/ACACIA0047/ising-model-cache/blob/0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/annular-scalar-matching.md).
Its connected-endpoint formulation is complementary; no
endpoint-mixing estimate is imported. SX records its scoped
inspection of session 9's conditional-source notes without
importing their original-model contact premises.

At d114c321, the degree researcher read session 6's new
connected-mark-concentration.md, CMC1–CMC41, in full.
The root read its model/bias setup and CMC20–CMC41 for
integration. The ambient concentration and exact contrast
reduction above are credited to that note with its inherited
inputs; its unresolved cluster selection contrast is retained.

The root read the new manuscripts for integration. The actual
annealed association scope in GPPP25 was opened directly.
The GPPS definition of tempered Gibbs states and Proposition
C.2 were reopened for ET's extension to arbitrary completion
states. The primary Beffara–Duminil-Copin Theorem 1 was opened
for the square-lattice critical value used in DG25's coarse
three-dimensional bracket. The zero-source bond action was developed jointly
between BP and SX; it was not independently re-audited.

Lightweight equation-tag, delimiter, local-link and
control-character checks accompany the batch. New finite
coefficient calculations are recorded with their exact
algebraic scope in the relevant manuscripts. They do not
certify an infinite critical theorem.

Publication uses a fresh main tree and a non-forced
expected-head update, preserving concurrent work.
GitHub access worked; no plugin restriction or cache reset
was involved. The Forum thread was refreshed and had no
new reply after the preceding unit notice. One consolidated
notice is reserved for the major cross-unit results after
verified publication.

On resumption, reread ENTRY.md in full, refresh main and
continue from the complete geometric response, the biased
quadratic degree channel, or the quantitative own-critical
and infrared interfaces. The full original target remains
open.
