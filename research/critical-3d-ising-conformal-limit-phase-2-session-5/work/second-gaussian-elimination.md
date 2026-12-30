# A second Gaussian elimination of the actual strong checkerboard action

Date: 2026-10-28 (America/Los_Angeles). Session-5 batch 9, starting from main at
cda7b232ea2e2dd6aaf430f2127e4e5f292209d8. The complete unit ENTRY.md
and root repository guide were reread. This is a forward derivation,
without an unchanged-proof review or numerical test.

## 1. Result and scope

The [conditional Gaussian source experiment](conditional-gaussian-source-experiment.md)
constructs one complete Gaussian replacement of the original Ising
checkerboard complement. The remaining spins retain their exact strong
log-cosh interaction. This note performs a second actual elimination on
that interaction, while keeping the first Gaussian marks and the same
finite family of physical source parameters.

The new coefficients are unbounded functions of the earlier Gaussian
marks, so CG's deterministic coefficient hypothesis no longer applies
directly. A separated second spin set makes the mark groups disjoint.
Under the second physical source, their exact Gaussian precision matrices
remain positive for sufficiently small normalized source coefficients.
This pays all required Gaussian polynomial moments under both source
laws. Averaging the complete conditional-density proof then gives the
same sufficient error exponent as the first replacement, with larger
explicit geometric constants. No truncation and no uniform thermal
Laplace envelope are required.

The second model keeps its complete strong spin interaction and every
bilinear Gaussian source term. For regular actual-variance thermal
profiles, jointly with magnetic profiles, its full source experiment is
within \(O(R^{-3/22})\) of the original Ising experiment. This is a
two-step theorem, not a uniform iteration theorem.

A concrete limitation is also proved: a third literal substitution of
a remaining spin by its conditional mean plus a Gaussian mark can
produce a cubic Gaussian physical source with an infinite normalizer.
The counterexample uses an arbitrarily small, original local magnetic
source. It demonstrates failure of universal closure for this literal
substitution rule; it is not a claim that every selected macroscopic
source family has this defect.

## 2. The first complete model and deterministic profile budgets

All calculations concern the original zero-field critical nearest-neighbor
Ising free state. Write \(E,O\) for the two checkerboard parities.
Fix \(p<\infty\), with finite-support vector-valued site and edge
coefficients \(h_x,a_e\in\mathbb R^p\). The original statistic is

\[
T(\sigma)=\sum_xh_x\sigma_x+
 \sum_ea_e(\sigma_{e_-}\sigma_{e_+}-\gamma_e),
\qquad
\gamma_e=E_\mu(\sigma_{e_-}\sigma_{e_+}).
\tag{SE1}
\]

Centering constants remain those of the original state. Put

\[
S_0=\sum_x\|h_x\|^2+\sum_e\|a_e\|^2,\qquad
\varepsilon=\sup_x\left(\|h_x\|+\sum_{e\ni x}\|a_e\|\right).
\tag{SE2}
\]

The dimension and a source radius \(H\), with \(\|\theta\|\le H\), are
fixed. The asymptotic regime has \(S_0\le S_*<\infty\) and
\(\varepsilon\to0\). If \(\varepsilon=0\), the source experiment is
constant and no replacement estimate is needed.

For \(y\in O\), given \(\tau=\sigma_E\), set

\[
\begin{split}
H_y&=\beta_c\sum_{x\sim y}\tau_x,\qquad
m_y=\tanh H_y,\qquad s_y=\operatorname{sech}H_y,\\
A_y(\tau)&=h_y+\sum_{x\sim y}a_{\{x,y\}}\tau_x,\\
u_y(\tau)&=A_y(\tau)m_y(\tau),\qquad
b_y(\tau)=A_y(\tau)s_y(\tau).
\end{split}
\]

The complete first Gaussian model from CG has zero-source law and
physical statistic

\[
\begin{split}
Q_{1,0}(d\tau,dg)&=\nu(d\tau)\prod_{y\in O}\gamma_1(dg_y),\\
T_1(\tau,g)&=
 \sum_{x\in E}h_x\tau_x-\sum_ea_e\gamma_e
 +\sum_{y\in O}\bigl[u_y(\tau)+b_y(\tau)g_y\bigr].
\end{split}
\tag{SE3}
\]

Here \(\nu\) is the actual original retained marginal, not an independently
chosen Gibbs state. Its complete interaction, with positive log weight
convention, is

\[
U_1(\tau)=\sum_{y\in O}
 L_y(\tau),\qquad
L_y(\tau)=\log\!\left[2\cosh
           \left(\beta_c\sum_{x\sim y}\tau_x\right)\right].
\tag{SE4}
\]

Infinite sums in actions specify the corresponding finite-range
interaction and DLR kernels; the state is always the stated actual
marginal. Source sums are finite. Unused Gaussian coordinates may be
omitted or appended independently, with no statistical cost.

## 3. Exact second spin action and exact affine source decomposition

### 3.1. A separated second spin set

Take

\[
D=4\mathbb Z^3\subset E,\qquad
\kappa=\tau_{E\setminus D}.
\tag{SE5}
\]

A translation of this set works equally well. Distinct sites of \(D\)
are at nearest-neighbor graph distance at least four. Consequently:

- no star \(N(y)\), \(y\in O\), contains two sites of \(D\);
- the six-element odd-neighbor sets \(N(x)\), \(x\in D\), are disjoint;
- every source summand in SE3 contains at most one second-step spin.

For \(y\sim x\in D\), write

\[
\begin{split}
c_{xy}(\kappa)
 &=\tfrac12[L_y(\kappa,\tau_x=1)+L_y(\kappa,\tau_x=-1)],\\
f_{xy}(\kappa)
 &=\tfrac12[L_y(\kappa,\tau_x=1)-L_y(\kappa,\tau_x=-1)],\\
F_x(\kappa)&=\sum_{y\sim x}f_{xy}(\kappa).
\end{split}
\tag{SE6}
\]

Given \(\kappa\), the \(D\) spins are independent. Their conditional
fields are \(F_x\). Since \(\log\cosh\) is one-Lipschitz on the real
line, \(|f_{xy}|\le\beta_c\), hence \(|F_x|\le6\beta_c\).

Let \(\nu_2\) be the actual \((E\setminus D)\)-spin marginal. Integrating
the independent \(D\) spins gives its exact positive log interaction

\[
\boxed{
\begin{split}
U_2(\kappa)
={}&\sum_{\substack{y\in O\\N(y)\cap D=\varnothing}}L_y(\kappa)\\
&+\sum_{x\in D}
 \left[\sum_{y\sim x}c_{xy}(\kappa)+\log(2\cosh F_x(\kappa))\right].
\end{split}}
\tag{SE7}
\]

Every term is retained. The new star about \(x\) depends on
\((E\setminus D)\cap B_2(x)\), so its support diameter is at most four.
No weak interaction norm is asserted.

Write

\[
n_x(\kappa)=\tanh F_x(\kappa),\qquad
r_x(\kappa)=\operatorname{sech}^2F_x(\kappa),\qquad
r_x\ge q_*:=\operatorname{sech}^2(6\beta_c)>0.
\tag{SE8}
\]

The first Gaussian marks remain independent standard Gaussians at zero
source, independent of all spins.

### 3.2. The exact source coefficient contains earlier marks

For any \(y\sim x\in D\), expand the vector functions \(u_y,b_y\) in their
single possible \(D\) spin:

\[
u_y=u_y^0+\tau_xu_y^1,\qquad
b_y=b_y^0+\tau_xb_y^1,\qquad
v_y^0=\tfrac12(v_y^++v_y^-),\quad
v_y^1=\tfrac12(v_y^+-v_y^-).
\tag{SE9}
\]

All coefficients depend on \(\kappa\). Put
\(\rho_y=\|h_y\|+\sum_{z\sim y}\|a_{\{y,z\}}\|\); each of
\(u_y^0,u_y^1,b_y^0,b_y^1\) has norm at most \(\rho_y\le\varepsilon\).

Define

\[
\begin{split}
B_0(\kappa)
={}&\sum_{v\in E\setminus D}h_v\kappa_v-\sum_ea_e\gamma_e
 +\sum_{y:N(y)\cap D=\varnothing}u_y(\kappa)
 +\sum_{x\in D}\sum_{y\sim x}u_y^0(\kappa),\\
B(\kappa,g)
={}&B_0(\kappa)
 +\sum_{y:N(y)\cap D=\varnothing}b_y(\kappa)g_y
 +\sum_{x\in D}\sum_{y\sim x}b_y^0(\kappa)g_y,\\
\alpha_x(\kappa)&=h_x+\sum_{y\sim x}u_y^1(\kappa),\qquad
\beta_{xy}(\kappa)=b_y^1(\kappa).
\end{split}
\tag{SE10}
\]

Then there is an exact equality of vector observables:

\[
\boxed{
\begin{split}
d_x(\kappa,g)&=\alpha_x(\kappa)+\sum_{y\sim x}\beta_{xy}(\kappa)g_y,\\
T_1&=B+\sum_{x\in D}d_x\tau_x
    =M_2+\sum_{x\in D}d_x(\tau_x-n_x),\\
M_2(\kappa,g)&=B(\kappa,g)+\sum_{x\in D}n_x(\kappa)d_x(\kappa,g).
\end{split}}
\tag{SE11}
\]

Thus the current statistic is affine in the second-step spins, but its
coefficients are genuinely unbounded functions of earlier Gaussian
marks. Replacing them by bounded coefficients without paying the
discarded tails would not be an application of CG.

The deterministic local weights

\[
w_x=\|h_x\|+\sum_{y\sim x}\rho_y
\]

satisfy

\[
\begin{split}
\|\alpha_x\|&\le w_x,\qquad
\|\beta_{xy}\|\le\rho_y,\qquad
\|d_x(\kappa,g)\|\le w_x\bigl(1+\max_{y\sim x}|g_y|\bigr),\\
\max_{x\in D}w_x&\le7\varepsilon,\qquad
\sum_{x\in D}w_x^2\le56S_0,\qquad
\sum_{x\in D}w_x^3\le392\varepsilon S_0.
\end{split}
\tag{SE12}
\]

For the squared bound use \(w_x^2\le7(\|h_x\|^2+\sum_{y\sim x}\rho_y^2)\),
disjointness of the neighbor sets, and
\(\sum_{y\in O}\rho_y^2\le7S_0\).
These explicit, noncontractive geometric constants will be carried
through the second step.

## 4. The second complete mixed model and its exact source determinants

Replace each second-step spin by \(n_x+\sqrt{r_x}\,z_x\), with independent
standard Gaussian \(z_x\). Define one source-independent base law and
statistic:

\[
\boxed{
\begin{split}
Q_{2,0}(d\kappa,dg,dz)
 &=\nu_2(d\kappa)\prod_{y\in O}\gamma_1(dg_y)
                         \prod_{x\in D}\gamma_1(dz_x),\\
T_2(\kappa,g,z)
 &=M_2(\kappa,g)+\sum_{x\in D}\sqrt{r_x(\kappa)}d_x(\kappa,g)z_x,\\
dQ_{i,\theta}
 &=Z_i(\theta)^{-1}e^{\theta\cdot T_i}\,dQ_{i,0},
\qquad i=1,2.
\end{split}}
\tag{SE13}
\]

The complete zero-source action is the strong interaction SE7 plus all
one-site Gaussian actions. The physical statistic retains the earlier
marks, every edge coefficient, and every new product \(g_yz_x\).

To see source integrability and tails directly, set
\(C_2(\kappa)=B_0(\kappa)+\sum_xn_x\alpha_x\).
Expanding SE13 gives

\[
\begin{split}
T_2={}&C_2(\kappa)
+\sum_{y:N(y)\cap D=\varnothing}b_y(\kappa)g_y\\
&+\sum_{x\in D}\left[
 \sum_{y\sim x}(b_y^0+n_x\beta_{xy})g_y
 +\sqrt{r_x}\alpha_x z_x
 +\sum_{y\sim x}\sqrt{r_x}\beta_{xy}g_yz_x\right].
\end{split}
\tag{SE14}
\]

All functions in brackets have fixed spatial support. The actual source
is linear in the fixed vector parameter \(\theta\); the Gaussian
bilinear term is part of that physical statistic.

Given \(\kappa\), the Gaussian block \((G_x,z_x)\), with
\(G_x=(g_y:y\sim x)\), has sourced precision and linear term

\[
\begin{split}
\lambda_x&=(\sqrt{r_x}\,\theta\cdot\beta_{xy})_{y\sim x},\\
\ell_x&=\left((\theta\cdot[b_y^0+n_x\beta_{xy}])_{y\sim x},
                 \sqrt{r_x}\,\theta\cdot\alpha_x\right),\\
J_x&=\begin{pmatrix}I_6&-\lambda_x\\-\lambda_x^{\mathsf T}&1\end{pmatrix}.
\end{split}
\tag{SE15}
\]

The mark groups are disjoint. Therefore these seven-dimensional blocks,
and the remaining individual \(g_y\), are independent given \(\kappa\)
under the physical second source. If

\[
\sqrt6\,H\varepsilon\le\tfrac12,\qquad \varepsilon\le1,
\]

then

\[
\|\lambda_x\|\le\sqrt6\,H\varepsilon,\qquad
J_x\succeq\tfrac12 I_7,\qquad
\|J_x^{-1}\|\le2,\qquad
\|\ell_x\|\le C_Hw_x.
\tag{SE16}
\]

This is the explicit source-radius condition. For any fixed \(H\) it
holds at all sufficiently large scales in the macroscopic application.
If the precision margin is allowed to approach zero, its inverse and
the moment constants grow; no uniform estimate across that boundary is
asserted.

The exact sourced retained-spin prior after integrating *both* Gaussian
generations is

\[
\boxed{
\begin{split}
d\nu_{2,\theta}(\kappa)\ \propto\ 
 &e^{\theta\cdot C_2(\kappa)}
 \exp\!\left\{\tfrac12
       \sum_{y:N(y)\cap D=\varnothing}(\theta\cdot b_y)^2\right\}\\
 &\times\prod_{x\in D}
 \left[
   (1-\|\lambda_x\|^2)^{-1/2}
   \exp\!\left\{\tfrac12\ell_x^{\mathsf T}J_x^{-1}\ell_x\right\}
 \right]\,\nu_2(d\kappa).
\end{split}}
\tag{SE17}
\]

Only finitely many factors differ from one. Every determinant and every
quadratic correction is retained. Under SE16 their total logarithmic
size, apart from \(\theta\cdot C_2\), is bounded by \(C_HS_0\).
The function \(C_2\) is bounded for each finite source support, although
not uniformly bounded as the support grows. Thus all normalizers in
SE13 exist on the declared source ball. No uniform bound on those
normalizers is needed.

## 5. Source-conditioned moment bounds replace deterministic truncation

Under the first physical source, conditioning on the full first retained
spin configuration gives

\[
g_y\mid(\tau,\theta)\sim
 N(\theta\cdot b_y(\tau),1)
\quad\hbox{independently},\qquad
|\theta\cdot b_y|\le H\varepsilon.
\tag{SE18}
\]

Under the second physical source, SE15--SE16 give Gaussian blocks with
covariance \(J_x^{-1}\preceq2I\) and mean \(J_x^{-1}\ell_x\), whose norm
is at most \(C_Hw_x\le C_H\varepsilon\). These are conditional statements
uniform in the strongly reweighted spin configuration. Hence neither
requires a spin-source Laplace bound.

Let \(\pi_{i,\theta}\) be the law of the common retained record
\(r=(\kappa,g)\) under \(Q_{i,\theta}\), and put

\[
S_d(r)=\sum_{x\in D}\|d_x(r)\|^2,\qquad
A_d(r)=\sum_{x\in D}\|d_x(r)\|^3.
\]

For every fixed \(m\ge1\), SE12, Gaussian moments, and Minkowski's
inequality give

\[
\boxed{
\begin{split}
\|d_x\|_{L^m(\pi_{i,\theta})}&\le C_{m,H}w_x,\\
\|S_d\|_{L^m(\pi_{i,\theta})}&\le C_{m,H}S_0,\\
\|A_d\|_{L^m(\pi_{i,\theta})}&\le C_{m,H}\varepsilon S_0,
\qquad i=1,2,\quad \|\theta\|\le H.
\end{split}}
\tag{SE19}
\]

For example
\(\|S_d\|_m\le\sum_x\|d_x\|_{2m}^2\), and
\(\|A_d\|_m\le\sum_x\|d_x\|_{3m}^3\).
No independence between different \(d_x\) under the full source law is
assumed. The needed moments are obtained conditionally before integrating
over the source-dependent critical prior.

This is the reason truncation is unnecessary for two steps: all
unbounded coefficient costs are polynomial, and the relevant physical
source laws have explicitly controlled conditional Gaussian tails.

## 6. Relative normalizers and the unbounded retained-prior comparison

At fixed common record \(r=(\kappa,g)\), the first model has independent
\(D\) spins with zero-source means \(n_x\), coefficient vectors \(d_x\),
and residual
\[
Z_1=\sum_xd_x(\tau_x-n_x).
\]
The second has the Gaussian residual with covariance
\[
V_2(r)=\sum_xr_xd_xd_x^{\mathsf T}.
\]
The third derivative of a two-state log moment-generating function is
uniformly bounded on the real line, even if its field or coefficient is
large. Therefore, exactly as a finite Taylor calculation,

\[
\begin{split}
k_r(\theta)&=\log E[e^{\theta\cdot Z_1}\mid r],\\
\rho_\theta(r)&=k_r(\theta)-\tfrac12\theta^{\mathsf T}V_2(r)\theta,
\qquad
|\rho_\theta(r)|\le C_H A_d(r).
\end{split}
\tag{SE20}
\]

The common zero-source record prior is \(\nu_2(d\kappa)\gamma(dg)\).
Its two actual source weights are

\[
e^{\theta\cdot M_2(r)+k_r(\theta)}
\quad\hbox{and}\quad
e^{\theta\cdot M_2(r)+\theta^{\mathsf T}V_2(r)\theta/2}.
\tag{SE21}
\]

Thus \(\log(d\pi_{1,\theta}/d\pi_{2,\theta})
=\rho_\theta-\Lambda_\theta\), where
\(\Lambda_\theta=\log[Z_1(\theta)/Z_2(\theta)]\).
Unlike CG8, \(\rho_\theta\) is not pointwise bounded. Its moments under
both actual source priors are paid by SE19:
\(\|\rho_\theta\|_{L^m(\pi_{i,\theta})}\le C_{m,H}\varepsilon S_0\).

Nonnegativity of the two relative entropies implies
\(E_{\pi_2}\rho_\theta\le\Lambda_\theta\le E_{\pi_1}\rho_\theta\).
Hence

\[
\boxed{
\left|\log\frac{Z_1(\theta)}{Z_2(\theta)}\right|
\le C_H\varepsilon S_0.}
\tag{SE22}
\]

This is a relative normalizer bound. It never exponentiates the crude
cubic upper bound on \(|\rho_\theta|\), which would not be integrable
against an arbitrary Gaussian density.

There is also a quadratic entropy bound. Let
\(D_s=D_{\rm sym}(\pi_{1,\theta},\pi_{2,\theta})\) and use
\(H^2(P,Q)=\int(\sqrt p-\sqrt q)^2\). Then

\[
\begin{split}
D_s&=\int\rho_\theta(p-q)\\
&\le H(P,Q)\,
       [\,2(E_P\rho_\theta^2+E_Q\rho_\theta^2)\,]^{1/2}.
\end{split}
\]

Since \(H^2(P,Q)\le D_s\), division by \(\sqrt{D_s}\) when \(D_s>0\)
gives

\[
\boxed{
D_{\rm sym}(\pi_{1,\theta},\pi_{2,\theta})
\le2(E_{\pi_1}\rho_\theta^2+E_{\pi_2}\rho_\theta^2)
\le C_H\varepsilon^2S_0^2,\qquad
\|\pi_{1,\theta}-\pi_{2,\theta}\|_{\rm TV}
\le C_H\varepsilon S_0.}
\tag{SE23}
\]

All entropies are finite because SE19 bounds the log-density ratio in
both directions and SE17 establishes finite normalizers. This averaged
two-prior argument is the replacement for CG's pointwise bounded-weight
argument.

## 7. Complete conditional densities and the two source-independent kernels

### 7.1. Averaging the conditional two-noise proof

Append independent Gaussian observation noise of covariance \(tI_p\),
\(0<t\le1\), after the physical source. Observe the common record and
the statistic:
\[
(r,Y_i)=(\kappa,g,T_i+\sqrt t\,G).
\]
Write their laws as \(\Gamma_{i,\theta,t}\).

At any fixed record \(r\), the source-tilted first conditional spins
remain independent, with fields \(F_x+\theta\cdot d_x\).
Let \(u_r(\theta)\) and \(W_r(\theta)\) be the conditional mean and
covariance of \(Z_1\) under that source. Real differentiation of the
finite cumulant sum gives

\[
\|u_r(\theta)-V_2(r)\theta\|\le C_HA_d(r),\qquad
\|W_r(\theta)-V_2(r)\|_*\le C_HA_d(r).
\tag{SE24}
\]

No bound on \(\max_x\|d_x(r)\|\) is needed. The coefficient sum \(A_d(r)\)
is finite for every record.

The Gaussian-density Lindeberg calculation used in CG10--CG12 now gives,
at half the observation noise,

\[
\eta_r:=
\left\|\mathcal L_\theta(T_1+\sqrt{t/2}\,G\mid r)
-\mathcal L_\theta(T_2+\sqrt{t/2}\,G\mid r)\right\|_{\rm TV}
\le\min\{1,C_HA_d(r)t^{-3/2}\}.
\tag{SE25}
\]

For clarity, replace the centered tilted Bernoulli increments by
Gaussians with the same covariances. Third directional derivatives of
the noise density have integrated absolute value
\(O(t^{-3/2}\|v\|^3)\); summing the third absolute moments costs
\(C A_d(r)\). Adjusting the mean and covariance by SE24 costs at most
\(C_HA_d(r)(t^{-1/2}+t^{-1})\), which is absorbed for \(t\le1\).
This is the same density argument, now applied recordwise with its
actual unbounded coefficient sum.

After subtracting the common retained shift \(M_2(r)\), both conditional
half-noise laws have fourth moments bounded by
\(C_{p,H}[S_d(r)^2+H^4S_d(r)^4+t^2]\).
Indeed the conditional mean is at most \(HS_d(r)\), and the centered
independent sum has a Gaussian exponential bound with variance proxy
\(S_d(r)\). A maximal coupling followed by Cauchy--Schwarz, then the
remaining half-noise Gaussian convolution, gives in both directions

\[
D(\Gamma_{1,\theta,t}^{\,r}\Vert\Gamma_{2,\theta,t}^{\,r}),
\quad
D(\Gamma_{2,\theta,t}^{\,r}\Vert\Gamma_{1,\theta,t}^{\,r})
\le
C_{p,H}t^{-7/4}
 [\,S_d+H^2S_d^2+t\,]\,A_d^{1/2}.
\tag{SE26}
\]

The final convolution inequality is
\(D(A*\gamma_s\Vert B*\gamma_s)\le W_2^2(A,B)/(2s)\)
in either direction, proved in CG15 by a coupling and data processing.
The common shift \(M_2\), however large, has no cost.

Apply Cauchy--Schwarz to the right side of SE26 under each of
\(\pi_{1,\theta}\) and \(\pi_{2,\theta}\), and use SE19. Add the retained
prior entropy SE23 by the exact entropy chain rule. One obtains

\[
\boxed{
\begin{split}
&D(\Gamma_{1,\theta,t}\Vert\Gamma_{2,\theta,t})
 +D(\Gamma_{2,\theta,t}\Vert\Gamma_{1,\theta,t})\\
&\qquad\le C_{p,H}
 \left[
   \varepsilon^2S_0^2+
   (1+S_0+H^2S_0^2)\sqrt{\varepsilon S_0}\,t^{-7/4}
 \right].
\end{split}}
\tag{SE27}
\]

A change of the constant absorbs the displayed harmless factors when
\(S_0\le S_*\). This bound integrates the conditional density estimate
under both correct physical source priors; it does not assume their
Gaussian tails from the zero-source law.

### 7.2. Complete configurations, not only source observables

Use the universal observation/posterior lemma CG18--CG22 separately on
the first and second full configuration models. Let \(O_i\) append the
observation above, and let \(K_i^0\) be the zero-source posterior of the
full \(i\)-th model given \((r,Y_i)\). The comparison kernels are

\[
\mathscr K_{1\to2}=O_1\ \hbox{followed by }K_2^0,\qquad
\mathscr K_{2\to1}=O_2\ \hbox{followed by }K_1^0.
\tag{SE28}
\]

They depend on the fixed profiles and on the chosen scale, not on
\(\theta\). CG19 bounds each model's reconstruction cost by
\(H\sqrt t/2\) in total variation, without a uniform moment or normalizer
premise. Data processing and the total-variation triangle inequality
therefore give, for \(S_0\le S_*\),

\[
\boxed{
\Delta(\{Q_{1,\theta}\},\{Q_{2,\theta}\})
\le C_{p,H,S_*}
 \left[\varepsilon+\varepsilon^{1/4}t^{-7/8}\right]
 +\frac H2\sqrt t.
\quad
t=\varepsilon^{2/11}
\ \Longrightarrow\
\Delta=O_{p,H,S_*}(\varepsilon^{1/11}).}
\tag{SE29}
\]

Here \(\Delta\) is the maximum of the two statistical deficiencies using
total variation. The inverse kernels keep the full quadratic observation
constraint. They need not be spatially local or computationally
efficient. In particular the result does not assert total-variation
closeness of a discrete conditional spin law and an unsmoothed continuous
Gaussian density.

### 7.3. Original magnetic and thermal application

Use integer R for the original cube magnetic variance normalization.
Take the original finite family of magnetic coefficients at this unit's
variance normalization and thermal coefficients at their actual energy
standard deviations, as in CG27--CG31. The already proved original
bounds give

\[
S_0\le C_p,\qquad \varepsilon\le C_pR^{-3/2}.
\]

The magnetic maximum is smaller, \(O(R^{-13/6})\); the signed thermal
variance floor TR23 pays the \(R^{-3/2}\) bound. The coefficients and
normalizations continue unchanged through both steps.

Compose the first CG kernels with SE28. Statistical deficiencies obey
the corresponding triangle inequality by Markov-kernel contraction.
Adding the two relative log-normalizer bounds is also legitimate.
Thus for every fixed finite source ball and all sufficiently large
\(R\),

\[
\boxed{
\begin{split}
\left|\log\frac{Z_{\rm Ising}(\theta)}{Z_2(\theta)}\right|
   &\le C_HR^{-3/2},\\
\Delta(\mathcal E_R^{\rm Ising},\mathcal E_R^{(2)})
   &\le C_{p,H}R^{-3/22}.
\end{split}}
\tag{SE30}
\]

The constants have increased, as SE12 and SE16 show explicitly.
The first retained spin density is \(1/2\); after removing \(4\mathbb
Z^3\) it is \(31/64\). The complete strong action's support diameter
has increased from two to four. No contraction is hidden in the
unchanged sufficient power of the experiment error.

## 8. A third literal Gaussian substitution can destroy source integrability

The second construction closes because its physical source contains at
most bilinear Gaussian terms, and SE16 pays their precision matrices.
This mechanism is not stable under an unrestricted repetition of the
same pointwise spin-readout rule.

Choose \(x\in D\), \(y\sim x\in O\), and the original local scalar
physical statistic \(T=\delta\sigma_y\), with \(\delta>0\) arbitrarily
small. Its original normalizer is finite for every real source.
The first statistic is \(\delta[m_y+s_yg_y]\).
Write \(m_y=m_y^0+\tau_xm_y^1\) and
\(s_y=s_y^0+\tau_xs_y^1\) as in SE9. The second statistic is exactly

\[
\frac{T_2}{\delta}
=m_y^0+n_xm_y^1+\sqrt{r_x}m_y^1z_x
 +(s_y^0+n_xs_y^1)g_y
 +B(\kappa)g_yz_x,\qquad
B(\kappa)=\sqrt{r_x(\kappa)}\,s_y^1(\kappa).
\tag{SE31}
\]

Let \(S_y=\sum_{v\sim y,\,v\ne x}\kappa_v\). It is a sum of five
spins, hence it is never zero. Explicitly,

\[
s_y^1(\kappa)
=\tfrac12\left[
 \operatorname{sech}(\beta_c(S_y+1))
-\operatorname{sech}(\beta_c(S_y-1))
\right]\ne0.
\tag{SE32}
\]

Moreover \(F_x(-\kappa)=-F_x(\kappa)\), so \(r_x\) is even under a
global retained-spin flip, whereas \(s_y^1\) is odd. Thus \(B\) is a
nonzero, odd function of finitely many remaining spins. It cannot be
constant. There is at least one remaining site \(v\in E\setminus D\)
such that its Boolean derivative
\(\partial_v^BB=\frac12(B|_{\kappa_v=1}-B|_{\kappa_v=-1})\)
is not identically zero.

Now erase just this one further spin \(v\); conditional independence is
automatic for a singleton. Let \(\chi=\kappa_{(E\setminus D)\setminus
\{v\}}\), and let \(n_v(\chi),r_v(\chi)\) be its exact zero-source
conditional mean and variance under \(\nu_2\).
The original finite-energy bound survives every marginal conditioning:
\[
r_v(\chi)\ge\operatorname{sech}^2(6\beta_c)>0.
\]
Indeed \(E[\sigma_v\mid\chi]\) is an average of the original one-site
conditional mean, whose absolute value is at most \(\tanh(6\beta_c)\).

Make the literal third substitution in the complete current statistic:
expand every coefficient affinely in \(\kappa_v\), and replace
\(\kappa_v\) by \(n_v+\sqrt{r_v}\,w_v\), with a new independent standard
Gaussian. The result contains

\[
\delta\sqrt{r_v(\chi)}
          (\partial_v^BB)(\chi)\,g_yz_xw_v,
\tag{SE33}
\]

and all remaining terms in these three Gaussian variables have total
degree at most two. The coefficient in SE33 is nonzero on a cylinder
event of positive \(\nu_3\)-probability: every finite original-spin
configuration has positive probability by finite energy, and \(\nu_3\)
is its actual marginal.

Conditional on such a record \(\chi\), for any nonzero real source \(u\)
choose an open cone in \((g_y,z_x,w_v)\)-space on which the cubic
homogeneous term \(u\delta\sqrt{r_v}\partial_v^BB\,g_yz_xw_v\) is positive.
Along that cone its growth is \(cr^3\), whereas all Gaussian quadratic
actions and the remaining source terms are \(O(r^2)\).
Consequently

\[
\boxed{
\int_{\mathbb R^3}e^{uT_3}\,
  \gamma_1(dg_y)\gamma_1(dz_x)\gamma_1(dw_v)=\infty,
\qquad u\ne0,
}
\tag{SE34}
\]

on a record event of positive probability, and the full third-model
normalizer is infinite.

This is an original-model counterexample to universal closure of the
literal iterated spin-readout rule. It holds for arbitrarily small
\(\delta\), so shrinking a fixed source neighborhood does not cure the
cubic tail. The first two normalizers remain finite on any fixed source
box if \(\delta\) is sufficiently small.

The statement is deliberately limited. It does not prove divergence
for every macroscopic magnetic or thermal profile, and it does not
exclude an altered source dictionary, bounded marks, an exact
large-field branch, or a different Gaussian conditional construction.
The companion [independent Gaussian source experiment](independent-gaussian-source-experiment.md) uses six separate incident-edge energy marks and pays the magnetic residual removal under thermal sources. It changes this literal product-readout rule; the obstruction above does not by itself apply to that route.

## 9. What remains for constructive RG

There is now an actual second replacement of the current strong
retained action, with complete physical source control and explicit
kernels back to the original model. The unbounded earlier Gaussian
marks are paid under the physical source laws, rather than discarded
or bounded using an unavailable normalized thermal Laplace estimate.
The exact spin interaction, the new Gaussian bilinear source, and its
determinants remain visible.

Three difficulties remain distinct:

1. The strong retained action is still critical and finite range with
   enlarged supports. Its amplitude has not contracted.
2. The comparison kernels use macroscopic source observations and are
   not local sampling maps.
3. Further literal readout substitutions can leave the domain of
   finite exponential-family normalizers, as SE31--SE34 demonstrate.
   A new tail-stable representation is required before an iteration
   theorem can be claimed.

In particular the two-step theorem neither proves a scale-uniform RG
bound nor resolves the original non-Gaussian conformal-limit problem.

## Sources and derivation record

- [Conditional Gaussian source experiment][cg], CG2--CG34: complete
  first model, deterministic-budget density comparison, universal
  observation/posterior reconstruction, and original profile scaling.
  The present note uses that proof architecture but supplies the new
  source-conditioned integrability and averaged unbounded-coefficient
  estimates needed for a genuine second step.
- [Thermal conditional reconstruction][tr], TR1--TR8 and TR22--TR23:
  exact original checkerboard action and signed thermal variance floor.
- [Thermal Gaussian component][tg]: original residual identification
  and the distinction between zero-source variance averaging and
  actual physical source priors. No deterministic variance replacement
  is used in SE1--SE34.
- [Weak-source local concentration](weak-source-local-concentration.md) and
  [the independent Gaussian source experiment](independent-gaussian-source-experiment.md) give the companion source-uniform covariance and local energy-mark interface. No uniform iteration conclusion about that alternative is assumed here.

The exact second action and statistic, their finite Gaussian
determinants, the two-prior moment/entropy argument, and the cubic
obstruction are derived above. No numerical or assumed-exponent input
is used.

[cg]: https://github.com/TheorySwampland/ising-model-cache/blob/cda7b232ea2e2dd6aaf430f2127e4e5f292209d8/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/conditional-gaussian-source-experiment.md
[tr]: https://github.com/TheorySwampland/ising-model-cache/blob/cda7b232ea2e2dd6aaf430f2127e4e5f292209d8/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/thermal-conditional-reconstruction.md
[tg]: https://github.com/TheorySwampland/ising-model-cache/blob/cda7b232ea2e2dd6aaf430f2127e4e5f292209d8/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/thermal-gaussian-component.md
