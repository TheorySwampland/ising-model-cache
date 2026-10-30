# Conditional screening: concentration and adjacent energy cancellation

Date: 2026-10-28 (America/Los_Angeles). Continuation baseline: main
532eb5b8. The complete ENTRY.md was reread. These are exploratory
author derivations, not an independent verification or a priority claim.

## 1. Outcome and the original conditional family

**Continuation, 2026-10-29 (UTC), baseline 0c4af499.**
[Screening transport potential](screening-transport-potential.md),
ST3--ST11, retains CC's nonnegative calibration-mean bias as a
telescoping potential. Arbitrarily long further screens pay only
the initial formation cost. In the actual terminal-avoidance
posterior this bias is a nonnegative supermartingale, with an exact
positive drift budget and bounded-stopping consequences. ST12
shows why a deterministic derivative sign cannot replace that
posterior argument. ST13--ST15 also make the full-box direct bridge
term \(o(tV_R)\), uniformly through the stated physical cooling
profiles; the nonnegative alternative-connection remainder and
ordinary starting mean remain unbounded by these results.

Two additional estimates hold in the physical screening family of
[thermal-source-comparison.md](thermal-source-comparison.md) (TU) and
[screened-cluster-susceptibility.md](screened-cluster-susceptibility.md)
(SC).

First, the adjacent free-complement energy pays a positive fraction of
the wired-pair response. The exact fraction depends on the conditional
vacancies of the two endpoints. It has a uniform finite-energy lower
bound on the original nearest-neighbor graph, and approaches
\(\tanh\beta_c\) for edges deep in the critical plus box. This pays a
positive fraction of the subtraction retained in TU27. It improves a
constant in the thermal estimate; it does not remove its spatial volume
cost or give an upper bound on the ordinary wired mean.

Second, a physical plus-cluster mass at an arbitrary mixed-field base
is dominated in centered convex order by its spin source. This gives
centered subGaussian concentration with the zero-field free variance.
The exact SC formation correction then transfers fluctuations with a
cost proportional to its logarithm, instead of the formation factor
itself. For the actual terminal-avoidance posterior, this gives
polynomial costs in the normalized horizon, including higher moments
at revealed-mark stopping times.

Let \(D\) be a finite induced subgraph of \(\mathbb Z^3\). Identify the
ordinary plus exterior with \(g_+\), retaining every physical exterior
edge and its multiplicity. Internal interactions \(J_e\ge0\) may be
inhomogeneous. The physical exterior interactions remain fixed. Let
\(\phi_J\) be the resulting \(q=2\) FK law, \(C=C_{g_+}\cap D\), and
\(I_x={\bf1}_{\{x\in C\}}\). All assertions below concern these original
edges and the actual random complement \(D\setminus C\).

For \(A\subset D\), \(h\ge0\), and nonnegative source weights \(f\), set

\[
 \begin{gathered}
 d\psi_{A,h}(C)=
 \frac{{\bf1}_{\{C\cap A=\varnothing\}}e^{-\sum_xh_xI_x}}
      {E_{\phi_J}[{\bf1}_{\{C\cap A=\varnothing\}}
                    e^{-\sum_xh_xI_x}]}\,d\phi_J(C),\\
 W_f=\sum_xf_xI_x,\qquad
 V_f^A=\sum_{x,y\in D\setminus A}
           f_xf_yG_{D\setminus A,J}^{\rm free}(x,y).
 \end{gathered}
 \tag{CC1}
\]

The same notation for \(\psi_{A,h}\) may denote the full original bond
law with this density. Set \(h=0\) on \(A\), since those coordinates are
irrelevant. Finite interactions give positive probability to every
avoidance event used here. Zero interactions follow by continuity.

The already proved TU6--TU9 say that the wired indicators under CC1
remain associated after conditioning any further collection of them
to zero. This is **downward association of the wired set**. Full bond
FKG after a screening tilt is not assumed.

## 2. Conditional vacancies force adjacent cancellation

Fix a distinct internal adjacent pair \(e=xy\), and write

\[
 \begin{gathered}
 a_e=I_xI_y,\qquad U_e=I_x\vee I_y,\qquad
 b_e(C)={\bf1}_{\{x,y\notin C\}}
                    G_{D\setminus C,J}^{\rm free}(x,y),\\
 q_e=a_e+b_e,\qquad \tau_e=\tanh J_e.
 \end{gathered}
 \tag{CC2}
\]

Here \(q_e\) is the conditional original spin energy from TU15.
The two terms retain the original free law on the random complement.

Take any base \(\psi=\psi_{A,h}\). Put
\(\nu_x=\psi(I_x=0)\), \(\nu_y=\psi(I_y=0)\), and
\(\nu_{00}=\psi(I_x=I_y=0)\). Its exact endpoint constants are

\[
 \begin{gathered}
 c_{y\mid x}=\frac{\nu_{00}}{\nu_x},\qquad
 c_{x\mid y}=\frac{\nu_{00}}{\nu_y},\\
 \gamma_e(\psi)=
 \frac{1}{c_{y\mid x}^{-1}+c_{x\mid y}^{-1}-1}
 =\frac{\nu_{00}}{1-E_\psi a_e},\\
 \alpha_e(\psi)=
 \frac{1+\tau_e}{c_{y\mid x}^{-1}+c_{x\mid y}^{-1}}
 =\frac{(1+\tau_e)\nu_{00}}{\nu_x+\nu_y}.
 \end{gathered}
 \tag{CC3}
\]

Thus \(0<\gamma_e\le1\) and \(0<\alpha_e\le1\). For any further
nonnegative screen \(k\), let \(\psi'=\psi_{A,h+k}\) and
\(\Delta Y=E_\psi Y-E_{\psi'}Y\). Then

\[
 \boxed{
 \begin{aligned}
 E_{\psi'}b_e-E_\psi b_e
    &\ge \tau_e\Delta U_e
     \ge \tau_e\gamma_e(\psi)\Delta a_e,\\
 \Delta q_e
    &\le[1-\alpha_e(\psi)]\Delta(I_x+I_y),\\
 \Delta q_e
    &\le[1-\tau_e\gamma_e(\psi)]\Delta a_e.
 \end{aligned}}
 \tag{CC4}
\]

All three displacements \(\Delta a_e,\Delta U_e\), and
\(\Delta(I_x+I_y)\) are nonnegative, as is the gain of \(b_e\).
At a general nonzero screening or avoidance base we do **not**
assert \(\Delta q_e\ge0\). Its nonnegative sign at the original
unscreened FK base is the separate projected-connectivity argument
of TF5--TF7.

### 2.1 A two-coordinate consequence of downward association

Let \(Z\) be any bounded increasing function of the wired set.
Association, including after \(I_x=0\), gives

\[
 \begin{aligned}
 E_\psi[Z\mid I_x=I_y=0]
   &\le E_\psi[Z\mid I_x=0]\le E_\psi Z,\\
 \operatorname{Cov}_\psi(U_e,Z)
   &=\nu_{00}
        \big(E_\psi Z-E_\psi[Z\mid I_x=I_y=0]\big)\\
   &\ge c_{y\mid x}\operatorname{Cov}_\psi(I_x,Z).
 \end{aligned}
 \tag{CC5}
\]

The corresponding inequality with \(x,y\) exchanged also holds.
Since \(I_x+I_y=a_e+U_e\), summing CC5 proves
\[
 \operatorname{Cov}_\psi(a_e,Z)
 \le(c_{y\mid x}^{-1}+c_{x\mid y}^{-1}-1)
                    \operatorname{Cov}_\psi(U_e,Z).
\]
The individual covariances are nonnegative. No covariance comparison
for arbitrary signed sources is used.

Apply this with \(Z=-e^{-W_k}\), which is increasing. Dividing by
\(E_\psi e^{-W_k}\) proves
\(\Delta U_e\ge\gamma_e(\psi)\Delta a_e\) and
\[
 \Delta U_e\ge
 \frac{\Delta(I_x+I_y)}
      {c_{y\mid x}^{-1}+c_{x\mid y}^{-1}}.
\]

Free GKS comparison, first with the graph consisting only of \(e\)
and then with larger induced domains, shows that
\[
 C\longmapsto b_e(C)-\tau_e{\bf1}_{\{x,y\notin C\}}
\]
is nonnegative and decreasing. Its expectation increases under the
further screen, by association of decreasing wired-set functions.
Since \({\bf1}_{\{x,y\notin C\}}=1-U_e\), this proves the first
inequality of CC4. Finally
\(\Delta q_e=\Delta a_e-(E_{\psi'}b_e-E_\psi b_e)\) and
\(\Delta a_e=\Delta(I_x+I_y)-\Delta U_e\), proving the other two.

Additional hard avoidance is included by sending the corresponding
coordinates of \(k\) to infinity. This changes no interaction or
random-complement convention.

### 2.2 The exact constants along a screening flow

For \(\psi_s=\psi_{A,h+sk}\), \(s\ge0\), CC5 with \(Z=W_k\) gives

\[
 \boxed{
 \frac{d}{ds}E_{\psi_s}b_e
 \ge\tau_e\operatorname{Cov}_{\psi_s}(U_e,W_k)
 \ge\tau_e\gamma_e(\psi_s)
                    \operatorname{Cov}_{\psi_s}(a_e,W_k)
 =\tau_e\gamma_e(\psi_s)
                    \left[-\frac{d}{ds}E_{\psi_s}a_e\right].
 }
 \tag{CC6}
\]

The conditional vacancies in CC3 are nondecreasing along this flow.
Indeed conditioning \(I_x=0\) gives the same family with \(A\cup\{x\}\);
its association shows that its mean of \(I_y\) decreases under an
additional nonnegative screen. The same argument applies with \(x,y\)
exchanged. Consequently \(\gamma_e(\psi_s)\) and
\(\alpha_e(\psi_s)\) are nondecreasing. CC6 can therefore be integrated
with its actual state-dependent constants, or with the initial
constant in CC4. These monotonicities concern increasing the screen
at fixed couplings; no monotonicity under a simultaneous thermal
deformation is asserted.

### 2.3 Finite-energy and small-density consequences

For a vertex \(z\in D\), retain all its incident physical edges,
including edges to \(g_+\), and set
\[
 \underline c_z=\prod_{\ell\ni z}(1-p_\ell)
          =\exp\!\left(-2\sum_{\ell\ni z}J_\ell\right),
 \qquad p_\ell=1-e^{-2J_\ell}.
\]
In the full bond law corresponding to CC1, an edge's conditional
closing probability, given all the other edges, is at least
\(1-p_\ell\). The original FK opening probability is at most
\(p_\ell\); multiplying by the screening density can only decrease
its opening odds, because opening increases \(W_h\). If opening
violates avoidance, its conditional probability is zero. Sequentially
closing all incident edges therefore gives the same vacancy bound,
including after any additional wired-set zero-conditioning. Hence

\[
 \boxed{
 \begin{gathered}
 c_{y\mid x}\ge\underline c_y,\qquad
 c_{x\mid y}\ge\underline c_x,\\
 \gamma_e(\psi)\ge
  \frac{1}{\underline c_x^{-1}+\underline c_y^{-1}-1},
 \qquad
 \alpha_e(\psi)\ge
  \frac{1+\tau_e}{\underline c_x^{-1}+\underline c_y^{-1}}.
 \end{gathered}}
 \tag{CC7}
\]

On the original nearest-neighbor graph with all physical interactions
at most \(\beta_c\), every \(\underline c_z\ge e^{-12\beta_c}\).
Thus CC4 pays a uniform positive complementary-energy fraction for
edges with \(J_e\ge J_*>0\), even near the physical boundary.
This proof uses conditional closing probabilities, not association
of tilted bonds.

There is a stronger estimate in regions of small wired density.
If \(E_\psi I_x,E_\psi I_y\le\varepsilon<1\), association gives
\(c_{y\mid x}\ge1-E_\psi I_y\) and its counterpart. Therefore

\[
 \boxed{
 \gamma_e(\psi)\ge\frac{1-\varepsilon}{1+\varepsilon},
 \qquad
 \alpha_e(\psi)\ge\frac{(1+\tau_e)(1-\varepsilon)}2.
 }
 \tag{CC8}
\]

Hard avoidance and negative screening lower every wired mean. For
the ordinary critical box \(D=B_{2R}\), edges with endpoints in
\(B_R\) consequently satisfy CC8 uniformly through **all** the
families CC1, with
\[
 \varepsilon_R=
       \langle\sigma_0\rangle_{B_R,\beta_c}^{+}\longrightarrow0.
\]
For each endpoint, its translated box of radius \(R\) is contained
in \(B_{2R}\); plus-boundary domain comparison gives this bound.
The limit is the established vanishing of critical spontaneous
magnetization in the original three-dimensional nearest-neighbor
model. No decay rate or block boundary-load estimate is used.
At critical internal coupling, CC4 becomes

\[
 \boxed{
 \begin{aligned}
 E_{\psi'}b_e-E_\psi b_e
   &\ge \tanh\beta_c\,\frac{1-\varepsilon_R}{1+\varepsilon_R}
                              \Delta a_e,\\
 \Delta q_e
   &\le\left[
       \frac{1-\tanh\beta_c}{2}
       +\frac{(1+\tanh\beta_c)\varepsilon_R}{2}
                         \right]\Delta(I_x+I_y).
 \end{aligned}}
 \tag{CC9}
\]

If internal couplings are cooled below \(\beta_c\), their original
ordinary-plus means are still bounded by the critical means above;
CC8 remains applicable with the edge's actual \(\tau_e\).

### 2.4 What this improves in the physical thermal bound

At the original base \(\phi_J\), let
\(Q_J^f(t)=E_{\phi_J}e^{-tW_f}\) and
\(b_f^J(z)=\sum_yf_yG_{D,J}^{\rm free}(y,z)\).
The exact TF/TU decomposition is
\(-\partial_{J_e}\log Q_J^f(t)=\Xi_e(t)+\Delta_tq_e\).
TU19 gives \(\Xi_e(t)\le t\max\{b_f^J(x),b_f^J(y)\}\), and TU2
bounds the wired-density displacement by the corresponding free
covariance. Inserting CC4 yields, for \(r_e\ge0\),

\[
 \boxed{
 0\le-D_r\log Q_J^f(t)
 \le t\sum_{e=xy}r_e
 \left[
   \max\{b_f^J(x),b_f^J(y)\}
   +(1-\alpha_e(\phi_J))(b_f^J(x)+b_f^J(y))
 \right].
 }
 \tag{CC10}
\]

Zero couplings use one-sided limits. This estimate integrates along
the same physical internal cooling paths as TU4, with the exterior
edges fixed. For example, along paths with all interactions at most
\(\beta_c\), CC7 gives
\(\alpha_e\ge e^{-12\beta_c}/2\), uniformly even when an internal
edge is cooled to zero. Monotonicity of the free kernel permits the
same endpoint-kernel bound as in TU4.

CC10 retains a positive part of TU27's complementary subtraction.
Its right side still sums a susceptibility over the cooled-edge
profile. Neither a constant improvement of this sum nor CC9 alone
turns the volume-scale source budget into a scale-improving bound.
Also, a finite-screen inequality cannot simply be differentiated
twice to claim the weighted third-cumulant cancellation sought in
TC22.

## 3. Centered convex order at a physical mixed-field base

Keep the physical plus exterior and add arbitrary nonnegative
negative-field strengths \(b_x\). Represent them by a second fixed
vertex \(g_-\), retaining its physical field edges. The augmented
\(q=2\) FK law is conditioned on \(g_+\not\leftrightarrow g_-\).
Let \(W_f^+\) and \(W_f^-\) be the masses in the two distinguished
clusters. This is a physical mixed-field measure, distinct from an
uncompensated screening tilt.

Let \(F=\sum_xf_x\sigma_x\), \(f\ge0\). Then for every finite convex
function \(\varphi:\mathbb R\to\mathbb R\),

\[
 \boxed{
 E\varphi(W_f^+-EW_f^+)
       \le E\varphi(F-EF).
 }
 \tag{CC11}
\]

To prove this, put
\(X=W_f^+-EW_f^+\) and \(Z=-(W_f^--EW_f^-)\).
Choose a nondecreasing subgradient \(s\) of \(\varphi\). Convexity
gives \(\varphi(X+Z)\ge\varphi(X)+s(X)Z\).
BHK Theorem 2.1 associates functions increasing in the plus cluster
and decreasing in the minus cluster. Both \(s(X)\) and \(Z\) have
this property, so \(E[s(X)Z]\ge E[s(X)]EZ=0\).
Finally conditional Edwards--Sokal coloring gives
\(E[F-EF\mid\omega]=X+Z\); conditional Jensen proves CC11.
All variables are bounded in the finite graph, so no integrability
qualification is needed.

Ding--Song--Sun's entrywise covariance inequality applies at every
real spin field. For nonnegative \(f\), it implies a spin-source
variance bound \(V_f^\varnothing\) along the entire real field line
obtained by adding \(\lambda f\). Integrating this second derivative
of the spin pressure, and applying CC11 to the exponential, yields

\[
 \boxed{
 \log E\exp\{\lambda(W_f^+-EW_f^+)\}
       \le\frac{\lambda^2}{2}V_f^\varnothing,
       \qquad \lambda\in\mathbb R.
 }
 \tag{CC12}
\]

The field line in this argument is a spin-field line; its plus-cluster
observable is not differentiated. If \(A\) is pinned minus, delete
those fixed spins and retain their incident interactions as negative
fields on the remaining vertices. CC11--CC12 then hold with \(V_f^A\).
Finite negative fields and hard minus pins are both included.
No signed-source covariance order is claimed.

## 4. The logarithmic cost of the exact formation correction

We now return to the screening law \(\psi=\psi_{A,h}\). Use the
calibration and formation polynomial of SC:
\[
 p_x=
 \begin{cases}
 1,&x\in A,\\
 1-e^{-h_x},&x\notin A,
 \end{cases}
 \qquad
 \mathcal R_S(p)=
       \mu_{S,J}^{\rm free}\prod_{x\in S}(1+p_x\sigma_x),
 \qquad
 \ell=\log\mathcal R_D(p).
\]
The physical reference \(P\) pins \(A\) minus and adds field
\(-u_x\), \(u_x=\operatorname{arctanh}(1-e^{-h_x})\), outside \(A\).
Its plus-cluster marginal satisfies the exact relation

\[
 \boxed{
 \frac{dP}{d\psi}(C)
   =\frac{e^{L(C)}}{E_\psi e^L},
 \qquad L(C)=\log\mathcal R_{D\setminus C}(p),
 \qquad 0\le L(C)\le\ell.
 }
 \tag{CC13}
\]

This includes hard avoidance by the SC hard-field limit.
For orientation, the cancellation behind CC13 is
\(u_x+\log\cosh u_x=h_x\); the free complement contributes precisely
\(\mathcal R_{D\setminus C}(p)\) after all single-site factors cancel.
The polynomial has nonnegative even coefficients, giving its
displayed bounds by free volume comparison.

All entropies between \(P\) and \(\psi\) below are entropies of the
wired-set marginals. Their conditional physical spin laws differ.
We do not replace this with an entropy statement about their complete
augmented bond laws.

Put \(\kappa=D(\psi\Vert P)\). The exact expression and a useful
two-sided entropy estimate are

\[
 \boxed{
 \begin{gathered}
 \kappa=\log E_\psi e^L-E_\psi L,\\
 D(\psi\Vert P),\ D(P\Vert\psi)
      \le a(\ell):=\min\{\ell,\ell^2/8\},
 \qquad \frac{d\psi}{dP}\le e^\ell .
 \end{gathered}}
 \tag{CC14}
\]

For the quadratic estimate, let \(K(s)=\log E_\psi e^{sL}\).
Since \(L\in[0,\ell]\), \(K''(s)\le\ell^2/4\).
The two entropies are respectively
\(\int_0^1(1-s)K''(s)\,ds\) and
\(\int_0^1sK''(s)\,ds\). The linear estimate follows directly from
the same range of \(L\). This proves CC14 without an inverse
avoidance-probability factor.

### 4.1 Mean and variance consume separate parts of this entropy

Write \(V=V_f^A>0\),
\(\widehat m=E_PW_f\), \(m=E_\psi W_f\), and \(d=m-\widehat m\).
The formation factor in CC13 is decreasing in \(C\), so association
of \(\psi\) gives \(d\ge0\). Let
\(r=\operatorname{Var}_\psi(W_f)/V\). CC12 and the entropy
variational inequality imply

\[
 \boxed{
 \frac{d^2}{2V}
       +\frac12{\bf1}_{\{r\ge1\}}(r-1-\log r)
       \le\kappa\le a(\ell).
 }
 \tag{CC15}
\]

The second summand is defined to be zero for \(0\le r<1\).
Here is the full optimization. Set \(Y=W_f-\widehat m\). For real
\(a\) and \(0\le\lambda<(2V)^{-1}\), a Gaussian integral and CC12 give
\[
 E_P e^{aY+\lambda Y^2}
 \le(1-2\lambda V)^{-1/2}
       \exp\!\left(\frac{Va^2}{2(1-2\lambda V)}\right).
\]
Testing \(aY+\lambda Y^2\) in the entropy variational inequality
and optimizing \(a=d(1-2\lambda V)/V\) gives
\[
 \kappa\ge\frac{d^2}{2V}
      +\lambda\operatorname{Var}_\psi(W_f)
      +\tfrac12\log(1-2\lambda V).
\]
For \(r\ge1\), choose \(2\lambda V=1-1/r\); otherwise choose
\(\lambda=0\). This proves CC15.

A convenient explicit consequence, also controlling the error around
the physical mean, is

\[
 \boxed{
 \begin{gathered}
 0\le d\le\sqrt{2V\kappa}
       \le\sqrt V\min\{\sqrt{2\ell},\ell/2\},\\
 E_\psi(W_f-\widehat m)^2
       \le V(1+2\sqrt\kappa+2\kappa),\\
 \operatorname{Var}_\psi(W_f)
       \le V\Phi(\ell),\qquad
 \Phi(\ell)=1+2\sqrt{a(\ell)}+2a(\ell).
 \end{gathered}}
 \tag{CC16}
\]

To see the second line directly, for \(0<s<1/2\) use
\(E_Pe^{sY^2/V}\le(1-2s)^{-1/2}\) and entropy:
\[
 \frac{E_\psi Y^2}{V}
 \le\frac{\kappa-\frac12\log(1-2s)}{s}.
\]
The bound \(-\frac12\log(1-2s)\le s+s^2/(1-2s)\), with
\(s=\sqrt\kappa/(1+2\sqrt\kappa)\), gives CC16.
The zero-entropy case follows by a limit. If \(V=0\), \(W_f=0\)
under these laws and the assertions are interpreted trivially.

Thus the large-formation cost is \(O(1+\ell)\), rather than
\(e^\ell\). For a single screening site, including one hard
avoidance site, \(\mathcal R_D=1\); the physical comparison is exact
and CC12 applies with no cost.

### 4.2 Tails and higher centered moments

The density bound in CC14 and CC12 give, for \(u\ge0\),

\[
 \boxed{
 \begin{aligned}
 \psi(|W_f-\widehat m|\ge u)
      &\le \min\{1,\,2e^{\ell-u^2/(2V)}\},\\
 \psi(W_f-m\ge u)
      &\le \min\{1,\,e^{\ell-(u+d)^2/(2V)}\},\\
 \psi(m-W_f\ge u)
      &\le \min\{1,\,e^{\ell-(u-d)_+^2/(2V)}\}.
 \end{aligned}}
 \tag{CC17}
\]

These tails retain a Gaussian decay rate with an additive formation
charge. For every integer \(n\ge1\), tail integration gives

\[
 \boxed{
 \|W_f-m\|_{L^{2n}(\psi)}
 \le\sqrt{2V}
       \left[\sqrt{\ell+\log2+n}+\sqrt\kappa\right].
 }
 \tag{CC18}
\]

Indeed the first line of CC17 says that
\((W_f-\widehat m)^2/(2V)\) is stochastically dominated by
\(\ell+\log2+E\), where \(E\) is an exponential random variable of
mean one. Its \(L^n\) norm is at most \(\ell+\log2+n\).
Minkowski and \(d\le\sqrt{2V\kappa}\) finish the proof. No centered
moment comparison is inferred merely by matching coefficients
of two moment-generating functions.

### 4.3 Further screening: displacement, entropy, and likelihood

Keep \(A\) fixed and set \(\psi_s=\psi_{A,h+sk}\), \(k\ge0\).
Let \(\ell_s=\log\mathcal R_D(p^{A,h+sk})\), which is nondecreasing.
For \(f\ge0\), association and Cauchy--Schwarz, followed by CC16,
give

\[
 \boxed{
 \begin{aligned}
 0\le E_{\psi_0}W_f-E_{\psi_1}W_f
      &\le \sqrt{V_f^A V_k^A}
                         \int_0^1\Phi(\ell_s)\,ds,\\
 D(\psi_1\Vert\psi_0)
      &\le V_k^A\int_0^1s\Phi(\ell_s)\,ds,\\
 D(\psi_0\Vert\psi_1)
      &\le V_k^A\int_0^1(1-s)\Phi(\ell_s)\,ds.
 \end{aligned}}
 \tag{CC19}
\]

In particular each entropy is at most
\(\frac12V_k^A\Phi(\ell_1)\). To verify the weights, let
\(F(s)=\log E_{\psi_0}e^{-sW_k}\).
Then \(F''(s)=\operatorname{Var}_{\psi_s}W_k\),
\(D(\psi_1\Vert\psi_0)=F'(1)-F(1)\), and
\(D(\psi_0\Vert\psi_1)=F(1)-F'(0)\).
These entropies also equal the entropies of the corresponding full
original bond laws, because their likelihood ratio depends only on
\(C\) and their conditional bond laws given \(C\) coincide.

For the same direction of further screening, the Rényi divergence
of any order \(\alpha>1\) obeys

\[
 \boxed{
 D_\alpha(\psi_1\Vert\psi_0)
   =\frac{F(\alpha)-\alpha F(1)}{\alpha-1}
   \le\frac{\alpha}{2}V_k^A\Phi(\ell_\alpha).
 }
 \tag{CC20}
\]

Subtracting the common affine part of \(F\), its numerator equals
\[
 (\alpha-1)\int_0^1sF''(s)\,ds
       +\int_1^\alpha(\alpha-s)F''(s)\,ds .
\]
The weights are nonnegative and have total
\(\alpha(\alpha-1)/2\), proving CC20. Only nonnegative screening
profiles occur along this integral. A spatial mixed covariance bound
with the exact kernel \(C_D(f,k)\) has not been transferred through
a general formation density: CC19 deliberately uses the two
diagonal free variances.

## 5. Conditional concentration throughout an avoidance experiment

Use the exact experiment of SC27--SC35. Independently of the original
ordinary-plus FK configuration, run Poisson marks of rates \(w_x\ge0\),
and condition on \(\mathcal E_T=\{C\cap A_T=\varnothing\}\) for a
fixed terminal horizon \(T<\infty\). Let \(\mathcal F_t\) reveal the
mark history through \(t\), and \(v=V_w^\varnothing\).
The FK posterior is exactly \(\psi_{A_t,(T-t)w}\).

The already paid SC formation process is

\[
 \begin{gathered}
 H_t=\mathcal R_D(q(t,A_t)),\qquad
 q_x(t,A)=
 \begin{cases}
 1,&x\in A,\\
 1-e^{-(T-t)w_x},&x\notin A,
 \end{cases}\\
 k_t=\log H_t,\qquad
 k_0=\log\mathcal R_D(1-e^{-Tw})
                         \le T^2v/2,\\
 E[H_\tau\mid\mathcal E_T]\le H_0,\qquad
 P\!\left(\sup_{t\le T}k_t\ge k_0+x
                    \,\middle|\,\mathcal E_T\right)\le e^{-x}.
 \end{gathered}
 \tag{CC21}
\]

Here \(x>0\), and \(\tau\le T\) is any stopping time of the
revealed-mark filtration; independent initial randomization is
allowed. The supermartingale is inherited from SC, not a new
assumption. The source need not have variance one; when it is
normalized, \(v\le1\).

For each realized posterior, let \(\widehat m_t(f)\) be its calibrated
physical minus-field plus-cluster mean, and
\(m_t(f)=E[W_f\mid\mathcal F_t,\mathcal E_T]\). Then, outside a
posterior event of probability at most \(e^{-x}\), simultaneously
for all \(t\le T\) and every nonnegative \(f\),

\[
 \boxed{
 \begin{gathered}
 \operatorname{Var}(W_f\mid\mathcal F_t,\mathcal E_T)
    \le V_f^{A_t}\Phi(k_0+x)
    \le V_f^\varnothing\Phi(k_0+x),\\
 0\le m_t(f)-\widehat m_t(f)
    \le\sqrt{2V_f^{A_t}a(k_0+x)}.
 \end{gathered}}
 \tag{CC22}
\]

The corresponding conditional tail and moment bounds CC17--CC18
hold on the same event with their state-dependent \(k_t\), or with
the upper value \(k_0+x\). In particular the conditional variance
cost is \(O(1+T^2v+x)\). This is a statement about every conditional
law along the revealed history; it does not assert that one sampled
FK mass stays within all those conditional confidence intervals
simultaneously.

### 5.1 Expected fluctuations at a stopped history

Fix a deterministic nonnegative \(f\), put \(V=V_f^\varnothing\),
and let \(\kappa_\tau\) be the posterior formation entropy from
CC14. Since \(\kappa_\tau\le k_\tau\) and
\[
 E[k_\tau\mid\mathcal E_T]
       \le\log E[H_\tau\mid\mathcal E_T]\le k_0,
\]
CC16 and Jensen yield

\[
 \boxed{
 \begin{aligned}
 &E\!\left[
      \operatorname{Var}(W_f\mid\mathcal F_\tau,\mathcal E_T)
      +(m_\tau(f)-\widehat m_\tau(f))^2
                         \,\middle|\,\mathcal E_T\right]\\
 &\hspace{20mm}\le V(1+2\sqrt{k_0}+2k_0)
       \le V(1+\sqrt2\,T\sqrt v+T^2v).
 \end{aligned}}
 \tag{CC23}
\]

The previous SC bound \(e^{k_0}V\) for the variance alone can still
be used if smaller. The new large-horizon cost is polynomial. Neither
estimate divides by \(P(\mathcal E_T)\).

### 5.2 A Gaussian tail for the stopped, posterior-centered residual

There is also an annealed tail for the actual residual
\(W_f-m_\tau(f)\), centered at its own posterior mean:

\[
 \boxed{
 \begin{gathered}
 P\!\left(|W_f-m_\tau(f)|\ge u
                   \,\middle|\,\mathcal E_T\right)
       \le\min\{1,\,3e^{\,k_0-u^2/(8V)}\},\\
 \|W_f-m_\tau(f)\|_{L^{2n}(\,\cdot\mid\mathcal E_T)}
       \le\sqrt{8V(k_0+\log3+n)},\qquad n\ge1.
 \end{gathered}}
 \tag{CC24}
\]

To prove it, the conditional first tail in CC17 and
\(E H_\tau\le e^{k_0}\) give
\[
 P(|W_f-\widehat m_\tau(f)|\ge u/2\mid\mathcal E_T)
       \le2e^{k_0-u^2/(8V)}.
\]
Also \(m_\tau(f)-\widehat m_\tau(f)
\le\sqrt{2Vk_\tau}\). Markov's inequality for \(H_\tau=e^{k_\tau}\)
therefore bounds the probability that this mean difference exceeds
\(u/2\) by \(e^{k_0-u^2/(8V)}\). The union bound proves the first
line. The second follows by the same exponential-tail integration
used in CC18. Thus higher centered moments are paid under the
actual stopped avoidance posterior, with no visited-site count
factor or rare-avoidance denominator.

A stopping rule that observes the hidden FK configuration or future
marks is outside this assertion. A response-selected mark law has
not been identified with this posterior.

## 6. Scope, overlap, and the remaining spatial problem

CC4--CC9 supply the previously unquantified positive adjacent
complementary-energy fraction in TU27. They remain valid after
hard avoidance and at nonzero screening bases. CC10 is its concrete
consequence for an original physical thermal deformation.

CC11--CC24 give a different gain: physical centered convex order,
logarithmic formation-entropy cost, and original-posterior
concentration. The formation polynomial and its path supermartingale
are inherited from SC; the logarithmic transfer and the cancellation
are the new deductions here.

The new session-6
[formation-clock-entropy.md](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/formation-clock-entropy.md)
was read in full at commit 150eea200aa9a1db5d78485121f9ad0b0a77b930.
Its FCB1--FCB3 relate iid formation-curvature stopping, the original
magnetic clock, and reverse entropy of the actual magnetic record.
Its FCB37--FCB42 charge an adaptive change of that iid experiment.
Those are different laws from the physical wired-set avoidance
posterior in CC21. No transfer between them is silently made here,
and no result from that note is required for these proofs.

The following issues remain open. A positive constant fraction in
CC4 need not improve a critical spatial exponent. The summed upper
bound CC10 still pays a volume-scale susceptibility. The concentration
estimates center at a physical or posterior mean, whose ordinary
boundary value is not bounded by these arguments. Although CC9 uses
pointwise boundary magnetization tending to zero, multiplying that
quantity by the block volume and dividing by its standard deviation
can still diverge. No uniform lower screening quantile, bounded
ordinary boundary load, or fixed-time nonlinear-response floor has
been proved.

## Sources and adoption

- van den Berg--Häggström--Kahn,
  [arXiv:math/0408176v1](https://arxiv.org/pdf/math/0408176v1),
  Theorem 2.1: finite inhomogeneous FK, \(q\ge1\), conditioned
  disconnection of two specified vertex sets; functions increasing
  in one cluster and decreasing in the other are associated.
  This exact scope proves CC11. Its downward-association consequence
  and preservation under negative vertex tilts were already proved
  in TU6--TU9.
- Ding--Song--Sun,
  [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
  Corollary 1.3/(1.4): entrywise spin covariance domination by the
  zero-field law on the same finite graph, for arbitrary real
  fields and hard pins. Multiplication by nonnegative source
  coefficients and integration along a real field line gives
  the spin bound used in CC12.
- Aizenman--Duminil-Copin--Sidoravicius,
  [Random Currents and Continuity of Ising Model's Spontaneous
  Magnetization](https://www.unige.ch/~duminil/publi/Ising3d.pdf),
  published in Communications in Mathematical Physics 334 (2015),
  719--742: vanishing of critical spontaneous magnetization for
  the original nearest-neighbor model on \(\mathbb Z^3\).
  Only this qualitative limit and ordinary plus-domain monotonicity
  enter CC9; no finite-size exponent is imported.
- [Thermal source comparison](thermal-source-comparison.md), TU2,
  TU6--TU9, TU15--TU19, TU27: source displacement, downward
  association, the conditional energy split and physical Russo
  decomposition used in CC10.
- [Screened cluster susceptibility](screened-cluster-susceptibility.md),
  SC12--SC16, SC30--SC35: exact calibrated formation density,
  the diagonal-free Wick bound for its logarithm, and the actual
  avoidance-posterior supermartingale. Their unchanged proofs are
  adopted rather than re-audited. All additional entropy,
  convex-order, fluctuation, and endpoint-cancellation steps are
  supplied above.

The full fixed-model non-Gaussian conformal-limit problem remains open.

