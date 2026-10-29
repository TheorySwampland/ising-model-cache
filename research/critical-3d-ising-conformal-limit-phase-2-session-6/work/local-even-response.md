# Local even interactions: FK reconstruction and a pressure-scale tangent bound

Date: 2026-10-28, America/Los_Angeles. Direction 6 continuation from
main 019237b81ace44cb09e2da689831736680094289. The complete unit
ENTRY.md was reread. Other units were consulted read-only.
These are exploratory derivations, without an independent review or
a claim of literature priority.

## 1. Outcome and the important quantifier

**Fourth-batch continuation.** The finite comparison for sufficiently
small exponentially local even actions is now proved in
[weak-even-fk-comparison.md](weak-even-fk-comparison.md). It constructs
a positive bond density and ordered pair envelopes, rather than assuming
GHS along a multispin interpolation. The tangent proof and its constants
below retain their original scope.

This note gives an actual-model response estimate for every fixed local
spin-flip-even observable. The observable may contain arbitrary signed
multispin terms; the reference measure is the original ferromagnetic
pair Ising measure.

For a local even observable F, there is an explicit finite constant
C_beta(F), defined by finite paths in the original positive-coupling
graph, such that

\[
 \boxed{
 |\langle F\rangle_{\mathbf h}-\langle F\rangle_0|
 \le C_\beta(F)\,M_\beta(\|\mathbf h\|_\infty)^2,
 \qquad \mathbf h\ge0.
 }
 \tag{LE1}
\]

The state at zero field is the free symmetric state. The source may
be nonuniform and finite, summable, or a homogeneous positive field,
with the limiting conventions below. A stronger local version retains
the magnetization product at each edge of the chosen paths.

The consequence for the pressure-normalized fields is particularly
useful. Let

\[
 b(a)=P^{-1}(a^3),\qquad
 \Psi_a(f)=b(a)\sum_x f(ax)\sigma_x,\qquad
 \ell_P(h)^2=P(h)/h^2.
 \tag{LE2}
\]

For an extensive local-even score
U_a=sum_x u_{a,x} F(tau_x sigma), with
sum_x |u_{a,x}|<=C a^(-3), every fixed complex Schwartz-source ball
satisfies

\[
 \boxed{
 \left|\operatorname{Cov}_{\mu}
       \left(U_a,\exp\left\{\sum_j z_j\Psi_a(f_j)\right\}\right)\right|
 \le C_{F,f,T}\,\ell_P(b(a))^2,\qquad |z_j|\le T.
 }
 \tag{LE3}
\]

All fixed mixed-moment response coefficients obey the same scale,
by Cauchy's formula. Real generating-functional logarithms do too.
The source can have either sign; this extension uses GKS coefficient
domination and does not apply an FK monotonicity argument to signed
fields.

This pays a **first derivative at the actual pair reference**. It
does not assert the same estimate throughout an interpolation through
arbitrary multispin Gibbs measures. That distinction is essential
for using the bound on the complete hardening action.

## 2. An exact local inverse to the spin-to-bond channel

Work first on a finite graph with free boundary, positive couplings
J_e on the edges used below, and arbitrary nonnegative fields h_x.
Couplings absorb inverse temperature in this section. Put

\[
 p_e=1-e^{-2J_e},\qquad
 L_e(\omega)=\frac{2\omega_e}{p_e}-1,\qquad
 c_e=\frac2{p_e}-1\ge1.
 \tag{LE4}
\]

In the Edwards--Sokal joint law, ordinary edges are independent
conditional on the spins, with

\[
 \mathbb P(\omega_e=1\mid\sigma)
       =p_e\,\mathbf1_{\{\sigma_{e^-}=\sigma_{e^+}\}}.
 \tag{LE5}
\]

This conditional law is unchanged by the external fields. Consequently

\[
 \mathbb E[L_e(\omega)\mid\sigma]
    =2\mathbf1_{\{\sigma_{e^-}=\sigma_{e^+}\}}-1
    =\sigma_{e^-}\sigma_{e^+}.
\]

If E_A is any finite edge set whose odd-degree vertex set is the even
spin set A, independence in (LE5) gives

\[
 \boxed{
 \mathbb E\left[\prod_{e\in E_A}L_e(\omega)\,\middle|\,\sigma\right]
          =\prod_{x\in A}\sigma_x=\sigma_A.
 }
 \tag{LE6}
\]

Such an E_A can be obtained by pairing the vertices in A, joining
them by paths in the positive-coupling graph, and keeping the edges
used an odd number of times. Alternatively, fix a spanning tree of
a connected set containing A; the tree has a unique edge subset
with this boundary. No random-cluster connection outside that
finite edge set appears in the observable in (LE6).

Equation (LE6) is useful precisely because the usual conditional
cluster-color expression for sigma_A depends on complete clusters,
which may extend far away. The local inverse channel has bounded,
signed coefficients instead.

## 3. Source monotonicity turns pair control into composite control

Adding one ghost vertex represents a nonnegative field by extra
ferromagnetic pair edges with probabilities 1-exp(-2h_x).
The ordinary-edge law at field h is the marginal of this q=2
random-cluster law. Random-cluster monotonicity in edge probabilities
therefore gives a monotone coupling

\[
 \omega^0\le\omega^{\mathbf h}.
 \tag{LE7}
\]

This only uses nonnegative fields. Conditional on the spins, (LE5)
also gives the exact ordinary-edge mean identity

\[
 \mathbb E_{\mathbf h}\omega_e-\mathbb E_0\omega_e
  =\frac{p_e}{2}
    \left(\langle\sigma_{e^-}\sigma_{e^+}\rangle_{\mathbf h}
                 -\langle\sigma_{e^-}\sigma_{e^+}\rangle_0\right).
 \tag{LE8}
\]

For completeness, GKS and GHS give the following inhomogeneous
pair increment. Let m_x(t)=<sigma_x>_(t h), 0<=t<=1.
Differentiating in finite volume,

\[
 \frac d{dt}\langle\sigma_u\sigma_v\rangle_{t\mathbf h}
 =
 \sum_x h_x\,\kappa_{t\mathbf h}(\sigma_u,\sigma_v,\sigma_x)
 +\frac d{dt}[m_u(t)m_v(t)]
 \le\frac d{dt}[m_u(t)m_v(t)].
\]

At zero field both magnetizations vanish. GKS supplies the
nonnegative lower increment. Hence

\[
 \boxed{
 0\le
 \langle\sigma_u\sigma_v\rangle_{\mathbf h}
       -\langle\sigma_u\sigma_v\rangle_0
 \le m_u(\mathbf h)m_v(\mathbf h).
 }
 \tag{LE9}
\]

The function in (LE6) has coordinate oscillation at most

\[
 \operatorname{osc}_e\left(\prod_{f\in E_A}L_f\right)
 \le\frac2{p_e}\prod_{\substack{f\in E_A\\f\ne e}}c_f.
 \tag{LE10}
\]

Telescope it along the monotone coupled edge configurations. Each
edge disagreement has probability exactly the mean difference in
(LE8). The factors p_e cancel, giving the local comparison

\[
 \boxed{
 0\le\langle\sigma_A\rangle_{\mathbf h}
               -\langle\sigma_A\rangle_0
 \le
 \sum_{e\in E_A}
 \left(\prod_{\substack{f\in E_A\\f\ne e}}c_f\right)
 m_{e^-}(\mathbf h)m_{e^+}(\mathbf h).
 }
 \tag{LE11}
\]

The lower bound is GKS. The argument for the upper bound did not
require the signed polynomial in (LE6) to be increasing.

For the homogeneous nearest-neighbor model at fixed beta>0, put
p_beta=1-exp(-2beta), c_beta=2/p_beta-1. Then

\[
 0\le\langle\sigma_A\rangle_h-\langle\sigma_A\rangle_0
 \le |E_A|\,c_\beta^{|E_A|-1} M_\beta(h)^2.
 \tag{LE12}
\]

For a nearest-neighbor pair, E_A has one edge, recovering (LE9)
with constant one. For four distinct neighbors of a common center,
the four incident edges have the required odd boundary, so the
constant 4c_beta^3 is admissible. These constants are finite at the
specified beta_c and do not involve a critical exponent.

## 4. Arbitrary even local observables and local laws

Let F depend on spins in a finite set S and satisfy F(-sigma)=F(sigma).
Its Walsh expansion is

\[
 F(\sigma)=\sum_{\substack{A\subseteq S\\|A|\ {\rm even}}}
                  \widehat F_A\sigma_A.
 \tag{LE13}
\]

Choose E_A separately for each nonempty even A. For homogeneous
nearest-neighbor couplings define

\[
 C_\beta(F)=
 \sum_{\substack{\varnothing\ne A\subseteq S\\|A|\ {\rm even}}}
 |\widehat F_A|\,|E_A|c_\beta^{|E_A|-1}.
 \tag{LE14}
\]

The constant term contributes nothing. Applying (LE11) term by term
proves (LE1), since finite-source magnetizations are bounded by
the homogeneous M_beta(||h||_infinity), through FKG comparison.
The local edge-product version is available before this last step.

If S is connected and k=|S|>=2, use a fixed spanning tree inside S.
Every E_A then has at most k-1 edges, and
|Fhat_A|<=||F||_infinity. One explicit, intentionally coarse bound is

\[
 C_\beta(F)\le
 2^{k-1}(k-1)c_\beta^{k-2}\|F\|_\infty.
 \tag{LE15}
\]

For k=1 the even observable is constant. If S is not connected,
one may enlarge it to a finite connected set. The cost is attached
to the chosen connecting geometry; no uniform bound independent
of support size is being asserted.

Let q_S(sigma_S) identify a spin pattern with its global sign
reverse. The law of q_S contains precisely the spin-flip-even
information in that local marginal. Applying (LE1) to the indicator
of an arbitrary quotient event gives

\[
 \|\mathcal L_{\mathbf h}(q_S)
          -\mathcal L_0(q_S)\|_{\rm TV}
 \le C_{\beta,S} M_\beta(\|\mathbf h\|_\infty)^2.
 \tag{LE16}
\]

This is a local even-law estimate. The full spin marginal generally
has an order-M odd response, which (LE16) does not remove.

All the finite-volume inequalities pass to the critical infinite
free state: use increasing free boxes, with the fixed finite
paths contained in the boxes. Finite-support sources are bounded
tilts; summable sources follow by truncation; homogeneous h>0
uses the unique positive-field state. Critical continuity supplies
the specified zero-field state. The constants do not depend on
the containing volume.

## 5. Signed and complex sources at the original reference

For real functions w_j of finite or summable support, let

\[
 X_z=\sum_jz_j\sum_xw_j(x)\sigma_x,\qquad
 W_x=\sum_j|z_j|\,|w_j(x)|\ge0,\qquad
 Z(W)=\mathbb E_\mu e^{\sum_xW_x\sigma_x}.
 \tag{LE17}
\]

At the zero-field ferromagnetic pair reference, GKS says
Cov(sigma_A,sigma_B)>=0 for all spin sets A,B. Expanding the
exponential in its absolutely convergent power series and taking
absolute values of its coefficients therefore gives

\[
 \left|\operatorname{Cov}_\mu(\sigma_A,e^{X_z})\right|
 \le\operatorname{Cov}_\mu
          (\sigma_A,e^{\sum_xW_x\sigma_x}).
 \tag{LE18}
\]

Repeated spin factors merely reduce to another spin set; their
GKS covariance remains nonnegative. The same argument extends
from finite to summable weights by dominated convergence.
Combining (LE18), (LE1), and the Walsh expansion yields

\[
 \boxed{
 |\operatorname{Cov}_\mu(F,e^{X_z})|
 \le Z(W) C_{\beta_c}(F)
                 M(\|W\|_\infty)^2.
 }
 \tag{LE19}
\]

This is not a stochastic comparison for the complex or signed-field
law. It is an absolute coefficient estimate at the genuine
zero-field pair reference.

Now take w_j(x)=b(a)f_j(ax), with fixed real Schwartz functions.
Choose one nonnegative Schwartz envelope g>=sum_j|f_j|.
For |z_j|<=T, the existing original-model source inequality and
pressure ratio bounds give

\[
 \log Z(W)
 \le\sum_xP(Tb(a)g(ax))
 \le C_g(T+T^2),
 \tag{LE20}
\]

uniformly on 0<a<=1. Also, monotonicity and GHS concavity of M,
with M(0)=0, give

\[
 M(\lambda b)\le\max\{1,\lambda\}M(b),\qquad
 M(b)\le\frac{2P(b)}b=\frac{2a^3}b.
 \tag{LE21}
\]

Thus for any finite coefficient family u_a,

\[
 \boxed{
 |\operatorname{Cov}_\mu(U_a,e^{X_z})|
 \le4e^{C_g(T+T^2)}
       \max\{1,T\|g\|_\infty\}^2 C_{\beta_c}(F)
       \left(\sum_x|u_{a,x}|\right)\frac{a^6}{b(a)^2}.
 }
 \tag{LE22}
\]

For sum|u_a|=O(a^-3), this is (LE3), since
a^3/b(a)^2=ell_P(b(a))^2.
The same bound applies to finite sums of different translated
local observables, with their constants and coefficient norms added.

For real z, E exp(X_z)>=1 by spin-flip symmetry. The exact
first perturbation derivative

\[
 \left.\frac d{d\lambda}\log
       \mathbb E_{\mu_{\lambda U_a}}e^{X_z}
       \right|_{\lambda=0}
   =\frac{\operatorname{Cov}_\mu(U_a,e^{X_z})}
          {\mathbb E_\mu e^{X_z}},
 \qquad
 d\mu_{\lambda U_a}=
       \frac{e^{\lambda U_a}\,d\mu}{\mathbb E_\mu e^{\lambda U_a}},
 \tag{LE23}
\]

therefore obeys the same bound. For each fixed multi-index alpha,
Cauchy's formula applied to the entire numerator in (LE22) gives

\[
 \left|\operatorname{Cov}_\mu
       \left(U_a,\prod_j\Psi_a(f_j)^{\alpha_j}\right)\right|
 \le C_{\alpha,F,f}\,\ell_P(b(a))^2.
 \tag{LE24}
\]

No division by a complex partition function is used for this step.

## 6. A volume-independent inverse-pressure tangent

In a large periodic box, perturb the dimensionless Hamiltonian by
lambda times the sum of translates of one fixed even local F.
Let P_(N,lambda)(h) be the magnetic pressure increment, subtracting
the same perturbed pressure at h=0. Differentiation at lambda=0
is exact:

\[
 \left.\partial_\lambda P_{N,\lambda}(h)\right|_0
  =\langle F\rangle_{N,h}-\langle F\rangle_{N,0}.
 \tag{LE25}
\]

For boxes larger than the connecting paths, (LE1) and GHS yield

\[
 \left|\left.\partial_\lambda P_{N,\lambda}(h)\right|_0\right|
       \le C_\beta(F) M_N(h)^2
       \le4 C_\beta(F)\frac{P_N(h)^2}{h^2},
\]
\[
 \boxed{
 \left|\left.\partial_\lambda
             \frac{h^2}{P_{N,\lambda}(h)}\right|_0\right|
       \le4C_\beta(F).
 }
 \tag{LE26}
\]

The finite-volume response tangents have thermodynamic limits at
the critical pair reference and at h>0, by convergence of the fixed
local expectations. Thus (LE26) also bounds that thermodynamic
tangent. One may identify it with the pressure derivative using
the usual pressure differentiability at a unique Gibbs state;
no such identification is needed to take the displayed finite-volume
derivatives and then their limits.

This has the same inverse-pressure normalization as TP1 and the
pair-interaction continuation. Its extension is to all fixed even
local tangent directions, with an explicit support-dependent norm.
It is not an integrated inverse-pressure inequality along a
multispin path.

## 7. Exponentially local scores and the hardening remainder

For an interaction written as functions Phi_S on finite connected
sets S, define the sufficient norm

\[
 \|\Phi\|_{\rm even,\beta}
 =\sup_x\sum_{S\ni x}
       2^{|S|}|S|c_\beta^{|S|}\|\Phi_S\|_\infty.
 \tag{LE27}
\]

Only even Phi_S are used here. Constants and unnecessary factors
have been retained in this norm to simplify the statement.
Equations (LE15) and (LE22) imply that, for
U_Lambda=sum_(S subset Lambda) Phi_S,

\[
 |\operatorname{Cov}_\mu(U_\Lambda,e^{X_z})|
 \le C_{g,T}\|\Phi\|_{\rm even,\beta_c}
                  |\Lambda|\,a^6/b(a)^2.
 \tag{LE28}
\]

The summation is justified absolutely by (LE27). If

\[
 \sup_x\sum_{S\ni x}e^{\kappa|S|}\|\Phi_S\|_\infty
       \le\epsilon,\qquad
 \kappa>\log(2c_{\beta_c}),
 \tag{LE29}
\]

then the polynomial factor |S| is absorbed by the strict
exponential margin, and the norm in (LE27) is O(epsilon).

Session 7's [local effective action][action], LE4, supplies exactly
an arbitrarily fixed positive exponential weight for sufficiently
large hardening parameter g, with zero-source remainder norm
O(g^-2), uniformly in finite graph and volume. Its supports can
be chosen connected. At zero source the total action is spin-flip
even, so termwise symmetrization gives even remainder functions
with the same bounds and the same total action.

Choosing kappa as in (LE29) therefore gives, at the original
critical pair reference and for |Lambda_a|=O(a^-3),

\[
 \boxed{
 |\operatorname{Cov}_\mu
       (U^{\rm rem}_{g,\Lambda_a},e^{X_z})|
 \le C_{f,T}g^{-2}\ell_P(b(a))^2.
 }
 \tag{LE30}
\]

The corresponding fixed mixed-moment and real log-generating-functional
tangents obey the same estimate. This is a spatial, all-source-order
first-response statement for the actual complete zero-source
remainder, not just for its first few Walsh monomials.

There are two separate limitations. The nonzero-source remainder
in the effective action also changes with the source; its odd
and other source-dependent insertions are not identified with
the fixed zero-source score in (LE30). Further, integrating the
score from the pair reference to the full effective law changes
the reference measure. The FK reconstruction and GHS comparison
used above have not been proved uniformly along that multispin
path. The pressure-value hardening comparison in the
[pair-interaction note](pair-interaction-pressure.md) uses a
different argument and is compatible with this limitation.

## 8. What is still needed for scaling rigidity

The estimate identifies a physical class of even local density
scores and controls their source-response norm at the actual
critical pair point. In particular, a coefficient lambda_a with
lambda_a ell_P(b(a))^2->0 has vanishing first response on each
fixed source ball. A summability condition on these first
responses alone does not bound the nonlinear interpolation
remainder or establish attraction of a rescaled critical orbit.

The constants increase with the connecting geometry. Exponential
locality can pay this increase as in Section 7; a support-free
bound for arbitrary even observables is not claimed. The local
even-law estimate does not screen an order-one plus boundary,
identify the thermal primary, select a pressure exponent, or
fix a pure-power amplitude.

The next useful estimate is a version of (LE22) uniform on the
specific full critical interpolation supplied by the soft model,
including its source derivatives, or a direct summable comparison
of successive actual normalized source laws. The present theorem
provides the initial tangent with its complete local score kept.

## 9. Sources and derivation status

* R. G. Edwards and A. D. Sokal,
  [Phys. Rev. D 38, 2009 (1988)](https://doi.org/10.1103/PhysRevD.38.2009):
  the spin/bond joint
  representation. The conditional channel actually used is
  written explicitly in (LE5), and its inverse is derived in (LE6).
* F. Camia, J. Jiang and C. M. Newman,
  [FK--Ising coupling applied to near-critical planar models](https://arxiv.org/html/1709.00582v2),
  general finite-graph appendix:
  nonnegative inhomogeneous fields, ordinary bonds and ghost
  representation. No planar critical exponent is used.
* The classical GKS, GHS and q=2 random-cluster monotonicity
  properties, with the finite-volume source conventions above.
  The inhomogeneous pair calculation needed here is reproduced
  before (LE9). These inputs also underlie the previous
  [FK entropy note](fk-magnetic-elasticity.md) and
  [thermal window](thermal-pressure-window.md).
* [Session-2 source growth][growth]: the original-state arbitrary
  source comparison and its Schwartz extension used in (LE20).
* [Session-7 local effective action][action], read at the starting
  snapshot: LE4's function norm, connected supports, and uniform
  O(g^-2) remainder. No coefficientwise norm is substituted without
  the explicit conversion (LE15), (LE27)--(LE29).

The finite-forest reconstruction, local composite response bounds,
signed/complex-source extension and their interaction-score
consequences are derived here. They are not represented as a
new published correlation inequality.

[growth]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md
[action]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/local-effective-action.md
