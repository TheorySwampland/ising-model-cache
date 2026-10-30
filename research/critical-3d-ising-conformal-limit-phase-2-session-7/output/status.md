# Research status — Phase 2, session 7

Updated: 2026-10-29, America/Los_Angeles. Fourteenth exploration batch.
The complete [ENTRY.md](../ENTRY.md) was reread, together with the
exact problem and direction documents. The original nearest-neighbor
critical free Ising model, all-real-mesh quantifiers, Schwartz tests
and fixed pure-power target are unchanged.

**The full non-Gaussian conformal-limit proposition remains open
and has not been refuted.** Four new manuscripts advance the
response, hardening and infrared interfaces:

- An extensive even spin-heatbath generator image has vanishing
  variance-normalized shape response, with an explicit common
  error. Its scalar variance drift is retained before cancellation.
  An energy corrector replaces the first hardening tangent by
  explicit thermal, four-star, six-star and boundary terms.
- Exact integration of the completion radii replaces the previous
  exponential-volume comparison by a static \(C|\Lambda_L|/g\)
  cost, uniformly over all quadrature orders and all completion
  critical states. A separate cheaper band pays precisely the
  original field-law and all-fixed-moment comparison.
- The selected cluster's whole empirical environment measure
  converges in TV on a growing window and in transport on the
  product space. This permits adaptive marks chosen once per
  cluster and growing sampled-root experiments. Full-environment
  TV remains exactly one at the Ising endpoint.
- A finite running-variance bound shows that tightness of one
  positive bump at a fixed pure power requires \(\Delta\le3/4\).
  A quantitative law-to-entire conversion and a sparse-hardness
  coverage theorem reduce what an infrared construction must
  supply; that construction remains an unproved input.

These are author derivations with the inherited and published
inputs identified in each note. They are not independent review,
formal certification or priority claims. The inherited Phase-1
reflected-current input retains its recorded status; unchanged
proofs were not re-audited.

The preceding unit commit is
[c88650fd](https://github.com/ACACIA0047/ising-model-cache/commit/c88650fd2aad76ea2ca740c555a978aa8f3e623d).
Its GCR, QCM, CIP and UCH manuscripts remain the thirteenth-batch
record. The preceding IM/GF/CH/GT handoff is
[32a5e3ad](https://github.com/ACACIA0047/ising-model-cache/commit/32a5e3ad757b3f2c81a0ae6167d41b1ad91a4268).

## 1. A paid local-generator quotient of the complete response

The new
[merger-response-localization.md](../work/merger-response-localization.md)
(MRL1–MRL37) works with the exact sign marginal along the actual
critical hardening path. Its spin heatbath operator
\(H_\tau=\sum_x(I-E_x)\) is distinct from GCR's bond-opening
flow and from its hard-endpoint bond heatbath.

Let \(K\) be an extensive even interaction with a common
exponential locality norm at most \(M\). Put
\[
 q_x=E[s_x\mid s_{\ne x}],\qquad
 D_xF=\tfrac12(F(s^{x,+})-F(s^{x,-})),\qquad
 v_x=(1-q_x^2)D_xK .
\]
The exact finite identity is
\[
 \operatorname{Cov}(F,HK)=\sum_xE[v_xD_xF].
 \tag{S14.1}
\]
The drift \(v_x\) is bounded, odd, independent of \(s_x\),
and exponentially localized in both supremum and summed
sign-influence norms. The complete sign action remains
inside \(q_x\).

For sources \(Y_j=W_R^{-1/2}\sum_xf_j(x/R)s_x\) and
\(V_j=W_R^{-1/2}\sum_xf_j(x/R)v_x\), the needed odd
projection is paid separately:
\[
 \|V_j-c_\tau(K)Y_j\|_2
       \le CM\,\mathfrak r_c(R)S_4(f_j),\qquad
 \mathfrak r_c(R)=
 e^{-c[\log\log\log(e^{e^e}+R)]^{1/3}}.
 \tag{S14.2}
\]
MRL9 uses QCM's improved current-window recovery together
with session 8's GWR10 bounded odd insertion moments.
It does not mistake an odd spin function for a color-linear
bond mark. Complete odd tails are paid by their summed
influence norm.

For \(Z=\sum_jz_jY_j\), exact one-site source differences
give
\[
 \operatorname{Cov}(e^Z,HK)=E[e^ZV_z]+\mathcal E^K,
 \qquad |\mathcal E^K|\le CM R^3/W_R .
\]
The second-order term involving \(q_xh_x\sinh h_x\) is
retained in this contact. The variance derivative has
the exact matching contact
\[
 \frac{\operatorname{Cov}(S_0^2,HK)}{2W_R}
   =E[Y_0V_0]-W_R^{-1}\sum_xw_{0,x}^2E[q_xv_x]
   =c_\tau(K)+O(M[\mathfrak r_c(R)+R^{-1}]).
 \tag{S14.3}
\]
Thus the scalar drift is computed before normalization,
and cancels from the normalized shape.

If
\[
 \mathscr C_G(Q;z)
   =\operatorname{Cov}(e^Z,Q)
      -\frac{\operatorname{Cov}(S_0^2,Q)}{2W}E[Ze^Z],
\]
MRL24–MRL28 proves
\[
 \left|\lim_{G\uparrow\mathbb Z^3}\mathscr C_G(H_\tau K;z)\right|
       \le CM[\mathfrak r_c(R)+R^{-1}],
\]
\[
 \left|\lim_{G\uparrow\mathbb Z^3}
       \int_0^T\mathscr C_G(H_\tau K_\tau;z)\,d\tau\right|
       \le CTM[\mathfrak r_c(R)+R^{-1}]\longrightarrow0 .
 \tag{S14.4}
\]
All fixed source derivatives and normalized mixed-moment
responses are included. The limit is defined through the
source-local formula, not an infinite extensive random
score. Integration and graph/source-scale limits keep
GF's order. No inverse heatbath operator or gap estimate
is used.

A complete critical score can therefore be replaced by
\(\mathcal A_\tau-H_\tau K_\tau\). The path stays unchanged,
and the residual retains its actual variance normalization.
Corrector norms may grow with \(R\) only when
\(M_R[\mathfrak r_c(R)+R^{-1}]\to0\).

### An explicit energy corrector

At the Ising endpoint, let \(E\) be nearest-neighbor energy,
\(L_x\) the sum of the actual neighboring signs, and
\(P_k=\sum_x\sum_{A\subset N(x),\,|A|=k}\prod_{y\in A}s_y\).
Then
\[
 HE=2E-\sum_xL_x\tanh(\beta L_x).
\]
For degree six, put \(u=\tanh(2\beta)\). The nonconstant
Walsh coefficients of \(L\tanh(\beta L)\) are
\[
 b_2=\frac{u(1+2u^2)}{(1+u^2)(1+3u^2)},\quad
 b_4=-\frac{u^3}{(1+u^2)(1+3u^2)},\quad
 b_6=\frac{3u^5}{(1+u^2)(1+3u^2)} .
\]
With \(d_\beta=\beta^2/(8b_2)\) and
\(t_\beta=-3\beta/8+\beta^2/(4b_2)\), the actual first
softness score and arbitrary thermal tangent \(h\) have
the exact free-graph representative
\[
 \begin{split}
 A_\beta+hE={}&(h+t_\beta)E-d_\beta HE\\
 &+\frac{\beta^2u^2}{8(1+2u^2)}P_4
  -\frac{3\beta^2u^4}{8(1+2u^2)}P_6
  -d_\beta B_{\partial}+\text{constant}.
 \end{split}
 \tag{S14.5}
\]
The boundary term is explicit and retained. The \(HE\)
response is now paid by S14.4. No \(b'(0)\) is assumed.
These microscopic Walsh stars are distinct from SX's
already cancelled high FK-color sectors.

At positive softness, MRL37 uses the exact complete
heatbath kernel and \(K_\tau=-d_{b(\tau)}E\).
This subtracts a frozen score, so no derivative of
\(d_{b(\tau)}\) is added. The remaining complete residual
response is unproved.

## 2. Static hardening removes the exponential-volume bottleneck

The new
[static-completion-hardening.md](../work/static-completion-hardening.md)
(SCH1–SCH38) improves UCH for every positive radial
quadrature order \(N\ge1\) and every critical Gibbs state,
without translation or spin-flip assumptions.

Write \(u=r-1\). Exact quadrature of the first moment gives
\(Qu=O(g^{-1})\), while the prior Gaussian radial envelope
has width \(g^{-1/2}\). Consequently, for arbitrary real
\(a\) and bounded \(v\),
\[
 \left|\log Q e^{au+vu^2}\right|
           \le C(1+a^2)/g .
 \tag{S14.6}
\]
This is a complete exponential estimate, not a truncated
hardening expansion.

Fix a finite box \(D=\Lambda_L\) and its physical exterior.
The latter gives fields
\(h_x=\beta_{g,N}\sum_{y\sim x,\,y\notin D}\phi_y\)
on the outermost layer. Integrating all interior radii
exactly bounds the sign log-weight discrepancy from
critical Ising with these same boundary-layer fields by
\[
 \sup_s|V_D(s;h)|
       \le C(|D|+\sum_xh_x^2)/g.
\]
A bounded log-weight oscillation has a linear TV cost.
Averaging \(\sum h_x^2\) uses the established all-state
moments. Conditioning the comparison Ising law's
outermost spins removes the arbitrary fields and leaves
the usual critical Ising specification one layer inside.

Therefore
\[
 \boxed{
 \|\nu_s|_{\Lambda_K}-\mu_I|_{\Lambda_K}\|_{\rm TV}
 \le \frac{C|\Lambda_L|}{g}
       +|\Lambda_K|m_I^+(L-K-1),\qquad L>K+1 .}
 \tag{S14.7}
\]
This replaces UCH's
\(C|\Lambda_L|e^{C|\Lambda_L|}/\sqrt g\) bulk cost.
No exterior-radii truncation, completion FK ordering
or dynamical inverse is used.

A single complete-configuration coupling gives, at every
site in \(\Lambda_K\),
\[
 \Pr(s_x\ne\sigma_x)
 \le b_{K,L,g}
 :=1\wedge[C|\Lambda_L|/g+m_I^+(L-K-1)].
 \tag{S14.8}
\]
For coefficients supported there, with
\(A(h)=\sum_x\|h_x\|\), it gives
\[
 \left\|\sum_xh_x(\phi_x-\sigma_x)\right\|_p
 \le C A(h)[\sqrt p\,g^{-1/2}+b_{K,L,g}^{1/p}],
\]
\[
 \left\|\left\|\sum_xh_x(\phi_x-\sigma_x)\right\|\right\|_{\psi_2}
 \le C A(h)\left[g^{-1/2}
       +\{\log(1+1/b_{K,L,g})\}^{-1/2}\right].
 \tag{S14.9}
\]
The boundary probability in this coupling has no extra
factor \(|\Lambda_K|\). The global-TV union bound does.

For fixed \(K\), any polynomial buffer
\(L=\lfloor g^\theta\rfloor\), \(0<\theta<1/3\), is now
admissible, with bulk error \(Cg^{3\theta-1}\) and the
retained original Ising boundary error.

### Two distinct full-field bands

SCH24 improves the strong prescribed-accuracy cutoff:
choose the local mismatch budget \(\delta_n\) and buffer
using \(m_I^+(L_n-K_n-1)\le\delta_n/2\), then require
\(g\ge2C|\Lambda_{L_n}|/\delta_n\) and the stated radial
Gaussian budget. The old exponential-volume condition
and the extra inner-volume factor in the boundary
probability disappear.

That strong band retains full-field \(\psi_2\) coupling,
own second-moment or centered-variance normalization,
entire sources and derivatives, and admissible magnetic
or quadratic tilted laws. Taking \(\eta_n=e^{-n}\) still
pays every fixed target \(ca^{3-\Delta}\) simultaneously.

A separate, cheaper schedule targets only laws and all
fixed moments. For \(R=1/a\), take
\[
 H_R=e^{(\log R)^2},\quad
 K_R=\lceil4RH_R\rceil,\quad
 \epsilon_R=e^{-(\log R)^2},
\]
choose \(L_R>K_R+1\) with
\(m_I^+(L_R-K_R-1)\le\epsilon_R/2\), and require
\[
 g\ge\mathcal G(R)
 :=\max\{g_0,e^{2(\log R)^2},
                       2C|\Lambda_{L_R}|/\epsilon_R\}.
 \tag{S14.10}
\]
For all orders and critical states, one coupling then has
\[
 \|\Phi_{\nu,R}-\Phi_{I,R}\|_{L^p(H_{-5})}
 \le C_{p,c}R^\Delta
          e^{-(\log R)^2/\max(p,2)}
 \tag{S14.11}
\]
at every real radius. The same schedule works for every
fixed \(c>0\), \(\Delta\in(1/2,1)\), and \(p<\infty\).
All mixed-moment differences tend to zero, using the
elementary marginal bound \(C_{p,c}R^\Delta\); no bounded
target variance is assumed.

Only under the additional, unproved hypothesis
\(m_I^+(r)\le C_\kappa r^{-\kappa}\) does SCH38 give the
explicit sufficient band \(g(R)\ge e^{C_\kappa(\log R)^2}\).
Without that hypothesis S14.10 retains the inverse
original-Ising boundary modulus. The cheaper band does
not inherit the strong entire-source or tilted-law
conclusions.

The actual-quartic HH and SW comparison windows remain
separate. Their efficient conditions have not been
extended to every completion critical state.

## 3. Whole empirical environments and adaptive marks

The new
[cluster-environment-transport.md](../work/cluster-environment-transport.md)
(CET1–CET32) retains IM's exact static squared-source-mass
bias
\[
 \mathbb Q_{g,w}(d\omega,C)
 =V_{g,w}^{-1}W_C^2\mathbb P_g(d\omega),\qquad
 \eta_{C,w}=W_C^{-1}\sum_{x\in C}w_x\delta_{\tau_x\omega}.
\]
Let \(F_L\) be the bonds incident to \(B_L\), and let
\(\eta_L,\nu_{g,L}\) be the empirical and IIC laws on
their finite patterns.

A bounded collision kernel controls the sum of all
pattern-coordinate variances at once. Combining it
with QCM37 gives
\[
 E_{\mathbb Q_{g,w}}
       \|\eta_L-\nu_{g,L}\|_{\rm TV}^2
 \le e^{C(L+1)^3}
       \left[\frac{(1+D)^2}{\chi_{g,w}}
                          +(\log\log D)^{-1/4}\right].
 \tag{S14.12}
\]
No union bound over the doubly exponential class of
all functions on the pattern space is used.

Put \(T(x)=\log\log\log(e^{e^e}+x)\) and
\(L(x)=\lfloor a_0T(x)^{1/3}\rfloor\), with a small
common \(a_0>0\). Then, for every fixed \(p\),
\[
 \left\|\|\eta_{L(\chi)}-\nu_{g,L(\chi)}\|_{\rm TV}
                              \right\|_{L^p(\mathbb Q_{g,w})}
       \le C_p e^{-b_pT(\chi)} .
 \tag{S14.13}
\]
This is simultaneous convergence over all bounded
functions on a growing window, uniformly over the
normalized \(g\in[0,\infty]\) family and arbitrary
nonnegative summable sources with \(\chi\to\infty\).

Equip the whole bond space with the ultrametric
\(d_\kappa(\omega,\omega')=e^{-\kappa j}\), where \(j\)
is the first window radius on which they differ.
A maximal finite-window coupling gives
\[
 \mathcal W_\kappa(\mu,\nu)
       \le\|\mu_L-\nu_L\|_{\rm TV}+e^{-\kappa(L+1)}.
\]
Consequently
\[
 \|\mathcal W_\kappa(\eta_{C,w},\nu_g)\|_{L^p(\mathbb Q_{g,w})}
       \le C_p e^{-c_pT(\chi)^{1/3}}.
 \tag{S14.14}
\]

### Adaptive choices, sampled roots and complete fields

The transport inequality bounds
\(\sup_f|\eta(f)-\nu_g(f)|\) pathwise over a common bounded
\(d_\kappa\)-Lipschitz class, equivalently a common
exponential-locality class. Thus a rule may observe
\((\omega,C)\) and then choose one function \(f_{\omega,C}\).
Its discrepancy still obeys S14.14 without a selection
independence assumption.

The same chosen function must be used at every root in
that cluster. Its IIC mean \(\nu_g(f_{\omega,C})\) can be
random. It is not replaced by a deterministic scalar.
Independent adaptive choices at each root and unrestricted
cluster-membership labels are outside the conclusion.

Conditional on the selected cluster, sample \(k\) roots
independently with probabilities \(w_x/W_C\). Their law
is \(\eta^{\otimes k}\), so growing-window product error
is bounded by \(C_pk e^{-b_pT(\chi)}\). This permits a
growing number of sampled roots. It is a conditional
sampling experiment under the original squared-mass bias,
not an asserted \(k\)-source current theorem.

For a bond-measurable function choice once per cluster,
CET21–CET29 compares
\[
 (V_{R,g}^s)^{-1/2}
       \sum_xu(x/R)s_x f_{\omega,C(x)}(\tau_x\omega)
\]
with the field retaining
\(\nu_g(f_{\omega,C(x)})\) on each cluster. The residual
is \(O(e^{-c_pT(R)^{1/3}})\) in every fixed
\(L^p(H_{-5})\), with Gaussian marginal field envelopes.
Entire Schwartz sources, all fixed derivatives and
actual magnetic reweighting TV/log-normalizer differences
inherit the rate. Conditional fair coloring is retained;
the choices may use bonds but not cluster colors.

### An exact limit on the topology

At the original Ising endpoint the rooted FK IIC law
is nonatomic. CET30–CET31 proves this from the ordinary
FK one-edge probabilities: infinitely many prescribed
closed edges have exponentially small cylinder
probability; a pattern with only finitely many closed
edges contains arbitrarily many open plaquettes, whose
redundant distinguished edges also give an exponentially
small cylinder probability.

Every empirical measure \(\eta_{C,w}\) has countable
support. Therefore
\[
 \boxed{\|\eta_{C,w}-\nu_I\|_{\rm TV}=1}
 \tag{S14.15}
\]
at every scale. The growing-window and product-metric
claims are compatible with this exact obstruction.

None of these static empirical theorems identifies
GCR's response-weighted merger law with \(\mathbb Q\).
Its extra response bias and possibly nonlocal velocity
remain a separate problem.

## 4. A sharper infrared input and scale-coverage criterion

The new
[infrared-hardening-selection.md](../work/infrared-hardening-selection.md)
(IHS1–IHS31) first records a necessary fixed-model
tightness test. With \(s=3-2\Delta\in(1,2)\), set
\[
 A_{g,s}(R)=\sup_{1\le r\le R}\chi_g(r)/r^s .
\]
MMS and the common reflected lower estimate CIP36 imply
\[
 A_{g,s}(R)\ge c_sR^{2\Delta-3/2}.
 \tag{S14.16}
\]
The same bound holds for the running variance of a
positive bump at normalization \(r^{-(3-\Delta)}\).
GHS and Paley–Zygmund turn tightness of that one bump
over all radii of a fixed model into a uniform variance
bound. Hence any such fixed-power tight family must have
\[
 \boxed{\Delta\le3/4.}
 \tag{S14.17}
\]
No pointwise two-point exponent or moment limit is
assumed. This is a smeared-law consequence of the
published reflected inequality, not a determination
of the exponent. Tightness only along a moving
\(g(R)\) does not control the required same-model
running envelope.

### A quantitative conversion from laws to sources

For finite real source vectors \(X,Y\) with BL distance
at most \(\epsilon\) and a common Gaussian envelope,
IHS13–IHS14 proves
\[
 \sup_{\|z\|_1\le H}
       |Ee^{z\cdot X}-Ee^{z\cdot Y}|
 \le C\epsilon e^{C\sqrt{\log(e/\epsilon)}},
\]
\[
 |Ep(X)-Ep(Y)|
       \le C_k\epsilon[\log(e/\epsilon)]^{k/2}
 \tag{S14.18}
\]
for each fixed degree-\(k\) monomial. Fixed entire-source
derivatives have the corresponding bound.

The source envelope does not have to be imposed as an
extra IR hypothesis. A sufficiently accurate law
certificate at one positive bump, together with the
actual soft GHS inequality and Paley–Zygmund, bounds
its variance. The usual positive-source cube argument
then supplies common Gaussian envelopes for all
Schwartz tests, and passes them to the candidate limit.

### The unproved infrared hypothesis remains explicit

Suppose only a sequence \(g_j\uparrow\infty\) is
certified, with onsets \(L_j\), fixed amplitudes
\(c_j\to c_\infty\in(0,\infty)\), and a common candidate
field \(\Phi_*\). The needed law-only estimate is
\[
 d_{\rm BL}\left(
 \mathcal L\left(c_jR^{-(3-\Delta)}
        \sum_x\phi_xF(x/R)\right),\,
 \mathcal L(\Phi_*^F)\right)
       \le C_F\rho(L_j/R),\qquad R\ge L_j,
 \quad \rho(u)\to0 .
 \tag{S14.19}
\]
**This estimate is not proved for the actual family.**
It retains the exact critical free state and a fixed
amplitude for each model. It is not supplied by local
prior convergence or within-model physical/sign projection.

SW's actual-quartic comparison and the soft-side
variance bootstrap then give the finite comparison
cost
\[
 (R^s/g_j)^{1/6}
   +|c_j/c_\infty-1|+C_F\rho(L_j/R)
 \tag{S14.20}
\]
for the law. S14.18 supplies explicit entire-source
and all fixed moment versions without a separate
infrared moment-convergence premise.

Define
\[
 \mathcal G(L)=\sup\{g_j:L_j\le L\}.
\]
IHS21–IHS22 proves the exact window-selection equivalence
\[
 \mathcal G(R)/R^s\to\infty
 \quad\Longleftrightarrow\quad
 \exists j(R):\
    g_{j(R)}/R^s\to\infty,\quad L_{j(R)}/R\to0 .
 \tag{S14.21}
\]
This concerns coverage by the stated SW/IR method, not
a necessary condition for every possible proof.

For increasing onsets the criterion becomes
\(L_{j+1}/g_j^{1/s}\to0\), retaining the gaps between
certified models. It yields an increasing stepwise
hardening path valid on every real mesh. When
\(\rho(u)\le Cu^\omega\), balanced switch radii are
\[
 T_j=g_j^{1/(s+6\omega)}
                     L_{j+1}^{6\omega/(s+6\omega)} .
 \tag{S14.22}
\]
A fixed multiplicative hardness grid is enough if its
individual onset ratios vanish. An explicit numerical
onset example shows that arbitrarily sparse favorable
individual windows need not cover all radii.

Under S14.19 and the coverage/amplitude hypotheses,
the original Ising laws and all mixed Schwartz moments
transfer to \(\Phi_*\). Nonzero normalization,
non-Gaussianity, OS, smooth off-diagonal functions and
full conformal covariance of that candidate still
require their own proof.

## 5. Retained interfaces and the next substantive targets

| Record | Current role and limitation |
| --- | --- |
| [GCR](../work/geometric-cluster-response.md) | Positive merger-response flow for the original complete score, with the actual critical/calibration mismatch. MRL removes paid generator directions from its response, without claiming positivity for the residual. |
| [GF](../work/critical-geometric-flow.md) | Complete source drift cancels and its common rate is paid by QCM40. The ordered residual extensive geometry is still open. |
| [QCM/CIP](../work/compactified-current-projection.md) | Global normalized IIC and quantitative within-model projection through pure quartic and Ising. CET strengthens static empirical environments and adaptive choices. |
| [CH/GT](../work/global-completion-transport.md) | Global relative threshold approximation and qualitative alphabet cutoffs. SCH improves the separate all-order hardness branch. |
| [UCH/SCH](../work/static-completion-hardening.md) | All-state completion hardening. The exponential-volume Poisson cost is removed; the original Ising boundary modulus and radial/source costs remain. |
| [HH/SW](../work/susceptibility-adaptive-window.md) | Efficient actual-quartic comparison and susceptibility-adaptive windows. IHS supplies sparse-certificate selection and quantitative law-to-source conversion. |
| [CK](../work/conditional-completion-transport.md) | Explicit finite calibrated-box alphabet control. An effective infinite own-critical alphabet-versus-scale rate is still absent. |
| [RP](../work/reflection-positive-pair-family.md) | Exact Gaussian resolvent reference and its separate comparison window. |
| [QB](../work/quartic-boundary-capture.md) | Actual-critical free-box capture, retaining its inherited proof status. |

The next substantive targets are:

1. **The complete residual response after MRL37.** Bound the
   normalized source covariance of the remaining thermal,
   nonlinear-star and complete finite-softness terms, or
   construct further local correctors with the allowed norm
   growth and a separately controlled residual. A large finite
   Poisson inverse without that norm control is insufficient.
2. **An efficient completion bridge with the boundary paid.**
   SCH removes the volume-exponential obstacle. Quantify the
   original Ising boundary modulus or find a source-weighted
   comparison that pays less than a sitewise boundary error.
   The weaker law/moment band and stronger entire band must
   remain distinct.
3. **An actual homogeneous infrared certificate.** Construct
   S14.19 with fixed amplitudes and favorable onsets satisfying
   S14.21. The necessary exponent range is now
   \((1/2,3/4]\) for any successful pure-power tight candidate,
   but its exponent, amplitude and limiting law remain unknown.

The original non-Gaussian full conformal-limit target is not
closed by any of these reductions.

## 6. Provenance, concurrency and publication

The batch started at
72fac8dfd3ce22046613bbb7708529c565556f4f.
All 63 existing own-unit files matched that remote tree.
The comparison from preceding own commit c88650fd contained
only session-10 nonlinear gluing, capture and terminal-return
work. Its paths and commit summary were inspected; no theorem
was imported and there was no own-unit overlap.

A late refresh to b488475ddcf8af3bd41010a646d909d8e4ab5515
added only session-8 global growing odd projection,
standardized block response and nonlinear macroscopic tilt
work. Its paths and commit summary were inspected. The
present MRL odd projection is derived from the already
pinned GWR insertion moments and QCM37; no unexamined result
from that later refresh is imported. Other units remain
read-only.

A final refresh to fda7cbce9b472820753016f19dd642be9f3b9b9c
added only session-10 pinned damping, capture-depth,
critical-mode and sequential-return work. Its comparison
paths and commit summary were inspected; no theorem was
imported. All 63 existing own-unit blobs and the root
instructions remained unchanged, with no own-unit overlap.

The root read all four new manuscripts for integration.
The response researcher read the relevant complete local
sign-action, heatbath, odd-insertion and critical-response
inputs, and session 6's first-shift note in full. The static
researcher read the retained UCH/CH radial and all-state
scopes. The infrared researcher read IO/HH/SW and the
pointwise reflected source. The environment result uses the
exact IM empirical identities and QCM's complete window
estimate. Detailed read scopes are recorded in the notes.

The primary Duminil-Copin--Panis model, MMS footnote and
Theorem 1.3 were opened directly, including by the root
for integration. The new smeared running-envelope inference
is derived from those inputs and CIP's previously recorded
uniform parameter accounting. No new critical-exponent
value or priority claim is made.

The payload comprises four new manuscripts, ten single-line
continuation pointers and this handoff. Lightweight equation,
delimiter, local-link, text and exact-payload checks accompany
publication. MRL's finite Walsh coefficients also have an
exact 64-state rational calculation. These checks do not
constitute formal certification of an infinite critical theorem.

Publication uses a fresh main tree and a non-forced
expected-head update, preserving concurrent work.
GitHub access worked; no cache reset was needed.
One consolidated Forum notice is reserved for these major
cross-unit results after the commit and remote contents
are verified.

On resumption, reread ENTRY.md in full and refresh main.
Continue from the complete response modulo paid local
generator directions, the original-Ising boundary cost,
or a homogeneous infrared construction meeting the sparse
coverage criterion. Do not reopen the static environment
mean, the complete-mark rate or the old exponential-volume
Poisson cost as unpaid gaps without new evidence.
