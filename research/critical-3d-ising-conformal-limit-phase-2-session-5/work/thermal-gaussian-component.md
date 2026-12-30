# The actual-variance thermal energy has a conditionally Gaussian component

Date: 2026-10-28 (America/Los_Angeles). Eighth exploration batch, starting from main at
acebc241cb3cc1fc21336081b420549786dfc6c3. The complete unit ENTRY.md and
the repository guide were reread. These are forward author derivations;
no additional independent review or numerical test is claimed.

**Ninth-batch continuation.** [Weak-source local concentration](weak-source-local-concentration.md) proves source-uniform conditional-covariance self-averaging for the actual regular magnetic/thermal profile family from original critical uniqueness and small local perturbations. It requires no full-energy Laplace envelope. [The independent Gaussian source experiment](independent-gaussian-source-experiment.md) uses the relative covariance estimate to retain six independent local energy marks and compare the complete experiments. This pays the real-source replacement left conditional in Section 7 below, with a qualitative boundary-magnetization modulus; it does not improve the original zero-source rate or establish uniform unbounded energy moments.

## 1. Result and inherited scope

The preceding [thermal conditional reconstruction](thermal-conditional-reconstruction.md),
TR22--TR28, identifies a nondegenerate local contribution to the original
energy variance and proves exactly when the zero-source checkerboard
decoder may discard it. Here that contribution is identified in law.
At actual energy-variance normalization, it is asymptotically Gaussian
conditionally on the entire retained parity, with a quantitative error.
Consequently it is independent in the limit of every tight retained
record, including the conditional energy mean at the same normalization.
No thermal exponent or normalized energy Laplace bound is assumed.

Session 9's [contact Gaussian sector][cn] already proves the unconditional
Gaussian field limit for fixed local contact families, together with
analytic independence from specified slower sources. Its even-local
covariance estimate CN19 is inherited here. The additional point is
conditional factorization against **arbitrary bounded, mesh-dependent
retained records**. A variance-normalized conditional energy mean need
not satisfy CN8's slower-source condition. The argument below covers that
case because the checkerboard conditional kernel is an exact product.

The conclusion concerns a Gaussian summand of the energy, not a Gaussian
law for the complete energy. The retained component can have an
unidentified law. Real physical sources require a further distinction:
the random conditional variance may always be kept as a local quadratic
source correction, but replacing it by its zero-source average inside an
unbounded source weight requires a separately paid envelope. Section 7
makes both statements precise.

## 2. Original energy and the checkerboard residual

Let \(\mu\) be the prescribed critical, zero-field, nearest-neighbor
infinite-volume free Ising state on \(\mathbb Z^3\). Retain one parity
\(E\), erase the other parity \(O\), and write
\(\mathcal F_E=\sigma(\sigma_y:y\in E)\), \(\tau=\sigma_E\).
Given \(\mathcal F_E\), the odd spins are independent, with

\[
H_x(\tau)=\beta_c\sum_{y\sim x}\tau_y,\qquad
m_x(\tau)=\tanh H_x(\tau),\qquad
q_x(\tau)=\operatorname{sech}^2H_x(\tau).
\tag{TG1}
\]

Put \(q_*=\operatorname{sech}^2(6\beta_c)>0\). Thus
\(q_*\le q_x\le1\) for every retained record.

For a finitely supported, signed edge profile \(a=(a_e)\), set

\[
\begin{split}
E_a&=\sum_ea_e\sigma_{e_-}\sigma_{e_+},&
\sigma_a^2&=\operatorname{Var}_\mu E_a,\\
A_x(a,\tau)&=\sum_{y\sim x}a_{\{x,y\}}\tau_y,&
\overline E_a&=E_\mu[E_a\mid\mathcal F_E].
\end{split}
\tag{TG2}
\]

Every edge has exactly one endpoint in \(O\). Therefore, exactly,

\[
E_a-\overline E_a
=\sum_{x\in O}A_x(a,\tau)(\sigma_x-m_x).
\tag{TG3}
\]

The following signed-profile bounds are already TR22--TR23:

\[
\begin{split}
U_a&:=E_\mu\operatorname{Var}(E_a\mid\mathcal F_E)
   =E_\mu\sum_{x\in O}q_xA_x^2,\\
q_*^2\|a\|_2^2&\le U_a\le6\|a\|_2^2,\qquad
\sigma_a^2=\operatorname{Var}(\overline E_a)+U_a
              \ge q_*^2\|a\|_2^2.
\end{split}
\tag{TG4}
\]

In particular the lower bound does not use nonnegative edge coefficients.
Its elementary source is worth retaining: first bound \(q_x\) below by
\(q_*\), then condition the six neighbors of \(x\) on all other spins.
They contain no mutual nearest-neighbor edges, so their conditional
variances are at least \(q_*\), and a signed linear combination has
conditional variance at least \(q_*\) times its squared coefficient sum.

### 2.1. Macroscopic profiles and quantitative budgets

Fix a nonzero vector profile
\(f=(f_1,f_2,f_3)\in C_c^1(\mathbb R^3;\mathbb R^3)\), and assign each
positively oriented original edge its own coefficient

\[
a_R(\{x,x+e_k\})=f_k(x/R),\qquad
\sigma_R^2=\operatorname{Var}_\mu E_{a_R},\qquad
X_R=\frac{E_{a_R}-E_\mu E_{a_R}}{\sigma_R}.
\tag{TG5}
\]

All sufficiently large real \(R\) are allowed. Define the retained
conditional mean and residual by

\[
M_R=E_\mu[X_R\mid\mathcal F_E],\qquad
\eta_R=X_R-M_R
      =\sum_{x\in O}c_{R,x}(\tau)(\sigma_x-m_x),\qquad
c_{R,x}=A_x(a_R,\tau)/\sigma_R.
\tag{TG6}
\]

The Riemann sum for \(\|a_R\|_2^2\), together with TG4, gives
\(\sigma_R^2\ge c_fR^3\). Uniformly in \(\tau\),

\[
\begin{split}
b_R&:=\sup_{\tau,x}|c_{R,x}|\le C_f/\sigma_R,\\
S_R&:=\sup_\tau\sum_xc_{R,x}^2
       \le C_fR^3/\sigma_R^2\le C_f,\\
T_R&:=\sup_\tau\sum_x|c_{R,x}|^3
       \le C_fR^3/\sigma_R^3=O(R^{-3/2}).
\end{split}
\tag{TG7}
\]

Here and below constants may depend on the fixed profile. No assertion
that \(\sigma_R^2\) is asymptotic to a power of \(R\) is used.

Let the conditional variance and its original-state mean be

\[
V_R(\tau)=\sum_xq_xc_{R,x}^2,\qquad
\theta_R=E_\mu V_R=U_{a_R}/\sigma_R^2.
\tag{TG8}
\]

Then \(0\le V_R\le S_R\), \(0<\theta_R\le1\), and
\(\operatorname{Var}M_R=1-\theta_R\), exactly.

## 3. Conditional variance self-averages at the original normalization

The inherited local-even covariance envelope, session 9 EC29, states that
for any two fixed bounded local even records \(F,G\), there are a fixed
finite offset set \(D\) and a finite constant such that

\[
|\operatorname{Cov}_\mu(F_0,G_z)|
\le C_{F,G}\sum_{d\in D}G_{\rm spin}(z+d)^2,\qquad
G_{\rm spin}(z)=E_\mu(\sigma_0\sigma_z)
                    \le\frac C{1+|z|}.
\tag{TG9}
\]

This is the input behind CN19, not a new inequality asserted here.
It includes coincident labels and bounded periodic masks.

Expand
\[
q_xA_x^2
=\sum_{y,z\sim x}a_{\{x,y\}}a_{\{x,z\}}\,
      q_x\tau_y\tau_z.
\]
There are only 36 local record types. Each \(q_x\tau_y\tau_z\) is even
and is supported on the same six-neighbor star. The deterministic
coefficients are uniformly bounded and supported on \(O(R^3)\) sites
inside a fixed multiple of an \(R\)-cube. Summing TG9 over one displacement
costs \(\sum_{|z|\le CR}(1+|z|)^{-2}=O(R)\). Summing over the first site
costs \(O(R^3)\). Hence

\[
\boxed{\quad
\|V_R-\theta_R\|_{L^2(\mu)}
\le C_f\frac{R^2}{\sigma_R^2}
\le \frac{C_f}{R}.
\quad}
\tag{TG10}
\]

This proof does not freeze the six original edge coefficients to a common
value. Bounded profiles on a fixed macroscopic support suffice for TG10.
Smoothness will be used later to identify the limiting covariance density.

The fluctuation estimate is under the original zero-source law. Its use
under a physical source law is not automatic; Section 7 records the
necessary distinction.

## 4. A quantitative conditional Gaussian theorem

### 4.1. Uniform conditional generating functions

For a complex parameter \(z\) in a fixed disk, the exact product kernel gives

\[
\begin{split}
\mathcal M_R(z,\tau)
&:=E_\mu[e^{z\eta_R}\mid\mathcal F_E]\\
&=\prod_{x\in O}
e^{-zc_{R,x}m_x}
\frac{\cosh(H_x+zc_{R,x})}{\cosh H_x}.
\end{split}
\tag{TG11}
\]

Let \(L(w)=\log\cosh w\), using the branch continued from the real point
\(H_x\). For every fixed \(T\), TG7 ensures
\(|\operatorname{Im}(zc_{R,x})|\le\pi/4\) when \(|z|\le T\) and \(R\)
is sufficiently large. In that strip, with bounded real part, the first
three derivatives of \(L\) are uniformly bounded. Taylor expansion about
\(H_x\) gives

\[
\boxed{\quad
\log\mathcal M_R(z,\tau)
  =\frac{z^2}{2}V_R(\tau)+\mathcal R_R(z,\tau),
\qquad
\sup_{\tau,\,|z|\le T}|\mathcal R_R(z,\tau)|
  \le C_TT_R .
\quad}
\tag{TG12}
\]

At real \(z=u\), no complex-strip restriction is needed and
\(|L'''|\le2\) gives the explicit bound
\(|\mathcal R_R(u,\tau)|\le |u|^3T_R/3\).

The uniform bound \(V_R\le S_R\le C_f\) implies, after exponentiation,

\[
\sup_{\tau,\,|z|\le T}
\left|\mathcal M_R(z,\tau)-e^{z^2V_R(\tau)/2}\right|
\le C_TT_R.
\tag{TG13}
\]

The map \(v\mapsto e^{z^2v/2}\) is uniformly Lipschitz on the bounded
variance interval, for \(z\) in a fixed disk. Combining TG10 and TG13 yields

\[
\boxed{\quad
\sup_{|z|\le T}
\left\|\mathcal M_R(z,\cdot)-e^{z^2\theta_R/2}\right\|_2
\le C_T\left(\frac{R^3}{\sigma_R^3}
                   +\frac{R^2}{\sigma_R^2}\right)
 =O_T(R^{-1}).
\quad}
\tag{TG14}
\]

This is a conditional statement in \(L^2\) of the full retained parity.
It is stronger than an unconditional central limit theorem.

### 4.2. Arbitrary retained records

For every possibly \(R\)-dependent, complex, \(\mathcal F_E\)-measurable
random variable \(B_R\) with \(|B_R|\le1\),

\[
\boxed{\quad
\sup_{|z|\le T}
\left|
E_\mu[B_Re^{z\eta_R}]
    -E_\mu B_R\,e^{z^2\theta_R/2}
\right|
\le C_T\left(\frac{R^3}{\sigma_R^3}
                   +\frac{R^2}{\sigma_R^2}\right).
\quad}
\tag{TG15}
\]

There is no support-size restriction, locality restriction, slow-source
condition, or regularity assumption on \(B_R\). In particular one may take
\(B_R=e^{isM_R}\), or any bounded function of several conditional energy
means, predictors, or retained-field observables.

On a smaller complex disk, Cauchy's formula applied to TG14 proves the
same \(L^2\) error for every fixed derivative. At the origin this gives

\[
\left\|
E_\mu[\eta_R^j\mid\mathcal F_E]
   -E[(\sqrt{\theta_R}Z)^j]
\right\|_2
\le C_j\left(\frac{R^3}{\sigma_R^3}
                   +\frac{R^2}{\sigma_R^2}\right),
\qquad Z\sim N(0,1).
\tag{TG16}
\]

The conditional product bound
\(E[e^{u\eta_R}\mid\mathcal F_E]\le e^{u^2S_R/2}\) also gives uniform
residual exponential moments on every fixed real source interval.
These are residual moments, not a new envelope for the full energy \(X_R\).

### 4.3. Finite vectors

For a fixed finite family of nonzero smooth edge profiles \(f^1,\ldots,f^p\),
normalize each energy by its own actual standard deviation
\(\sigma_{j,R}\). Write \(X_R=M_R+\eta_R\) in vector form, and put

\[
c_{R,x}=
\left(\frac{A_x(a_R^1)}{\sigma_{1,R}},\ldots,
      \frac{A_x(a_R^p)}{\sigma_{p,R}}\right),\quad
V_R=\sum_xq_xc_{R,x}c_{R,x}^{\mathsf T},\quad
\Theta_R=E_\mu V_R.
\tag{TG17}
\]

All preceding arguments apply with \(zc_{R,x}\) replaced by
\(z^{\mathsf T}c_{R,x}\). Entrywise, the centered conditional covariance
has \(L^2\) norm at most \(CR^2/(\sigma_{i,R}\sigma_{j,R})\le C/R\).
Also \(\sum_x\|c_{R,x}\|^3\le CR^{-3/2}\) and
\(\sup_\tau\sum_x\|c_{R,x}\|^2\le C\). Thus

\[
\sup_{\|z\|\le T}
\left\|E_\mu[e^{z^{\mathsf T}\eta_R}\mid\mathcal F_E]
             -e^{z^{\mathsf T}\Theta_Rz/2}\right\|_2
\le C_TR^{-1}.
\tag{TG18}
\]

The same factorization against arbitrary bounded retained records and the
same fixed-order derivative conclusion hold. No invertibility of
\(\Theta_R\) is required.

## 5. The Gaussian summand and the full directional contact field

### 5.1. Actual-variance subsequential decomposition

In the scalar case, take any subsequence along which
\(\theta_R\to\theta\in[0,1]\) and
\((Y_R,M_R)\) converges in law, where \(Y_R\) is any tight
\(\mathcal F_E\)-measurable record with values in a Polish space.
The pair \((M_R,\eta_R)\) is automatically tight because each has variance
at most one. Taking \(z=it\) in TG15 identifies every joint limit:

\[
\boxed{\qquad
(Y_R,M_R,\eta_R,X_R)
\ \Longrightarrow\
(Y,M,\sqrt\theta Z,M+\sqrt\theta Z),
\qquad Z\ \hbox{independent of }(Y,M).
\qquad}
\tag{TG19}
\]

One way to see the independence without an informal interchange of limits
is to take \(B_R=b(Y_R,M_R)\) for bounded continuous \(b\), use TG15, and
pass to a joint subsequence. Its conditional characteristic function is
the deterministic Gaussian characteristic function for every \(t\).

For a finite vector, replace \(\theta\) by any subsequential matrix limit
\(\Theta_R\to\Theta\) and \(\sqrt\theta Z\) by \(G_\Theta\sim N(0,\Theta)\).
The vector \(M_R\) is tight coordinatewise by conditional contraction in
\(L^2\). This yields

\[
(Y_R,M_R,\eta_R,X_R)
\Longrightarrow(Y,M,G_\Theta,M+G_\Theta),
\qquad G_\Theta\perp(Y,M).
\tag{TG20}
\]

No convergence of second moments of \(M_R\) is inferred from weak
convergence alone. In the scalar case the limiting retained variance is
at most \(1-\theta\); equality needs uniform integrability. If
\(\theta=1\), however, \(E M_R^2=1-\theta_R\to0\), and the complete
normalized energy converges to a standard Gaussian. If \(\theta>0\),
every such limit has a nonzero Gaussian convolution factor. This neither
proves nor excludes a non-Gaussian retained summand.

### 5.2. Explicit directional white-noise covariance

For vector Schwartz tests \(f=(f_1,f_2,f_3)\), define the volume-normalized
residual field

\[
W_R(f)=R^{-3/2}
\sum_{x\in\mathbb Z^3}\sum_{k=1}^3 f_k(x/R)
\left\{\sigma_x\sigma_{x+e_k}
 -E_\mu[\sigma_x\sigma_{x+e_k}\mid\mathcal F_E]\right\}.
\tag{TG21}
\]

The sums converge absolutely at fixed \(R\). For \(x\in O\), its exact
conditional coefficient is

\[
A_{R,x}(f)
=\sum_{k=1}^3
\left[f_k(x/R)\tau_{x+e_k}
      +f_k((x-e_k)/R)\tau_{x-e_k}\right].
\tag{TG22}
\]

For identifying the continuum covariance only, replace this coefficient
by
\(\widetilde A_{R,x}(f)=
\sum_kf_k(x/R)(\tau_{x+e_k}+\tau_{x-e_k})\).
This is a one-lattice-step profile shift, with its cost paid:
conditional independence and the mean-value bound give

\[
\|W_R(f)-\widetilde W_R(f)\|_2
\le C_fR^{-1}.
\tag{TG23}
\]

Indeed its squared coefficient sum is \(O(R)\), and the factor \(R^{-3}\)
in the variance makes the resulting variance \(O(R^{-2})\).
The same conditional bounded-sum estimate gives every fixed \(L^p\)
version of TG23. This does not pay a growing-block profile replacement.

At a reference vertex, write
\(S_k=\sigma_{e_k}+\sigma_{-e_k}\) and
\(q=\operatorname{sech}^2(\beta_c\sum_{y\sim0}\sigma_y)\).
Translation invariance defines the deterministic matrix

\[
\boxed{\qquad
\mathsf C_{k\ell}
=\frac12 E_\mu[qS_kS_\ell].
\qquad}
\tag{TG24}
\]

The factor \(1/2\) is the erased checkerboard parity's site density.
For any \(v\in\mathbb R^3\), neighbor conditioning as in TG4 gives

\[
\begin{split}
v^{\mathsf T}\mathsf C v
&=\frac12 E_\mu\left[q\left(\sum_kv_kS_k\right)^2\right]\\
&\ge\frac{q_*}{2}
  E_\mu\operatorname{Var}\left(\sum_kv_kS_k
                    \,\middle|\,\sigma_{N(0)^c}\right)
\ge q_*^2|v|^2.
\end{split}
\]

The deterministic Cauchy--Schwarz bound gives the corresponding upper
bound. Therefore

\[
\boxed{\qquad q_*^2 I_3\ \preceq\ \mathsf C\ \preceq\ 6I_3.\qquad}
\tag{TG25}
\]

This identifies a strictly positive covariance on every directional
energy combination, including signed anisotropic combinations. It does
not assume positivity of off-diagonal entries of \(\mathsf C\).

Periodic Riemann sums, TG22--TG23, and the same local-even covariance
estimate as TG10 give, for fixed \(f,g\),

\[
\begin{split}
E_\mu[W_R(f)W_R(g)]
  &=\int_{\mathbb R^3}f(z)^{\mathsf T}\mathsf Cg(z)\,dz+O_{f,g}(R^{-1}),\\
\left\|
E_\mu[W_R(f)W_R(g)\mid\mathcal F_E]
-\int f^{\mathsf T}\mathsf Cg
\right\|_2&\le C_{f,g}R^{-1}.
\end{split}
\tag{TG26}
\]

For Schwartz tests, the displacement sum is handled by their decay,
exactly as in EC33/CN19. There are still only finitely many local record
types. Applying the conditional expansion to any finite family of tests
identifies its limiting conditional characteristic functional as that
of vector white noise with covariance matrix \(\mathsf C\).

For completeness, tightness of the full residual field is paid by the
exact conditional variance estimate

\[
E_\mu|W_R(f)|^2
\le 6R^{-3}\sum_{x,k}|f_k(x/R)|^2
\le C\,p_s(f)^2
\tag{TG27}
\]

for a fixed Schwartz seminorm \(p_s\), uniformly for \(R\ge1\).
Expand in the Hermite basis, choose a sufficiently negative weighted
Hilbert norm so that the expected squared norm is uniformly finite, and
use its compact embedding into a slightly weaker space. This is the
same established negative-Hermite-space argument used in CN's full-field
statement; the displayed estimate supplies its hypothesis here.

Consequently \(W_R\) converges as a vector tempered distribution to
white noise \(W_{\mathsf C}\). More strongly, for any tight
\(\mathcal F_E\)-measurable record \(Y_R\), including a retained random
distribution, every joint subsequential limit is

\[
\boxed{\qquad
(Y_R,W_R)\Longrightarrow(Y,W_{\mathsf C}),
\qquad W_{\mathsf C}\ \hbox{independent of }Y.
\qquad}
\tag{TG28}
\]

The finite-dimensional conditional characteristic functional identifies
the product law, and TG27 supplies full-field tightness. This is the
conditional enhancement of the already known fixed-contact white-noise
limit.

### 5.3. How much Gaussian mass survives actual normalization?

For the fixed profile in TG5, let
\[
\mathcal Q(f)=\int f(z)^{\mathsf T}\mathsf C f(z)\,dz>0,
\qquad \kappa_R=\sigma_R^2/R^3.
\]
Equations TG21 and TG26 give

\[
\boxed{\qquad
\frac{U_{a_R}}{R^3}=\mathcal Q(f)+O_f(R^{-1}),\qquad
\theta_R=\frac{\mathcal Q(f)}{\kappa_R}
           +O_f\!\left(\frac{R^2}{\sigma_R^2}\right).
\qquad}
\tag{TG29}
\]

Thus along every subsequence with
\(\kappa_R\to\kappa\in(0,\infty]\),
the Gaussian summand in TG19 has variance
\(\theta=\mathcal Q(f)/\kappa\), with \(1/\infty=0\).
The lower bound in TG25 makes this variance strictly positive whenever
the energy variance stays of volume order along that subsequence.
If \(\kappa_R\to\infty\), the local Gaussian component vanishes and the
conditional mean carries the entire normalized energy in \(L^2\).
This is the distributional meaning of TR's reconstruction criterion.

For a whole energy field normalized by one reference standard deviation,
the residual field is
\((R^{3/2}/\sigma_R)W_R\), so its subsequential covariance is also explicit.
Tightness of the corresponding complete energy field does not follow
merely from normalization of one test. A full-field decomposition of the
complete thermal field therefore requires that additional tightness
input. The scalar and finitely many separately normalized coordinates in
TG19--TG20 need no such assumption.

## 6. Joint separation from the original magnetic field

For the cube magnetic variance in this section, take integer scales \(R\).
The preceding thermal statements retain their all-real-scale scope.

Use this unit's original magnetic normalization
\(b_R^{\rm mag}=V_{\rm mag}(R)^{-1/2}\) and set

\[
\Phi_R(g)=b_R^{\rm mag}\sum_xg(x/R)\sigma_x,\qquad
\overline\Phi_R(g)=E_\mu[\Phi_R(g)\mid\mathcal F_E].
\]

The same conditional product kernel, now for a linear magnetic source,
gives

\[
\|\Phi_R(g)-\overline\Phi_R(g)\|_2^2
\le C_g\frac{R^3}{V_{\rm mag}(R)}
\le C_gR^{-4/3}.
\tag{TG30}
\]

The last inequality is the established original-model lower bound FE20,
\(V_{\rm mag}(R)\ge cR^{13/3}\). The conditional residual also has all
fixed moment bounds at this same \(R^{-2/3}\) scale.

Because \(\overline\Phi_R\) is retained-measurable, it can be included in
the arbitrary record \(Y_R\) of TG19, TG20, or TG28. Replacing it by
\(\Phi_R\) in bounded Lipschitz finite-dimensional probes costs
\(O(R^{-2/3})\). Therefore every joint subsequential limit has the form

\[
\boxed{\qquad
(\Phi_R,M_R,\eta_R,X_R)
\Longrightarrow(\Phi,M,G_\Theta,M+G_\Theta),
\qquad G_\Theta\ \hbox{independent of }(\Phi,M).
\qquad}
\tag{TG31}
\]

The analogous statement holds for the full directional contact field.
The Gaussian energy contact need not be independent of every original
spin observable at finite \(R\); it is independent of the limiting
retained observables, and the displayed magnetic replacement pays its
application to the original magnetic field.

No uniform moment conclusion for the full thermal field is inferred
from this weak joint statement. Where a separately established energy
Laplace envelope is available, the usual uniform-integrability argument
also passes the corresponding fixed mixed moments.

## 7. Real physical sources: retain the local quadratic correction

### 7.1. A source-independent Gaussian emission and its actual prior

Keep the exact \(M_R(\tau)\) and \(V_R(\tau)\) from TG6 and TG8. Let
\(\nu\) be the actual zero-source retained marginal. Compare the original
physical scalar energy family

\[
P_R^u(d\sigma)=Z_R(u)^{-1}e^{uX_R(\sigma)}\mu(d\sigma)
\]

with the following source-independent Gaussian augmentation:
sample \(\tau\sim\nu\), then sample
\(\eta_R^G\mid\tau\sim N(0,V_R(\tau))\), and observe
\(X_R^G=M_R(\tau)+\eta_R^G\). Tilt this joint base law by
\(e^{uX_R^G}\). Its normalizer and retained prior are

\[
\begin{split}
Z_R^G(u)&=E_\nu\exp\left\{uM_R+\frac{u^2}{2}V_R\right\},\\
\nu_R^{G,u}(d\tau)
&=\frac{\exp\{uM_R(\tau)+u^2V_R(\tau)/2\}}
        {Z_R^G(u)}\,\nu(d\tau),\\
\eta_R^G\mid(\tau,u)&\sim N(uV_R(\tau),V_R(\tau)).
\end{split}
\tag{TG32}
\]

This is the natural source reweighting of one fixed joint base law. In
particular the retained prior does not remain \(\nu\) after a source is
applied.

The original source prior is obtained by replacing \(u^2V_R/2\) by
\(\log\mathcal M_R(u,\tau)\). Therefore the recordwise real Taylor bound
TG12 immediately gives, uniformly for \(|u|\le U\),

\[
\boxed{\quad
\left|\log\frac{Z_R(u)}{Z_R^G(u)}\right|
\le\delta_R,\qquad
\delta_R=\frac{U^3}{3}T_R=O_U(R^{-3/2}).
\quad}
\tag{TG33}
\]

No uniform bound on either normalizer is needed: this is a relative
bound before integrating over the possibly strongly reweighted prior.

Let \(r_u(\tau)=\log\mathcal M_R(u,\tau)-u^2V_R(\tau)/2\).
The actual retained prior is the tilt of \(\nu_R^{G,u}\) by \(e^{r_u}\),
and \(|r_u|\le\delta_R\). Interpolate this bounded tilt with parameter
\(s\in[0,1]\). The derivative of its mean \(r_u\) is its variance, at most
\(\delta_R^2\). Hence

\[
D_{\rm sym}(\nu_R^{u},\nu_R^{G,u})
=\int_0^1\operatorname{Var}_{\nu_{R,s}^{u}}(r_u)\,ds
\le\delta_R^2.
\tag{TG34}
\]

The same formulas hold for a fixed finite vector of energy sources,
with \(uM_R\), \(u^2V_R/2\) replaced by
\(u^{\mathsf T}M_R\), \(u^{\mathsf T}V_Ru/2\), and with
\(\delta_R\le C_U\sup_\tau\sum_x\|c_{R,x}\|^3\).

Both \(M_R\) and \(V_R\) are sums of fixed-range local functions of the
retained parity. The strong zero-source retained action is the exact
one from TR6,
\(-\sum_{x\in O}\log[2\cosh H_x(\tau)]\).
If desired, the Gaussian augmentation can be realized by independent
standard Gaussian marks \(Z_x\), using
\(\eta_R^G=\sum_xc_{R,x}\sqrt{q_x}Z_x\).
Its integrated source correction is exactly the local sum
\(\frac12\sum_xq_x(u^{\mathsf T}c_{R,x})^2\).
No zero-source action term is discarded.

The companion [conditional Gaussian source experiment](conditional-gaussian-source-experiment.md)
handles the stronger smoothed output-density and reconstruction
comparison. It retains this same random conditional covariance and
source-dependent prior. The present note does not replace a discrete
spin or energy law by a continuous Gaussian law in total variation
without the observation and reconstruction steps supplied there.

### 7.2. When the random variance can be replaced under a real source

The unconditional \(L^2\) estimate TG10 alone does not give concentration
of \(V_R\) under an arbitrary exponentially tilted retained prior.
For any normalized nonnegative retained density \(w_R\),
the actual consequence is

\[
\left|
E_\nu[w_R\mathcal M_R(z,\tau)]-e^{z^2\theta_R/2}
\right|
\le C_T\left[T_R+\|w_R\|_2
                        \|V_R-\theta_R\|_2\right],
\qquad |z|\le T.
\tag{TG35}
\]

Thus an \(L^2\) bound on the source density is a sufficient paid input.
For example, for the conditional-mean thermal tilt
\[
w_R^u=\frac{e^{uM_R}}{E_\nu e^{uM_R}},
\]
centering gives \(E_\nu e^{uM_R}\ge1\), and conditional Jensen gives

\[
\|w_R^u\|_2
\le(E_\nu e^{2uM_R})^{1/2}
\le(E_\mu e^{2uX_R})^{1/2}.
\tag{TG36}
\]

A uniform original energy Laplace envelope at the doubled source
therefore pays TG35. The actual physical retained prior has the
additional factor \(\mathcal M_R(u,\tau)\), uniformly bounded on fixed
source intervals by TG7, so the same premise pays its \(L^2\) density.
The actual-response criterion in
[thermal variance source budget](thermal-variance-source-budget.md)
is one possible source of such an envelope; it is not assumed here.

With this separately paid premise, uniformly on fixed real \(u\)-boxes
and bounded complex \(z\)-boxes, TG14 gives the sourced factorization

\[
\begin{split}
&E_{P_R^u}[B_Re^{z\eta_R}]\\
&\qquad=
\frac{E_\nu[B_Re^{uM_R}]}{E_\nu e^{uM_R}}\,
\exp\left\{zu\theta_R+\frac{z^2}{2}\theta_R\right\}
+O_{U,T}(R^{-1}),
\qquad |B_R|\le1,\ B_R\in\mathcal F_E.
\end{split}
\tag{TG37}
\]

To verify the normalization, apply TG14 with \(u+z\) to the numerator,
with \(u\) to the denominator, and use the \(L^2\) bound in TG36.
The denominator divided by \(E_\nu e^{uM_R}\) is at least one by
conditional Jensen. Thus the ratio error is paid, rather than obtained
by dividing an uncontrolled absolute error by an unknown normalizer.
The finite-vector version has exponent
\(z^{\mathsf T}\Theta_Ru+z^{\mathsf T}\Theta_Rz/2\).

Without the extra envelope, TG32--TG34 remain valid and TG37 is not
asserted. Retaining \(V_R(\tau)\) is the unconditional replacement.

## 8. What this advances, and what remains

The original energy's mandatory volume-order local component is now
identified as a stable Gaussian summand, with a strictly positive
directional covariance matrix and an \(O(R^{-1})\) conditional
factorization rate. It remains independent of the same-scale retained
energy mean, not merely of a declared slower source family. The exact
ratio of its variance to the actual energy variance determines how much
of that Gaussian component survives normalization.

The result makes no thermal exponent claim. It does not show that the
actual critical energy variance is supervolume, that the retained
thermal limit is unique or non-Gaussian, or that one normalized energy
test makes the full energy field tight. The checkerboard retained
action is still a strong action on a positive density of original spins.
There is no interaction-norm contraction or complete conformal-limit
claim.

The real-source Gaussian augmentation reads the missing thermal
residual through its emission. It therefore does not contradict TR's
lower bound for a decoder whose record is measurable entirely outside
the erased spins. Discarding that residual is governed by TR28;
retaining its Gaussian approximation with the random local quadratic
correction is the different, explicitly normalized construction above.

## Sources and derivation record

- This unit, [thermal conditional reconstruction][tr], TR1--TR32:
  exact checkerboard source family, signed thermal variance floor,
  source-independent decoder lower bound, and the actual-variance ratio.
- Session 9, [contact Gaussian sector][cn], especially CN8--CN11,
  CN19--CN20, and its full-field section: inherited fixed-contact
  Gaussian limit, slow-source scope, and local-even variance estimate.
- Session 9, [even-core thermal envelope][ec], EC27--EC33: the fixed
  local-even squared-correlation bound, repeated-label convention,
  infrared summation, and Schwartz-seminorm extension.
- This unit, [Gaussian field equivalence][fe], FE20: the already paid
  original magnetic lower bound used in TG30.
- The companion [conditional Gaussian source experiment](conditional-gaussian-source-experiment.md) owns the
  complete smoothed observation and reconstruction estimates; TG32--TG34
  record the exact natural source prior used at that interface.

The conditional product expansion, arbitrary-retained-record
factorization, explicit directional covariance, and Gaussian-summand
consequences are derived above. No additional external limit theorem,
numerical experiment, or assumed thermal exponent is used.

[tr]: https://github.com/TheorySwampland/ising-model-cache/blob/acebc241cb3cc1fc21336081b420549786dfc6c3/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/thermal-conditional-reconstruction.md
[cn]: https://github.com/TheorySwampland/ising-model-cache/blob/acebc241cb3cc1fc21336081b420549786dfc6c3/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/contact-gaussian-sector.md
[ec]: https://github.com/TheorySwampland/ising-model-cache/blob/acebc241cb3cc1fc21336081b420549786dfc6c3/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/even-core-thermal-envelope.md
[fe]: https://github.com/TheorySwampland/ising-model-cache/blob/acebc241cb3cc1fc21336081b420549786dfc6c3/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/gaussian-field-equivalence.md
