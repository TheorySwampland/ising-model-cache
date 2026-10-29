# Direction 8 status: nonlinear conditional comparison and the true retained-law gap

Updated: 2026-10-28 (America/Los_Angeles), third exploration batch.
The complete unit ENTRY.md and root guide were reread on resumption.
This batch started from main
b83eb6c751a756325e393432cc83e0efe33dc5e1.

Previous batches are committed at
[05897c0](https://github.com/ACACIA0047/ising-model-cache/commit/05897c0494ea356df13b8359859bce37649d4ac5)
and
[59bf22b](https://github.com/ACACIA0047/ising-model-cache/commit/59bf22b6ffe6094164139cc7beddfd8183d5ab34).
Their complete derivations remain in the nine earlier work notes.

## Current verdict

**The complete joint scaling-limit proposition remains open. Full-law
uniqueness and the strict transverse contraction O1 are not established.**

The third batch pays a gap left by the second: the changing conditional
kernel is now controlled along a finite nonlinear path containing the
complete hardening sign action. Its generated odd source observable is
controlled under the actual original critical law. For a law with the
original retained marginal and the new conditional kernel, this gives
source-experiment comparison and a full-field coupling, uniformly in
the physical observation scale.

The actual hardening law has its own retained marginal. The entire
unpaid comparison is displayed as a difference between those two true
retained laws. The new estimate does not replace that difference by a
conditional mixing bound.

A second construction gives subarea positional records sufficient for
the bounded smooth-source experiment. Its exact two-law transform is
nearly an isometry, and unrestricted critical scores retain almost all
their Fisher norm. A surface-fiber comparison pays source variation
under weak-tail changes, while an actual ferromagnetic example shows
that an untuned small-tail class is not a critical invariant class.

All new results are author derivations with explicit hypotheses. They
are exploratory, not independently reviewed or formally verified; no
literature-priority claim or numerical certificate is asserted.

| Third-batch note | New result | Essential boundary |
| --- | --- | --- |
| [Finite nonlinear conditional neighborhood](../work/compensated-thermal-score.md) | Complete small connected interactions give all-record hidden mixing, a small odd quasilocal mean change, and a source-square remainder; exact hardening enters the class | One original checkerboard elimination; the strong retained law is not in a proved iterative class |
| [Nonlinear full-field comparison](../work/nonlinear-fiber-comparison.md) | Actual-law control of the odd observable, two-way source-experiment reconstruction, and a fixed-space field coupling | The retained marginal is shared; the true hardening retained-law difference is left explicit |
| [Surface-fiber source transport](../work/surface-source-transport.md) | Finite weak-tail comparison gains within-block source variation, with exact moment neutrality; a small positive tail gives a concrete untuned phase obstruction | Same core and fibers for the comparison; thermal matching and true retained-law evolution remain |
| [Sparse positional observation](../work/observable-channel-flow.md) | A subarea capped record reconstructs the whole bounded source experiment; exact near-isometry and actual-model Fisher obstructions quantify the missing gain | Decoder depends on the original prior; no random-pinned mass, local-action closure, or critical exponent is proved |

## 1. A finite nonlinear neighborhood of the actual hardening kernel

The [conditional note](../work/compensated-thermal-score.md), CT4--CT25,
uses complete labelled even interactions on connected original-lattice
supports, with
\[
 \|\Phi\|_\kappa
 =\sup_x\sum_{S\ni x}e^{\kappa|S|}\|\Phi_S\|_\infty.
 \tag{S3.1}
\]
Consider
\(H_t=\beta_t T+t\sum_S\Phi_S\), \(0\le t\le1\), with
\(\beta_t=(1-t)\beta_0+t\beta_1\) bounded and
\(\|\Phi\|_\kappa\) sufficiently small. Retain one original
checkerboard parity R and hide I. All original nearest-neighbor
terms become one-site hidden fields. Only the small perturbation
contributes to the off-diagonal hidden influence matrix.

A symmetric exponentially weighted majorant has norm at most
\(C_\kappa\|\Phi\|_\kappa<1/2\). This controls all records and all
additional real linear source backgrounds throughout the path.
A maximal-coupling argument gives uniform hidden uniqueness and
exponential local-function mixing. The same comparison bounds
conditional Hessians and the summed third cumulant of any extensive
score with the declared connected interaction norm.

Let \(K_0,K_1\) be the endpoint hidden kernels and put
\[
 \epsilon=|\beta_1-\beta_0|+\|\Phi\|_\kappa,\qquad
 d_x(\eta)=K_{1,\eta}\sigma_x-K_{0,\eta}\sigma_x.
\]
The complete finite difference obeys
\[
 \begin{aligned}
 d_x(-\eta)&=-d_x(\eta),&
 \|d_x\|_\infty&\le C\epsilon,\\
 \operatorname{osc}_y d_x&\le
       C\epsilon e^{-\alpha|x-y|_1},&
 \Gamma_{1,h}-\Gamma_{0,h}
   &=\sum_{x\in I}h_xd_x+E_h,\qquad
     \|E_h\|_\infty\le C\epsilon\|h_I\|_2^2 .
 \end{aligned}
 \tag{S3.2}
\]
Here \(\Gamma_{j,h}=h_R\cdot\eta+\log K_{j,\eta}e^{h_I\cdot\sigma_I}\).
Sources may have arbitrary real signs. The constants do not grow
with the ambient volume or depend on the retained record.

The complete hardening sign action from session 7 has the form
\[
 H_g=\beta_gT+g^{-1}F_{\beta_g}+\mathcal R_g+\mathrm{constant},
 \qquad
 F_\beta=\frac1{16}\sum_x(H_x^2-3\sigma_xH_x),\quad
 H_x=\beta\sum_{y\sim x}\sigma_y,
 \tag{S3.3}
\]
with \(\|\mathcal R_g\|_\kappa=O(g^{-2})\) in its complete
connected-support representation. Assigning each leading local term
to its nearest-neighbor star gives perturbation norm \(O(g^{-1})\).
Thus S3.2 applies to the exact sign kernel, including the full
multispin remainder, with
\[
 \epsilon_g=|\beta_g-\beta_I|+g^{-1}.
 \tag{S3.4}
\]
At the actual critical soft endpoint, session 7's current
\(O(g^{-1})\) critical-shift estimate makes \(\epsilon_g=O(g^{-1})\).

This removes the finite-interpolation limitation of the preceding
checkerboard tangent calculation. It does not assume FKG for the
perturbed sign law and does not use the separate fixed-period hidden
mass premise HF13. Its hardening-action and critical-shift inputs
remain adopted exploratory repository results. Radial physical
soft-field matching is a separate session-7 step.

## 2. Paying the odd observable under the actual critical law

Let \(\mu_I=\nu_IK_0\) be the prescribed infinite critical Ising state.
Use the true endpoint kernel from §1 but keep the original retained
law:
\[
 \widehat\mu=\nu_IK_1.
 \tag{S3.5}
\]
The [nonlinear comparison note](../work/nonlinear-fiber-comparison.md)
applies the convex comparison already proved in session 7's
quartic-transfer note. For an odd function A whose half-oscillations
are bounded by positive coefficients c, association and spin flip
give \(E\varphi(A)\le E\varphi(\sum c_y\sigma_y)\) for every convex
\(\varphi\). This inherited method is credited, not claimed again.

Apply it to \(A_h=\sum h_xd_x\), use the exponential envelope in
S3.2, and average positive translates by convexity. The resulting
actual-law estimate is
\[
 E_{\nu_I}\varphi(A_h)
 \le E_{\mu_I}\varphi(C_\alpha\epsilon\,\sigma(|h|)).
 \tag{S3.6}
\]
There is no extensive \(\ell^1\) source cost. Only the original law
needs association and stationarity.

At the established pressure normalization
\(b_a=P^{-1}(a^3)\), \(b_a\le Ca^{9/4}\), the original pressure
and GHS bounds give a uniform Gaussian envelope on the fixed source
space
\[
 \mathcal H_0=\{f:\langle z\rangle^4f\in H^2(\mathbb R^3)\}.
\]
In particular, \(\|\sigma(|b_af(a\cdot)|)\|_p\le
C_p\|f\|_{\mathcal H_0}\). NF9--NF16 supply a weighted dyadic proof
so the source norm, rather than an unspecified Schwartz constant,
is explicit.

Combining this envelope with S3.2, conditional Jensen, and the exact
sourced retained densities gives, uniformly on
\(\|f\|_{\mathcal H_0}\le r\),
\[
 \begin{aligned}
 |\log\widehat\mu e^{\Phi_a(f)}
       -\log\mu_I e^{\Phi_a(f)}|&\le C_r\epsilon,\\
 D_{\mathrm{sym}}(\widehat\nu^{\,f},\nu_I^{\,f})
       &\le C_r\epsilon^2,\\
 D_{\mathrm{sym}}(\mu_I^f T_1,\widehat\mu^f)
 +D_{\mathrm{sym}}(\widehat\mu^f T_0,\mu_I^f)
       &\le C_r(\epsilon^2+b_a^2a^{-3}).
 \end{aligned}
 \tag{S3.7}
\]
Here \(T_j\) keeps R and resamples I from the zero-source kernel
\(K_j\); it is selected before f. Each conditional divergence is
averaged against the appropriate sourced marginal. These are
comparisons of entire source experiments, not only covariances.

A common-record coupling, with independent hidden samples given the
record, also obeys
\[
 \left\|\|\widehat\Phi_a-\Phi_{a,I}\|_{\mathcal H_1^*}\right\|_{L^p}
 \le C_p(\epsilon+b_a a^{-3/2}),\qquad
 \mathcal H_1=\{f:\langle z\rangle^8f\in H^6(\mathbb R^3)\}.
 \tag{S3.8}
\]
The explicit inclusion \(\mathcal H_1\hookrightarrow\mathcal H_0\)
is Hilbert--Schmidt. This gives a whole-distribution coupling in
one fixed space, and transfers all subsequential laws and fixed
mixed Schwartz moments when \(\epsilon(a)\to0\). It does not
identify a nonzero or unique limit.

For \(\widehat\mu_g=\nu_IK_g\), any \(g(a)\to\infty\) gives
source error \(O_r(g^{-1})\) and field error
\(O_p(g^{-1}+a^{3/4})\). **This is a conditional-sector theorem,
not homogeneous hardening universality.** The actual soft sign
state is \(\mu_g^{\mathrm{sign}}=\nu_gK_g\), so NF32 gives precisely
\[
 \boxed{
 \log\mu_g^{\mathrm{sign}}e^{\Phi_a(f)}
   -\log\mu_Ie^{\Phi_a(f)}
 =
 \bigl[\log\nu_g e^{\Gamma_{g,h}}
       -\log\nu_I e^{\Gamma_{g,h}}\bigr]+O_r(g^{-1}).
 }
 \tag{S3.9}
\]
No estimate of the bracket is supplied.

The same convex comparison improves the **actual-law averaged**
mesh cost for the prior odd density \(a_{F,x}\) in
[rescaled-source-flow.md](../work/rescaled-source-flow.md):
\[
 O_{L,R,f}\bigl(M[b_a^2a^{-3}+aL]\bigr)
 =O_{L,R,f}\bigl(M[a^{3/2}+aL]\bigr).
 \tag{S3.10}
\]
This replaces the earlier averaged use of the all-record
\(O(M Lb_a a^{-2})\) mesh bound. The improved rate is not uniform
over records; its actual source-tilted averaging is essential.
Constants still depend on the terminal period L.

## 3. Surface-fiber comparison and why weak-tail smallness is insufficient

The [surface-fiber note](../work/surface-source-transport.md)
adopts session 5's declared product-core fiber representation.
The core, collar, retained additive marks, and boundary prescription
are shared. Two sufficiently small complete weak tails
\(W^{(0)},W^{(1)}\) may differ.

Let b be the block side, \(|m_x|\le N\), let the retained record
include \(M_z=\sum_{x\in B_z}m_x\), and let
\(\delta=\|W^{(1)}-W^{(0)}\|_\alpha\).
With the stated fiber Dobrushin constant \(\theta<1\),
ST9--ST10 prove
\[
 \begin{aligned}
 |\Gamma_1(h;\eta)-\Gamma_0(h;\eta)|
   &\le \tfrac14 q^{\mathsf T}\overline D r,\\
 \sup_\eta|\Gamma_1-\Gamma_0|
   &\le \frac{b^3N\delta}{1-\theta}
              \sum_x|h_x-c_{\pi(x)}|.
 \end{aligned}
 \tag{S3.11}
\]
Here q measures the block oscillations of the complete difference
score, r those of the residual source, and \(c_z\) is any
block-constant approximation. The estimate holds at every record
and every common real block-local source background. No
ferromagnetism of constrained fibers or small global score
oscillation is needed. Spatial separation adds an exponential gain.

Retained exact moments force exact cancellation:
\[
 \sum_{x\in B_z}\operatorname{Cov}_{K_\eta^h}(F,m_x)=0.
 \tag{S3.12}
\]
The corresponding polynomial moment identities hold when those
marks are retained. Block-constant sources are therefore unchanged
by every conditional decoder on the same fibers. This identifies
a genuine source-gradient gain, without assigning a hypothetical
scaling dimension.

The terminal polynomial-moment interface gives the pointwise bound
\[
 |X_a(f)-Y_{a,L}^{(p)}(f)|
 \le C_{p,r}b_a a^{-3}(aL)^{p+1}\mathcal N_{p+1,r}(f),
 \qquad r>3.
 \tag{S3.13}
\]
It has no factor for the number of stages. Session 5 already allows
fixed lists of these additive marks; their alphabet cost and the
basic moment-retention idea are credited. This interface pays source
approximation only. It does not compare two different terminal
retained laws or their strong cores.

There is also an actual-model obstruction to an untuned
small-tail critical-stability claim. At the old critical inverse
temperature, add
\[
 t\sum_x\sigma_x\sigma_{x+2e_1},\qquad t>0.
 \tag{S3.14}
\]
The original nearest-neighbor core is unchanged and the tail norm
is \(2e^{2\alpha}t\), as small as desired. Aizenman--Grimmett's
strict monotonicity theorem, including previously zero couplings,
places this finite-range ferromagnet strictly in its ordered phase.
Bodineau's finite-range result identifies its translation-invariant
symmetric free state as the equal plus/minus mixture.

For every nonnegative nonzero smooth compactly supported f and every
normalization with \(b_a a^{-3}\to\infty\), its absolute field
therefore diverges in probability at fixed t. A diagonal choice
\(t_n\downarrow0,\ a_n\downarrow0\) still gives nontight fields.
The source note cites the exact primary theorems and proves the
spatial averaging and diagonal step.

This changes the model and does not refute the input target.
It shows why a contracting distant tail cannot replace thermal
matching and control of the true strong retained law. The
conditional comparison S3.11 is consistent: the changed phase is
carried by the retained-law term displayed exactly in ST20.

## 4. A subarea source experiment with an asymptotically identity transform

The [observation-channel note](../work/observable-channel-flow.md)
independently reveals each original spin with probability p and
keeps both its position and value. Its estimator is
\[
 Y_{a,p}(f)=\frac{b_a}{p}\sum_x\delta_x\sigma_x f(ax),
 \qquad
 q_a=(p^{-1}-1)b_a^2a^{-3}.
 \tag{S3.15}
\]
Conditional on the full input configuration, \(Y-X\) is centered
with deterministic variance
\((p^{-1}-1)b_a^2\sum_x f(ax)^2\). Bernstein bounds hold for every
input law. The posterior on a successful positional record is the
original Ising law with actual pins; its pair specification remains
ferromagnetic. No uniform mass for random hidden graphs is assumed.

Let \(K_0\) be the exact zero-source Bayes decoder, fixed before f,
and \(\nu_X\) the true sourced record marginal. OC10--OC11 prove
\[
 D(P_X\|\nu_XK_0)\le
 \frac{v_*}{2(1-m_*/3)},\qquad
 v_*=\sup_f(p^{-1}-1)b_a^2\sum_x f(ax)^2,\quad
 m_*=\sup_f\frac{b_a\|f\|_\infty}{p}.
 \tag{S3.16}
\]
The corresponding TV reconstruction error is \(O(\sqrt{v_*})\).
This bound needs no original source-moment envelope or posterior
mixing; it holds for arbitrary input laws with finite source
partition functions. The decoder still depends on that input law.

At pressure normalization, choose
\[
 p_a=a^{3/2-\varepsilon},\qquad 0<\varepsilon<1/2.
\]
Then \(q_a=O(a^\varepsilon)\) and \(b_a/p_a\to0\).
In a fixed bounded physical window with \(N_a=O(a^{-3})\) sites,
the full positional record has entropy
\[
 H(\mathcal R)\le N_a[h_2(p_a)+p_a\log2]
 =O(a^{-3/2-\varepsilon}\log(1/a))=o(a^{-2}).
 \tag{S3.17}
\]
Capping the number of reveals at \(\lceil2p_aN_a\rceil\)
gives an explicit finite alphabet with the same log-size order.
The exponentially rare failure adds an exponentially small TV error.
Thus positions and the rare failure have both been charged. A finite
total code for the whole infinite spatial domain is not claimed.

The uncapped whole-lattice field also satisfies
\(E\|Y_{a,p}-X_a\|_{\mathcal H_0^*}^2\le Cq_a\).
Source-experiment TV and the coupled field error are
\(O(a^{\varepsilon/2})\); mixed-moment transfer additionally uses
the original pressure moment envelope. The explicit candidate
pure-power schedule is recorded in OC15 without asserting existence
of its exponent.

The exact all-law source transform explains the limitation:
\[
 B_p(u)=\frac12\log
       \frac{1-p+pe^{u/p}}{1-p+pe^{-u/p}},\qquad
 B_p(u)-u=O((1-p)u^3/p^2).
\]
A common even contact term cancels between any two input laws, so
\[
 |d_{\mathrm{obs}}(\mu Q_p,\mu'Q_p)
             -d_{\mathrm{obs}}(\mu,\mu')|
 \le Cq_a\,b_a/p_a .
 \tag{S3.18}
\]
This is an additive near-isometry on the same physical source
family. It prevents a fixed contraction of a nonvanishing contrast
by this observation channel alone. No relative estimate below the
displayed error is asserted.

For actual block magnetizations,
\[
 \|E[M_R/\sqrt{\operatorname{Var}M_R}\mid\mathcal R]\|_2^2
 \ge [1+8(p^{-1}-1)/\chi_R]^{-1}.
 \tag{S3.19}
\]
Critical susceptibility divergence makes this tend to one for fixed
p, or whenever \((p^{-1}-1)/\chi_R\to0\). Qualitative critical mixing
also allows arbitrarily large finite spaces of separated even
magnetization-product scores, so arbitrary fixed-rank projections
cannot give a strict Fisher margin on unrestricted such scores.
These are not bounded-range local-action tangents; no comparison
between Fisher norm and the O1 observable norm is assumed.

At a finite nonzero noise budget \(q_a\to\kappa\), the reveal noise
has a conditionally uniform independent white-Gaussian cylinder
limit, with contact \(\frac12\kappa\int f^2\). This contact changes
each law but cancels in two-law contrasts. The reveal device,
earlier noise prototypes, and session 5's distinct magnetization-only
channel obstruction are explicitly credited.

## 5. Earlier results retained, with their original quantifiers

| Earlier note | Result still available | Boundary retained |
| --- | --- | --- |
| [Physical score transport](../work/physical-score-transport.md) | Exact extensive hardening tangent; full minus retained response bounded by \(C|h|^TG_0|h|\); higher conditional degrees by \(C\|h\|_2^2\) | The true retained response was never deleted; §1 now pays a finite first-parity interpolation |
| [Rescaled source flow](../work/rescaled-source-flow.md) | At fixed period L, an extensive even score generates an even retained action and an odd quasilocal source density, with paid physical mesh change | Adopts HF13 and its stated dependencies; growing-period and generated-action closure are not proved; §2 improves only the actual-law averaged mesh error |
| [Local information flow](../work/local-information-flow.md) | Replace interior kernels by products of their exact conditional means; two-way source reconstruction and a field coupling despite microscopic KL of order volume | Same true separator law; the conditional-mean field remains substantive |
| [Anchor noise threshold](../work/anchor-noise-threshold.md) | Under \(b_a^2a^{-3}\to0,\ aL\to0\), the coupled scalar-anchor discrepancy vanishes iff \(b_a^2a^{-3}L^3\to0\); centered cells give a positive variance defect at the boundary | A representation constraint, not a counterexample to the fixed-model target |
| [Record transport](../work/record-transport.md) | Uniform real-field derivative of \(H_m/m\) of order \(\log m/\sqrt m\); amplitude-independent changes on N record sites; local-bond and small-support bounds | Local changes, not an extensive thermal theorem |
| [Adaptive mode budget](../work/adaptive-mode-budget.md) | One reference projection under a full-law \(L^2\) likelihood budget; conditional kernels may change | The information budget is an explicit hypothesis |
| [Entropy mode transport](../work/entropy-mode-transport.md) | Common projection for a record-law entropy ball; optimal generic Bernoulli modulus | Conditional kernels at each record held fixed |
| [Infrared average coordinates](../work/infrared-average-coordinates.md) | Existing geometric chart credited; alternative Fourier proof; full-law entropy-ball stability and weak-source compression | Original critical free law; averaged response with outer normalization m |
| [Observable quotient](../work/observable-quotient.md) | Exact source-preserving isometry, changing-kernel term, quotient compatibility, and unrestricted finite-rank obstruction | Genuine rescaling and a justified physical class remain separate requirements |

The explicit retained hardening score still contains
\[
 K F=-\frac{3\beta}{8}\partial_\beta V_R
                 +\frac{\beta^2}{16}Q_R
\]
with the full \(Q_R\) in PS23. Displaying a thermal component does
not make the remaining local even score thermally orthogonal.
The new finite-kernel theorem does not supply that calibration.

The source-preserving identity
\(d_X(\nu K,\nu'K)=d_\Gamma(\nu,\nu')\) remains decisive.
Boundary-source projections \(P_{m,\ell},P_k\) and critical
density-tangent projections \(\Pi_k\) are different objects.
No new construction identifies them.

## 6. The next actual-model gate

1. **Estimate the true retained difference in S3.9.** The complete
   changing-kernel sector is paid at the first original parity.
   A useful next theorem must compare \(\nu_g\) and \(\nu_I\)
   under the common exact sources, along correctly calibrated
   critical trajectories. The known order of the critical shift
   is not a computation of the retained thermal coefficient.

2. **Follow the strong action and odd observable through a second
   actual rescaled step.** The first hidden parity has a small
   influence matrix because the original nearest-neighbor graph
   is bipartite. The generated strong multispin retained action
   does not automatically share that property. Identify a closed
   complete interaction/source class and pay its actual constants.

3. **Restrict and justify the physical tangent class for O1.**
   Construct the critical projections, nonlinear remainders,
   invariant neighborhood, and entry of the original trajectory.
   Unrestricted visible or Fisher tangent spaces cannot acquire
   the required gain from finite-rank removal alone.

4. **Use source sufficiency as an interface, not a law comparison.**
   The sparse reveal record, surface moments, and conditional-mean
   field all retain the original long-distance prior. A theorem
   for their true rescaled laws is still required. Exact Bayes
   reconstruction does not compute or contract that prior.

5. **Keep thermal matching explicit.** The positive-tail example
   already rules out replacing critical calibration by smallness
   or contraction of the distant remainder. A correctly tuned
   critical class must control its generated strong core.

These are remaining research tasks, not assumed axioms. There is
no declared strict \(\rho<1\), no proved attraction theorem, and no
full-law Cauchy argument.

## 7. Full target ledger

| Required part of input/problem.md | Current status |
| --- | --- |
| A fixed \(\Delta_\sigma\in(1/2,1)\) and fixed nonzero pure-power amplitude | No existence or amplitude theorem |
| Full real-mesh convergence in \(\mathcal S'\), without extraction | No retained-law uniqueness or Cauchy mechanism |
| All mixed Schwartz moments at that normalization | Transfer estimates for declared comparisons; no target convergence |
| Non-Gaussian limiting law | No new positive macroscopic fourth-defect lower bound |
| Full scalar OS axioms including clustering | No completion of the joint requirements |
| Smooth separated-point correlations and exact normalized two-point power | Not identified |
| Full Möbius covariance including special conformal maps | No conformal lifting theorem |

The conditional comparison, sparse source experiment, and untuned
phase example neither prove nor refute the stated fixed-model joint
proposition.

## 8. Provenance, synchronization, and resumption

The third-batch research snapshot is
b83eb6c751a756325e393432cc83e0efe33dc5e1.
Publication uses the latest nonconflicting main tree and preserves
concurrent work in other units. GitHub access worked normally; no
cache reset was needed. Only the four new work notes, this status,
and this unit's README are changed.

Primary external inputs are cited at their exact use in the notes.
For the new work these include Rebeschini--van Handel's Dobrushin
comparison framework, Aizenman--Grimmett's strict finite-range
critical monotonicity including zero couplings, Bodineau's
finite-range translation-invariant-state theorem, and
Aizenman--Duminil-Copin--Sidoravicius for critical continuity and
mixing. The finite conditional comparison arguments and source
channel bounds are written out rather than delegated to unnamed
general principles.

Adopted repository dependencies keep their original hypotheses and
exploratory status:

- Session 7: the complete connected-support sign action, the current
  \(O(g^{-1})\) critical shift, and the existing convex comparison.
  Its newer true-law comparison bands and unknown rate are separate
  from the same-retained-law theorem S3.8--S3.9.
- Session 5: the exact constrained product-core representation and
  declared small weak-tail Dobrushin ball. No closure of two different
  strong cores is imported.
- Session 2: original pressure-source envelopes, source conventions,
  previous moment/noise interfaces, and the HF13 input used only
  by the earlier fixed-period source-density theorem.
- Session 1: independent reveals and overlap-channel methods are prior
  work; the new one-replica physical source experiment is distinguished.
- Session 9's conditional-innovation method and session 6's existing
  inverse-pressure/mesh interfaces remain credited in the earlier notes.

On resumption, reread ENTRY.md in full and this status. Then read
CT17--CT29, NF21--NF35, ST9--ST20/ST30--ST35, and OC10--OC24.
The central remaining formula is NF32/S3.9. Continue with a genuine
retained-law estimate or a second rescaled strong-law transformation.
Do not repeat the completed trace bounds, source-jet composition,
generic entropy sharpness examples, conditional noise calculations,
or a catalogue of alternate observation channels without a new reason.
