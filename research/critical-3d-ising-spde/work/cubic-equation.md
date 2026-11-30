# A cubic equation for the critical spin and its separated Wick response

Author derivation, 2026-11-30. A positive reweighting of the one-site heat bath gives an exact cubic drift for the original nearest-neighbor Ising model. Its jump martingale has a Brownian limit on the susceptibility clock. In the normalization of a cube of the magnetic field, the instantaneous conditional fluctuation has root mean square comparable to \((R^2/\chi_R)^{3/2}\). A scalar multiple of the spin cannot remove that fluctuation. A test on three distant initial magnetic sources separates the time averages of the native and smoothed cubic even after an arbitrary scalar mass subtraction, if the original Binder deficit tends to zero. The physical time window grows at least as \(R^{4/5}\) on the specified records. [Model and fixed probe](../input/problem.md)

## The local equation

Write \(t=\tanh(2\beta_c)\), \(N_x=\{j:j\sim x\}\), \(S_x=\sum_{j\in N_x}\sigma_j\), and \((L\sigma)_x=6\sigma_x-S_x\). Sums over subsets of \(N_x\) count each subset once. Define
\[
\begin{split}
 A_x&=5+t^2\sum_{\{i,j\}\subset N_x}\sigma_i\sigma_j,\\
 C_x&=t^2\sum_{\{i,j\}\subset N_x}\sigma_x\sigma_i\sigma_j
       -\frac{t^3}{4}\sum_{\{i,j,k\}\subset N_x}\sigma_i\sigma_j\sigma_k,\\
 E_x&=C_x+5\sigma_x-\frac{5t}{2}S_x .
\end{split}                                                        \tag{1}
\]
The exact one-site equation is
\[
 E_x=A_x(\sigma_x-m_x),\qquad m_x=\tanh(\beta_c S_x),\qquad
 \mu(E_x F)=\mu\big[A_x(1-m_x^2)\partial_x F\big],                 \tag{2}
\]
where \(\partial_x F=(F(\sigma^{x,+})-F(\sigma^{x,-}))/2\). Indeed
\[
 A_x=5-3t^2+t^2 S_x^2/2,\qquad
 \sum_{\{i,j,k\}\subset N_x}\sigma_i\sigma_j\sigma_k
                        =(S_x^3-16S_x)/6.
\]
The identity \(A_x m_x=5t S_x/2+(t^3/4)\sum_{\{i,j,k\}\subset N_x}\sigma_i\sigma_j\sigma_k\) follows at \(S_x=0,2,4,6\) using the double- and triple-angle formulas, and at negative \(S_x\) by oddness. Conditional expectation over \(\sigma_x\) gives (2). Since \(5-3t^2\le A_x\le5+15t^2\), the local generator \(\mathcal L F=\sum_x A_x(\mu[F\mid\sigma_{\ne x}]-F)\) is reversible for the original Gibbs law and \(-\mathcal L\sigma_x=E_x\). Its Dirichlet form is bounded on both sides by constants times the usual heat-bath form. One may first use sites with full stars in a finite free box and then exhaust at fixed observables.

The positive rate in (2) absorbs the fifth-degree term of the usual six-neighbor conditional mean. The earlier formulas retain that term with its exact coefficient, and a three-terminal identity has a different geometry. The auxiliary Langevin representation gives the same spin equilibrium through added Gaussian coordinates. Formula (2) uses physical spins for every coordinate. [Six-neighbor DLR expansion (N6a)–(N6d)](../../critical-3d-ising-ope-scale/work/stopped-scale-response.md) · [Six-neighbor Appell expansion](../../critical-3d-ising-conformal-limit-phase-2-session-10/work/six-neighbor-appell.md) · [Lattice Langevin representation](lattice-langevin.md)

Let \(V_R=\mu(M_R(\varphi)^2)\), \(u_R=\sqrt{V_R}/R^3\), and write \(f_R(x)=f(x/R)\). Then \(u_R^2\asymp_\varphi\chi_R/R^3\). For any \(F\) measurable outside the support of \(f_R\), (2) gives
\[
 \mu\left[F\frac{\sum_x f_R(x)\{C_x+5(1-3t)\sigma_x\}}{R^3u_R^3}\right]
   =-\frac{5t}{2R^2u_R^2}\,
       \mu\left[F\frac{\sum_x R^2(Lf_R)(x)\sigma_x}{\sqrt{V_R}}\right].       \tag{3}
\]
The magnetic readout on the right has bounded \(L^2\) norm for fixed smooth compactly supported \(f\). This follows from \(|R^2Lf_R|\le C_f\) on a fixed enlarged compact set and the variance comparison for fixed shapes. Thus (3) is \(O_f((R/\chi_R)\|F\|_2)\), which tends to zero at every large scale by \(\chi_R\gtrsim R^{4/3}\). If \(E_x\) is also subtracted on the left, the equality of the two random observables holds before testing. In the larger normalization \(R^2/\sqrt{V_R}\) the resulting field is exactly \(-5t/2\) times the magnetization tested on \(R^2 Lf_R\). Along a convergent magnetic subsequence it gives the descendant \(-5t/2\) times the field tested on \(-\Delta f\). The discrete test approximates \((-\Delta f)_R\) to \(O_f(R^{-2})\), with the same variance control. [Susceptibility and fixed-shape comparison](spatial-field-screen.md)

## Positive contact variance

The covariance of \(E_x,E_y\) vanishes for \(|x-y|_1>1\) by (2). For any real finitely supported \(a\) and any spin-linear observable \(Z\), conditioning on the complete odd sublattice gives
\[
 \operatorname{Var}\Big(\sum_x a_x E_x+Z\Big)
 \ \ge\ \frac{t^6}{16}\operatorname{sech}^6(6\beta_c)
                           \sum_{x\ {\rm odd}} a_x^2.                 \tag{4}
\]
Indeed the even spins are conditionally independent with conditional variances at least \(\operatorname{sech}^2(6\beta_c)\). For each odd \(x\) select \(T_x=\{x-e_1,x+e_1,x+e_2\}\). Its three vertices have exactly one common neighbor, since the first two have only \(x\). In the multilinear polynomial in the even spins the coefficient of this triple is precisely \(-t^3a_x/4\). An even-centered term has degree at most one, and an odd-centered term involving its center has degree at most two in these spins. Replacing the three coordinates by their conditionally centered versions preserves the top coefficient. These distinct centered products are mutually orthogonal given the odd spins. Their squared norms give (4). The parity-reversed argument also holds.

For \(a=f_R\), \(f\ne0\), the finite covariance range gives the matching \(O_f(R^3)\) upper bound for the score alone. Periodic Riemann sums and (4) show that \(\gamma_E=\sum_{z}\mu(E_0E_z)>0\). The earlier theorem for bounded conditional fluctuations therefore gives
\[
 R^{-3/2}\sum_x f_R(x)E_x\ \Longrightarrow\
 N\!\left(0,\gamma_E\int f^2\right)
\]
jointly with, and independent in the limit of, every convergent magnetic cylinder. Its hypotheses hold since (2) is a bounded one-site conditional fluctuation, \(R^{3/2}/\sqrt{V_R}\to0\), and magnetic readouts have the uniform Gaussian moment bound. [Conditional-noise theorem (CN2)–(CN11), (CN22)](../../critical-3d-ising-conformal-limit-phase-2-session-9/work/contact-gaussian-sector.md)

Consequently a scalar mass subtraction cannot give a tight native cubic on a sequence with \(\chi_R/R^2\to0\). For example take \(f=\varphi\). The raw cubic normalized by \(R^3u_R^3\), plus any deterministic multiple of \(Y_R\), is
\[
 k_R W_R+b_R Y_R+O_{L^2}(R/\chi_R),\qquad
 W_R=R^{-3/2}\sum_x\varphi_R(x)E_x,\qquad
 k_R=R^{-3/2}u_R^{-3}\asymp_\varphi(R^2/\chi_R)^{3/2}.
\]
Here \(b_R\) includes the mass in (1), and the error is the explicit Laplacian from (3). Along any subsequence with \(b_R/k_R\) bounded, extract a limit of this ratio and of the magnetic marginal. Division by \(k_R\to\infty\) then gives an independent nondegenerate normal plus that multiple of the magnetic marginal, which has a continuous law. Along a subsequence with \(|b_R|/k_R\to\infty\), division by \(b_R\) leaves \(Y_R+o_{L^2}(1)\), and \(\mu Y_R^2=1,\ \mu Y_R^4\le3\) gives a fixed positive escape probability. A tight subsequence is excluded in either case. The physical root mean square of the score alone is comparable to \(k_R\). The zero classical amplitude in the unit's current infrared result puts all sufficiently large scales in this regime. [Physical two-point estimate](../output/status.md) · [Compensation by Gaussian site amplitudes in the Langevin lift](transport-correction.md)

## A distant test with scalar mass removed

Work now on the unbounded axial records where \(G(i,j)\asymp u_R^2\) for two points in prescribed macroscopically separated windows of sufficiently small fixed diameter, and
\[
 \frac{u_r^2}{u_R^2}\le C (R/r)^{3/2}\qquad(1\ll r\le R).
                                                                    \tag{5}
\]
These are the record estimates often denoted SQ. Both follow from the axial envelope, its monotone lower bound through the chosen windows, and the variance comparison above. They allow classical Coulomb amplitude zero and include the endpoint exponent \(3/2\). Take a small near cube and three separated far cubes inside an open set where \(\varphi\) is bounded below, with the entire configuration fitting the record margin. Let \(f\) be a nonnegative nonzero smooth bump in the near cube, and \(g_j\) such bumps in the far cubes. Put \(Y_j=\Psi_R(g_j)\), \(X=\Psi_R(f)\), and \(D_R=-\kappa_4(Y_R)\). [Axial record (WC4)](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md) · [Original current lower bound and the same-scale susceptibility bounds](separated-deficit.md)

For three centered spin-linear variables set
\[
 W(U,V,T)=UVT-\mu(UV)T-\mu(UT)V-\mu(VT)U.
\]
Use the actual lattice covariance at each smoothing width. The far observable will be
\[
 H_R=W(Y_1,Y_2,Y_3)-\alpha_R Y_1,\qquad
 \alpha_R=\frac{\kappa_4(X,Y_1,Y_2,Y_3)}{\mu(XY_1)},\qquad
 \mu(XH_R)=0,\quad |\alpha_R|\le C D_R,\quad \|H_R\|_2\le C.         \tag{6}
\]
The two-point legs from (5) give \(\mu(XY_1)\ge c\). The fourth kernel has one sign and all four source coefficients are bounded by a fixed multiple of those of \(Y_R\). The sixth moment bound gives the stated \(L^2\) control. The test \(H_R\) is a function only of the three far windows. [Fourth-kernel comparison](spatial-field-screen.md)

Let \(C^W_{x,0}\) denote (1)'s cubic \(C_x\) with each spin triple replaced by \(W\) of those three spins. Write \(g=G(e_1)\) and \(h=\sum_{\{i,j\}\subset N_0}G(i-j)\). Restoring its internal pair contractions in (1) gives
\[
 \begin{split}
 E_x &= C^W_{x,0}+\lambda\sigma_x-B(L\sigma)_x,\\
 B&=-5t/2+5t^2g-t^3 h/6,\qquad
 \lambda=5+t^2 h+6B .
 \end{split}                                                        \tag{7}
\]
For a fixed surviving neighbor the centered triples contribute \(5t^2g\) to the linear coefficient. Among the peripheral triples the two contracted neighbors run over the pairs omitting this neighbor. By cubic symmetry their correlations sum to \(2h/3\), giving the last term of \(B\). The coefficient of the surviving center is \(5+t^2h\). Thus the fixed counterterm \(-B L\sigma\) makes \(C^W_{x,0}\) equal to the conditional fluctuation modulo a scalar multiple of the spin.

## Response at a mesoscopic width

Choose a fixed nonnegative smooth compactly supported kernel positive at zero. For integer \(r\ge1\) normalize its translate and rescaling at lattice site \(x\) to a probability \(p_{x,r}\), and put \(S_{x,r}=\sum_i p_{x,r}(i)\sigma_i\). At \(r=0\) put \(S_{x,0}=\sigma_x\). Set \(C^W_{x,r}\) equal to the cubic in (1) with each triple replaced by \(W(S_{i,r},S_{j,r},S_{k,r})\) at the original three sites. For \(r\le c_0 R\) with \(c_0\) sufficiently small, all of these kernels lie in the near region separated from the far sources. Define
\[
 Q_{R,r}=\frac{1}{R^3 u_R^3}\sum_x f_R(x)
                   [C^W_{x,r}-B(L\sigma)_x],\qquad
 T_{R,r}=\frac{u_r^2}{u_R^2}\sqrt{D_rD_R}.                         \tag{8}
\]
Equation (7), exterior centering, and (6) give the exact native relation \(\mu(Q_{R,0}H_R)=0\). Any scalar counterterm \(b_{R,r}X\) drops out of this relation and from every response at width \(r\).

For \(r\) sufficiently large put \(F_{xj}=\mu(S_{x,r}Y_j)/u_R\) and
\[
 P_{R,r}=6(15t^2-5t^3)\,R^{-3}\sum_x f_R(x)\prod_{j=1}^3 F_{xj}.
\]
On the records, \(c\le P_{R,r}\le C\) uniformly in \(r\le c_0R\). The same original measure satisfies
\[
 \left|\mu(Q_{R,r}H_R)-P_{R,r}\right|
 \le C\left[T_{R,r}+T_{R,r}^{3/2}+r^{-1}+D_R\,R/\chi_R\right].      \tag{9}
\]
The following proof uses no integrability of a continuum Wick cube near a triple collision.

For a nonnegative spin-linear source \(U\) write \(d(U)=(-\kappa_4(U))^{1/4}\). The positive-cone triangle inequality and the nonnegative fourth and sixth signed kernels give for \(n=4,6\)
\[
 |\kappa_n(U_1,\ldots,U_n)|\le C_n\prod_{i=1}^n d(U_i).              \tag{10}
\]
Indeed normalize each source to \(d=1\). Their sum has \(d\le n\). Its pure signed fourth cumulant is at most \(n^4\), and its pure sixth cumulant is at most \(C n^6\) by the scalar Lee–Yang bound \(\kappa_6(U)\le C[-\kappa_4(U)]^{3/2}\). The expansion of each pure cumulant contains only terms of the same sign and includes every permutation of the mixed term. A zero source follows by continuity. These bounds also hold when occurrence positions coincide. [Positive-cone fourth form](spatial-field-screen.md) · [Lee–Yang cumulant bound for a positive source](separated-deficit.md) · [Camia, Jiang and Newman, equations (5)–(7)](https://arxiv.org/html/2207.12247v2#S1.SS1)

Uniformly in the near sites, \(d(S_{x,r}/u_R)\le C(u_r/u_R)D_r^{1/4}\), while \(d(Y_j)\le C D_R^{1/4}\). In fact \(p_{x,r}\le C r^{-3}\) inside a cube of size \(O(r)\). Finitely many translates of the scale-\(r\) positive plateau of \(\varphi\) cover that cube. Apply monotonicity, translation invariance and the positive-cone triangle inequality. For the far sources the single plateau at scale \(R\) suffices.

For triples \(U=(U_1,U_2,U_3)\) and \(Y=(Y_1,Y_2,Y_3)\), the sixth-moment expansion gives
\[
 \mu[W(U)W(Y)]
 =\sum_{\pi\in S_3}\prod_{i=1}^3 \mu(U_iY_{\pi(i)})
  +\sum_{i,j=1}^3\mu(U_iY_j)\,\kappa_4(U_{\widehat i},Y_{\widehat j})
  +\kappa_6(U_1,U_2,U_3,Y_1,Y_2,Y_3).                               \tag{11}
\]
The hats retain the other two entries of each triple. Internal pairs cancel in the product of the two Wick subtractions. For three near entries \(S_{x+v,r}/u_R\), (5) bounds all the crossed covariances above and below. Formula (10) bounds the nine fourth corrections by \(CT_{R,r}\) in total and the sixth correction by \(CT_{R,r}^{3/2}\). Furthermore \(\mu[W(U)Y_1]=\kappa_4(U_1,U_2,U_3,Y_1)\). After multiplication by \(|\alpha_R|\) its bound is \(C D_R^{1/2}T_{R,r}^{3/2}\). [Earlier microscopic triple expansion (S19a)–(S19c)](../../critical-3d-ising-ope-scale/work/smooth-readout-response.md) · [Two Wick triples with repeated occurrences](../../critical-3d-ising-conformal-limit-phase-2-session-10/work/cubic-terminal-sign.md)

For any \(|v|_1\le1\) the probability kernels at \(x,x+v\) differ by \(O(r^{-1})\) in \(\ell^1\), by a first difference of the smooth lattice weights. The single-site crossed leg throughout their supports is bounded by \(Cu_R\). In (11) every crossed covariance can therefore use \(F_{xj}\) at cost \(O(r^{-1})\). The 15 center triples and 20 peripheral triples give coefficient \(15t^2-5t^3>0\). Finally \(\mu[\Psi_R(R^2Lf_R) H_R]=O(D_R)\), with the notation for the lattice test from (3). Its pairing with \(W(Y)\) is a mixed fourth cumulant bounded by \(CD_R\) after domination of the absolute coefficients by a fixed multiple of \(\varphi_R\) on the enlarged near support. Its pairing with \(\alpha_R Y_1\) has the same bound. This pays the fixed Laplacian in (8) at cost \(O(D_R R/\chi_R)\) and proves (9).

In particular, along these records if \(D_R\to0\), take \(r=\lceil R D_R^\eta\rceil\) with any fixed \(0<\eta<1/3\). Then \(T_{R,r}\to0\) by (5) and \(D_r\le2\). These widths tend to infinity, for instance by the current floor \(D_R\gtrsim R^{-2/5}[\log(2+R)]^{-7/5}\) on the chosen records. At \(r=\lceil K R D_R^{1/3}\rceil\) the right side of (9) is below half the fixed lower bound for \(P_{R,r}\) if \(K\) is a sufficiently large constant. If \(D_n\to0\) on the full sequence, \(K=1\) already gives an \(o(1)\) error since \(D_r\to0\). On strict records with envelope exponent \(p'<3/2\), the same assertions use \(1/(2p')\) in place of \(1/3\), using the current floor on those records to ensure diverging widths. [Record floor](separated-deficit.md) · [Strict envelope and fixed-scale smoothing estimates](dynamic-wick-square.md)

For each of these widths with a positive response, Cauchy–Schwarz and (6) also give
\[
 \inf_{b\in\mathbb R}\|Q_{R,r}-Q_{R,0}+bX\|_2\ge c_{f,g,t}>0
\]
for all sufficiently large selected \(R\).

## The stationary jump martingale

Run the weighted heat bath (2) from \(\mu\), and put
\[
 \tau_R=V_R/R^3\asymp\chi_R,\qquad
 g_R=\tau_Ru_R^2=\tau_R^2/R^3,\qquad X_R^f(s)=\Psi_R(f)(\sigma_{\tau_Rs}).
\]
Write \(N_R^f\) for its compensated jump martingale. The actual flip intensity at \(x\) is \(A_x(1-\sigma_x m_x)/2\). The drift and bracket are therefore
\[
\begin{split}
 N_R^f(s)&=X_R^f(s)-X_R^f(0)
         +\frac{\tau_R}{\sqrt{V_R}}\int_0^s\sum_x f_R(x)E_x(\sigma_{\tau_Rv})\,dv,\\
 \langle N_R^f,N_R^h\rangle_s
   &=2\int_0^s R^{-3}\sum_x f_R(x)h_R(x)
           A_x(1-\sigma_xm_x)(\sigma_{\tau_Rv})\,dv .
\end{split}                                                        \tag{12}
\]
Let \(\nu=\mu[A_0(1-m_0^2)]>0\). For any finite list of smooth compact probes the martingales converge in path law to Brownian motions with covariance \(2\nu(s\wedge s')\int fh\). To check the bracket, the local observable \(A_x(1-\sigma_xm_x)\) is bounded with mean \(\nu\). Translation ergodicity of the unique critical state gives convergence of the weighted spatial average to \(\nu\int fh\) in \(L^1\), by first approximating the test by step functions on cubes. Stationarity bounds the expected supremum of the bracket error on \([0,T]\) by \(2T\) times the same static \(L^1\) error. The jumps in each probe are bounded by \(2\|f\|_\infty/\sqrt{V_R}\). These give the predictable-bracket and Lindeberg hypotheses of the martingale functional central limit theorem. The Brownian limit is independent of any subsequential initial magnetic cylinder. A bounded nonnegative tilt by that initial cylinder preserves the martingale and its bracket, and preserves bracket convergence whenever the tilt normalizer stays bounded below. Applying the same limit under these tilts gives joint factorization. This temporal noise and the static spatial noise in (4) have separate constructions. [Rebolledo, *Central limit theorems for local martingales*](https://doi.org/10.1007/BF00587353) · [Critical-state heat-bath input](filtered-force.md)

In terms of the original cubic \(C_x+5(1-3t)\sigma_x\) from (3), the spatial Laplacian part of the integrated drift in (12) has \(L^2\) norm at most \(C_{f,T}\tau_R/R^2\) uniformly for \(s\le T\), including the time supremum by the triangle inequality. It tends to zero when the classical amplitude vanishes. The prefactor of the time integral of that mass-corrected cubic, expressed in the \(R^3u_R^3\) normalization, is \(g_R\). This identifies the drift and its scale using the original trajectory. Identification of a continuum drift still requires a limit of this time integral.

## Three distant initial sources on a genuine time interval

For \(P_v=e^{v\mathcal L}\) and \(s>0\) define
\[
 J_s(F,H)=s^{-1}\int_0^s \mu[(P_{\tau_R v}F)H]\,dv,\qquad
 H_{R,s}=W(Y_1,Y_2,Y_3)-\frac{J_s(X,W(Y_1,Y_2,Y_3))}{J_s(X,Y_1)}\,Y_1.
                                                                    \tag{13}
\]
Then \(J_s(X,H_{R,s})=0\) exactly. The coefficient is \(O(D_R+\sqrt s)\) for all sufficiently small \(s\), uniformly on the selected records. In fact the Dirichlet energies of \(X,Y_j,W(Y_1,Y_2,Y_3)\) are all at most \(C/\tau_R\). For the cubic, a single-site difference in a far window has a bounded coefficient \(C/\sqrt{V_R}\) times the product of the other two readings minus their covariance. The three disjoint supports and the fourth-moment bound give the asserted energy by summation over the \(O(R^3)\) sites. The spectral theorem gives \(\|(P_{\tau_R v}-I)H\|_2\le\sqrt{\tau_R v\,\mathcal E(H,H)}\). Apply this estimate to \(Y_1,W(Y_1,Y_2,Y_3)\) in (13), and use (6). In particular the denominator stays positive, the coefficient differs from \(\alpha_R\) by \(O(\sqrt s)\), and \(\|H_{R,s}\|_2\le C\).

In the same interval the native cubic obeys the exact identity and bound
\[
 g_R J_s(Q_{R,0},H_{R,s})
   =s^{-1}\mu[X(I-P_{\tau_Rs})H_{R,s}],\qquad
                   |J_s(Q_{R,0},H_{R,s})|\le C/g_R.                  \tag{14}
\]
Indeed (7) gives \(g_R Q_{R,0}=\tau_R(-\mathcal L)X-\tau_R\lambda X\), and (13) removes the second term. Reversible Cauchy–Schwarz for \(I-P_{\tau_Rs}\) bounds the numerator by \(\tau_Rs\sqrt{\mathcal E(X,X)\mathcal E(H_{R,s},H_{R,s})}\le Cs\).

In contrast the error of replacing \(\mu(Q_{R,r}H_R)\) in (9) by \(J_s(Q_{R,r},H_{R,s})\) is
\[
 C\sqrt s\,\left[(u_r/u_R)^3+R/\chi_R\right].                      \tag{15}
\]
This follows by the same spectral estimate for the far functions. The Wick moment bound \(\|S_{x,r}\|_6\le C u_r\), from a fixed number of translated positive envelopes of width \(r\), bounds the \(L^2\) norm of the averaged cubic by \(C(u_r/u_R)^3\). Its Laplacian has \(L^2\) norm bounded by \(C R/\chi_R\). For \(r=\lfloor\epsilon R\rfloor\), fixed \(0<\epsilon<c_0\), and \(D_R\to0\), (9) and (15) give a fixed positive response throughout a sufficiently short fixed fraction \(s=s(\epsilon)>0\) of the susceptibility clock. If \(g_R\to\infty\), (14) makes the native response vanish in the same time interval. This condition holds on the strict records where \(\chi_R/R^{3/2}\to\infty\).

One can also retain moving widths on the unrestricted records, including the endpoint exponent \(3/2\). Take physical time \(U_R=R^{4/5}\), \(s=U_R/\tau_R\), and \(r=\lceil K R D_R^{1/3}\rceil\) with a sufficiently large fixed \(K\), assuming \(D_R\to0\). The current floor above, \(\tau_R\ge cR^{3/2}\), and (5) give
\[
 \sqrt s\,(u_r/u_R)^3
   \le C R^{-7/20}D_R^{-3/4}
   \le C' R^{-1/20}[\log(2+R)]^{21/20}\longrightarrow0.
\]
The right side of (15) vanishes. On this time interval the native right side of (14) has a stronger bound from the spatial separation. For \(0\le v\le U_R\) and \(x\) in the near support,
\[
                  \|\partial_x P_v H_{R,s}\|_\infty
                              \le C R^C e^{-cR}.                       \tag{16}
\]
To see this, use proposal clocks of rate \(5+15t^2\) and an independent uniform mark to generate the correct flip rate from the central spin and six neighbors. A perturbation at \(x\) can reach a far support only through chronologically ordered neighboring proposals over at least \(\delta R\) steps. A union bound over nearest-neighbor paths gives \(\sum_{n\ge\delta R}(6(5+15t^2)v)^n/n!\le e^{-cR}\) in this time interval. Rejected proposals cannot speed up a passage. The far observable has a polynomial supremum since the three normalized sources each have at most \(O(R^3)\) coefficients of size \(O(V_R^{-1/2})\). This proves (16). The same graphical construction defines the stationary infinite-volume process from its finite-range bounded rates.

In the Dirichlet pairing \(\mu[((-\mathcal L)X)P_v H_{R,s}]\), the gradients of \(X\) lie in that near support. By (2), (16) and bounded rates the pairing is \(O(R^C e^{-cR})\). Thus (13)–(14) imply \(J_s(Q_{R,0},H_{R,s})\to0\) also on these unrestricted records. Against the very same initial \(H_{R,s}\), equations (9) and (15) give \(J_s(Q_{R,r},H_{R,s})\ge c>0\). In either time regime just established,
\[
 \inf_{b\in\mathbb R}
 \left\|\frac1s\int_0^s
       [Q_{R,r}-Q_{R,0}+bX](\sigma_{\tau_Rv})\,dv\right\|_2
 \ge c'>0,                                                          \tag{17}
\]
by (13) and Cauchy–Schwarz. This is a trajectory measurement of the time-integrated force with three separated initial magnetic sources, normalized by the actual variance. The positive discrepancy quantifies a failure of the Wick replacement for this dynamics under the Gaussianizing hypothesis. A scale-independent Binder lower bound would require control of the interacting drift beyond this replacement. [Earlier separated fourth-force test](conditional-force.md) · [Stationary-generator Hermite test for continuum polynomial equations](https://arxiv.org/abs/2501.06612)
