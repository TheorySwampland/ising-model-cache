# The physical source experiment splits off an independent local Gaussian component

Date: 2026-10-28 (America/Los_Angeles). Ninth exploration batch, starting
from `main@cda7b232ea2e2dd6aaf430f2127e4e5f292209d8`.
The complete unit ENTRY and repository guide were reread. This note is a
forward derivation using the companion weak-source local-concentration
estimate. No unchanged-proof review or literature-priority claim is made.

## 1. Result and the new input

The preceding CG theorem compares the complete original magnetic/thermal
source experiment to a conditional Gaussian model at actual variance
normalization. Its Gaussian variance depends on the retained parity.
TG identified its deterministic zero-source limit but left a real-source
weight condition when replacing that variance under physical sources.
The new [weak-source concentration](weak-source-local-concentration.md)
estimate removes that condition for the original regular profile family.

The replacement below uses independent **six-component local energy
marks**, with one fixed positive covariance matrix. Their law is
independent of all retained spins, even under the correctly normalized
physical source. The retained marginal is tilted by the conditional
mean alone. The Gaussian integration contributes a deterministic
quadratic source constant, with no hidden record-dependent correction.

Let there be finitely many fixed smooth compact magnetic profiles and
linearly independent smooth compact directional thermal profiles. Use
the original cube magnetic variance and each thermal profile's actual
energy variance. On every fixed finite-dimensional real source box,
there are source-independent randomization kernels in both directions
between the complete original-spin experiment and the local mark
experiment, with

\[
 \Delta(\mathcal E_R^{\rm Ising},\mathcal E_R^{\rm ind})
 \le C_H\bigl[R^{-3/22}+\eta_R(r)\bigr]\longrightarrow0.
 \tag{IG1}
\]

Here scales R are integers, and the explicit modulus is

\[
 \begin{split}
 e_R(r)&=m_+(r-a_0)+C_HR^{-3/2}(r+1)^3,\\
 \eta_R(r)&=C_H\left[
     \sqrt{e_R(r)+(r+1)^3/R^3}+e_R(r)\right].
 \end{split}
 \tag{IG2}
\]

The fixed radius a_0 contains the local records below. The original
critical plus-boundary magnetization m_+(r) tends to zero by uniqueness.
Taking r=floor(R^(1/4)) makes IG2 vanish, and gives the simpler bound
`C_H[R^(-3/22)+sqrt(m_+(floor(R^(1/4))-a_0))]` for large R. No decay
exponent for m_+ is assumed. There is no uniform actual-energy Laplace
premise, and the actual energy variance need not be supervolume.

The kernels are global conditional reconstruction kernels and may
depend on the fixed profile list. This is not a local sampling algorithm
or a uniform theorem for an increasing-dimensional source ball. The
retained critical action remains strong. No repeated RG closure follows.

The companion [block Gaussian source experiment](block-gaussian-source-experiment.md) extends this local representation to whole conditional interiors: each fixed block retains its boundary spins and one three-component Gaussian energy vector. It keeps exact unfrozen means and pays coefficient averaging only in the centered residual. A slow increasing-block diagonal has vanishing retained-coordinate densities, with no uniform iterative action bound.

## 2. The exact physical source family

Write mu for the prescribed original critical nearest-neighbor state,
E and O for the two checkerboard parities, and tau=sigma_E. Let
`s_R^2=V_mag(R)` be the original cube magnetization variance. With fixed
real `f^j in C_c^1(R^3)`, j=1,...,m, and directional
`g^a in C_c^1(R^3;R^3)`, a=1,...,p, put

\[
 \begin{split}
 T_{R,j}^{\rm mag}
   &=s_R^{-1}\sum_x f^j(x/R)\sigma_x,\\
 E_R(g^a)&=\sum_{x,k}g_k^a(x/R)\sigma_x\sigma_{x+e_k},\\
 \sigma_{a,R}^2&=\operatorname{Var}_\mu E_R(g^a),\qquad
 T_{R,a}^{\rm th}
   ={E_R(g^a)-E_\mu E_R(g^a)\over\sigma_{a,R}}.
 \end{split}
 \tag{IG3}
\]

Assume p>=1 and the g^a are linearly independent in
`L^2(R^3;R^3)`. This is a nondegeneracy condition on the fixed profile
family, not on an unproved thermal limit. Redundant thermal coordinates
can instead be specified initially in an independent basis. No
independence condition on the magnetic profiles is needed.

For theta=(s,u) in a fixed ball of radius H, the original experiment is

\[
 P_R^\theta(d\sigma)
   ={e^{s\cdot T_R^{\rm mag}+u\cdot T_R^{\rm th}}
        \over Z_R(\theta)}\,\mu(d\sigma).
 \tag{IG4}
\]

All finite-R normalizers exist because the source support is finite.
No uniform upper bound on them is asserted. The inherited original
magnetic lower bound and signed thermal variance floor give

\[
 s_R^2\ge cR^{13/3},\qquad
 \sigma_{a,R}^2\ge q_*^2
      \sum_{x,k}|g_k^a(x/R)|^2\ge c_aR^3,
 \quad q_*=\operatorname{sech}^2(6\beta_c)>0.
 \tag{IG5}
\]

These are actual normalization statements. The source changes every
original field/coupling by at most `C_H R^(-3/2)` for large R. Negative
thermal coefficients are allowed; the original perturbed pair couplings
remain positive eventually, although the local-concentration argument
below does not need association for a generated mean potential.

Given tau, the odd spins are independent, with

\[
 H_x=\beta_c\sum_{d\in\mathcal D}\tau_{x+d},\qquad
 m_x=\tanh H_x,\quad q_x=1-m_x^2,\qquad
 \mathcal D=\{e_1,-e_1,e_2,-e_2,e_3,-e_3\}.
 \tag{IG6}
\]

Let `M_R=E_mu[T_R | tau]`, keeping both magnetic and thermal coordinates.
Every term in M_R is a bounded function of one even spin or of one
six-neighbor star, times its original source coefficient. Define the
retained mean-source experiment

\[
 \Gamma_R^\theta(d\tau)
   ={e^{\theta\cdot M_R(\tau)}\over Z_{M,R}(\theta)}\,\nu(d\tau),
 \qquad \nu=\mu\circ\sigma_E^{-1}.
 \tag{IG7}
\]

This is an exact exponential family. Its spin lift
`e^(theta M_R(sigma_E)) mu / Z_(M,R)` has an additional complete
finite-range potential whose site norm is at most `C_H R^(-3/2)`:
each original site lies in only finitely many of the fixed stars, and
all coefficients satisfy IG5. The potential may contain both signs and
many-spin terms. No ferromagnetic lattice inequality is applied to it.

## 3. A fixed local covariance and its relative normalization

Use the order in D for the six-vector
`v_x=(tau_(x+d))_(d in D)`. Translation invariance defines

\[
 \mathsf G=E_\mu[q_0 v_0v_0^{\mathsf T}],\qquad
 q_*^2 I_6\preceq\mathsf G\preceq6I_6.
 \tag{IG8}
\]

The lower bound is useful. For w in R^6, first use q_0>=q_*.
Condition next on all spins outside the six neighbors of 0. Those six
vertices have no mutual nearest-neighbor edges, so they are conditionally
independent and each has conditional variance at least q_*. Thus
`E_mu(w dot v_0)^2 >= q_* norm(w)^2`. Multiplying by q_* proves the
lower bound. The upper bound follows from `norm(v_0)^2=6`. This is an
original-model finite conditional calculation, not a positivity claim
about the retained effective action.

For an odd x define the p by 6 deterministic matrix B_(R,x) by

\[
 B_{R,x}^{a,+k}=g_k^a(x/R),\qquad
 B_{R,x}^{a,-k}=g_k^a((x-e_k)/R),\qquad
 D_R=\operatorname{diag}_{a}\left({R^{3/2}\over\sigma_{a,R}}\right).
 \tag{IG9}
\]

Set `L_(R,x)=R^(-3/2)D_R B_(R,x)`. The thermal residual is exactly

\[
 T_R^{\rm th}-M_R^{\rm th}
   =\sum_{x\in O} L_{R,x}v_x(\sigma_x-m_x).
 \tag{IG10}
\]

All involved sums have O(R^3) terms, and the matrices B are uniformly
bounded. Its conditional covariance, its deterministic mean, and the
volume-normalized forms are

\[
 \begin{split}
 W_R(\tau)&=R^{-3}\sum_{x\in O}
                   q_x B_{R,x}v_xv_x^{\mathsf T}B_{R,x}^{\mathsf T},\\
 \overline W_R&=E_\mu W_R
      =R^{-3}\sum_{x\in O}B_{R,x}\mathsf G B_{R,x}^{\mathsf T},\\
 V_R(\tau)&=D_RW_R(\tau)D_R,\qquad
 \Theta_R=E_\mu V_R=D_R\overline W_RD_R.
 \end{split}
 \tag{IG11}
\]

The matrices W_R and D_R have bounded norms. D_R is invertible at every
finite R but may approach a singular matrix in the limit. This will
cause no loss, because the Gaussian comparison uses W_R rather than a
fixed lower bound for Theta_R.

Let P be the 6 by 3 matrix that copies each coordinate into its two
opposite-neighbor slots. Then the directional matrix in TG is
`C=(1/2) P^T G P`. Fixed one-site profile shifts and periodic Riemann
sums give

\[
 (\overline W_R)_{ab}
   =\int_{\mathbb R^3}(g^a)^\mathsf T\mathsf C g^b+O(R^{-1}),
 \qquad
 q_*^2 I_3\preceq\mathsf C\preceq6I_3.
 \tag{IG12}
\]

The limiting profile Gram matrix is strictly positive by the assumed
L2 independence. Consequently, for constants 0<lambda<=Lambda depending
only on the fixed profiles, all sufficiently large R obey

\[
 \lambda I_p\preceq\overline W_R\preceq\Lambda I_p.
 \tag{IG13}
\]

This relative nondegeneracy survives even if every actual-normalized
thermal residual variance tends to zero. No volume-order upper bound
on the original energy variance is used.

## 4. Source-uniform concentration without a Laplace envelope

WL proves the following finite conditional comparison. If an additional
bounded finite-range potential has site norm delta, the conditional
expectation of any fixed local record F, given the exterior of a radius-r
box, differs from its original expectation by at most
`C_F[m_+(r-a_0)+delta(r+1)^3]`, uniformly in the exterior and in every
compatible Gibbs state. The proof compares the two finite-box kernels
by their bounded log-weight oscillation, and only then uses the original
plus/minus coupling and uniqueness. It needs no mixing assertion for the
perturbed or retained action.

Each entry of W_R is a finite sum of fixed local records
`q_x tau_(x+d) tau_(x+e)` with deterministic bounded profile coefficients,
multiplied by R^(-3). Its total absolute coefficient mass is O(1), and
its maximum site coefficient is O(R^(-3)). Apply WL's weighted-record
variance estimate to the lift of Gamma in IG7. The perturbation site
norm was paid there. This gives

\[
 \sup_{\|\theta\|\le H}
 E_{\Gamma_R^\theta}
       \|W_R-\overline W_R\|_{\rm F}
 \le\sup_{\|\theta\|\le H}
       \bigl(E_{\Gamma_R^\theta}
           \|W_R-\overline W_R\|_{\rm F}^2\bigr)^{1/2}
 \le\eta_R(r).
 \tag{IG14}
\]

For clarity, the variance bound separates pairs of local records at
distance at most 2r, whose total coefficient product is O(r^3/R^3),
from more distant pairs, whose covariance is bounded by the finite-box
modulus. The mean bias costs the same modulus times the O(1) total
coefficient mass. This is the origin of the two terms in IG2.

Thus IG14 is a source-weighted estimate proved directly in the relevant
Gibbs law. It does not infer weighted convergence by multiplying a
zero-source L2 estimate by an uncontrolled source density. The result is
qualitative in R unless a rate for m_+ is separately supplied.

## 5. Magnetic residual removal remains cheap in a thermal source

Before the Gaussian thermal comparison, remove the odd magnetic
residual while keeping the energy itself. Define the full-spin family

\[
 \widetilde P_R^\theta(d\sigma)
  \ \propto\ e^{s\cdot M_R^{\rm mag}(\tau)
                     +u\cdot T_R^{\rm th}(\sigma)}\mu(d\sigma).
 \tag{IG15}
\]

This family has the same baseline mu and the same full conditional mean
M_R. Given tau, put
`alpha_x=s_R^(-1) sum_j s_j f^j(x/R)` and
`beta_x=u^T L_(R,x) v_x`. For a centered odd spin, write
`k_x(a)=log E_mu[exp(a(sigma_x-m_x)) | tau]`. The exact Bernoulli formula
has `k_x'(0)=0` and `0<=k_x''(a)<=1`. Hence

\[
 \left|\sum_x\{k_x(\alpha_x+\beta_x)-k_x(\beta_x)\}\right|
 \le\Bigl(\sum_x\alpha_x^2\Bigr)^{1/2}
       \Bigl(\sum_x\beta_x^2\Bigr)^{1/2}
       +\frac12\sum_x\alpha_x^2
 \le C_HR^{-2/3}=:e_R^{\rm mag}.
 \tag{IG16}
\]

The bound is pointwise in tau: IG5 gives the magnetic squared sum
O(R^(-4/3)), and the thermal squared sum is bounded. The two conditional
odd-spin product laws differ by the coefficient alpha_x; each direction
of their conditional KL is at most `(1/2) sum alpha_x^2`. Their retained
priors differ by a log weight of absolute value at most e_R^mag, so the
bounded-log-weight entropy inequality used in MS bounds each retained
KL by `(e_R^mag)^2/2`. The entropy chain rule proves

\[
 \begin{split}
 D(P_R^\theta\Vert\widetilde P_R^\theta),\quad
 D(\widetilde P_R^\theta\Vert P_R^\theta)&\le C_HR^{-4/3},\\
 \|P_R^\theta-\widetilde P_R^\theta\|_{\rm TV}&\le C_HR^{-2/3},\\
 |\log Z_R(\theta)-\log\widetilde Z_R(\theta)|&\le e_R^{\rm mag}.
 \end{split}
 \tag{IG17}
\]

This is a comparison of complete original-spin laws, with identity
kernels. It remains valid in the actual thermal source, without using a
thermal Laplace envelope or applying a zero-field magnetic variance
estimate to a changed Gibbs state. If there is no magnetic source, this
step has exactly zero cost.

## 6. Conditional Gaussian replacement and deterministic covariance

Apply CG to the statistics of IG15. Their odd-spin coefficient vectors
have zero magnetic coordinates and thermal coordinates L_(R,x)v_x.
They have bounded squared budget and maximum O(R^(-3/2)). CG permits
singular covariance and an arbitrary retained conditional mean.
It therefore supplies a Gaussian mark experiment Q_R, with

\[
 \Delta(\{\widetilde P_R^\theta\},\{Q_R^\theta\})
       \le C_HR^{-3/22},\qquad
 |\log\widetilde Z_R(\theta)-\log Z_{Q,R}(\theta)|
       \le C_HR^{-3/2}.
 \tag{IG18}
\]

The raw marks here are independent standard g_x at zero source, with
thermal statistic `M_R^th+sum_x sqrt(q_x)L_(R,x)v_x g_x`.
Map them to their thermal residual z in R^p, retaining tau. This loses
no statistical information for the source family: its density depends
only on theta dot M_R and u dot z. The source-independent zero-source
posterior of the marks given (tau,z) is an exact inverse. Thus Q_R is
exactly equivalent to

\[
 \begin{split}
 Q_{R,*}^\theta(d\tau,dz)
   &=\Gamma_{G,R}^\theta(d\tau)\,N(V_R(\tau)u,V_R(\tau))(dz),\\
 {d\Gamma_{G,R}^\theta\over d\Gamma_R^\theta}(\tau)
   &={e^{u^\mathsf T V_R(\tau)u/2}
                  \over E_{\Gamma_R^\theta}e^{u^\mathsf T V_Ru/2}}.
 \end{split}
 \tag{IG19}
\]

Every quadratic exponent in IG19 is uniformly bounded on the source
box. Its difference from the deterministic exponent
`u^T Theta_R u/2` is at most `C_H norm(W_R-bar W_R)`. Lipschitz control
of exponentiation and normalization on that bounded interval, followed
by IG14, gives

\[
 \begin{split}
 \|\Gamma_{G,R}^\theta-\Gamma_R^\theta\|_{\rm TV}
       &\le C_H\eta_R(r),\\
 \left|\log Z_{Q,R}(\theta)-\log Z_{M,R}(\theta)
                           -\frac12u^\mathsf T\Theta_Ru\right|
       &\le C_H\eta_R(r).
 \end{split}
 \tag{IG20}
\]

It remains to compare the conditional Gaussian laws themselves. Apply
the invertible fixed map z -> D_R^(-1)z. The two laws become
`N(W_R D_R u,W_R)` and
`N(bar W_R D_R u,bar W_R)`. On the event
`norm(W_R-bar W_R)_op<=lambda/2`, the Gaussian KL formula and IG13 give

\[
 D\bigl(N(W_RD_Ru,W_R)\Vert
             N(\overline W_RD_Ru,\overline W_R)\bigr)
       \le C_H\|W_R-\overline W_R\|_{\rm F}^2.
 \tag{IG21}
\]

Indeed the covariance term is
`tr(bar W^(-1)W)-p-log det(bar W^(-1)W)` and is bounded quadratically
near the identity. The mean term has the same bound because D_R is
bounded. Pinsker gives a linear TV bound. On the complementary event,
TV<=1 is itself bounded by `(2/lambda) norm(W_R-bar W_R)_F`.
Consequently the following pointwise bound holds even when V_R is
singular on a bad record:

\[
 \|N(V_Ru,V_R)-N(\Theta_Ru,\Theta_R)\|_{\rm TV}
       \le C_H\|W_R-\overline W_R\|_{\rm F}.
 \tag{IG22}
\]

No global two-sided Gaussian KL bound is claimed on the bad records.
In particular a singular conditional covariance is not silently given
a positive density. Integrating IG22 under Gamma and combining IG20
proves, on the common state space (tau,z),

\[
 \left\|Q_{R,*}^\theta-
       \Gamma_R^\theta\otimes N(\Theta_Ru,\Theta_R)\right\|_{\rm TV}
       \le C_H\eta_R(r).
 \tag{IG23}
\]

The inverse transformation D_R^(-1) may grow with R. It is used only
as a bijective change of variables in total variation; there is no
unpaid Lipschitz or moment estimate in IG22.

## 7. A complete local realization with independent energy marks

For every odd vertex x introduce a six-component mark
`xi_x~N(0,G)`, independently across x and independently of tau.
The zero-source model is

\[
 I_R^0(d\tau,d\xi)=\nu(d\tau)
                    \prod_{x\in O}N(0,\mathsf G)(d\xi_x).
 \tag{IG24}
\]

The subscript R refers to the readouts and source family; the baseline
local mark law and its covariance G do not depend on R or on the
profiles. The complete zero-source action, up to constant terms, is

\[
 \mathcal H_{\rm ind}(\tau,\xi)
   =-\sum_{x\in O}\log(2\cosh H_x(\tau))
       +\frac12\sum_{x\in O}\xi_x^\mathsf T\mathsf G^{-1}\xi_x.
 \tag{IG25}
\]

This is the exact critical retained-parity action plus a positive
one-site Gaussian action. All generated star interactions are kept.
No smallness, positive Walsh coefficients, or contraction is asserted.

Use the magnetic statistic M_R^mag, and the thermal statistic

\[
 T_R^{{\rm ind},{\rm th}}
       =M_R^{\rm th}(\tau)+\sum_{x\in O}L_{R,x}\xi_x.
 \tag{IG26}
\]

Equivalently, the magnetic spin readout is tau_y on even sites and m_x
on odd sites. The energy-edge readout on (x,x+d), x odd, is
`m_x tau_(x+d)+xi_(x,d)`, with the original centering retained. These
are local observable readouts. The energy readout is not defined as
the product of the two magnetic readouts; the energy fluctuations are
stored in separate marks with their full six-dimensional covariance.

The exact source-tilted law of this complete local model is

\[
 \begin{split}
 I_R^\theta(d\tau,d\xi)
  &=\Gamma_R^\theta(d\tau)
       \prod_{x\in O}N(\mathsf G L_{R,x}^{\mathsf T}u,
                                \mathsf G)(d\xi_x),\\
 Z_{I,R}(\theta)
  &=Z_{M,R}(\theta)
                 \exp\!\left({1\over2}u^\mathsf T\Theta_Ru\right).
 \end{split}
 \tag{IG27}
\]

Only finitely many marks are shifted. Integrating them changes no
retained interaction: the complete quadratic source term is now the
displayed deterministic constant. This is an exact statement for I_R,
and IG20 pays its comparison to the record-dependent quadratic term of
Q_R. The construction does not simply drop that term from Q_R.

Mapping the marks to `z=sum_x L_(R,x)xi_x` makes I_R exactly equivalent
to the product experiment on the right of IG23. Its zero-source
Gaussian conditional law given z supplies the inverse kernel. Together
with CG's two comparison kernels and the identity comparison IG17,
this proves IG1 by total-variation data processing and the triangle
inequality for experiment deficiency.

More explicitly, in one direction use the CG kernel to reach the raw
conditional Gaussian model, project to (tau,z), and use the zero-source
posterior of I_R to generate its local marks. In the other direction
project I_R to (tau,z), use the zero-source posterior of Q_R to generate
its marks, and use the reverse CG kernel. The original/modified-spin
comparison is paid by IG17 in both directions. Versions of posteriors
outside their zero-source support are fixed arbitrarily; all source
laws of the corresponding exponential family have the same null sets.
Bad conditional covariance records are already paid in IG22--IG23.
None of these kernels depends on theta.

The total relative normalizer error is also explicit:

\[
 \sup_{\|\theta\|\le H}
 \left|\log Z_R(\theta)-\log Z_{M,R}(\theta)
                        -\frac12u^\mathsf T\Theta_Ru\right|
       \le C_H[R^{-2/3}+\eta_R(r)].
 \tag{IG28}
\]

For pure thermal sources the R^(-2/3) term can be replaced by
R^(-3/2), since IG15--IG17 then have zero cost. IG28 compares finite-R
normalizers even if the individual normalized energy Laplace transforms
are unbounded along R. It does not, without further bounds, imply
uniform convergence of their unbounded moments or derivatives.

## 8. The statistical product and the remaining action problem

Let pi_R be the zero-source law of the entire finite vector M_R. The
mean experiment Gamma is exactly equivalent to its statistic M_R, with
inverse the zero-source retained-spin posterior given M_R. Hence the
local mark experiment is exactly equivalent to

\[
 {e^{\theta\cdot m}\over Z_{M,R}(\theta)}\,\pi_R(dm)
                   \ \otimes\ N(\Theta_Ru,\Theta_R)(dz).
 \tag{IG29}
\]

Thus the finite-dimensional actual physical experiment asymptotically
splits into the retained conditional-mean experiment and an independent
Gaussian thermal shift. Its covariance is the actual conditional
variance fraction, not a guessed thermal normalization. The construction
preserves full statistical experiments through randomization; it does
not claim direct TV proximity of unsmoothed discrete and continuous
energy observations.

The zero-source thermal covariance is exactly preserved by the local
model, not only asymptotically:

\[
 \operatorname{Cov}_\mu(T_R^{\rm th})
   =\operatorname{Cov}_\nu(M_R^{\rm th})+\Theta_R
   =\operatorname{Cov}_{I_R^0}(T_R^{{\rm ind},{\rm th}}).
 \tag{IG30}
\]

For a single separately variance-normalized profile, its Gaussian
fraction is `Theta_R=E_mu Var(T_R^th | tau)` in (0,1]. TG computes it as
`Q(g)/(sigma_R^2/R^3)+O(R^2/sigma_R^2)`, with Q(g)>0. If the energy
variance is supervolume, that component vanishes. If it stays of volume
order along a subsequence, a nonzero Gaussian statistical component
remains. The unresolved retained mean can still carry a non-Gaussian
law and a large real-source response.

At zero source the magnetic/thermal conditional cross covariance has
zero expectation by spin-flip symmetry. Removing the magnetic residual
therefore changes only the magnetic covariance block, by O(R^(-4/3)),
and leaves the cross block unchanged. This is a second-moment statement;
it is not a claim that every unbounded response is transferred by IG1.

The local marks in IG24 have a fixed positive Gaussian action and are
closed under linear aggregation as a Gaussian sector. The retained
critical star action and its nonlinear conditional-mean readout have
not been simplified. An additional elimination must control their
actual generated interactions, the radius and site norms of the new
source records, and the relevant profile Gram matrices. WL's constants
are for fixed local records. They are not automatically uniform when
those records grow with an RG stage or block side.

The separate energy marks also distinguish this construction from
literal repeated substitution of Gaussian spin readouts into products.
The companion [second Gaussian elimination](second-gaussian-elimination.md)
tracks the new Gaussian cross terms in that different construction and
its next-step integrability obstruction. A source comparison with paid
new marks can avoid a literal polynomial substitution; it does not
establish a controlled infinite orbit of complete actions.

No new thermal exponent, supervolume variance theorem, original-energy
Laplace envelope, full-energy field tightness, critical fixed point,
or original conformal limit is proved. The advance is the removal of
the additional source-weight assumption for this explicit local Gaussian
component and complete physical experiment.

## Source and derivation record

* [Weak-source local concentration](weak-source-local-concentration.md),
  WL3--WL13 and WL19--WL28: finite-kernel comparison, the original
  critical uniqueness input, weighted-record concentration, and the
  actual mean/Gaussian source lifts. The fixed-record hypothesis and
  all site-norm payments are retained in IG7 and IG14.
* [Conditional Gaussian source experiment](conditional-gaussian-source-experiment.md),
  CG18--CG32: the source-independent observation/posterior inverse and
  complete conditional Gaussian experiment comparison, with singular
  covariance allowed. The same theorem applies after the explicitly
  paid mixed-source magnetic replacement IG15--IG17.
* [Thermal Gaussian component](thermal-gaussian-component.md), TG21--TG29:
  the exact directional conditional covariance, one-lattice-step profile
  shift, and the variance fraction. IG14 supplies a different real-source
  argument from TG35--TG37's sufficient Laplace-density condition.
* [Thermal conditional reconstruction](thermal-conditional-reconstruction.md),
  TR22--TR28: the signed original variance floor and the distinct
  outside-record zero-source decoder obstruction. The present model
  retains the thermal residual through its marks and comparison kernels.
* [Mean-coordinate sufficiency](mean-coordinate-sufficiency.md), MS9:
  the bounded-log-weight entropy inequality used for IG17. No source
  comparison is inferred from a zero-source law approximation alone.
* [Gaussian field equivalence](gaussian-field-equivalence.md), FE20:
  the adopted original magnetic variance lower bound and integer-scale
  normalization convention.

All additional comparisons above are finite conditional calculations,
source normalizer identities, Gaussian density estimates, and exact
sufficiency kernels. The original critical uniqueness input is used
through WL, not replaced by a new assumption of perturbed strong mixing.
