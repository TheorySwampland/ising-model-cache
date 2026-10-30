# The full magnetic-source contact cost along pressure calibrations

Date: 2026-10-28, America/Los_Angeles. Seventh exploration batch,
starting at main bf302bbe86c31ecef94fc7b8ae8ce0ceb0f332eb.
The root guide and unit ENTRY.md were read in full. Other units
remain read-only. These are author derivations, not an independent
review or a literature-priority claim.

## 1. Result and model boundary

The singular radial velocity in the exact quartic hardening flow
has a uniformly controlled contribution to the **complete magnetic
log generating function**. This strengthens a fixed-moment contact
estimate at the particular pressure interface of this unit.

Let \(G=(V,E)\) be a finite free graph of maximum degree \(D\), and
use the actual physical quartic measure
\[
 d\mu_{\tau,J,\mathbf h}(\phi)\ \propto\
 \exp\left\{\sum_{\{x,y\}\in E}J_{xy}\phi_x\phi_y
                 +\sum_xh_x\phi_x
                 -\tau^{-1}\sum_x(\phi_x^2-1)^2\right\}d\phi .
 \tag{PCt1}
\]
Assume \(0\le J_{xy}\le B\), \(|h_x|\le H\), and
\(0<\tau\le\tau_0(D,B,H)\). Constants below are independent
of the graph, its volume, the sign record, and \(\tau\).
The same statements apply to bounded-degree periodic graphs.

Use the exact odd one-site velocity \(v_\tau\) of session 7,
QG2--QG7. If \(s_x=\operatorname{sign}\phi_x\), write
\[
 \bar v_x(s)=E_{\tau,J,0}[v_\tau(\phi_x)\mid s],
 \qquad
 \eta_x=v_\tau(\phi_x)-\bar v_x(s).
 \tag{PCt2}
\]
The centering in PCt2 is always at **zero physical source**,
at the current \(\tau,J\). Then the full physical-source law satisfies
\[
 \boxed{
 E_{\tau,J,\mathbf h}\sum_xh_x\eta_x
 =\frac1{16}\|\mathbf h\|_2^2+\epsilon_{\tau,J}(\mathbf h),
 \qquad
 |\epsilon_{\tau,J}(\mathbf h)|
                \le C\tau\|\mathbf h\|_2^2.}
 \tag{PCt3}
\]
In particular its absolute contribution is at most
\(C\|\mathbf h\|_2^2\), with no negative power of softness.
For sufficiently small \(\tau_0\), the expression on the left
is also bounded below by \(\|\mathbf h\|_2^2/32\).
No attraction or typicality assumption is placed on the
conditioned sign record.

For a homogeneous source \(h\), this is an explicit \(h^2/16\)
contact per site, up to \(O(\tau h^2)\).
Along the pressure calibrations PH5, its relative integrated
cost is \(O(\tau_*h^2/F_0)\). At a second source \(\lambda h\),
subtracting \(\lambda^2\) times the calibration equation cancels
the displayed contact. The remaining error is
\(O(\tau_*^2\lambda^2h^2)\) per site, uniformly for bounded
source ratios. Section 4 keeps the interaction and conditional-mean
responses which this estimate does not control.

## 2. Bounded physical tilts in the actual conditional amplitude law

This section extends the already proved conditional amplitude
estimates of session 7, QG15--QG25. Their zero-source conclusions
are inputs, not new results here. The extension keeps the actual
physical source during the conditional calculation.

Set \(t=\sqrt{\tau/8}\), and write
\(\phi_x=s_x(1+tz_x)\), \(z_x>-1/t\). Conditional on an
arbitrary complete sign record \(s\), the exact density factors
into one-site densities and weak residual edges. The one-site
factor, apart from its normalization, is
\[
 \exp\left[
 -\frac{z_x^2}{2}-\frac{tz_x^3}{2}
 -\frac{t^2z_x^4}{8}
 +t(b_x+s_xh_x)z_x\right]\mathbf1_{\{z_x>-1/t\}},
 \qquad b_x=s_x\sum_{y\sim x}J_{xy}s_y,
 \tag{PCt4}
\]
and an edge contributes
\[
 \exp(t^2J_{xy}s_xs_yz_xz_y).
 \tag{PCt5}
\]
The constants \(\exp(h_xs_x)\) have no effect on this conditional
law. Thus adding the physical field changes the one-site tilt
from \(tb_x\) to \(t(b_x+s_xh_x)\); the residual interaction
is unchanged. In particular
\(|b_x+s_xh_x|\le DB+H\).

QG21--QG24 allow bounded one-site tilts, including a fixed
complex neighborhood when differentiated. After increasing
their fixed tilt bound to cover PCt4, their Gaussian domination,
marked moments, and connected expansion remain uniform.
For example, the expansion parameter is still \(CBt^2\) per
edge, and their sufficient connected-support criterion is
satisfied by taking \(\tau_0\) smaller. None of these steps
uses high-temperature control of the signs.

For the conditional means at field \(\mathbf h\), define
\[
 m_x^{\mathbf h}(s)=E[\phi_x\mid s;\mathbf h],\qquad
 \bar v_x^{\mathbf h}(s)=E[v_\tau(\phi_x)\mid s;\mathbf h].
 \tag{PCt6}
\]
The two-marked conditional estimates therefore give, for every
real vector \(u\),
\[
 \left\|\sum_xu_x(\phi_x-m_x^{\mathbf h})\right\|_{2,s,\mathbf h}
                  \le C\sqrt\tau\,\|u\|_2,\qquad
 \left\|\sum_xu_x(v_\tau(\phi_x)-\bar v_x^{\mathbf h})\right\|_{2,s,\mathbf h}
                  \le C\tau^{-1/2}\|u\|_2.
 \tag{PCt7}
\]
Already their product bounds the conditional covariance of the
two sums by \(C\|u\|_2^2\). To retain the leading contact
coefficient, we need the next, local mixed estimate.

### 2.1 The conditional mixed susceptibility

For every sign record and every bounded real physical field,
put
\[
 K_{xy}(s,\mathbf h)
 =\operatorname{Cov}_{s,\mathbf h}
             (v_\tau(\phi_x),\phi_y)
 =\partial_{h_y}\bar v_x^{\mathbf h}(s).
 \tag{PCt8}
\]
Then
\[
 \boxed{
 K_{xy}(s,\mathbf h)=\frac{\delta_{xy}}{16}
                         +R_{xy}(s,\mathbf h),\qquad
 \sup_x\sum_y|R_{xy}|+
 \sup_y\sum_x|R_{xy}|\le C\tau.}
 \tag{PCt9}
\]
There is no claim that the nonsymmetric matrix \(K\) is itself
a covariance matrix of one vector of observables. PCt9 is a
mixed-covariance estimate.

Here is a direct marked-expansion proof, including its order
in \(\tau\). The QG21 velocity expansion at one site is
\[
 v_\tau(s(1+tz))
 =s\left[\frac z{16t}-\frac{z^2+2}{32}
       +t\left(\frac{z^3}{32}+\frac{3z}{16}\right)\right]
       +O_{L^p}(t^2).
 \tag{PCt10}
\]
All remainders and their bounded-tilt moments use QG22.
For the one-site factor in PCt4, write \(a=b_x+s_xh_x\).
Its density relative to a standard Gaussian has first-order
term \(t(az-z^3/2)\), which is odd. Hence, uniformly for
bounded \(a\),
\[
 \operatorname{Var}z=1+O(t^2),\quad
 \operatorname{Cov}(z^2,z)=O(t),\quad
 \operatorname{Cov}(z^3,z)=O(1).
 \tag{PCt11}
\]
The cutoff error is exponentially small in \(1/\tau\), as
in the inherited one-site estimates. Since
\(\phi=s(1+tz)\), the first term of PCt10 contributes
\(\operatorname{Var}z/16\) to the mixed covariance.
The next two terms contribute \(O(t^2)\), by PCt11.
The remainder contributes \(O(t^3)\) by its moment bound
paired with the centered \(tz\). Thus the one-site mixed
covariance is \(1/16+O(t^2)\).

Every additional connected term touching an interaction edge
has at least one factor \(CBt^2\). The velocity mark has
size \(O(t^{-1})\), whereas differentiating with respect to
a physical field inserts a centered mark of size \(O(t)\).
The two factors cancel. Consequently the connected mixed
term is bounded by \(C(CBt^2)^m\), where \(m\ge1\) is
the number of connecting edge factors. The identical bound
applies to an onsite correction with an attached edge.
For distinct \(x,y\), the support must connect both marked
sites. Sum the connected-support majorant of QG24 with either
marked endpoint as anchor. Both anchored sums are \(O(t^2)\);
the number of possible second marked sites is absorbed by
the positive support exponent already present in that criterion.
This proves both row and column bounds in PCt9, since
\(t^2=\tau/8\).

Equivalently, one may differentiate the field-dependent
version of QG18:
\[
 \bar v_x^{\mathbf h}(s)=
 \frac{\sum_{y\sim x}J_{xy}s_y-3s_x+h_x}{16}
                         +\mathcal R_{\tau,x}(s,\mathbf h).
 \tag{PCt12}
\]
Its complete connected remainder has rooted norm \(O(\tau)\);
the mixed marked argument just given supplies the summable
field derivatives of that remainder. Formula PCt9 does not
follow merely by differentiating a pointwise \(O(\tau)\)
symbol without this derivative control.

## 3. The complete tilted expectation

Fix \(s\). Interpolate the actual conditional physical source
from zero to \(\mathbf h\), retaining its normalization:
\[
 \begin{split}
 E_{s,\mathbf h}\sum_xh_x\eta_x
 &=\sum_xh_x[\bar v_x^{\mathbf h}(s)-\bar v_x^0(s)]\\
 &=\int_0^1\sum_{x,y}h_xh_yK_{xy}(s,\theta\mathbf h)\,d\theta .
 \end{split}
 \tag{PCt13}
\]
By PCt9 and the row/column Schur bound,
\[
 \left|\sum_{x,y}h_xh_yR_{xy}(s,\theta\mathbf h)\right|
                        \le C\tau\|\mathbf h\|_2^2.
 \tag{PCt14}
\]
This proves PCt3 conditionally on every sign record.
Averaging against the **actual field-tilted sign marginal**
proves it unconditionally, with exactly the same error.
There is no change to the sign-record probabilities and no
replacement by independent signs.

For just the coarser \(C\|\mathbf h\|_2^2\) estimate, PCt7
inserted directly into PCt13 would suffice. The extra
mixed expansion identifies the universal \(1/16\) term and
pays its uniform \(O(\tau)\) remainder.

## 4. Exact pressure transport and a second-source cancellation

Now let \(J_{xy}(\tau)=\beta(\tau)\) on every present edge,
where \(\beta\) is any finite \(C^1\) path in a fixed bounded
positive interval. At positive softness, set
\[
 \mathscr B_\tau=
 \beta'(\tau)\sum_{\{x,y\}\in E}\phi_x\phi_y+
 \beta(\tau)\sum_{\{x,y\}\in E}
 [v_\tau(\phi_x)\phi_y+\phi_xv_\tau(\phi_y)] .
 \tag{PCt15}
\]
This is precisely the actual interaction score of QG9.
For the physical log MGF
\[
 W_\tau(\mathbf h)=\log E_{\tau,\beta(\tau),0}
                            e^{\sum_xh_x\phi_x},
 \quad \Delta_{\mathbf h}A=E_{\mathbf h}A-E_0A,
 \tag{PCt16}
\]
the exact transport QG10 gives
\[
 \frac{d}{d\tau}W_\tau(\mathbf h)
 =\Delta_{\mathbf h}\mathscr B_\tau+
                         E_{\mathbf h}\sum_xh_xv_\tau(\phi_x).
 \tag{PCt17}
\]
Quartic tails justify the exponential observable on every
finite graph. No polynomial truncation is taken.
Using PCt2--PCt3 gives
\[
 \boxed{\frac{d}{d\tau}W_\tau(\mathbf h)
 =\Delta_{\mathbf h}\mathscr B_\tau+
        E_{\mathbf h}\sum_xh_x\bar v_x(s)
        +\frac{\|\mathbf h\|_2^2}{16}
        +\epsilon_\tau(\mathbf h),\qquad
 |\epsilon_\tau(\mathbf h)|\le C\tau\|\mathbf h\|_2^2.}
 \tag{PCt18}
\]
The source and interaction terms are all computed in PCt1.
This is a source-level extension of the existing conditional
contact estimate, rather than a new Ward identity.

For homogeneous \(k\), write \(F_\tau(k)=|V|^{-1}W_\tau(k\mathbf1)\)
and define the remaining response per site by
\[
 \mathcal R_\tau(k)=|V|^{-1}
  \left[\Delta_k\mathscr B_\tau+
                    kE_k\sum_x\bar v_x(s)\right].
 \tag{PCt19}
\]
Then
\[
 F_\tau'(k)=\mathcal R_\tau(k)+k^2/16+e_\tau(k),
 \qquad |e_\tau(k)|\le C\tau k^2,
 \tag{PCt20}
\]
where the prime denotes differentiation in \(\tau\), at fixed \(k\).

Take the actual finite pressure calibration \(\beta_{G,h}(\tau)\)
of PH5, so
\[
 F_\tau(h)=F_{I,G}(\beta_I,h)=F_0 .
 \tag{PCt21}
\]
All its couplings lie in one compact interval, uniformly in
volume and small \(h\), whenever PH3 holds. Therefore all
preceding estimates apply with uniform constants. Equation PCt20
at \(h\) gives
\[
 \mathcal R_\tau(h)=-h^2/16-e_\tau(h).
 \tag{PCt22}
\]
At the second physical source \(k=\lambda h\), subtract
\(\lambda^2\) times PCt22:
\[
 \boxed{
 \frac{d}{d\tau}F_\tau(\lambda h)
 =\mathcal R_\tau(\lambda h)-\lambda^2\mathcal R_\tau(h)
                      +\widetilde e_\tau(\lambda,h),\qquad
 |\widetilde e_\tau(\lambda,h)|
                            \le 2C\tau\lambda^2h^2.}
 \tag{PCt23}
\]
This uses the original pressure calibration, not a calibration
of a modified or contact-subtracted model. The contact cancels
because it is quadratic in the physical source.

For \(0\le\tau_-\le\tau_+\le\tau_0\), integration gives
\[
 \begin{split}
 F_{\tau_+}(\lambda h)-F_{\tau_-}(\lambda h)
 ={}&\int_{\tau_-}^{\tau_+}
   [\mathcal R_\tau(\lambda h)-\lambda^2\mathcal R_\tau(h)]\,d\tau\\
 &+O\!\left(\lambda^2h^2(\tau_+^2-\tau_-^2)\right).
 \end{split}
 \tag{PCt24}
\]
The constants are uniform over any fixed bounded range of
\(\lambda\ge0\), subject to the stated bound on physical fields.
At \(\tau_-=0\), use the continuous finite hard endpoint of
PH5. The integral in PCt24 is an improper **signed** integral:
its existence follows from PCt23, continuity of the finite
pressures, and the integrable displayed error. No absolute
integrability of the remaining interaction response is asserted.

## 5. Relative errors vanish on the original magnetic-pressure scale

For the free cubic graph \(G_N\), PH20--PH22 give
\[
 P_I(h)/h^2\longrightarrow\infty,\qquad
 F_0\ge P_I(h)/2
 \quad\hbox{if }N\ge12\beta_I/h
 \quad\hbox{and }h\hbox{ is sufficiently small}.
 \tag{PCt25}
\]
This schedule is sufficient, not claimed optimal. It also
ensures the finite calibration criterion \(F_0\ge4h^2\).
Along any such joint schedule, the total radial fluctuation
term in PCt18, divided by \(F_0\), is at most
\[
 C\tau_*\frac{h^2}{F_0}
 \le 2C\tau_*\frac{h^2}{P_I(h)}
 \longrightarrow0.
 \tag{PCt26}
\]
After the second-source cancellation, PCt24 has relative error
\[
 C\tau_*^2\lambda^2\frac{h^2}{F_0}
 \longrightarrow0
 \tag{PCt27}
\]
uniformly on bounded source-ratio intervals. Thus this part
of the full generating-function transport is paid without
extracting a softness subsequence, differentiating an infinite
critical curve, or assuming pressure regular variation.

The response still to control is exactly
\[
 \int_0^{\tau_*}
 \frac{\mathcal R_\tau(\lambda h)
                       -\lambda^2\mathcal R_\tau(h)}{F_0}\,d\tau.
 \tag{PCt28}
\]
Its interaction score contains the actual calibration tangent
\(\beta'_{G,h}\). Its conditional mean velocity is the complete
quasilocal odd observable in PCt2; PCt12's zero-field expansion
does not prove its scalar projection on the physical magnetic
field. Neither part is replaced by a reference pair model.

Even if PCt28 were controlled, transferring its finite
calibrated endpoint to the fixed-strength critical pressure
would still require the relative critical-tube estimate PH35
and the appropriate finite-volume replacement. The qualitative
critical selection PH6 does not pay those rates. This note
proves no fixed-strength universality, Ising pressure exponent,
fixed amplitude, or full conformal-limit theorem.

## 6. Sources and distinct increments

* Session 7,
  [quadratic-response-geometry.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/quadratic-response-geometry.md),
  blob ce5de1e3aac27d18d8bbd767d6c13884c437c8d5 at the starting
  snapshot. QG2--QG10 supply the exact velocity and transport;
  QG15--QG25 supply the uniform conditional marked-amplitude
  estimates and connected-support criterion; QG26--QG30 already
  pay inverse-susceptibility costs for normalized polynomial
  transport. The new steps here are the physical-field-uniform
  mixed expansion PCt9, its full-source conditional interpolation,
  and the pressure-calibrated contact cancellation PCt23--PCt27.
  No new proof of the inherited polymer theorem is claimed.
* [pressure-calibrated-hardening.md](pressure-calibrated-hardening.md),
  blob 8581ff647652fcb030759e90b13782e373fede69: PH3--PH6
  supply the actual finite pressure paths; PH20--PH22 supply
  the source/volume schedule; PH27--PH35 retain the original
  quadratic response and relative critical-tube obligations.
  The present contact decomposition does not supersede those
  unpaid obligations.
* Session 8,
  [continuous-score-source-flow.md](../../critical-3d-ising-conformal-limit-phase-2-session-8/work/continuous-score-source-flow.md),
  blob 17e4e24731cf0eaaf35fd480586a22506bc552a1, CS12--CS20,
  was consulted to distinguish its already proved full
  cubic-to-linear source experiment from this pressure-path
  calculation. Its cubic-source comparison and fixed-\(g\)
  white-noise theorem are not premises for PCt9 or PCt23.

All new error bounds are for the same finite physical quartic
sources as the calibration. The original Ising problem and its
normalization quantifiers are unchanged.

## Eighth-batch continuation

[Complete quasilocal color reduction](quasilocal-color-reduction.md)
controls every higher-color term of the complete conditional mean
velocity at the actual critical state. Its source norm is bounded
by \(C\tau\sqrt{\log(2+R)}\|u\|_2\), improving the earlier
softness dependence. The exact scalar determinant retains the
uncontrolled first-color geometric marks. These critical-state
estimates do not automatically pay the relative critical tube
or the interaction response along the calibrated paths here.

## Sixteenth-batch continuation: complete positive-pair source response

[Quadratic thermal source control](quadratic-thermal-source-control.md)
proves that a positive pair score's own quadratic magnetic response
bounds its complete complex-source response and every fixed source
derivative. The proof uses one free ghost and published fourth-Ursell
coupling monotonicity. It also controls ordered normalized pair laws
by a log variance ratio. This pays positive-pair coefficient precision,
including session 9's thermal-source slot, while retaining the signed
compensated response, critical-path stabilization and radial
single-site hardening terms of the present note.
