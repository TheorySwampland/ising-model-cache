# A slow heat-bath force for the compact magnetization probe

Author derivation, 2026-11-30. Use the critical infinite-volume free state and the compact nonnegative test \(\varphi\) of the [unit problem](../input/problem.md). Every site has a rate-one heat-bath clock. This note constructs a deterministic time filter that removes an entire band of Glauber frequencies tending down to zero while preserving the stationary Stein identity and its signed third-Hermite test. The sign needed for a non-Gaussian field remains open.

The time-dependent carré du champ and its exact cubic identity already occur in TR1–TR3. SB20–SB32 give the divergent instantaneous force and the static projection test. LN3–LN5 give the association and infrared estimates for local spatial averages. The additional steps here are a zero-momentum response for the compact-probe clock, concentration of the *relative* time-dependent carré du champ at that clock, and absolute removal of the high-frequency part of the normalized force. [Time response](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/time-response.md) · [Microscopic force](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/spectral-bridge.md) · [Local noise](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/local-noise.md)

## Filtered Stein identity

Write \(H=-L\ge0,\ P_t=e^{-tH}\), \(a_x=\varphi(x/R)/\sqrt{V_R}\), \(V_R=\mathbb E_\mu M_R(\varphi)^2\), \(Y=\sum_xa_x\sigma_x\), and \(d_R=\langle Y,HY\rangle\). The scalar product is in \(L^2(\mu)\) and \(\|Y\|_2=1\). Set
\[
q_R(t)=\langle Y,HP_tY\rangle,\qquad F_R(t)=\frac{HP_tY}{q_R(t)},\qquad D_R=3-\mathbb E_\mu Y^4 .
\]
There are deterministic times, common to all fixed such probes, satisfying
\[
t_R/\log R\longrightarrow\infty,\qquad
t_R\le(\log R)^2,\qquad q_R(t_R)\ge \tfrac12 d_R R^{-1/8}
\tag{1}
\]
for all sufficiently large \(R\). Let \(F=F_R(t_R)\). For \(g\in C^3(\mathbb R)\) with bounded third derivative,
\[
 \left|\langle F,g(Y)\rangle-\mathbb E g'(Y)\right|
 \le C_\varphi R^{-3/8}(1+\log R)^{12}\|g'(Y)\|_2
       +\tfrac13\|a\|_\infty^2\|g'''\|_\infty .
\tag{2}
\]
The exact linear normalization is \(\langle F,Y\rangle=1\). In particular, with \(h_3(y)=y^3-3y\),
\[
 \langle F-Y,h_3(Y)\rangle=D_R+O_\varphi(R^{-3/8}(1+\log R)^{12}).
\tag{3}
\]
For the spectral projection \(\Pi\) of \(H\), there are deterministic positive cutoffs \(\omega_R\to0\) with
\[
  \|\Pi_{[\omega_R,\infty)}F\|_2=O_\varphi(R^{-7/8}),\qquad
  \|\Pi_{[\omega_R,\infty)}Y\|_2\le d_R^{1/4}=o(1).
\tag{4}
\]
Consequently the limsup of the signed pairing in (3), even restricted to frequencies below \(\omega_R\), equals \(\limsup D_R\). The bare force \(HY/d_R\) has divergent \(L^2\) contribution from a fixed microscopic band. Equations (1)–(4) suppress that contribution before testing the linearity of the force. They do not impose boundedness on its entire low-frequency part.

## Zero-momentum response

Let \(m_x=\tanh(\beta_c\sum_{z\sim x}\sigma_z)\), \(v_x=1-m_x^2\), \(u_x=1-\sigma_xm_x\), and \(\nu=\mathbb E v_0>0\). Write \(\delta_x f=(f(\sigma^{x,+})-f(\sigma^{x,-}))/2\). The single-spin conditional expectation gives
\[
 k_t(z)=\langle H\sigma_0,P_t\sigma_z\rangle
       =\mathbb E[v_0\,\delta_0P_t\sigma_z]\ge0,\qquad
 b(t)=\frac1\nu\sum_z k_t(z).
\tag{5}
\]
The inequality uses attractiveness of the heat bath in the common-clock coupling. On the event that site 0 has no update, its two initial signs still differ at time \(t\). Thus \(k_t(0)\ge\nu e^{-t}\).

In the graphical construction, influence over lattice distance \(r\ge1\) requires a chronologically ordered nearest-neighbor chain of at least \(r\) update marks. The first \(r\) marks of such a backward chain have at most \(6^r\) choices of steps. For each choice their expected count is \(t^r/r!\), including paths revisiting a site, by the factorial moment formula for distinct Poisson times. Hence
\(\|\delta_0P_t\sigma_z\|_\infty\le\min\{1,(6et/r)^r\}\) at \(r=|z|_1\). The same bound controls influence across a spatial truncation distance \(r\). In particular (5) is summable. If \(r>A(1+t)\) for a sufficiently large numerical \(A\), the bound is at most \(e^{-3r}\). Splitting the sum there and using \(k_t(0)\ge\nu e^{-t}\) shows
\[
 \sum_z |z|_1^2 k_t(z)\le C(1+t)^2\sum_z k_t(z).
\tag{6}
\]

Put \(S=\sum a_x^2\), so \(d_R=\nu S\), and \(C_R(z)=\sum_xa_xa_{x+z}\). Exactly \(S-C_R(z)=\frac12\sum_x(a_x-a_{x+z})^2\). The Riemann sum for \(\varphi^2\) gives \(S\asymp_\varphi R^3/V_R\). Each unit translation has squared difference at most \(C_\varphi S/R^2\) by smoothness and compact support. Telescoping in \(\ell^2\) gives \(0\le1-C_R(z)/S\le C_\varphi |z|_1^2/R^2\). Translation invariance, (5) and (6) yield
\[
  q_R(t)=\sum_z k_t(z) C_R(z),\qquad
  0\le1-\frac{q_R(t)}{d_R b(t)}\le C_\varphi\frac{(1+t)^2}{R^2}.
\tag{7}
\]
For a fixed time this proves convergence of the finite-probe response to the same function \(b\) for every probe.

The spectral theorem makes \(q_R(t)/d_R\) the Laplace transform of the probability measure \(\lambda\langle Y,\Pi(d\lambda)Y\rangle/d_R\). Its first moment is bounded uniformly. Indeed \(H\sigma_x=\sigma_x-m_x\) is conditionally centered given the other spins and is supported on the closed unit star of \(x\). Thus \(\langle H\sigma_x,H\sigma_y\rangle=0\) unless \(x=y\) or \(x\sim y\), and \(\|HY\|_2^2\le CS\). Tightness and (7) give a probability measure \(\kappa\) with \(b(t)=\int e^{-t\lambda}\,d\kappa(\lambda)\).

Critical free-state heat-bath ergodicity gives \(\langle\sigma_0,P_T\sigma_z\rangle\to0\) for each \(z\). Its negative time derivative is \(k_T(z)\), so Tonelli and divergence of the critical susceptibility give
\[
  \int_0^\infty b(t)\,dt=\nu^{-1}\sum_z \mathbb E[\sigma_0\sigma_z]=\infty.
\tag{8}
\]
In particular \(\kappa([0,\eta])>0\) for every \(\eta>0\), allowing an atom at zero. The bound \(b(t)\ge \kappa([0,\eta])e^{-\eta t}\) gives \(\log b(t)/t\to0\). Ergodicity here uses critical uniqueness and the fact that the kernel of the closed heat-bath Dirichlet form consists of tail-measurable functions. [Original-state semigroup and susceptibility input](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/semigroup-stein.md)

For \(R>e\), choose \(t_R\) as the maximum of \(t\in[0,(\log R)^2]\) for which \(b(t)\ge R^{-1/8}\). Continuity and \(b(0)=1\) ensure it exists. Every fixed multiple \(A\log R\) eventually qualifies by (8) and the exponential lower bound with \(\eta<1/(8A)\). This proves (1) using (7).

## Spatial concentration at the selected time

The time-dependent carré du champ is
\[
 U_t=\sum_xa_xu_x\,\delta_xP_tY,\qquad \mathbb E U_t=q_R(t).
\]
For \(t\le(\log R)^2\) take an integer \(\ell=\lceil A'(1+\log R)^2\rceil\), with \(A'\) sufficiently large. Truncate \(\delta_xP_tY\) to terms \(y\in B_\ell(x)\) in its defining sum, evolving inside \(B_{2\ell}(x)\) with a fixed plus exterior. Balls use graph distance. The resulting \(g_x\) is measurable in \(B_{2\ell}(x)\), has supremum at most \(C\ell^3\|a\|_\infty\), and satisfies
\[
 \|g_x-\delta_xP_tY\|_\infty\le C\|a\|_\infty e^{-c\ell}.
\tag{9}
\]
For the discarded sites sum the graphical tail after (5) over distance \(r>\ell\). For each retained site, changing the exterior requires influence crossing at least \(\ell\) steps, at both spin values in the difference. The polynomial number of retained sites is absorbed into the exponential.

Set \(J=S^{-1}\sum_xa_xu_x g_x\). The deterministic error between \(J\) and \(U_t/S\) is at most \(Ce^{-c\ell}\), since \(\sum_x a_x\|a\|_\infty\le C_\varphi S\). Using \(a_x\|a\|_\infty/S\le C_\varphi R^{-3}\), the half-oscillation of \(J\) at \(z\) is bounded by \(C_\varphi\ell^6R^{-3}\) supported in a cube of radius \(C_\varphi R+2\ell\). One factor \(\ell^3\) bounds each truncated gradient, the other counts its possible centers \(x\). The zero-field association inequality LN3 bounds \(\operatorname{Var}(J)\) by the covariance quadratic form of that oscillation envelope. The infrared estimate \(\chi_r=\sum_{|z|_\infty\le r}G(z)\le Cr^2\) then gives
\[
  \operatorname{Var}(J)\le C_\varphi\,\ell^{12}R^{-6}R^3\chi_{C_\varphi R+4\ell}
       \le C_\varphi\,\ell^{12}/R.
\]
The argument works for any \(\ell\ge A'(1+t+\log R)\) with \(\ell=o(R)\), adjusting \(A'\) if needed. Thus at the time in (1)
\[
    \|U_{t_R}/q_R(t_R)-1\|_2
       \le C_\varphi R^{-3/8}(1+\log R)^{12}.
\tag{10}
\]

## Weak force and spectral cutoff

At each fixed \(R\), \(Y\) has finite support in the spin coordinates. Write \(Y=B_x+a_x\sigma_x\). The Dirichlet form and conditional averaging give
\[
\begin{aligned}
 \langle HP_tY,g(Y)\rangle
 &=\sum_xa_x\mathbb E\!\left[v_x\delta_xP_tY\,
             \tfrac12\int_{-1}^1 g'(B_x+a_xs)\,ds\right],\\
 \mathbb E[U_tg'(Y)]
 &=\sum_xa_x\mathbb E\!\left[v_x\delta_xP_tY\,
             \tfrac{g'(B_x+a_x)+g'(B_x-a_x)}2\right].
\end{aligned}
\]
The error of the trapezoidal rule is at most \(a_x^2\|g'''\|_\infty/3\). All weights preceding this error are nonnegative and sum in expectation to \(q_R(t)\). Dividing by that quantity and using (10) proves (2). With \(g=h_3\), \(\mathbb E g'(Y)=0\), \(\|g'(Y)\|_2\le3\sqrt2\) by the ferromagnetic fourth-moment bound, and \(\|a\|_\infty^2=O_\varphi(R^{-3})\) by \(V_R\ge\sum_x\varphi(x/R)^2\). Since \(\langle Y,h_3(Y)\rangle=-D_R\), (3) follows. In this relation the pairing of the filtered force itself with \(h_3(Y)\) tends to zero. A persistent positive signal requires an independent estimate on the force *after* subtracting its prescribed linear component \(Y\).

The positive cube inside the support gives \(V_R\ge c_\varphi R^3\chi_{c_\varphi R}\) by overlap counts and nonnegative correlations. Its containing cube gives \(V_R\le C_\varphi R^3\chi_{C_\varphi R}\le C_\varphi R^5\). Hence \(c_\varphi R^{-2}\le d_R\to0\). For each \(\omega>0\), (1) and the finite-range force covariance give
\[
  \|\Pi_{[\omega,\infty)}F\|_2
     \le C_\varphi R^{1/8}d_R^{-1/2}e^{-\omega t_R}
     \le C_\varphi R^{9/8}e^{-\omega t_R}.
\]
Take \(\omega_R=\max\{2\log R/t_R,\sqrt{d_R}\}\). The energy bound \(\|\Pi_{[\omega_R,\infty)}Y\|_2^2\le d_R/\omega_R\) gives (4). The last claim about the pairing follows by Cauchy–Schwarz and the uniform sixth moment \(\mathbb E Y^6\le15\).

## A polynomial time window on some scales

Equation (8) implies there are \(t_j\to\infty\) with \(b(t_j)\ge t_j^{-2}\). Set \(R_j=t_j^{20}\). At \(t=t_j\), (7) gives \(q_R(t)/d_R\ge\tfrac12R^{-1/10}\). In (9)–(10) use \(\ell=\lceil A'(1+t+\log R)\rceil\). The relative concentration error is \(O_\varphi(R^{1/10+6/20-1/2})=O_\varphi(R^{-1/10})\). Therefore (2)–(4) hold there with the Stein concentration error \(O_\varphi(R^{-1/10})\) and the genuine power clock \(t=R^{1/20}\). These scales are selected by dynamical response; alignment with any putative static Binder lower bound requires proof. The all-scale choice (1) remains available on any prescribed static subsequence.

The outstanding estimate is a positive lower bound for the signed, slow, linearly orthogonal pairing in (3) along unbounded scales, or another witness in the original spin law. Neither a positive dynamical response \(b(t)\) nor concentration of \(U_t/q_R(t)\) supplies the sign. The [compact-probe field interface](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md) explains how a positive original Binder limsup would yield a non-Gaussian field tangent.
