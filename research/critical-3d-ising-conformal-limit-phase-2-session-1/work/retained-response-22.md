# Gaussian parity and a quadratic source-response window

Twenty-third exploration batch for phase-2-session-1. Date: 2026-10-28 (America/Los_Angeles). Starting published main: 7650dbc0ddb3a30da3bbbcfeb27668dcecea7990. The root guide and unit ENTRY.md were read in full. This is an author exploration derivation, with no independent review or literature-priority claim.

## Outcome

The actual Gaussian output supplies a parity improvement that was not used in the preceding forest theorem. If the same weighted posterior covariance is bounded by the identity at every output, every even overlap observable satisfies a dimension-free quadratic response estimate:
\[
\boxed{\quad
\operatorname{Var}(E[f(q)\mid Y(t)])
\le (e^2-e)t^2e^{-2t}\operatorname{Var}(f),
\qquad 0\le t\le1.
\quad}
\]
The prior law is centrally symmetric and \(f(-q)=f(q)\). The covariance hypothesis concerns the actual posterior, not merely the prior allocation.

The proof uses the ordinary Gaussian output density, its explicit Hessian, an even-function Poincare inequality proved below, and the existing exact Gaussian filtering derivative. It does not need an estimate for a conditional quadratic-coordinate Gram matrix or for the mixed insertion profile excluded by IN5–IN7.

On a free forest, the required posterior covariance bound is already paid by FC6–FC14. Combining the new quadratic estimate with FT and the full-vertex reverse signal comparison removes the old restriction \(e^{2J_*}<2\). For every finite cap \(J_*<\infty\), every nonnegative original source, and the same original optimal full-vertex allocation,
\[
\boxed{\quad
\Delta_t^{\mathrm G}\ge \frac14tA_*,
\qquad
0<t\le
\frac{1}{1+4(e^2-e)(e^{2J_*}-1)}.
\quad}
\]
The time and coefficient are independent of the forest depth, size, degree, and collective spin covariance. The source and its original variance have not been changed.

The general interface is also useful on cyclic classes if their actual posterior covariance and full even-variance budgets are separately proved. Prior admissibility alone is not such a proof. No corresponding quadratic bound for the independent reveal experiment is claimed here.

## 1. The actual finite Gaussian experiment

Let \(\nu\) be a probability law on \(\{-1,1\}^n\) with
\(\nu(q)=\nu(-q)\). Coordinates with zero allocation can be retained or omitted. For a deterministic nonnegative vector \(u\), put
\[
v(q)=D_uq,\qquad
Y(t)=\sqrt t\,v(q)+Z,
\qquad Z\sim N(0,I_n),
\]
with \(Z\) independent of \(q\). Suppose that the actual posterior obeys
\[
\boxed{\quad
\operatorname{Cov}(v(q)\mid Y(t)=y)\preceq I_n
\quad\text{for every }y,\quad 0\le t\le1.
\quad}
\tag{QP1}
\]
The source observable \(f=f(q)\) is fixed, square integrable, and even:
\(f(-q)=f(q)\). Finite support makes \(f\) bounded. Set
\[
g_t(y)=E[f(q)\mid Y(t)=y],\qquad
V_f(t)=\operatorname{Var}(g_t(Y(t))).
\]
The variance and all conditional expectations belong to the actual joint law.

The inherited Gaussian filtering identity has a short direct proof in this setting. Couple the experiment through
\(dO(t)=v(q)\,dt+dW(t)\). Then
\[
dE_t f=\operatorname{Cov}_t(f,v)\cdot dB(t)
\]
for the innovation Brownian motion \(B\). Its quadratic variation gives
\[
V_f'(t)=E\|\operatorname{Cov}_t(f,v)\|_2^2.
\]
QP1 and conditional Hilbert-space Bessel give
\(\|\operatorname{Cov}_t(f,v)\|_2^2\le\operatorname{Var}_t(f)\).
Therefore
\[
V_f'(t)\le\operatorname{Var}(f)-V_f(t),
\qquad
V_f(t)\le(1-e^{-t})\operatorname{Var}(f)
\quad(0\le t\le1).
\tag{QP2}
\]
This argument does not use the evenness of \(f\). It is the general form of FC15–FC16. In the finite experiment the posterior functions are smooth, all relevant moments are finite, and the variance is continuous at both endpoints.

## 2. An even-function Poincare inequality

The required analytic lemma is stated and proved here so that no additional spectral theorem specific to an Ising model is being assumed.

**Lemma.** Let \(d\mu=Z^{-1}e^{-\Phi(y)}dy\) on \(\mathbb R^n\), with \(\Phi\) smooth and even, and
\(\nabla^2\Phi\succeq\rho I\) for a constant \(\rho>0\). Then every even function \(g\) in the Sobolev form domain satisfies
\[
\boxed{\quad
\operatorname{Var}_\mu(g)
\le\frac{1}{2\rho}E_\mu\|\nabla g\|_2^2.
\quad}
\tag{QP3}
\]
The usual unrestricted Poincare constant under this curvature assumption is \(1/\rho\). The factor two follows from parity.

**Proof.** Write
\(\mathcal L=\Delta-\nabla\Phi\cdot\nabla\).
First, the ordinary Poincare inequality follows from the associated diffusion. Under synchronous coupling its derivative flow \(J_s\) solves
\[
\frac d{ds}J_s=-\nabla^2\Phi(Y_s)J_s,
\qquad \|J_s\|_{\rm op}\le e^{-\rho s}.
\]
Thus the semigroup \(P_s\) obeys
\(\|\nabla P_s h\|^2\le e^{-2\rho s}P_s\|\nabla h\|^2\).
Integration of
\(\frac d{ds}E_\mu(P_s h)^2=-2E_\mu\|\nabla P_s h\|^2\),
using convergence to the mean, gives
\(\operatorname{Var}_\mu(h)\le\rho^{-1}E_\mu\|\nabla h\|^2\).
Strong convexity gives Gaussian tails and contraction of the diffusion, so these statements follow first for smooth functions and then by form closure.

For a smooth even mean-zero \(g\), solve
\(-\mathcal L\phi=g\), with \(E_\mu\phi=0\). One may take
\(\phi=\int_0^\infty P_sg\,ds\); the ordinary gap makes this well-defined in the form domain. Reflection commutes with \(\mathcal L\), so \(\phi\) is even. Diffusion regularization and cutoff approximation justify the following integration by parts:
\[
E_\mu(\mathcal L\phi)^2
=E_\mu\|\nabla^2\phi\|_{\rm HS}^2
+E_\mu\langle\nabla\phi,\nabla^2\Phi\,\nabla\phi\rangle.
\tag{QP4}
\]
Every component \(\partial_i\phi\) is odd, hence has zero \(\mu\)-mean. Applying the ordinary Poincare inequality to those components and summing gives
\[
E_\mu\|\nabla^2\phi\|_{\rm HS}^2
\ge\rho E_\mu\|\nabla\phi\|^2.
\]
Consequently QP4 implies
\[
E_\mu g^2\ge2\rho E_\mu\|\nabla\phi\|^2.
\tag{QP5}
\]
Finally,
\[
E_\mu g^2
=E_\mu\langle\nabla g,\nabla\phi\rangle
\le
\left(E_\mu\|\nabla g\|^2\right)^{1/2}
\left(\frac{E_\mu g^2}{2\rho}\right)^{1/2}.
\tag{QP6}
\]
Division, with the zero-variance case immediate, proves QP3. Approximation extends the conclusion to the full even form domain. \(\square\)

For the application below, \(\Phi\) is a quadratic potential minus the logarithm of a finite exponential sum. Its gradient is globally Lipschitz, its Hessian is bounded, and for \(t<1\) it is strongly convex. The semigroup, integration by parts, and form approximations used in the proof therefore apply directly.

## 3. Curvature of the actual output and backward integration

The squared norm of \(v(q)\) is the deterministic number \(\sum_i u_i^2\). Hence the actual output density is
\[
p_t(y)
=(2\pi)^{-n/2}
\exp\!\left(-\frac{|y|^2}{2}-\frac t2\sum_i u_i^2\right)
E_\nu e^{\sqrt t\,y\cdot v(q)}.
\]
Its negative logarithm \(\Phi_t=-\log p_t\) obeys
\[
\nabla^2\Phi_t(y)
=I-t\operatorname{Cov}(v(q)\mid Y(t)=y)
\succeq(1-t)I.
\tag{QP7}
\]
The covariance in QP7 is exactly the posterior from the same output. No reference-output density has been substituted.

Central symmetry of \(\nu\) makes \(p_t\) even. Evenness of \(f\) makes \(g_t\) even as well: change variables \(q\mapsto-q\) in its posterior numerator and denominator. Direct differentiation yields
\[
\nabla g_t(y)=\sqrt t\,\operatorname{Cov}(f,v\mid Y(t)=y).
\]
For \(0<t<1\), apply QP3 with curvature \(1-t\) to \(g_t-Ef\), and then use the exact filtering derivative:
\[
\boxed{\quad
V_f(t)
\le\frac{1}{2(1-t)}E\|\nabla g_t(Y(t))\|^2
=\frac{t}{2(1-t)}V_f'(t).
\quad}
\tag{QP8}
\]
This is a lower bound on the rate at which a positive even response must grow. Its useful upper bound is obtained by integrating **backward from a paid terminal time**, not by imposing an unjustified initial differential inequality.

Indeed QP8 says that
\(e^{2t}V_f(t)/t^2\) is nondecreasing on \((0,1)\). Therefore, for \(0<t\le T<1\),
\[
V_f(t)
\le\left(\frac tT\right)^2e^{2(T-t)}V_f(T).
\]
Continuity of the finite experiment permits \(T\uparrow1\), giving the general terminal-time estimate
\[
\boxed{\quad
V_f(t)\le
\left(\frac tT\right)^2e^{2(T-t)}V_f(T),
\qquad 0<t\le T\le1.
\quad}
\tag{QP9}
\]
This argument remains valid when a variance is zero; it uses monotonicity of the displayed product, without division by \(V_f\).

Combining QP9 at \(T=1\) with QP2 proves
\[
\boxed{\quad
V_f(t)
\le c_*t^2e^{-2t}\operatorname{Var}(f)
\le c_*t^2\operatorname{Var}(f),
\qquad
c_*=e^2-e,\quad 0\le t\le1.
\quad}
\tag{QP10}
\]
Other choices of \(T\) give the explicit constant
\((1-e^{-T})e^{2T}/T^2\) for \(t\le T\). No optimization of that scalar constant is needed for a fixed positive time.

The parity condition is essential: the posterior mean of an odd single spin has a nonzero first-order response at the origin. The lemma separates the actual odd and even channels rather than treating their response speeds as interchangeable.

## 4. A general source-dependent physical interface

Return to any finite zero-field ferromagnetic original graph, with two independent replicas, and fix the original nonnegative source
\[
X=\sum_xw_x\sigma_x,\quad
C=EX^2>0,\quad
q_i=\sigma_i\tau_i,\quad
m(q)=E[X^2/C\mid q],\quad
r(q)=E[XX'/C\mid q].
\]
Flipping the second replica sends \(q\) to \(-q\), preserves \(X^2\), and changes the sign of \(XX'\). Thus the actual overlap law is centrally symmetric, \(m\) is even, and \(r\) is odd.

Let
\[
K_{ij}=E[q_iq_j]=G_{ij}^2,\quad
h_i=(EX\sigma_i)^2/C,\quad
D_uKD_u\preceq I,\quad
A=\sum_i u_i^2h_i^2.
\]
Assume, in addition to prior admissibility, that QP1 is proved for this allocation and that the full even variance has a paid source-dependent bound
\[
\operatorname{Var}(m)\le BA
\quad\text{for a fixed }B\ge0.
\tag{QP11}
\]
QP10 and the original odd linear-projection bound yield
\[
\begin{aligned}
\operatorname{Var}(E[m\mid Y(t)])
&\le c_*B t^2e^{-2t}A,\\
E[E[r\mid Y(t)]^2]
&\ge\frac{t}{1+t}A.
\end{aligned}
\]
Therefore the same actual odd-minus-even difference obeys
\[
\boxed{\quad
\Delta_t^{\mathrm G}
\ge
\left[\frac{t}{1+t}-c_*B t^2e^{-2t}\right]A
\ge
\left[\frac{t}{1+t}-c_*B t^2\right]A.
\quad}
\tag{QP12}
\]
The second line holds for \(0\le t\le1\). If
\[
t_B=\frac{1}{1+4c_*B},
\]
then \(t_B\le1\) and \(c_*Bt\le1/4\) whenever \(0<t\le t_B\). Since \(1/(1+t)\ge1/2\), QP12 gives
\(\Delta_t^{\mathrm G}\ge tA/4\) throughout that interval, including \(B=0\).

The actual physical inequality \(\delta_X\ge\Delta_t^{\mathrm G}\) is the inherited GA interface. The theorem does not change the source, its variance, the coordinate set, or the allocation between its odd and even estimates.

## 5. Arbitrary finite coupling caps on forests

Suppose the original graph is a free forest, \(0\le J_e\le J_*<\infty\), and every original vertex is available. Set \(L=e^{2J_*}\).

FC6–FC14 prove QP1 for every original admissible allocation: the overlap is a forest pair-Ising law with squared edge correlations; every actual Gaussian likelihood adds fields; conditional Pearson correlations are bounded along each tree path. The full-vertex source-pair potential and exact diagonal optimizer in FC19–FC25 give
\[
\delta_X\le A_*,
\qquad
A_*=\max_{D_uKD_u\preceq I}\sum_i u_i^2h_i^2.
\]
FT13–FT22 give the full even-variance comparison. Together these yield
\[
\boxed{\quad
\operatorname{Var}(m)\le(L-1)\delta_X
\le(L-1)A_*.
\quad}
\tag{QP13}
\]
All hypotheses needed by QP11 are now paid, with \(B=L-1\). For the original optimizing allocation,
\[
\boxed{\quad
\operatorname{Var}(E[m\mid Y(t)])
\le c_*(L-1)t^2e^{-2t}A_*,
\qquad 0\le t\le1,
\quad}
\]
\[
\boxed{\quad
\Delta_t^{\mathrm G}\ge\frac14tA_*,
\qquad
0<t\le t_*:=
\frac{1}{1+4c_*(e^{2J_*}-1)}.
\quad}
\tag{QP14}
\]
There is no restriction \(L<2\). The cap remains finite and the allowed time depends on it. The constants have no dependence on the depth, cardinality, degree, or collective spin covariance.

This strengthens the first-order bound of FC27 and removes the weak-cap hypothesis from its Gaussian positive-window conclusion. It does not alter the independently proved reveal-channel statement FC30; an analogous quadratic reveal theorem has not been established here.

### A growing collective mode at every fixed nonzero coupling

The earlier FC32–FC34 family now works for every fixed \(0<\theta<1\), without requiring \(\theta<1/3\). Choose a fixed integer \(b\) with \(b\theta^2>1\), use the \(b\)-ary tree of depth \(R\), set \(J=\operatorname{arctanh}\theta\), and take the original source to be the sum of its leaf spins. The complete vertex set is available.

The original recurrence and root test from FC32–FC34 give
\[
A_{*,R}\ge a_{\theta,b}:=
\left[\frac{b\theta^2-1}{(b-1)\theta^2}\right]^2>0,
\qquad
\|G_{\mathcal T_R}\|_{\rm op}\longrightarrow\infty.
\]
At every fixed \(t\in(0,t_*]\), QP14 thus supplies
\[
\boxed{\quad
\Delta_{R,t}^{\mathrm G}\ge\frac14t\,a_{\theta,b}
\quad\text{for every depth }R.
\quad}
\tag{QP15}
\]
The maximum degree \(b+1\) is fixed. This structural family has a nonvanishing root source factor; it does not represent a compact critical cubic source whose individual factors all vanish. The new contribution here is the uniform actual quadratic response, including at strong fixed edge couplings.

## 6. Provenance and exact boundary

The full prior source normalization, Gaussian filtering derivative, physical comparison, and odd projection are inherited GA identities from the frozen [gaussian-allocation-observation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md). Their needed derivative and projection arguments are reproduced in [retained-response-21.md](retained-response-21.md), which was read in full for this continuation.

The arbitrary-field forest covariance bound, source-pair potential, exact optimal allocation, and missing-hub restriction are FC6–FC25 and FC35–FC37. The forest full-response theorem is FT13–FT22 of [overlap-source-16.md](overlap-source-16.md); its complete source-pair/path-covariance proof was read for this new application. No existing covariance theorem is independently re-audited here.

QP3 is an analytic parity lemma, with a complete diffusion/Poisson proof included above. QP7–QP10 use it on the actual Gaussian output and integrate backward from a paid positive terminal time. These steps are the new mechanism in this continuation. The general physical interface QP11–QP12 is shared with the root and signal contributors developing separately paid cyclic covariance and source-variance budgets; such joint use is proof development, not independent review.

Three limitations remain explicit. First, the prior allocation \(D_uKD_u\preceq I\) by itself does not imply QP1 on arbitrary overlap laws. Second, on a forest with a restricted observation set, the reverse comparison \(\delta_X\le A_*\) may fail; the exact hidden-hub family FC35–FC37 remains applicable. The quadratic contraction still holds for any admissible subset, but paying \(\operatorname{Var}(m)\le BA\) is a separate issue. Third, even a fixed positive window is not a compact-source signal floor in the critical cubic model.

No fixed pure-power amplitude, full real-spacing field limit, all Schwartz mixed moments, complete OS structure, or Möbius/SCT covariance follows from QP14. Those original quantities and quantifiers remain unchanged.
