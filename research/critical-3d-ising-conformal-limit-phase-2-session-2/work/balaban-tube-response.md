# Centered tube response and the remaining boundary mean profile

Date: 2026-10-29 (UTC). Forward derivation after the 5ac7ff8 batch.
The original model, zero-source flags and ordinary separator
conditioning are retained. This is new work on BTR21, without an
independent audit of the unchanged inputs.

## 1. Paid result and remaining input

On a finite raw tube of fixed coarse width, the high-detail score
has an exponential bound in which the entire centered fluctuation
cost is uniform in the tube length. Its only unbounded boundary
term is the square of the high-detail mean profile of the actual
ordinary tube law.

Three estimates pay this reduction. A finite Simon--Lieb recursion
bounds the covariance row from any tube spin to the target faces.
The local support of each detail vector gives a uniform normalized
covariance trace, at every real external field. A Gaussian integral
using both the trace and operator bounds then controls the centered
quadratic exponential. No signed Loewner covariance comparison is
used.

This proves BTR21 for free raw tubes and proves a quantitative
mean-profile version for every raw boundary. It does not yet bound
that mean profile uniformly over arbitrary boundaries, or under
arbitrary far reweighting. The last sections identify exactly the
additional profile budget needed for actual retained-path rarity.
The tube is contained in a straight cylinder of bounded coarse
width; a tube following an arbitrary widely wandering animal is
not silently included.

## 2. Finite graphs and the tube geometry

Write beta=beta_c. The inherited infrared and finite-graph inputs
are
\[
 G_{\mathbb Z^3}(u,v)\le\frac{C_{\rm IR}}{1+\|u-v\|_\infty},
 \qquad
 0\le\operatorname{Cov}_{\Omega,h}(\sigma_u,\sigma_v)
       \le G_{\Omega,0}(u,v)\le G_{\mathbb Z^3}(u,v).
 \tag{BTU1}
\]
The middle inequality is DSS on the same finite induced graph,
with arbitrary real fields. Raw exterior pins are encoded by
ordinary boundary fields. The last inequality is zero-field
ferromagnetic volume comparison.

For zero-field finite graphs use the Simon--Lieb bound, for i in
S subset Omega and j outside S,
\[
 G_{\Omega,0}(i,j)\le
 \beta\sum_{\substack{u\in S,\ v\in\Omega\setminus S\\u\sim v}}
       G_{S,0}(i,u)G_{\Omega,0}(v,j).
 \tag{BTU2}
\]
This is the singleton-target case of the usual inequality; the
primary-source form (2.23) cited below has precisely this beta
edge coefficient. No slab critical temperature is imported.

Let n=2^N, m=n+1, and let I be a finite family of coarse cells.
Their centers lie in
Z times {0,...,b_perp-1}^2 for a fixed integer b_perp>=1.
Each target interior Q_x=mx+{1,...,n}^3 and its adjacent separator
faces Gamma_x are contained in a finite induced raw domain Omega.
After a transverse translation assume
\[
 \Omega\subset\mathbb Z\times\{1,\ldots,W\}^2.
 \tag{BTU3}
\]
The length and holes of Omega are arbitrary. For the intended
fixed-width buffered domains W is at most a fixed multiple of m.
Let F_I be the multiset of adjacent interior face sites x(u) of
the target cells. Edge and corner repetitions are kept: each cell
has 6n^2 face coordinates, exactly as in the original score.

## 3. A finite escape recursion pays the face row

Put
\[
 L_*=\max\{1,\lceil4\beta C_{\rm IR}W^2\rceil\},
 \qquad
 {\cal L}_{n,W}=1+\log(4+L_*/m).
 \tag{BTU4}
\]
For any i in Omega, cut the longitudinal slab
S_i={v in Omega: |v_1-i_1|<=L_*}. Its only edges to
Omega minus S_i cross its two longitudinal ends, with at most
W^2 edges at each end. BTU1 therefore gives
\[
 \beta\sum_{\substack{u\in S_i,\ v\in\Omega\setminus S_i\\u\sim v}}
                 G_{S_i,0}(i,u)
 \le\frac{2\beta C_{\rm IR}W^2}{1+L_*}\le\frac12.
 \tag{BTU5}
\]
This argument is finite and also covers a slab truncated by the
actual ends or holes of Omega.

For completeness, the local face sum in S_i obeys
\[
 \sum_{v\in F_I\cap S_i}G_{\mathbb Z^3}(i,v)
 \le300C_{\rm IR}b_\perp^2 n\,{\cal L}_{n,W}.
 \tag{BTU6}
\]
Indeed on each fixed transverse cell column the at most five
cells within two longitudinal cell spacings contribute at most
270 C_IR n. A square face of side n has row sum at most 9 C_IR n
by two-dimensional annuli. A cell k>=3 spacings away contributes
at most 12 C_IR n/k, and there are at most
ceil(L_*/m)+3 relevant spacings on each side. The harmonic sum
gives BTU6, and there are b_perp^2 columns. The same bounds apply
when i is outside the transverse target square, since clamping
its transverse coordinates can only decrease all distances.

Let M_F=max_(i in Omega) sum_(v in F_I) G_(Omega,0)(i,v).
Sum BTU2 over the face coordinates outside S_i, and use BTU6 on
the coordinates inside. As Omega is finite, M_F is finite, and
BTU5 gives M_F<=300 C_IR b_perp^2 n L_(n,W)+M_F/2. Consequently
\[
 \boxed{
 \sup_{i\in\Omega}\sum_{v\in F_I}G_{\Omega,0}(i,v)
 \le600C_{\rm IR}b_\perp^2n\,{\cal L}_{n,W}.
 }
 \tag{BTU7}
\]
No exponential mass rate in an infinite slab has been presumed.
The finite escape length L_* is order W^2, which is enough for
the required logarithmic face row. At W=O(n) and fixed b_perp,
the normalized face covariance operator is therefore O(log n).

## 4. The detail support pays a uniform covariance trace

Use exactly the original face detail basis and normalization:
\[
 Z_{x,jk}=n^{-1/2}q_{x,jk}\cdot B_x,\qquad
 B_{x,u}=\beta\sigma_{x(u)},\qquad
 Y_{x,jk}=\frac{2^{-sj}}{\sqrt{\tau_J}}Z_{x,jk},
 \quad
 \tau_J=C_\tau2^{-(2s-1)J},\quad s>\tfrac12.
 \tag{BTU8}
\]
Here 0<=J<N, each q_jk has norm one and is supported on a single
parent face patch of side ell=n2^(-j), and the number of details
at level j on all six faces is at most 18r_p4^j. Let Y be the
complete tail vector for x in I and j>=J.

A Schur bound on just that parent patch gives, at every real
field on Omega,
\[
 \operatorname{Var}_{\Omega,h}(Z_{x,jk})
 \le C_{\rm var}2^{-j},
 \qquad C_{\rm var}=9\beta^2C_{\rm IR}.
 \tag{BTU9}
\]
Only the patch support is used; the coefficients may have either
sign. Thus the normalized trace, including all details and cells,
satisfies
\[
 \operatorname{Tr}\operatorname{Cov}_{\Omega,h}(Y)
 \le T_0|I|,\qquad
 T_0=\frac{18r_p C_{\rm var}}
             {C_\tau(1-2^{1-2s})}.
 \tag{BTU10}
\]
The finite detail sum is bounded by its convergent geometric tail.
With the original BE18 value of C_tau this is
T_0=4 C_var/(5 beta). In particular, the trace has no extra log n
or 2^J loss.

For the operator bound, first use BTU7 on the normalized full face
vector B/sqrt(n). Its covariance matrix is positive semidefinite,
and its absolute row sums are bounded by
D_(n,W)=600 beta^2 C_IR b_perp^2 L_(n,W). Orthogonal detail
projection preserves this operator bound; the largest additional
squared tail multiplier is 2^(-2sJ)/tau_J. Hence
\[
 0\preceq\operatorname{Cov}_{\Omega,h}(Y)\preceq A_{n,J,W}I,
 \qquad
 A_{n,J,W}=\frac{600\beta^2C_{\rm IR}b_\perp^2}{C_\tau}
                   {\cal L}_{n,W}2^{-J}.
 \tag{BTU11}
\]
BTU10 and BTU11 hold uniformly after every real linear tilt of Y:
such a tilt is just another real site-field vector on Omega.
The argument takes absolute values before applying Schur, and
does not infer a Loewner comparison from entrywise DSS.

## 5. A Gaussian trace/operator lemma

The following finite-dimensional lemma is useful for precisely
this combination of estimates. Let X have finite log-MGF
f(t)=log E exp(t dot (X-E X)). Suppose, at every real t,
\[
 0\preceq D^2f(t)\preceq A I,\qquad
 \operatorname{Tr}D^2f(t)\le T.
 \tag{BTU12}
\]
Then, for 2lambda A<1,
\[
 \boxed{
 \log E e^{\lambda\|X-E X\|_2^2}
 \le-\frac{T}{A}\log(1-2\lambda A).
 }
 \tag{BTU13}
\]
The formula has its continuous interpretation when A=0. It is
not a signed comparison with a Gaussian covariance matrix.

Here is a proof. For a standard Gaussian g write
F(g)=f(sqrt(2lambda)g), so
0<=D^2F<=aI and trace D^2F<=t_0, where
a=2lambda A<1 and t_0=2lambda T. Convexity and F(0)=DF(0)=0
give F(g)<=g dot DF(g). Also
|DF(g)|^2<=a g dot DF(g): integrate D^2F along the segment
from zero and use Cauchy--Schwarz and (D^2F)^2<=aD^2F.
Under the Gaussian law tilted by exp(qF), 0<=q<=1, integration
by parts gives
\[
 E_q[g\cdot DF]=E_q\Delta F+qE_q|DF|^2,\qquad
 E_q|DF|^2\le\frac{a t_0}{1-qa}.
 \tag{BTU14}
\]
All integrals are finite because F(g)<=a|g|^2/2. Therefore,
for psi(q)=log E exp(qF),
psi'(q)=E_qF<=t_0/(1-qa). Integrating from zero to one and using
the Gaussian identity
E exp(lambda|X-E X|^2)=E_g exp(f(sqrt(2lambda)g))
proves BTU13.

For a vector with mean m, the elementary square inequality gives
the useful consequence
\[
 \log E e^{\lambda\|X\|_2^2}
 \le-\frac{T}{A}\log(1-4\lambda A)+2\lambda\|m\|_2^2.
 \tag{BTU15}
\]
If 4lambda A<=1/2, its right side is at most
8lambda T+2lambda|m|^2.

## 6. The old score and the exact boundary mean term

Let gamma_Omega^xi be the ordinary zero-interior-source law with
raw boundary xi. The original score is
Vtilde_x(S)=E[sum_(j>=J,k)Y_(x,jk)^2 | S], with its original
cell conditional law. Because Q_x and Gamma_x lie inside Omega,
conditioning gamma_Omega^xi on the ordinary separator spins gives
exactly that same interior law on Q_x. Conditional Jensen yields
\[
 \gamma_\Omega^\xi
       e^{\lambda\sum_{x\in I}\widetilde V_x(S)}
 \le\gamma_\Omega^\xi e^{\lambda\|Y\|_2^2}.
 \tag{BTU16}
\]
No flag or score is recomputed under a source.

Define the full tube mean profile by
\[
 {\cal M}_{\Omega,I}(\xi)=
 \frac1{\tau_J}\sum_{x\in I,j\ge J,k}2^{-2sj}
                    \bigl(\gamma_\Omega^\xi Z_{x,jk}\bigr)^2.
 \tag{BTU17}
\]
These are means in one common original tube law, not separately
averaged conditional cell laws. Applying BTU10--BTU16 proves
\[
 \boxed{
 \gamma_\Omega^\xi
       e^{\lambda\sum_{x\in I}\widetilde V_x(S)}
 \le
 \exp\{8\lambda T_0|I|+2\lambda{\cal M}_{\Omega,I}(\xi)\},
 \qquad 4\lambda A_{n,J,W}\le\tfrac12.
 }
 \tag{BTU18}
\]
The centered cost is independent of the tube length and of xi.
For a free raw tube, meaning that its external bonds are omitted,
spin-flip symmetry makes every mean zero. BTU18 then proves a
constant-per-cell score exponential bound. A mixture of opposite
raw boundaries does not justify setting the term to zero: the
mean is squared before the exterior is averaged.

For arbitrary xi, a bound M_(Omega,I)(xi)<=m_n|I| yields the same
moment with exponent (8lambda T0+2lambda m_n)|I|. A constant m_n
would prove the literal form of BTR21. For the original threshold
K_n of order log n, the weaker condition m_n=o(K_n) already gives
a useful path exponent.

One sufficient but currently unpaid majorant illustrates the
remaining issue. If all target face sites are at distance at
least ell from the raw boundary, ferromagnetic comparison with
a plus-boundary box gives
\[
 {\cal M}_{\Omega,I}(\xi)
 \le\frac{6\beta^2}{C_\tau}\,
           n2^{-J}\theta(\ell)^2|I|,
 \qquad
 \theta(\ell)=\langle\sigma_0\rangle^+_{[-\ell,\ell]^3,\beta_c},
 \tag{BTU19}
\]
with an inessential one-site adjustment of ell if necessary.
This uses the whole mean-vector norm and discards its detail
cancellation. Even a polynomial upper bound on this three-dimensional
one-arm probability is identified as open in the primary source
cited below. We therefore do not substitute a power law for theta.
The high-detail profile in BTU17 could be much smaller than BTU19,
since spatially constant mean modes do not enter it.

## 7. An integrated boundary criterion for the actual changed law

Now take Omega=C_(N_R(I)), with fixed R large enough to contain
the posterior patches and their ordinary-pair comparison buffers.
It fits the preceding cylinder when I has the stated bounded
transverse width. Let an actual ambient law have local energies
|F_x|<=U b_x of range R0 and a real site field |h_i|<=h_*.
Its conditional law inside Omega retains all original bonds.
Let Pi be its actual raw exterior marginal; its total far
reweighting volume is unrestricted.

All factors disjoint from Omega cancel. The remaining signed
energy and source oscillation per target cell are bounded by
\[
 A_{\rm near}=
 2U[2(R+R_0)+1]^3+2h_*m^3(2R+1)^3.
 \tag{BTU20}
\]
For a one-flow-color family I, the ordinary-pair posterior
calibration BTR22 applies to the fixed original c flags. Combining
it with BTU18 and the actual conditional energy comparison gives
\[
 \boxed{
 \Pr_{\rm actual}(c_I=1)
 \le e^{-{\cal R}_n|I|}
       \int e^{2\lambda{\cal M}_{\Omega,I}(\xi)}\,\Pi(d\xi),
 }
 \tag{BTU21}
\]
where
\[
 {\cal R}_n=
 \lambda K+\log\delta-(\epsilon+\eta)-8\lambda T_0-A_{\rm near}.
 \tag{BTU22}
\]
The corresponding b-event bound omits log(delta)-(epsilon+eta).
Every numerator and denominator is from the actual conditional
law. The calibration is applied to the ordinary zero-source tube
before inserting its changed local energies, not to a nonlinear
posterior.

Thus a uniform profile budget
log int exp(2lambda M) dPi<=B_n|I| pays actual retained paths when
R_n-B_n is positive. In the balanced chart,
log(delta)=-K/1024+(log 2)/256, so any fixed
lambda>1/1024 leaves a positive multiple of K if B_n=o(K)
and the near cost is O(1). To extend a resulting bound from one
flow color to arbitrary sets, choose a largest of the 64 colors.
If the profile budget holds uniformly for those sets in the
bounded-width tube, its per-cell exponent divided by 64 pays the
usual rooted connected-set count once it exceeds log 676.

The profile budget has a useful paid reference and transfer
formula. Let Pi_0 be the actual raw exterior law under the
original critical state mu. Its DLR identity identifies
gamma_Omega^xi Y with E_mu[Y | Omega exterior]. For one flow
color, conditional Jensen and the original Gaussian-flow bound
give
\[
 \int e^{t{\cal M}_{\Omega,I}}\,d\Pi_0
 \le E_\mu e^{t\|Y\|^2}
 \le(1-2t)^{-|I|/2},\qquad 0\le t<\tfrac12.
 \tag{BTU23}
\]
This is integrated over the true original exterior; it is not
a worst-boundary estimate.

Let Pi^M and Pi_0^M be the two pushforwards by the scalar profile
M_(Omega,I), and write
\[
 {\cal D}_{2,I}
 =\log\int\left(\frac{d\Pi^M}{d\Pi_0^M}\right)^2d\Pi_0^M.
 \tag{BTU24}
\]
For 0<lambda<1/8, Cauchy--Schwarz and BTU23 imply
\[
 \boxed{
 \log\int e^{2\lambda{\cal M}_{\Omega,I}}d\Pi
 \le\tfrac12{\cal D}_{2,I}
                  -\tfrac14|I|\log(1-8\lambda).
 }
 \tag{BTU25}
\]
An infinite value is allowed and makes the criterion vacuous.
Only the distribution of the mean-profile output is compared,
not the complete raw exterior. In particular a bound
D_(2,I)=o(K|I|), uniformly over the required tube families,
would suffice in BTU21. No such bound for arbitrary far nonlinear
reweighting is asserted here. The actual exterior marginal must
not be replaced by Pi_0 when using BTU21.

## 8. Compatibility with the original source chart

At fixed coarse tube width, L_(n,W)=O(log n). One may choose the
original common resolution with
\[
 2^{J_n}\asymp D(\log n)^a,\qquad
 a\ge1,\qquad a(2s-1)>1,\qquad K_n=\kappa\log n+O(1).
 \tag{BTU26}
\]
If a=1, take D large enough to satisfy the operator condition
in BTU18; if a>1, it holds eventually. This does not require a
threshold of order n^2 or an identically good chart:
K_n/(n2^(-J_n)) tends to zero. The high-detail source error obeys
\[
 R\sqrt{K_n\tau_{J_n}}
 =O\!\left((\log n)^{[1-a(2s-1)]/2}\right)\longrightarrow0.
 \tag{BTU27}
\]
The low dimension remains polylogarithmic, of order
(log n)^(2a), so BRQ's existing finite-code information argument
retains its regime. For s>1, a=1 is available. For any s>1/2,
one can choose a larger fixed exponent.

These are parameter choices for a common original zero-source
chart, made before changing any law. For a chart already fixed
at a different J, BTU18 is asserted only when its displayed
operator condition holds; the flags cannot be relabeled after
the tilt to manufacture that condition.

For the physical source h_*=O(a_lat^(3-Delta_phi)) and
n comparable to a_lat^(-zeta), the second term of BTU20 tends
to zero when 3-Delta_phi-3zeta>0, in particular in the BDA
window. Thus a paid mean-profile budget, rather than this
source term, is the remaining obstacle to the retained-path
criterion on that schedule.

## 9. What remains open

BTU18 completely pays the centered contribution on the stated
tubes. It also proves the free-boundary raw-score moment and
separates the exact mean term for arbitrary raw boundaries.
BTU25 reduces an integrated changed-boundary requirement to
a profile-specific Renyi budget whose original-law value is paid.

Neither the required worst-boundary mean estimate nor the
profile budget for arbitrary far positive reweighting has been
established. Generic boundary uniqueness without a quantitative
rate does not supply them. The result also does not cover tubes
of unbounded transverse coarse width, arbitrary bent animals,
or full-law uniqueness of the changed critical model.

## Source and derivation record

* [retained-interaction-response.md](retained-interaction-response.md),
  RI6--RI8: the inherited full-space infrared envelope and
  arbitrary-real-field finite-graph DSS comparison.
* [balaban-exceptional-response.md](balaban-exceptional-response.md),
  BE5--BE10 and BE17--BE22: original flow normalization, localized
  detail supports, conditional score and colored Gaussian moments.
* [balaban-thin-region.md](balaban-thin-region.md), BTR21--BTR23:
  the tube question and the ordinary posterior calibration.
* [balaban-response-code.md](balaban-response-code.md):
  the existing common-resolution source and information budgets.
* D. van Engelenburg, C. Garban, R. Panis and F. Severo,
  [One-arm exponents of the high-dimensional Ising model,
  arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2),
  Proposition 2.13, equation (2.23), supplies the finite
  Simon--Lieb form used in BTU2; equation (2.25) records the
  full-space infrared envelope. The paragraph after Theorem
  1.12 identifies polynomial three-dimensional one-arm upper
  bounds as open. No high-dimensional estimate is imported
  into the present three-dimensional argument.

The finite longitudinal escape/face-row calculation, localized
uniform trace, Gaussian trace/operator lemma, mean-profile
reduction and actual-law profile transfer are derived here.
The original flags and their source provenance are unchanged.
