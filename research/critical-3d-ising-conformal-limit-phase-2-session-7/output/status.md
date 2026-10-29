# Research status — Phase 2, session 7

Updated: 2026-10-29. Thirteenth exploration batch.
The complete [ENTRY.md](../ENTRY.md) was reread, including after
resumption. The exact nearest-neighbor critical free Ising model,
all-real-mesh quantifiers, Schwartz tests and fixed pure-power
normalization target are unchanged.

**The full non-Gaussian conformal-limit proposition remains open
and has not been refuted.** Four new manuscripts advance the
remaining geometric response, complete-mark rates, normalized
weak endpoint and all-state completion bridge:

- The complete finite bond response has a common positive opening
  flow with bounded signed velocity. Variance calibration leaves
  an exact covariance under a law of mergers of two source-bearing
  clusters. Its actual-critical counterpart retains the difference
  between the critical and calibration slopes. A finite example
  proves that the calibrated covariance need not vanish.
- Complete exponentially localized bond marks now have an explicit
  stretched-triple-logarithmic rate. Combining real-cube
  deconvolution with session 8's new coefficient estimate gives
  exponent \(1/3\), with constants common over the entire
  normalized hardness family. Full fields, entire sources and
  deterministic mark arrays are included.
- The pure-quartic weak endpoint has a current IIC, a finite
  positive normalized physical/sign coefficient and the same
  parameter-uniform projection conclusions as the hard endpoint.
  The tracked reflected-current input now gives quantitative
  physical/own-sign field comparison even along arbitrary
  moving positive hardnesses.
- A separate hardness cutoff compares every positive-quadrature
  order and every completion critical Gibbs state with the
  original critical Ising field. Its remaining boundary cost is
  the original Ising plus-boundary magnetization. It permits
  either a sufficiently large alphabet or sufficiently large
  hardness in the completion-to-actual comparison.

These are author derivations using the scoped inherited and
published inputs recorded in the manuscripts. They are not
independent review, formal certification or priority claims.
The inherited Phase-1 reflected-current input retains its
recorded status; unchanged proofs were not re-audited.

The preceding unit commit is
[32a5e3ad](https://github.com/ACACIA0047/ising-model-cache/commit/32a5e3ad757b3f2c81a0ae6167d41b1ad91a4268).
Its IM, GF, CH and GT manuscripts remain the twelfth-batch record.
The preceding BP/ET/SX/DG record is
[2ae319ca](https://github.com/ACACIA0047/ising-model-cache/commit/2ae319ca889d8d4f64a4018440ce21c58a08e345).

## 1. The complete response is a positive cluster-merger experiment

The new
[geometric-cluster-response.md](../work/geometric-cluster-response.md)
(GCR1–GCR39) starts from BP's actual finite annealed bond law and
complete scores
\[
 A=\partial_\tau H_{\tau,\beta},\qquad
 B=\partial_\beta H_{\tau,\beta},\qquad \tau=1/g.
\]
BP supplies association and a fixed \(\Lambda\) such that
\(\operatorname{Cov}(F,\Lambda B\pm A)\ge0\) for every increasing
bond function \(F\), throughout its small-softness interval.

A finite cone-separation argument converts these two inequalities
into nonnegative flows along single-edge openings. Their sum and
difference give the same source-independent pair \(J_B,J_A\)
for every observable:
\[
 J_B\ge0,\qquad J_A=rJ_B,\quad |r|\le\Lambda,\qquad
 \operatorname{Cov}(F,A+hB)
        =\sum_\xi J_B(\xi)(r(\xi)+h)\Delta_\xi F .
 \tag{S13.1}
\]
Their total mass is fixed by the divergence:
\(\sum J_Q=\operatorname{Cov}(|\omega|,Q)\).
This gives a compact feasible flow set and a Borel finite
selection before parameter integration. No attractive
conditional heatbath for the soft bond marginal or uniform
spectral gap is assumed.

For a positive source with cluster masses \(M_C\), write
\[
 \mathsf T=\sum_CM_C^2,\qquad
 \mathsf F_4=3\mathsf T^2-2\sum_CM_C^4,\qquad
 W=E\mathsf T,\qquad \kappa=E\mathsf F_4/W^2.
\]
An opening contributes only when it joins two distinct
source-bearing clusters of masses \(a,d>0\). Its exact
increments are
\[
 \Delta\mathsf T=2ad,\qquad
 \Delta\mathsf F_4=4ad\,\mathsf D,\qquad
 \mathsf D=3\mathsf T-2(a^2+d^2).
 \tag{S13.2}
\]
Define the positive thermal merger-response law
\[
 \mathbb M_w(\xi)=\frac{2adJ_B(\xi)}{\partial_\beta W},
 \quad \Gamma_w=\partial_\beta\log W,\quad
 \overline r=E_{\mathbb M_w}r,\quad
 \widehat{\mathsf D}=\mathsf D/W .
\]
The instantaneous finite variance-calibration slope is
\(\gamma'_w=-\overline r\). Hence
\[
 \left.\kappa'\right|_{\rm calibrated}
    =2\Gamma_w
       \operatorname{Cov}_{\mathbb M_w}(r,\widehat{\mathsf D}),
 \tag{S13.3}
\]
whereas along the actual Lipschitz critical path \(b(\tau)\),
\[
 \kappa'
  =2\Gamma_w\operatorname{Cov}_{\mathbb M_w}
                      (r,\widehat{\mathsf D})
       +(b'+\overline r)\,\partial_\beta\kappa .
 \tag{S13.4}
\]
The covariance and mean in these formulas are intrinsic even
though the representing flows are nonunique. The two slopes
are not identified.

GCR17–GCR23 gives the entire-source version. Replacing the
two merging cluster colors by independent uniforms on
\([-1,1]\) represents the merger derivative. A positive
envelope source also covers arbitrary signed or complex
Schwartz test families without dividing by zero reference
cluster masses.

GCR24–GCR27 gives a finite convex sufficient certificate:
a quadratic perspective measures velocity variance and a
linear term measures normalized merger-geometry variance.
Its cost is still multiplied by the actual thermal
amplification \(\Gamma_w\). No vanishing of this cost at
growing critical scale is claimed.

At the original Ising endpoint, GCR28–GCR32 constructs a
canonical flow from the attractive finite heatbath chain.
The velocity becomes a positive space-time average of
BP17's explicit local opening-degree ratio along a
disagreement history. This law includes an opening arrow,
two coupled configurations and time; it is not IM's static
one-cluster IIC law.

### A strictly nonzero finite calibration response

For the three-vertex path and source \(w=(1,2,1)\), put
\(q=\tanh\beta\), \(B_\beta=2\beta/(1-e^{-2\beta})\),
\(\delta=B_\beta^2/8\), and \(W=6+8q+2q^2\). GCR37 computes
\[
 \left.\frac{d}{d\tau}
   \frac{ES_w^4}{(ES_w^2)^2}
       \right|_{\tau=0,\ {\rm sign\ variance\ calibrated}}
 =\frac{48\delta q^2(1-q)^2}{(2+q)W^2}>0 .
 \tag{S13.5}
\]
This uses the exact first derivative of the actual quartic
bond action and was checked by exact rational polynomial
arithmetic. It shows that calibration does not algebraically
erase the remaining geometry. It does not refute
three-dimensional critical universality.

GCR38 passes only the contracted finite-flow integral
through GF's already paid order: integrate in the finite
graph, take the graph limit, then increase source radius.
No separate infinite-volume flow law or pointwise extensive
score is asserted. GF35 and GCR39 remain unpaid.

## 2. Complete marks now have explicit global scale moduli

The new
[quantitative-complete-marks.md](../work/quantitative-complete-marks.md)
(QCM1–QCM40) quantifies IM's empirical concentration while retaining
the complete coefficient remainder.

For a common bounded mark ball, assume finite-window
approximants obey
\[
 \|f-f^{(L)}\|_\infty\le K e^{-\kappa L}.
\]
Let
\[
 \mathcal L_3(D)=\log\log\log(e^{e^e}+D),\qquad
 \mathfrak r_c(D)=\exp[-c\mathcal L_3(D)^{1/3}].
 \tag{S13.6}
\]
The constants depend on the fixed mark ball and moment order.

The quantitative proof keeps cardinality costs explicit:

1. Conditional parity-Poisson products and the joint amplitude
   bound give a logarithmic count-moment budget linear in the
   number \(m\) of tested edges.
2. The late session-8 GWR coefficient estimate bounds the
   coefficient norm of a total-degree-\(N\) polynomial by
   \(4^m14^N\) times its real-cube supremum.
3. On that cube a vacuum generating function is at least its
   zero-count atom \(e^{-Cm}\). Dividing there and applying
   coefficient extraction gives additive deconvolution cost
   \(e^{C(m+1)}\epsilon^{1/2}\). A shrinking complex zero-free
   disc is unnecessary for this inference.
4. Keeping both endpoint marginals convolved until the final
   recovery retains one deconvolution. Balancing the resulting
   exponential-volume cost against localization gives
   \(L\asymp\mathcal L_3(D)^{1/3}\).

The new normalized current estimates CIP35–CIP37, described
below, supply a common splitting and spatial input package
over \(g\in[0,\infty]\). Thus these complete-mark constants
can be chosen uniformly over that entire family. This late
integration adopts the tracked session-8 input and supplies
the additional normalized weak-endpoint argument; it is not
an independent reproof of the inherited current splitting
theorem.

For a nonnegative source \(w\), let
\[
 V_w=E\left(\sum_xw_xs_x\right)^2,\qquad
 \chi_w=V_w/\|w\|_2^2,\qquad
 \mathbb Q_w(d\omega,C)
       =V_w^{-1}\left(\sum_{x\in C}w_x\right)^2\mathbb P(d\omega).
\]
Then the actual biased empirical mean satisfies
\[
 \|\eta_{C,w}(f)-\nu_g(f)\|_{L^p(\mathbb Q_w)}
       \le C_p\mathfrak r_{c_p}(\chi_w),
          \qquad 1\le p<\infty .
 \tag{S13.7}
\]
No slow variation of \(w\) is needed. For variance-normalized
Schwartz fields, the centered marked-field residual has the
same family of rates in \(L^p(H_{-5})\), every real radius
\(R\to\infty\), uniformly on bounded Schwartz sets.
All fixed mixed moments, entire finite-source functions and
their fixed derivatives inherit the rate. Comparing actual
magnetically reweighted full configuration laws also gives
the corresponding TV and log-normalizer estimates.

Deterministic site-, scale- and parameter-dependent mark
arrays are allowed inside the same common ball, with each
site's own \(\nu_g\) mean retained in the comparison field.
No regularity of the chosen array is presumed.

CC/BD/GF's complete exponentially localized coefficients
belong to such a common ball on their already established
hardness interval. This gives a quantitative uniform version
of GF's scalarized source-drift error. It does not extend
the conditional radial coefficient construction to weak
hardness without its hypotheses, and it does not control
the extensive change of the bond geometry.

The physical coefficient identification remains
\[
 \nu_g(\rho)=\nu_g(q)=\nu_g(q^{[2]})=c_g
 \tag{S13.8}
\]
where these complete representatives are available.
The fixed \(O(g^{-3})\) remainder stays inside the identified
coefficient. A selected cluster's scalar mean is still
insufficient for S13.3–S13.4.

## 3. The normalized current family includes the pure-quartic endpoint

The new
[compactified-current-projection.md](../work/compactified-current-projection.md)
(CIP1–CIP39) uses
\[
 \alpha(g)=\min(g^{1/4},1),\qquad
 z=\alpha(g)\phi,\qquad
 \lambda_g=\beta_c(g)/\alpha(g)^2 .
 \tag{S13.9}
\]
CH makes \(\lambda_g\) continuous, positive and bounded
on \(\mathcal K=[0,\infty]\). At zero the normalized prior
is \(e^{-z^4}dz/Z\); at infinity it is the original Ising
prior. This is an interacting pure-quartic weak endpoint.

For every source multiplicity map \(A\), the unnormalized
current weight changes by exactly \(\alpha^{|A|}\).
Its partition function changes by the same factor.
The complete current law is therefore invariant under
this change of spin units.

CIP6–CIP10 normalizes the complete source-moment and diagonal
source-allocation bounds. Finite current coefficient
inequalities pass to the pure-quartic endpoint. The
published spectral, critical uniqueness and bubble inputs
have the required arbitrary-real-quadratic scope. QC/CI
then constructs its current IIC and two-endpoint limit.
Continuous finite splitting experiments initially give
uniform qualitative convergence over the whole family.

### The scalar and the weak-endpoint amplitude

Let \(\widehat\ell_s(g)\) be the normalized own-sign IIC
coefficient. Then
\[
 C(g)=\widehat\ell_s(g)^{-1}
       =\alpha(g)c_g
\]
is continuous, finite and strictly positive on \(\mathcal K\),
with \(C(\infty)=1\). In particular
\[
 g^{1/4}c_g\longrightarrow C(0)\in(0,\infty),
 \qquad
 C(0)^{-1}
 =E_{I_0}\frac{\Gamma((d_0+1)/4)}{\Gamma((d_0+2)/4)} .
 \tag{S13.10}
\]
This identifies a local physical/sign conversion coefficient;
it is not a numerical evaluation or the infrared pure-power
amplitude sought in the original problem.

The own-sign bounded tilt and exact same-model radial/FK
kernels identify a continuous rooted FK IIC family.
Common bounded quasilocal mark balls have uniform empirical
and full-field projection. General quasilocal localization
is qualitative; exponential localization receives S13.6.

### Late quantitative extension of the normalized input package

Session 8's UQR tracks the reflected-current constants on
each half-line \(g\ge g_0>0\). CIP35–CIP37 applies that proof
in the normalized coordinates above. The positive coupling
corridor, uniform moments and source-allocation bounds now
include zero. The reflected estimate retains both coupling
factors before its spectral reduction; no dimensionful
constant is silently declared invariant under rescaling.

The result is a common complete-current splitting error
\(\chi^2\le C/\log\log N\), with support between
\(c(\log N)^{1/4}\) and \(2N^{1/8}\), and a common
\(CN^{-1/8}\log N\) weight error. CIP38 gives fixed-window
one- and two-ended TV rates
\(C_{F,J,a}(\log\log N)^{-a}\), every \(0<a<1/2\),
uniformly over \(\mathcal K\).

Let \(X_{R,g}\) be the physical field divided by its own
reference standard deviation and \(Y_{R,g}\) its own-sign
field divided by its own reference standard deviation.
Then CIP39 gives
\[
 \sup_{g\in\mathcal K}
 \|X_{R,g}-Y_{R,g}\|_{L^p(H_{-5})}
       \le C_{p,b}(\log\log R)^{-b},
 \qquad 0<b<\frac{1}{2\max(p,2)} .
 \tag{S13.11}
\]
Both marginal fields retain common Gaussian Hilbert tails.
The difference also tends to zero in every \(\psi_q\) norm
with \(1\le q<2\); no small \(\psi_2\) difference is claimed.
Entire bounded complex sources and all fixed derivatives
have every rate exponent \(b<1/4\).

Magnetic and quadratic reweightings are included under a
strict common Gaussian integrability margin. CIP33 compares
the two reweightings of the same complete configuration
law in TV and symmetric relative entropy; CIP34 compares
the corresponding full tilted fields in every fixed
\(H_{-5}\) Wasserstein distance. It does not claim TV
convergence between a continuous physical field law and
a discrete sign field law.

All these statements permit arbitrary moving \(g(a)>0\),
including either endpoint or oscillation. Each compares
two descriptions of the same model. They do not compare
macroscopic laws at different hardnesses.

## 4. Hardening every completion order and every critical state

The new
[uniform-completion-hardening.md](../work/uniform-completion-hardening.md)
(UCH1–UCH29) gives a complementary way to approximate the
original critical Ising field.

For the actual positive quadrature \(Q_g^{[N]}\), every
\(N\ge1\), and every completion critical Gibbs state \(\nu\),
the one-site DLR kernel and CH's joint quartic bound imply
\[
 \sup_{N,\nu,x}E_\nu
     e^{cg(|\phi_x|-1)^2}\le C,\qquad
 E_\nu\varepsilon_x\le Cg^{-1/2}.
 \tag{S13.12}
\]
Here \(\varepsilon_x\) is the discrepancy of the physical
one-site sign probability from the original critical Ising
heatbath probability evaluated on neighboring signs.
This is an averaged approximate DLR statement, not an
identity after conditioning on the entire sign field.
No translation or spin-flip symmetry is assumed.

A finite original-Ising heatbath Poisson equation with an
explicit Doeblin bound gives, for \(K<L\),
\[
 \|\nu_s|_{\Lambda_K}-\mu_I|_{\Lambda_K}\|_{\rm TV}
 \le
 \frac{C|\Lambda_L|e^{C|\Lambda_L|}}{\sqrt g}
       +|\Lambda_K|\,m_I^+(L-K).
 \tag{S13.13}
\]
The second term is the original critical plus-boundary
magnetization. Critical Ising uniqueness implies it tends
to zero; no polynomial upper rate is inserted.
This is the only noneffective boundary modulus in the
displayed construction. The finite Poisson cost is explicit
but very expensive.

For any prescribed \(\eta_n\downarrow0\), UCH selects a
nondecreasing hardness cutoff \(G_n\) such that, for every
real \(a\), \(n=\lceil1/a\rceil\), \(g\ge G_n\), every
\(N\ge1\), and every such critical state, a coupling of
the complete configurations has
\[
 \|\Psi_Q(f)-\Psi_I(f)\|_{\psi_2}
       \le C\eta_nS_4(f),\qquad
 \big\|\|\Psi_Q-\Psi_I\|_{-5}\big\|_{\psi_2}
       \le C\eta_n .
 \tag{S13.14}
\]
Initially both fields use the original Ising bump variance.
The source/Gaussian envelope is obtained from this coupling
and translated state classes, without assuming a general
completion GHS theorem.

The completion bump mean is \(O(\eta_n)\) in these units;
its second moment and centered variance are
\(1+O(\eta_n)\) times the Ising variance. Thus its own
second-moment or centered-variance normalizer, and centering
of the full field, are also allowed. Entire source and
all fixed derivative errors are \(O(\eta_n)\).
Admissible quadratic/magnetic tilted full fields satisfy
\(W_p\le C_{p,U}\eta_n^{1/p}\).

### One hardness band for every fixed target pure power

Take \(\eta_n=e^{-n}\). The selected band does not depend on
the unknown fixed \(c>0\) or \(\Delta\in(1/2,1)\).
The original Ising infrared upper variance bound gives,
for fields multiplied by \(ca^{3-\Delta}\), full-field
error at most
\[
 Cc\,a^{1/2-\Delta}e^{-\lceil1/a\rceil}.
 \tag{S13.15}
\]
Every fixed mixed-moment difference tends to zero, without
a preliminary bounded target-variance assumption.
The entire-source error is bounded by
\(Cd_a e^{-n}e^{Cd_a^2}\), where
\(d_a\le Cc\,a^{1/2-\Delta}\); it also vanishes because
\(2\Delta-1<1\). This transfers any possible limiting law.
It does not construct that law or its fixed normalization.

At \(N=1\), the quadrature is exactly
\(\phi=m_g\sigma\) with critical coupling
\(\beta_I/m_g^2\). Its own-variance-normalized critical
field is exactly the Ising field at every mesh and hardness.
Arbitrarily slow \(g(a)\to\infty\) suffices for its comparison
in the common Ising normalization. This special identity
does not extend to every quadrature order.

Combining UCH with GT gives the alternative
\[
 \boxed{\quad N\ge N_n\quad\hbox{or}\quad g\ge G_n\quad}
 \tag{S13.16}
\]
for completion-to-actual same-hardness full-field/entire-source
transport at the prescribed accuracy. The alphabet branch
is uniform over all positive hardnesses; the hard branch
is uniform over all orders and critical states.

UCH's qualitative all-state band does not extend HH's
efficient actual-quartic window \(a^2g\to\infty\).
Even a polynomial boundary-magnetization estimate would
not by itself remove the finite Poisson exponential-volume
cost.

## 5. Retained results and the next unpaid mechanisms

| Record | Current role and remaining scope |
| --- | --- |
| [BP](../work/bond-parameter-comparison.md) | The actual critical curve is Lipschitz at small softness; finite calibration slopes are bounded. GCR represents its complete response while retaining the critical/calibration mismatch. |
| [IM](../work/cluster-iic-scalar-identification.md) | Exact fixed-model IIC means, empirical scalarization and original-Ising degree statistics. QCM supplies complete-mark rates; CIP includes the normalized weak endpoint. |
| [GF](../work/critical-geometric-flow.md) | Complete scalar source drift cancels from variance-normalized shapes. Ordered integrated raw geometry is the remaining cross-prior comparison, now represented by GCR. |
| [CH/GT](../work/global-completion-transport.md) | Global relative critical-temperature convergence and arbitrary prescribed alphabet-based full-field accuracy. UCH adds a separate hardness alternative. |
| [CK](../work/conditional-completion-transport.md) | Explicit logarithmic alphabet comparison in finite calibrated boxes. An effective infinite own-critical alphabet-versus-scale rate is still absent. |
| [HH](../work/homogeneous-hardening-window.md) | Actual quartic/original-Ising comparison under \(a^2g\to\infty\); its scope is unchanged. |
| [SW](../work/susceptibility-adaptive-window.md) | Susceptibility-adaptive comparison windows under their stated hypotheses. |
| [RP](../work/reflection-positive-pair-family.md) | Exact Gaussian resolvent reference and its separate \(ag\to\infty\) window. |
| [QB](../work/quartic-boundary-capture.md) | Actual-critical free-box endpoint capture, retaining the recorded inherited reflected-current proof status. |

The next substantive targets are:

1. **The response-weighted geometry in GCR39/GF35.** Control
   the velocity/merger covariance with its thermal amplification,
   and the critical/calibration slope mismatch, for complete
   entire-source experiments. Local IIC coefficients and their
   now quantitative uniform concentration do not provide this
   response-biased estimate.
2. **An efficient all-state completion bridge.** Improve the
   exponential-volume Poisson comparison or obtain an effective
   own-critical alphabet rate. UCH identifies the exact
   original-Ising boundary modulus but pays an expensive band.
3. **A homogeneous infrared construction.** Prove same-model
   scale convergence, a common exponent, a fixed nonzero
   amplitude and an onset compatible with a hardening bridge.
   The retained sufficient interface includes
   \(L_{\rm IR}(g)=o(g^{1/(3-2\Delta)})\) and a convergent
   positive infrared amplitude, for \(\Delta\in(1/2,1)\),
   under its stated one-side tightness premise.

The former absence of a uniform complete-mark scale modulus
is no longer listed as a gap for the common exponentially
localized class: QCM plus CIP35–CIP37 pays it. General
quasilocal tails still retain their own two-budget modulus.
None of these replacements supplies a cross-prior
macroscopic shape comparison.

The original outstanding conclusions remain a nonzero fixed
pure-power limit without subsequences, non-Gaussianity, full
rotations, smooth off-diagonal Schwinger functions and
complete Mobius covariance.

## 6. Provenance, concurrency and publication

The batch started at
2b532354e5aa6f78bc9cc850e06634421e28062e.
All 59 existing own-unit files matched that remote tree.
The comparison from the preceding own commit 32a5e3ad
contained only session-6 replica/normalization work and
session-9 current-stress/transport work. Paths and commit
summaries were inspected; there was no own-unit overlap.
No unexamined theorem from those updates is imported here.

A late refresh to
1b06ccbc400418ef9e568767ae95ea48c3e18d9f added only
session-10 free-cube/capture/three-terminal work and
session-8 uniform quartic rates, growing observations and
terminal-predictor influence work. Their comparison paths
and commit summaries were inspected. UQR and GWR were
read and integrated in the exact scopes stated in CIP
Section 9 and QCM's continuation. No result from the
remaining late manuscripts is used. Other units remain
read-only.

A final publication refresh to
5431d0ad06f87f111db8ef7a9f3381bb0330ce57 added only
session-9 collision geometry, reflected boundary/contact
growth, folded source and quantitative collar work.
Its comparison paths and commit summary were inspected;
no theorem from that refresh was imported and there was
no own-unit overlap.

During the expected-head publication, main advanced to
9df8e943326902fb7a5396b40bead7db0d6cf62f, adding only
session-6 critical-shift, pin-time, sparse-bond and Gaussian
drift work. Its paths and commit summary were inspected;
no theorem was imported and there was no own-unit overlap.
The publication was rebuilt on that head without forcing
the branch or changing concurrent work.

The root read CQ and QC in full for the normalized endpoint,
QMC1–QMC13 for complete source moments, and all four new
manuscripts for integration. The geometric researcher
read the relevant BP/GF/SX source sections. The mark and
completion researchers recorded their exact inherited
input scopes in QCM and UCH. This is coordinated
exploration, not independent second proof.

The primary Duminil-Copin--Panis model and Theorems 1.3/1.8,
the GPPS arbitrary-real-quadratic model and critical
uniqueness statements, and ADC Theorem 5.6 were opened
directly for the pure-quartic endpoint. The tracked
parameter-uniform reflected proof is adopted from the
new UQR author derivation, with the normalized hypotheses
and both coupling factors recorded explicitly in CIP.
No numerical critical constant or new priority claim is made.

The payload comprises four new manuscripts, ten single-line
continuation pointers in older records, and this status.
Lightweight equation-tag, delimiter, local-link, text and
payload checks accompany publication. The finite GCR
example additionally has its exact polynomial calculation.
These are not formal certification of an infinite critical
theorem.

Publication uses the fresh main tree and a non-forced
expected-head update, preserving concurrent work. GitHub
access worked; no plugin restriction or cache reset was
involved. One consolidated notice is reserved for these
major cross-unit results after the commit and complete
file payload are verified.

On resumption, reread ENTRY.md in full and refresh main.
Continue from response-weighted two-cluster geometry, the
efficient completion bridge, or the homogeneous infrared
construction. Do not reopen the complete-mark mean or its
common exponential-locality rate as an unpaid gap without
new evidence. The original conformal-limit target remains
open.
