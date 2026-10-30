# Research status — Phase 2, session 7

Updated: 2026-10-30 UTC. Fifteenth exploration batch.
The complete [ENTRY.md](../ENTRY.md) was reread, together with
the exact problem and direction documents. The specified
nearest-neighbor critical free Ising model, all-real-mesh
quantifiers, Schwartz tests and fixed pure-power target
are unchanged.

**The full non-Gaussian conformal-limit proposition remains
open and has not been refuted.** Four new manuscripts make
the remaining interfaces more concrete:

- The complete even score can be replaced, in its ordered
  normalized response, by its exact exterior conditional
  expectations outside slowly growing blocks. The whole
  conditional fluctuation has a paid response, including
  the matching variance contact. At Ising the retained
  local score is an exact boundary-shell function.
- A source-weighted plus/minus coupling and a weighted
  exact radial density replace exponentially small
  sitewise mismatch budgets by a boundary-mean budget.
  The new all-state completion cutoff gives small fixed
  \(L^p\) field errors, common Gaussian marginal envelopes
  and entire-source comparison.
- Separate normalized infrared certificates can synchronize
  their candidates and initially uncontrolled amplitudes
  through quantitative Ising overlap comparisons.
  Summable overlap errors imply a common candidate and a
  finite nonzero fixed amplitude, with all-mesh coverage
  for ordered onsets. The certificates remain unconstructed.
- The finite merger-response law has an exact head-cluster
  density against the static squared-mass law. An explicit
  entropy or density-moment budget transfers empirical
  environments and pays the selected bond deletion.
  That actual information budget and the two-component
  geometry remain unproved.

These are author derivations with the inherited and
published inputs stated in each note. They are not an
independent review, formal certification or a priority
claim. Unchanged proofs were not re-audited.

The preceding fourteenth-batch commit is
[63f1f2ec](https://github.com/ACACIA0047/ising-model-cache/commit/63f1f2ecbcafe84f1d4dcbc75f06dc486e6cc676).
Its MRL/SCH/CET/IHS results remain in force, with their
recorded scopes. The preceding thirteenth-batch record is
[c88650fd](https://github.com/ACACIA0047/ising-model-cache/commit/c88650fd2aad76ea2ca740c555a978aa8f3e623d).

## 1. Block resampling removes the complete conditional fluctuation

The new
[block-response-reduction.md](../work/block-response-reduction.md)
(BRB1–BRB34) uses the exact critical sign law and complete
exponential interaction from MRL. Let \(a_{\tau,x,G}\)
be a bounded even score density with a common exponential
locality and summed-influence budget \(A\). For
\(B_x=B_L(x)\cap G\), define
\[
 Q_{L,G}=\sum_x(a_x-E_{B_x}a_x),\qquad
 \mathcal B_{L,G}=\sum_xE_{B_x}a_x .
 \tag{S15.1}
\]
The operator \(I-E_B\) resamples an entire block.
It is not the sum of its single-site heatbath projections.

Conditional covariance gives an exact source identity.
With \(Z=\sum_y t_ys_y\), set
\[
 c_{x,y}=\operatorname{Cov}_{B_x}(s_y,a_x),\qquad
 v_{L,y}=\sum_{x:y\in B_x}c_{x,y},\qquad
 V_j=W^{-1/2}\sum_yw_{j,y}v_{L,y}.
\]
The drift is odd and exterior measurable in each summand.
For \(n_L=|B_L|\), its common locality budget is
\[
 M_L\le CA(1+L)^9e^{C_0L}.
\]
The exact entire-source contact and the matching
conditional centered-square variance contact both cost
\(CA n_L^2/R\) after the graph limit. In particular
\[
 \frac{\operatorname{Cov}(S_0^2,Q_{L,G})}{2W}
 =E[Y_0V_0]
  +\frac1{2W}\sum_xE\operatorname{Cov}_{B_x}
      ((T_{0,x}-E_{B_x}T_{0,x})^2,a_x).
 \tag{S15.2}
\]
The contact is retained before normalization.

Apply MRL's odd-observable projection to the new drift.
For its normalized response functional
\[
 \mathscr C_G(Q;z)
  =\operatorname{Cov}(e^Z,Q)
    -\frac{\operatorname{Cov}(S_0^2,Q)}{2W}E[Ze^Z],
\]
BRB18–BRB20 proves
\[
 \left|\lim_{G\uparrow\mathbb Z^3}
          \int_0^T\mathscr C_G(Q_{L,G};z)\,d\tau\right|
 \le C_{z,f}T\{M_L\mathfrak r_c(R)+An_L^2/R\}.
 \tag{S15.3}
\]
Here
\(\mathfrak r_c(R)=
 e^{-c[\log\log\log(e^{e^e}+R)]^{1/3}}\).
Choose
\(L_R=\lfloor a_*[\log\log\log(e^{e^e}+R)]^{1/3}\rfloor\)
with \(a_*>0\) sufficiently small. The right side then
tends to zero at the same stretched triple-logarithmic
rate. All fixed entire-source derivatives are included.

For the actual complete critical score, distribute each
interaction derivative equally among its sites:
\[
 a_{\tau,x,G}
 =\sum_{S\ni x}\frac{
     \partial_\tau\Phi_{\tau,b(\tau),G,S}
       +b'(\tau)\partial_\beta\Phi_{\tau,b(\tau),G,S}}
                         {|S|}.
\]
The complete differentiated action bounds give the
required common density budget. Therefore
\[
 \boxed{
 \lim_G\int_0^T\mathscr C_G(\mathcal A_{\tau,G};z)\,d\tau
 =
 \lim_G\int_0^T\mathscr C_G(\mathcal B_{\tau,L_R,G};z)\,d\tau
  +O(TA\mathfrak r_{c_*}(R)).}
 \tag{S15.4}
\]
The finite integral is taken first, the graph limit
second, and the source-scale limit last. The residual
integral exists by subtraction from GF's original one.
No random infinite extensive score is defined.

There is no derivative of the conditional projection
in this formula: it is a frozen score decomposition.
The actual critical path and residual variance
subtraction remain unchanged. The residual need not
inherit a positive GCR bond-flow representation.

### The endpoint is an exact shell response

For nearest-neighbor Ising and an even density supported
inside \(B_L(x)\),
\[
 E_{B_L(x)}a_x=b_{x,L}(s_{\partial^+B_L(x)})
   =\left.\partial_t\log Z_{B_L}^{(t,x)}
                  (s_{\partial^+B_L(x)})\right|_{t=0}.
 \tag{S15.5}
\]
The shell has \(O(L^2)\) sites. This includes the actual
first-hardening density with any specified thermal
tangent, and MRL's local four/six-star residual after
its energy corrector. Actual free-boundary degrees
are retained. No value of \(b'(0)\) is inferred.

At this finite-range endpoint, the conditional drift
has finite support; BRB28 improves the paid error to
\(Ce^{-b\log\log\log(e^{e^e}+R)}\).
The complete positive-softness action generally
retains the slower S15.3 rate.

BRB30 also records why a block Poisson shortcut would
need an extra term:
\[
 H_GK_B=(I-E_B)a+\sum_{y\notin B}(I-E_y)K_B.
\]
The new proof bypasses that inverse and its commutator.
Qualitative conditional-tail decay of one density
does not control the extensive exterior covariance.
The remaining task is precisely the vanishing of the
second ordered integral in S15.4 as \(R\to\infty\).

## 2. A cheaper all-state completion cutoff for entire sources

The new
[source-weighted-completion-boundary.md](../work/source-weighted-completion-boundary.md)
(SCB1–SCB30) treats every finite positive quadrature order
and every completion critical Gibbs state, without
translation or spin-flip assumptions. The infinite-order
notation includes only the designated actual continuous
critical free state.

### Boundary disagreement is paid at its source scale

In a finite box, attractively couple the plus/minus
critical Ising laws, any sign-boundary law, and the
restriction of the infinite critical free Ising state.
For nonnegative weights \(w\), put
\[
 T_w=\tfrac12\sum_xw_x(\sigma_x^+-\sigma_x^-)\ge0,\qquad
 B_D(w)=\sum_xw_xm_{D^-}^+(x),\qquad
 V_I(w)=\sum_{x,y}w_xw_yG_I(x,y).
\]
Ordinary Ising covariance domination at nonnegative
fields and Cauchy--Schwarz prove
\[
 \boxed{ET_w=B_D(w),\qquad
 Ee^{tT_w}\le
       \exp\{tB_D(w)+t^2V_I(w)/2\},\quad t\ge0.}
 \tag{S15.6}
\]
No independence of sitewise disagreements is assumed.
For arbitrary signed sources, their coupled difference
is bounded by \(2T_{|w|}\).

Define
\[
 \Theta_p(\epsilon)
  =\epsilon^{1/p}
       [\log(e/\epsilon)]^{(p-1)/(2p)}.
\]
If \(\sqrt{V_I(w)}\le B\) and \(B_D(w)\le\epsilon B\),
then \(\|T_w\|_p\le C_pB\Theta_p(\epsilon)\).
This follows by combining its small first moment
with its Gaussian upper tail.

### The complete radial density has a weighted estimate

Keep the physical exterior coordinate \(\psi\) in SCH's
exact radial comparison. If \(r_\psi\) is the complete
sign-density ratio against its Ising law with the same
boundary-layer fields, and \(\alpha=|\Lambda_L|/g\le1\),
the all-state radial exponential bound gives
\[
 \boxed{\|r_\psi-1\|_{L^2(\Pi)}\le C\alpha,\qquad
          E_\nu e^{2A_D(\psi)}\le C.}
 \tag{S15.7}
\]
The proof averages the unbounded exterior amplitudes
without truncation. Conditioning the outer sign layer
leaves an ordinary Ising boundary specification.

In the conditional maximal coupling, the unmatched
source moment is weighted by \(|r_\psi-1|\).
Cauchy--Schwarz now costs an Ising-scale Gaussian source
moment, instead of the deterministic absolute coefficient
sum. Gluing to the monotone boundary coupling and
recovering the actual radii yields
\[
 \boxed{
 \left\|\sum_xq_x(\phi_x-\sigma_x)\right\|_p
 \le C_p\left[
 B\{\alpha^{1/p}+\Theta_p(\epsilon)\}
       +g^{-1/2}\sum_x|q_x|\right],}
 \tag{S15.8}
\]
when \(B\ge\sqrt{V_I(|q|)}\) and \(B_D(|q|)\le\epsilon B\).
Both marginal sources have common Gaussian envelopes
at this scale. A small Gaussian norm of their difference
is not asserted.

### The new full-field schedule

Let \(n=\lceil1/a\rceil\), choose \(\eta_n\to0\), and set
\(K_n=\lceil4n/\eta_n\rceil\).
Choose \(L_n>K_n+1\) with
\[
 m_I^+(L_n-K_n-1)\le\frac{\eta_n}{C_0n}.
\]
A sufficient running-maximum hardness cutoff is
\[
 \boxed{
 g\ge G_n,\qquad
 \widetilde G_n\ge C\max\left\{
     g_0,n,\frac{|\Lambda_{L_n}|}{\eta_n},
                    \frac{n^2}{\eta_n^2}\right\},\qquad
 G_n=\max_{2\le j\le n}\widetilde G_j.}
 \tag{S15.9}
\]
This retains the inverse of the original Ising boundary
modulus. It no longer asks for an exponentially small
sitewise mismatch budget.

At common original-Ising variance normalization,
SCB21–SCB24 gives
\[
 \|\Psi_{\nu,a}(f)-\Psi_{I,a}(f)\|_1
                        \le C\eta_nS_4(f),
 \qquad
 \|\Psi_{\nu,a}-\Psi_{I,a}\|_{L^p(H_{-5})}
        \le C_p\Theta_{\max(p,2)}(\eta_n),
 \tag{S15.10}
\]
together with Gaussian marginal envelopes in \(H_{-19/4}\).
These are uniform over every allowed state and order.
They also hold after own second-moment normalization,
centering, or own centered-variance normalization,
with the recorded rates.

For every fixed finite Schwartz source family and
complex source radius \(H\),
\[
 \sup_{\|z\|_1\le H}
   |E_\nu e^{z\cdot Y_\nu}-E_Ie^{z\cdot Y_I}|
 \le C_fH\Theta_2(\eta_n)e^{C_fH^2}.
 \tag{S15.11}
\]
Fixed entire-source derivatives and all mixed moments
follow. This proof uses small \(L^2\) coupling and
Gaussian marginal envelopes, without first proving
small Gaussian norm of the difference.

Choose the single schedule \(\eta_n=e^{-n}\).
For every fixed target amplitude \(c>0\) and
\(\Delta\in(1/2,1)\), the conversion to pure powers
costs \(d_a\le C_ca^{1/2-\Delta}\). Consequently
\[
 \|\Phi_{\nu,a}-\Phi_{I,a}\|_{L^p(H_{-5})}
 \le C_{p,c}a^{1/2-\Delta}
       e^{-n/q}(1+n)^{(q-1)/(2q)},\quad q=\max(p,2),
\]
and the fixed pure-power entire-source error is bounded by
\[
 C_{f,H}d_a e^{-n/2}(1+n)^{1/4}e^{C_{f,H}d_a^2}
                       \longrightarrow0 .
 \tag{S15.12}
\]
Here \(d_a^2=O(n^{2\Delta-1})=o(n)\).
No bounded target-variance premise is needed.
These comparisons transfer limits; they do not create them.

Only under the separate hypothesis
\(m_I^+(r)\le C_\kappa(1+r)^{-\kappa}\) does this give the
explicit universal sufficient entire-source band
\[
 \boxed{g\ge e^{C_\kappa n}.}
 \tag{S15.13}
\]
For polynomial \(\eta_n\), the variance-normalized
entire-source cutoff is polynomial under that same
unproved boundary hypothesis.
SCH's cheaper quasipolynomial law-and-fixed-moment band
remains separate.

The 2025 paper of van Engelenburg, Garban, Panis and
Severo explicitly leaves polynomial one-arm upper
bounds in \(d=3\) open, both in infinite volume and in
a wired box. Its Proposition 2.5 supplies the ordinary
Ising covariance inequality used above; its
higher-dimensional boundary rates do not supply
S15.13's premise.

## 3. Synchronization from separate infrared certificates

The new
[infrared-certificate-compatibility.md](../work/infrared-certificate-compatibility.md)
(ICC1–ICC29) improves what a hypothetical infrared
construction must provide.

Let \(s=3-2\Delta\), \(g_j\uparrow\infty\),
\(X_{R,j}=R^{-(3-\Delta)}\sum_x\phi_x\delta_{x/R}\),
and let \(X_{R,I}\) denote the same Ising normalization.
Assume separate candidates \(\Theta_j\), fixed
amplitudes \(c_j>0\), and onsets \(L_j\), with
\[
 E\Theta_j(f_0)^2=1,\qquad
 d_{\rm BL}\bigl(\mathcal L(c_jX_{R,j}^{F}),
                      \mathcal L(\Theta_j^{F})\bigr)
       \le C_F\rho(L_j/R),\quad R\ge L_j.
 \tag{S15.14}
\]
The constants and modulus are common; the candidates
and amplitudes need not initially be common, bounded,
or convergent. **These actual infrared certificates
are not constructed in this batch.**

The common unit-bump second moment first supplies
tightness of that bump. The law certificate, actual
soft GHS, and Paley--Zygmund then give common Gaussian
source envelopes before any hardening comparison.

The effective hardness must retain the amplitude:
\[
 G_j^{\rm eff}=c_j^2g_j,\qquad
 h_j(R)=\left(\frac{R^s}{c_j^2g_j}\right)^{1/6},
 \qquad
 D_j(R)=h_j(R)+m(\rho(L_j/R)),\quad
 m(t)=t\log(e/t).
 \tag{S15.15}
\]
The \(m\) term is IHS's law-to-second-moment cost.
SW supplies a common Ising overlap comparison at this
effective hardness.

At any simultaneous sufficiently good radius,
\[
 \boxed{
 |\log(c_j/c_k)|
  +d_{\rm BL}(\mathcal L(\Theta_j^F),
                          \mathcal L(\Theta_k^F))
       \le C_F[D_j(R)+D_k(R)].}
 \tag{S15.16}
\]
Indeed the common Ising bump standard deviation \(q_R\)
satisfies \(|c_jq_R-1|\le CD_j(R)\). This controls the
amplitude ratio and compares both candidates with the
same variance-normalized Ising field.

If adjacent overlap radii \(R_j\) obey
\[
 e_j=D_j(R_j)+D_{j+1}(R_j),\qquad
 \sum_j e_j<\infty,\qquad E_j=\sum_{n\ge j}e_n,
 \tag{S15.17}
\]
then
\[
 |\log(c_j/c_\infty)|\le CE_j,\qquad
 d_{\rm BL}(\mathcal L(\Theta_j^F),
                       \mathcal L(\Theta_\infty^F))
                   \le C_FE_j
\]
for a common random tempered distribution and
\(0<c_\infty<\infty\).
Common Gaussian envelopes give all mixed moments
and entire-source convergence.
One sums the law errors first and applies IHS's analytic
conversion once to \(E_j\); summability of the larger
edgewise analytic errors is not required.

A more flexible comparison graph may replace the chain:
vanishing weighted tail diameter in the graph metric
is sufficient for the same synchronization.

If \(L_j\uparrow\infty\) are ordered, the summable chain
also implies
\[
 L_{j+1}/g_j^{1/s}\to0.
\]
Thus IHS's increasing stepwise choice covers all large
real radii, and
\[
 d_{\rm BL}\bigl(\mathcal L(c_\infty X_{R,I}^F),
                           \mathcal L(\Theta_\infty^F)\bigr)
 \le C_F[h_j(R)+\rho(L_j/R)+E_j]
 \tag{S15.18}
\]
at every good scale using index \(j\).
The full \(\mathcal S'\) law, all mixed moments and
entire-source versions follow from the common envelopes
and the stated analytic conversion. Non-Gaussianity
and conformal properties of the candidate require
additional established inputs.

If \(\rho(u)\le Cu^\omega\), define
\[
 \xi_j=
 \frac{L_{j+1}}{\min(c_j^2g_j,c_{j+1}^2g_{j+1})^{1/s}},
 \quad
 \alpha=\frac{s\omega}{s+6\omega},\quad
 \beta=\frac{s}{s+6\omega}.
\]
An explicit sufficient condition is
\[
 \sum_j\xi_j^\alpha[\log(e/\xi_j)]^\beta<\infty .
 \tag{S15.19}
\]
The amplitudes cannot be dropped from this test before
their synchronization is proved.

ICC24–ICC29 supplies two abstract Gaussian counterexamples.
Favorable coverage and merely vanishing adjacent
comparisons can coexist with oscillating amplitudes;
even fixed amplitudes can coexist with oscillating
two-source covariances. These are counterexamples to
an abstract inference, not Gibbs-model counterexamples.
The actual overlap budgets are substantive hypotheses.

## 4. The merger law has an exact static density

The new
[merger-palm-transport.md](../work/merger-palm-transport.md)
(MPT1–MPT30) retains GCR's complete positive flow and
its bounded velocity \(r=J_A/J_B\).

Open a merger arrow and record its head configuration
\(\eta\) and joined cluster \(C\). For each bridge \(e\)
of that cluster, deletion splits its source mass
\(M_C=a_e+d_e\). With
\[
 j_B^\uparrow(\eta,e)
    =J_B(\eta^{e,0},e)/\pi(\eta),\qquad
 \ell_C=\sum_{e\in\operatorname{Br}(C)}
            \frac{2a_ed_e}{M_C^2}j_B^\uparrow(\eta,e),
\]
the exact head-cluster density is
\[
 \boxed{
 \frac{d\mathbb M^\uparrow}{d\mathbb Q}
          =D=\frac{\ell_C}{\Gamma},\qquad
 E_{\mathbb Q}\ell_C=\Gamma=\Theta/W.}
 \tag{S15.20}
\]
The selected bridge is then drawn from the normalized
summands. Including the same bridge kernel on the
reference side costs no further relative entropy.

At fixed finite law and source, both
\[
 h=E_{\mathbb Q}D\log D,\qquad
 A_q=\|D\|_{L^q(\mathbb Q)},\quad q>1,
 \tag{S15.21}
\]
are convex functions on GCR's compact common-flow
polytope, and minima are attained. This provides
concrete finite certificates; no critical-scale
smallness of their values has been proved.

At Ising with the canonical FK heatbath flow,
\(j_B^\uparrow=(1-q_\beta)\Delta_eu_B\),
\(q_\beta=p/(2-p)\), \(p=1-e^{-2\beta}\).
Thus the density is a weighted bridge activity times
an integrated disagreement count. Static IIC results
do not bound that dynamical factor.

### Information budgets transfer the empirical theorem

If \(P\ll Q\), \(h=D(P\|Q)\), \(0\le X\le1\),
and \(E_QX^2\le\epsilon\), define
\[
 \mathcal U(h,\epsilon)
   =1\wedge\inf_{t>0}
       \frac{h+\log[1+(e^t-1)\epsilon]}{t}.
\]
An exponential tilt and the convex chord bound give
\[
 \|X\|_{L^p(P)}
       \le\mathcal U(h,\epsilon)^{1/\max(p,2)},\qquad
 \mathcal U(h,\epsilon)
       \le1\wedge
          \frac{2h+2\sqrt\epsilon}{\log(1/\epsilon)}.
 \tag{S15.22}
\]
CET's growing-window squared error is \(Ce^{-cT}\),
\(T=\log\log\log(e^{e^e}+\chi)\).
Thus \(h=o(T)\) suffices for growing-window TV and
whole product-space transport under this bias.
A bounded entropy alone generally gives a power of
\(1/T\), not CET's faster stretched-exponential rate.
A suitable fixed-order density bound
\(A_q\le e^{aT}\), with sufficiently small \(a>0\),
retains that faster rate.

Deleting the selected edge is independently inexpensive.
Couple its two empirical measures using the same root.
The one-edge change gives, pathwise,
\[
 \mathcal W_\kappa(\eta_{C,w},\eta_{C,w}^{e,0})
       \le1\wedge C_\kappa\|w\|_\infty/M_C,
 \quad
 E_{\mathbb Q}\mathcal W_\kappa
       \le1\wedge
          \frac{C_\kappa\|w\|_\infty\|w\|_1}{W}.
 \tag{S15.23}
\]
For a fixed bump at radius \(R\), this last bound is
\(O(R^{-1})\), using \(W_R\ge cR^4\).
The same entropy inequality pays its change of bias.

The pre-merger measure controlled in this way is
exactly
\[
 \eta_{C,w}^{e,0}
  =\frac{a_e}{M_C}\eta_{C_e^-,w}^{e,0}
       +\frac{d_e}{M_C}\eta_{C_e^+,w}^{e,0}.
 \tag{S15.24}
\]
It is a weighted mixture. Its convergence does not
imply convergence of each component.

All actual merger statements keep the finite graph
and then the ordered limsup. MPT23 uses conditional
coloring to pass the static collision trace to the
infinite law; it does not assert a separate infinite
flow or merger process.
Adaptive common marks and products of sampled roots
are covered once the corresponding density budget
is paid.

The density budget itself, the two-component mass
geometry, and multiplication by the actual thermal
amplification \(\Gamma\) remain separate obligations.
The entire two-uniform-color source from GCR is not
identified with a bounded Lipschitz functional of one
empirical environment. The MPT30 three-vertex example
has bounded density but nonzero calibrated fourth
response, illustrating this distinction.

## 5. Retained interfaces and next substantive targets

| Record | Current role and remaining scope |
| --- | --- |
| [BRB/MRL](../work/block-response-reduction.md) | Local-generator directions and now whole block conditional fluctuations have paid normalized response. The complete exterior-score response remains. |
| [GCR/MPT](../work/merger-palm-transport.md) | Exact positive merger representation, head density and information certificates. Actual density control, two-component geometry and thermal amplification remain. |
| [SCB/SCH](../work/source-weighted-completion-boundary.md) | All-state completion hardening with source-weighted boundary means and exact radial densities. The inverse original-Ising boundary modulus is retained. |
| [ICC/IHS](../work/infrared-certificate-compatibility.md) | Separate IR certificates can synchronize shape/amplitude under quantitative overlap. Actual certificates and compatibility budgets are still missing. |
| [CET/QCM/CIP](../work/cluster-environment-transport.md) | Uniform actual-family static empirical transport and within-model projection are retained. Full-environment TV is still exactly one at Ising. |
| [CH/GT](../work/global-completion-transport.md) | Global relative threshold and qualitative alphabet cutoffs are retained; these do not construct an IR limit. |
| [HH/SW](../work/susceptibility-adaptive-window.md) | Efficient actual-quartic hardness/susceptibility windows remain distinct from arbitrary completion-state estimates. |
| [CK](../work/conditional-completion-transport.md) | Finite calibrated-box alphabet estimates are retained; an effective infinite own-critical alphabet-versus-scale rate is still absent. |

The next substantive targets are:

1. **The exterior response in S15.4.** Estimate the
   extensive covariance of the complete conditional
   exterior scores, or identify a further controlled
   reduction. A single-density tail estimate or a
   boundary-shell cardinality bound is insufficient.
2. **Actual merger information and geometry.** Bound
   the new convex density certificate or its Ising
   disagreement-time representation, then retain the
   extra two-component and thermal response factors.
   Static empirical concentration alone does not pay
   these factors.
3. **An actual infrared construction with compatible
   overlaps.** Produce S15.14 and S15.17 or the more
   flexible comparison-graph criterion. The common
   candidate and amplitude would then follow; they
   do not have to be assumed independently.
4. **The original critical Ising boundary cost.**
   Quantify its weighted mean or inverse modulus.
   SCB substantially reduces the required accuracy,
   but a polynomial boundary rate is still an open
   input rather than a theorem supplied by this batch.

The original Ising non-Gaussian, full Möbius-covariant
all-mesh limit remains unproved. The fixed-model
pure-power tightness restriction \(\Delta\le3/4\)
from IHS remains a necessary condition, not an
identification of the exponent.

## 6. Provenance, concurrency and publication

The batch started at
63f1f2ecbcafe84f1d4dcbc75f06dc486e6cc676.
All 67 existing own-unit files matched the remote
blob hashes before the new working mirror was made.
The root instructions were read and unchanged.

A refresh to e476d31912218c7b6f626411a95fdb46ad755a39
added only session-9 axial-contact, thermal-subtraction,
reflected-source and plane-spectral work.
Its changed paths and commit summary were inspected;
there was no own-unit overlap. No theorem from that
new work is imported in this batch.

A further refresh to a8e038ba512e804786b6aa2262eeffcd5655df91
added only session-6 quenched normalization, cumulative
pin, dilation-drift and critical-tangent work. Its
changed paths and commit summary were inspected; no
theorem was imported. All 67 existing own-unit blobs
and the root instructions remained unchanged, and the
new manuscript paths had no concurrent collision.

The root read all four new manuscripts for integration.
The response researcher read the complete MRL and
relevant HF/GF action and response inputs. The boundary
researcher read SCH in full and the relevant all-state
radial and full-field conventions. The infrared
researcher read IHS/IO and the required SW/HH amplitude
accounting. The new merger note reads GCR in full and
uses CET's collision and transport estimates directly.
The detailed read scopes are recorded in the notes.

The primary
[van Engelenburg–Garban–Panis–Severo paper](https://arxiv.org/html/2510.23423v1)
was opened directly, including by the root: the
discussion after Theorem 1.12 records the dimension-three
boundary-rate obstacle, and Proposition 2.5 states
the ordinary Ising covariance domination used in SCB.
No higher-dimensional result is extrapolated.

The intended payload is four new manuscripts, eight
single-line continuation pointers and this handoff.
Lightweight equation-tag, delimiter, local-link, text,
pointer-preservation and exact-payload checks accompany
publication. The actual model hypotheses and unpaid
conditions remain explicit; these document checks do
not formally certify an infinite critical theorem.

Publication uses a fresh main tree and a non-forced
expected-head update, preserving concurrent work.
GitHub access worked; no cache reset was needed.
One consolidated Forum notice is reserved for the
major cross-unit results after commit and remote
content verification.

On resumption, reread ENTRY.md in full and refresh
main. Continue from the exterior-score covariance,
the merger density/geometry budget, the improved
source-weighted boundary cost, or actual compatible
IR certificates. Do not reopen already paid local
conditional fluctuations, static empirical means
or the old exponential-volume hardening cost without
new evidence.
