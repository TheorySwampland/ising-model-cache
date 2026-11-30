# The activated spin clock of the local Langevin lift

Author derivation, 2026-11-30. Fix the physical coupling \(\beta=\beta_c\) and let the auxiliary site coefficient \(s\) of the [lattice Langevin diffusion](lattice-langevin.md) tend to infinity. On an explicit accelerated clock the equilibrium Dirichlet form converges to a reversible spin-flip form. The unmarked two-time spin experiment and the ratio of the two spectral gaps converge uniformly over finite free boxes with bounded physical fields. On each fixed graph a marked form limit also identifies the activity recorded by \(\operatorname{sech}^2\) during successful flips and during excursions that return to the original well. Variational diffusion-to-reaction limits for double wells are established methodology. The coefficients, interfacial profile and marks below are derived for this Gaussian mixture. [Peletier–Savaré–Veneroni](https://doi.org/10.1137/090781474)

## The clock and the limiting generator

Write \(N=|\Lambda|,\ K_{ii}=\beta\deg(i),\ K_{ij}=\beta\mathbf1_{i\sim j}\) for \(i\ne j\), and \(B=s^2I+K=Q^\mathsf TQ\). The spin law \(\mu(\sigma)=Z^{-1}\exp[\beta\sum_{\{i,j\}}\sigma_i\sigma_j+h\cdot\sigma]\) is independent of \(s\). The vector of local fields \(p=Q^\mathsf Tz\) has \(N(B\sigma+h,B)\) law conditional on \(\sigma\). Set
\[
 \pi_s(x)=\frac{e^{-(x^2+s^2)/2}}{\sqrt{2\pi}}\cosh(sx),\qquad
 R_s=\int_{-s/2}^{s/2}\frac{dx}{\pi_s(x)},\qquad
 T_s=R_s/2\sim\frac{\pi\sqrt{2\pi}}{2s}\,e^{s^2/2}.                 \tag{1}
\]
Here \(\pi_s\) is the equal mixture of \(N(s,1),N(-s,1)\). The asymptotic follows by \(p=sx\), since \(\int_{\mathbb R}\operatorname{sech}p\,dp=\pi\). On \(|p|\le s^2/2\), the remaining factor \(e^{p^2/(2s^2)}\operatorname{sech}p\) is dominated by \(2e^{-3|p|/4}\).

On time \(T_s t\), the limiting spin chain flips coordinate \(i\) at rate
\[
 q_i(\sigma)=\exp\!\left[-\frac{\beta\deg(i)}2
      -\sigma_i\left(h_i+\beta\sum_{j\sim i}\sigma_j\right)\right].   \tag{2}
\]
For fixed exterior spins \(\tau=\sigma_{\ne i}\), the edge conductance is
\[
 c_{i,\tau}=\mu(\tau,+)q_i(\tau,+)=\mu(\tau,-)q_i(\tau,-)
       =e^{-K_{ii}/2}\sqrt{\mu(\tau,+)\mu(\tau,-)} .
\]
Thus the limiting stationary form is \(\sum_{i,\tau}c_{i,\tau}|f(\tau,+)-f(\tau,-)|^2\), each unordered edge counted once. Compared at the level of actual rates, \(q_i\) equals the usual rate-one heat-bath flip rate times \(2e^{-\beta\deg(i)/2}\cosh(h_i+\beta\sum_{j\sim i}\sigma_j)\).

A one-dimensional calculation checks the absolute prefactor. Put \(\lambda=B_{ii}\) and \(H=h_i+\beta\sum_{j\sim i}\tau_j\). Conditional on these other physical spins, the equilibrium density of \(p_i\) is
\[
 \rho_{\lambda,H}(p)=\frac{e^{-\lambda/2}}{\sqrt{2\pi\lambda}\cosh H}
           e^{-(p-H)^2/(2\lambda)}\cosh p .
\]
The one-coordinate diffusion with these frozen spin forces has mobility \(\lambda\) and drift \(-p+H+\lambda\tanh p\). Between \(\pm\lambda/2\) its resistance is \(\int dp/(\lambda\rho_{\lambda,H})\sim\pi\sqrt{2\pi/\lambda}\,e^{\lambda/2}\cosh H\). Dividing its conductance by the appropriate well mass \(e^{\sigma_iH}/(2\cosh H)\) recovers (2) after multiplication by \(T_s\). The argument below leaves the other spins free to evolve.

## Convergence of the form, including local activity

For each site choose a bounded nonnegative continuous profile \(\psi_i\). Add the potential \(s^2\sum_i\operatorname{sech}^2(p_i)\psi_i(p_i)\) to the unaccelerated positive generator. This includes the unmarked case \(\psi_i=0\). Write
\[
 u(p)=\frac1\pi\int_{-\infty}^p\operatorname{sech}v\,dv
      =\frac2\pi\arctan e^p,\qquad p(u)=\log\tan(\pi u/2).
\]
The accelerated forms converge in the following Mosco sense to
\[
 \mathcal D^\psi(f)=
 \sum_{i,\tau}c_{i,\tau}
 \min_{\substack{g\in H^1(0,1)\\g(0)=f(\tau,-),\ g(1)=f(\tau,+)}}
 \int_0^1\!\big[|g'(u)|^2+\pi^2\psi_i(p(u))\,|g(u)|^2\big]\,du .   \tag{3}
\]
Identify the limiting Hilbert space \(L^2(\mu)\) by the lift \(I_s f(z)=f(\operatorname{sgn}p)\). Its norms and scalar products converge since \(\Pr(\operatorname{sgn}p\ne\sigma)\to0\) on the fixed finite graph. Weak convergence means bounded norms and convergence of all pairings with \(I_s f\). Bounded energies and norms imply strong compactness, measured by \(\|f_s-I_s f\|_{L^2(\rho_s)}\to0\) on subsequences. On each weakly convergent sequence the liminf dominates (3), and every \(f\) has a strongly convergent recovery sequence.

**Static density and compactness.** Center and integrate the OU coordinates orthogonal to \({\rm ran}(Q)\). They are independent of \(p\), averaging them lowers gradient energy and the nonnegative quadratic potential, and their conditional variance is bounded by their gradient energy. More generally the Gaussian Poincaré inequality in the full equilibrium mixture gives
\(\mathbb E\,{\rm Var}(f_s(z)\mid\sigma)\le\int|\nabla f_s|^2d\rho_s\).
Thus bounded accelerated energy makes the original observable close in \(L^2\) to its \(2^N\) conditional component means. Bounded norm gives a convergent subsequence of these means and the strong compactness assertion. It suffices below to use functions in \(x=p/s\) with mobility \(D_s=B/s^2=I+K/s^2\).

In these coordinates the density is exactly \(W_s(x/s)\prod_i\pi_s(x_i)\), where
\[
 W_s(y)=\frac{2^N e^{-{\rm tr}K/2}}{Z\sqrt{\det D_s}}
 \exp\!\left(\tfrac12 y^\mathsf T K D_s^{-1}y+y^\mathsf T D_s^{-1}h
        -\tfrac1{2s^2}h^\mathsf T D_s^{-1}h\right).
\]
This follows by summing the conditional Gaussians over \(\sigma\). On compact \(y\)-sets this multiplier converges uniformly to \(W(y)=(2^N/Z)e^{-{\rm tr}K/2}\exp(\tfrac12y^\mathsf TKy+y\cdot h)\). In particular \(W(\sigma)=2^N\mu(\sigma)\) and \(W(\tau,0)=2^N c_{i,\tau}\), where the zero coordinate is at \(i\). The quadratic gradient integrand differs from its Euclidean counterpart by a relative \(O_\Lambda(s^{-2})\).

**Lower bound.** For each \(i,\tau\), restrict the other coordinates to \(|x_j-s\tau_j|\le L\) at fixed \(L\). These transverse tubes are disjoint for fixed \(i\) and large \(s\). Different \(i\)'s use their own gradient energy and their own potential. Freeze the transverse \(x'=x_{\ne i}\) and fix arbitrary endpoints \(x_\pm\in[\pm s-1,\pm s+1]\). For the line at this \(x'\) write \(\omega(x)=\pi_s(x)W_s((x',x)/s)\), with the coordinate \(x\) inserted at \(i\), and \(R=\int_{x_-}^{x_+}\omega^{-1}dx\). Uniformly over these choices,
\[
 R/R_s\longrightarrow W(\tau,0)^{-1}.
\]
Indeed in the \(p=sx\) variable the resistance density is proportional to \(e^{p^2/(2s^2)}\operatorname{sech}p/W_s\). On \(|x|\le s+1\) it has a fixed integrable exponential envelope, and on bounded \(p\) the multiplier tends uniformly to \(W(\tau,0)^{-1}\).

In the normalized resistance coordinate \(u_s(x)=R^{-1}\int_{x_-}^x\omega^{-1}d\xi\), the derivative part is \(R^{-1}\int_0^1|g'|^2du\). The image under \(u_s\) of \(Rs^2\operatorname{sech}^2(sx)\psi_i(sx)\omega(x)dx\) converges weakly to \(\pi^2\psi_i(p(u))du\), uniformly over the tube and endpoints. In \(p\) its density tends to \(\pi\operatorname{sech}p\,\psi_i(p)\) with an integrable envelope, and \(u_s(p/s)\to u(p)\). Thus each line energy is bounded below by \(R^{-1}\) times the minimal quadratic expression in (3) with its actual endpoint values, up to \(o(R^{-1})(|f_s(x',x_-)|^2+|f_s(x',x_+)|^2)\). To justify the error uniformly, normalize the endpoint pair to unit norm. The minima have bounded \(H^1\) by affine interpolation. On \([0,1]\) any such sequence has a uniformly convergent subsequence, giving the liminf by the weak measure convergence. Using the limiting minimizer with the endpoints adjusted by an affine correction gives the converse for each converging pair.

Average the two endpoints independently using the unit Gaussian densities about \(\pm s\), restricted to the indicated unit intervals and normalized. On each fixed transverse tube the resulting endpoint values converge in squared mean to \(f(\tau,\pm)\). This is the conditional-Gaussian compactness above, since on these bounded displacements the original component densities are uniformly equivalent to the translated product Gaussian densities. Integrating in \(x'\) contributes \(2^{-(N-1)}\Pr(|G|\le L)^{N-1}\) in the limit for \(G\sim N(0,1)\). The factor \(T_s/R\to W(\tau,0)/2\) gives the conductance in (3) when \(L\to\infty\).

**Recovery.** On each coordinate use the resistance coordinate of \(\pi_s\) between \(\pm s/2\), extended by 0 and 1 outside that interval. Denote it by \(v_s(x)\). Let \(l_{i,-},l_{i,+}\) be the two minimizing functions in (3) with endpoint pairs \((1,0),(0,1)\). These functions are bounded and Lipschitz by the one-dimensional equation with bounded potential. Set
\[
 f_s(x)=\sum_\sigma f(\sigma)\prod_j l_{j,\sigma_j}(v_s(x_j)).
\]
This has the right well values and is uniformly bounded. In the \(i\)-derivative energy, \(R_s(v_s')^2\pi_s dx\) is the normalized resistance probability and \(v_s\) is uniform on \([0,1]\) under it. In the \(i\)-potential energy, \(R_s s^2\operatorname{sech}^2(sx)\psi_i(sx)\pi_s dx\) has the same limiting image \(\pi^2\psi_i(p(u))du\) as above. The exponentially small tails outside \(\pm s/2\) cost \(o(1)\), by the factor \(\operatorname{sech}(sx)\) in the \(p\)-density of this measure. All transverse coordinates divided by \(s\) converge to independent fair signs under the product reference law. On either interface measure the multiplier \(W_s(x/s)\) thus tends to \(W(\tau,0)\) in the integral. Dominated truncation follows from \(W_s(y)\le C\exp(C|y|^2+C|y|)\), the translated transverse product Gaussians, and the exponential interface tails (with the additional Gaussian factor in the potential tail). Summing the coordinate energies gives (3), including the vanishing relative mobility correction.

For \(\psi=0\), the minimum in (3) is the squared endpoint difference. Strong resolvent convergence follows also by minimizing the forms plus \(\lambda\|f_s-g_s\|^2\) for \(\lambda>0\) and strongly convergent data. Spectral calculus gives the positive-time semigroups. Multiplication by bounded well tests preserves strong convergence, so this implies convergence of all stationary finite-dimensional spin laws on the clock \(T_s\). One may read either \(\operatorname{sgn}p_i\) or a fresh exact posterior spin at the indicated times. This statement concerns finite-dimensional laws and avoids assigning a discrete jump trajectory to every rapid saddle recrossing. For linear readouts \(C_a,C_b\), which strongly converge to \(Y_a,Y_b\), bounded spectral calculus with \(x e^{-tx}\) gives for \(t>0\)
\[
 T_s\,\mathbb E[c_a^\mathsf TJ_{T_s t}c_b]\ \longrightarrow\
        \langle Y_a,H_{\rm flip} e^{-tH_{\rm flip}}Y_b\rangle_\mu .  \tag{4}
\]
Here \(J_t\) is the genuine Langevin Jacobian and \(H_{\rm flip}\) is the positive generator from (2). This uses the exact gradient-correlation identity in the [positive response representation](langevin-response.md).

## A comparison uniform in the size of the graph

Although the form limit was taken at fixed graph, a direct estimate compares both clocks with explicit constants in arbitrary free boxes. Assume \(\beta\) is fixed and \(\sup_i|h_i|\le H_0\). Write \(Tg=\mathbb E[g(\sigma)\mid z]\), \(T^*f=\mathbb E[f(z)\mid\sigma]\), \(E_z\) for the unaccelerated diffusion energy and \(E_{\rm flip}\) for the form from (2). Uniformly in the box,
\[
 \begin{split}
 E_{\rm flip}(T^*f)&\le [1+O(s^{-2})]T_s E_z(f),\\
 T_s E_z(Tg)&\le [\pi^2/8+O(s^{-2})] E_{\rm flip}(g),\\
 \|g\|^2-\|Tg\|^2&\le [\pi^2/4+O(s^{-2})]
                       E_{\rm flip}(g)/(s^2T_s).
 \end{split}                                                         \tag{U}
\]
For the first inequality fix \(\tau=\sigma_{\ne i}\). The projection of \(z\) perpendicular to \(\ell_i\) has the same Gaussian law for either value of \(\sigma_i\). Average \(f\) in this projection and use the difference of conditional Gaussian means in \(p=p_i\). If \(\Phi_-,\Phi_+\) denote the distribution functions of \(N(H\mp\lambda,\lambda)\) with labels \(-,+\) (means \(H-\lambda,H+\lambda\), respectively), integrating by parts gives the difference of averages as \(\int(\Phi_--\Phi_+)\partial_p f\,dp\) after the transverse average. Hence its square is bounded by the conditional energy of \(f\) in unit direction \(\ell_i/\sqrt\lambda\) times
\[
 R_{\rm mean}=\frac1\lambda\int_{\mathbb R}
              \frac{(\Phi_--\Phi_+)^2}{\rho_{\lambda,H}(p)}dp
 =\pi\sqrt{\frac{2\pi}{\lambda}}\,e^{\lambda/2}\cosh H
       [1+O(\lambda^{-1})].
\]
The expansion is uniform for \(|H|\le H_0+6\beta\). On \(|p-H|\le\lambda/2\) the two Gaussian cdfs differ by \(1+O(e^{-c\lambda})\), and \(\int\operatorname{sech}p\,e^{(p-H)^2/(2\lambda)}dp\) there is \(\pi+O(\lambda^{-1})\) by a quadratic Taylor remainder with an integrable exponential envelope. Between \(\lambda/2\) and \(3\lambda/2\) in \(|p-H|\), the normalized resistance tail is exponentially small. Beyond \(3\lambda/2\), the squared Gaussian tail of \(\Phi_--\Phi_+\) times the reciprocal density gives \(O(e^{-\lambda/2}e^{-(|p-H|-\lambda)^2/(2\lambda)})\) in the normalized integrand. The same expansion for (1) has relative error \(O(s^{-2})\). Multiply this resistance by \(c_{i,\tau}/\mu(\tau)=e^{-\beta\deg(i)/2}/(2\cosh H)\). The result is \(T_s[1+O(s^{-2})]\). The row sum bound on the Gram matrix of the unit directions \(\ell_i/\sqrt{\lambda_i}\) is \(1+6\beta/s^2\), so the sum of the directional energies is at most this factor times the full energy. This proves the first line of (U).

For the other two lines write \(\delta_i g=(g(\tau,+)-g(\tau,-))/2\). Conditional on \(z\), the independent spins give
\(\nabla Tg=Q(v_i\mathbb E[\delta_i g\mid z])_i\).
Thus the energy is at most \((s^2+12\beta)\sum_i\mathbb E[v_i^2(\delta_i g)^2]\). Conditional variance tensorization similarly bounds \(\|g\|^2-\|Tg\|^2\) by \(\sum_i\mathbb E[v_i(\delta_i g)^2]\). Conditional on \(\tau\), the density \(\rho_{\lambda,H}\) gives
\[
 s^2T_s\,\mathbb E[v_i^m\mid\tau]
   =\frac{\pi e^{-\beta\deg(i)/2}}{2\cosh H}
      \left[\int_{\mathbb R}\operatorname{sech}^{2m-1}p\,dp+O(s^{-2})\right]
 \qquad(m=1,2).
\]
The two integrals equal \(\pi,\pi/2\). Compare with \(E_{\rm flip}(g)=2\sum_i\mathbb E[e^{-\beta\deg(i)/2}\operatorname{sech}H\,(\delta_i g)^2]\) to obtain (U). These two estimates refine the conditional-expectation argument in the [earlier energy comparison](lattice-langevin.md).

Let \(\gamma_z,\gamma_{\rm flip}\) be the nonconstant gaps. Gaussian Poincaré on each mixture component controls \(\|f\|^2-\|T^*f\|^2\le E_z(f)\). Applying (U) in the two variational gap principles gives
\[
            1-O(s^{-2})\ \le\
       \frac{T_s\gamma_z}{\gamma_{\rm flip}}\
                \le\ \pi^2/8+O(s^{-2}) .                            \tag{V}
\]
Here \(\gamma_{\rm flip}\) is bounded above uniformly by testing one coordinate, whose variance is bounded below by \(\operatorname{sech}^2(H_0+6\beta)\). For the upper bound use \(Tg\) with \(g\) a gap minimizer and the last line of (U). The upper constant in (V) comes from the specific posterior lifting kernel.

## Removing the posterior energy cost uniformly

Smooth the posterior output for a short time, \(J=P^s_{L/(2s^2)}T\). For each fixed \(L>0\),
\[
  T_s E_z(Jg)\le
   \left[\frac\pi4\int_{\mathbb R}\operatorname{sech}p\,
          (\mathcal P_L\tanh)'(p)\,dp+O_{\beta,H_0,L}(s^{-2})\right]
                      E_{\rm flip}(g).                               \tag{W}
\]
Here \(\mathcal P\) is the scalar semigroup of \(dX=\tanh X\,dt+\sqrt2\,dW\) on the real line. The displayed coefficient tends to one as \(L\to\infty\), with error \(O(e^{-L/4})\).

To prove (W) put \(A=-\mathcal L_s,\ D=\operatorname{diag}(\sqrt{\lambda_i})\) and denote the homogeneous one-form operator by \(H_1=A I+I-Q\operatorname{diag}(v)Q^\mathsf T\). Its quadratic form is a sum of the squares of exterior derivative and weighted divergence, so \(H_1\ge0\). In the isometric frame \(QB^{-1/2}\) of its invariant site-column subspace, its multiplication term uses \(B^{1/2}\operatorname{diag}(v)B^{1/2}\). Since \(\|B-D^2\|\le6\beta\) and both square roots have minimum at least \(s\), the Sylvester integral yields \(\|B^{1/2}-D\|\le3\beta/s\). Replacing the multiplication term by \(D\operatorname{diag}(v)D\) costs \(O_\beta(1)\) in operator norm. The new diagonal-in-index operator \(H_{\rm diag}\) is bounded below by \(-C_\beta\). Duhamel's formula therefore gives a semigroup error \(O_{\beta,L}(s^{-2})\) at time \(d=L/s^2\).

In the same frame \(\nabla Tg=B^{1/2}y\) with \(y_i=v_i \mathbb E[\delta_i g\mid z]\). Replacing \(B^{1/2}y\) by \(Dy\) changes its norm by at most \(C_\beta s^{-2}\|Dy\|\) in the sense of the difference of the vectors. By the proof of (U), \(T_s\|Dy\|^2\le C E_{\rm flip}(g)\). The exact gradient intertwining gives \(E_z(Jg)=\langle\nabla Tg,e^{-dH_1}\nabla Tg\rangle\). After these replacements its \(i\)-th term is \(\lambda_i\langle y_i,S_i y_i\rangle\), with \(S_i=e^{-d(A+1-\lambda_i v_i)}\). This operator has a positive symmetric kernel. For the two endpoint factors \(\mathbb E[\delta_i g\mid z]\) use \(xy\le(x^2+y^2)/2\), kernel symmetry and conditional Jensen. The term is at most
\[
    \lambda_i\mathbb E_{\mu(\tau)}
       \big[(\delta_i g(\tau))^2\,
            \mathbb E_{\rho_s}[v_i(z)(S_i v_i)(z)\mid \tau]\big].
\]

The inner expectation has a volume-uniform one-coordinate asymptotic. Feynman–Kac gives \(S_i v_i(z)=e^{-d}\mathbb E_z[\exp(\lambda_i\int_0^d v_i)\,v_i(z_d)]\). At time rescaled by \(\lambda_i\) the true coordinate \(p_i\) solves
\[
  dX=\left[\tanh X+\lambda_i^{-1}(\widetilde H_t-X)\right]dt
             +\sqrt2\,dW,\qquad |\widetilde H_t|\le H_0+6\beta .
\]
Indeed \(\widetilde H_t=h_i+\beta\sum_{j\sim i}\tanh p_j\) with the neighbors actually evolving. Couple to the scalar process of \(\mathcal P\) from the same \(p=p_i\) with the same scalar Brownian motion. On the bounded interval \([0,\lambda_i d]\) Grönwall and the Brownian maximal bound give expected sup difference at most \(C_L(1+|p|)/s^2\) uniformly in the other coordinates. The Feynman–Kac exponential is bounded by \(e^{\lambda_i d}\). Lipschitz continuity of \(v\), and \(\lambda_i d=L+O_{\beta,L}(s^{-2})\), give
\[
         S_i v_i(z)=(\mathcal P_L\tanh)'(p)
                           +O_{\beta,H_0,L}((1+|p|)/s^2).
\]
Indeed the scalar stochastic-flow derivative is \(\exp(\int_0^L\operatorname{sech}^2 X_u\,du)\). Changing its terminal time in the expectation of this derivative times \(v(X_L)\) costs \(O_L(|\lambda_i d-L|)\), by the bounded generator applied to \(v\) with the bounded scalar potential \(v\). Integrating the display against the actual \(v_i\rho_{\lambda_i,H}\), the integrable \(\operatorname{sech}p\) envelope gives (W) by the same scalar prefactors as (U).

The bounded harmonic function for \(\mathcal P\) with endpoint values \(\pm1\) is \(h_*(p)=2u(p)-1\). The difference \(\tanh-h_*\) belongs to \(L^2(\cosh p\,dp)\). Conjugating the negative scalar generator by multiplication by \(\sqrt{\cosh p}\) gives \(-\partial_p^2+1/4+\operatorname{sech}^2(p)/4\ge1/4\) in Lebesgue space. Thus \(\mathcal P_L(\tanh-h_*)\) decays there in the weighted norm at rate \(e^{-L/4}\). Integration by parts against \(\operatorname{sech}p\) and \(\int\operatorname{sech}p\,h_*'(p)dp=4/\pi\) give the claimed limiting constant.

In particular,
\[
 \lim_{s\to\infty}\sup_{\Lambda,\,\|h\|_\infty\le H_0}
 \left|\frac{T_s\gamma_z}{\gamma_{\rm flip}}-1\right|=0,\qquad
 \lim_{s\to\infty}\sup_{\Lambda,\,\|h\|_\infty\le H_0,\,t\ge t_0}
 \|T^*P^s_{T_s t}T-P_t^\star\|_{L^2(\mu)\to L^2(\mu)}=0
                   \quad(t_0>0).                                     \tag{X}
\]
For the gap upper bound use \(Jg\) in place of \(Tg\). The extra norm loss is at most \(d E_z(Tg)\) by the spectral theorem. Choose \(L=L_s\to\infty\) sufficiently slowly that the error in (W) vanishes and \(L_s/s^2\to0\). All preceding constants are uniform in the box. With \(A_*=H_{\rm flip}, B_*=T_sH_s\), the two contractions \(J,J^*\) compare the corresponding energies in both directions with multiplicative upper bound \(1+\epsilon_s,\ \epsilon_s\to0\), by (W) and the first bound in (U). Moreover
\[
 \|f\|^2-\|Jf\|^2\le\delta_s E_{A_*}(f),\qquad
 \|h\|^2-\|J^*h\|^2\le\delta_s E_{B_*}(h),\qquad \delta_s\to0 .
\]
The first uses the last bound of (U) plus \(d E_z(Tg)\), and the second uses conditional Gaussian Poincaré on \(P^s_{d/2}h\) plus \(d E_z(h)\).

For completeness let \(R_A=(I+tA_*)^{-1}\), \(R_B=(I+tB_*)^{-1}\). In the variational formula for \(J^*R_B J\), replacing a candidate \(v\) by \(J^*v\) gives the upper bound \((I+tA_* /(1+\epsilon_s))^{-1}\). Testing instead with \(v=J R_A f\) gives a lower quadratic-form bound \(R_A-C(\epsilon_s+\sqrt{\delta_s/t}) I\). Here \(\|(I-J^*J)R_A\|\le\sqrt{\delta_s/t}\) follows from the norm-loss estimate and the scalar energy of \(R_A\). The same argument with the two spaces reversed estimates \(R_B-JR_A J^*\). Hence \(\|R_BJ-JR_A\|\to0\) uniformly for \(t\ge t_0\). Polynomial approximation of \(x\mapsto e^{1-1/x}\) on \([0,1]\) with its value zero at 0 gives \(\|e^{-tB_*}J-Je^{-tA_*}\|\to0\) on the same range. Also \(\|(I-J^*J)e^{-tA_*}\|\le C\sqrt{\delta_s/t}\). Replacing \(J=P^s_{d/2}T\) by \(T\) in the sandwiched semigroup shifts microscopic time by only \(d\), an operator-norm error \(O(d/(tT_s))\) by spectral calculus. This proves the second conclusion of (X). It compares actual posterior spin observations at two physical times. The fixed-graph marked-process conclusion (3) remains a separate assertion.

For a direct critical four-point application take the original zero-field \(Y=Y_R\), \(F=Y^3-3\mu_\Lambda(Y^2)Y\). Both \(E_{\rm flip}(Y)\) and \(E_{\rm flip}(F)\) are \(O_\varphi(1/\chi_R)\), uniformly in the free box. Indeed (2) is uniformly bounded, the half-difference of the cubic at site \(i\) is \(a_i[3(Y-a_i\sigma_i)^2+a_i^2-3\mu_\Lambda(Y^2)]\), and zero-field fourth moments are bounded. Thus \(|\langle F,(I-P_t^\star)Y\rangle|\le C t/\chi_R\) by spectral calculus. On the inherited unbounded scales \(\chi_R\gtrsim R^{3/2}\) and \(D_R\gtrsim d_R=R^{-2/5}[\log(2+R)]^{-7/5}\), choose one \(s_R\) independent of the box so the second error in (X) is at most \(R^{-1}\) at \(t_0=1\). Two real posterior spin readings at diffusion times 0 and \(T_{s_R}t\) then obey
\[
 \limsup_{\Lambda\uparrow\mathbb Z^3}
 \sup_{1\le t\le R}\left|
     \mathbb E\big[F(\sigma_0)Y(\sigma_{T_{s_R}t})\big]+D_R\right|
      \le C_\varphi R^{-1/2}=o(d_R).
\]
The finite-box zero-time pairing tends to \(-D_R\) at each fixed scale, and the other errors are uniform. This locates the inherited signed fourth response on the physical activated time of the original local diffusion. [Static floor and probe transfer](langevin-response.md)

## Gate activity during switches and returns

Let \(L_s^i(t)=s^2\int_0^{T_s t}\operatorname{sech}^2(p_i(v))\,dv\). The stationary joint Laplace transforms of its increments and the finite-dimensional spin readouts follow from the semigroups of (3) by Feynman–Kac on each interval. For the constant profile \(\psi_i=\gamma_i\ge0\), put \(k=\pi\sqrt{\gamma_i}\). The two-terminal energy for this edge is
\[
 c_{i,\tau}\frac{k}{\sinh k}
      \{\cosh k\,(f_-^2+f_+^2)-2f_-f_+\}.                           \tag{5}
\]
At \(k=0\) use the continuous extension. This follows by solving \(-g''+k^2g=0\) on the unit interval. Consequently the limiting activity law at site \(i\) can be sampled in two parts conditional on the original chain of rates (2).

* At each successful \(i\)-flip add a fresh independent mark with Laplace transform \(k/\sinh k\). It is distributed as \(\sum_{n\ge1}X_n\) for independent exponentials \(X_n\) of rates \(n^2\).
* Between flips add an independent subordinator, an increasing process with independent stationary increments, at elapsed clock \(\int q_i(\sigma_t)\,dt\). Its Laplace exponent per clock unit is \(k\coth k-1=2\sum_{n\ge1}\gamma_i/(n^2+\gamma_i)\).

The product expansion of \(\sinh k/k\) gives the first assertion and its logarithmic derivative gives the second. The latter process can be constructed from a sum of rate-two compound Poisson processes with exponential marks of respective rates \(n^2\). Their total first moment is finite. On each spin state these two marking rules give off-diagonal coefficient \(q_i k/\sinh k\) and diagonal coefficient \(-q_i k\coth k\) in the tilted kernel, exactly (5). Independent choices for different sites give the full transform. A successful flip therefore carries mean \(\pi^2/6\), and the remaining excursions pay mean \(\pi^2/3\) per unit of the \(q_i\) clock. Two thirds of the stationary gate activity comes from this latter term.

For the signed native restoring coefficient \(U(p)=6\operatorname{sech}^4p-4\operatorname{sech}^2p\), use its positive and negative parts as two bounded nonnegative profiles. For an even profile \(w\), differentiating (3) at zero potential adds \(\pi^2c_{i,\tau}\int_0^1 w(p(u))[(1-u)f_-+uf_+]^2du\). Its successful-flip mean mark is \(\pi^2\int u(1-u)w(p(u))\,du\). The return mean per clock unit is \(\pi^2\int(1-u)^2w(p(u))\,du\), obtained from the change in the diagonal exit coefficient. Since \(U(p(u))=1/4-\cos(2\pi u)+(3/4)\cos(4\pi u)\), the two signed means respectively are
\[
        \frac{\pi^2}{24}+\frac{13}{32},\qquad
        \frac{\pi^2}{12}-\frac{13}{32}.                              \tag{6}
\]
Both are positive. Their sum \(\pi^2/8\) is one quarter of the total mean activity per clock unit, in agreement with the [native single-visit identity](shared-interaction.md). In particular successful switches and returns carry different quartic marks even though the stationary one-visit average is \(1/4\). As a direct normalization check, the conditional Gaussian density above gives \(s^2T_s\,\mathbb E[v_i\mid\sigma_{\ne i}]\to(\pi^2/2)e^{-\beta\deg(i)/2}/\cosh H\), which is \(\pi^2/2\) times the conditional mean of \(q_i\).

## Marks on the actual susceptibility path

The two adjacent segments of a genuine derivative path introduce additional bias. Write \(P_t^s\) for the unaccelerated diffusion, \(P_t^\star\) for the limiting spin chain, \(j_i^a(t,z)=\ell_i\cdot\nabla P_t^s C_a(z)\), and \(\Delta_i f(\tau)=f(\tau,+)-f(\tau,-)\). Centering linear observables leaves their \(j_i\) unchanged. At fixed \(t,t'>0\), for every bounded continuous \(w\),
\[
 \frac{T_s}{s^2}\mathbb E_{\rho_s}
     [v_i w(p_i)j_i^a(T_s t,z)j_i^b(T_s t',z)]
 \ \longrightarrow\
 \sum_\tau c_{i,\tau}\Delta_i(P_t^\star Y_a)(\tau)
                   \Delta_i(P_{t'}^\star Y_b)(\tau)
          \int_0^1\sin^2(\pi u)w(p(u))\,du .                         \tag{7}
\]
The left side is the two-sided intensity of an actual marked visit, rescaled in the two ages by \(T_s\) and in visit count by \(s^2T_s\). The unscaled cut identity is [the adjacent-segment formula](shared-interaction.md). Write \(\Theta_s^{ab}\) for the unnormalized positive path measure with nonnegative endpoint weights \(a,b\), and \(g_a=H_{\rm flip}^{-1}(Y_a-\mu Y_a)\) for the centered spin Poisson solution. There is also the whole-time statement
\[
 \frac1{s^2T_s}\int\sum_{j:i_j=i} w(p_i(t_j))\,d\Theta_s^{ab}
 \ \longrightarrow\
 \sum_\tau c_{i,\tau}\Delta_i g_a(\tau)\Delta_i g_b(\tau)
             \int_0^1\sin^2(\pi u) w(p(u))\,du .                     \tag{8}
\]
When the limiting coefficient is positive, the probability law of the local field at an occurrence counted with multiplicity is therefore \(2\operatorname{sech}^3(p)\,dp/\pi\), both in (7) and in (8). The restoring quartic mark \(U(p)\) has mean \(3/4\) under this law.

Here are details that justify the gradients and the integration over the whole horizon. In the unmarked recovery above, denote by \(L_sf\) the multilinear interpolation of \(f\) using \(v_s(x)\). Write \(H_s\) for the positive full scalar diffusion generator. For \(f=P_t^\star Y_a\), \(b_s=P_{T_st}^s C_a\) satisfies
\[
 T_s\int|\nabla(b_s-L_s f)|^2d\rho_s\longrightarrow0 .
\]
Indeed \(T_s H_s b_s\) converges strongly to \(H_{\rm flip} f\) by bounded spectral calculus at \(t>0\). The energy of \(b_s\) converges by the same argument. Polarizing against the strongly convergent recovery and using its energy limit proves the display. For the whole-time version take \(b_s=(T_sH_s)^{-1}(C_a-\rho_s C_a)\), \(f=g_a\). Compactness and the unmarked liminf give a uniform positive lower bound on the first nonconstant eigenvalue of \(T_sH_s\) for all sufficiently large \(s\). Otherwise unit, centered, vanishing-energy tests would converge strongly to a constant of mean zero and norm one. The bounded inverse on the orthogonal complement of constants therefore gives the same strong convergence, and polarization against \(L_sg_a\) again gives gradient-energy convergence.

For \(L_s f\) in the \(x\) coordinates, \(\ell_i\cdot\nabla_z L_s f=s(D_s\nabla_x L_sf)_i\). Replacing \(D_s\) by \(I\) in this divided direction costs \(O_\Lambda(s^{-2})\) in the bounded scaled energy norm. The gradient-energy convergence permits this replacement by the interpolant also for \(b_s\), with any bounded multiplier \(v_i w(p_i)\). Now the recovery calculation already proved gives (7), since the normalized interface resistance is uniform in \(u\) and \(v_i=\sin^2(\pi u)\). At fixed \(s\), integrating the positive marked cut in both ages yields the product of the directional gradients of \(H_s^{-1}\bar C_a\) and \(H_s^{-1}\bar C_b\). The scalar gap and energy estimates at each finite graph justify this step first for nonnegative \(w\), and then by subtraction for bounded \(w\). Applying the Poisson version of the energy convergence gives (8), without interchanging an uncontrolled long-time tail and \(s\to\infty\).

The local part and its environment correction can be separated quantitatively. In [the local Ward identity (2)](shared-interaction.md) with the true two-leg weight as \(H\), the bare conditional coefficient tends uniformly to \(1/4\). Equations (7)–(8) make the whole coefficient tend to \(3/4\), so the signed adjacent-segment contribution tends to \(+1/2\) times the unmarked cut whenever its limiting weight is positive. For identical endpoints and ages a second comparison is immediate. Let \(q_{s,i}=\rho_s v_i\), \(k_i^a(t)=\mathbb E[v_i j_i^a(t)]\), and \(f=P_t^\star Y_a\). One has
\[
 s^2T_s q_{s,i}\longrightarrow\pi^2\sum_\tau c_{i,\tau},\qquad
 T_s k_i^a(T_st)\longrightarrow
        \langle\sigma_i,H_{\rm flip} f\rangle_\mu
        =2\sum_\tau c_{i,\tau}\Delta_i f(\tau).
\]
The second statement follows by \(\nabla m_i=v_i\ell_i\), scalar spectral calculus and the strong convergence of \(m_i=\tanh p_i\) to \(\sigma_i\). Consequently the factorized part \(k_i^a(T_s t)^2/q_{s,i}\) of the full intensity \(\rho_s[v_i j_i^a(T_s t)^2]\) has limiting fraction
\[
   \frac8{\pi^2}\,
      \frac{(\mathbb E_{c_i}\Delta_i f)^2}{\mathbb E_{c_i}(\Delta_i f)^2}
            \ \le\ \frac8{\pi^2},                                    \tag{9}
\]
where \(c_i\) denotes the normalized edge conductances on the exterior configurations for this site. The denominator is assumed positive. Thus at least \(1-8/\pi^2\) of this actual two-sided cut comes from the conditional covariance of its adjacent segments. The sign and fraction in (7)–(9) refer to the fixed-graph activated limit.

For the factorized legs one can identify their whole relative-time profile. Extend each \(k_i^a\) by zero at negative times and put \(r_{i,a}(t)=\mathbf1_{t>0}\langle\sigma_i,H_{\rm flip}P_t^\star Y_a\rangle\). Then
\[
 T_s\int_{\mathbb R} k_i^a(v)k_i^b(v+T_s d)\,dv
    \ \longrightarrow\ \int_{\mathbb R}r_{i,a}(t)r_{i,b}(t+d)\,dt
\]
uniformly in the relative lag \(d\). Indeed \(T_s\mathcal E_s(m_i)\) and \(T_s\mathcal E_s(m_a)\) are bounded, where \(m_a=\sum_j a_j\tanh p_j\) and here \(\mathcal E_s\) is the unaccelerated gradient energy. Use \(\nabla m_a=Q\operatorname{diag}(v)a\), \(\|Q\|^2=O(s^2)\) and \(\mathbb E v_i^2=O(e^{-s^2/2}/s)\). The activated spectral gap gives \(|T_s\langle m_i,H_s P^s_{T_s t}m_a\rangle|\le C_\Lambda e^{-c_\Lambda t}\). Now \(m_a=C_a-H_s C_a\) up to a constant, and \(k_i^a(v)=\langle m_i,H_s P_v^s C_a\rangle\). It follows that \(k_i^a+(k_i^a)'=\langle m_i,H_s P^s_v m_a\rangle\), with \(k_i^a(0)=a_i\rho_s v_i\). Convolution with \(e^{-v}\mathbf1_{v\ge0}\) gives the same integrable envelope on the activated clock. The preceding pointwise convergence at \(t>0\) now holds in \(L^2(dt)\), proving the uniform correlation limit by Cauchy–Schwarz. The physical lag width of these independent legs is therefore set by \(T_s\) in this fixed-graph limit. Their shared-environment correction is given separately in (9).

For a calibration, take \(N\) independent spins, zero physical field and \(a_i=N^{-1/2}\). Then \(g_a=Y_a/2\). Summing (8) over all sites gives the same limiting normalized visit count \(1/4\) at every \(N\), and the positive signed quartic sum gives \(3/16\). The original spin deficit is \(2/N\). This identifies explicitly why positive activated visit vertices alone cannot detect a non-Gaussian field tangent.

## What two copies share on the activated clock

Drive two stationary copies of the original Langevin equation with corresponding Brownian correlations \(0<\theta<1\). At each time the common-clock minimum of the two local activities has expectation bounded by that of \(\sqrt{v_i^1v_i^2}\). The Mehler estimate on the two causal Brownian pasts bounds it by \((\mathbb E[\operatorname{sech}^{1+\theta}p_i])^{2/(1+\theta)}\). From the one-coordinate density, the latter expectation inside parentheses is at most \(C_{\theta,h}e^{-\lambda_i/2}/\sqrt{\lambda_i}\), because \(\int\operatorname{sech}^{\theta}p\,dp<\infty\). Thus
\[
 s^2T_s\,\mathbb E\min(v_i^1,v_i^2)
 \le C_{\theta,h,\Lambda}
 s^{-(1-\theta)/(1+\theta)}
       \exp[-(1-\theta)s^2/(2(1+\theta))].                           \tag{10}
\]
The constant may be chosen uniformly for \(\theta\in[1/2,1)\). For \(\theta=0\), independence and \(\mathbb E[\operatorname{sech}p_i\mid\sigma_{\ne i}]=e^{-\lambda_i/2}/\cosh H\) give \(O(s e^{-s^2/2})\). Each separate stationary activity has positive limiting mean. On any bounded interval of activated time (10) makes their common minimum vanish in \(L^1\), even for \(\theta_s\uparrow1\) when \((1-\theta_s)s^2\to\infty\). These are the actual stationary trajectories. An additional reweighting by two entire response paths changes their law.

At fixed \(\theta<1\), even the limiting **spin chains** are independent in stationary finite-dimensional laws on the activated clock. To see this, earlier [Brownian-chaos bounds (1), (5)](coupled-noise.md) for \(C_{e_i}=z_i/s\) give a shared equal-time covariance tending to zero. Use \(\tau=s^{-2}\) and \(t_0=3\log s\) in the earlier (5), followed by (1). By Mehler and Cauchy–Schwarz, any unequal-time, unequal-site shared covariance is bounded by the geometric mean of the corresponding equal-time auto-pair shared covariances. Stationary time shifts commute with the Mehler operator on the full Brownian noise. This bound is therefore uniform in the physical separation of the readout times.

For bounded Lipschitz functions of finitely many such row readouts in each copy, the absolute covariance is bounded by the sum of the mixed shared linear covariances times the respective coordinate Lipschitz constants. Indeed between observation times the conditional expectation of each multi-time test is a function of its past observations and current state. Its gradient in that state is bounded coordinatewise, by the cooperative Jacobian, by the sum of the gradients \( \nabla P_{t_j-t} C_{e_{i_j}}\) for the remaining times with their Lipschitz coefficients. Integrate the joint backward martingale bracket over their common past as in the single-time proof. Each resulting term is exactly the nonnegative linear shared covariance at its pair of times. Functions on finitely many spin readouts have bounded Lipschitz extensions there, and the conditional mixture gives \(z_i/s-\sigma_i\to0\) in \(L^2\) at each time (the fixed field contributes only \(O(s^{-2})\)). This proves the assertion, also when \((1-\theta_s)\log s\to\infty\) by the same chaos bound.

The growing barrier fixes an explicit physical time, a nontrivial gate-activity mark and a quantitative common-time obstruction. Only the unmarked gap and spin semigroup in (X) have been compared uniformly across graph sizes. A scale-uniform signed fourth response of the limiting spin dynamics is still needed for the original non-Gaussianity problem.
