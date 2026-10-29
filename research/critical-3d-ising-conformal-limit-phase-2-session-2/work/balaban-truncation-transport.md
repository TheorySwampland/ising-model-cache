# Physical transport of the truncated stopping action

Date: 2026-10-28 (America/Los_Angeles). Forward continuation
after 5ac7ff843f664eb4213c0999b180b8ca491448d2.
The complete unit ENTRY and repository guide were read.
This is a new derivation from BSG, not an audit of the
unchanged separator or Gibbs-correspondence inputs.

## 1. Result

Reconstructing a Gibbs state of the truncated record action
through the exact ordinary hidden decoder has a precise
physical interpretation. Its raw-spin Gibbs action is the
original Ising action plus the record truncation error
composed with the local stopping map.

This gives a uniform raw one-site log-odds error, with
every coding-cone factor paid. The reconstructed law need
not be attractive, but it is bounded in stochastic order
by original Ising states at fields shifted up and down by
that error. A coupled heat-bath construction gives the
comparison without assuming attractiveness of the
reconstructed law.

For a finite raw volume with a common actual exterior,
the complete density comparison is stronger: both
directions of relative entropy are bounded quadratically
by its finite coding-cone action budget. This bound
survives every common complete positive source tilt.
Logarithmic patch radii pay complete bounded physical
volumes uniformly in their raw boundaries and sources.

For arbitrary infinite-volume truncation Gibbs states,
the physical comparison is expressed through the
original critical magnetization modulus \(m_+(h)\).
The resulting estimates are uniform as the retained
geometry changes. They compare normalized Schwartz
fields, moments, and complete signed-source experiments.
Critical uniqueness gives \(m_+(h)\to0\), but no power
rate is assumed. The exact additional response condition
needed to keep a global physical approximation range
shrinking is displayed below.

## 2. Geometry and the tail budget

Fix the BSG global stopping map \(T\), its admissible
record space \(\Omega\), and its public color phase.
Write
\[
 m=n+1,\qquad
 w_n=m^3-(m-1)^3,\qquad
 d_T=2r\bigl((2r+3)^3+1\bigr)+1,\qquad
 C_T=(2d_T+1)^3.
 \tag{BTT1}
\]
Thus \(C_T=O((r+1)^{12})\). Every original interior
spin is retained. Every hidden fiber is the unrestricted
product fiber of BSG5.

For a specified bounded real raw field \(h\), let
\(\Phi_h\) be the exact record interaction,
\(\Phi_h^{(R)}\) its radius-\(R\) truncation, and
\(K^h_{\mathcal R}\) the normalized ordinary hidden
decoder. The map and all stopping flags stay fixed at
zero source.

In the positive-log-weight convention, put
\[
 V_R^h:=\Phi_h^{(R)}-\Phi_h,\qquad
 t_R\ge\|V_R^h\|_0,\qquad
 t_R=Cw_n(1+R/m)^3\rho^{R/2},
 \quad \rho=2895/2956.
 \tag{BTT2}
\]
The constant can be chosen uniformly in the bounded
real field, because the pressure shell estimates
are uniform in arbitrary original one-site fields.
The unweighted norm here is
\[
 \|V\|_0=\sup_z\sum_{A\ni z}\|V_A\|_\infty.
 \tag{BTT3}
\]
BSG17 proves the stronger exponential-diameter norm
bound; only (BTT3) is needed for the next estimates.

For a finite set \(D\) of original spins, let \(A(D)\)
be its set of ownership blocks and define
\[
 W_D=N_{d_T}^{\infty}(A(D)),\qquad
 b_D=|W_D|t_R,\qquad
 \delta_R=C_Tt_R.
 \tag{BTT4}
\]
The bound \(|W_D|\le C_T|A(D)|\) is always available,
but retaining the actual enlarged volume is sharper
for a large contiguous region.

## 3. Exact transport of a summable record perturbation

There is a general identity behind the truncation
comparison. Let \(V\) be any uniformly absolutely
summable soft interaction on the record space.
Define its raw pullback by
\[
 U_A(\sigma)=V_A(T\sigma),
 \qquad
 {\rm supp}\,U_A\subset N_{d_T}^{\infty}(A).
 \tag{BTT5}
\]
All admissible-support constraints remain those of
\(\Omega\). There is no new hard raw constraint.

The Gibbs correspondence extends to
\[
 \boxed{
 \mathcal G(\Phi_h+V,\Omega)
   \ \underset{T_*}{\stackrel{\,K^h\,}{\rightleftarrows}}\
              \mathcal G(E_h+V\circ T).
 }
 \tag{BTT6}
\]
Here \(E_h\) is the complete original nearest-neighbor
Ising action with coupling \(\beta_c\) and field \(h\).
The right side is an ordinary raw-spin Gibbs
specification, possibly with many-spin interactions
from \(V\circ T\).

### Proof of the forward physical reconstruction

Let \(\nu\) be Gibbs for \(\Phi_h+V\), and reconstruct
\(\widetilde\mu=\nu K^h\). Fix a finite raw update set
\(D\), and choose a finite record window \(W\supset W_D\).
Given an extendible outside record \(\rho\), its
conditional reconstructed law is
\[
 M_\rho^W
   =\sum_{a:\,a\rho\in\Omega}
       \gamma_W^{\Phi_h+V}(a\mid\rho)K^h_{a\rho}.
 \tag{BTT7}
\]
Use increasing raw ownership volumes around \(W\),
an arbitrary compatible actual raw exterior, and
the finite raw Gibbs action \(E_h+V\circ T\).
Condition that finite measure on the outside-record
constraint \(T\sigma|_{W^c}=\rho\).

Within one record fiber the added interaction is
constant. Its conditional hidden law is therefore
the original finite pair kernel. For two record
fillings differing only in \(W\), the added
finite raw action difference is exactly
\[
 \mathcal H_W^V(a\rho)-\mathcal H_W^V(b\rho).
 \tag{BTT8}
\]
Indeed their records agree outside \(W\); every
nonconstant pullback term is consequently a record
term whose support meets \(W\), and every such term
is included in the finite raw conditional action.

BSG29 therefore gives uniform convergence of these
finite record-weight ratios to those of
\(\gamma_W^{\Phi_h+V}\). Uniform hidden mass gives
convergence of their ordinary hidden kernels.
The finite constrained measures converge locally
to (BTT7).

The outside-record constraint is measurable outside
\(D\), because \(W\) contains its coding cone.
It leaves the raw \(D\) heat bath for \(E_h+V\circ T\)
unchanged. The pullback interaction is absolutely
summable, so this heat-bath kernel sends continuous
local functions to continuous functions. Passing
its invariance equation to the local weak limit,
and then averaging \(\rho\), proves the right-hand
Gibbs assertion in (BTT6).

### Proof in the reverse direction

Suppose instead that \(\widetilde\mu\) is Gibbs for
\(E_h+V\circ T\). A finite hidden raw-spin change
leaves \(T\sigma\) unchanged. The additional
interaction contributes no action difference.
Consequently the conditional hidden law given
the record is the original massive pair kernel
\(K^h_{\mathcal R}\), by its uniqueness.

For record fillings in finite \(W\), the same
finite-volume fiber sum has the original pressure
ratio multiplied by (BTT8). BSG's uniform
raw-boundary cancellation then identifies the
record specification as \(\Phi_h+V\).
Thus \(T_*\widetilde\mu\) is Gibbs for that
specification, and the reconstruction is inverse
to the pushforward. This proves (BTT6).

This argument does not place a pair-interaction
covariance theorem on the perturbed raw action.
The mass estimate is used only on fibers where
the added interaction is constant.

## 4. Raw one-site odds of every reconstructed truncation state

Take
\[
 \nu_R^h\in\mathcal G(\Phi_h^{(R)},\Omega),
 \qquad
 \widetilde\mu_R^h=\nu_R^hK^h.
 \tag{BTT9}
\]
By (BTT6), its raw interaction is
\(E_h+U_R^h\), with \(U_R^h=V_R^h\circ T\).
This is an exact assertion for every chosen truncation
Gibbs state, including nontranslation-invariant ones.

Flipping one raw spin \(x\) changes the record only
inside \(W_{\{x\}}\), a set of at most \(C_T\) coarse
blocks. Thus the correction to its log odds is
\[
 \begin{split}
 \mathcal E_x(\eta)
 &=\sum_A\left[
      V_{R,A}^h(T(\eta^{x,+}))
          -V_{R,A}^h(T(\eta^{x,-}))
          \right],\\
 |\mathcal E_x(\eta)|
 &\le 2\sum_{A:A\cap W_{\{x\}}\ne\varnothing}
                                      \|V_{R,A}^h\|_\infty
 \le2C_Tt_R=2\delta_R.
 \end{split}
 \tag{BTT10}
\]
The sum converges absolutely for every raw exterior
\(\eta\). The full one-site conditional is positive,
and its log odds therefore satisfy
\[
 \boxed{
 \left|
 \log\frac{
      \widetilde\mu_R^h(\sigma_x=+1\mid\sigma_{x^c}=\eta)}
     {\widetilde\mu_R^h(\sigma_x=-1\mid\sigma_{x^c}=\eta)}
       -2h_x-2\beta_c\sum_{y\sim x}\eta_y
 \right|\le2\delta_R.
 }
 \tag{BTT11}
\]
This is a statement about the quasilocal Gibbs version
of the conditional kernel; hence it is valid at every
raw exterior. There is no further factor equal to the
number of microscopic spins in an ownership block.
The separator area is already present in \(t_R\).

The same estimate holds in a finite raw conditional
volume, with the actual original boundary spins kept.
More generally it holds with
\(\delta=C_T\|V\|_0\) for (BTT6).

## 5. Complete finite-volume and source-law comparison

Fix a finite raw volume \(D\), a full raw exterior
\(\xi\), and a bounded real field \(h\). Let
\(P_D^{\xi,h}\) be the original Ising conditional
law and \(\widetilde P_D^{\xi,h}\) the conditional
law of \(E_h+U_R\). Here \(U_R\) can be the
source-indexed pullback \(U_R^h\) or one fixed
pullback with the norm budget (BTT2).

Include every pullback interaction whose raw support
meets \(D\). Its conditional correction action
\(\mathcal A_D^\xi\) satisfies
\[
 |\mathcal A_D^\xi(\sigma_D)|
 \le\sum_{A:A\cap W_D\ne\varnothing}
                            \|V_{R,A}\|_\infty
 \le b_D.
 \tag{BTT12}
\]
The finite density and partition-function identities are
\[
 \frac{d\widetilde P_D^{\xi,h}}{dP_D^{\xi,h}}
   =\frac{e^{\mathcal A_D^\xi}}
                   {P_D^{\xi,h}(e^{\mathcal A_D^\xi})},
 \qquad
 |\log\widetilde Z_D^{\xi,h}-\log Z_D^{\xi,h}|
                       \le b_D .
 \tag{BTT13}
\]
All crossing tails in (BTT12) matter. Summing only
record anchors inside the raw volume would not give
this conditional identity.

Since the unnormalized log tilt has range at most
\(2b_D\), the bounded-range variance argument gives
\[
 \boxed{
 \begin{split}
 D(P_D^{\xi,h}\Vert\widetilde P_D^{\xi,h}),
 \quad
 D(\widetilde P_D^{\xi,h}\Vert P_D^{\xi,h})
                  &\le b_D^2/2,\\
 D_{\rm sym}(P_D^{\xi,h},\widetilde P_D^{\xi,h})
                  &\le b_D^2,\\
 \|P_D^{\xi,h}-\widetilde P_D^{\xi,h}\|_{\rm TV}
                  &\le\min\{1,b_D/2\}.
 \end{split}}
 \tag{BTT14}
\]
The constants are uniform in the actual raw exterior
and in the strength and sign pattern of the finite
real source.

Let \(F(\sigma_D)\ge0\) be any common complete weight
with a nonzero normalizer. The two normalized tilts
still differ by the same unnormalized correction
\(\mathcal A_D^\xi\). Hence
\[
 \boxed{
 D((P_D^{\xi,h})^F\Vert
                  (\widetilde P_D^{\xi,h})^F),
 \quad
 D((\widetilde P_D^{\xi,h})^F\Vert
                  (P_D^{\xi,h})^F)
       \le b_D^2/2 .
 }
 \tag{BTT15}
\]
This includes arbitrary signed linear sources,
complete nonlinear positive weights, and rare
event indicators. It does not leave the hidden
conditional decoder un-tilted.

For a fixed correction action and a finite source
\(g\) in \(D\), the complete normalized generating
functions obey
\[
 \left|
 \log\widetilde P_D^{\xi,h}
                 \!\left(e^{\sum_{x\in D}g_x\sigma_x}\right)
 -\log P_D^{\xi,h}
                 \!\left(e^{\sum_{x\in D}g_x\sigma_x}\right)
 \right|\le2b_D.
 \tag{BTT16}
\]
This follows by applying (BTT13) at \(h+g\) and
at \(h\). A source-indexed family \(U_R^{h+g}\)
also has two partition-pressure errors of at
most \(b_D\), but need not be the Laplace
transform of the fixed law at \(h\).

These comparisons use the same actual raw boundary
for both conditional laws. They do not replace
the exterior marginal of an infinite-volume
truncation state by that of the critical state.

## 6. Stochastic field bounds without attractiveness of the perturbation

Write \(\mu_D^{\xi,h\pm\delta}\) for ordinary
ferromagnetic Ising laws with the same raw
boundary and with \(\pm\delta\) added to every
field inside \(D\). Equation (BTT11) implies
\[
 \boxed{\qquad
 \mu_D^{\xi,h-\delta_R}
       \preceq \widetilde P_D^{\xi,h}
       \preceq \mu_D^{\xi,h+\delta_R}.
 \qquad}
 \tag{BTT17}
\]
Here \(\preceq\) denotes stochastic order for
increasing raw-spin functions.

For a proof, update the three finite systems at
the same sites using the same uniforms.
Start them ordered. If the lower configuration
is below the middle one, ferromagnetic
monotonicity of the lower Ising conditional,
followed by the lower bound in (BTT11), keeps
their update probabilities ordered. The upper
comparison is the analogous two-step inequality.
No monotonicity of the middle conditional in
its own boundary is required.

Each finite marginal heat-bath chain has full
support and its unique prescribed Gibbs
stationary law. A stationary limit of
Cesàro averages of the coupled chain gives (BTT17).
The same construction can place an ordinary
Ising law at field \(h\) between the same
lower and upper systems.

In infinite volume, let \(\mu_{h-\delta}^{-}\)
and \(\mu_{h+\delta}^{+}\) be the extremal
original Ising states obtained from minus
and plus raw boundaries. For any
\(\widetilde\mu\in\mathcal G(E_h+U_R)\),
\[
 \mu_{h-\delta_R}^{-}
          \preceq\widetilde\mu
          \preceq\mu_{h+\delta_R}^{+}.
 \tag{BTT18}
\]
Condition \(\widetilde\mu\) on its actual raw
exterior in a finite box. Bound that exterior
between all-minus and all-plus, perform the
ordered finite coupling, and let the box
increase.

More precisely, for any original Gibbs state
\(\mu\in\mathcal G_{\rm Ising}(\beta_c,h)\)
there is a joint coupling
\[
 \sigma^-\le\widetilde\sigma\le\sigma^+,
 \qquad\sigma^-\le\sigma\le\sigma^+
          \quad\hbox{coordinatewise},
 \tag{BTT19}
\]
where \(\sigma^-\) and \(\sigma^+\) have the
two extremal field-shifted laws, and the
two middle marginals are \(\widetilde\mu\)
and \(\mu\).

To construct it, in each finite box sample
the actual exterior configurations of the
two middle laws and keep them fixed. Use
minus and plus boundaries for the endpoint
systems. Their common-uniform heat baths
preserve both middle configurations between
the endpoints, even though the two middle
configurations need not be ordered relative
to one another. Stationary coupling followed
by compactness over growing boxes proves
(BTT19). This explicit construction avoids
assuming a general simultaneous coupling
principle from pairwise stochastic orders.

Consequently, for every site,
\[
 \mathbb P(\widetilde\sigma_x\ne\sigma_x)
 \le \frac{
       \mu_{h+\delta_R}^{+}(\sigma_x)
            -\mu_{h-\delta_R}^{-}(\sigma_x)}2.
 \tag{BTT20}
\]
This is the valid mixed-field comparison.
A signed or inhomogeneous source is not
identified with a homogeneous magnetization.

## 7. The zero-source modulus and a finite-box certificate

Now take \(h=0\) and the actual unique original
critical state \(\mu_c\). Define
\[
 m_+(u):=\mu_{\beta_c,u}^{+}(\sigma_0),
                    \qquad u\ge0.
 \tag{BTT21}
\]
The lower endpoint at field \(-u\) is the
spin flip of the upper endpoint at \(u\).
Translation invariance and (BTT20) give the
uniform coupling estimate
\[
 \boxed{\qquad
 \mathbb P(\widetilde\sigma_x\ne\sigma_x)
                 \le m_+(\delta_R),\qquad
 \|\widetilde\mu|_F-\mu_c|_F\|_{\rm TV}
                 \le\min\{1,|F|m_+(\delta_R)\}.
 \qquad}
 \tag{BTT22}
\]
It holds for every reconstructed truncation
state and every finite raw set \(F\).

The known critical uniqueness input in BSG
implies \(m_+(0)=0\) and
\[
                    m_+(u)\longrightarrow0
                              \quad(u\downarrow0).
 \tag{BTT23}
\]
For example, any weak limit of plus states
as \(u\downarrow0\) is a zero-field original
Gibbs state, by the finite original DLR
equations, and hence equals \(\mu_c\).
No power upper bound on (BTT21) is assumed.

There is a finite-volume certificate for the
modulus. Let \(B_L\) be the original box of
radius \(L\) about the origin and put
\[
 M_L=\mu_{B_L}^{+,0}(\sigma_0).
 \tag{BTT24}
\]
Ferromagnetic boundary monotonicity and finite
field differentiation imply
\[
 \begin{split}
 m_+(u)
   &\le\mu_{B_L}^{+,u}(\sigma_0)\\
   &\le M_L+u|B_L|.
 \end{split}
 \tag{BTT25}
\]
Indeed the derivative with respect to the
uniform field is
\(\sum_{y\in B_L}{\rm Cov}(\sigma_0,\sigma_y)\);
each covariance lies between zero and one.
The finite number \(M_L\) is specified by an
ordinary finite Ising partition sum.

Thus
\[
 \omega(u):=\min\left\{1,\inf_{L\ge1}
                         [M_L+u|B_L|]\right\}
       \quad\hbox{satisfies}\quad
 m_+(u)\le\omega(u),\qquad\omega(u)\to0.
 \tag{BTT26}
\]
Critical uniqueness gives \(M_L\downarrow0\).
For a desired error \(\varepsilon>0\), choosing
\(L\) with \(M_L\le\varepsilon/2\) and then
\(u\le\varepsilon/(2|B_L|)\) certifies
\(m_+(u)\le\varepsilon\). This is an explicit
finite-box response criterion, with no
asserted rate for finding that \(L\).

In particular, if \(n,r,R\) vary in any way
such that
\[
 (2d_T+1)^3 w_n(1+R/m)^3\rho^{R/2}
                                \longrightarrow0,
 \tag{BTT27}
\]
all reconstructed truncation Gibbs states
converge locally on the original fixed
microscopic lattice to \(\mu_c\).
The alphabets and stopping maps may change
along this sequence. This conclusion uses
the uniform raw comparison, rather than
fixed-alphabet compactness.

## 8. Normalized physical fields and complete signed sources

Fix any candidate exponent \(\Delta\in(1/2,1)\)
and \(c>0\). No existence of the target scaling
limit is assumed. For a real Schwartz function
\(f\), write under the coupling (BTT22)
\[
 X_a(f)=c\,a^{3-\Delta}\sum_x f(ax)\sigma_x,
 \qquad
 \widetilde X_a(f)
       =c\,a^{3-\Delta}\sum_x f(ax)\widetilde\sigma_x.
 \tag{BTT28}
\]
These sums converge absolutely at every fixed
\(a>0\). Define
\[
 A_a(f)=c\,a^{3-\Delta}\sum_x|f(ax)|,
 \qquad
 J_a(f)=2A_a(f)m_+(\delta_R).
 \tag{BTT29}
\]
The discrete Schwartz sum is \(O_f(a^{-3})\).
Consequently
\[
 \begin{split}
 |X_a(f)|,\ |\widetilde X_a(f)|
              &\le A_a(f)=O_f(a^{-\Delta}),\\
 \mathbb E|\widetilde X_a(f)-X_a(f)|
              &\le J_a(f)
                  =O_f(a^{-\Delta}m_+(\delta_R)).
 \end{split}
 \tag{BTT30}
\]
No spatial truncation is needed for this
weighted coupling estimate.

For \(k\) fixed Schwartz tests, telescoping
the product and using the deterministic
bounds on its other factors gives
\[
 \left|
 \widetilde\mu\!\left(\prod_{j=1}^k
                              \widetilde X_a(f_j)\right)
 -\mu_c\!\left(\prod_{j=1}^kX_a(f_j)\right)
 \right|
      \le C_{f_1,\ldots,f_k,c}\,
                    a^{-k\Delta}m_+(\delta_R).
 \tag{BTT31}
\]
The notation distinguishes the coupled
copies of the same raw observable. The
estimate compares their actual moments,
whether or not those moments already have
uniform scaling bounds.

### Consistent full-source experiments

Take the single zero-source reconstructed law
\(\widetilde\mu=\nu_R^0K^0\), and tilt that whole
law, and \(\mu_c\), by the same source expression
\[
 Y_a(t)=\sum_{i=1}^s t_iX_a(f_i),
 \qquad
 \widetilde Y_a(t)=\sum_{i=1}^s
                                    t_i\widetilde X_a(f_i),
 \qquad |t_i|\le S.
 \tag{BTT32}
\]
Put
\[
 A_a^*=S\sum_iA_a(f_i),\qquad
 J_a^*=S\sum_iJ_a(f_i),\qquad
 \eta_a=e^{A_a^*}J_a^*.
 \tag{BTT33}
\]
The raw source is absolutely summable at fixed
\(a\), even for Schwartz tests, and both
complete tilted measures are well defined.
The original normalizer is at least one:
the zero-source law is spin-flip symmetric
and \(Y_a(t)\) is linear.

Under the joint coupling,
\[
 \mathbb E|e^{\widetilde Y_a(t)}-e^{Y_a(t)}|
       \le e^{A_a^*}J_a^*=\eta_a.
 \tag{BTT34}
\]
If \(\eta_a\le1/2\), this proves the uniform
complete normalizer bound
\[
 \left|
 \log\widetilde\mu(e^{\widetilde Y_a(t)})
                    -\log\mu_c(e^{Y_a(t)})
 \right|\le2\eta_a .
 \tag{BTT35}
\]
This is a bound on normalized source
experiments, with both full denominators kept.

For completeness, let \(G\) be any bounded
observable of a finite vector of the coupled
fields, and let
\[
 J_G=\mathbb E|G(\widetilde X)-G(X)|,\qquad
 M_G=\sup|G|.
 \]
Normalize the two positive weights on the
same coupling. Their \(L^1\) difference is
at most
\(2\mathbb E|e^{\widetilde Y}-e^Y|/
          \mu_c(e^Y)\).
Adding and subtracting the common true-weight
expectation therefore gives
\[
 \boxed{
 \left|
 \widetilde\mu^{\,\widetilde Y_a(t)}
                          (G(\widetilde X))
       -\mu_c^{\,Y_a(t)}(G(X))
 \right|
       \le e^{A_a^*}\,[J_G+2M_GJ_a^*].
 }
 \tag{BTT36}
\]
No lower bound on the approximate source
normalizer is silently substituted. The
estimate uses the true normalizer at least
one and the explicit difference of both
normalized weights.

For bounded Lipschitz tests of a fixed field
vector, (BTT30) gives
\[
 d_{\rm BL}(\hbox{the two sourced field laws})
       \le C_S a^{-\Delta}
                    e^{C_Sa^{-\Delta}}m_+(\delta_R).
 \tag{BTT37}
\]
For any fixed mixed field moment of degree
\(k\ge1\), (BTT36) and the product telescope
give instead
\[
 \left|\hbox{difference of the sourced moments}\right|
       \le C_{S,k}a^{-(k+1)\Delta}
                    e^{C_Sa^{-\Delta}}m_+(\delta_R).
 \tag{BTT38}
\]
All source coefficients can have either sign.
They are not replaced by a homogeneous field
inside the original model.

If the source and requested output have a
common finite raw support \(F_a\), there is
also a complete source-posterior total
variation estimate:
\[
 \left\|
   \widetilde\mu^{\,\widetilde Y_a(t)}|_{F_a}
        -\mu_c^{\,Y_a(t)}|_{F_a}
 \right\|_{\rm TV}
       \le \min\{1,\,2e^{A_a^*}|F_a|
                                      m_+(\delta_R)\}.
 \tag{BTT39}
\]
Use (BTT22) on that finite set. For a common
positive weight bounded by \(e^{A_a^*}\),
normalizing changes its total variation
error by at most \(2e^{A_a^*}/\mu_c(e^Y)\),
and the latter denominator is at least one.
For noncompact Schwartz outputs, the field-law
bound (BTT37) remains the appropriate statement.

### Which sourced reference is being used

The full tilt of the fixed zero-source
reconstruction has raw action
\[
 E_{h(t)}+U_R^0.
 \tag{BTT40}
\]
By (BTT6), its record conditional action is
\(\Phi_{h(t)}+V_R^0\), and its hidden decoder
is the actual \(K^{h(t)}\). In general this
is different from separately choosing a Gibbs
state of \(\Phi_{h(t)}^{(R)}\), whose physical
action is \(E_{h(t)}+U_R^{h(t)}\).

Both choices obey the one-site estimate and
finite-volume comparison with the same tail
budget, but only (BTT40) is the source
experiment of one fixed approximate zero-source
law. Equations (BTT32)--(BTT39) use that
consistent choice.

## 9. A quantitative shrinking-range finite-volume schedule

Let \(D_a\) be an ownership-box cover of a
fixed bounded physical box. Take
\[
 n(a)\asymp\log(1/a),\qquad
 a\,m(a)d_T(a)\longrightarrow0,
 \qquad
 \log C_T(a)=O(\log(1/a)).
 \tag{BTT41}
\]
The enlarged ownership volume then has
\[
 |W_{D_a}|=O(a^{-3}m^{-3}).
 \tag{BTT42}
\]
For \(\epsilon>0\), a sufficient radius is
\[
 R_a=
 \left\lceil
 \frac{2}{|\log\rho|}
     [\,2\log m+\log C_T+(3+\epsilon)\log(1/a)\,]
 \right\rceil.
 \tag{BTT43}
\]
Here \(R_a/m=O(1)\). Equations (BTT2)--(BTT4)
give
\[
 \begin{split}
 t_{R_a}&=O(C_T^{-1}a^{3+\epsilon}),\\
 \delta_{R_a}&=O(a^{3+\epsilon}),\\
 b_{D_a}&=O(C_T^{-1}m^{-3}a^\epsilon).
 \end{split}
 \tag{BTT44}
\]
Thus every common-boundary finite physical-volume
law, and every one of its complete positive
source posteriors, has each directed entropy
error at most
\[
 O(C_T^{-2}m^{-6}a^{2\epsilon}).
 \tag{BTT45}
\]
The complete normalized source log-pressure
error is \(O(C_T^{-1}m^{-3}a^\epsilon)\).
Both statements are uniform in the finite
real source and the actual raw boundary.

The reference's physical dependence range
is bounded by a constant times
\[
 aR_a+a m d_T\longrightarrow0.
 \tag{BTT46}
\]
The reconstructed physical interaction also
has its explicit summable tail; the exact
hidden decoder is not being declared a
deterministically finite-range kernel.

For all fixed polynomially normalized
finite-volume observables at once, add
\(\log(1/a)^2\) inside the square bracket
in (BTT43). It supplies a superpolynomially
small \(b_{D_a}\), while \(aR_a\to0\).
The deterministic field bound in (BTT30)
and total variation in (BTT14) then pay
every fixed mixed moment. These finite-volume
and conditional statements require no
critical magnetization-rate input.

## 10. The remaining global physical-response condition

For an arbitrary infinite-volume truncation
state, the preceding logarithmic radius
alone gives the explicit error
\(m_+(O(a^{3+\epsilon}))\).
Critical uniqueness does not specify whether
that error pays \(a^{-\Delta}\), \(a^{-3}\),
or the complete source factors in (BTT37).
Those payments are not inferred from
(BTT23).

More generally, prescribe a response budget
\(\varepsilon_a\downarrow0\) and choose
\(u_a>0\) with
\[
                  m_+(u_a)\le\varepsilon_a.
 \tag{BTT47}
\]
Such a choice exists by critical uniqueness,
and (BTT25) supplies a finite-box certificate.
The polynomial in the tail can be absorbed
into half its exponential: for a fixed
constant \(C'\),
\[
 \delta_R
       \le C'C_Tw_n e^{-|\log\rho|R/4}.
 \]
Hence the explicit sufficient choice
\[
 R_a\ge
 \frac4{|\log\rho|}
              \log\frac{C'C_T(a)w_{n(a)}}{u_a}
 \tag{BTT48}
\]
ensures the response budget (BTT47) for
every reconstructed truncation state.

Taking the least integer \(R_a\ge1\) satisfying
(BTT48), and also \(a m d_T\to0\), a sufficient
range condition is
\[
 a\log(C_Tw_n)\longrightarrow0,\qquad
 a\log(1/u_a)\longrightarrow0.
 \tag{BTT49}
\]
Under (BTT47)--(BTT49), the bounds in sections
7--8 give the corresponding global physical
approximation. For example,
\(\varepsilon_a=o(a^{k\Delta})\) pays every
specified zero-source moment through degree
\(k\); \(a^{-\Delta}\varepsilon_a\to0\)
pays the coupled field laws.

For all fixed bounded source cubes and fixed
mixed moments at once, a sufficient budget
is
\[
 \varepsilon_a=e^{-a^{-q}},
                    \qquad \Delta<q<1,
 \tag{BTT50}
\]
provided it can be achieved together with
(BTT49). Indeed this beats every
\(e^{C_Sa^{-\Delta}}\) and fixed polynomial
factor in (BTT35)--(BTT39).

Using the finite-box certificate, choose
\(L_a\) with \(M_{L_a}\le\varepsilon_a/2\)
and put
\[
              u_a=\frac{\varepsilon_a}{2|B_{L_a}|}.
 \tag{BTT51}
\]
For the budget (BTT50), the unproved
quantitative requirement reduces to
\[
                     a\log L_a\longrightarrow0,
 \tag{BTT52}
\]
besides the explicit geometry conditions.
Qualitative critical uniqueness proves the
existence of a suitable finite \(L_a\) for
each \(a\); it does not give (BTT52).
No polynomial critical response rate is
inserted to bridge this gap.

Thus the remaining obstruction to this
global shrinking-range source comparison is
an original critical response modulus, or
its stated finite-box certificate. It is
not an unproved mixing bound for the
retained strong reference.

## 11. Scope and derivation sources

The exact perturbation transport and one-site
odds bound hold at arbitrary retained
geometry. The finite-volume entropy and
source comparisons include complete
normalizers and every crossing tail.
The stochastic comparison permits a
non-attractive reconstructed law and uses
the original ferromagnetic endpoints.

The global estimates retain their dependence
on the original magnetization modulus.
They do not supply a new critical exponent,
a polynomial-time sampler, a rapid-mixing
theorem, non-Gaussian amplitude, or the
complete conformal scaling limit.

* [balaban-stopping-gibbs.md](balaban-stopping-gibbs.md),
  BSG1--BSG17: the global local map, exact
  fibers and uniformly summable pressure
  tail; BSG28--BSG31 and BSG43--BSG49:
  uniform raw-boundary pressure cancellation
  and both physical Gibbs implications.
* The same note, BSG52 and its primary
  Aizenman--Duminil-Copin--Sidoravicius
  citation: the known uniqueness of the
  zero-field critical nearest-neighbor
  \(\mathbb Z^3\) Gibbs state. Only its
  qualitative consequence (BTT23) is used.
* [balaban-reference-measure.md](balaban-reference-measure.md),
  BRM12: the bounded-range quadratic
  entropy identity.
* [balaban-local-correction.md](balaban-local-correction.md):
  ordinary raw-prefix decoder control and
  the distinction between exact local
  kernels and the sampling cost of the
  strong reference.

The pullback perturbation correspondence,
coding-cone odds bound, non-attractive
field coupling, complete finite-source
transport and varying-geometry criteria
are derived in this note.
