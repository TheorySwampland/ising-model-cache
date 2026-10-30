# Auxiliary Gaussian and convex actions beyond a small trace budget

Date: 2026-10-29, America/Los_Angeles. Seventeenth exploration batch.
Starting main: 6a41cfee1244e2ca767db896370cc0484056e14f.
Status: author derivation, conditional on the inherited RT/HF
all-record, all-real-field terminal covariance premise. Not
independently reviewed or formally certified; no priority claim.

## 1. Outcome and the change of interface

[STA] and [MIA] approximate a nonlinear action by one
self-consistent linear reference. Their vanishing full-configuration
error charges a conditional curvature **trace**. This note retains
an auxiliary integral exactly and proves a different closure
statement. A positive quadratic action, and a larger class of
positive latent-integral actions, preserve conditional covariance
under an **operator** condition without a small trace assumption.

Suppose every linear tilt of a terminal observation X has covariance
at most S. Let a finite-dimensional auxiliary variable y have a
density proportional to exp(-U(y)), with Hessian at least D>0, and
couple it linearly through a map L. The actual action is

\[
 V(X)=\log\int e^{\langle y,LX\rangle}\rho_U(dy),\qquad
 q=\|D^{-1/2}LSL^*D^{-1/2}\|<1.
\]

The complete changed kernel, after every further real linear field,
has covariance at most

\[
 S_L=S+SL^*(D-LSL^*)^{-1}LS\preceq\frac{S}{1-q}.
\]

The proof uses the inverse *actual* auxiliary Hessian in the
Brascamp--Lieb variance inequality, followed by an order-preserving
Schur-complement calculation. Bounding the auxiliary Hessian only
by the scalar 1-q too early would lose this sharp matrix conclusion.
No log-concavity of the original discrete spin law is assumed.

For a positive semidefinite quadratic action
\(V(X)=\langle X,AX\rangle/2\), take \(L=A^{1/2}\) and D=I. Its complete retained
partition function is a Gaussian auxiliary integral. For disjoint
variance-normalized blocks, q is at most C k H_L/chi(r),
independently of the number of blocks. Thus **every** polynomial
block radius r=R^theta, 0<theta<1, admits a growing terminal period
with q tending to zero. This replaces MIA's theta>9/13 restriction
for covariance closure and exact-mean source reconstruction in
this more structured action class. It does not replace MIA's
vanishing-TV approximation by one tangent kernel: the auxiliary
and retained actions here remain exact and can be extensive.

## 2. The actual kernel premise

The physical base law is the original critical free nearest-neighbor
Ising state mu on Z^3. For P=L_0 Z^3, use its retained record tau
and the actual conditional kernel K^tau. We use L_0 for the spatial
period and L for the auxiliary coupling map below. The adopted
[RT18--RT23]/[HF13] premise is

\[
 \operatorname{Var}_{K_h^\tau}
       \sum_{x\notin P}a_x\sigma_x
       \le H_{L_0}\sum_{x\notin P}a_x^2
 \quad\hbox{for every signed finite }a
 \hbox{ and real microscopic field }h.
 \tag{AGA1}
\]

The constant is uniform in the record, finite hidden subgraph,
further pins and real fields. Its exploratory hidden-mass
dependencies are inherited without alteration. This is the signed
quadratic majorant obtained in RT from the row and column sums of
a nonnegative comparison kernel. It is not an assertion that the
Ding--Song--Sun entrywise comparison directly gives Loewner
comparison by the original physical covariance matrix.

Write a finite-dimensional linear observation as X, with retained
coordinates permitted to contribute a deterministic offset. Joint
coordinates consisting of finitely many block sums and the physical
Hilbert field of [STA1] are also allowed. At each fixed Ising mesh
that field is deterministically bounded in its Hilbert space, and
its dual fields have absolutely summable microscopic coefficients.
The abstract input used below is

\[
 \begin{split}
 F_h(p)&=\log K_h^\tau e^{\langle p,X\rangle},\qquad
 M_h(p)=\nabla F_h(p),\\
 C_h(p)&=D^2F_h(p)=\operatorname{Cov}_{(K_h^\tau)_p}(X),
 \qquad 0\preceq C_h(p)\preceq S
 \quad\hbox{for every real }p .
 \end{split}
 \tag{AGA2}
\]

S may be singular. For the physical Hilbert field it is trace
class. We first prove all matrix assertions in finite dimension.
Each scalar Hilbert-direction assertion subsequently involves
only that direction and the finitely many coupling directions,
so finite-dimensional projection proves the same operator bound.
Norm moments follow from the trace-class majorant. The original
terminal-kernel limit and the absolutely convergent source limit
then preserve the stated uniform inequalities. These limits do
not choose a new critical Gibbs state.

## 3. Positive latent-integral actions and the exact covariance theorem

Let E be the observation space, let L:E -> R^d be linear, and
let U be C^2 on R^d with

\[
 D^2U(y)\succeq D\succ0,
 \qquad
 \rho_U(dy)=Z_U^{-1}e^{-U(y)}dy,
 \qquad
 V(X)=\log\int e^{\langle y,LX\rangle}\rho_U(dy).
 \tag{AGA3}
\]

The lower quadratic bound on U makes Z_U and every linear
auxiliary Laplace transform finite. Affine terms in the physical
action can be absorbed into h or p and have no curvature cost.
Assume

\[
 B=D^{-1/2}LSL^*D^{-1/2},\qquad q=\|B\|<1.
 \tag{AGA4}
\]

Fix h and p for now and suppress tau. Tonelli gives the exact
augmented probability law

\[
 \begin{split}
 \mathbb P_p(dX,dy)
   &=\mathcal Z(p)^{-1}
       e^{\langle p+L^*y,X\rangle}K_h(dX)\rho_U(dy),\\
 \mathcal Z(p)
   &=\int e^{F_h(p+L^*y)}\rho_U(dy),\\
 \pi_p(dy)
   &=\mathcal Z(p)^{-1}e^{F_h(p+L^*y)}\rho_U(dy),\\
 \mathbb P_p(dX\mid y)&=(K_h)_{p+L^*y}(dX).
 \end{split}
 \tag{AGA5}
\]

The X marginal is exactly K_h tilted by V(X)+<p,X>.
It is not a replacement law. In particular all auxiliary fields
are retained when taking its covariance.

The posterior auxiliary potential is
W_p(y)=U(y)-F_h(p+L^*y). With C=C_h(p+L^*y),

\[
 D^2W_p(y)=D^2U(y)-LCL^*
       \succeq D-LSL^*
       =D^{1/2}(I-B)D^{1/2}\succ0.
 \tag{AGA6}
\]

This also proves integrability of AGA5 directly: the upper
quadratic growth bound for F_h and the lower quadratic bound
for U leave a positive quadratic form D-LSL*. Their linear
terms only shift the integrable Gaussian bound.

The Brascamp--Lieb variance inequality [BL], in the form of
[Bobkov--Ledoux, Proposition 2.1] or [CCL, (1.3)], states that
for a probability density proportional to exp(-W), with
positive Hessian,

\[
 \operatorname{Var}_{e^{-W}}g
 \le E_{e^{-W}}\langle\nabla g,(D^2W)^{-1}\nabla g\rangle.
 \tag{AGA7}
\]

We apply it to g_u(y)=<u,M_h(p+L*y)>. Its gradient is LCu.
These derivatives are bounded in y by AGA2. The auxiliary law
has Gaussian tails by AGA6, so cutoff approximation justifies
AGA7 when g_u is not compactly supported. Conditional covariance
and AGA7 yield

\[
 \begin{split}
 \operatorname{Var}_{K_h^{V+p}}\langle u,X\rangle
 &=E_{\pi_p}\langle u,Cu\rangle
      +\operatorname{Var}_{\pi_p}g_u\\
 &\le E_{\pi_p}
   \left\langle u,
     \left[C+CL^*(D-LCL^*)^{-1}LC\right]u\right\rangle .
 \end{split}
 \tag{AGA8}
\]

For the last step, AGA6 gives
(D^2U-LCL*)^{-1} <= (D-LCL*)^{-1}. This retains the
actual C inside both factors and inside the inverse.

Here is the matrix monotonicity needed next, including singular
C and S. For any 0<=C<=S define
R(C)=C+CL*(D-LCL*)^{-1}LC. Completing the square in y gives

\[
 \langle u,R(C)u\rangle
 =\sup_{y\in\mathbb R^d}
   \left\{\langle u+L^*y,C(u+L^*y)\rangle
                        -\langle y,Dy\rangle\right\}.
 \tag{AGA9}
\]

The function being maximized is strictly concave in y because
D-LCL*>0. Replacing C by S increases it pointwise, so
R(C)<=R(S). This proof uses neither commutation nor an inverse
of C or S. Thus AGA8 proves the announced theorem:

\[
 \boxed{\quad
 \operatorname{Cov}_{K_h^{\tau,V+p}}X
   \preceq S_L:=S+SL^*(D-LSL^*)^{-1}LS
   \preceq\frac{S}{1-q},
 \quad\hbox{for all }\tau,h,p .
 \quad}
 \tag{AGA10}
\]

To see the second inequality, set T=D^{-1/2}LS^{1/2}.
Then ||T||^2=q and
S_L=S^(1/2)[I+T*(I-TT*)^{-1}T]S^(1/2)
=S^(1/2)(I-T*T)^{-1}S^(1/2).
The covariance formula is sharp for a Gaussian base with
covariance S and a Gaussian auxiliary potential with Hessian D.

Every additional p has the same majorant because AGA2 holds
at all fields. Integrating the changed log-partition Hessian
therefore gives

\[
 K_h^{\tau,V}
    e^{\langle u,X-K_h^{\tau,V}X\rangle}
       \le e^{\langle u,S_Lu\rangle/2},\qquad
 K_h^{\tau,V}\|X-K_h^{\tau,V}X\|^a
       \le C_a(\operatorname{Tr}S_L)^{a/2}\quad(a>0).
 \tag{AGA11}
\]

The second estimate follows by the Gaussian quadratic-integral
argument used in [NMT5--NMT6], or by first taking finite
Hilbert projections. No factor depending on the auxiliary
dimension or on Tr(B) enters the covariance constant.

## 4. The retained action is a full auxiliary integral

Write mu(d tau,dX)=nu(d tau)K^tau(dX) and keep the action V
of AGA3 fixed. At every record its exact action and conditional
mean are

\[
 \begin{split}
 \mathcal A_\tau(p)
   &=\log\int e^{F_\tau(p+L^*y)}\rho_U(dy),\\
 n_\tau&=\nabla_p\mathcal A_\tau(0)
       =\int M_\tau(L^*y)\pi_{\tau,0}(dy),\\
 d\nu^{\mathcal A}(\tau)
   &=\frac{e^{\mathcal A_\tau(0)}}{\nu e^{\mathcal A(0)}}d\nu(\tau).
 \end{split}
 \tag{AGA12}
\]

These formulas include the complete original conditional partition
function F_tau. No determinant, interaction or boundary term has
been discarded. At fixed R a finite block action is bounded on
the actual Ising support, so the full normalizers exist. More
general record-dependent variants require their global
normalizers to be finite; covariance alone would not guarantee
that extra assertion.

The complete augmented law has the two exact disintegrations

\[
 \begin{split}
 \mu^V(d\tau,dX,dy)
  &=\frac{e^{\langle y,LX\rangle}}{\mu e^{V(X)}}
          \nu(d\tau)K^\tau(dX)\rho_U(dy)\\
  &=\nu^{\mathcal A}(d\tau)\,
          \pi_{\tau,0}(dy)\,(K^\tau)_{L^*y}(dX).
 \end{split}
 \tag{AGA13}
\]

The marginal on microscopic configurations is the specified
changed prior e^V mu/mu(e^V). The auxiliary variable is a
representation of this prior, not external observation noise
being sent to zero. In particular its strong log-concavity
does not make the retained law nu^A strongly log-concave or
prove any comparison of distinct critical priors.

## 5. Positive quadratic actions and the complete mode remainder

For A>=0 on a finite feature space take L=A^(1/2), D=I and
rho_U the standard Gaussian. The Gaussian integral gives

\[
 V(X)=\tfrac12\langle X,AX\rangle,\qquad
 q=\|A^{1/2}SA^{1/2}\|<1,
 \quad
 S_A=S+SA^{1/2}(I-A^{1/2}SA^{1/2})^{-1}A^{1/2}S.
 \tag{AGA14}
\]

If S is invertible then S_A=(S^{-1}-A)^{-1}; AGA14 remains
the definition without invertibility. For a quadratic action
on features TX of a larger observation, replace L by A^(1/2)T
in AGA10. Only TST* enters q, while all full-coordinate
covariances, including physical-field directions and cross
covariances, obey the corresponding S_L.

There is a useful exact connection with [STA]'s fixed point.
At source p the Gaussian auxiliary potential has a unique mode
g_* characterized by

\[
 g_*=A^{1/2}M(p+A^{1/2}g_*),\qquad
 T(p)=F(p+A^{1/2}g_*)-\tfrac12|g_*|^2.
 \tag{AGA15}
\]

The map on the right has Jacobian A^(1/2) C A^(1/2), of
norm at most q, so contraction gives existence, uniqueness
and measurable dependence on the record. With
m_*=M(p+A^(1/2)g_*), the relation g_*=A^(1/2)m_* shows
that T is exactly the quadratic self-consistent leading
action of [STA]. Shift the auxiliary integration variable
by g_* and define

\[
 E_p(w)=F(p+A^{1/2}g_*+A^{1/2}w)
        -F(p+A^{1/2}g_*)-\langle g_*,w\rangle .
 \tag{AGA16}
\]

Convexity of F and AGA2 give
0<=E_p(w)<=<w,A^(1/2)SA^(1/2)w>/2. The linear terms
cancel exactly in the Gaussian shift. Consequently

\[
 \begin{split}
 \mathcal A(p)&=T(p)+r(p),\qquad
 r(p)=\log\int e^{E_p(w)}\gamma_d(dw),\\
 0&\le r(p)\le
       -\tfrac12\log\det(I-A^{1/2}SA^{1/2})
       \le\frac{\operatorname{Tr}(AS)}{2(1-q)}.
 \end{split}
 \tag{AGA17}
\]

This is a bound on a remainder which may be large. The covariance
closure AGA10 does not need it to vanish. We do not replace
nu^A by nu^T when the trace is large, and we do not identify
the posterior auxiliary mean with its mode. The exact physical
conditional mean is n_tau in AGA12.

## 6. Complete physical-source reconstruction under the changed prior

Let f be a full physical direction and set t_f=<f,S_L f>.
Integrating AGA10 along p=s f gives, at every record,
0<=A_tau(f)-A_tau(0)-<f,n_tau><=t_f/2. Mixing with the
**exact** changed retained law yields

\[
 0\le
 \log\mu^V e^{\langle f,X\rangle}
       -\log\nu^{\mathcal A}e^{\langle f,n_\tau\rangle}
       \le\tfrac12t_f.
 \tag{AGA18}
\]

This assertion does not need a uniform bound on the unconditional
value of either log-MGF. It compares normalized generating
functions under one specified changed prior.

For clarity the full configuration source laws compare as well.
Let P_f be mu^V tilted by <f,X>, and let Q_f be the same
mu^V tilted by the record function <f,n_tau>, both with exact
normalizers. Under Q_f, eta=<f,X-n_tau> has mean zero, because a
record-only tilt preserves the conditional kernel. Moreover
P_f=exp(eta)Q_f/Q_f exp(eta). At each record put
\(k_\tau(s)=\log K^{\tau,V}e^{s\eta}\).
Then \(k_\tau'(0)=0\) and \(0\le k_\tau''(s)\le t_f\)
by the all-field version of AGA10. The conditional expectation
of eta under P_f is \(k_\tau'(1)\), which lies in \([0,t_f]\).
Mixing with P_f's exact retained marginal therefore gives
\(0\le E_{P_f}\eta\le t_f\), irrespective of how that marginal
differs from Q_f's. Thus

\[
 \begin{split}
 D_{\rm KL}(P_f\|Q_f)+D_{\rm KL}(Q_f\|P_f)
     &=E_{P_f}\eta-E_{Q_f}\eta\le t_f,\\
 \|P_f-Q_f\|_{\rm TV}&\le\min\{1,\sqrt{t_f/2}\}.
 \end{split}
 \tag{AGA19}
\]

TV is half the L1 density distance; Pinsker gives its displayed
bound. This proof does not require t_f<=1 and
does not compare different zero-source retained priors.
Adding the same record-only action to both models preserves
AGA18--AGA19 whenever the normalizers exist.

For a physical Hilbert coordinate X_phys, let S_phys be its
block in S. The induced block in S_L is at most
S_phys/(1-q), even when the action uses different features.
AGA11 and the joint coupling with tau prove

\[
 \left(E_{\mu^V}
     \|X_{\rm phys}-n_{\tau,\rm phys}\|^a\right)^{1/a}
       \le C_a\sqrt{\frac{\operatorname{Tr}S_{\rm phys}}{1-q}}
       \qquad(a>0).
 \tag{AGA20}
\]

For a>=1 this also bounds the Wasserstein-a distance of the
two field laws when their moments are finite, as they are at
every fixed original Ising mesh in this construction. The
coupling error alone does not supply uniform moments or
tightness of the changing unconditional laws.

## 7. Growing block networks: an operator budget independent of their count

Use the actual disjoint block coordinates from [MIA2--MIA5]:

\[
 \begin{split}
 Z_b&=W_r^{-1/2}\sum_{x\in B_b}\sigma_x,
 \qquad W_r\asymp r^3\chi(r),\qquad \chi(r)\ge c r^{4/3},\\
 S_B&=H_{L_0}\operatorname{diag}
              (|B_b\setminus P|/W_r)
       \preceq s_r I,\qquad
 s_r=H_{L_0}r^3/W_r\le C H_{L_0}r^{-4/3}.
 \end{split}
 \tag{AGA21}
\]

The susceptibility estimate is [PC]'s adopted repository
derivation; no new susceptibility exponent is asserted. There
are m comparable to (R/r)^3 blocks in an R-scale region. Their
actual covariance is not diagonal and their prior is not a
product law; S_B is only the uniform conditional majorant.

For any A_R>=0 with ||A_R||<=k, the actual action
V_R(Z)=<Z,A_R Z>/2 satisfies

\[
 q_R=\|A_R^{1/2}S_B A_R^{1/2}\|
       \le k s_r\le C k H_{L_0}r^{-4/3},\qquad
 \operatorname{Cov}_{K_h^{\tau,V_R}}Z
       \preceq\frac{S_B}{1-q_R}.
 \tag{AGA22}
\]

There is no factor m. Positive diagonal quadratics and positive
weighted sums of squared block differences are examples. Such
matrices can have signed off-diagonal entries; positivity here
means positive semidefinite as a quadratic form, not entrywise
positivity. At bounded block degree and bounded edge weights
their operator norms stay bounded independently of m. No
extension to arbitrary signed quadratic forms in Z follows
from this feature-space argument: \(Z_b^2\) is not constant,
so a diagonal shift changes this block action and cannot be
silently discarded. The companion [MPA] obtains a signed-block
extension by moving back to the underlying microscopic spins
and paying a different operator bound there.

A nonquadratic family follows from independent auxiliary
variables with

\[
 \rho_{d_0,\lambda}(dy)
  \propto\exp\{-d_0y^2/2-\lambda y^4\}\,dy,
 \qquad d_0>0,\quad\lambda\ge0,
 \qquad
 v(t)=\log\int e^{ty}\rho_{d_0,\lambda}(dy).
 \tag{AGA23}
\]

Here v is even and convex, with v''<=1/d_0 by AGA7 applied
to the linearly tilted auxiliary law. If C_R maps block
coordinates to a bounded-degree collection of vertex or edge
linear combinations, with ||C_R|| bounded, the action
V_R(Z)=sum_j v((C_R Z)_j) has the exact product auxiliary
representation AGA3. Its operator condition is
q_R<=s_r ||C_R||^2/d_0. The number of nonlinear terms can
diverge; their global gradient need not be bounded. A positive
quartic auxiliary potential generates this specific convex
log-Laplace action, not an arbitrary quartic physical action.

More generally, finitely many positive latent-integral layers
V_j can be stacked. With lower Hessians D_j and couplings L_j,
use the product auxiliary prior and the stacked map. The
nonzero eigenvalues in the combined budget are those of

\[
 S^{1/2}\left(\sum_jL_j^*D_j^{-1}L_j\right)S^{1/2}.
 \tag{AGA24}
\]

Thus the bound closes under addition within one operator
budget, without multiplying one trace-dependent loss per layer.
In the Gaussian subclass this is simply addition of the
positive matrices A_j. This is composition at a fixed actual
conditional kernel. It is not closure of an autonomous action
under spatial rescaling.

## 8. Full-real-scale schedules and the joint physical field

Fix any 0<theta<1 and r(R)=floor(R^theta). Choose L_j=2^j
and a finite increasing envelope W_j^* such that
W_j^*>=2^j+max_{i<=j}H_{L_i}. At every sufficiently large real
R select

\[
 j(R)=\max\{j:W_j^*\le R^{2\theta/3}\},\qquad
 L_0(R)=2^{j(R)}.
 \tag{AGA25}
\]

This is defined eventually and tends to infinity, since each
fixed-period constant is finite. It has H_{L_0}<=R^(2theta/3)
and L_0/r<=C R^(-theta/3). For any common k in AGA22,
or common ||C_R||^2/d_0 in AGA23,

\[
 \begin{split}
 q_R&\le CkR^{-2\theta/3}\longrightarrow0,
 \qquad m\asymp R^{3(1-\theta)}\longrightarrow\infty,\\
 D_X:=\operatorname{Tr}S_{\rm phys}
      &\le C H_{L_0}R^{-4/3}
       \le C R^{-(4-2\theta)/3},\\
 \|X_R-n_{\tau,\rm phys}\|_{L^a(\mu^{V_R};\mathcal E)}
      &\le C_a R^{-(2-\theta)/3}.
 \end{split}
 \tag{AGA26}
\]

The physical coordinate and D_X are those of [MIA22--MIA23]:
X_R=c_R sum_x sigma_x delta_(x/R), with c_R chosen from the
actual original critical reference-bump variance. Apply AGA10
to the full joint Gram majorant for (Z,X_R). The coupling L
acts only on Z, so the budget remains q_R from the block
majorant. The off-diagonal Gram blocks are kept. The bound on
D_X uses the same physical variance and Hilbert point-evaluation
input as MIA, not a new moment estimate for the changed law.

For any fixed real physical source ball, AGA18 gives
O(R^(-(4-2theta)/3)) normalized log-MGF error using the exact
changed retained mean and prior. AGA19 gives
O(R^(-(2-theta)/3)) full-configuration source TV and
O(R^(-(4-2theta)/3)) symmetric entropy. These are admissible
error schedules. They do not estimate H_L at a prescribed
polynomial period and they are not critical exponents.

The improvement over MIA's theta>9/13 threshold must be read
with its changed conclusion. MIA approximates the whole
action by a single tangent-reference law with vanishing TV.
Here the entire auxiliary integral and its retained action
are kept, and only the conditional covariance/noise and
physical-source reconstruction are controlled without a
small total trace. The two results are compatible.

## 9. Why a small operator does not justify deleting the auxiliary action

The abstract covariance premise alone does not imply
vanishing TV to one self-consistent linear kernel when
q is small but the trace is large. A finite product-spin
example makes this precise. This example diagnoses the
abstract interface; its base is not the critical 3D Ising
state and it is not a counterexample to the target problem.

Take 2n independent unbiased Ising spins, grouped in pairs,
with S=I under all real linear fields. On every pair use
A=kappa [[1,1],[1,1]], with 0<2kappa<1. The positive
quadratic action and operator budget are

\[
 V=\kappa n+\kappa\sum_{i=1}^n\sigma_{2i-1}\sigma_{2i},
 \qquad q=2\kappa,
 \qquad D_{\rm sym}(K^V,K)=n\kappa\tanh\kappa.
 \tag{AGA27}
\]

The unique self-consistent mode is zero and its linear
reference is the original product law K. The entropy
identity follows from the exact one-pair partition cosh(kappa).
If kappa=kappa_n tends to zero but n kappa_n^2 tends to
infinity, the sum of the pair products has mean zero under
K and n tanh(kappa_n) under K^V, with variance at most n
under either product law. Chebyshev applied at half this
mean difference proves TV(K^V,K) tends to one, even though
q_n tends to zero. The complete retained action in AGA12
and the integral in AGA17 therefore cannot be dropped on
the basis of AGA10.

This also separates uniform conditional covariance closure
from a critical-scale contraction. AGA10 may hold while a
large number of microscopic modes distinguish the full laws.

## 10. Boundary of the result and next use

The new action theorem applies to actual changes of the prior,
not merely to changes of an observation under a fixed prior.
For positive quadratic and uniformly convex latent-integral
actions it removes the count of active block modes from the
conditional covariance smallness condition. It admits a
growing, nonlinear and increasingly extensive mesoscopic
class while preserving every exact normalizer.

The generated critical action has not been represented by
these positive latent integrals. A bounded Hessian alone
does not furnish such a representation, and an arbitrary
signed multispin potential is outside the theorem. The
actual retained F_tau and nu^A may depend on the whole
retained configuration. Strong convexity of the auxiliary
posterior is an estimate conditional on that record, not
an autonomous spatial renormalization map.

The microscopic identity \(\sigma_x^2=1\) permits a different
diagonal-completion route for signed *pair* actions; the
companion [MPA] develops that original-spin application,
including signed block quadratic forms represented in the
microscopic coordinates. The identity does not hold for
standardized block squares. Neither
route supplies critical calibration, a transverse O1
margin, cross-prior macroscopic universality, or a same-model
scale-Cauchy estimate. Full convergence, the fixed pure-power
normalization, non-Gaussianity and conformal covariance of
the target remain open.

The immediate useful question is whether the actual evolving
critical action can be decomposed into an admissible positive
latent or microscopic-pair part and a separately controlled
remainder, while its retained critical law and thermal
response are tracked. AGA10 now gives a dimension-independent
conditional covariance interface once such a decomposition
is available; it does not supply the decomposition or remove
the thermal zero mode.

## Sources and lineage

The root guide and unit ENTRY were read in full. The actual
terminal premise is [RT]/[HF], inherited with its stated
exploratory dependencies. [STA] supplies the preceding
self-consistent trace-controlled interface, and [MIA]/[PC]
supply actual block normalization, susceptibility growth,
and the physical-field trace. Those proofs were not audited
again here.

The only additional public analytic input is the
Brascamp--Lieb variance inequality. Its exact inverse-Hessian
form was checked in the primary proof [Bobkov--Ledoux],
Proposition 2.1, and in [CCL], equation (1.3). The positive
Gaussian integral is evaluated directly in AGA14. AGA8--AGA10,
the complete retained representation, the increasing-block
application, and the distinction from tangent-kernel TV are
derived in this note.

[STA]: self-consistent-terminal-actions.md
[STA1]: self-consistent-terminal-actions.md
[MIA]: mesoscopic-interaction-actions.md
[MIA2--MIA5]: mesoscopic-interaction-actions.md
[MIA22--MIA23]: mesoscopic-interaction-actions.md
[MPA]: microscopic-pair-action-closure.md
[RT]: robust-terminal-kernels.md
[RT18--RT23]: robust-terminal-kernels.md
[HF]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-hidden-flow.md
[HF13]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-hidden-flow.md
[PC]: block-projection-closure.md
[NMT5--NMT6]: nonlinear-macroscopic-tilts.md
[BL]: https://doi.org/10.1016/0022-1236(76)90004-5
[Bobkov--Ledoux, Proposition 2.1]: https://www.math.univ-toulouse.fr/~ledoux/BrunnMinkowski.pdf
[Bobkov--Ledoux]: https://www.math.univ-toulouse.fr/~ledoux/BrunnMinkowski.pdf
[CCL, (1.3)]: https://arxiv.org/pdf/1106.0709
[CCL]: https://arxiv.org/pdf/1106.0709
