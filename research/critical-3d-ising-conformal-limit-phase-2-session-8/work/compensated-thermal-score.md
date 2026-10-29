# A finite nonlinear hardening neighborhood under exact parity elimination

Date: 2026-10-28 (America/Los_Angeles). Source snapshot:
b83eb6c751a756325e393432cc83e0efe33dc5e1.
The complete unit ENTRY.md and root guide were read. This is an
exploratory derivation, not an independent review, formal verification,
or claim of literature novelty. The full conformal-limit target remains
open.

## 1. Main result and the gap it removes

The preceding [physical-score note][PS] controls a tangent at the
original pair law. Its finite multispin interpolation was deliberately
left unpaid. The complete local-action estimate of session 7 now gives
a direct way to pay that interpolation after one checkerboard
elimination.

Condition on one parity of the original cubic lattice. Every original
nearest-neighbor interaction becomes a one-site field on the other
parity. Thus a sufficiently small complete local perturbation has a
small hidden influence matrix, even though the unconditioned model is
critical. The original temperature, retained record, and arbitrary
additional real linear sources do not contribute to that matrix.

For the **exact** hardening sign law, including its entire multispin
remainder, this gives uniform all-record hidden uniqueness and mixing
for all sufficiently large g. Along the full interpolation from the
Ising action to that sign action, let K_0 and K_g denote the hidden
kernels and put

\[
 d_{g,x}(\eta)=K_{g,\eta}\sigma_x-K_{0,\eta}\sigma_x,\qquad
 \epsilon_g=|\beta_g-\beta_0|+g^{-1}.
 \tag{CT1}
\]

There are constants C and alpha>0, independent of the volume, retained
record, and all large g, such that

\[
 \boxed{
 \|d_{g,x}\|_\infty\le C\epsilon_g,\qquad
 \operatorname{osc}_y d_{g,x}\le
 C\epsilon_g e^{-\alpha|x-y|_1}.
 }
 \tag{CT2}
\]

At zero field these functions are odd. They are actual nonlinear
conditional-mean changes, not the first coefficient of an unproved
expansion in g^{-1}.

For an arbitrary real linear **sign** source h, let
\(\Gamma_{j,h}=\log K_{j,\eta}(e^{h\cdot\sigma})\), including the
unchanged retained-source contribution. The finite nonlinear source
comparison is

\[
 \boxed{
 \left|\Gamma_{g,h}-\Gamma_{0,h}
             -\sum_{x\in I}h_xd_{g,x}(\eta)\right|
 \le C\epsilon_g\|h_I\|_2^2
 }
 \tag{CT3}
\]

for every record. This includes all generated interactions and all
real source orders. It has no ambient-volume factor.

The true retained laws still differ. CT3 isolates that difference and
an explicit odd quasilocal observable; it does not remove either one.
It supplies no thermal calibration, strict contraction, or critical
manifold. A physical soft-spin source also requires the separate
radial/own-sign matching supplied by session 7.

## 2. A complete perturbation class on the original graph

First work in a finite free cubic box V. Partition it into the hidden
parity I and retained parity R. Every nearest-neighbor edge joins I
to R. Let

\[
 T(\sigma)=\sum_{\{x,y\}\in E(V)}\sigma_x\sigma_y.
\]

For connected original-graph supports S, define the interaction norm

\[
 \|\Phi\|_\kappa
 :=\sup_{x\in V}\sum_{S\ni x}e^{\kappa|S|}
                         \|\Phi_S\|_\infty .
 \tag{CT4}
\]

The functions \(\Phi_S\) may have either sign and arbitrary multispin
dependence. No Walsh coefficient bound is required. Support labels
may include sites on which the function is constant; using a connected
enlargement is allowed and its cardinality is paid in CT4.

Consider the exact finite path of positive log weights

\[
 H_t=\beta_t T+t\sum_S\Phi_S,\qquad
 \beta_t=\beta_0+t(\beta_1-\beta_0),\quad 0\le t\le1,
 \tag{CT5}
\]

with \(0\le\beta_0,\beta_1\le B\), and set

\[
 M=\|\Phi\|_\kappa,\qquad
 \epsilon=|\beta_1-\beta_0|+M.
 \tag{CT6}
\]

At a retained record eta, the \(\beta_t T\) term is exactly the
hidden one-site field
\(\beta_t\sum_{y\sim x,y\in R}\eta_y\).
Terms of \(\Phi\) involving at most one hidden site can also be
absorbed into constants and one-site fields. Extra real fields
independent of the retained record may be arbitrary.

The all-record results below hold whenever \(M\le m_\kappa\), for
an explicit sufficiently small positive constant depending on kappa
only. Neither the full model nor its retained marginal is assumed to
satisfy a high-temperature condition.

## 3. The influence matrix and its weighted resolvent

For distinct hidden sites i,j, define the symmetric nonnegative matrix

\[
 C_{ij}=\sum_{S\ni i,j}\|\Phi_S\|_\infty,\qquad C_{ii}=0.
 \tag{CT7}
\]

It dominates the single-site total-variation influence at every t,
record, and real source background. To see this, half the hidden
single-site log odds receives from a term S the contribution
\(\{\Phi_S(+,\cdot)-\Phi_S(-,\cdot)\}/2\). Flipping j changes this
by at most \(2\|\Phi_S\|_\infty\). The probability
\((1+\tanh u)/2\) is \(1/2\)-Lipschitz in u, giving CT7. Strong
one-site fields therefore cause no loss.

Fix \(\alpha=\kappa/8\). Connectedness gives
\(\operatorname{diam}_1S\le |S|-1\), so

\[
 \begin{aligned}
 q_\alpha
 &:=\sup_i\sum_j e^{\alpha|i-j|_1}C_{ij}\\
 &\le K_{\kappa,\alpha}M,\qquad
 K_{\kappa,\alpha}
 :=\sup_{n\ge2}(n-1)e^{\alpha(n-1)-\kappa n}<\infty .
 \end{aligned}
 \tag{CT8}
\]

Choose \(m_\kappa\) so that \(K_{\kappa,\alpha}m_\kappa\le1/2\).
The exponentially weighted row norm is submultiplicative by the
triangle inequality for distance. Thus

\[
 D=(I-C)^{-1}=\sum_{n\ge0}C^n,\qquad
 \|D\|_\alpha\le2,\qquad
 \|D-I\|_\alpha\le2q_\alpha\le C_\kappa M.
 \tag{CT9}
\]

The same bounds hold for weighted column norms, since C and D are
symmetric. Every further hidden pin only reduces the common
majorant.

For clarity, the finite comparison mechanism can be proved directly.
Couple the two random-scan heat-bath chains by maximal single-site
couplings and take a stationary coupling. If p_i is the disagreement
probability and b_i bounds the direct discrepancy between the local
specifications, stationarity gives
\[
 p_i\le\sum_j C_{ij}p_j+b_i.
\]
Iteration yields \(p\le Db\). For a changed pinned hidden spin y,
use \(p_y=1\) and solve on the remaining sites; the resulting bound
is \(p_i\le D_{iy}\). This uses no monotone coupling or FKG.
It is the finite-spin form of the classical comparison theorem;
[RV], Corollary 2.6, records the general version.

Exponential tails in CT9 make conditional expectations Cauchy as
finite hidden volumes exhaust the lattice, uniformly in the retained
record and hidden boundary prescription. They give a unique hidden
kernel at every record. This statement concerns the conditional
system only.

## 4. Local-function mixing and an extensive-score cumulant bound

The pin comparison just proved gives, for bounded functions U,V
with hidden supports A,B,

\[
 |\operatorname{Cov}_K(U,V)|
 \le4\|U\|_\infty\|V\|_\infty
                       \sum_{i\in A,j\in B}D_{ij}.
 \tag{CT10}
\]

For disjoint supports, condition on B, telescope its pins, and
bound the range of the conditional expectation of U. For overlapping
supports the trivial covariance estimate and \(D_{ii}\ge1\) suffice.
In particular its right side is at most
\[
 8\|U\|_\infty\|V\|_\infty
       \min(|A|,|B|)e^{-\alpha\operatorname{dist}(A,B)}.
 \tag{CT11}
\]

For single spins one can keep the Bernoulli prefactor in the pin
identity and obtain the sharper
\[
 |\operatorname{Cov}_K(\sigma_i,\sigma_j)|\le D_{ij}.
 \tag{CT12}
\]
Hence every conditional real-source Hessian has operator norm at
most 2, and every centered hidden linear source has Gaussian proxy
\(2\|h_I\|_2^2\), uniformly at every real source background.

We also need a score estimate that does not charge its total
oscillation. Let \(F=\sum_S f_S\) have connected original supports
and finite norm \(\|f\|_\kappa\) defined as in CT4. Retained variables
in these local functions are fixed at the current record. Then

\[
 \boxed{
 \sup_i\sum_j|\kappa_K(F,\sigma_i,\sigma_j)|
 \le C_\kappa\|f\|_\kappa.
 }
 \tag{CT13}
\]

Here is the summation proof, including its support dependence.
Choose a deterministic anchor u(S) in each nonempty S. The identity
\[
 \kappa(A,B,C)=\operatorname{Cov}(A,BC)
  -EB\,\operatorname{Cov}(A,C)
  -EC\,\operatorname{Cov}(A,B)
\]
can isolate any of its three entries. Apply CT11 to the versions
isolating \(f_S,\sigma_i,\sigma_j\). The other spin support has
size at most two, so no unbounded support factor is needed.
For \(D_3=\max(|u-i|_1,|u-j|_1,|i-j|_1)\), elementary
three-point geometry gives a separation at least
\(D_3/2-\operatorname{diam}S\) in one of those versions. Therefore
\[
 |\kappa_K(f_S,\sigma_i,\sigma_j)|
 \le64\|f_S\|_\infty e^{\alpha|S|}
                               e^{-\alpha D_3/2}.
 \tag{CT14}
\]
Terms with no hidden dependence are zero. Since
\(D_3\ge(|i-u|_1+|i-j|_1)/2\), the sums in u and j factor.
Moreover
\(\sum_{S:u(S)=u}e^{\alpha|S|}\|f_S\|_\infty\le\|f\|_\kappa\).
Thus CT13 follows, for example with
\[
 C_\kappa=64\left(\sum_{z\in\mathbb Z^3}
                              e^{-\alpha|z|_1/4}\right)^2.
\]
Symmetry gives the same column bound. The corresponding bilinear
bound is
\[
 |\kappa_K(F,\sigma(w),\sigma(v))|
       \le C_\kappa\|f\|_\kappa\|w\|_2\|v\|_2.
 \tag{CT15}
\]

This is the same connected-cumulant summation mechanism used in
[rescaled-source-flow.md][RS], now with a directly paid influence
matrix for the entire nonlinear multispin path. It does not import
the fixed-period hidden critical-gap theorem.

## 5. Small and quasilocal changes of the conditional means

Write \(m_{t,i}(\eta)=K_{t,\eta}\sigma_i\). At t=0 the hidden law
is a product, with
\[
 m_{0,i}(\eta)=
 \tanh\left(\beta_0\sum_{y\sim i,y\in R}\eta_y\right).
\]
Comparing a hidden specification of K_1 to this product
specification at the same record gives a direct total-variation
discrepancy at most
\[
 b_i\le C_B|\beta_1-\beta_0|
                 +\sum_{S\ni i}\|\Phi_S\|_\infty
 \le C_B\epsilon .
 \tag{CT16}
\]
CT9 and the comparison coupling imply
\[
 \|m_{1,i}-m_{0,i}\|_\infty\le C_{B,\kappa}\epsilon.
 \tag{CT17}
\]

The spatial oscillation of the difference is smaller than that of
either conditional mean separately. To make this point explicit,
let \(B^0_{iy}=B\,\mathbf1_{\{i\sim y\}}\), for i hidden and y
retained, and put
\[
 B^\Phi_{iy}=\sum_{S\ni i,y}\|\Phi_S\|_\infty.
\]
These matrices dominate the direct conditional influence of a
retained flip on a hidden site, with
\[
 \|B^0\|_\alpha\le6Be^\alpha,\qquad
 \|B^\Phi\|_\alpha\le C_\kappa M;
 \tag{CT18}
\]
their weighted column norms have the same bounds.
The hidden mean change due to flipping y is at most
\(2[D(B^0+B^\Phi)]_{iy}\).

If \(|i-y|_1>1\), the product reference mean is unchanged and
\((IB^0)_{iy}=0\). Consequently
\[
 \operatorname{osc}_y(m_{1,i}-m_{0,i})
 \le2[(D-I)B^0+DB^\Phi]_{iy}
 \le C_{B,\kappa}M e^{-\alpha|i-y|_1}.
 \tag{CT19}
\]
For the remaining nearest retained sites, use twice the uniform
bound CT17. Together,
\[
 \boxed{
 \operatorname{osc}_y(m_{1,i}-m_{0,i})
 \le C_{B,\kappa}\epsilon e^{-\alpha|i-y|_1}.
 }
 \tag{CT20}
\]
In particular both the row and column sums with weight
\(e^{\alpha|i-y|_1/2}\) are bounded by \(C\epsilon\).
This is the needed small quasilocal envelope, rather than a
volume-dependent bound on an extensive observable.

At zero field, if the total perturbation is even, its individual
terms can be replaced by their spin-flip symmetrizations without
increasing CT4. Then
\[
 d_i(-\eta)=-d_i(\eta),\qquad d_i=m_{1,i}-m_{0,i}.
 \tag{CT21}
\]
Bounds CT17--CT20 survive fixed arbitrary real fields; the oddness
requires the zero-field spin-flip symmetry.

## 6. A nonlinear source comparison with its complete remainder

For the full linear sign source define
\[
 \Gamma_{t,h}(\eta)=h_R\cdot\eta+
                     \log K_{t,\eta}(e^{h_I\cdot\sigma_I}).
 \tag{CT22}
\]
The path derivative score is
\[
 F=\partial_t H_t=(\beta_1-\beta_0)T+\sum_S\Phi_S,
 \qquad
 \|F\|_\kappa\le6e^{2\kappa}|\beta_1-\beta_0|+M
 \le C_\kappa\epsilon.
 \tag{CT23}
\]
For finite hidden volume,
\[
 \partial_t\Gamma_{t,h}=K_{t,\eta,h}F-K_{t,\eta}F.
\]
Every law on the real source path \(sh\), \(0\le s\le1\),
has the same influence majorant C. Applying CT15 to the
second derivative in s and Taylor's integral formula gives
\[
 \left|\partial_t\Gamma_{t,h}
       -\sum_{i\in I}h_i\operatorname{Cov}_{K_{t,\eta}}
                                      (F,\sigma_i)\right|
 \le C_\kappa\epsilon\|h_I\|_2^2.
 \tag{CT24}
\]
No smallness of h is needed. Differentiating a single conditional
mean gives
\(\partial_tm_{t,i}=\operatorname{Cov}_{K_{t,\eta}}(F,\sigma_i)\).
Integration of CT24 over t proves
\[
 \boxed{
 \Gamma_{1,h}-\Gamma_{0,h}
   =\sum_{i\in I}h_i d_i(\eta)+E_h(\eta),
 \qquad
 \|E_h\|_\infty\le C_\kappa\epsilon\|h_I\|_2^2.
 }
 \tag{CT25}
\]

All conditional scores and covariance sums in this derivation are
absolutely convergent locally under CT9--CT15. Thus the same
identity follows in the unique infinite hidden kernels by finite
exhaustion, first for finitely supported h. For \(h\in\ell^1\),
truncate h and use uniform absolute convergence of the sign
source together with its square budget. No infinite unconditioned
sum F or derivative of a critical thermodynamic state is needed.

## 7. The actual complete hardening sign action enters this neighborhood

The adopted session-7 local-action theorem [LE], LE3--LE4, states
for every fixed kappa and bounded beta that the exact zero-source
sign action is
\[
 H_g(\sigma)=\beta_g T(\sigma)
       +g^{-1}F_{\beta_g}(\sigma)
       +\sum_S\mathcal R_{g,S}(\sigma_S)+\text{constant},
\]
\[
 F_\beta=\frac1{16}\sum_x(H_x^2-3\sigma_xH_x),\qquad
 H_x=\beta\sum_{y\sim x}\sigma_y,\qquad
 \|\mathcal R_g\|_\kappa\le C_\kappa g^{-2}.
 \tag{CT26}
\]
Every remainder support is connected in the original graph.
The theorem is an adopted repository exploratory result; its
amplitude cluster-expansion dependency remains explicit.

Assign the x-th density of F to its closed nearest-neighbor star.
Its size is at most seven, its sup norm is at most
\((36B^2+18B)/16\), and any site belongs to at most seven stars.
Therefore
\[
 \|g^{-1}F_{\beta_g}+\mathcal R_g\|_\kappa
 \le
 \frac{7e^{7\kappa}(36B^2+18B)}{16g}
       +\frac{C_\kappa}{g^2}.
 \tag{CT27}
\]
This verifies the required support-cardinality norm directly.
There is no conversion to a Walsh norm, no omission of high-degree
terms, and no assumption that the perturbed sign law is attractive.

One can also see the small hidden influence more sharply. The
first correction is
\[
 -\frac{3\beta_g}{8g}T+
 \frac{\beta_g^2}{8g}
       \sum_x\sum_{\{y,z\}\subset N(x)}\sigma_y\sigma_z
       +\text{constant}.
\]
The nearest-neighbor term contributes only hidden fields after
parity conditioning. The hidden-hidden pairs have distance two.
For D=6,
\[
 q_\alpha\le
 \frac{e^{2\alpha}\beta_g^2D(D-1)}{8g}
       +\frac{C_{\kappa,\alpha}}{g^2}.
 \tag{CT28}
\]
This explicitly pays the complete nonlinear hidden path at large g.
It does not use the original scalar-anchor hidden-mass theorem.

Apply CT17, CT20, and CT25 with
\(\Phi=g^{-1}F_{\beta_g}+\mathcal R_g\) and
\(\epsilon=\epsilon_g\), after adjusting constants. This proves
CT1--CT3. The source path is a real linear source on the signs.
The exact physical soft-source remainder is a separate
source-dependent action and is not silently identified with it.

For the actual critical endpoints, take
\(\beta_0=\beta_I\) and \(\beta_g=\beta_c(g)\). The newest
session-7 critical comparison [BC] supplies
\(|\beta_c(g)-\beta_I|=O(g^{-1})\), so \(\epsilon_g=O(g^{-1})\).
The conditional theorem itself only needs bounded beta and
\(\beta_g\to\beta_0\), not that sharper rate. The interpolation
in CT5 is not asserted to stay critical.

The LE interaction also defines the corresponding local
specification in infinite volume. Its weak hidden influence
makes the checkerboard conditional kernel unique for every
retained record. Thus the endpoint kernel K_g is the conditional
kernel of the actual infinite-volume soft sign state, independently
of the unresolved behavior of its retained marginal.

## 8. Exact two-law reduction and the remaining thermal problem

Let \(\mu_0,\mu_1\) be the two actual zero-source full laws, with
retained marginals \(\nu_0,\nu_1\) and the conditional kernels
above. In finite volume, or for the actual infinite endpoint states,
CT25 implies
\[
 \begin{split}
 &\left|
 \log\mu_1(e^{h\cdot\sigma})-\log\mu_0(e^{h\cdot\sigma})
 -\left\{
  \log\nu_1(e^{\Gamma_{0,h}+\sum_i h_id_i})
       -\log\nu_0(e^{\Gamma_{0,h}})
 \right\}\right|\\
 &\hspace{35mm}\le C_\kappa\epsilon\|h_I\|_2^2 .
 \end{split}
 \tag{CT29}
\]
The inequality uses the all-record bound on E_h inside the positive
integral. It is an actual finite two-law statement, not only a
linearized response.

Equivalently one can form the hybrid lift
\(\widehat\mu=\nu_0K_1\). CT25 compares \(\widehat\mu\) with
\(\mu_0=\nu_0K_0\) using the explicit d term and the square-source
error. It does not identify \(\widehat\mu\) with
\(\mu_1=\nu_1K_1\). All unsuppressed changes of the true retained
law remain visible in CT29.

For \(h_{a,x}=b_a f(ax)\), the error in CT29 is at most
\[
 C_f\epsilon b_a^2a^{-3}.
 \tag{CT30}
\]
At pressure normalization it is \(O_f(\epsilon a^{3/2})\); at a
candidate \(b_a=ca^{3-\Delta}\) it is
\(O_f(\epsilon a^{3-2\Delta})\). The odd observable
\(\sum_i h_i d_i\) has the small, summable oscillation envelope
CT20. Controlling it in the actual law can use an appropriate
odd-source comparison; discarding it based only on
\(\|d_i\|_\infty\) would reintroduce an unnecessary \(\ell^1\)
source cost.

This pays the finite nonlinear conditional sector left open by
PS21 and the multispin-path caveat in RS22. It does **not** pay
\[
 \log\nu_1(e^\Gamma)-\log\nu_0(e^\Gamma)
\]
for the relevant coarse sources. In particular, it neither
calibrates the retained \(Q_R\) of PS23 against the true thermal
direction nor shows that the output odd observable is a scalar
multiple of the magnetic field.

After this first parity elimination, the retained strong action
is already multispin. A second chosen parity need not leave an
independent hidden graph in that action. The small influence
argument cannot simply be iterated with the same constants.
An invariant class for the strong retained law, its critical
projections, and a strict transverse contraction remain to be
constructed.

## Sources and provenance

- [LE], LE3--LE4 and LE23: the complete exact sign action, connected
  support-cardinality norm, and explicit first correction. Its
  amplitude cluster expansion is adopted with its exploratory
  status. CT27 verifies the new norm implication rather than
  assuming a Walsh conversion.
- [BC], BC1--BC35 and the critical-parameter consequence: the newer
  \(O(g^{-1})\) critical shift, used only to specialize epsilon.
  No FK comparison is used in the hidden influence proof.
- [RV] Patrick Rebeschini and Ramon van Handel,
  [Comparison Theorems for Gibbs Measures](https://arxiv.org/pdf/1308.4117),
  Corollary 2.6: the classical specification-comparison theorem.
  The finite-spin stationary-coupling argument actually needed
  here is also given in Section 3.
- [PS]: prior exact hardening tangent and the unresolved retained
  thermal score. The present result extends its conditional
  sector to a finite complete multispin interpolation.
- [RS], RS7--RS10: prior connected-cumulant summation mechanism.
  Here its mixing premise is paid directly by CT7--CT9 throughout
  the nonlinear path, without HF13.

No independent audit or numerical test was performed. The exact
original model and the complete target remain unchanged.

[LE]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/local-effective-action.md
[BC]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-boundary-comparison.md
[PS]: physical-score-transport.md
[RS]: rescaled-source-flow.md
