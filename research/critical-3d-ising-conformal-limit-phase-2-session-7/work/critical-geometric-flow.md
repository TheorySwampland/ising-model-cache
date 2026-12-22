# Removing the complete source drift from critical response

**Seventeenth-batch continuation.** [TEC](thermal-entire-calibration.md) uses [TMM](thermal-merger-moments.md)'s paid Ising thermal source envelope to extend variance-level coefficient stability to complete complex sources and bound the analytic remainder after a growing finite moment list. Its localized pair-direction scope does not remove the complete exterior-score response or identify a physical-quartic derivative with the positive-softness sign geometry.

**Fifteenth-batch continuation.** [BRB](block-response-reduction.md), BRB19–BRB23, replaces the complete actual critical score in this ordered normalized integral by its exterior conditional expectations on growing blocks, with a paid error and the residual variance subtraction retained. BRB34 isolates the remaining exterior-response estimate; local conditional-tail decay alone does not control its extensive critical sum.

**Fourteenth-batch continuation.** [MRL](merger-response-localization.md) permits subtracting complete local even heatbath scores \(H_\tau K_\tau\) from this ordered normalized response integral with a vanishing, explicitly bounded cost. The actual path and the residual's thermal and variance-normalization terms remain unchanged; the exact first-hardening energy corrector leaves a retained four/six-neighbor Walsh-star and boundary response, whose decay is still unpaid.

Date: 2026-10-29, America/Los_Angeles. Twelfth exploration batch.
Starting main: 40a552f42f1e9cab3f39244c310d57bcc18f3796.
The complete ENTRY.md and repository AGENTS.md were read.
Status: new author derivations from the inputs explicitly identified
below, without independent review, formal certification or a
literature-priority claim.

**Thirteenth-batch continuation.** [GCR](geometric-cluster-response.md), GCR1–GCR39, writes the complete finite geometric response as a positive thermal opening flow with bounded softness velocity, supported on mergers of two source-bearing clusters. The calibrated shape response is a covariance under that merger law; the actual critical path retains its slope-mismatch thermal term. The growing-scale response-weighted covariance and amplification remain unpaid.

Session 8's current-limit identification now supplies a fixed
physical/own-sign amplitude at each fixed positive hardness.
The companion
[cluster-iic-scalar-identification.md](cluster-iic-scalar-identification.md)
extends that endpoint functional to complete bounded bond-local
marks. This note uses that fixed-parameter statement to remove the
complete coefficient drift from SX's **integrated normalized-shape**
response. No derivative of an asymptotic matching statement is taken.

There are two useful resulting formulas.

- SX's retained-source geometric response has a thermodynamic
  limit **after integration**. Its coefficient-drift contribution
  tends to zero as the source scale grows, uniformly on every
  compact complex source set.
- The same limiting shape response can be written using raw
  own-sign sources. Their complete finite bond-law response has
  no moving source coefficient at all. Physical/own-sign endpoint
  matching pays this change of representation.

For scalar variances the drift does not disappear. Its limit is a
bounded deterministic integral. The exact comparison with the
own-sign formula separates that integral from the endpoint IIC
amplitude. These two quantities are not identified by differentiation.

The remaining geometry integral is not shown to vanish. Fixed-prior
physical/own-sign matching does not identify different critical priors,
produce a pure-power normalization, or prove the original conformal
limit.

## 1. Actual laws, critical path, and the sources

Choose the hardening interval from [BP](bond-parameter-comparison.md).
Write
\[
 0\le\tau\le T,\qquad
 b(\tau)=\beta_c(1/\tau),\qquad b(0)=\beta_c^I,\qquad
 b\in W^{1,\infty}([0,T]),\quad \|b'\|_\infty\le L_b .
 \tag{GF1}
\]
Here and below the model at \(\tau=0\) is the original nearest-neighbor
Ising model. All other parameters refer to the actual quartic/FK law.
No completion or changing finite alphabet is used in this note.

On a finite free cubic box \(D_L\), let \(H_{\tau,\beta,L}(\omega)\)
be BP's complete bond log weight and let
\(\rho_{\tau,\beta,L,x}=E[r_x\mid\omega]\).
Its infinite-volume coefficient is the complete rooted limit
\(\rho_{\tau,\beta,x}\). SX42 and the same marked expansion give
\[
 \|\rho-1\|_\infty\le C\tau,\qquad
 \|\partial_\tau\rho\|_{\mathrm{bond},\kappa}\le C,\qquad
 \|\partial_\beta\rho\|_{\mathrm{bond},\kappa}\le C\tau .
 \tag{GF2}
\]
The constants are uniform in the finite graph. Shrinking \(T\) once
ensures \(1/2\le\rho\le3/2\). The finite and infinite derivatives
in GF2 are partial parameter derivatives with the bond record fixed.

The rooted expansion also pays the graph limit of these coefficients
and their derivatives: a coefficient contribution which differs
between a finite graph and the infinite lattice must meet the
boundary. The exponential rooted bound makes its norm at an interior
site at most \(Ce^{-\kappa'\operatorname{dist}(x,\partial D_L)}\),
after a harmless decrease of the exponent. This uses the complete
expansion, not a differentiated real remainder.

Fix a nonnegative \(f_0\in C_c^\infty(\mathbb R^3)\), at least one
on \([-2,2]^3\), and a finite family \(f_1,\ldots,f_m\in\mathcal S\).
For all real \(R\ge1\), let
\[
 w_R(x)=f_0(x/R),\qquad u_{j,R}(x)=f_j(x/R),
\]
\[
 S_u=\sum_xu_xs_x,\quad X_u=\sum_xu_x\phi_x,\quad
 Z_u=\sum_xu_xs_x\rho_x,\quad
 W_R=E S_{w_R}^2,\quad P_R=E Z_{w_R}^2,\quad V_R=E X_{w_R}^2 .
 \tag{GF3}
\]
The letter \(W_R\) denotes a variance in this note, not a cluster
mass. Finite-box quantities carry an additional \(L\) subscript,
and their sources are restricted to \(D_L\). Take \(L\) large enough
to contain the reference source. Infinite quantities use the actual
critical free state at \((\tau,b(\tau))\).

The reference susceptibilities \(W_R/\|w_R\|_2^2\) and
\(V_R/\|w_R\|_2^2\) diverge for every fixed positive \(\tau\).
The conditional radial comparisons make \(W_R,P_R,V_R\) uniformly
comparable on GF1's hardening interval. These are the retained
BP/CC/SX inputs. No rate uniform in \(\tau\) is required below.

## 2. The fixed-parameter scalar functional used here

Let \(\mathfrak a_\tau(f)\) be the companion note's endpoint
functional for a bounded, uniformly bond-cylinder-approximable mark
\(f(\omega)\), in the actual own-sign FK IIC at
\((\tau,b(\tau))\). The adopted statements are IM5--IM9,
IM16--IM25 and the contact conclusion IM28. Its properties are
\[
 \mathfrak a_\tau(1)=1,\qquad
 \mathfrak a_\tau(f)\ge0\quad(f\ge0),\qquad
 |\mathfrak a_\tau(f)|\le\|f\|_\infty .
 \tag{GF4}
\]
For every fixed \(\tau>0\), the companion proves
\[
 \frac{\left\|
 \sum_xu_{j,R}(x)s_x
       [f(\theta_x\omega)-\mathfrak a_\tau(f)]
              \right\|_2}{\sqrt{W_R}}\longrightarrow0 ,
 \tag{GF5}
\]
and its whole-Schwartz and fixed-moment versions. Here
\(\theta_x\omega\) is the translated bond record. The convergence
is through all real \(R\), with one scalar for the source family.

The underlying input is session 8's [CI], specifically CI12--CI25:
the two fixed endpoint windows factor under the physical current
source law, and the exact own-sign count/radial kernel gives the
own-sign IIC. Conditioning finite bond marks onto physical spins
gives local odd probes. More directly, the companion applies the
exact own-sign radial and sprinkle kernels to the two endpoint
windows. Uniform approximation and conditional coloring then
pay the complete bond-local mark. This is the companion's new
extension; no uniform-in-hardness IIC theorem is assumed.

At almost every \(\tau\), define the complete tangent mark and its
two scalar coefficients by
\[
 a_\tau(\omega)=
  \partial_\tau\rho_{\tau,b(\tau)}(\omega)
      +b'(\tau)\partial_\beta\rho_{\tau,b(\tau)}(\omega),
 \qquad
 c(\tau)=\mathfrak a_\tau(\rho),
\]
\[
 d(\tau)=\mathfrak a_\tau(a_\tau),\qquad
 \lambda(\tau)=d(\tau)/c(\tau).
 \tag{GF6}
\]
The finite tangent mark \(a_{\tau,L}\) uses the same formula
with \(\rho_L\). Its scalar comparison below always uses the
infinite critical \(\lambda(\tau)\), not a newly fitted box scalar.
Linearity allows the two partial-derivative marks to be treated
separately at points where \(b'\) exists. The norm bounds in GF2,
rather than an IIC uniformity assertion, give
\[
 \frac12\le c(\tau)\le\frac32,\qquad
 |d(\tau)|+|\lambda(\tau)|\le C,\qquad
 \|a_\tau\|_\infty\le C .
 \tag{GF7}
\]
The endpoint matching fixes \(c(\tau)=\ell_s(\tau)^{-1}\), with
\(\ell_s\) as in CI24. It is also the scalar selected by the complete
CC/BD representative, since their differences are paid contacts.

These functions have measurable versions. For a bounded cylinder
mark, the endpoint coefficient is the limit along \(y=ne_1\) of
the corresponding two-source ratio, each term being a measurable
parameter function. Uniform cylinder approximation preserves
measurability. Parameter-dependent coefficients in GF2 are continuous
in their complete rooted norm away from zero, and the same argument
applies. Choose a measurable a.e. version of \(b'\); the value at
zero has no effect on the integrals.

**GF6 is not the identity \(\lambda=(\log c)'\).** It differentiates
the radius coefficient at a fixed bond record. The law of the IIC
also changes with \(\tau\), and its derivative has not been paid.
In particular, no differentiability or absolute continuity of
\(c(\tau)\) is needed for this note.

## 3. Uniform moment bounds pay the path integration

For a bounded bond mark \(a\), conditional fair coloring gives
\[
 \left|\sum_{x\in C}u_xa_x\right|
       \le\|a\|_\infty\sum_{x\in C}|u_x|.
\]
The conditional moment of every even order, and the real moment
generating function, increase with these nonnegative cluster
coefficients. Since \(\rho\ge1/2\), conditional coloring and then
conditional Jensen compare the sign source with the physical source.
The physical GHS/Wick envelope consequently proves, whenever
\(|u|\le A w_R\),
\[
 \left\|\frac{\sum_xu_xs_xa_x}{\sqrt{P_{R,L}}}\right\|_p
       \le C A\|a\|_\infty\sqrt p,\qquad p\ge2,
 \tag{GF8}
\]
uniformly in \(R,L,\tau\). The corresponding real exponential
bound is \(E e^{tY}\le e^{C A^2\|a\|_\infty^2t^2}\).
Complex sources are handled by their real and imaginary parts.
No GHS assertion about a generated sign interaction is used.

For arbitrary Schwartz \(f\), define
\(\mathcal P(f)=\sum_{z\in\mathbb Z^3}\sup_{z+[0,1]^3}|f|\).
In the infinite translation-invariant free state, partitioning
the source into cubes of side \(R\) gives instead
\[
 \left\|\frac{\sum_x f(x/R)s_xa_x}{\sqrt{P_R}}\right\|_p
    \le C\|a\|_\infty\sqrt p\,\mathcal P(f).
 \tag{GF9}
\]
Each cube's constant positive physical source variance is bounded
by a translate of the reference variance; GF3's choice of \(f_0\)
pays that comparison. Minkowski and the physical moment bound
then give GF9. The constants remain uniform in \(\tau\), because
the conditional radial lower bound and \(V_R/P_R\) are uniform.
This argument also gives the real Gaussian exponential envelope.

For a fixed real \(R\), finite boxes have a sufficient, possibly
\(R\)-dependent, domination without using translation invariance:
the retained coefficients and marks are bounded,
\(\sum_x|f(x/R)|<\infty\), and
\(P_{R,L}\ge\frac14\|w_R\|_2^2\).
This pays the first limit \(L\to\infty\). GF9 pays the subsequent
limit \(R\to\infty\). A bound uniform simultaneously in all finite
boxes and all untruncated Schwartz sources is unnecessary.

Put
\[
 D_u=\sum_xu_xs_xa_{\tau,x},\qquad
 \xi_u=D_u-\lambda(\tau)Z_u,
\]
\[
 \epsilon_R(\tau)=
 \max_{u\in\{w_R,u_{1,R},\ldots,u_{m,R}\}}
                   \frac{\|\xi_u\|_2}{\sqrt{P_R}} .
 \tag{GF10}
\]
GF5, applied to \(\rho,\partial_\tau\rho,\partial_\beta\rho\),
shows that \(\epsilon_R(\tau)\to0\) for almost every fixed
\(\tau>0\). The exact scalar combination cancels because
\(d=\lambda c\). GF7--GF9 give a constant dominating
\(\epsilon_R\) on the whole hardening interval. Therefore
\[
 \boxed{\int_0^T\epsilon_R(\tau)\,d\tau\longrightarrow0 .}
 \tag{GF11}
\]
No rate or hardness-uniform convergence in GF5 has been inserted.
This is ordinary dominated convergence applied after the uniform
coefficient and source envelopes have been established.

## 4. Complete finite response and cancellation of its source drift

In a finite box define the complete tangent score
\[
 \Psi_L(\tau,\omega)
 =\partial_\tau H_{\tau,b(\tau),L}(\omega)
       +b'(\tau)\partial_\beta H_{\tau,b(\tau),L}(\omega).
 \tag{GF12}
\]
It is color zero and includes every generated bond interaction.
It is not replaced by the first hardening coefficient.

For \(F_Z=\prod_{j=1}^pZ_{u_j}\), let
\[
 \begin{split}
 \mathcal D^Z_{p,R,L}
 =P^{-p/2}\bigg[
  E\sum_jD_{u_j}\prod_{i\ne j}Z_{u_i}
       -p\,\frac{E F_Z}{P}E(Z_wD_w)\bigg],\\
 \mathcal G^Z_{p,R,L}
 =P^{-p/2}\bigg[
  \operatorname{Cov}(F_Z,\Psi_L)
       -\frac p2\frac{E F_Z}{P}
                           \operatorname{Cov}(Z_w^2,\Psi_L)\bigg].
 \end{split}
 \tag{GF13}
\]
All quantities on the right use that finite box and parameter.
SX40 is the exact a.e. chain rule
\[
 \frac d{d\tau}\frac{E F_Z}{P^{p/2}}
       =\mathcal D^Z_{p,R,L}+\mathcal G^Z_{p,R,L}.
 \tag{GF14}
\]
It is an ordinary finite-volume identity composed with the
Lipschitz path GF1.

Replace \(D_u\) by \(\lambda Z_u+\xi_u\) in GF13. The two scalar
terms \(p\lambda E F_Z\) cancel exactly. Cauchy--Schwarz, followed
by the uniform higher moment bounds for the remaining \(Z\)'s,
gives in the infinite-volume source-drift expression
\[
 |\mathcal D^Z_{p,R,\infty}(\tau)|
                      \le C_{p,f}\epsilon_R(\tau).
 \tag{GF15}
\]
Only an \(L^2\) estimate for each residual \(\xi_u\) is needed:
its partner is a fixed product with a bounded \(L^2\) norm after
normalization. Odd mixed moments vanish by global parity, and
the same bound covers the even moments and \(p=2\).

The entire-source version is equally direct. For
\[
 Y=\sum_j z_jZ_{u_j}/\sqrt P,\qquad
 J=\sum_j z_jD_{u_j}/\sqrt P,\qquad
 K=E(Z_wD_w)/P,
\]
define
\[
 \begin{split}
 \mathcal D^Z_{z,R,L}&=E(e^YJ)-K\,E(Ye^Y),\\
 \mathcal G^Z_{z,R,L}
   &=\operatorname{Cov}(e^Y,\Psi_L)
      -\frac{\operatorname{Cov}(Z_w^2,\Psi_L)}{2P}
                                                    E(Ye^Y).
 \end{split}
 \tag{GF16}
\]
SX41 gives \(dE e^Y/d\tau=\mathcal D^Z_z+\mathcal G^Z_z\).
Now \(J=\lambda Y+\sum_jz_j\xi_{u_j}/\sqrt P\) and
\(|K-\lambda|\le\|\xi_w\|_2/\sqrt P\). The scalar terms cancel.
Cauchy--Schwarz and GF9's Gaussian exponential envelope imply,
for each fixed compact complex source set \(B\),
\[
 \boxed{
 \sup_{z\in B}|\mathcal D^Z_{z,R,\infty}(\tau)|
                      \le C_{B,f}\epsilon_R(\tau).}
 \tag{GF17}
\]
In particular its path integral tends to zero uniformly on \(B\).
No small \(\psi_2\) norm for the residual is claimed or needed.

## 5. The thermodynamic limit is taken after integration

For fixed \(R\), let \(L\to\infty\) first. The finite retained
coefficients and their partial derivatives converge by GF2's
boundary-tail bound. The critical free bond/color laws converge
on every fixed window. Absolute summability of the sampled
Schwartz sources pays their tails at this fixed \(R\). Consequently
the normalized retained endpoint moments and entire functions
converge, as do the finite source-drift expressions pointwise
at almost every \(\tau\).

The fixed-\(R\) domination described after GF9 permits integration
of this source-drift limit. Applying the exact finite identity
GF14, therefore, proves existence of
\[
 \mathcal I^Z_{p,R}(T)
      :=\lim_{L\to\infty}\int_0^T
                        \mathcal G^Z_{p,R,L}(\tau)\,d\tau .
 \tag{GF18}
\]
The same argument gives \(\mathcal I^Z_{z,R}(T)\), locally
uniformly in \(z\). Uniformity follows either directly from the
fixed-\(R\) exponential bound or by a finite source net and its
uniform derivative bound.

This construction does **not** assert that
\(\mathcal G^Z_{p,R,L}(\tau)\) has a pointwise thermodynamic limit.
Nor is it a definition of an infinite extensive random score.
The integrated limit exists because the two endpoints and the
separate source-drift integral converge.

A second application of dominated convergence, now using
GF11, GF15 and GF17, gives
\[
 \lim_{R\to\infty}\lim_{L\to\infty}
       \int_0^T|\mathcal D^Z_{p,R,L}(\tau)|\,d\tau=0,
\]
\[
 \lim_{R\to\infty}\lim_{L\to\infty}
       \int_0^T\sup_{z\in B}
                    |\mathcal D^Z_{z,R,L}(\tau)|\,d\tau=0 .
 \tag{GF19}
\]
The two limits keep their stated order.

Let \(\mathcal M^\phi_{p,R}(\tau)=E F_X/V_R^{p/2}\), and let
\(\mathcal M^I_{p,R}\) be its ordinary-Ising endpoint counterpart.
SX35--SX38 pay the physical/retained endpoint correction.
For Schwartz sources the same centered expansion applies:
\(\|u_{j,R}\|_2^2\le C_f\|w_R\|_2^2\), while GF9 controls all
remaining source factors. Thus
\[
 \boxed{
 \mathcal M^\phi_{p,R}(T)-\mathcal M^I_{p,R}
       =\mathcal I^Z_{p,R}(T)+o_R(1).}
 \tag{GF20}
\]
A more explicit error bound is
\[
 C_{p,f}\left[
       \frac{T}{\chi_R^\phi(T)}
                   +\int_0^T\epsilon_R(\tau)\,d\tau\right],
 \qquad
 \chi_R^\phi(T)=V_R(T)/\|w_R\|_2^2 .
 \tag{GF21}
\]
For entire functions, GF20--GF21 hold uniformly on each compact
complex source set, with the constant depending on that compact.
Cauchy's formula then gives every fixed source derivative.

The conclusions hold through all real \(R\to\infty\). A finite
ambient diagonal may be selected at each real \(R\) to capture
the displayed integrated quantities and endpoints within any
chosen error tending to zero. This is an existence statement
following the first limit, without an ambient-size rate.
For compact sources, SX45's inherited QB estimate separately
pays the physical critical endpoint error when \(L_R/R\to\infty\);
it does not supply a rate for convergence of the geometry integral.

## 6. A second formula uses raw cluster masses only

The raw sign source \(S_u\) has no parameter-dependent coefficient.
Set
\[
 \mathcal G^S_{p,R,L}
 =W^{-p/2}\left[
   \operatorname{Cov}(F_S,\Psi_L)
      -\frac p2\frac{E F_S}{W}
                      \operatorname{Cov}(S_w^2,\Psi_L)\right],
 \quad F_S=\prod_jS_{u_j}.
 \tag{GF22}
\]
Its finite derivative is exactly \(\mathcal G^S_{p,R,L}\).
Hence the ordered geometric integral
\[
 \mathcal I^S_{p,R}(T)
       :=\lim_{L\to\infty}\int_0^T
                       \mathcal G^S_{p,R,L}(\tau)\,d\tau
       =\mathcal M^S_{p,R}(T)-\mathcal M^I_{p,R}
 \tag{GF23}
\]
exists by endpoint convergence alone.

At the fixed endpoint \(T>0\), the companion's scalar theorem
and CI30 give, with all sources on the original coupling,
\[
 \frac{\|X_{u_R}-c(T)S_{u_R}\|_2}{\sqrt{W_R(T)}}\to0,\qquad
       \frac{V_R(T)}{W_R(T)}\to c(T)^2 .
 \tag{GF24}
\]
The uniform Gaussian envelopes upgrade this to fixed mixed
moments and compact entire source functions. The positive
scalar cancels upon variance normalization. Therefore
\[
 \boxed{
 \mathcal M^\phi_{p,R}(T)-\mathcal M^I_{p,R}
     =\mathcal I^S_{p,R}(T)+o_R(1),\qquad
 \mathcal I^Z_{p,R}(T)-\mathcal I^S_{p,R}(T)\to0 .}
 \tag{GF25}
\]
Both statements have the compact entire-source version, with
the same interpretation of the ordered integrated limits.

This last equality is an integrated change of representation.
It does not justify replacing \(Z\) by \(cS\) inside an individual
covariance with the extensive score \(\Psi_L\). A small field
residual alone does not bound that covariance.

The raw-sign integrands have particularly simple cluster
observables. For one positive source put
\[
 M_C=\sum_{x\in C}w_R(x),\qquad
 T_\omega=\sum_CM_C^2,\qquad U_\omega=\sum_CM_C^4 .
\]
Conditional coloring gives \(E_\varepsilon S_w^2=T_\omega\)
and \(E_\varepsilon S_w^4=3T_\omega^2-2U_\omega\). Consequently
\[
 \mathcal G^S_{4,R,L}
 =W^{-2}\left[
   \operatorname{Cov}(3T_\omega^2-2U_\omega,\Psi_L)
    -2\frac{E(3T_\omega^2-2U_\omega)}{W}
                        \operatorname{Cov}(T_\omega,\Psi_L)
                              \right].
 \tag{GF26}
\]
All covariances are now bond-geometry covariances, with raw
source masses and the complete action.

For several complex sources let
\(\theta_C=\sum_jz_j\sum_{x\in C}u_{j,R}(x)/\sqrt W\). The
two entire cluster observables needed in the normalized MGF
response are
\[
 F_z(\omega)=\prod_C\cosh\theta_C,\qquad
 J_z(\omega)=
   \sum_C\theta_C\sinh\theta_C\prod_{C'\ne C}\cosh\theta_{C'} .
\]
The raw-sign integrand is exactly
\[
 \mathcal G^S_{z,R,L}
   =\operatorname{Cov}(F_z,\Psi_L)
       -\frac{\operatorname{Cov}(T_\omega,\Psi_L)}{2W}\,EJ_z .
 \tag{GF27}
\]
The displayed products are finite. No division by a complex
\(\cosh\) or zero-free logarithm is used.

## 7. Scalar amplitude keeps a deterministic drift term

Define the finite geometric variance responses
\[
 A^Z_{R,L}(\tau)
       =\frac{\operatorname{Cov}(Z_w^2,\Psi_L)}{P},\qquad
 A^S_{R,L}(\tau)
       =\frac{\operatorname{Cov}(S_w^2,\Psi_L)}{W}.
\]
Their exact finite identities are
\[
 \frac d{d\tau}\log P
       =2\,\frac{E(Z_wD_w)}{P}+A^Z_{R,L},\qquad
 \frac d{d\tau}\log W=A^S_{R,L}.
 \tag{GF28}
\]
The ordered integrals
\(\mathcal A^Z_R=\lim_{L\to\infty}\int_0^T A^Z_{R,L}\)
and \(\mathcal A^S_R=\lim_{L\to\infty}\int_0^T A^S_{R,L}\)
exist by the same endpoint argument. Since
\[
 \left|\frac{E(Z_wD_w)}P-\lambda(\tau)\right|
                              \le\frac{\|\xi_w\|_2}{\sqrt P},
\]
GF11 and the physical/retained variance correction prove
\[
 \boxed{
 \log\frac{V_R(T)}{V_R(0)}
       =2\int_0^T\lambda(\tau)\,d\tau
                          +\mathcal A^Z_R(T)+o_R(1).}
 \tag{GF29}
\]
On the other hand, GF24 and the raw-sign identity give
\[
 \boxed{
 \log\frac{V_R(T)}{V_R(0)}
       =2\log c(T)+\mathcal A^S_R(T)+o_R(1).}
 \tag{GF30}
\]
Here \(c(0)=1\). Subtracting the two paid identities yields
\[
 \boxed{
 \mathcal A^Z_R(T)-\mathcal A^S_R(T)
      \longrightarrow
      2\left[\log c(T)-\int_0^T\lambda(\tau)\,d\tau\right].}
 \tag{GF31}
\]
Neither geometric integral nor the physical variance ratio is
claimed to converge separately as \(R\to\infty\).

There is a uniform first-order endpoint check which does not
differentiate \(c\). Write \(p_\beta=1-e^{-2\beta}\),
\(B_\beta=2\beta/p_\beta\), and
\(I_x=\sum_{y\sim x}\bar p_{xy}\).
The complete \(k-I\) contact is annihilated by the endpoint
functional. CC's opening-intensity bound then gives
\[
 \mathfrak a_\tau(k)=\mathfrak a_\tau(I)
                   =6p_{b(\tau)}+O(\tau).
 \tag{GF32}
\]
Apply GF4 to the complete SX42 expansion and its derivative:
\[
 \rho=1+\frac{\tau}{8}
       (B_\beta k-6\beta-\tfrac32)+O_{\mathrm{bond}}(\tau^2),
\]
\[
 \partial_\tau\rho=
       \frac18(B_\beta k-6\beta-\tfrac32)
                           +O_{\mathrm{bond}}(\tau),\qquad
                  \partial_\beta\rho=O_{\mathrm{bond}}(\tau).
\]
The derivative remainder \(O_{\mathrm{bond}}(\tau)\) follows
from SX's complex softness disks and Cauchy's formula applied
to the complete \(O(\tau^2)\) remainder. It is not obtained by
formally differentiating a real error estimate.
Since \(b(\tau)=\beta_c^I+O(\tau)\) and \(|b'|\le L_b\),
\[
 c(\tau)=1+a_0\tau+O(\tau^2),\qquad
 \lambda(\tau)=a_0+O(\tau)\ \hbox{a.e.},\qquad
            a_0=\frac{6\beta_c^I-\tfrac32}{8}.
 \tag{GF33}
\]
The remainders are uniform as \(\tau\downarrow0\) because
\(\mathfrak a_\tau\) is supnorm-contracting, not because its
law was shown to converge uniformly. Therefore the deterministic
difference on the right of GF31 is \(O(T^2)\). Its leading
linear term cancels. No exact second-order coefficient or
formula for \((\log c)'\) is asserted.

## 8. Finite calibration paths and the order of their use

The identities can be implemented using BP's actual finite
sign-variance calibration paths \(\gamma_j\), instead of
inserting the infinite critical curve in a finite graph.
BP26--BP27 give
\[
 \|\gamma_j-b\|_\infty\to0,\qquad
 \|\gamma_j'\|_\infty\le L_b,\qquad
                \gamma_j'\stackrel{*}{\rightharpoonup}b'
                         \text{ in }L^\infty([0,T]).
 \tag{GF34}
\]
Fix the observation graph, source scale and source compact
first. Every component of a finite response integral has the
form
\[
 \int_0^T
       [F(\tau,\gamma_j(\tau))
             +\gamma_j'(\tau)G(\tau,\gamma_j(\tau))]\,d\tau .
\]
BP/SX's complete finite derivatives are regular at zero.
Uniform convergence of \(\gamma_j\) therefore pays the two
coefficient changes, and weak-* convergence pays the remaining
pairing with \(G(\tau,b(\tau))\in L^1\). This proves convergence
to the exact critical-path integral on that observation graph.
The same argument works uniformly on compact source sets,
using their finite derivative bounds.

Only after paying this finite observation tube are \(L\) and
then \(R\) sent to infinity as above. A diagonal may be chosen
with all displayed errors tending to zero. This does not turn
a sign-variance calibration into a physical-variance calibration,
and it supplies no quantitative critical tube at a growing
observation scale without that selection.

On the calibration graph itself its calibrated sign variance
has zero total derivative. That removes its own variance
subtraction in GF22. It does not automatically remove the
subtraction for a different observation source or graph.

## 9. The remaining criterion and provenance

The raw-sign formula isolates an exact remaining requirement.
For any fixed \(T\) in GF1, convergence
\[
  \sup_{z\in B}|\mathcal I^S_{z,R}(T)|\longrightarrow0
 \tag{GF35}
\]
for every finite Schwartz source family and every compact
complex \(B\) is equivalent, by GF25, to matching their
variance-normalized physical quartic and original-Ising
generating functions at that hardness. The existing Gaussian
Schwartz/Hermite envelopes give tightness; finite-source
matching consequently identifies the possible whole-field
laws and all fixed mixed moments. This would still be a
comparison at each common radius, without constructing a
same-model scale limit or its fixed pure-power normalization.

GF35 is not established here. Even scalarization of every
bounded local cluster mark does not control covariance with
the sum of such marks over the whole graph. In particular,
BP's leading complete action contains
\(\frac{B_\beta^2}{2}\sum_xk_x^2\), as well as edge count,
boundary-degree terms and the full higher-order remainder.
The scalar theorem for an individual selected-cluster degree
mean is not a bound for that extensive response.

The progress in this note is that the complete source drift,
the finite-volume integration order and the conversion to raw
cluster masses are now paid. The remaining requirement is
the full geometric response GF27, with its variance subtraction.
There is no uncancelled six-color sign/kernel obligation and
no fixed-order radial truncation error in this criterion.

Inputs and reading scope:

- [BP](bond-parameter-comparison.md), BP1, BP4--BP6,
  BP15 and BP22--BP27: complete bond action, bounded parameter
  derivatives, the Lipschitz critical curve and finite
  sign-variance calibration paths.
- [SX](six-color-response.md), SX34--SX46: exact retained
  source, complete derivative formulas, conditional radial
  endpoint corrections and uniform rooted coefficient bounds.
  These sections were read for the present derivation.
- [CC](cluster-coefficient-response.md) and
  [DG](degree-channel-constraints.md): complete bond-local
  opening intensity and the paid \(k-I\) contact. Their
  unchanged expansions and contact proofs were not re-audited.
- [CI], CI12--CI30: actual fixed-positive-hardness current IIC,
  two-endpoint product limits, local odd insertion coefficients
  and physical/own-sign whole-field matching. Its local odd
  and whole-field sections were read directly; the current
  splitting proof is credited with its stated inherited
  assumptions and author-derivation status.
- The companion
  [cluster-iic-scalar-identification.md](cluster-iic-scalar-identification.md):
  IM1--IM29 were read for integration: positive endpoint
  functional for complete bounded bond-local
  marks, scalar projection, all fixed source moments, and
  annihilation of the paid contacts. This extension was
  coordinated in the present batch; it is not an independent
  second proof of the IIC theorem.

GF1--GF35 used only fixed-parameter IIC convergence and dominated
integration. No infinite Gibbs-state derivative or derivative
of the endpoint functional was supplied or silently used.

## 10. Late concurrent uniformity strengthens the drift remainder

Session 8's [CQ], published at
fc79a57bdfffa2f19744fa361ed6b80da2e63ecf during integration,
gives qualitative uniform two-fixed-endpoint current products
on every compactified hardness half-line \([g_0,\infty]\).
CQ29/CQ34 retains uniformly bounded own-sign endpoint tilts
and their uniformly positive normalizers. Enlarging the fixed
windows by their incident stars and applying the exact
same-parameter radial/FK kernels transfers that uniformity
to the endpoint functional used here. The short extension
to complete bounded mark families is IM39.

GF2's uniformly bounded rooted norms supply a common
supremum localization error for both \(\partial_\tau\rho\)
and \(\partial_\beta\rho\). Multiplication of the latter
by \(b'(\tau)\), bounded almost everywhere, preserves that
error. The mark \(a_\tau\), \(\rho_\tau\), and hence the
centered mark \(a_\tau-\lambda_\tau\rho_\tau\) therefore
belong to one such family. Parameter continuity of these
marks is unnecessary for a uniform TV comparison.

CQ30/CQ34's uniform reference susceptibility divergence
and GF's radial variance comparison pay the near diagonal
in the same covariance estimate as GF10. The far diagonal
is now uniformly small. Consequently
\[
 \boxed{
 \epsilon_R^*:=\operatorname*{ess\,sup}_{0<\tau\le T}
                   \epsilon_R(\tau)\longrightarrow0,\qquad
 \int_0^T\epsilon_R(\tau)\,d\tau\le T\epsilon_R^*.}
 \tag{GF36}
\]
This strengthens the earlier dominated-convergence conclusion.
It changes neither the required order of the finite-graph
integrals nor GF35's remaining geometric-response criterion.

The CQ manuscript was read in full by the integration
researcher; its stated finite-cover and source-law scopes
are adopted here. No quantitative uniform \(R\)-rate follows
from that argument. QE's new fixed-model, fixed-window rates
do not supply one for these complete varying marks. No
derivative of the IIC functional, cross-prior macroscopic
comparison, or bound for the extensive action is inferred.

[CQ]: https://github.com/TheorySwampland/ising-model-cache/blob/fc79a57bdfffa2f19744fa361ed6b80da2e63ecf/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/compact-quartic-projection.md

[CI]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-current-limit-identification.md

