# Current IIC limits and physical/sign projection over the full hardness family

Date: 2026-10-29, America/Los_Angeles. Thirteenth exploration batch.
Starting main: 2b532354e5aa6f78bc9cc850e06634421e28062e.
The complete [ENTRY.md](../ENTRY.md) was reread.
Status: author derivation using the precisely scoped CH, CQ, QC,
CI and IM inputs below; not independent review or formal certification.
No priority claim is made.

The previous compact current theorem [CQ] allowed \(g\ge g_0>0\).
The local critical compactification [CH](completion-compactified-hardness.md)
also includes \(g\downarrow0\), after changing the spin units.
This note pays the missing pure-quartic current endpoint and
extends the IIC, empirical-mark and physical/own-sign conclusions
to the entire compactified hardness family.

The current itself is invariant under the change of spin units.
The physical/own-sign coefficient is not: it grows like
\(g^{-1/4}\) at the weak endpoint, with an identified finite
positive coefficient. Every field comparison below remains
within the same actual critical prior. No comparison of two
different macroscopic critical laws is inferred.

## 1. Exact normalized coordinates, including the source weights

For \(g>0\), put
\[
 \alpha(g)=\min(g^{1/4},1),\qquad
 z_x=\alpha(g)\phi_x,\qquad
 \lambda_g=\beta_c(g)/\alpha(g)^2 .
 \tag{CIP1}
\]
Let \(\widehat\rho_g\) be the symmetric normalized prior and
\(\widehat\mu_g\) its actual critical free Gibbs state.
CH14--CH35 gives a continuous positive critical coupling
on the compactification
\(\mathcal K=[0,\infty]\), with
\[
 \begin{array}{c|c|c}
  g & \widehat\rho_g(dz) & \lambda_g\\ \hline
  0 & Z_0^{-1}e^{-z^4}\,dz & \kappa_0>0\\
  0<g\le1 & Z_g^{-1}e^{-z^4+2\sqrt g\,z^2}\,dz
                                    & \beta_c(g)/\sqrt g\\
  1\le g<\infty & Z_g^{-1}e^{-g(z^2-1)^2}\,dz
                                    & \beta_c(g)\\
  \infty & (\delta_{-1}+\delta_1)/2 & \beta_c^I .
 \end{array}
 \tag{CIP2}
\]
In particular \(0<\lambda_-\le\lambda_g\le\lambda_+<\infty\).
The two formulas agree at \(g=1\); differentiability at that
coordinate junction is neither needed nor claimed.

Write \(M_j(g)=E_{\rho_g}|r|^j\) in the original units and
\(\widehat M_j(g)=\alpha(g)^jM_j(g)\). For a finite multiplicity
map \(A\), an edge current \(n\) has normalized weight
\[
 \begin{split}
 \widehat w_g^A(n)
 &=\prod_e\frac{(\beta_c(g)/\alpha^2)^{n_e}}{n_e!}
          \prod_x\widehat M_{d_x(n)+A_x}(g)\\
 &=\alpha^{|A|}w_g^A(n).
 \end{split}
 \tag{CIP3}
\]
The identity uses \(\sum_xd_x(n)=2\sum_en_e\).
The source partition function has the same factor, so
\[
 \widehat{\mathsf P}_g^A=\mathsf P_g^A,\qquad
 \widehat G_g(x,y)=\alpha(g)^2G_g(x,y),\qquad
 H_g(x,y)=E_g[s_xs_y],\quad s_x=\operatorname{sign}z_x .
 \tag{CIP4}
\]
Thus current normalization is exactly unchanged for every finite
graph and every fixed-source infinite law. Only the spin and
source-amplitude units change.

For finite \(g\), write the normalized potential as
\(a_4(g)z^4-t(g)z^2\). Its parameters satisfy
\[
 a_4(g)\ge1,\qquad 0\le t(g)/a_4(g)\le2,\qquad
                         0\le J_e\le\lambda_+ .
 \tag{CIP5}
\]
At \(g=0\), set \(a_4=1,t=0\).
At \(g=\infty\), use the Ising endpoint directly.

## 2. Uniform source and count estimates survive both endpoints

The complete-parity integration by parts in QMC3 can be
performed in these coordinates. For \(|A|\le2k\), with
nonnegative quadratic tilts at most \(u\), it gives
\[
 4a_4 E r_x^4
 \le 2k+7+(2t+2u)E r_x^2
                      +\lambda_+\sum_{y\sim x}E r_xr_y .
\]
At a maximizing vertex, Jensen and Cauchy--Schwarz imply
\[
 S_{k,g}(u):=
 \frac{2t+2u+6\lambda_+
       +\sqrt{(2t+2u+6\lambda_+)^2+16a_4(2k+7)}}{8a_4}.
 \tag{CIP6}
\]
The second moment is at most this number. By CIP5,
\(S_{k,g}(0)\le S_k^*<\infty\) uniformly in \(g\).
Also \(\partial_uS_{k,g}(u)\le1/(2a_4)\le1/2\).
The QMC pressure integration therefore proves
\[
 \sup_{g,A}E_g^A
     \exp\left(u\sum_{x\in W}r_x^2\right)
 \le \exp\left\{|W|(S_k^*u+u^2/4)\right\},
 \qquad u\ge0,\quad |A|\le2k .
 \tag{CIP7}
\]
These are finite free-graph bounds, uniform in source positions
and in the allowed edge couplings, before passage to the
infinite critical laws. The complete parity conditioning and
the source multiplicities have not been discarded.
The Ising endpoint follows by finite-graph limits.

Conditional parity-restricted Poisson counts give, as in QMC6,
\[
 \begin{split}
 c_v&=3\lambda_+(e^v-1),\\
 \Lambda_k^*(v)&=6v+7(S_k^*c_v+c_v^2/4),\\
 \sup_{g,A,x}E_g^Ae^{v d_x(n)}
       &\le e^{\Lambda_k^*(v)},\\
 \sup_{g,A}E_g^Ae^{v\sum_{e\in F}n_e}
       &\le e^{\Lambda_k^*(|F|v)} .
 \end{split}
 \tag{CIP8}
\]
Every fixed \(v\) and finite \(F\) is allowed. No estimate
conditioned on an arbitrary full count record is asserted.

CH supplies local critical weak convergence with quadratic
exponential moments throughout \(\mathcal K\). The exact
edge-removal formula CQ11, now with \(\lambda_g,z\), and
CIP7--CIP8 consequently imply, for fixed \(A,F\),
\[
 \mathsf P_g^A|_F
 \quad\hbox{is continuous in \(g\in\mathcal K\) in TV,
 including every fixed count-moment weight.}
 \tag{CIP9}
\]
The denominator \(E_{\widehat\mu_g}z_A\) is positive and
continuous for fixed \(A\), hence has a positive minimum.
For each count assignment the numerator has a quadratic
exponential majorant; the count tail is removed afterwards.

At the weak endpoint, fixed-degree radial kernels converge
in weighted total variation to those for \(e^{-r^4}\).
At the hard endpoint they converge weakly to unit radius,
and their fixed moments converge. Finite FK records are
discrete, so their laws remain TV-continuous there.
There is no TV convergence from a continuous radial density
to a point mass.

## 3. The pure-quartic current IIC is a paid endpoint

The point \(g=0\) in CIP2 is the interacting critical model
with prior \(e^{-z^4}\), not a Gaussian zero-quartic-coupling
model. Here are the inputs needed to apply the QC/CI proof
at that endpoint.

### 3.1 Finite coefficients and source allocation

For every \(t>0\), the prior \(e^{-z^4+t z^2}\) is the
exact rescaling of the original model at \(g=t^2/4\).
The unrestricted finite-current QPC inequality therefore
holds in these coordinates. Every fixed current coefficient
uses finitely many positive prior moments. Those moments
converge as \(t\downarrow0\), so the same coefficient inequality
holds at \(t=0\). The finite source-allocation identities and
their positive denominators pass in exactly this finite
coefficient sense.

For the diagonal budget in QC4, the scaling is explicit.
Its source weight \(a_y(u)\) and mark \(Y_u\) each acquire
the factor \(\alpha^2\). Hence the original diagonal constant
becomes \(\alpha^2B_g\). For \(g\le1\), the AQS constant
recorded in CQ21's setup is bounded by
\[
 \alpha^2 B_g
 \le \sqrt g+
       \sqrt{30(\alpha^2S(g,\beta_c(g)))^2+1/4}
 \le B_*<\infty .
 \tag{CIP10}
\]
The middle second-moment quantity is the zero-source version
of CIP6. Thus no divergent original-unit constant is carried
into the pure-quartic limit. The off-diagonal QC kernel scales
homogeneously by \(\alpha^4\).

For each fixed finite graph this yields precisely QC4--QC6
at \(t=0\), with a finite diagonal constant. Fixed-source
infinite-volume convergence and the Hilbert-space density
passage QC7--QC9 are available by critical uniqueness and
CIP7--CIP9. No global conditional mark is passed pointwise
through a merely local limit.

### 3.2 The spectral, phase and bubble hypotheses

The primary quartic model in [DCP], equation (1.2), permits
every real quadratic coefficient. Its Theorem 1.3 and
Theorem 1.8 therefore apply to quartic coefficient one and
quadratic coefficient zero. They supply the critical
two-point lower bound used by QC and the divergent physical
bubble. The sliding-scale estimate [ADC], Theorem 5.6,
also applies to this nearest-neighbor Griffiths--Simon
model, including its critical limiting case.

The corresponding critical uniqueness and phase statements
are [GPPS], Theorem 1.3 and Propositions C.1--C.2, again with
arbitrary real quadratic coefficient. They are already
the pure-quartic local-state inputs in CH.
Critical FK nonpercolation follows from the same
magnetization/FK identity used by CQ14 and positive radii.

Consequently the actual pure-quartic model meets all
hypotheses of QC's weighted-shell construction: its finite
coefficient budget, diagonal moment bound, coarse axial
bounds, absolute spectral gradient, sliding susceptibility
bound and divergent bubble. QC18--QC29 gives, outside
any fixed inner radius, a finite splitting support and
weights whose complete-law squared-density error is
arbitrarily small. CI's fixed-dimensional deconvolution
then constructs a unique one-ended current law \(I_0\)
and its two-fixed-endpoint product limit.

This is an extension of those author derivations to one
additional admissible quartic parameter. It is not an
independent proof of the splitting or deconvolution theorem,
nor a claim that local convergence of ordinary laws alone
would identify an IIC.

## 4. Continuous finite experiments now cover all hardnesses

We give the uniformity step to make its quantifiers explicit.
Write \(\widehat G_g(x)=E_{\widehat\mu_g}z_0z_x\).
The source-free finite-volume recovery and FK no-arm buffers
are uniform on \(\mathcal K\), by exactly CQ13--CQ18:

- fixed critical local moments and finite-volume moments
  are continuous, with monotone free-volume convergence;
- each fixed finite ordinary FK arm probability is
  continuous and decreases to zero;
- compactness makes both convergences uniform;
- the sharp-length, infrared and MMS inputs have common
  coarse axial constants because \(\lambda_g\) is bounded
  above and away from zero and CIP7 is uniform.

The absolute UD gradient proof and QMC's source-correct
response budget thus have common constants on \(\mathcal K\).
This supplies a uniform source-free local-window comparison
against a fixed remote even source packet. As in CQ, the
complete exterior comparison keeps the local window
source-free; no sourced-endpoint/full-exterior theorem is used.

For a finite splitting set \(S\) and nonnegative weights
\(v_u\), let \(A_g=\sum_{u\in S}v_u\widehat G_g(u)>0\).
The limiting complete-density upper budget is
\[
 \begin{split}
 \mathcal B_g(v,S)=A_g^{-2}\bigg[
 B_*\sum_uv_u^2\widehat G_g(u)
 +\sum_{u\ne v}v_uv_v\{
  \widehat G_g(u-v)^2\\
 +\widehat G_g(u-v)
       [\widehat G_g(u)+\widehat G_g(v)]\}\bigg]-1 .
 \end{split}
 \tag{CIP11}
\]
This is a finite continuous function on \(\mathcal K\).
The uniform constant \(B_*\) includes both the weak bound
CIP10 and CQ's hard-family bound. Increasing the diagonal
constant does not prevent QC's reciprocal-shell budget
from making the experiment arbitrarily accurate.

At each parameter, including zero and infinity, choose a
successful finite experiment outside a prescribed \(B_m\).
It remains successful on a neighborhood by CIP11.
A finite cover and a continuous partition of unity combine
these experiments. Convexity of the squared density norm
gives, for every prescribed \(\epsilon>0,m\), one finite
support \(U\) outside \(B_m\) such that
\[
 \sup_{g\in\mathcal K,\ |y|\ge N}
 \chi^2\left(
    \sum_{u\in U}\delta_{g,y}(u)\mu_{g,u,y}
                 \,\middle\Vert\,\mu_{g,y}\right)
 \le\epsilon^2
 \tag{CIP12}
\]
once \(N\) is sufficiently large. The exact weights have
continuous endpoint-independent limiting weights, uniformly
in \(g\). The finite support is chosen before \(N\).
This finite-cover construction alone gives no effective
dependence of \(N\) on the accuracy or on the parameter
family. The late Section 9 obtains an explicit scale modulus
from the new tracked reflected-current input.

The vacuum zero-count probability obeys
\[
 \mathsf P_g^0(n_F=0)
 \ge\exp\left(-\lambda_g
              \sum_{\{x,y\}\in F}\widehat G_g(x,y)\right)
 \ge e^{-C|F|}>0 .
 \tag{CIP13}
\]
Together with CIP8 this makes the fixed-dimensional
deconvolution constants common over the whole family.
Applying CQ25--CQ27 to CIP12 yields
\[
 \boxed{\begin{split}
 &\sup_{g\in\mathcal K,\ |y|\ge N}
       \|\mathsf P_g^{0y}|_F-I_g|_F\|_{\rm TV}\longrightarrow0,\\
 &\sup_{g\in\mathcal K,\ |y|\ge N}
       \|\mathsf P_g^{0y}|_{F,J+y}
                  -I_g|_F\otimes I_g|_J\|_{\rm TV}\longrightarrow0,\\
 &g\longmapsto I_g|_F
                       \quad\hbox{is TV-continuous on }\mathcal K .
 \end{split}}
 \tag{CIP14}
\]
Every window is fixed. The source count is fixed, and
there is no factor proportional to the finite splitting
support size. Count-moment-weighted versions follow from
CIP8 and an exponent reserve.

## 5. The normalized scalar has two finite endpoint values

Define the normalized own-sign tilt and its mean by
\[
 t_{s,g}(n)=
       \frac{\widehat M_{d_0(n)}(g)}
            {\widehat M_{d_0(n)+1}(g)},\qquad
 \widehat\ell_s(g)=E_{I_g}t_{s,g},\qquad
                       C(g)=\widehat\ell_s(g)^{-1}.
 \tag{CIP15}
\]
Prior log-convexity gives
\(t_{s,g}\le1/\widehat M_1(g)\), uniformly bounded on
\(\mathcal K\). A fixed degree cutoff carries uniformly
positive probability by CIP8; the finitely many corresponding
moment ratios have a positive minimum. CIP14 and count
truncation therefore prove
\[
 C\in C(\mathcal K),\qquad
 0<C_-\le C(g)\le C_+<\infty,\qquad C(\infty)=1 .
 \tag{CIP16}
\]
For finite \(g>0\), CIP3 gives the exact conversion
\[
 \widehat\ell_s(g)=\alpha(g)^{-1}\ell_s(g),\qquad
 C(g)=\alpha(g)c_g .
 \tag{CIP17}
\]
Thus the new weak-endpoint amplitude statement is
\[
 \boxed{
 g^{1/4}c_g\longrightarrow C(0)\in(0,\infty)
                       \quad(g\downarrow0).}
 \tag{CIP18}
\]
At the pure-quartic endpoint the prior moments are explicit:
\[
 \widehat M_j(0)=
       \frac{\Gamma((j+1)/4)}{\Gamma(1/4)},\qquad
 C(0)^{-1}
   =E_{I_0}
       \frac{\Gamma((d_0+1)/4)}{\Gamma((d_0+2)/4)} .
 \tag{CIP19}
\]
This identifies a constant through the pure-quartic IIC.
It does not evaluate it numerically or provide an infrared
pure-power normalization.

The exact own-sign radial kernel at an endpoint is
\(r^{d_0}\widehat\rho_g^+(dr)/\widehat M_{d_0}(g)\),
with the subsequent zero-count sprinkling
\(1-e^{-\lambda_gr_xr_y}\). Applying the bounded endpoint
tilts, then these same-parameter product kernels, to CIP14
gives the plain-FK connection limit \(\nu_g\) and
\[
 \sup_{g\in\mathcal K,\ |y|\ge N}
 \left\|
  \mathbb P_g(\omega_{F},\omega_{J+y}\mid0\leftrightarrow y)
       -\nu_g|_F\otimes\nu_g|_J
 \right\|_{\rm TV}\longrightarrow0 .
 \tag{CIP20}
\]
Finite bond marginals of \(\nu_g\) are continuous on
\(\mathcal K\). This includes the original Ising law at
infinity and the pure-quartic law at zero, with their
distinct root biases retained.

## 6. Global empirical laws for complete bounded bond marks

Let \(f_g\) be a family of bounded bond marks with a common
supremum bound \(M\), and finite-window approximants
\(f_g^{[L]}\) on common windows satisfying
\[
 \delta_L:=\sup_{g\in\mathcal K}
          \|f_g-f_g^{[L]}\|_\infty\longrightarrow0 .
 \tag{CIP21}
\]
The marks need not depend continuously on \(g\).
Uniform TV in CIP20 controls every bounded test on each
fixed window, so the centered endpoint modulus used by IM12
tends to zero uniformly over this family.

For each nonnegative summable source \(w\), let
\(\chi_{w,g}=E_g(\sum w_xs_x)^2/\|w\|_2^2\), and use its
actual squared-cluster-mass bias \(\mathbb Q_{w,g}\).
For source arrays with
\(\inf_{g\in\mathcal K}\chi_{w_{R,g},g}\to\infty\),
IM's exact near/far identity gives
\[
 \boxed{
 \sup_{g\in\mathcal K}
 \|\eta_{C,w_{R,g}}(f_g)-\nu_g(f_g)\|
                       _{L^p(\mathbb Q_{w_{R,g},g})}
       \longrightarrow0,\qquad 1\le p<\infty .}
 \tag{CIP22}
\]
For a fixed near radius, its susceptibility sum is uniformly
bounded. First increase \(R\), then the near radius, then
the approximating window as necessary. The common supremum
bound upgrades the second moment to all fixed moments.

Every fixed local degree statistic is included. Its IIC mean
is continuous from pure quartic to Ising. For a parameter-
continuous family in the common sup norm the complete mean
\(g\mapsto\nu_g(f_g)\) is continuous as well. General arrays
in CIP21 are only asserted to concentrate at their own
parameter-dependent means.

## 7. Uniform full fields, with each model's own variance

Fix a nonnegative smooth compactly supported \(f_0\), at
least one on \([-2,2]^3\). For every real \(R\ge1\), set
\[
 \begin{split}
 V_{R,g}&=E_g\left(\sum_x f_0(x/R)z_x\right)^2,\qquad
 W_{R,g}=E_g\left(\sum_x f_0(x/R)s_x\right)^2,\\
 X_{R,g}(f)&=V_{R,g}^{-1/2}\sum_xf(x/R)z_x,\\
 T_{R,g}(f)&=V_{R,g}^{-1/2}C(g)\sum_xf(x/R)s_x,\qquad
 Y_{R,g}(f)=W_{R,g}^{-1/2}\sum_xf(x/R)s_x .
 \end{split}
 \tag{CIP23}
\]
The physical field \(X_{R,g}\) is unchanged by the spin
rescaling, since its numerator and normalizer both acquire
\(\alpha(g)\). The own-sign field \(Y_{R,g}\) uses its
own bump variance.

### 7.1 A uniform near-diagonal estimate

For fixed \(r\), the finite critical free-box susceptibility
used in CQ30 is continuous on \(\mathcal K\), increases in
\(r\), and diverges at every parameter. At zero this follows
from the pure-quartic critical susceptibility; at infinity
it is the original Ising susceptibility. Compactness gives
uniform divergence. The positive-bump lower comparison yields
\[
 \inf_{g\in\mathcal K}\frac{V_{R,g}}{R^3}
                                \longrightarrow\infty .
 \tag{CIP24}
\]
This uses no uniform constant in the strong bubble lower
bound and no critical exponent.

The exact one- and two-endpoint sign insertion ratios in
CIP14--CIP15 make the covariance of
\(s_x-\widehat\ell_s(g)z_x\), divided by
\(\widehat G_g(y-x)\), tend to zero uniformly as the
separation grows. Uniform source moments handle the finitely
many overlapping displacements. Splitting the source variance
at a fixed displacement radius \(L\) therefore bounds the
near term by \(C_{L,f}R^3/V_{R,g}\), and the far term by a
uniformly small endpoint modulus times the positive-source
variance ratio. This proves
\[
 \sup_{g\in\mathcal K}
       \|X_{R,g}(f)-T_{R,g}(f)\|_2\longrightarrow0 .
 \tag{CIP25}
\]
The convergence is uniform on bounded Schwartz source sets.

### 7.2 Gaussian envelopes and the Hilbert norm

The physical GHS/Wick bound and translated-cube variance
comparison give a common source envelope. The repeated-label
sign inequality CI27 introduces only
\(\max(1,\widehat M_1(g)^{-1})\), uniformly bounded.
With \(P(f)=\sum_{z\in\mathbb Z^3}
\sup_{x\in z+[0,1]^3}|f(x)|\), this yields
\[
 \|X_{R,g}(f)\|_{\psi_2}
          +\|T_{R,g}(f)\|_{\psi_2}\le C P(f).
 \tag{CIP26}
\]
The inequality concerns sources in the actual critical law,
not arbitrary completion states.

For the normalized Hermite basis, use GT19,
\(P(e_\gamma)\le C(1+|\gamma|)^3\), and the convention
\(\|u\|_{-s}^2=\sum_\gamma(1+|\gamma|)^{-2s}|u(e_\gamma)|^2\).
The multiplicity at total order \(m\) is \(O((m+1)^2)\).
Thus the envelope sums at \(s=19/4\), while the modewise
second-moment convergence in CIP25 sums at \(s=5\).
Consequently
\[
 \begin{split}
 &\sup_{R,g}\left[
 Ee^{\|X_{R,g}\|_{-19/4}^2/A^2}
       +Ee^{\|T_{R,g}\|_{-19/4}^2/A^2}\right]\le4,\\
 &\sup_{g\in\mathcal K}
       \|X_{R,g}-T_{R,g}\|_{L^p(H_{-5})}\longrightarrow0,
                                  \qquad p<\infty .
 \end{split}
 \tag{CIP27}
\]
For the norm's second moment, dominated summation uses the
same polynomial envelope. Higher fixed moments follow by
interpolating with the Gaussian norm envelope. The compact
inclusion \(H_{-19/4}\hookrightarrow H_{-5}\) gives tightness
as full tempered-distribution-valued fields.

Taking \(f=f_0\) in CIP25 and comparing the two \(L^2\) norms gives
\[
 \sup_{g\in\mathcal K}
 \left|\frac{C(g)\sqrt{W_{R,g}}}{\sqrt{V_{R,g}}}-1\right|
                                      \longrightarrow0 .
 \tag{CIP28}
\]
The scalar is positive. For all sufficiently large \(R\) it is
uniformly bounded away from zero. Substitution in CIP23--CIP27
proves the own-variance version:
\[
 \boxed{
 \sup_{g\in\mathcal K}
       \|X_{R,g}-Y_{R,g}\|_{L^p(H_{-5})}\longrightarrow0,
                    \qquad 1\le p<\infty .}
 \tag{CIP29}
\]
It holds for every real radius, hence for every real mesh
\(a=1/R\downarrow0\), and for any moving \(g=g(a)>0\).
The fields are compared on their original physical/sign
probability space.

There is also convergence in every strictly sub-Gaussian
exponential norm. For \(1\le q<2\), define
\(\|U\|_{\psi_q}=\inf\{s:Ee^{|U|^q/s^q}\le2\}\).
If \(\|U\|_{\psi_2}\le A\) and \(E|U|^2\le d^2\),
a three-region split at
\(\sqrt{Ad}\) and \(A\sqrt{\log(A/d)}\) gives, for \(d/A\)
sufficiently small,
\[
 \|U\|_{\psi_q}
 \le C_q A[\log(e+A/d)]^{\,1/2-1/q}.
 \tag{CIP30}
\]
To verify the bound, set the proposed norm scale to a large
constant times the right side. On the middle region, Chebyshev
gives probability at most \(d/A\), while the exponential
factor is at most \((A/d)^{1/4}\). On the upper region,
\((|U|/s)^q\le |U|^2/(2A^2)\); Cauchy--Schwarz and the
Gaussian tail bound control its expectation. On the lower
region the exponential converges uniformly to one.
The case \(d=0\) is immediate.

Apply this to the Hilbert norm difference, using the
triangle inequality for the marginal Gaussian envelopes
and CIP29 at \(p=2\). The \(\psi_q\) norm tends to zero
uniformly in \(g\). A vanishing \(\psi_2\) difference is
not asserted.

The same near/far proof applies to the marked fields
\[
 W_{R,g}^{-1/2}\sum_x f(x/R)s_x
                         [f_{g,x}-\nu_g(f_g)]
\]
for families satisfying CIP21. Their complete field
\(L^p(H_{-5})\) and \(\psi_q(H_{-5})\), \(q<2\), errors
vanish uniformly. The fixed bond mark and the Schwartz
test are separate arguments in this display.

## 8. Entire sources and complete reweighting experiments

CIP26--CIP29 and
\(|e^u-e^v|\le|u-v|(e^{\operatorname{Re}u}
+e^{\operatorname{Re}v})\) give
\[
 \sup_{\substack{g\in\mathcal K\\f\in\mathcal F}}
   |E_g e^{X_{R,g}(f)}-E_g e^{Y_{R,g}(f)}|
                       \longrightarrow0
 \tag{CIP31}
\]
for every bounded complex Schwartz set \(\mathcal F\).
Cauchy's formula on slightly larger finite source polydiscs
gives all fixed complex derivatives and mixed moments.

There is a full-configuration comparison in addition to the
field marginal statement. Fix real tests \(f_1,\ldots,f_k\).
For their two source vectors \(x=(X(f_i))\), \(y=(Y(f_i))\),
let
\[
 U(v)=h\cdot v+\tfrac12v^\mathsf T K v,\qquad K=K^\mathsf T .
 \tag{CIP32}
\]
Allow \(h,K\) in a fixed compact set. If the positive quadratic
part stays strictly inside the common Gaussian integrability
margin, both \(e^{U(x)}\) and \(e^{U(y)}\) have uniformly
bounded \(r\)-th moments for some \(r>1\). Explicitly, choose
\(B\) with
\[
 E_g\exp(|x|^2/B^2)+E_g\exp(|y|^2/B^2)\le4;
\]
it suffices that
\(\frac12\max(\lambda_{\max}(K),0)<B^{-2}\), with a common
strict margin. Negative quadratic forms in any fixed compact
family are allowed. Jensen bounds all normalizers below.

Put \(A=U(x),\,B_0=U(y),\,D=A-B_0\), and let
\(\mu_t\) be the actual full configuration law tilted by
\(B_0+tD\). The uniform exponential moment reserve and
Hölder imply, for one fixed \(q=r/(r-1)\),
\[
 \begin{split}
 &|\log E e^A-\log E e^{B_0}|
       +\|\mu_1-\mu_0\|_{\rm TV}\le C\|D\|_{L^q},\\
 &D_{\rm KL}(\mu_1\Vert\mu_0)
       +D_{\rm KL}(\mu_0\Vert\mu_1)
     =\int_0^1\operatorname{Var}_{\mu_t}(D)\,dt
                              \le C\|D\|_{L^{2q}}^2 .
 \end{split}
 \tag{CIP33}
\]
The identity follows by differentiating the finite tilt
log-normalizer; the common moment reserve justifies it.
Products with the Gaussian source coordinates show that
both right sides tend to zero uniformly in \(g\) and the
allowed tilt parameters.

These TV and entropy assertions compare two reweightings
of the same underlying actual configuration law. They do
not assert total variation between a continuous-spin field
marginal and a sign-field marginal.

For the two actual tilted field marginals, use the common
subcoupling with density equal to the minimum of the two
normalized densities, as in GT25--GT26. The density difference
has vanishing weighted Hilbert moments by Hölder; the field
difference has vanishing moments by CIP29. Therefore
\[
 \sup_{g\in\mathcal K}
 W_p^{H_{-5}}\left(
       \mathcal L(X_{R,g})^U,\mathcal L(Y_{R,g})^U\right)
              \longrightarrow0,\qquad p<\infty .
 \tag{CIP34}
\]
Tilted mixed Schwartz moments also converge, and the tilted
fields retain Gaussian Hilbert tails with a smaller exponent.
No unrestricted positive quadratic or quartic source is
included.

## 9. Late quantitative continuation over the entire normalized family

During this batch, main advanced to
1b06ccbc400418ef9e568767ae95ea48c3e18d9f. The new session-8
[UQR] supplies a parameter accounting of the reflected-current
proof, and [GWR] sharpens the total-degree coefficient budget.
The root read UQR Sections 1--6 through UQR18, and GWR
Sections 1--6 through GWR11. The following extension uses
their stated proofs with the normalized inputs above. It
does not attribute a uniform conclusion to the pointwise
published theorem alone.

### 9.1 Common count, spatial and splitting constants

For any tested edge set \(F\), put \(m=|F|\) and
\(N_F=\sum_{e\in F}n_e\). The direct complete-parity argument
in QCM7/UQR3 improves CIP8's last, fixed-window estimate to
\[
 \boxed{
 \sup_{g\in\mathcal K,\ |A|\le2k}E_g^Ae^{vN_F}
 \le
 \exp\{m[v+2S_k^*c_v+c_v^2/2]\},\qquad
 c_v=3\lambda_+(e^v-1),\quad v\ge0 .}
 \tag{CIP35}
\]
Indeed the conditional Poisson-parity product is at most
\(\exp\{mv+(e^v-1)\lambda_+\sum_{ab\in F}r_ar_b\}\).
Degree six bounds the second exponent by
\(c_v\sum_{V(F)}r_x^2\), and \(|V(F)|\le2m\).
CIP7 then gives the displayed estimate without a
dimension-dependent Holder exponent. It passes to the
IIC and to the fixed-source mixtures and products used below.
CIP13 already supplies the common vacuum floor \(e^{-Cm}\).

For the strong spatial estimate, write
\[
 \widehat q_g(n)=\widehat G_g(ne_1),\qquad
 \widehat\chi_g(r)=\sum_{x\in B_r}\widehat G_g(x),\qquad
 \widehat H_g(r)=\sum_{j\le r}(j+2)\widehat q_g(j).
\]
The proof UQR6--UQR9 requires only the nearest-neighbor
Griffiths--Simon/reflection structure, a positive bounded
coupling corridor, uniformly bounded local second moments,
and the sharp-length, infrared, MMS and spectral-gradient
inputs. These all hold here by CIP1--CIP14, including the
pure-quartic endpoint. More explicitly:

- In the GS approximants use subcritical couplings in
  \([\lambda_-/2,\lambda_+]\). The reflected-arm failure
  bound is \(C\lambda \sum_{u\sim0}\widehat G(0,\mathcal R_nu)
  \le C'/n\). The off-diagonal infrared factor \(1/\lambda\)
  cancels before a common initial scale is selected.
- Sharpness and the six-direction reduction give the
  unmultiplied boundary expectation at least \(c/\lambda\).
  The next reflected-current estimate costs another
  \(\lambda\). Retain the resulting \(\lambda^2\) multiplying
  the reflected correlation-product sum, exactly as UQR8.
- The spectral reduction uses only geometry and
  \(\sup_g\widehat G_g(0)<\infty\). Finite neighbor offsets
  are absorbed by that bound. Take the GS and critical
  limits separately for each parameter after these common
  constants have been obtained.

There is consequently one \(n_0,c>0\) such that
\[
 \boxed{
 \widehat q_g(n)\ge
 \frac{c}{\widehat\chi_g(4n)+n\widehat H_g(4n)},
       \qquad n\ge n_0,\quad g\in\mathcal K .}
 \tag{CIP36}
\]
The pure-quartic and Ising models are directly admissible
endpoints of this argument. Equivalently their fixed-scale
inequalities follow by CIP9/local physical continuity.
The sliding-susceptibility additive diagonal term is
uniformly absorbed because
\(\inf_g\widehat M_2(g)>0\). Thus the full UQR5 input
package also has common constants in these units.

Set \(b_{g,j}=2^{3j}\widehat q_g(2^j)^2\) and
\(\mathcal B_{g,j}=1+\widehat q_g(0)^2+\sum_{i\le j}b_{g,i}\).
UQR10--UQR12 now gives, with common constants,
\(b_{g,j}\mathcal B_{g,j}\ge c\),
\(c\sqrt{1+j}\le\mathcal B_{g,j}\le C2^j\), and a finite
reciprocal-shell budget at least \(c\log\log N\) between
radii \(c(\log N)^{1/4}\) and \(2N^{1/8}\).
CIP10 pays the diagonal source-allocation constant; the
off-diagonal QC budget is homogeneous in the normalized
correlations. QPC and the complete-density passage used
in Section 3 therefore give
\[
 \boxed{\begin{split}
 &S_{g,N}\subset
       B_{2N^{1/8}}\setminus B_{c(\log N)^{1/4}},\\
 &\sup_{g\in\mathcal K,\ |y|\ge N}
 \chi^2\!\left(
    \sum_{u\in S_{g,N}}\alpha_{g,N,y}(u)
       [\mathsf P_g^{0u}*\mathsf P_g^{uy}]
       \,\middle\Vert\,\mathsf P_g^{0y}*\mathsf P_g^0
        \right)\le \frac{C}{\log\log N},\\
 &\sup_{g\in\mathcal K,\ |y|\ge N}
       \|\alpha_{g,N,y}-\alpha_{g,N,\infty}\|_1
             \le C N^{-1/8}\log N .
 \end{split}}
 \tag{CIP37}
\]
All statements concern complete current laws. No common
set of good shells is presumed: their finite selection
may depend on \(g,N\). Continuity of that selection is
unnecessary for the bound.

### 9.2 Quantitative consequences and the logical order

The fixed-dimensional UQR14 inversion proof applies to
CIP35--CIP37 and the common source-free response bound
in Section 4. Hence for fixed windows \(F,J\), and every
\(0<a<1/2\),
\[
 \boxed{\begin{split}
 &\sup_{g\in\mathcal K,\ |y|\ge N}
 \|\mathsf P_g^{0y}|_F-I_g|_F\|_{\rm TV}
       \le C_{F,a}(\log\log N)^{-a},\\
 &\sup_{g\in\mathcal K,\ |y|\ge N}
 \|\mathsf P_g^{0y}|_{F,J+y}
                  -I_g|_F\otimes I_g|_J\|_{\rm TV}
       \le C_{F,J,a}(\log\log N)^{-a}.
 \end{split}}
 \tag{CIP38}
\]
The same-g own-sign tilts have common bounds by CIP15--CIP16,
and the radial/FK kernels contract TV. Fixed root count
weights retain every strict exponent through CIP35 and
Holder. This improves the qualitative conclusion CIP14;
its continuity assertion still follows from Section 4.

The companion [QCM](quantitative-complete-marks.md) uses
CIP35--CIP37 as its quantitative input package, not CIP38
or any conclusion about complete marks. Its real-cube
deconvolution and GWR's coefficient estimate give explicit
dimension dependence \(e^{C(m+1)}\), and therefore the
uniform complete-mark rate
\[
 \mathfrak r_c(N)=
 \exp\!\left[-c\{\log\log\log(e^{e^e}+N)\}^{1/3}\right].
\]
This is uniform for a common bounded exponentially localized
bond-mark ball over all \(g\in\mathcal K\).
Arbitrary deterministic site-, scale- and parameter-dependent
marks in that ball are allowed. The mean at each parameter
remains its own \(\nu_g\) mean. QCM's proof and its global
continuation give the precise empirical, \(H_{-5}\), entire
source and magnetic-tilt versions. No continuity of the
chosen mark array in \(g\) is required.

For the fixed one-site physical/own-sign comparison,
CIP38 gives the faster inverse-double-logarithmic estimate.
The uniform coarse axial lower bound gives
\(V_{R,g}\ge cR^4\); the near diagonal costs \(CL^2/R\),
while the normalized covariance beyond \(L\) costs
\(C_a(\log\log L)^{-a}\). These bounds multiply
\(S_4(f)^2\), so the Hermite summation of Section 7 preserves
the \(L^2\) rate. Choose \(L=R^{1/4}\), then interpolate
with the common Gaussian Hilbert envelope to obtain
\[
 \boxed{
 \sup_{g\in\mathcal K}
       \|X_{R,g}-Y_{R,g}\|_{L^p(H_{-5})}
       \le C_{p,b}(\log\log R)^{-b},
 \quad R\ge e^e,\quad 0<b<\frac{1}{2\max(p,2)} .}
 \tag{CIP39}
\]
Enlarge constants on a fixed bounded range of \(R\).
The reference-variance ratio in CIP28 has the corresponding
\(L^2\) rate, so changing to the own-sign normalizer does
not lose the exponent. Entire bounded complex source
functions and all their fixed derivatives also retain
every exponent \(b<1/4\), using one residual factor in
\(L^2\) and the common Gaussian source envelope. The
qualitative quadratic-tilt conclusions CIP32--CIP34 remain
valid with their strict Gaussian margin.

These are explicit scale moduli with finite common
constants, not numerically certified parameter bounds.
The new uniform rate compares the physical and sign
descriptions of each same model. It does not estimate the
extensive change of the bond geometry between two priors.

## 10. Consequences, provenance and the remaining comparison

The new endpoint is the pure-quartic critical current IIC.
The global conclusions follow from exact source scaling,
uniform normalized source estimates, the finite-coefficient
extension at that endpoint, and CQ's continuous finite
splitting experiments. The normalized scalar \(C(g)\)
stays finite and positive at both ends; its original-unit
version has the weak asymptotic CIP18.

These facts do not equate the macroscopic law at \(g(a)\)
with that at zero, at infinity, or at any other parameter.
Uniform within-model projection and local parameter
continuity do not interchange a parameter limit with a
growing observation scale. GF's extensive bond-geometry
response remains open. The fixed pure-power normalization,
same-model scale limit and non-Gaussian conformal target
are unchanged.

Read and input scope:

- [CH](completion-compactified-hardness.md), CH14--CH35:
  the normalized critical compactification, global quartic
  envelopes, local quadratic-exponential continuity and
  positive finite normalizers; adopted from the previous batch.
- [CQ], CQ1--CQ34, and [QC], QC1--QC35, were read in full
  for this extension. The finite-cover and weighted-shell
  arguments are reused with their hypotheses checked at
  the additional endpoint, not independently re-audited.
- [QMC], QMC1--QMC13: exact multiplicities, complete-parity
  moment bounds, current kernels and source-correct response.
  CIP5--CIP8 explicitly normalize their parameter dependence.
- [CI] and [IM](cluster-iic-scalar-identification.md):
  the stated fixed-dimensional current identification,
  own-sign root tilt, marked source and empirical identities.
- [GT](global-completion-transport.md), GT19--GT26:
  Hermite envelope summation and the common-density
  full-field transport argument.
- [UQR], Sections 1--6 through UQR18, and [GWR], Sections
  1--6 through GWR11: read directly at the late main refresh.
  Section 9 records their precise normalized parameter use.
  The QCM companion supplies the real-cube inversion and
  complete-mark consequences after CIP35--CIP37; these
  three input estimates do not depend on those consequences.
- [DCP], the model in (1.2), Theorems 1.3 and 1.8:
  opened directly for the pure-quartic, zero quadratic
  coefficient scope. No uniform strong-bubble constant
  is attributed to that pointwise input.
- [GPPS], its arbitrary-real-quadratic model, Theorem 1.3
  and Propositions C.1--C.2, and [ADC], Theorem 5.6:
  primary scopes opened directly for the new endpoint.

[QC]: https://github.com/TheorySwampland/ising-model-cache/blob/2b532354e5aa6f78bc9cc850e06634421e28062e/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-splitting-concentration.md
[CQ]: https://github.com/TheorySwampland/ising-model-cache/blob/2b532354e5aa6f78bc9cc850e06634421e28062e/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/compact-quartic-projection.md
[QMC]: https://github.com/TheorySwampland/ising-model-cache/blob/2b532354e5aa6f78bc9cc850e06634421e28062e/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-multisource-comparison.md
[CI]: https://github.com/TheorySwampland/ising-model-cache/blob/2b532354e5aa6f78bc9cc850e06634421e28062e/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-current-limit-identification.md
[DCP]: https://arxiv.org/html/2404.05700v2
[GPPS]: https://arxiv.org/html/2211.00319v2
[ADC]: https://arxiv.org/html/1912.07973v4
[UQR]: https://github.com/TheorySwampland/ising-model-cache/blob/1b06ccbc400418ef9e568767ae95ea48c3e18d9f/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/uniform-quartic-rates.md
[GWR]: https://github.com/TheorySwampland/ising-model-cache/blob/1b06ccbc400418ef9e568767ae95ea48c3e18d9f/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/growing-window-current-projection.md
