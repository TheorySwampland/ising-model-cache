# Uniform current limits and scalar matching through actual quartic parameters

Date: 2026-10-29, America/Los_Angeles. Thirteenth exploration batch.
Starting main: 40a552f42f1e9cab3f39244c310d57bcc18f3796.
Status: author derivations using the stated inherited and published
inputs; not independently reviewed or formally certified.
No literature-priority claim is made.

## 1. Result and the parameter that is allowed to change

For \(g>0\), let \(\mu_g\) be the actual critical free state with
prior \(\rho_g(dt)\propto e^{-g(t^2-1)^2}\,dt\) and coupling
\(\beta_g=\beta_c(g)\). All graphs are nearest-neighbor subgraphs
of \(\mathbb Z^3\), and edges are counted once. Write
\[
 G_g(x)=\mu_g(\phi_0\phi_x),\qquad
 \mathsf P_g^A=\text{the physical current with multiplicity map }A,
 \qquad I_g=\mathsf P_g^{0\infty}.
 \tag{CQ1}
\]
The last law exists and is unique by the preceding [QC]/[CI] batch.
The present note makes that theorem uniform in the actual prior.
It does not import uniformity from the resolvent family [UP].

For every compact \(\mathcal K\subset(0,\infty)\):

* \(\beta_g\) is continuous, and the critical local spin and current
  laws are continuous in the precise topologies proved below.
* The local IIC convergence and the product limit of two fixed
  endpoint windows are uniform in \(g\in\mathcal K\), and
  \(g\mapsto I_g|_F\) is continuous in TV for every finite edge set F.
* The endpoint functional for a fixed local odd observable with a
  subquartic envelope is continuous in g. Its one- and two-endpoint
  correlation ratios converge uniformly over the parameter set.
* The actual physical/own-sign scalar \(c_g=\ell_g(s_0)^{-1}\)
  is positive and continuous. The whole-field comparison
  \[
   \sup_{g\in\mathcal K}
   \|\Phi_{R,g}^{\phi}-c_g\Phi_{R,g}^{s}\|
                  _{L^p(\mu_g;\mathscr H_{-6})}\longrightarrow0
   \quad(1\le p<\infty)
  \]
  holds through every real radius R, with each pair using that
  model's own actual physical reference variance.

Section 9 also includes the hard endpoint. For every \(g_0>0\)
these current and physical/own-sign conclusions are uniform on
the compactified family \([g_0,\infty]\), with the ordinary
critical nearest-neighbor Ising model at \(g=\infty\).
At that endpoint \(c_\infty=1\). Raw current and FK laws remain
locally TV-continuous; amplitude laws are only weakly continuous
there, since a continuous radial law cannot approach a point
mass in TV.

The main new device is a finite-cover version of QC. A successful
finite splitting experiment at one g remains successful nearby
because its limiting covariance budget uses only finitely many
continuous two-point functions. A partition of unity produces
continuous finite-support experiments uniformly on a compact
family. This avoids assuming that the constants in the published
strong bubble lower bound have already been tracked uniformly.
No common inverse-double-logarithmic rate is asserted here.

## 2. The actual critical curve is continuous on every positive compact interval

### 2.1 A monotone canonical coordinate supplies the initial bounds

Use the exact change of variables \(\psi=g^{1/4}\phi\). Up to
constants which cancel in normalized expectations, the finite law is
\[
 \exp\left\{K\sum_{xy}\psi_x\psi_y-\sum_x\psi_x^4
                             +t\sum_x\psi_x^2\right\}\,d\psi,
 \qquad K=\beta/\sqrt g,\quad t=2\sqrt g.
 \tag{CQ2}
\]
Let \(K_c(t)\) denote its susceptibility threshold. GKS monotonicity
in the quadratic coefficient makes \(K_c(t)\) nonincreasing.
Multiplying a susceptibility by the fixed positive factor
\(g^{-1/2}\) does not change its finiteness, so
\[
 \frac{\beta_g}{\sqrt g}=K_c(2\sqrt g)
                      \quad\text{is nonincreasing in }g.
 \tag{CQ3}
\]
The published actual quartic phase transition has a finite strictly
positive threshold at each fixed \(t\). Hence for
\(0<g_-\le g\le g_+<\infty\),
\[
 0<\sqrt{g_-}\,K_c(2\sqrt{g_+})
       \le\beta_g\le
       \sqrt{g_+}\,K_c(2\sqrt{g_-})<\infty .
 \tag{CQ4}
\]
This first bound does not assume continuity of the critical curve.

QCP7--QCP8 gives the explicit uniform spin envelope
\[
 S(g,\beta)=
 \frac{4g+6\beta+\sqrt{(4g+6\beta)^2+16g}}{8g},\qquad
 \mu_{D,g,\beta}(e^{u\phi_x^2})
       \le e^{S(g,\beta)u+u^2/(4g)},\quad u\ge0 .
 \tag{CQ5}
\]
On the rectangle supplied by CQ4, these constants are bounded.
The bound passes to the critical state and to each fixed
enlargement of the coupling rectangle. Hölder gives the
corresponding local multi-site envelope. Optimizing the
quadratic exponential bound gives a uniform quartic tail;
in particular every fixed local subquartic exponential has
uniformly bounded moments.

The physical infrared and MMS bounds consequently have a common
constant:
\[
 G_g(x)\le\frac{C_{\mathcal K}}{1+|x|_\infty}
                   \quad(g\in\mathcal K).
 \tag{CQ6}
\]
For nonzero x the infrared constant is controlled by the positive
lower bound for \(\beta_g\); CQ5 pays the diagonal.

### 2.2 Finite witnesses prove continuity

This extends the finite-witness argument of unit 7
[CV17--CV24][CV] beyond its stated small-softness interval.
The extra input needed away from that interval is CQ4, which
provides the same positive coupling corridor. No hardening
expansion or derivative comparison is used.

Fix \(g_*\) and \(\beta<\beta_{g_*}\). The actual subcritical
susceptibility is finite. Choose a finite cube S containing 0
so that the Simon--Lieb boundary sum
\[
 \mathfrak q_{g,\beta}(S)=
 \beta\sum_{\substack{x\in S,\ y\notin S\\x\sim y}}
                  G^{\rm f}_{S,g,\beta}(0,x)
 \tag{CQ7}
\]
is less than \(1/4\) at \(g_*\). This is possible because the
finite-volume correlations are bounded by the summable infinite
ones. At fixed S, moments are continuous in g by a common
quartic majorant. Thus the sum stays below \(1/2\) nearby.
The actual quartic Simon--Lieb finite-set criterion then gives
\(\beta<\beta_g\) throughout that neighborhood. This proves
lower semicontinuity.

Conversely fix \(\beta>\beta_{g_*}\). In the ordered phase,
the GPPS classification makes the even free correlations equal
to the plus correlations. Therefore
\(G_{g_*,\beta}(x,y)\ge m_*(\beta)^2>0\).
Take the source \(w_R=\mathbf1_{B_R}\) and choose R with
\[
 m_*(\beta)^2|B_R|^2>4C_{\mathcal K}'R^5.
\]
Then choose a finite free ambient domain D which captures a
variance larger than \(2C_{\mathcal K}'R^5\) for that fixed
source. Its moment is continuous in g, so the variance stays
larger than \(C_{\mathcal K}'R^5\) nearby. If
\(\beta\le\beta_g\), finite-volume GKS and CQ6 would instead
bound it by \(C_{\mathcal K}'R^5\). This contradiction proves
upper semicontinuity. Thus
\[
 \boxed{\beta_g\text{ is continuous on }(0,\infty).}
 \tag{CQ8}
\]
Each witness was chosen before perturbing g. The proof gives
no effective continuity modulus.

There is also a useful variation statement. CQ3 gives, as
signed measures on every positive compact interval,
\[
 d\beta_g\le\frac{\beta_g}{2g}\,dg .
 \tag{CQ9}
\]
Indeed \(h(g)=\beta_g/\sqrt g\) is nonincreasing and
\(d\beta=\sqrt g\,dh+\beta_g(2g)^{-1}dg\).
The curve is locally of bounded variation and has no jumps.
This does not eliminate a negative singular continuous part
or prove an everywhere defined critical derivative. Unit 7's
stronger [BP1--BP16][BP] remains a result near the hard endpoint.

## 3. Continuity of critical local states and fixed-source currents

Let \(g_j\to g_*\in(0,\infty)\). CQ5 gives tightness and
uniform local moments. Every subsequential weak limit of
\(\mu_{g_j}\) satisfies the finite-range Gibbs specification at
\((g_*,\beta_{g_*})\): on bounded boundary-spin sets its finite
conditional density varies continuously with the parameters,
and the uniform moment bounds remove the boundary cutoff.
The same quartic tails put the limit in the tempered class.

GPPS Theorems 1.2--1.3 give uniqueness of the actual critical
Gibbs state. Equivalently the vanishing critical two-point
function in CQ6 meets their sufficient uniqueness criterion.
Hence every subsequential limit is \(\mu_{g_*}\), and
\[
 \mu_{g_j}\Longrightarrow\mu_{g_*}\text{ locally},\qquad
 \mu_{g_j}(F)\to\mu_{g_*}(F)
 \tag{CQ10}
\]
for every continuous local F with a fixed subquartic envelope.
All fixed physical moments are included.

For fixed even multiplicity map A and fixed local counts k on F,
the QCP edge-removal identity is
\[
 \mathsf P_g^A(n_F=k)=
 \frac{\prod_{e\in F}\beta_g^{k_e}/k_e!}{H_{A,g}}\,
 \mu_g\left[
   \phi_{A+d_F(k)}
       e^{-\beta_g\sum_{ab\in F}\phi_a\phi_b}\right],
 \qquad H_{A,g}=\mu_g(\phi_A).
 \tag{CQ11}
\]
Its integrand is continuous with a quadratic exponential
envelope, so CQ10 proves continuity of each count probability.
The denominator is strictly positive for the connected
positive-coupling model. QMC6 gives a common bound for every
fixed exponential count moment when \(|A|\le2k_0\), independent
of the source positions. Truncating the count space yields
\[
 g_j\to g_*
 \quad\Longrightarrow\quad
 \|\mathsf P_{g_j}^A|_F-\mathsf P_{g_*}^A|_F\|_{\rm TV}\to0 .
 \tag{CQ12}
\]
It also gives every fixed moment-weighted version, by an exponent
reserve. Here A and F are fixed when asserting continuity.

The local radial kernel given complete incident stars is
\(r_v^{d_v+A_v}\rho_g^+(dr_v)/M_{d_v+A_v,g}\).
For each fixed finite count assignment it varies continuously
in weighted TV on a positive compact g interval. The subsequent
FK sprinkle is a continuous kernel. Finite count truncation
therefore proves local TV continuity of the joint amplitude,
count and internal FK record. Finite ordinary FK arm events
are in particular continuous in g.

These continuity arguments do not use a uniform infinite-volume
limit as an assumption. Gibbs uniqueness first identifies all
critical local limit points; CQ11 then gives the current result.

## 4. The source-free buffers become uniform

### 4.1 Uniform free-volume moments and nonpercolation buffers

For a fixed local even multiplicity map A, free-volume GKS gives
\(\mu^{\rm f}_{B_R,g,\beta_g}(\phi_A)\uparrow H_{A,g}\).
Both the finite expression and the limit are continuous in g.
Compactness and monotonicity thus imply
\[
 \sup_{g\in\mathcal K}
 \left|H_{A,g}-\mu^{\rm f}_{B_R,g,\beta_g}(\phi_A)\right|
                       \longrightarrow0 .
 \tag{CQ13}
\]
This is the elementary finite-cover form of Dini's theorem.

For fixed m let \(\alpha_{m,g}(L)\) be the ordinary critical
FK probability of an arm from \(B_m\) to \(\partial B_L\),
using edges inside \(B_L\). It is continuous in g at each
fixed L by Section 3, and decreases with L. Actual critical
FK nonpercolation gives its pointwise limit zero. Hence
\[
 \sup_{g\in\mathcal K}\alpha_{m,g}(L)\longrightarrow0 .
 \tag{CQ14}
\]
The fixed-g nonpercolation input is QCP's adopted theorem;
it also follows from GPPS's critical vanishing magnetization
and the published Edwards--Sokal identity
\(m^*=\Psi^0[r_0\mathbf1_{\{0\leftrightarrow\infty\}}]\).
Positive radii make the connection probability zero.
No rate for CQ14 is claimed.

### 4.2 Arbitrary remote suppressing boundaries

QEC30 sandwiches every fixed even local moment of a sourceless
law on \(U\supset B_R\), with nonnegative radial penalties
vanishing on \(B_R\), between its free-\(B_R\) and infinite
critical values. CQ13 makes the two endpoints uniformly close.
The common moment envelopes imply uniform tightness and
moment determinacy. In the sequential argument one can also
extract a convergent parameter subsequence; every limiting
local law then has the moments of its critical limit parameter.

Apply the exact count formula QEC31 and the uniform quadratic
exponential envelope, then truncate the count space as in
QEC29. This proves
\[
 \varepsilon_{F,\mathcal K}(R):=
 \sup_{\substack{g\in\mathcal K,\ U\supset B_R\\
                       h\ge0,\ h|_{B_R}=0}}
 \|\mathsf P^0_{g;U,h}|_F-\mathsf P_g^0|_F\|_{\rm TV}
                  \longrightarrow0 .
 \tag{CQ15}
\]
There is no bound on the outside penalty or the outside domain.
Adjoining the necessary stars and applying the common kernel
at the same g gives the corresponding joint local record bound.

### 4.3 Uniform local remote-source and complete exterior comparison

For completeness the coarse axial bounds used by UD are uniform.
The actual Simon--Lieb sharp length is infinite at criticality,
so CQ7 for \(S=B_n\) is at least \(1/2\).
Finite-volume comparison and MMS bound its summands by
\(q_g(n)=G_g(ne_1)\). There are \(O(n^2)\) boundary edges.
CQ4 and CQ6 therefore give
\[
 c_{\mathcal K}(1+n)^{-2}\le q_g(n)
          \le C_{\mathcal K}(1+n)^{-1}.
 \tag{CQ16}
\]
The axial spectral representation, log-convex interpolation,
and absolute-gradient calculation in AS/UD use only these
constants and their universal geometric choices. Thus UD2,
UD10 and QMC18 hold with common constants:
\[
 \begin{split}
 &\sup_{\substack{g\in\mathcal K\\A\in\mathcal A_{k_0}(N)}}
   \|\mathcal L_{\nu_g^A}(X_K)
             -\mathcal L_{\nu_g^0}(X_K)\|_{\rm TV}
                 \le C_{\mathcal K,k_0,K,\eta}(1+N)^{-\eta},
                   &&0<\eta<1/3,\\
 &\sup_{\substack{g\in\mathcal K\\|z|_\infty\ge N}}
   \left|\frac{G_g(z+e)}{G_g(z)}-1\right|
            \le C_{\mathcal K,p}\log(2+N)N^{-1/p},
                   &&p>3 .
 \end{split}
 \tag{CQ17}
\]
Here \(X_K\) and \(\mathcal A_{k_0}(N)\) are precisely QMC's
local record and remote even-packet class. All multiplicities
remain in the current weights. The moment constants in QMC5--6
are explicit continuous bounds on the parameter rectangle,
so coefficient extraction and weighted versions are uniform.

The QMC exterior proof now has a uniform three-scale budget:
first \(\varepsilon_{F,\mathcal K}(R)\), then
\(\sup_g\alpha_{R+1,g}(L)\), then the local term in CQ17.
Choose R, then L, then N. For the complete exterior record
\(O_N\) in QMC22,
\[
 \xi_{\mathcal K,k_0,K}(N):=
 \sup_{\substack{g\in\mathcal K\\A\in\mathcal A_{k_0}(N)}}
 \left\|\mathcal L_{\nu_g^A}(X_K,O_N)
 -\mathcal L_{\nu_g^0}(X_K)
                      \otimes\mathcal L_{\nu_g^A}(O_N)\right\|_{\rm TV}
                     \longrightarrow0 .
 \tag{CQ18}
\]
Only the source-free local window is compared. This does not
assert a uniform conditional estimate for every exterior history,
or mixing of a sourced endpoint with its entire exterior.

## 5. Continuous finite splitting experiments on the whole parameter family

This section is the additional step beyond uniform source-free
comparison. Define the actual total-current laws
\[
 \mu_{g,y}=\mathsf P_g^{0y}*\mathsf P_g^0,\qquad
 \mu_{g,u,y}=\mathsf P_g^{0u}*\mathsf P_g^{uy},\qquad
 a_{g,y}(u)=\frac{G_g(u)G_g(y-u)}{G_g(y)} .
 \tag{CQ19}
\]
Fix a finite support S away from 0 and nonnegative constants
\(v_u\), not all zero. Put
\[
 A_{g,y}=\sum_{u\in S}v_ua_{g,y}(u),\quad
 A_g=\sum_{u\in S}v_uG_g(u),\quad
 \alpha_{g,y}(u)=v_ua_{g,y}(u)/A_{g,y}.
\]
With AQS's actual density \(Y_{g,y,u}\), the complete mixture
density is
\[
 U_{g,y}=\frac{\sum_uv_uY_{g,y,u}}{A_{g,y}}
       =\frac{d(\sum_u\alpha_{g,y}(u)\mu_{g,u,y})}{d\mu_{g,y}}.
 \tag{CQ20}
\]
All \(A_g\) are positive, and their minimum over a compact
parameter set is positive for this fixed finite S.

Choose one diagonal constant \(B_{\mathcal K}\) valid in AQS13
on the whole family. It exists explicitly: there
\(B_g=1+\sqrt{30S(g,\beta_g)^2+1/(4g)}\).
The QC6 correlation bound, after the complete density passage
QC7--QC9, has the following limiting upper budget as y recedes:
\[
 \begin{split}
 \mathcal B_g(v,S)
 =A_g^{-2}\bigg[
 B_{\mathcal K}\sum_uv_u^2G_g(u)
 +\sum_{u\ne v}v_uv_v\{
       G_g(u-v)^2\\
 \hspace{36mm}
       +G_g(u-v)[G_g(u)+G_g(v)]\}\bigg]-1 .
 \end{split}
 \tag{CQ21}
\]
The use of v for a vertex in the summation and \(v_u\) for a
weight is only notational. The displayed expression is a
finite continuous function of g, by CQ10. CQ17 implies that
the actual finite-y correlation budget approaches CQ21
uniformly in \(g\in\mathcal K\) for fixed S and weights.
This is convergence of a finite correlation expression, not
a passage of globally conditioned finite-volume marks.

At any \(g_*\in\mathcal K\), QC's weighted-shell proof gives,
outside any prescribed inner radius m, finite S and weights
\(v_u=\lambda_i/A_i^0\) for which CQ21 is as small as desired.
That proof remains valid with the larger diagonal constant
\(B_{\mathcal K}\): it changes only a finite constant in the
shell self cost, which is divided by an arbitrarily large
reciprocal-cost budget.

Given \(\epsilon>0\), choose this experiment with
\(\mathcal B_{g_*}(v,S)<\epsilon^2/4\).
Continuity supplies a neighborhood on which it is below
\(\epsilon^2/2\). A finite collection of such neighborhoods
covers \(\mathcal K\); choose a continuous partition of unity
\(\{\pi_i(g)\}\) subordinate to that cover. Each experiment
uses a finite support outside \(B_m\). Their union U is finite,
still outside \(B_m\), and independent of g and y.

Mix the corresponding \(U_{i,g,y}\) with weights \(\pi_i(g)\).
Convexity of the squared \(L^2(\mu_{g,y})\) norm and uniform
finite-support endpoint ratios give, for all sufficiently
remote y,
\[
 \boxed{
 \sup_{g\in\mathcal K}
 \chi^2\!\left(\sum_{u\in U}\delta_{g,y}(u)\mu_{g,u,y}
                                      \,\middle\Vert\,\mu_{g,y}\right)
       \le\epsilon^2 .}
 \tag{CQ22}
\]
Here the weights are the exact convex combination of the
\(\alpha_{i,g,y}\). Their limiting weights are
\[
 \delta_{g,\infty}(u)
     =\sum_i\pi_i(g)\frac{v_{i,u}G_g(u)}{\sum_zv_{i,z}G_g(z)},
 \qquad
 \sup_{g\in\mathcal K,\ |y|\ge N}
       \|\delta_{g,y}-\delta_{g,\infty}\|_1\longrightarrow0.
 \tag{CQ23}
\]
Set missing weights \(v_{i,u}\) to zero. The limiting probability
is continuous in g. The order is m and epsilon, then finitely
many experiments, then the common endpoint cutoff N.

This establishes a uniform version of CI's finite-support
criterion with a continuous reference mixture. It does not
postulate a common set of dyadic good indices for every g.
Nor does it need a uniform rate for QC's strong bubble theorem.

## 6. Uniform one-current identification and endpoint products

For a fixed edge window F, CI's vacuum atom satisfies
\[
 \mathsf P_g^0(n_F=0)
  \ge\exp\left[-\beta_g\sum_{ab\in F}G_g(a,b)\right]
  \ge\kappa_{\mathcal K,F}>0 .
 \tag{CQ24}
\]
The moment budgets in QMC6 are also uniform. Therefore the
deconvolution lemma CI7 has a common constant for this family,
for each fixed exponent \(0<\theta<1\) and dimension \(|F|\).

Project CQ22 onto F and replace the second split current
\(\mathsf P_g^{uy}|_F\) by \(\mathsf P_g^0|_F\), using CQ17.
Define the finite reference mixture
\[
 Q_{m,\epsilon,g,F}
       =\sum_{u\in U}\delta_{g,\infty}(u)\mathsf P_g^{0u}|_F .
\]
It is independent of y and continuous in g by CQ12 and CQ23.
Exactly the CI10--CI11 argument gives
\[
 \limsup_{N\to\infty}
 \sup_{\substack{g\in\mathcal K\\|y|\ge N}}
 \|\mathsf P_g^{0y}|_F-Q_{m,\epsilon,g,F}\|_{\rm TV}
 \le C_{\mathcal K,F,\theta}
                   [\epsilon+m^{-\eta}]^\theta .
 \tag{CQ25}
\]
The constant does not depend on the cardinality or diameter
of U: the source count in every component is still two, and
convolution and averaging contract TV.

For each fixed g let y tend to infinity in CQ25 and use CI.
The same bound then holds for \(I_g|_F\) and that reference
mixture. First let m grow and epsilon decrease, and then take
the common endpoint cutoff. This proves
\[
 \boxed{
 \rho_{\mathcal K,F}(N):=
 \sup_{\substack{g\in\mathcal K\\|y|\ge N}}
 \|\mathsf P_g^{0y}|_F-I_g|_F\|_{\rm TV}\longrightarrow0,
 \qquad g\mapsto I_g|_F\text{ is TV-continuous}.}
 \tag{CQ26}
\]
For the continuity statement, the finite mixtures in CQ25
approximate \(I_g|_F\) uniformly and are continuous. Moment
weights follow by the same common exponential budgets.

The proof of CI13 uses three more comparisons: the fixed
split current \(\mathsf P_g^{0u}\) has a source-free window
at y; the other split current \(\mathsf P_g^{uy}\) has a
source-free window at 0; and the vacuum two-window law
approaches the product of its marginals. CQ18 pays all three
uniformly in g. CQ26 pays the one-ended marginal replacements.
Finally use CI7 in dimension \(|F|+|J|\); CQ24 is uniform
for two fixed-size windows at every separation. Therefore
\[
 \boxed{
 \sup_{\substack{g\in\mathcal K\\|y|\ge N}}
 \|\mathsf P_g^{0y}|_{F,J+y}-I_g|_F\otimes I_g|_J\|_{\rm TV}
                        \longrightarrow0 .}
 \tag{CQ27}
\]
The proof takes the finite splitting support first, then the
endpoint distance. There is no factor proportional to the
number of splitting sites, and no deconvolution on an
unbounded exterior. Local amplitude/FK conclusions follow
from the common same-parameter kernels.

## 7. Continuous endpoint functionals and scalar coefficients

For a fixed local odd physical O with
\(|O|\le C\exp(t\sum_W|\phi|^s)\), \(s<4\), CI19 supplies
a finite current mark \(\tau_{O,g}\). Its count multipliers
are falling factorials and downward moment ratios.
On a positive compact parameter set their coefficients are
uniformly bounded at each fixed count assignment; the radial
kernels vary continuously in weighted TV. QMC's bounds give
all fixed moments uniformly over g and all remote endpoints.
Consequently
\[
 \begin{split}
 \ell_g(O)&=E_{I_g}\tau_{O,g}\quad\text{is continuous in }g,\\
 \sup_{\substack{g\in\mathcal K\\|y|\ge N}}
 \left|\frac{\mu_g(O_0\phi_y)}{G_g(y)}-\ell_g(O)\right|&\to0,\\
 \sup_{\substack{g\in\mathcal K\\|y|\ge N}}
 \left|\frac{\mu_g(O_0P_y)}{G_g(y)}
                       -\ell_g(O)\ell_g(P)\right|&\to0 .
 \end{split}
 \tag{CQ28}
\]
Here O and P and their supports/envelopes stay fixed. On finite
positive-g compacts no continuity of O as a spin function is
needed: the finite-degree radial densities vary in weighted TV.
For parameter-dependent observables, continuity in the fixed
weighted sup norm is a sufficient replacement.

For the actual site sign,
\[
 \ell_s(g)=E_{I_g}\frac{M_{d_0,g}}{M_{d_0+1,g}},\qquad
 c_g=\ell_s(g)^{-1},\qquad
 0<c_{\mathcal K}'\le\ell_s(g)\le C_{\mathcal K}'<\infty .
 \tag{CQ29}
\]
The upper bound follows from the prior moment-ratio inequality
and \(\inf_{\mathcal K}M_{1,g}>0\). For the lower bound choose
a finite degree cutoff carrying uniformly positive IIC
probability, using QMC6. The minimum of the finitely many
positive moment ratios over that compact set is positive.
CQ26 and finite count truncation prove continuity. This selects
a continuous fixed scalar at each critical prior; no derivative
of the scalar is asserted.

## 8. The whole-field comparison is uniform, not just its local coefficient

Fix a nonnegative smooth compactly supported reference \(f_0\)
which is at least one on a cube, and write
\[
 V_{R,g}=\mu_g\left(\sum_xf_0(x/R)\phi_x\right)^2,\qquad
 \Phi_{R,g}^{\phi}=V_{R,g}^{-1/2}\sum_x\phi_x\delta_{x/R},
 \quad
 \Phi_{R,g}^{s}=V_{R,g}^{-1/2}\sum_xs_x\delta_{x/R}.
\]
Uniform susceptibility divergence is sufficient for the near
diagonal part; a uniform strong lower-bound constant is not
needed. For fixed r, the finite sum
\[
 a_r(g)=\sum_{|z|_\infty\le r}
                   G^{\rm f}_{B_{2r},g,\beta_g}(0,z)
\]
is continuous, increases with r, and tends to infinity at every
g. Compactness gives \(\inf_g a_r(g)\to\infty\). Deleting
couplings outside translated \(B_{2r}\)'s inside the reference
source cube, then summing the nonnegative correlations, yields
\[
 \boxed{\inf_{g\in\mathcal K}\frac{V_{R,g}}{R^3}
                                      \longrightarrow\infty .}
 \tag{CQ30}
\]
This is the same finite-cover susceptibility mechanism as
unit 7 CV32--CV34, here on the actual arbitrary positive
compact family.

The physical Wick bound, positive-cube variance comparison,
and CI27's repeated-label sign inequality give
\[
 \|\Phi_{R,g}^{\phi}(f)\|_p+
 \|\Phi_{R,g}^{s}(f)\|_p
 \le C_{\mathcal K}\sqrt p\,
           \|\langle z\rangle^4f\|_{H^2(\mathbb R^3)},
 \qquad p\ge2 .
 \tag{CQ31}
\]
The comparison also applies to absolute sampled coefficients.
Its geometric constant is independent of g; the prior
factor \(\max(1,M_{1,g}^{-1})\) is uniformly bounded.
This is LD4--LD6/CI27--CI29 with the needed parameter bounds
now paid.

CQ27--CQ29 imply, uniformly over g,
\[
 \frac{\mu_g[(s_0-\ell_s(g)\phi_0)
             (s_y-\ell_s(g)\phi_y)]}{G_g(y)}\longrightarrow0.
\]
The absolute ratio is uniformly bounded by the same local
current marks, with finitely many overlapping displacements
handled by CQ5 and the positive lower bound on those fixed
correlations. For a fixed Schwartz f, split the residual
variance sum at displacement L. The near part is at most
\(C_{\mathcal K,L,f}R^3/V_{R,g}\), which vanishes uniformly
by CQ30. The far part is at most
\(\epsilon_{\mathcal K}(L)
 \mu_g[\sum_x|f(x/R)|\phi_x]^2/V_{R,g}\), where
\(\epsilon_{\mathcal K}(L)\to0\). CQ31 bounds it uniformly.
Send R to infinity and then L to infinity.

For the complete field use LD's Hermite norm
\(\|u\|_{-m}^2=\sum_\alpha(1+|\alpha|)^{-2m}|u(h_\alpha)|^2\).
The bound
\(\|\langle z\rangle^4h_\alpha\|_{H^2}\le C(1+|\alpha|)^3\)
and the \(O(n^2)\) indices of total order n give a summable
dominating series at \(m=6\), uniformly in g. Each mode just
proved convergence uniformly. Dominated summation gives
L2 convergence of the norm, and CQ31 supplies all higher
fixed norm moments for interpolation. Thus
\[
 \boxed{
 \sup_{g\in\mathcal K}
 \|\Phi_{R,g}^{\phi}-c_g\Phi_{R,g}^{s}\|
               _{L^p(\mu_g;\mathscr H_{-6})}\to0,
                         \quad1\le p<\infty .}
 \tag{CQ32}
\]
Every fixed mixed field moment follows. The Gaussian envelopes
also pay the corresponding complete generating functions on
compact sets of finitely many linear sources.

For an arbitrary path \(g_R\in\mathcal K\), no regularity or
speed condition on that path is needed to use CQ32. If
\(g_R\to g_*\), continuity of \(c_g\) and CQ31 permit replacing
\(c_{g_R}\) by the single constant \(c_{g_*}\). This remains
a same-radius comparison on each law's own physical/sign
coupling. It does not compare the field law at \(g_R\) with
the field law at \(g_*\).

## 9. Including the hard Ising endpoint

### 9.1 The extra critical input is already paid for the actual law

Unit 7 [CV24][CV] and [BP1--BP16][BP] give
\(\beta_g\to\beta_I\) as \(g\to\infty\), with the actual
critical hardening corridor and, near \(1/g=0\), a Lipschitz
curve in softness. Those statements are for the full
quartic prior and its actual critical free state. They are
the extra hard-endpoint input here.

For every fixed \(g_0>0\), combine that corridor with CQ4
on a finite interval to put all \(\beta_g\), \(g\ge g_0\),
in a positive bounded interval. CQ5 and QMC5--6 then have
uniform constants on the whole half-line.

The actual critical spins concentrate at unit radius.
GKS gives \(\mu_g(\phi_0^2)\ge M_{2,g}\), while CQ5 gives
\(\mu_g(\phi_0^2)\le1+O(g^{-1})\). The elementary one-site
saddle estimate is \(M_{2,g}=1+O(g^{-1})\).
Quartic integration by parts and the common second-moment
bound give
\[
 \mu_g(\phi_0^4)-\mu_g(\phi_0^2)
       =\frac{1+\beta_g\sum_{e\sim0}G_g(e)}{4g}=O(g^{-1}).
\]
Therefore
\[
 \boxed{\mu_g[(\phi_0^2-1)^2]=O(g^{-1}).}
 \tag{CQ33}
\]
The same estimate holds in fixed finite free domains with
couplings in the bounded corridor.

Every local limit as \(g\to\infty\) is supported on
\(\{\pm1\}^{\mathbb Z^3}\). Conditional on the amplitudes,
the spin signs have the actual Ising specification with
couplings \(\beta_g r_xr_y\). On each finite window and its
neighbor collar these converge to \(\beta_I\), by CQ33.
Passing the finite sign specification shows that any limiting
sign law is a critical Ising Gibbs measure. The inherited
uniqueness of that critical model identifies the limit.
Uniform moments pass every fixed local physical moment.
Finite free-volume moments have the analogous Ising limits.

CQ11 consequently gives TV continuity of each fixed-source
raw current window at \(g=\infty\), where \(M_{j,\infty}=1\).
The conditional radial kernels converge weakly to unit
radii, and the internal bond kernels are continuous; since
finite FK records are discrete, their laws converge in TV.
One must not claim TV convergence of the amplitude records
themselves across this endpoint.

### 9.2 The compact proof applies in the coordinate \(1/g\)

Adjoin the endpoint \(\infty\) and identify
\(\widehat{\mathcal K}_{g_0}=[g_0,\infty]\) with the compact
softness interval \([0,1/g_0]\). The continuities, common
moment bounds and coarse axial estimates needed in
Sections 3--4 hold on this compact set. Ordinary Ising
critical FK nonpercolation supplies the remaining endpoint
of CQ14. The same moment-sandwich argument proves CQ15
uniformly there.

At the Ising endpoint the required finite coefficient
inequality is the limit of QPC's finite-current inequality,
since each fixed coefficient uses only finitely many prior
moments and \(M_{j,g}\to1\). AQS's finite source-allocation
identities likewise reduce to the ordinary-current ones.
The physical bubble and spectral inputs used by QC hold
for that original Ising model. Hence a successful finite
QC experiment exists at this endpoint too. Its covariance
budget CQ21 is continuous in softness. The fixed-parameter
CI identification argument then constructs the unique endpoint
law \(I_\infty\) for these ordinary Ising currents before the
uniform conclusion is invoked. Sections 5--8 now
apply to the compactified family without a common strong
bubble constant.

In particular, the complete conclusions are
\[
 \boxed{\begin{split}
 &\sup_{\substack{g\ge g_0\\|y|\ge N}}
   \|\mathsf P_g^{0y}|_F-I_g|_F\|_{\rm TV}\to0,\\
 &\sup_{\substack{g\ge g_0\\|y|\ge N}}
   \|\mathsf P_g^{0y}|_{F,J+y}-I_g|_F\otimes I_g|_J\|_{\rm TV}\to0,\\
 &I_g|_F\longrightarrow I_\infty|_F
                      \quad\text{in TV as }g\to\infty,\\
 &c_g\longrightarrow1,\qquad
   \sup_{g\ge g_0}
   \|\Phi_{R,g}^{\phi}-c_g\Phi_{R,g}^{s}\|
                    _{L^p(\mu_g;\mathscr H_{-6})}\to0 .
 \end{split}}
 \tag{CQ34}
\]
Each fixed local amplitude/FK IIC approximation, comparing
the finite endpoint with its limit at the **same g**, also
remains uniform because applying that common kernel
contracts TV. This statement is compatible with the
cross-parameter amplitude discontinuity in TV just explained.

For the sign coefficient, the finite-degree ratios in CQ29
tend to one. The uniform degree tail then proves
\(\ell_s(g)\to1\), hence \(c_g\to1\).
For a general measurable local physical observable O,
cross-parameter continuity at the hard endpoint needs
continuity on the limiting \(\{\pm1\}\) configurations
(or another explicitly paid convergence of its radial
kernels). Arbitrary measurable tests need not have that
property. The finite-positive-g result CQ28 has no such
extra restriction.

CQ34 allows every moving hardness \(g_R\ge g_0\), including
arbitrarily slow or fast divergence. If \(g_R\to\infty\),
its physical field and its own sign field match with
coefficient one. It does not compare that changing sign
prior with the original Ising field at the growing radius.
Uniform local continuity and a uniform within-model
projection do not make that different macroscopic
comparison automatic.

## 10. Dependencies, scope, and continuation

The new proof uses actual critical local continuity, uniform
source-free buffers, and continuous finite splitting experiments.
The pointwise QC/CI theorems remain the completed inputs.
Their unconditioned coefficient proof, bubble argument and
deconvolution proof were not independently re-audited.
The precise witness-continuity mechanism is credited to
unit 7 CV, with its extension to all positive compact
intervals paid by CQ2--CQ8. The near-hard critical curve
is inherited from that unit's actual-law CV/BP results.

Primary inputs were reopened at their applicable scopes:

* [GPPS], Theorems 1.2--1.3 and Proposition 3.20:
  critical uniqueness, ordered free even correlations,
  and monotonicity in the quartic quadratic parameter.
  Proposition 2.2 also records continuous regularity
  constants for fixed positive quartic parameters.
* [DP], Definition 1.1 and (1.9)--(1.11): the actual
  Simon--Lieb finite-set criterion and infinite critical
  sharp length. Its strong bubble lower bound is already
  an input to QC; its parameter constants are not assumed
  uniform in this note.
* [ADC], Section 5: physical nearest-neighbor GS spectral,
  infrared and MMS inputs. The absolute UD gradient
  argument is retained, with its explicit constants.
* [FK], Proposition 4.13 and Remark 4.14: equality of the
  ordinary free/wired amplitude-FK laws and the
  magnetization/infinite-cluster identity. The former
  is not a uniform conditional attractiveness statement.

No growing support, growing source count, derivative of
the endpoint functional, effective uniform IIC rate, or
full sourced-endpoint exterior mixing is claimed.
There is no comparison of different critical field laws,
same-model scale-Cauchy theorem, fixed pure-power
normalization, magnetic non-Gaussian limit, or conformal
lifting result here.

[QCP]: quartic-current-projection.md
[QMC]: quartic-multisource-comparison.md
[QEC]: quartic-exploration-compression.md
[UD]: unrestricted-source-decoupling.md
[AS]: annular-source-decoupling.md
[AQS]: augmented-quartic-splitting.md
[QPC]: quartic-parity-covariance.md
[QC]: quartic-splitting-concentration.md
[CI]: quartic-current-limit-identification.md
[LD]: local-defect-field-decoupling.md
[UP]: uniform-resolvent-projection.md
[CV]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/calibration-variation.md
[BP]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/bond-parameter-comparison.md
[GPPS]: https://arxiv.org/html/2211.00319v2
[DP]: https://arxiv.org/html/2404.05700v2
[ADC]: https://arxiv.org/html/1912.07973v4
[FK]: https://arxiv.org/html/2501.05353v2
