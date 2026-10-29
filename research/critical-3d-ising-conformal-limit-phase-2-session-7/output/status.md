# Research status — Phase 2, session 7

Updated: 2026-10-29. Twelfth exploration batch.
The complete [ENTRY.md](../ENTRY.md), including the refreshed remote
copy, was reread. The original nearest-neighbor Ising model, critical
free state, all-real-mesh quantifiers, Schwartz tests and fixed
pure-power normalization target are unchanged.

**The full non-Gaussian conformal-limit proposition remains open and
has not been refuted.** Four new manuscripts advance the interfaces
left by the eleventh batch:

- At each fixed positive hardness, complete bounded local bond marks
  have a deterministic IIC coefficient. Their empirical cluster
  means and the complete selection contrast now concentrate under
  the actual squared-source-mass bias. The original Ising degree
  histogram is identified separately from published Ising inputs.
- Along the actual critical hardening curve, the complete source
  drift disappears from the integrated variance-normalized shape
  response. A formula in raw cluster masses leaves the full bond
  geometry covariance as the remaining comparison problem.
- Completion critical temperatures converge in relative error
  uniformly over every positive hardness. The normalized local
  family includes both a pure-quartic weak endpoint and the
  critical Ising hard endpoint.
- One qualitative alphabet selection, uniform over all positive
  hardnesses and all completion critical Gibbs states, transports
  entire sources and full fields with any prescribed vanishing
  accuracy. Admissible tilted laws have an explicit transport bound.

These are author derivations with inherited and published inputs
identified in the manuscripts. They are not independent review,
formal certification or claims of priority. The inherited Phase-1
reflected-current input retains its recorded status. Unchanged
proofs were not re-audited.

The preceding unit commit is
[2ae319ca](https://github.com/ACACIA0047/ising-model-cache/commit/2ae319ca889d8d4f64a4018440ce21c58a08e345).
Its BP, ET, SX and DG manuscripts remain the eleventh-batch record.
The tenth-batch handoff is available at
[f9ecdbe4](https://github.com/ACACIA0047/ising-model-cache/commit/f9ecdbe4a859791e71e7ae799a3b9d6b2f78bb2f).

## 1. Fixed-model IIC coefficients and empirical concentration

The new
[cluster-iic-scalar-identification.md](../work/cluster-iic-scalar-identification.md)
(IM1–IM39) uses the concurrent session-8 [CI] and [QC] results at
40a552f42f1e9cab3f39244c310d57bcc18f3796. Those notes supply the
actual quartic current IIC and two-endpoint product theorem through
their weighted splitting argument. Association alone is not used
as a substitute for that theorem.

The own-sign source law is retained exactly. Its bounded
degree-dependent tilt changes the physical-root IIC into the
own-sign IIC. The radial law has density proportional to
\(r^{d_x}\rho_g(dr)\), including at the root, and the subsequent
independent sprinkling uses \(1-e^{-\beta r_xr_y}\) on a zero-count
edge. These kernels identify the FK law conditioned on a distant
connection. The two disjoint endpoint windows therefore converge
in total variation to a product of the corresponding FK IIC
window laws.

Let \(\nu_g\) denote that rooted FK IIC law, and set
\[
 a_g(f)=\nu_g(f)
 \tag{S12.1}
\]
for every bounded bond mark that is uniformly approximable by
finite-window marks. This is a positive unital contraction in the
supremum norm. Uniform approximation retains the complete radial
remainders of CC and BD.

For a nonzero nonnegative summable source \(w\), write
\[
 S_w=\sum_xw_xs_x,\quad V_w=E S_w^2,\quad
 \chi_w=V_w/\|w\|_2^2,\quad W_C=\sum_{x\in C}w_x.
\]
The actual squared-source-mass bias is
\(\mathbb Q_w(d\omega,C)=V_w^{-1}W_C^2\mathbb P(d\omega)\).
For \(\eta_{C,w}(f)=W_C^{-1}\sum_{x\in C}w_x f_x\), IM12 gives
the exact near/far consequence
\[
 E_{\mathbb Q_w}|\eta_{C,w}(f)-a_g(f)|^2
 \le
 4\|f\|_\infty^2\,\frac{\chi_H(L)}{\chi_w}+e_{f,g}(L),
 \qquad e_{f,g}(L)\longrightarrow0 .
 \tag{S12.2}
\]
Here \(H(y)=E[s_0s_y]\), \(\chi_H(L)=\sum_{|y|\le L}H(y)\),
and \(e_{f,g}\) is the centered two-endpoint conditional product
modulus. IM1–IM35 only use its qualitative convergence; the late
concurrent continuation below adds fixed-window rates.

Consequently every source sequence with \(\chi_w\to\infty\)
has the same deterministic limiting empirical mean, in every
fixed \(L^p(\mathbb Q_w)\). No gradient condition on this source
sequence or separate walk-mixing hypothesis is needed.
A countable cylinder metric also gives convergence of the
weighted empirical rooted bond-environment law. This is not
total-variation convergence on the entire infinite environment.

IM16–IM24 transfer the same coefficient to signed Schwartz
sources, all fixed mixed moments, complete fields in \(H_{-6}\),
and entire finite-dimensional source functions. The proof uses
small residual \(L^2\) norms and uniform Gaussian source envelopes.
It does not claim a vanishing residual \(\psi_2\) norm.

### Complete physical coefficients and the selection contrast

At sufficiently large fixed \(g\), the complete bounded bond marks
\(\rho=E[r\mid\omega]\), \(q\), and BD's quadratic-degree
representative \(q^{[2]}\) all have the same physical replacement
property. CI identifies the physical/own-sign amplitude for every
fixed positive \(g\). Uniqueness of the scalar representative gives
\[
 a_g(\rho)=a_g(q)=a_g(q^{[2]})=c_g=\ell_s^{-1}>0 .
 \tag{S12.3}
\]
In particular the complete \(O(g^{-3})\) coefficient in BD remains
inside this identified number; it is not deleted at fixed hardness.
All constructed complete bounded contact marks have their paid
IIC mean zero, including \(Z_f\), \(k-I\), and each fixed-index
radial Ward representative.

Combining IM with session 6's [CMC] ambient concentration gives,
for its Gaussian or product-sech sources and \(5/12<b<1\),
\[
 \eta_{C,w_R}(f-\overline f_{R^b})
       \longrightarrow \nu_g(f)-E_{\mathbb P}f
              \quad\hbox{in every fixed }L^p(\mathbb Q_R).
 \tag{S12.4}
\]
The selection contrast is now a fixed number, generally nonzero.
CMC's \(k-I\) example still has zero IIC mean, negative ordinary
mean, and positive contrast. The previous fixed-\(g\) scalar
variance and drifting-mean gaps are closed under the stated
CI/QC inputs. No ordinary-Gibbs-mean replacement is inferred.

### Late concurrent rates and hardness uniformity

While this batch was being published, session 8 added [QE] and
[CQ] at fc79a57bdfffa2f19744fa361ed6b80da2e63ecf. IM36–IM39
records their consequences with the exact own-sign tilt and
FK kernels retained. For a fixed local bounded bond mark and
fixed quartic hardness,
\[
 \|\eta_{C,w}(f)-\nu_g(f)\|_{L^p(\mathbb Q_w)}
 \le C_{g,f,p,b}[\log\log(e^e+\chi_w)]^{-b},
 \qquad 0<b<1/[2\max\{p,2\}].
\]
For a complete quasilocal mark, the corresponding bound keeps
both its fixed-window constant and its explicit supremum-norm
localization error. No rate for growing windows is inferred.

CQ supplies qualitative uniform endpoint products on every
half-line \(g\in[g_0,\infty]\). Bounded own-sign tilts and
common cylinder-approximation errors transfer that conclusion
to arbitrary bounded families of complete bond marks; the
marks need not be continuous in the parameter. IM39 gives
uniform empirical concentration when the source susceptibilities
diverge uniformly. The weak endpoint \(g\downarrow0\) is outside
this IIC statement. The new quantitative QE rate remains
fixed-model and fixed-window.

## 2. The original Ising degree histogram is deterministic

IM's Ising argument uses [Panis] Theorem 1.1, Theorem 2.5 and
Proposition 2.6 directly in dimension three. Sourced current
inside/exterior mixing, followed by the independent sprinkling
kernel on disjoint windows, gives the required FK endpoint product.
This is an original-model argument with no exchange of
\(g\to\infty\) and observation-scale limits.

For the original critical Ising FK IIC \(\nu_I\), define
\[
 p_j^I=\nu_I(k_0=j),\qquad m_2^I=\nu_I(k_0^2).
 \tag{S12.5}
\]
Every weighted degree fraction converges in every fixed biased
\(L^p\) to \(p_j^I\), whenever \(\chi_w\to\infty\).
For DG's product-sech source, its exact affine histogram
identities then identify the previously free coordinate:
\[
 U_R\longrightarrow u_I
      =\frac{m_2^I-z_2^{\rm sq}}{c_2^{\rm sq}},\qquad
 p_j^I=\pi_j(u_I).
 \tag{S12.6}
\]
The closed-neighbor degree records likewise converge to the
constants in IM34. Since the IIC root has an infinite component,
\(p_0^I=0\). DG's retained exact positivity certificate yields
\[
 p_j^I\ge\frac1{97200}\quad(1\le j\le6),\qquad
 u_I\in J_{\beta_c^I}\subset[0,3],\quad u_I\ge\ell_{\beta_c^I}.
 \tag{S12.7}
\]
No numerical value or closed form for \(u_I\) is calculated.
The old formal feasibility of every \(u\in[1,3]\) was an
insufficiency result for the listed finite constraints; it
neither locates this actual IIC value in \([1,3]\) nor provides
a family of attainable FK laws.

## 3. The complete critical shape response reduces to geometry

The new
[critical-geometric-flow.md](../work/critical-geometric-flow.md)
(GF1–GF36) combines BP's actual Lipschitz critical curve with SX's
complete retained response and IM's fixed-model coefficients.

Write \(\tau=1/g\), \(b(\tau)=\beta_c(1/\tau)\), \(b(0)=\beta_c^I\).
For sufficiently small fixed \(T\), \(b\in W^{1,\infty}([0,T])\).
Retain the complete coefficient
\(\rho_\tau=E[r\mid\omega]\), and define almost everywhere
\[
 A_\tau=\partial_\tau\rho_\tau+b'(\tau)\partial_\beta\rho_\tau,
 \quad c_\tau=a_\tau(\rho_\tau),\quad d_\tau=a_\tau(A_\tau),
 \quad\lambda_\tau=d_\tau/c_\tau .
 \tag{S12.8}
\]
Here \(a_\tau\) is the fixed-parameter IIC functional; \(A_\tau\)
is a mark, not a measure derivative. The complete rooted
coefficient norms and \(1/2\le\rho_\tau\le3/2\) give bounded
measurable \(\lambda_\tau\). No derivative of the IIC law or
identity \(\lambda_\tau=(\log c_\tau)'\) is assumed.

For retained sources \(Z_u=\sum_xu_xs_x\rho_{\tau,x}\), their
parameter derivative decomposes as
\[
 D_u=\sum_xu_xs_x A_{\tau,x}
      =\lambda_\tau Z_u+\xi_u .
\]
The scalar term cancels exactly in each variance-normalized
shape response. IM makes the normalized residual \(\xi_u\)
small at every fixed positive \(\tau\). Uniform Gaussian source
envelopes and dominated convergence then pay its integrated
contribution:
\[
 \int_0^T\varepsilon_R(\tau)\,d\tau\longrightarrow0 .
 \tag{S12.9}
\]
This needs no IIC convergence rate uniform in changing hardness.
The late CQ input further gives GF36:
\(\operatorname*{ess\,sup}_{0<\tau\le T}\varepsilon_R(\tau)\to0\).
The complete derivative marks have common bounded localization
errors by SX, even though \(b'\) is only measurable. Thus the
integral above is bounded by \(T\varepsilon_R^*\). This is
qualitative uniformity; no effective uniform radius rate is
supplied.

### Integration precedes the infinite-volume limit

On each finite observation graph let
\(\Psi=\partial_\tau H+b'\partial_\beta H\) be the full
color-zero bond score, with all orders and boundary terms kept.
The exact finite response splits into source drift and
variance-subtracted covariance against \(\Psi\).

GF18 first takes the graph limit of the **integrated** geometric
response at fixed observation radius \(R\). Its existence follows
from the exact endpoint identity and the separately convergent
source-drift integral. Only afterwards is \(R\to\infty\) taken.
No pointwise derivative of an infinite-volume Gibbs state or
covariance with an infinite extensive score is asserted.

Using fixed-endpoint physical/own-sign matching, GF25 also
replaces the retained sources by raw sign sources. If
\(\mathcal I^S_{z,R}(T)\) denotes this ordered integrated
raw-sign geometric response, then
\[
 M^\phi_{z,R}(T)-M^I_{z,R}(0)
           =\mathcal I^S_{z,R}(T)+o(1),
 \tag{S12.10}
\]
uniformly on compact finite complex source sets, with every
fixed source derivative and mixed moment. Both endpoint
generating functions use their own positive-bump variances.

The raw fourth-order integrand is especially explicit. For
cluster source masses \(M_C\), put
\(\mathcal T=\sum_C M_C^2\), \(\mathcal U=\sum_C M_C^4\),
and \(W=E\mathcal T\). GF26 gives
\[
 \mathcal G_4^S=
 W^{-2}\left\{
  \operatorname{Cov}(3\mathcal T^2-2\mathcal U,\Psi)
  -2\frac{E(3\mathcal T^2-2\mathcal U)}{W}
                         \operatorname{Cov}(\mathcal T,\Psi)
 \right\}.
 \tag{S12.11}
\]
GF27 gives the corresponding entire-source formula through
finite products of cluster \(\cosh\)'s, without division by a
possibly zero product or a zero-free logarithm assumption.

The remaining comparison criterion is exactly GF35:
\(\mathcal I^S_{z,R}(T)\to0\) on every compact source set.
**It is not proved.** A selected cluster's deterministic
degree mean does not control covariance with
\(\sum_x k_x^2\) throughout the graph. The edge count,
boundary-degree terms and complete higher-order action also
remain. SX's high-color cancellation and the complete source
drift no longer form separate outstanding shape obligations.

### The amplitude conversion is also explicit

The retained and raw-sign geometric log-variance integrals
differ in the large-\(R\) limit by
\[
 2\left[\log c_T-\int_0^T\lambda_\tau\,d\tau\right].
 \tag{S12.12}
\]
GF33 uses the complete contact and coefficient expansions to give
\[
 c_\tau=1+a_0\tau+O(\tau^2),\qquad
 \lambda_\tau=a_0+O(\tau),\qquad
 a_0=(6\beta_c^I-3/2)/8 .
 \tag{S12.13}
\]
Thus the difference in S12.12 is \(O(T^2)\). This does not
establish convergence of either geometric amplitude integral.
The local physical/own-sign conversion \(c_\tau\) is distinct
from the pure-power infrared amplitude still required by the
original problem.

BP's finite sign-variance calibration paths remain available:
fix the observation graph first, use uniform path convergence
and weak-* bounded-slope convergence in its finite integral,
and then take the ordered graph and observation-scale limits.
They do not supply a uniform infinite-volume response estimate.

## 4. Relative critical convergence and both hardness endpoints

The new
[completion-compactified-hardness.md](../work/completion-compactified-hardness.md)
(CH1–CH35) normalizes the entire family by
\[
 \alpha(g)=\min(g^{1/4},1),\quad z=\alpha(g)\phi,\quad
 w(g)=\alpha(g)^2,\quad \lambda(g)=\beta_c(g)/w(g).
 \tag{S12.14}
\]
For \(0<g\le1\), the normalized radial prior is proportional to
\(e^{-z^4+t z^2}\), where \(t=2\sqrt g\in(0,2]\). Positive
Gaussian quadrature commutes exactly with this scaling.

CH checks the CS finite-block hypotheses uniformly for the
compact mass family \(t\in[0,2]\), including zero. The actual
DSS potential/matrix assumptions and the GPPS arbitrary-real
quadratic-coefficient scope are retained. Uniform lower
susceptibility certificates and upper infrared witnesses give
continuous positive critical thresholds and uniform quadrature
threshold convergence on that compact family. In particular
\[
 \frac{\beta_c(g)}{\sqrt g}
       \longrightarrow\kappa_{\rm pure\ quartic}>0
             \quad(g\downarrow0).
 \tag{S12.15}
\]
This is the critical coupling of the normalized pure-quartic
prior; it is not a numerically evaluated constant.

Combining that endpoint with compact positive-hardness
convergence and BP's all-order hardening bound gives
\[
 \sup_{g>0}\frac{|\beta_c^{[N]}(g)-\beta_c(g)|}{w(g)}
       \longrightarrow0,\qquad
 \boxed{\sup_{g>0}\left|
      \frac{\beta_c^{[N]}(g)}{\beta_c(g)}-1
                    \right|\longrightarrow0.}
 \tag{S12.16}
\]
The relative statement strengthens the preceding absolute
threshold result. No effective rate in \(N\) is obtained.

CH also establishes a normalized joint quartic exponential
bound for every completion critical Gibbs state, uniformly
over \(g>0\) and every quadrature order:
\[
 E_\nu\exp\left(b\sum_{x\in\Lambda}z_x^4\right)
                      \le e^{C|\Lambda|}.
 \tag{S12.17}
\]
The checkerboard proof begins with finite alphabets, proves
the bound before taking limits, and supplies the required
temperedness without assuming translation invariance.

At the hard endpoint, every such state has
\(E||\phi_x|-1|^p\le C_p g^{-p/2}\), uniformly in the
quadrature order. Local DLR passage and critical Ising
uniqueness identify the limit even for arbitrary fixed order,
including \(N=1\). At the weak endpoint, \(N\to\infty\)
is required to recover the actual pure-quartic critical state.

The normalized actual critical family is locally continuous
on \([0,\infty]\). Uniform local convergence over all
completion critical states holds with every fixed
quadratic-exponential cost, and hence with local
\(\psi_2\) transport cost. Finite normalized cube variances
are continuous and have a positive minimum on this
compactified parameter space.

## 5. Global entire-source and full-field completion transport

The new
[global-completion-transport.md](../work/global-completion-transport.md)
(GT1–GT26) uses CH's uniform local hypotheses to remove ET's
compact positive-hardness restriction.

Let \(v_{g,a}\) be the actual quartic variance of the fixed
positive reference bump, and normalize both actual and
completion fields by this same number. For any prescribed
sequence \(0<\eta_n\le1\) tending to zero, there exists a
nondecreasing alphabet cutoff \(N_n\ge n\) with the following
property. For every real mesh \(0<a\le1/2\),
\(n=\lceil1/a\rceil\), every \(g>0\), every \(N\ge N_n\),
and every completion critical Gibbs state, one coupling of
the complete configurations satisfies
\[
 \|\Psi_{Q,a}(f)-\Psi_{g,a}(f)\|_{\psi_2}
       \le C\eta_n S_4(f),\qquad
 \left\|\|\Psi_{Q,a}-\Psi_{g,a}\|_{-5}\right\|_{\psi_2}
       \le C\eta_n ,
 \tag{S12.18}
\]
where \(S_4(f)=\sup_x(1+|x|)^4|f(x)|\).
Constants are independent of hardness, order, mesh and state.
No symmetry or translation invariance of the completion
state is required.

Both fields have uniform Gaussian tails in \(H_{-19/4}\),
hence tightness in \(H_{-5}\). The explicit Hermite estimate
\(S_4(e_\gamma)\le C(1+|\gamma|)^3\) sums the source error
directly. It also upgrades ET's old unspecified Hilbert
modulus to \(O(1/n)\) in \(H_{-5}\) for its own selected
\(1/n\) source accuracy.

Entire source expectations on every bounded complex Schwartz
set, and all fixed complex source derivatives and mixed
moments, differ by \(O(\eta_n)\). For real finite source
vectors \(Y\), magnetic and quadratic tilts
\(U(Y)=t\cdot Y+\tfrac12Y^\mathsf T K Y\) are included when
the positive quadratic part stays strictly within GT23's
Gaussian margin. The denominators and actual full-law
couplings are controlled, giving
\[
 W_p^{H_{-5}}\bigl(\mathcal L(\Psi_Q)^U,
                        \mathcal L(\Psi_g)^U\bigr)
        \le C_{p,U}\eta_n^{1/p}\quad(p\ge1).
 \tag{S12.19}
\]
In particular \(W_1\) and tilted mixed-moment errors are
\(O(\eta_n)\). Fixed negative quadratic forms are allowed;
unrestricted positive quadratic or quartic tilts are not.

The same cutoff works for any moving \(g(a)>0\), including
oscillation or either endpoint. This compares a completion
with the actual model at the same hardness. It does not
compare two different hardnesses at a growing observation
scale. The chosen accuracy is not an effective rate in
alphabet size, and the cutoff may grow very rapidly.

## 6. Retained bridges and the next unpaid mechanisms

| Record | Current role and limitation |
| --- | --- |
| [BP](../work/bond-parameter-comparison.md) | Actual Lipschitz critical curve, uniformly bounded finite sign-calibration slopes, and all-order hardening bounds. CH strengthens the global threshold conclusion to relative convergence. |
| [CC/BD](../work/bond-observable-response.md) | Complete bounded physical representatives and paid conditional noise/contacts. IM now identifies their fixed-hardness IIC coefficient; the higher-order term remains included. |
| [CS/ET](../work/completion-entire-transport.md) | Subcritical certificates, own-critical local limits and exponential transport mechanism. CH/GT extend their parameter range and full-field accuracy. |
| [CK](../work/conditional-completion-transport.md) | Explicit logarithmic-alphabet comparison in finite calibrated boxes. This is separate from GT's qualitative cutoff at infinite own criticality. |
| [SW](../work/susceptibility-adaptive-window.md) | Susceptibility-adaptive original-Ising/resolvent windows and their full-field coupling under the stated conditions. |
| [HH](../work/homogeneous-hardening-window.md) | Actual quartic/original-Ising field comparison under \(a^2g\to\infty\). Local endpoint convergence alone does not enlarge this window. |
| [RP](../work/reflection-positive-pair-family.md) | Exact Gaussian resolvent reference and its separate \(ag\to\infty\) comparison window. |
| [QB](../work/quartic-boundary-capture.md) | Actual-critical free-box endpoint capture; its inherited reflected-current proof status is retained. |

The next substantive targets are:

1. **The full geometric response GF35.** Estimate or cancel the
   variance-subtracted covariance of raw cluster mass observables
   with the complete extensive bond action along the critical
   path. The fixed-model mark mean, high-color cancellation,
   and integrated source drift are already accounted for.
2. **Quantitative changing-parameter control.** Obtain an
   effective uniform IIC/field rate for complete changing
   marks or an own-critical alphabet-versus-observation-scale
   rate. QE now pays fixed-model, fixed-window rates, and CQ
   pays qualitative hardness uniformity through infinity.
   Neither supplies the remaining effective uniform rates.
3. **A compatible homogeneous infrared construction.** Prove
   same-model scale convergence, a common exponent, a fixed
   nonzero amplitude and an onset compatible with a hardening
   bridge. The retained sufficient interface still includes
   \(L_{\rm IR}(g)=o(g^{1/(3-2\Delta)})\) and a convergent
   positive infrared amplitude, for \(\Delta\in(1/2,1)\),
   under its stated one-side tightness premise.

The original outstanding conclusions remain a nonzero fixed
pure-power limit without subsequences, non-Gaussianity, full
rotations, smooth off-diagonal Schwinger functions and complete
Möbius covariance. The new fixed physical/own-sign coefficient
is not the missing infrared normalization.

## 7. Provenance, concurrency and publication

The batch started at
40a552f42f1e9cab3f39244c310d57bcc18f3796.
The comparison from the preceding unit commit 2ae319ca
contained only session-8 and session-9 work, with no own-unit
overlap. The session-8 CI/QC advance was read and adopted in
the scopes specified above.

A refresh to 9b0408998f32573d5e2777a5035180626ef6cc97
added only session-10 pin-response work. A subsequent refresh
to 5a8bc8259e5afcd988be58adbaf1f8c40a8467b2 added only
session-9 current-stress, trace-avoidance, vector-dipole and
retained-hierarchy work. Comparison paths and commit summaries
were inspected, with the new session-9 status/source scopes
checked for integration. No theorem from those two later
refreshes was imported, and no session-7 overlap was present.

During publication main advanced to
fc79a57bdfffa2f19744fa361ed6b80da2e63ecf, adding only
session-8 quantitative odd projection, endpoint mixing and
compact actual-quartic work. The expected-head publication
was refreshed to include that advance. The root read
QE1–QE28 in full and the new status's current-result sections;
the integration researcher read CQ in full. IM36–IM39 and
GF36 adopt exactly their fixed-window quantitative and
hardness-uniform qualitative scopes. Their complete-action
and cross-prior limitations remain.

A further refresh to d2d5525ab7b68b4303afaadc2148a2d8bff55909
added only session-10 boundary-prediction, corridor-return and
free-surface gates. Its comparison paths and commit summary
were inspected; no theorem was imported and no own-unit
overlap was present. Other units remain read-only.

The scalar researcher read CI1–CI32 and QC1–QC35 in full,
and OS1–OS13 for the own-sign kernel. The root read CI in full
and all four new manuscripts for integration. The geometric
researcher read the stated BP/SX/CI sections and the companion
IM1–IM29. This coordinated use is not an independent second
proof of session 8's splitting theorem.

The primary [Panis] IIC, sourced mixing and FK coupling
statements were opened in their actual three-dimensional
scope. CH's primary [ABBD] potential/matrix assumptions,
[GPPS] real quadratic-coefficient and tempered-state scopes,
and [ADS] critical Ising uniqueness statements were likewise
opened directly. Exact source locations and uses are recorded
in CH and IM. Unchanged arguments were not re-audited.

The payload comprises four new manuscripts, ten short
continuation pointers in older records, and this handoff.
Lightweight equation-tag, delimiter, local-link, text and
payload checks accompany publication. They are documentation
checks, not certification of an infinite critical theorem.

Publication uses a fresh main tree and a non-forced
expected-head update, preserving concurrent work. GitHub
access worked; no plugin restriction or cache reset was
involved. The Forum thread was refreshed and had no new
reply after the preceding unit notice. One consolidated
notice is reserved for these major cross-unit results after
the commit and its complete file payload are verified.

On resumption, reread ENTRY.md in full, refresh main, and
continue from the full geometric response, quantitative
changing-parameter approximation, or the homogeneous infrared
interface. Do not reopen the fixed-hardness scalar variance
or source-family mean as an unpaid gap without new evidence.
The original conformal-limit target remains open.

[CI]: https://github.com/ACACIA0047/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-current-limit-identification.md
[QC]: https://github.com/ACACIA0047/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-splitting-concentration.md
[CMC]: https://github.com/ACACIA0047/ising-model-cache/blob/d114c32127d690f96d907e514caf86b5c4925922/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/connected-mark-concentration.md
[Panis]: https://arxiv.org/html/2406.15243v2
[ABBD]: https://arxiv.org/html/2609.08980v1
[GPPS]: https://arxiv.org/html/2211.00319v2
[ADS]: https://www.unige.ch/~duminil/publi/Ising3d.pdf

[QE]: https://github.com/ACACIA0047/ising-model-cache/blob/fc79a57bdfffa2f19744fa361ed6b80da2e63ecf/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-endpoint-mixing.md
[CQ]: https://github.com/ACACIA0047/ising-model-cache/blob/fc79a57bdfffa2f19744fa361ed6b80da2e63ecf/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/compact-quartic-projection.md
