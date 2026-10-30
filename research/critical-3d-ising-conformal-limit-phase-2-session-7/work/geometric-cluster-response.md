# Positive opening flows for the complete geometric response

**Seventeenth-batch continuation.** [TMM](thermal-merger-moments.md) proves an actual Gaussian envelope for the Ising thermal-merger source, all head-mass moments and bounded adaptive decorations, without a head-density hypothesis. [TEC](thermal-entire-calibration.md) pays complete-source coefficient stability and a quantified growing-moment certificate for localized Ising pair responses. Predecessor information, velocity decorrelation, amplification and the critical-path mismatch remain.

**Sixteenth-batch continuation.** [TMT](two-sided-merger-transport.md) supplies separate exact head and mass-weighted predecessor densities against the static squared-mass law. Tail entropy controls both component environments; a fixed-order head density bound pays the auxiliary response-source Gaussian factor and the calibrated fourth-order entire-source bound. The actual critical estimates, velocity concentration and calibration mismatch remain separate.

**Fifteenth-batch continuation.** [MPT](merger-palm-transport.md) identifies the merger law's exact head-cluster density against the static squared-mass law and gives finite convex entropy/density-moment certificates. A paid information budget transfers whole empirical environments and pays deletion of the selected edge; the two-component mass geometry, thermal amplification and actual density budget remain separate obligations.

**Fourteenth-batch continuation.** [MRL](merger-response-localization.md) pays the normalized shape response of complete even spin-heatbath score directions \(H_\tau K_\tau\), with an explicit odd-drift projection rate and source contact. This response quotient complements the positive merger-flow representation; it keeps the actual critical path fixed and retains the residual's thermal and variance-normalization terms. The remaining merger covariance is not inferred to vanish.

Date: 2026-10-29, America/Los_Angeles. Thirteenth exploration batch.
Pinned main: 2b532354e5aa6f78bc9cc850e06634421e28062e.
The complete [ENTRY.md](../ENTRY.md) was read.
Status: author derivations from the BP/GF inputs stated below;
not independent review, formal certification or a priority claim.

This note advances GF's remaining extensive response by giving an
exact finite representation in **openings that merge two
source-bearing clusters**. It does not replace the full score by
its first hardening term.

Three points are useful.

- BP's association and two-sided score comparison construct a
  common positive thermal opening flow and a bounded signed
  softness velocity, without a conditionally attractive soft
  bond heatbath or a spectral-gap assumption.
- The finite variance-calibration slope is the mean velocity
  under a positive merger-response law. The calibrated fourth
  shape response is a covariance under that law. This gives
  a finite convex sufficient certificate, and an entire-source
  representation with two cluster colors replaced by uniforms.
- At the original Ising endpoint a canonical heatbath flow
  identifies the velocity as a space-time average of BP's
  explicit local opening-degree ratio. The resulting bias is
  not the static IIC bias of IM. A finite three-vertex example
  has strictly positive calibrated fourth-shape response.

The representation and its coefficient bounds hold throughout
the small-softness interval for the complete actual quartic
action. The smallness needed by GF35 remains unproved.

## 1. Finite laws and the order of later limits

Let \(G=(V,E)\) be a finite connected free subgraph of the cubic
lattice, with bond space \(\Omega=\{0,1\}^E\). Use the actual
zero-field annealed quartic FK law \(\pi_{\tau,\beta}\) and
BP's complete bond log weight \(H_{\tau,\beta}\). At
\(\tau=0\), this is ordinary nearest-neighbor FK-Ising.

Work on BP's fixed small-softness and buffered coupling interval.
Write
\[
 A=\partial_\tau H_{\tau,\beta},\qquad
 B=\partial_\beta H_{\tau,\beta},\qquad
 |\Delta_e A|\le M,\quad \Delta_e B\ge m>0,\quad
 \Lambda=M/m>0 .
 \tag{GCR1}
\]
Enlarge \(\Lambda\) harmlessly if needed. Here
\(\Delta_e F(\omega)=F(\omega^{e,1})-F(\omega^{e,0})\).
Bond-independent constants in the scores do not matter.
All generated interactions and the complete remainder of BP4--BP7
remain in \(A,B\).

The law \(\pi_{\tau,\beta}\) has full support and is associated.
Thus BP10--BP12 imply
\[
 \operatorname{Cov}_\pi(F,\Lambda B+A)\ge0,\qquad
 \operatorname{Cov}_\pi(F,\Lambda B-A)\ge0
                   \quad\text{for every increasing }F.
 \tag{GCR2}
\]
Only this finite assertion is used to construct the flows.
In particular, no lattice condition for the soft bond law
conditioned on an arbitrary outside record is inserted.

Later one may evaluate these finite formulas along the actual
Lipschitz critical path \(\beta=b(\tau)\). The final limit order
remains GF's: integrate on the finite graph, take the graph limit,
then increase the source radius. No infinite random score or
pointwise infinite-volume flow is defined here.

## 2. A finite monotone-flow lemma and a common bounded velocity

An oriented opening arrow is a pair \(\xi=(\omega,e)\) with
\(\omega_e=0\); its head is \(\omega^{e,1}\). For an array of
arrow weights \(J\), set
\[
 (\operatorname{div}J)(\omega)
   =\sum_{\text{head}(\xi)=\omega}J(\xi)
       -\sum_{\text{tail}(\xi)=\omega}J(\xi).
\]
For any real bond function \(Q\), put
\(\nu_Q(\omega)=\pi(\omega)[Q(\omega)-E_\pi Q]\).

**Finite flow lemma.** There is a nonnegative \(J_Q\) with
\(\operatorname{div}J_Q=\nu_Q\) if and only if
\(\operatorname{Cov}_\pi(F,Q)\ge0\) for every increasing \(F\).
In that case
\[
 \operatorname{Cov}_\pi(F,Q)
       =\sum_\xi J_Q(\xi)\Delta_\xi F
                         \quad\text{for every real or complex }F.
 \tag{GCR3}
\]

Here is a direct finite-dimensional proof. The cone generated by
the incidence vectors
\(\mathbf1_{\text{head}(\xi)}-\mathbf1_{\text{tail}(\xi)}\) is a
closed polyhedral cone. If \(\nu_Q\) were outside it, separation
would produce a vector \(F\) nonnegative on every generating
incidence vector but negative on \(\nu_Q\).
The first condition says precisely that \(F\) is increasing;
the second contradicts the assumed covariance inequality.
Conversely, a nonnegative arrow representation pairs
nonnegatively with every increasing \(F\). Summation by parts
then proves GCR3 for every \(F\).

There is no inverse spectral-gap estimate in this argument.
The total flow is automatically finite and fixed by the
divergence:
\[
 \sum_\xiJ_Q(\xi)
   =\sum_\omega |\omega|\nu_Q(\omega)
   =\operatorname{Cov}_\pi(|\omega|,Q).
 \tag{GCR4}
\]
Indeed every opening increases \(|\omega|\) by one.

Apply the lemma separately to \(Q_\pm=\Lambda B\pm A\).
For any resulting nonnegative flows \(J_\pm\), define
\[
 J_B=\frac{J_++J_-}{2\Lambda},\qquad
 J_A=\frac{J_+-J_-}{2},\qquad
 r(\xi)=
 \begin{cases}
 J_A(\xi)/J_B(\xi),&J_B(\xi)>0,\\
 0,&J_B(\xi)=0.
 \end{cases}
 \tag{GCR5}
\]
Then
\[
 \boxed{
 \begin{gathered}
 \operatorname{div}J_B=\nu_B,\qquad
 \operatorname{div}J_A=\nu_A,\qquad
 J_B\ge0,\qquad |J_A|\le\Lambda J_B,\qquad |r|\le\Lambda,\\
 \operatorname{Cov}_\pi(F,A+hB)
       =\sum_\xiJ_B(\xi)[r(\xi)+h]\Delta_\xi F .
 \end{gathered}}
 \tag{GCR6}
\]
This holds for every scalar \(h\) and every \(F\), with the
**same** flows for all observables and sources.

The flows are generally nonunique. They can be selected
measurably in the finite parameters: use the first admissible
linearly independent set of incidence columns in a fixed
ordering, solve its finite linear system, and use it on the
Borel region where its coefficients are nonnegative. Conic
Caratheodory reduction supplies such a set whenever the
divergence belongs to the cone. There are only finitely many
choices. GCR4 and the finite score bounds give an integrable
selection on every finite parameter interval.

A refined interval is also possible. If
\(\ell B\le_{\rm inc} A\le_{\rm inc}uB\), meaning that
\(A-\ell B\) and \(uB-A\) are increasing, the same construction
gives \(r\in[\ell,u]\). This uses the flows of those two
increasing-score covariances. BP17--BP20 supplies such sharper
hard-endpoint bounds. It does not identify the critical slope.

## 3. Literal cluster-merger increments

Fix a nonzero source \(w_x\ge0\). Let
\[
 M_C=\sum_{x\in C}w_x,\qquad
 \mathsf T=\sum_CM_C^2,\qquad
 \mathsf U=\sum_CM_C^4,\qquad
 \mathsf F_4=3\mathsf T^2-2\mathsf U,\qquad
 W=E_\pi\mathsf T .
 \tag{GCR7}
\]
Conditional fair cluster coloring gives
\(E_\varepsilon S_w^2=\mathsf T\) and
\(E_\varepsilon S_w^4=\mathsf F_4\).
The normalized fourth moment is
\(\kappa=E_\pi\mathsf F_4/W^2\).

Consider an opening arrow in its closed-edge tail configuration.
If its endpoints are already connected, all these source-mass
observables are unchanged. Otherwise let \(C,D\) be the two
clusters it joins and put \(a=M_C\), \(d=M_D\). Then
\[
 \Delta\mathsf T=2ad,\qquad
 \Delta\mathsf U=4a^3d+6a^2d^2+4ad^3,
\]
\[
 \boxed{
 \Delta\mathsf F_4
    =4ad\,\mathsf D,\qquad
 \mathsf D=3\mathsf T-2(a^2+d^2)
          =a^2+d^2+3\sum_{C'\ne C,D}M_{C'}^2 .}
 \tag{GCR8}
\]
All \(\mathsf T\)'s on the right refer to the closed-edge tail.
The \(a^2d^2\) terms cancel exactly in this calculation.

If either cluster has zero source mass, these increments vanish.
Thus every response in GCR6 for this source uses only arrows
joining **two distinct source-bearing clusters**. Updates inside
an existing cluster, or joining a source-free cluster, contribute
zero. This is an exact deletion of those arrows, with no
probabilistic estimate and no truncation of the action.

Set
\[
 \Theta_w=\operatorname{Cov}_\pi(\mathsf T,B)
               =\sum_{\rm mergers}2ad\,J_B,\qquad
 \Gamma_w=\Theta_w/W .
 \tag{GCR9}
\]
For the reference bumps in BP22--BP24, \(\Theta_w>0\) by
the actual strict sign thermal inequality. If a degenerate
source has \(\Theta_w=0\), all the nonnegative weights
\(2adJ_B\) vanish and the corresponding variance/source
statements are handled without dividing by \(\Theta_w\).

For \(\Theta_w>0\), define a probability law on opening arrows
by
\[
 \boxed{
 \mathbb M_w(\xi)=\frac{2ad\,J_B(\xi)}{\Theta_w},\qquad
 \overline r=E_{\mathbb M_w}r,\qquad
 \widehat{\mathsf D}=\mathsf D/W .}
 \tag{GCR10}
\]
It is a **thermal merger-response law**, distinct from IM's
static squared-cluster-mass law \(\mathbb Q_w\).
It records a closed configuration and an opening that joins two
of its source-bearing clusters, weighted by the thermal flow.

For a finite differentiable path \(\beta=\gamma(\tau)\),
GCR6 gives
\[
 \frac{d}{d\tau}\log W
       =\Gamma_w(\overline r+\gamma'),\qquad
 \Gamma_w=\partial_\beta\log W .
 \tag{GCR11}
\]
The fourth-moment derivative is
\[
 \boxed{
 \frac{d\kappa}{d\tau}
   =2\Gamma_w E_{\mathbb M_w}
        \bigl[(r+\gamma')
                (\widehat{\mathsf D}-\kappa)\bigr].}
 \tag{GCR12}
\]
This is exactly GF26 expressed through cluster openings.
The complete soft action remains in the common flow and velocity.

## 4. Calibration removes the mean velocity, not its correlations

At a given finite parameter point, the instantaneous slope
holding this sign variance fixed is
\[
 \gamma'_w=-\overline r
     =-\frac{\operatorname{Cov}_\pi(\mathsf T,A)}
                   {\operatorname{Cov}_\pi(\mathsf T,B)} .
 \tag{GCR13}
\]
Along BP's actual finite sign-variance calibration curve for
this same graph and source, GCR13 is its ordinary derivative.
The bound \(|r|\le\Lambda\) immediately recovers
\(|\gamma'_w|\le\Lambda\).

The calibrated normalized fourth response becomes
\[
 \boxed{
 \left.\frac{d\kappa}{d\tau}\right|_{\rm calibrated}
       =2\Gamma_w\,
            \operatorname{Cov}_{\mathbb M_w}
                          (r,\widehat{\mathsf D}).}
 \tag{GCR14}
\]
For an arbitrary path, including the actual critical path
at a.e. differentiability point, the exact decomposition is
\[
 \frac{d\kappa}{d\tau}
  =2\Gamma_w\operatorname{Cov}_{\mathbb M_w}
                          (r,\widehat{\mathsf D})
       +(\overline r+\gamma')\,\partial_\beta\kappa,
\]
\[
 \partial_\beta\kappa
       =2\Gamma_w
           \left(E_{\mathbb M_w}\widehat{\mathsf D}-\kappa\right).
 \tag{GCR15}
\]
Thus the two finite quantities to control are velocity
correlations under the merger bias, and the mismatch between
the path slope and the variance-calibration slope, multiplied
by the actual normalized thermal response.

Although the positive law and velocity depend on the chosen
flow, the displayed mean, thermal moment, and covariance do not:
\[
 \begin{split}
 \overline r&=\frac{\operatorname{Cov}(\mathsf T,A)}{\Theta_w},\\
 E_{\mathbb M_w}\widehat{\mathsf D}
       &=\frac{\operatorname{Cov}(\mathsf F_4,B)}
                                      {2\Theta_w W},\\
 \operatorname{Cov}_{\mathbb M_w}(r,\widehat{\mathsf D})
       &=\frac{
          \Theta_w\operatorname{Cov}(\mathsf F_4,A)
          -\operatorname{Cov}(\mathsf T,A)
                         \operatorname{Cov}(\mathsf F_4,B)}
                                      {2\Theta_w^2W}.
 \end{split}
 \tag{GCR16}
\]
Changing the flow cannot turn a nonzero calibrated shape
response into zero.

Static IIC scalarization supplies expectations of bounded
marks under a root in one source-biased cluster. It does not
supply the covariance in GCR14. In particular the velocity
\(r\), even though bounded, is not asserted to be a local
bond mark or to have the IIC expectation of BP's opening
degree statistic.

## 5. Entire sources and two uniform cluster colors

For the single normalized positive source, put
\[
 F_z=\prod_C\cosh(zM_C/\sqrt W),\qquad
 J_z=z\partial_zF_z .
\]
The source moment generating function is \(E_\pi F_z\).
On a merger of masses \(a,d\), the exact addition formula gives
\[
 \Delta F_z
    =\sinh(za/\sqrt W)\sinh(zd/\sqrt W)
          \prod_{C'\ne C,D}\cosh(zM_{C'}/\sqrt W).
 \tag{GCR17}
\]
No quotient by a complex \(\cosh\) is used.

Let \(U,V\) be independent uniform variables on \([-1,1]\),
and let the remaining clusters have independent fair signs
\(\varepsilon_{C'}\). Define the auxiliary conditional field
\[
 Y_\xi=\frac{aU+dV+\sum_{C'\ne C,D}M_{C'}\varepsilon_{C'}}{\sqrt W},
 \qquad
 \mathcal U_\xi(z)=E_{U,V,\varepsilon}e^{zY_\xi}.
 \tag{GCR18}
\]
The subscript \(\xi\) denotes the opening arrow.
The identity \(\sinh t/t=E e^{tU}\), with its value at zero
defined by continuity, yields
\[
 \frac{\Delta F_z}{2ad}
       =\frac{z^2}{2W}\mathcal U_\xi(z),\qquad
 \mathcal U_\xi(0)=1,\qquad
 E_{U,V,\varepsilon}Y_\xi^2
            =\widehat{\mathsf D}/3 .
 \tag{GCR19}
\]
Only the two merged cluster colors have changed. This auxiliary
experiment is a representation of the derivative; it is not
claimed to be the original FK coloring law.

Include the derivative of \(W^{-1/2}\) in the source.
Equations GCR10--GCR11 and GCR17--GCR19 give
\[
 \boxed{
 \begin{split}
 \frac{d}{d\tau}E_\pi F_z
 =\frac{\Gamma_w}{2}\bigg\{&
 z^2\operatorname{Cov}_{\mathbb M_w}(r,\mathcal U_\xi(z))\\
 &+(\overline r+\gamma')
       \left[z^2E_{\mathbb M_w}\mathcal U_\xi(z)-E_\pi J_z\right]
                         \bigg\}.
 \end{split}}
 \tag{GCR20}
\]
On the variance-calibration curve this reduces to
\[
 \boxed{
 \left.\frac{d}{d\tau}E_\pi F_z\right|_{\rm calibrated}
       =\frac{\Gamma_wz^2}{2}
             \operatorname{Cov}_{\mathbb M_w}
                                  (r,\mathcal U_\xi(z)).}
 \tag{GCR21}
\]
These are identities of entire functions in \(z\) on each finite
graph. The constant and quadratic terms vanish automatically:
\(\mathcal U_\xi(z)=1+z^2\widehat{\mathsf D}/6+O(z^4)\).
The fourth derivative of GCR21 is exactly GCR14.

Uniform bounds on the ordinary critical magnetic sources do
not automatically give uniform exponential moments under
\(\mathbb M_w\). GCR21 displays the additional response-biased
experiment whose correlation must be controlled.

### 5.1 Several signed or complex Schwartz sources

There is an exact version for GF27's full source family without
requiring each test to be supported where the reference bump
is positive. On the finite graph, let
\[
 v_x=w_x+\sum_{j=1}^m|u_{j,x}|,\qquad
 \theta_C=W^{-1/2}\sum_j z_j\sum_{x\in C}u_{j,x},
 \qquad F_z=\prod_C\cosh\theta_C,
\]
and let \(J_z=\sum_jz_j\partial_{z_j}F_z\).
Construct \(\Theta_v,\mathbb M_v\) with the positive source
\(v\), using the same common flows.

For a merger set \(a_v=\sum_Cv\), \(d_v=\sum_Dv\),
\(a_w=\sum_Cw\), \(d_w=\sum_Dw\), and define
\[
 K_\xi(z)=
 \frac{\sinh\theta_C\,\sinh\theta_D
             \prod_{C'\ne C,D}\cosh\theta_{C'}}{2a_vd_v},
 \qquad q_\xi=\frac{a_wd_w}{a_vd_v}\in[0,1].
 \tag{GCR22}
\]
Terms with \(a_vd_v=0\) are omitted: then all corresponding
source and reference increments vanish. The finite entire
response is
\[
 \boxed{
 \frac{d}{d\tau}E_\pi F_z
  =\Theta_v E_{\mathbb M_v}
      \left[(r+\gamma')
        \left(K_\xi(z)-\frac{q_\xi}{2W}E_\pi J_z\right)\right].}
 \tag{GCR23}
\]
This is the full source-normalized response, including every
normalizer term, with a positive response law and a uniformly
bounded signed velocity. It also covers Schwartz tests
restricted to a finite graph. Its fixed complex source
derivatives give all mixed moment identities.

## 6. A finite convex certificate for the calibrated fourth response

A positive representation is useful only if its costs can be
stated explicitly. Define the finite nonempty set
\[
 \mathcal F_{A,B}
   =\{(J_A,J_B):
        \operatorname{div}J_A=\nu_A,\
        \operatorname{div}J_B=\nu_B,\
        J_B\ge0,\ |J_A|\le\Lambda J_B\}.
 \tag{GCR24}
\]
It is a compact polytope: GCR4 fixes
\(\sum J_B=\operatorname{Cov}(|\omega|,B)\), and the
pointwise velocity bound controls \(J_A\).
The coefficients \(\overline r\) and
\(\overline D=E_{\mathbb M_w}\widehat{\mathsf D}\)
are intrinsic by GCR16.

For a fixed \(\eta>0\), set
\[
 \begin{split}
 \mathcal C_\eta(J_A,J_B)
  =\sum_{\rm mergers}\frac{2ad}{\Theta_w}
       \left[
        \eta\,\frac{(J_A-\overline rJ_B)^2}{J_B}
        +\eta^{-1}J_B
                (\widehat{\mathsf D}-\overline D)^2
       \right].
 \end{split}
 \tag{GCR25}
\]
At \(J_B=0\), the first term is zero, since \(J_A=0\).
It is the continuous extension on the bounded-ratio feasible
set. This expression equals
\[
 \eta\,\operatorname{Var}_{\mathbb M_w}(r)
       +\eta^{-1}\operatorname{Var}_{\mathbb M_w}
                                         (\widehat{\mathsf D}).
\]
The first summand is a quadratic perspective, and the second
is linear in \(J_B\). Consequently minimizing GCR25 over
GCR24 is a finite convex problem and a minimum is attained.

Cauchy--Schwarz followed by \(2xy\le\eta x^2+\eta^{-1}y^2\)
gives the paid certificate
\[
 \boxed{
 \left|\left.\frac{d\kappa}{d\tau}\right|_{\rm calibrated}\right|
       \le\Gamma_w
          \inf_{(J_A,J_B)\in\mathcal F_{A,B}}
                                      \mathcal C_\eta(J_A,J_B).}
 \tag{GCR26}
\]
This holds for every fixed \(\eta>0\); it may be optimized
afterwards. For a general finite path,
\[
 \left|\frac{d\kappa}{d\tau}\right|
  \le \Gamma_w\mathcal C_\eta(J_A,J_B)
       +|\overline r+\gamma'|\,|\partial_\beta\kappa|.
 \tag{GCR27}
\]
The entire-source counterpart follows directly from GCR20,
using the finite variance of \(\mathcal U_\xi(z)\) under
\(\mathbb M_w\), or from GCR23 for several tests.

No small value for this certificate is asserted at a growing
critical scale. In particular \(\Gamma_w=\partial_\beta\log W\)
is a thermal amplification factor, not a bounded constant
provided by the local score norm. The certificate avoids
replacing a needed response estimate by an assumed uniform
Glauber spectral gap.

## 7. The Ising endpoint has a canonical disagreement representation

At \(\tau=0\) there is a particularly explicit choice of the
flows. This subsection is confined to ordinary finite
FK-Ising; it is not a conditional-attractiveness assertion
for the soft bond marginal.

Let \(E_e\) be conditional expectation given all bonds other
than \(e\), and let
\(\mathcal H=\sum_e(I-E_e)\) be the positive heatbath operator.
All conditional edge probabilities lie strictly between zero
and one, so the finite chain is irreducible. For a score \(Q\),
\[
 u_Q=\mathcal H^{-1}(Q-EQ)
       =\int_0^\infty P_t(Q-EQ)\,dt
 \tag{GCR28}
\]
on the centered finite-dimensional subspace. This is a finite
identity, without any uniform estimate for the inverse.

Write \(p_e(\omega_{-e})\) for the ordinary FK conditional
open probability, and \(\pi_{-e}\) for the outside marginal.
Conditional integration by parts gives
\[
 \operatorname{Cov}_\pi(F,Q)
 =\sum_{\omega_{-e},e}
    \pi_{-e}p_e(1-p_e)\,
                 \Delta_eF\,\Delta_eu_Q .
 \tag{GCR29}
\]
The conditional probability is \(p=1-e^{-2\beta}\) when
the endpoints are already connected without \(e\), and
\(p/(2-p)\) otherwise. It is increasing in the outside
record. A shared-uniform heatbath coupling therefore
preserves order, so \(P_t\) preserves increasing functions.
For \(Q_\pm=\Lambda B\pm A\), this makes
\(\Delta_eu_{Q_\pm}\ge0\). Hence
\[
 J_B=\pi_{-e}p_e(1-p_e)\Delta_eu_B,\qquad
 J_A=\pi_{-e}p_e(1-p_e)\Delta_eu_A
 \tag{GCR30}
\]
is a feasible common flow from Section 2.

At the hard endpoint
\[
 B=c_\beta|\omega|+\text{constant},\qquad c_\beta=2/p.
\]
Start the ordered heatbath coupling from the two endpoints
of an opening arrow. At each time \(t\), join its lower
record to its upper record by opening their disagreeing
edges in a fixed deterministic order. Telescoping any
function along that chain and integrating in time gives
\[
 r(\xi)=
 \frac{\displaystyle
       \int_0^\infty E\!
         \sum_{j\in\mathscr D_t}
                    \Delta_{e_j}A(\zeta_{t,j})\,dt}
      {\displaystyle
       c_\beta\int_0^\infty E|\mathscr D_t|\,dt}.
 \tag{GCR31}
\]
Here \(\zeta_{t,j}\) is the intermediate closed-edge record,
and \(\mathscr D_t\) is the disagreement set.
The denominator is strictly positive: for a short initial
time the initial disagreement persists with positive
probability. It is finite by finite-chain convergence.
Thus \(r(\xi)\) is a positive weighted average of the local
ratios \(\Delta_eA/c_\beta\), over a disagreement history.

BP4--BP6 gives the exact endpoint derivative
\(A=\tfrac18\sum_xc_x+\text{constant}\).
For an opening \(e=xy\) in a closed-edge record, let
\(K=k_x+k_y\) and \(d_*=d_x+d_y\), retaining actual graph
degrees. BP17 yields the explicit ratio
\[
 \boxed{
 \frac{\Delta_eA}{c_\beta}
  =\frac p{16}
       \left[B_\beta^2(K+1)-\beta B_\beta d_*
                   -3B_\beta-h_\beta\right],
 \quad B_\beta=2\beta/p,\quad
 h_\beta=\beta^2\operatorname{csch}^2\beta .}
 \tag{GCR32}
\]
Equations GCR31--GCR32 are an exact interpretation of the
finite calibrated slope as an average of a local opening
degree statistic. However, its sampling law includes a
thermal merger arrow, two coupled configurations, a time,
and a disagreement location. It is not an ordinary local
FK law or IM's one-cluster IIC law.

The first action's degree-square term has therefore not
disappeared. Its response is encoded in correlations of
this disagreement-averaged velocity with the initial
merger's source-mass geometry.

## 8. A finite nonzero calibrated geometry response

A strict example shows that variance calibration does not
algebraically cancel the fourth response. Use the free path
\(1-2-3\), a subgraph of the cubic lattice, and source
\(w=(1,2,1)\). This is a finite calculation, not a
counterexample to critical three-dimensional universality.

At \(\tau=0\), the two FK edges \(X,Y\) are independent
Bernoulli variables with
\[
 q=p/(2-p)=\tanh\beta\in(0,1).
\]
The exact first softness score is
\[
 A=\alpha(X+Y)+\delta XY+\text{constant},\qquad
 \alpha=\frac{B_\beta^2-3\beta B_\beta-3B_\beta-h_\beta}{8},
 \qquad \delta=\frac{B_\beta^2}{8}>0 .
 \tag{GCR33}
\]
The actual graph degrees \(1,2,1\) have been used.
The mixed term comes from the middle vertex's degree square.
The thermal score is \(B=c_\beta(X+Y)+\text{constant}\).

The source-mass quantities can be checked directly:

| \((X,Y)\) | \(\mathsf T\) | \(\mathsf F_4\) |
| --- | ---: | ---: |
| \((0,0)\) | 6 | 72 |
| \((1,0)\) or \((0,1)\) | 10 | 136 |
| \((1,1)\) | 16 | 256 |

Equivalently,
\[
 \mathsf T=6+4(X+Y)+2XY,\qquad
 \mathsf F_4=72+64(X+Y)+56XY,\qquad
 W=6+8q+2q^2.
 \tag{GCR34}
\]

The independent heatbath operator has eigenvalue one on
\(X-q,Y-q\) and eigenvalue two on \((X-q)(Y-q)\). Therefore
\[
 u_A=(\alpha+\delta q)(X+Y-2q)
                      +\tfrac\delta2(X-q)(Y-q),
 \qquad
 r_e=\frac{\alpha+\tfrac\delta2(q+X_{\rm other})}{c_\beta}.
 \tag{GCR35}
\]
Under \(\mathbb M_w\), the two edge choices are symmetric and
\[
 \mathbb M_w(X_{\rm other}=1)=\frac{3q}{2+q},\qquad
 \widehat{\mathsf D}=\frac{8+2X_{\rm other}}{W},\qquad
 \Gamma_w=\frac{4c_\beta q(1-q)(2+q)}{W}.
 \tag{GCR36}
\]
The velocity and merger geometry are strictly positively
correlated. GCR14 gives
\[
 \boxed{
 \left.\frac{d}{d\tau}
      \frac{E S_w^4}{(E S_w^2)^2}
           \right|_{\tau=0,\ {\rm sign\ variance\ calibrated}}
   =\frac{48\delta\,q^2(1-q)^2}{(2+q)W^2}>0 .}
 \tag{GCR37}
\]
The calibration exists through zero by the finite smooth
action and its strictly positive thermal variance derivative.

For a direct algebra check, use
\[
 \operatorname{Cov}(\mathsf T,X+Y)
        =4q(1-q)(2+q),\qquad
 \operatorname{Cov}(\mathsf T,XY)
        =2q^2(1-q)(5+q).
\]
The calibrated tangent removes the \(\alpha\) term and gives
\[
 W^{-2}\delta\left[
  \operatorname{Cov}(\mathsf F_4,XY)
  -\frac{\operatorname{Cov}(\mathsf T,XY)}
         {\operatorname{Cov}(\mathsf T,X+Y)}
              \operatorname{Cov}(\mathsf F_4,X+Y)\right],
\]
which simplifies to GCR37.

The four-state table also gives the exact polynomial identity
\[
 \operatorname{Cov}(\mathsf F_4,XY)
       \operatorname{Cov}(\mathsf T,X+Y)
 -\operatorname{Cov}(\mathsf T,XY)
       \operatorname{Cov}(\mathsf F_4,X+Y)
       =192q^3(1-q)^3.
\]
This finite coefficient was checked by exact rational polynomial
arithmetic, without a numerical value of the critical coupling.

This example uses the exact first derivative of the actual
quartic sign law, not a separately chosen perturbed FK
measure. At fixed finite graph it also retains the source
calibration. It does not include the finite-scale physical
radial-source correction, which is a different term in GF.
Its purpose is to show that the remaining raw geometry
response is not an identically vanishing algebraic contact.

## 9. What the representation changes in the critical task

For each finite observation graph and a.e. \(\tau\), choose
the common flows for the complete scores at
\((\tau,b(\tau))\). Substituting \(h=b'(\tau)\) in GCR6,
or directly using GCR23, gives exactly GF22--GF27.
The finite measurable flows and all source products are
integrable on the compact softness interval.

Consequently the ordered limits of their **contracted**
integrals already exist by GF18/GF23:
\[
 \lim_{L\to\infty}\int_0^T
   \Theta_{v,R,L}\,
   E_{\mathbb M_{v,R,L}}
      \left[(r+b')
          \left(K_\xi(z)-\frac{q_\xi}{2W_{R,L}}E_\pi J_z\right)
      \right]\,d\tau
       =\mathcal I^S_{z,R}(T).
 \tag{GCR38}
\]
There is no assertion that the individual flows, merger laws,
thermal amplification factors, or pointwise integrands have
thermodynamic limits.

For the normalized fourth moment, GCR27 gives a concrete
sufficient condition:
\[
 \lim_{R\to\infty}\limsup_{L\to\infty}
 \int_0^T
  \left[
   \Gamma_{w,R,L}\mathcal C_\eta(J_A,J_B)
    +|\overline r_{R,L}+b'|\,
                         |\partial_\beta\kappa_{R,L}|
  \right]\,d\tau=0 .
 \tag{GCR39}
\]
The limsup does not presume a separate limit of the
nonnegative certificate costs. The entire-source version
uses GCR20 or GCR23 and must hold locally uniformly on each
finite source plane. No vanishing of GCR39 is proved here.

On the calibration graph itself the second term vanishes.
On a separate finite observation graph it generally does not.
BP's selected calibration paths may still be used through
GF34: first pay the finite observation tube, then take the
graph and source-scale limits. Weak-* convergence of the
calibration slopes does not by itself give a pointwise
limit for \(\overline r_{R,L}\) or control its product with
a growing thermal response.

The new restriction is precise: the geometric response can
be tested entirely through a positive law of mergers of two
source-bearing clusters and one bounded tangent velocity.
All action orders, boundary degrees, thermal subtraction
and arbitrary finite source families are retained.
The missing estimate concerns this **response-weighted**
law and its thermal amplification. Static IIC mark means
and a local norm bound on the action do not supply it.

The original non-Gaussian conformal limit, same-model
scale convergence and fixed pure-power normalization remain
open.

## Sources and derivation scope

- [BP](bond-parameter-comparison.md), BP4--BP17 and
  BP22--BP27: complete bond action and its derivatives,
  actual association, uniform monotone score cone,
  strict thermal variance response and finite calibrations.
  The relevant sections were read directly.
- [GF](critical-geometric-flow.md), GF1--GF36:
  complete raw-sign/physical endpoint relation, source
  normalization, Lipschitz critical path, and the required
  integrated thermodynamic limit. Read for this continuation.
- [SX](six-color-response.md), SX23--SX33 and SX46:
  exact geometric law, first bond-action coefficient,
  full remainder and its consistency with the sign action.
  Those sections were read; unchanged expansion proofs
  were not independently re-audited.
- The finite opening-flow lemma, its common-flow construction,
  merger increments, calibrated/entire source formulas,
  convex certificate, disagreement representation and
  three-vertex calculation are derived in this note.
  They add no published global mixing or spectral-gap input.

