# Finite pressure calibrations and the exact quadratic scalar response

Date: 2026-10-28, America/Los_Angeles. Exploration from main
c2dee357a8aec69ab20467a588e44bd14622b964. The unit ENTRY.md was read
in full. Other units are read-only. These are author derivations,
without independent review or a literature-priority claim.

Seventh-batch continuation:
[pressure-calibration-contact.md](pressure-calibration-contact.md)
pays the full physical-source radial fluctuation and cancels its
leading quadratic contact between the calibrated source and a
second source. The remaining interaction/conditional-mean response
and relative critical-tube requirements below are still unproved.

## 1. Result and purpose

There is a finite pressure calibration of the actual quartic model
which remains within \(O(\tau)\) of the original Ising coupling,
uniformly in volume and small magnetic field, where \(\tau=1/g\).
Its critical selection is obtained by first taking the ambient
thermodynamic limit and then sending the magnetic field to zero.
No derivative of the infinite critical curve is assumed.

The new finite input is a lower thermal response for every even
Ising monomial, proved by an FK parity argument:
\[
 \partial_\beta\langle\sigma_A\rangle_\beta
 \ge c\,|A|\,\langle\sigma_A\rangle_\beta,
 \qquad A\ne\varnothing,\quad |A|\text{ even}.
 \tag{PH1}
\]
Here the graph has bounded degree and every present edge has the
same \(\beta\) in a fixed positive compact interval. The constant
is independent of the graph and the marked set. Section 2 gives
an explicit value and includes disconnected graphs.

Expanding a positive source turns this into a pressure inequality.
For the free graph with \(n\) vertices, put
\[
 F_{I,G}(\beta,h)=n^{-1}\log
       \left\langle e^{h\sum_x\sigma_x}\right\rangle_{\beta,0},
 \qquad m_{I,G}=\partial_h F_{I,G}.
\]
Then
\[
 \boxed{
 \partial_\beta F_{I,G}(\beta,h)
 \ge c\frac{\tanh h}{1-\tanh^2h}
                  [m_{I,G}(\beta,h)-\tanh h]
 \ge c[F_{I,G}(\beta,h)-h^2].}
 \tag{PH2}
\]
The last expression can be negative; the inequality is useful
when the actual pressure exceeds the independent-site scale.

Let \(\beta_0>0\) lie inside the fixed interval, and assume the
directly checkable finite condition
\[
 F_0:=F_{I,G}(\beta_0,h)\ge4h^2,\qquad 0<h\le H.
 \tag{PH3}
\]
Let \(F_{G}(\beta,\tau,h)\) be the corresponding actual quartic
magnetic pressure increment per site, with density proportional to
\[
 \exp\left[
   -\tau^{-1}\sum_x(\phi_x^2-1)^2
   +\beta\sum_{\{x,y\}\in E_G}\phi_x\phi_y
   +h\sum_x\phi_x\right].
 \tag{PH4}
\]
Its zero-field partition function is subtracted. At \(\tau=0\),
define it to be the Ising increment.

For constants \(K,\tau_0>0\) independent of the graph and \(h\)
under (PH3), there is a unique finite calibration curve satisfying
\[
 \boxed{
 F_G(\beta_{G,h}(\tau),\tau,h)=F_0,\qquad
 |\beta_{G,h}(\tau)-\beta_0|\le K\tau,\qquad
 \beta_{G,h}(0)=\beta_0.}
 \tag{PH5}
\]
The curve is smooth for \(\tau>0\), and has a one-sided derivative
at zero on each fixed graph. Its exact coefficient can be computed
from the two quadratic field increments in Section 5.

For cubes \(G_N\), \(\beta_0=\beta_I\), and every fixed
\(0<\tau\le\tau_0\), these curves select the actual soft critical
coupling in the precise sense
\[
 \boxed{
 \lim_{h\downarrow0}\limsup_{N\to\infty}
 |\beta_{G_N,h}(\tau)-\beta_c(1/\tau)|=0.}
 \tag{PH6}
\]
The finite roots are defined for all sufficiently large \(N\)
at each sufficiently small \(h\). This is pressure calibration,
not a proof that a fixed relative pressure window holds at the
critical limit. Section 6 identifies that separate rate.

## 2. Marked parity gives a factor for each marked vertex

Let the finite graph have maximum degree at most \(D\), and let
\[
 0<b\le\beta\le B<\infty,\qquad
 \rho=\min\{\tanh b,e^{-2B}\},\qquad
 c=\tanh b\,e^{-2B}\rho^{D-1}.
 \tag{PH7}
\]
All boundary conditions in this argument are free. Zero-field
Edwards--Sokal coloring expresses
\(\langle\sigma_A\rangle_\beta\) as the probability of
\[
 \mathcal E_A=
 \{\text{every FK cluster contains an even number of vertices of }A\}.
 \tag{PH8}
\]
Repeated spin powers are first reduced modulo two, so \(A\) is
a set of distinct vertices. Odd \(A\) has zero expectation and
is not needed. The empty set has derivative zero.

The event \(\mathcal E_A\) is increasing: merging two clusters
which both contain an even number of marks preserves that
property. For every edge \(e\), the FK conditional open probability
lies between \(\tanh b\) and \(1-e^{-2B}\). Conditional covariance
at that edge and association of the remaining marginal give
\[
 \operatorname{Cov}(\mathbf1_{\mathcal E_A},\omega_e)
 \ge\tanh b\,e^{-2B}
       \mathbb P(e\text{ is pivotal for }\mathcal E_A).
 \tag{PH9}
\]
To justify the association term explicitly, both the conditional
open probability and the conditional probability of the increasing
event are increasing functions of the outside record. Their
covariance is nonnegative. The within-edge conditional covariance
is \(p_e(1-p_e)\) times the pivotal indicator.

Fix \(x\in A\), and condition on all edges not incident to \(x\).
The vertex \(x\) is isolated in this outside record. If
\(\mathcal E_A\) can occur after its incident edges are inserted,
every outside cluster containing an odd number of marks must
have a neighbor of \(x\). The number of such clusters is odd
and at least one: the total number of marks outside \(x\) is odd.

Choose one adjacent vertex in each odd outside cluster, using
fixed deterministic ordering. Open its edge to \(x\); close every
other incident edge. This makes \(\mathcal E_A\) hold. Choose
one of the selected odd clusters and call its selected edge
\(e_*\). With the other at most \(D-1\) incident edges in this
pattern, \(e_*\) is pivotal, regardless of its current state.
Closing it leaves that odd cluster disconnected; opening it joins
all odd outside clusters to the one marked vertex \(x\).

Each specified open or closed edge has conditional probability
at least \(\rho\), even after partial exposure. Consequently,
conditional on the outside record,
the prescribed pattern of the other incident edges has probability
at least \(\rho^{D-1}\). Averaging gives
\[
 \sum_{e\ni x}
       \mathbb P(e\text{ pivotal for }\mathcal E_A)
 \ge \rho^{D-1}\mathbb P(\mathcal E_A).
 \tag{PH10}
\]
If the event is impossible in an outside record, its contribution
to the right is zero. In particular, isolated marked vertices or
disconnected odd components cause no exception.

Sum (PH10) over \(x\in A\). Each edge has at most two marked
endpoints, so it is charged at most twice:
\[
 \sum_e\mathbb P(e\text{ pivotal for }\mathcal E_A)
 \ge\frac{\rho^{D-1}}2|A|\,\mathbb P(\mathcal E_A).
 \tag{PH11}
\]
The FK weight is proportional to
\(2^{k(\omega)}(e^{2\beta}-1)^{|\omega|}\). Thus
\[
 \partial_\beta\mathbb P(\mathcal E_A)
 =\frac{2}{1-e^{-2\beta}}
       \sum_e\operatorname{Cov}(\mathbf1_{\mathcal E_A},\omega_e).
 \tag{PH12}
\]
Its prefactor is at least two. Equations (PH9)--(PH12) prove
(PH1) with (PH7). The proof extends session 7's HF18--HF20
two-point pivotal argument by retaining all odd marked outside
components and the endpoint charging factor.

## 3. From positive source coefficients to a pressure lower response

For a nonnegative field vector \(\mathbf h\), set
\(t_x=\tanh h_x\), and use the exact finite expansion
\[
 e^{W_I(\beta,\mathbf h)}
 =\prod_x\cosh h_x\,
       \Xi_\beta(\mathbf t),\qquad
 \Xi_\beta(\mathbf t)
 =\sum_{\substack{A\subseteq V\\ |A|\ {\rm even}}}
       \left(\prod_{x\in A}t_x\right)
       \langle\sigma_A\rangle_\beta.
 \tag{PH13}
\]
All coefficients are nonnegative. Apply (PH1) term by term,
including the empty set with zero derivative:
\[
 \partial_\beta W_I
 \ge c\sum_x t_x\partial_{t_x}\log\Xi_\beta
 =c\sum_x\frac{t_x}{1-t_x^2}
                   [m_x(\mathbf h)-t_x].
 \tag{PH14}
\]
At \(h_x=0\), the summand is interpreted as zero. The bracket
is nonnegative, either from (PH13) or from field/coupling
monotonicity. Since
\(\tanh h/(1-\tanh^2h)=\sinh h\cosh h\ge h\),
convexity along the source ray gives
\[
 \boxed{
 \partial_\beta W_I(\beta,\mathbf h)
 \ge c\left[
 W_I(\beta,\mathbf h)-\sum_xh_x\tanh h_x\right].}
 \tag{PH15}
\]
Indeed \(\sum_xh_xm_x\ge W_I\), since the normalized log MGF is
convex and vanishes at zero. For a homogeneous field, divide by
the number of sites and use \(h\tanh h\le h^2\); this proves
(PH2). No ghost of unbounded degree was inserted into the
pivotal argument: it is a zero-field expansion on the original
bounded-degree graph.

At fixed \(h\), integrating the last inequality in (PH2) yields
the useful additive form
\[
 F_{I,G}(\beta_2,h)-h^2
 \ge e^{c(\beta_2-\beta_1)}
                  [F_{I,G}(\beta_1,h)-h^2],
 \qquad b\le\beta_1\le\beta_2\le B.
 \tag{PH16}
\]
This formula remains valid when either bracket is negative.
Passing finite free-cube pressures to their thermodynamic limits
gives the identical integrated inequality for the actual
homogeneous Ising pressure \(P_\beta(h)\). This passage does
not require differentiating the thermodynamic pressure in
\(\beta\).
Under (PH3), for \(0\le\delta\le1/c\) with both temperatures in
the interval, it implies
\[
 F_{I,G}(\beta_0-\delta,h)
 \le e^{-c\delta/4}F_0,\qquad
 F_{I,G}(\beta_0+\delta,h)
 \ge e^{c\delta/4}F_0.
 \tag{PH17}
\]
For the lower temperature, divide the reverse form of (PH16)
by \(F_0\) and bound it by
\(\tfrac14+\tfrac34e^{-c\delta}\).
For \(0\le t\le1\),
this is at most \(1-3t/8\le e^{-t/4}\).
For the upper temperature, the corresponding expression is at
least \(\tfrac14+\tfrac34e^{c\delta}\ge e^{3c\delta/4}\).
Thus the stated weaker exponent \(c/4\) works on both sides.

## 4. Uniform existence and qualitative critical selection

The physical-source theorem FS1 gives, with \(C\) depending only
on \(D,B,H\),
\[
 F_{I,G}(\beta e^{-C\tau},e^{-C\tau}h)
 \le F_G(\beta,\tau,h)
 \le F_{I,G}(\beta e^{C\tau},e^{C\tau}h).
 \tag{PH18}
\]
The field on the middle model is the actual \(h\phi\) source.
All source-dependent radial corrections are included. Ising
convexity and GHS give the finite elasticity interval \([1,2]\);
therefore
\[
 e^{-2C\tau}F_{I,G}(\beta e^{-C\tau},h)
 \le F_G(\beta,\tau,h)
 \le e^{2C\tau}F_{I,G}(\beta e^{C\tau},h).
 \tag{PH19}
\]

Choose \(K\) sufficiently large compared with \(CB\) and \(C/c\),
then choose \(\tau_0>0\) sufficiently small that all comparison
temperatures stay in \([b,B]\) and (PH17) applies. At
\(\beta=\beta_0-K\tau\), the upper comparison temperature is
at most \(\beta_0-\delta_\tau\), with
\((c/4)\delta_\tau>2C\tau\).
The upper bound in (PH19) is then below \(F_0\).
At \(\beta=\beta_0+K\tau\), the analogous lower bound is above
\(F_0\). This proves a root with displacement at most \(K\tau\).

The physical finite pressure is strictly increasing in \(\beta\)
when \(h>0\) and the graph has an edge. To see strictness without
assuming an infinite-volume derivative, expand
\(\mathbb E_0e^{hS_\phi}\). GKS makes every coefficient of its
\(\beta\) derivative nonnegative. Its second-order coefficient
contains
\[
 2\sum_{\{x,y\}\in E_G}
          \operatorname{Var}_0(\phi_x\phi_y)>0.
\]
The finite quartic density is positive and the edge products
are nonconstant. The same assertion holds for finite Ising at
finite positive \(\beta\). Condition (PH3) excludes an edgeless
graph, whose Ising pressure is only \(\log\cosh h\).
This proves uniqueness. The finite implicit function theorem
gives smoothness for \(\tau>0\); the finite radial expansion
gives the one-sided differentiability at zero stated below.

### 4.1 The original critical pressure satisfies the finite criterion

Let \(P_I\) be the original infinite critical Ising pressure.
The two qualitative properties needed are
\[
 P_I(h)/h^2\longrightarrow\infty,\qquad
 P_I(h)/h\longrightarrow0
 \quad(h\downarrow0).
 \tag{PH20}
\]
The second is vanishing spontaneous magnetization and convex
thermodynamic differentiation at \(h=0+\). For the first, the
original critical susceptibility diverges. The free-cube
susceptibility per site
\(N^{-3}\operatorname{Var}(S_{G_N})\) tends to infinity:
retain a fixed finite correlation neighborhood at all interior
sites, use finite-free monotonicity, and then enlarge that
neighborhood. At each fixed \(N\), the finite Taylor expansion
and \(P_I\ge F_{I,G_N}\) give
\[
 \liminf_{h\downarrow0}\frac{P_I(h)}{h^2}
 \ge \frac1{2N^3}\operatorname{Var}(S_{G_N}).
 \tag{PH21}
\]
Let \(N\to\infty\). This proves the first property without an
exact magnetic exponent or an assumed scaling limit.

At each sufficiently small fixed \(h\), ordinary thermodynamic
convergence makes (PH3) hold for every sufficiently large \(N\).
There is also a sufficient capture schedule from the prior
magnetic surface bound:
\[
 1-\frac{F_{I,G_N}(\beta_I,h)}{P_I(h)}
 \le\frac{6\beta_I}{Nh}.
 \tag{PH22}
\]
Thus \(N\ge12\beta_I/h\) gives at least half the infinite
pressure. If \(P_I(h)\ge8h^2\), it implies (PH3).
The scale \(h^{-1}\) is a sufficient large ambient box, not a
claim about the pressure observation scale or a sharp correlation
length.

### 4.2 Selection of the actual soft critical coupling

Fix \(0<\tau\le\tau_0\) and \(\varepsilon>0\), and put
\(\beta_\pm=\beta_c(1/\tau)\pm\varepsilon\), taking \(\varepsilon\)
small enough that these lie in the prescribed positive interval.
The existing canonical critical-shift bound keeps these soft
critical couplings inside that interval for small \(\tau\).
Below criticality, the actual soft susceptibility is finite.
Finite GHS followed by the thermodynamic limit gives
\[
 \mathcal P_{\beta_-,1/\tau}(h)
 \le \tfrac12\chi_{\beta_-,1/\tau}h^2.
 \tag{PH23}
\]
Above criticality, the positive spontaneous magnetization
\(m_+(\beta_+,1/\tau)\) and convexity give
\[
 \mathcal P_{\beta_+,1/\tau}(h)
 \ge m_+(\beta_+,1/\tau)h.
 \tag{PH24}
\]
The phase statements are the same actual quartic inputs used in
session 7's HF37. Comparing with (PH20), for every sufficiently
small fixed \(h\),
\[
 \mathcal P_{\beta_-,1/\tau}(h)
 <P_I(h)<
 \mathcal P_{\beta_+,1/\tau}(h).
 \tag{PH25}
\]
At this fixed \(h\), all three finite free pressures converge
as \(N\to\infty\). The strict inequalities therefore hold for
all sufficiently large \(N\). Monotonicity forces the unique
finite calibration root between \(\beta_-\) and \(\beta_+\),
which proves (PH6).

No infinite pressure calibration is required to have a unique
root. The proof uses finite roots, their strict monotonicity,
and the stated iterated limits. It gives no prescribed bound on
the size of \(N(h,\varepsilon,\tau)\).

For a fixed finite set of positive softness values and requested
critical-tube accuracies, first choose one \(h\) sufficiently
small for all their strict phase inequalities, then one \(N\)
sufficiently large for all their finite pressure comparisons.
The resulting single smooth curve satisfies all the requested
endpoint tubes. This is a finite intersection of eventual
statements, not uniform convergence to the entire critical curve.

## 5. Exact scalar flow and its pressure calibration coefficient

This section specializes session 7's exact dilation transport to
the magnetic pressure and then substitutes the new calibration.
It does not claim a new integration-by-parts identity.

On a graph with \(n\) sites define
\[
 E=\sum_{\{x,y\}\in E_G}\phi_x\phi_y,\qquad
 M_2=\sum_x\phi_x^2,\qquad
 \Delta_h A=\mathbb E_hA-\mathbb E_0A.
\]
For any smooth finite path \(\beta(\tau)\), set
\[
 A_h=n^{-1}\Delta_hE=\partial_\beta F_G,\qquad
 B_h=n^{-1}\Delta_hM_2,\qquad
 m_h=n^{-1}\mathbb E_hS_\phi,\qquad
 \kappa_\tau=\beta'(\tau)+\frac{\beta(\tau)}{2\tau}.
 \tag{PH26}
\]
At every positive \(\tau,h\), \(A_h>0\) by the strictness argument.
The source Ward identity yields the exact pressure derivative
\[
 \boxed{
 \frac d{d\tau}F_G(\beta(\tau),\tau,h)
 =\kappa_\tau A_h-\tau^{-2}B_h+\frac{h m_h}{4\tau}.}
 \tag{PH27}
\]
For a direct verification, integrate
\(\partial_{\phi_x}(\phi_x e^{-H_h})\), where
\[
 H_h=\tau^{-1}\sum_x(\phi_x^2-1)^2-\beta E-hS_\phi.
\]
Subtract its zero-field version. The volume constants cancel,
and
\[
 4\tau^{-1}\Delta_h\sum_x(\phi_x^4-\phi_x^2)
 =2\beta\,\Delta_hE+h\,\mathbb E_hS_\phi.
 \tag{PH28}
\]
The original \(\tau\) score is
\(\tau^{-2}\sum_x(\phi_x^2-1)^2+\beta'E\).
Substitute (PH28) in its field increment and divide by \(n\);
this proves (PH27), including the physical-source term.

On the calibration (PH5), the left side is zero. Hence
\[
 \boxed{
 b_\tau:=\tau^2\beta'_{G,h}(\tau)
              +\frac{\tau\beta_{G,h}(\tau)}2
 =\frac{B_h-\tau h m_h/4}{A_h}.}
 \tag{PH29}
\]
The denominator, numerator, and source term are finite physical
observables in the calibration graph. Omitting the term
\(-\tau h m_h/4\) would calibrate a different pressure evolution.
The separate terms can be singular as \(\tau\to0\); their
combination is the finite-curve coefficient.

### 5.1 What remains at a second magnetic source

At the same graph and the same curve, let \(k>0\) be another
fixed field. Substituting (PH29) into (PH27) gives
\[
 \boxed{
 \frac d{d\tau}F_G(\beta_{G,h}(\tau),\tau,k)
 =\tau^{-2}\left[\frac{B_h}{A_h}A_k-B_k\right]
   +\frac1{4\tau}
      \left[km_k-\frac{h m_h}{A_h}A_k\right].}
 \tag{PH30}
\]
At \(k=h\), both brackets vanish exactly. At \(k\ne h\), their
sign, smallness and signed integral are not determined by the
calibration. Taking absolute values of the mass and energy
pieces separately discards their cancellation.

For a general finite pressure level \(q>0\), let \(b_\tau(q)>0\)
solve \(F_G(\beta(\tau),\tau,b_\tau(q))=q\). Implicit
differentiation gives the exact normalizer ledger
\[
 \boxed{
 \frac d{d\tau}\log b_\tau(q)
 =-\frac1{4\tau}
  -\frac{\kappa_\tau A_{b_\tau(q)}
                 -\tau^{-2}B_{b_\tau(q)}}
          {b_\tau(q)m_{b_\tau(q)}}.}
 \tag{PH31}
\]
It calibrates one pressure level to a constant on (PH5), but
does not calibrate all levels or all source profiles. The
signed integral of the residual in (PH30) or (PH31) is a
concrete further target.

### 5.2 The finite hard-endpoint derivative

On each fixed graph the complete first-order radial expansion
from HF3, HF7--HF8 and HF14 supplies the one-sided derivative.
Write
\[
 A_\beta^{(1)}
 =-\frac{3\beta}{8}E(s)
   +\frac{\beta^2}{8}
       \sum_x\sum_{\{y,z\}\subset N_G(x)}s_ys_z,\qquad
 T_\beta=-\frac3{16}I+\frac{\beta}{8}A_G^{\rm adj}.
\]
With all expectations now finite Ising expectations at
\(\beta_0\), the derivative is
\[
 \boxed{
 \beta'_{G,h}(0)=-
 \frac{\Delta_h A_{\beta_0}^{(1)}
       +h\,\mathbb E_h S_{T_{\beta_0}\mathbf1}
       +n h^2/16}
      {\Delta_h E}.}
 \tag{PH32}
\]
The physical source mean correction produces the second term,
and its variance contact produces \(nh^2/16\).
The adjacency matrix is the actual free-graph adjacency, so
missing-neighbor boundary terms remain present.
The expansion is used only on a fixed finite graph at bounded
source; its differentiability is the local source-polydisc
statement already supplied in HF14.

Equation (PH3) and (PH2) make the Ising denominator strictly
positive. A one-sided implicit-function argument therefore
gives (PH32). The already established bound
\(|\beta_{G,h}(\tau)-\beta_0|\le K\tau\) then implies
\(|\beta'_{G,h}(0)|\le K\), uniformly within (PH3). No uniform
bound on \(\beta'_{G,h}(\tau)\) for all positive \(\tau\), and
no exchange of this derivative with the limits in (PH6), is
asserted.

## 6. The critical selection does not pay the relative pressure tube

The quantitative limitation can be written directly in the
actual quartic model. For this paragraph use a homogeneous cubic
torus, so all site magnetizations equal its average \(m_h\).
At fixed \(\tau>0\), finite GKS/GHS gives
\[
 0\le\partial_\beta F_G(\beta,\tau,h)
 \le3m_h^2\le12F_G(\beta,\tau,h)^2/h^2
 \tag{PH33}
\]
on that torus. The first upper bound follows from the
field increment of each pair energy:
\[
 0\le
 \langle\phi_x\phi_y\rangle_h
       -\langle\phi_x\phi_y\rangle_0
 \le m_x(h)m_y(h).
\]
There are three unordered edges per site, and finite GHS gives
\(hm_h\le2F_G\). The torus and free-box thermodynamic pressures
are the same. No replacement of individual free-box
magnetizations by their average is made.

Precisely, the resulting thermodynamic inequality is
\[
 \boxed{
 \left|\frac{h^2}{\mathcal P_{\beta_2,1/\tau}(h)}
        -\frac{h^2}{\mathcal P_{\beta_1,1/\tau}(h)}\right|
 \le12|\beta_2-\beta_1|.}
 \tag{PH34}
\]
It is obtained by integrating the finite torus reciprocal-pressure
derivative and then taking thermodynamic limits. The constant does
not require bounded physical spins. It uses the actual quartic
GHS class, not GHS for a generated sign action.

Thus a relative critical pressure comparison at field \(h\)
requires a tube small compared with the relevant inverse
pressure scale. For example, if a calibrated pressure equals
\(P_I(h)\) and its temperature differs from the actual soft
critical coupling by \(\delta_h\), the sufficient dimensionless
condition is
\[
 \delta_h\,P_I(h)/h^2\longrightarrow0.
 \tag{PH35}
\]
Ordinary convergence \(\delta_h\to0\) in (PH6) gives no rate
relative to the divergent factor \(P_I(h)/h^2\).
Finite-volume pressure replacement has its own explicit error,
which must also be retained before using a thermodynamic equality.

This is the precise reason pressure calibration does not prove
fixed-strength pressure universality or a fixed amplitude. It
constructs legitimate near-critical finite paths and removes
one scalar normalization derivative exactly. The second-source
response in (PH30), the rate in (PH35), and the intrinsic Ising
scale drift remain unproved.

## 7. Sources and scope

* Session 7, [critical-hardening-flow.md][hf], blob
  191a8a651334712cadaac30b6d02897466e59c27 at the starting
  snapshot: HF18--HF20 give the earlier two-point pivotal
  argument extended in Section 2; HF25--HF39 give the separate
  variance calibration and its phase-selection mechanism.
  Those results are not claimed as pressure calibrations.
  HF3, HF7--HF8 and HF14 supply the complete finite hard-endpoint
  expansion used in (PH32).
* Session 7, [score-transport-identities.md][st], blob
  ad78b0985a06175963c4257bfbaa808f60a10e3f: ST6, ST15 and ST29
  supply the exact dilation transport. Equations (PH27)--(PH31)
  specialize it to magnetic pressure and substitute the new
  finite pressure calibration. ST56--ST57 retain a separate
  variance-amplitude ledger.
* [physical-source-fk-pressure.md](physical-source-fk-pressure.md),
  FS1 and FS21: the complete physical-source sandwich used in
  (PH18), with a bounded-source constant uniform in volume.
  [finite-volume-normalization.md](finite-volume-normalization.md),
  FV17: the sufficient capture bound (PH22), credited there to
  session 2's original magnetic surface estimates.
* T. S. Gunaratnam, C. Panagiotis, R. Panis and F. Severo,
  [arXiv:2211.00319v2](https://arxiv.org/html/2211.00319v2),
  Theorems 1.2--1.3, Proposition 3.24 and Appendix B: actual
  quartic phases, thermodynamic states and Griffiths--Simon
  correlation-inequality passage. Its primary model conventions
  were read directly. No generated multispin GHS assertion is used.
* H. Duminil-Copin and R. Panis,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
  definition (1.3) and the stated sharpness framework, read
  directly: finite susceptibility below criticality for Ising
  and quartic models. Critical Ising susceptibility divergence
  and vanishing spontaneous magnetization are the same inputs
  already used in HF38 and the unit's pressure notes.

All pressures are magnetic increments per original site.
All finite calibrations retain their physical quartic sources.
No fixed-power normalization, non-Gaussian field, conformal
covariance, or derivative of an infinite critical curve is
asserted.

[hf]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-hardening-flow.md
[st]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/score-transport-identities.md
