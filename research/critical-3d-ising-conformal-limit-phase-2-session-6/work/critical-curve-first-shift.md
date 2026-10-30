# A strict first-shift interval from the range-two Ising enhancement

Date: 2026-10-29, America/Los_Angeles. Thirteenth exploration batch, from main
2b532354e5aa6f78bc9cc850e06634421e28062e. The unit entry was read in full.
Other units are read-only. This note adopts the stated complete-action
comparison and published derivative-comparison theorem at their precise
scopes; it does not independently review those unchanged inputs.

## 1. Result and what remains open

Write
\[
 \tau=g^{-1},\qquad b(\tau)=\beta_c(1/\tau),\qquad
 b(0)=\beta_I=\beta_c^{\mathrm{Ising}}.
 \tag{CF1}
\]
The quartic convention is the one used throughout the unit:
the positive interaction is \(\beta\sum_{\{x,y\}}\phi_x\phi_y\) and
the one-site potential is \(g(\phi_x^2-1)^2\).

There is a constant \(c_*>0\), specified by a uniform
Aizenman--Grimmett response comparison below, for which
\[
\boxed{
\begin{aligned}
 \frac{3\beta_I}{8}
 -\frac{5\beta_I^2}{8}(1+\coth\beta_I)-C\tau
 &\le \frac{b(\tau)-\beta_I}{\tau}\\
 &\le
 \frac{3\beta_I}{8}-\frac{c_*\beta_I^2}{8}+C\tau
\end{aligned}}
\qquad(0<\tau\le\tau_0).
\tag{CF2}
\]
Every term of the complete soft effective action is paid: the comparison
with its entire first-order pair model has error \(O(\tau^2)\), which
becomes the displayed \(O(\tau)\) error after division.

This strictly improves both endpoints of the complete-bond interval BP20.
Indeed, simplifying that earlier interval gives
\[
 I_{\mathrm{BP}}=
 \left[
 \frac{3\beta_I}{8}-\frac{10\beta_I^2}{8}\coth\beta_I,\,
 \frac{3\beta_I}{8}+\frac{10\beta_I^2}{8}
 \right].
 \tag{CF3}
\]
The new lower endpoint exceeds the old one by
\(5\beta_I^2(\coth\beta_I-1)/8>0\), and the new upper endpoint
is smaller by \((10+c_*)\beta_I^2/8>0\).
The width of the new limiting interval is strictly less than half the
width of \(I_{\mathrm{BP}}\). No numerical value of \(\beta_I\), and no
numerical estimate for \(c_*\), is used.

The proof does **not** establish convergence of the secants in CF2.
It identifies the exact remaining scalar as an averaged ratio of two
ordinary finite-range Ising responses. Section 6 gives finite
magnetization-level calibrations and the full order of limits for that
criterion. Neither local IIC continuity nor the bounds in CF2 justify
exchanging an endpoint derivative with a thermodynamic limit.

## 2. The auxiliary pair family and the fully paid reduction

Use one representative of each displacement modulo reversal. Define
\[
 E_1=\sum_{\{x,y\}:|x-y|_1=1}\sigma_x\sigma_y,
 \qquad
 P_2=\sum_{\{y,z\}}m(y,z)\sigma_y\sigma_z,
 \tag{CF4}
\]
where \(m(y,z)\) is the number of common nearest neighbors of two
distinct sites. Thus \(m=1\) for axial displacement \(2e_i\), \(m=2\)
for a face diagonal \(e_i\pm e_j\), and \(m=0\) otherwise.
The pair model has positive log weight \(aE_1+qP_2\), with \(a>0\),
\(q\ge0\). Its nearest-neighbor critical threshold at fixed \(q\) is
denoted by \(a_c(q)\), so \(a_c(0)=\beta_I\).
The susceptibility and spontaneous-magnetization thresholds agree
for this finite-range ferromagnetic pair family.

In a finite box with plus boundary, the sums include all pairs having
an endpoint in the box; exterior spins are fixed to \(+1\).
The equivalent star representation is
\[
 P_2=\sum_x\ \sum_{\{y,z\}\subset N(x),\,y\ne z}\sigma_y\sigma_z
       \quad\text{modulo constants}.
 \tag{CF5}
\]
Only finitely many centers contribute nonconstant terms. In particular,
centers just outside the box must be retained: they supply the correct
range-two interactions across its boundary.

The complete first-order soft pair family has
\[
 a(\beta,\tau)=\beta(1-3\tau/8),\qquad
 q(\beta,\tau)=\beta^2\tau/8.
 \tag{CF6}
\]
This includes both axial and face-diagonal couplings; the latter are
\(2q\). Let \(\widetilde b(\tau)\) be its critical value of \(\beta\).
The unit's finite even-interaction comparison, WE30--WE35, gives
\[
 |b(\tau)-\widetilde b(\tau)|\le C\tau^2.
 \tag{CF7}
\]
Its hypotheses are satisfied on a fixed positive compact
\(\beta\)-interval: the nearest-neighbor backbone stays bounded below,
the range-two pair terms are nonnegative, and the complete remaining
even interaction has connected-support norm \(O(\tau^2)\). The
physical/sign susceptibility thresholds agree by the retained
conditional radial-moment comparison. Thus CF7 is a statement about
the actual quartic threshold, not just a truncated action.

Section 4 proves that \(a_c(q)\) is locally Lipschitz. Together with
the already established \(b(\tau)=\beta_I+O(\tau)\), this gives the
precise reduction
\[
\boxed{
 b(\tau)-\beta_I
 =\frac{3\beta_I}{8}\tau+
   \left[a_c\!\left(\frac{\beta_I^2}{8}\tau\right)-\beta_I\right]
   +O(\tau^2).}
\tag{CF8}
\]
Here is the error accounting. Continuity of \(a_c\), and strict
increase of the pair family in \(\beta\), identify its threshold by
\[
 \widetilde b(\tau)(1-3\tau/8)
 =a_c\!\left(\widetilde b(\tau)^2\tau/8\right).
 \tag{CF9}
\]
Replacing \(\widetilde b\) by \(b\) on the left costs \(O(\tau^2)\)
by CF7. On the right the argument changes by \(O(\tau^3)\), again
by CF7 and boundedness of \(b,\widetilde b\); local Lipschitz
continuity pays this change. Replacing \(b^2\tau/8\) by
\(\beta_I^2\tau/8\) then costs \(O(\tau^2)\), since
\(b-\beta_I=O(\tau)\). Finally \(3b\tau/8=3\beta_I\tau/8+O(\tau^2)\).
These are all the errors in CF8.

## 3. Two finite-volume response comparisons

Let
\[
 m_L(a,q)=\langle\sigma_0\rangle^+_{L,a,q}.
 \tag{CF10}
\]
For every finite box the parameter derivatives are ordinary
covariances with the complete boundary Hamiltonians:
\[
 \partial_a m_L=\operatorname{Cov}^+_{L,a,q}(\sigma_0,E_1),
 \qquad
 \partial_q m_L=\operatorname{Cov}^+_{L,a,q}(\sigma_0,P_2).
 \tag{CF11}
\]
The first is strictly positive. For example, the plus-boundary FK
representation has positive probability of a nearest-neighbor edge
being pivotal for the origin's connection to the boundary.

### 3.1 A strict positive lower response, including \(q=0\)

The imported result is Aizenman--Grimmett, equation (1.8) and
Theorem 2: for finite-range ferromagnetic Ising couplings whose
positive displacement vectors generate the lattice, derivatives of
finite plus-boundary magnetization in any two interaction coordinates
are comparable by a positive, locally bounded continuous factor,
uniformly in volume. Their statement expressly includes zero
couplings outside a positive spanning collection. Derivatives of
the limiting critical surface are understood weakly; pointwise
differentiability is not asserted.

Fix a small compact rectangle \(a\in I\Subset(0,\infty)\),
\(0\le q\le q_0\), with \(\beta_I\) in the interior of \(I\).
The vectors \(e_1,e_2,e_3\) have coupling \(a\), so they give the
required spanning collection throughout this rectangle, even at
\(q=0\). All interaction ranges are at most two. Choose \(G\ge1\)
so that the published finite-volume comparison factor is at most
\(G\) there, enlarging it for the finitely many relevant displacement
coordinates if needed.

There are three nearest-neighbor coordinates. There are three axial
range-two coordinates of weight one and six face-diagonal coordinates
of weight two, for total weight fifteen. If \(D_zm_L\) denotes the
derivative in one such translation-invariant coupling, then
\[
 D_zm_L\ge G^{-1}D_um_L
\]
for each range-two \(z\) and each nearest-neighbor \(u\).
Sum over the three choices of \(u\), then over the weighted fifteen
choices of \(z\), to obtain
\[
 \partial_qm_L\ge c_*\partial_am_L,\qquad
 c_*:=5/G>0.
 \tag{CF12}
\]
One may decrease \(c_*\) without changing the assertion. Its value
depends on the fixed compact rectangle, not on \(L\), \(q\), or a
magnetization target. No positivity of a range-two coupling was
needed for CF12.

### 3.2 An explicit upper response by a length-two path

The edge-removal identity CQ19--CQ20 in session 7 applies to any
ferromagnetic pair model, including extra nonnegative edges. For a
path \(y-x-z\), remove in turn either of its nearest-neighbor
terms, whose coupling is \(a\). GKS gives
\[
\begin{aligned}
 \operatorname{Cov}(F,\sigma_y\sigma_z)
 &\le \operatorname{Cov}(F,\sigma_x\sigma_y)
       +(\tanh a)^{-1}\operatorname{Cov}(F,\sigma_x\sigma_z),\\
 \operatorname{Cov}(F,\sigma_y\sigma_z)
 &\le \operatorname{Cov}(F,\sigma_x\sigma_z)
       +(\tanh a)^{-1}\operatorname{Cov}(F,\sigma_x\sigma_y).
\end{aligned}
\tag{CF13}
\]
These inequalities also hold with plus boundary and \(F=\sigma_0\).
One can keep the exterior spins as fixed constants in the same
edge-removal algebra, or impose positive fields on a finite exterior
layer and pass to infinite fields. The GKS covariance signs used in
the derivation persist in either construction. Terms supported
entirely on the fixed exterior have zero covariance.

Average the two inequalities. In the star sum CF5 each incidence
\((x,y)\) appears in five unordered neighbor pairs. Each
nearest-neighbor edge has two such incidences. Therefore
\[
\boxed{
 c_*\partial_am_L
 \le\partial_qm_L
 \le K(a)\partial_am_L,\qquad
 K(a)=5(1+\coth a).}
\tag{CF14}
\]
The upper constant has no volume or boundary-layer error. In
particular, no extensive absolute covariance sum was discarded.

## 4. Passing response comparisons to the critical boundary

Put \(K_{\max}=\sup_{a\in I}K(a)<\infty\).
Along a line with \(da/dq=-c_*\), CF14 makes \(m_L\)
nondecreasing. Along a line with \(da/dq=-K_{\max}\), it is
nonincreasing. Pass first to the infinite plus-state magnetization.
For \(q_2>q_1\), use starting \(a\)'s strictly above or below the
corresponding threshold and then let them approach it. This proves
\[
 a_c(q_1)-K_{\max}(q_2-q_1)
 \le a_c(q_2)
 \le a_c(q_1)-c_*(q_2-q_1).
 \tag{CF15}
\]
Reduce \(q_0\) so these characteristics stay in \(I\).
In particular, the threshold is locally Lipschitz and strictly
decreases in \(q\). The argument uses neither a value of the order
parameter exactly at criticality nor differentiability of \(a_c\).
It also supplies the localization in \(I\) used in the construction.

For the sharper lower endpoint solve the scalar initial-value problem
\[
 u'(q)=-K(u(q)),\qquad u(0)=\beta_I.
 \tag{CF16}
\]
CF14 makes \(m_L(u(q),q)\) nonincreasing. To avoid any assumption
at criticality, first start the same flow at
\(\beta_I-\delta\), \(\delta>0\). Its infinite-state magnetization
remains zero, so its entire path lies at or below \(a_c(q)\).
Continuous dependence on the initial condition, followed by
\(\delta\downarrow0\), proves \(u(q)\le a_c(q)\).
Since \(K\) is smooth on \(I\),
\[
 \beta_I-K(\beta_I)q-Cq^2
 \le a_c(q)\le\beta_I-c_*q.
 \tag{CF17}
\]
Substitute \(q=\beta_I^2\tau/8\) in CF8. This proves CF2,
including its \(O(\tau)\) error after division.

For completeness, the simplification in CF3 uses the notation of
BP17--BP20:
\[
 B_\beta=\beta(1+\coth\beta),\quad
 h_\beta=\beta^2\operatorname{csch}^2\beta,\quad
 m_1=-B_\beta(10\beta+3),\quad
 M_1=B_\beta(10\beta\coth\beta-3).
\]
Substituting these into
\(a_-=-\beta M_1/(8B_\beta)\),
\(a_+=-\beta m_1/(8B_\beta)\) gives CF3.

## 5. The exact missing coefficient is one pair-enhancement secant

Define the dimensionless enhancement response
\[
 r(q)=\frac{\beta_I-a_c(q)}q,\qquad q>0.
 \tag{CF18}
\]
The new bounds give
\(c_*\le r(q)\le K(\beta_I)+O(q)\).
The fully paid reduction CF8 becomes
\[
\boxed{
 \frac{b(\tau)-\beta_I}{\tau}
 =\frac{3\beta_I}{8}
 -\frac{\beta_I^2}{8}\,
     r\!\left(\frac{\beta_I^2}{8}\tau\right)+O(\tau).}
\tag{CF19}
\]
Because \(q=\beta_I^2\tau/8\) is a fixed positive linear change
of variable, this is an equivalence of endpoint limit problems:
\[
\boxed{
 \lim_{g\to\infty}g(\beta_c(g)-\beta_I)\text{ exists}
 \ \Longleftrightarrow\
 \lim_{q\downarrow0}r(q)=:\rho\text{ exists}.}
\tag{CF20}
\]
When they exist, the first limit equals
\(3\beta_I/8-\beta_I^2\rho/8\).
This isolates the whole remaining first-order shift in an ordinary
ferromagnetic pair model with fixed alphabet and finite range.
There is no remaining multispin or radial error at first order.

In the notation of FA40--FA43, the conditional consequence for the
full second scalar coefficient is
\[
 \lim_{g\to\infty}g^2(c_g-1-A/g)
 =\frac{B_\infty}{64}
   +\frac{9\beta_I}{32}
   -\frac{3\beta_I^2}{32}\rho,
 \qquad A=\frac{6\beta_I-3/2}{8}.
 \tag{CF21}
\]
This is conditional on the limit in CF20. Without that limit,
FA41 and CF2 still give a strictly narrower interval for the
limiting lower and upper second coefficients.

## 6. A finite-observable criterion with all limit orders retained

The response in CF18 can be recovered from finite systems without
postulating an infinite-volume extensive score.
Choose \(a_-<\inf_{[0,q_0]}a_c(q)\) and \(a_+>\beta_I\),
both in \(I\). Such a smaller rectangle exists by CF15.
For \(0<\epsilon<m^+(a_+,0)\), and all sufficiently large \(L\),
define \(\alpha_{L,\epsilon}(q)\) as the unique root
\[
 m_L(\alpha_{L,\epsilon}(q),q)=\epsilon,
 \qquad 0\le q\le q_0.
 \tag{CF22}
\]

Here are the existence and limiting details. At the lower endpoint,
\(m_L(a_-,q)\le m_L(a_-,q_0)\to0\). At the upper endpoint,
\(m_L(a_+,q)\ge m^+(a_+,0)>\epsilon\).
Thus roots exist throughout the interval for every sufficiently
large \(L\). Strict positivity of \(\partial_am_L\) makes them
unique and smooth, with a right derivative at \(q=0\).
The larger the plus-boundary box, the smaller its magnetization at
fixed parameters, so \(\alpha_{L,\epsilon}(q)\) increases with \(L\).
It is bounded in \(I\), hence has a limit
\(\alpha_\epsilon(q)\).

Every \(a<a_c(q)\) has \(m_L(a,q)\to0\), giving
\(\alpha_\epsilon(q)\ge a_c(q)\). Every \(a>a_c(q)\) has
\(m^+(a,q)>0\); for \(\epsilon<m^+(a,q)\), all sufficiently
large-box roots lie below \(a\). Therefore
\[
 \lim_{\epsilon\downarrow0}\lim_{L\to\infty}
          \alpha_{L,\epsilon}(q)=a_c(q).
 \tag{CF23}
\]
No continuity of the magnetization at the transition was used.
CF14 gives a common Lipschitz constant for these roots, so the
pointwise convergences can also be made uniform on
\([0,q_0]\) by a finite mesh and the same Lipschitz bound.
This observation supplies no convergence rate in \(L\) or \(\epsilon\).

Define the finite, directly specified covariance ratio
\[
 R_{L,\epsilon}(q)=
 \left.
 \frac{\operatorname{Cov}_{L,a,q}^+(\sigma_0,P_2)}
      {\operatorname{Cov}_{L,a,q}^+(\sigma_0,E_1)}
 \right|_{a=\alpha_{L,\epsilon}(q)}.
 \tag{CF24}
\]
Its denominator is positive and CF14 bounds it uniformly:
\[
 c_*\le R_{L,\epsilon}(q)
           \le K(\alpha_{L,\epsilon}(q)).
 \tag{CF25}
\]
Implicit differentiation of CF22 gives
\(\alpha'_{L,\epsilon}=-R_{L,\epsilon}\). Consequently,
for each fixed \(q>0\),
\[
\boxed{
 r(q)=
 \lim_{\epsilon\downarrow0}\lim_{L\to\infty}
       \frac1q\int_0^q R_{L,\epsilon}(s)\,ds.}
\tag{CF26}
\]
The proof is the finite identity
\(\int_0^qR_{L,\epsilon}(s)\,ds
=\alpha_{L,\epsilon}(0)-\alpha_{L,\epsilon}(q)\),
followed by the two endpoint limits in CF23.
It does not move either limit under the integral.

Thus a necessary and sufficient finite-observable criterion for the
missing first-shift limit is convergence of
\[
 \lim_{q\downarrow0}\lim_{\epsilon\downarrow0}\lim_{L\to\infty}
       \frac1q\int_0^q R_{L,\epsilon}(s)\,ds.
 \tag{CF27}
\]
A stronger sufficient condition, useful as a precise research target,
is the existence of \(\rho\) such that
\[
 \lim_{\delta\downarrow0}\limsup_{\epsilon\downarrow0}
       \limsup_{L\to\infty}
       \sup_{0\le s\le\delta}
            |R_{L,\epsilon}(s)-\rho|=0.
 \tag{CF28}
\]
The integral in CF26 then differs from \(\rho\) by at most the
displayed supremum; after its stated limits, CF27 follows.
CF28 is not proved here. Convergence of the ratios only at \(s=0\)
would not suffice, since the transition from those point values
to the small-interval averages is exactly a remaining uniformity
issue.

## 7. Why the strict interval still does not force a derivative

Positivity and two-sided slope bounds do not alone select an
endpoint tangent. For example, for \(q>0\) let
\[
 f(q)=\beta_I-\kappa q-\eta q\sin(\log q),\qquad f(0)=\beta_I,
 \quad \kappa>\sqrt2\,\eta>0.
 \tag{CF29}
\]
Then
\(-f'(q)=\kappa+\eta[\sin(\log q)+\cos(\log q)]\)
lies in a fixed strictly positive interval, while
\((\beta_I-f(q))/q=\kappa+\eta\sin(\log q)\) has no limit.
Choosing \(\kappa,\eta\) inside any prescribed nondegenerate
positive slope interval gives the same obstruction there.
This is a logical example, not a claim about the actual Ising
critical function.

The Aizenman--Grimmett comparison pays a strictly positive amount
of thermal response for the range-two perturbation; it does not
make the normalized response independent of scale.
The local endpoint facts used in FA concern bounded local or
mass-biased cluster observables. CF24 instead involves the
thermal response to two entire translation-invariant pair actions.
No current input makes those response ratios stabilize as both
the magnetization level and the added coupling go to zero.

The concrete remaining question is therefore CF27, or a sufficient
uniform estimate such as CF28. A proof must obtain additional
information about this ordinary Ising response, rather than
deducing differentiability from Lipschitz continuity or local
endpoint convergence. The original pure-power, non-Gaussian
conformal-limit target remains open.

## 8. Sources and adopted scopes

- Michael Aizenman and Geoffrey Grimmett, *Strict monotonicity for
  critical points in percolation and ferromagnetic models*,
  Journal of Statistical Physics 63 (1991), 817--835,
  [author-hosted primary PDF](https://www.statslab.cam.ac.uk/~grg1000/papers/jsp63-817.pdf),
  [DOI 10.1007/BF01029985](https://doi.org/10.1007/BF01029985).
  Equation (1.8), Theorem 2, and the explanation on pp. 821--824
  supply only the uniform finite-volume derivative comparison
  used in CF12, including vanishing nonbackbone couplings.
  Section 4 states the susceptibility/magnetization threshold
  equivalence. No critical differentiability theorem is imported.
- Own [weak-even-fk-comparison.md](weak-even-fk-comparison.md),
  WE30--WE35: complete \(O(\tau^2)\) critical matching, with every
  generated even interaction retained. This is the sole soft-to-pair
  truncation input in CF7.
- Session 7,
  [critical-shift-quantitative.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-shift-quantitative.md),
  CQ19--CQ21, blob ac3b1b79e16a88ca88e78a62ef8f6a4651b7e2a0:
  the exact finite edge-removal identity and its GKS consequence.
  CF13--CF14 sum it with the full cubic multiplicities and plus
  boundary terms. Its earlier coarse critical-shift estimate is
  not used.
- Session 7,
  [bond-parameter-comparison.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/bond-parameter-comparison.md),
  BP15--BP21, blob 5b34ff78e695f9e05064e892f016d6cac92185a2:
  the actual critical curve is Lipschitz at the hard endpoint and
  obeys the earlier interval simplified in CF3.
- Session 7,
  [critical-hardening-flow.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-hardening-flow.md),
  HF33--HF34, blob 73d77bd2e61c6fc4682c5f83c0a70c215d633acb:
  the length-two path sum already suggested by its finite-source
  tangent bound. Here it is used throughout a positive range-two
  pair family and combined with a strict lower response.
- Own [fixed-scalar-amplitude-transport.md](fixed-scalar-amplitude-transport.md),
  FA40--FA43: used only for the conditional second-coefficient
  consequence CF21. Its endpoint IIC input is not promoted to a
  statement about the thermal response.

All repository inputs above are at the stated starting main
snapshot. The new work consists of the strict enhanced interval,
the error-accounted reduction CF8/CF19, and the finite-observable
limit construction CF22--CF28. These are author derivations from
the stated inputs, without a claim of literature novelty.

## Fourteenth-batch continuation: the sharp two-edge response

[Critical tangent geometry](critical-tangent-geometry.md) proves the
sharp path covariance coefficient \(\coth(2a)\), improving CF's
\((1+\coth a)/2\). Summing cubic multiplicities and integrating the
nonlinear characteristic improves the actual first-shift lower bound
to \(3\beta_I/8-(10\beta_I^2/8)\coth(2\beta_I)\), with the same
complete soft-to-pair remainder. The strict enhancement upper bound
and CF27's unresolved response-limit criterion remain unchanged.

Using session 9's root-deletion and nonsummable-contact results, the
same new note proves an explicit lower endpoint variance response
after paying all magnetic-source contacts. The macroscopic thermal
log-variance response diverges in its stated iterated limit. These
finite variance-calibration slopes are kept separate from the actual
critical secants and do not resolve CF27's uniform response limit.
