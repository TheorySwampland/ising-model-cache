# Direction 8 status: reusable boundary coordinates and the remaining law dynamics

Date: 2026-10-28 (America/Los_Angeles).
Research source snapshot: main at
9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5.
The complete root ENTRY.md of this unit was read before work.

## 1. Current verdict

**The joint scaling-limit proposition has neither been proved nor
strictly refuted. Full-law uniqueness is still unestablished.**

This batch advances the roadmap's first gap in several precise senses:
actual boundary-response matrices can be transported across small
changes of record, and one response space can be reused across
controlled families of laws. The geometric averaged coordinates
already constructed in session 2 support a stronger full-law
entropy-ball formulation and a nonlinear weak-source compression cost.

**Overlap found during source synchronization.** The geometric patch
bound, its total-covariance implication, nonlinear smooth-source charts,
and bounded-source-tilt extension were already in session 2's
boundary-mode manuscript at the starting commit. This unit independently
rederived the quadratic patch bound by a Fourier argument before reading
that newer manuscript. The overlap is credited below; the construction
and its predictor-covariance consequence are not claimed as new.

It also finds a structural limitation of the proposed contraction
strategy: exact elimination with exact physical-source reconstruction
preserves the observable distance of all retained laws sharing the
conditional kernel. Removing finitely many critical directions does
not produce strict contraction on the unrestricted density-tangent
space. A useful O1 must therefore include genuine source-changing
rescaling and/or a justified restricted physical tangent class.

All new mathematical claims below have written derivations in the
linked notes. They are exploratory proofs, with no independent audit,
formal verification, or claim of novelty in the literature. No numerical
experiment is used as a substitute for a scale-uniform theorem.

## 2. Existing geometric coordinates and full-law entropy stability

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\) be the actual infinite-volume,
zero-field critical state from the problem, and let \(B\) be the vector
of boundary observables of an original cube of side parameter \(m\).
On each of its six faces, partition the lattice into square or
rectangular patches of side at most \(\ell\). Let \(P_{m,\ell}\) be
orthogonal projection onto functions constant on each patch, and
write \(Q=I-P_{m,\ell}\).

The preexisting
[boundary-mode note](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-boundary-mode.md),
BM9--BM12, already proves the following bound, including the total
variance used in it. This unit's
[infrared coordinate note](../work/infrared-average-coordinates.md)
gives an alternative Fourier derivation and then an information-budget
extension:

\[
 \operatorname{rank}P_{m,\ell}
 \le6\left\lceil\frac{m-1}{\ell}\right\rceil^2,\qquad
 \|Q\operatorname{Cov}_{\mu}(B)Q\|_{\rm op}\le C\ell.
\tag{S1}
\]

Taking \(\ell\) proportional to \(\epsilon m\) gives rank
\(O(\epsilon^{-2})\) and discarded response at most \(\epsilon m\),
after adjusting constants and using the full space for very small
cubes. Unlike a spectral projection chosen separately at every
record, this projection depends only on the geometry.

The alternative proof uses the genuine zero-field infrared inequality
as a quadratic-form comparison with the lattice Green operator. Its
restriction to a plane has Fourier multiplier
\([\lambda_2(\lambda_2+4)]^{-1/2}\).
Patchwise cancellation, a discrete Neumann Poincare estimate, and
Cauchy--Schwarz give the \(C\ell\) bound. The published torus
inequality is passed to the exact free critical state using
subcritical uniqueness and continuity from below, with the zero
momentum term treated explicitly.

If \(R\) is the exterior record, then

\[
 \operatorname{Cov}_\mu(B)
 =E_\mu\operatorname{Cov}_\mu(B\mid R)
  +\operatorname{Cov}_\mu(E_\mu[B\mid R]).
\tag{S2}
\]

Both terms are positive. Therefore S1 controls their discarded
quadratic response simultaneously. This predictor-covariance
consequence was already implicit in BM11's total-variance bound.

The added information-budget formulation uses the stronger
original-state exponential estimate BM10, whose Gaussian proxy for a
discarded direction is \(C\ell\|q\|^2\), rather than merely \(Cm\|q\|^2\).
It gives, for every full law \(\nu\ll\mu\),

\[
 \|Q\operatorname{Cov}_\nu(B)Q\|_{\rm op}
 \le C\ell\,[D(\nu\Vert\mu)+1].
\tag{S2a}
\]

Thus one geometric projection works throughout a full-law entropy ball
\(D(\nu\Vert\mu)\le D_0\), with rank
\(C[(D_0+1)/\epsilon]^2\) sufficient for discarded response
\(\epsilon m\). A bounded \(L^2\) likelihood also gives
\(C R_2\ell\), hence rank \(C_{R_2}\epsilon^{-2}\).
Both the conditional and predictor pieces under the new law are
controlled by its total covariance.

There is no candidate-law FKG or conditional sub-Gaussian assumption
in S2a. Gaussian integration of BM10 provides a reference exponential
square moment at scale \(\ell\); the relative-entropy variational
inequality transfers its second moment. This additional
variance-sensitive input is why the generic entropy obstruction in
Section 4 does not apply to this geometric reference class.

For global boundary-source tilts
\(d\mu^v\propto e^{v\cdot B/\sqrt{Am}}d\mu\), with \(\|v\|\le r\),
the reference boundary Hessian bound gives
\(D(\mu^v\Vert\mu)\le r^2/2\). Applying S2a along the source segment
from \(Pv\) to \(v\) yields

\[
 D(\mu^v\Vert\mu^{Pv})+D(\mu^{Pv}\Vert\mu^v)
 \le C(1+r^2)\frac{\ell}{m}\|Qv\|^2 .
\tag{S2b}
\]

This compares the full source-tilted states, including their record
marginals by data processing. It remains a weak-boundary-source
comparison, not a contraction of arbitrary retained laws or of the
physical RG orbit.

When \(m-1=J\ell\), the coordinates can be labeled by six faces and
\(J\times J\) patches. Normalized patch indicators identify these
coordinate spaces across such scales without transporting eigenvectors.
This is an algebraic identification of source coordinates. It does
not compare their probability laws.

**Scope.** S1 is an averaged statement in the actual zero-field law,
not a bound for every exterior record or arbitrary real background.
The normalization is \(H/m\), equivalently boundary fluctuations at
the infrared scale \(B/\sqrt m\). No unknown critical exponent or
fixed pure-power amplitude is supplied.

## 3. Actual-record transport and local thermal response

For the finite original cube write
\(A_m(t;h)=H_m(t;h)/m\), with boundary amplitudes \(t\) and arbitrary
real interior fields \(h\). The
[record-transport note](../work/record-transport.md), RT2--RT3 and
RT43, proves

\[
 \|\partial_{t_u}A_m(t;h)\|_{\rm op}
 \le C\frac{\log(2+m)}{\sqrt m},
\tag{S3}
\]
\[
 \|A_m(t+q;h)-A_m(t;h)\|_{\rm op}
 \le C\min\left\{1,\
  \|q\|_1\frac{\log(2+m)}{\sqrt m},\
  |\operatorname{supp}q|\frac{\log(2+m)}{\sqrt m}\right\}.
\tag{S4}
\]

The support bound is independent of the amplitudes of the changed
entries. Thus \(N=o(\sqrt m/\log m)\) binary record changes have
vanishing cost, uniformly in their locations, signs, starting
record, and real background.

Combined with the inherited cubic trace bound, one anchor projection
of rank \(C\epsilon^{-3}\) controls every record in a Hamming ball
of radius \(c\epsilon\sqrt m/\log m\), with discarded response at
most \(2\epsilon m\). The same projection controls all positive
intermediate integration-stage responses together, using the outer
normalization and with no factor equal to the number of stages.

The proof compares actual pinned Ising laws. Monotone coupling gives
an \(O(\sqrt{\log m})\) first-moment transport bound for each unit
linear boundary statistic. A common sub-Gaussian bound and a
truncated-square argument turn it into an
\(O(\sqrt m\log m)\) variance difference. Exact conditional
third-cumulant identities give S3.

With \(B\) frozen and internal couplings \(J_e\in[0,\beta_c]\), the
same scale applies to a single bond derivative:

\[
 \|\partial_{J_e}(H_m^J/m)\|_{\rm op}
 \le C\frac{\log(2+m)}{\sqrt m}.
\tag{S5}
\]

The proof keeps all four endpoint-conditioned laws and their exact
weights. Physical-temperature differentiation additionally changes
the boundary fields and the quadratic observable prefactor; these
terms are displayed in RT36--RT37. The direct global thermal cost
is still of order \(|\delta\beta|m^{5/2}\log m\), with the stated
additional boundary-amplitude dependence. There is no thermal
critical-coordinate closure.

For any two nonnegative reweightings supported on \(k\) interior
spins, including hard constraints, RT39 gives the nonlinear bound

\[
 \|A_W-A_{W'}\|_{\rm op}
 \le C\left[\frac{k\log(2+m)}{\sqrt m}
            +\frac{k^2\log(2+m)}m\right].
\tag{S6}
\]

It does not require FKG of the reweighted laws. Conditioning on the
whole small support restores the original pinned pair-model kernels.
A generic pair of complete boundary records differs at \(O(m^2)\)
sites, far outside the vanishing-cost range.

## 4. Reusable coordinates under changes of record and conditional law

### 4.1 Full-law likelihood and entropy budgets

Let \(M_\mu=E_\mu\operatorname{Cov}_\mu(B\mid R)\), and choose \(P_k\)
from its largest eigenvalues. Put \(Q=I-P_k\) and write the inherited
residual bound as \(\|QM_\mu Q\|\le Am\delta_k\), where
\(\delta_k\le C(k+1)^{-1/3}\).

For **every full law** \(\nu=w\mu\) with
\(\|w\|_{L^2(\mu)}\le R_2\), the
[adaptive-mode note](../work/adaptive-mode-budget.md), AM1, proves

\[
 \|Q E_\nu\operatorname{Cov}_\nu(B\mid R)Q\|_{\rm op}
 \le AmR_2F(\delta_k),\qquad
 F(\delta)=\sqrt{12\delta\log(2/\delta)+8\delta}.
\tag{S7}
\]

Both the record law and the interior conditional kernel may change.
The old conditional mean is used as an admissible predictor under
the new law. A small-variance fourth-moment bound and Holder's
inequality then pay the likelihood cost.

A joint relative-entropy bound alone does not imply a vanishing
modulus in this general class. If both reference and candidate
conditional laws have a common sub-Gaussian envelope, AM35--AM36
replace the \(L^2\) hypothesis by \(D(\nu\Vert\mu)\le D_0\), with
an explicit threshold bound of order
\(\log\log(1/\delta)/\log(1/\delta)\). A conditional two-copy
construction removes the changing conditional means. Scalar
examples show the scope and sharpness of these information-class
statements; they are not Ising counterexamples.

### 4.2 A nonlinear source-coordinate change

Keep the actual reference record law fixed and tilt its conditional
interior laws by \(v\cdot B/\sqrt{Am}\), with deterministic
\(\|v\|\le r\). The conditional sub-Gaussian estimate supplies a
likelihood budget \(R_2\le e^{r^2}\). Dropping the component
\(Qv\) costs, exactly,

\[
 E_{\mu_R}\!\left[
 D(\mu_R^v\Vert\mu_R^{P_kv})+
 D(\mu_R^{P_kv}\Vert\mu_R^v)\right]
 \le e^{r^2}F(\delta_k)\|Qv\|^2 .
\tag{S8}
\]

This includes every source order and all normalizers; it is not a
Taylor-jet statement. It concerns weak real boundary sources and
record-preserving conditional tilts. A global tilt has a separate
record-law entropy term, which S8 does not bound.

### 4.3 Record-only entropy balls and density tangents

For reweighting a fixed family \(H(R)\), the
[entropy-mode note](../work/entropy-mode-transport.md), EM10,
provides a sharper uniform quantifier:

\[
 \sup_{D(\nu\Vert\pi)\le D_0}
 \frac{\|Q_k(\int H\,d\nu)Q_k\|}{m}
 \le C_0\Psi(D_0,\delta_k),
\tag{S9}
\]

where

\[
 \Psi(D,\delta)=
 \inf_{s>0}\frac{D+\log(1+\delta(e^s-1))}{s}
 \le\min\left\{1,\frac{D+\log2}{\log(1/\delta)}\right\}.
\tag{S10}
\]

The same \(P_k\) works for the entire entropy ball. The modulus is
the optimal one based on the bounded random-matrix quadratic forms
and their reference means. An abstract Walsh family shows why a
polynomial rank rate cannot be obtained from these hypotheses alone.

For a centered record density score \(F\), EM23 also gives

\[
 \|\dot M_0-P_k\dot M_0P_k\|
 \le2C_0m\sqrt{\delta_k}\|F\|_{L^2(\pi)} .
\tag{S11}
\]

This is a response estimate in an explicitly stated score norm.
There is no uniform comparison of that norm with the observable
norm in O1.

## 5. Exact source preservation cannot supply the missing contraction

The [observable-quotient note](../work/observable-quotient.md) makes
the two-law distinction exact. Let \(K_y\) be a common backward
conditional kernel, let \(\mu^\nu=\nu K\), and set
\(\Gamma_f(y)=\log K_y(e^{X_f})\). Then

\[
 d_X(\mu^\nu,\mu^{\nu'})
 =d_\Gamma(\nu,\nu')
\tag{S12}
\]

for every pair of terminal laws. Every retained-measurable density
score is isometric at the tangent level.

If its visible dimension is \(d\), and the input and output critical
projections have ranks \(r,s\), then \(d>r+s\) implies

\[
 \|(I-\Pi_{\rm out})D\mathcal R
                  (I-\Pi_{\rm in})\|_{\rm obs}\ge1 .
\tag{S13}
\]

The full finite-volume Schwartz source ball distinguishes all
retained configurations, so \(d=2^{|U|}-1\) for a retained set \(U\).
This does not say that all these scores occur on the physical
critical trajectory. It says that restricting to a physical class,
and proving its closure, is necessary if this obstruction is to be
avoided that way.

For general density scores the conditional kernel also changes.
The exact response therefore includes

\[
 \mathcal L_{\mu,F}(f)
 =\mathcal L^\Gamma_{\nu,KF}(f)
  +\nu_f^\Gamma\!\left[
       \frac{\operatorname{Cov}_{K_y}(F,e^{X_f})}
            {K_y(e^{X_f})}\right].
\tag{S14}
\]

Deleting the second term can create artificial contraction.
The quotient descent criterion is
\(PV\subseteq V\), where \(P=E[\cdot\mid R]\) and \(V\) is the
span of normalized centered exponential-source features.

An all-record source-jet error \(\delta\) changes the two-law
distance by at most \(2\delta\). It does not create an order-one
contraction margin. The note also obtains a positive
discarded-fiber-response bound of order
\(\operatorname{osc}(F)a^{3/4}m^{-1/2}\) at pressure normalization,
with an explicitly chosen weighted Sobolev source ball. This
remains inside one fixed massive original separator network.

**What S13 excludes:** exact source-compatible elimination or a
bijective relabeling preserving the same physical source family,
on the stated density-tangent class.
**What it does not exclude:** genuine spatial/field rescaling that
changes the source family, or a smaller physical tangent class
whose closure and relation to the actual trajectory are proved.

## 6. The remaining target, without upgrading partial results

| Required part of input/problem.md | What this batch establishes |
| --- | --- |
| A fixed \(\Delta_\sigma\in(1/2,1)\) and fixed nonzero pure-power amplitude | No existence or amplitude theorem |
| Full convergence in \(\mathcal S'\), without extraction | No cross-scale Cauchy or uniqueness mechanism |
| Every mixed Schwartz moment converges | Source-response and source-coordinate estimates only |
| Non-Gaussian limiting law | No nonzero fourth-cumulant limit or equivalent lower bound |
| Complete scalar OS axioms, including clustering | No new completion of the joint OS requirements |
| Smooth separated correlations and normalized two-point power | No such identification |
| Full Mobius covariance, including special conformal maps | No conformal lifting theorem |

The roadmap's local and averaged coordinate question now has the
preexisting session-2 charts and the explicit transport/information
formulations recorded here. The strong critical interaction still has
to evolve. This unit obtains no transverse contraction factor
\(\rho<1\), nonlinear invariant neighborhood, or attraction of the
original trajectory. Session 6 separately supplies nearby-real-mesh
interpolation under its stated normalization; it does not supply the
reference-sequence full-law convergence needed here.

The projections \(P_{m,\ell}\) and \(P_k\) above act on finite
boundary-source coefficient vectors. The projections \(\Pi_k\) in
O1 act on density perturbations. They are different mathematical
objects. No identification, completeness of magnetic/thermal/
normalization directions, or expected CFT spectrum is assumed.

## 7. Concrete next research gate

The next continuation should focus on one genuinely rescaled,
actual-law estimate, rather than another improvement in source
Taylor order.

1. Fix two actual coarse rounds and a source ball. The current
   session-2 scalar-anchor construction already gives a complete
   local action after every fixed finite accumulated decimation
   period. Use that paid orbit, or another precisely specified
   transformation; track its period-dependent hidden mass constants
   instead of treating fixed-period scalar locality as still missing.
   The older separator source bounds retain their narrower
   fixed-network scope.
2. Use the geometric face-patch coordinates as an explicit candidate
   source representation. Define the spatial/field rescaling and
   its action on that source ball. Coordinate labels alone are not
   a probability-law comparison.
3. Specify a class of physical density perturbations and prove that
   the true transformation acts on it. Retain the fiber derivative
   S14 whenever the kernel changes. A class selected merely to
   exclude all difficult modes would not establish entry of the
   original trajectory.
4. Compare the actual successive laws on a specified common space,
   or through a specified lift/coupling. Supply the information
   budget appropriate to S2a or S7--S10, with all source functionals
   tracked. A common exact lift that makes both raw measures equal
   to the original \(\mu\) does not compare their different
   physical-scale sources.
5. Prove a strict rescaled feature estimate. In finite volume OQ28
   makes the goal exact:
   \(A^*\psi_f\in\rho\,\overline{\operatorname{absconv}}\{\phi_g\}\),
   with \(\rho<1\) and
   \(A=(I-\Pi_{\rm out})D\mathcal R(I-\Pi_{\rm in})\).
   Alternatively, prove a directly summable actual two-scale
   generating-functional difference. The preserved retained-law
   sector in S12 must be genuinely addressed.

This is the explicit mathematical limit reached by the present batch.
Local regularity, information-class compactness, and quadratic
geometry do not determine the higher-order dynamics of the retained
law. The abstract sharpness examples give no reason to expect that
optimizing those same information inequalities will by itself supply
the missing model-specific contraction.

A concrete physical test class is available from the concurrent
session-7 local sign action: its small local thermal and additional
interaction score has an exact source-response interpolation, but
the known absolute bound grows with volume. The present small-support
and entropy-ball estimates do not yet turn that extensive response
into a uniform field-scale comparison. This is a more specific next
test than an unspecified hypothetical fixed point.

## 8. Sources and resumption

Published primary inputs consulted:

- Ding--Song--Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
  Theorem 1.1 and Corollary 1.3/(1.4): arbitrary-real-field comparison
  on the same finite ferromagnetic graph.
- Aizenman--Duminil-Copin--Sidoravicius,
  [arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3),
  Proposition 1.3 and HTML equations (3.14)--(3.19):
  genuine signed infrared domination, zero-mode treatment, and
  passage to the free critical two-point function.

Repository inputs at the source snapshot:

- [Boundary spectral budget](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-retained-action.md).
- [Exact source composition](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-source-composition.md).
- [Complete local action and fixed-network scope](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-interface-locality.md).
- [Earlier retained-interaction noncontraction](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/retained-interaction-response.md), Sections 8 and 11.
- [Existing geometric and nonlinear boundary charts](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-boundary-mode.md),
  BM9--BM12, BM13--BM33, and BM37--BM49. The full note was read during
  publication synchronization; overlapping results are credited above.
- [Existing joint exceptional-response estimates](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-exceptional-response.md),
  especially its original-state Gaussian and source-tilt premises.

### Concurrent progress read before publication

The final synchronization found main at
17bfe834bde303a3e7160783bdd00bc489076071, containing concurrent work
from sessions 6 and 7. That history is retained, and publication is
built on the latest nonconflicting main tree. Their status records at
the stated synchronization commit were read for interfaces; their new
proofs are not dependencies of this batch.

- [Session 6 status](../../critical-3d-ising-conformal-limit-phase-2-session-6/output/status.md)
  supplies nearby-real-mesh coupling for pressure-normalized full laws
  and fixed moments, and fixed-amplitude/decimation-drift criteria.
  Reference-sequence convergence, exponent/amplitude selection, and
  full-law uniqueness remain open.
- [Session 7 status](../../critical-3d-ising-conformal-limit-phase-2-session-7/output/status.md)
  records convergence of the soft critical parameter to the Ising one,
  unscaled critical local-state matching, and a complete local sign
  action/source expansion. Its growing-scale source-dependent
  critical response is the remaining bridge, not unscaled hardening.
- The latest
  [session 2 status](../../critical-3d-ising-conformal-limit-phase-2-session-2/output/status.md)
  was also read at its current front section. Its exact fixed-period
  scalar orbit, geometric charts, and exceptional-response results
  supersede parts of the older direction roadmap. They do not supply
  the strong critical-law evolution required for O1.

On resumption read this unit's ENTRY.md in full, then this status,
the infrared coordinate note, the nonlinear source-cost part of the
adaptive note, and Section 8 of the observable-quotient note.
The other proofs are available by the result labels above.
Other research units, the entry, the inputs, and shared navigation
were not modified by this batch.
