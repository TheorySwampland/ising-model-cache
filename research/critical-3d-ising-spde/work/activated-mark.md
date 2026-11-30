# The marked magnetic response on growing boxes

Author derivation, 2026-11-30. On the [activated clock](activated-spin-clock.md), a magnetic derivative leg in the actual Langevin environment converges in an integrated energy norm to a discrete spin difference times a universal saddle profile. The error below is uniform in finite free boxes. It identifies the signed transport quartic with **four legs in the same environment** at a positive resolvent mass. With the mass and the auxiliary parameter explicitly selected, its normalized lower bound is \(c\chi_R^2/R^3\). A second observable, the signed two-sided cut with a cubic magnetic endpoint, retains \((3/16)D_R\) to relative precision on the native scales.

## A uniform estimate for the individual leg

Use the notation of the [clock and flip generator (1)–(2)](activated-spin-clock.md). Put \(B_s=T_s H_s,\ A=H_{\rm flip}\) for the two positive generators, \(Tf=\mathbb E[f(\sigma)\mid z]\), \(T^*F=\mathbb E[F(z)\mid\sigma]\), \(p_i=\ell_i\cdot z,\ v_i=\operatorname{sech}^2p_i,\ \lambda_i=|\ell_i|^2\). Let \(\tau=\sigma_{\ne i}\) and \(c_{i,\tau}\) be the unoriented edge conductance for flipping spin \(i\). The operators act on centered or uncentered data with constants ignored in all gradients.

Take spin data \(f\) with \(\|f\|_2^2+\langle f,Af\rangle\le C_0\), and lifted data \(F_s\) such that \(\|F_s-Tf\|_2\le C_0/s\). The constants below can depend on \(C_0,\beta,\sup|h_i|\). For \(f_t=e^{-tA}f\) set
\[
 Z_i^f(t,z)=s^{-2}\ell_i\cdot\nabla e^{-tB_s}F_s(z),\qquad
 L_i^f(t,p_i,\tau)=\frac{\operatorname{sech}p_i}{\pi}\Delta_i f_t(\tau),
 \qquad \Delta_i f(\tau)=f(\tau,+)-f(\tau,-).
\]
On the **original joint equilibrium of spins and diffusion**, uniformly over all finite free boxes and \(s\) sufficiently large,
\[
 \boxed{\quad
 \sum_i\int_0^\infty s^2T_s\,\mathbb E[v_i\,|Z_i^f-L_i^f|^2]\,dt
       \le C s^{-1/64}. \quad}                                       \tag{1}
\]
The latent exterior spins in this formula can be drawn from the exact posterior at the insertion time. Both terms on the left separately have bounded integrated squared norm, by energy dissipation and the estimates below. For \(f=Y=a\cdot\sigma\) with the prescribed magnetic normalization one may take \(F_s=C_a\), up to a constant, since the joint Gaussian readout has variance \(\|a\|_2^2/s^2\) about \(Y\) plus its deterministic field shift. For \(f=Y^3-3\mu(Y^2)Y\) in zero field one may take the continuous cubic \(C_a^3-3\rho_s(C_a^2)C_a\). Gaussian expansion conditional on the spins bounds the squared approximation error by \(C\|a\|_2^2/s^2\), using the uniform fourth moment. Both initial spin energies are \(O_\varphi(1/\chi_R)\) by bounded flip rates and the finite spin difference of the cubic.

## Proof in joint gradient space

Let \(n_i=\ell_i/\sqrt{\lambda_i}\), and define \(D F=(\sqrt{T_s}\,n_i\cdot\nabla F)_i\) in the direct sum of the joint \(L^2\) spaces. Conditional on \(\tau\), \(p_i\) has density \(\rho_{\lambda,H}\) from the clock note, where \(\lambda=\lambda_i,\ H=h_i+\beta\sum_{j\sim i}\sigma_j\). Put \(a_\lambda(p)=\Phi_-(p)-\Phi_+(p)\), the difference of the Gaussian distribution functions with means \(H-\lambda,H+\lambda\) and variance \(\lambda\). Write
\[
 r_i(p,\tau)=\frac{a_\lambda(p)}{\sqrt{\lambda}\,\rho_{\lambda,H}(p)},
 \qquad R_i(\tau)=\mathbb E[r_i^2\mid\tau],\qquad
 (Kf)_i=\sqrt{T_s}\,\frac{r_i(p_i,\tau)}{R_i(\tau)}\,\Delta_i f(\tau).
\]
Gaussian integration along \(n_i\) yields the exact formula \(\Delta_i(T^*F)=\mathbb E[r_i\,n_i\cdot\nabla F\mid\tau]\): first average the independent perpendicular Gaussian, then integrate the difference of the two one-dimensional component densities by parts. The uniform mean-difference resistance from the [clock comparison (U)](activated-spin-clock.md) gives \(\mu(\tau)T_s/R_i=(1+O(s^{-2}))c_{i,\tau}\) pointwise. Hence
\[
 \begin{aligned}
 \|Kf\|^2&=(1+O(s^{-2}))E_A(f),\\
 |\langle Kf,D V\rangle-E_A(f,T^*V)|
      &\le C s^{-2}\sqrt{E_A(f)E_{B_s}(V)},\\
 \|DV\|^2&\le(1+C s^{-2})E_{B_s}(V).
 \end{aligned}                                                       \tag{2}
\]
Here \(E_A(f,g)=\langle A^{1/2}f,A^{1/2}g\rangle\) and likewise for \(B_s\). The last line uses the norm bound on the Gram matrix of the \(n_i\). When one of two gradients is in \({\rm ran}(Q)\), the corresponding bilinear form \(\langle DF,DV\rangle\) differs from \(E_{B_s}(F,V)\) by at most \(Cs^{-2}\sqrt{E_{B_s}(F)E_{B_s}(V)}\). Indeed \(\|\sum_i n_i n_i^\mathsf T-\Pi_{{\rm ran}(Q)}\|\le C s^{-2}\).

Use \(J=e^{-dH_s/2}T\), with \(L=(\log s)/16,\ d=L/s^2\). The upper comparison [formula (W)](activated-spin-clock.md) and (U) give
\[
 E_{B_s}(Jf)\le(1+\epsilon_s)E_A(f),\qquad
 \|(I-T^*J)f\|^2\le\delta_s E_A(f),\qquad
 \epsilon_s\le C s^{-1/64},\quad
 \delta_s=C(1+L)/(s^2T_s).                                         \tag{3}
\]
For the explicit power, the scalar saddle coefficient in (W) has error \(O(e^{-L/4})\). In its comparison of the true one-coordinate drift with \(\tanh p\), the time interval has length at most \(2L\). Coupling with the same noise bounds the expected sup displacement error by \(C(1+L)^2e^{4L}(1+|p|)/s^2\), by Grönwall and the Brownian maximal inequality. The Feynman–Kac exponential is bounded by \(e^{2L}\), and its difference costs at most a further factor \(C(1+L)\) after this exponential is included. The terminal-time adjustment has error \(C(1+L)e^{2L}/s^2\). The one-form operator comparison costs \(C(1+L)s^{-2}e^{CL/s^2}\). These bounds and the integrable conditional \(\operatorname{sech}p\) envelope in (W) give (3). For the norm estimate, \(T^*J\) is a positive self-adjoint contraction, so its squared error is bounded by its quadratic-form loss. The latter is at most \(\|f\|^2-\|Tf\|^2+(d/2)E_z(Tf)\), controlled by (U).

Combine (2) and (3), noting that \(\nabla Jf\in{\rm ran}(Q)\), since \(Tf\) depends only on \(p\) and \(p\) is itself Markov. Expanding the squared norm gives
\[
 h(f)^2:=\|DJf-Kf\|^2
 \le C\epsilon_s E_A(f)+2\sqrt{\delta_s}\,\|Af\|_2\sqrt{E_A(f)} .
\]
In this calculation the main cross term is \(E_A(f,T^*Jf)\), and (3) bounds its difference from \(E_A(f)\). Consequently
\[
 |E_{B_s}(Jf,V)-E_A(f,T^*V)|
     \le C[h(f)+s^{-2}\sqrt{E_A(f)}]\sqrt{E_{B_s}(V)} .
\]
To integrate the error through *all* ages let \(e_t=e^{-tB_s}F_s-Jf_t\). Its energy identity is
\[
 \tfrac12\partial_t\|e_t\|^2+E_{B_s}(e_t)
   =-E_{B_s}(Jf_t,e_t)+E_A(f_t,T^*e_t)
      +\langle(J-T)Af_t,e_t\rangle.
\]
The last term has absolute value at most \(\sqrt{d/(2T_s)}\|Af_t\|\sqrt{E_{B_s}(e_t)}\) by moving the short smoothing onto \(e_t\). Young's inequality, the two spectral integrals \(\int E_A(f_t)dt\le\|f\|^2/2,\ \int\|Af_t\|^2dt=E_A(f)/2\), and \(\|F_s-Jf\|^2=O(s^{-2})\) now give
\[
    \int_0^\infty\|D e^{-tB_s}F_s-K f_t\|^2dt\le C s^{-1/64}.
                                                                         \tag{4}
\]
The calculation may start at a positive time and pass to zero, since no energy bound on \(F_s\) at time zero is required.

Finally, after conversion from the \(n_i\) direction to \(s^{-2}\ell_i\), the scalar coefficient of \(\Delta_i f_t\) in (4) is \(b_i(p,\tau)=a_\lambda(p)/(s^2R_i\rho_{\lambda,H}(p))\). It satisfies
\[
 \mu(\tau)s^2T_s\,\mathbb E\!\left[
      v_i\,|b_i(p_i,\tau)-\operatorname{sech}(p_i)/\pi|^2\mid\tau\right]
       \le C s^{-2}c_{i,\tau}.                                       \tag{5}
\]
For details, the conditional probability proportional to \(a_\lambda(p)^2/\rho_{\lambda,H}(p)\) has total variation distance \(O(s^{-2})\) from \(\operatorname{sech}(p)\,dp/\pi\), by the same central Gaussian expansion and squared-cdf tail estimate used for \(R_i\). The square of \(b_i\) in (5) thus contributes \((1/2+O(s^{-2}))c_{i,\tau}\), using \(\lambda_i/s^2=1+O(s^{-2})\). The other square gives the same value by the conditional \(v_i^2\) moment. The mixed term before doubling equals \(\mu(\tau)T_s(\pi R_i)^{-1}\int a_\lambda(p)\operatorname{sech}^3(p)\,dp=(1/2+O(s^{-2}))c_{i,\tau}\). Sum (5) against \((\Delta_i f_t)^2\) and integrate. In (4) multiply in each coordinate by \(v_i\lambda_i/s^2\), uniformly bounded. This proves (1).

## A magnetic cut measured with both legs in their actual environment

Write \(\mathcal N_s^{fg}(w,d)\) for
\[
  s^2T_s\sum_i\int_0^\infty
       \mathbb E[v_i w_i(t,p_i,\tau)\, Z_i^f(t)Z_i^g(t+d)]\,dt,
       \qquad d\ge0,\quad \sup |w_i|\le 1 .
\]
Uniformly in these marks, the delay \(d\), and the free box, (1) gives
\[
 \left|\mathcal N_s^{fg}(w,d)-
 \sum_{i,\tau} c_{i,\tau}\int_0^\infty
   \Delta_i f_t\,\Delta_i g_{t+d}
   \int_{\mathbb R}\frac{\operatorname{sech}^3p}{\pi}
                         w_i(t,p,\tau)\,dp\,dt\right|\le C s^{-1/128}.
                                                                         \tag{6}
\]
The data \(g,G_s\) meet the same bounds as \(f,F_s\). For the product error apply Cauchy–Schwarz to (1), including its translates in the nonnegative age variable. Substituting the explicit \(L_i\)'s leaves the conditional measure \(\mu(\tau)s^2T_s v_i\rho_{\lambda,H}(p)dp\). It equals \(\pi c_{i,\tau}\operatorname{sech}p\,dp\) up to \(O(s^{-2})c_{i,\tau}\) in total variation, by the conditional Gaussian formula. The residual integrates against \(\sum c_{i,\tau}|\Delta_i f_t\Delta_i g_{t+d}|\le\sqrt{E_A(f_t)E_A(g_{t+d})}\). This proves (6), including arbitrary measurable site, field and time restrictions.

For a pure function \(w(p)\), the spin expression in (6) is \(\tfrac12\operatorname{Cov}_\mu(f,P_d^\star g)\int\operatorname{sech}^3p\, w(p)\,dp/\pi\). This uses the integrated spin energy identity. For the native restoring coefficient \(U(p)=6v(p)^2-4v(p)\) the scalar integral equals \(3/8\). Taking \(s_R=\max(s_0,R^{64})\), at zero field with the cubic and linear data in the first section, the known current scales satisfy
\[
   -\mathcal N_{s_R}^{fg}(U\,\mathbf1_{t\ge R},d)
        =\tfrac{3}{16}D_{R,\Lambda}+O_\varphi(R^{-1/2}),
        \qquad 0\le d\le R .                                        \tag{7}
\]
Here \(D_{R,\Lambda}=-\kappa_{\mu_\Lambda,4}(Y)\) with the original infinite-volume probe denominator. Indeed \(E_A(f),E_A(g)\le C/\chi_R\) and \(\chi_R\gtrsim R^{3/2}\) on these scales, so the omitted spin energy integral is \(O(R/\chi_R)\), as is the change of the static pairing on \(0\le d\le R\). The box bounds are uniform, \(D_{R,\Lambda}\to D_R\), and the inherited \(D_R\gtrsim R^{-2/5}[\log(2+R)]^{-7/5}\) dominates the error. This observable is a genuine response-path cut with a signed endpoint readout. For the cubic lift, differentiation of the terminal observable inserts \(3(C_a(z_{\rm end})^2-\rho_s C_a^2)\) at one end of the positive linear magnetic path. Averaging (7) over any positive-width band of delays in \([0,R]\) counts actual marked visits whose age difference is in \(T_s\) times that band, with the longer and shorter ages assigned to the specified ends. The normalization is \(1/(s^2T_s)\) per visit and additionally the inverse width in activated time. [Positive cut density](shared-interaction.md) · [Static floor](langevin-response.md)

There is also a comparison involving only positive path experiments. At \(d=0\) the difference of the uncut-in-age \(\mathcal N_s^{YY}(U,0)\) at zero field and at the [prescribed sparse-plane field](spatial-field-screen.md) is \(3/16\) times the physical variance loss up to \(O(s^{-1/128})\). Each field uses its own centered linear data. An indicator of a fixed active \(p\)-interval is permitted in place of \(U\), with the corresponding positive integral in (6).

## Four genuine legs and a small mass

For magnetic sources \(Y_k=a_k\cdot\sigma\) with bounded normalized variances and spin energies, let \(C_k=c_{a_k}\cdot z\), \(A_R^{(1)}=\max(1,\max_k\|a_k\|_1)\). For \(m>0\) put \(G_{s,k}=(m+B_s)^{-1}\bar C_k,\ g_k=(m+A)^{-1}\bar Y_k\), bars denoting centering. Then
\[
 \boxed{\quad
 \left|\,\frac{T_s}{s^6}\sum_i\mathbb E\!\left[
     U(p_i)\prod_{k=1}^4(\ell_i\cdot\nabla G_{s,k})\right]
       -\frac{3}{8\pi^2}\sum_{i,\tau}c_{i,\tau}\prod_{k=1}^4\Delta_i g_k
 \right|
 \le C (A_R^{(1)})^2m^{-3}s^{-1/128}. \quad}                       \tag{8}
\]
All four gradients in the first expression depend on the same \(z\). It corresponds to the microscopic physical resolvent mass \(m/T_s\).

To prove (8), integrate each leg in (1) against \(e^{-mt}dt\). In the norm with measure \(s^2T_s\sum_i v_i d\mathbb P\), each resolvent leg \(s^{-2}\ell_i\cdot\nabla G_{s,k}\) is within \(C m^{-1/2}s^{-1/128}\) of \(\pi^{-1}\operatorname{sech}p_i\,\Delta_i g_k\), and both norms are at most \(C m^{-1/2}\). We also have the pointwise bound by \(C A_R^{(1)}/m\) on both legs. For the continuous leg, first note \(\sup|s^{-2}\ell_i\cdot\nabla P_v^s m_a|\le C\|a\|_1\) for all \(v\ge0\), where \(m_a=\sum a_j\tanh p_j\). For \(v\le1/s^2\) the column sums of the absolute \(p\)-flow derivative are bounded by \(e^{(s^2+12\beta)v}\), and each coordinate derivative of \(m_a\) in \(p\) is bounded by \(\|a\|_\infty\). Convert to \(\ell_i\cdot\nabla_z\) by multiplication by \(B\). For \(v\ge1/s^2\) apply short-time gradient smoothing to \(P_{v-1/s^2}^s m_a\), of supremum norm at most \(\|a\|_1\). At time \(1/s^2\) the additive-noise semigroup gradient costs \(Cs\) in Euclidean norm independently of dimension. Indeed its integration-by-parts formula in a unit direction uses \((\sqrt2\,t)^{-1}\int_0^t J_u e\cdot dW_u\), whose norm is at most \(C/\sqrt t\) at this time because the drift Jacobian has norm \(\le 1+s^2+12\beta\). Finally \(P_v^s C_a=e^{-v}C_a+\int_0^v e^{-(v-u)}P_u^s m_a\,du+\mathrm{constant}\). The spin-side supremum bound follows from the Markov contraction. [Heat-semigroup differentiation formula](https://doi.org/10.1006/jfan.1994.1124)

Write \(U=v(6v-4)\). In the difference of four products use two pointwise bounds just established, one \(L^2\) error and one \(L^2\) bound. After all replacements the coefficient of \(\prod\Delta_i g_k\) at each edge is \(c_{i,\tau}[\pi^{-3}\int\operatorname{sech}^5 p\,(6\operatorname{sech}^2p-4)dp+O(s^{-2})]\). The integral is \(3\pi/8\). The sum of absolute spin products is bounded by \(C(A_R^{(1)})^2/m^3\), by the energy bound for the two remaining spin resolvents. This proves (8).

## A positive signed native vertex in a bulk window

Take all four sources equal to the fixed positive \(Y=Y_R\) at zero field. Write \(u_R=\sqrt{\chi_R/R^3}\), \(J_R=\chi_R^2/R^3\), and take \(Q_R\) of order \(R^3\) inside a positive plateau of the probe. There is a constant \(c_0>0\) such that \((Ga)_i\ge c_0u_R\) uniformly in this window, by summing the covariance in an interior cube and using fixed-ratio susceptibility comparison. For fixed \(R\) all sufficiently large free boxes have the same lower bound with \(c_0/2\).

An explicit size-independent mass can be selected from ordinary finite-box spin data. Let \(L_R\) be any integer for which the zero-field plus-boundary central magnetization \(\mathfrak m^+(L_R)\le c_0u_R/8\). Existence follows from critical uniqueness. In the radius-\(L_R\) cube about any \(i\in Q_R\), with any fixed exterior spins, the limiting chain of (2) has gap at least \(\gamma_L=c(1+L_R)^{-3}\exp[-C(1+L_R)^2]\). Use the [canonical path bound](physical-refresh.md) for the rate-one heat bath and its bounded rate comparison with (2). Choose
\[
 m_R=\min\{1,c_0^2u_R^2\gamma_L/64\}.
\]
Indeed freezing outside this cube decreases the form. Order of the positive resolvents, and the conditional gap on each frozen component, imply
\[
 \langle\sigma_i,m_R(m_R+A)^{-1}\sigma_i\rangle
  \le \mathfrak m^+(L_R)^2+m_R/\gamma_L .
\]
The frozen constant component is bounded by the plus/minus boundary magnetization comparison. By Cauchy–Schwarz for the positive contraction \(m_R(m_R+A)^{-1}\) and \(\|Y\|_2\le1\), the absolute cross term against \(Y\) is at most \(c_0u_R/4\). For \(g=(m_R+A)^{-1}Y\) this pays the deficit in the edge identity
\[
 2\sum_\tau c_{i,\tau}\Delta_i g
   =\langle\sigma_i,A g\rangle
   =(G_\Lambda a)_i-\langle\sigma_i,m_R(m_R+A)^{-1}Y\rangle
   \ge c_0u_R/4 .
\]
Since \(\sum_\tau c_{i,\tau}\le C_\beta\), Jensen gives \(\sum_{i\in Q_R,\tau}c_{i,\tau}|\Delta_i g|^4\ge c_\varphi J_R\). Equation (8) holds also with the site sum restricted to \(Q_R\) on both sides. For example choose
\[
 s_R\ \ge\ \max\!\left\{s_0,R^{64},
    \left[\frac{R(1+\|a\|_1)^2}{m_R^3J_R}\right]^{128}\right\}.
\]
Keeping the physical parameters of the original free-state problem unchanged, this gives
\[
 \liminf_{\Lambda\uparrow\mathbb Z^3}
 \frac{T_{s_R}}{s_R^6}
  \sum_{i\in Q_R}\mathbb E
    \left[U(p_i)\big(\ell_i\cdot\nabla(m_R+T_{s_R}H_{s_R})^{-1}C_a\big)^4\right]
       \ \ge\ c'_\varphi\,\frac{\chi_R^2}{R^3}                       \tag{9}
\]
for all sufficiently large \(R\). This lower bound includes both signs of \(U\) and uses the actual neighboring-segment weights. The mass, box order and clock are essential to this assertion. Earlier [transport with the unregularized Poisson solution](transport-quartic.md) has an exact Binder identity including a Hessian trace and a variance correction, and bounds portions of its bare vertex on separate local-field intervals. Estimate (9) pays a signed massive vertex in the growing-parameter representation. Controlling the remaining transport terms in original physical normalization is still necessary to obtain a non-Gaussian scaling subsequence.

## The variance correction forced by the signed vertex

The positive signed massive vertex already forces a large *specific* transport correction on the same diagonal. Let \(H_s=-\Delta+\nabla V_s\cdot\nabla\) with equilibrium potential \(V_s\), \(C=C_a\) centered, \(\varepsilon=m_R/T_s\), \(u=(H_s+\varepsilon)^{-1}C\), \(g=\nabla u,\ S=\nabla^2u,\ r=\varepsilon u\). Define
\[
 \Xi=\mathbb E\sum_i U(p_i)(\ell_i\cdot g)^4,\quad X=\mathbb E{\rm Tr}\,S^4,\qquad
 B_2=2c_a\cdot g-V_s''[g,g]-{\rm Tr}\,S^2,\quad W={\rm Var}(B_2).
\]
In the order of limits and with the explicit choice following (8),
\[
 \lim_{R\to\infty}\ \limsup_{\Lambda\uparrow\mathbb Z^3}
  \left|\frac{3W}{\Xi+6X}-1\right|=0,\qquad
 \liminf_{\Lambda\uparrow\mathbb Z^3}
       \frac{W}{s_R^6T_{s_R}^3}\ \ge c_\varphi J_R                \tag{10}
\]
for the second inequality at all sufficiently large \(R\). The denominator includes the **signed** sum over the whole graph. Estimate (8) with the full site set bounds it below by \(\Xi\ge c s^6T_s^3J_R\) in all sufficiently large boxes, since the limiting fourth power is nonnegative outside \(Q_R\) as well.

Indeed apply the [fourth-order transport change of variables](transport-quartic.md) with the massive \(g\). Its first variation is \(r\) and its third variation is \(B_3=-V_s'''[g,g,g]+2{\rm Tr}\,S^3\). The ordinary scalar log-moment derivative gives
\[
 D_{R,\Lambda}=\Xi+6X-3W
    -4\mathbb E[r B_3]-6{\rm Cov}(r^2,B_2)-\kappa_4(r).
\]
The identity follows first for a compact smooth vector-field cutoff, then by removal of the cutoff at fixed graph and fixed mass. Here the resolvent has at most linear growth by \(H_s C=C-m_a\) up to a constant and boundedness of \(m_a\). Local elliptic estimates on balls of radius \(O((1+|z|)^{-1})\) give polynomial bounds on its derivatives, which suffice against the Gaussian mixture tails.

The residual terms have dimension-independent bounds. Since \(\varepsilon(H_s+\varepsilon)^{-1}\) is a contraction on each \(L^p\), \(\|r\|_4+\|H_su\|_4\le C\). Integration by parts using \(\nabla r=\varepsilon g\) gives
\[
 \mathbb E|g|^2\le C/\varepsilon,\qquad
 3\varepsilon\,\mathbb E[r^2|g|^2]=\mathbb E[r^3H_su]\le C.
\]
The Euclidean gradient smoothing used in (8) also gives \(\sup|g|\le C s A_R^{(1)}/\varepsilon\). Thus \(\mathbb E|g|^4\le C s^2(A_R^{(1)})^2/\varepsilon^3\). The weighted Bochner identity, obtained by pairing \(H_s(|g|^2/2)=g\cdot\nabla H_su-{\rm Tr}\,S^2-V_s''[g,g]\) with \(r^2\), gives
\[
 \mathbb E[r^2{\rm Tr}\,S^2]
 \le C\big[\mathbb E(r^2(H_su)^2)+s^2\mathbb E(r^2|g|^2)
                         +\varepsilon^2\mathbb E|g|^4\big]
 \le C\left[1+\frac{s^2(1+(A_R^{(1)})^2)}{\varepsilon}\right]=:M .
\]
For the first inequality the two extra differentiated-weight terms are bounded by Cauchy–Schwarz, absorbing half of \(\mathbb E[r^2{\rm Tr}\,S^2]\). The Hessian of \(V_s\) has operator norm \(O(s^2)\). In the cubic drift term use \(|V_s'''[g,g,g]|\le2\max_i|\ell_i\cdot g|\sum_i(\ell_i\cdot g)^2\le C s^4 A_R^{(1)}|g|^2/\varepsilon\). Consequently
\[
 \big|3W-(\Xi+6X)\big|
 \le C\left[1+s^4 A_R^{(1)}/\varepsilon^2+\sqrt{MX}+\sqrt W\right].
\]
The cubic trace uses \(|{\rm Tr}\,S^3|\le\sqrt{({\rm Tr}\,S^2)({\rm Tr}\,S^4)}\). Write \(Z_0=\Xi+6X\), so \(X\le Z_0/6\) and \(Z_0\ge c s^6 T_s^3J_R\). On the prescribed diagonal, \((1+s^4A_R^{(1)}/\varepsilon^2)/Z_0\to0\) and \(M/Z_0\to0\) uniformly in all sufficiently large boxes. This uses \(\chi_R\le CR^2,\ \chi_R\ge1\) and the explicit domination of \(m_R^{-1}\), \(A_R^{(1)}\) by powers of \(s_R\) there. Dividing the last inequality by \(Z_0\) first bounds \(W/Z_0\) and then proves (10). Thus the cancellation remains after summing the two local signs of the native vertex and after paying the massive first-variation errors. Its order-one residual in the original spin normalization has yet to be bounded from below.
