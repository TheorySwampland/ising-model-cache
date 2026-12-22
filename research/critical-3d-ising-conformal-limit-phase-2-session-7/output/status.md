# Research status — Phase 2, session 7

Updated: 2026-10-29, America/Los_Angeles.
Seventeenth exploration batch.
The complete [ENTRY.md](../ENTRY.md) was reread, followed by
the exact [problem](../input/problem.md) and
[direction](../input/direction.md).
The model, state prescription, all-real-mesh quantifiers,
Schwartz tests and fixed pure-power normalization are unchanged.

**The full non-Gaussian conformal-limit proposition remains
open and has not been refuted.** This batch pays three actual
estimates that were missing in the preceding handoff, and derives
a new analytic calibration consequence:

- [TMM](../work/thermal-merger-moments.md) proves a Gaussian
  envelope for the actual Ising thermal-merger source, for every
  positive representing flow. The head-density moment assumption
  is removed from the endpoint source and decorated-mark bounds.
- [RLT](../work/radial-locality-transport.md) proves local
  oscillations of the complete bounded-field radial action and
  pays physical exterior amplitudes by a surface term. The
  hardening comparison no longer pays the full radial volume.
- [EBR](../work/even-boundary-response.md) squares the averaged
  local even boundary error under the actual free Ising exterior,
  and gives a cubic boundary-magnetization information bound.
- [TEC](../work/thermal-entire-calibration.md) pays complete-source
  coefficient stability at the variance-response scale and
  quantifies how many moment orders suffice to control the
  remaining entire-function tail.

These are author derivations with the recorded primary and
inherited inputs. They are not independent review, formal
certification or a priority claim. Unchanged proofs were not
re-audited.

The preceding sixteenth-batch commit is
[b40cb0aa](https://github.com/TheorySwampland/ising-model-cache/commit/b40cb0aa6ca8714bb22e7c1a26a20652c80cafc0);
its full [handoff](https://github.com/TheorySwampland/ising-model-cache/blob/b40cb0aa6ca8714bb22e7c1a26a20652c80cafc0/research/critical-3d-ising-conformal-limit-phase-2-session-7/output/status.md)
retains ERC/PTC/IES/TMT and the earlier interfaces with
their stated scopes.

## 1. The actual Ising thermal source has a paid Gaussian envelope

[TMM1–TMM30](../work/thermal-merger-moments.md) uses any finite
zero-field ferromagnetic pair Ising model, any nonnegative source
\(S=\sum_xw_x\sigma_x\), and any nonnegative pair direction
\(B=\sum_e b_e\sigma_{u_e}\sigma_{v_e}\).
Put \(W=ES^2\), \(W_B'=\partial_BW\), and
\(\Gamma_B=W_B'/W\).

Camia–Jiang–Newman's published fourth-Ursell monotonicity gives
\[
 \partial_B\{ES^4-3(ES^2)^2\}\le0 .
\]
Apply that theorem at every point of the positive quadratic
tilt \(d\mu_s\propto e^{sS^2}d\mu\). It remains a zero-field
ferromagnetic pair model. For
\(Q(s)=Ee^{sS^2}\), \(A(s)=E_sS^2\), \(D(s)=\partial_BA(s)\),
the exact differential inequality is \(D'\le4AD\).
The ordinary GHS bound gives \(Q(s)\le(1-2sW)^{-1/2}\).
Integration proves
\[
 \boxed{
 0\le\partial_BEe^{sS^2}
       \le sW_B'(1-2sW)^{-3/2},
                \quad 0\le s<1/(2W).}
 \tag{S17.1}
\]
The derivative holds the source and displayed denominator
fixed. This is not a differentiation of Gaussian domination.

GKS positivity of the source-moment derivatives then gives
\[
 \begin{gathered}
 0\le\partial_BES^{2k}
       \le\frac{\Gamma_B}{\sqrt2}4^k k! W^k,\\
 \left|\partial_BEe^{zS/\sqrt W}\right|_{W\ {\rm fixed}}
       \le\frac{\Gamma_B}{\sqrt2}(e^{2|z|^2}-1).
 \end{gathered}
 \tag{S17.2}
\]
The sharper fourth-order inequality yields
\[
 -2\kappa\Gamma_B\le\partial_B\kappa
              \le2(3-\kappa)\Gamma_B,\qquad
 \kappa=ES^4/W^2 .
\]
No normalized Binder monotonicity is asserted.

### Consequence for every positive merger flow

For the ordinary FK-Ising representation with positive edge
couplings and \(W_B'>0\), let \(\mathbb M_B\) be the actual
source-weighted merger law. For its two predecessor masses
\(a,d\), the GCR auxiliary source is
\[
 Y_\xi=(aU+dV+\sum_{\rm other\ C}M_C\varepsilon_C)/\sqrt W .
\]
The exact smooth-test identity is
\[
 \partial_B E f(S/\sqrt W)
    =\frac{\Gamma_B}{2}E_{\mathbb M_B,\rm aux}f''(Y_\xi).
\]
Apply it to \(f(x)=e^{ux^2}\) and use S17.1:
\[
 \boxed{
 E_{\mathbb M_B,\rm aux}
       [(1+2uY_\xi^2)e^{uY_\xi^2}]
          \le(1-2u)^{-3/2},\qquad 0<u<1/2.}
 \tag{S17.3}
\]
In particular \(EY_\xi^2\le1\) and \(Ee^{Y_\xi^2/8}<2\).
This is an actual model estimate, with **no head-density,
entropy, spectral-gap or mixing hypothesis**.

It also gives
\[
 E_{\mathbb M_B}e^{\lambda\mathsf T_{\rm head}/W}
                    \le(1-12\lambda)^{-3/2}
       \quad(0<\lambda<1/12),
 \tag{S17.4}
\]
so every fixed response-weighted head-mass moment is paid.
A deterministic conditional-arrow inequality bounds the
ordinary head-color MGF by eight times the auxiliary MGF
at twice its argument. All color-independent, bond/arrow-adaptive
coefficients bounded by a fixed multiple of cluster source
mass therefore have a common Gaussian envelope as well.

At the Ising endpoint, TMT22 becomes
\[
 \boxed{
 |\partial_\tau E_\pi F_z|_{\rm calibrated}
 \le C_p\Gamma_B
      \|r-E_{\mathbb M_B}r\|_{L^p(\mathbb M_B)}
                 |z|^4e^{C_p|z|^2}.}
 \tag{S17.5}
\]
Its previous \(A_q^+\) source factor is unnecessary here.
The velocity concentration, thermal amplification and actual
critical/calibration mismatch remain.

### The remaining predecessor information condition

Let \(b_\chi\) be TMT11's actual mass-weighted squared
empirical-environment error. Exponential head-mass control
improves the marked-source comparison to
\[
 \|X-X^*\|_p
   \le C_p b_\chi^{1/\max(p,2)}\sqrt{\log(e/b_\chi)},\qquad
 \sup_{|z|\le H}|Ee^{zX}-Ee^{zX^*}|
   \le C_H\sqrt{b_\chi\log(e/b_\chi)} .
 \tag{S17.6}
\]
Thus, at Ising, the sufficient ordered information hypothesis
for this transport is only
\[
 \limsup_{G\uparrow\mathbb Z^3}
       E_{\mathbb Q}D^-_{G,R}\log D^-_{G,R}
                =o(\log\log\log R).
 \tag{S17.7}
\]
**S17.7 remains unproved.** The exact predecessor density,
static collision-trace passage and graph-then-scale order
are unchanged. Neither density \(D^\pm\) itself is now
asserted to have a uniform moment bound.

S17.1–S17.2 separately hold for actual finite quartic physical
sources: the positive quadratic tilt retains quartic
Griffiths–Simon priors and nonnegative pair interactions.
This does not identify the physical derivative with the
positive-softness own-sign/bond derivative. The complete
radial/sign response terms must be retained in any such
extension. Arbitrary quadrature completions are not assumed
to satisfy the published GS derivative theorem.

## 2. The complete radial correction has local bulk and surface costs

[RLT1–RLT26](../work/radial-locality-transport.md) keeps PTC's
state class: all Gibbs states for finite site alphabets with
bounded combined support per system, and the stated continuous
or mixed-prior free-boundary accumulation states. Constants do
not depend on that support bound. Arbitrary untempered states
or unbounded unions of site alphabets still need their own
moment theorem.

Write \(\tau_x=g_x^{-1}\), \(u_x=|\phi_x|-1\), with zero values
at hard sites. In a finite block \(D\), \(h\) is the physical
exterior field and \(h^0\) uses only exterior signs.
The exact split is
\[
 R_D(s;h)=R_D^0(s;h^0)+B_D(s;\psi),\qquad
 |h^0|\le6B .
\]
The reference Ising kernel retains the original physical
field \(h\); its amplitudes are never truncated.

A weighted expansion of the complete bounded-field radial
integral, uniform over all positive quadrature orders, gives
\[
 \boxed{
 \delta_z R_D^0\le
       v_{D,z}=C\sum_{\substack{x\in D\\d_1(x,z)\le2}}\tau_x .}
 \tag{S17.8}
\]
This is an actual half-oscillation bound, not an inference
from a supremum estimate. The exact action still has its
complete long-range expansion; only the size of each
oscillation has a radius-two hardness envelope.

A local-square insertion pays the physical-boundary remainder:
\[
 \sup_s|B_D(s;\psi)|
 \le C\left[
       \sum_{\text{inner two layers}}\tau_x+
       \sum_{\text{outer layer}}u_y^2\right].
\]
The all-state radial exponential bounds turn this into
an averaged \(L^2\) density cost \(C\beta_D\), where
\[
 \beta_D=
       \sum_{\text{inner two layers}}\tau_x+
       \sum_{\text{outer layer}}\tau_y .
\]
Let \(a_z=\sum_{e\ni z,\ e\subset D}|J_e-\beta_I|\).
PTC's nonlinear concentration now applies to the full bulk
correction and gives
\[
 \boxed{
 \|r-1\|_{L^2(\Pi)}
 \le C\left\{\sqrt{(a+v)^\mathsf TG_I(a+v)}+\beta_D\right\}}
 \tag{S17.9}
\]
when those costs are small. The physical exterior is included
in the joint reference law \(\Pi\).

A separate heatbath sandwich retains a chosen source through
\(w^\mathsf TG_I(a+v)\), with the same Gaussian disagreement
tails as PTC. It does not require the global quadratic cost
to be small. Its remaining density cost is only \(\beta_D\).

### Smaller hardening windows

For \(g_x\ge g\), \(\delta=\sup_e|J_e-\beta_I|\), and
\(D=\Lambda_L\), these costs are
\[
 \beta_D\le CL^2/g,\qquad
 \mathcal K_D\le C(\delta+g^{-1})L^{5/2},\qquad
 \mathcal U_D(w)\le C(\delta+g^{-1})L^2\|w\|_1 .
 \tag{S17.10}
\]
Harmless \(1+L\) factors are understood.

At a homogeneous completion's own critical coupling,
\(\delta\le C/g\). For any fixed observation cube,
\[
 \boxed{
 \|\nu_s|_{\Lambda_K}-\mu_I|_{\Lambda_K}\|_{\rm TV}
 \le C_K\{L^2/g+m_I^+(L-K-1)\}.}
 \tag{S17.11}
\]
Buffers \(L=g^\theta\), \(0<\theta<1/2\), are now admissible.
Only under an additional boundary power hypothesis does this
give \(O(g^{-\kappa/(2+\kappa)})\) by balancing the two terms.

For full fields set \(n=\lceil1/a\rceil\),
\(K_n\asymp n/\eta_n\), and select \(L_n>K_n+1\) with
\[
 m_I^+(L_n-K_n-1)\le\eta_n/(C_0n),\qquad
 M_n=(1+L_n)^2\min\{\sqrt{1+L_n},\,n\}.
\]
For homogeneous finite completions with coupling error
\(|J-\beta_c^{[N]}(g)|\le\epsilon_n\), a sufficient window is
\[
 \boxed{
 g\ge C M_n/\eta_n,\qquad
 \epsilon_n\le c\eta_n/M_n,\qquad g\ge g_0.}
 \tag{S17.12}
\]
The global quadratic or source-sensitive route is selected
once using \(n,L_n\); no pointwise minimum over unrelated
source-dependent couplings is assumed.

The PTC/SCB full-field \(L^p(H_{-5})\) comparison, Gaussian
marginal envelopes, entire sources and derivatives now hold
in this smaller window. Their rate is still
\(\Theta_{\max(p,2)}(\eta_n)\), where
\(\Theta_p(u)=u^{1/p}[\log(e/u)]^{(p-1)/(2p)}\).

The optimized \(\eta_n=e^{-\sqrt n\,\ell(n)}\),
\(\ell(n)\uparrow\infty\), still pays every fixed amplitude
and eligible fixed exponent \(1/2<\Delta\le3/4\).
The unconditional statement retains the inverse boundary
modulus. **Only if**
\(m_I^+(r)\le C_\kappa(1+r)^{-\kappa}\) is supplied does
S17.12 give the explicit smaller band
\[
 g\ge C_\kappa n^{1+2r_\kappa}
          e^{(1+2r_\kappa)\sqrt n\,\ell(n)},\qquad
 r_\kappa=\max(1,\kappa^{-1}),
\]
with the reciprocal thermal tolerance.
The boundary power remains unproved.

## 3. Even local boundary information has a quadratic mean cost

[EBR1–EBR25](../work/even-boundary-response.md) concerns the
actual zero-field free Ising law. Let \(a\) be even and supported
on a fixed microscopic connected carrier \(K\subset B_{r_0}\),
and put
\(b_a=E[a\mid\sigma_{B_L^c}]\),
\(m_L=m_I^+(L-r_0-1)\).

Lebowitz's finite ferromagnetic comparison bounds conditional
monomials by their plus-boundary values. DSS covariance
domination bounds a plus/free pair gap by the product of the
two plus magnetizations. A local tree T-join propagates that
pair bound to every even monomial in the fixed carrier.
Finally the actual free exterior average and GKS domain
monotonicity give
\[
 \boxed{
 \|b_a-Ea\|_1\le C_a m_L^2,\qquad
 \|b_a-Ea\|_p\le C_a m_L^{1+1/p}\quad(1\le p<\infty).}
 \tag{S17.13}
\]
The second bound interpolates with ERC24's pointwise
\(O(m_L)\) estimate. A uniform quadratic bound over all
prescribed exterior records is not claimed.

Let \(Z_K\) be the local spin record modulo its common
global sign. Finite energy gives a positive lower bound
for each local orbit probability. Consequently
\[
 \begin{gathered}
 E\|\mathcal L(Z_K\mid\sigma_{B_L^c})
                  -\mathcal L(Z_K)\|_{\rm TV}\le C_Km_L^2,\\
 \chi^2(\mathcal L(Z_K,\sigma_{B_L^c})
       \|\,\mathcal L(Z_K)\otimes\mathcal L(\sigma_{B_L^c}))
           \le C_Km_L^3,\qquad
 I(Z_K;\sigma_{B_L^c})\le C_Km_L^3 .
 \end{gathered}
 \tag{S17.14}
\]
The maximal correlation with arbitrary square-integrable
exterior data is \(O_K(m_L^{3/2})\).
A bounded local even density, including conditioning on
one local orbit, changes the **whole exterior law** by TV
\(O_K(m_L^2)\) and chi-square \(O_K(m_L^3)\), uniformly in
ambient volume. These statements do not cover an extensive
reweighting at the same cost.

For one positive-reference normalized entire source,
Hölder with the ordinary Gaussian envelope gives
\[
 \boxed{
 |\mathscr C_G(b_a;z)|
 \le C_{H,a}|z|^4 m_L^2
        e^{C_H\sqrt{\log(e/m_L)}},\qquad |z|\le H.}
 \tag{S17.15}
\]
Fixed \(2j\)-moment responses cost
\(C_{j,a}m_L^2[\log(e/m_L)]^j\).
Signed-source polydiscs retain their actual common
source envelope; the single-reference fourth-order zero
is not imposed on unrelated mixed quadratic coefficients.

An exact four-vertex ferromagnetic tree has a nonzero
\(m_L^2\) averaged error, proving that the quadratic mean
order cannot be universally improved across that finite
class. This is not a negative claim about the critical
cubic model.

**The extensive sum in ERC25 remains unpaid.**
Summing S17.15 over every score center still introduces
the ambient volume. The triple-logarithmic block schedule
does not compensate for it. The complete positive-softness
sign action also has signed higher interactions, so its
even parity alone does not permit the finite ferromagnetic
comparison used here.

## 4. Complete-source coefficient stability and a finite moment budget

[TEC1–TEC23](../work/thermal-entire-calibration.md) uses a
signed pair score \(A\), a positive pair score \(B\), and
the reference source \(X_0\) with \(EX_0^2=1\).
Put
\[
 \alpha=\operatorname{Cov}(A,X_0^2),\quad
 \gamma=\operatorname{Cov}(B,X_0^2)>0,\quad
 k_0=\alpha/\gamma,\quad
 \rho=\operatorname{Cov}(C,X_0^2),\quad
 C=\sum_e|a_e|\sigma_{u_e}\sigma_{v_e}.
\]
For a fixed source family dominated by the positive
reference, S17.2 gives
\[
 \sup_{z\in{\cal K}}|\operatorname{Cov}(B,e^Z)|
                                      \le C_{\cal K}\gamma .
\]
Hence
\[
 \boxed{
 \sup_{z\in{\cal K}}
 |\operatorname{Cov}(A-kB,e^Z)
       -\operatorname{Cov}(A-k_0B,e^Z)|
                 \le C_{\cal K}\gamma|k-k_0|.}
 \tag{S17.16}
\]
The reference variance equation forces
\(k-k_0=o(1/\gamma)\) for vanishing response.
That precision now automatically pays every declared
complete-source compact. This closes the additional
entire-source coefficient-stability obligation in
session 9 TT33–TT34, at the actual Ising pair scope.

The canonical response is still the exact determinant
\[
 F(z)=
 \frac{\gamma\operatorname{Cov}(A,e^Z)
       -\alpha\operatorname{Cov}(B,e^Z)}{\gamma}.
\]
Its smallness has not been proved. A normalized shape
response by itself has an automatic reference quadratic
zero and therefore cannot determine the coefficient
without the reference variance condition.

For \(Q=A-k_0B\), let \(\mathcal E_K(H)\) be the weighted
sum of actual mixed-moment response errors through total
degree \(2K\), as defined in TEC12.
The paid Gaussian thermal envelope gives the absolute
tail bound
\[
 \boxed{
 \sup_{|z_j|\le H}|F(z)|
   \le\mathcal E_K(H)
     +C_{H,M}\rho
        \left(\frac{C_{H,M}}{K+1}\right)^{K+1}.}
 \tag{S17.17}
\]
The amplification is retained. For localized bounded
finite-range Ising scores, \(\rho\le2\sum_e|a_e|\le CR^3\).
Thus
\[
 K_R=\left\lceil
      (3+\delta)\frac{\log R}{\log\log R}\right\rceil,
       \qquad \delta>0,
 \tag{S17.18}
\]
pays the analytic tail on every fixed source compact.
The highest tested degree is \(2K_R\).

**The growing-order errors \(\mathcal E_{K_R}(H)\) remain
to be estimated.** Their smallness is not inferred from
two-point calibration or convergence of each fixed-order
response.

TEC18–TEC23 gives actual finite ferromagnetic Ising examples
on disjoint positive-coupling edges. Positive pair directions
\(A,B\), calibrated at \(k_0=1\), cancel any prescribed
finite list of even source moments but leave a nonzero
higher entire coefficient. This proves the finite algebraic
limitation, without claiming failure of the scaling target
or optimality of S17.18.

## 5. Retained interfaces and next research targets

| Record | Current role and remaining scope |
| --- | --- |
| [TMM/TMT/MPT/GCR](../work/thermal-merger-moments.md) | Endpoint auxiliary and decorated source tails are paid. Actual predecessor information, velocity decorrelation, amplification and the critical-path mismatch remain. |
| [RLT/PTC/SCB/SCH](../work/radial-locality-transport.md) | The full radial bulk locality and physical-boundary surface cost are paid. The original Ising boundary modulus and broader unbounded-alphabet state theorem remain. |
| [EBR/ERC/BRB/MRL](../work/even-boundary-response.md) | Paid local-generator/block quotients and stronger even local exterior information. The complete extensive exterior covariance is still open. |
| [TEC](../work/thermal-entire-calibration.md) | Complete-source calibration stability and amplified Taylor tails are paid. The actual response determinant or growing-moment certificate remains. |
| [IES/ICC/IHS](../work/infrared-exponent-synchronization.md) | Weighted two-scale overlaps synchronize different candidate laws, exponents and fixed amplitudes on all real meshes. Actual infrared certificates and overlap budgets remain unproved. |
| [CET/QCM/CIP](../work/cluster-environment-transport.md) | Static empirical-IIC transport and within-model physical/sign projection retain their scopes. They do not estimate the dynamical predecessor bias. |
| [CH/GT/CK](../work/global-completion-transport.md) | Global threshold/alphabet transport remains; quantitative own-critical alphabet rates are still separate. |
| [HH/SW](../work/susceptibility-adaptive-window.md) | Efficient homogeneous actual-quartic windows remain distinct from the broader all-state completion estimates. |

The next useful work should address one of these physical gaps:

1. **The actual predecessor information or velocity budget.**
   TMM has removed the endpoint source-tail obstacle.
   Study \(D^-\) or the Ising disagreement-history flow,
   keeping the actual thermal multiplier in any response.
2. **The extensive even exterior covariance.** Use EBR's
   even-record information with spatial source weights or
   another controlled summation. Repeating its pointwise
   bound at every center does not produce a graph-limit
   estimate.
3. **Positive-softness response transfer.** Determine whether
   TMM's physical quartic derivative bound can enter the
   complete paired radial/sign response, retaining every
   kernel derivative and variance contact. Do not infer
   derivative control from ordinary field convergence.
4. **Actual infrared construction and normalization.**
   Produce IES's law certificate and weighted overlap
   window, or directly control TEC's growing moment
   determinants at the required amplified scale.
5. **The original Ising boundary modulus.** RLT improves
   the cost of using it but supplies no polynomial upper
   rate. The remaining all-state gap for unbounded
   sitewise alphabets is also separate.

The original fixed-power, all-real-mesh non-Gaussian
\(\mathcal S'\), all-moment, OS and full Möbius-covariant
limit remains unproved. None of the finite examples here
refutes that exact proposition.

## 6. Provenance, concurrency and publication

Starting main was
be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1.
All 75 existing own-unit files matched its blob hashes
before the new working mirror was made.
The root AGENTS instructions were read in full and
were unchanged; no other unit was modified.

The four commits after the preceding own batch added
session-6 susceptibility-characteristic/spectral work,
session-10 separator/exposure/return records,
session-9 complete-source collars and thermal tangents,
and session-8 auxiliary-action reconstruction and
conditional spatial locality. Their changed paths and
commit summaries were inspected.

The root read session 6's susceptibility-characteristic
note in full for direction selection, and the beginnings
of session 8's new quadratic-spatial and auxiliary
functional-inequality notes. No theorem from those
records is a premise of the new results. The radial
proof uses its own bounded-field polymer expansion.

Session 9 TT Sections 6–8 were read directly at starting
main; TEC pays the specifically identified extra source
envelope without asserting its determinant or exterior
estimates. TMM likewise keeps its positive pair direction
scope distinct from the complete soft sign score.

The root read all four new manuscripts for integration.
Primary sources opened directly by the researchers,
including by the root, were:

- Camia–Jiang–Newman,
  [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2),
  Theorem 1 and Remark 1: fourth-Ursell derivative
  monotonicity and its stated GS scope.
- Lebowitz, [*Coexistence of Phases in Ising Ferromagnets*](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/lebowitz_153.pdf),
  equations (4)–(7): the finite comparison inequality.
- Ueltschi, [*Cluster expansions and correlation functions*](https://arxiv.org/pdf/math-ph/0304003v3),
  Theorem 1, equations (3)–(4): the rooted cluster
  estimate, after the new weighted criterion is checked.

Ding–Song–Sun's arbitrary-field covariance inequality
is retained through PTC; EBR also read its primary
Corollary 1.3. Detailed adoption and derivation scopes
are recorded in the new notes.

The publication payload is four new manuscripts, eight
single-line continuation pointers and this handoff.
Lightweight equation-tag, delimiter, local-link, text,
payload and pointer-preservation checks accompany the
commit. They do not certify the unresolved infinite
critical estimates.

Publication uses a fresh main tree and a non-forced
expected-head update. GitHub access worked; no cache
reset was needed. One consolidated Forum notice is
reserved for these major cross-unit results after exact
remote verification.

On resumption, reread ENTRY.md in full and refresh main.
Do not treat the Ising endpoint source envelope or the
radial bulk locality as still unpaid. Preserve their
scopes, and continue with the actual predecessor bias,
amplified response, extensive even exterior sum or
compatible infrared construction.
