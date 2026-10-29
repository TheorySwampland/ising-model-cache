# Direction 8 status: physical score transport and the remaining retained-law dynamics

Updated: 2026-10-28 (America/Los_Angeles), second exploration batch.
The complete root ENTRY.md was reread on resumption.
This continuation started from main
b5775d1ec486153a2fba37a7ec23cbb7b6e922b5.
The first batch is committed at
[05897c0494ea356df13b8359859bce37649d4ac5](https://github.com/ACACIA0047/ising-model-cache/commit/05897c0494ea356df13b8359859bce37649d4ac5).

## Current verdict

**The complete joint scaling-limit proposition remains open. Full-law
uniqueness and the strict transverse contraction O1 are not established.**

The new batch moves from generic density perturbations to actual
extensive physical scores. It pays their changing conditional-source
term at one exact decimation, including a genuine physical mesh change.
It also constructs two different zero-source models with equivalent
smooth-source experiments despite extensive microscopic relative
entropy, and proves a necessary sampling window for scalar anchors.

The retained critical law and its nonlinear conditional-mean field
remain substantive, unsuppressed objects. None of the new estimates
declares those objects fixed critical coordinates or deletes their
response.

All new claims below have written derivations in the linked notes.
They are exploratory proofs, not independently reviewed or formally
verified results, and no literature-novelty claim is made. No numerical
certificate is used as a substitute for a scale-uniform theorem.

| Second-batch result | What is now controlled | What remains |
| --- | --- | --- |
| [Physical hardening tangent](../work/physical-score-transport.md) | Explicit retained score and a source-local bound for the changing kernel of an extensive physical score | The retained even score, including its actual thermal calibration |
| [Fixed-period source/density transformation](../work/rescaled-source-flow.md) | A bounded quasilocal odd source density plus a summable source-square and mesh-change error | Its magnetic identification, critical projections, and period-uniform dynamics |
| [Different microscopic laws](../work/local-information-flow.md) | Two-way source-independent experiment reconstruction and a coupled field bound despite microscopic KL of order volume | The common exact separator/conditional-mean law |
| [Sharp anchor window](../work/anchor-noise-threshold.md) | Necessary and sufficient coupled source window, positive marginal variance defect at its boundary, and conditional Gaussian noise | Convergence of the faithfully represented retained law |

## 1. A physical extensive score after exact checkerboard elimination

The first-order hardening action from session 7 supplies the actual
local score
\[
 F=\frac1{16}\sum_x(H_x^2-3\sigma_xH_x),
 \qquad H_x=\beta\sum_{y\sim x}\sigma_y.
 \tag{S2.1}
\]
It is extensive; replacing it by its global oscillation would introduce
an unnecessary ambient-volume cost.

Retain one checkerboard parity R and integrate the independent parity I.
Write \(K_\eta\) for the exact product conditional law,
\(m_x=\tanh H_x\), \(\xi_x=\sigma_x-m_x\), and
\(\Gamma_h=\log K_\eta(e^{h\cdot\sigma})\). The
[physical-score note](../work/physical-score-transport.md), PS16--PS19,
calculates the complete retained score \(KF\) and the exact expansion
\[
 F-KF=\sum_{x\in I}A_x(\eta)\xi_x
       +\sum_{\{x,z\}\subset I}B_{xz}\xi_x\xi_z,
 \tag{S2.2}
\]
\[
 A_x=\frac1{16}\left[-6H_x+
     2\beta^2\sum_{y\sim x}\sum_{\substack{z\sim y\\z\ne x}}m_z\right],
 \qquad
 B_{xz}=\frac{\beta^2}{8}|N(x)\cap N(z)|.
\]
The coefficients A are odd local functions of the retained record.

For any density perturbation, the conditional kernel changes as well as
the retained law. Here that derivative is explicit at every real source:
\[
 \dot\Gamma_{F,h}=K_hF-KF
 =\sum_xA_xd_x+\sum_{\{x,z\}}B_{xz}d_xd_z,
 \qquad d_x=\tanh(H_x+h_x)-m_x.
 \tag{S2.3}
\]
The exact full response remains
\[
 \mathcal L_{\mu,F}(h)
 =\mathcal L^\Gamma_{\nu,KF}(h)
       +\nu_h^\Gamma(\dot\Gamma_{F,h}).
 \tag{S2.4}
\]

The new degree-one estimate uses an odd local coefficient q:
\[
 E_h[q_x(\sigma_x-\tanh H_x)]
 =E_h[q_x\{\tanh(H_x+h_x)-\tanh H_x\}].
\]
It is exactly zero when \(h_x=0\). A monotone pin coupling and the
entrywise DSS comparison imply a local-function covariance bound.
Oddness then pays the remaining expectation by \(G_0|h|\).
Together with the quadratic innovation term this gives
\[
 \boxed{
 \left|\mathcal L_{\mu,F}(h)
       -\mathcal L^\Gamma_{\nu,KF}(h)\right|
 \le C_\beta |h|^TG_0|h|.
 }
 \tag{S2.5}
\]
The source may have arbitrary signs. The constant is independent of the
surrounding free box; the right side depends on the actual source.
Conditional degree at least two has the stronger
\(C\|h\|_2^2\) bound. PS24--PS26 extend the mechanism to a declared
fixed-range even Walsh interaction class.

There is an exact algebraic thermal component:
\[
 KF=-\frac{3\beta}{8}\,\partial_\beta V_R
                +\frac{\beta^2}{16}Q_R,
 \tag{S2.6}
\]
where \(V_R=\sum_{x\in I}\log(2\cosh H_x)\) and the additional local
even \(Q_R\) is displayed completely in PS23. This does not make
\(Q_R\) thermally orthogonal or irrelevant.

**Scope.** S2.5 is a tangent estimate at the original pair law. The
two responses on its left may separately grow with volume. It does
not establish their infinite-volume coupling derivatives or justify
integrating through the complete multispin hardening perturbation.
For \(h_x=ca^{3-\Delta}f(ax)\), the available original infrared
envelope gives only \(C_fa^{1-2\Delta}\); only the higher conditional
degrees have an automatically vanishing \(C_fa^{3-2\Delta}\) cost.
The unresolved response has been located in an explicit retained score.

The checkerboard innovation method itself was already used in session
9's quadratic-anisotropy work and in earlier session-2 noise notes.
Those inputs are credited. The new increment is the odd local
coefficient estimate and the complete hardening tangent.

## 2. A paid source-and-density tangent with a genuine mesh change

The [rescaled-source note](../work/rescaled-source-flow.md) adopts the
fixed-period hidden-mass statement HF13 from session 2, including its
stated local-current-surgery and periodic-sharpness dependencies.
The constants \(\chi_L,\xi_L\) are finite at each fixed period L,
but are not bounded uniformly as L grows.

Let \(F=\sum_u f_u\), with at most one density per original site,
support radius at most R, and \(\|f_u\|_\infty\le M\). The score may
be a signed even multispin function; the reference conditional law
remains the original hidden pair Ising law. The new connected bound is
\[
 \sup_x\sum_y|\kappa_K(F,\sigma_x,\sigma_y)|
 \le C_{L,R}M.
 \tag{S2.7}
\]
Its proof sums a three-point diameter-decay estimate derived from
actual pin influence. There is no factor equal to the number of
local densities. It holds uniformly over finite hidden volumes,
retained records, and real source backgrounds.

Consequently the changing source kernel has the form
\[
 \boxed{
 \dot\Gamma_F(w;\eta)
 =\sum_xw_xa_{F,x}(\eta)+\mathcal E_F(w;\eta),\quad
 a_{F,x}=\operatorname{Cov}_{K_\eta}(F,\sigma_x),\quad
 |\mathcal E_F|\le\tfrac12 C_{L,R}M\|w\|_2^2.
 }
 \tag{S2.8}
\]
The coefficients a are uniformly bounded exponentially quasilocal
functions of the retained record. At zero field, an even F produces
an odd a and an even retained action score \(KF\).

For \(w_x=b(a)f(ax)\), group a into the actual L-cells and define
\[
 \bar a_{F,z}=L^{-3}\sum_{x\in B_z\cap\Omega_L}a_{F,x},\qquad
 C_{F,a,L}(f)=L^3b(a)\sum_zf(aLz)\bar a_{F,z}.
 \tag{S2.9}
\]
This explicitly changes the physical mesh from a to La. The coarse
observable is the quasilocal density \(\bar a\), not an assumed
scalar multiple of the anchor spin. For a bounded weighted
\(C^1\) source ball and \(aL\le1\), RS18 proves
\[
 \sup_\eta|\dot\Gamma_F-C_{F,a,L}(f)|
 \le C M\{C_{L,R}b(a)^2a^{-3}
                  +A_{L,R}L b(a)a^{-2}\}.
 \tag{S2.10}
\]
At pressure normalization, \(b(a)\le Ca^{9/4}\), the paid error is
\[
 O_{L,R,f}\bigl(M[a^{3/2}+L a^{1/4}]\bigr).
\]
At a candidate \(b(a)=ca^{3-\Delta}\), \(\Delta<1\), it is
\[
 O_{L,R,f,c}\bigl(M[a^{3-2\Delta}+L a^{1-\Delta}]\bigr).
\]
Both are summable along geometric meshes for **fixed L**. This does
not mean the constants can be reused through unbounded accumulated
periods.

RS21 inserts S2.10 into the exact full response and keeps both
\[
 \mathcal L^\Gamma_{\nu,KF}(w)
 \quad\hbox{and}\quad
 \nu^{\Gamma_w}(C_{F,a,L}(f)).
 \tag{S2.11}
\]
These are the two unsuppressed output objects: an even action
response and an odd observable response. Neither has been shown to
contract or to lie in a finite-dimensional critical space.

RS22 integrates the identity along genuine pair-Ising paths whose
hidden couplings remain in \([0,\beta_c]\). The path need not remain
critical. Arbitrary multispin perturbations are covered only at the
original-law tangent, because the hidden-mass premise has not been
proved along their finite interpolation.

## 3. Full laws can be macroscopically equivalent at extensive microscopic KL

The [local-information note](../work/local-information-flow.md)
constructs a concrete nonlinear class of different zero-source laws.

For the ordinary separator of period m, let \(\eta\) be its actual
marginal and \(K_z^s\) the true conditional law in an interior cube.
Replace each \(K_z^s\) by the product of its exact one-spin marginals:
\[
 Q_z^s=\bigotimes_{x\in I_z}
   \operatorname{Bernoulli}_{\{-1,1\}}
       (K_z^s(\sigma_x=1)),\qquad
 \widetilde\mu_m=\eta(ds)\prod_zQ_z^s.
 \tag{S2.12}
\]
The separator law and every conditional linear mean are unchanged.
The interior joint laws and pair correlations are changed.

For an absolutely summable signed source u, the inherited all-record
fiber estimates and product Hoeffding bounds give
\[
 D_P(u)\le Cm^2\sum u_x^2,\qquad D_Q(u)\le\sum u_x^2,
\]
and
\[
 -D_Q/2\le
 \log\mu(e^{X_u})-\log\widetilde\mu_m(e^{X_u})
 \le D_P/2.
 \tag{S2.13}
\]
This compares different zero-source full laws, not just two source
representations under one law.

There are source-independent channels in both directions: keep the
separator and resample interiors from either K or Q. For the sourced
experiments their symmetric-KL errors are at most
\[
 D_Q+\frac{(D_P+D_Q)^2}{16},
 \qquad
 D_P+\frac{(D_P+D_Q)^2}{16},
 \tag{S2.14}
\]
respectively. The sourced separator marginals alone have symmetric
KL at most \((D_P+D_Q)^2/16\). Every conditional divergence is
averaged against its correct sourced marginal.

For a finite family containing V replaced interior spins, both
microscopic zero-source divergences are nevertheless at least
\(c_\beta V\). The exact conditional identity is
\[
 D(K_z^s\|Q_z^s)+D(Q_z^s\|K_z^s)
 =\beta_c\sum_{\{x,y\}\subset I_z,\ x\sim y}
       \operatorname{Cov}_{K_z^s}(\sigma_x,\sigma_y).
 \tag{S2.15}
\]
Uniform finite energy gives a strictly positive covariance floor
on every internal edge, even after other spins are pinned.
Disjoint matchings and the entropy chain rule give the lower
bound in each direction. The symmetric divergence is also at
most \(3\beta_c V\). The all-cell infinite-volume laws have infinite
relative entropy in both directions.

A common separator coupling additionally gives, in a fixed
weighted negative Sobolev norm,
\[
 \left\|\|\Phi_a^\sigma-\Phi_a^\tau\|_{\mathcal H^*}\right\|_{L^p}
 \le C_p\sqrt{v_{a,m}},\qquad
 v_{a,m}=b_a^2a^{-3}m^2,\qquad
 \|f\|_{\mathcal H}=\|\langle x\rangle^4f\|_{H^2}.
 \tag{S2.16}
\]
Thus tightness and subsequential laws transfer whenever \(v_{a,m}\to0\);
mixed moments transfer with the original moment envelope. At pressure
normalization, any \(m\asymp a^{-\gamma}\), \(0<\gamma<3/4\), works.
At \(m\asymp a^{-1/2}\), the log-source error is \(O(a^{1/2})\) and
the coupled field error is \(O(a^{1/4})\).

**Interpretation.** Small global microscopic KL is not a necessary
condition for a useful actual-model observable comparison. The
source-local conditional budgets can be small while that KL is
extensive. The common exact conditional-mean field still contains
the critical problem:
\[
 b_a\left[
 \sum_{x\in\Sigma_m}f(ax)S_x+
 \sum_{x\notin\Sigma_m}f(ax)E[\sigma_x\mid S]\right].
 \tag{S2.17}
\]
The two laws use the same retained marginal. This result does not
compare different such marginals or prove O1.

## 4. The scalar-anchor source window is necessary, with a real variance defect

Session 2 already proves that the exact cell-integrated anchor
source has discrepancy proxy \(CL^3\sum_xw_x^2\). The
[anchor-noise note](../work/anchor-noise-threshold.md) proves that
this factor is not merely an upper-bound artifact.

For odd L, use cells centered on the anchor \(Lz\), and put
\[
 X_a(f)=b_a\sum_xf(ax)\sigma_x,\qquad
 Y_{a,L}(f)=b_a\sum_z
       \left[\sum_{x\in B_z}f(ax)\right]\sigma_{Lz},\qquad
 \delta_a=b_a^2a^{-3}L^3.
 \tag{S2.18}
\]
Assume \(b_a^2a^{-3}\to0\) and \(aL\to0\). For every nonzero real
Schwartz f,
\[
 \boxed{
 Y_{a,L}(f)-X_a(f)\to0\text{ in probability}
 \quad\Longleftrightarrow\quad\delta_a\to0.
 }
 \tag{S2.19}
\]
The affirmative case gives convergence in every fixed \(L^p\).
The sufficient half is inherited from the existing source flow.
For necessity, condition on all nonanchor spins. Anchors are
independent with variance at least
\(\operatorname{sech}^2(6\beta_c)>0\). Their characteristic-function
product rules out a vanishing discrepancy at any nonvanishing budget,
without requiring uniform integrability or a mixing rate.

A further centered-cell cancellation uses the genuine zero-field
signed infrared bound:
\[
 |\operatorname{Cov}(X_a,Y_{a,L}-X_a)|\le C_f\delta_a/L.
 \tag{S2.20}
\]
Together with the exact conditional noise variance, it proves,
as \(L\to\infty\), \(aL\to0\),
\[
 \liminf
 \frac{\operatorname{Var}Y_{a,L}(f)-\operatorname{Var}X_a(f)}
      {\delta_a}
 \ge\bar v\int f^2>0,\quad
 \bar v=E_\mu\operatorname{sech}^2
          \left(\beta_c\sum_{y\sim0}\sigma_y\right).
 \tag{S2.21}
\]
Hence at \(\delta_a\to\kappa\in(0,\infty)\), these two pressure-source
marginals cannot have the same limit along a common subsequence:
their uniform exponential moments would force matching variances.

The conditional centered anchor noise, divided by \(\sqrt{\delta_a}\),
has white-Gaussian cylinder limits of covariance \(\bar v\int fg\),
independent of bounded observables of the complementary spins.
The increasing-spacing variance self-averages by even-local mixing
of the original free state. This extends the preexisting session-2
checkerboard noise argument; that prototype is credited. The
conditional predictor is not identified with the original limiting
field and is not a scalar coordinate available from the anchors alone.

At pressure normalization the sharp source criterion is
\[
 L^3\,\frac{b_a^2}{P(b_a)}\to0,\qquad P(b_a)=a^3.
 \tag{S2.22}
\]
The existing explicit \(L=o(a^{-1/2})\) condition is still sufficient,
not asserted to be the optimal power without knowing b.
At a candidate \(b_a=ca^{3-\Delta}\), the exact criterion reads
\(L=o(a^{-1+2\Delta/3})\). No exponent is constructed.

This sampling obstruction is not a counterexample to the original
scaling-limit proposition. It tells a future RG proof how much
source information its chosen scalar representation may discard.

## 5. First-batch results retained as inputs

The complete first-batch status is available at commit 05897c0;
its five proof notes remain unchanged.

| Note | Retained result and scope |
| --- | --- |
| [Record transport](../work/record-transport.md) | Uniform real-field derivative of \(H_m/m\) of order \(\log m/\sqrt m\); amplitude-independent cost for changes at N record sites; local bond and arbitrary small-support weight bounds. These are local changes, not global thermal closure. |
| [Adaptive mode budget](../work/adaptive-mode-budget.md) | One reference response projection works under a full-law \(L^2\) likelihood budget, allowing both records and conditional kernels to change; nonlinear conditional weak-source compression. |
| [Entropy mode transport](../work/entropy-mode-transport.md) | One projection for an entire record-law entropy ball with fixed conditional kernels; explicit optimal Bernoulli modulus under those generic hypotheses. |
| [Infrared average coordinates](../work/infrared-average-coordinates.md) | The existing session-2 geometric chart, an alternative Fourier proof, full-law entropy-ball stability using its small Gaussian proxy, and global weak-source compression. |
| [Observable quotient](../work/observable-quotient.md) | Exact source-preserving isometry, the required changing-kernel term, quotient compatibility, and a finite-rank obstruction to strict contraction on unrestricted visible scores. |

The geometric patch construction, total-covariance implication,
multiresolution charts, and bounded-source-tilt extensions were
already in session 2 at the first snapshot. They were independently
rederived before the newer manuscript was read and are explicitly
credited as prior work. Their construction is not claimed as a
direction-8 contribution.

The first batch's key obstruction remains:
\[
 d_X(\nu K,\nu'K)=d_\Gamma(\nu,\nu').
 \tag{S2.23}
\]
Exact source preservation alone does not contract two retained laws.
Removing finite-rank critical directions cannot fix this on an
unrestricted visible tangent space of greater dimension than the
combined projection ranks. A genuine rescaling and a justified
closed physical class are still necessary.

Boundary-source projections \(P_{m,\ell},P_k\) and density-tangent
critical projections \(\Pi_k\) are different objects. None of the
second-batch constructions identifies them.

## 6. The next actual-model gate

The handoff is now more concrete than an unspecified fixed-point
stability problem.

1. **Control the explicit retained hardening score.** Start with
   \(Q_R\) in PS23 and its exact source response after the thermal
   component in S2.6 is displayed. Construct an actual thermal
   calibration; do not assume the remaining local even score is
   irrelevant merely because it is not the displayed thermal term.
2. **Transport the pair of output objects.** RS21 produces an even
   quasilocal action density and an odd quasilocal observable
   density. Determine their behavior under a second true rescaled
   step. Their parity and locality are proved, but magnetic
   identification, critical projection, and uniform norm closure
   are not.
3. **Prove the admissible perturbation class stays valid.** The
   original fixed-period hidden graph supports all-record mixing.
   A finite multispin deformation or a newly generated coarse
   action does not automatically inherit that premise. Pullback
   to the original terminal-period conditional problem is available,
   with its actual period-dependent constants; it does not make
   those constants uniform.
4. **Compare actual predictor/retained laws.** LI28/S2.17 isolates a
   field whose conditional microscopic shapes can be changed at
   paid cost. A summable comparison of this field at two true
   physical scales, or under a physical coupling perturbation,
   would address the remaining problem. Reusing its exact law on
   both sides does not.
5. **Keep scalar sampling within its paid window.** S2.19--S2.22
   constrain a growing anchor schedule. Vanishing physical cell
   size alone is insufficient. Noise removal or a different
   representation must be justified if the budget does not vanish.

The desired O1 still asks for an actual construction and closure of
\(\Pi_k\), a strict \(\rho<1\), nonlinear remainder control, and entry
of the original trajectory into the proposed invariant class.
The new summable errors pay parts of a transformation; they do not
compare the two unsuppressed retained terms at successive scales.

## 7. Full target ledger

| Required part of input/problem.md | Current status |
| --- | --- |
| A fixed \(\Delta_\sigma\in(1/2,1)\) and fixed nonzero pure-power amplitude | No existence or amplitude theorem |
| Full real-mesh convergence in \(\mathcal S'\), without extraction | No retained-law Cauchy or uniqueness mechanism |
| All mixed Schwartz moments at that normalization | Transfer estimates for declared comparisons; no target convergence |
| Non-Gaussian limiting law | No new positive macroscopic fourth-defect lower bound |
| Full scalar OS axioms including clustering | No completion of the joint requirements |
| Smooth separated-point correlations and exact normalized two-point power | Not identified |
| Full Möbius covariance including special conformal maps | No conformal lifting theorem |

The actual-law noise and information results give neither a rigorous
negative answer to the stated target nor a reason to change its model
or quantifiers.

## 8. Sources, synchronization, and resumption

The research baseline is b5775d1ec486153a2fba37a7ec23cbb7b6e922b5.
GitHub access worked on this continuation; no cache clearing was
needed. Publication is built on the latest nonconflicting main
tree, preserving work in every other unit.

Primary inputs are cited at their exact use in the notes:

- Ding--Song--Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3):
  pin influence and entrywise covariance comparison for arbitrary
  real fields on the same pair graph.
- Aizenman--Duminil-Copin--Sidoravicius,
  [arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3),
  (3.14)--(3.19), Proposition A.1(2), Appendix B: critical signed
  infrared passage, even-local mixing, and critical continuity.
- The original Gaussian domination and magnetic-pressure lower
  bound remain the inherited FSS and Duminil-Copin--Tassion inputs
  identified in the source-flow and pressure manuscripts.

Repository dependencies read or adopted for the new proofs:

- Session 2: scalar decimation SD1--SD18; fixed-period hidden mass
  HF13 with its stated dependencies; uniform fiber bounds UF4--UF9;
  checkerboard noise CB17--CB27; decimation pressure BDP15--BDP18.
- Session 7: the actual leading local hardening action and source
  term; its latest localized pair-response result provides the
  comparison and the unresolved finite-interpolation scope.
- Session 9: its prior quadratic conditional-innovation method is
  credited in the physical-score note.
- Session 6: inverse-pressure and physical-mesh transfer DT14--DT23
  are existing interfaces, not new conclusions here.

The latest session-2 status also records complete anomalous-component
weights and a retained raw collar. That progress was read as context;
it is not a hidden proof dependency and no removal of that collar is
claimed. Session-7's updated critical-shift, Binder-transfer, and
equation-of-motion progress is likewise kept within its stated scope.

On resumption, reread ENTRY.md in full and this status. Then read
PS16--PS29, RS18--RS22, LI28, and AS17/AS23/AS33. These locate the
explicit next retained response and the paid source windows.
Do not repeat the completed fixed-record trace bound, source-jet
composition, generic entropy sharpness examples, or the microscopic
noise calculation without a new reason. The remaining work is the
strong retained-law evolution.

Only this unit's new work notes, README, and current status are
modified by the second batch. Root instructions, entry documents,
inputs, shared navigation, and other units remain unchanged.
