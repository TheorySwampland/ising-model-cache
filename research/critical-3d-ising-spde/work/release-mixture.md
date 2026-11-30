# A transverse far-window response after releasing the shared field

2026-11-30. Prepare two layers with the physical vertical couplings \(\gamma w_i\), discard every vertical row, and evolve the two original zero-field lattice Langevin equations independently. The shared Gaussian field used to prepare the layers has a scalar Perron coordinate. Even after conditioning on that entire coordinate, two independent signed readouts inside the remote window \(B\) retain a positive covariance matrix through a diverging release time. At \(\gamma=1\) the two eigenvalues have a uniform positive lower bound through \(c\chi_R d^{1/4}\) on the strict records with \(d=D_R\to0\). A preparation with a scalar common field has zero residual after conditioning on its driving scalar. For the common random sign with fixed magnitude, the distinction can also be measured from the two released replicas alone. [Release protocol](vertical-release.md) · [Ordinary-field preparation](release-relaxation.md)

## A conditional projection of the released replicas

Work first in a finite free box and use its zero-field Ising law \(\mu\). With the normalization in the [vertical-response calculation](vertical-response.md), write \(X=W^{1/2}\sigma\), \(T=\mu XX^{\mathsf T}\), \(Tu=u\), \(\|u\|=1\), \(Y=u\cdot X\), and \(S=\operatorname{Tr}W=\|X\|^2\) deterministically. The actual two-layer partition ratio is \(Z_{\rm loc}=\mu^{\otimes2}e^{\gamma X_1\cdot X_2}\). The corresponding scalar ratio is \(Z_{\rm rank}=\mu^{\otimes2}e^{\gamma Y_1Y_2}\). A shared standard Gaussian row vector \(z\), reweighted by \(M(z)^2/(e^{\gamma S}Z_{\rm loc})\) where \(M(z)=\mu e^{\sqrt\gamma z\cdot X}\), gives precisely the genuine preparation. Given \(z\), the two initial spin laws are independent ordinary Gibbs laws in field \(\sqrt\gamma W^{1/2}z\). Each is then lifted in its original site and horizontal edge coordinates with independent unit Gaussian noise.

For a unit direction \(e\perp u\) supported in \(B\) put \(X_e=e\cdot X\) and \(b=W^{1/2}e\). The observed one-layer readout is \(m_b(\zeta)=\sum_i b_i\tanh(\ell_i\cdot\zeta)\), measured at release time \(t\). Define the deterministic function of the initial spins
\[
 F_{e,t}(\sigma)=\mathbb E_{\xi}[P_t m_b(Q\sigma+\xi)],\qquad
 N_e(z)=\mu[F_{e,t}\,e^{\sqrt\gamma z\cdot X}],
\]
where \(P_t\) is the original zero-field local Langevin semigroup. Conditional on \(z\), the two readouts at time \(t\) are independent and have common mean \(N_e(z)/M(z)\). Denote the shared scalar by \(s=u\cdot z\). The physical residual is the mean conditional *cross*-covariance given \(s\),
\[
 R_e(t)=\frac{1}{e^{\gamma S}Z_{\rm loc}}
          \inf_k\int [N_e(z)-k(s)M(z)]^2\,d\Phi(z),                 \tag{1}
\]
where \(\Phi\) is standard Gaussian measure and the infimum is over measurable scalar functions. Polarization defines a positive semidefinite matrix on any space of directions. For ordinary preparation with two independent layers given a scalar field amplitude or its sign, conditioning on that driving scalar gives identically zero at every release time. For a fair common sign and fixed amplitude, spin-flip symmetry gives an unconditional two-replica covariance matrix of rank at most one.

Define a one-layer scalar preparation
\[
 L(s)=\mu e^{\sqrt\gamma sY-\gamma Y^2/2},\qquad
 d\mu_s=L(s)^{-1}e^{\sqrt\gamma sY-\gamma Y^2/2}\,d\mu.
\]
Then \(d\Pi_\gamma(s)=L(s)^2d\Phi_1(s)/Z_{\rm rank}\) is a probability. For each \(e\) as above,
\[
 R_e(t)\ \ge\ \frac{\gamma Z_{\rm rank}}{Z_{\rm loc}}
 \int \frac{\operatorname{Cov}_{\mu_s}(F_{e,t},X_e)^2}
                {1+\gamma(\mu_sX_e)^2}\,d\Pi_\gamma(s).               \tag{2}
\]
To prove this, condition the reference Gaussian in (1) on \(s\), leaving a standard Gaussian \(z_\perp\) on \(u^\perp\). Test the integrand by \(e\cdot z_\perp-\sqrt\gamma\mu_s X_e\). Its inner product with \(M\) vanishes by Gaussian integration. Its squared norm is \(1+\gamma(\mu_sX_e)^2\), and its inner product with \(N_e\) is \(e^{\gamma S/2}\sqrt\gamma L(s)\operatorname{Cov}_{\mu_s}(F_{e,t},X_e)\). The factor \(e^{\gamma S/2}\) follows from \(\|(I-uu^{\mathsf T})X\|^2=S-Y^2\). Cauchy–Schwarz cancels the entire diagonal normalization in (1) and gives (2). The reference law in this projection is Gaussian only on the auxiliary rows. The readout evolves under the original interacting diffusion throughout.

## Two directions in the remote window

Assume the unit's strict \(p_*<3/2\) records, with \(B\) containing an open cube in a positive plateau of the fixed probe. There is a two-dimensional deterministic space \(E_R\subset u^\perp\) supported in \(B\) and a constant \(v_B>0\) such that every unit \(e\in E_R\) satisfies
\[
 \mu X_e^2\ge v_B,\quad \mu(YX_e)=0,\quad
 |b_i|\le C_B a_i,\quad \|b\|_2^2\le C_B/\chi_R .                    \tag{3}
\]
Indeed, in \(B\) choose three small cubes of side \(\eta R\) with pairwise separation at least \(c_B R\), and take their \(\ell^2\)-normalized indicators. On this plateau \(w_i\asymp1/\chi_R\). Each diagonal covariance of this basis is at least \(c_B\chi_{\eta R/4}/\chi_R\ge c'_B\eta^2\), using translated-cube overlaps and the sliding-scale susceptibility bound. Off-diagonal entries are at most \(C_B\eta^3\) by the separated two-point upper bound. Choose \(\eta>0\) small and intersect the span with \(u^\perp\). Orthogonality to \(Y\) uses \(Tu=u\). The coefficient bounds follow from the plateau estimates and the cube sizes. Fixed-shape estimates survive the sufficiently large free-box approximation before increasing \(R\). [Strict records and Perron normalization](vertical-response.md) · [Sliding-scale bound](https://arxiv.org/html/1912.07973v4#S5)

Here is a release estimate for ordinary scalar fields used in (2). Put \(K(h)=\log\mu e^{hY}\), \(m(h)=K'(h)\), and change coordinates by \(s=(h+\gamma m(h))/\sqrt\gamma\). In the following bounds \(1/2\le\gamma\le 2\). The law \(\mu_s\) is the ordinary \(hY\) spin law weighted by \(e^{-\gamma(Y-m(h))^2/2}\) and renormalized. The normalizing factor lies in \([e^{-\gamma/2},1]\) since \(\operatorname{Var}_{hY}Y\le1\). For \(d h^2\le c_B\),
\[
 \operatorname{Var}_{\mu_s}X_e\ge c_B',\qquad
 |\mu_sX_e|\le C_B(1+d|h|^3).                                        \tag{4}
\]
For the first claim, the absolute change in \(\operatorname{Var}X_e\) in the ordinary field is at most \(C_B^2[1-K''(h)]\le C_B^2 d h^2/2\). This uses entrywise positivity of the covariance loss and \(|b_i|\le C_B a_i\). Also \(|\operatorname{Cov}_{hY}(Y,X_e)|\le C_B[1-K''(h)]\), by (3), hence \(|\mu_{hY}X_e|\le C_B d|h|^3\). The centered \(X_e\) has a uniformly bounded fourth moment in the ordinary tilt since the arbitrary-field entrywise covariance bound gives a sub-Gaussian proxy \(|b|^{\mathsf T}G|b|\le C_B^2\). In two independent tilted samples, the mean squared difference of the two \(X_e\)'s is bounded below. Removing samples with \(|Y-m(h)|>A\) in either copy costs arbitrarily little by Cauchy–Schwarz and the variance bound for \(Y\). On the retained pair the damping is at least \(e^{-\gamma A^2}\). This proves the variance claim under \(\mu_s\). Bounded density and the uniform centered second moment give the claimed mean bound. [Lee–Yang curvature bound](collective-mode.md) · [Ding–Song–Sun, Corollary 1.3](https://arxiv.org/abs/2107.09243)

In the same range the original time evolution satisfies
\[
 \|F_{e,t}-X_e\|_{L^2(\mu_s)}^2
   \le C_B\left[\chi_R^{-1}+h^2\chi_R^{-2}
                       +t/\chi_R+h^2t^2/\chi_R^2\right].               \tag{5}
\]
For its proof first use the ordinary \(hY\) preparation with the passive site and edge lift \(\zeta=Q\sigma+\xi\). The stationary continuous drift for that preparation is \(-\zeta+Q\tanh(Q^{\mathsf T}\zeta+h a)\), with componentwise hyperbolic tangent. Conditional on \(\zeta\) the spin means are the shifted tangents. The resulting initial mean-square error of \(m_b(\zeta)-X_e\) is at most \(C[\|b\|_2^2+h^2\|b\|_2^2\|a\|_2^2]\), by conditional independence and the Lipschitz bound for the tangent. The squared bound on the gradient of \(m_b\) is \(C\|b\|_2^2\). In this stationary reference the reversible forward and backward martingales give a sub-Gaussian increment tail \(C e^{-c\chi_R v^2/t}\). Switching the drift to the released zero-field generator has squared drift cost at most \(C h^2\|a\|_2^2\) per unit time. Cauchy–Schwarz and the Girsanov second moment bound the released tail by the minimum of one and \(C\exp(C h^2t/\chi_R-c\chi_R v^2/t)\). Integrating it bounds the squared increment by \(C_B(t/\chi_R)(1+h^2t/\chi_R)\). Jensen over the lift and released evolution gives (5) in the ordinary tilt, and the bounded density just above (4) transfers it to \(\mu_s\). [Lattice lift](lattice-langevin.md) · [Stationary increment and drift-change bounds (3)–(5)](vertical-release.md)

By (4)–(5) the numerator covariance in (2) is at least a fixed positive constant for \(t\le c_B\chi_R/(1+|h|)\), provided \(|h|/\chi_R\) is sufficiently small. Its positive sign follows by comparing with \(\operatorname{Var}_{\mu_s}X_e\) and using Cauchy–Schwarz for the error. The constants are uniform over the unit circle in \(E_R\).

## Size of the conditional covariance

At \(1/2\le\gamma\le1+c_0\sqrt d\), choose a sufficiently small fixed \(c_0\) and put \(b_*=[(1-\gamma)_++\sqrt d]^{-1/2}\). Then at all sufficiently large scales in the stated records,
\[
 \inf_{e\in E_R,\ \|e\|=1}R_e(t)\ge c_B
 \qquad (0\le t\le c_B\chi_R/b_*).                                  \tag{6}
\]
The partition ratios \(Z_{\rm rank},Z_{\rm loc}\asymp b_*\) throughout this window. The scalar preparation \(e^{\gamma Y_1Y_2}\) has \(\mathbb E Y_k^2\le C b_*^2\): its numerator after an extra \(\epsilon Y_k^2/(2b_*^2)\) tilt is bounded by \(\mu e^{(\gamma^2+\epsilon/b_*^2)Y^2/2}\le C b_*\), by the single-source Lee–Yang estimate. In the scalar mixture \(s\) conditional on those two spins is \(N(\sqrt\gamma(Y_1+Y_2),1)\). Hence \(\Pi_\gamma(|s|\le C b_*)\ge1/2\) for a fixed constant. Here \(|h|\le C b_*\) by monotonicity, \(d b_*^2\le\sqrt d\) and \(d b_*^3\le d^{1/4}\). Also \(b_*/\chi_R\to0\), for example by \(d\ge2/|\operatorname{supp}a|\) and the strict-record growth of \(\chi_R\). Apply (4)–(5) and (2) on this event. [Two-way partition comparison](collective-mode.md) · [Extension across the critical vertical coupling](saturation-pressure.md)

In particular both eigenvalues of the conditional covariance matrix of the two remote probes exceed \(c_B\). The unconditional matrix adds the positive semidefinite covariance of their conditional means given \(s\). Its smaller eigenvalue is therefore also at least \(c_B\). This provides an observable using just the two released layers for the fixed-magnitude common-sign comparator. The residual in (1) also distinguishes preparations with an arbitrary observed scalar field amplitude.

For the fully open supercritical preparation \(\gamma=1+\delta\), \(\sqrt d\ll\delta\le\delta_0\), (2) gives two explicit estimates. First, restricting the unnormalized integral to \(|h|\le1\) gives
\[
 \inf_{\|e\|=1,\ e\in E_R}R_e(t)\ge c_B/Z_{\rm loc}
                    \qquad(0\le t\le c_B\chi_R).                      \tag{7}
\]
Indeed \(ds/dh=(1+\gamma K''(h))/\sqrt\gamma\asymp1\) and \(L(s)^2e^{-s^2/2}\) is bounded below on this interval. The release horizon \(T_*=c J_R\delta^2/d\), \(J_R=\chi_R^2/R^3\), lies in (7) on taking the fixed \(\delta_0\) small in the earlier release experiment, by its bound \(d\ge c\chi_R/R^3\). Thus the genuine fully open and shared-sign preparations can be distinguished in principle even at that horizon. The signal floor in (7) may be very small.

Second, writing \(b_+^2=\delta/d\), and decreasing \(\delta_0\) in terms of \(B\),
\[
 \inf_{\|e\|=1,\ e\in E_R}R_e(t)\ge
 \frac{c_B\,\delta^{-1/2}\exp[3\delta^2/(\gamma^2d)]}
      {(1+\delta^3/d)Z_{\rm loc}}
 \qquad(0\le t\le c_B\chi_R/b_+).                                    \tag{8}
\]
To see the exponential factor, put \(D(h)=h^2/2-K(h)\le d h^4/24\). Completing the square at the actual tilted mean gives
\[
 2\log L(s)-s^2/2
 = 2K(h)-h^2/\gamma+\tfrac\gamma2(m(h)-h/\gamma)^2
   +2\log\mathbb E_{hY} e^{-\gamma(Y-m(h))^2/2}
 \ge (1-\gamma^{-1})h^2-dh^4/12-C.
\]
The right side stays above \(3\delta^2/(\gamma^2d)-C'\) within a fixed small multiple of \(1/\sqrt\delta\) of \(h=\sqrt{6\delta/(\gamma d)}\). On this interval (4)–(5) give a positive numerator and a denominator at most \(C_B(1+\delta^3/d)\). The bound \(b_+/\chi_R=o(1)\) follows from \(d\ge c\chi_R/R^3\) and strict-record growth. Integrate (2) in these variables. Bound (8) extends to \(T_*\) whenever \((\chi_R/R^3)\delta^{5/2}\le c_B d^{3/2}\), up to the absolute constant in the definition of \(T_*\). [Release horizon and ordinary-field comparison](release-relaxation.md)

The second eigenvalue admits a stronger estimate in a three-dimensional space of signed readouts in \(B\). Use four subboxes in (3) and intersect their span with \(u^\perp\), giving three dimensions. At each fixed \(s\) and in each two-dimensional test subspace \(V_2\) choose a unit \(e(s)\in V_2\) with \(\mu_sX_{e(s)}=0\). The test \(e(s)\cdot z_\perp\) then has reference variance one and is orthogonal to \(M\) in that Gaussian fiber. In (1) sum the squared projection lower bounds for an orthonormal basis of \(V_2\). By Cauchy–Schwarz their sum dominates the square of the projection for the particular linear combination \(e(s)\). Its thermal covariance is bounded below on the entire saddle interval by (4)–(5), uniformly in the chosen direction. Hence the trace on every such subspace is at least \(c_B\delta^{-1/2}\exp[3\delta^2/(\gamma^2d)]/Z_{\rm loc}\). Apply this to the two smallest eigenmodes to conclude that the two largest eigenvalues of this conditional covariance matrix are at least half that bound. This removes the factor \(1+\delta^3/d\) when measuring two eigenvalues from three fixed probes.

## Comparison with the shared magnetization

There is also a relative upper bound in the actual fully open supercritical preparation, through its entire prescribed release horizon. Let \(L_\gamma=\nu_\gamma(Y_1Y_2)\). Then for \(\sqrt d\ll\delta\le\delta_0\) and unit \(e\in E_R\),
\[
 \sup_{t\le T_*}R_e(t)/L_\gamma
        \le C_B(\delta+d/\delta).                                    \tag{9}
\]
Write \(Q_\gamma=\nu_\gamma X_1X_2^{\mathsf T}\succeq0\) and \(P_\perp=I-uu^{\mathsf T}\). The finite-graph trace inequality \(\operatorname{Tr}Q_\gamma\le\gamma\operatorname{Tr}T^2+\gamma\operatorname{Tr}(TQ_\gamma)\) in the collective-mode proof uses positivity of the layer conditional operator, FKG, and the pointwise arbitrary-field covariance bound. These steps hold for every \(\gamma\ge0\). With the uniform strict-record spectral gap \(g\) below one on \(u^\perp\), they give
\[
 (1-\gamma+\gamma g)\operatorname{Tr}(P_\perp Q_\gamma)
 \le\gamma\operatorname{Tr}T^2+(\gamma-1)L_\gamma .
\]
For \(\gamma=1+\delta\) and sufficiently small fixed \(\delta_0\), this bounds the transverse trace by \(C(1+\delta L_\gamma)\). The positive lower partition bound of the full preparation and \(Z(1)\asymp d^{-1/4}\) imply \(\log[Z(1+\delta)/Z(1)]\ge c\delta^2/d-\frac12\log(\delta/\sqrt d)-C\). The secant slope lower bound for \(\operatorname{Tr}Q_\gamma=(\log Z)'(\gamma)\) thus gives \(L_\gamma\ge c'\delta/d\). [Collective trace calculation preceding (1a)](collective-mode.md) · [Full preparation pressure (2)](vertical-release.md)

Given the shared rows, the initial squared conditional spin mean in direction \(e\) averages to \(e^{\mathsf T}Q_\gamma e\le\operatorname{Tr}(P_\perp Q_\gamma)\). To pass to the released readout, condition in the original two-layer lift on both continuous coordinates at time zero. Spin pairs are independent across sites, and each first-layer posterior mean differs from the unshifted local tangent by at most \(C w_i\). Thus \(\mathbb E|m_b(\zeta_0)-X_e|^2\le C(\|b\|^2+(\sum |b_i|w_i)^2)\le C_B(1+J_R^{-1})/\chi_R\). Use the stationary two-layer diffusion in those original coordinates as the reference over time. The squared drift change on release is at most \(C/J_R\) pointwise and \(\|\nabla m_b\|^2\le C_B/\chi_R\), so the same tail integration as in (5) gives mean squared increment \(\le C_B(t/\chi_R+t^2/(\chi_R J_R))\). Conditional Jensen and the transverse trace estimate now give
\[
 R_e(t)\le C_B[1+\delta L_\gamma+t/\chi_R+t^2/(\chi_R J_R)].
\]
At \(t\le T_*\), divide by \(L_\gamma\ge c\delta/d\) and use \(J_R/\chi_R=\chi_R/R^3\le Cd\) to obtain (9). In particular, for \(\delta\to0\) this transverse signal is a vanishing fraction of the shared magnetization product even if its absolute size is observable.

Bound (6) gives an order-one residual even at the critical vertical coupling, where the total shared magnetization variance grows like \(d^{-1/2}\). Beyond the critical window, (7)–(8) retain the full partition cost of the genuine preparation. A scale-uniform transverse amplitude for the entire supercritical experiment remains open. The scalar mixture calculation separates a measurable preparation effect from the signed response lower bound needed for the original non-Gaussian subsequence.
