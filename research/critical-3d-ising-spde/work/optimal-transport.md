# Spin transport for the compensated Langevin quartic

Author derivation, 2026-11-30. In a finite free box, let \(Y=\sum_i a_i\sigma_i\), \(v=\mu Y^2\), \(D=3v^2-\mu Y^4\) and \(H_2=Y^2-v\), with \(a\ge0\) and zero field. A second-order transport of the physical spins leaves a multiple of \(H_2\) as its entire likelihood error. It lifts to the original full Langevin space while keeping the first displacement \(g=\nabla A^{-1}C\) from the quartic identity. The resulting deterministic quartic exceeds \(D\) by at most \((D-2\sum_i a_i^3(Ga)_i)^2/[3(2v^2-D)]\). After box exhaustion this error is asymptotic to \(D_R^2/6\) along any sequence with \(D_R\to0\). An actual stationary trajectory retains the signed signal at activated lags of order \(\chi_R\). For four suitably chosen separated probes, one uncompensated positive magnetic response leg with a remote physical spin product has a deficit of order \(D_R\), measurable on a deterministic finite interval of long ages. [Original quartic](transport-quartic.md) · [Second displacement](transport-correction.md) · [Separated probe](separated-deficit.md)

## First displacement on the spin graph

Write \(\sigma^\pm=(\tau,\pm)\) for the two endpoints at site \(i\), \(y_i=\sum_{k\ne i}a_k\sigma_k\), and \(\Delta_i f=f(\sigma^+)-f(\sigma^-)\). A flux \(j\) for \(Y\) is a nonnegative array on these oriented edges satisfying
\[
      \sum_{i,\tau}j_{i,\tau}\Delta_i f=\mu[Yf]\qquad\text{for all }f,
      \qquad j_{i,-\tau}=j_{i,\tau}.                                  \tag{1}
\]
For example, with the positive heat-bath generator \(A_{\rm HB}\) and its unoriented equilibrium conductances \(c_{i,\tau}\), one may take \(j_{i,\tau}=c_{i,\tau}\Delta_i A_{\rm HB}^{-1}Y\). Attractiveness gives the sign by integrating the semigroup on the increasing observable \(Y\). This flux minimizes \(\sum j_{i,\tau}^2/c_{i,\tau}\) among arrays with the stated divergence, by orthogonality of gradients to divergence-free currents. A strictly positive flux exists in every connected box with positive couplings and nonzero source. In the cluster construction below, allow a uniformly random order of all vertices in the marked cluster. The event that every bond is open has positive probability and every oriented configuration edge then occurs in some order. An arbitrarily small mixture with this flux supplies strict positivity when needed.

An upward jump generator \(L\) has rate \(j_{i,\tau}/\mu(\sigma^-)\) at the lower endpoint. Define its incoming magnetic speed at an actual spin configuration by
\[
 I(\sigma)=\frac{1}{\mu(\sigma)}
          \sum_{i:\,\sigma_i=+}2a_i j_{i,\sigma_{\ne i}},\qquad
 F=I-v,\qquad b_3=\sum_i a_i^3(Ga)_i .                              \tag{2}
\]
Testing (1) on \(Y,\sigma_i\) gives \(\mu I=v\) and \(2\sum_\tau j_{i,\tau}=(Ga)_i\). The row measure \(\mu L\) equals \(Y\mu\). Transferring the latter through \(L\) once more, each incoming edge has source value \(Y(\sigma)-2a_i\). Therefore \((\mu L^2)(\sigma)/\mu(\sigma)=Y^2-I(\sigma)\). The true tilted law \(\mu_t=e^{tY}\mu/\mu e^{tY}\) has second density derivative \(H_2\) at zero. Its excess over the uncorrected second derivative is \(F\).

The centered quadratic test determines the signed part of this error explicitly,
\[
       -3\langle F,H_2\rangle_\mu=D-2b_3\ge0,\qquad
       0\le b_3\le v\|a\|_\infty^2 .                                \tag{3}
\]
Indeed (1) applied to \(Y^3\) gives \(\mu Y^4=\sum j_{i,\tau}(6a_i y_i^2+2a_i^3)\). The reflection symmetry of \(j\) gives \(\mu[IY^2]=\sum 2a_i j_{i,\tau}(y_i^2+a_i^2)\). Eliminating the midpoint term gives (3). In the nonnegative four-spin deficit kernel, the ordered terms for which the first three roots coincide contribute exactly \(2b_3\), since \(-\kappa(\sigma_i,\sigma_i,\sigma_i,\sigma_j)=2G_{ij}\). This proves the first inequality. [Lebowitz four-spin inequality](https://www-fourier.ujf-grenoble.fr/~coquilll/files/Lebowitz_GHS74.pdf)

## Optimal second displacement with the quadratic test retained

For a signed edge array \(k\), let \(\delta_\mu k\) be its divergence in density units, defined by \(\mu[(\delta_\mu k)f]=\sum k_{i,\tau}\Delta_i f\). Impose the single physical constraint \(\mu[(\delta_\mu k)H_2]=0\). Thus the acceleration is free to correct every error orthogonal to the square of the measured magnetization. It preserves the second derivative of that observable under the uncorrected transport. Solve the finite-dimensional problem
\[
    \inf_{k:\,\langle\delta_\mu k,H_2\rangle=0}\|F-\delta_\mu k\|_\mu^2 .
\]
The divergence range consists of all centered functions on the connected configuration graph. Hence the unique remaining error and its coefficient are
\[
      F-\delta_\mu k=\gamma H_2,\qquad
      \gamma=-\frac{D-2b_3}{3(2v^2-D)} .                             \tag{4}
\]
The denominator \(\mu H_2^2\) is positive when the probe has at least two positive coefficients in a finite-temperature box. A particular minimizer is \(k_{i,\tau}=c_{i,\tau}\Delta_i A_{\rm HB}^{-1}(F-\gamma H_2)\). It has the least conductance-weighted energy among all minimizers. The projected coefficient can be obtained directly by testing \(F\) against \(H_2\).

For a strictly positive first flux, use the time-dependent upward rates \(j_{i,\tau}\exp(tk_{i,\tau}/j_{i,\tau})/\mu(\sigma^-)\), and let \(q_t\) solve the forward equation with \(q_0=\mu\). All derivatives below are at zero. This is a single-spin process for positive parameter time. Its analytic law stays positive on a two-sided neighborhood of zero at fixed graph. The second derivative of the law is \(\mu L^2+\mu L'_0\), with \(\mu L'_0=(\delta_\mu k)\mu\). Thus the two likelihood derivatives of \(\mu_t/q_t\) are zero and \(\gamma H_2\) at first and second order, respectively, using either the ratio or its logarithm. Squaring the local likelihood difference in relative entropy gives
\[
             {\rm KL}(q_t\Vert\mu_t)
                =\frac{t^4}{8}\gamma^2(2v^2-D)+o(t^4).              \tag{5}
\]
This minimization has a prescribed response observable. Without that constraint the second derivative of the tilted law itself is feasible and the minimum error is zero.

## Correction in the original Langevin space

Use \(C=c\cdot z\), \(Q^{\mathsf T}c=a\), \(\lambda=|c|^2=\sum_i a_i^2/s^2\) for the site-row readout, and \(z\mid\sigma\sim N(Q\sigma,I)\) under the original joint law. Write \(T f=\mathbb E[f(\sigma)\mid z]\), \(\rho\propto e^{-U}\) and \(A=-\Delta+\nabla U\cdot\nabla\). Lift \(q_t\) by sampling \(z=Q\sigma+tc+\xi\) with an independent standard Gaussian \(\xi\). Denote its density by \(p_t\). The same lift of \(\mu_t\) has density \(\rho_t=e^{tC}\rho/\rho(e^{tC})\) by completion of squares. First density derivatives agree. In their second difference all derivatives of the shared Gaussian kernel cancel, since the spin laws agree to first order. Dividing that difference by \(\rho\) gives exactly \(\gamma T H_2\). [Native spin and Gaussian law](lattice-langevin.md)

There is an explicit acceleration for the actual first Poisson displacement \(g=\nabla A^{-1}C\). Let \(J_{i,\tau}(t)\) be the upward flux under \(q_t\), namely its mass at \(\sigma^-\) times the rate above. Write \(\phi\) for the standard multivariate Gaussian density and \(\ell_i=Q_{\cdot i}\). The lifted flux velocity is
\[
 w_t(z)=c+\frac{1}{p_t(z)}
   \sum_{i,\tau}2J_{i,\tau}(t)\ell_i
   \int_0^1\phi\bigl(z-tc-Q\sigma^- -2u\ell_i\bigr)\,du .
\]
The fundamental theorem of calculus along each segment gives \(\partial_t p_t=-\operatorname{div}(p_t w_t)\). In particular \(\delta_\rho w_0=C=\delta_\rho g\), where \(\delta_\rho v=\nabla U\cdot v-\operatorname{div}v\). Define
\[
               h=\dot w_0+C(w_0-g)+(Dg)g .                           \tag{6}
\]
To check (6), the second derivative of a pushforward by initial velocity \(b\) and acceleration \(e\), tested against \(f\), is \(\rho[\nabla f\cdot e+D^2 f[b,b]]\). The continuity equation gives this derivative for \(p_t\) with \(b=w_0,\ e=\dot w_0+(Dw_0)w_0\). The tensor identity \(\delta_\rho(b\otimes b)=b\,\delta_\rho b-(Db)b\) transfers the difference of the two Hessian tests onto \(\nabla f\). It yields precisely the same derivative for \(b=g,\ e=h\).

Let \(B_g=2c\cdot g-U''[g,g]-\operatorname{tr}((Dg)^2)\), and \(J(g,h)=-\rho[S_h^{(4)}(0)]\) in the quartic change of variables \(z\mapsto z+tg+t^2h/2\). Its centered second logarithmic derivative is the second likelihood difference just computed. The full compensated formula is
\[
 \boxed{\begin{aligned}
 B_g-\rho B_g-\delta_\rho h&=\gamma T H_2,\\
 J(g,h)-D&=3\gamma^2\|T H_2\|_\rho^2
       \ \le\ \frac{(D-2b_3)^2}{3(2v^2-D)} .
 \end{aligned}}                                                       \tag{7}
\]
For the second line, the first logarithmic derivative vanishes identically and the fourth derivative of the log integral adds three times the variance of the second derivative. Equivalently, relative entropy contracts on passing from the spins to the lifted law. The deterministic \(J(g,h)\) includes the original signed vertex, the Hessian trace, and all terms generated by (6). At fixed graph the Gaussian density along each segment is bounded by a constant times the sum of its endpoint densities, by completing the square and weighted arithmetic-geometric mean. Since the endpoint masses are positive, \(w_0,\dot w_0\) and their fixed spatial derivatives have polynomial growth. The finite-box regularity and cutoff argument for \(g\) therefore applies to (6). The estimate in (7) is uniform in the auxiliary coupling, including arbitrarily large choices on growing boxes. [Quartic change-of-variables formula (5)](transport-correction.md)

Every \(z\)-observable with zero mean conditional on the physical spins is exactly orthogonal to the residual in (7). The residual is also close, in the original joint probability space, to the physical observable \(\gamma H_2(\sigma)\). The native readout \(C=Y+\sqrt{\lambda}N\) gives
\[
 0\le \mu H_2^2-\|TH_2\|_\rho^2
    =\mathbb E|H_2-TH_2|^2
    \le\mathbb E|Y^2-(C^2-\lambda)|^2=4v\lambda+2\lambda^2 .         \tag{8}
\]
For the fixed critical probe put \(S=\sum a_i^2\asymp_\varphi 1/\chi_R\). After exhausting each free box, \(v=1\). The terms with the first two roots coincident give \(D_R\ge2\sum_i a_i^2(Ga)_i^2\ge 2/|\operatorname{supp}a|\), since \(\sum_i a_i(Ga)_i=1\). Together with \(\|a\|_\infty^2\le C_\varphi/(R^3\chi_R)\) this yields \(2b_3/D_R=O_\varphi(1/\chi_R)\). As \(\chi_R\to\infty\), (7)–(8) give
\[
        J(g,h)=D_R+\bigl(\tfrac16+o(1)\bigr)D_R^2
                 \qquad (D_R\to0) .                                  \tag{9}
\]
Equation (9) means that the limsup and liminf over the outer box obey the same estimate at each increasing probe scale. It uses bounded \(s^{-1}\) and permits \(s\) to grow. The raw compensating terms can be large on these same scales.

The temporal fast component of the remaining error is small even in the activated time units \(B_s=T_s A\). In the notation of the clock comparison let \(\mathcal J=e^{-dA/2}T\) and \(A_\star\) be its effective spin-flip generator. Its rates are bounded at zero field and \(\Delta_iH_2=4a_i y_i\), so \(E_{A_\star}(H_2)\le C S\) for bounded \(v,\|a\|_\infty\). The comparison gives \(E_{B_s}(\mathcal J H_2)\le CS\) and \(\|(I-T^*\mathcal J)H_2\|^2\le C S\), uniformly for all \(s\) above its fixed threshold. Since the short semigroup is a positive contraction,
\[
 \|(T-\mathcal J)H_2\|^2\le\|TH_2\|^2-\langle TH_2,\mathcal JH_2\rangle
        \le\langle H_2,(I-T^*\mathcal J)H_2\rangle\le C\sqrt S .
\]
The spectral energy bound then shows that on a Gaussianizing sequence in all sufficiently large boxes,
\[
       \big\|\mathbf1_{[\sqrt S,\infty)}(B_s)
              (B_g-\rho B_g-\delta_\rho h)\big\|_\rho
           \le C D\, S^{1/4}.                                        \tag{10}
\]
Here \(\gamma=O(D)\) uniformly once \(v\) is bounded below and \(D\) is small. This estimate uses the unregularized physical first variation in (6). It also holds on the growing auxiliary-parameter diagonal used to exhibit the massive cancellation. [Activated comparison (3) and massive obstruction (10)](activated-mark.md)

## A signed measurement on the equilibrium Langevin trajectory

Run the unmodified stationary Langevin diffusion in activated time, with generator \(-B_s\), and sample a physical spin configuration from its exact posterior at the terminal point \(z_t\). Put \(R_g=B_g-\rho B_g-\delta_\rho h\). The measured lag correlation is
\[
 \begin{aligned}
 W(t)&=-3\,\mathbb E\!\left[R_g(z_0)\big(Y(\sigma_t)^2-v\big)\right]\\
     &=\frac{D-2b_3}{2v^2-D}\,
          \langle TH_2,e^{-tB_s} TH_2\rangle_\rho .                 \tag{10a}
 \end{aligned}
\]
It is nonnegative at every lag. The endpoint can also be averaged explicitly with the single-site posterior means \(m_i(z)=\tanh(\ell_i\cdot z)\), giving \(TH_2=(\sum_i a_i m_i)^2+\sum_i a_i^2(1-m_i^2)-v\). Both forms require only the original equilibrium path and its physical readout.

On Gaussianizing scales, (8) bounds \(\|TH_2\|^2\) below by a positive constant. For a fixed sufficiently large \(K\),
\[
 \|\mathbf1_{[KS,\infty)}(B_s)TH_2\|
    \le \|(T-\mathcal J)H_2\|
       +(KS)^{-1/2}\sqrt{E_{B_s}(\mathcal J H_2)}
    \le C S^{1/4}+C/\sqrt K .
\]
Thus a fixed positive amount of its spectral mass is already below \(KS\). For the loss at early ages, by applying \((I-e^{-tB_s})^{1/2}\) to \(TH_2=(T-\mathcal J)H_2+\mathcal JH_2\), its squared norm is at most \(C(\sqrt S+t S)\). Consequently for all \(t\ge0\),
\[
 \begin{gathered}
 c(D-2b_3)e^{-KSt}\ \le\ W(t)\ \le\ D-2b_3,\\
 0\le (D-2b_3)-W(t)\le C D\,[\lambda+\sqrt S+t S].                 \tag{10b}
 \end{gathered}
\]
The constants are uniform in the sufficiently large free box and in the activated auxiliary coupling. In particular \(W(t)=(1+o(1))D_R\) uniformly for \(0\le t\le t_R=o(\chi_R)\) after box exhaustion. At each fixed multiple of \(\chi_R\) it retains a fixed fraction of \(D_R\). Integrating (10b) gives a lower bound \(c(D-2b_3)/S\) for the full time integral in each such box. This persistence uses a quadratic physical endpoint and the optimized transport at the initial configuration.

## A variational formula on four separated windows

Take four nonnegative probes \(a,b,c,d\) with mutually disjoint supports in the same finite box. Put \(Y_b=\sum b_i\sigma_i\) and use the analogous notation for each source. Write \(v_{bc}=\mu[Y_bY_c]\) and \(D_{abcd}=-\kappa_\mu(Y_a,Y_b,Y_c,Y_d)\). For a flux \(j\) satisfying (1) with source \(Y_a\), let \(I_b^a(\sigma)=\mu(\sigma)^{-1}\sum_{i:\sigma_i=+}2b_i j_{i,\sigma_{\ne i}}\). Define
\[
 L_b(j)=v_{ab}v_{cd}-\mu[I_b^a Y_cY_d]
\]
and define \(L_c,L_d\) by permuting \(b,c,d\). The first point of evaluation for \(I_b^a\) is a single upward crossing in the support of \(b\). Both quadratic readouts are unchanged by this flip. There is an exact finite-dimensional linear program,
\[
       \boxed{\quad \max_{j\ {\rm satisfying}\ (1)}
          \min\{L_b(j),L_c(j),L_d(j)\}=\frac{D_{abcd}}{3} .\quad}     \tag{11}
\]
Only physical spin probabilities and single-spin edges enter its objective and constraints. Every trial flux gives the rigorous lower bound \(D_{abcd}\ge3\min_k L_k(j)\).

For the upper bound, apply (1) to \(Y_bY_cY_d\). At a spin flip, at most one factor changes. Thus
\[
            L_b(j)+L_c(j)+L_d(j)=D_{abcd}.                            \tag{12}
\]
This form of (12) even dispenses with spin-reflection symmetry of \(j\). With overlapping positive sources and that symmetry, the sum is \(D_{abcd}-2\sum_i b_ic_id_i(Ga)_i\), by the same midpoint expansion as in (3).

For attainability, use the zero-field free FK law with cluster weight two. Conditional on the occupied bonds, assign independent fair signs to the clusters. For a chosen root \(x\), apply the same signs to all clusters except its own. Taking its cluster first entirely negative and finally entirely positive realizes the spin laws conditional on \(\sigma_x=-\) and \(+\). Flip that cluster, one vertex at a time, and give each crossed edge expected mass \(a_x/2\). Summing over \(x\) telescopes to \(\sum_x a_x\mu[\sigma_x f]\) for each test \(f\), which is (1). Averaging each vertex order with its reverse gives the required reflection symmetry. [Edwards–Sokal coupling](https://doi.org/10.1103/PhysRevD.38.2009)

For \(\ell=b,c,d\), choose an order in which the vertices in the support of \(\ell\) are between the vertices of the other two supports. Each support is a single group in the order, with arbitrary orders inside the groups and the remaining vertices placed outside them. Call the resulting symmetric flux \(j^\ell\). Integrate the following quantities over quadruples \(x,i,y,z\) with weights \(a_xb_ic_yd_z\). Let \(W\) be the weighted FK probability that all four vertices belong to one cluster, and \(C_b\) the weighted covariance, in the FK bond law, of \(\mathbf1_{x\leftrightarrow i}\) and \(\mathbf1_{y\leftrightarrow z}\). Define \(C_c,C_d\) by permuting probes. FK positive association gives \(C_k\ge0\). [Fortuin–Kasteleyn–Ginibre inequality](https://doi.org/10.1007/BF01651330)

For a flip of \(i\) in the marked \(x\)-cluster, \(i\leftrightarrow x\) is required. Outside this cluster the mean of \(\sigma_y\sigma_z\) is one if \(y,z\) share an outside cluster and zero if either has an unpaired outside sign. When both belong to the marked cluster, their product at the flip of \(i\) equals \(-1\) if the \(b\)-group is in the middle and \(+1\) otherwise. Reversal preserves these products. Consequently
\[
         L_k(j^\ell)=2W\,\mathbf1_{k=\ell}-C_k,
             \qquad 2W-\sum_{k=b,c,d}C_k=D_{abcd}.                   \tag{13}
\]
The last equality follows by summing and applying (12). For \(W>0\) use the mixture probabilities \((C_\ell+D_{abcd}/3)/(2W)\). They are nonnegative by the four-spin inequality and sum to one. The mixed flux has \(L_b=L_c=L_d=D_{abcd}/3\), proving (11). If \(W=0\), (13), \(C_k\ge0\) and \(D_{abcd}\ge0\) force all these numbers to vanish. The FK quantities prove attainability. Solving the spin linear program in (11) requires only (1) and the three physical losses.

Equation (11) also holds directly in the original full Langevin space. On smooth, polynomially bounded coordinatewise nonnegative velocities \(w\) with \(\delta_\rho w=C_a\), define \(L_b^z(w)=-\operatorname{Cov}_\rho(c_b\cdot w,C_c C_d)\) and its two permutations. Here \(c_k\) denotes the native site-row lift. Integration by parts on \(C_b C_c C_d\) and on each \(C_k\) gives \(\sum L_k^z(w)=D_{abcd}\). All Gaussian fourth cumulants vanish. Conversely, lift a maximizing spin flux along the Gaussian segments in the definition of \(w_0\). It is coordinatewise nonnegative and \(\delta_\rho w_0=C_a\). At a contributing flip \(i\) in the \(b\)-window, the \(c,d\) Gaussian means are constant along the entire segment, the Gaussian covariance \(c_c\cdot c_d\) is zero, and \(c_a\cdot c_b=0\). Thus \(\rho[(c_b\cdot w_0)C_c C_d]=\mu[I_b^aY_cY_d]\), and likewise in both other windows. It follows that
\[
 \max_{\substack{w\ge0\\\delta_\rho w=C_a}}\ \min_{k=b,c,d} L_k^z(w)
              =D_{abcd}/3.                                          \tag{14}
\]
Every trial velocity in (14) gives a lower bound using three actual equilibrium correlations. The first Poisson displacement \(\nabla A^{-1}C_a\) is itself admissible.

## One genuine magnetic response leg with two distant physical spin readouts

One can choose four fixed separated probes so that a single prescribed channel of the actual unmodified Langevin Poisson displacement attains the optimum and its remote mark is a physical spin product. Start with the four nonnegative smooth probes \(a,b,c,d\) from the existing separated records, for which \(D_{abcd}=(u+o(1))D_R\), \(u>0\), after box exhaustion. Here and in this section a probe denotes its continuum test function or the corresponding lattice coefficients with the common original normalization. Pick a cyclic coordinate permutation \(P\), and a fixed integer vector \(o\) such that the three rigid images of the entire support block under \(\mathcal R x=o+P(x-o)\) are mutually disjoint with positive distances. For example take \(o=(M,0,0)\) with fixed \(M\) sufficiently large. On these integer scales the corresponding lattice rotation about \(Ro\) is exact. The four new probes are
\[
 a'=a+\mathcal R a+\mathcal R^2a,\qquad
 b'=b+\mathcal R d+\mathcal R^2c,\qquad
 c'=\mathcal R b',\qquad d'=\mathcal R^2 b'.
\]
Each probe has three pieces. The four supports are pairwise separated. In a free cube centered at \(Ro\), the three copies of the original quartet have identical deficit. Every cross-copy term has the same nonnegative sign by the four-spin inequality. Consequently \(D_{a'b'c'd'}\ge3D_{abcd}\) in that cube. After exhausting the cube there is also the upper bound \(D_{a'b'c'd'}\le C D_R\), by the positive-cone comparison for finite fixed compact probes. [Four separated windows and positive-cone bounds](separated-deficit.md)

In the next formulas suppress the primes. Put \(M_k=T Y_k\), \(p_i=\ell_i\cdot z\), \(v_i(z)=\operatorname{sech}^2 p_i\), and \(P_t=e^{-tA}\) in the original unaccelerated Langevin time. The following identity uses a single fixed source \(a\), an actual visit in the \(b\)-window and two physical readings in the \(c,d\)-windows,
\[
 \boxed{\quad
  -\int_0^\infty\sum_i b_i\,
       \mathbb E\!\left[
           v_i(z)\,(\ell_i\cdot\nabla P_t C_a(z))\,
             \big(Y_c(\sigma)Y_d(\sigma)-v_{cd}\big)\right]dt
         =\frac{D_{abcd}}3 .\quad}                                   \tag{15}
\]
The spins can be sampled from the exact posterior given the marked configuration \(z\). The response weight preceding the centered product is nonnegative. Its total expected mass, integrated over ages and sites, is \(v_{ab}\). Thus on the corresponding probability law of a magnetic response visit, the measured remote product is \(D_{abcd}/(3v_{ab})\) below its ordinary equilibrium mean.

To prove (15), disjoint supports and independence of spins conditional on \(z\) give \(M_b M_c M_d=T(Y_bY_cY_d)\) and \(M_c M_d=T(Y_cY_d)\). For any spin observable \(f\), \(\rho[C_a Tf]=\mu[Y_a f]\), by the independent Gaussian readout conditional on the spins. The gradient \(\nabla M_b=\sum b_i v_i\ell_i\) is the native marked insertion. Apply the continuous divergence identity \(\delta_\rho g_a=C_a,\ g_a=\int_0^\infty\nabla P_t C_a\,dt\), to \(M_bM_cM_d\) and to each \(M_k\). The three losses sum to \(D_{abcd}\). The potential, equilibrium and \(C_a\) are invariant under \(\mathcal R\) on the chosen cube. Hence \(g_a\) is equivariant and the three losses are equal. This proof of (15) applies also to each finite free cube before exhaustion. Positivity of each magnetic weight follows from the cooperative Langevin gradient semigroup. [Original positive propagation](response-intersection.md)

For fixed \(s\), the signed result in (15) can be read entirely at long ages to relative accuracy on the separated records. If \(\mathcal H\) is the set of rows in the support of \(\nabla M_b\), it lies at row distance at least \(cR\) from the support of \(c_a\). The one-form semigroup satisfies
\[
 \|\mathbf1_{\mathcal H}\nabla P_t C_a\|_{L^2(\rho;\ell^2)}
 \le C\|c_a\|_2\exp[-c_s R^2/(t+R)] .
\]
Indeed \(\nabla P_t C_a=e^{-t(AI+U'')}c_a\), and conjugation by the exponential of a truncated row-distance function costs \(C_s\theta^2\) in the real part of this nonnegative operator for \(0\le\theta\le1\). Optimizing \(\theta\) gives the displayed bound, uniformly in the outer free cube. Also \(\sup_z\|\nabla M_b\|_2\le\|Q\|\|b\|_2\) and \(\|Y_cY_d-v_{cd}\|_{L^2(\mu)}\le C\) by the uniform fourth moments. Cauchy–Schwarz therefore bounds the expectation of the **absolute** marked product, summed with its \(b_i\) weights at each age, by \(C_s S\exp[-c_sR^2/(t+R)]\). Take a small fixed \(\eta_s>0\) and integrate up to \(\eta_s R^2/\log(2+R)\). The result is \(O(R^{-3})=o(D_R)\), since the separated records have \(D_R\gtrsim R^{-2/5}[\log(2+R)]^{-7/5}\). [One-form row-distance estimate (5)](temporal-contact.md) · [Record deficit (2)](separated-deficit.md)

There is a finite deterministic upper age as well. Let \(c_s\) be the constant in the Dirichlet comparison \(E_{\rm HB}(T^*V)\le c_s E_A(V)\). For \(m>0\) the resolvent variational principle gives
\[
 \langle C_a,m(m+A)^{-1}C_a\rangle
 \le 2m|c_a|^2+
        \langle Y_a,2c_s m(2c_s m+A_{\rm HB})^{-1}Y_a\rangle .     \tag{16}
\]
Indeed conditional Gaussian integration by parts gives \(\langle C_a,V\rangle=\langle Y_a,T^*V\rangle+\rho[c_a\cdot\nabla V]\). In the variational objective \(2\langle C_a,V\rangle-\|V\|^2-E_A(V)/m\), absorb the last pairing with half of the energy and use \(\|V\|\ge\|T^*V\|\). [Native Dirichlet-form comparison (4)](lattice-langevin.md)

Choose \(L\) such that \(\|a\|_1\mathfrak m^+(L)\le R^{-8}\), where \(\mathfrak m^+(L)\) is the central plus-boundary magnetization of the critical cube of radius \(L\). Critical uniqueness ensures this choice exists. In a cube of side \(B\) containing the source with buffer \(L+1\), freeze the exterior spins. The conditional mean of \(Y_a\) has magnitude at most \(\|a\|_1\mathfrak m^+(L)\) by boundary comparison. The conditional heat bath has a uniform gap \(\Gamma_B\ge cB^{-3}\exp(-CB^2)\). Freezing decreases the form, so the last term of (16) is at most \(R^{-16}+2c_s m\|Y_a\|^2/\Gamma_B\). Choose \(T_R\ge R^2+C R^{16}(|c_a|^2+c_s/\Gamma_B)\) and \(m=1/(2T_R)\). Functional calculus gives \(\|P_{T_R}C_a\|^2\le\langle C_a,m(m+A)^{-1}C_a\rangle=O(R^{-16})\), uniformly in every outer box containing the buffered cube. [Conditional gap by canonical paths](physical-refresh.md) · [Frozen-box resolvent comparison](activated-mark.md)

The positive marked mass in (15) beyond \(T_R\) equals \(\langle P_{T_R}C_a,M_b\rangle\), by the gradient divergence identity at that age. It is \(O(R^{-8})\). The physical mark is bounded by \(\|c\|_1\|d\|_1+|v_{cd}|=O(R^3)\), where \(c,d\) here are the spin coefficient vectors. Thus the late tail costs \(O(R^{-5})\) even in absolute expectation. Both omitted tails are below the native four-point signal. In particular the integrated loss on \([\eta_s R^2/\log(2+R),T_R]\) is bounded above and below by fixed multiples of \(D_R\) after box exhaustion. The upper cutoff obtained from critical uniqueness and the conditional mixing bound can be very large.

Equations (7) and (10a) reduce the remaining transport variance to order \(D_R^2\) and preserve a signed physical readout over slow activated times. These estimates concern the error in the observable and supply no uniform bound on the norm of the displacement (6). Equation (15) gives a zero-field equilibrium response experiment whose lower bound by a fixed positive number along unbounded scales would settle the original non-Gaussian question. Its absolute magnitude is still open.
