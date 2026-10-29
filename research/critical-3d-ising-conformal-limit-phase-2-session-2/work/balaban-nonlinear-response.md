# Covariance and real-source control in the nonlinear separator kernel

Date: 2026-10-29 (UTC). Forward derivation from main
9d328408537c028a3687382f527a8eb20de97dbd, after this unit's
bf302bbe86c31ecef94fc7b8ae8ce0ceb0f332eb publication. The complete
ENTRY and root instructions were read. The inherited ordinary-pair
certificate and BPG proof are used as inputs, without a new independent
audit. This note concerns a fixed retained interior record.

## 1. Result and object

The actual positive nonlinear separator kernel has an explicit
exponentially decaying covariance envelope. Its susceptibility is
bounded by the original ordinary-pair susceptibility plus an activity
correction of order n^2 t. No ferromagnetic correlation comparison is
applied to the nonlinear law. Instead, the exact raw-marked insertion
representation separates an ordinary pinned-pair covariance from a
covariance of the decoder means. A reversible heat-bath identity and
the BPG spatial column contraction control the latter.

The result also controls arbitrary bounded finite spin outputs,
permits a quantitative real-field neighborhood of the original chart,
and gives finite-source exponential moments there. At logarithmic
cell size and sufficiently small original activity, every fixed
moment of a normalized hidden-spin fluctuation vanishes. The
retained conditional mean is left intact; it may carry the critical
fluctuation.

Fix all original open-cell interior spins tau. Keep the ordinary
separator pair kernel K^tau, the zero-source flags b_x with supports
Gamma_x, and the original retained-good set G(tau). For a finite
candidate set Lambda and fixed coefficient field,

\[
 \begin{gathered}
 0\le z_x\le Z_*\mathbf1_{\{x\in G(\tau)\}},\qquad
 K^\tau(b_I)\le Q^{|I|}\quad(I\subset G(\tau)),\\
 K_{\Lambda,z}^\tau(dS)=
 \frac{\prod_{x\in\Lambda}(1+z_xb_x(S))}
      {K^\tau\prod_{x\in\Lambda}(1+z_xb_x)}K^\tau(dS).
 \end{gathered}
 \tag{BNR1}
\]

The coefficient field and the flag map are held fixed in every
source differentiation below. In particular no derivative of a
good-chart indicator is hidden in a response formula.

Write m=n+1 and let o(i) be the ownership cell of raw separator site
i. The common symmetric ordinary-pair envelope R, valid under all
real fields and raw pins, has

\[
 |\operatorname{Cov}_{\rm pair}(\sigma_i,\sigma_j)|\le R(i,j),
 \quad
 \sum_jR(i,j)\le\chi,\quad
 \sum_{j:d_\Sigma(i,j)\ge d}R(i,j)\le\chi\rho^d,
 \qquad \chi=105,\quad\rho=2895/2956.
 \tag{BNR2}
\]

Pinned spins have zero conditional covariance. Keeping their entries
in the envelope only enlarges a bound. The constants and provenance
are those of ML1, BPG4 and BNK8.

Use the BPG quantities

\[
 \begin{gathered}
 \epsilon=432\beta_c^2\chi n^2\rho^{m-2},\qquad
 t=Z_*Qe^{2\epsilon},\qquad
 A_1(q)=\frac{q}{(1-676q)^2},\\
 H_\alpha=
 24\beta_c^2\Delta^2(8)\chi n^2e^{\alpha(1+2/m)}
 \frac{(\rho e^{\alpha/m})^{m-2}}{1-\rho e^{\alpha/m}},
 \quad
 \kappa_\alpha(t)=2(27+H_\alpha)A_1(te^\alpha),
 \quad\Delta=6.
 \end{gathered}
 \tag{BNR3}
\]

Throughout the basic covariance argument assume

\[
 \alpha>0,\qquad \rho e^{\alpha/m}<1,\qquad
 te^\alpha<1/676,\qquad
 g_\alpha:=1-\kappa_\alpha(t)>0.
 \tag{BNR4}
\]

For later use set

\[
 \begin{gathered}
 J(i,j)=\mathbf1_{\{i=j\}}+
       \beta_c\sum_{k\sim j}R(i,k),\qquad
 J_0=1+\beta_c\Delta\chi,\qquad
 C_\alpha=J_0e^{\alpha+|\log\rho|},\\
 \sum_jJ(i,j)\le J_0,\qquad \sum_iJ(i,j)\le J_0,\qquad
 \sum_{j\in\Gamma_x}J(i,j)
       \le C_\alpha e^{-\alpha\|o(i)-x\|_\infty}.
 \end{gathered}
 \tag{BNR5}
\]

The row and face bounds are BNK8--BNK10. The column bound follows
from symmetry of R and the degree bound. These are ordinary
raw-pin influence bounds, uniform along the real source paths used
below.

## 2. The exact marked law and its contracting dynamics

Let P be the normalized BPG law on complete raw-marked connected
shapes in Lambda. A coordinate D is vacant or occupied with a raw
assignment on Gamma_D. Occupied shapes have coarse distance at
least two. Given the whole marked record X, let Pi_X be the
ordinary pair law with precisely the marked raw pins. The exact
mixture identity and conditional occupation bound are

\[
 K_{\Lambda,z}^\tau=\int\Pi_X\,P(dX),\qquad
 P(X_D\ne\varnothing\mid X_{-D})\le t^{|D|}.
 \tag{BNR6}
\]

The first identity contains no good constraint on an unselected
flag. The second remains true for the complete raw alphabet at D;
its cardinality is not a multiplicative cost.

For any positive coarse weight v with
v(x)\le e^{\alpha\|x-y\|_\infty}v(y), define

\[
 m_v(D)=\sum_{x\in D}v(x),\qquad
 d_v(X,Y)=\sum_Dm_v(D)\mathbf1_{\{X_D\ne Y_D\}}.
 \tag{BNR7}
\]

Run every shape heat bath at rate one. The finite state space on
the supported shapes is irreducible: remove all shapes and then
add any desired compatible family and its marks. Its invariant
law is P, and it is reversible because each update is an exact
conditional expectation. Shapes with identically zero activity
are omitted.

Maximally couple each update of two copies. The BPG matrix C obeys
the conditional discrepancy inequality for arbitrary compatible
records, including the paid removal-before-addition factor two.
Consequently, if d_D(s) is the disagreement probability at time s,

\[
 d_D'(s)\le-d_D(s)+\sum_EC_{DE}d_E(s),\qquad
 \sum_Dm_v(D)C_{DE}\le\kappa_\alpha(t)m_v(E).
 \tag{BNR8}
\]

Multiplying and summing gives the finite coupled-chain estimate

\[
 {\mathbb E}_{X,Y}d_v(X_s,Y_s)
 \le e^{-g_\alpha s}d_v(X,Y).
 \tag{BNR9}
\]

This proves the semigroup estimate used here directly; no separate
spectral-gap theorem or product state space is assumed.

If f is a bounded observable on a finite raw target F, write
M_f(X)=Pi_X(f), osc(f)=sup f-inf f, and
v_F(x)=sum_{i in F}exp(-alpha||x-o(i)||_infinity).
BNK11, applied before taking expectations of f, gives

\[
 |M_f(X)-M_f(Y)|
 \le2C_\alpha\operatorname{osc}(f)\,d_{v_F}(X,Y).
 \tag{BNR10}
\]

Let T_s be the marked heat-bath semigroup, and let osc_D denote
the maximal variation obtained by changing coordinate D at a
fixed compatible outside record. Coupling initially differing
records only at D in BNR9 yields

\[
 \operatorname{osc}_D(T_sM_f)
 \le2C_\alpha\operatorname{osc}(f)
             e^{-g_\alpha s}m_{v_F}(D).
 \tag{BNR11}
\]

All estimates are finite in this argument. The number of possible
shape coordinates can be very large; no computational efficiency
is inferred.

## 3. Pay the occupation mass in the Dirichlet identity

For a fixed outside record, the vacant coordinate value is always
allowed. If p_D is its conditional occupied probability, then
for every function A of the marked record,

\[
 \operatorname{Var}_D(A)
 \le {\mathbb E}_D|A-A(\varnothing,X_{-D})|^2
 \le p_D(\operatorname{osc}_D A)^2
 \le t^{|D|}(\operatorname{osc}_D A)^2.
 \tag{BNR12}
\]

Conditional Cauchy--Schwarz therefore bounds the absolute
conditional covariance of A,B by
t^{|D|} osc_D(A) osc_D(B). This is the step that keeps rarity
after averaging over all possible raw marks.

The generator is L=sum_D(E_D-I). Reversibility, differentiation
of P[(T_sA)B], and convergence of the finite irreducible chain give
the exact identity

\[
 \operatorname{Cov}_P(A,B)
 =\int_0^\infty\sum_D
      P\!\left[\operatorname{Cov}_D(T_sA,B)\right]\,ds.
 \tag{BNR13}
\]

Indeed the derivative is the negative of the integrand; at infinite
time T_sA converges to the constant P(A). Applying BNR11--BNR12
to A=M_f and B=M_g gives, for raw targets F,G,

\[
 |\operatorname{Cov}_P(M_f,M_g)|
 \le
 \frac{4C_\alpha^2\operatorname{osc}(f)\operatorname{osc}(g)}
      {g_\alpha}
 \sum_Dt^{|D|}m_{v_F}(D)m_{v_G}(D).
 \tag{BNR14}
\]

The inequality uses positivity only for the actual marked
probability law. It is not a complex-weight argument.

## 4. Summation and the nonlinear covariance envelope

Define the coarse convolution and its mass by

\[
 S_\alpha(a,b)=\sum_{x\in\mathbb Z^3}
       e^{-\alpha\|x-a\|_\infty-\alpha\|x-b\|_\infty},
 \qquad
 V_\alpha=\sum_xe^{-\alpha\|x\|_\infty}.
 \tag{BNR15}
\]

For connected |D|=j containing x, every y in D has distance at most
j-1 from x. There are at most 676^{j-1} such rooted shapes.
Consequently

\[
 \begin{split}
 \sum_Dt^{|D|}m_{v_{\{i\}}}(D)m_{v_{\{j\}}}(D)
 &\le e^{-\alpha}A_1(te^\alpha)
                  S_\alpha(o(i),o(j)),\\
 \sum_Dt^{|D|}m_{v_F}(D)m_{v_G}(D)
 &\le e^{-\alpha}A_1(te^\alpha)
                  \sum_{i\in F,j\in G}S_\alpha(o(i),o(j)).
 \end{split}
 \tag{BNR16}
\]

For the first line, expand the first m as a sum over a root x.
The second m is at most
j exp(alpha(j-1)) exp(-alpha||x-o(j)||_infinity).
Summing the rooted animal count gives exactly the displayed A_1.
There is no cell-size cutoff.

Put

\[
 {\cal C}_\alpha(t)=
 \frac{16C_\alpha^2e^{-\alpha}A_1(te^\alpha)}
      {1-\kappa_\alpha(t)}.
 \tag{BNR17}
\]

For single-spin outputs, the exact conditional covariance
decomposition is

\[
 \operatorname{Cov}_{K_{\Lambda,z}^\tau}(\sigma_i,\sigma_j)
 =P[\operatorname{Cov}_{\Pi_X}(\sigma_i,\sigma_j)]
  +\operatorname{Cov}_P(M_{\sigma_i},M_{\sigma_j}).
 \tag{BNR18}
\]

Each Pi_X is an ordinary pair law. BNR2 bounds its covariance,
and BNR14--BNR16 bound the second term. Since osc(sigma_i)=2,

\[
 \boxed{\ 
 |\operatorname{Cov}_{K_{\Lambda,z}^\tau}(\sigma_i,\sigma_j)|
 \le R(i,j)+{\cal C}_\alpha(t)S_\alpha(o(i),o(j)).
 \ }
 \tag{BNR19}
\]

In particular the nonlinear covariance need not have either
ferromagnetic sign or the original pair-model envelope. The
additional positive majorant is explicit and has been paid.

For every 0<beta<alpha, the triangle inequality and one remaining
summable exponential give

\[
 S_\alpha(a,b)\le
 V_{\alpha-\beta}e^{-\beta\|a-b\|_\infty},
 \qquad
 \sum_bS_\alpha(a,b)=V_\alpha^2.
 \tag{BNR20}
\]

An ownership cell contains exactly
w_n=m^3-n^3=3n^2+3n+1 separator sites. Therefore

\[
 \boxed{\ 
 \sup_i\sum_j
  |\operatorname{Cov}_{K_{\Lambda,z}^\tau}(\sigma_i,\sigma_j)|
 \le {\cal M}_\alpha(t):=
       \chi+w_n{\cal C}_\alpha(t)V_\alpha^2.
 \ }
 \tag{BNR21}
\]

At fixed alpha, a uniform contraction gap, and t tending to zero,
the correction is O(n^2 t). If t=o(n^-2), it vanishes. This is a
conditional hidden-kernel susceptibility, not the susceptibility
of the full critical Ising law.

The full row tail can be kept as well. For L>=2, BNR2 and the
ownership geometry give

\[
 \begin{split}
 &\sum_{j:\|o(j)-o(i)\|_\infty\ge L}
   |\operatorname{Cov}_{K_{\Lambda,z}^\tau}(\sigma_i,\sigma_j)|\\
 &\quad\le
 \chi\rho^{m(L-1)}
 +w_n{\cal C}_\alpha(t)V_{\alpha-\beta}
       \sum_{\|x\|_\infty\ge L}e^{-\beta\|x\|_\infty}.
 \end{split}
 \tag{BNR22}
\]

There is a corresponding complete-output covariance bound. In an
ordinary pinned pair law, conditioning on the spins in G adds
only raw pins. BNR5 bounds the change of the expectation of f by
osc(f) sum_{i in F,j in G}J(i,j), uniformly in those values.
Center g by any constant between its minimum and maximum, and
use this bound in the conditional covariance identity. Combining
it with BNR14 gives

\[
 \boxed{\ 
 |\operatorname{Cov}_{K_{\Lambda,z}^\tau}(f,g)|
 \le\operatorname{osc}(f)\operatorname{osc}(g)
 \sum_{i\in F,j\in G}
 \left[J(i,j)+\tfrac14{\cal C}_\alpha(t)
                         S_\alpha(o(i),o(j))\right].
 \ }
 \tag{BNR23}
\]

The indicator case controls arbitrary events on two complete
finite raw outputs. Overlap of F and G is allowed; the diagonal
part of J then supplies a harmless trivial cost.

BNR19 and BNR23 are uniform in Lambda. BNK's finite-target
convergence consequently transfers them to the canonical infinite
kernel K_z^tau. These statements by themselves concern that
kernel; the separate boundary-propagation argument addresses
uniqueness among arbitrary-raw-boundary states.

## 5. A real-field neighborhood preserving the chart

Let f=(f_j) have finite raw support and put F_f=sum_j f_j sigma_j.
For real s let K_s be the ordinary pair law obtained from K^tau
by the real field s f. Its raw-pin envelope is still BNR2. Define

\[
 {\cal A}_x(f)=2\sum_j|f_j|\sum_{i\in\Gamma_x}J(j,i),
 \qquad
 {\cal A}(f)=\sup_x{\cal A}_x(f)
 \le12J_0n^2\|f\|_\infty.
 \tag{BNR24}
\]

To see the last bound, use the column sum of J and
|Gamma_x|<=6n^2. The sharper spatial expression is often preferable.

For a finite I and raw assignment omega on Gamma_I, differentiate
its strictly positive probability along the real field path:

\[
 \frac{d}{ds}\log K_s(\sigma_{\Gamma_I}=\omega)
 =K_s(F_f\mid\sigma_{\Gamma_I}=\omega)-K_s(F_f).
 \tag{BNR25}
\]

Adding the raw pins one at a time bounds the absolute difference
of a spin mean at j by 2 sum_{i in Gamma_I}J(j,i).
Thus the absolute value of BNR25 is at most
sum_{x in I}A_x(f). Integration, and then summation over the
original event b_I, yield

\[
 \begin{gathered}
 e^{-|s|\sum_{x\in I}{\cal A}_x(f)}
 \le\frac{K_s(\sigma_{\Gamma_I}=\omega)}
           {K_0(\sigma_{\Gamma_I}=\omega)}
 \le e^{|s|\sum_{x\in I}{\cal A}_x(f)},\\
 K_s(b_I)\le
    [Qe^{|s|{\cal A}(f)}]^{|I|}
       \qquad(I\subset G(\tau)).
 \end{gathered}
 \tag{BNR26}
\]

This preserves the old event and old good region. It does not
redefine either using a source-dependent conditional expectation.
Only ordinary raw-pin comparisons occurred in the derivation.

Fix S>0 and put

\[
 t_S=t\,e^{S{\cal A}(f)}.
 \qquad
 t_Se^\alpha<1/676,\qquad \kappa_\alpha(t_S)<1.
 \tag{BNR27}
\]

Under these conditions BNR19--BNR21 apply uniformly to
K_s multiplied by the original positive factors, for |s|<=S,
with t replaced by t_S. This is exactly the source-tilted nonlinear
law: the finite positive factor product commutes with e^{sF_f},
including both normalizing constants.

The variance of a linear observable is bounded by the absolute
covariance row sum and 2|f_i f_j|<=f_i^2+f_j^2:

\[
 \operatorname{Var}_{K_{s,\Lambda,z}^\tau}(F_f)
 \le{\cal M}_\alpha(t_S)\sum_j f_j^2
      \qquad(|s|\le S).
 \tag{BNR28}
\]

Twice integrating the second derivative of the actual logarithmic
moment-generating function gives

\[
 \boxed{\ 
 \log K_{\Lambda,z}^\tau
    e^{s(F_f-K_{\Lambda,z}^\tau F_f)}
 \le\tfrac12{\cal M}_\alpha(t_S)s^2\|f\|_2^2,
 \qquad |s|\le S.
 \ }
 \tag{BNR29}
\]

This is a real-source estimate on a specified interval. It does
not assert an entire complex zero-free region or sub-Gaussian
control at arbitrarily large real fields with the same chart.
For example, optimizing over the permitted interval bounds the
two-sided tail by a Gaussian expression up to
r=S M_alpha(t_S)||f||_2^2, and by
2 exp(-Sr/2) beyond that point.

For the canonical infinite kernel, finite-support source tilting
commutes with the BNK finite-target limit. BNR29 therefore holds
there as well. It also extends to an absolutely summable f by
cutting off its support, keeping a common bound on A and the
displayed activity margin, and taking the bounded convergence
limit at that fixed lattice scale.

## 6. Vanishing nonlinear hidden noise at a physical scale

Let a decrease to zero and take dyadic n(a)=Theta(log(1/a)).
Fix a finite positive fugacity bound, alpha>0, and suppose

\[
 t_n=o(n^{-2}).
 \tag{BNR30}
\]

Then H_alpha tends to zero, kappa_alpha(t_n) tends to zero, and
M_alpha(t_n)=chi+o(1). The original logarithmic chart schedule
in BPG40, t_n<=n^{-kappa/8192+o(1)} at fixed fugacity, supplies
BNR30 whenever its threshold coefficient kappa>16384. This is
an asymptotic sufficient choice, not a numerical optimization.

For a real Schwartz function f, a fixed c, and any prescribed
Delta<3/2, define the separator contribution and its centered
hidden fluctuation by

\[
 F_a=c\,a^{3-\Delta}\sum_{i\in\Sigma_{n+1}}\sigma_i f(ai),
 \qquad
 X_a^\tau=F_a-K_z^\tau F_a,\qquad
 v_a=\frac{a^{3-2\Delta}}n.
 \tag{BNR31}
\]

The sums are absolutely convergent at each a. Counting w_n raw
separator sites per ownership cell, and using the rapid decrease
of f, gives

\[
 \sum_{i\in\Sigma_{n+1}}
       |c\,a^{3-\Delta}f(ai)|^2\le C_f v_a,
 \qquad
 {\cal A}(c\,a^{3-\Delta}f(a\,\cdot))
       \le C_f n^2a^{3-\Delta}.
 \tag{BNR32}
\]

For the count, bound f on each ownership box by a fixed rapidly
decreasing envelope. Its sum over coarse boxes is
O((a(n+1))^-3), since a(n+1) tends to zero. Multiplication by
w_n=O(n^2) proves the first inequality.

Choose S_a=v_a^-1/2. Then

\[
 S_a{\cal A}(c\,a^{3-\Delta}f(a\,\cdot))
       \le C_f n^{5/2}a^{3/2}\longrightarrow0.
 \tag{BNR33}
\]

Thus BNR27 remains satisfied uniformly for all |s|<=S_a,
and the source-dependent susceptibility is bounded. Applying
BNR29 at both endpoints gives

\[
 K_z^\tau e^{|X_a^\tau|/\sqrt{v_a}}\le C_f,\qquad
 K_z^\tau|X_a^\tau|^p\le C_{f,p}v_a^{p/2}
       \quad(0<p<\infty).
 \tag{BNR34}
\]

The constants are uniform in the original retained record.
The moment bound follows from
u^p<=sup_{r>=0}(r^p e^{-r}) exp(u) for u>=0.
The extension from compact raw support to a Schwartz sum is
the fixed-a cutoff limit described after BNR29.

In particular BNR34 may be averaged under any one actual retained
marginal eta_a:

\[
 \eta_a K_z^\tau
   |F_a-K_z^\tau F_a|^p
 \le C_{f,p}\left(\frac{a^{3-2\Delta}}n\right)^{p/2}
 \longrightarrow0.
 \tag{BNR35}
\]

This includes the retained marginal reweighted by the complete
positive pressure in a finite model. No marginal replacement is
made. For a finite collection of test functions, the same result
applies to every fixed linear combination and to the joint
centered noise vector.

The conditional mean K_z^tau F_a need not be small. Its law as a
function of tau is the remaining critical object. BNR35 does not
assert convergence of its moments, identify Delta, or show that
unbounded mixed moments of the full field transfer without a
separate moment bound for that mean. For bounded Lipschitz
observables of a finite vector, the stated L^1 estimate does
directly remove the centered hidden noise.

The logarithmic cell choice is not essential to this last proof.
The raw count needs a n to tend to zero, and the real-source
margin needs precisely the quantity in BNR33 to tend to zero.
Thus BNR31--BNR35 also hold in the power-cell regime

\[
 n(a)=\Theta(a^{-\zeta}),\qquad
 0<\zeta<3/5,\qquad t_n=o(n^{-2}),\qquad \Delta<3/2.
 \tag{BNR36}
\]

Indeed n^{5/2}a^{3/2}=O(a^{(3-5zeta)/2}) tends to zero,
and v_a=Theta(a^{3-2Delta+zeta}) tends to zero. This permits
the same actual finite-tilt law to be used in the separate
[retained-density estimate](balaban-retained-density.md).
Where its additional threshold conditions hold, the full field
is close both to its retained conditional mean and to the
field with exceptional cells removed. The retained mean still
depends on the full retained record; these comparisons do not
delete those strong coordinates from its probability law.

## 7. Scope and source record

The new covariance bound is for the exact normalized nonlinear
hidden law, including all insertion sizes and every generated
many-spin term. Its proof uses four distinct paid operations:
raw-marked disintegration, ordinary pinned-pair covariance,
contracting marked dynamics, and a conditional occupation factor
inside the Dirichlet identity. The conclusion is consequently
stronger than merely knowing that the auxiliary insertion
partition function has a local action.

The full original or positively reweighted model has the law of
total covariance with respect to tau as well. The covariance of
its conditional means remains and is not bounded by BNR21.
Strong retained critical interactions, their propagation across
scales, non-Gaussianity, and full conformal covariance are still
outside the conclusion.

Inputs and provenance:

* [balaban-core-propagation.md](balaban-core-propagation.md),
  BPG6--BPG18 and BPG23: the exact all-shape law, complete
  conditional occupied mass, comparison matrix, and spatial
  column contraction; BPG40: the original threshold schedule.
* [balaban-nonlinear-kernel.md](balaban-nonlinear-kernel.md),
  BNK8--BNK14: ordinary raw-pin decoder comparison and the
  canonical finite-output limit.
* [balaban-marked-locality.md](balaban-marked-locality.md),
  ML1: the ordinary-pair covariance envelope with raw pins and
  arbitrary real fields.

The heat-bath covariance argument, nonlinear envelope, real-field
chart perturbation, finite-source estimate, and all fixed moment
control of the centered hidden noise are derived here. No new
external theorem, independent numerical certificate, or complete
solution of the original problem is claimed.
