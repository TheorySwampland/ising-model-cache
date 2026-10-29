# Research status — Phase 2, session 6

Updated: 2026-10-28 (America/Los_Angeles). Task: exploration. Current
interface: **local interaction response, scalar hardening, and relative
source-normalization errors**.
The first batch started at main
`9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5` and was committed as
`609dcd27b09e449c92d9cd2d36d73b4b8522454b`.
The second batch started at
`56d8b6748f6528c962bb6f63b45124b61c485f04`
and was committed as
`b5775d1ec486153a2fba37a7ec23cbb7b6e922b5`.
The third batch started at
`019237b81ace44cb09e2da689831736680094289`.

The complete [ENTRY.md](../ENTRY.md), exact [problem](../input/problem.md),
input README and direction were read; ENTRY.md was reread in full for this
continuation. The first batch used the related session-1 and session-2 work
as named inputs. The continuation also read new session-4 boundary/thermal,
session-5 scalar-decimation, and session-7 hardening results. The third
batch also used the latest complete local hardening and critical-shift
estimates, and session-8/session-10 information and boundary-code inputs.
Other units were not edited. This record
describes exploratory proofs, not independent
audits, proof-assistant verification, or claims of literature novelty.

## 1. Strongest conclusion and the four unresolved gates

**The full Physics Atlas #13 proposition is not proved or refuted.**
The latest batch adds four concrete results to the earlier estimates:
a complete homogeneous soft/hard scalar-pressure window; an all-source-order
tangent bound for arbitrary even local interactions at the actual pair
reference; an equivalence between vanishing FK source entropy and conditional
covariance concentration; and sparse-source comparisons relative to the
actual Gaussian variance. Section 7 records these results. They do not
supply a selected non-Gaussian full-sequence field law or fix its amplitude.

The common quantity is

\[
 \ell_P(h)=\frac{\sqrt{P(h)}}h.
\]

It is an original-lattice scale defined by the pressure. Spatial response
beyond every radius o(ell_P) is necessary in the decimation-preserving
window; a temperature change small compared with ell_P^(-2) is sufficient
for the new thermal comparison. Neither statement identifies ell_P with
the actual correlation length. Section 6 records the second-batch
conclusions, while Section 7 extends their scope and specifies the new
remaining estimates.

Keep the following statements separate:

| Gate | Current state | Available estimates and remaining requirement |
| --- | --- | --- |
| V3: full-real-mesh limits of the three pressure-normalized Gaussian variances, with a positive radius-1 limit | **Unproved** | Integer inverse meshes suffice, with nearby-scale errors O(1/n). Sparse Gaussian-source omissions have relative variance errors controlled without a variance floor. Neither reference-sequence convergence nor the required positive lower bound is proved. |
| Regular variation of b(a)=P^(-1)(a^3), and existence of its power index | **Unproved** | Actual elasticity derivative bounds and finite phase-net estimates quantify the two-ratio route; they do not prove the ratios converge. |
| A finite nonzero fixed amplitude b(a)/a^q -> L_* | **Unproved** | Exact criteria use either a signed dyadic series plus a scale-3 ratio, or a susceptibility primitive. Exact-decimation, sparse-mask and suitable hardening errors can be paid; intrinsic critical drift is still uncontrolled. |
| Full-law and higher-moment uniqueness | **Unproved** | Full-law mesh interpolation, local even-score tangents and sparse-source moment comparisons are available. FK entropy detects conditional covariance fluctuations, but covariance concentration alone does not identify a non-Gaussian field law. |

Nonzero pressure tangents, the target two-point normalization, the required
OS/clustering conclusions and special conformal covariance retain their
separate obligations and existing source status. No frozen rotation or
endpoint theorem is needed for the new scalar and phase estimates below.

## 2. Actual real-mesh interpolation, including the full law

Write

\[
 b(a)=P^{-1}(a^3),\quad
 \Psi_a(f)=b(a)\sum_x\sigma_xf(ax),\quad
 v_a(R)=\mathbb E\Psi_a(e^{-|\cdot|^2/(2R^2)})^2.
\]

[Gaussian variance phase control](../work/gaussian-variance-phase.md),
GP3--GP20, derives the exact Gaussian-convolution representation

\[
 v_a(R)=\pi^{3/2}b(a)^2(a/R)^{-3}
 \sum_z G(z)e^{-(a/R)^2|z|^2/4}\,[1+\varepsilon(a/R)],
 \qquad |\varepsilon(s)|=O(e^{-\pi^2/s^2}).
\]

Spatial positivity makes the heat sum H(s) decreasing; covariance positive
definiteness makes s^3 H(s) increasing by a direct Fourier/Poisson
calculation. Together with the actual GHS pressure bounds this yields

\[
 \left|\log\frac{v_{a'}(R)}{v_a(R)}\right|
 \le[3+B(a'/R)]\log(a'/a),\qquad 0<a\le a'\le R,
\]

where B is explicit, increasing for s<=1, and
B(s)=O(s^(-2)exp(-pi^2/s^2)). This is a relative bound without an
assumed variance floor or critical exponent.

Using the established arbitrary-source moment bounds and the exact same-spin
identity gives, for every fixed Schwartz f and finite moment order k,

\[
 \|\Psi_{a'}(f)-\Psi_a(f)\|_{L^k}
 \le C_{k,f}|\log(a'/a)|,
 \qquad a\le a'\le\min(2a,1).
\]

GP25--GP26 put this coupling in one fixed negative Hermite--Sobolev space:
the mean squared norm is at most C|log(a'/a)|^2, and the corresponding
quadratic Wasserstein distance is at most C^(1/2)|log(a'/a)|.

Consequences, proved in GP27--GP28:

* Any reference meshes a_n decreasing to zero with a_n/a_(n+1)->1
  suffice to recover full-real-mesh convergence of laws and fixed moments.
* For a_n=1/n, the phase error between adjacent reference meshes is O(1/n).
* A positive liminf c on dyadic Gaussian variances gives a full-mesh liminf
  at least c/8; using the nearest endpoint improves the constant.
* Dyadic convergence alone still leaves phase variation. The note includes
  a scalar log-periodic illustration with the same slope bound; it is not
  an actual-Ising counterexample.

GP29 isolates a genuine pressure/two-point mismatch,
q(a)-3/2-eta(a), whose logarithmic primitive controls the radius-1 variance.
Its integrability and a limit of q(a) remain proposed model estimates.

## 3. Quantitative pressure rigidity and a weaker fixed-amplitude criterion

[Pressure phase control](../work/pressure-phase-control.md), PC4--PC9,
uses only actual convexity and GHS to prove

\[
 E(h)=\frac{hP'(h)}{P(h)},\quad R(h)=\frac{hP''(h)}{P'(h)},
 \quad\frac{dE}{d\log h}=E(1+R-E),\quad -2\le E'\le1.
\]

For Q(a)=dlog b/dlog a=3/E(b(a)), the corresponding derivative is
Q[3-Q(1+R)], between -9 and 9/4. These are uniform moduli, not limiting
exponents. PC13--PC17 convert a locally uniform log-ratio error epsilon
to an effective-exponent error O(sqrt(epsilon)), with explicit constants.

PC22 supplies a finite phase-net estimate for log 2 and log 3. Its cost is
the sum of a known Lipschitz net error and accumulated actual ratio errors.
It assumes no unproved Diophantine rate for log 3/log 2.

The sharper amplitude criterion in PC25--PC32 is worth using in a
continuation. For a_n=a_0 2^(-n), the two conditions

\[
 \sum_{n\ge0}\left[
 \log\frac{b(a_n)}{b(a_n/2)}-q\log2\right]
 \text{ converges as a finite signed series},
 \qquad
 \frac{b(a)}{b(a/3)}\longrightarrow3^q
\]

are necessary and sufficient for b(a)/a^q to have a finite positive limit.
The second limit is along all real meshes. The proof uses a finite irrational
phase net based at earlier points of the one convergent orbit. It needs
neither all-phase summability of the dyadic error nor a separately proved
regular-variation theorem. The actual two hypotheses remain unpaid.

## 4. A spatially interpretable amplitude primitive and a stronger obstruction

[Pressure amplitude](../work/pressure-amplitude.md), PA3--PA10,
proves for the actual pressure, with M=P' and chi=M',

\[
 \frac{P(h)}{h^p}\longrightarrow A\in(0,\infty)
 \quad\Longleftrightarrow\quad
 \int_0^{h_0}\left[
 \frac{h\chi(h)}{M(h)}-(p-1)\right]\frac{dh}{h}
 \text{ has a finite improper signed limit}.
\]

The resulting b amplitude is A^(-1/p). Absolute integrability is sufficient
and supplies an explicit error. The integrand is the actual positive-field
integrated truncated two-point response divided by magnetization, minus
p-1. Its value tending to zero is insufficient.

The same note constructs

\[
 \mathcal P(h)=\sum_{n\ge1}w_n\log\cosh(nh),\quad
 w_n=Z_p^{-1}n^{-p-1}
       [2+\sin(\log\log(n+e))],\quad\sum_nnw_n=1.
\]

This separate locked-cluster pressure has convexity, GHS magnetization
concavity, bounded/saturated magnetization, vanishing spontaneous
magnetization, divergent zero-field susceptibility, finite-volume Lee–Yang
approximants and a positive Stieltjes representation in squared field.
It is regularly varying, has two-sided h^p bounds, and both response
exponents converge. Nevertheless its pressure and inverse-normalizer
amplitudes have different finite positive subsequential limits.
Choosing 6/5<p<4/3 also preserves the relevant scalar magnetic lower bound.

**Scope of this obstruction:** it is not the prescribed homogeneous
nearest-neighbor model. In fact it fails that model's homogeneous
arbitrary-source comparison: a source 1/n on one locked cluster gives
log cosh 1, while n mathcal P(1/n) tends to zero. Thus it rules out closing
the amplitude gap from the listed scalar properties alone. It leaves the
interaction with the genuine spatial source inequality as a concrete route.

## 5. Integrable transfer to the exact coarse marginal

The session-2 [decimation pressure estimate][bdp] supplies an exact-model
input. If Q_L(h)=L^(-3)P_dec,L(L^3h) is the pressure of the actual
period-L retained-spin marginal in original volume/source units, then

\[
 P(h)\le Q_L(h)\le
 \bigl(\sqrt{P(h)}+K hL^{3/2}\bigr)^2,
 \quad K=\sqrt{29/(2\beta_c)}.
\]

Define D_L(h)=K L^(3/2)h/sqrt(P(h)). The published small-field magnetic
lower bound, as already used in session 2, gives P(h)>=A h^(4/3).
The following are new derivative-level consequences of that input.

### 5.1 Normalization drift

[Decimation drift transfer](../work/decimation-drift-transfer.md),
DT9--DT19, uses optimized convex secants and GHS to show

\[
 |E_{Q_L}(h)-E_P(h)|\le20\sqrt{D_L(h)}
\]

when D_L(h)<=1/4. For beta_L(a)=Q_L^(-1)(a^3), it then proves

\[
 \left|\log\frac{\beta_L(a)}{b(a)}\right|
       =O(L^{3/2}a^{3/4}),\qquad
 \left|\frac{d\log\beta_L}{d\log a}
       -\frac{d\log b}{d\log a}\right|
       =O(L^{3/4}a^{3/8}).
\]

The latter error is integrable against da/a at fixed L. The note gives
explicit constants, transfers fixed-amplitude and absolute-drift criteria,
and treats growing total periods L_n<=C a_n^(-alpha), alpha<1/2, on
geometric meshes. Its derivative estimates freeze each L_n; no derivative
of an integer-valued period schedule is taken.

The retained-site normalizer obeys
b_dec,L(La)=L^3 beta_L(a), so a fixed amplitude changes by L^(3-q)
in retained-site units. This density/mesh conversion must be retained.

### 5.2 Susceptibility response

[Decimation susceptibility transfer](../work/decimation-susceptibility.md)
adds Lee–Yang control of positive-field derivatives to the exact comparison.
The finite even zero products give, for k>=2,

\[
 |F^{(k)}(h)|\le(k-1)!\frac{F'(h)}{h^{k-1}}
                \le2(k-1)!\frac{F(h)}{h^k},
 \qquad F=P,Q_L.
\]

Symmetric second differences then control the actual susceptibility ratio
r_F(h)=hF''(h)/F'(h), with an error O(sqrt(D_L(h))). At fixed L this
is O(L^(3/4)h^(1/6)), integrable against dh/h. Consequently the signed
and absolute susceptibility-primitive criteria transfer between P and
Q_L. This connects the PA3 criterion directly to the actual coarse law.

**What is paid:** a change of exact description adds no uncontrolled
logarithmic-amplitude drift. **What is not paid:** convergence of the
retained critical response itself to a selected exponent. An unresolved
slow drift can be shared by both descriptions. The transfer estimates do
not construct a critical RG fixed point or prove V3.

## 6. Continuation: spatial response, temperature, and FK geometry

### 6.1 Where a fixed pressure fraction must be carried

[Susceptibility escape](../work/susceptibility-escape.md), SE7--SE15,
constructs an exact finite-source probability from nonnegative tilted
covariances. For a finite retained cube A and H=L^3h, its density is
proportional to

\[
 (H-u)\operatorname{Cov}_{u,A}(\sigma_{Lz},\sigma_{Lw})\,du,
 \qquad z,w\in A,\quad 0\le u\le H.
\]

Its total mass is exactly the finite-source pressure, including the
diagonal terms. The original-model arbitrary-field covariance comparison
and infrared bound imply, with epsilon=h^2L^3/P(h),

\[
 \limsup_{A\uparrow\mathbb Z^3}
 \Pi_{L,A,L^3h}\{|z-w|_\infty\le R\}
 \le\frac{\varepsilon}{2}
       +13C_{\rm IR}\left(\frac{LR}{\ell_P(h)}\right)^2.
\]

Thus in the sufficient pressure-preserving window epsilon->0, the
pressure-integrated response escapes every original radius o(ell_P).
A finite coarse window of diameter R capturing a fixed fraction theta
of the retained pressure must satisfy

\[
 (LR)^2\ge
 \frac{2\theta-\varepsilon}{26C_{\rm IR}}\,\ell_P(h)^2
 \qquad(\varepsilon<2\theta).
\]

This is a necessary spatial budget. No upper crossover estimate or
Gaussian assertion on the intermediate windows is made.

The same note defines the rescaled response-field probability

\[
 \rho_F^h(ds)=\frac{h^2(1-s)F''(sh)}{F(h)}\,ds,
 \qquad F=P,Q_L,\quad 0<s<1.
\]

Its normalization uses F'(0+)=0, which is established for these two
critical pressures. SE18--SE20 give its exact CDF and the transfer
bound

\[
 \sup_s|{\cal C}_{Q_L}^h(s)-{\cal C}_P^h(s)|
 \le15\sqrt{D_L(h)}=O(\varepsilon^{1/4}).
\]

A separate single-field susceptibility version, SE24, requires
h^2P''(h)/P(h)>37 sqrt(D_L(h)). No uniform susceptibility floor
has been proved. At pressure mesh a, the physical spatial scale is
a ell_P(b(a))=a^(5/2)/b(a); it is not ell_P measured in continuum
coordinates.

### 6.2 An actual nearest-neighbor thermal window

[Thermal pressure window](../work/thermal-pressure-window.md), TP1--TP8,
proves for beta_1>=beta_0>=0 and h>0

\[
 0\le\frac{h^2}{P_{\beta_0}(h)}
       -\frac{h^2}{P_{\beta_1}(h)}
 \le12(\beta_1-\beta_0).
\]

The derivation uses finite-volume GKS/GHS to bound the temperature
derivative by 3M_N(h)^2, integrates the inverse-pressure inequality
there, and then passes to the pressure limit. It does not differentiate
the infinite zero-field critical pressure in temperature.

Let tau(h)=12|beta-beta_c|ell_P(h)^2. When tau<1,

\[
 \frac1{1+\tau}\le\frac{P_\beta(h)}{P_{\beta_c}(h)}
                    \le\frac1{1-\tau}.
\]

For tau<=1/16, optimized differences and the Lee--Yang derivative
hierarchy further give

\[
 \frac{h|P_\beta'-P'|}{P}\le17\sqrt\tau,\qquad
 \frac{h^2|P_\beta''-P''|}{P}\le37\sqrt\tau,
\]
\[
 |E_{P_\beta}-E_P|\le24\sqrt\tau,\qquad
 |r_{P_\beta}-r_P|\le64\sqrt\tau.
\]

These are normalized additive response bounds, not relative
susceptibility convergence without a positive susceptibility floor.
TP15--TP20 also control inverse normalizers and their effective slopes.
A temperature depending on mesh has an additional variation term;
the note supplies a finite-difference temperature bound and an explicit
integrability condition rather than differentiating a frozen-parameter
estimate along such a path.

For joint exact decimation and temperature perturbation the two parameters
are L^3/ell_P^2 and 12 delta beta ell_P^2. Their product is
A=12 delta beta L^3. The pressure scale is continuous, nonincreasing
in field, and diverges at zero; the last fact follows from the existing
source comparison and divergent critical susceptibility. If A->0, choose
the field by

\[
 \ell_P(h)^2=L^3A^{-2/3}.
\]

TP23--TP24 then give pressure errors O(A^(1/3)) and elasticity and
susceptibility-ratio errors O(A^(1/6)) between the exact retained
description and the thermally perturbed pressure. This balances the
proved errors, with no optimal physical exponent assertion.

The dimensionless thermal cost agrees with the cost appearing in
session 4. Homogeneous pressure stability does not screen a plus boundary.
Only the nearest-neighbor temperature component of session 7's hardening
perturbation is covered; generated longer-range and multispin terms are
outside this result.

### 6.3 The FK geometry response cannot be dropped

[FK magnetic elasticity](../work/fk-magnetic-elasticity.md) keeps the
field dependence of the ordinary-bond FK law. Let S_h be the root-cluster
size in that law, including possible infinite clusters. Then

\[
 \chi(h)=c_{\rm col}(h)+G(h),\qquad
 c_{\rm col}(h)=
 \mathbb E_h[S_h\operatorname{sech}^2(hS_h);S_h<\infty],
\]
\[
 0\le G(h)\le M(h)/h-c_{\rm col}(h).
\]

The second term is the response of the cluster configuration. In finite
volume it is the variance per site of the conditional spin mean
T_h=sum_C |C|tanh(h|C|), and hence the ordinary-bond Fisher information
per site. The infinite-volume passage uses bounded root-cluster
approximations and positive-field pressure derivatives.

The new merger-monotonicity/FKG argument gives
H_N'(h)>=(h/2)Var_h(T_h) for ordinary-bond relative entropy H_N.
Its integrated thermodynamic consequence is

\[
 \frac12\int_0^h sG(s)\,ds
 \le d_{\rm FK}(h)\le hM(h)-P(h)\le P(h).
\]

A perfect matching and finite energy give an explicit c_beta>0 with
G(h)>=c_beta h^2 and d_FK(h)>=c_beta h^4/8 for 0<h<=1.
Thus literal frozen geometry misses a positive extensive response in
the actual finite-coupling model. This microscopic lower bound is too
small to determine its critical amplitude.

The spatial extension FM35--FM42 uses nonnegative weights. For
X=Psi_a(f), f>=0 Schwartz, the actual arbitrary-source bound supplies
uniform exponential moments. Consequently, on each bounded interval
0<=t<=t_0, the ordinary FK law under source tX obeys

\[
 \sup_a H_{a,f}(t)\le C_{f,t_0}t^4/8,\qquad
 \sup_a I_{a,f}(t)\le C_{f,t_0}t^2.
\]

Its total-variation change is therefore O(t^2), uniformly in mesh.
This controls a small spatial source. It does not justify freezing the
geometry in the homogeneous thermodynamic small-field limit.
The fixed-amplitude primitive still requires cancellation in the sum
of the color and geometry response fractions.

### 6.4 Boundary cost and agreement of normalization exponents

[Pressure/boundary scaling](../work/pressure-boundary-scaling.md)
defines the Gaussian variance normalizer mathfrak b(a) and retains the
exact identity b(a)/mathfrak b(a)=sqrt(v(a)). It uses the ordinary
plus-box mean divided by the original infinite free-state standard
deviation, denoted u_R in session 4; no inner pinned shell or plus-state
variance is substituted.

BS3--BS5 give an actual finite-field pressure window at
h=t mathfrak b(1/L), and in particular

\[
 \frac{e^{-12}}{(1+u_{\lfloor L/3\rfloor})^2}
 \le v(1/L)\le C_\psi.
\]

On the spatial dyadic meshes a_j, let c_j=log(1+u_{r_j}) and
z_j=log(C_psi/v(a_j)). The first batch's phase modulus and a
triangular-area estimate prove the finite-prefix inequality BS7:

\[
 \left(\max_{j\le N}z_j\right)^2
 \le z_0^2+Kz_0+2K(12+\log C_\psi)N
                      +4K\sum_{j=1}^N c_j .
\]

Accordingly, sum_(j<=N)c_j=o(N^2) implies agreement of the logarithmic
normalization exponents whenever either exists. A uniformly bounded
prefix average gives b/mathfrak b>=exp[-O(sqrt(log(1/a)))] and a
constant upper bound. Session 4's weaker liminf average supplies that
agreement only on terminal fractions of selected long logarithmic
blocks. It is not an all-scale average bound. No such boundary average,
actual exponent, or fixed normalization amplitude is proved here.

## 7. Third batch: complete scalar transfer and local source comparisons

### 7.1 Summable pair interactions and the full scalar hardening window

[Pair-interaction pressure](../work/pair-interaction-pressure.md)
extends TP1 to symmetric summable ferromagnetic kernels J,K. With
unordered-edge coupling distance

\[
 d_{\rm pair}(J,K)=\frac12\sum_z|K_z-J_z|,
\]

it proves

\[
 \left|\frac{h^2}{P_K(h)}-\frac{h^2}{P_J(h)}\right|
 \le4d_{\rm pair}(J,K).
\]

Individual coupling changes may have either sign along the straight
ferromagnetic path. The theorem needs no moment of the interaction
range. Positive-field derivative and inverse-normalizer bounds pass
through finite-range truncations.

This pays the entire first-order pair action in session 7's hardening
expansion, including the range-two terms. Its distance from the
nearest-neighbor model at the same beta is exactly
(9 beta+15 beta^2)/(8g). The complete many-spin remainder is kept,
not replaced by that pair approximation.

For the actual quartic magnetic pressure mathcal P_(beta,g), define

\[
 \theta(h,g,\beta)=
       (|\beta-\beta_I|+g^{-1})\,\frac{P(h)}{h^2}.
\]

At small theta, the note proves

\[
 \left|\frac{\mathcal P_{\beta,g}(h)}{P(h)}-1\right|
 \le C\theta,
\]

and normalized magnetization, susceptibility and response-shape errors
are O(sqrt(theta)). The spatially complete local expansion is used only
for its scalar pressure remainder; actual quartic Griffiths--Simon
regularity supplies the derivative estimates. No GHS inequality is
assumed along a generated multispin interaction path.

The decisive remainder estimate is the consequence

\[
 \frac1{g^2P(h)}
 \le A^{-3}\left(\frac{P(h)}{g h^2}\right)^2
 \quad\text{of}\quad P(h)\ge A h^{4/3}.
\]

Thus the absolute O(g^-2) effective-action remainder is already paid
in the displayed relative-pressure window. Using session 7's quantitative
critical shift, the sufficient condition at the soft model's own
critical coupling is

\[
 \frac{\log(2g)}g\,\ell_P(h)^2\longrightarrow0.
\]

Both thermodynamic limits are taken in this theorem. It is a joint
small-field/large-hardening homogeneous comparison, not spatial field
universality at fixed g or a fixed-amplitude theorem.

### 7.2 Local even scores have a controlled critical tangent

[Local even response](../work/local-even-response.md) uses an exact
finite-path inverse to the spin-to-FK-bond channel. For an even spin
set A and a finite edge set E_A with odd boundary A,

\[
 \mathbb E\left[
   \prod_{e\in E_A}\left(\frac{2\omega_e}{p_e}-1\right)
      \,\middle|\,\sigma\right]=\sigma_A.
\]

Monotone ordinary-FK field coupling and the GHS pair increment
bound yield an explicit constant C_beta(F) for every fixed local
even F:

\[
 |\langle F\rangle_{\mathbf h}-\langle F\rangle_0|
 \le C_\beta(F)M_\beta(\|\mathbf h\|_\infty)^2,\qquad
 \mathbf h\ge0.
\]

The constant is a finite Walsh/connecting-path norm. It grows with
the support geometry and is not asserted uniform over arbitrary
composite observables.

For U_a=sum_x u_(a,x) tau_x F with sum|u_a|=O(a^-3), GKS Taylor
coefficient domination extends the result to every fixed signed or
complex Schwartz-source ball:

\[
 \left|\operatorname{Cov}_\mu
   \left(U_a,e^{\sum_jz_j\Psi_a(f_j)}\right)\right|
 \le C_{F,f,T}\,\ell_P(b(a))^2.
\]

Real log-generating-functional tangents and every fixed mixed-moment
response have the same bound. The homogeneous inverse-pressure
tangent obeys |partial_lambda(h^2/P_lambda)|_(lambda=0)<=4C_beta(F).

The full function norm in session 7's local expansion can be converted
to this Walsh/forest norm by choosing its exponential support weight
strictly above log(2c_beta), c_beta=2/(1-exp(-2beta))-1.
Consequently the complete zero-source hardening remainder has a
source-response tangent O(g^-2 ell_P(b(a))^2) in observation
volumes O(a^-3). The remainder's source dependence and a uniform
estimate along the nonlinear multispin interpolation are separate
requirements. This theorem supplies the initial physical tangent;
it does not discard those requirements.

### 7.3 FK source entropy identifies covariance fluctuations

[FK source entropy tangents](../work/fk-source-entropy-tangents.md)
uses the actual pressure normalization and, for f>=0, the cluster
observables

\[
 B_a(f)=\sum_Cm_{a,C}(f)^2,\qquad
 D_a(f)=\sum_Cm_{a,C}(f)^4.
\]

Uniform pressure-source moments give the genuine uniform expansion

\[
 \left|\mathcal H_a(t)-\frac{t^4}{8}\operatorname{Var}B_a(f)\right|
 \le\frac{C_6}{6}t^6 .
\]

More strongly, for any prescribed t_*>0,

\[
 \mathcal H_a(t_*)\to0
 \quad\Longleftrightarrow\quad
 \operatorname{Var}B_a(f)\to0
 \quad\Longleftrightarrow\quad
 \mathcal H_a(t)\to0\ \text{for every fixed }t\ge0.
\]

The proof gives explicit moduli; the reverse variance bound is
O(mathcal H_a(t_*)^(1/3)). This is concentration of conditional
covariance, not convergence of its mean or its scale amplitude.

Merger monotonicity also controls signed conditional covariance by
one positive envelope. For real f and g>=|f|,

\[
 \left|\mathbb E e^{it\Psi_a(f)}
       -e^{-t^2\operatorname{Var}\Psi_a(f)/2}\right|
 \le\frac{t^4}{4}\mathbb E D_a(g).
\]

There is a finite-dimensional version. Under the available uniform
moments, E D_a(g)->0 is equivalent to the maximum g-weighted
FK cluster mass tending to zero in probability. It would force
Gaussian tangents once covariance convergence is supplied.

The complementary exact identity
kappa_4(Psi_a(f))=3 Var B_a(f)-2 E D_a(f), together with the entropy
expansion, gives a finite-source non-Gaussian certificate with
explicit error. Persistent cluster fourth mass and sufficiently
small geometric entropy would suffice. Neither asymptotic estimate
has been proved. Joint subsequences retain B and D as conditional
second- and fourth-moment records of the field.

### 7.4 Sparse omissions can preserve the actual variance normalization

[Sparse source normalization](../work/sparse-source-normalization.md)
works first with the actual Gaussian spin sum
Y_R=sum_x psi(x/R)sigma_x and V_R=Var(Y_R). Gaussian autocorrelation
and the Cauchy--Schwarz bound for a translated source give
c_R(x)=Cov(sigma_x,Y_R)<=V_R/(kappa_R R^3), uniformly in x,
with kappa_R bounded below for R>=1.

For a deterministic mask 0<=eta<=1, let its weighted volume
fraction be rho=R^-3 sum_x eta_x psi(x/R). This yields a
relative variance-loss bound O(rho), and corresponding relative
moment comparisons for sources dominated by the Gaussian.
No pressure-variance lower bound is needed.

For a code-adaptive mask, the source-omission error instead obeys
a relative L^2 bound of order

\[
 \sqrt{\rho\,[D(\nu\Vert\mu)+I(\text{mask};\text{record})+1]}.
\]

The reference/candidate laws, selector, and per-output sparsity
premises are explicit in the note. Combining them with session 10's
finite local response codes gives a mesoscopic sufficient range
3/4<alpha<1 for cells of side R^alpha: the resulting relative
L^2 errors are summable on geometric scales.

Separately, Gaussian-dominated pressure-scale source changes have
partition and relative-entropy costs O(rho), hence O(N/R^3)
for N changed sites in a fixed physical observation box. Signed
profiles are allowed, with arbitrary real source backgrounds for
the entropy comparison. This pays actual sparse source representations. It
does not delete interactions, control order-one plus-boundary
fields, or assert that the physical nonlinear RG error is a
code-measurable sparse mask.

## 8. Best next research targets

The new continuity and transfer bounds are adequate for their stated roles;
do not repeat them without a new issue. Concentrate the next batch on one
of the following substantive missing estimates:

1. **Actual spatial susceptibility cancellation.** Study the color
   posterior and FK geometry covariance together, or obtain a summable
   error from the retained critical interaction on windows large enough
   to retain the pressure response. Section 6.1 supplies a necessary
   spatial budget; Section 6.3 shows why the geometry derivative must
   be kept. Control of the signed primitive of hQ_L''/Q_L'-(p-1)
   then transfers to P by Section 5. A pointwise limiting exponent or
   the microscopic geometry floor alone is not enough.
2. **One pressure orbit and one independent scale.** Prove convergence of
   the actual signed dyadic defect series and the scale-3 ratio. PC28
   supplies the complete phase interpolation; no all-phase dyadic premise
   needs to be added.
3. **Actual Gaussian variance convergence.** Prove Cauchy control for
   v_(1/n)(1), v_(1/n)(2), v_(1/n)(3), including positive radius-1 mass,
   or control the magnetic/radial mismatch in GP29. Integer-mesh
   convergence now suffices for the full-real-mesh quantifier.
4. **Integrate the actual local-score response.** Section 7.1 pays
   homogeneous scalar hardening, and Section 7.2 pays the initial
   complete even-score tangent on spatial source balls. Prove a
   uniform estimate along the specified full critical interpolation,
   including its source-dependent insertions, or directly compare
   successive actual spatial source laws with a summable error.
   The scalar comparison alone does not do this.
5. **Pay the coherent boundary response.** Section 7.4 controls sparse
   source omissions, even relative to the actual Gaussian variance.
   Derive a bound on the ordinary plus-boundary averages in Section
   6.4, or an actual-law comparison for the remaining coarse boundary
   means. Information-limited sparse masks do not represent an
   arbitrary order-one plus boundary.

There is no claim that these outstanding estimates are routine. They are
the mathematical limit reached in this batch, rather than a missing
interpolation or an unexamined change of normalization.

## 9. Source ledger and continuation notes

The following baseline manuscripts were read where relevant, without a new
independent audit:

* session-2/work/pressure-dilation.md, especially Sections 1--3 and 7--9:
  V3, regular variation, and the separate amplitude/high-order obligations.
* session-2/work/pressure-scaling.md and source-growth.md:
  the actual pressure, source comparison, moment bounds and normalization.
* session-1/work/symmetry-09.md, Sections 7--9:
  posterior selection versus amplitude selection for positive transport.
* session-2/work/balaban-decimation-pressure.md, blob
  `60bbf649712a1209f75edee0a1ca282097e7cd7e`:
  the exact marginal pressure comparison imported in Section 5.
* Duminil-Copin--Tassion, [arXiv:1502.03050v3][dct], Proposition 2.3
  and Section 2.6: small-field magnetization lower bound.
* Duminil-Copin--Panis, [arXiv:2404.05700v2][dcp], Theorem 1.5:
  the three-dimensional eta<=1/2 conclusion assumes existence of eta;
  no exponent existence or fixed amplitude is imported from it.

The continuation additionally used the following named inputs at its
starting snapshot; each new work note records its precise scope:

* session-4/work/pressure-scale.md, wired-mass.md and
  thermal-compensation.md: ordinary boundary means, the conditional
  liminf averaged boundary criterion, and the thermal cost.
* session-5/work/scalar-influence-escape.md and
  scalar-pressure-window.md: original-model covariance domination,
  influence escape, and the source-preserving scalar pressure window.
* session-7/output/status.md: the critical-temperature convergence
  and the remaining response problem for the complete hardening action.
  No conclusion for generated multispin terms is imported.
* The ordinary-FK finite-graph field coupling and applicable FKG
  framework, with primary references and exact infinite-cluster
  conventions listed in fk-magnetic-elasticity.md.
* Critical continuity and divergent critical susceptibility, with the
  primary sources and finite-volume passage stated in
  thermal-pressure-window.md and susceptibility-escape.md.

The third batch's additional dependencies are recorded in its four
notes, especially session 7's local-effective-action.md,
critical-shift-quantitative.md and quartic-transfer.md; session 10's
entropy-controlled-boundary-stencils.md and field-removal-source-budget.md;
and session 8's entropy-mode-transport.md. The actual quartic
Griffiths--Simon approximation is checked in the primary source
identified in pair-interaction-pressure.md. The finite-graph
Edwards--Sokal field coupling is checked in the general appendix of
Camia--Jiang--Newman, arXiv:1709.00582v2. The sources are used at
their stated model and source scopes.

Each work note contains its full new derivation and exact applicability
conditions. The repository task continues to use the same fixed model and
completion standard. No theorem for a cluster example, a pressure proxy or
a different normalization has been substituted for that goal.

[bdp]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-decimation-pressure.md
[dct]: https://arxiv.org/html/1502.03050v3
[dcp]: https://arxiv.org/html/2404.05700v2
