# Compensation of the Langevin likelihood

Author derivation, 2026-11-30. In the [positive response expansion, equations (1)–(6)](langevin-response.md), a typical long zero-field trajectory makes an exponentially small contribution to the field likelihood, while the field measure of the same long-time sector stays of order one. Its compensation comes from exponentially rare trajectories. On every sufficiently large finite box of the sparse-plane problem the full likelihood already has infinite variance if the integration includes all times. This persists when all independent noise directions invisible to the derivative environment have been removed and only the *unsigned* local derivative environment is observed. Fixed endpoints, in contrast, give a bounded projection. These conclusions concern the actual local Langevin representation of the nearest-neighbor model.

## Source coordinate

Use a connected finite free box \(\Lambda\) with at least two sites. Let \(Q,B=Q^\mathsf TQ,\ell_i=Q_{\cdot i},a,w,s,b=s^2+12\beta\) be as in the [lattice construction](lattice-langevin.md), with fixed \(\beta=\beta_c,s>1\), \(a,w\ge0\). Write \(Y=a\cdot\sigma\), \(M_\Lambda(k)=\mu^\Lambda_0e^{k w\cdot\sigma}\) and \(V_k=\operatorname{Var}_{\mu^\Lambda_k}Y\), where \(k\) is the physical field parameter. The lattice coefficients retain their infinite-volume normalization. On the boxes in question \(\operatorname{Var}_0^\Lambda(w\cdot\sigma)\le1\) and \(V_0\to1\) for each fixed probe scale as the free box exhausts space. In all large-scale bounds below take boxes sufficiently large for that scale, then take the thermodynamic limit first.

Put \(p=Q^\mathsf Tz\). With the minimal-norm lift \(c_w^*=QB^{-1}w\), write \(\tau_w^*=w^\mathsf TB^{-1}w\), and define \(\tau_a^*\) in the same way. The reduced equation is
\[
 dp=(-p+B\tanh p+kw)\,dt+\sqrt{2B}\,dW'_t .
\]
This coordinate contains every observed \(v_i=\operatorname{sech}^2p_i\). The discarded orthogonal coordinates form an independent Ornstein–Uhlenbeck process at zero field. Any lift \(Q^\mathsf Tc_w=w\) has the form \(c_w^*+c^\perp\). The corresponding score from \(c^\perp\), conditional on the reduced path of a fixed length \(t\), is an independent centered Gaussian with variance \(|c^\perp|^2(1+t/2)\). Integrating its exponential removes precisely this part of the quadratic compensator, for both field signs. Alternatively apply Girsanov directly to the reduced diffusion and its equilibrium tilt. The weight of every record with \(n\ge1\) visits still has the form (1) of the response note: first and last contractions use \(Q^\mathsf Tc_a=a\), and the separate no-visit term for \(C_a^*=(c_a^*)^\mathsf Tz\) is \(e^{-t}\tau_a^*\). Since \(s^2I\preceq B\preceq bI\),
\[
 b^{-1}\|w\|_2^2\le\tau_w^*\le s^{-2}\|w\|_2^2.
\]
Thus minimizing the source noise keeps its order on a sparse plane. Below \(\Theta_k\) is the unnormalized \(n\ge1\) response measure on the reduced path, visit record and horizon. Its total mass is \(V_k\).

In this coordinate define
\[
 K_t^*=\tfrac12\left[w^\mathsf TB^{-1}(p_0+p_t)
                 -\int_0^t w^\mathsf TB^{-1}(-p_u+B\tanh p_u)\,du\right],
 \qquad D(t)=\tau_w^*(1/2+t/4).
\]
The forward path likelihood and its even version are
\[
 L_k=\frac{d\Theta_k}{d\Theta_0}=\frac{\exp(kK_t^*-k^2D(t))}{M_\Lambda(k)},
 \qquad L_k^{\rm e}=(L_k+L_{-k})/2 .
 \tag{1}
\]
All identities concern positive measures, so restrictions and integrations of nonnegative functions are valid even when higher moments diverge.

## Midpoint identity and the rare sector

Exactly, for any nonnegative record function \(f\),
\[
 \int f\sqrt{L_h}\,d\Theta_0
 =\frac{M_\Lambda(h/2)}{\sqrt{M_\Lambda(h)}}e^{-h^2\tau_w^*/8}
       \int f e^{-ut}\,d\Theta_{h/2},
 \qquad u=\frac{h^2\tau_w^*}{16}.
 \tag{2}
\]
For a globally even \(f\), replacing \(L_h\) by \(L_h^{\rm e}\) changes the left side to a value between itself and \(\sqrt2\) times itself by concavity and subadditivity of the square root. The leading ratio in (2) is at most one. In particular the expression on horizons \(t\ge T\) is at most \(e^{-uT}V_{h/2}\), before the possible factor \(\sqrt2\).

For \(f=1\) the remaining integral is a resolvent. With \(\mathcal H_{k}=-\mathcal L_k\) the nonnegative stationary scalar diffusion generator and \(\bar C_a^*\) the centered readout,
\[
 \int e^{-ut}\,d\Theta_k
 =\langle\bar C_a^*,\mathcal H_k(\mathcal H_k+u)^{-1}\bar C_a^*\rangle
   -\frac{\tau_a^*}{1+u}
 \le \frac{\tau_a^*}{u(1+u)} .
 \tag{3}
\]
The bound uses \(\langle \bar C_a^*,\mathcal H_k\bar C_a^*\rangle=\tau_a^*\). For \(h>0\) fixed, the ferromagnetic root identity also gives
\[
 e^{-h^2}G_{xy}^{\Lambda}\le
 \operatorname{Cov}_{\mu^\Lambda_h}(\sigma_x,\sigma_y)\le G_{xy}^{\Lambda}.
 \tag{4}
\]
Indeed the covariance ratio is the mean of \([M_{\Lambda\setminus C_x}(h)/M_\Lambda(h)]^2\) on the zero-field two-current root law. Each numerator is at least one by spin flip and the denominator is at most \(e^{h^2/2}\) by the Lee–Yang bound at zero-field variance at most one. GKS gives the upper ratio one. The field here is \(w\), and the root weights may independently use \(a\). In particular \(e^{-h^2} V_0\le V_h\le V_0\). [Deleted-domain covariance identity, equation (2)](source-geometry.md)

On the [sparse screen](spatial-field-screen.md), the normalized plane has \(\|w\|_2^2\asymp1\) on the given surface-row-sum scales: its unnormalized squared coefficient norm and variance are both comparable to one, by the row-sum bound and diagonal lower bound. Also \(\|a\|_2^2\asymp_\varphi1/\chi_R\). For the probability measures \(Q_0=\Theta_0/V_0,\ Q_h^{\rm e}=L_h^{\rm e}\Theta_0/V_h\), (2)–(4) give
\[
 1-\operatorname{TV}(Q_0,Q_h^{\rm e})
 \le \operatorname{Aff}(Q_0,Q_h^{\rm e})
 \le C_{\varphi,h,s}/\chi_R .
 \tag{5}
\]
Both orders are sharp up to constants for these fixed parameters. On \(1\le t\le2\), \(L_h^{\rm e}\ge e^{-h^2D(2)}/M_\Lambda(h)\ge c_{h,s}\). The \(n=1\) stationary response density there is
\(t e^{-t}\sum_i a_i^2\,\mathbb E_{\rho_0}\operatorname{sech}^2p_i\).
Conditionally on spins, \(p_i\) is Gaussian of bounded mean and variance between \(s^2\) and \(s^2+6\beta\), uniformly in \(i,\Lambda\) at fixed \(s\). Its probability on \([-1,1]\) is bounded below by a positive constant. This sector gives \(1-\operatorname{TV}\ge c_{\varphi,h,s}/\chi_R\). The lower bound on the affinity follows from the lower bound on the overlap.

There is a stronger statement on the sector carrying macroscopic mass. Fix a small constant \(\eta>0\) depending on \(h\) and use \(T=\eta/\tau_a^*\). The early \(n\ge1\) mass is at most \(T\tau_a^*\) in each field by spectral positivity of the centered linear readout autocorrelation. By (4), on \(t\ge T\) the masses of both \(\Theta_0\) and \(L_h^{\rm e}\Theta_0\) are bounded below for sufficiently large boxes. Set \(m=uT\asymp_{h,s}\chi_R\). Equation (2) gives
\[
 \Theta_0(t\ge T,\ L_h^{\rm e}>e^{-m})\le C e^{-m/2},\qquad
 \int_{\{t\ge T,\ L_h^{\rm e}<e^{m}\}}L_h^{\rm e}\,d\Theta_0
         \le C e^{-m/2}.
 \tag{6}
\]
For either bound, integrate \(\sqrt{L_h^{\rm e}}\) on the long sector and use the indicated threshold. The constants do not require a positive Binder floor. Thus the \(\cosh\) term supplies order-one mass on exponentially rare long records even if the endpoint-averaged susceptibility difference tends to zero.

## Conditional on the root pair

The separation is visible inside each sufficiently long spatial bridge. Let \(d\ge1\) be the graph distance from \(x\) to \(y\), in the finite connected box, and write the response density with its root factor \(a_xa_y\) omitted as \(j_k^{xy}(t)\). Then \(\int j_k^{xy}=\operatorname{Cov}_{\mu^\Lambda_k}(\sigma_x,\sigma_y)\). Conditional on endpoints, the folded and zero-field probability measures have affinity bounded by
\[
           C_{\beta,s,h}\exp(-c_{\beta,s,h}d)
 \tag{7}
\]
when \(\tau_w^*\asymp_s1\) as above. Indeed (2) discounts the midpoint density \(j_{h/2}^{xy}\) at rate \(u\). In the short sector \(t\le\delta d\), every path needs \(n\ge d+1\). The row sum of \(B\) is at most \(b\) and \(v_i\le1\), so, bounding the visit simplices and dropping \(e^{-t}\), one gets \(j_{h/2}^{xy}(t)\le b^{-1}\sum_{n\ge d+1}(bt)^n/n!\). Choose a fixed \(\delta>0\) with \(eb\delta<(\tanh\beta)/2\); the short integral is at most \(C d[(\tanh\beta)/2]^d\). GKS on the shortest path gives \(G_{xy}^{\Lambda}\ge(\tanh\beta)^d\), and (4) bounds the normalization below by \(e^{-h^2/2}G_{xy}^{\Lambda}\). The late integral divided by that normalization is at most \(e^{h^2/2}e^{-u\delta d}\). These bounds yield (7).

By contrast, projecting the folded likelihood onto the pair alone gives \(\mathbb E_{\Theta_0}[L_h^{\rm e}\mid x,y]=\operatorname{Cov}_h(\sigma_x,\sigma_y)/G^\Lambda_{xy}\in[e^{-h^2},1]\), with conditional expectations understood using \(\Theta_0/V_0\). Its complement is a positive estimator of the normalized loss with variance at most its mean. The deleted-domain formula in (4) realizes that projected complement as the conditional expectation of another \([0,1]\)-valued observable. This is a use of the previously derived static current formula; (7) shows how differently its dynamic path implementation behaves within those same endpoints.

## Exact power-moment cutoff

For any real \(p>1\) (here a scalar exponent, independent of the coordinate \(Q^\mathsf Tz\)), there is an exact identity
\[
 \int f L_h^p\,d\Theta_0
 =\frac{M_\Lambda(ph)}{M_\Lambda(h)^p}
   e^{p(p-1)h^2\tau_w^*/2}\int f e^{\theta_p t}\,d\Theta_{ph},\qquad
 \theta_p=\tfrac14 p(p-1)h^2\tau_w^* .
 \tag{8}
\]
Powers of the folded likelihood have the same integrability threshold on any flip-invariant sector, by \(2^{-p}L_h^p\le (L_h^{\rm e})^p\le (L_h^p+L_{-h}^p)/2\).

For clarity, each endpoint bridge has the same slow exponential rate in a fixed finite connected box. Work temporarily in the original site/edge coordinates with the positive site lifts \(c_x=e_x/s\), at field \(k\). On vector fields in \(L^2(\rho_k)\), the operator for the derivative semigroup is
\[
 \mathcal H_{1,k}=\mathcal H_k\otimes I+ I-\sum_i v_i(z)\ell_i\ell_i^\mathsf T .
\]
Differentiation of the scalar equation gives \(\nabla P_t^k f=e^{-t\mathcal H_{1,k}}\nabla f\). The scalar generator has compact resolvent: conjugating by \(\sqrt{\rho_k}\) yields the Schrödinger potential \(|\nabla U|^2/4-\Delta U/2\) with \(U=-\log\rho_k\), which grows quadratically at infinity in this fixed finite dimension. The vector operator adds a bounded potential. Its semigroup is positivity improving on all site and edge components. Indeed the scalar heat kernel is strictly positive, the insertions \(v_i\ell_i\ell_i^\mathsf T\) are entrywise nonnegative, and an insertion sequence joining any two row components exists along the connected incidence graph. The Dyson expansion gives a strictly positive contribution from such a sequence at every \(t>0\). Compactness and positivity improvement give a simple lowest eigenvalue with an eigenfunction strictly positive in every component.

This rate equals the scalar spectral gap \(\gamma_{\Lambda,k}>0\). The gradient of a scalar gap eigenfunction is a nonzero vector eigenfunction at that rate, by the intertwining (extend it by form approximation). Conversely the positive vector ground mode is detected by a constant positive site gradient. The resulting linear autocorrelation density equals \(\langle \bar C_x,\mathcal H_k e^{-t\mathcal H_k}\bar C_x\rangle\), so its exponential rate cannot be below the scalar gap. Integrating the corresponding diagonal readout tested against \(a\ge0\) gives
\[
       \gamma_{\Lambda,k}\le
     \frac{\|a\|_2^2/s^2}{V_k+\|a\|_2^2/s^2}<1
 \tag{9}
\]
because the full integrated derivative density is \(V_k+\|a\|_2^2/s^2\), while its value at zero time is \(\|a\|_2^2/s^2\). The scalar gap agrees in the reduced coordinate: the independent orthogonal OU modes have gap one and (9) is strict. Different lifts shift only this independent OU equilibrium.

Every pair of positive site gradients detects the same strictly positive ground eigenfunction. Thus
\[
       j_k^{xy}(t)\sim b_{\Lambda,k,xy}e^{-\gamma_{\Lambda,k}t}
           \quad(t\to\infty),\qquad b_{\Lambda,k,xy}>0 .
\]
The no-visit subtraction \(\mathbf1_{\{x=y\}}e^{-t}/s^2\) decays faster. The \(n\ge1\) visit density is lift independent. Together with (8) this proves, including equality at the divergent boundary,
\[
  L_h^{\rm e}\in L^p(Q_0^{xy})
       \quad\Longleftrightarrow\quad
       \theta_p<\gamma_{\Lambda,ph}
 \tag{10}
\]
for every pair; the same criterion holds on the unconditioned response probability. Field-dependent normalizations conditional on \(x,y\) are finite constants and have no effect on integrability. For \(1<p\le2\), (4) and (9) give \(\gamma_{\Lambda,ph}\le C_{s,h}\|a\|_2^2\) once \(V_0\ge1/2\). On the selected sparse screens the unconditional and endpoint-conditioned folded likelihoods consequently have infinite \((1+\delta)\)-moment already for \(\delta\ge C_{\varphi,h,s}/\chi_R\) in this interval. In particular the second moment diverges on each sufficiently large **finite** box at the indicated scales. Every fixed bounded horizon has finite moments; it is the integration over all path lengths that changes their existence.

This cutoff concerns a specific observation. If one keeps only \((t,x,y)\), the likelihood is \(j_h^{xy}(t)/j_0^{xy}(t)\), before conditional normalization. Its \(p\)-moment in the zero-field endpoint bridge is finite precisely when \(p\gamma_{\Lambda,h}>(p-1)\gamma_{\Lambda,0}\). At infinity this follows from the positive ground-state asymptotics above. At zero, the first possible visit number \(d+1\) gives a strictly positive leading multiple of \(t^{d+1}\) for each field; along a shortest path the stationary mean of the product of the \(v_i\)'s is positive and bounded convergence applies as all times tend to zero. For a repeated root \(d=0\) use the one-visit term. Ratios on each intervening compact time interval are continuous and positive. A uniform lower comparison of the two scalar gaps sufficient for a chosen \(p\) is additional information.

## Which unsigned information still retains the compensation

The folded likelihood (1) is already measurable in the complete time history of the local coefficients \(v_i(p(t))\). In fact this history determines \(|p_i(t)|\) by inversion. In the reduced diffusion the quadratic covariation of two neighboring absolute coordinates obeys
\[
 d[|p_i|,|p_j|]_t
  =2B_{ij}\operatorname{sgn}(p_i(t)p_j(t))\,dt .
 \tag{11}
\]
Tanaka's formula gives (11), with the local times contributing finite variation. The covariation is determined by the observed continuous paths, for example through common subsequential almost sure limits of the discrete quadratic sums. Each coordinate spends zero Lebesgue time at zero. Connectivity and \(B_{ij}=\beta>0\) recover all sign products along lattice paths at almost every time; continuity then recovers the matrix \(p(t)p(t)^\mathsf T\) everywhere. The vector diffusion almost surely avoids the origin on compact time intervals when \(|\Lambda|\ge2\): after a nonsingular linear coordinate change, the stopped law is locally absolutely continuous to ordinary Brownian motion with its continuous initial density, for which a point is polar in dimension at least two. Any two continuous lifts of that rank-one matrix history differ by a single global sign, since their normalized inner product must belong continuously to \(\{-1,1\}\). A measurable lift can be taken by fixing the sign of the first nonzero initial coordinate and continuing on successive intervals where a coordinate stays nonzero.

The expression for \(K_t^*\) preceding (1) is an odd functional of this lift. The \(\cosh\) in (1) is invariant under its remaining sign. Absolute continuity on each finite horizon transfers this pathwise assertion to the positive visit weights and their time integral. Accordingly all of (5)–(10) for the optimal folded likelihood survive observation of the visit record together with the full unsigned coefficient histories. A record carrying only coefficients sampled at individual visit times is a coarser experiment. The return gap still requires control of the projected endpoint loss at order one, or comparable genuinely coarse information about the derivative environment.
