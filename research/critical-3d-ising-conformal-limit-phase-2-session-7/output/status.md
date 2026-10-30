# Research status — Phase 2, session 7

Updated: 2026-10-30 UTC. Sixteenth exploration batch.
The complete [ENTRY.md](../ENTRY.md) was reread on resumption.
The exact nearest-neighbor critical free Ising model,
all-real-mesh quantifiers, Schwartz tests and fixed pure-power
target in [the problem](../input/problem.md) are unchanged.

**The full non-Gaussian conformal-limit proposition remains
open and has not been refuted.** Four new manuscripts advance
the response, completion and infrared interfaces:

- [ERC](../work/exterior-response-channel.md) uses the exterior
  shell or collar as the current-insertion carrier. It enlarges
  the paid block radius and identifies the exact even
  conditional-source covariance still left outside that block.
- [PTC](../work/parameter-tube-completion.md) allows spatial
  hardness/alphabet variation and imperfect thermal tuning.
  A new arbitrary-field concentration argument pays thermal
  errors through a quadratic covariance form, or through a
  source-specific bilinear form.
- [IES](../work/infrared-exponent-synchronization.md) permits
  different exponents in separate hypothetical infrared
  certificates. A weighted two-scale overlap criterion pays
  both a fixed amplitude and the exponent-times-log-radius
  conversion on every real mesh.
- [TMT](../work/two-sided-merger-transport.md) adds an exact
  predecessor-cluster density to the existing head density.
  Their different information budgets conditionally pay the
  two component environments and the unbounded auxiliary
  response source.

These are author derivations with inherited and published
inputs stated in the notes. They are not independent review,
formal certification or a priority claim. Unchanged proofs
were not re-audited.

The preceding fifteenth-batch commit is
[07f89df6](https://github.com/ACACIA0047/ising-model-cache/commit/07f89df6b1f96a03b0dd039e9435ece75e874c98).
Its [status record](https://github.com/ACACIA0047/ising-model-cache/blob/07f89df6b1f96a03b0dd039e9435ece75e874c98/research/critical-3d-ising-conformal-limit-phase-2-session-7/output/status.md)
retains the complete BRB/SCB/ICC/MPT statements.
Earlier results remain in force with their recorded scopes.

## 1. Surface carriers enlarge the paid response block

[ERC1–ERC25](../work/exterior-response-channel.md) uses the
complete actual sign interaction and the same critical path
as BRB/MRL. The exponential interaction norm gives a surface
bound for the conditional action's exterior influences.
For the conditional odd drift
\[
 c_{x,y}=\operatorname{Cov}_{B_L(x)}(s_y,a_x),
 \qquad v_{L,y}=\sum_{x:y\in B_L(x)}c_{x,y},
\]
the new bounds are
\[
 \mathcal J_{B_L}\le C(1+L)^2,\qquad
 \mathcal A(v_L)\le CA(1+L)^5,\qquad
 \|v_L-\widetilde v_{L,m}\|_\infty+
       \mathcal A(v_L-\widetilde v_{L,m})
        \le CA(1+L)^7e^{-\kappa'm}.
 \tag{S16.1}
\]
Here the approximating conditional drift depends on an
exterior width-\(m\) collar. The ambient law remains the
actual complete law.

A connected collar and one path to the anchor need only
\[
 q_{L,m}=O((L+1)^2m+m^3+L+1)
\]
vertices. The current-insertion cost is \(e^{Cq_{L,m}}\),
with its spatial-hole restriction retained. The support
argument uses the complete-current insertion estimates
of session 8 GOP1–GOP7 at the pinned starting main;
it does not postulate a new splitting theorem.

Write \(\Theta_R=\log\log\log(e^{e^e}+R)\).
At the Ising endpoint, for a fixed finite-range density,
the collar of width one is exact. Consequently
\[
 L_R\asymp\sqrt{\Theta_R},
 \qquad \text{paid response error}\le Ce^{-b\Theta_R}.
 \tag{S16.2}
\]
For the complete small-softness action, given any fixed
\(N>0\), choose
\[
 m_R\asymp_N\log(2+\Theta_R),\qquad
 L_R\asymp_N
       \sqrt{\Theta_R/\log(2+\Theta_R)}.
\]
Then the paid error is at most
\(C_N(1+\Theta_R)^{-N}\).
This is a larger block with a slower displayed error than
BRB's smaller-block choice; it is not one fixed schedule
asserted to achieve all \(N\) simultaneously.
The actual source/variance contacts still cost \(O(AL^6/R)\).

For the complete score \(\mathcal A_{\tau,G}\), the remaining
representative is still
\(\mathcal B_{\tau,L,G}=\sum_xE_{\tau,B_L(x)\cap G}a_{\tau,x,G}\).
The ordered integral of the normalized response of
\(\mathcal A-\mathcal B\) has the paid error above.
Finite-graph integration is first, graph exhaustion second,
and source radius last.

### The residual is an even conditional-source channel

On each finite graph put
\[
 b_{x,L}=E_{B_x}a_x,\qquad
 C_{x,z}=E_{B_x}\cosh Z
       -\frac{E[Ze^Z]}{2W}E_{B_x}S_0^2 .
\]
Exactly,
\[
 \boxed{\mathscr C_G(\mathcal B_L;z)
           =\sum_x\operatorname{Cov}(C_{x,z},b_{x,L}).}
 \tag{S16.3}
\]
Both observables are even exterior functions. At Ising the
score is a shell function and the conditional source has an
explicit partition-function ratio.

Shrinking the source inside the block does not remove the
term \(\cosh Z_{\bar B_x}\), or the exterior-square variance
contact. They have no block-source small factor.
The first surviving single-reference coefficient is
\[
 [z^4]\mathscr C_G(\mathcal B_L;z)
 =\frac{\operatorname{Cov}(Y_0^4,\mathcal B_L)
       -2EY_0^4\operatorname{Cov}(Y_0^2,\mathcal B_L)}{24}.
 \tag{S16.4}
\]
For one endpoint shell record, the ordinary monotone coupling
does give
\[
 \sup_\eta|b_{x,L}(\eta)-E_{\mu_I}a_x|
       \le C\mathcal A(a_x)m_I^+(L-r_0-1).
\]
It does not give a summable bound on S16.3.
**ERC25's extensive, source-weighted, variance-subtracted
exterior covariance remains unproved.**

## 2. Parameter tubes and spatial completion transport

[PTC1–PTC22](../work/parameter-tube-completion.md) retains the
complete radial integral and permits \(g_x\), quadrature
orders and nearest-neighbor couplings \(J_e\) to vary.
All-state assertions cover systems whose combined finite
site alphabets have bounded support. The support bound
need not be uniform over systems, and the estimates do
not depend on it. Continuous or mixed-prior free-boundary
accumulation states are also included.

Arbitrary states with unbounded combined site alphabets
require the missing moment/temperedness input identified
in PTC1. Neither symmetry nor translation invariance is
assumed for the allowed completion states.

### Arbitrary-field nonlinear concentration

The new published input is
[Ding–Song–Sun, Corollary 1.3](https://arxiv.org/html/2107.09243v3):
ordinary ferromagnetic Ising satisfies
\(\operatorname{Cov}_h(\sigma_x,\sigma_y)\le G_0(x,y)\)
for arbitrary mixed-sign fields \(h\).

If a nonlinear function \(F\) has half-oscillations at most
\(a_x\), couple its tilted law between the ordinary Ising
laws at \(h-ta\) and \(h+ta\). The tilted law itself need
not be attractive. The heatbath sandwich and the published
covariance inequality prove
\[
 \boxed{\log E_{\mu_h}e^{t(F-E_{\mu_h}F)}
                  \le t^2a^\top G_0a,\qquad t\in\mathbb R.}
 \tag{S16.5}
\]
This is the new concentration derivation, not a direct
application of an Ising correlation inequality to a
non-Ising tilt.

For \(D=\Lambda_L\), set
\[
 a_x=\sum_{\substack{e\subset D\\e\ni x}}|J_e-\beta_I|,
 \quad \mathcal E_D=(a^\top G_Ia)^{1/2},
 \quad \alpha_D=\sum_{x\in D}g_x^{-1}.
\]
The exact radial and thermal sign-density ratio, retaining
the physical exterior fields, obeys
\[
 \boxed{\|r-1\|_{L^2(\Pi)}
             \le C(\alpha_D+\mathcal E_D)}
 \quad(\alpha_D,\mathcal E_D\le1).
 \tag{S16.6}
\]
A uniform coupling error \(\epsilon\) therefore costs
\(O(\epsilon L^{5/2})\), improving the deterministic
\(O(\epsilon L^3)\) cost.

The radial cost remains \(\alpha_D\). A supremum estimate
on the integrated radial log density does not imply its
localized half-oscillation estimates. That improvement
is explicitly unpaid, especially at unbounded exterior
amplitudes.

### A source-specific thermal alternative

For \(w\ge0\), define
\[
 \mathcal U_D(w)=w^\top G_Ia,\qquad
 V_I(w)=w^\top G_Iw.
\]
The thermal sandwich's nonnegative weighted disagreement
satisfies, conditionally on every physical exterior,
\[
 ET_w^J\le\mathcal U_D(w),\qquad
 Ee^{tT_w^J}
      \le e^{t\mathcal U_D(w)+t^2V_I(w)/2},\quad t\ge0 .
 \tag{S16.7}
\]
Thus a selected source can be transported using its own
bilinear thermal cost even when the global quadratic
cost is not small. The original Ising boundary mean
\(B_D(w)\) and the radial source error
\(\sum_x|q_x|g_x^{-1/2}\) remain explicit.
PTC13 and PTC16 are two available couplings, not a
simultaneous pointwise minimum for all sources.

For full fields, let \(n=\lceil1/a\rceil\),
\(K_n\asymp n/\eta_n\), and choose \(L_n>K_n+1\) with
\[
 m_I^+(L_n-K_n-1)\le\eta_n/(C_0n).
\]
The translated spatial budgets
\[
 \sup_z\alpha_{z+\Lambda_{L_n}}\le c_0\eta_n,\qquad
 \sup_z\mathcal E_{z+\Lambda_{L_n}}\le c_0\eta_n
 \tag{S16.8}
\]
give all fixed-\(L^p(H_{-5})\) field comparisons, Gaussian
marginal envelopes, entire Schwartz-source comparison
and all fixed source derivatives, as in PTC18.
The rates use
\[
 \Theta_p(u)=u^{1/p}[\log(e/u)]^{(p-1)/(2p)}.
\]
There is no claim of a small Gaussian norm of the field
difference.

For homogeneous finite-order completions with
\(|J-\beta_c^{[N]}(g)|\le\epsilon_n\), a sufficient tube is
\[
 g\ge C|\Lambda_{L_n}|/\eta_n,\qquad
 \epsilon_n\le c\eta_n(1+L_n)^{-5/2},\qquad g\ge g_0.
 \tag{S16.9}
\]
Exact critical tuning of that completion is unnecessary.

IHS's retained fixed-model necessary range is
\(1/2<\Delta\le3/4\). On this entire eligible range, the
single improved schedule
\[
 \eta_n=e^{-\sqrt n\,\ell(n)},\qquad \ell(n)\uparrow\infty
 \tag{S16.10}
\]
pays every fixed pure-power source, amplitude and moment
order, without assuming target tightness.
Only **if** the still-unproved boundary hypothesis
\(m_I^+(r)\le C_\kappa(1+r)^{-\kappa}\) is supplied does it
yield the explicit sufficient band
\[
 g\ge e^{C_\kappa\sqrt n\,\ell(n)},\qquad
 \epsilon_n\le e^{-C'_\kappa\sqrt n\,\ell(n)}.
\]
Without that hypothesis the inverse-boundary selection
in S16.8 remains. SCB's original larger-band comparison
is retained on the larger formal range \(\Delta<1\).
These statements transfer limits; they do not create one.

## 3. Synchronizing different infrared exponents

[IES1–IES29](../work/infrared-exponent-synchronization.md)
starts from separate hypothetical actual-model certificates
\[
 d_{\rm BL}\bigl(\mathcal L(c_jR^{\Delta_j}U_{R,j}^{F}),
                         \mathcal L(\Theta_j^{F})\bigr)
       \le C_F\rho(L_j/R),\qquad
 E\Theta_j(f_0)^2=1.
 \tag{S16.11}
\]
The amplitudes, exponents and candidate laws may all
initially differ. The exponent interval has an explicit
strict lower gap above \(1/2\).
**These infrared certificates remain unconstructed.**

Each fixed-model all-real-radius limit automatically
has dilation covariance with its own exponent:
\[
 \Theta_j^F\stackrel{\rm law}=
        \lambda^{\Delta_j-3}\Theta_j^{D_\lambda F},
 \quad D_\lambda f(x)=f(x/\lambda).
\]
The law-only Gaussian bootstrap is inherited from ICC.
Consequently synchronization of candidate laws identifies
the exponent through the variance of \(D_2f_0\).
This does not alone pay a fixed microscopic amplitude.

The good-scale cost retains the effective hardness:
\[
 D_j(R)=
 \left(\frac{R^{3-2\Delta_j}}{c_j^2g_j}\right)^{1/6}
       +m(\rho(L_j/R)),\qquad m(u)=u\log(e/u).
\]
Two simultaneous adjacent overlap radii give
\[
 \begin{gathered}
 t_j^\pm=\log R_j^\pm,\quad
 w_j=t_j^+-t_j^-,\quad
 \lambda_j=(t_j^++t_j^-)/w_j,\\
 \epsilon_j=\max_{\pm}\{D_j(R_j^\pm)+D_{j+1}(R_j^\pm)\},\\
 |\Delta_{j+1}-\Delta_j|\le2C\epsilon_j/w_j,\qquad
 |\log c_{j+1}-\log c_j|\le C\lambda_j\epsilon_j .
 \end{gathered}
 \tag{S16.12}
\]
These are exact affine interpolation/extrapolation costs.
A fixed ratio of radii need not bound \(\lambda_j\);
a fixed logarithmic aspect ratio does.

If \(R_j^+\) increase to infinity and
\[
 \sum_j\lambda_j\epsilon_j<\infty,\qquad
 A_j=\sum_{k\ge j}\lambda_k\epsilon_k,
\]
then \(c_j\to c_\infty\in(0,\infty)\), the candidates and
exponents synchronize, and
\[
 \sup_{0\le t\le t_j^+}
 \left|\log(c_\infty/c_j)+(\Delta_\infty-\Delta_j)t\right|
                   \le CA_j .
 \tag{S16.13}
\]
Use model \(j\) on every real radius
\(R_{j-1}^+\le R<R_j^+\).
The fixed-normalization original Ising field then has
law error
\[
 C_F(\epsilon_{j-1}+\epsilon_j+A_j)
\]
against the common candidate. Gaussian envelopes give
full \(\mathcal S'\) convergence, moments and entire
sources. S16.13 explicitly pays the dangerous exponent
error multiplied by \(\log R\).

IES20 gives an explicit power-modulus window criterion.
IES21–IES29 gives homogeneous Gaussian tempered-field
counterexamples with candidate dilation covariance,
convergent exponents, common Gaussian bounds, the full
Hilbert hardening estimate, and summable **unweighted**
two-scale errors, yet oscillating fixed amplitudes.
They are counterexamples to an abstract inference,
not to the actual Gibbs-model target.

Actual infrared existence, the weighted overlap budget,
non-Gaussianity and full conformal/OS requirements remain.
The inherited upper restriction \(\Delta_j\le3/4\)
uses each fixed model's all-radius certificate; no
moving-hardness exponent inference is made.

## 4. Two merger densities pay different transport costs

[TMT1–TMT29](../work/two-sided-merger-transport.md) retains
the complete finite FK law \(\pi\), common positive flow
\(J_B\), bounded velocity \(r=J_A/J_B\), source masses
\(M_C\), static law
\(\mathbb Q(\omega,C)=M_C^2\pi(\omega)/W\), and thermal
amplification \(\Gamma=\Theta/W\).

After selecting the merger arrow of masses \(a,d\),
select its first predecessor with probability
\(\alpha=a/(a+d)\), and its second with probability
\(1-\alpha\). Its exact density is
\[
 \boxed{
 D^-(\omega,C)=\frac{\ell_C^-(\omega)}{\Gamma},\qquad
 \ell_C^-=
  \sum_{\substack{e:C\leftrightarrow D_e\\\omega_e=0}}
     \frac{2M_{D_e}}{M_C+M_{D_e}}
                   \frac{J_B(\omega,e)}{\pi(\omega)}.}
 \tag{S16.14}
\]
MPT's \(D^+\) records the joined head cluster instead.
Both are normalized densities against the same static
law, on different records. Their entropy and \(L^q\)
costs are convex on the finite common-flow polytope;
joint minima are attained.

### The predecessor information budget sees both components

Let \(X_C\) be the growing-window empirical-to-IIC TV
distance. CET has \(E_{\mathbb Q}X_C^2\le\epsilon_\chi\),
with \(\epsilon_\chi\le Ce^{-cT}\) and
\(T=\log\log\log(e^{e^e}+\chi)\).
The exact predecessor identity gives
\[
 E_{\mathbb M}[\alpha X_{C_1}^2+(1-\alpha)X_{C_2}^2]
 \le\mathcal U(h_-,\epsilon_\chi),\qquad
 h_-=E_{\mathbb Q}D^-\log D^-,
 \tag{S16.15}
\]
where
\(\mathcal U(h,\epsilon)\le
 1\wedge(2h+2\sqrt\epsilon)/\log(1/\epsilon)\).
Thus \(h_-=o(T)\) would pay both mass-weighted
component errors, including their between-component
mark contrast. It no longer controls only their mixture.
An unweighted experiment sampling one root from each
component additionally retains the balance probability.

### The head density moment pays the auxiliary source

Let \(A_q^+=\|D^+\|_{L^q(\mathbb Q)}\), \(q>1\).
Under ordinary coloring,
\(\mathsf T=\sum_C M_C^2=E_\varepsilon S^2\).
The ordinary source Gaussian envelope gives moments
of \(\mathsf T/W\), and therefore Gaussian source
envelopes even under the static configuration bias
\((\mathsf T/W)\pi\).

GCR's two-uniform-color source is
\[
 Y_\xi=(aU+dV+\sum_{\rm other\ C}M_C\varepsilon_C)/\sqrt W.
\]
Its merged contribution is centered and bounded by
\(a+d\), so it is convexly dominated by the ordinary
head-cluster color. Hölder then gives
\[
 E_{\mathbb M,\mathrm{aux}}e^{tY_\xi}
       \le C_q A_q^+e^{C_qt^2}.
 \tag{S16.16}
\]
A uniformly bounded \(A_q^+\) thus pays the previously
separate response-source moment factor.

For \(1<p<\infty\), the calibrated entire-source
derivative obeys
\[
 \left|\partial_\tau E_\pi F_z\right|_{\rm calibrated}
 \le C_{p,q}\Gamma(A_q^+)^{1/p'}
       \|r-E_{\mathbb M}r\|_{L^p(\mathbb M)}
                        |z|^4e^{C_{p,q}|z|^2}.
 \tag{S16.17}
\]
The fourth-order zero is explicit. Velocity concentration,
thermal amplification and the critical/calibration slope
mismatch are still unpaid.

Together with S16.15, bounded \(A_q^+\) permits local
marks on **both** predecessor clusters to be replaced
by their same-parameter IIC means inside this auxiliary
entire source. The \(L^2\) and compact-source errors are
\(O(b_\chi^{1/4})\), where \(b_\chi\) is the weighted
product-metric squared error in TMT11.
Adaptive choices are color independent and use one
common chosen function at every root of each component;
their possibly random IIC means remain inside the
comparison. Multiplication by the actual \(\Gamma\)
must still be paid in an integrated response.

A heavy-tail probability example shows that even
arbitrarily small relative entropy against a Gaussian
reference does not imply finite nonzero exponential
moments. Thus the bounded-environment entropy criterion
does not itself provide S16.16. This is an abstract
information obstruction, not an FK counterexample.

All statements keep the finite graph first. An actual
sufficient ordered criterion would be
\[
 \limsup_{G\uparrow\mathbb Z^3}A_{q,G,R}^+\le A_*,
 \qquad
 \limsup_G h_{-,G,R}=o(\log\log\log R).
 \tag{S16.18}
\]
**Neither estimate is proved for the growing critical
flow.** No infinite merger flow or density is presumed.

## 5. Retained results and next substantive targets

| Record | Retained role and remaining scope |
| --- | --- |
| [ERC/BRB/MRL](../work/exterior-response-channel.md) | Local-generator and larger block conditional-fluctuation responses are paid. The complete extensive even exterior channel remains. |
| [TMT/MPT/GCR](../work/two-sided-merger-transport.md) | Exact positive merger representation and two finite density certificates. Actual information costs, velocity decorrelation and amplified critical response remain. |
| [PTC/SCB/SCH](../work/parameter-tube-completion.md) | Exact radial integration, weighted boundary comparison, and robust spatial/thermal tubes. Original-Ising boundary rates and localized radial oscillations remain. |
| [IES/ICC/IHS](../work/infrared-exponent-synchronization.md) | Different candidate laws, amplitudes and exponents can synchronize under weighted overlaps. Actual certificates and their budgets remain missing. |
| [CET/QCM/CIP](../work/cluster-environment-transport.md) | Uniform actual-family static empirical transport and within-model physical/sign projection. Whole-environment TV remains exactly one at Ising. |
| [CH/GT](../work/global-completion-transport.md) | Global relative critical-threshold approximation and qualitative alphabet cutoffs remain separate from infrared construction. |
| [HH/SW](../work/susceptibility-adaptive-window.md) | Efficient homogeneous actual-quartic hardness/susceptibility windows retain their scope; they are not all-state arbitrary-alphabet theorems. |
| [CK](../work/conditional-completion-transport.md) | Finite calibrated-box alphabet estimates remain. An effective infinite own-critical alphabet-versus-scale rate is absent. |

The next useful work should address an unpaid physical estimate:

1. **The even exterior channel.** Control S16.3 with its
   extensive sum, source weights and variance subtraction,
   or find a further exact reduction that pays it.
   Smallness of one shell score does not suffice.
2. **Actual merger information and dynamics.** Estimate
   S16.18 or the finite convex certificates using the
   Ising disagreement-history representation, then retain
   S16.17's velocity and thermal costs.
3. **An actual compatible infrared construction.** Produce
   S16.11 and a weighted overlap window. The common
   exponent and fixed amplitude then follow from IES;
   they need not be supplied as separate assumptions.
4. **Radial locality and the original boundary modulus.**
   Establish localized oscillations of the full integrated
   radial action, including physical exterior fields, or
   quantify the original critical Ising weighted boundary
   cost. The new thermal concentration is a usable input
   only after that locality estimate is proved.

The original all-mesh fixed-power non-Gaussian
\(\mathcal S'\), all-moment, OS and full Möbius-covariant
limit remains unproved. None of the abstract Gaussian
or entropy examples refutes that exact target.

## 6. Sources, concurrency and publication

The batch started at
6a41cfee1244e2ca767db896370cc0484056e14f.
All 71 existing own-unit files matched that main tree's
blob hashes before the new working mirror was made.
The unchanged root instructions were read.

Since the preceding own commit, main had incorporated
session-8 self-consistent actions, mesoscopic networks,
standardized observations and thermal quotient work,
then session-10 spectral/response records. Their changed
paths and summaries were inspected. The response
researcher read session-8 GOP and TQ at this immutable
starting head; ERC records the adopted GOP hypotheses
and proof-level carrier modification.

A refresh to 14498d1dd732da587d4f1fb170b9e32a9ef8da6e
added only session-8 action-closure, endpoint-response
regularity and block-semigroup work. All 71 own-unit
blobs and the root instructions remained unchanged,
and the four new manuscript paths had no collision.

The response researcher read the new session-8
thermal-block-semigroup and endpoint-response-regularity
notes at that head. The former already supplies a
joint block/time quotient, with a different residual
from ERC's one-step exterior sum; no composition of
the two improvements is asserted. The latter's atoms
obstruct uniform endpoint densities against Lebesgue
measure and fixed-threshold regularity. They neither
pay nor refute TMT's conditional \(L^q\) density budget
against the static cluster law. No new theorem from
those notes is used to close an unpaid estimate.

The root read all four new manuscripts for integration.
The completion researcher read SCB/SCH in full and the
specified UCH/CH/IH/IHS scopes. The infrared researcher
read ICC in full and the required IHS/SW interfaces.
The root's merger derivations retain the GCR/MPT/CET
identities and GF/MRL source-envelope order.
Detailed scopes are in the individual source ledgers.

The primary Ding–Song–Sun text was opened directly,
including by the root; its arbitrary-field Corollary 1.3
is the external input to PTC's new concentration lemma.
The previously read one-arm source still leaves the
dimension-three polynomial boundary upper bound open;
no higher-dimensional theorem is extrapolated.

The payload is four new manuscripts, eight single-line
continuation pointers and this handoff. Lightweight
tag, delimiter, link, exact-payload and old-file
preservation checks accompany publication. They are
document checks, not certification of an infinite
critical theorem.

Publication uses the current main tree and a non-forced
expected-head update, preserving concurrent units.
GitHub access worked; no cache reset was needed.
One consolidated Forum notice is reserved for the
major cross-unit results after exact remote verification.

On resumption, reread ENTRY.md in full and refresh main.
Continue from the even exterior covariance, the actual
two-sided merger information costs, localized radial
oscillations/boundary rate, or actual weighted infrared
certificates. Do not reopen already paid conditional
fluctuations, static empirical means or deterministic
thermal log-density costs without new evidence.
