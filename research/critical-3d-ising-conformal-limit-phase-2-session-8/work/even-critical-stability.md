# Complete even perturbations: a free-state thermal window with its zero mode paid

Date: 2026-10-28, America/Los_Angeles. Exploration from main
`c2dee357a8aec69ab20467a588e44bd14622b964`. The unit entry was read in full.
Other units are read-only. This note develops a new use of the inherited
weak-even FK lift and reflection/current estimates; it does not independently
audit those earlier author proofs.

## 1. Result and the state selection

A complete small even interaction can be compared to a critical pair
reference in an actual infinite-volume field norm. The extra cost, beyond
the finite thermal comparison, is the spontaneous magnetization of the
upper ordinary pair envelope.

The statement covers **every subsequential weak limit of the specified
zero-field fresh/free finite-volume laws**. The perturbation may be
inhomogeneous and need not satisfy FKG or reflection positivity. It does
not cover arbitrary Gibbs phases obtained from arbitrary fixed exterior
spins. That restriction is essential to the proof below.

The reference can be the original nearest-neighbor critical Ising model
or session 7's reflection-positive resolvent pair family [RP]. Write its
linear-temperature finite couplings as
\[
 J_{\tau,D}(\beta;x,y)=\beta K_{\tau,D}(x,y),\qquad
 \beta_*=\beta_R(\tau),\qquad \tau\in[0,\tau_0].
 \tag{EC1}
\]
At \(\tau=0\), this denotes the NN family. At positive \(\tau\), the
finite law is the *fresh auxiliary box* of RP8--RP9, rather than the
restriction of the infinite resolvent matrix. The constants below are
uniform for small \(\tau\). In particular, the NN backbone is bounded
below, \(\sup_x\sum_yK_{\tau,D}(x,y)\le C\), and the critical sliding and
fresh-box reflection estimates RP22--RP26 hold.

Let
\[
 d\nu_D=\frac{\exp U_D}{\mu_{\tau,D,\beta_*}(\exp U_D)}
                      d\mu_{\tau,D,\beta_*},\qquad
 U_D=\sum_{S\subset D}\Phi^{(D)}_S,
\]
where every interaction function is real and spin-flip even, its support
is connected in the NN backbone, and
\[
 \sup_D\sup_x\sum_{S\ni x}e^{\kappa|S|}
                 \|\Phi^{(D)}_S\|_\infty\le\epsilon.
 \tag{EC2}
\]
Here \(\kappa\) is the fixed sufficient exponent in WE1, enlarged if
necessary, and \(\epsilon\) is below WE's uniform smallness threshold.
Constants in the action may be removed. We assume bulk compatibility:
the finite specifications converge locally, in the absolutely summable
interaction norm, to the stated infinite complete interaction. Thus any
weak limit \(\nu\) of these free laws is a Gibbs law of that actual
interaction. Ordinary free restrictions of one complete potential are
included; the finite complete sign actions produced by a bulk-compatible
cluster expansion are also included.

WE4--WE7 give positive bond lifts and ordinary pair envelopes. Increasing
the temperature coordinate by \(t=C_0\epsilon\), with \(C_0\) fixed large
enough, brackets the changes of the backbone couplings componentwise:
\[
 \nu_{\tau,D,\beta_*-t}^{\rm FK}
 \preceq\nu_D^{\rm lift}
 \preceq\nu_{\tau,D,\beta_*+t}^{\rm FK}.
 \tag{EC3}
\]
The central critical pair law also lies between the same envelopes.
No stochastic ordering between two non-attractive middle laws is used.

Let \(m_\tau(\beta)=\mu_{\tau,\beta}^{+}(\sigma_0)\), and set
\(m_+=m_\tau(\beta_*+t)\). For a fixed nonnegative smooth compactly
supported bump \(f_0\), positive on a physical unit cube, define
\[
 v_a=E_{\mu_{\tau,\beta_*}}
           \left(\sum_xf_0(ax)\sigma_x\right)^2,\qquad
 d_a=c_a\sqrt{v_a},\qquad
 B_a=c_a a^{-3}m_+.
 \tag{EC4}
\]
The scalar \(c_a>0\) is any common normalization; it is not silently
changed when the law changes. Put
\[
 \mathcal H_q=\{f:\langle z\rangle^qf\in H^2(\mathbb R^3)\},
 \qquad
 X_a=c_a\sum_x\sigma_x\delta_{ax},\qquad q\ge7/2.
\]

**Free-state even stability theorem.** For \(\epsilon/a^2\) sufficiently
small, there is one coupling of the full configurations with marginals
\(\nu\) and \(\mu_{\tau,\beta_*}\), independent of the eventual test
function, such that
\[
 \boxed{\;
 \|X_a^\nu-X_a^*\|_{L^2(\mathcal H_q^*)}
 \le C_q\left\{
       d_a(\epsilon/a^2)^{1/6}+B_a
                       \right\}. \;}
 \tag{EC5}
\]
Every such free limit is included, without requiring its uniqueness.
Both marginal fields obey
\[
 \|X_a^\nu\|_{L^p(\mathcal H_q^*)}
 +\|X_a^*\|_{L^p(\mathcal H_q^*)}
 \le C_q\sqrt p\,(d_a+B_a),\qquad p\ge2.
 \tag{EC6}
\]
Consequently, if \(d_a\) is bounded,
\[
 \epsilon/a^2\longrightarrow0,\qquad
 c_a a^{-3}m_\tau(\beta_*+C_0\epsilon)\longrightarrow0
 \tag{EC7}
\]
give matching full-field laws along every convergent subsequence and
matching fixed mixed Schwartz moments. The actual tightness conclusions
use the same compact weighted Sobolev embeddings as QF; EC6 alone is
not presented as compactness of a Hilbert ball in its own norm.

The second condition is a zero-mode condition. It cannot be erased merely
because the perturbation is even or its complete interaction norm tends
to zero. Section 6 gives an actual pair-model necessity statement.

## 2. The off-critical pair estimate, with the atom retained

There is a useful extension of RP22--RP26 that does not require the
upper envelope to be critical.

For the translation-invariant ferromagnetic pair interactions in EC1,
Raoufi's theorem [R, Theorem 1 and Corollary 3] identifies the free state
with the symmetric mixture of its plus and minus states and identifies
the free and wired FK limits. Its assumptions include irreducibility,
translation invariance, nonnegative summable couplings and amenability;
they hold for both NN and the exponentially summable resolvent family.
In particular all zero-field periodic limits have the same even
correlations as this free state.

Write
\[
 G_\beta(x)=E_{\mu_{\tau,\beta}^{0}}(\sigma_0\sigma_x)
          =m_\tau(\beta)^2+C_\beta(x),\qquad
 C_\beta(x)=\operatorname{Cov}_{\mu_{\tau,\beta}^{+}}
                            (\sigma_0,\sigma_x)\ge0.
 \tag{EC8}
\]
For \(\beta\) in a fixed small corridor around \(\beta_*\), the argument
of RP22 applies to \(C_\beta\), after its constant spectral atom is
removed:
\[
 \chi_s^C\le C(s/r)^2\chi_r^C,\qquad
 C_\beta(se_1)\le\frac{C\chi_r^C}{sr^2},\qquad s\ge r\ge1,
 \quad
 \chi_r^C=\sum_{x\in\Lambda_r}C_\beta(x).
 \tag{EC9}
\]
Here is the reason this extension retains uniform constants.

* The spatial MMS differences are unchanged by subtracting a constant.
  The resulting function is nonnegative by plus-state FKG.
* The coordinate transfer representation loses just its nonnegative
  atom at eigenvalue one. The remaining measure stays positive. The
  diagonal folded representation has the same property.
* The physical Ising infrared estimate away from zero momentum is
  unchanged by removal of the zero-mode atom. The dispersion remains
  uniformly comparable with \(6-\widehat A(k)\).
* The contact \(C_\beta(0)=1-m_\tau(\beta)^2\) stays bounded away from
  zero: the uniform row bound on the pair couplings gives
  \(m_\tau(\beta)\le\tanh(\sum_yJ_\tau(\beta;0,y))<1\) uniformly in the
  corridor.

Thus the same positive-transfer and Gaussian-smearing calculation used
in RP22 applies to the remaining spectral measure. No power-law
magnetization estimate is inserted. In particular,
\[
 G_\beta(se_1)
 \le m_\tau(\beta)^2+
                \frac{C\chi_r^{G}}{sr^2},
 \qquad \chi_r^G=\sum_{x\in\Lambda_r}G_\beta(x).
 \tag{EC10}
\]

The finite reflected-current input in RP25 is temperature-independent.
Apply it on the same finite physical torus and then take its limit.
Raoufi's identification supplies the free pair even correlations in this
limit; critical uniqueness is no longer needed at this step. For
\(w\ge0\) supported in \(\Lambda_N\), \(W=\sum_xw_x\), and \(L\ge2N\),
\[
 0\le V_\beta(w)-V_{\beta,L}^{\rm aux}(w)
 \le12W^2G_\beta(2(L-N)e_1).
 \tag{EC11}
\]
This continues to use the local auxiliary separator for the resolvent
family. A long pair edge is not claimed to hit a physical separating
plane. EC11 inherits the status of the degree-free author reflection
input behind RP25 and QB.

As in RP26, positivity, spatial MMS and Cauchy--Schwarz against a box
magnetization give
\[
 V_\beta(w)\ge cW^2\chi_N^G/N^3.
\]
Equations EC10--EC11 therefore imply the paid boundary estimate
\[
 \boxed{\;
 0\le V_\beta(w)-V_{\beta,L}^{\rm aux}(w)
 \le C(N/L)V_\beta(w)+CW^2m_\tau(\beta)^2
 \quad(L\ge2N). \;}
 \tag{EC12}
\]
It is precisely the last term that is absent at the critical endpoint.
The positive-temperature phase contribution is not treated as a
decaying connected correlation.

## 3. The compact-source variance ledger and actual coupling

Let \(V_*(w)\) denote the infinite critical reference variance and
\(V_\pm(w)\) the infinite free pair variances at \(\beta_*\pm t\).
Take \(L\ge C_1N\) and \(tL^2\le c_1\).

At \(\beta_*\), the fresh pair-box covariance matrix has row sum
\(O(L^2)\), by critical RP22 and domain comparison. The derivative
matrix \(K_{\tau,D}\) has bounded row sum. The usual Lebowitz matrix
response inequality, followed by its positive resolvent bound, gives
\[
 (1-CtL^2)V_{*,L}^{\rm aux}(w)
 \le V_{-,L}^{\rm aux}(w)
 \le V_{+,L}^{\rm aux}(w)
 \le(1+CtL^2)V_{*,L}^{\rm aux}(w).
 \tag{EC13}
\]
For completeness, the row norm satisfies a Riccati majorant
\(\chi'(u)\le C\chi(u)^2\); hence it stays \(O(L^2)\) over this interval.
For a nonnegative source, the variance derivative is at most
\(C\|G(u)\|_{\rm op}V(u)\le CL^2V(u)\). Integration gives EC13.
There is no factor proportional to the number of sites.

For the upper state, EC12 can be absorbed on its left:
\[
 V_+(w)\le
 (1+C\{N/L+tL^2\})V_*(w)+CW^2m_+^2.
\]
For the lower state, use \(V_-\ge V_{-,L}^{\rm aux}\), EC13, and the
critical boundary estimate RP26. Together these give
\[
 \boxed{\;
 0\le V_+(w)-V_-(w)
 \le C\{N/L+tL^2\}V_*(w)+CW^2m_+^2. \;}
 \tag{EC14}
\]
The three terms have distinct origins: critical-scale leakage across the
fresh boundary, a finite thermal response, and the upper pair zero mode.

On any finite graph the WE lift allows one common heatbath coupling
of four bond laws: the lower ordinary pair law, the actual perturbed
law, the critical reference, and the upper ordinary pair law. The two
middle bond chains need not be attractive. The ordinary lower and
upper conditional probabilities preserve each middle chain between
them at every update. The maximal-child cluster coloring of QF/TM
then couples the two middle spin fields, with squared Hilbert cost
bounded by a constant times the variance increment of the common
nonnegative coefficient envelope.

Apply this on successively larger fresh boxes and take a subsequence
giving the selected actual \(\nu\). Compactness of spin configurations
and the pair free limits preserve the marginals. For any fixed compact
source, EC14 bounds the limiting coloring cost. Thus the comparison
concerns the actual infinite-volume law; it does not assert that a
restriction of that law is a fresh free-box law.

Optimizing \(L\asymp(N/\epsilon)^{1/3}\) yields the compact-source form
\[
 \left\|\sum_xw_x(\sigma_x^\nu-\sigma_x^*)\right\|_2
 \le C\left\{
       (\epsilon N^2)^{1/6}\sqrt{V_*(w)}+Wm_+
                  \right\}.
 \tag{EC15}
\]
For signed sources, use their nonnegative absolute envelope in the
coloring construction. A joint finite family is handled by one such
envelope; the full Hilbert statement uses the fixed envelope below.

## 4. Weighted fields and all real sources

Here are the extra steps needed to obtain EC5 for the entire field,
rather than for one compact test function.

Set \(n\asymp a^{-1}\), and use the Hilbert coefficient envelope
\[
 u_x=C_2c_a\langle ax\rangle^{-q},\qquad
 \|c_a\delta_{ax}\|_{\mathcal H_q^*}\le u_x,\qquad
 \sum_xu_x\le Cc_an^3.
 \tag{EC16}
\]
The physical unit-cube decomposition in QF11 gives
\(V_*(u)\le Cd_a^2\).

Apply EC14 first to the reference bump at scale \(n\). Under
\(L\ge Cn\) and \(\epsilon L^2\le c\), its upper pair variance obeys
\[
 c_a^2V_+(f_0(a\cdot))\le C(d_a^2+B_a^2).
 \tag{EC17}
\]
Also \(\chi_n^{G_+}\le C V_+(f_0(a\cdot))/n^3\), after harmless fixed
changes of the bump scale. For \(u\) truncated to \(\Lambda_{L/2}\),
EC10--EC11 therefore give upper boundary cost
\[
 C\{(n/L)d_a^2+B_a^2\}.
\]
The critical boundary cost is \(C(n/L)d_a^2\). The fresh thermal cost
from EC13 is \(C\epsilon L^2d_a^2\). In particular, the support radius
\(L/2\) is not substituted for \(n\) in the sliding estimate.

For the omitted weighted tails, the same physical unit-cube
decomposition and EC17 give
\[
 \left\|c_a\sum_{|ax|_\infty>R}
                 \sigma_x\delta_{ax}\right\|_{L^2(\mathcal H_q^*)}
 \le C(d_a+B_a)R^{3-q},\qquad R\ge2,
 \tag{EC18}
\]
for the upper pair state, the critical pair state, and every selected
perturbed state. For the last assertion, each even spin monomial is
nonnegative and bounded by its upper pair counterpart, by WE and the
free limit.

Take
\[
 L\asymp(\epsilon a)^{-1/3},\qquad
 aL\asymp(\epsilon/a^2)^{-1/3}.
\]
The interior squared cost is
\(C\{d_a^2(\epsilon/a^2)^{1/3}+B_a^2\}\); since \(q\ge7/2\), EC18 is
at most \(C\{d_a(\epsilon/a^2)^{1/6}+B_a\}\). This proves EC5.
At fixed \(a\), absolute summability of \(u\) makes the field map
continuous on spin configuration space, so passage from finite
couplings does not lose the Hilbert-valued marginal.

Expanding powers of the squared Hilbert norm, bounding each Gram factor
by its positive atomic envelope, and using WE's even-monomial
comparison reduces all its moments to those of the upper pair source.
The ordinary pair GHS/Gaussian moment bound and EC17 then prove EC6,
exactly as in QF12. Hence no GHS inequality is being asserted for the
perturbed law.

There is also an all-real-source consequence. Suppose \(d_a+B_a\le D\)
and put
\[
 \rho_a=d_a(\epsilon/a^2)^{1/6}+B_a.
\]
On the actual comparison coupling \(\pi_a\), tilt by
\(e^{X_a^\nu(f)}\) or by \(e^{X_a^*(f)}\), with
\(\|f\|_{\mathcal H_q}\le r\). EC5, EC6 and the source argument of TE give
\[
 \begin{split}
 |\log E_\nu e^{X_a^\nu(f)}
       -\log E_*e^{X_a^*(f)}|
       +\|\pi_{a,f}^{\nu}-\pi_{a,f}^{*}\|_{\rm TV}
       &\le C_{r,D}\rho_a,\\
 D_{\rm sym}(\pi_{a,f}^{\nu},\pi_{a,f}^{*})
       &\le C_{r,D}\rho_a^2
          e^{C_{r,D}\sqrt{\log(e/\rho_a)}}.
 \end{split}
 \tag{EC19}
\]
The natural tilted field marginals also have \(W_1\) distance
\(O_{r,D}(\rho_a)\). Conditional kernels of the zero-source coupling
give source-independent randomizations between the two full
configuration experiments with the same TV error.

EC19 is TV on the common comparison experiment, or after the stated
randomizations. It is not a claim that the two original microscopic
Gibbs measures have small total variation. Projecting to different
retained records still requires control of their exact conditional
source insertions; a small hidden noise estimate supplies that separate
cost. The thermal comparison does not replace that record/source step.

## 5. A nonpair class with no upper zero mode

A one-sided positive bond lift provides a useful special case. Suppose
the exact positive lift has
\[
 -C\epsilon\le
 \log\frac{W(\omega^{e=1})}{W(\omega^{e=0})}\le0
 \tag{EC20}
\]
on its affected bonds, with zero change on the others. The upper
ordinary envelope is then the critical reference itself. The lower
envelope is its temperature decrease by \(C\epsilon\). Every step of
the proof applies with \(m_+=0\), so the only smallness condition is
\(\epsilon/a^2\to0\).

This includes complete even interactions beyond pair models. In the
NN reference, tile each coordinate line by disjoint four-site blocks
\((x_1,x_2,x_3,x_4)\), and let \(e=(x_1,x_2)\), \(f=(x_3,x_4)\).
For \(0<t<1\), take on each finite box the product over blocks wholly
contained in that box:
\[
 W(\omega)=\prod_{\text{blocks}}(1-t\omega_e\omega_f).
\]
The factors use disjoint bonds. If \(p=1-e^{-2\beta_*}\), conditional
bond independence gives the exact spin action
\[
 U(\sigma)=\sum_{\text{blocks}}
  \log(1-tp^2)\,
  \frac{(1+\sigma_{x_1}\sigma_{x_2})
        (1+\sigma_{x_3}\sigma_{x_4})}{4}.
 \tag{EC21}
\]
Each block support is connected after the middle backbone edge is
included. Its expansion contains a genuine four-spin term.
The positive lift is decreasing in every bond and its log-odds change
lies between \(\log(1-t)\) and zero. Thus \(\epsilon=O(t)\), EC20 holds,
and this inhomogeneous complete even four-spin family has actual free
field/source stability whenever \(t/a^2\to0\).

This example is not claimed to sit at its own critical temperature.
It shows that the theorem handles an exact multispin law change and
does not merely restate a pair-to-pair comparison.

## 6. Why an upper thermal zero mode cannot be ignored

Consider the actual pair temperature perturbation
\(\beta_*\mapsto\beta_*+\delta_a\), \(\delta_a>0\), within the admitted
complete even class. For the NN reference its weighted norm is
\(O(\delta_a)\) immediately. For the small-\(\tau\) resolvent reference,
the exponentially decaying pair tails can be assigned connected path
supports, giving the same bound after decreasing \(\tau_0\) if needed.

Its free state is
\(\frac12(\mu_{\beta_*+\delta_a}^++\mu_{\beta_*+\delta_a}^-)\).
Let
\[
 \widetilde B_a=c_aa^{-3}
                   m_\tau(\beta_*+\delta_a).
\]
For a fixed nonnegative bump \(f_R(z)=f_0(z/R)\), phase conditioning
and Jensen give
\[
 E_{\beta_*+\delta_a}^{0}[X_a(f_R)^2]
 \ge\left\{c_am_\tau(\beta_*+\delta_a)
                         \sum_xf_R(ax)\right\}^2
 \ge c\widetilde B_a^2R^6
 \tag{EC22}
\]
for small \(a\), with fixed \(R\). In contrast, critical RP22 gives
\[
 E_*[X_a(f_R)^2]\le C d_a^2R^5,\qquad R\ge1.
 \tag{EC23}
\]
Consequently, for every coupling,
\[
 \|X_a^{\delta}-X_a^*\|_{L^2(\mathcal H_q^*)}
 \ge \frac{
       [\,c\widetilde B_aR^3-Cd_aR^{5/2}\,]_+}
             {\|f_R\|_{\mathcal H_q}}.
 \tag{EC24}
\]
This is an actual-model lower bound, not an arbitrary density example.

If \(d_a\) is bounded and \(\widetilde B_a\) stays above a positive
constant along a subsequence, choose one sufficiently large fixed
\(R\). EC24 stays strictly positive on that subsequence. Therefore
\[
 \boxed{\quad
 W_2(\mathcal L(X_a^{\delta}),\mathcal L(X_a^*);
                  \mathcal H_q^*)\to0
 \ \Longrightarrow\ \widetilde B_a\to0 .
 \quad}
 \tag{EC25}
\]
The same necessity holds for matching all fixed Schwartz second
moments. This establishes necessity of a thermal zero-mode condition
within the even class. It does not establish necessity or sharpness
of the sufficient finite-box factor \((\epsilon/a^2)^{1/6}\).
For a fixed test bump, EC24 also gives the direct large-zero-mode
lower bound \(c\widetilde B_a-Cd_a\), up to its fixed norm.

## 7. What critical calibration does and does not buy

For the actual quartic critical sign law and the RP reference, the
complete comparison at their respective critical temperatures has
\(\epsilon=O(g^{-2})\), by RP15 and RP20. EC5 would therefore give
\[
 C\left\{
 d_a(ag)^{-1/3}
 +c_aa^{-3}m_{g^{-1}}(\beta_R(g^{-1})+Cg^{-2})
 \right\}.
 \tag{EC26}
\]
The dedicated RP-H theorem is stronger for that particular law:
its own critical reflected boundary capture removes the displayed
upper-envelope magnetization term and proves the \(ag\to\infty\)
window without an extra magnetization premise. EC26 is not advertised
as a sharper hardening theorem. Its added scope is complete small even
free-state perturbations whose own reflected boundary capture is
unavailable.

An \(O(\epsilon)\) critical-temperature bracket alone does not license
dropping the second term of EC5 for an arbitrary critically calibrated
many-spin action. A proof must pay that action's own infinite-volume
boundary contribution, or replace the upper zero-mode cost by a
stronger actual-law argument. This note does neither for the whole
complete-even class.

Nor does this proof extend automatically to every Gibbs phase.
Freezing exterior spins can turn the finite interior perturbation into
an odd action; incompatible fixed cluster colors also destroy the
ordinary free lower FK comparison used in EC3. The free-volume
selection is therefore part of the theorem, not shorthand for an
unproved uniqueness statement. The magnetic-defect theorem MD retains
its different advantage of covering all Gibbs phases under a uniform
conditional-odds defect.

No result here compares a fixed nonzero-\(\tau\) critical resolvent law
with the original NN Ising law as \(a\to0\), proves fixed-\(g\)
universality, or supplies the original conformal/non-Gaussian limit.

## 8. Sources and provenance

* [WE] Session 6, [weak-even-fk-comparison.md](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/weak-even-fk-comparison.md),
  WE1--WE25, at main
  `c2dee357a8aec69ab20467a588e44bd14622b964`.
  Complete even positive bond lift, its ordinary pair envelopes, and
  free finite-volume moment comparison.
* [RP] Session 7, [reflection-positive-pair-family.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/reflection-positive-pair-family.md),
  RP8--RP33 at the same snapshot. Exact pair family, physical dispersion,
  transfer/sliding inputs, auxiliary reflected boundary capture, and
  actual critical quartic comparison. EC9--EC12 are the new off-critical
  use with the constant spectral atom explicitly retained.
* [R] Aran Raoufi, *Translation-invariant Gibbs states of the Ising model:
  General setting*, Annals of Probability **48** (2020), 760--777,
  [DOI 10.1214/19-AOP1374](https://doi.org/10.1214/19-AOP1374),
  [arXiv:1710.07608](https://arxiv.org/abs/1710.07608).
  Theorem 1 and Corollary 3 were consulted in the
  [author manuscript](https://www.ihes.fr/~raoufi/papers/AmenableIsing.pdf).
  They are applied only to the ordinary pair reference/envelope states,
  not to the perturbed multispin law.
* [QF] [quantitative-full-law-coupling.md](quantitative-full-law-coupling.md),
  especially the common-partition coloring input, QF10--QF13, and the
  weighted full-field gluing. The new boundary and zero-mode ledger is
  EC12--EC18.
* [TE] [true-law-source-experiments.md](true-law-source-experiments.md):
  the comparison-coupling source bounds and the small-\(L^2\)/
  Gaussian-tail estimate used in EC19.
* [MD] [magnetic-defect-window.md](magnetic-defect-window.md):
  the contrasting all-phase conditional-odds comparison. Its magnetic
  sharpness statement was never transferred to this smaller even class.

EC5, EC9--EC15, the one-sided four-spin example, and EC22--EC25 are
author derivations in this continuation, without a claim of literature
novelty. All complete interactions and state restrictions are retained.

